"""Offline CDX release-policy exercise; never authorizes or invokes a live effect."""
import importlib.util,json,hashlib,sys,tempfile
from pathlib import Path
POLICY_BLOB="55dbcdac2f822b59a5a5f0f19eeadfa61d2c7ed0"
RUNTIME_BLOB="00ac9994d93e6db7ed1b9023d1fd87878b68044b"
def blob(p):
    data=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def run(source):
    policy=source/"DISTRIBUTION/conductellence-policy.json"
    runtime=source/"DISTRIBUTION/conductellence-runtime.py"
    if blob(policy)!=POLICY_BLOB or blob(runtime)!=RUNTIME_BLOB:
        raise ValueError("CDX release pin mismatch")
    spec=importlib.util.spec_from_file_location("cdx_reference",runtime)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.POLICY=policy
    rows=[]
    for name,ctx,expected in [
        ("reference_authority_allow",{"surface":"AUTHORITY","authority_ref":"TEST_ONLY","mandate_ref":"TEST_ONLY"},"ALLOW"),
        ("reference_authority_deny",{"surface":"AUTHORITY","authority_ref":None,"mandate_ref":None},"DENY"),
        ("unregistered_candidate_deny",{"surface":"SYSTEM_ADMISSION","registered":False,"conductellence_authority_ref":"CDX-SYS-001","dependencies":[],"discovered_assets":["GAMA"],"registered_assets":[]},"DENY")]:
        result=module.evaluate(ctx)
        if result["decision"]!=expected:raise AssertionError(name)
        rows.append({"test":name,"expected":expected,"actual":result["decision"],"control_results":result["control_results"]})
    with tempfile.TemporaryDirectory() as d:
        module.POLICY=Path(d)/"missing.json";module.POLICY_DIR=Path(d)/"missing"
        try:module.evaluate({"surface":"AUTHORITY"})
        except FileNotFoundError:rows.append({"test":"policy_unavailable","actual":"ERROR__EFFECT_NOT_ATTEMPTED"})
        else:raise AssertionError("policy-unavailable not rejected")
    return {"scope":"OFFLINE_REFERENCE_TEST_ONLY","runtime_blob":RUNTIME_BLOB,"policy_blob":POLICY_BLOB,"tests":rows,"production_authorization":False,"spetl_state":"NOT_EMITTED"}
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2))
