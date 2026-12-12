# Mimari ve Otomasyon Akışı (`ARCHITECTURE.md`)

`bkt-ai-skills`, **Mimari A** (*tek seviye düz `skills/` + otomatik üretilen vitrin ve manifestler*) tasarımını kullanır.

---

## Klasör Haritası

- `skills/<skill-name>/SKILL.md`: Ajanların keşfettiği tek seviye beceriler (test, `__pycache__` ve ikili dosya içermez).
- `evals/<skill-name>/cases.yaml`: Beceri başına tetikleme/kapsam-dışı test vakaları ve varsa `verified_observations` kaydı.
- `tests/_meta/`: Depo genelindeki şema (`test_spec.py`), kalite/tazelik (`test_quality.py`), evals (`test_evals.py`), katalog (`test_catalog.py`), izin listesi (`test_pr_scope.py`) ve güvenlik (`test_security.py`) testleri.
- `tests/<skill-name>/`: Yalnızca `scripts/*.py` içeren beceriler için birim testleri.
- `catalog/*.md`, `README.md` (`CATALOG` bloğu), `.claude-plugin/marketplace.json`: `scripts/build_catalog.py` tarafından deterministik olarak üretilen dosyalar.
- `docs/`: Kısa teknik rehberler, olgunluk ölçütleri ve `docs/roadmap-issues/` altındaki öneri taslakları.

## Otomasyon ve CI Akışı

```mermaid
flowchart TD
    PR["Fork PR: skills/ + tests/ + evals/"] --> G["Core Path & Scope Guard (scripts/check_pr_scope.py)"]
    G --> Q["Meta, Spec, Quality & Security Tests (pytest + ruff + skills-ref)"]
    G --> S["Skill Security Scanner (cisco-ai-skill-scanner==2.3.3)"]
    Q --> R["Bakımcı İncelemesi (CODEOWNERS)"]
    S --> R
    R -->|Squash Merge| M["main Dalı"]
    M --> B["update-catalog.yml (CATALOG_BOT_TOKEN ile Bot PR)"]
```

Katkıcı PR'ları otomatik üretilen dosyalara dokunmadığı için paralel PR'larda çakışma yaşanmaz; merge sonrası `update-catalog.yml` katalog ve `README.md` tablolarını otomatik senkronize eder.
