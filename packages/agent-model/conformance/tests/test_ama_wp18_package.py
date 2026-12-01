"""WP18 package integrity must not turn a candidate into a release."""
import io
import json
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "packages/agent-model/conformance"))
from ama_wp18_package import INDEX, make_bundle, verify_bundle

class WP18PortablePackage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = make_bundle()

    def test_deterministic_candidate_only(self):
        self.assertEqual(self.data, make_bundle())
        report = verify_bundle(self.data)
        self.assertEqual(report["findings"], [])
        self.assertEqual(report["status"], "CANDIDATE_PACKAGE_INTEGRITY_PASS")
        self.assertFalse(report["release_authorized"])

    def repack(self, changes):
        src = zipfile.ZipFile(io.BytesIO(self.data))
        target = io.BytesIO()
        with zipfile.ZipFile(target, "w") as out:
            for name in src.namelist():
                out.writestr(name, changes.get(name, src.read(name)))
        return target.getvalue()

    def test_mutated_source_digest_rejected(self):
        filename = "packages/agent-model/ama-release-gates.json"
        tampered = self.repack({filename: b'{"state":"FAKE_RELEASE"}'})
        report = verify_bundle(tampered)
        self.assertIn("DIGEST_OR_SIZE_MISMATCH:" + filename, report["findings"])

    def test_unexpected_member_rejected(self):
        tampered = self.repack({"../escape": b"not reached"})
        bio = io.BytesIO(tampered)
        with zipfile.ZipFile(bio, "a") as out:
            out.writestr("../escape", "bad")
        report = verify_bundle(bio.getvalue())
        self.assertTrue(report["findings"])
        self.assertFalse(report["release_authorized"])

    def test_forged_release_flag_rejected(self):
        original = zipfile.ZipFile(io.BytesIO(self.data))
        idx = json.loads(original.read(INDEX))
        idx["release_authorized"] = True
        tampered = self.repack({INDEX: (json.dumps(idx)+"\n").encode()})
        self.assertIn("FALSE_RELEASE_CLAIM", verify_bundle(tampered)["findings"])

if __name__ == "__main__":
    unittest.main()
