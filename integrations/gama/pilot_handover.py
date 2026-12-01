"""Read-only handover of the public, exact WP04 evidence snapshot."""
import argparse,csv,hashlib,json,math,subprocess
from pathlib import Path
PIN="3fe3e0c42e0fedf3900ff21f21b0c259f68608b9"
SUMMARY_SHA="4ab55943fa5201d79efb8fdea64ab2ec68f626e160b7a1d9f608b99f3a5ba65d"
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def review(root):
    if subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()!=PIN:raise ValueError("unapproved release revision")
    if subprocess.check_output(["git","-C",str(root),"status","--porcelain"],text=True).strip():raise ValueError("dirty release checkout")
    p=root/"evidence/wp04/summary.csv";m=root/"evidence/wp04/execution.json"
    e=json.loads(m.read_text());r=e["pilot_result"]
    if e["execution"]["run"]!=46534196767 or e["execution"]["conclusion"]!="success" or e["production_admission"] is not False or r["verification_state"]!="PASS" or r["epistemic_state"]!="SCENARIO_CALCULATED" or r["scope"]!="PUBLIC_AGGREGATE_AND_SYNTHETIC_ASSUMPTIONS_ONLY" or r["spatial_accessibility"]!="NOT_COMPUTABLE" or r["empirical_calibration"]!="NOT_PERFORMED":raise ValueError("wrong evidence state")
    if sha(p)!=SUMMARY_SHA or r["artifacts"]["summary.csv"]!=SUMMARY_SHA:raise ValueError("summary integrity mismatch")
    with p.open(newline="") as s:rows=list(csv.DictReader(s))
    if len(rows)!=9 or {(float(x["probability"]),int(x["capacity"])) for x in rows}!={(p,c) for p in (.2,.3,.4) for c in (50,75,100)}:raise ValueError("invalid scenario matrix")
    for x in rows:
        a,b,c=(float(x[k]) for k in ("min_coverage","mean_coverage","max_coverage"))
        if not 0<=a<=b<=c<=1 or not 0<=float(x["mean_backlog"])<math.inf:raise ValueError("invalid summary")
    return {"schema":"ffos.gama.pilot-handover/v0.1","state":"COMPLETED","action":"REVIEW_ARCHIVED_EVIDENCE","source_version":PIN,"source_run":46534196767,"manifest_sha256":sha(m),"summary_sha256":sha(p),"domain_state":"REVIEW_ONLY","epistemic_state":"SCENARIO_CALCULATED","scope":r["scope"],"spatial_accessibility":"NOT_COMPUTABLE","empirical_calibration":"NOT_PERFORMED","production_authorization":False,"canonical_write":False,"projecthub_sync":"REFERENCE_ONLY","verification_scope":"ARCHIVED_SUMMARY_INTEGRITY_NOT_NEW_EXECUTION"}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--source",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    if a.out.exists():raise ValueError("output exists")
    r=review(a.source);a.out.write_text(json.dumps(r,indent=2)+"\n");print(json.dumps(r,indent=2))
