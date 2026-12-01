"""WP18 final release preflight; intentionally incapable of granting authority.

CI-generated test results are useful evidence but cannot independently attest
the implementer, Director, live host or official GitHub release. Only an
external governed release action may advance the version after those proofs.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from ama_fin02_semantic_modules import CONTROLS, CANONICAL_CORE

ROOT = Path(__file__).resolve().parents[3]
SHA40 = re.compile(r"^[0-9a-f]{40}$")
SIX = (
    "normative_contract", "validation", "negative_regression",
    "construction_blueprint", "compatibility", "host_obligations",
)


def preflight(state: dict, queue: dict, inventory: dict, register: dict,
              manifest: dict, *, source_head: str) -> dict:
    structural = []
    blockers = []
    modules = inventory.get("modules", []) if isinstance(inventory, dict) else []
    rows = queue.get("module_work_items", []) if isinstance(queue, dict) else []
    requirements = register.get("items", []) if isinstance(register, dict) else []
    if not SHA40.fullmatch(source_head or ""):
        structural.append("INVALID_EXACT_HEAD")
    if len(modules) != 32 or len(rows) != 32:
        structural.append("MODULE_COUNT_DRIFT")
    labels = [r.get("id") for r in rows if isinstance(r, dict)]
    if len(labels) != 32 or len(set(labels)) != 32 or set(labels) != set(CONTROLS):
        structural.append("NONCANONICAL_MODULE_IDS")
    modulemap = {m.get("id"): m for m in modules if isinstance(m, dict)}
    if set(modulemap) != set(CONTROLS):
        structural.append("NONCANONICAL_INVENTORY")
    for item in rows:
        if not isinstance(item, dict):
            structural.append("MALFORMED_MODULE_ROW")
            continue
        name = item.get("id")
        expected = "CORE" if name in CANONICAL_CORE else "OPTIONAL"
        if item.get("classification") != expected or modulemap.get(name, {}).get("requirement") != expected:
            structural.append("MODULE_CLASSIFICATION_DRIFT:" + str(name))
        dims = item.get("six_dimension_status", {})
        if not isinstance(dims, dict) or set(dims) != set(SIX):
            structural.append("SIX_DIMENSION_SHAPE:" + str(name))
            continue
        for key in SIX:
            # Even a status string saying VERIFIED is insufficient evidence.
            if dims[key] != "INDEPENDENTLY_VERIFIED":
                blockers.append("MODULE_EVIDENCE:" + str(name) + ":" + key)
        if item.get("catalog_release_claim") != "COMPLETE":
            blockers.append("MODULE_NOT_RELEASE_COMPLETE:" + str(name))
    req_ids = [r.get("id") for r in requirements if isinstance(r, dict)]
    if len(req_ids) != 96 or len(set(req_ids)) != 96:
        structural.append("FIN01_96_REQUIREMENT_SET_DRIFT")
    for item in requirements:
        if not isinstance(item, dict):
            structural.append("INVALID_REQUIREMENT")
            continue
        if (item.get("test_state") != "VERIFIED_EXECUTED" and
            item.get("decision") not in ("DIRECTOR_ADJUDICATED",)):
            blockers.append("FIN01_REQUIREMENT_NOT_CLOSED:" + str(item.get("id")))
    wp16, wp17 = state.get("wp16", {}), state.get("wp17", {})
    if state.get("operational_wps") not in (["WP16", "WP17"], ["WP18"]):
        structural.append("UNKNOWN_WP_CONTROL")
    if not isinstance(wp16, dict) or not isinstance(wp17, dict):
        structural.append("INVALID_DEPENDENCY_GATE")
        wp16, wp17 = {}, {}
    if wp16.get("frozen_release_candidate_sha") != source_head:
        blockers.append("UNFROZEN_OR_MISMATCHED_RC_HEAD")
    if wp16.get("all_six_dimensions_verified") != 32:
        blockers.append("32_MODULE_INDEPENDENT_ACCEPTANCE_MISSING")
    for key in ("K02", "K03"):
        if wp17.get("authority_decisions", {}).get(key) not in (
            "DIRECTOR_APPROVED_OPTION_A", "DIRECTOR_APPROVED_OPTION_B",
            "DIRECTOR_APPROVED_OPTION_C"
        ):
            blockers.append("DIRECTOR_J2_PENDING:" + key)
    if wp17.get("independent_verifier_receipt") is None:
        blockers.append("INDEPENDENT_VERIFIER_RECEIPT_MISSING")
    if wp17.get("director_acceptance_receipt") is None:
        blockers.append("DIRECTOR_SHA_ACCEPTANCE_MISSING")
    if wp17.get("release_authorized") is not True:
        blockers.append("EXTERNAL_RELEASE_AUTHORITY_NOT_GRANTED")
    if manifest.get("architecture_version") != "1.0.0":
        blockers.append("VERSION_STILL_CANDIDATE")
    if manifest.get("adoption", {}).get("agent_deployment_authorized") is not False:
        structural.append("AGENT_DEPLOYMENT_AUTHORITY_LEAK")
    return {
        "schema": "ama.wp18.release-preflight/v1",
        "source_head": source_head,
        "module_count": len(modules),
        "fin01_count": len(requirements),
        "structural_findings": sorted(set(structural)),
        "release_blockers": sorted(set(blockers)),
        "status": "INVALID_SOURCE" if structural else "RELEASE_HOLD" if blockers else "EXTERNAL_FINAL_AUDIT_REQUIRED",
        "ci_pass_is_independent_acceptance": False,
        "independent_verification_performed_by_this_gate": False,
        "director_approval_granted_by_this_gate": False,
        "release_authorized_by_this_gate": False,
        "agent_activated": False
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--source-head", required=True)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    def load(path):
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    report = preflight(
        load("docs/roadmap/AMA-WP16-WP17-STATE.json"),
        load("docs/roadmap/AMA-FIN-02-32-MODULE-EXECUTION-QUEUE.json"),
        load("packages/agent-model/ama-template-coverage.json"),
        load("docs/roadmap/AMA-REQUIREMENTS-DECISION-REGISTER.json"),
        load("packages/agent-model/ama-distribution-manifest.json"),
        source_head=args.source_head,
    )
    output = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output)
    else:
        print(output, end="")
    # In a reporting CI lane, HOLD is expected; malformed structure fails CI.
    return int(bool(report["structural_findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
