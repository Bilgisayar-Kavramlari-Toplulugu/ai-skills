# AGENTS.md — `bkt-ai-skills` Depo Anayasası

Bu depo üzerinde çalışan tüm AI kodlama ajanları (Antigravity, Claude Code, Codex CLI, Gemini CLI, Cursor vb.) aşağıdaki kurallara kesin olarak uymak zorundadır.

## 1. Mimari ve Klasör Kuralları (Mimari A)
- Tüm beceriler (skills) **tek seviye düz** yapıda tutulur: `skills/<skill-name>/SKILL.md`.
- Asla `skills/<category>/<skill-name>/` şeklinde iç içe kategori klasörü açma.
- `skills/` klasörünün içine asla test dosyası (`test_*.py`, `*_test.py`), `__pycache__/`, `.pyc`, `.sh`/`.js`/`.ts` betikleri veya ikili (binary: `.png`, `.pdf` vb.) dosya koyma.
- Bir beceride `scripts/` varsa (yalnızca Python `.py`), ilgili birim testleri `tests/<skill-name>/test_*.py` altında yazılmalıdır.
- Her beceri için tetikleme vakaları `evals/<skill-name>/cases.yaml` içinde tutulur.

## 2. `SKILL.md` ve `skills-ref` Standartları
- Her `SKILL.md` dosyası **<= 500 satır** olmalıdır. Uzun referans dokümanları `skills/<skill-name>/references/` altına taşınmalıdır.
- Her `SKILL.md` içinde şu 4 bölüm bulunmalıdır: **Ne Zaman Kullanılır / Kapsam Dışı**, **Adım Adım İş Akışı**, **Çıktı Formatı**, **Örnek Test İstemleri** (veya İngilizce karşılıkları).
- YAML frontmatter içindeki `name` alanı klasör adıyla birebir aynı (`kebab-case`) olmalıdır.
- **`metadata` altındaki TÜM değerler yalnızca `string` olmalıdır** (`skills-ref` doğrulayıcısı liste, tamsayı, ondalıklı sayı veya boolean kabul etmez):
  - Doğru: `tags: "eda,pandas,tabular"`, `version: "1.0.0"`, `last_verified: "2026-12"`
  - Yanlış: `tags: [eda, pandas]`, `version: 1.0`
- Zorunlu `metadata` anahtarları: `category`, `language` (`"tr"` | `"en"`), `tags`, `author`, `version`, `maturity` (`"verified"` | `"community"` | `"incubator"`), `status` (`"active"` | `"deprecated"`), `last_verified` (`"YYYY-MM"`). Opsiyonel: `translation_of`.
- `metadata.category` değeri `scripts/categories.py` içinde tanımlı 11 geçerli kategoriden biri olmalıdır.

## 3. Otomatik Üretilen Dosyalar (Rol Ayrımı)
`catalog/*.md`, `README.md` içindeki `<!-- CATALOG:START -->` .. `<!-- CATALOG:END -->` bloğu ve `.claude-plugin/marketplace.json` dosyası `scripts/build_catalog.py` tarafından deterministik olarak üretilir ve asla elle düzenlenmez.
- **Bakımcı / İç Ajan (`maintainer-core` veya `catalog-sync`)**: Değişiklik sonrası `uv run python scripts/build_catalog.py` çalıştırır, üretilen dosyaları commit'ler ve `--check` ile doğrular.
- **Dış Katkıcı (Fork PR)**: Yalnızca `skills/<ad>/`, `tests/<ad>/` ve `evals/<ad>/` yollarına dokunur; üretilen dosyalara dokunmaz (yerelde `--dry-run` ile test eder, merge sonrası `update-catalog.yml` Bot PR'ı otomatik günceller).

## 4. Dosya Kodlama ve Güvenlik
- Python betiklerinde ve testlerde dosya okuma/yazma yaparken daima `encoding="utf-8"` ve `newline="\n"` kullan (Windows uyumu).
- `SKILL.md`, kök talimat dosyaları veya `scripts/` içinde görünmez Unicode/Tag/BiDi karakterleri, gizli yönlendirmeler, hardcoded secret/API anahtarı veya güvensiz Python/ağ çağrıları bulunmamalıdır.

## 5. Görev Bitmeden Önce Zorunlu Doğrulama
```bash
uv run python scripts/build_catalog.py
uv run python scripts/build_catalog.py --check
uv run ruff check scripts tests
uv run pytest tests -v
for s in skills/*; do uv run skills-ref validate "$s"; done
```
