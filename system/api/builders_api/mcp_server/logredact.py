"""Keep secrets in MCP links out of the logs.

Request lines from uvicorn include the full path. A link holds either a firm's API key
(/mcp/bl_..., ADR 0026) or the old shared secret (MCP_PATH_SECRET). Logs are shipped to CloudWatch
(deploy/compose.aws.yaml), so every log record is masked before it is written: a key becomes "<key>",
the old secret "<path-secret>".
"""

from __future__ import annotations

import copy
import logging
import os
import re

MASK = "<path-secret>"
KEY_MASK = "<key>"
_KEY = re.compile(r"bl_[0-9a-f]+_[A-Za-z0-9_-]+")


def _mask(text: str, secret: str) -> str:
    text = _KEY.sub(KEY_MASK, text)
    return text.replace(secret, MASK) if secret else text


class RedactSecret(logging.Filter):
    def __init__(self, name: str = ""):
        super().__init__(name)
        self.secret = os.environ.get("MCP_PATH_SECRET", "").strip()

    def filter(self, record: logging.LogRecord) -> bool:
        # Mask inside the arguments and keep them: uvicorn's access formatter reads record.args.
        if isinstance(record.args, tuple):
            record.args = tuple(_mask(a, self.secret) if isinstance(a, str) else a for a in record.args)
        elif isinstance(record.args, dict):
            record.args = {k: _mask(v, self.secret) if isinstance(v, str) else v for k, v in record.args.items()}
        if isinstance(record.msg, str):
            record.msg = _mask(record.msg, self.secret)
        return True


def uvicorn_log_config() -> dict:
    """uvicorn's own logging config, with the filter on its handlers."""
    from uvicorn.config import LOGGING_CONFIG

    cfg = copy.deepcopy(LOGGING_CONFIG)
    cfg.setdefault("filters", {})["redact"] = {"()": "builders_api.mcp_server.logredact.RedactSecret"}
    for handler in cfg["handlers"].values():
        handler.setdefault("filters", []).append("redact")
    return cfg


def install_on_root() -> None:
    """Mask records from the app's own loggers too (they go through the root handler)."""
    for handler in logging.getLogger().handlers:
        handler.addFilter(RedactSecret())
