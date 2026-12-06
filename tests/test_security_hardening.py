"""Security hardening checks (ADR 0025): pepper required, deploy files keep their least-privilege shape."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from builders_api import security

ROOT = Path(__file__).resolve().parent.parent


def test_empty_pepper_fails(monkeypatch):
    monkeypatch.setenv("API_KEY_PEPPER", "")
    with pytest.raises(security.PepperMissingError):
        security.check_pepper()
    with pytest.raises(security.PepperMissingError):
        security.hash_key("bl_abcd_secret")


def test_pepper_set_hashes(monkeypatch):
    monkeypatch.setenv("API_KEY_PEPPER", "p1")
    first = security.hash_key("bl_abcd_secret")
    monkeypatch.setenv("API_KEY_PEPPER", "p2")
    assert security.hash_key("bl_abcd_secret") != first


def _compose() -> dict:
    return yaml.safe_load((ROOT / "deploy/compose.yaml").read_text())


def test_app_has_no_owner_password():
    services = _compose()["services"]
    app_env = services["app"]["environment"]
    assert "MIGRATE_DATABASE_URL" not in app_env
    assert all("POSTGRES_PASSWORD" not in str(v) for v in app_env.values())
    assert "builders_owner" in services["migrate"]["environment"]["MIGRATE_DATABASE_URL"]
    assert services["migrate"]["profiles"] == ["tools"]


def test_scripts_migrate_with_migrate_service():
    for name in ("upgrade.sh", "demo-reset.sh"):
        text = (ROOT / "deploy/scripts" / name).read_text()
        assert "run --rm --no-deps migrate python -m builders_api.db.migrate" in text
        assert "app python -m builders_api.db.migrate" not in text


class _CfnLoader(yaml.SafeLoader):
    pass


def _any_tag(loader, suffix, node):
    if isinstance(node, yaml.ScalarNode):
        return {suffix: loader.construct_scalar(node)}
    if isinstance(node, yaml.SequenceNode):
        return {suffix: loader.construct_sequence(node, deep=True)}
    return {suffix: loader.construct_mapping(node, deep=True)}


_CfnLoader.add_multi_constructor("!", _any_tag)


def _template() -> dict:
    return yaml.load((ROOT / "deploy/cloudformation/server.yaml").read_text(), Loader=_CfnLoader)


# Phase 1 (ADR 0025): ServerRole keeps broad rights and hop limit 2 until planning-harvest moves (S168).
# The last commit on the security branch tightens these tests with the phase 2 template.
def test_every_role_but_server_has_the_boundary():
    res = _template()["Resources"]
    roles = [k for k, v in res.items() if v["Type"] == "AWS::IAM::Role"]
    assert roles
    for name in roles:
        if name == "ServerRole":
            continue
        assert res[name]["Properties"].get("PermissionsBoundary") == {"Ref": "PermissionsBoundary"}, name
    assert res["PermissionsBoundary"]["DeletionPolicy"] == "Retain"
    assert res["Server"]["Properties"]["MetadataOptions"]["HttpPutResponseHopLimit"] in (1, 2)
    assert "github_token" not in json.dumps(res["Server"]["Properties"]["UserData"])


def test_server_role_denies_customer_keys():
    stmts = _template()["Resources"]["ServerRole"]["Properties"]["Policies"][0]["PolicyDocument"]["Statement"]
    denied = [r["Sub"] for st in stmts if st["Effect"] == "Deny" for r in _list(st["Resource"])]
    assert any("admin/handover" in r for r in denied)
    assert any("${Environment}/handover" in r for r in denied)


def _list(x):
    return x if isinstance(x, list) else [x]


def test_deployer_cannot_escalate():
    stmts = json.loads((ROOT / "deploy/iam/deployer-policy.json").read_text())["Statement"]
    for st in stmts:
        actions = _list(st["Action"])
        assert "ec2:*" not in actions
        if st["Effect"] == "Allow" and {"iam:CreateRole", "iam:PutRolePolicy", "iam:AttachRolePolicy"} & set(actions):
            assert "iam:PermissionsBoundary" in json.dumps(st.get("Condition", {})), st["Sid"]
        if st["Effect"] == "Allow" and "iam:PassRole" in actions:
            assert "iam:PassedToService" in json.dumps(st["Condition"])
        if st["Effect"] == "Allow" and {"ssm:SendCommand", "ssm:StartSession"} & set(actions):
            assert st["Resource"] != "*", st["Sid"]
    denied = {a for st in stmts if st["Effect"] == "Deny" for a in _list(st["Action"])}
    assert {"iam:CreatePolicyVersion", "iam:DeletePolicy", "iam:DeleteRolePermissionsBoundary"} <= denied


def test_actions_pinned_to_commit_sha():
    import re

    for wf in (ROOT / ".github/workflows").glob("*.yml"):
        for line in wf.read_text().splitlines():
            m = re.search(r"uses:\s*([^\s#]+)", line)
            if m and not m.group(1).startswith("./"):
                assert re.search(r"@[0-9a-f]{40}$", m.group(1)), f"{wf.name}: {line.strip()}"


def test_today_card_checks_message_source():
    html = (ROOT / "system/api/builders_api/mcp_server/ui/today.html").read_text()
    assert "ev.source!==window.parent" in html


def test_body_limits_only_upload_route_is_large():
    """ADR 0027: 64MB only on planning-harvest's upload route; 256KB everywhere else."""
    text = (ROOT / "deploy/Caddyfile").read_text()
    assert text.count("max_size 64MB") == 1
    assert "@upload path /upload/*" in text
    assert text.count("max_size 256KB") == 2


def test_upgrade_restarts_caddy_when_caddyfile_changes():
    text = (ROOT / "deploy/scripts/upgrade.sh").read_text()
    assert '-- deploy/Caddyfile' in text and "dc restart caddy" in text
