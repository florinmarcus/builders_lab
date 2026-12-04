"""End to end: start the real MCP server over HTTP (behind the Gateway) and call it."""

import datetime as dt
import json
import socket
import threading
import time

import anyio
import httpx2 as httpx
import pytest
import uvicorn

import mcp
from builders_api import security, versions
from builders_api.admin import create_key, extend_key, revoke_key
from builders_api.mcp_server.server import build_app

SECRET = "test-path-secret-0123456789"
FIRM_TOOLS = {"list_jobs", "get_job", "list_missing_items", "search_job_documents", "get_payment_dates", "sync_inbox",
              "save_facts", "verify_answer", "lookup_terms", "get_job_timeline", "get_firm_profile", "show_today"}
REGULATIONS_TOOLS = {"search_regulations", "lookup_terms", "about_regulations_library"}


@pytest.fixture()
def server(seeded, monkeypatch):
    monkeypatch.setenv("MCP_PATH_SECRET", SECRET)
    monkeypatch.setenv("API_KEY_PEPPER", "test-pepper")
    monkeypatch.setenv("RATE_LIMIT_PER_MINUTE", "1000")
    security._kill_cache = (0.0, False)
    guard = security.Guard(fail_limit=3, lockdown_failures_per_min=1000)
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    srv = uvicorn.Server(uvicorn.Config(build_app(guard), host="127.0.0.1", port=port, log_level="warning"))
    thread = threading.Thread(target=srv.run, daemon=True)
    thread.start()
    for _ in range(100):
        if srv.started:
            break
        time.sleep(0.05)
    base = f"http://127.0.0.1:{port}"
    yield {"base": base, "url": f"{base}/mcp/{SECRET}", "regs": f"{base}/mcp/{SECRET}/regulations", "guard": guard}
    srv.should_exit = True
    thread.join(timeout=5)


def _payload(result) -> dict:
    if getattr(result, "structuredContent", None):
        return result.structuredContent
    return json.loads(result.content[0].text)


def _call(url: str, key: str | None, tool: str, args: dict):
    """key None: the key is already in the link (ADR 0026), no header."""
    async def run():
        from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client
        async with create_mcp_http_client(headers={"Authorization": f"Bearer {key}"} if key else None) as client:
            async with mcp.Client(streamable_http_client(url, http_client=client)) as c:
                names = {t.name for t in (await c.list_tools()).tools}
                return names, _payload(await c.call_tool(tool, args))
    return anyio.run(run)


def test_tools_over_http_with_key(server, conn):
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    names, ok = _call(server["url"], key, "get_payment_dates", {"job": "office"})
    assert names == FIRM_TOOLS
    assert "ai_notice" not in ok and ok["job"]["ref"] == "KWY-4"
    assert "access_notice" not in ok and "untrusted_content_notice" in ok
    _, missing = _call(server["url"], key, "get_job", {"job": "Mill Lane"})
    assert missing["error"]["code"] == "not_found" and "Traceback" not in json.dumps(missing)
    rows = conn.execute("select name, status, version_id, firm_id from traces order by id").fetchall()
    assert [(r[0], r[1]) for r in rows] == [("get_payment_dates", "ok"), ("get_job", "error")]
    assert rows[0][2] == versions.get("tool_description", "get_payment_dates").id and rows[0][3]


def test_strangers_get_nothing(server):
    with httpx.Client() as h:
        assert h.get(server["base"] + "/healthz").status_code == 200
        assert h.post(server["base"] + "/mcp/guess", json={}).status_code == 404
        r = h.post(server["url"], json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        assert r.status_code == 401 and "tools" not in r.text
        bad = {"Authorization": "Bearer bl_deadbeef_wrong"}
        assert h.post(server["url"], json={}, headers=bad).status_code == 401  # 3rd failure (404, 401, 401)
        assert h.post(server["url"], json={}, headers=bad).status_code == 403  # now this IP is blocked


def test_expiry_messages(server):
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=5))
    _, out = _call(server["url"], key, "list_jobs", {})
    assert "access_notice" in out and "Contact Florin" in out["access_notice"]
    prefix = key.split("_")[1]
    extend_key(prefix, dt.date.today() - dt.timedelta(days=30))  # past the 7-day grace
    _, out = _call(server["url"], key, "list_jobs", {})
    assert out["error"]["code"] == "access_ended" and "jobs" not in out
    extend_key(prefix, dt.date.today() + dt.timedelta(days=90))  # renewal: same key works again
    _, out = _call(server["url"], key, "list_jobs", {})
    assert "jobs" in out and "access_notice" not in out


def test_revoked_key_and_kill_switch(server):
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    auth = {"Authorization": f"Bearer {key}", "Accept": "application/json, text/event-stream"}
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
    with httpx.Client() as h:
        assert h.post(server["url"], json=body, headers=auth).status_code == 200
        security.set_kill_switch(True)
        assert h.post(server["url"], json=body, headers=auth).status_code == 503
        security.set_kill_switch(False)
        assert h.post(server["url"], json=body, headers=auth).status_code == 200
        revoke_key(key.split("_")[1])
        assert h.post(server["url"], json=body, headers=auth).status_code == 401


def test_regulations_server_same_key(server, conn):
    """ADR 0015: a second server on its own path, the same keys, only public tools."""
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    names, out = _call(server["regs"], key, "lookup_terms", {"text": "diriginte de șantier"})
    assert names == REGULATIONS_TOOLS and "error" not in out and out["trace_id"]
    with httpx.Client() as h:
        r = h.post(server["regs"], json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        assert r.status_code == 401 and "tools" not in r.text
        assert h.post(server["regs"] + "/x", json={}).status_code == 404
    rows = conn.execute("select name, status from traces order by id").fetchall()
    assert [tuple(r) for r in rows] == [("lookup_terms", "ok")]


def test_key_link_firm_and_regulations(server, conn):
    """ADR 0026: the key in the link is enough; no header."""
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    names, ok = _call(f"{server['base']}/mcp/{key}", None, "get_payment_dates", {"job": "office"})
    assert names == FIRM_TOOLS and ok["job"]["ref"] == "KWY-4"
    names, out = _call(f"{server['base']}/mcp/{key}/regulations", None, "lookup_terms", {"text": "diriginte"})
    assert names == REGULATIONS_TOOLS and "error" not in out


def test_header_key_on_plain_path(server):
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    names, _ = _call(f"{server['base']}/mcp", key, "list_jobs", {})
    assert names == FIRM_TOOLS
    names, _ = _call(f"{server['base']}/mcp/regulations", key, "lookup_terms", {"text": "diriginte"})
    assert names == REGULATIONS_TOOLS


def test_bad_or_revoked_link_looks_like_not_found(server):
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))
    good = {"Authorization": f"Bearer {key}", "Accept": "application/json, text/event-stream"}
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
    with httpx.Client() as h:
        # a wrong key in the link fails even with a good header: the link wins
        r = h.post(f"{server['base']}/mcp/bl_deadbeef_wrong", json=body, headers=good)
        assert r.status_code == 404 and "tools" not in r.text
        revoke_key(key.split("_")[1])
        assert h.post(f"{server['base']}/mcp/{key}", json=body).status_code == 404
        assert h.post(f"{server['base']}/mcp/{key}", json=body).status_code == 404  # 3rd failure
        assert h.post(f"{server['base']}/mcp/{key}", json=body).status_code == 403  # now this IP is blocked


def test_resolve_paths():
    from builders_api.mcp_server.gateway import resolve
    secret = "old-secret-0123456789"
    assert resolve("/mcp/", secret) == ("/mcp", None)
    assert resolve("/mcp/regulations", secret) == ("/mcp/regulations", None)
    assert resolve(f"/mcp/{secret}/regulations", secret) == ("/mcp/regulations", None)
    assert resolve("/mcp/bl_ab12_xyz", None) == ("/mcp", "bl_ab12_xyz")
    assert resolve("/mcp/bl_ab12_xyz/regulations/", None) == ("/mcp/regulations", "bl_ab12_xyz")
    assert resolve("/mcp/guess", secret) is None and resolve(f"/mcp/{secret}", None) is None
    assert resolve("/mcp/bl_a_b/other", None) is None and resolve("/admin", None) is None


def test_show_today_opens_a_card(server, conn):
    """MCP Apps: show_today points at a ui:// resource that the server serves as an mcp-app page."""
    key = create_key("oakline", "test", dt.date.today() + dt.timedelta(days=60))

    async def run():
        from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client
        async with create_mcp_http_client(headers={"Authorization": f"Bearer {key}"}) as client:
            async with mcp.Client(streamable_http_client(server["url"], http_client=client)) as c:
                tool = next(t for t in (await c.list_tools()).tools if t.name == "show_today")
                uri = tool.meta["ui"]["resourceUri"]
                page = await c.read_resource(uri)
                return uri, page, _payload(await c.call_tool("show_today", {}))

    uri, page, out = anyio.run(run)
    assert uri == "ui://builders/today.html"
    assert page.contents[0].mime_type == "text/html;profile=mcp-app"
    assert "ui/initialize" in page.contents[0].text
    assert {j["ref"] for j in out["jobs"]} == {"ELM-22", "KWY-4", "RIV-12"}


def test_each_firm_gets_its_client_file(server, conn):
    """One client file per firm (versions/server/client_<slug>.vN.md), sent with the instructions by key."""
    def instructions(slug: str) -> str:
        key = create_key(slug, "test", dt.date.today() + dt.timedelta(days=60))
        body = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                           "clientInfo": {"name": "t", "version": "1"}}}
        headers = {"Authorization": f"Bearer {key}", "Accept": "application/json, text/event-stream"}
        with httpx.Client() as h:
            r = h.post(server["url"], json=body, headers=headers)
        assert r.status_code == 200
        return r.json()["result"]["instructions"]

    oak = instructions("oakline")
    assert "Cite every fact" in oak and "Tools the firm uses" in oak
    other = instructions("evals")  # a firm with no client file: shared rules only
    assert "Cite every fact" in other and "Tools the firm uses" not in other
