"""WP18 gate must reject release via metadata-only manipulation."""
import copy
import json
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/"packages/agent-model/conformance"))
from ama_wp18_release_preflight import preflight
def load(path):
    return json.loads((ROOT/path).read_text())
class ReleasePreflightTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=load("docs/roadmap/AMA-WP16-WP17-STATE.json")
        cls.q=load("docs/roadmap/AMA-FIN-02-32-MODULE-EXECUTION-QUEUE.json")
        cls.i=load("packages/agent-model/ama-template-coverage.json")
        cls.r=load("docs/roadmap/AMA-REQUIREMENTS-DECISION-REGISTER.json")
        cls.m=load("packages/agent-model/ama-distribution-manifest.json")
        cls.head="a"*40
    def run_gate(self, **kw):
        return preflight(kw.get("state",self.s),kw.get("queue",self.q),
                         kw.get("inventory",self.i),kw.get("register",self.r),
                         kw.get("manifest",self.m),source_head=kw.get("head",self.head))
    def test_baseline_hold_and_real_blockers(self):
        x=self.run_gate()
        self.assertEqual(x["status"],"RELEASE_HOLD",x)
        self.assertEqual(x["structural_findings"],[])
        self.assertEqual(x["module_count"],32)
        self.assertEqual(x["fin01_count"],96)
        self.assertIn("DIRECTOR_J2_PENDING:K02",x["release_blockers"])
        self.assertIn("DIRECTOR_J2_PENDING:K03",x["release_blockers"])
        self.assertIn("INDEPENDENT_VERIFIER_RECEIPT_MISSING",x["release_blockers"])
        self.assertFalse(x["release_authorized_by_this_gate"])
    def test_wrong_head_denied(self):
        x=self.run_gate(head="unpinned")
        self.assertIn("INVALID_EXACT_HEAD",x["structural_findings"])
    def test_missing_module_denied(self):
        q=copy.deepcopy(self.q);q["module_work_items"].pop()
        self.assertIn("MODULE_COUNT_DRIFT",self.run_gate(queue=q)["structural_findings"])
    def test_j2_without_director_receipt_never_releases(self):
        s=copy.deepcopy(self.s)
        s["wp17"]["authority_decisions"]["K02"]="DIRECTOR_APPROVED_OPTION_B"
        x=self.run_gate(state=s)
        self.assertIn("DIRECTOR_SHA_ACCEPTANCE_MISSING",x["release_blockers"])
        self.assertFalse(x["release_authorized_by_this_gate"])
    def test_lying_complete_status_cannot_pass(self):
        q=copy.deepcopy(self.q)
        for row in q["module_work_items"]:
            row["catalog_release_claim"]="COMPLETE"
            row["six_dimension_status"]={k:"INDEPENDENTLY_VERIFIED" for k in row["six_dimension_status"]}
        x=self.run_gate(queue=q)
        self.assertIn("32_MODULE_INDEPENDENT_ACCEPTANCE_MISSING",x["release_blockers"])
        self.assertIn("INDEPENDENT_VERIFIER_RECEIPT_MISSING",x["release_blockers"])
    def test_agent_deployment_escalation_is_source_failure(self):
        m=copy.deepcopy(self.m);m["adoption"]["agent_deployment_authorized"]=True
        self.assertIn("AGENT_DEPLOYMENT_AUTHORITY_LEAK",
                      self.run_gate(manifest=m)["structural_findings"])
if __name__=="__main__":
    unittest.main()
