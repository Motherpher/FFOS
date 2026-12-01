#!/usr/bin/env python3
"""WP03 evidence coherence gate for the Bruno→R→GIS integration.

This is a non-networking, fail-closed *documentary* audit, never acceptance.
Only a Human Director and an independent reviewer can accept live effects.
Do not place raw source payloads, private URLs or credentials in its input.
"""
import argparse
import json
from pathlib import Path
import re
import sys

SCHEMA = "ffos.wp03.e2e-evidence.v1"
REQUIRED = (
    "director_work_order", "bruno_contract", "provider_ingestion",
    "r_transformation", "spatial_verification", "persistent_storage",
    "ffos_terminal_receipt"
)
SHA = re.compile(r"^[0-9a-f]{64}$")
COMMIT = re.compile(r"^[0-9a-f]{40}$")
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{3,119}$")
MAX_BYTES = 64 * 1024
ALLOWED_STATUS = {"PENDING", "FAILED", "VERIFIED"}
REQUIRED_IDENTITY = ("geography_level", "geography_code", "geography_vintage",
                     "observation_year", "indicator_id", "provider", "licence_ref")
RECEIPT_FIELDS = ("status", "run_id", "evidence_uri", "repo", "commit_sha", "asset_sha256")


def _safe_string(value, *, length=256):
    return isinstance(value, str) and 0 < len(value) <= length and "\n" not in value and "\r" not in value


def inspect(record):
    problems = []
    if not isinstance(record, dict):
        return {"decision": "HOLD", "blockers": ["Root must be a JSON object"]}
    if record.get("schema") != SCHEMA:
        problems.append("Unexpected evidence schema")
    run_id = record.get("run_id")
    if not isinstance(run_id, str) or not SAFE_ID.fullmatch(run_id):
        problems.append("Missing/invalid correlation run_id")
    if record.get("programme_wp") != "WP03":
        problems.append("Only programme WP03 evidence admitted")

    identity = record.get("identity")
    if not isinstance(identity, dict):
        identity = {}
        problems.append("Missing common analysis identity")
    for field in REQUIRED_IDENTITY:
        if not _safe_string(identity.get(field)):
            problems.append(f"Missing/invalid identity.{field}")
    if identity.get("geography_level") not in {"municipality", "DeSO", "RegSO"}:
        problems.append("Unapproved or incompatible spatial grain")
    if identity.get("geography_level") == "municipality":
        if not re.fullmatch(r"[0-9]{4}", str(identity.get("geography_code", ""))):
            problems.append("Municipality requires four-digit identifier")
    if str(identity.get("geography_vintage", "")).lower() in {"unknown", "latest", "n/a"}:
        problems.append("Unpinned geographic vintage")
    if not re.fullmatch(r"[0-9]{4}", str(identity.get("observation_year", ""))):
        problems.append("Invalid/unpinned observation year")

    stages = record.get("stages")
    if not isinstance(stages, dict):
        stages = {}
        problems.append("Missing stage evidence")
    for name in REQUIRED:
        item = stages.get(name)
        if not isinstance(item, dict):
            problems.append(f"{name}: no evidence record")
            continue
        if item.get("status") not in ALLOWED_STATUS:
            problems.append(f"{name}: invalid status")
        if item.get("status") != "VERIFIED":
            problems.append(f"{name}: not independently verified")
            continue
        for field in RECEIPT_FIELDS:
            if field not in item:
                problems.append(f"{name}: missing {field}")
        if item.get("run_id") != run_id:
            problems.append(f"{name}: run correlation mismatch")
        if not _safe_string(item.get("evidence_uri"), length=1024):
            problems.append(f"{name}: missing/restricted evidence reference")
        if not _safe_string(item.get("repo")):
            problems.append(f"{name}: missing source repository")
        if not isinstance(item.get("commit_sha"), str) or not COMMIT.fullmatch(item["commit_sha"]):
            problems.append(f"{name}: missing full source commit SHA")
        if not isinstance(item.get("asset_sha256"), str) or not SHA.fullmatch(item["asset_sha256"]):
            problems.append(f"{name}: missing artifact hash")
        for key in ("geography_level", "geography_code", "geography_vintage", "observation_year"):
            if item.get(key) != identity.get(key):
                problems.append(f"{name}: {key} mismatch")
        if item.get("source_rights_checked") is not True:
            problems.append(f"{name}: rights review not recorded")
        if item.get("independent_readback") is not True:
            problems.append(f"{name}: independent readback missing")

    # An R transform and GIS source must be from the same semantic level.
    spatial = stages.get("spatial_verification", {})
    if isinstance(spatial, dict) and spatial.get("status") == "VERIFIED":
        if spatial.get("geometry_source") in (None, "", "geoBoundaries SWE ADM1"):
            problems.append("Spatial geometry source missing or ADM1-only")
        if spatial.get("crs") != "EPSG:3006":
            problems.append("Spatial reference must be EPSG:3006 for this pilot")
        if not isinstance(spatial.get("feature_count"), int) or spatial.get("feature_count", 0) <= 0:
            problems.append("Spatial feature count missing")
        if spatial.get("statistical_join_verified") is not True:
            problems.append("Statistical-geographic join not verified")

    persistence = stages.get("persistent_storage", {})
    if isinstance(persistence, dict) and persistence.get("status") == "VERIFIED":
        if not _safe_string(persistence.get("storage_object_id")):
            problems.append("No persistent object identifier")
        if not _safe_string(persistence.get("storage_object_version")):
            problems.append("No persistent version")
        if persistence.get("readback_sha256") != persistence.get("asset_sha256"):
            problems.append("Persisted readback hash differs from advertised asset")
        if persistence.get("durability_reviewed") is not True:
            problems.append("Persistent storage durability not reviewed")

    if record.get("security_privacy_review") != "APPROVED":
        problems.append("Security and privacy review not approved")
    if record.get("harp_source_validation") != "APPROVED":
        problems.append("HARP source validation not approved")
    if record.get("ama_hcc_cdx_review") != "APPROVED":
        problems.append("AMA/HCC/CDX applicability review not approved")
    # Director approval is never generated by this tool.
    if record.get("director_decision") != "APPROVED":
        problems.append("Director acceptance decision not supplied")
    if not _safe_string(record.get("director_decision_ref"), length=1024):
        problems.append("Director approval source reference missing")

    return {
        "schema": "ffos.wp03.e2e-gate-result.v1",
        "decision": "HOLD" if problems else "MANUAL_INDEPENDENT_REVIEW_REQUIRED",
        "blockers": sorted(set(problems)),
        "receipt_count": len([x for x in stages.values() if isinstance(x, dict) and x.get("status") == "VERIFIED"]),
        "required_stage_count": len(REQUIRED),
        "disclaimer": "Machine checks coherence of claimed evidence only. Does not verify URLs, external effects, provider data, licence, or identity and cannot approve release."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, help="Local non-sensitive review result (never approval)")
    args = parser.parse_args()
    try:
        if args.manifest.is_symlink() or not args.manifest.is_file():
            raise ValueError("Missing or symlinked manifest")
        if args.manifest.stat().st_size > MAX_BYTES:
            raise ValueError("Manifest too large")
        record = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = inspect(record)
        payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            if args.output.exists() or args.output.is_symlink():
                raise ValueError("Refuse to overwrite previous audit result")
            with args.output.open("x", encoding="utf-8") as writer:
                writer.write(payload)
        else:
            sys.stdout.write(payload)
        return 2 if result["decision"] == "HOLD" else 0
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"WP03 INVALID AUDIT INPUT: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
