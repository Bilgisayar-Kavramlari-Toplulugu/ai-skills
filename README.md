# `bkt-ai-skills` — BKT Yapay Zeka Grubu Açık Kaynak Ajan Becerileri

Bilgisayar Kavramları Topluluğu Yapay Zeka Grubu (`bkt`) tarafından geliştirilen; **Antigravity**, **Claude Code**, **Cursor**, **Codex CLI**, **Gemini CLI** ve **`npx skills add`** destekleyen tüm AI ajanlarıyla uyumlu açık kaynak beceri (Agent Skills) deposu.

---

## Hızlı Kurulum

### Tek Komutla Tüm veya Tekil Beceri Kurulumu (`npx skills add`)

```bash
# Depodaki tüm becerileri listele
npx skills add bkt-ai-community/bkt-ai-skills --list

# Belirli bir beceriyi kur (ör. ml-eda-checklist)
npx skills add bkt-ai-community/bkt-ai-skills --skill ml-eda-checklist
```

### Claude Code Eklenti Pazarı (Kategori Paketleriyle)

```text
/plugin marketplace add bkt-ai-community/bkt-ai-skills
```

> Kurulum sonrası tüm becerileri tek seferde (`bkt-ai-skills-all`) veya kategori paketlerini (ör. `bkt-data-science`, `bkt-meta-skills`) ayrı ayrı etkinleştirebilirsiniz.

### Agent Plugins 1.0

Kök dizindeki [`plugin.json`](./plugin.json) dosyası [Agent Plugins 1.0](https://agent-plugins.org) standardıyla uyumludur ve destekleyen ajanlarda doğrudan eklenti olarak kullanılabilir.

---

## Beceri Kataloğu

> Aşağıdaki tablo `scripts/build_catalog.py` tarafından otomatik güncellenir. Bir kategorinin adına tıklayarak o alandaki tüm becerileri tek sayfada inceleyebilirsiniz.

<!-- CATALOG:START -->
**Toplam Aktif Beceri:** 4 · **Kategori Sayısı:** 11

| Kategori | Aktif Beceri | Kapsam |
|---|---:|---|
| [Veri Bilimi & Analitik](./catalog/data-science.md) | 1 | EDA, veri temizleme, istatistiksel testler, görselleştirme, SQL ve zaman serisi |
| [Makine Öğrenmesi & Derin Öğrenme](./catalog/machine-learning.md) | 1 | Model kıyaslama, özellik mühendisliği, sınıf dengesizliği, PyTorch ve HPO |
| [LLM, RAG & AI Ajanları](./catalog/llm-and-agents.md) | 0 | RAG değerlendirme, vektör DB, ajan mimarisi, MCP sunucu yazımı ve Türkçe NLP |
| [Bilgisayarlı Görü, Ses & Multimodal](./catalog/vision-and-audio.md) | 0 | OpenCV, nesne tespiti, OCR, Whisper/TTS ve multimodal iş akışları |
| [MLOps, Deploy & Veri Mühendisliği](./catalog/mlops-and-data-eng.md) | 0 | FastAPI/Streamlit/Gradio, Docker ML, deney takibi, ETL ve quantization |
| [Akademik Araştırma & Makale](./catalog/research-and-academic.md) | 1 | Literatür taraması, yapılandırılmış makale özeti, tekrarlanabilirlik ve LaTeX |
| [Yazılım Geliştirme & AI Araçları](./catalog/software-and-devtools.md) | 0 | Python proje kurulumu (uv/ruff/pytest), Git/PR inceleme, dokümantasyon ve API |
| [Meta-Skills & Ajan Mühendisliği](./catalog/meta-skills.md) | 1 | SKILL.md üretimi, AGENTS.md oluşturma, sistem promptu ve değerlendirme rubriği |
| [Hackathon, Kariyer & Topluluk](./catalog/hackathon-and-community.md) | 0 | 24 saatlik AI MVP kiti, demo/pitch hazırlığı, teknik yazı ve mülakat koçluğu |
| [Sektörel / Alan Bazlı AI](./catalog/domain-ai.md) | 0 | Finans, sağlık/biyoinformatik, savunma/sinyal, e-ticaret ve EdTech |
| [Diğer & Kuluçka (Incubator)](./catalog/other.md) | 0 | Robotik/ROS2, oyun AI, Edge/IoT AI ve yeni niş alanlar (3+ beceride terfi) |
<!-- CATALOG:END -->

---

## Kalite, Güvenlik ve Yönetişim

Bu repo herkesin doğrudan dosya atabildiği kontrolsüz bir prompt çöplüğü değildir. Her katkı **5 katmanlı** bir kalite ve güvenlik süzgecinden geçer:

- **Issue-First Kapsam Kapısı**: Yeni beceriler önce [`skill-proposal.yml`](./.github/ISSUE_TEMPLATE/skill-proposal.yml) ile onaylanır; tek paragraflık genel promptlar ve kopyalar elenir.
- **Otomatik Standart Doğrulama**: Resmi `skills-ref validate`, `<= 500` satır limiti, kırık link ve benzerlik kontrolü.
- **Sıfır-Tolerans Güvenlik Taraması**: Görünmez Unicode/BiDi (Trojan Source), *prompt injection*, secret sızıntısı, Python AST ve `cisco-ai-skill-scanner` kontrolleri.
- **Olgunluk Seviyeleri**: `verified` (çekirdek ekipçe gerçek ajanlarda test edilmiş) · `community` (CI + insan incelemesi geçmiş) · `incubator` (`other`/deneysel).
- **Korumalı `main` Dalı**: Tüm değişiklikler PR, en az 1 onay, `CODEOWNERS` ve **Squash and merge** kurallarıyla alınır; merge sonrası katalog ve `README.md` otomatik güncellenir.

Detaylar için [`CONTRIBUTING.md`](./CONTRIBUTING.md) ve [`SECURITY.md`](./SECURITY.md) belgelerine göz atın.

---

## Lisans

Bu depo [MIT Lisansı](./LICENSE) altında açık kaynaklıdır.
