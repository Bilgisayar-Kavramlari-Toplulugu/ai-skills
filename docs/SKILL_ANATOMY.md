# `SKILL.md` Anatomisi (`SKILL_ANATOMY.md`)

Her beceri `skills/<beceri-adi>/SKILL.md` dosyasında yer alır. Tüm `metadata` değerleri `skills-ref` doğrulayıcısı nedeniyle **string** olmalıdır.

---

## Alan Alan Açıklama

| Alan | Zorunlu | Kural | İyi Örnek | Kötü Örnek |
|---|---|---|---|---|
| `name` | Evet | Klasör adıyla aynı, `kebab-case`, <=64 | `ml-eda-checklist` | `ML_EDA` |
| `description` | Evet | Ne yapar + **ne zaman tetiklenir**, <=1024 | `"Structured EDA checklist. Use when inspecting tabular CSV/Parquet..."` | `"Helps with data"` |
| `license` | Evet | MIT uyumlu string | `MIT` | `Proprietary` |
| `metadata.category` | Evet | 11 kategoriden biri (`scripts/categories.py`) | `data-science` | `ai` |
| `metadata.language` | Evet | `"tr"` veya `"en"` | `"tr"` | `"Turkish"` |
| `metadata.tags` | Evet | Virgülle ayrılmış 1–8 `kebab-case` | `"eda,tabular,leakage"` | `[eda, tabular]` |
| `metadata.maturity` | Evet | `incubator` / `community` / `verified` | `"community"` | `"prod"` |
| `metadata.status` | Evet | `"active"` veya `"deprecated"` | `"active"` | `"old"` |
| `metadata.last_verified` | Evet | `"YYYY-MM"` (gelecek tarih olamaz) | `"2026-12"` | `2026.12` |
| `metadata.translation_of` | Hayır | Çeviri çiftiyse orijinal beceri adı | `"ml-eda-checklist"` | - |

## Gövdedeki 4 Zorunlu Bölüm

1. **Ne Zaman Kullanılır / Kapsam Dışı** (*When to Use*)
2. **Adım Adım İş Akışı** (*Step-by-Step Workflow*)
3. **Çıktı Formatı** (*Output Format*)
4. **Örnek Test İstemleri** (*Example Test Prompts*: 2 tetiklenmeli + 1 tetiklenmemeli)

Ayrıca her beceri için `evals/<beceri-adi>/cases.yaml` dosyası hazırlanır.
