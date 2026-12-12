"""Allowlist-based PR scope guard for pull_request CI checks."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

ALLOWED_SKILL_ROOTS = ("skills", "tests", "evals")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---(?:\n|$)", re.DOTALL)
MATURITY_RE = re.compile(
    r"""(?:^|[{,])\s*["']?maturity["']?\s*:\s*["']?([^"'\s},#]+)["']?""",
    re.MULTILINE,
)


def _is_catalog_sync_path(path: str) -> bool:
    """Return True only for deterministic files produced by build_catalog.py."""
    if path in {"README.md", ".claude-plugin/marketplace.json"}:
        return True
    parts = path.split("/")
    return (
        len(parts) == 2
        and parts[0] == "catalog"
        and parts[1].endswith(".md")
        and len(parts[1]) > 3
    )


def _is_skill_md_path(path: str) -> bool:
    """Return True when path points to a skill's SKILL.md."""
    parts = path.split("/")
    return len(parts) >= 3 and parts[0] == "skills" and parts[-1] == "SKILL.md"


def _extract_frontmatter_maturity(content: str | None) -> str | None:
    """Extract metadata.maturity value from leading YAML frontmatter using stdlib only."""
    if content is None:
        return None
    normalized = content.lstrip("\ufeff").replace("\r\n", "\n")
    fm_match = FRONTMATTER_RE.match(normalized)
    if not fm_match:
        return None
    matches = [m.strip() for m in MATURITY_RE.findall(fm_match.group(1)) if m.strip()]
    if not matches:
        return None
    if "verified" in matches:
        return "verified"
    return matches[-1]


def evaluate_pr_scope(
    changed_files: list[str],
    labels: set[str],
    is_fork: bool,
    skill_md_versions: dict[str, tuple[str | None, str | None]] | None = None,
) -> tuple[bool, list[str]]:
    """Verify PR changed paths obey allowlist, bot-PR, single-skill, and verified gates."""
    errors: list[str] = []
    normalized_paths = [raw.strip().replace("\\", "/") for raw in changed_files if raw.strip()]

    if "catalog-sync" in labels and is_fork:
        errors.append("'catalog-sync' label is not permitted on fork PRs.")

    if not is_fork and "catalog-sync" in labels and "maintainer-core" not in labels:
        disallowed_bot_paths = [p for p in normalized_paths if not _is_catalog_sync_path(p)]
        if disallowed_bot_paths:
            errors.append(
                "'catalog-sync' PRs may only modify README.md, catalog/*.md, and "
                f".claude-plugin/marketplace.json: {disallowed_bot_paths}"
            )
    else:
        non_allowlisted: list[str] = []
        touched_skills: set[str] = set()

        for path in normalized_paths:
            parts = path.split("/")
            root = parts[0]

            if root in ALLOWED_SKILL_ROOTS and len(parts) >= 3:
                skill_name = parts[1]
                if root == "tests" and skill_name == "_meta":
                    non_allowlisted.append(path)
                else:
                    touched_skills.add(skill_name)
            else:
                non_allowlisted.append(path)

        if non_allowlisted:
            if is_fork or "maintainer-core" not in labels:
                errors.append(
                    "Protected or non-allowlisted paths modified without maintainer authorization "
                    f"('maintainer-core' label on non-fork PR): {non_allowlisted}"
                )

        if len(touched_skills) > 1 and "multi-skill-ok" not in labels:
            errors.append(
                "A PR may modify at most 1 skill across skills/, tests/, and evals/ "
                f"(unless labeled 'multi-skill-ok'): {sorted(touched_skills)}"
            )

    if skill_md_versions:
        unauthorized_verified: list[str] = []
        for raw_path, (base_text, head_text) in skill_md_versions.items():
            path = raw_path.strip().replace("\\", "/")
            if not _is_skill_md_path(path):
                continue
            base_maturity = _extract_frontmatter_maturity(base_text)
            head_maturity = _extract_frontmatter_maturity(head_text)
            if head_maturity == "verified" and base_maturity != "verified":
                if is_fork or "maintainer-core" not in labels:
                    unauthorized_verified.append(path)
        if unauthorized_verified:
            errors.append(
                "Setting maturity: 'verified' requires 'maintainer-core' label on a non-fork PR: "
                f"{sorted(unauthorized_verified)}"
            )

    return not errors, errors


def _git_changed_files(base_ref: str) -> list[str]:
    """Fetch base_ref and return changed file paths relative to repo root without rename hiding."""
    subprocess.run(["git", "fetch", "origin", base_ref], check=True)
    out = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", f"origin/{base_ref}...HEAD"],
        text=True,
        encoding="utf-8",
    )
    return [line.strip() for line in out.splitlines() if line.strip()]


def _git_show_optional(ref: str, path: str) -> str | None:
    """Read file content at a git ref, returning None if the path does not exist there."""
    res = subprocess.run(
        ["git", "show", f"{ref}:{path}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode != 0:
        return None
    return res.stdout


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PR changed files against allowlist.")
    parser.add_argument("--base-ref", default=os.environ.get("BASE_REF", "main"))
    parser.add_argument("--labels", default=os.environ.get("LABELS", ""))
    parser.add_argument(
        "--is-fork",
        default=os.environ.get("IS_FORK", "false"),
        help="Whether PR originates from a fork ('true' or 'false').",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        default=None,
        help="Explicit changed files list (for local testing instead of git diff).",
    )
    args = parser.parse_args()

    labels = {lbl.strip() for lbl in args.labels.split(",") if lbl.strip()}
    is_fork = str(args.is_fork).strip().lower() == "true"
    changed_files = args.files if args.files is not None else _git_changed_files(args.base_ref)

    skill_md_versions: dict[str, tuple[str | None, str | None]] | None = None
    if args.files is None:
        skill_md_versions = {}
        for raw_path in changed_files:
            norm_path = raw_path.strip().replace("\\", "/")
            if _is_skill_md_path(norm_path):
                skill_md_versions[norm_path] = (
                    _git_show_optional(f"origin/{args.base_ref}", norm_path),
                    _git_show_optional("HEAD", norm_path),
                )

    print("Changed files:", changed_files)
    ok, errors = evaluate_pr_scope(
        changed_files,
        labels,
        is_fork,
        skill_md_versions=skill_md_versions,
    )
    if not ok:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("Allowlist scope check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
