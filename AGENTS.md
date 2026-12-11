# AGENTS.md — `bkt-ai-skills` Depo Anayasası

Bu depo üzerinde çalışan tüm AI kodlama ajanları (Antigravity, Claude Code, Codex CLI, Gemini CLI, Cursor vb.) aşağıdaki kurallara kesin olarak uymak zorundadır.

## 1. Mimari ve Klasör Kuralları (Mimari A)
- Tüm beceriler (skills) **tek seviye düz** yapıda tutulur: `skills/<skill-name>/SKILL.md`.
- Asla `skills/<category>/<skill-name>/` şeklinde iç içe kategori klasörü açma.
- `skills/` klasörünün içine asla test dosyası (`test_*.py`, `*_test.py`), `__pycache__/`, `.pyc` veya ikili (binary) dosya koyma.
- Bir beceride `scripts/` varsa, ilgili birim testleri `tests/<skill-name>/test_*.py` altında yazılmalıdır.

## 2. `SKILL.md` ve `skills-ref` Standartları
- Her `SKILL.md` dosyası **<= 500 satır** olmalıdır. Uzun referans dokümanları `skills/<skill-name>/references/` altına taşınmalıdır.
- YAML frontmatter içindeki `name` alanı klasör adıyla birebir aynı (`kebab-case`) olmalıdır.
- **`metadata` altındaki TÜM değerler yalnızca `string` olmalıdır** (`skills-ref` doğrulayıcısı liste, tamsayı, ondalıklı sayı veya boolean kabul etmez):
  - Doğru: `tags: "eda,pandas,tabular"`, `version: "1.0.0"`, `last_verified: "2026-12"`
  - Yanlış: `tags: [eda, pandas]`, `version: 1.0`
- Zorunlu `metadata` anahtarları: `category`, `language` (`"tr"` | `"en"`), `tags`, `author`, `version`, `maturity` (`"verified"` | `"community"` | `"incubator"`), `status` (`"active"` | `"deprecated"`), `last_verified` (`"YYYY-MM"`).
- `metadata.category` değeri `scripts/categories.py` içinde tanımlı 11 geçerli kategoriden biri olmalıdır.

## 3. Otomatik Üretilen Dosyalar (Elle Düzenleme!)
- `catalog/*.md`, `README.md` içindeki `<!-- CATALOG:START -->` .. `<!-- CATALOG:END -->` bloğu ve `.claude-plugin/marketplace.json` dosyası `scripts/build_catalog.py` tarafından deterministik olarak üretilir.
- Bu dosyaları doğrudan elle düzenleme. Değişiklik sonrası her zaman betiği çalıştır.

## 4. Dosya Kodlama ve Güvenlik
- Python betiklerinde ve testlerde dosya okuma/yazma yaparken daima `encoding="utf-8"` ve `newline="\n"` kullan (Windows uyumu).
- `SKILL.md` veya `scripts/` içinde görünmez Unicode/BiDi karakterleri, gizli yönlendirmeler, hardcoded secret/API anahtarı veya `eval`/`exec`/`subprocess(..., shell=True)` bulunmamalıdır.

## 5. Görev Bitmeden Önce Zorunlu Doğrulama
Yaptığın herhangi bir değişiklikten sonra şu komutları çalıştırıp tümünün hatasız geçtiğini doğrula:
```bash
uv run python scripts/build_catalog.py
uv run python scripts/build_catalog.py --check
uv run ruff check scripts tests
uv run pytest tests/_meta -v
uv run skills-ref validate skills/<degisen-beceri>
```
