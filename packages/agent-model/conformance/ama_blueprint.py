"""Assemble a non-executing AMA agent blueprint from the existing M1 bundle.

This is a construction artifact: it reuses M0-M7, original M1 schema checks,
and optional F8 integration. It cannot create, register or activate an agent.
"""
import argparse
import json
from pathlib import Path

from ama_vnext import digest, validate_bundle
from ama_milestone_integrity import load as milestone_integrity
from ama_requirement_evidence import load as requirement_evidence
from ama_blueprint_semantics import audit as audit_semantics
from ama_realm import check_realm
from ama_fin02_semantic_modules import validate_module_contracts, CANONICAL_CORE, CONTROLS
from ama_module_contracts import assess_contract_set, within, ceiling

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "packages" / "agent-model"


def assemble(bundle, optional_modules=(), use_f8=False, *, at=None, host_trust_domain=None,
             attestor=None, module_configuration=None, module_boundary_configuration=None,
             optional_module_attestor=None):
    """Return a build blueprint and precise blocking obligations.

    Invalid bundles and unrecognized optional modules fail closed.
    A passing blueprint is not a runtime-implementation readiness finding.
    """
    problems = validate_bundle(bundle)
    realm_result = check_realm(bundle) if not problems else {
        "errors": [], "realm_id": None, "realm_category": None,
        "governance_anchor": None, "f8_required_for_realm": False,
        "f8_detachment_allowed": False, "runtime_cdx_verified": False,
        "effect_authorized": False
    }
    problems.extend("REALM:" + x for x in realm_result["errors"])
    stage_report = milestone_integrity()
    trace_report = requirement_evidence()
    if trace_report["findings"]:
        problems.extend("M0_REQUIREMENT_TRACE:" + e for e in trace_report["findings"])
    if stage_report["errors"]:
        problems.extend("MILESTONE:" + e for e in stage_report["errors"])
    coverage = json.loads((MODEL / "ama-template-coverage.json").read_text(encoding="utf-8"))
    canonical = json.loads((MODEL / "ama-milestones.json").read_text(encoding="utf-8"))
    rows = coverage["modules"]
    original_ids = [x.get("id") for x in rows if isinstance(x,dict)]
    if len(original_ids)!=32 or len(set(original_ids))!=32 or set(original_ids)!=set(CONTROLS):
        problems.append("MODULE_CONTROL:NONCANONICAL_MODULE_SET")
    for row in rows:
        if isinstance(row,dict) and row.get("id") in CONTROLS:
            expected="CORE" if row["id"] in CANONICAL_CORE else "OPTIONAL"
            if row.get("requirement")!=expected:
                problems.append("MODULE_CONTROL:CANONICAL_CLASSIFICATION_DRIFT:"+row["id"])
    allowed = {x["id"] for x in rows if x.get("id") in CONTROLS and x["id"] not in CANONICAL_CORE}
    requested = list(optional_modules)
    if len(requested) != len(set(requested)):
        problems.append("DUPLICATE_OPTIONAL_MODULE")
    for module in requested:
        if module not in allowed:
            problems.append("UNKNOWN_OR_NON_OPTIONAL_MODULE:" + str(module))

    # Optional bundle records cannot silently evade the construction inventory.
    configured = {
        "knowledgeCatalogs": "knowledge",
        "eventTriggers": "eventing",
        "secretBindings": "secrets",
        "localizationProfiles": "localization",
        "memoryProfiles": "memory",
        "retrievalPolicies": "retrieval",
        "cognitiveBindings": "cognition",
        "contextPolicies": "context",
        "approvalEvents": "human-interaction",
        "operationalProfiles": "operations",
    }
    implicitly_selected = {module for field, module in configured.items()
                           if bundle.get(field) and module in allowed}
    selected = set(CANONICAL_CORE)
    selected.update(x for x in requested if x in allowed)
    selected.update(implicitly_selected)
    module_control_result = None
    if module_configuration is not None:
        module_control_result = validate_module_contracts(coverage,module_configuration)
        problems.extend("MODULE_CONTROL:"+x for x in module_control_result["findings"])
        config_rows = module_configuration.get("modules",[]) if isinstance(module_configuration,dict) else []
        enabled = {x.get("id") for x in config_rows
                   if isinstance(x,dict) and x.get("enabled") is True}
        if enabled != selected:
            problems.append("MODULE_CONTROL:SELECTION_MISMATCH")
    boundary_result = None
    if module_boundary_configuration is not None:
        boundary_result = assess_contract_set(coverage, module_boundary_configuration,
                                             optional_attestor=optional_module_attestor)
        problems.extend("MODULE_BOUNDARY:" + x for x in boundary_result["findings"])
        actual = {r["id"] for r in boundary_result["modules"] if r["enabled"] is True}
        if actual != selected:
            problems.append("MODULE_BOUNDARY:SELECTION_MISMATCH")
        if (not isinstance(module_boundary_configuration, dict) or
                module_boundary_configuration.get("bundle_digest") != digest(bundle)):
            problems.append("MODULE_BOUNDARY:BUNDLE_DIGEST_MISMATCH")
        # A boundary configuration is a proposed assessment, not an attestation.
        # Bind identity and authority ceilings to native source, not a detached
        # synthetic declaration; native M1-M6 validators still run below.
        if not problems:
            payloads = {r["id"]: r["payload"] for r in module_boundary_configuration["modules"]
                        if r["enabled"]}
            agent = bundle["agent"]
            identity = payloads["identity"]
            if (identity["definition_id"] != agent["agentId"] or
                    identity["definition_version"] != agent["agentVersion"]):
                problems.append("MODULE_BOUNDARY:NATIVE_IDENTITY_MISMATCH")
            if set(payloads["mandate"]["granted_scopes"]) != set(agent["mandate"]["scope"]):
                problems.append("MODULE_BOUNDARY:NATIVE_MANDATE_MISMATCH")
            cap = payloads["capability"]
            if (cap["effect_ceiling"] != agent["effectCeiling"] or
                    set(cap["registered_capabilities"]) != {x["capabilityId"] for x in bundle["capabilities"]}):
                problems.append("MODULE_BOUNDARY:NATIVE_CAPABILITY_MISMATCH")
            native_cap = next((x for x in bundle["capabilities"]
                               if x["capabilityId"] == cap["capability_id"]), None)
            if (native_cap is None or
                    not ceiling(cap["requested_effect"], native_cap["effectClass"]) or
                    not any(within(cap["resource_scope"], scope) for scope in native_cap["resourceScopes"]) or
                    set(cap["allowed_scopes"]) != set(native_cap["resourceScopes"])):
                problems.append("MODULE_BOUNDARY:NATIVE_CAPABILITY_SCOPE_OR_EFFECT_MISMATCH")
            flow = payloads["workflow"]
            def matches_workflow(w):
                return (set(flow["nodes"]) == {s["stepId"] for s in w["steps"]}
                        and {tuple(x) for x in flow["edges"]} ==
                            {(parent, s["stepId"]) for s in w["steps"] for parent in s["dependsOn"]}
                        and flow["entry"] == w["entryStep"]
                        and set(flow["terminals"]) == set(w["terminalStepIds"]))
            if not any(matches_workflow(w) for w in bundle["workflows"]):
                problems.append("MODULE_BOUNDARY:NATIVE_WORKFLOW_MISMATCH")
            command = payloads["command"]
            native_commands = {(x["token"], x["workflowRef"]["id"], x["workflowRef"]["version"])
                               for x in bundle["commands"]}
            if {(x["token"], x["workflow_id"], x["workflow_version"])
                for x in command["registry"]} != native_commands:
                problems.append("MODULE_BOUNDARY:NATIVE_COMMAND_REGISTRY_MISMATCH")
            adapter = payloads["adapter"]
            native_adapter = (next((x for x in bundle["toolAdapters"]
                                   if x["adapterId"] == native_cap["adapterRef"]["id"]), None)
                              if native_cap else None)
            if (native_adapter is None or adapter["requested_effect"] != cap["requested_effect"]
                    or set(adapter["supported_effects"]) != set(native_adapter["supportedEffects"])
                    or adapter["credential_required"] is not native_adapter["credentialBindingRequired"]):
                problems.append("MODULE_BOUNDARY:NATIVE_ADAPTER_MISMATCH")
    assessment = {
        "schema": "ama.m7.semantic-assessment/v1",
        "checks": {},
        "errors": [],
        "assessment_inputs_required": [],
        "configuration_eligible": False,
        "runtime_authorized": False,
        "host_trust_verified": False,
        "agent_activated": False,
    }
    # Never run semantic validators against structurally malformed bundles.
    if not problems:
        assessment = audit_semantics(bundle, at=at,
                                     host_trust_domain=host_trust_domain,
                                     attestor=attestor)
        problems.extend(assessment["errors"])
    obligations = {}
    stage_summary = {}
    for stage in canonical["milestone_order"]:
        applicable = [x for x in rows
                      if x.get("milestone") == stage and x["id"] in selected]
        stage_summary[stage] = {
            "purpose": canonical["milestones"][stage]["purpose"],
            "modules": [x["id"] for x in applicable],
            "research_requirement_count": stage_report["stages"][stage]["requirement_count"],
        }
        for row in applicable:
            if row["implementation_status"] != "COMPLETE":
                obligations[row["id"]] = {
                    "milestone": stage,
                    "state": row["implementation_status"],
                    "required_work": "COMPLETE_TEMPLATE_CONTRACT" if
                        row["implementation_status"] == "REQUIRES_TEMPLATE_CONTRACT"
                        else "ASSESS_AND_COMPLETE_EXISTING_CONTRACT",
                }
    if realm_result["f8_required_for_realm"] or use_f8:
        obligations["F8_HOST_BINDING"] = {
            "milestone": "F8",
            "state": ("MANDATORY_INTERNAL_CDX_BINDING"
                      if realm_result["f8_required_for_realm"]
                      else "EXTERNAL_F8_OPT_IN"),
            "required_work": "VERIFY_REALM_SPECIFIC_CDX_BINDING_BEFORE_AGENT_ACTIVATION",
        }

    return {
        "schema": "ama.agent-blueprint/v0.2-candidate",
        "architecture": "AMA",
        "subject": "AGENT_DEFINITION_BLUEPRINT_NOT_AN_AGENT",
        "bundle_digest": digest(bundle),
        "bundle_agent_id": bundle.get("agent", {}).get("agentId"),
        "architecture_stages": canonical["milestone_order"],
        "optional_host_integrations": (["F8_CDX"] if use_f8 and not realm_result["f8_required_for_realm"] else []),
        "required_governance_integrations": (["F8_CDX"] if realm_result["f8_required_for_realm"] else []),
        "operating_realm": realm_result,
        "selected_optional_modules": sorted((set(x for x in requested if x in allowed)) | implicitly_selected),
        "stages": stage_summary,
        "source_requirement_evidence": {
            "candidate_count": trace_report["original_requirement_count"],
            "partial_test_link_count": trace_report["partial_evidence_link_count"],
            "unmapped_test_link_count": trace_report["missing_direct_link_count"],
            "fully_accepted_requirement_count": 0,
            "test_results_authenticated": False,
        },
        "implementation_obligations": obligations,
        "status": ("INVALID_SOURCE" if problems else
                   "ASSESSMENT_INPUT_REQUIRED" if assessment["assessment_inputs_required"] else
                   "CONSTRUCTION_BLUEPRINT_CANDIDATE"),
        "semantic_assessment": assessment,
        "module_control_assessment": module_control_result,
        "module_boundary_assessment": boundary_result,
        "assessment_inputs_required": assessment["assessment_inputs_required"],
        "validation_errors": sorted(set(problems)),
        "template_complete": False if obligations or problems or assessment["assessment_inputs_required"] else stage_report["template_complete"],
        "runtime_accepted": False,
        "effect_authorized": False,
        "agent_registered": False,
        "agent_activated": False,
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("bundle", type=Path, help="Existing AMA v0.2 bundle JSON")
    cli.add_argument("--optional", action="append", default=[],
                     help="Optional inventory module identifier; repeat as required")
    cli.add_argument("--f8-cdx", action="store_true",
                     help="Include F8 host integration requirement, not CDX activation")
    cli.add_argument("--at", help="Trusted host assessment timestamp with timezone")
    cli.add_argument("--host-trust-domain", help="Injected trust-domain label for knowledge checks")
    cli.add_argument("--output", type=Path)
    cli.add_argument("--module-configuration", type=Path,
                     help="32-module semantic control JSON; checks only, no agent construction")
    cli.add_argument("--module-boundary-config", type=Path,
                     help="Typed 32-module boundary configuration pinned to this bundle; optional admission requires injected host attestor")
    opts = cli.parse_args()
    obj = json.loads(opts.bundle.read_text(encoding="utf-8"))
    module_config = (json.loads(opts.module_configuration.read_text(encoding="utf-8"))
                     if opts.module_configuration else None)
    blueprint = assemble(obj, opts.optional, opts.f8_cdx,
                         at=opts.at, host_trust_domain=opts.host_trust_domain,
                         module_configuration=module_config,
                         module_boundary_configuration=(json.loads(opts.module_boundary_config.read_text(encoding="utf-8"))
                                                        if opts.module_boundary_config else None))
    text = json.dumps(blueprint, ensure_ascii=False, indent=2) + "\n"
    if opts.output:
        opts.output.parent.mkdir(parents=True, exist_ok=True)
        opts.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    raise SystemExit(1 if blueprint["validation_errors"] or blueprint["assessment_inputs_required"] else 0)
