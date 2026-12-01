"""WP16/WP17 state machine cannot self-promote AMA release."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "packages/agent-model/conformance"))
from ama_wp_terminal_gate import inspect

class TerminalWorkPackageGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state = json.loads((ROOT / "docs/roadmap/AMA-WP16-WP17-STATE.json").read_text())
        cls.queue = json.loads((ROOT / "docs/roadmap/AMA-FIN-02-32-MODULE-EXECUTION-QUEUE.json").read_text())
        cls.inv = json.loads((ROOT / "packages/agent-model/ama-template-coverage.json").read_text())
        cls.head = "a" * 40

    def audit(self, state=None, queue=None, inventory=None, head=None):
        return inspect(state if state is not None else self.state,
                       queue if queue is not None else self.queue,
                       inventory if inventory is not None else self.inv,
                       source_head=head if head is not None else self.head)

    def test_exact_two_wp_transition_retains_all_32_holds(self):
        rep = self.audit()
        self.assertEqual(rep["technical_source_findings"], [])
        self.assertEqual(rep["status"], "WP16_ACTIVE_WP17_HOLD")
        self.assertEqual((rep["core_count"], rep["optional_count"]), (13, 19))
        self.assertEqual(rep["module_rows_seen"], 32)
        self.assertEqual(rep["independent_module_acceptances"], 0)
        self.assertFalse(rep["release_authorized"])
        self.assertIn("DIRECTOR_J2_DECISION_PENDING:K02", rep["acceptance_blockers"])
        self.assertIn("DIRECTOR_J2_DECISION_PENDING:K03", rep["acceptance_blockers"])

    def test_invalid_source_head_rejected(self):
        self.assertIn("IMMUTABLE_SOURCE_HEAD_REQUIRED",
                      self.audit(head="not-an-immutable-commit")["technical_source_findings"])

    def test_optional_promoted_to_core_rejected(self):
        q = copy.deepcopy(self.queue)
        next(x for x in q["module_work_items"] if x["id"]=="memory")["classification"] = "CORE"
        self.assertIn("CANONICAL_CLASSIFICATION_DRIFT:memory",
                      self.audit(queue=q)["technical_source_findings"])

    def test_unauthorised_complete_claim_rejected(self):
        q = copy.deepcopy(self.queue)
        q["module_work_items"][0]["catalog_release_claim"] = "COMPLETE"
        self.assertIn("UNATTESTED_RELEASE_CLAIM:identity",
                      self.audit(queue=q)["technical_source_findings"])

    def test_unverified_dimension_strings_do_not_promote(self):
        q = copy.deepcopy(self.queue)
        q["module_work_items"][0]["six_dimension_status"] = {
            k: "INDEPENDENTLY_VERIFIED"
            for k in ("normative_contract", "validation", "negative_regression",
                      "construction_blueprint", "compatibility", "host_obligations")}
        rep = self.audit(queue=q)
        self.assertEqual(rep["independent_module_acceptances"], 0)
        self.assertIn("INDEPENDENT_VERIFIER_ATTESTATION_REQUIRED", rep["acceptance_blockers"])

    def test_self_granted_verifier_receipt_rejected(self):
        st = copy.deepcopy(self.state)
        st["wp17"]["independent_verifier_receipt"] = {"reviewer": "implementer"}
        self.assertIn("UNVERIFIED_INDEPENDENT_RECEIPT",
                      self.audit(state=st)["technical_source_findings"])

    def test_j2_forged_decision_rejected(self):
        st = copy.deepcopy(self.state)
        st["wp17"]["authority_decisions"]["K02"] = "APPROVED"
        self.assertIn("UNVERIFIED_J2_RESOLUTION:K02",
                      self.audit(state=st)["technical_source_findings"])

    def test_release_flag_rejected(self):
        st = copy.deepcopy(self.state)
        st["wp17"]["release_authorized"] = True
        self.assertIn("PREMATURE_RELEASE_AUTHORITY",
                      self.audit(state=st)["technical_source_findings"])

    def test_removed_historical_evidence_denied(self):
        st = copy.deepcopy(self.state)
        st["historical_evidence_retained"] = False
        self.assertIn("HISTORICAL_EVIDENCE_OR_RETIREMENT_DRIFT",
                      self.audit(state=st)["technical_source_findings"])

if __name__ == "__main__":
    unittest.main()
