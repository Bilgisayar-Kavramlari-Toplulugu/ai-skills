---
name: skill-creator-bkt
description: Guide for authoring high-quality, standards-compliant skills for the bkt-ai-skills repository. Use when designing a new SKILL.md, reviewing a skill draft before PR, or converting raw notes into a compliant agent skill.
license: MIT
compatibility: Works with any AI coding agent; tailored to bkt-ai-skills repo standards.
metadata:
  category: meta-skills
  language: "tr"
  tags: "skill-creator,agentskills,pr-hazirlik,standart"
  author: "bkt-ai-community"
  version: "1.0.0"
  maturity: "verified"
  status: "active"
  last_verified: "2026-12"
---

# BKT Beceri Tasarımcısı (`skill-creator-bkt`)

Bu beceri, `bkt-ai-skills` deposuna eklenecek yeni bir `SKILL.md` dosyasını baştan sona standartlara uygun, test edilebilir ve incelemeden tek seferde geçecek kalitede hazırlamak için kullanılır.

## Ne Zaman Kullanılır

- Yeni bir `skills/my-new-skill/SKILL.md` tasarlarken veya mevcut bir beceriyi güncellerken.
- Kullanıcının elindeki ham notları, kontrol listelerini veya iş akışlarını ajan becerisine dönüştürürken.
- **Tetiklenmemelidir**: Genel kod refactoring veya beceri dışı uygulama geliştirme görevlerinde.

## Tasarım ve Uygulama Adımları

### 1. Tekrar ve Kapsam Kontrolü (Bağlam Penceresi Kuralı)
- Önce becerinin gerçekten **tekrarlanabilir bir iş akışı, karar ağacı veya kontrol listesi** sunup sunmadığını doğrula. Tek paragraflık genel tavsiye metinlerini beceri olarak yazma.
- `skills/` altındaki mevcut becerilerle isim veya tetikleme açıklaması çakışmadığından emin ol; varsa yeni beceri yerine mevcut beceriyi genişletmeyi öner.

### 2. Klasör ve Kimlik Kuralları (Mimari A)
- Beceri daima tek seviye düz yolda olmalıdır: `skills/beceri-adi/SKILL.md`.
- `name` alanı yalnızca küçük harf, rakam ve tire (`kebab-case`, en fazla 64 karakter) içermelidir ve klasör adıyla birebir aynı olmalıdır.
- Asla `skills/` içine test dosyası (`test_*.py`), `__pycache__` veya ikili dosya koyma.

### 3. Katı `skills-ref` Frontmatter Şeması
Aşağıdaki zorunlu alanları eksiksiz doldur ve `metadata` altındaki **tüm değerleri düz string** olarak yaz (liste veya tırnaksız sayı kullanma):
- Üst alanlar: `name`, `description` (<= 1024 karakter; ne yaptığını ve **ne zaman tetikleneceğini** net yaz), `license` (`MIT`), `compatibility`.
- Zorunlu `metadata` anahtarları:
  - `category`: Geçerli 11 kategoriden biri (`data-science`, `machine-learning`, `llm-and-agents`, `vision-and-audio`, `mlops-and-data-eng`, `research-and-academic`, `software-and-devtools`, `meta-skills`, `hackathon-and-community`, `domain-ai`, `other`).
  - `language`: `"tr"` veya `"en"`.
  - `tags`: Virgülle ayrılmış 1–8 adet kebab-case etiket (örn. `"rag,eval,benchmark"`).
  - `author`, `version` (`"X.Y.Z"`), `maturity` (`"community"` veya `"incubator"`), `status` (`"active"`), `last_verified` (`"YYYY-MM"`).

### 4. Gövde Kalitesi ve Satır Bütçesi
- Toplam `SKILL.md` uzunluğunu **500 satırın altında** (ideal olarak 80–220 satır) tut. Uzun tabloları `references/` altına taşı ve göreli link ver.
- Gövdede şu 4 bölümü mutlaka bulundur:
  1. **Ne Zaman Kullanılır / Kapsam Dışı** (yanlış tetiklemeleri önlemek için)
  2. **Adım Adım İş Akışı** (somut kontrol noktaları ve karar kuralları)
  3. **Çıktı Formatı** (ajandan beklenen net yapı)
  4. **Örnek Test İstemleri** (2 tetiklenmeli + 1 tetiklenmemeli senaryo)
- Şablon yer tutucuları (`T_O_D_O` / doldurulmamış örnek alanlar) bırakma ve gizli yönlendirme, görünmez karakter veya doğrulanmamış shell pipe kalıpları ekleme.

### 5. Yerel Doğrulama Kontrol Listesi
Teslim etmeden önce şu komutların çalıştırılmasını iste veya çalıştır:
1. `uv run pytest tests/_meta -v`
2. `uv run skills-ref validate skills/beceri-adi`
3. `uv run python scripts/build_catalog.py --dry-run`

## Beklenen Çıktı

Kullanıcıya önce önerilen **klasör adını, kategoriyi ve tetikleme sınırlarını** özetle; ardından tam `SKILL.md` taslağını ve PR şablonu için **2 tetiklenmeli + 1 tetiklenmemeli** test istemini sun.
