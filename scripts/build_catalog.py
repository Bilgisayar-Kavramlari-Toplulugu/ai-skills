"""Deterministic generator for catalog/*.md, README.md, and marketplace.json."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

try:
    from scripts.categories import (
        CATEGORIES,
        CATEGORY_MAP,
        REPO_NAME,
        REPO_OWNER,
        CategoryDef,
    )
except ModuleNotFoundError:  # pragma: no cover - direct script execution fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from scripts.categories import (
        CATEGORIES,
        CATEGORY_MAP,
        REPO_NAME,
        REPO_OWNER,
        CategoryDef,
    )

CATALOG_START_MARKER = "<!-- CATALOG:START -->"
CATALOG_END_MARKER = "<!-- CATALOG:END -->"

MATURITY_LABELS: dict[str, str] = {
    "verified": "`verified`",
    "community": "`community`",
    "incubator": "`incubator`",
}

LANGUAGE_LABELS: dict[str, str] = {
    "tr": "TR",
    "en": "EN",
}


@dataclass(frozen=True)
class SkillEntry:
    """Normalized representation of a skill parsed from skills/<name>/SKILL.md."""

    name: str
    description: str
    category: str
    language: str
    tags: tuple[str, ...]
    author: str
    version: str
    maturity: str
    status: str
    last_verified: str
    rel_dir: str


def parse_frontmatter(skill_md_path: Path) -> dict[str, Any]:
    """Parse leading YAML frontmatter from a SKILL.md file."""
    text = skill_md_path.read_text(encoding="utf-8")
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        raise ValueError(f"{skill_md_path}: missing opening '---' YAML frontmatter fence")

    end_idx = normalized.find("\n---\n", 4)
    if end_idx == -1:
        if normalized.endswith("\n---"):
            end_idx = len(normalized) - 4
        else:
            raise ValueError(f"{skill_md_path}: missing closing '---' YAML frontmatter fence")

    raw_yaml = normalized[4:end_idx]
    data = yaml.safe_load(raw_yaml)
    if not isinstance(data, dict):
        raise ValueError(f"{skill_md_path}: frontmatter must parse to a YAML mapping")
    return data


def _escape_md_cell(value: str) -> str:
    """Escape pipe characters and collapse newlines for Markdown table cells."""
    return " ".join(value.replace("|", "\\|").splitlines()).strip()


def truncate_summary(description: str, max_len: int = 140) -> str:
    """Truncate a skill description to its first sentence or max_len characters."""
    cleaned = _escape_md_cell(description)
    if not cleaned:
        return "-"
    first_sentence = cleaned.split(". ", 1)[0].strip()
    if len(first_sentence) <= max_len:
        return first_sentence if first_sentence.endswith(".") else f"{first_sentence}."
    cutoff = cleaned[: max_len - 3].rsplit(" ", 1)[0].rstrip(".,;:")
    return f"{cutoff}..."


def load_skills(repo_root: Path) -> list[SkillEntry]:
    """Discover and parse all skills under skills/<skill-name>/SKILL.md."""
    skills_dir = repo_root / "skills"
    if not skills_dir.exists():
        return []

    entries: list[SkillEntry] = []
    for child in sorted(skills_dir.iterdir(), key=lambda p: p.name):
        if not child.is_dir():
            continue
        skill_md = child / "SKILL.md"
        if not skill_md.is_file():
            raise ValueError(f"Missing SKILL.md inside {child}")

        fm = parse_frontmatter(skill_md)
        meta = fm.get("metadata")
        if not isinstance(meta, dict):
            raise ValueError(f"{skill_md}: 'metadata' mapping is required")

        category = str(meta.get("category", "")).strip()
        if category not in CATEGORY_MAP:
            raise ValueError(f"{skill_md}: unknown category '{category}'")

        raw_tags = str(meta.get("tags", "")).strip()
        tags = tuple(tag.strip() for tag in raw_tags.split(",") if tag.strip())

        entries.append(
            SkillEntry(
                name=str(fm.get("name", child.name)).strip(),
                description=str(fm.get("description", "")).strip(),
                category=category,
                language=str(meta.get("language", "en")).strip(),
                tags=tags,
                author=str(meta.get("author", "")).strip(),
                version=str(meta.get("version", "0.1.0")).strip(),
                maturity=str(meta.get("maturity", "community")).strip(),
                status=str(meta.get("status", "active")).strip(),
                last_verified=str(meta.get("last_verified", "")).strip(),
                rel_dir=f"./skills/{child.name}",
            )
        )

    return sorted(entries, key=lambda s: (s.status != "active", s.name))


def render_category_page(category: CategoryDef, skills: list[SkillEntry]) -> str:
    """Render a deterministic Turkish catalog page for one category."""
    active_count = sum(1 for s in skills if s.status == "active")
    lines: list[str] = [
        f"# {category.title_tr}",
        "",
        f"> **Kategori ID:** `{category.id}` · **Aktif Beceri:** {active_count} · "
        f"**Paket:** `{category.bundle_name}`",
        "",
        f"{category.description_tr}.",
        "",
    ]

    if category.id == "other":
        lines.extend(
            [
                "> **Kuluçka → Terfi Kuralı:** Bu alanda aynı alt konuda **3 veya daha fazla "
                "kaliteli beceri** biriktiğinde, bakımcı kararıyla yeni bir resmi kategori açılır "
                "ve yalnızca ilgili `metadata.category` alanı güncellenir.",
                "",
            ]
        )

    if not skills:
        lines.extend(
            [
                "Bu kategoride henüz onaylı bir beceri bulunmuyor.",
                "",
                "İlk katkıyı yapmak ister misin? [Yol Haritası](../docs/ROADMAP.md) "
                "veya [Yeni Skill Önerisi]"
                f"(https://github.com/{REPO_OWNER}/{REPO_NAME}/issues/new"
                "?template=skill-proposal.yml) "
                "ile başlayabilirsin.",
                "",
            ]
        )
    else:
        lines.extend(
            [
                "| Beceri | Dil | Olgunluk | Durum | Etiketler | Açıklama |",
                "|---|---|---|---|---|---|",
            ]
        )
        for skill in skills:
            link = f"[`{skill.name}`](../skills/{skill.name}/SKILL.md)"
            lang = LANGUAGE_LABELS.get(skill.language, skill.language.upper())
            maturity = MATURITY_LABELS.get(skill.maturity, f"`{skill.maturity}`")
            status = "`active`" if skill.status == "active" else "`deprecated`"
            tags = ", ".join(f"`{t}`" for t in skill.tags) if skill.tags else "-"
            desc = _escape_md_cell(skill.description)
            lines.append(f"| {link} | {lang} | {maturity} | {status} | {tags} | {desc} |")

        lines.extend(
            [
                "",
                "## Hızlı Tekil Kurulum",
                "",
                "```bash",
            ]
        )
        for skill in skills:
            if skill.status == "active":
                lines.append(f"npx skills add {REPO_OWNER}/{REPO_NAME} --skill {skill.name}")
        lines.extend(["```", ""])

    lines.extend(["---", "", "[← Ana Sayfaya Dön](../README.md)", ""])
    return "\n".join(lines)


def render_readme_catalog_block(skills_by_cat: dict[str, list[SkillEntry]]) -> str:
    """Render the auto-generated skills and populated categories block for README.md."""
    all_active = sorted(
        (s for cat_skills in skills_by_cat.values() for s in cat_skills if s.status == "active"),
        key=lambda s: (s.category, s.name),
    )
    populated_cats = [
        cat
        for cat in CATEGORIES
        if any(s.status == "active" for s in skills_by_cat.get(cat.id, []))
    ]
    empty_cats = [
        cat
        for cat in CATEGORIES
        if not any(s.status == "active" for s in skills_by_cat.get(cat.id, []))
    ]

    lines: list[str] = [
        CATALOG_START_MARKER,
        f"![Aktif Beceri](https://img.shields.io/badge/aktif_beceri-{len(all_active)}-2563eb) "
        f"**Toplam Aktif Beceri:** {len(all_active)} · "
        f"**Dolu Kategori:** {len(populated_cats)} / {len(CATEGORIES)}",
        "",
        "### Mevcut Beceriler",
        "",
        "| Beceri | Kategori | Dil | Olgunluk | Özet | Kurulum |",
        "|---|---|---|---|---|---|",
    ]

    for skill in all_active:
        cat_title = CATEGORY_MAP[skill.category].title_tr
        skill_link = f"[`{skill.name}`](./skills/{skill.name}/SKILL.md)"
        cat_link = f"[{cat_title}](./catalog/{skill.category}.md)"
        lang = LANGUAGE_LABELS.get(skill.language, skill.language.upper())
        maturity = MATURITY_LABELS.get(skill.maturity, f"`{skill.maturity}`")
        summary = truncate_summary(skill.description)
        install_cmd = f"`npx skills add {REPO_OWNER}/{REPO_NAME} --skill {skill.name}`"
        lines.append(
            f"| {skill_link} | {cat_link} | {lang} | {maturity} | {summary} | {install_cmd} |"
        )

    lines.extend(
        [
            "",
            "### Aktif Kategoriler",
            "",
            "| Kategori | Aktif Beceri | Kapsam |",
            "|---|---:|---|",
        ]
    )

    for cat in populated_cats:
        active_count = sum(1 for s in skills_by_cat.get(cat.id, []) if s.status == "active")
        cat_link = f"[{cat.title_tr}](./catalog/{cat.id}.md)"
        lines.append(f"| {cat_link} | {active_count} | {_escape_md_cell(cat.description_tr)} |")

    if empty_cats:
        roadmap_links = ", ".join(
            f"[{cat.title_tr}](./catalog/{cat.id}.md)" for cat in empty_cats
        )
        lines.extend(
            [
                "",
                "### Yol Haritası (Katkıya Açık Kategoriler)",
                "",
                f"Henüz beceri eklenmemiş alanlar ve planlanan beceri adayları için "
                f"[Yol Haritası](./docs/ROADMAP.md) belgesine göz atın: {roadmap_links}.",
            ]
        )

    lines.append(CATALOG_END_MARKER)
    return "\n".join(lines)


def update_readme_text(existing_readme: str, catalog_block: str) -> str:
    """Replace the delimited catalog block inside README.md."""
    normalized = existing_readme.replace("\r\n", "\n")
    start_idx = normalized.find(CATALOG_START_MARKER)
    end_idx = normalized.find(CATALOG_END_MARKER)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise ValueError(
            f"README.md must contain {CATALOG_START_MARKER} and {CATALOG_END_MARKER} markers"
        )
    end_idx += len(CATALOG_END_MARKER)
    updated = normalized[:start_idx] + catalog_block + normalized[end_idx:]
    if not updated.endswith("\n"):
        updated += "\n"
    return updated


def render_marketplace_json(
    repo_root: Path,
    skills_by_cat: dict[str, list[SkillEntry]],
) -> str:
    """Render deterministic .claude-plugin/marketplace.json with category bundles."""
    plugin_json_path = repo_root / "plugin.json"
    version = "0.1.0"
    if plugin_json_path.is_file():
        plugin_data = json.loads(plugin_json_path.read_text(encoding="utf-8"))
        version = str(plugin_data.get("version", version))

    all_active_paths = sorted(
        s.rel_dir
        for cat_skills in skills_by_cat.values()
        for s in cat_skills
        if s.status == "active"
    )

    plugins: list[dict[str, Any]] = [
        {
            "name": "bkt-ai-skills-all",
            "description": "Tüm aktif BKT AI becerilerini tek paket olarak kurar.",
            "source": "./",
            "strict": False,
            "skills": all_active_paths,
        }
    ]

    for cat in CATEGORIES:
        active_paths = sorted(
            s.rel_dir for s in skills_by_cat.get(cat.id, []) if s.status == "active"
        )
        if not active_paths:
            continue
        plugins.append(
            {
                "name": cat.bundle_name,
                "description": f"{cat.title_tr}: {cat.description_tr}",
                "source": "./",
                "strict": False,
                "skills": active_paths,
            }
        )

    payload = {
        "name": REPO_NAME,
        "owner": {
            "name": REPO_OWNER,
        },
        "metadata": {
            "description": (
                "Bilgisayar Kavramları Topluluğu Yapay Zeka Grubu kategori bazlı Claude Code "
                "beceri paketleri."
            ),
            "version": version,
        },
        "plugins": plugins,
    }
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def compute_expected_files(repo_root: Path) -> dict[Path, str]:
    """Compute all generated file paths and their expected UTF-8 LF contents."""
    skills = load_skills(repo_root)
    skills_by_cat: dict[str, list[SkillEntry]] = {cat.id: [] for cat in CATEGORIES}
    for skill in skills:
        skills_by_cat[skill.category].append(skill)

    expected: dict[Path, str] = {}

    for cat in CATEGORIES:
        cat_path = repo_root / "catalog" / f"{cat.id}.md"
        expected[cat_path] = render_category_page(cat, skills_by_cat[cat.id])

    readme_path = repo_root / "README.md"
    existing_readme = readme_path.read_text(encoding="utf-8")
    catalog_block = render_readme_catalog_block(skills_by_cat)
    expected[readme_path] = update_readme_text(existing_readme, catalog_block)

    marketplace_path = repo_root / ".claude-plugin" / "marketplace.json"
    expected[marketplace_path] = render_marketplace_json(repo_root, skills_by_cat)

    return expected


def run(repo_root: Path, check: bool = False, dry_run: bool = False) -> int:
    """Execute catalog generation, --check verification, or --dry-run simulation."""
    expected = compute_expected_files(repo_root)

    if dry_run:
        print(f"[dry-run] Validated generation for {len(expected)} target files.")
        return 0

    if check:
        stale: list[Path] = []
        for path, content in expected.items():
            if not path.is_file():
                stale.append(path)
                continue
            current = path.read_text(encoding="utf-8").replace("\r\n", "\n")
            if current != content:
                stale.append(path)
        if stale:
            print("Catalog files are out of sync:")
            for path in stale:
                print(f"  - {path.relative_to(repo_root)}")
            print("Run: uv run python scripts/build_catalog.py")
            return 1
        print(f"All {len(expected)} generated catalog/manifest files are up to date.")
        return 0

    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Generated {len(expected)} catalog, README, and marketplace files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build bkt-ai-skills catalog and manifests.")
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--check",
        action="store_true",
        help="Verify generated files match disk without modifying anything.",
    )
    mode_group.add_argument(
        "--dry-run",
        action="store_true",
        help="Parse all skills and validate generation in memory without writing files.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    args = parser.parse_args()
    return run(args.root.resolve(), check=args.check, dry_run=args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
