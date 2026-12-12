"""Tests for allowlist-based PR scope guard (scripts/check_pr_scope.py)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from scripts import check_pr_scope
from scripts.check_pr_scope import evaluate_pr_scope


def _git(cwd: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout.strip()


def _setup_git_repo_with_origin(tmp_path: Path, initial_files: dict[str, str]) -> Path:
    """Create a local git repo with refs/remotes/origin/main at the initial commit."""
    work = tmp_path / "work"
    work.mkdir()
    _git(work, "init", "-b", "main")
    _git(work, "config", "user.email", "test@example.com")
    _git(work, "config", "user.name", "Test User")

    for rel_path, content in initial_files.items():
        target = work / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")

    _git(work, "add", ".")
    _git(work, "commit", "-m", "init main")
    _git(work, "update-ref", "refs/remotes/origin/main", "HEAD")
    return work


def _bypass_git_fetch(monkeypatch: pytest.MonkeyPatch) -> None:
    """Skip network/remote git fetch in offline tests while keeping real git diff/show."""
    real_run = subprocess.run

    def _wrapped_run(cmd: list[str], *args: object, **kwargs: object):
        if list(cmd[:2]) == ["git", "fetch"]:
            return subprocess.CompletedProcess(cmd, 0, "", "")
        return real_run(cmd, *args, **kwargs)

    monkeypatch.setattr(check_pr_scope.subprocess, "run", _wrapped_run)


def test_allows_single_skill_paths() -> None:
    """Allow external PR touching one skill plus its matching tests/ and evals/."""
    ok, errors = evaluate_pr_scope(
        changed_files=[
            "skills/my-skill/SKILL.md",
            "skills/my-skill/references/guide.md",
            "tests/my-skill/test_helper.py",
            "evals/my-skill/cases.yaml",
        ],
        labels=set(),
        is_fork=True,
    )
    assert ok and not errors


def test_blocks_unlisted_core_and_harness_paths() -> None:
    """Reject external PRs modifying pytest hooks, locks, manifest, templates, or docs."""
    protected_samples = [
        "tests/conftest.py",
        "tests/__init__.py",
        "uv.lock",
        ".claude-plugin/marketplace.json",
        "template/skill-template/SKILL.md",
        "SECURITY.md",
        "CONTRIBUTING.md",
        ".python-version",
        ".github/workflows/validate-pr.yml",
        "README.md",
        "catalog/data-science.md",
    ]
    for path in protected_samples:
        ok, errors = evaluate_pr_scope(changed_files=[path], labels=set(), is_fork=True)
        assert not ok and errors, f"Expected allowlist guard to block: {path}"


def test_blocks_mismatched_skill_and_test_folders() -> None:
    """Reject PR modifying skills/foo while editing tests/bar or multiple skills."""
    ok_mismatch, _ = evaluate_pr_scope(
        changed_files=["skills/foo/SKILL.md", "tests/bar/test_bar.py"],
        labels=set(),
        is_fork=True,
    )
    assert not ok_mismatch

    ok_multi, _ = evaluate_pr_scope(
        changed_files=["skills/foo/SKILL.md", "skills/bar/SKILL.md"],
        labels=set(),
        is_fork=True,
    )
    assert not ok_multi


def test_allows_multi_skill_with_label_but_still_blocks_core() -> None:
    """Allow multiple skills with multi-skill-ok, while core paths stay blocked."""
    ok_skills, errors = evaluate_pr_scope(
        changed_files=["skills/foo/SKILL.md", "skills/bar/SKILL.md", "evals/bar/cases.yaml"],
        labels={"multi-skill-ok"},
        is_fork=True,
    )
    assert ok_skills and not errors

    ok_sneaky, _ = evaluate_pr_scope(
        changed_files=["skills/foo/SKILL.md", "tests/conftest.py"],
        labels={"multi-skill-ok"},
        is_fork=True,
    )
    assert not ok_sneaky


def test_allows_core_changes_for_non_fork_with_maintainer_core_label() -> None:
    """Allow core path changes only on non-fork PRs with maintainer-core label."""
    ok_fork_blocked, _ = evaluate_pr_scope(
        changed_files=[".github/workflows/validate-pr.yml"],
        labels={"maintainer-core"},
        is_fork=True,
    )
    assert not ok_fork_blocked

    ok_maintainer, errors = evaluate_pr_scope(
        changed_files=[".github/workflows/validate-pr.yml", "scripts/check_pr_scope.py"],
        labels={"maintainer-core"},
        is_fork=False,
    )
    assert ok_maintainer and not errors


def test_rename_from_protected_path_detected_by_git_diff(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Detect git mv from protected tests/_meta/ into skills/*/scripts/ (--no-renames)."""
    work = _setup_git_repo_with_origin(
        tmp_path,
        {
            "tests/_meta/x.py": "\n".join(
                [
                    "def protected_helper() -> int:",
                    "    value = 40",
                    "    return value + 2",
                    "",
                ]
            ),
            "skills/foo/SKILL.md": "---\nname: foo\n---\n",
        },
    )
    _git(work, "checkout", "-b", "feat/sneaky-rename")
    (work / "skills" / "foo" / "scripts").mkdir(parents=True, exist_ok=True)
    _git(work, "mv", "tests/_meta/x.py", "skills/foo/scripts/x.py")
    _git(work, "commit", "-m", "move protected file into skill scripts")

    monkeypatch.chdir(work)
    _bypass_git_fetch(monkeypatch)
    changed = check_pr_scope._git_changed_files("main")
    assert "tests/_meta/x.py" in changed
    assert "skills/foo/scripts/x.py" in changed

    monkeypatch.setattr(
        sys,
        "argv",
        ["check_pr_scope.py", "--base-ref", "main", "--labels", "", "--is-fork", "true"],
    )
    assert check_pr_scope.main() == 1


def test_catalog_sync_bot_pr_scope_rules() -> None:
    """Allow catalog-sync on non-fork PRs ONLY for generated catalog/README/marketplace."""
    ok_generated, errors = evaluate_pr_scope(
        changed_files=[
            "README.md",
            "catalog/data-science.md",
            "catalog/other.md",
            ".claude-plugin/marketplace.json",
        ],
        labels={"catalog-sync"},
        is_fork=False,
    )
    assert ok_generated and not errors

    for bad_files in (
        ["README.md", "scripts/build_catalog.py"],
        ["README.md", "skills/foo/SKILL.md"],
        ["catalog/nested/extra.md"],
        [".claude-plugin/plugin.json"],
    ):
        ok_bad, bad_errors = evaluate_pr_scope(
            changed_files=bad_files,
            labels={"catalog-sync"},
            is_fork=False,
        )
        assert not ok_bad and bad_errors, f"Expected catalog-sync to reject {bad_files}"

    ok_fork, fork_errors = evaluate_pr_scope(
        changed_files=[
            "README.md",
            "catalog/data-science.md",
            ".claude-plugin/marketplace.json",
        ],
        labels={"catalog-sync"},
        is_fork=True,
    )
    assert not ok_fork and fork_errors


def test_verified_maturity_gate_against_base_ref(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Block adding maturity: verified in SKILL.md unless non-fork with maintainer-core."""
    skill_community = (
        "---\n"
        "name: foo\n"
        "metadata:\n"
        '  maturity: "community"\n'
        "---\n\n# Foo\n"
    )
    skill_verified = (
        "---\n"
        "name: foo\n"
        "metadata:\n"
        '  maturity: "verified"\n'
        "---\n\n# Foo\n"
    )
    skill_already_verified = (
        "---\n"
        "name: bar\n"
        "metadata:\n"
        '  maturity: "verified"\n'
        "---\n\n# Bar\n"
    )
    work = _setup_git_repo_with_origin(
        tmp_path,
        {
            "skills/foo/SKILL.md": skill_community,
            "skills/bar/SKILL.md": skill_already_verified,
        },
    )

    # Case 1: Promoting community -> verified without maintainer-core must fail
    _git(work, "checkout", "-b", "feat/promote-foo")
    (work / "skills" / "foo" / "SKILL.md").write_text(
        skill_verified, encoding="utf-8", newline="\n"
    )
    _git(work, "add", "skills/foo/SKILL.md")
    _git(work, "commit", "-m", "promote foo to verified")

    monkeypatch.chdir(work)
    _bypass_git_fetch(monkeypatch)
    monkeypatch.setattr(
        sys,
        "argv",
        ["check_pr_scope.py", "--base-ref", "main", "--labels", "", "--is-fork", "false"],
    )
    assert check_pr_scope.main() == 1

    # Case 2: Promoting with maintainer-core on a FORK PR must still fail
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "check_pr_scope.py",
            "--base-ref",
            "main",
            "--labels",
            "maintainer-core",
            "--is-fork",
            "true",
        ],
    )
    assert check_pr_scope.main() == 1

    # Case 3: Promoting with maintainer-core on a NON-FORK PR must pass
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "check_pr_scope.py",
            "--base-ref",
            "main",
            "--labels",
            "maintainer-core",
            "--is-fork",
            "false",
        ],
    )
    assert check_pr_scope.main() == 0

    # Case 4: Editing an already-verified skill (body only) without maintainer-core passes
    _git(work, "checkout", "main")
    _git(work, "checkout", "-b", "feat/typo-bar")
    (work / "skills" / "bar" / "SKILL.md").write_text(
        skill_already_verified + "\nTypo fix.\n", encoding="utf-8", newline="\n"
    )
    _git(work, "add", "skills/bar/SKILL.md")
    _git(work, "commit", "-m", "fix typo in bar")
    monkeypatch.setattr(
        sys,
        "argv",
        ["check_pr_scope.py", "--base-ref", "main", "--labels", "", "--is-fork", "true"],
    )
    assert check_pr_scope.main() == 0

    # Case 5: Brand-new skill with maturity: 'verified' without maintainer-core must fail
    _git(work, "checkout", "main")
    _git(work, "checkout", "-b", "feat/new-verified-skill")
    (work / "skills" / "baz").mkdir(parents=True)
    (work / "skills" / "baz" / "SKILL.md").write_text(
        "---\nname: baz\nmetadata:\n  maturity: 'verified'\n---\n\n# Baz\n",
        encoding="utf-8",
        newline="\n",
    )
    _git(work, "add", "skills/baz/SKILL.md")
    _git(work, "commit", "-m", "add new skill marked verified")
    monkeypatch.setattr(
        sys,
        "argv",
        ["check_pr_scope.py", "--base-ref", "main", "--labels", "", "--is-fork", "false"],
    )
    assert check_pr_scope.main() == 1


def test_verified_maturity_gate_blocks_quoted_flow_and_bom_variants() -> None:
    """Block quoted YAML keys, flow mappings, BOM prefixes, and decoy-preceded verified."""
    base_doc = "---\nname: foo\nmetadata:\n  maturity: \"community\"\n---\n"
    bypass_docs = [
        '---\nname: foo\nmetadata:\n  "maturity": "verified"\n---\n',
        "---\nname: foo\nmetadata:\n  'maturity': 'verified'\n---\n",
        '---\nname: foo\nmetadata: {category: "data-science", maturity: "verified"}\n---\n',
        '\ufeff---\nname: foo\nmetadata:\n  maturity: "verified"\n---\n',
        (
            '---\nname: foo\ndescription: |\n  maturity: "community"\n'
            'metadata:\n  maturity: "verified"\n---\n'
        ),
    ]
    for head_doc in bypass_docs:
        ok, errors = evaluate_pr_scope(
            changed_files=["skills/foo/SKILL.md"],
            labels=set(),
            is_fork=False,
            skill_md_versions={"skills/foo/SKILL.md": (base_doc, head_doc)},
        )
        assert not ok and errors, f"Bypassed verified gate with:\n{head_doc}"
