# Katkı Rehberi (`CONTRIBUTING.md`)

Bilgisayar Kavramları Topluluğu Yapay Zeka Grubu (`bkt-ai-skills`) açık kaynak AI ajan beceri (Agent Skills) deposuna hoş geldiniz! Bu depo; Antigravity, Claude Code, Cursor, Codex CLI, Gemini CLI ve `npx skills add` uyumlu tüm ajanlar için yüksek kaliteli, güvenli ve tekrarlanabilir beceriler toplar.

---

## 1. Kalite İlkesi: Bağlam Penceresi Seçim Baskısı (Context-Window Selection Pressure)

Bir ajan deposundaki her kurulu becerinin `name` ve `description` alanları, ajanın **her konuşma turunda bağlam penceresini (context window)** tüketir. Bu nedenle burada nicelik değil, gerçek iş akışı değeri esastır.

### Otomatik Reddedilen İçerikler (Auto-Decline)
Aşağıdaki türde açılan öneriler ve PR'lar inceleme sırasına alınmadan reddedilir:
1. **Tek paragraflık genel "ChatGPT ipucu" promptları**: Somut adımlar, karar kuralları, doğrulama veya çıktı formatı içermeyen yüzeysel talimatlar.
2. **Mevcut becerilerle çakışan kopyalar**: Var olan bir becerinin yalnızca başlığı/dili değiştirilmiş yakın benzerleri (bunun yerine mevcut beceriyi geliştiren PR açın).
3. **Reklam, link çöplüğü veya ürün tanıtımı**: Belirli bir ücretli hizmeti/ürünü pazarlamaya odaklı içerikler.
4. **"Her şeyi yapan" belirsiz orkestratör beceriler**: Net tetikleme sınırı olmayan, her göreve girmeye çalışan geniş tanımlar.
5. **Doğrulanmamış betikler veya telifli/GPL alıntılar**: Birim testsiz `scripts/`, gerçek ajanda denenmemiş beceriler ya da ücretli/kapalı kaynak prompt paketlerinden veya MIT uyumsuz (ör. GPL) kaynaklardan kopyalanmış içerikler.

---

## 2. Adım Adım Katkı Süreci (Issue-First Kuralı)

Yeni bir beceri eklemek için **önce Issue açmanız zorunludur** *(mevcut bir becerideki yazım hatası veya küçük hata düzeltmeleri için doğrudan PR açabilirsiniz)*:

1. **Issue Açın**: [Yeni Skill Önerisi](.github/ISSUE_TEMPLATE/skill-proposal.yml) şablonunu doldurun.
2. **Bakımcı Onayı Bekleyin**: Bakımcı ~30 saniyede kapsam ve çakışma kontrolü yapıp `approved-for-pr` etiketini verir.
3. **Fork & Branch**: Repoyu fork'layın ve beceri adıyla dal açın (`git checkout -b feat/skill-adi`).
4. **Şablonu Kopyalayın**: `template/skill-template/` klasörünü `skills/<skill-name>/` olarak kopyalayın.
   - **Önemli (Mimari A)**: Asla `skills/<kategori>/<skill-name>/` gibi iç içe kategori klasörü açmayın. Kategori yalnızca frontmatter içindeki `metadata.category` alanında belirtilir.
5. **PR Başına Tek Beceri**: Dış katkıcı PR'ları tek seferde yalnızca **1 beceri** klasörüne dokunabilir; çekirdek dosyalara (`.github/`, `scripts/`, `tests/_meta/`, `plugin.json`, `pyproject.toml`) ve otomatik üretilen `catalog/`/`README.md` dosyalarına dokunmayın (merge sonrası bot otomatik günceller).
6. **Yerel Testleri Çalıştırın & PR Açın**: Aşağıdaki kontrolleri geçtikten sonra PR şablonundaki test kanıtı bölümünü (2 tetiklenmeli + 1 tetiklenmemeli istem) doldurarak PR açın.

---

## 3. Kategori Listesi ve `other` Kuluçka → Terfi Kuralı

`metadata.category` alanı aşağıdaki 11 sabit değerden birini almalıdır:

| Kategori ID | Başlık | Kapsam |
|---|---|---|
| `data-science` | Veri Bilimi & Analitik | EDA, veri temizleme, istatistik, görselleştirme, SQL, zaman serisi |
| `machine-learning` | Makine Öğrenmesi & Derin Öğrenme | Model benchmark, feature engineering, sınıf dengesizliği, PyTorch, HPO |
| `llm-and-agents` | LLM, RAG & AI Ajanları | RAG eval, vektör DB, ajan mimarisi, MCP sunucu yazımı, Türkçe NLP |
| `vision-and-audio` | Bilgisayarlı Görü, Ses & Multimodal | OpenCV, YOLO, OCR, Whisper/TTS, multimodal iş akışları |
| `mlops-and-data-eng` | MLOps, Deploy & Veri Mühendisliği | FastAPI/Streamlit/Gradio, Docker, MLflow/W&B, ETL, quantization |
| `research-and-academic` | Akademik Araştırma & Makale | Literatür taraması, yapılandırılmış makale özeti, tekrarlanabilirlik, LaTeX |
| `software-and-devtools` | Yazılım Geliştirme & AI Araçları | Python (`uv`/`ruff`/`pytest`), Git/PR inceleme, dokümantasyon, API tasarımı |
| `meta-skills` | Meta-Skills & Ajan Mühendisliği | `SKILL.md` üretici, `AGENTS.md` oluşturucu, sistem promptu ve rubrik tasarımı |
| `hackathon-and-community` | Hackathon, Kariyer & Topluluk | 24 saatlik AI MVP kiti, pitch/demo, teknik yazı, ML mülakat hazırlığı |
| `domain-ai` | Sektörel / Alan Bazlı AI | Finans, sağlık/biyoinformatik, savunma/sinyal, e-ticaret, EdTech |
| `other` | Diğer & Kuluçka (Incubator) | Robotik/ROS2, oyun AI, Edge/IoT AI ve listede olmayan yeni niş konular |

> **`other` Kuluçka → Terfi Kuralı:** Aklımıza gelmeyen bir alanda beceri eklemek isteyenler `metadata.category: other` seçerek ilerleyebilir. `other` altında aynı alt konuda **3 veya daha fazla kaliteli beceri** biriktiğinde, bakımcı kararıyla o konu yeni bir resmi kategoriye terfi ettirilir ve yalnızca frontmatter güncellenir — dosya yolları kırılmaz.

---

## 4. `SKILL.md` Frontmatter ve Yapı Standardı

Bu depo resmi `agentskills.io` (`skills-ref`) standardını uygular. **En kritik kural:** `metadata:` altındaki **her değer tırnak içi veya düz metin (`string`) olmak zorundadır**. YAML listesi (`[a, b]`) veya tırnaksız sayı (`1.0`) doğrulamadan geçmez.

```yaml
---
name: ornek-beceri-adi
description: Ne yaptigini ve ne zaman tetiklenecegini net anlatan kisa aciklama.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: data-science
  language: "tr"
  tags: "eda,veri-analizi,kontrol-listesi"
  author: "github-kullanici-adin"
  version: "1.0.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---
```

- **Dil Kuralı (`metadata.language`)**: `"tr"` (Türkçe) veya `"en"` (İngilizce) olabilir.
- **Satır Limiti**: `SKILL.md` **en fazla 500 satır** olmalıdır. Uzun kontrol listeleri, şemalar ve örnekler `references/` klasörüne taşınmalıdır.
- **Betikler (`scripts/`)**: Eğer beceriniz `scripts/` içinde Python betiği içeriyorsa, `tests/<skill-name>/test_*.py` altında birim testi yazmak **zorunludur**.

---

## 5. Yerel Doğrulama Komutları

PR açmadan önce yerelde aşağıdaki komutları çalıştırın:

```bash
# Geliştirme ve doğrulama ortamını kur (Python 3.11+ / uv)
uv sync

# Tüm meta, format, kopya ve güvenlik testlerini çalıştır
uv run pytest tests/_meta -v

# Yeni veya düzenlediğiniz beceriyi resmi skills-ref ile doğrulayın
uv run skills-ref validate skills/<skill-name>

# Katalog üreticisinin hatasız çalıştığını simüle edin (dosyaları değiştirmez)
uv run python scripts/build_catalog.py --dry-run
```
