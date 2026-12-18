"""Single source of truth for skill categories and metadata enums."""

from __future__ import annotations

from dataclasses import dataclass

REPO_OWNER = "Bilgisayar-Kavramlari-Toplulugu"
REPO_NAME = "ai-skills"


@dataclass(frozen=True)
class CategoryDef:
    """Definition for an official skill catalog category."""

    id: str
    title_tr: str
    description_tr: str
    bundle_name: str


CATEGORIES: tuple[CategoryDef, ...] = (
    CategoryDef(
        id="data-science",
        title_tr="Veri Bilimi & Analitik",
        description_tr=(
            "EDA, veri temizleme, istatistiksel testler, görselleştirme, SQL ve zaman serisi"
        ),
        bundle_name="bkt-data-science",
    ),
    CategoryDef(
        id="machine-learning",
        title_tr="Makine Öğrenmesi & Derin Öğrenme",
        description_tr="Model kıyaslama, özellik mühendisliği, sınıf dengesizliği, PyTorch ve HPO",
        bundle_name="bkt-machine-learning",
    ),
    CategoryDef(
        id="llm-and-agents",
        title_tr="LLM, RAG & AI Ajanları",
        description_tr=(
            "RAG değerlendirme, vektör DB, ajan mimarisi, MCP sunucu yazımı ve Türkçe NLP"
        ),
        bundle_name="bkt-llm-and-agents",
    ),
    CategoryDef(
        id="vision-and-audio",
        title_tr="Bilgisayarlı Görü, Ses & Multimodal",
        description_tr="OpenCV, nesne tespiti, OCR, Whisper/TTS ve multimodal iş akışları",
        bundle_name="bkt-vision-and-audio",
    ),
    CategoryDef(
        id="mlops-and-data-eng",
        title_tr="MLOps, Deploy & Veri Mühendisliği",
        description_tr="FastAPI/Streamlit/Gradio, Docker ML, deney takibi, ETL ve quantization",
        bundle_name="bkt-mlops-and-data-eng",
    ),
    CategoryDef(
        id="research-and-academic",
        title_tr="Akademik Araştırma & Makale",
        description_tr=(
            "Literatür taraması, yapılandırılmış makale özeti, tekrarlanabilirlik ve LaTeX"
        ),
        bundle_name="bkt-research-and-academic",
    ),
    CategoryDef(
        id="software-and-devtools",
        title_tr="Yazılım Geliştirme & AI Araçları",
        description_tr=(
            "Python proje kurulumu (uv/ruff/pytest), Git/PR inceleme, dokümantasyon ve API"
        ),
        bundle_name="bkt-software-and-devtools",
    ),
    CategoryDef(
        id="meta-skills",
        title_tr="Meta-Skills & Ajan Mühendisliği",
        description_tr=(
            "SKILL.md üretimi, AGENTS.md oluşturma, sistem promptu ve değerlendirme rubriği"
        ),
        bundle_name="bkt-meta-skills",
    ),
    CategoryDef(
        id="hackathon-and-community",
        title_tr="Hackathon, Kariyer & Topluluk",
        description_tr=(
            "24 saatlik AI MVP kiti, demo/pitch hazırlığı, teknik yazı ve mülakat koçluğu"
        ),
        bundle_name="bkt-hackathon-and-community",
    ),
    CategoryDef(
        id="domain-ai",
        title_tr="Sektörel / Alan Bazlı AI",
        description_tr="Finans, sağlık/biyoinformatik, savunma/sinyal, e-ticaret ve EdTech",
        bundle_name="bkt-domain-ai",
    ),
    CategoryDef(
        id="other",
        title_tr="Diğer & Kuluçka (Incubator)",
        description_tr="Robotik/ROS2, oyun AI, Edge/IoT AI ve yeni niş alanlar (3+ beceride terfi)",
        bundle_name="bkt-other",
    ),
)

CATEGORY_MAP: dict[str, CategoryDef] = {cat.id: cat for cat in CATEGORIES}
ALLOWED_CATEGORIES: frozenset[str] = frozenset(CATEGORY_MAP.keys())
ALLOWED_LANGUAGES: frozenset[str] = frozenset({"tr", "en"})
ALLOWED_MATURITY: frozenset[str] = frozenset({"verified", "community", "incubator"})
ALLOWED_STATUS: frozenset[str] = frozenset({"active", "deprecated"})
