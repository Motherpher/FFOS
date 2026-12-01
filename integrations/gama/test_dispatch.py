import tempfile,unittest,json
from pathlib import Path
from dispatch import preflight,reconcile,sha,CAP
class Dispatch(unittest.TestCase):
    def test_synthetic(self):
        self.assertEqual(preflight("SYNTHETIC_LOCAL_CLOUD_ONLY")["state"],"READY")
        self.assertIsNone(preflight("SYNTHETIC_LOCAL_CLOUD_ONLY")["cdx_decision"])
    def test_revoked(self):
        self.assertEqual(preflight("SYNTHETIC_LOCAL_CLOUD_ONLY",revoked=True)["state"],"HOLD")
    def test_live_holds(self):
        for args in ({},{"policy_available":True},{"policy_available":True,"registered":True},{"policy_available":True,"registered":True,"authority_ref":"fake","mandate_ref":"fake"}):
            self.assertEqual(preflight("REMOTE_DISPATCH",**args)["state"],"HOLD")
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as d:
            w=Path(d)
            req={"project_ref":"REFERENCE_FIXTURE","mandate_ref":"WP02_SYNTHETIC_ONLY","epistemic_state":"SCENARIO_CALCULATED","simulation_id":"test","runtime":{"sha256":CAP["runtime_image"].split("sha256:")[1]}}
            (w/"request.json").write_text(json.dumps(req));(w/"metrics.csv").write_text("fixture")
            (w/"summary.csv").write_text("capacity,backlog,coverage\n12,1,0.5\n24,0,1\n")
            res={"status":"COMPLETED","verification_state":"PASS","simulation_id":"test","epistemic_state":"SCENARIO_CALCULATED","request_sha256":sha(w/"request.json"),"artifacts":[{"id":"metrics.csv","sha256":sha(w/"metrics.csv")}]}
            (w/"result.json").write_text(json.dumps(res))
            self.assertEqual(reconcile(w,"fixture")["domain_state"],"REVIEW_ONLY")
            (w/"metrics.csv").write_text("tampered")
            with self.assertRaises(ValueError):reconcile(w,"fixture")
if __name__=="__main__":unittest.main()
