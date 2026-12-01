"""Candidate FFOS adapter. No remote effect or canonical mutation is exposed."""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAP = json.loads((HERE / "capability.json").read_text())
NAMES = ("request.json", "result.json", "metrics.csv", "summary.csv")
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def preflight(mode, *, revoked=False, policy_available=False, registered=False,
              authority_ref=None, mandate_ref=None):
    if mode == "SYNTHETIC_LOCAL_CLOUD_ONLY" and not revoked:
        return {"state":"READY","reason":"BOUNDED_NONCONSEQUENTIAL_FIXTURE","cdx_decision":None}
    if revoked:
        return {"state":"HOLD","reason":"REVOKED","cdx_decision":None}
    if not policy_available:
        return {"state":"HOLD","reason":"POLICY_UNAVAILABLE","cdx_decision":None}
    if not registered:
        return {"state":"HOLD","reason":"ADMISSION_PENDING","cdx_decision":None}
    if not authority_ref or not mandate_ref:
        return {"state":"HOLD","reason":"AUTHORITY_OR_MANDATE_MISSING","cdx_decision":None}
    # Caller flags never grant authority. No trusted live resolver/enforcement is installed.
    return {"state":"HOLD","reason":"LIVE_ENFORCEMENT_NOT_BOUND","cdx_decision":None}

def reconcile(work, dispatch_id):
    req = json.loads((work/"request.json").read_text())
    res = json.loads((work/"result.json").read_text())
    if req["project_ref"] != "REFERENCE_FIXTURE" or req["mandate_ref"] != "WP02_SYNTHETIC_ONLY":
        raise ValueError("fixture identity mismatch")
    if req["epistemic_state"] != "SCENARIO_CALCULATED" or res["epistemic_state"] != "SCENARIO_CALCULATED":
        raise ValueError("epistemic drift")
    if res["status"] != "COMPLETED" or res["verification_state"] != "PASS" or res["simulation_id"] != req["simulation_id"] or res["request_sha256"] != sha(work/"request.json"):
        raise ValueError("unverified result")
    if req["runtime"]["sha256"] != CAP["runtime_image"].split("sha256:")[1]:
        raise ValueError("runtime pin mismatch")
    metrics = [a for a in res["artifacts"] if a["id"] == "metrics.csv"]
    if len(metrics) != 1 or metrics[0]["sha256"] != sha(work/"metrics.csv"):
        raise ValueError("metrics integrity mismatch")
    with (work/"summary.csv").open(newline="") as s:
        rows = list(csv.DictReader(s))
    if len(rows) != 2 or {int(r["capacity"]) for r in rows} != {12,24} or any(not 0 <= float(r["coverage"]) <= 1 or not 0 <= float(r["backlog"]) < float("inf") for r in rows):
        raise ValueError("invalid summary")
    return {"schema":"ffos.gama.receipt/v0.1","dispatch_id":dispatch_id,
            "source_type":"CAPABILITY","source_id":CAP["id"],"source_version":CAP["source_commit"],
            "target_type":"LOCAL_EXECUTION","target_id":"GAMA_SYNTHETIC","action":"SIMULATE",
            "state":"COMPLETED","approval_required":False,"approval_state":"NOT_APPLICABLE_FIXTURE",
            "director_decision_id":None,"connector_result":"LOCAL_PROCESS_AND_OUTPUTS_VERIFIED",
            "scope":"SYNTHETIC_DEVELOPMENT_ONLY","epistemic_state":"SCENARIO_CALCULATED",
            "project_ref":"REFERENCE_FIXTURE","result_reference":"result.json",
            "artifacts":{n:sha(work/n) for n in NAMES},"cdx_decision":None,
            "spetl_state":"NOT_EMITTED_NONCONSEQUENTIAL_FIXTURE","domain_state":"REVIEW_ONLY",
            "projecthub_sync":"REFERENCE_ONLY"}

def run(gama, work):
    decision=preflight("SYNTHETIC_LOCAL_CLOUD_ONLY")
    if decision["state"]!="READY": raise RuntimeError(decision["reason"])
    if subprocess.check_output(["git","-C",str(gama),"rev-parse","HEAD"],text=True).strip()!=CAP["source_commit"]:
        raise ValueError("unapproved source revision")
    if subprocess.check_output(["git","-C",str(gama),"status","--porcelain"],text=True).strip():
        raise ValueError("dirty source checkout")
    if work.exists(): raise ValueError("output must be new")
    dispatch_id="SYNTHETIC-"+uuid.uuid4().hex
    events=[]
    def event(state):
        events.append({"state":state,"recorded_at":datetime.now(timezone.utc).isoformat()})
    event("READY"); event("DISPATCHING")
    try:
        subprocess.run([sys.executable,"-m","runtime.reference","--work",str(work),"--image",CAP["runtime_image"]],cwd=gama,check=True,timeout=650)
        subprocess.run(["Rscript",str(gama/"integrations/r/summarise.R"),str(work/"metrics.csv"),str(work/"summary.csv")],check=True,timeout=60)
        receipt=reconcile(work,dispatch_id)
        event("COMPLETED")
    except Exception as exc:
        event("FAILED")
        work.mkdir(parents=True,exist_ok=True)
        (work/"ffos-failure.json").write_text(json.dumps({"dispatch_id":dispatch_id,"state":"FAILED","failure_code":type(exc).__name__,"history":events},indent=2)+"\n")
        raise
    receipt["history"]=events
    (work/"ffos-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(json.dumps(receipt,indent=2))
    print((work/"summary.csv").read_text())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--gama",type=Path,required=True)
    p.add_argument("--work",type=Path,required=True)
    a=p.parse_args()
    run(a.gama.resolve(),a.work.resolve())
