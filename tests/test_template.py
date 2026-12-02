"""The template's promises: connectors, instructions and the approve-first rule are present,
and nothing secret or client-specific ships in it."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_both_redavio_connectors():
    servers = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]
    urls = {s["url"] for s in servers.values()}
    assert "https://www.redavio.com/mcp" in urls
    assert "https://app.redavio.com/mcp" in urls


def test_agent_never_changes_without_approval():
    text = (ROOT / "AGENTS.md").read_text().lower()
    assert "never change an account on your own" in text
    assert "approves" in text


def test_normal_day_line_and_noise_rule():
    text = (ROOT / "AGENTS.md").read_text()
    assert "Nothing unusual." in text
    assert "noise" in text


def test_claude_md_points_at_agents_md():
    assert (ROOT / "CLAUDE.md").read_text().strip() == "@AGENTS.md"


def test_prompts_exist():
    assert (ROOT / "prompts" / "daily.md").read_text().strip()
    assert "{number}" in (ROOT / "prompts" / "approve.md").read_text()


def test_no_secrets_or_data():
    pat = re.compile(r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[bap]-|ghp_[A-Za-z0-9]{20,})")
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and p.suffix in {".md", ".json", ".sh", ".toml", ".py"}:
            assert not pat.search(p.read_text()), p
    assert not any((ROOT / "runs").glob("*.md"))
