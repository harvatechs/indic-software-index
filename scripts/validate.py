"""Validate taxonomy, builder, and software JSON records."""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import jsonschema
from jsonschema import Draft202012Validator, FormatChecker

from scripts.common import (
    REPO_ROOT,
    DuplicateKeyError,
    canonical_url,
    ensure_safe_path,
    load_json_strict,
    normalize_text,
    parse_iso_date,
)

TRACKING_PARAMS = frozenset({
    "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
    "fbclid", "gclid", "mc_cid", "mc_eid", "ref",
})


@dataclass(frozen=True)
class ValidationIssue:
    """Structured validation error or warning."""

    level: str  # "ERROR" or "WARN"
    path: str
    field: str
    reason: str
    correction: str

    def format(self) -> str:
        return f"[{self.level}] {self.path} ({self.field}): {self.reason} -> {self.correction}"


def _check_json_style(path: Path, data: Any) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    raw = path.read_text(encoding="utf-8")
    if not raw.endswith("\n"):
        issues.append(ValidationIssue(
            "ERROR", str(path), "<file>", "Missing final newline.", "Add a single trailing newline."
        ))
    formatted = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    if raw != formatted:
        # Only warn on indentation/formatting mismatch if keys are valid; keep strictness configurable
        if "\t" in raw:
            issues.append(ValidationIssue(
                "ERROR", str(path), "<file>", "Tab characters in JSON.", "Format with 2-space indentation."
            ))
    return issues


def _validate_url(url: str, path: str, field: str) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    parsed = urlparse(url)
    if parsed.scheme not in ("https", "http") or not parsed.netloc:
        issues.append(ValidationIssue(
            "ERROR", path, field, f"Invalid or unsafe URL scheme: {url!r}.",
            "Use a valid https:// URL."
        ))
        return issues
    if parsed.scheme == "http":
        issues.append(ValidationIssue(
            "WARN", path, field, f"Non-HTTPS URL: {url!r}.",
            "Prefer an official https:// URL when available."
        ))
    if parsed.query:
        for part in parsed.query.split("&"):
            key = part.split("=", 1)[0].lower()
            if key in TRACKING_PARAMS:
                issues.append(ValidationIssue(
                    "ERROR", path, field, f"Tracking parameter {key!r} in URL {url!r}.",
                    "Strip tracking query parameters while keeping meaningful query strings."
                ))
    return issues


def _validate_dates(
    record: dict[str, Any], path: str, today: datetime.date
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    try:
        reviewed = parse_iso_date(record["reviewed_on"])
    except ValueError as exc:
        issues.append(ValidationIssue(
            "ERROR", path, "reviewed_on", str(exc), "Use a real YYYY-MM-DD calendar date."
        ))
        return issues

    if reviewed > today:
        issues.append(ValidationIssue(
            "ERROR", path, "reviewed_on",
            f"Future reviewed_on date {reviewed.isoformat()} > {today.isoformat()}.",
            "Use the actual calendar date when the record was reviewed."
        ))

    latest_check: datetime.date | None = None
    for idx, src in enumerate(record.get("sources", [])):
        try:
            checked = parse_iso_date(src["checked_on"])
        except ValueError as exc:
            issues.append(ValidationIssue(
                "ERROR", path, f"sources[{idx}].checked_on", str(exc),
                "Use a real YYYY-MM-DD calendar date."
            ))
            continue
        if checked > today:
            issues.append(ValidationIssue(
                "ERROR", path, f"sources[{idx}].checked_on",
                f"Future checked_on date {checked.isoformat()} > {today.isoformat()}.",
                "Use the actual calendar date when the source was checked."
            ))
        if latest_check is None or checked > latest_check:
            latest_check = checked

    if latest_check is not None and reviewed < latest_check:
        issues.append(ValidationIssue(
            "ERROR", path, "reviewed_on",
            f"reviewed_on ({reviewed.isoformat()}) precedes latest source checked_on ({latest_check.isoformat()}).",
            "Set reviewed_on to at least the latest source checked_on date."
        ))
    return issues


def validate_repository(
    data_dir: Path | None = None,
    schemas_dir: Path | None = None,
    today: datetime.date | None = None,
) -> tuple[list[ValidationIssue], dict[str, Any]]:
    """Validate all taxonomy, builder, and software records.

    Returns (issues, loaded_data).
    """
    data_dir = data_dir or (REPO_ROOT / "data")
    schemas_dir = schemas_dir or (REPO_ROOT / "schemas")
    today = today or datetime.date.today()

    issues: list[ValidationIssue] = []
    loaded: dict[str, Any] = {"taxonomy": None, "builders": {}, "software": {}}

    # Load schemas
    try:
        taxonomy_schema = load_json_strict(schemas_dir / "taxonomy.schema.json")
        builder_schema = load_json_strict(schemas_dir / "builder.schema.json")
        software_schema = load_json_strict(schemas_dir / "software.schema.json")
    except Exception as exc:
        issues.append(ValidationIssue(
            "ERROR", str(schemas_dir), "<schema>", f"Failed to load schemas: {exc}",
            "Ensure all JSON schemas in schemas/ are valid UTF-8 JSON."
        ))
        return issues, loaded

    tax_validator = Draft202012Validator(taxonomy_schema, format_checker=FormatChecker())
    bld_validator = Draft202012Validator(builder_schema, format_checker=FormatChecker())
    sw_validator = Draft202012Validator(software_schema, format_checker=FormatChecker())

    # 1. Taxonomy
    tax_path = data_dir / "taxonomy.json"
    if not tax_path.exists():
        issues.append(ValidationIssue(
            "ERROR", str(tax_path), "<file>", "Missing data/taxonomy.json.",
            "Create data/taxonomy.json matching schemas/taxonomy.schema.json."
        ))
        return issues, loaded

    try:
        ensure_safe_path(data_dir, tax_path)
        taxonomy = load_json_strict(tax_path)
    except (DuplicateKeyError, ValueError, json.JSONDecodeError) as exc:
        issues.append(ValidationIssue(
            "ERROR", str(tax_path), "<file>", str(exc), "Fix invalid JSON or path issue."
        ))
        return issues, loaded

    for err in tax_validator.iter_errors(taxonomy):
        field = ".".join(str(p) for p in err.path) or "<root>"
        issues.append(ValidationIssue(
            "ERROR", str(tax_path), field, err.message, "Fix taxonomy field to match schema."
        ))
    loaded["taxonomy"] = taxonomy
    valid_categories = {c["slug"] for c in taxonomy.get("categories", [])}
    valid_tags = set(taxonomy.get("tags", {}).keys())

    # 2. Builders
    builders_dir = data_dir / "builders"
    if not builders_dir.exists():
        issues.append(ValidationIssue(
            "ERROR", str(builders_dir), "<dir>", "Missing data/builders directory.",
            "Create data/builders/."
        ))
        return issues, loaded

    builder_files = sorted(builders_dir.glob("*.json"))
    for path in builder_files:
        rel = str(path.relative_to(data_dir.parent) if data_dir.parent in path.parents else path)
        try:
            ensure_safe_path(builders_dir, path)
            record = load_json_strict(path)
        except (DuplicateKeyError, ValueError, json.JSONDecodeError) as exc:
            issues.append(ValidationIssue("ERROR", rel, "<file>", str(exc), "Fix JSON or path."))
            continue

        issues.extend(_check_json_style(path, record))
        schema_errs = list(bld_validator.iter_errors(record))
        for err in schema_errs:
            field = ".".join(str(p) for p in err.path) or "<root>"
            issues.append(ValidationIssue("ERROR", rel, field, err.message, "Fix schema violation."))
        if schema_errs:
            continue

        if path.stem != record["id"]:
            issues.append(ValidationIssue(
                "ERROR", rel, "id",
                f"Filename {path.name!r} does not match id {record['id']!r}.",
                f"Rename file to {record['id']}.json or update id."
            ))
        if record["id"] in loaded["builders"]:
            issues.append(ValidationIssue(
                "ERROR", rel, "id", f"Duplicate builder id {record['id']!r}.",
                "Use a unique lowercase kebab-case id."
            ))
            continue

        issues.extend(_validate_url(record["homepage"], rel, "homepage"))
        if "repository" in record:
            issues.extend(_validate_url(record["repository"], rel, "repository"))
        for idx, src in enumerate(record["sources"]):
            issues.extend(_validate_url(src["url"], rel, f"sources[{idx}].url"))

        issues.extend(_validate_dates(record, rel, today))

        # Check duplicate source IDs within record
        src_ids = [s["id"] for s in record["sources"]]
        if len(src_ids) != len(set(src_ids)):
            issues.append(ValidationIssue(
                "ERROR", rel, "sources", "Duplicate source id within builder record.",
                "Ensure each source object has a unique local id."
            ))

        loaded["builders"][record["id"]] = record

    # 3. Software
    software_dir = data_dir / "software"
    if not software_dir.exists():
        issues.append(ValidationIssue(
            "ERROR", str(software_dir), "<dir>", "Missing data/software directory.",
            "Create data/software/."
        ))
        return issues, loaded

    referenced_builders: set[str] = set()
    seen_product_urls: dict[str, tuple[str, str]] = {}
    seen_names: dict[str, tuple[str, str]] = {}

    software_files = sorted(software_dir.glob("*.json"))
    for path in software_files:
        rel = str(path.relative_to(data_dir.parent) if data_dir.parent in path.parents else path)
        try:
            ensure_safe_path(software_dir, path)
            record = load_json_strict(path)
        except (DuplicateKeyError, ValueError, json.JSONDecodeError) as exc:
            issues.append(ValidationIssue("ERROR", rel, "<file>", str(exc), "Fix JSON or path."))
            continue

        issues.extend(_check_json_style(path, record))
        schema_errs = list(sw_validator.iter_errors(record))
        for err in schema_errs:
            field = ".".join(str(p) for p in err.path) or "<root>"
            issues.append(ValidationIssue("ERROR", rel, field, err.message, "Fix schema violation."))
        if schema_errs:
            continue

        if path.stem != record["id"]:
            issues.append(ValidationIssue(
                "ERROR", rel, "id",
                f"Filename {path.name!r} does not match id {record['id']!r}.",
                f"Rename file to {record['id']}.json or update id."
            ))
        if record["id"] in loaded["software"]:
            issues.append(ValidationIssue(
                "ERROR", rel, "id", f"Duplicate software id {record['id']!r}.",
                "Use a unique lowercase kebab-case id."
            ))
            continue

        # Category & tag checks
        if record["category"] not in valid_categories:
            issues.append(ValidationIssue(
                "ERROR", rel, "category",
                f"Unknown category slug {record['category']!r}.",
                "Use a category slug defined in data/taxonomy.json."
            ))
        for tag in record["tags"]:
            if tag not in valid_tags:
                issues.append(ValidationIssue(
                    "ERROR", rel, "tags",
                    f"Undocumented tag {tag!r}.",
                    "Use a documented tag or add its definition to data/taxonomy.json."
                ))

        # Builder references
        for bid in record["builder_ids"]:
            if bid not in loaded["builders"]:
                issues.append(ValidationIssue(
                    "ERROR", rel, "builder_ids",
                    f"Unresolved builder reference {bid!r}.",
                    f"Create data/builders/{bid}.json or fix builder_ids."
                ))
            else:
                referenced_builders.add(bid)

        # URL checks
        issues.extend(_validate_url(record["homepage"], rel, "homepage"))
        for opt_url_field in ("repository", "model_card", "docs"):
            if opt_url_field in record:
                issues.extend(_validate_url(record[opt_url_field], rel, opt_url_field))
        if "upstream" in record and "url" in record["upstream"]:
            issues.extend(_validate_url(record["upstream"]["url"], rel, "upstream.url"))

        # Date checks
        issues.extend(_validate_dates(record, rel, today))

        # Source integrity & evidence rules
        sources = record["sources"]
        src_by_id: dict[str, dict[str, Any]] = {}
        distinct_urls: set[str] = set()
        primary_count = 0
        all_claims: set[str] = set()
        publishers: set[str] = set()

        for idx, src in enumerate(sources):
            issues.extend(_validate_url(src["url"], rel, f"sources[{idx}].url"))
            sid = src["id"]
            if sid in src_by_id:
                issues.append(ValidationIssue(
                    "ERROR", rel, f"sources[{idx}].id", f"Duplicate local source id {sid!r}.",
                    "Give each source in the record a unique id."
                ))
            src_by_id[sid] = src
            distinct_urls.add(canonical_url(src["url"]))
            if src["type"] == "primary":
                primary_count += 1
            all_claims.update(src["claims"])
            publishers.add(normalize_text(src["publisher"]))

        if len(distinct_urls) < 2:
            issues.append(ValidationIssue(
                "ERROR", rel, "sources",
                "Software record requires at least 2 distinct source URLs.",
                "Add a second distinct URL supporting identity, function, or origin."
            ))
        if primary_count < 1:
            issues.append(ValidationIssue(
                "ERROR", rel, "sources",
                "Software record requires at least 1 primary source.",
                "Include an official primary source from the maker or repository."
            ))
        for required_claim in ("identity", "function", "origin"):
            if required_claim not in all_claims:
                issues.append(ValidationIssue(
                    "ERROR", rel, "sources",
                    f"Missing required claim {required_claim!r} across sources.",
                    f"Ensure at least one source documents {required_claim!r}."
                ))

        if len(publishers) == 1 and len(sources) >= 2:
            issues.append(ValidationIssue(
                "WARN", rel, "sources",
                "Thin evidence: all sources share the same publisher.",
                "Add an independent secondary source when available for corroboration."
            ))

        # Origin source_ids resolution
        for sid in record["origin"]["source_ids"]:
            if sid not in src_by_id:
                issues.append(ValidationIssue(
                    "ERROR", rel, "origin.source_ids",
                    f"Unresolved local source reference {sid!r}.",
                    "Reference an existing id from this record's sources array."
                ))

        # Access evidence rules
        access = record["access"]
        if access["code"] != "unknown" and "license" not in all_claims:
            issues.append(ValidationIssue(
                "ERROR", rel, "access.code",
                f"Access code {access['code']!r} requires a source claiming 'license'.",
                "Add 'license' to a verifying source's claims or set access.code to 'unknown'."
            ))
        if access["weights"] not in ("unknown", "not-applicable") and "weights" not in all_claims:
            issues.append(ValidationIssue(
                "ERROR", rel, "access.weights",
                f"Access weights {access['weights']!r} requires a source claiming 'weights'.",
                "Add 'weights' to a verifying source's claims or set weights to 'unknown'."
            ))
        for sid in access.get("source_ids", []):
            if sid not in src_by_id:
                issues.append(ValidationIssue(
                    "ERROR", rel, "access.source_ids",
                    f"Unresolved local source reference {sid!r}.",
                    "Reference an existing id from this record's sources array."
                ))

        # Status & historical provenance rules
        if record["status"] == "discontinued":
            if "status_note" not in record:
                issues.append(ValidationIssue(
                    "ERROR", rel, "status_note",
                    "Discontinued software requires status_note explaining retirement.",
                    "Add status_note with retirement context."
                ))
            if "status" not in all_claims and "history" not in all_claims:
                issues.append(ValidationIssue(
                    "ERROR", rel, "sources",
                    "Discontinued software requires a source claiming 'status' or 'history'.",
                    "Cite a retirement notice or historical source."
                ))

        if "upstream" in record:
            for sid in record["upstream"]["source_ids"]:
                if sid not in src_by_id:
                    issues.append(ValidationIssue(
                        "ERROR", rel, "upstream.source_ids",
                        f"Unresolved local source reference {sid!r}.",
                        "Reference an existing source id."
                    ))
            if "upstream" not in all_claims:
                issues.append(ValidationIssue(
                    "ERROR", rel, "sources",
                    "Record with upstream field requires a source claiming 'upstream'.",
                    "Add 'upstream' to the supporting source's claims."
                ))

        if "current_owner" in record and "ownership" not in all_claims:
            issues.append(ValidationIssue(
                "ERROR", rel, "sources",
                "Record with current_owner requires a source claiming 'ownership'.",
                "Add 'ownership' to the supporting source's claims."
            ))

        if "previous_names" in record and "history" not in all_claims:
            issues.append(ValidationIssue(
                "ERROR", rel, "sources",
                "Record with previous_names requires a source claiming 'history'.",
                "Add 'history' to the supporting source's claims."
            ))

        # Duplicate canonical URL check (unless reviewed_exception)
        canon_hp = canonical_url(record["homepage"])
        if canon_hp in seen_product_urls and "reviewed_exception" not in record:
            other_id, other_path = seen_product_urls[canon_hp]
            issues.append(ValidationIssue(
                "ERROR", rel, "homepage",
                f"Duplicate canonical URL {canon_hp!r} already used by {other_id!r} ({other_path}).",
                "Use a product-specific canonical URL or add a documented reviewed_exception."
            ))
        else:
            seen_product_urls[canon_hp] = (record["id"], rel)

        # Duplicate / alias collision check
        names_to_check = [record["name"]] + record["aliases"]
        norm_set: set[str] = set()
        for nm in names_to_check:
            norm = normalize_text(nm)
            if norm in norm_set:
                issues.append(ValidationIssue(
                    "ERROR", rel, "aliases",
                    f"Duplicate alias/name {nm!r} within record.",
                    "Remove redundant alias matching name or another alias."
                ))
            norm_set.add(norm)
            if norm in seen_names and "reviewed_exception" not in record:
                other_id, other_path = seen_names[norm]
                issues.append(ValidationIssue(
                    "ERROR", rel, "name/aliases",
                    f"Name or alias {nm!r} collides with {other_id!r} ({other_path}).",
                    "Merge duplicate records or add reviewed_exception if distinct."
                ))
            else:
                seen_names[norm] = (record["id"], rel)

        loaded["software"][record["id"]] = record

    # 4. Orphan builder check
    for bid in sorted(loaded["builders"]):
        if bid not in referenced_builders:
            issues.append(ValidationIssue(
                "ERROR", f"data/builders/{bid}.json", "id",
                f"Orphan builder {bid!r} is not referenced by any software record.",
                "Add a qualifying software record or remove the unreferenced builder."
            ))

    return issues, loaded


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Indic Software Index records.")
    parser.add_argument("--data-dir", type=Path, default=REPO_ROOT / "data")
    parser.add_argument("--schemas-dir", type=Path, default=REPO_ROOT / "schemas")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    issues, loaded = validate_repository(data_dir=args.data_dir, schemas_dir=args.schemas_dir)
    errors = [i for i in issues if i.level == "ERROR"]
    warnings = [i for i in issues if i.level == "WARN"]

    if not args.quiet:
        for issue in issues:
            print(issue.format())
        print(
            f"Validated {len(loaded['builders'])} builders and "
            f"{len(loaded['software'])} software records: "
            f"{len(errors)} errors, {len(warnings)} warnings."
        )

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
