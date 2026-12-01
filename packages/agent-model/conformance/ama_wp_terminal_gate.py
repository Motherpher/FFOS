"""AMA two-WP immutable execution-state audit; never grants release authority.

WP16 can provide technical construction evidence; WP17 requires independent
attestation, authoritative J2 decisions and Director acceptance. This audit
can only report readiness gaps, never substitute for those external actions.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from ama_fin02_semantic_modules import CANONICAL_CORE, CONTROLS

ROOT = Path(__file__).resolve().parents[3]
SIX = (
    "normative_contract", "validation", "negative_regression",
    "construction_blueprint", "compatibility", "host_obligations",
)
HEAD = re.compile(r"^[0-9a-f]{40}$")


def inspect(state: dict, queue: dict, inventory: dict, *, source_head: str) -> dict:
    violations = []
    blockers = []
    if state.get("operational_wps") != ["WP16", "WP17"]:
        violations.append("INVALID_TWO_WP_ORDER")
    if set(state.get("retired_operational_sequence", [])) != {
        "B2", "B3", "B4", "B5", "B6", "B7"
    } or state.get("historical_evidence_retained") is not True:
        violations.append("HISTORICAL_EVIDENCE_OR_RETIREMENT_DRIFT")
    if not isinstance(source_head, str) or not HEAD.fullmatch(source_head):
        violations.append("IMMUTABLE_SOURCE_HEAD_REQUIRED")
    rows = queue.get("module_work_items", [])
    items = inventory.get("modules", [])
    if not isinstance(rows, list) or not isinstance(items, list):
        rows, items = [], []
        violations.append("MODULE_INPUT_NOT_ARRAY")
    keys = [x.get("id") for x in rows if isinstance(x, dict)]
    original = {x.get("id"): x for x in items if isinstance(x, dict)}
    if (len(rows) != 32 or len(keys) != 32 or len(set(keys)) != 32 or
        set(keys) != set(CONTROLS) or len(items) != 32 or
        len(original) != 32 or set(original) != set(CONTROLS)):
        violations.append("NONCANONICAL_32_MODULE_INVENTORY")
    progress = []
    for row in rows:
        if not isinstance(row, dict):
            violations.append("INVALID_MODULE_WORK_ITEM")
            continue
        key = row.get("id")
        klass = "CORE" if key in CANONICAL_CORE else "OPTIONAL"
        if row.get("classification") != klass or original.get(key, {}).get("requirement") != klass:
            violations.append("CANONICAL_CLASSIFICATION_DRIFT:" + str(key))
        if row.get("milestone") != original.get(key, {}).get("milestone"):
            violations.append("CANONICAL_MILESTONE_DRIFT:" + str(key))
        dims = row.get("six_dimension_status")
        if not isinstance(dims, dict) or set(dims) != set(SIX):
            violations.append("INCOMPLETE_SIX_DIMENSION_RECORD:" + str(key))
            dims = {}
        complete = []
        for field in SIX:
            val = dims.get(field)
            # Status text is not executable or independent evidence.
            if not isinstance(val, str) or not val.strip():
                violations.append("INVALID_DIMENSION_STATUS:" + str(key) + ":" + field)
            if val != "INDEPENDENTLY_VERIFIED":
                blockers.append("UNVERIFIED_DIMENSION:" + str(key) + ":" + field)
            else:
                complete.append(field)
        if row.get("catalog_release_claim") == "COMPLETE" or row.get("release_disposition") not in ("HOLD", "REVIEW"):
            violations.append("UNATTESTED_RELEASE_CLAIM:" + str(key))
        progress.append({
            "module": key, "classification": klass, "dimension_count": len(dims),
            "status_only_claims": len(complete),
            "independently_accepted": False,
        })

    w16 = state.get("wp16", {})
    w17 = state.get("wp17", {})
    if w16.get("state") not in ("IN_PROGRESS", "RC_REVIEW"):
        violations.append("INVALID_WP16_STATE")
    if w17.get("state") != "PREPARATION_RELEASE_HOLD":
        violations.append("WP17_PREMATURE_STATE")
    if w16.get("module_total") != 32 or w16.get("core_total") != 13 or w16.get("optional_total") != 19:
        violations.append("WP16_CARDINALITY_DRIFT")
    if w16.get("all_six_dimensions_verified") != 0:
        violations.append("UNATTESTED_WP16_COMPLETION")
    if w17.get("release_authorized") is not False:
        violations.append("PREMATURE_RELEASE_AUTHORITY")
    if w17.get("independent_verifier_receipt") is not None:
        violations.append("UNVERIFIED_INDEPENDENT_RECEIPT")
    if w17.get("director_acceptance_receipt") is not None:
        violations.append("UNVERIFIED_DIRECTOR_ACCEPTANCE")
    decisions = w17.get("authority_decisions", {})
    for key in ("K02", "K03"):
        if decisions.get(key) != "OPEN_J2_DIRECTOR":
            violations.append("UNVERIFIED_J2_RESOLUTION:" + key)
        blockers.append("DIRECTOR_J2_DECISION_PENDING:" + key)
    if state.get("fin01", {}).get("no_direct_test_link", 26) != 0:
        blockers.append("FIN01_DIRECT_EVIDENCE_GAPS")
    if w16.get("frozen_release_candidate_sha") is None:
        blockers.append("WP16_IMMUTABLE_RC_NOT_FROZEN")
    for key in ("agent_build", "agent_activation", "pr34_merge_without_acceptance", "self_attestation"):
        if state.get("prohibitions", {}).get(key) is not True:
            violations.append("GOVERNANCE_PROHIBITION_REMOVED:" + key)
    blockers.extend(("INDEPENDENT_VERIFIER_ATTESTATION_REQUIRED",
                     "DIRECTOR_ACCEPTANCE_REQUIRED",
                     "HOST_OBLIGATIONS_NOT_INDEPENDENTLY_ATTESTED"))
    return {
        "schema": "ama.terminal-wp-gate/v1",
        "source_head": source_head,
        "operational_wps": ["WP16", "WP17"],
        "module_rows_seen": len(progress),
        "core_count": sum(x["classification"] == "CORE" for x in progress),
        "optional_count": sum(x["classification"] == "OPTIONAL" for x in progress),
        "technical_source_findings": sorted(set(violations)),
        "acceptance_blockers": sorted(set(blockers)),
        "status": "INVALID_SOURCE" if violations else "WP16_ACTIVE_WP17_HOLD",
        "independent_module_acceptances": 0,
        "independent_verification_executed": False,
        "wp16_complete": False, "wp17_complete": False,
        "director_accepted": False,
        "agent_constructed": False,
        "release_authorized": False,
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--source-head", required=True)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    state = json.loads((ROOT / "docs/roadmap/AMA-WP16-WP17-STATE.json").read_text())
    queue = json.loads((ROOT / "docs/roadmap/AMA-FIN-02-32-MODULE-EXECUTION-QUEUE.json").read_text())
    inventory = json.loads((ROOT / "packages/agent-model/ama-template-coverage.json").read_text())
    result = inspect(state, queue, inventory, source_head=args.source_head)
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output)
    print(output, end="")
    return int(bool(result["technical_source_findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
