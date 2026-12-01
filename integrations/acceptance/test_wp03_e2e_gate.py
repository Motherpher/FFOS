"""WP03: evidence coherence checks reject disconnected successes and false releases."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

P = Path(__file__).with_name("wp03_e2e_gate.py")
spec = importlib.util.spec_from_file_location("wp03_e2e_gate", P)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

RUN = "FFOS-WP03-UPPSALA-20261201"
SHA = "a" * 64
COMMIT = "b" * 40
IDENTITY = {
    "geography_level": "municipality", "geography_code": "0380",
    "geography_vintage": "2025", "observation_year": "2025",
    "indicator_id": "DEMO-SYNTHETIC-KPI", "provider": "synthetic-tests",
    "licence_ref": "mock-fixture-not-a-data-right"
}

def synthetic_stage(name):
    return {
        "status": "VERIFIED", "run_id": RUN,
        "evidence_uri": "https://github.com/Motherpher/FFOS/actions/runs/123",
        "repo": "Motherpher/FFOS", "commit_sha": COMMIT, "asset_sha256": SHA,
        "source_rights_checked": True, "independent_readback": True,
        "geography_level": "municipality", "geography_code": "0380",
        "geography_vintage": "2025", "observation_year": "2025"
    }

def synthetic_manifest():
    stages = {name: synthetic_stage(name) for name in mod.REQUIRED}
    stages["spatial_verification"].update({
        "geometry_source": "synthetic municipal mock",
        "crs": "EPSG:3006", "feature_count": 1,
        "statistical_join_verified": True
    })
    stages["persistent_storage"].update({
        "storage_object_id": "synthetic-test-object",
        "storage_object_version": "test-version-1",
        "readback_sha256": SHA, "durability_reviewed": True
    })
    return {
        "schema": mod.SCHEMA, "programme_wp": "WP03", "run_id": RUN,
        "identity": dict(IDENTITY), "stages": stages,
        "security_privacy_review": "APPROVED",
        "harp_source_validation": "APPROVED",
        "ama_hcc_cdx_review": "APPROVED",
        "director_decision": "APPROVED",
        "director_decision_ref": "https://github.com/Motherpher/FFOS/issues/123"
    }

class WP03GateTests(unittest.TestCase):
    def test_synthetic_complete_only_requests_manual_review(self):
        result = mod.inspect(synthetic_manifest())
        self.assertEqual(result["blockers"], [])
        self.assertEqual(result["decision"], "MANUAL_INDEPENDENT_REVIEW_REQUIRED")
        self.assertNotEqual(result["decision"], "ACCEPTED")

    def test_no_evidence_fails_closed(self):
        obj = synthetic_manifest()
        obj["stages"] = {}
        self.assertEqual(mod.inspect(obj)["decision"], "HOLD")
        self.assertIn("spatial_verification: no evidence record", mod.inspect(obj)["blockers"])

    def test_mixed_runs_do_not_form_a_pipeline(self):
        obj = synthetic_manifest()
        obj["stages"]["spatial_verification"]["run_id"] = "SEPARATE-FF-SPATIAL-RUN"
        self.assertIn("spatial_verification: run correlation mismatch", mod.inspect(obj)["blockers"])

    def test_adm1_cannot_substitute_municipality(self):
        obj = synthetic_manifest()
        obj["stages"]["spatial_verification"]["geometry_source"] = "geoBoundaries SWE ADM1"
        self.assertIn("Spatial geometry source missing or ADM1-only", mod.inspect(obj)["blockers"])

    def test_vintage_mismatch(self):
        obj = synthetic_manifest()
        obj["stages"]["r_transformation"]["geography_vintage"] = "2009"
        self.assertIn("r_transformation: geography_vintage mismatch", mod.inspect(obj)["blockers"])

    def test_no_independent_readback(self):
        obj = synthetic_manifest()
        obj["stages"]["persistent_storage"]["independent_readback"] = False
        self.assertIn("persistent_storage: independent readback missing", mod.inspect(obj)["blockers"])

    def test_missing_director_approval(self):
        obj = synthetic_manifest()
        obj["director_decision"] = "PENDING"
        self.assertIn("Director acceptance decision not supplied", mod.inspect(obj)["blockers"])

    def test_missing_harp(self):
        obj = synthetic_manifest()
        obj["harp_source_validation"] = "PENDING"
        self.assertIn("HARP source validation not approved", mod.inspect(obj)["blockers"])

    def test_persistence_hash_mismatch(self):
        obj = synthetic_manifest()
        obj["stages"]["persistent_storage"]["readback_sha256"] = "c" * 64
        self.assertIn("Persisted readback hash differs from advertised asset", mod.inspect(obj)["blockers"])

    def test_incomplete_sample_remains_hold(self):
        sample = P.parent / "examples" / "wp03-evidence-current.json"
        result = mod.inspect(json.loads(sample.read_text(encoding="utf-8")))
        self.assertEqual(result["decision"], "HOLD")
        self.assertEqual(result["receipt_count"], 0)

if __name__ == "__main__":
    unittest.main()
