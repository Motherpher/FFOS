"""Execute the B2 crosswalk's existing positive and adversarial CORE tests.

This is actual Python unittest execution and traceability, NOT independent
module acceptance, host verification, production readiness, or agent build.
"""
from __future__ import annotations

import argparse
import importlib.util
import io
import json
import sys
import unittest
from pathlib import Path

from ama_fin02_core_evidence import audit, CROSSWALK, INVENTORY, ROOT


def execute(inventory: dict, crosswalk: dict, *, root: Path = ROOT) -> dict:
    checked = audit(inventory, crosswalk, root)
    findings = list(checked["findings"])
    records = []
    tests_dir = root / "packages/agent-model/conformance/tests"
    if str(tests_dir) not in sys.path:
        sys.path.insert(0, str(tests_dir))
    if not findings:
        for index, row in enumerate(crosswalk["modules"]):
            module_id = row["id"]
            suite = unittest.TestSuite()
            try:
                # A module is loaded from a crosswalk path already validated
                # by the canonical AST/path audit above.
                test_path = root / row["test_file"]
                spec = importlib.util.spec_from_file_location(
                    "ama_b2_core_test_" + str(index), str(test_path))
                if spec is None or spec.loader is None:
                    raise RuntimeError("unloadable test module")
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                for polarity in ("positive_test", "negative_test"):
                    symbol = row[polarity]
                    classes = [obj for obj in vars(mod).values()
                               if isinstance(obj, type)
                               and issubclass(obj, unittest.TestCase)
                               and obj.__module__ == mod.__name__
                               and symbol in obj.__dict__]
                    if len(classes) != 1:
                        raise ValueError("ambiguous test method:" + symbol)
                    suite.addTest(classes[0](symbol))
                stream = io.StringIO()
                result = unittest.TextTestRunner(
                    stream=stream, verbosity=2, buffer=True).run(suite)
                passed = (result.testsRun == 2 and result.wasSuccessful()
                          and not result.skipped and not result.expectedFailures
                          and not result.unexpectedSuccesses)
                records.append({
                    "id": module_id,
                    "tests_run": result.testsRun,
                    "passed": passed,
                    "failures": len(result.failures),
                    "errors": len(result.errors),
                    "skipped": len(result.skipped),
                    "test_log": stream.getvalue(),
                    "module_accepted": False,
                })
                if not passed:
                    findings.append("MAPPED_CORE_TESTS_FAILED:" + module_id)
            except Exception as exc:
                records.append({"id": module_id, "tests_run": 0,
                                "passed": False, "module_accepted": False,
                                "test_log": "TEST_LOAD_ERROR: " +
                                            type(exc).__name__ + ": " + str(exc)})
                findings.append("MAPPED_CORE_TEST_LOAD_ERROR:" + module_id)
    return {
        "schema": "ama.fin02.b2-core-executed-test-evidence/v1",
        "scope": "13_CORE_MODULE_MAPPED_TEST_METHODS_ONLY",
        "status": ("EXECUTION_FAILED" if findings else
                   "MAPPED_TESTS_PASS_NOT_MODULE_ACCEPTANCE"),
        "core_modules": len(records),
        "test_count": sum(r["tests_run"] for r in records),
        "mapped_core_test_pass_count": sum(r["passed"] for r in records),
        "records": records,
        "findings": sorted(set(findings)),
        "independent_verifier_receipts": [],
        "core_modules_independently_accepted": 0,
        "host_obligations_discharge_verified": False,
        "module_implementation_complete": False,
        "agent_constructed": False,
        "release_authorized": False,
    }


def main() -> int:
    cli = argparse.ArgumentParser()
    cli.add_argument("--output", type=Path)
    args = cli.parse_args()
    inventory = json.loads((ROOT / INVENTORY).read_text(encoding="utf-8"))
    crosswalk = json.loads((ROOT / CROSSWALK).read_text(encoding="utf-8"))
    result = execute(inventory, crosswalk)
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
    print(output, end="")
    return int(bool(result["findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
