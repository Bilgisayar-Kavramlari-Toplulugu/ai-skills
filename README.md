# `bkt-ai-skills`

AI kodlama ajanları için topluluk tarafından yazılan, doğrulanabilir ve açık kaynaklı Agent Skills (`SKILL.md`) kütüphanesi.

[English (`README.en.md`)](./README.en.md) · [Başlangıç Rehberi](./docs/GETTING_STARTED.md) · [Mimari](./docs/ARCHITECTURE.md) · [Yol Haritası](./docs/ROADMAP.md) · [Katkı Rehberi](./CONTRIBUTING.md)

[![CI](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/actions/workflows/validate-pr.yml/badge.svg)](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/actions/workflows/validate-pr.yml)
[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-green.svg)](./LICENSE)
[![Agent Skills Uyumlu](https://img.shields.io/badge/Agent_Skills-skills--ref-blue.svg)](https://agentskills.io)

**İçindekiler:** [Bu Depo Nedir?](#bu-depo-nedir) · [Beceri Nedir?](#beceri-nedir) · [Kurulum](#kurulum) · [Beceri Kataloğu](#beceri-kataloğu) · [Depo Mimarisi](#depo-mimarisi) · [Bir Beceri Nasıl Görünür?](#bir-beceri-nasıl-görünür) · [Katkı Ver](#katkı-ver) · [Güvenlik ve Güven Modeli](#güvenlik-ve-güven-modeli) · [Sık Sorulan Sorular](#sık-sorulan-sorular)

---

## Bu Depo Nedir?

Claude Code, Cursor, Codex CLI, Gemini CLI ve Antigravity gibi AI kodlama ajanları genel amaçlıdır. Belirli bir işte (ör. sızıntısız model kıyaslama, RAG değerlendirme, makale özetleme) her seferinde aynı hataları yapabilirler. Beceri (*skill*), ajana bu işi nasıl yapacağını adım adım, karar kuralları ve çıktı formatıyla anlatan küçük bir Markdown paketidir.

`bkt-ai-skills`, Bilgisayar Kavramları Topluluğu Yapay Zeka Grubu'nun (`Bilgisayar-Kavramlari-Toplulugu`) bu paketleri tek yerde toplayan, standartlara göre doğrulayan ve tek komutla kurulabilir hale getiren açık kaynak deposudur.

Üç ilkemiz:

- **Nicelik değil kalite.** Her kurulu beceri ajanın bağlam penceresinden pay alır. Somut adım, karar kuralı ve çıktı formatı içermeyen genel tavsiyeler kabul edilmez.
- **Doğrulanabilirlik.** Her beceri standart (`skills-ref`), kalite ve güvenlik denetimlerinden geçer; olgunluk seviyesi açıkça etiketlenir.
- **Topluluk sahipliği.** Beceriler gönüllü katkıcılar tarafından yazılır. Bakımcılar kürasyonu ve altyapıyı yürütür.

### Sen kimsin?

| Ben... | Şuradan başla |
|---|---|
| Ajanıma beceri kurmak isteyen kullanıcıyım | [Kurulum](#kurulum) ve [Beceri Kataloğu](#beceri-kataloğu) |
| Beceri yazmak isteyen gönüllüyüm | [Katkı Ver](#katkı-ver) ve [Beceri Anatomisi](./docs/SKILL_ANATOMY.md) |
| Depoyu işleten bakımcıyım | [Depo Mimarisi](#depo-mimarisi) ve [Lansman Kontrol Listesi](./docs/GITHUB_LAUNCH_CHECKLIST.md) |

---

## Beceri Nedir?

Bir beceri, `SKILL.md` dosyası (ve isteğe bağlı `references/`) içeren bir klasördür. Ajan genellikle yalnızca her becerinin `name` ve `description` alanlarını okur; görev bir açıklamayla eşleşirse becerinin gövdesini yükler.

```mermaid
flowchart LR
    A["Ajan başlar"] --> B["Becerilerin name + description alanlarını okur"]
    B --> C{"Görev bir açıklamayla eşleşiyor mu?"}
    C -- Evet --> D["SKILL.md gövdesini yükler"]
    D --> E["Gerekirse references/ dosyalarını okur"]
    C -- Hayır --> F["Beceriyi yüklemez"]
```

Bu yüzden iyi bir beceri küçük ve odaklıdır; `description` alanı ne yaptığını ve ne zaman tetikleneceğini net söyler. Ayrıntı için [Beceri Nedir?](./docs/WHAT_IS_A_SKILL.md) ve [Beceri Anatomisi](./docs/SKILL_ANATOMY.md) belgelerine bakın.

---

## Kurulum

### 1. `npx skills add` (Tüm Ajanlar — Önerilen)

```bash
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --list
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill ml-eda-checklist
```

Beklenen sonuç: Mevcut beceriler listelenir ve seçilen beceri ajanınızın beceri dizinine kurulur.

### 2. Claude Code Marketplace

```text
/plugin marketplace add Bilgisayar-Kavramlari-Toplulugu/ai-skills
```

Beklenen sonuç: `bkt-ai-skills-all` tam paketi ve kategori bazlı alt paketler `/plugin` menüsünde seçilebilir hale gelir.

### 3. Manuel Kopyalama

```bash
git clone --depth 1 https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills.git
cp -r ai-skills/skills/ml-eda-checklist .claude/skills/
```

Beklenen sonuç: `SKILL.md` ve varsa `references/` dosyaları proje içi beceri dizininize kopyalanır.

> **Üretimde sürüm sabitleyin:** Değişken `main` yerine doğrulanmış bir etiket kullanın, ör. `git clone --depth 1 --branch v0.2.0 ...`

---

## Beceri Kataloğu

<!-- CATALOG:START -->
![Aktif Beceri](https://img.shields.io/badge/aktif_beceri-7-2563eb) **Toplam Aktif Beceri:** 7 · **Dolu Kategori:** 7 / 11

### Mevcut Beceriler

| Beceri | Kategori | Dil | Olgunluk | Özet | Kurulum |
|---|---|---|---|---|---|
| [`ml-eda-checklist`](./skills/ml-eda-checklist/SKILL.md) | [Veri Bilimi & Analitik](./catalog/data-science.md) | EN | `community` | Structured exploratory data analysis checklist for tabular datasets. | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill ml-eda-checklist` |
| [`hackathon-24h-mvp-kit`](./skills/hackathon-24h-mvp-kit/SKILL.md) | [Hackathon, Kariyer & Topluluk](./catalog/hackathon-and-community.md) | TR | `community` | 24 saatlik AI hackathonları için acımasız kapsam kesme, saat bazlı çalışma planı, canlı demo/pitch iskeleti ve sık görülen son-dakika... | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill hackathon-24h-mvp-kit` |
| [`rag-eval-checklist`](./skills/rag-eval-checklist/SKILL.md) | [LLM, RAG & AI Ajanları](./catalog/llm-and-agents.md) | EN | `community` | End-to-end RAG evaluation checklist separating retrieval metrics from generation faithfulness, golden dataset curation, and... | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill rag-eval-checklist` |
| [`ml-model-benchmark`](./skills/ml-model-benchmark/SKILL.md) | [Makine Öğrenmesi & Derin Öğrenme](./catalog/machine-learning.md) | EN | `community` | Fair and reproducible ML model benchmarking workflow for tabular and classical ML tasks. | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill ml-model-benchmark` |
| [`skill-creator-bkt`](./skills/skill-creator-bkt/SKILL.md) | [Meta-Skills & Ajan Mühendisliği](./catalog/meta-skills.md) | TR | `community` | Guide for authoring high-quality, standards-compliant skills for the bkt-ai-skills repository. | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill skill-creator-bkt` |
| [`paper-summarizer-tr`](./skills/paper-summarizer-tr/SKILL.md) | [Akademik Araştırma & Makale](./catalog/research-and-academic.md) | TR | `community` | Akademik makaleleri (arXiv, PDF, metin) metodoloji, veri seti, deney düzeneği, kısıtlar ve yeniden üretilebilirlik odaklı... | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill paper-summarizer-tr` |
| [`uv-ruff-pytest-starter`](./skills/uv-ruff-pytest-starter/SKILL.md) | [Yazılım Geliştirme & AI Araçları](./catalog/software-and-devtools.md) | EN | `community` | Modern Python project scaffolding checklist using uv, pyproject.toml, src-layout, ruff, pytest, and pre-commit. | `npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill uv-ruff-pytest-starter` |

### Aktif Kategoriler

| Kategori | Aktif Beceri | Kapsam |
|---|---:|---|
| [Veri Bilimi & Analitik](./catalog/data-science.md) | 1 | EDA, veri temizleme, istatistiksel testler, görselleştirme, SQL ve zaman serisi |
| [Makine Öğrenmesi & Derin Öğrenme](./catalog/machine-learning.md) | 1 | Model kıyaslama, özellik mühendisliği, sınıf dengesizliği, PyTorch ve HPO |
| [LLM, RAG & AI Ajanları](./catalog/llm-and-agents.md) | 1 | RAG değerlendirme, vektör DB, ajan mimarisi, MCP sunucu yazımı ve Türkçe NLP |
| [Akademik Araştırma & Makale](./catalog/research-and-academic.md) | 1 | Literatür taraması, yapılandırılmış makale özeti, tekrarlanabilirlik ve LaTeX |
| [Yazılım Geliştirme & AI Araçları](./catalog/software-and-devtools.md) | 1 | Python proje kurulumu (uv/ruff/pytest), Git/PR inceleme, dokümantasyon ve API |
| [Meta-Skills & Ajan Mühendisliği](./catalog/meta-skills.md) | 1 | SKILL.md üretimi, AGENTS.md oluşturma, sistem promptu ve değerlendirme rubriği |
| [Hackathon, Kariyer & Topluluk](./catalog/hackathon-and-community.md) | 1 | 24 saatlik AI MVP kiti, demo/pitch hazırlığı, teknik yazı ve mülakat koçluğu |

### Yol Haritası (Katkıya Açık Kategoriler)

Henüz beceri eklenmemiş alanlar ve planlanan beceri adayları için [Yol Haritası](./docs/ROADMAP.md) belgesine göz atın: [Bilgisayarlı Görü, Ses & Multimodal](./catalog/vision-and-audio.md), [MLOps, Deploy & Veri Mühendisliği](./catalog/mlops-and-data-eng.md), [Sektörel / Alan Bazlı AI](./catalog/domain-ai.md), [Diğer & Kuluçka (Incubator)](./catalog/other.md).
<!-- CATALOG:END -->

---

## Depo Mimarisi

### Klasör Yapısı

```text
bkt-ai-skills/
├── skills/                     # ASIL İÇERİK: her beceri tek bir klasör (düz yapı)
│   └── <beceri-adi>/
│       ├── SKILL.md            # zorunlu: frontmatter + talimatlar (<= 500 satır)
│       ├── references/         # isteğe bağlı: uzun referans Markdown dosyaları
│       └── scripts/            # isteğe bağlı: yalnızca Python (.py), testli
├── evals/
│   └── <beceri-adi>/cases.yaml # tetikleme / kapsam-dışı test vakaları
├── tests/
│   ├── _meta/                  # depo geneli şema, kalite, güvenlik testleri
│   └── <beceri-adi>/           # yalnızca scripts/ içeren beceriler için birim testleri
├── template/skill-template/    # yeni beceri için başlangıç şablonu
├── catalog/                    # OTOMATİK: kategori sayfaları (elle düzenlenmez)
├── docs/                       # rehberler, olgunluk ölçütleri, yol haritası
│   └── roadmap-issues/         # planlanan beceriler için Issue taslakları
├── scripts/                    # build_catalog.py, categories.py, check_pr_scope.py
├── .claude-plugin/             # plugin.json + OTOMATİK marketplace.json
├── plugin.json                 # Agent Plugins manifesti
├── .github/                    # workflow'lar, Issue/PR şablonları, CODEOWNERS, dependabot
├── AGENTS.md CLAUDE.md GEMINI.md   # bu depoda çalışan ajanlar için kurallar
├── CONTRIBUTING.md SECURITY.md SUPPORT.md CODE_OF_CONDUCT.md CHANGELOG.md LICENSE
├── pyproject.toml uv.lock      # doğrulama araçları (uv)
└── README.md README.en.md
```

### Tasarım Kararları

- **Düz `skills/` yapısı (Mimari A).** Beceriler kategori klasörlerine bölünmez; kategori yalnızca `metadata.category` alanındadır. Bu, ajan CLI'larının ve eklenti sistemlerinin becerileri sorunsuz bulmasını sağlar ve bir becerinin kategorisi değişse bile dosya yolu değişmez.
- **Üretilen dosyalar elle yazılmaz.** `catalog/*.md`, README'deki katalog bloğu ve `.claude-plugin/marketplace.json`, `scripts/build_catalog.py` tarafından becerilerin frontmatter'ından deterministik olarak üretilir. Böylece paralel PR'lar çakışmaz.
- **Tek doğruluk kaynağı.** Kategori listesi yalnızca `scripts/categories.py` içindedir; katalog, testler ve marketplace buradan beslenir.
- **Kanıt dosyaları.** Her becerinin tetikleme vakaları `evals/<beceri-adi>/cases.yaml` içinde tutulur; olgunluk seviyesi bu kanıta bağlıdır.

### Kim Neyi Değiştirir?

| Yol | Kim | Not |
|---|---|---|
| `skills/<ad>/`, `tests/<ad>/`, `evals/<ad>/` | Gönüllü katkıcı | PR başına tek beceri |
| `scripts/`, `tests/_meta/`, `.github/`, `pyproject.toml`, `uv.lock`, kök belgeler, `docs/` | Bakımcı | `maintainer-core` etiketli PR |
| `catalog/`, README katalog bloğu, `.claude-plugin/marketplace.json` | Otomatik (bot) | Elle düzenlenmez |

### Otomasyon Akışı

```mermaid
flowchart TD
    PR["Katkıcı PR: skills/ + tests/ + evals/"] --> G["Kapsam Kontrolü (scripts/check_pr_scope.py)"]
    G --> Q["Meta, Spec, Kalite ve Güvenlik Testleri (pytest + ruff + skills-ref)"]
    G --> S["Güvenlik Tarayıcısı (cisco-ai-skill-scanner)"]
    Q --> R["Bakımcı İncelemesi (CODEOWNERS)"]
    S --> R
    R -->|Squash Merge| M["main Dalı"]
    M --> B["update-catalog.yml: katalog ve marketplace için Bot PR"]
```

Ayrıntılar için [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md).

---

## Bir Beceri Nasıl Görünür?

En küçük geçerli beceri: `skills/ornek-beceri-adi/SKILL.md`

````markdown
---
name: ornek-beceri-adi
description: Ne yaptığını ve ne zaman tetikleneceğini net anlatan kısa açıklama.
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

# Beceri Başlığı

## Ne Zaman Kullanılır / Kapsam Dışı
## Adım Adım İş Akışı
## Çıktı Formatı
## Örnek Test İstemleri
````

Kritik kurallar: `name` klasör adıyla aynı olmalı (`kebab-case`), `metadata` altındaki tüm değerler düz metin olmalı ve dosya 500 satırı geçmemelidir. Tam açıklama: [Beceri Anatomisi](./docs/SKILL_ANATOMY.md).

---

## Katkı Ver

Katkı vermek için kod bilmen gerekmez: iyi bir beceri çoğunlukla iyi yazılmış bir Markdown dosyasıdır. Bu depo gönüllülerle büyür; boş kategoriler senin katkını bekliyor.

### Adım Adım

1. **Issue aç.** [Yeni Beceri Önerisi](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/issues/new?template=skill-proposal.yml) şablonunu doldur ya da hazır [`good-first-skill`](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/issues?q=is%3Aissue+is%3Aopen+label%3Agood-first-skill) görevlerinden birini seç. Küçük hata düzeltmeleri için doğrudan PR açabilirsin.
2. **Onayı bekle.** Bakımcı kapsam ve çakışma kontrolü yapıp `approved-for-pr` etiketini verir.
3. **Fork'la ve şablonu kopyala.** `template/skill-template/` içeriğini `skills/<beceri-adi>/` altına kopyala.
4. **Yaz.** `SKILL.md` içindeki 4 zorunlu bölümü doldur ve `evals/<beceri-adi>/cases.yaml` ekle (en az 2 tetiklenmeli, 1 tetiklenmemeli vaka).
5. **Yerelde doğrula** (aşağıdaki komutlar) ve PR aç. PR başına tek beceri.
6. **İnceleme ve merge.** CI + bakımcı incelemesi sonrası merge edilir; katalog ve README tablosunu bot günceller. Üretilen dosyalara dokunma.

### Yerel Doğrulama

```bash
uv sync
uv run ruff check scripts tests
uv run pytest tests -v
uv run skills-ref validate skills/<beceri-adi>
uv run python scripts/build_catalog.py --dry-run
```

### Neler Kabul Edilmez?

Genel "ChatGPT ipucu" metinleri, mevcut becerinin yalnızca dili/başlığı değişmiş kopyaları, reklam/link çöplüğü, net tetikleme sınırı olmayan "her şeyi yapan" beceriler ve telifli veya GPL kaynaklı içerik. Çeviri eklemek istersen `metadata.translation_of` alanını kullan. Ayrıntı: [`CONTRIBUTING.md`](./CONTRIBUTING.md).

### Hangi Alanlarda Katkı Aranıyor?

Katalogdaki boş kategoriler ve [Yol Haritası](./docs/ROADMAP.md) içindeki hazır [Issue taslakları](./docs/roadmap-issues) en iyi başlangıç noktasıdır. Listede olmayan bir niş konu için `metadata.category: other` (kuluçka) kullanılabilir; aynı konuda 3 kaliteli beceri biriktiğinde yeni resmi kategoriye terfi eder.

### Olgunluk Seviyeleri

| Seviye | Anlamı |
|---|---|
| `incubator` | Deneysel; CI ve güvenlik taramasını geçer, `evals/` vakaları vardır |
| `community` | Ek olarak insan incelemesi almıştır |
| `verified` | Yalnızca bakımcı verir; gerçek ajan oturumunda denendiğine dair kayıt gerektirir |

Ölçütler: [`docs/MATURITY_LEVELS.md`](./docs/MATURITY_LEVELS.md).

---

## Güvenlik ve Güven Modeli

Her PR şu kontrollerden geçer:

1. **Kapsam kontrolü:** Dış PR'ların tek bir beceriye ait yollara dokunmasını denetler. Bu bir inceleme yardımcısıdır; asıl bariyer `CODEOWNERS` onayıdır.
2. **Standart ve kalite testleri:** `skills-ref validate`, satır limiti, kırık link, tazelik (`last_verified`) ve `evals/` şema denetimi.
3. **Statik güvenlik testleri:** Görünmez Unicode/BiDi, *prompt injection* kalıpları, gizli anahtarlar ve Python AST kontrolleri.
4. **`cisco-ai-skill-scanner`:** Ayrı bir tarayıcı katmanı (SARIF raporu).
5. **İnsan incelemesi:** Merge için bakımcı onayı gerekir.

**Dürüst sınır:** Statik testler kasıtlı bir saldırgana karşı tek başına garanti değildir; asıl savunma insan incelemesi ve tarayıcıdır. Şüpheli bir beceri bulursan herkese açık Issue yerine [`SECURITY.md`](./SECURITY.md) yönergesini izle. Kurmadan önce becerinin `SKILL.md` ve `scripts/` içeriğini okumanı öneririz.

---

## Sık Sorulan Sorular

- **Hangi ajanlarla çalışır?** `SKILL.md` standardını destekleyen ajanlarla (Claude Code, Cursor, Codex CLI, Gemini CLI, Antigravity ve `npx skills` uyumlu araçlar). Ajanınızın beceri desteğini kendi belgelerinden doğrulayın.
- **Beceri yazmak için kod bilmem gerekir mi?** Hayır. Çoğu beceri yalnızca Markdown'dır. `scripts/` isteğe bağlıdır ve yalnızca testli Python kabul edilir.
- **Neden her beceri ayrı klasörde ve kategori klasörü yok?** Düz yapı ajan araçlarıyla uyumludur ve kategori değişse de yol sabit kalır. Kategori `metadata.category` alanındadır.
- **`verified` etiketini nasıl alırım?** Yalnızca bakımcı verir. Becerinin gerçek bir ajan oturumunda denendiğine dair kaydı `evals/<ad>/cases.yaml` içindeki `verified_observations` alanına eklemek gerekir.
- **Mevcut bir becerinin çevirisini ekleyebilir miyim?** Evet; `metadata.translation_of` alanıyla orijinale bağla.
- **Katalog neden README'de otomatik güncelleniyor?** Böylece katkıcı PR'ları ortak dosyalara dokunmaz ve çakışma olmaz; merge sonrası bot günceller.

---

## Lisans ve Topluluk

- **Lisans:** [MIT](./LICENSE)
- **Destek ve iletişim:** [`SUPPORT.md`](./SUPPORT.md) · [Discussions](https://github.com/Bilgisayar-Kavramlari-Toplulugu/ai-skills/discussions) · [Bilgisayar-Kavramlari-Toplulugu](https://github.com/Bilgisayar-Kavramlari-Toplulugu)
- **Davranış kuralları:** [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
