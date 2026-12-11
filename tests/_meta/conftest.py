"""Shared fixtures and helpers for repository meta-tests."""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
TESTS_DIR = REPO_ROOT / "tests"


def discover_skill_dirs(skills_dir: Path = SKILLS_DIR) -> list[Path]:
    """Return sorted immediate subdirectories under skills/."""
    if not skills_dir.exists():
        return []
    return sorted(
        (child for child in skills_dir.iterdir() if child.is_dir()),
        key=lambda p: p.name,
    )


def split_frontmatter(skill_md: Path) -> tuple[dict[str, Any], str]:
    """Parse leading YAML frontmatter and return (metadata_dict, markdown_body)."""
    raw = skill_md.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not raw.startswith("---\n"):
        raise AssertionError(f"{skill_md}: missing opening '---' frontmatter fence")

    end_idx = raw.find("\n---\n", 4)
    if end_idx == -1:
        if raw.endswith("\n---"):
            end_idx = len(raw) - 4
            body = ""
        else:
            raise AssertionError(f"{skill_md}: missing closing '---' frontmatter fence")
    else:
        body = raw[end_idx + 5 :]

    parsed = yaml.safe_load(raw[4:end_idx])
    if not isinstance(parsed, dict):
        raise AssertionError(f"{skill_md}: YAML frontmatter must be a mapping")
    return parsed, body


def read_pyproject_version(repo_root: Path = REPO_ROOT) -> str:
    """Read project.version from pyproject.toml."""
    data = tomllib.loads((repo_root / "pyproject.toml").read_text(encoding="utf-8"))
    return str(data["project"]["version"])
