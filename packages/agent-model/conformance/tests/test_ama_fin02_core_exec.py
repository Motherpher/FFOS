"""B2 mapped CORE tests execute in-process but can never self-certify."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "packages/agent-model/conformance"))
from ama_fin02_core_exec import execute


class CoreExecutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(
            (ROOT / "packages/agent-model/ama-template-coverage.json").read_text())
        cls.crosswalk = json.loads(
            (ROOT / "docs/roadmap/AMA-FIN-02-B2-CORE-EVIDENCE-CROSSWALK.json").read_text())

    def test_exact_26_mapped_tests_execute_not_release(self):
        report = execute(self.inventory, self.crosswalk)
        self.assertEqual(report["findings"], [], report["findings"])
        self.assertEqual(report["core_modules"], 13)
        self.assertEqual(report["test_count"], 26)
        self.assertEqual(report["mapped_core_test_pass_count"], 13)
        self.assertEqual(report["status"], "MAPPED_TESTS_PASS_NOT_MODULE_ACCEPTANCE")
        self.assertEqual(report["core_modules_independently_accepted"], 0)
        guards = report["core_migration_host_guards"]
        self.assertTrue(guards["passed"])
        self.assertEqual(guards["checks"], 52)
        self.assertEqual(len(guards["records"]), 13)
        self.assertFalse(guards["host_attested"])
        self.assertFalse(guards["migration_executed"])
        for row in guards["records"]:
            self.assertTrue(all(row["checks"].values()), row)
        self.assertFalse(report["release_authorized"])

    def test_every_core_host_and_migration_guard_fails_on_source_spoofing(self):
        corrupted = copy.deepcopy(self.inventory)
        next(x for x in corrupted["modules"] if x["id"] == "mandate")[
            "requirement"] = "OPTIONAL"
        report = execute(corrupted, self.crosswalk)
        self.assertEqual(report["status"], "EXECUTION_FAILED")
        self.assertIn("CORE_INVENTORY_CLASSIFICATION_DRIFT", report["findings"])
        self.assertEqual(report["core_migration_host_guards"]["checks"], 0)
        self.assertFalse(report["release_authorized"])

    def test_bad_test_mapping_cannot_be_executed_as_pass(self):
        corrupted = copy.deepcopy(self.crosswalk)
        corrupted["modules"][0]["negative_test"] = "test_does_not_exist"
        report = execute(self.inventory, corrupted)
        self.assertEqual(report["status"], "EXECUTION_FAILED")
        self.assertEqual(report["test_count"], 0)
        self.assertIn("UNRESOLVED_NEGATIVE_TEST:identity", report["findings"])
        self.assertFalse(report["module_implementation_complete"])

    def test_missing_core_fails_closed(self):
        corrupted = copy.deepcopy(self.crosswalk)
        corrupted["modules"].pop()
        report = execute(self.inventory, corrupted)
        self.assertIn("NONCANONICAL_CORE_EVIDENCE_SET", report["findings"])
        self.assertEqual(report["core_modules_independently_accepted"], 0)


if __name__ == "__main__":
    unittest.main()
