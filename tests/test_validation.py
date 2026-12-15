"""Tests for schema and semantic validation rules."""

from __future__ import annotations

import datetime
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.common import REPO_ROOT
from scripts.validate import validate_repository

FIXED_TODAY = datetime.date(2026, 12, 15)
SCHEMAS_DIR = REPO_ROOT / "schemas"


def _write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _base_taxonomy() -> dict:
    return {
        "schema_version": "1.0.0",
        "categories": [
            {"slug": "utilities", "label": "Utilities", "description": "General utility tools for daily tasks."},
            {"slug": "ai-models", "label": "AI Models", "description": "Foundation and domain AI models."},
        ],
        "platforms": {"linux": "Linux systems", "web": "Web browsers"},
        "tags": {"cli": "Command line tool", "foss": "Open source software", "llm": "Large language model"},
    }


def _builder(bid: str = "acme-in", name: str = "Acme India", kind: str = "company") -> dict:
    return {
        "id": bid,
        "name": name,
        "kind": kind,
        "aliases": [],
        "homepage": f"https://example.org/{bid}",
        "summary": "Synthetic builder for automated test fixtures.",
        "reviewed_on": "2026-12-10",
        "sources": [
            {
                "id": "about",
                "url": f"https://example.org/{bid}/about",
                "publisher": name,
                "type": "primary",
                "checked_on": "2026-12-10",
                "claims": ["identity"],
                "note": "Official builder identity page.",
            }
        ],
    }


def _software(
    sid: str = "tool-one",
    name: str = "Tool One",
    builder_ids: list[str] | None = None,
    **overrides: object,
) -> dict:
    rec = {
        "id": sid,
        "name": name,
        "aliases": [],
        "kind": "cli",
        "homepage": f"https://example.org/{sid}",
        "summary": "Synthetic software entry for automated validation tests.",
        "builder_ids": builder_ids or ["acme-in"],
        "category": "utilities",
        "tags": ["cli"],
        "status": "available",
        "origin": {
            "basis": "created-in-india",
            "note": "Built in Bengaluru by the synthetic engineering team.",
            "source_ids": ["origin"],
        },
        "access": {
            "code": "unknown",
            "weights": "not-applicable",
            "license": None,
        },
        "platforms": ["linux"],
        "languages": ["en"],
        "reviewed_on": "2026-12-10",
        "sources": [
            {
                "id": "product",
                "url": f"https://example.org/{sid}",
                "publisher": "Acme India",
                "type": "primary",
                "checked_on": "2026-12-10",
                "claims": ["identity", "function", "status"],
                "note": "Official product documentation.",
            },
            {
                "id": "origin",
                "url": f"https://news.example.net/{sid}-origin",
                "publisher": "Tech Chronicle",
                "type": "secondary",
                "checked_on": "2026-12-10",
                "claims": ["origin"],
                "note": "Independent report on India engineering origin.",
            },
        ],
    }
    rec.update(overrides)
    return rec


class ValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.data_dir = self.tmp / "data"
        _write_json(self.data_dir / "taxonomy.json", _base_taxonomy())

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _run_val(self) -> tuple[list, dict]:
        return validate_repository(data_dir=self.data_dir, schemas_dir=SCHEMAS_DIR, today=FIXED_TODAY)

    def test_valid_complex_cases(self) -> None:
        """Non-Latin aliases, multi-builder, co-development, rename, discontinued, shared homepage."""
        _write_json(self.data_dir / "builders/acme-in.json", _builder("acme-in", "Acme India", "company"))
        _write_json(self.data_dir / "builders/beta-lab.json", _builder("beta-lab", "Beta Lab", "lab"))

        # 1. Non-Latin aliases + multi-builder + co-development + rename
        sw1 = _software(
            sid="bhasha-tool",
            name="Bhasha Tool",
            aliases=["भाषा टूल", "ಭಾಷಾ ಟೂಲ್"],
            previous_names=["Old Bhasha"],
            builder_ids=["acme-in", "beta-lab"],
            origin={
                "basis": "co-developed-in-india",
                "note": "Core NLP engine built in Chennai with international collaborators.",
                "location": "Chennai, Tamil Nadu",
                "source_ids": ["origin"],
            },
            sources=[
                {
                    "id": "product",
                    "url": "https://example.org/bhasha-tool",
                    "publisher": "Acme India",
                    "type": "primary",
                    "checked_on": "2026-12-10",
                    "claims": ["identity", "function", "history"],
                    "note": "Documents current name and previous name Old Bhasha.",
                },
                {
                    "id": "origin",
                    "url": "https://news.example.net/bhasha-co-dev",
                    "publisher": "Tech Chronicle",
                    "type": "secondary",
                    "checked_on": "2026-12-10",
                    "claims": ["origin"],
                    "note": "Documents co-development in Chennai.",
                },
            ],
        )
        _write_json(self.data_dir / "software/bhasha-tool.json", sw1)

        # 2. Discontinued + shared homepage with reviewed_exception
        sw2 = _software(
            sid="legacy-app",
            name="Legacy App",
            homepage="https://example.org/bhasha-tool",
            reviewed_exception="Shares suite landing page with Bhasha Tool.",
            status="discontinued",
            status_note="Retired in 2024 per official notice.",
            sources=[
                {
                    "id": "product",
                    "url": "https://example.org/legacy-app-archive",
                    "publisher": "Acme India",
                    "type": "primary",
                    "checked_on": "2026-12-10",
                    "claims": ["identity", "function", "status", "history"],
                    "note": "Official retirement notice.",
                },
                {
                    "id": "origin",
                    "url": "https://news.example.net/legacy-app",
                    "publisher": "Tech Chronicle",
                    "type": "secondary",
                    "checked_on": "2026-12-10",
                    "claims": ["origin"],
                    "note": "Historical coverage of India team.",
                },
            ],
        )
        _write_json(self.data_dir / "software/legacy-app.json", sw2)

        issues, _ = self._run_val()
        errors = [i for i in issues if i.level == "ERROR"]
        self.assertEqual(errors, [], [e.format() for e in errors])

    def test_missing_proof_and_thin_evidence(self) -> None:
        _write_json(self.data_dir / "builders/acme-in.json", _builder())
        # Thin evidence (same publisher on both sources) -> WARN only
        sw_thin = _software(
            sources=[
                {
                    "id": "product",
                    "url": "https://example.org/tool-one",
                    "publisher": "Acme India",
                    "type": "primary",
                    "checked_on": "2026-12-10",
                    "claims": ["identity", "function"],
                    "note": "Official page.",
                },
                {
                    "id": "origin",
                    "url": "https://example.org/tool-one/blog",
                    "publisher": "Acme India",
                    "type": "primary",
                    "checked_on": "2026-12-10",
                    "claims": ["origin"],
                    "note": "Same-publisher blog.",
                },
            ]
        )
        _write_json(self.data_dir / "software/tool-one.json", sw_thin)
        issues, _ = self._run_val()
        self.assertEqual([i for i in issues if i.level == "ERROR"], [])
        self.assertTrue(any("Thin evidence" in i.reason for i in issues if i.level == "WARN"))

        # Missing origin claim -> ERROR
        sw_missing = _software(
            sources=[
                {
                    "id": "product",
                    "url": "https://example.org/tool-one",
                    "publisher": "Acme India",
                    "type": "primary",
                    "checked_on": "2026-12-10",
                    "claims": ["identity", "function"],
                    "note": "Official page.",
                },
                {
                    "id": "origin",
                    "url": "https://news.example.net/tool-one",
                    "publisher": "Tech Chronicle",
                    "type": "secondary",
                    "checked_on": "2026-12-10",
                    "claims": ["status"],
                    "note": "Does not claim origin.",
                },
            ]
        )
        _write_json(self.data_dir / "software/tool-one.json", sw_missing)
        issues, _ = self._run_val()
        self.assertTrue(any("origin" in i.reason for i in issues if i.level == "ERROR"))

    def test_bogus_open_source_and_model_without_weights(self) -> None:
        _write_json(self.data_dir / "builders/acme-in.json", _builder())
        sw_os = _software(
            access={"code": "open-source", "weights": "not-applicable", "license": "MIT"}
        )
        _write_json(self.data_dir / "software/tool-one.json", sw_os)
        issues, _ = self._run_val()
        self.assertTrue(any("license" in i.reason for i in issues if i.level == "ERROR"))

        sw_model = _software(
            sid="model-x",
            name="Model X",
            kind="model",
            category="ai-models",
            access={"code": "unknown", "weights": "open", "license": None},
        )
        (self.data_dir / "software/tool-one.json").unlink()
        _write_json(self.data_dir / "software/model-x.json", sw_model)
        issues, _ = self._run_val()
        self.assertTrue(any("weights" in i.reason for i in issues if i.level == "ERROR"))

    def test_malformed_and_future_dates(self) -> None:
        _write_json(self.data_dir / "builders/acme-in.json", _builder())
        _write_json(self.data_dir / "software/tool-one.json", _software(reviewed_on="2026-02-30"))
        issues, _ = self._run_val()
        self.assertTrue(any(i.field == "reviewed_on" for i in issues if i.level == "ERROR"))

        _write_json(self.data_dir / "software/tool-one.json", _software(reviewed_on="2099-01-01"))
        issues, _ = self._run_val()
        self.assertTrue(any("Future" in i.reason for i in issues if i.level == "ERROR"))

    def test_duplicate_alias_and_invalid_category_and_orphan_builder(self) -> None:
        _write_json(self.data_dir / "builders/acme-in.json", _builder("acme-in", "Acme India"))
        _write_json(self.data_dir / "builders/orphan.json", _builder("orphan", "Orphan Co"))
        _write_json(
            self.data_dir / "software/tool-one.json",
            _software(aliases=["Tool One"], category="nonexistent-cat"),
        )
        issues, _ = self._run_val()
        errs = [i for i in issues if i.level == "ERROR"]
        self.assertTrue(any("Duplicate alias" in e.reason for e in errs))
        self.assertTrue(any("Unknown category" in e.reason for e in errs))
        self.assertTrue(any("Orphan builder" in e.reason for e in errs))

    def test_unsafe_url_rejected(self) -> None:
        _write_json(self.data_dir / "builders/acme-in.json", _builder())
        _write_json(
            self.data_dir / "software/tool-one.json",
            _software(homepage="javascript:alert(1)"),
        )
        issues, _ = self._run_val()
        self.assertTrue(any(i.level == "ERROR" for i in issues))


if __name__ == "__main__":
    unittest.main()
