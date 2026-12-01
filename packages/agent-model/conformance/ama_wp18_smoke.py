"""WP18 fresh-temp-directory smoke for the non-authorizing source archive."""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from jsonschema import Draft202012Validator
from ama_wp18_package import verify_bundle, INDEX

def smoke(archive_path: Path) -> dict:
    raw = archive_path.read_bytes()
    check = verify_bundle(raw)
    problems = list(check["findings"])
    count = 0
    consumer_checked = False
    if not problems:
        with tempfile.TemporaryDirectory(prefix="ama-wp18-smoke-") as tmp:
            directory = Path(tmp)
            with zipfile.ZipFile(archive_path) as z:
                z.extractall(directory)
            model = directory / "packages/agent-model"
            manifest = json.loads((model/"ama-distribution-manifest.json").read_text())
            milestones = json.loads((model/"ama-milestones.json").read_text())
            coverage = json.loads((model/"ama-template-coverage.json").read_text())
            schema_paths = sorted((model/"schemas/v0.2").glob("*.schema.json"))
            for path in schema_paths:
                Draft202012Validator.check_schema(json.loads(path.read_text()))
                count += 1
            if count < 45:
                problems.append("INSUFFICIENT_SCHEMA_COVERAGE")
            if len(coverage.get("modules", [])) != 32:
                problems.append("INVALID_MODULE_COUNT")
            if milestones.get("milestone_order") != [f"M{i}" for i in range(8)]:
                problems.append("MILESTONE_ORDER_DRIFT")
            if manifest.get("architecture_version") != "0.2.0-candidate":
                problems.append("PREMATURE_VERSION_PROMOTION")
            if manifest.get("adoption",{}).get("agent_deployment_authorized") is not False:
                problems.append("AGENT_AUTHORITY_LEAK")
            # Verify the bundled validator runs from the extracted copy,
            # not the original repository checkout, with a hostile bundle.
            script = (
                "from ama_vnext import registry, validate_bundle; "
                "schemas=registry()[1]; "
                "assert len(schemas)>=45; "
                "errors=validate_bundle({'schema':'INVALID'}); "
                "assert errors and errors[0].startswith('SCHEMA:'); "
                "print('PORTABLE_VALIDATOR_NEGATIVE_PASS')"
            )
            env = dict(os.environ)
            env["PYTHONPATH"] = str(model / "conformance")
            run = subprocess.run(
                [sys.executable, "-c", script],
                cwd=directory, env=env, capture_output=True, text=True,
                timeout=60, check=False
            )
            consumer_checked = run.returncode == 0 and (
                "PORTABLE_VALIDATOR_NEGATIVE_PASS" in run.stdout)
            if not consumer_checked:
                problems.append("EXTRACTED_VALIDATOR_NOT_OPERATIONAL")
    return {"schema": "ama.wp18.portable-smoke/v1",
            "status": "CANDIDATE_SMOKE_PASS" if not problems else "SMOKE_FAIL",
            "schema_count": count,
            "extracted_validator_executed": consumer_checked,
            "package_sha256": check["package_sha256"],
            "findings": problems,
            "host_started": False, "agent_constructed": False,
            "release_authorized": False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = smoke(args.archive)
    data = json.dumps(result, indent=2)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(data)
    else:
        print(data,end="")
    return int(bool(result["findings"]))

if __name__ == "__main__":
    raise SystemExit(main())
