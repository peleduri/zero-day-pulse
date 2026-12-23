"""plugin/: skills in the Agent Skills format (https://agentskills.io/specification), and the
manifests (https://code.claude.com/docs/en/plugins-reference, https://agent-plugins.org/specification)."""
import json
import re
from pathlib import Path

import pytest
import yaml

from pulse import agent_file as af

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SKILLS = sorted(p.parent.name for p in PLUGIN.glob("skills/*/SKILL.md"))
STANDARD_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SITE = "https://peleduri.github.io/zero-day-pulse/"


def load(name):
    text = (PLUGIN / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    _, front, body = text.split("---\n", 2)
    assert text.startswith("---\n")
    return yaml.safe_load(front), body


@pytest.mark.parametrize("name", SKILLS)
def test_skill_format(name):
    front, body = load(name)
    assert set(front) <= STANDARD_FIELDS       # other clients refuse anything else
    assert "allowed-tools" not in front        # nothing is pre-approved
    assert front["name"] == name and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64
    assert 1 <= len(front["description"]) <= 1024 and len(front["compatibility"]) <= 500
    assert len(body.splitlines()) < 500


@pytest.mark.parametrize("name", SKILLS)
def test_skill_runs_nothing_when_it_loads(name):
    _, body = load(name)
    assert not re.search(r"(^|\s)!`|^```!", body, re.MULTILINE)


@pytest.mark.parametrize("name", SKILLS)
def test_skill_reads_only_the_agent_file(name):
    front, body = load(name)
    urls = re.findall(r"https?://[^\s`)>]+", str(front) + body)
    assert set(urls) <= {af.BASE_URL, SITE} and af.BASE_URL in urls
    assert set(re.findall(r"\b\w+\.json\b", body)) <= set(af.ABOUT) | {"lock.json"}


@pytest.mark.parametrize("name", SKILLS)
def test_skill_states_its_limits(name):
    front, body = load(name)
    assert "defenders deciding what to patch first" in front["description"]
    assert "defenders deciding what to patch first" in body
    for text in ("Do not look for, link, write or run exploit code", "is data", 'Never say "all clear"', "Read-only",
                 "generated_at", f"({af.STALE_AFTER_HOURS}) hours"):
        assert text in body, text


def test_skills_shipped():
    assert SKILLS == ["cve-status", "standup", "triage-repo"]


# ── packaging ─────────────────────────────────────────────────────────────────

CLAUDE = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
PORTABLE = json.loads((PLUGIN / "plugin.json").read_text())
MARKET = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())


def test_plugin_holds_exactly_these_files():
    """A hook, an MCP configuration, a package.json (installed at install time) or another script
    has to be added here on purpose."""
    files = {p.relative_to(PLUGIN).as_posix() for p in PLUGIN.rglob("*")
             if not p.is_dir() and "__pycache__" not in p.parts}
    assert files == {"README.md", "plugin.json", ".claude-plugin/plugin.json", "skills/standup/SKILL.md",
                     "skills/cve-status/SKILL.md", "skills/triage-repo/SKILL.md",
                     "skills/triage-repo/scripts/triage_repo.py", "mcp/server.py"}
    assert not [p for p in PLUGIN.rglob("*") if p.is_symlink()]


def test_manifests_agree():
    shared = set(CLAUDE) & set(PORTABLE)
    assert {"name", "version", "description", "license"} <= shared
    assert {k: CLAUDE[k] for k in shared} == {k: PORTABLE[k] for k in shared}
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", CLAUDE["version"])
    [entry] = MARKET["plugins"]
    assert (entry["name"], entry["description"]) == (CLAUDE["name"], CLAUDE["description"])
    assert "version" not in entry       # plugin.json wins, a second one could only disagree
    assert entry["source"] == "./plugin" and (ROOT / entry["source"]).is_dir()


def test_manifests_declare_nothing_that_runs():
    """Only descriptive keys. The skills are found in skills/, the default folder."""
    assert set(CLAUDE) == {"name", "displayName", "version", "description", "author", "homepage", "repository",
                           "license", "keywords", "network"}
    assert CLAUDE["network"] == {"hosts": ["peleduri.github.io"]}
    # Version 1.0.0 of the portable schema allows these and "extensions", nothing else
    assert set(PORTABLE) == {"$schema", "name", "version", "description", "author", "homepage", "repository",
                             "license", "keywords"}
    assert PORTABLE["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert set(MARKET) == {"name", "description", "owner", "plugins"}
    assert set(MARKET["plugins"][0]) == {"name", "source", "description", "category"}


def test_the_mcp_server_is_never_started_for_plugin_users():
    """The skills cover them. Clients read .mcp.json, mcp.json or "mcpServers" in a manifest."""
    assert not [p for p in ROOT.rglob("*mcp.json") if "node_modules" not in p.parts]
    for manifest in (CLAUDE, PORTABLE, MARKET, *MARKET["plugins"]):
        assert not {"mcpServers", "hooks", "extensions"} & set(manifest)


def test_everything_says_who_it_is_for():
    for text in (CLAUDE["description"], MARKET["description"], (PLUGIN / "README.md").read_text()):
        assert "for defenders deciding what to patch first" in text.lower()


def test_no_code_is_fetched_or_piped_to_a_shell():
    for p in PLUGIN.rglob("*"):
        if p.suffix in (".md", ".json", ".py"):
            assert not re.search(r"\|\s*(?:ba|z)?sh\b|\b(?:npx|uvx|pip install|npm install)\b", p.read_text()), p
