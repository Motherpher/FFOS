"""WP18 reproducible, non-authorizing AMA architecture candidate distribution.

This deliberately DOES NOT publish v1.0.0, execute agents, or claim that a
packaged v0.2 candidate equals an accepted AMA 1.0 contract.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[3]
MODEL = "packages/agent-model/"
EXPLICIT = (
    "packages/agent-model/ama-distribution-manifest.json",
    "packages/agent-model/ama-release-gates.json",
    "packages/agent-model/ama-template-coverage.json",
    "packages/agent-model/ama-milestones.json",
    "packages/agent-model/agent-manifest.schema.json",
    "packages/agent-model/conformance/requirements.txt",
)
PATTERNS = (
    "packages/agent-model/schemas/v0.2/*.schema.json",
    "packages/agent-model/conformance/*.py",
    "packages/agent-model/conformance/fixtures/*.json",
    "packages/agent-model/src/*.ts",
)
INDEX = "AMA-PACKAGE-INDEX.json"
EXPECTED_STATUS = "ENGINEERING_CANDIDATE"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def source_files(root: Path = ROOT) -> dict[str, bytes]:
    paths = {root / name for name in EXPLICIT}
    for pattern in PATTERNS:
        paths.update(root.glob(pattern))
    if any(not path.is_file() or path.is_symlink() for path in paths):
        raise ValueError("MISSING_OR_SYMLINK_SOURCE")
    files = {}
    for path in sorted(paths, key=lambda x: x.as_posix()):
        relative = path.relative_to(root).as_posix()
        if not relative.startswith(MODEL) or ".." in PurePosixPath(relative).parts:
            raise ValueError("INVALID_SOURCE_PATH")
        files[relative] = path.read_bytes()
    if not any("/schemas/v0.2/" in p for p in files):
        raise ValueError("NO_SCHEMA_FILES")
    return files


def make_bundle(root: Path = ROOT) -> bytes:
    files = source_files(root)
    manifest = json.loads(files["packages/agent-model/ama-distribution-manifest.json"])
    if (manifest.get("status") != EXPECTED_STATUS or
        manifest.get("architecture_version") != "0.2.0-candidate" or
        manifest.get("adoption", {}).get("architecture_accepted") is not False):
        raise ValueError("CANDIDATE_STATUS_REQUIRED")
    index = {
        "schema": "ama.wp18.portable-source-package/v1",
        "distribution_status": "CANDIDATE_NOT_RELEASED",
        "source_architecture_version": manifest["architecture_version"],
        "declared_future_release": "v1.0.0",
        "scope": "PORTABLE_ARCHITECTURE_NO_HOST_OR_AGENT",
        "files": [{"path": p, "sha256": sha(data), "bytes": len(data)}
                  for p, data in sorted(files.items())],
        "independent_verification": False,
        "director_accepted": False,
        "agent_constructed": False,
        "release_authorized": False,
    }
    payload = {**files, INDEX: (json.dumps(index, indent=2, sort_keys=True) + "\n").encode()}
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, data in sorted(payload.items()):
            info = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return out.getvalue()


def verify_bundle(data: bytes) -> dict:
    violations = []
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            members = archive.infolist()
            names = [item.filename for item in members]
            if len(names) != len(set(names)) or INDEX not in names:
                violations.append("INVALID_MEMBER_SET")
            for item in members:
                p = PurePosixPath(item.filename)
                mode = (item.external_attr >> 16) & 0o170000
                if (p.is_absolute() or ".." in p.parts or
                    (item.filename != INDEX and not item.filename.startswith(MODEL)) or
                    mode not in (0, 0o100000) or item.is_dir()):
                    violations.append("UNSAFE_ARCHIVE_MEMBER:" + item.filename)
            index = json.loads(archive.read(INDEX))
            declared = index.get("files", [])
            expected = {row["path"]: row for row in declared}
            if (len(declared) != len(expected) or
                set(names) != set(expected) | {INDEX}):
                violations.append("MANIFEST_MEMBER_MISMATCH")
            if index.get("release_authorized") is not False or index.get("director_accepted") is not False:
                violations.append("FALSE_RELEASE_CLAIM")
            for path, row in expected.items():
                if path in names:
                    payload = archive.read(path)
                    if sha(payload) != row.get("sha256") or len(payload) != row.get("bytes"):
                        violations.append("DIGEST_OR_SIZE_MISMATCH:" + path)
            version = json.loads(archive.read(
                "packages/agent-model/ama-distribution-manifest.json"))
            if version.get("status") != EXPECTED_STATUS or version.get("architecture_version") != "0.2.0-candidate":
                violations.append("STATUS_MISMATCH")
    except (OSError, KeyError, ValueError, zipfile.BadZipFile, json.JSONDecodeError) as exc:
        violations.append("INVALID_ARCHIVE:" + type(exc).__name__)
    return {"schema": "ama.wp18.package-verification/v1",
            "status": "REJECTED" if violations else "CANDIDATE_PACKAGE_INTEGRITY_PASS",
            "package_sha256": sha(data), "findings": sorted(set(violations)),
            "independent_accepted": False, "release_authorized": False}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path)
    p.add_argument("--verify", type=Path)
    p.add_argument("--report", type=Path)
    args = p.parse_args()
    if bool(args.output) == bool(args.verify):
        p.error("specify exactly one of --output or --verify")
    if args.output:
        raw = make_bundle()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(raw)
    else:
        raw = args.verify.read_bytes()
    report = verify_bundle(raw)
    text = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text)
    else:
        print(text, end="")
    return int(bool(report["findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
