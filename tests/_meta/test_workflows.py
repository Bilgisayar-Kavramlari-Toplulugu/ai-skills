"""CI workflow hardening and regression tests for .github/workflows/*.yml."""

from __future__ import annotations

import re
from typing import Any

import yaml

from tests._meta.conftest import REPO_ROOT

WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"
SHA_PIN_RE = re.compile(r"^[^@]+@[0-9a-f]{40}$")
EXPECTED_CONCURRENCY = {
    "group": "${{ github.workflow }}-${{ github.event.pull_request.number || github.ref }}",
    "cancel-in-progress": True,
}


def _load_workflow(filename: str) -> dict[str, Any]:
    path = WORKFLOWS_DIR / filename
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict), f"{filename} must parse to a YAML mapping"
    return data


def _iter_steps(workflow: dict[str, Any]) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    for job in workflow.get("jobs", {}).values():
        if isinstance(job, dict):
            for step in job.get("steps", []):
                if isinstance(step, dict):
                    steps.append(step)
    return steps


def test_workflows_use_locked_uv_sync() -> None:
    """Require uv sync --locked in validate-pr, run-skill-scripts, and update-catalog."""
    for filename in ("validate-pr.yml", "run-skill-scripts.yml", "update-catalog.yml"):
        wf = _load_workflow(filename)
        uv_sync_runs = [
            step["run"]
            for step in _iter_steps(wf)
            if isinstance(step.get("run"), str) and "uv sync" in step["run"]
        ]
        assert uv_sync_runs, f"{filename} expected at least one uv sync step"
        for cmd in uv_sync_runs:
            assert re.search(r"\buv sync --locked\b", cmd), (
                f"{filename} must use 'uv sync --locked', got: {cmd!r}"
            )


def test_pr_workflows_define_concurrency() -> None:
    """Require workflow-level concurrency cancellation on validate-pr and run-skill-scripts."""
    for filename in ("validate-pr.yml", "run-skill-scripts.yml"):
        wf = _load_workflow(filename)
        assert wf.get("concurrency") == EXPECTED_CONCURRENCY, (
            f"{filename} concurrency mismatch: {wf.get('concurrency')!r}"
        )


def test_update_catalog_warns_when_bot_token_missing() -> None:
    """Emit ::warning:: and GITHUB_STEP_SUMMARY notice when CATALOG_BOT_TOKEN is unset."""
    wf = _load_workflow("update-catalog.yml")
    warning_steps = [
        step
        for step in _iter_steps(wf)
        if "CATALOG_BOT_TOKEN" in str(step.get("env", {}))
        and isinstance(step.get("run"), str)
        and "GITHUB_STEP_SUMMARY" in step["run"]
    ]
    assert warning_steps, "update-catalog.yml must warn and write GITHUB_STEP_SUMMARY"
    run_script = warning_steps[0]["run"]
    assert "::warning::" in run_script
    assert "Bot PR check'leri tetiklenmeyecek" in run_script
    assert "exit 1" not in run_script


def test_workflows_never_reference_secrets_in_if() -> None:
    """GitHub Actions rejects secrets.* inside job/step 'if:' expressions."""
    for path in sorted(WORKFLOWS_DIR.glob("*.yml")):
        wf = yaml.safe_load(path.read_text(encoding="utf-8"))
        for job_id, job in (wf.get("jobs") or {}).items():
            if not isinstance(job, dict):
                continue
            assert "secrets." not in str(job.get("if", "")), (
                f"{path.name}: job '{job_id}' references secrets.* inside 'if:'"
            )
            for step in job.get("steps", []):
                if isinstance(step, dict):
                    assert "secrets." not in str(step.get("if", "")), (
                        f"{path.name}: step '{step.get('name')}' references secrets.* inside 'if:'"
                    )


def test_run_skill_scripts_fails_when_requested_skill_test_dir_missing() -> None:
    """Fail explicitly when skill_name is provided but tests/<skill_name> does not exist."""
    wf = _load_workflow("run-skill-scripts.yml")
    test_steps = [
        step
        for step in _iter_steps(wf)
        if isinstance(step.get("run"), str) and "SKILL_NAME" in str(step.get("env", {}))
    ]
    assert len(test_steps) == 1
    run_script = test_steps[0]["run"]
    assert '! -d "tests/$SKILL_NAME"' in run_script
    assert "exit 1" in run_script
    # Ensure we do not have the old combined condition that fell back to running all tests
    assert 'if [ -n "$SKILL_NAME" ] && [ -d "tests/$SKILL_NAME" ]' not in run_script


def test_workflow_actions_remain_sha_pinned() -> None:
    """Ensure every external GitHub Action remains pinned to a full 40-char commit SHA."""
    for path in sorted(WORKFLOWS_DIR.glob("*.yml")):
        wf = yaml.safe_load(path.read_text(encoding="utf-8"))
        for step in _iter_steps(wf):
            uses = step.get("uses")
            if uses is not None:
                assert SHA_PIN_RE.match(str(uses)), (
                    f"{path.name}: action '{uses}' is not pinned to a 40-hex commit SHA"
                )
