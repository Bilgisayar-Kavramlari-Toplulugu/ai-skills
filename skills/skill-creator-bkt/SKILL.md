---
name: skill-creator-bkt
description: Guide for authoring high-quality, standards-compliant skills for the bkt-ai-skills repository. Use when designing a new SKILL.md, reviewing a skill draft before PR, or converting raw notes into a compliant agent skill.
license: MIT
compatibility: Works with any AI coding agent; tailored to bkt-ai-skills repo standards.
metadata:
  category: meta-skills
  language: "tr"
  tags: "skill-creator,agentskills,pr-hazirlik,standart"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.1.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# BKT Beceri Tasarımcısı (`skill-creator-bkt`)

Bu beceri, `bkt-ai-skills` deposuna eklenecek yeni bir `SKILL.md` dosyasını ve tetikleme testlerini standartlara uygun, ölçülebilir ve incelemeden tek seferde geçecek kalitede hazırlamak için kullanılır.

## Ne Zaman Kullanılır

- Yeni bir `skills/my-new-skill/SKILL.md` tasarlarken veya mevcut bir beceriyi güncellerken.
- Kullanıcının elindeki ham notları, kontrol listelerini veya iş akışlarını ajan becerisine dönüştürürken.
- **Tetiklenmemelidir**: Genel uygulama kodu yazma, hata ayıklama veya beceri dışı refactoring görevlerinde.

## Adım Adım İş Akışı

### 1. Tekrar ve Kapsam Kontrolü (Bağlam Penceresi Kuralı)
- Önce becerinin gerçekten **tekrarlanabilir bir iş akışı, karar ağacı veya kontrol listesi** sunup sunmadığını doğrula. Tek paragraflık genel tavsiye metinlerini beceri olarak yazma.
- `skills/` altındaki mevcut becerilerle isim, açıklama veya yapısal olarak çakışmadığından emin ol; mevcut bir becerinin başka dildeki çevirisi ise `metadata.translation_of` alanını kullan.

### 2. Klasör ve Kimlik Kuralları (Mimari A)
- Beceri daima tek seviye düz yolda olmalıdır: `skills/beceri-adi/SKILL.md`.
- `name` alanı yalnızca küçük harf, rakam ve tire (`kebab-case`, <= 64 karakter) içermelidir ve klasör adıyla birebir aynı olmalıdır.
- `skills/` içine test dosyası, `__pycache__`, `.sh`/`.js`/`.ts` betiği veya `.png`/`.pdf` gibi ikili dosya koyma (`scripts/` yalnızca Python `.py` içerebilir ve `tests/beceri-adi/test_*.py` birim testi gerektirir).

### 3. Katı `skills-ref` Frontmatter Şeması
`metadata` altındaki **tüm değerleri düz string** olarak yaz (liste veya tırnaksız sayı kullanma):
- Üst alanlar: `name`, `description` (<= 1024 karakter; ne yaptığını ve **ne zaman tetikleneceğini** net yaz), `license` (`MIT`), `compatibility`.
- `metadata.category`: Sabit listeyi burada ezberleme; güncel 11 kategori ID'sini `scripts/categories.py` ve `CONTRIBUTING.md` içinden oku.
- Zorunlu diğer `metadata` anahtarları: `language` (`"tr"` | `"en"`), `tags` (virgülle ayrılmış 1–8 kebab-case), `author`, `version` (`"X.Y.Z"`), `status` (`"active"`), `last_verified` (`"YYYY-MM"`).
- **Olgunluk (`metadata.maturity`) kuralı**: Dış katkıcılar yalnızca `"community"` veya `"incubator"` yazar; `"verified"` etiketi yalnızca bakımcı tarafından canlı ajan gözlemi (`verified_observations`) eklendikten sonra verilir (bkz. `docs/MATURITY_LEVELS.md`).

### 4. Gövde Kalitesi ve `evals/` Dosyası Üretimi
- `SKILL.md` uzunluğunu **500 satırın altında** (ideal 80–220 satır) tut; uzun referansları `references/` altına taşı.
- Gövdede şu **4 bölümü** mutlaka bulundur:
  1. **Ne Zaman Kullanılır / Kapsam Dışı**
  2. **Adım Adım İş Akışı**
  3. **Çıktı Formatı**
  4. **Örnek Test İstemleri**
- Taslağı tamamladıktan sonra mutlaka `evals/beceri-adi/cases.yaml` dosyasını üret: en az **2 `should_trigger: true`** (mümkünse `expect_contains` ile) ve **1 `should_trigger: false`** vaka tanımla.
- Şablon yer tutucuları, görünmez Unicode karakterleri veya güvensiz yönlendirme kalıpları bırakma.

### 5. Yerel Doğrulama Kontrol Listesi
1. `uv run pytest tests -v`
2. `uv run ruff check scripts tests`
3. `uv run skills-ref validate skills/beceri-adi`
4. `uv run python scripts/build_catalog.py --dry-run`

## Çıktı Formatı

Kullanıcıya önce önerilen **klasör adını, kategoriyi (`scripts/categories.py` üzerinden doğrulanan) ve tetikleme sınırlarını** özetle; ardından tam `SKILL.md` taslağını ve `evals/beceri-adi/cases.yaml` dosyasını sun.

## Örnek Test İstemleri

- **Tetiklenmeli 1**: `"Elimdeki SQL inceleme notlarını bkt-ai-skills standardına uygun yeni bir SKILL.md ve evals dosyasına dönüştür."`
- **Tetiklenmeli 2**: `"Yeni açacağım beceri PR'ı için frontmatter şemasını ve zorunlu bölümleri kontrol et."`
- **Tetiklenmemeli**: `"PyTorch modelindeki learning rate scheduler kodunu optimize et."`
