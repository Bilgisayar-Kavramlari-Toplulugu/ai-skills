# `bkt-ai-skills` (English Overview)

A community-written, verifiable, open-source library of Agent Skills (`SKILL.md`) for AI coding agents.

[Türkçe Ana Sayfa (`README.md`)](./README.md) · [Getting Started](./docs/GETTING_STARTED.md) · [Architecture](./docs/ARCHITECTURE.md) · [Roadmap](./docs/ROADMAP.md) · [Contributing](./CONTRIBUTING.md)

[![CI](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/actions/workflows/validate-pr.yml/badge.svg)](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/actions/workflows/validate-pr.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-skills--ref-blue.svg)](https://agentskills.io)

---

## What Is This Repository?

AI coding agents such as Claude Code, Cursor, Codex CLI, Gemini CLI, and Antigravity are general-purpose. On specific jobs (leak-free model benchmarking, RAG evaluation, paper summarization) they repeat the same mistakes. A skill is a small Markdown package that tells the agent how to do that job: steps, decision rules, and output format.

`bkt-ai-skills`, maintained by Bilgisayar Kavramları Topluluğu Yapay Zeka Grubu (`Bilgisayar-Kavramlari-Toplulugu`), collects these packages in one place, validates them against standards, and makes them installable with one command.

Principles: quality over quantity (every installed skill consumes agent context), verifiability (standards, quality, and security checks plus explicit maturity levels), and community ownership (skills are written by volunteers; maintainers curate and run the infrastructure).

---

## Install in 60 Seconds

```bash
# List all available skills
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --list

# Install a specific skill
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill ml-eda-checklist
```

Claude Code marketplace bundles:

```text
/plugin marketplace add Bilgisayar-Kavramlari-Toplulugu/ai-skills
```

For production use, pin a release tag (for example `--branch v0.2.0`) instead of `main`.

---

## Catalog

The live skill list is generated automatically in Turkish inside [`README.md`](./README.md#beceri-katalo%C4%9Fu) and [`catalog/`](./catalog):

- [Data Science & Analytics](./catalog/data-science.md)
- [Machine Learning & Deep Learning](./catalog/machine-learning.md)
- [LLM, RAG & AI Agents](./catalog/llm-and-agents.md)
- [Research & Academic](./catalog/research-and-academic.md)
- [Software & DevTools](./catalog/software-and-devtools.md)
- [Meta-Skills](./catalog/meta-skills.md)
- [Hackathon & Community](./catalog/hackathon-and-community.md)
- Empty categories and planned skills: [`docs/ROADMAP.md`](./docs/ROADMAP.md)

---

## Repository Architecture

```text
bkt-ai-skills/
├── skills/<skill-name>/SKILL.md    # the actual content, one flat folder per skill
│   ├── references/                 # optional long reference Markdown
│   └── scripts/                    # optional, Python (.py) only, tested
├── evals/<skill-name>/cases.yaml   # trigger / out-of-scope test cases
├── tests/_meta/                    # repo-wide spec, quality, security tests
├── tests/<skill-name>/             # unit tests, only for skills with scripts/
├── template/skill-template/        # starter template for new skills
├── catalog/                        # GENERATED category pages (do not edit)
├── docs/                           # guides, maturity criteria, roadmap
├── scripts/                        # build_catalog.py, categories.py, check_pr_scope.py
├── .claude-plugin/                 # plugin.json + GENERATED marketplace.json
├── .github/                        # workflows, issue/PR templates, CODEOWNERS
└── AGENTS.md CLAUDE.md GEMINI.md   # rules for agents working on this repo
```

- **Flat `skills/` layout (Architecture A):** the category lives only in `metadata.category`, so agent CLIs find skills reliably and a category change never moves a file.
- **Generated files are never hand-edited:** `catalog/*.md`, the catalog block in `README.md`, and `.claude-plugin/marketplace.json` are produced by `scripts/build_catalog.py`, which keeps parallel PRs conflict-free.
- **Who changes what:** volunteers touch only `skills/<name>/`, `tests/<name>/`, and `evals/<name>/`; maintainers handle core files (`scripts/`, `.github/`, `tests/_meta/`, `docs/`) through `maintainer-core` PRs; a bot updates generated files after merge.

Details: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md).

---

## Contributing

You do not need to write code: a good skill is mostly a well-written Markdown file. Empty categories are waiting for volunteers.

1. Open a [Skill Proposal Issue](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/issues/new?template=skill-proposal.yml) or pick a [`good-first-skill`](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/issues?q=is%3Aissue+is%3Aopen+label%3Agood-first-skill) issue. Small fixes can go straight to a PR.
2. Wait for a maintainer to confirm scope and add the `approved-for-pr` label.
3. Fork, then copy `template/skill-template/` to `skills/<skill-name>/`.
4. Fill in the four required sections (`When to Use`, `Workflow`, `Output Format`, `Example Test Prompts`) and add `evals/<skill-name>/cases.yaml` (at least 2 trigger and 1 non-trigger case).
5. Validate locally and open a PR. One skill per PR.

```bash
uv sync
uv run ruff check scripts tests
uv run pytest tests -v
uv run skills-ref validate skills/<skill-name>
uv run python scripts/build_catalog.py --dry-run
```

**Maturity levels:** `incubator` (experimental), `community` (human-reviewed), and `verified` (maintainer-only, requires a recorded real-agent session). See [`docs/MATURITY_LEVELS.md`](./docs/MATURITY_LEVELS.md). Rejected content (generic tips, duplicates, ads, catch-all skills, unlicensed or GPL text) is listed in [`CONTRIBUTING.md`](./CONTRIBUTING.md).

---

## Security & Trust Model

PRs run a scope check, `skills-ref validate`, quality and freshness tests, static security tests (invisible Unicode/BiDi, prompt-injection patterns, secrets, Python AST), and `cisco-ai-skill-scanner`, followed by maintainer review via `CODEOWNERS`.

**Honest limits:** static tests are a speed bump, not a guarantee against a determined attacker; human review and the scanner are the primary controls. Report suspicious skills privately per [`SECURITY.md`](./SECURITY.md), and read a skill's `SKILL.md` and `scripts/` before installing it.

Licensed under [MIT](./LICENSE).
