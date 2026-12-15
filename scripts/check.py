"""Verify deterministic builds, stale outputs, local links, anchors, and counts."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import tempfile
from pathlib import Path

from scripts.build import build_into_dir
from scripts.common import REPO_ROOT, sha256_file, slugify_anchor
from scripts.validate import validate_repository

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def _hash_tree(root: Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    readme = root / "README.md"
    if readme.exists():
        hashes["README.md"] = sha256_file(readme)
    for sub in ("directory", "collections", "dist"):
        sub_dir = root / sub
        if sub_dir.exists():
            for p in sorted(sub_dir.rglob("*")):
                if p.is_file():
                    hashes[p.relative_to(root).as_posix()] = sha256_file(p)
    return hashes


def _exact_case_exists(path: Path) -> bool:
    """Verify path exists with exact case-sensitive component names (important on Windows)."""
    if not path.exists():
        return False
    cur = path.resolve()
    parts_to_check: list[tuple[Path, str]] = []
    # Check relative to REPO_ROOT if inside it, otherwise check last 4 components
    for _ in range(6):
        if cur.parent == cur:
            break
        parts_to_check.append((cur.parent, cur.name))
        cur = cur.parent
    for parent, name in parts_to_check:
        try:
            entries = {p.name for p in parent.iterdir()}
        except OSError:
            return False
        if name not in entries:
            return False
    return True


def _extract_anchors(md_path: Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for m in HEADING_RE.finditer(text):
        base = slugify_anchor(m.group(1))
        if base in counts:
            counts[base] += 1
            anchors.add(f"{base}-{counts[base]}")
        else:
            counts[base] = 0
            anchors.add(base)
    return anchors


def check_local_links(root: Path) -> list[str]:
    """Check all local relative links and anchors in Markdown files."""
    errors: list[str] = []
    md_files: list[Path] = []
    for name in ("README.md", "CONTRIBUTING.md", "AGENTS.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "GOVERNANCE.md"):
        p = root / name
        if p.exists():
            md_files.append(p)
    for sub in ("directory", "collections", "docs"):
        sub_dir = root / sub
        if sub_dir.exists():
            md_files.extend(sorted(sub_dir.rglob("*.md")))

    anchor_cache: dict[Path, set[str]] = {}

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        # Strip fenced code blocks to avoid checking example snippets
        cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(cleaned):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "<")):
                continue
            if target.startswith("#"):
                target_file = md_path
                anchor = target[1:]
            else:
                if "#" in target:
                    rel_part, anchor = target.split("#", 1)
                else:
                    rel_part, anchor = target, ""
                target_file = (md_path.parent / rel_part).resolve()

            if not _exact_case_exists(target_file):
                rel_src = md_path.relative_to(root).as_posix()
                errors.append(f"Broken or case-mismatched link in {rel_src}: {target!r}")
                continue

            if anchor and target_file.suffix.lower() == ".md":
                if target_file not in anchor_cache:
                    anchor_cache[target_file] = _extract_anchors(target_file)
                if anchor not in anchor_cache[target_file]:
                    rel_src = md_path.relative_to(root).as_posix()
                    errors.append(f"Broken anchor in {rel_src}: {target!r}")

    return errors


def check_exports_reconciliation(root: Path) -> list[str]:
    """Reconcile unique counts across JSON, CSV, and README."""
    errors: list[str] = []
    index_path = root / "dist/index.json"
    sw_csv_path = root / "dist/software.csv"
    bld_csv_path = root / "dist/builders.csv"
    readme_path = root / "README.md"

    if not all(p.exists() for p in (index_path, sw_csv_path, bld_csv_path, readme_path)):
        return ["Missing generated export files in dist/ or README.md."]

    index_data = json.loads(index_path.read_text(encoding="utf-8"))
    with sw_csv_path.open("r", encoding="utf-8", newline="") as f:
        sw_rows = list(csv.DictReader(f))
    with bld_csv_path.open("r", encoding="utf-8", newline="") as f:
        bld_rows = list(csv.DictReader(f))

    json_sw_count = len(index_data["software"])
    json_bld_count = len(index_data["builders"])
    if json_sw_count != len(sw_rows):
        errors.append(f"Count mismatch: dist/index.json software={json_sw_count} vs dist/software.csv={len(sw_rows)}")
    if json_bld_count != len(bld_rows):
        errors.append(f"Count mismatch: dist/index.json builders={json_bld_count} vs dist/builders.csv={len(bld_rows)}")

    counts = index_data["counts"]
    if counts["total_public_software"] != json_sw_count:
        errors.append("counts.total_public_software does not match software list length.")
    if counts["builders"] != json_bld_count:
        errors.append("counts.builders does not match builders list length.")

    readme_text = readme_path.read_text(encoding="utf-8")
    expected_stats = (
        f"**Index status:** {counts['active_software']} active software · "
        f"{counts['historical_software']} historical · "
        f"{counts['builders']} builders"
    )
    if expected_stats not in readme_text:
        errors.append(f"README.md stats line does not match dist/index.json counts ({expected_stats!r}).")

    return errors


def run_checks(
    root: Path = REPO_ROOT,
    data_dir: Path | None = None,
    schemas_dir: Path | None = None,
    templates_dir: Path | None = None,
) -> list[str]:
    """Run all build determinism, freshness, link, and count reconciliation checks."""
    data_dir = data_dir or (root / "data")
    schemas_dir = schemas_dir or (root / "schemas")
    templates_dir = templates_dir or (root / "templates")

    errors: list[str] = []
    issues, loaded = validate_repository(data_dir=data_dir, schemas_dir=schemas_dir)
    val_errors = [i for i in issues if i.level == "ERROR"]
    if val_errors:
        return [e.format() for e in val_errors]

    with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
        p1, p2 = Path(tmp1), Path(tmp2)
        build_into_dir(p1, loaded, templates_dir)
        build_into_dir(p2, loaded, templates_dir)
        h1 = _hash_tree(p1)
        h2 = _hash_tree(p2)
        if h1 != h2:
            errors.append("Non-deterministic build: two clean builds produced different file hashes.")

        live_hashes = _hash_tree(root)
        for rel, expected_hash in h1.items():
            if rel not in live_hashes:
                errors.append(f"Missing generated file: {rel}")
            elif live_hashes[rel] != expected_hash:
                errors.append(f"Stale or hand-edited generated file: {rel}")
        for rel in live_hashes:
            if rel not in h1:
                errors.append(f"Obsolete generated file present: {rel}")

    errors.extend(check_local_links(root))
    errors.extend(check_exports_reconciliation(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify generated outputs and links.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    args = parser.parse_args(argv)

    errors = run_checks(root=args.root)
    if errors:
        for err in errors:
            print(f"[CHECK ERROR] {err}", file=sys.stderr)
        return 1

    print("All build determinism, freshness, link, anchor, and count reconciliation checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
