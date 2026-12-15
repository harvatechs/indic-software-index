"""Integration tests for build determinism, CSV escaping, link/anchor checks, and audit_links."""

from __future__ import annotations

import csv
import datetime
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.audit_links import is_public_ip, validate_destination_url
from scripts.build import build_into_dir, sync_managed_outputs
from scripts.check import check_local_links, run_checks
from scripts.common import REPO_ROOT
from scripts.validate import validate_repository
from tests.test_validation import _base_taxonomy, _builder, _software, _write_json

FIXED_TODAY = datetime.date(2026, 12, 15)
SCHEMAS_DIR = REPO_ROOT / "schemas"
TEMPLATES_DIR = REPO_ROOT / "templates"


class BuildAndCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.data_dir = self.tmp / "data"
        _write_json(self.data_dir / "taxonomy.json", _base_taxonomy())
        _write_json(self.data_dir / "builders/acme-in.json", _builder())

        # Include formula-like prefix in summary to test CSV injection protection
        sw_a = _software(sid="zeta-tool", name="Zeta Tool", summary="=HYPERLINK(\"https://evil.test\",\"Click\") tool.")
        sw_b = _software(sid="alpha-tool", name="alpha tool")
        sw_uncertain = _software(sid="uncertain-tool", name="Uncertain Tool", status="uncertain")
        _write_json(self.data_dir / "software/zeta-tool.json", sw_a)
        _write_json(self.data_dir / "software/alpha-tool.json", sw_b)
        _write_json(self.data_dir / "software/uncertain-tool.json", sw_uncertain)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_deterministic_build_sorting_csv_injection_and_stale_detection(self) -> None:
        issues, loaded = validate_repository(data_dir=self.data_dir, schemas_dir=SCHEMAS_DIR, today=FIXED_TODAY)
        self.assertEqual([i for i in issues if i.level == "ERROR"], [])

        (self.tmp / "docs").mkdir(parents=True, exist_ok=True)
        (self.tmp / "docs/methodology.md").write_text("# Methodology\n", encoding="utf-8")
        (self.tmp / "docs/data-dictionary.md").write_text("# Data Dictionary\n", encoding="utf-8")
        (self.tmp / "docs/research-skill.md").write_text("# Research Skill\n", encoding="utf-8")
        (self.tmp / "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")
        (self.tmp / "LICENSE").write_text("MIT License\n", encoding="utf-8")
        (self.tmp / "assets").mkdir(parents=True, exist_ok=True)
        (self.tmp / "assets/isi-banner.png").write_bytes(b"PNG")

        stage = self.tmp / "stage"
        stage.mkdir()
        build_into_dir(stage, loaded, TEMPLATES_DIR)
        sync_managed_outputs(stage, self.tmp)

        # Uncertain record excluded from exports
        index_data = json.loads((self.tmp / "dist/index.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in index_data["software"]]
        self.assertEqual(ids, ["alpha-tool", "zeta-tool"])  # deterministic case-folded sort

        # CSV formula injection neutralized
        with (self.tmp / "dist/software.csv").open("r", encoding="utf-8", newline="") as f:
            rows = {r["id"]: r for r in csv.DictReader(f)}
        self.assertTrue(rows["zeta-tool"]["summary"].startswith("'="))

        # Check passes cleanly
        errs = run_checks(root=self.tmp, data_dir=self.data_dir, schemas_dir=SCHEMAS_DIR, templates_dir=TEMPLATES_DIR)
        self.assertEqual(errs, [], errs)

        # Stale output detection when README.md is modified
        (self.tmp / "README.md").write_text("# Hand edited\n", encoding="utf-8")
        errs = run_checks(root=self.tmp, data_dir=self.data_dir, schemas_dir=SCHEMAS_DIR, templates_dir=TEMPLATES_DIR)
        self.assertTrue(any("Stale" in e for e in errs))

    def test_broken_anchor_detection(self) -> None:
        md = self.tmp / "README.md"
        md.write_text("# Hello\n\n[Bad](#missing-anchor)\n", encoding="utf-8")
        errs = check_local_links(self.tmp)
        self.assertTrue(any("Broken anchor" in e for e in errs))

    def test_audit_links_blocks_private_ips_and_http(self) -> None:
        self.assertFalse(is_public_ip("127.0.0.1"))
        self.assertFalse(is_public_ip("169.254.169.254"))
        self.assertFalse(is_public_ip("10.0.0.1"))
        ok, _ = validate_destination_url("http://example.org/")
        self.assertFalse(ok)
        ok, _ = validate_destination_url("https://127.0.0.1/admin")
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
