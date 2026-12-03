# FFOS — Operator documentation

> **Fastest starting point for the Director:** [Director Start Here](../experience/director/START_HERE.md) — **Overview · Work · Decisions · Risks · Systems · Evidence**. This task-first guide links to real source Issues and current capability boundaries. It does not activate the staged FFOS web shell or confer approval. For implementation detail continue with the operator handbook below.

**Guide class:** Interpretive, source-linked operator handbook. **Status:** DG-03 bounded pilot accepted on 2026-11-03 ([decision](https://github.com/Motherpher/FFOS/issues/45#issuecomment-6599403434)); independent operator usability tests pending. Not an authorisation or certification of live production functionality.  
**Last source reconciliation:** 2026-11-03. **Work package:** FF-GH-WP03.

## Choose your route

| Need | Start here |
| --- | --- |
| Understand purpose and current state | [FFOS repository README](../../README.md) |
| Consider optional DevOps method for a larger **new** development effort | Check local `.ffos/devops-hook.json`, offer [FFOS DevOps Operating Model 1.1](../operations/devops/README.md) only if Director wants it; minor changes and declines continue normally. CDX review requests use separate [review discovery](../operations/devops/CDX-REVIEW-INTERFACE-v1.1.md). |
| Orient yourself in the system | [FFOS Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md) — sections 1–3 |
| Understand how an authorised work package proceeds | [Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md#4-operating-a-governed-work-package) |
| Find real GitHub work and evidence | [Motherpher Estate Portfolio](https://github.com/orgs/Motherpher/projects/2) and [Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md#5-using-github-as-the-operational-projection) |
| Determine whether an agent or integration is operational | [Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md#6-agent-stable-ama-and-current-capability-boundaries) |
| Interpret authority, CDX or approvals | [Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance) |
| Diagnose a blocker | [Operator Manual](FFOS-OPERATOR-MANUAL-v1.0.md#8-troubleshooting-and-escalation) |
| Inspect canonical technical architecture | [Architecture baseline](../architecture/ARCHITECTURE.md) and [Agent Stable](../../agent-stable/README.md) |
| Investigate runtime-deployment readiness | [FFOS README](../../README.md), [AMA contract](../../agent-stable/ama/README.md) and source evidence; do not infer from a guide |

## Reading policy

Operator documentation **interprets**, it does not establish architecture, deploy code, grant authority, or certify an agent. If the guide and a canonical source differ, record the conflict and follow the repository's governing source and decision process.

The GitHub Project is a planning projection; its status field is not a Director signature. Pius remains RESERVED/PENDING within the current FFOS technical baseline. Household Family is a merged implementation candidate, not a production-accepted agent. MESSI is a draft, not implemented.

**Canonical/source references:** [FFOS README](../../README.md); [Authority topology](../architecture/FFOS-ESTATE-AUTHORITY-TOPOLOGY.md); [Agent Stable registry](../../agent-stable/registry.json); [AMA](../../agent-stable/ama/README.md). **Discrepancy route:** file a focused issue in this repository with the source URI, revision and observed divergence.
