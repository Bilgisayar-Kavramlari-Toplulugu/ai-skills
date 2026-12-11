"""Quality, hygiene, link integrity, and anti-slop tests for all skills."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from scripts import build_catalog
from tests._meta.conftest import REPO_ROOT, TESTS_DIR, discover_skill_dirs, split_frontmatter

MAX_SKILL_LINES = 500
MIN_BODY_NONEMPTY_LINES = 15
JACCARD_DUPLICATE_THRESHOLD = 0.80

PLACEHOLDER_PATTERNS = (
    re.compile(r"\bTODO\s*:"),
    re.compile(r"\bFIXME\s*:"),
    re.compile(r"\bREPLACE_ME\b"),
    re.compile(r"<skill-name>"),
    re.compile(r"\byour-github-handle\b"),
    re.compile(r"\byour-skill-name\b"),
)

FENCE_RE = re.compile(r"^```")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
TOKEN_RE = re.compile(r"[a-z0-9çğıöşü]+", re.IGNORECASE)

DISALLOWED_FILENAMES = {".DS_Store", "Thumbs.db"}
DISALLOWED_EXTENSIONS = {
    ".pyc",
    ".pyo",
    ".exe",
    ".dll",
    ".so",
    ".dylib",
    ".whl",
    ".zip",
    ".tar",
    ".gz",
    ".bin",
}


def check_line_count(skill_md: Path) -> list[str]:
    """Ensure SKILL.md stays within the 500-line limit and has meaningful content."""
    errors: list[str] = []
    lines = skill_md.read_text(encoding="utf-8").splitlines()
    if len(lines) > MAX_SKILL_LINES:
        errors.append(f"{skill_md}: {len(lines)} lines exceeds limit of {MAX_SKILL_LINES}")

    _, body = split_frontmatter(skill_md)
    nonempty_body = [line for line in body.splitlines() if line.strip()]
    if len(nonempty_body) < MIN_BODY_NONEMPTY_LINES:
        errors.append(
            f"{skill_md}: body has only {len(nonempty_body)} non-empty lines "
            f"(minimum {MIN_BODY_NONEMPTY_LINES})"
        )
    return errors


def check_placeholders(skill_md: Path) -> list[str]:
    """Detect unfilled template placeholders in SKILL.md."""
    text = skill_md.read_text(encoding="utf-8")
    errors: list[str] = []
    for pattern in PLACEHOLDER_PATTERNS:
        match = pattern.search(text)
        if match:
            errors.append(f"{skill_md}: unresolved placeholder '{match.group(0)}'")
    return errors


def check_local_links(skill_dir: Path) -> list[str]:
    """Verify all relative markdown links in SKILL.md resolve inside skill_dir."""
    skill_md = skill_dir / "SKILL.md"
    errors: list[str] = []
    in_fence = False
    resolved_root = skill_dir.resolve()

    for lineno, line in enumerate(skill_md.read_text(encoding="utf-8").splitlines(), start=1):
        if FENCE_RE.match(line.lstrip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        for match in MD_LINK_RE.finditer(line):
            target = match.group(1).strip()
            if (
                not target
                or target.startswith("#")
                or target.startswith("http://")
                or target.startswith("https://")
                or target.startswith("mailto:")
            ):
                continue

            clean_target = target.split("#", 1)[0]
            if not clean_target:
                continue
            resolved = (skill_dir / clean_target).resolve()
            if not resolved.is_relative_to(resolved_root):
                errors.append(
                    f"{skill_md}:{lineno}: relative link '{target}' escapes skill directory"
                )
            elif not resolved.exists():
                errors.append(f"{skill_md}:{lineno}: broken relative link '{target}'")
    return errors


def check_skill_hygiene(skill_dir: Path, tests_dir: Path = TESTS_DIR) -> list[str]:
    """Check for stray tests, caches, binaries, and missing unit tests for scripts/."""
    errors: list[str] = []
    for item in skill_dir.rglob("*"):
        if "__pycache__" in item.parts:
            errors.append(f"{item}: __pycache__ is forbidden inside skills/")
            continue
        if item.name in DISALLOWED_FILENAMES or item.suffix.lower() in DISALLOWED_EXTENSIONS:
            errors.append(f"{item}: disallowed artifact inside skills/")
        if item.is_file() and (item.name.startswith("test_") or item.name.endswith("_test.py")):
            errors.append(
                f"{item}: unit tests must live under tests/{skill_dir.name}/, not skills/"
            )

    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        py_scripts = [p for p in scripts_dir.rglob("*.py") if p.is_file()]
        if py_scripts:
            skill_tests_dir = tests_dir / skill_dir.name
            test_files = list(skill_tests_dir.glob("test_*.py")) if skill_tests_dir.is_dir() else []
            if not test_files:
                errors.append(
                    f"{skill_dir.name}: contains Python scripts under scripts/ "
                    f"but lacks tests/{skill_dir.name}/test_*.py"
                )
    return errors


def jaccard_similarity(text_a: str, text_b: str) -> float:
    """Compute token-level Jaccard similarity between two descriptions."""
    tokens_a = set(TOKEN_RE.findall(text_a.lower()))
    tokens_b = set(TOKEN_RE.findall(text_b.lower()))
    if not tokens_a or not tokens_b:
        return 0.0
    return len(tokens_a & tokens_b) / len(tokens_a | tokens_b)


@pytest.mark.parametrize("skill_dir", discover_skill_dirs(), ids=lambda p: p.name)
def test_skill_quality_and_hygiene(skill_dir: Path) -> None:
    """Validate line budget, placeholders, local links, and directory hygiene."""
    skill_md = skill_dir / "SKILL.md"
    errors = (
        check_line_count(skill_md)
        + check_placeholders(skill_md)
        + check_local_links(skill_dir)
        + check_skill_hygiene(skill_dir)
    )
    assert not errors, "\n".join(errors)


def test_no_near_duplicate_descriptions() -> None:
    """Prevent duplicate skills with nearly identical trigger descriptions."""
    descriptions: list[tuple[str, str]] = []
    for skill_dir in discover_skill_dirs():
        fm, _ = split_frontmatter(skill_dir / "SKILL.md")
        descriptions.append((skill_dir.name, str(fm.get("description", ""))))

    for idx, (name_a, desc_a) in enumerate(descriptions):
        for name_b, desc_b in descriptions[idx + 1 :]:
            sim = jaccard_similarity(desc_a, desc_b)
            assert sim < JACCARD_DUPLICATE_THRESHOLD, (
                f"Skills '{name_a}' and '{name_b}' have overly similar descriptions "
                f"(Jaccard={sim:.2f} >= {JACCARD_DUPLICATE_THRESHOLD})"
            )


def test_build_catalog_dry_run() -> None:
    """Ensure catalog/README/marketplace generation runs cleanly."""
    assert build_catalog.run(REPO_ROOT, dry_run=True) == 0


def test_negative_quality_fixtures(tmp_path: Path) -> None:
    """Verify quality checks catch oversized, placeholder, and broken-link violations."""
    bad_dir = tmp_path / "bad-skill"
    bad_dir.mkdir()
    long_lines = "\n".join(f"- step {i}" for i in range(510))
    bad_md = bad_dir / "SKILL.md"
    bad_md.write_text(
        "---\nname: bad-skill\ndescription: test\nlicense: MIT\n---\n\n"
        "TODO: fill this in\n"
        "[Broken](references/missing.md)\n"
        f"{long_lines}\n",
        encoding="utf-8",
        newline="\n",
    )

    assert check_line_count(bad_md)
    assert check_placeholders(bad_md)
    assert check_local_links(bad_dir)
