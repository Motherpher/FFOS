"""B2: validate candidate source/test bindings for the 13 canonical CORE modules.

Static source crosswalk integrity only. Never claims tests executed, host
obligations discharged, module completion, independent review or release.
"""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
from ama_fin02_semantic_modules import CANONICAL_CORE

ROOT = Path(__file__).resolve().parents[3]
CROSSWALK = "docs/roadmap/AMA-FIN-02-B2-CORE-EVIDENCE-CROSSWALK.json"
INVENTORY = "packages/agent-model/ama-template-coverage.json"


def audit(inventory: dict, crosswalk: dict, root: Path = ROOT) -> dict:
    findings = []
    items = inventory.get("modules", []) if isinstance(inventory, dict) else []
    rows = crosswalk.get("modules", []) if isinstance(crosswalk, dict) else []
    if not isinstance(items, list):
        items = []
    if not isinstance(rows, list):
        rows = []
    source = {x.get("id"): x for x in items if isinstance(x, dict)}
    keys = [x.get("id") for x in rows if isinstance(x, dict)]
    if (len(items) != 32 or len(source) != 32 or
            len(rows) != 13 or len(keys) != 13 or
            len(set(keys)) != 13 or set(keys) != CANONICAL_CORE):
        findings.append("NONCANONICAL_CORE_EVIDENCE_SET")
    if (crosswalk.get("independently_accepted_core_modules") != 0 or
            crosswalk.get("authority") != "NON_AUTHORIZING_STATIC_SOURCE_MAPPING"):
        findings.append("FORGED_CORE_ACCEPTANCE_CLAIM")
    if any(source.get(name, {}).get("requirement") != "CORE" for name in CANONICAL_CORE):
        findings.append("CORE_INVENTORY_CLASSIFICATION_DRIFT")
    assessments = []
    for row in rows:
        if not isinstance(row, dict):
            findings.append("INVALID_CROSSWALK_ROW")
            continue
        name = row.get("id")
        errors = []
        if name not in CANONICAL_CORE:
            errors.append("UNKNOWN_CORE_MODULE")
        if row.get("stage") != source.get(name, {}).get("milestone"):
            errors.append("STAGE_MISMATCH")
        if row.get("evidence_status") != "SOURCE_AND_TEST_MAPPING_ONLY_NOT_INDEPENDENT_ACCEPTANCE":
            errors.append("UNSUPPORTED_EVIDENCE_STATUS")
        if row.get("host_attestation") != "NOT_ATTESTED":
            errors.append("UNSUPPORTED_HOST_ATTESTATION")
        for label in ("source", "test_file"):
            path = row.get(label)
            if (not isinstance(path, str) or not path.startswith(
                    "packages/agent-model/conformance/") or
                    ".." in Path(path).parts or not path.endswith(".py")):
                errors.append("INVALID_" + label.upper() + "_PATH")
                continue
            full_path = root / path
            if not full_path.is_file():
                errors.append("MISSING_" + label.upper())
                continue
            try:
                tree = ast.parse(full_path.read_text(encoding="utf-8"))
            except (OSError, SyntaxError, UnicodeError):
                errors.append("INVALID_" + label.upper() + "_SOURCE")
                continue
            names = {node.name for node in ast.walk(tree)
                     if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
            fields = (("entrypoint",) if label == "source"
                      else ("positive_test", "negative_test"))
            for field in fields:
                symbol = row.get(field)
                if (not isinstance(symbol, str) or
                        (label == "test_file" and not symbol.startswith("test_")) or
                        symbol not in names):
                    errors.append("UNRESOLVED_" + field.upper())
        if row.get("positive_test") == row.get("negative_test"):
            errors.append("TEST_POLARITY_NOT_DISTINCT")
        findings.extend(code + ":" + str(name) for code in errors)
        assessments.append({"id": name, "source_and_test_symbols_present": not errors,
                            "release_claim": "NOT_COMPLETED",
                            "independent_verification": False,
                            "host_verified": False, "errors": sorted(set(errors))})
    return {"schema": "ama.fin02.b2-core-evidence-audit/v1",
            "core_count": len(assessments),
            "candidate_source_test_maps": sum(x["source_and_test_symbols_present"]
                                              for x in assessments),
            "assessments": assessments,
            "findings": sorted(set(findings)),
            "status": "INVALID" if findings else "SOURCE_SYMBOLS_MAPPED_ONLY",
            "tests_executed_by_this_audit": False,
            "independently_accepted_core_modules": 0,
            "module_implementation_complete": False,
            "agent_constructed": False, "release_authorized": False}


def main() -> int:
    cli = argparse.ArgumentParser()
    cli.add_argument("--output", type=Path)
    args = cli.parse_args()
    inventory = json.loads((ROOT / INVENTORY).read_text(encoding="utf-8"))
    crosswalk = json.loads((ROOT / CROSSWALK).read_text(encoding="utf-8"))
    result = audit(inventory, crosswalk)
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
    print(output, end="")
    return int(bool(result["findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
