"""WP16 all-19 OPTIONAL module admission and non-activation regressions."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "packages/agent-model/conformance"))
from ama_wp16_optional_exec import assess


class OptionalExecutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv = json.loads((ROOT / "packages/agent-model/ama-template-coverage.json").read_text())

    def test_all_19_have_five_executed_negative_guards(self):
        report = assess(self.inv)
        self.assertEqual(report["errors"], [], report["errors"])
        self.assertEqual(report["optional_count"], 19)
        self.assertEqual(report["checks_run"], 95)
        self.assertEqual(report["checks_passed"], 95)
        self.assertEqual(report["status"], "CANDIDATE_NEGATIVE_GUARDS_PASS")
        self.assertFalse(report["release_authorized"])
        self.assertEqual(report["verified_complete"], 0)

    def test_missing_optional_source_fails_closed(self):
        changed = copy.deepcopy(self.inv)
        changed["modules"] = [x for x in changed["modules"] if x["id"] != "localization"]
        report = assess(changed)
        self.assertEqual(report["status"], "INVALID")
        self.assertTrue(report["errors"])
        self.assertEqual(report["verified_complete"], 0)

    def test_optional_promoted_core_is_denied(self):
        changed = copy.deepcopy(self.inv)
        next(x for x in changed["modules"] if x["id"] == "memory")["requirement"] = "CORE"
        report = assess(changed)
        self.assertEqual(report["status"], "INVALID")
        self.assertFalse(report["release_authorized"])


if __name__ == "__main__":
    unittest.main()
