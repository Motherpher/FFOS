#!/usr/bin/env python3
"""Local-only reconciliation contract tests. Never use live API secrets."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

P = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("reconcile", P / "reconcile_collection.py")
# Existing import of archive_inventory works in Python's script-directory context.
import sys
sys.path.insert(0, str(P))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ReconciliationTests(unittest.TestCase):
    def make(self, base, label, content="http:\n  method: GET\n"):
        root = Path(base) / label
        root.mkdir()
        (root / "opencollection.yml").write_text("opencollection: 1.0.0\n", encoding="utf-8")
        (root / "Request.yml").write_text(content, encoding="utf-8")
        return root

    def test_equal(self):
        with tempfile.TemporaryDirectory() as d:
            a = self.make(d, "a")
            b = self.make(d, "b")
            report = module.compare(a, b)
            self.assertEqual(report["status"], "MATCH")
            self.assertEqual(report["counts"]["identical"], 2)

    def test_differences(self):
        with tempfile.TemporaryDirectory() as d:
            a = self.make(d, "a")
            b = self.make(d, "b", "http:\n  method: POST\n")
            (b / "Extra.yml").write_text("http:\n  method: GET\n")
            report = module.compare(a, b)
            self.assertEqual(report["status"], "DIFFERENCES_REQUIRE_REVIEW")
            self.assertEqual(report["modified"], ["Request.yml"])
            self.assertEqual(report["candidate_only"], ["Extra.yml"])
            self.assertNotIn("POST", str(report))

    def test_rejects_environment(self):
        with tempfile.TemporaryDirectory() as d:
            a = self.make(d, "a")
            b = self.make(d, "b")
            (b / "environments").mkdir()
            (b / "environments" / "Development.yml").write_text("secret: value\n")
            with self.assertRaisesRegex(ValueError, "Restricted path"):
                module.compare(a, b)

    def test_rejects_encoded_bearer(self):
        with tempfile.TemporaryDirectory() as d:
            a = self.make(d, "a")
            b = self.make(d, "b", "Authorization: Bearer abcdefghijklmnopqrstuv12345678\n")
            with self.assertRaisesRegex(ValueError, "embedded secret"):
                module.compare(a,b)

if __name__ == "__main__":
    unittest.main()
