"""WP16: execute negative construction/admission controls across all 19 OPTIONAL modules.

The checks are portable, offline and NON-AUTHORIZING. Passing them does not
prove full module semantics, live policy authority, host custody or approval.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from ama_fin02_semantic_modules import CONTROLS, CANONICAL_CORE, validate_module_contracts

ROOT = Path(__file__).resolve().parents[3]


def synthetic_configuration(inventory: dict) -> dict:
    return {"modules": [
        {"id": name, "enabled": name in CANONICAL_CORE,
         "version": "1.0.0" if name in CANONICAL_CORE else None,
         "controls": ({k: "synthetic/ref/" + name + "/" + k for k in CONTROLS[name]}
                      if name in CANONICAL_CORE else {}),
         "host_obligations": list(next(
             (r.get("remaining_host_obligations", []) for r in inventory["modules"]
              if r.get("id") == name), []))}
        for name in CONTROLS
    ]}


def assess(inventory: dict) -> dict:
    errors = []
    records = []
    if not isinstance(inventory, dict) or not isinstance(inventory.get("modules"), list):
        return {"schema": "ama.wp16.optional-negative-evidence/v1",
                "status": "INVALID_SOURCE", "errors": ["INVALID_INVENTORY"],
                "records": [], "checks_run": 0, "verified_complete": 0,
                "release_authorized": False}
    original = synthetic_configuration(inventory)
    baseline = validate_module_contracts(inventory, original)
    if baseline["findings"]:
        errors.append("BASELINE_INVALID:" + ";".join(baseline["findings"]))
    names = [name for name in CONTROLS if name not in CANONICAL_CORE]
    for name in names:
        cfg = copy.deepcopy(original)
        row = next(r for r in cfg["modules"] if r["id"] == name)
        row["enabled"] = True
        row["version"] = "1.0.0"
        row["controls"] = {k: "synthetic/ref/" + name + "/" + k for k in CONTROLS[name]}
        no_approval = validate_module_contracts(inventory, cfg)
        row["approval_ref"] = "synthetic/external/approval"
        row["approval_attested"] = False
        no_attestor = validate_module_contracts(inventory, cfg)
        row["approval_attested"] = True
        candidate = validate_module_contracts(inventory, cfg)
        first = CONTROLS[name][0]
        row["controls"].pop(first)
        missing_control = validate_module_contracts(inventory, cfg)
        guards = {
            "off_by_default": not next(r for r in original["modules"] if r["id"] == name)["enabled"],
            "approval_mandatory": "OPTIONAL_APPROVAL_REQUIRED:" + name in no_approval["findings"],
            "unattested_approval_denied": "OPTIONAL_APPROVAL_UNATTESTED:" + name in no_attestor["findings"],
            "candidate_never_authorizes": (
                candidate["findings"] == [] and
                candidate["agent_activation_authorized"] is False and
                candidate["independent_verified_complete"] == 0),
            "missing_control_denied": "CONTROL_MISSING:" + name + ":" + first in missing_control["findings"],
        }
        passed = all(guards.values())
        if not passed:
            errors.append("OPTIONAL_NEGATIVE_GUARD_FAILED:" + name)
        records.append({"id": name, "checks": guards, "passed": passed,
                        "independent_acceptance": False})
    return {"schema": "ama.wp16.optional-negative-evidence/v1",
            "status": "INVALID" if errors else "CANDIDATE_NEGATIVE_GUARDS_PASS",
            "optional_count": len(records), "checks_run": 5 * len(records),
            "checks_passed": sum(sum(v for v in x["checks"].values()) for x in records),
            "records": records, "errors": errors,
            "verified_complete": 0, "host_attested": False,
            "independent_verifier_receipts": [],
            "agent_constructed": False, "release_authorized": False}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    inventory = json.loads((ROOT / "packages/agent-model/ama-template-coverage.json").read_text())
    report = assess(inventory)
    body = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(body)
    print(body, end="")
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
