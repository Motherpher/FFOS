"""Adversarial tests for B2 CORE source/test crosswalk; never self-certifies."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "packages/agent-model/conformance"))
from ama_fin02_core_evidence import audit


class CoreEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads(
            (ROOT / "packages/agent-model/ama-template-coverage.json").read_text())
        cls.crosswalk = json.loads(
            (ROOT / "docs/roadmap/AMA-FIN-02-B2-CORE-EVIDENCE-CROSSWALK.json").read_text())

    def test_exact_13_core_sources_and_tests_mapped_without_acceptance(self):
        report = audit(self.inventory, self.crosswalk)
        self.assertEqual(report["findings"], [], report)
        self.assertEqual(report["core_count"], 13)
        self.assertEqual(report["candidate_source_test_maps"], 13)
        self.assertEqual(report["status"], "SOURCE_SYMBOLS_MAPPED_ONLY")
        self.assertFalse(report["tests_executed_by_this_audit"])
        self.assertEqual(report["independently_accepted_core_modules"], 0)
        self.assertFalse(report["release_authorized"])

    def test_core_module_substitution_denied(self):
        altered = copy.deepcopy(self.crosswalk)
        altered["modules"][-1]["id"] = "memory"
        self.assertIn("NONCANONICAL_CORE_EVIDENCE_SET",
                      audit(self.inventory, altered)["findings"])

    def test_missing_negative_test_symbol_denied(self):
        altered = copy.deepcopy(self.crosswalk)
        altered["modules"][0]["negative_test"] = "test_fabricated_nonexistent"
        self.assertIn("UNRESOLVED_NEGATIVE_TEST:identity",
                      audit(self.inventory, altered)["findings"])

    def test_path_escape_denied(self):
        altered = copy.deepcopy(self.crosswalk)
        altered["modules"][0]["source"] = "../../etc/passwd.py"
        self.assertIn("INVALID_SOURCE_PATH:identity",
                      audit(self.inventory, altered)["findings"])

    def test_forged_complete_claim_denied(self):
        altered = copy.deepcopy(self.crosswalk)
        altered["independently_accepted_core_modules"] = 13
        altered["authority"] = "SELF_CERTIFIED"
        self.assertIn("FORGED_CORE_ACCEPTANCE_CLAIM",
                      audit(self.inventory, altered)["findings"])

    def test_core_inventory_spoofing_denied(self):
        altered = copy.deepcopy(self.inventory)
        next(x for x in altered["modules"] if x["id"] == "identity")["requirement"] = "OPTIONAL"
        self.assertIn("CORE_INVENTORY_CLASSIFICATION_DRIFT",
                      audit(altered, self.crosswalk)["findings"])


if __name__ == "__main__":
    unittest.main()
