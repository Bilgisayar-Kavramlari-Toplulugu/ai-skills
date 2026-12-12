# Changelog

Bu proje [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) ve [Semantic Versioning](https://semver.org/lang/tr/) kurallarını izler.

## [Unreleased]

## [0.2.0] - 2026-12-12

### Added
- İzin listeli PR kapsam koruyucusu (`scripts/check_pr_scope.py`) ve birim testleri (`tests/_meta/test_pr_scope.py`).
- Unicode kategori/Tag-smuggling, genişletilmiş TR/EN prompt-injection ve alias-takipçili Python AST taramaları.
- `evals/` tetikleme test altyapısı, `docs/` dokümantasyon seti, `README.en.md`, `SUPPORT.md` ve `CHANGELOG.md`.
- `.github/dependabot.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/rulesets/protect-main.json` ve `tests/_meta/test_workflows.py`.
- 3 yeni beceri (`uv-ruff-pytest-starter`, `rag-eval-checklist`, `hackathon-24h-mvp-kit`) ve yol haritası Issue taslakları (`docs/roadmap-issues/`).
- `docs/GITHUB_LAUNCH_CHECKLIST.md` içine çalıştırılabilir etiket, yol haritası Issue, `CATALOG_BOT_TOKEN` ve merge sonrası `v0.2.0` etiketleme komutları.

### Changed
- `README.md` ve `README.en.md` dokümantasyonu yenilendi, sürüm sabitleme örneği `v0.2.0` olarak güncellendi.
- Tüm GitHub Actions adımları commit SHA'sına sabitlendi, `cisco-ai-skill-scanner==2.3.3` sürümü kilitlendi ve workflow'lara `uv sync --locked` ile `concurrency` eklendi.
- `update-catalog.yml` içine `CATALOG_BOT_TOKEN` eksikliğinde `::warning::` ve `GITHUB_STEP_SUMMARY` uyarısı eklendi; `run-skill-scripts.yml` eksik `tests/<skill_name>` durumunda açık hata verecek şekilde düzeltildi.
- `CONTRIBUTING.md` içine emoji yasağı belgelendi; `pyproject.toml`, `plugin.json`, `.claude-plugin/plugin.json` ve `.claude-plugin/marketplace.json` sürümleri `0.2.0` yapıldı.

### Security
- `scripts/check_pr_scope.py` içinde `git diff --name-only --no-renames` ile rename gizleme açığı kapatıldı, `catalog-sync` istisnası yalnızca üretilen dosyalara (non-fork) daraltıldı ve `maturity: "verified"` değişimi `base_ref` karşılaştırması ile `maintainer-core` (non-fork) kapısına bağlandı.
- `tests/_meta/test_security.py` tarama kapsamına `evals/**/*.yaml`, `docs/**/*.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md` ve `CHANGELOG.md` eklendi; Python AST taramasına `builtins.exec/eval` ve `TOKEN`/`SECRET`/`KEY` ortam değişkeni okuma denetimleri eklendi.

## [0.1.0] - 2026-12-11

### Added
- Mimari A (`skills/<skill-name>/SKILL.md` + otomatik `catalog/*.md` ve `.claude-plugin/marketplace.json`) depo iskeleti.
- İlk 4 başlangıç becerisi (`ml-eda-checklist`, `ml-model-benchmark`, `skill-creator-bkt`, `paper-summarizer-tr`).
- `scripts/build_catalog.py`, `tests/_meta/` kalite/güvenlik testleri ve GitHub Actions CI/CD iş akışları.
