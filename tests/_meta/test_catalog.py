"""Unit tests for catalog, README, and marketplace generation (scripts/build_catalog.py)."""

from __future__ import annotations

from pathlib import Path

from scripts import build_catalog
from scripts.categories import CATEGORIES


def _write_sample_skill(root: Path, name: str, category: str, desc: str) -> None:
    skill_dir = root / "skills" / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(
        f"---\n"
        f"name: {name}\n"
        f"description: {desc}\n"
        f"license: MIT\n"
        f"metadata:\n"
        f"  category: {category}\n"
        f'  language: "en"\n'
        f'  tags: "sample,test"\n'
        f'  author: "tester"\n'
        f'  version: "1.0.0"\n'
        f'  maturity: "community"\n'
        f'  status: "active"\n'
        f'  last_verified: "2026-12"\n'
        f"---\n\n# {name}\n",
        encoding="utf-8",
        newline="\n",
    )


def test_truncate_summary_handles_sentences_and_long_text() -> None:
    """Truncate summaries cleanly to first sentence or <=140 chars."""
    short = "First sentence here. Second sentence omitted."
    assert build_catalog.truncate_summary(short) == "First sentence here."

    long_single = " ".join(["word"] * 40)
    truncated = build_catalog.truncate_summary(long_single, max_len=60)
    assert len(truncated) <= 60
    assert truncated.endswith("...")


def test_readme_block_lists_skills_and_hides_empty_categories_from_main_table() -> None:
    """Ensure README block renders skills directly and moves empty categories to roadmap line."""
    skills_by_cat: dict[str, list[build_catalog.SkillEntry]] = {cat.id: [] for cat in CATEGORIES}
    skills_by_cat["data-science"].append(
        build_catalog.SkillEntry(
            name="eda-helper",
            description="Quick tabular audit. Use before training.",
            category="data-science",
            language="en",
            tags=("eda",),
            author="tester",
            version="1.0.0",
            maturity="community",
            status="active",
            last_verified="2026-12",
            rel_dir="./skills/eda-helper",
        )
    )
    block = build_catalog.render_readme_catalog_block(skills_by_cat)
    assert "| [`eda-helper`](./skills/eda-helper/SKILL.md) |" in block
    assert "| [Veri Bilimi & Analitik](./catalog/data-science.md) | 1 |" in block
    assert "| [Sektörel / Alan Bazlı AI](./catalog/domain-ai.md) | 0 |" not in block
    assert "Yol Haritası (Katkıya Açık Kategoriler)" in block


def test_build_catalog_check_detects_drift(tmp_path: Path) -> None:
    """Ensure --check returns 1 on stale output and 0 after regeneration."""
    (tmp_path / "plugin.json").write_text('{"name":"bkt-ai-skills","version":"0.1.0"}', "utf-8")
    (tmp_path / "README.md").write_text(
        "# Test\n\n<!-- CATALOG:START -->\nstale\n<!-- CATALOG:END -->\n",
        encoding="utf-8",
        newline="\n",
    )
    _write_sample_skill(tmp_path, "demo-skill", "data-science", "First sentence. Second sentence.")

    assert build_catalog.run(tmp_path, check=True) == 1
    assert build_catalog.run(tmp_path) == 0
    assert build_catalog.run(tmp_path, check=True) == 0
