"""plugin/: skills in the Agent Skills format (https://agentskills.io/specification)."""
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
