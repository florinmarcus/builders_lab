"""Front door for the public endpoint (ADR 0007, ADR 0021). Runs before the MCP layer.

Order: health check, kill switch, lockdown, IP block, per-IP limit, path, API key, per-key limit.
Strangers get short generic answers and never reach the MCP layer.

Links (ADR 0021): each firm's key sits in its link, /mcp/<key> (firm) and /mcp/<key>/regulations.
Also accepted: /mcp and /mcp/regulations with the key in a header, and, until it is removed (parking lot S160),
the old shared secret path /mcp/<MCP_PATH_SECRET> with the key in a header. The MCP apps only ever see the
internal paths /mcp and /mcp/regulations.
"""

from __future__ import annotations

import hmac
import json
import logging
import os
import re

import anyio.to_thread

from builders_api import security
from builders_api.mcp_server.ratelimit import TokenBucket

log = logging.getLogger(__name__)

FIRM_PATH = "/mcp"
REGULATIONS_PATH = "/mcp/regulations"


def resolve(path: str, legacy_secret: str | None = None) -> tuple[str, str | None] | None:
    """(internal path, key from the link, or None when the key must come from a header); None for other paths."""
    path = path.rstrip("/")
    if path in (FIRM_PATH, REGULATIONS_PATH):
        return path, None
    m = re.fullmatch(r"/mcp/([^/]+)(/regulations)?", path)
    if not m:
        return None
    segment, internal = m.group(1), (REGULATIONS_PATH if m.group(2) else FIRM_PATH)
    if legacy_secret and hmac.compare_digest(segment.encode(), legacy_secret.encode()):
        return internal, None
    if segment.startswith("bl_"):
        return internal, segment
    return None


def _client_ip(scope) -> str:
    """Peer address. Behind our own proxy (Caddy or tunnel), uvicorn's proxy_headers sets it from
    X-Forwarded-For for trusted proxies only, so a caller cannot fake it."""
    return (scope.get("client") or ("unknown",))[0]


def _key_from_headers(headers: dict[bytes, bytes]) -> str | None:
    """Key from `Authorization: Bearer <key>`, `Authorization: <key>` or `X-API-Key: <key>`."""
    auth = headers.get(b"authorization", b"").decode(errors="replace").strip()
    if auth:
        if auth[:9].lower() == "bearerbl_":  # "Bearer" typed without the space
            auth = "Bearer " + auth[6:]
        word, _, rest = auth.partition(" ")
        key = rest.strip() if word.rstrip(":").lower() == "bearer" else auth
        if key:
            return key
    key = headers.get(b"x-api-key", b"").decode(errors="replace").strip()
    return key or None


def _auth_shape(headers: dict[bytes, bytes]) -> str:
    """Shape of the Authorization header for the log: first word and lengths only, never the key."""
    auth = headers.get(b"authorization", b"").decode(errors="replace")
    if not auth:
        return "none"
    word, _, rest = auth.strip().partition(" ")
    first = word if word.rstrip(":").lower() in ("bearer", "basic", "token") else f"<{len(word)} chars>"
    return f"first word {first!r}, then {len(rest.strip())} chars, total {len(auth)}"


async def _reply(send, status: int, code: str, message: str, extra_headers=()) -> None:
    body = json.dumps({"error": {"code": code, "message": message}}).encode()
    headers = [(b"content-type", b"application/json"), *extra_headers]
    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body})


class Gateway:
    def __init__(self, app, *, legacy_secret: str | None = None, guard: security.Guard | None = None,
                 per_ip_per_minute: int = 60, per_key_per_minute: int = 120) -> None:
        self.app = app
        self.legacy_secret = legacy_secret
        self.guard = guard or security.Guard()
        self.per_ip = TokenBucket(per_ip_per_minute)
        self.per_key = TokenBucket(per_key_per_minute)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":  # lifespan events pass through
            return await self.app(scope, receive, send)
        path = scope.get("path", "").rstrip("/")
        if path == "/healthz":
            return await _reply(send, 200, "ok", "ok")
        if await anyio.to_thread.run_sync(security.kill_switch_on):
            return await _reply(send, 503, "switched_off", "Service paused. Please try again later.")
        if self.guard.locked_down():
            return await _reply(send, 503, "paused", "Service paused. Please try again later.", [(b"retry-after", b"900")])
        ip = _client_ip(scope)
        if self.guard.is_blocked(ip):
            return await _reply(send, 403, "blocked", "Forbidden.")
        self.guard.record_request()
        if not self.per_ip.allow(ip):
            return await _reply(send, 429, "rate_limited", "Too many requests. Wait a minute.", [(b"retry-after", b"60")])
        route = resolve(path, self.legacy_secret)
        if route is None:
            self.guard.record_failure(ip, count_for_lockdown=False)
            return await _reply(send, 404, "not_found", "Not found.")
        internal, link_key = route
        headers = dict(scope.get("headers") or [])
        key = link_key or _key_from_headers(headers)  # a key in the link wins over any header
        caller = await anyio.to_thread.run_sync(security.check_key, key) if key else None
        if caller is None:
            reason = await anyio.to_thread.run_sync(security.key_failure_reason, key)
            self.guard.record_failure(ip)
            if link_key:  # a bad link looks like any unknown page
                log.warning("404 from %s: link key refused: %s", ip, reason)
                return await _reply(send, 404, "not_found", "Not found.")
            log.warning("401 from %s: %s (authorization: %s; x-api-key present: %s)", ip, reason,
                        _auth_shape(headers), b"x-api-key" in headers)
            return await _reply(send, 401, "unauthorised", "Missing or invalid API key.")
        if not self.per_key.allow(caller.key_prefix):
            return await _reply(send, 429, "rate_limited", "Too many requests. Wait a minute.", [(b"retry-after", b"60")])
        scope = {**scope, "path": internal, "raw_path": internal.encode()}  # the key never goes further in
        token = security.current_caller.set(caller)
        try:
            return await self.app(scope, receive, send)
        finally:
            security.current_caller.reset(token)


def legacy_secret_from_env() -> str | None:
    """The old shared path secret (MCP_PATH_SECRET), kept until every connector uses a key link (parking lot S160)."""
    secret = os.environ.get("MCP_PATH_SECRET", "").strip()
    if not secret:
        return None
    if len(secret) < 16:
        raise RuntimeError("MCP_PATH_SECRET, if set, must be a random string of at least 16 characters.")
    return secret
