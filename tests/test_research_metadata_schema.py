#!/usr/bin/env python3
"""Tests for schemas/article.schema.json + scripts/validate_research_metadata.py.

Run:  py -3 -m unittest tests.test_research_metadata_schema -v
(or: py -3 tests/test_research_metadata_schema.py)
"""
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import yaml  # noqa: E402
import validate_research_metadata as V  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"


def fixture(name):
    return FIXTURES / name


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = V.Draft202012Validator(
            V.load_schema(), format_checker=V.FormatChecker()
        )

    def errors_for(self, path):
        with io.open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        errs = []
        for e in self.validator.iter_errors(data):
            loc = ".".join(str(p) for p in e.absolute_path)
            errs.append(f"{loc}: {e.message}")
        errs += V.cross_validate(data, str(path))
        return errs

    def test_valid_fixture_passes(self):
        self.assertEqual(self.errors_for(fixture("metadata_valid.yaml")), [])

    def test_enum_track_rejects_old_value(self):
        errs = self.errors_for(fixture("neg_enum_track.yaml"))
        self.assertTrue(any("track" in e for e in errs), errs)

    def test_missing_required_field(self):
        errs = self.errors_for(fixture("neg_missing_required.yaml"))
        self.assertTrue(any("article_id" in e for e in errs), errs)

    def test_not_applicable_requires_reason(self):
        errs = self.errors_for(fixture("neg_na_no_reason.yaml"))
        self.assertTrue(any("contribution_class_reason" in e for e in errs), errs)

    def test_duplicate_claim_id(self):
        errs = self.errors_for(fixture("neg_dup_claim.yaml"))
        self.assertTrue(any("duplicate claim_id" in e for e in errs), errs)

    def test_chapter_id_must_match_article_id(self):
        errs = self.errors_for(fixture("neg_chapter_mismatch.yaml"))
        self.assertTrue(any("chapter_id" in e and "prefix" in e for e in errs), errs)

    def test_deprecated_field_rejected(self):
        errs = self.errors_for(fixture("neg_deprecated_field.yaml"))
        self.assertTrue(any("review_status" in e for e in errs), errs)

    def test_bad_date_rejected(self):
        errs = self.errors_for(fixture("neg_bad_date.yaml"))
        self.assertTrue(any("created_at" in e or "date" in e.lower() for e in errs), errs)

    def test_gate_rollup_consistency(self):
        errs = self.errors_for(fixture("neg_gate_rollup.yaml"))
        self.assertTrue(any("hard_gate_rollup" in e for e in errs), errs)

    def test_schema_itself_is_valid_2020_12(self):
        # Draft202012Validator construction already asserts the dialect; also check $schema key.
        schema = V.load_schema()
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")


if __name__ == "__main__":
    unittest.main()
