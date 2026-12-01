#!/usr/bin/env python3
"""Compare two *pre-screened* Bruno OpenCollection trees without exporting secrets.

This never reads a raw local Bruno environment. Both roots must be independently
sanitized first; compare only approved request/collection metadata definitions.
"""
import argparse
import json
from pathlib import Path
import sys

from archive_inventory import inventory

def compare(reference: Path, candidate: Path) -> dict:
    a = {x["path"]: x for x in inventory(reference)["files"]}
    b = {x["path"]: x for x in inventory(candidate)["files"]}
    old_only = sorted(a.keys() - b.keys())
    new_only = sorted(b.keys() - a.keys())
    modified = sorted(k for k in a.keys() & b.keys() if a[k]["sha256"] != b[k]["sha256"])
    identical = sorted(k for k in a.keys() & b.keys() if a[k]["sha256"] == b[k]["sha256"])
    return {
        "schema": "ffos-bruno-reconciliation-v1",
        "scope": "SANITIZED_DEFINITIONS_ONLY",
        "counts": {"reference":len(a), "candidate":len(b), "identical":len(identical),
                   "reference_only":len(old_only), "candidate_only":len(new_only), "modified":len(modified)},
        "reference_only":old_only,
        "candidate_only":new_only,
        "modified":modified,
        "status": "MATCH" if not (old_only or new_only or modified) else "DIFFERENCES_REQUIRE_REVIEW"
    }

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference", type=Path, required=True, help="Approved Git repository collection")
    p.add_argument("--candidate", type=Path, required=True, help="Independent sanitized local export (not original Bruno folder)")
    p.add_argument("--output", type=Path, help="Optional offline JSON discrepancy report")
    args = p.parse_args()
    try:
        if args.reference.resolve() == args.candidate.resolve():
            raise ValueError("Reference and candidate must be different folders")
        result = compare(args.reference, args.candidate)
        payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            output = args.output.resolve()
            for root in (args.reference.resolve(), args.candidate.resolve()):
                if output.is_relative_to(root):
                    raise ValueError("Do not write reconciliation output inside either collection")
            args.output.write_text(payload, encoding="utf-8")
        else:
            print(payload, end="")
    except (ValueError, OSError) as exc:
        print(f"RECONCILIATION BLOCKED: {exc}", file=sys.stderr)
        return 2
    return 0 if result["status"] == "MATCH" else 1

if __name__ == "__main__":
    raise SystemExit(main())
