"""Shared utilities for validation, rendering, and link auditing."""

from __future__ import annotations

import datetime
import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")

INDIC_LANGUAGE_CODES = frozenset({
    "as", "bn", "bo", "brx", "doi", "gu", "hi", "kn", "kok", "ks",
    "mai", "ml", "mni", "mr", "ne", "or", "pa", "sa", "sat", "sd",
    "ta", "te", "ur",
})


class DuplicateKeyError(ValueError):
    """Raised when a JSON document contains duplicate object keys."""


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    for key, value in pairs:
        if key in obj:
            raise DuplicateKeyError(f"Duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


def load_json_strict(path: Path) -> Any:
    """Load UTF-8 JSON while rejecting duplicate keys."""
    raw = path.read_text(encoding="utf-8")
    return json.loads(raw, object_pairs_hook=_reject_duplicate_keys)


def ensure_safe_path(base: Path, target: Path) -> None:
    """Reject symlinks and path traversal outside base."""
    if target.is_symlink():
        raise ValueError(f"Symlink not allowed: {target}")
    resolved_base = base.resolve()
    resolved_target = target.resolve()
    try:
        resolved_target.relative_to(resolved_base)
    except ValueError as exc:
        raise ValueError(f"Path traversal detected: {target}") from exc


def parse_iso_date(value: str) -> datetime.date:
    """Parse strict YYYY-MM-DD calendar date."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"Invalid ISO date format: {value!r}")
    return datetime.date.fromisoformat(value)


def normalize_text(value: str) -> str:
    """Normalize Unicode text for duplicate/near-duplicate comparisons."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", value)).strip().casefold()


def sort_key_record(record: dict[str, Any]) -> tuple[str, str]:
    """Deterministic sort key: case-folded display name then ID."""
    return (record["name"].casefold(), record["id"])


def canonical_url(url: str) -> str:
    """Normalize URL for duplicate comparison without stripping meaningful query params."""
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path.rstrip("/") or "/"
    query = f"?{parsed.query}" if parsed.query else ""
    return f"{scheme}://{netloc}{path}{query}"


def escape_markdown(text: str) -> str:
    """Escape characters that can break inline Markdown links or lists."""
    return (
        text.replace("\\", "\\\\")
        .replace("[", "\\[")
        .replace("]", "\\]")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def escape_csv_cell(value: Any) -> str:
    """Neutralize spreadsheet formula injection and stringify cell values."""
    text = "" if value is None else str(value)
    if text.startswith(FORMULA_PREFIXES):
        return "'" + text
    return text


def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def slugify_anchor(heading: str) -> str:
    """Match GitHub Flavored Markdown heading anchor generation."""
    text = unicodedata.normalize("NFKC", heading).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")
