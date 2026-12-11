"""Specification and manifest compliance tests (agentskills.io + Agent Plugins 1.0)."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.categories import (
    ALLOWED_CATEGORIES,
    ALLOWED_LANGUAGES,
    ALLOWED_MATURITY,
    ALLOWED_STATUS,
)
from tests._meta.conftest import (
    REPO_ROOT,
    discover_skill_dirs,
    read_pyproject_version,
    split_frontmatter,
)

KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
YEAR_MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
REQUIRED_METADATA_KEYS = (
    "category",
    "language",
    "tags",
    "author",
    "version",
    "maturity",
    "status",
    "last_verified",
)


def _find_skills_ref_executable() -> str:
    """Locate the skills-ref CLI executable inside the active Python environment."""
    exe_dir = Path(sys.executable).resolve().parent
    for candidate_name in ("skills-ref.exe", "skills-ref"):
        candidate = exe_dir / candidate_name
        if candidate.is_file():
            return str(candidate)
    found = shutil.which("skills-ref")
    if found:
        return found
    raise AssertionError(
        "skills-ref CLI not found in current environment. Run `uv sync` first."
    )


def test_skill_directories_exist() -> None:
    """Ensure skills/ directory exists and contains at least one skill."""
    dirs = discover_skill_dirs()
    assert dirs, "Expected at least one skill directory under skills/"


def test_manifests_and_version_sync() -> None:
    """Verify plugin.json, .claude-plugin/plugin.json, and marketplace.json consistency."""
    expected_version = read_pyproject_version()

    root_manifest = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    assert root_manifest["name"] == "bkt-ai-skills"
    assert root_manifest["version"] == expected_version
    assert root_manifest["skills"] == "./skills"
    assert root_manifest["$schema"].startswith("https://agent-plugins.org/")

    claude_manifest = json.loads(
        (REPO_ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    assert claude_manifest["name"] == "bkt-ai-skills"
    assert claude_manifest["version"] == expected_version
    assert claude_manifest["skills"] == "./skills"

    marketplace_path = REPO_ROOT / ".claude-plugin" / "marketplace.json"
    assert marketplace_path.is_file(), "Run scripts/build_catalog.py to generate marketplace.json"
    marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
    assert marketplace["metadata"]["version"] == expected_version
    assert marketplace["plugins"], "marketplace.json must define at least one plugin bundle"

    for plugin in marketplace["plugins"]:
        assert plugin.get("strict") is False
        for rel_skill in plugin.get("skills", []):
            skill_dir = (REPO_ROOT / rel_skill).resolve()
            assert (skill_dir / "SKILL.md").is_file(), f"Broken marketplace skill path: {rel_skill}"


@pytest.mark.parametrize("skill_dir", discover_skill_dirs(), ids=lambda p: p.name)
def test_skill_frontmatter_and_schema(skill_dir: Path) -> None:
    """Validate skill naming, required frontmatter fields, and strict string metadata."""
    dir_name = skill_dir.name
    assert len(dir_name) <= 64
    assert KEBAB_RE.match(dir_name), f"Skill folder '{dir_name}' must be lowercase kebab-case"

    skill_md = skill_dir / "SKILL.md"
    assert skill_md.is_file(), f"Missing SKILL.md in {skill_dir}"

    fm, _ = split_frontmatter(skill_md)
    assert fm.get("name") == dir_name, f"Frontmatter name must match folder '{dir_name}'"

    description = fm.get("description")
    assert isinstance(description, str) and description.strip(), "description must be non-empty"
    assert len(description) <= 1024, "description must be <= 1024 characters"

    license_val = fm.get("license")
    assert isinstance(license_val, str) and license_val.strip(), (
        "license must be a non-empty string"
    )

    meta = fm.get("metadata")
    assert isinstance(meta, dict), "metadata must be a YAML mapping"

    for key, val in meta.items():
        assert isinstance(key, str), f"metadata key {key!r} must be str"
        assert isinstance(val, str), (
            f"metadata.{key} must be a string (got {type(val).__name__}); "
            "skills-ref rejects lists/numbers/booleans"
        )

    for req_key in REQUIRED_METADATA_KEYS:
        assert req_key in meta and meta[req_key].strip(), f"Missing metadata.{req_key}"

    assert meta["category"] in ALLOWED_CATEGORIES, f"Invalid category: {meta['category']}"
    assert meta["language"] in ALLOWED_LANGUAGES, f"Invalid language: {meta['language']}"
    assert meta["maturity"] in ALLOWED_MATURITY, f"Invalid maturity: {meta['maturity']}"
    assert meta["status"] in ALLOWED_STATUS, f"Invalid status: {meta['status']}"
    assert SEMVER_RE.match(meta["version"]), f"Invalid semver version: {meta['version']}"
    assert YEAR_MONTH_RE.match(meta["last_verified"]), (
        f"last_verified must be YYYY-MM: {meta['last_verified']}"
    )

    tags = [t.strip() for t in meta["tags"].split(",") if t.strip()]
    assert 1 <= len(tags) <= 8, f"Expected 1..8 tags, got {len(tags)}"
    for tag in tags:
        assert KEBAB_RE.match(tag), f"Tag '{tag}' must be lowercase kebab-case"


@pytest.mark.parametrize("skill_dir", discover_skill_dirs(), ids=lambda p: p.name)
def test_skills_ref_cli_validation(skill_dir: Path) -> None:
    """Run official agentskills.io skills-ref validator on every skill."""
    exe = _find_skills_ref_executable()
    result = subprocess.run(
        [exe, "validate", str(skill_dir)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, (
        f"skills-ref validate failed for {skill_dir.name}:\n"
        f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    )
