"""Evaluation cases schema, prompt-section, and maturity evidence tests."""

from __future__ import annotations

import re
from datetime import UTC, datetime
from pathlib import Path

import pytest
import yaml

from tests._meta.conftest import REPO_ROOT, discover_skill_dirs, split_frontmatter

EVALS_DIR = REPO_ROOT / "evals"
PROMPT_HEADING_RE = re.compile(
    r"^##\s+(?:Example Test Prompts|Örnek Test İstemleri)\b",
    re.MULTILINE,
)


def validate_skill_eval(
    skill_dir: Path,
    evals_dir: Path = EVALS_DIR,
    now: datetime | None = None,
) -> list[str]:
    """Validate evals/<skill>/cases.yaml, prompt-section presence, and maturity evidence."""
    errors: list[str] = []
    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    fm, body = split_frontmatter(skill_md)
    meta = fm.get("metadata", {})
    maturity = str(meta.get("maturity", "community")).strip()
    last_verified = str(meta.get("last_verified", "")).strip()

    if not PROMPT_HEADING_RE.search(body):
        errors.append(
            f"{skill_md}: missing '## Example Test Prompts' or '## Örnek Test İstemleri' section"
        )

    cases_path = evals_dir / skill_name / "cases.yaml"
    if not cases_path.is_file():
        errors.append(f"Missing eval cases file: evals/{skill_name}/cases.yaml")
        return errors

    data = yaml.safe_load(cases_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        errors.append(f"{cases_path}: YAML root must be a mapping")
        return errors

    if data.get("skill") != skill_name:
        errors.append(f"{cases_path}: 'skill' field must equal '{skill_name}'")

    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        errors.append(f"{cases_path}: 'cases' must be a non-empty list")
        return errors

    pos_count = 0
    neg_count = 0
    seen_ids: set[str] = set()
    for idx, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"{cases_path}: case[{idx}] must be a mapping")
            continue
        case_id = case.get("id")
        prompt = case.get("prompt")
        should_trigger = case.get("should_trigger")

        if not isinstance(case_id, str) or not case_id.strip():
            errors.append(f"{cases_path}: case[{idx}] missing non-empty 'id'")
        elif case_id in seen_ids:
            errors.append(f"{cases_path}: duplicate case id '{case_id}'")
        else:
            seen_ids.add(case_id)

        if not isinstance(prompt, str) or not prompt.strip():
            errors.append(f"{cases_path}: case[{idx}] missing non-empty 'prompt'")
        if not isinstance(should_trigger, bool):
            errors.append(f"{cases_path}: case[{idx}] 'should_trigger' must be boolean")
        elif should_trigger:
            pos_count += 1
        else:
            neg_count += 1

    if maturity in {"community", "verified"}:
        if pos_count < 2:
            errors.append(
                f"{cases_path}: maturity '{maturity}' requires >= 2 should_trigger: true cases"
            )
        if neg_count < 1:
            errors.append(
                f"{cases_path}: maturity '{maturity}' requires >= 1 should_trigger: false case"
            )

    if maturity == "verified":
        obs = data.get("verified_observations")
        if not isinstance(obs, list) or not obs or not all(
            isinstance(item, str) and item.strip() for item in obs
        ):
            errors.append(
                f"{cases_path}: maturity 'verified' requires non-empty 'verified_observations' list"
            )
        if re.match(r"^\d{4}-(0[1-9]|1[0-2])$", last_verified):
            ref_now = now or datetime.now(UTC)
            yr, mo = (int(x) for x in last_verified.split("-"))
            months_old = (ref_now.year - yr) * 12 + (ref_now.month - mo)
            if months_old > 12:
                errors.append(
                    f"{skill_md}: maturity 'verified' requires last_verified <= 12 months old"
                )

    return errors


@pytest.mark.parametrize("skill_dir", discover_skill_dirs(), ids=lambda p: p.name)
def test_skill_evals_and_maturity_evidence(skill_dir: Path) -> None:
    """Validate prompt section, evals YAML schema, and maturity rules for every skill."""
    errors = validate_skill_eval(skill_dir)
    assert not errors, "\n".join(errors)


def test_negative_eval_and_verified_evidence_rules(tmp_path: Path) -> None:
    """Prove missing evals, missing prompt section, and unverified 'verified' status fail."""
    skill_dir = tmp_path / "skills" / "demo-skill"
    evals_dir = tmp_path / "evals"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(
        '---\nname: demo-skill\ndescription: test\nlicense: MIT\nmetadata:\n'
        '  maturity: "verified"\n  last_verified: "2026-12"\n---\n\n# Body without prompts\n',
        encoding="utf-8",
    )

    errors_missing = validate_skill_eval(skill_dir, evals_dir=evals_dir)
    assert any("Missing eval cases file" in e for e in errors_missing)
    assert any("Example Test Prompts" in e for e in errors_missing)

    (evals_dir / "demo-skill").mkdir(parents=True)
    (evals_dir / "demo-skill" / "cases.yaml").write_text(
        "skill: demo-skill\ncases:\n"
        "  - id: p1\n    prompt: one\n    should_trigger: true\n"
        "  - id: p2\n    prompt: two\n    should_trigger: true\n"
        "  - id: n1\n    prompt: three\n    should_trigger: false\n",
        encoding="utf-8",
    )
    errors_unverified = validate_skill_eval(
        skill_dir,
        evals_dir=evals_dir,
        now=datetime(2026, 12, 12, tzinfo=UTC),
    )
    assert any("verified_observations" in e for e in errors_unverified)
