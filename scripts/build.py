"""Deterministic static generator for Markdown directory and JSON/CSV exports."""

from __future__ import annotations

import argparse
import csv
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

from scripts.common import (
    INDIC_LANGUAGE_CODES,
    REPO_ROOT,
    escape_csv_cell,
    escape_markdown,
    slugify_anchor,
    sort_key_record,
)
from scripts.validate import validate_repository

SCHEMA_VERSION = "1.0.0"

BUILDER_KIND_LABELS = {
    "company": "Companies",
    "independent": "Independent Makers",
    "lab": "Research Labs",
    "community": "Communities",
    "public": "Public Institutions",
}


def _builder_links(
    builder_ids: list[str], builders: dict[str, Any], rel_prefix: str
) -> str:
    parts = []
    for bid in builder_ids:
        b = builders[bid]
        anchor = slugify_anchor(b["name"])
        parts.append(f"[{escape_markdown(b['name'])}]({rel_prefix}directory/builders/README.md#{anchor})")
    return ", ".join(parts)


def _origin_url(record: dict[str, Any]) -> str:
    src_map = {s["id"]: s for s in record["sources"]}
    for sid in record["origin"]["source_ids"]:
        if sid in src_map:
            return src_map[sid]["url"]
    return record["sources"][0]["url"]


def _format_listing_line(
    record: dict[str, Any],
    builders: dict[str, Any],
    rel_prefix: str = "",
    show_access: bool = False,
) -> str:
    name = escape_markdown(record["name"])
    summary = escape_markdown(record["summary"])
    b_links = _builder_links(record["builder_ids"], builders, rel_prefix)
    orig = _origin_url(record)
    details = f"{rel_prefix}directory/details/{record['id']}.md"
    access_part = ""
    if show_access and record["access"]["code"] != "unknown":
        access_part = f" · `{record['access']['code']}`"
    elif show_access and record["kind"] == "model" and record["access"]["weights"] not in ("unknown", "not-applicable"):
        access_part = f" · `weights:{record['access']['weights']}`"
    return (
        f"- **[{name}]({record['homepage']})** — {summary} · "
        f"{b_links}{access_part} · [Origin]({orig}) · [Details]({details})"
    )


def _compute_collections(
    active_sw: list[dict[str, Any]],
    all_public_sw: list[dict[str, Any]],
    builders: dict[str, Any],
) -> list[dict[str, Any]]:
    defs = [
        (
            "open-source",
            "Open-Source Software",
            "Software with a verified open-source code license.",
            [r for r in active_sw if r["access"]["code"] == "open-source"],
        ),
        (
            "open-weights",
            "Open-Weight AI Models",
            "AI models with publicly downloadable weights.",
            [r for r in active_sw if r["access"]["weights"] == "open"],
        ),
        (
            "indian-languages",
            "Indian-Language Tools",
            "Software with documented support for one or more Indian languages.",
            [
                r for r in active_sw
                if any(lang.split("-")[0].lower() in INDIC_LANGUAGE_CODES for lang in r["languages"])
            ],
        ),
        (
            "self-hostable",
            "Self-Hostable Software",
            "Software documented as deployable on user-controlled infrastructure.",
            [r for r in active_sw if "self-hostable" in r["tags"]],
        ),
        (
            "public-interest",
            "Public-Interest Technology",
            "Public services, education, health, agriculture, or public-institution software.",
            [
                r for r in active_sw
                if r["category"] in ("public-services", "education", "health", "agriculture")
                or any(builders[bid]["kind"] == "public" for bid in r["builder_ids"])
            ],
        ),
        (
            "independent",
            "Independent Projects",
            "Software created by independent makers.",
            [
                r for r in active_sw
                if any(builders[bid]["kind"] == "independent" for bid in r["builder_ids"])
            ],
        ),
        (
            "historical-milestones",
            "Historical Milestones",
            "Discontinued software or releases documented from 2015 or earlier.",
            [
                r for r in all_public_sw
                if r["status"] == "discontinued" or (r.get("release_year") is not None and r["release_year"] <= 2015)
            ],
        ),
    ]
    out = []
    for slug, title, desc, items in defs:
        if items:
            out.append({
                "slug": slug,
                "title": title,
                "description": desc,
                "items": sorted(items, key=sort_key_record),
            })
    return out


def _render_detail_page(
    record: dict[str, Any],
    builders: dict[str, Any],
    cat_labels: dict[str, str],
) -> str:
    lines: list[str] = []
    lines.append(f"# {escape_markdown(record['name'])}")
    lines.append("")
    if record["status"] == "discontinued":
        lines.append("> **Archived / Discontinued** — Preserved for historical provenance.")
        lines.append("")
    lines.append(escape_markdown(record["summary"]))
    lines.append("")
    lines.append(f"- **ID**: `{record['id']}`")
    lines.append(f"- **Kind**: `{record['kind']}`")
    lines.append(f"- **Category**: [{cat_labels[record['category']]}](../categories/{record['category']}.md)")
    lines.append(f"- **Status**: `{record['status']}`" + (f" — {escape_markdown(record['status_note'])}" if "status_note" in record else ""))
    lines.append(f"- **Homepage**: [{record['homepage']}]({record['homepage']})")
    lines.append(f"- **Builders**: {_builder_links(record['builder_ids'], builders, '../../')}")
    if record["aliases"]:
        lines.append(f"- **Aliases**: {', '.join(escape_markdown(a) for a in record['aliases'])}")
    if record.get("previous_names"):
        lines.append(f"- **Previous names**: {', '.join(escape_markdown(p) for p in record['previous_names'])}")
    if record.get("current_owner"):
        lines.append(f"- **Current owner**: {escape_markdown(record['current_owner'])}")
    if record.get("release_year"):
        lines.append(f"- **Release year**: {record['release_year']}")
    lines.append(f"- **Origin basis**: `{record['origin']['basis']}`")
    if record["origin"].get("location"):
        lines.append(f"- **Documented location**: {escape_markdown(record['origin']['location'])}")
    lines.append(f"- **Origin note**: {escape_markdown(record['origin']['note'])}")
    lines.append(
        f"- **Access**: code=`{record['access']['code']}`, "
        f"weights=`{record['access']['weights']}`, "
        f"license=`{record['access']['license'] or 'unknown'}`"
    )
    if record["access"].get("weight_license"):
        lines.append(f"- **Weight license**: `{record['access']['weight_license']}`")
    if record["platforms"]:
        lines.append(f"- **Platforms**: {', '.join(f'`{p}`' for p in record['platforms'])}")
    if record["languages"]:
        lines.append(f"- **Languages**: {', '.join(f'`{lang}`' for lang in record['languages'])}")
    if record["tags"]:
        lines.append(f"- **Tags**: {', '.join(f'`{t}`' for t in record['tags'])}")
    for opt_label, opt_key in (("Repository", "repository"), ("Model card", "model_card"), ("Documentation", "docs")):
        if opt_key in record:
            lines.append(f"- **{opt_label}**: [{record[opt_key]}]({record[opt_key]})")
    if "upstream" in record:
        up = record["upstream"]
        up_name = escape_markdown(up["name"])
        up_part = f"[{up_name}]({up['url']})" if "url" in up else up_name
        lines.append(f"- **Upstream**: {up_part} — {escape_markdown(up['note'])}")
    lines.append(f"- **Last reviewed**: `{record['reviewed_on']}`")
    lines.append("")
    lines.append("## Sources")
    lines.append("")
    for src in record["sources"]:
        claims = ", ".join(src["claims"])
        lines.append(
            f"- **`{src['id']}`** ({src['type']}, checked `{src['checked_on']}`): "
            f"[{escape_markdown(src['publisher'])}]({src['url']}) — claims: `{claims}`. "
            f"{escape_markdown(src['note'])}"
        )
    lines.append("")
    lines.append("---")
    lines.append("[Back to Directory](../README.md) · [Report a Correction](https://github.com/harvatechs/indic-software-index/issues/new?template=correct.yml)")
    lines.append("")
    return "\n".join(lines)


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k: escape_csv_cell(row.get(k, "")) for k in fieldnames})
    path.write_text(buf.getvalue(), encoding="utf-8")


def build_into_dir(
    out_dir: Path,
    loaded: dict[str, Any],
    templates_dir: Path,
) -> dict[str, int]:
    """Render all generated artifacts into out_dir."""
    taxonomy = loaded["taxonomy"]
    all_builders: dict[str, Any] = loaded["builders"]
    all_software: dict[str, Any] = loaded["software"]

    # Exclude uncertain records from all public outputs
    public_sw = [
        r for r in sorted(all_software.values(), key=sort_key_record)
        if r["status"] != "uncertain"
    ]
    active_sw = [r for r in public_sw if r["status"] != "discontinued"]
    archived_sw = [r for r in public_sw if r["status"] == "discontinued"]

    public_builder_ids = {bid for r in public_sw for bid in r["builder_ids"]}
    public_builders = {
        bid: all_builders[bid]
        for bid in sorted(public_builder_ids, key=lambda k: sort_key_record(all_builders[k]))
    }

    latest_review = max(
        [r["reviewed_on"] for r in public_sw] + [b["reviewed_on"] for b in public_builders.values()],
        default="none",
    )

    cat_labels = {c["slug"]: c["label"] for c in taxonomy["categories"]}
    cat_by_slug = {c["slug"]: c for c in taxonomy["categories"]}

    # Create managed subdirectories
    for sub in (
        "directory/categories",
        "directory/builders",
        "directory/details",
        "directory/archive",
        "collections",
        "dist",
    ):
        (out_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. README.md
    template_path = templates_dir / "README.template.md"
    readme_tpl = template_path.read_text(encoding="utf-8")

    stats_line = (
        f"**Index status:** {len(active_sw)} active software · "
        f"{len(archived_sw)} historical · "
        f"{len(public_builders)} builders · "
        f"Latest review: `{latest_review}`"
    )

    # Reproducible selection: first active item per populated category, sorted deterministically
    featured_lines: list[str] = []
    for cat in taxonomy["categories"]:
        cat_items = [r for r in active_sw if r["category"] == cat["slug"]]
        if cat_items:
            featured_lines.append(_format_listing_line(cat_items[0], public_builders, rel_prefix="", show_access=True))
    if not featured_lines:
        featured_text = "_No verified software entries published yet._"
    else:
        featured_text = "\n".join(featured_lines)

    toc_lines: list[str] = [
        "- [Why We Track Ecosystem Gaps](#why-we-track-ecosystem-gaps)",
        "- [Highlights Across Sectors](#highlights-across-sectors)",
        "- [Software by Category](#software-by-category)",
    ]
    cat_sections: list[str] = []
    for cat in taxonomy["categories"]:
        slug = cat["slug"]
        items = [r for r in active_sw if r["category"] == slug]
        anchor = slugify_anchor(cat["label"])
        toc_lines.append(f"  - [{cat['label']}](#{anchor}) ({len(items)})")

        sec_lines = [
            f"### {cat['label']}",
            "",
            f"_{cat['description']}_ · [Category page](directory/categories/{slug}.md)",
            "",
        ]
        if items:
            for r in items:
                sec_lines.append(_format_listing_line(r, public_builders, rel_prefix="", show_access=True))
        else:
            sec_lines.append("_No verified active software in this category yet._")
        sec_lines.append("")
        sec_lines.append("[↑ Back to contents](#contents)")
        sec_lines.append("")
        cat_sections.append("\n".join(sec_lines))

    toc_lines.extend([
        "- [Curated Collections](#curated-collections)",
        "- [Historical Archive](#historical-archive)",
        "- [Open Data & Exports](#open-data--exports)",
        "- [Contributing](#contributing)",
        "- [License](#license)",
    ])

    collections = _compute_collections(active_sw, public_sw, public_builders)
    if collections:
        coll_lines = [
            f"- **[{c['title']}](collections/{c['slug']}.md)** ({len(c['items'])}) — {c['description']}"
            for c in collections
        ]
        coll_text = "\n".join(coll_lines)
    else:
        coll_text = "_No populated collections yet._"

    readme_out = (
        readme_tpl
        .replace("{{STATS_LINE}}", stats_line)
        .replace("{{TOC_BLOCK}}", "\n".join(toc_lines))
        .replace("{{FEATURED_LIST}}", featured_text)
        .replace("{{CATEGORY_SECTIONS}}", "\n".join(cat_sections).rstrip())
        .replace("{{COLLECTION_LIST}}", coll_text)
        .replace("{{ARCHIVE_COUNT}}", str(len(archived_sw)))
    )
    (out_dir / "README.md").write_text(readme_out.rstrip() + "\n", encoding="utf-8")

    # 2. directory/README.md
    dir_readme = [
        "# Software Directory",
        "",
        f"Showing {len(active_sw)} active software listings and {len(archived_sw)} archived records across {len(public_builders)} builders.",
        "",
        "- [A–Z Index](az.md)",
        "- [Builders Directory](builders/README.md)",
        "- [Historical Archive](archive/README.md)",
        "- [Cross-Cutting Collections](../collections/README.md)",
        "",
        "## Categories",
        "",
    ]
    for cat in taxonomy["categories"]:
        count = sum(1 for r in active_sw if r["category"] == cat["slug"])
        dir_readme.append(f"- **[{cat['label']}](categories/{cat['slug']}.md)** ({count}) — {cat['description']}")
    (out_dir / "directory/README.md").write_text("\n".join(dir_readme) + "\n", encoding="utf-8")

    # 3. directory/az.md
    az_lines = ["# A–Z Software Index", ""]
    if active_sw:
        for r in active_sw:
            az_lines.append(_format_listing_line(r, public_builders, rel_prefix="../", show_access=True))
    else:
        az_lines.append("_No active software entries yet._")
    (out_dir / "directory/az.md").write_text("\n".join(az_lines) + "\n", encoding="utf-8")

    # 4. directory/categories/<slug>.md
    for cat in taxonomy["categories"]:
        slug = cat["slug"]
        items = [r for r in active_sw if r["category"] == slug]
        lines = [
            f"# {cat['label']}",
            "",
            cat["description"],
            "",
        ]
        if items:
            for r in items:
                lines.append(_format_listing_line(r, public_builders, rel_prefix="../../", show_access=True))
        else:
            lines.append("_No verified active software in this category yet. [Suggest an entry](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml)._")
        lines.extend(["", "---", "[Back to Directory](../README.md)", ""])
        (out_dir / f"directory/categories/{slug}.md").write_text("\n".join(lines), encoding="utf-8")

    # 5. directory/builders/README.md
    bld_lines = ["# Builders Directory", ""]
    if not public_builders:
        bld_lines.append("_No builders published yet._")
    else:
        for kind_key, kind_label in BUILDER_KIND_LABELS.items():
            group = [b for b in public_builders.values() if b["kind"] == kind_key]
            if not group:
                continue
            bld_lines.append(f"## {kind_label}")
            bld_lines.append("")
            for b in sorted(group, key=sort_key_record):
                bld_lines.append(f"### {escape_markdown(b['name'])}")
                bld_lines.append("")
                bld_lines.append(f"- **ID**: `{b['id']}`")
                bld_lines.append(f"- **Homepage**: [{b['homepage']}]({b['homepage']})")
                bld_lines.append(f"- **Summary**: {escape_markdown(b['summary'])}")
                if b.get("location"):
                    bld_lines.append(f"- **Location**: {escape_markdown(b['location'])}")
                if b["aliases"]:
                    bld_lines.append(f"- **Aliases**: {', '.join(escape_markdown(a) for a in b['aliases'])}")
                bld_lines.append(f"- **Last reviewed**: `{b['reviewed_on']}`")
                sw_for_builder = [r for r in public_sw if b["id"] in r["builder_ids"]]
                sw_links = ", ".join(
                    f"[{escape_markdown(r['name'])}](../details/{r['id']}.md)"
                    for r in sw_for_builder
                )
                bld_lines.append(f"- **Software**: {sw_links}")
                bld_lines.append("")
    (out_dir / "directory/builders/README.md").write_text("\n".join(bld_lines).rstrip() + "\n", encoding="utf-8")

    # 6. directory/details/<id>.md
    for r in public_sw:
        detail_md = _render_detail_page(r, public_builders, cat_labels)
        (out_dir / f"directory/details/{r['id']}.md").write_text(detail_md, encoding="utf-8")

    # 7. directory/archive/README.md
    arch_lines = [
        "# Historical & Discontinued Software Archive",
        "",
        "Discontinued or retired software preserved for historical documentation.",
        "",
    ]
    if archived_sw:
        for r in archived_sw:
            arch_lines.append(_format_listing_line(r, public_builders, rel_prefix="../../", show_access=True))
    else:
        arch_lines.append("_No archived software entries yet._")
    (out_dir / "directory/archive/README.md").write_text("\n".join(arch_lines) + "\n", encoding="utf-8")

    # 8. collections/
    coll_index_lines = ["# Cross-Cutting Collections", ""]
    if collections:
        for c in collections:
            coll_index_lines.append(f"- **[{c['title']}]({c['slug']}.md)** ({len(c['items'])}) — {c['description']}")
            c_lines = [f"# {c['title']}", "", c["description"], ""]
            for r in c["items"]:
                c_lines.append(_format_listing_line(r, public_builders, rel_prefix="../", show_access=True))
            c_lines.extend(["", "---", "[All Collections](README.md)", ""])
            (out_dir / f"collections/{c['slug']}.md").write_text("\n".join(c_lines), encoding="utf-8")
    else:
        coll_index_lines.append("_No populated collections yet._")
    (out_dir / "collections/README.md").write_text("\n".join(coll_index_lines) + "\n", encoding="utf-8")

    # 9. dist/index.json
    index_payload = {
        "schema_version": SCHEMA_VERSION,
        "latest_reviewed_on": latest_review,
        "counts": {
            "active_software": len(active_sw),
            "historical_software": len(archived_sw),
            "total_public_software": len(public_sw),
            "builders": len(public_builders),
        },
        "taxonomy": taxonomy,
        "builders": [public_builders[bid] for bid in public_builders],
        "software": public_sw,
    }
    (out_dir / "dist/index.json").write_text(
        json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # 10. dist/software.csv, dist/builders.csv, dist/sources.csv
    sw_rows = []
    for r in public_sw:
        sw_rows.append({
            "id": r["id"],
            "name": r["name"],
            "aliases": ";".join(r["aliases"]),
            "kind": r["kind"],
            "category": r["category"],
            "status": r["status"],
            "builder_ids": ";".join(r["builder_ids"]),
            "homepage": r["homepage"],
            "summary": r["summary"],
            "origin_basis": r["origin"]["basis"],
            "origin_location": r["origin"].get("location", ""),
            "access_code": r["access"]["code"],
            "access_weights": r["access"]["weights"],
            "license": r["access"]["license"] or "",
            "platforms": ";".join(r["platforms"]),
            "languages": ";".join(r["languages"]),
            "tags": ";".join(r["tags"]),
            "release_year": r.get("release_year", ""),
            "reviewed_on": r["reviewed_on"],
        })
    _write_csv(
        out_dir / "dist/software.csv",
        [
            "id", "name", "aliases", "kind", "category", "status", "builder_ids",
            "homepage", "summary", "origin_basis", "origin_location", "access_code",
            "access_weights", "license", "platforms", "languages", "tags",
            "release_year", "reviewed_on",
        ],
        sw_rows,
    )

    bld_rows = []
    for b in public_builders.values():
        bld_rows.append({
            "id": b["id"],
            "name": b["name"],
            "kind": b["kind"],
            "aliases": ";".join(b["aliases"]),
            "homepage": b["homepage"],
            "summary": b["summary"],
            "location": b.get("location", ""),
            "reviewed_on": b["reviewed_on"],
        })
    _write_csv(
        out_dir / "dist/builders.csv",
        ["id", "name", "kind", "aliases", "homepage", "summary", "location", "reviewed_on"],
        bld_rows,
    )

    src_rows = []
    for b in public_builders.values():
        for s in b["sources"]:
            src_rows.append({
                "owner_type": "builder",
                "owner_id": b["id"],
                "source_id": s["id"],
                "type": s["type"],
                "publisher": s["publisher"],
                "url": s["url"],
                "checked_on": s["checked_on"],
                "claims": ";".join(s["claims"]),
                "note": s["note"],
            })
    for r in public_sw:
        for s in r["sources"]:
            src_rows.append({
                "owner_type": "software",
                "owner_id": r["id"],
                "source_id": s["id"],
                "type": s["type"],
                "publisher": s["publisher"],
                "url": s["url"],
                "checked_on": s["checked_on"],
                "claims": ";".join(s["claims"]),
                "note": s["note"],
            })
    _write_csv(
        out_dir / "dist/sources.csv",
        ["owner_type", "owner_id", "source_id", "type", "publisher", "url", "checked_on", "claims", "note"],
        src_rows,
    )

    return {
        "active_software": len(active_sw),
        "historical_software": len(archived_sw),
        "builders": len(public_builders),
    }


def sync_managed_outputs(stage_dir: Path, target_root: Path) -> tuple[int, int]:
    """Compare stage_dir with target_root and update only managed paths.

    Returns (updated_count, removed_count).
    """
    updated = 0
    removed = 0
    managed_dirs = ("directory", "collections", "dist")

    # Sync README.md
    stage_readme = stage_dir / "README.md"
    target_readme = target_root / "README.md"
    new_bytes = stage_readme.read_bytes()
    if not target_readme.exists() or target_readme.read_bytes() != new_bytes:
        target_readme.write_bytes(new_bytes)
        updated += 1

    for dname in managed_dirs:
        s_dir = stage_dir / dname
        t_dir = target_root / dname
        t_dir.mkdir(parents=True, exist_ok=True)

        expected_rel = {
            p.relative_to(s_dir).as_posix(): p
            for p in s_dir.rglob("*")
            if p.is_file()
        }
        existing_rel = {
            p.relative_to(t_dir).as_posix(): p
            for p in t_dir.rglob("*")
            if p.is_file()
        }

        for rel, old_path in existing_rel.items():
            if rel not in expected_rel:
                old_path.unlink()
                removed += 1

        for rel, src_path in expected_rel.items():
            dst_path = t_dir / rel
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            data = src_path.read_bytes()
            if not dst_path.exists() or dst_path.read_bytes() != data:
                dst_path.write_bytes(data)
                updated += 1

    return updated, removed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build Indic Software Index outputs.")
    parser.add_argument("--data-dir", type=Path, default=REPO_ROOT / "data")
    parser.add_argument("--schemas-dir", type=Path, default=REPO_ROOT / "schemas")
    parser.add_argument("--templates-dir", type=Path, default=REPO_ROOT / "templates")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT)
    args = parser.parse_args(argv)

    issues, loaded = validate_repository(data_dir=args.data_dir, schemas_dir=args.schemas_dir)
    errors = [i for i in issues if i.level == "ERROR"]
    if errors:
        for err in errors:
            print(err.format(), file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        counts = build_into_dir(stage, loaded, args.templates_dir)
        updated, removed = sync_managed_outputs(stage, args.out_dir)

    print(
        f"Built {counts['active_software']} active software, "
        f"{counts['historical_software']} historical, "
        f"{counts['builders']} builders "
        f"({updated} files updated, {removed} obsolete files removed)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
