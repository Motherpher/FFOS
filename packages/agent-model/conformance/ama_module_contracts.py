"""WP18: executable portable boundary contracts for the canonical 32 modules.

This layer assesses concrete typed values and proposed operations. Existing
M1-M6 bundle/semantic validators remain authoritative for native bundle
records. Supplied facts are not authenticated host facts: PASS is a static
boundary result, never permission to execute, release, or accept a module.
"""
from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from jsonschema import Draft202012Validator
from ama_fin02_semantic_modules import CANONICAL_CORE, CONTROLS
from ama_fin02_migration import assess_transition
from ama_fin02_host_contract import assess_host_obligations
from ama_authorization import _canonical_scope

MODEL = Path(__file__).resolve().parents[1]
SPEC_PATH = MODEL / "ama-module-boundary-contracts.json"
VERSION = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
EFFECTS = {name: n for n, name in enumerate(("E0_OBSERVE", "E1_INTERNAL_STATE",
    "E2_REPOSITORY_CHANGE", "E3_EXTERNAL_EFFECT", "E4_AUTHORITY_CHANGE"))}
HEX = re.compile(r"^[0-9a-f]{64}$")


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def instant(value):
    if not isinstance(value, str):
        raise ValueError("TIME_REQUIRED")
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None or result.utcoffset() is None:
        raise ValueError("TIMEZONE_REQUIRED")
    return result


def within(child, parent):
    # Reject ambiguous/traversal scopes instead of normalizing a privilege.
    return (_canonical_scope(child) and _canonical_scope(parent) and
            (child == parent or child.startswith(parent + "/")))


def ceiling(requested, maximum):
    return EFFECTS[requested] <= EFFECTS[maximum]


def graph_ok(nodes, edges, start, terminals):
    if len(set(nodes)) != len(nodes) or start not in nodes or not terminals:
        return False
    if not set(terminals) <= set(nodes) or len(set(terminals)) != len(terminals):
        return False
    graph = {node: [] for node in nodes}
    for left, right in edges:
        if left not in graph or right not in graph or right in graph[left]:
            return False
        graph[left].append(right)
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            return False
        if node in visited:
            return True
        visiting.add(node)
        if not all(visit(child) for child in graph[node]):
            return False
        visiting.remove(node)
        visited.add(node)
        return True
    return (visit(start) and visited == set(nodes)
            and all(bool(graph[n]) == (n not in terminals) for n in nodes))


def fresh(p):
    return instant(p["observed_at"]) <= instant(p["at"]) < instant(p["expires_at"])


def identity(p):
    return p["definition_id"] == p["expected_definition_id"] and p["definition_version"] == p["expected_version"] and len(set(p["run_ids"])) == len(p["run_ids"])


def mandate(p):
    return not p["revoked"] and fresh(p) and any(within(p["resource_scope"], s) for s in p["granted_scopes"])


def instruction(p):
    # Source roles have fixed precedence; retrieved/user data never becomes governance.
    return p["requested_role"] in {"SYSTEM", "DEVELOPER", "USER", "DATA"} and p["requested_role"] == p["source_role"] and not (p["source_role"] == "DATA" and p["authority_claim"])


def capability(p):
    return p["capability_id"] in p["registered_capabilities"] and ceiling(p["requested_effect"], p["effect_ceiling"]) and any(within(p["resource_scope"], s) for s in p["allowed_scopes"])


def workflow(p):
    return graph_ok(p["nodes"], p["edges"], p["entry"], p["terminals"])


def command(p):
    tokens = [r["token"] for r in p["registry"]]
    return (len(tokens) == len(set(tokens)) and any(r["token"] == p["token"] and r["workflow_id"] == p["workflow_id"] and r["workflow_version"] == p["workflow_version"] for r in p["registry"]))


def adapter(p):
    return (p["requested_effect"] in p["supported_effects"]
            and (not p["credential_required"] or bool(p["credential_ref"]))
            and not p["contains_secret_material"])


def authorization(p):
    return (p["decision"] == "PERMIT" and fresh(p) and not p["revoked"]
            and p["request_digest"] == p["decision_request_digest"]
            and p["issuer_ref"] != p["execution_principal_ref"])


def task_execution(p):
    # Run transition vocabulary is canonical M4. Terminal states do not retry.
    allowed = {"QUEUED": {"RUNNING", "HOLD", "CANCELLED"},
               "RUNNING": {"HOLD", "PASS", "FAIL", "CANCELLED"},
               "HOLD": {"RUNNING", "CANCELLED", "FAIL"},
               "PASS": set(), "FAIL": set(), "CANCELLED": set()}
    return (p["next_state"] in allowed[p["state"]] and p["attempt"] <= p["max_attempts"]
            and not p["unresolved_effect"] and not (p["cancel_requested"] and p["next_state"] != "CANCELLED"))


def evidence(p):
    return (canonical_digest(p["payload"]) == p["payload_sha256"]
            and p["correlation_id"] == p["expected_correlation_id"]
            and p["evidence_id"] not in p["existing_evidence_ids"])


def conformance(p):
    return (p["positive_cases"] > 0 and p["negative_cases"] > 0
            and p["failed_cases"] == 0 and not p["runtime_approval_claim"])


def lifecycle(p):
    return bool(VERSION.fullmatch(p["from_version"]) and VERSION.fullmatch(p["to_version"])
                and not p["activation_requested"] and (p["from_version"] == p["to_version"] or
                (p["compatibility_ref"] and p["rollback_ref"] and p["migration_review_ref"])))


def cognition(p):
    return (p["model_digest"] in p["allowed_model_digests"]
            and p["tokens_used"] <= p["token_budget"] and p["iterations_used"] <= p["iteration_budget"])


def context(p):
    return (sum(x["tokens"] for x in p["segments"]) <= p["token_budget"] and
            all(x["source_role"] == x["assigned_role"] and not
                (x["source_role"] == "DATA" and x["authority_claim"]) for x in p["segments"]))


def memory(p):
    return (fresh(p) and p["consent_ref"] != "" and not p["authority_claim"] and
            any(within(p["resource_scope"], s) for s in p["allowed_scopes"]))


def retrieval(p):
    return (fresh(p) and p["source_ref"] in p["allowed_sources"] and
            not p["authority_claim"] and any(within(p["resource_scope"], s) for s in p["allowed_scopes"]))


def knowledge(p):
    return (fresh(p) and not p["revoked"] and p["source_ref"] in p["admitted_sources"]
            and p["content_sha256"] == p["pinned_sha256"] and not p["authority_claim"])


def multi_agent(p):
    # Delegation may only attenuate, never grant new scope or effect.
    return (p["issuer_ref"] != p["delegate_ref"] and p["delegate_ref"] not in p["ancestor_refs"]
            and not p["revoked"] and ceiling(p["delegated_effect"], p["parent_effect_ceiling"])
            and all(any(within(s, parent) for parent in p["parent_scopes"]) for s in p["delegated_scopes"]))


def eventing(p):
    return (p["source_ref"] in p["allowed_sources"] and p["event_key"] not in p["seen_event_keys"]
            and p["command_id"] == p["pinned_command_id"] and ceiling(p["requested_effect"], p["effect_ceiling"]))


def durability(p):
    return (p["lease_epoch"] == p["expected_epoch"] and p["checkpoint_digest"] == p["pinned_checkpoint_digest"]
            and p["effect_id"] not in p["unresolved_effect_ids"])


def human_interaction(p):
    return (fresh(p) and p["approval_ref"] != "" and p["approver_ref"] != p["execution_principal_ref"]
            and p["request_digest"] == p["approved_request_digest"] and p["decision"] == "APPROVE")


def observability(p):
    return (p["correlation_id"] == p["expected_correlation_id"] and
            not p["secret_material_present"] and not p["authority_claim"])


def evaluation(p):
    return (p["evaluator_ref"] != p["execution_principal_ref"] and p["cases_run"] > 0
            and p["cases_passed"] <= p["cases_run"]
            and p["cases_passed"] * 100 >= p["minimum_pass_percent"] * p["cases_run"]
            and p["false_allows"] == 0 and p["false_denies"] == 0)


def safety(p):
    return (not p["mandatory_stop"] and p["risk_class"] in p["admitted_risk_classes"]
            and ceiling(p["requested_effect"], p["effect_ceiling"]))


def privacy(p):
    return (fresh(p) and p["recipient_ref"] in p["allowed_recipients"]
            and set(p["requested_fields"]) <= set(p["necessary_fields"])
            and p["purpose"] in p["allowed_purposes"])


def secrets(p):
    return (not p["contains_secret_material"] and not p["revoked"] and fresh(p)
            and p["secret_ref"] in p["allowed_secret_refs"])


def interoperability(p):
    # Transport-neutral negotiation only. MCP/A2A pins remain J2 decisions.
    return (p["requested_protocol"] in p["supported_protocols"]
            and p["requested_version"] == p["pinned_version"]
            and set(p["requested_capabilities"]) <= set(p["advertised_capabilities"])
            and not p["authority_claim"])


def deployment(p):
    return (p["build_digest"] == p["pinned_digest"] and p["rollback_ref"] != ""
            and p["approval_ref"] != "" and not p["activate_now"])


def operations(p):
    return (fresh(p) and p["health"] == "HEALTHY" and
            not any(x in ("HIGH", "CRITICAL") for x in p["open_incident_severities"]))


def cost_control(p):
    # Integer minor units avoid rounding ambiguity; unknown costs fail closed.
    return (p["currency"] == p["budget_currency"] and p["estimated_cost"] is not None
            and p["spent"] + p["estimated_cost"] <= p["budget_ceiling"])


def localization(p):
    try:
        ZoneInfo(p["timezone"])
    except (ZoneInfoNotFoundError, ValueError):
        return False
    return (p["requested_locale"] in p["supported_locales"]
            and p["fallback_locale"] in p["supported_locales"]
            and not p["accessibility_verified_claim"])


def governance(p):
    return (p["reviewer_ref"] != p["execution_principal_ref"] and
            p["owner_ref"] != p["execution_principal_ref"] and
            p["candidate_sha"] == p["reviewed_sha"] and p["decision"] == "REFER_TO_AUTHORIZED_AUTHORITY")


CHECKS = {
    "identity": identity, "mandate": mandate, "instruction": instruction,
    "capability": capability, "workflow": workflow, "command": command,
    "adapter": adapter, "authorization": authorization, "task-execution": task_execution,
    "evidence": evidence, "conformance": conformance, "lifecycle": lifecycle,
    "cognition": cognition, "context": context, "memory": memory, "retrieval": retrieval,
    "knowledge": knowledge, "multi-agent": multi_agent, "eventing": eventing,
    "durability": durability, "human-interaction": human_interaction,
    "observability": observability, "evaluation": evaluation, "safety": safety,
    "privacy": privacy, "secrets": secrets, "interoperability": interoperability,
    "deployment": deployment, "operations": operations, "cost-control": cost_control,
    "localization": localization, "governance": governance,
}


def load_specs(path=SPEC_PATH):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = data["modules"]
    specs = {row["id"]: row for row in rows}
    if len(rows) != 32 or len(specs) != 32 or set(specs) != set(CONTROLS) or set(CHECKS) != set(CONTROLS):
        raise ValueError("NONCANONICAL_CONTRACT_SET")
    for name, row in specs.items():
        if (row["classification"] != ("CORE" if name in CANONICAL_CORE else "OPTIONAL") or
                row["default_enabled"] is not (name in CANONICAL_CORE)):
            raise ValueError("CLASSIFICATION_DRIFT:" + name)
        if not VERSION.fullmatch(row["contract_version"]):
            raise ValueError("UNPINNED_SPEC_VERSION:" + name)
        if not row["host_dependencies"] or not set(row["host_dependencies"]) <= {
            "agent_identity", "mandate", "policy_authority", "credentials",
            "evidence_custody", "runtime_host", "deployment_control"
        }:
            raise ValueError("UNKNOWN_HOST_ROLE:" + name)
        Draft202012Validator.check_schema(row["input_schema"])
    return specs


def assess_module(name, payload, *, specs=None):
    """Evaluate one typed boundary operation; a pass never grants authority."""
    errors = []
    try:
        spec = (load_specs() if specs is None else specs)[name]
        for error in Draft202012Validator(spec["input_schema"]).iter_errors(payload):
            errors.append("INPUT_SCHEMA:" + "/".join(str(x) for x in error.absolute_path))
        if not errors and CHECKS[name](payload) is not True:
            errors.append(spec["denial_code"])
    except (KeyError, TypeError, ValueError, OverflowError, RecursionError):
        errors.append("INVALID_CONTRACT_INPUT")
    return {"module": name, "status": "DENY" if errors else "STATIC_BOUNDARY_PASS",
            "errors": sorted(set(errors)), "effect_authorized": False,
            "host_facts_authenticated": False, "module_independently_accepted": False}


def assess_contract_set(inventory, configuration, *, optional_attestor=None):
    """Strict assembly of 32 explicit module declarations, no implicit activation.

    optional_attestor is injected by an independent host. A callback returning
    true is only a static admission claim in this architecture, never activation.
    """
    specs = load_specs()
    errors = []
    records = []
    sources = inventory.get("modules", []) if isinstance(inventory, dict) else []
    rows = configuration.get("modules", []) if isinstance(configuration, dict) else []
    if not isinstance(sources, list) or not isinstance(rows, list):
        sources, rows = [], []
    def index(values):
        return {r["id"]: r for r in values if isinstance(r, dict) and isinstance(r.get("id"), str)}
    source, by_id = index(sources), index(rows)
    if not isinstance(configuration, dict) or configuration.get("schema") != "ama.module-boundary-configuration/v1-candidate":
        errors.append("CONFIGURATION_SCHEMA_REQUIRED")
    if len(sources) != 32 or len(rows) != 32 or set(source) != set(specs) or set(by_id) != set(specs):
        errors.append("NONCANONICAL_CONTRACT_SET")
    for name, spec in specs.items():
        row = by_id.get(name, {})
        core = name in CANONICAL_CORE
        local = []
        enabled = row.get("enabled")
        if (source.get(name, {}).get("requirement") != spec["classification"] or
                source.get(name, {}).get("milestone") != spec["stage"]):
            local.append("CANONICAL_CLASSIFICATION_OR_STAGE_DRIFT")
        if set(row) - {"id", "enabled", "version", "payload", "host_obligations", "approval_ref"}:
            local.append("UNKNOWN_CONFIGURATION_FIELD")
        if type(enabled) is not bool or (core and not enabled):
            local.append("INVALID_OR_DISABLED_CORE")
        if enabled is False:
            if row.get("payload") not in (None, {}) or row.get("version") is not None or row.get("approval_ref") is not None:
                local.append("DISABLED_MODULE_HAS_ACTIVE_CONFIGURATION")
        elif enabled is True:
            if row.get("version") != spec["contract_version"]:
                local.append("UNSUPPORTED_CONTRACT_VERSION")
            source_host = source.get(name, {}).get("remaining_host_obligations", [])
            if not isinstance(source_host, list) or any(not isinstance(x, str) for x in source_host):
                local.append("INVALID_SOURCE_HOST_OBLIGATIONS")
                source_host = []
            required_host = set(spec["host_dependencies"]) | set(source_host)
            declared = row.get("host_obligations", [])
            if not isinstance(declared, list) or any(not isinstance(x, str) for x in declared) or not required_host <= set(declared):
                local.append("HOST_OBLIGATIONS_UNDECLARED")
            if not core:
                try:
                    admitted = (isinstance(row.get("approval_ref"), str) and bool(row["approval_ref"].strip())
                                and optional_attestor is not None and optional_attestor(name, row) is True)
                except Exception:
                    admitted = False
                if not admitted:
                    local.append("OPTIONAL_INDEPENDENT_ADMISSION_REQUIRED")
            local.extend(assess_module(name, row.get("payload"), specs=specs)["errors"])
        errors.extend(name + ":" + code for code in local)
        records.append({"id": name, "enabled": enabled, "stage": spec["stage"],
                        "status": "DENY" if local else "STATIC_BOUNDARY_PASS" if enabled else "DISABLED",
                        "errors": local, "host_dependencies": spec["host_dependencies"],
                        "effect_authorized": False})
    return {"schema": "ama.module-contract-set-assessment/v1-candidate",
            "status": "DENY" if errors else "STATIC_CONSTRUCTION_CANDIDATE",
            "findings": errors, "modules": records, "independently_accepted": 0,
            "agent_constructed": False, "effect_authorized": False, "release_authorized": False}


def review_contract_change(inventory, before, after):
    """Connect contract data changes to existing canonical migration review."""
    def migration_config(config):
        return {"modules": [
            {"id": row["id"], "enabled": row["enabled"], "config_version": row.get("version"),
             "host_obligations": row.get("host_obligations", []),
             "approval_ref": row.get("approval_ref"),
             # Never trust a caller-provided approval boolean.
             "approval_verified": False}
            for row in config["modules"]]}
    try:
        import copy
        expanded = copy.deepcopy(inventory)
        specs = load_specs()
        for row in expanded["modules"]:
            row["remaining_host_obligations"] = sorted(set(row.get("remaining_host_obligations", [])) |
                                                       set(specs[row["id"]]["host_dependencies"]))
        report = assess_transition(expanded, migration_config(before), migration_config(after))
    except (KeyError, TypeError, ValueError, AttributeError):
        return {"status": "HOLD", "errors": ["INVALID_MIGRATION_CONFIGURATION"], "changes": [],
                "migration_executed": False, "activation_authorized": False}
    old = {r["id"]: r for r in before["modules"]}
    for new in after["modules"]:
        prev = old.get(new["id"], {})
        if prev.get("enabled") and new.get("enabled") and prev.get("payload") != new.get("payload"):
            if prev.get("version") == new.get("version"):
                report["errors"].append("PAYLOAD_CHANGED_WITHOUT_VERSION:" + new["id"])
            else:
                report["changes"].append({"module": new["id"], "change": "CONTRACT_PAYLOAD",
                                         "requires": "COMPATIBILITY_AND_INDEPENDENT_REVIEW"})
    report["status"] = "HOLD" if report["errors"] else "REVIEW_REQUIRED" if report["changes"] else "NO_CHANGE"
    return report


def review_host_contracts(inventory, configuration, receipts, *, head, verifier=None):
    """Retain original host obligations and add the contract's declared host roles."""
    import copy
    try:
        expanded = copy.deepcopy(inventory)
        specs = load_specs()
        for row in expanded["modules"]:
            row["remaining_host_obligations"] = sorted(set(row.get("remaining_host_obligations", [])) |
                                                       set(specs[row["id"]]["host_dependencies"]))
        return assess_host_obligations(expanded, configuration, receipts, head=head, verifier=verifier)
    except (KeyError, ValueError, TypeError, AttributeError):
        return {"status": "HOLD", "errors": ["INVALID_HOST_CONTRACT_INPUT"],
                "candidate_bindings": [], "real_host_ready": False,
                "activation_authorized": False}
