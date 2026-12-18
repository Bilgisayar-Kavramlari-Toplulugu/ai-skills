---
name: uv-ruff-pytest-starter
description: Modern Python project scaffolding checklist using uv, pyproject.toml, src-layout, ruff, pytest, and pre-commit. Use when initializing a new Python package, CLI, or service repository or migrating away from requirements.txt and setup.py.
license: MIT
compatibility: Works with any AI coding agent; tailored to uv >= 0.4 and Python >= 3.11.
metadata:
  category: software-and-devtools
  language: "en"
  tags: "python,uv,ruff,pytest,scaffolding"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.0.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# Modern Python Project Starter (`uv-ruff-pytest-starter`)

Use this workflow to bootstrap a clean, reproducible Python repository in minutes with locked dependencies, fast linting/formatting, and a working `pytest` suite.

## When to Use

- Starting a new Python library, CLI tool, FastAPI service, or ML engineering repo from scratch.
- Migrating a legacy `requirements.txt` + `setup.py` + `flake8`/`black` repo onto `uv` + `ruff` + `pyproject.toml`.
- **Do not use** for single-file throwaway notebooks or non-Python projects.

## Step-by-Step Workflow

### 1. Decide Package Layout & Pin Python Version
- Choose **`src/` layout** (`src/<pkg_name>/__init__.py`) for installable libraries/CLIs so tests import the installed package instead of an accidental working-directory copy.
- Pin `.python-version` (e.g., `3.12`) and set `requires-python = ">=3.11"` inside `pyproject.toml`.
- Keep runtime dependencies minimal under `[project.dependencies]` and put test/lint tools under `[dependency-groups] dev = [...]` (never ship `pytest` or `ruff` as runtime requirements).

### 2. Initialize Project & Lock Dependencies
1. Run `uv init --package <project-name>` (or `--app` for non-packaged services).
2. Add runtime dependencies with `uv add <pkg>` and dev tools with `uv add --dev pytest ruff`.
3. Commit **`uv.lock`** alongside `pyproject.toml` so CI and contributors resolve identical hashes.
4. Ensure `.gitignore` excludes `.venv/`, `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.ruff_cache/`, and `dist/`.

### 3. Configure `ruff` & `pytest` in `pyproject.toml`
- Set explicit `line-length` (e.g., `100`) and `target-version` matching `requires-python`.
- Enable core `ruff` rule sets: `select = ["E", "F", "I", "W", "B", "UP"]` (pycodestyle, pyflakes, isort, bugbear, pyupgrade).
- Configure `[tool.pytest.ini_options]`:
  - `testpaths = ["tests"]`
  - Add `pythonpath = ["src"]` (if using `src/` layout without editable install) or rely on `uv sync` editable install.
- Verify `ruff format --check` and `ruff check` agree with zero conflicting rules.

### 4. Add Minimal Smoke Test & Optional Pre-Commit Hook
- Create `tests/test_smoke.py` importing the package and exercising one real public function or CLI `--help` exit code `0` (avoid trivial `assert True`).
- If the repo uses pre-commit, add `.pre-commit-config.yaml` with `astral-sh/ruff-pre-commit` (`ruff` + `ruff-format`) pinned to an explicit tag/revision.

### 5. Mandatory Verification Before Handoff
Run all four checks inside the project root and report exact pass/fail output:
```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pytest -v
```

## Output Format

Provide:
1. **Target Directory Tree** (exact created/modified files)
2. **`pyproject.toml` Summary** (Python floor, runtime vs dev split, ruff/pytest rules)
3. **Verification Results** (exact outputs of `uv sync`, `ruff`, and `pytest`)

## Example Test Prompts

- **Should trigger 1**: `"Bootstrap a new Python CLI project named data-audit using uv, src-layout, ruff, and pytest."`
- **Should trigger 2**: `"Migrate this legacy requirements.txt and setup.py repository to pyproject.toml with uv and ruff."`
- **Should NOT trigger**: `"Audit this tabular dataset for target leakage before training XGBoost."`
