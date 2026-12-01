# WP18 — AMA v1.0 Final Closure, Operational Distribution and Versioned Release

**Canonical execution issue:** [WP18 #140](https://github.com/Motherpher/FFOS/issues/140)  
**Implementation PR:** [#34](https://github.com/Motherpher/FFOS/pull/34), stays DRAFT until Director gate  
**Governance root:** [FIN-02 #38](https://github.com/Motherpher/FFOS/issues/38)  
**Technical dependency:** [WP16 #136](https://github.com/Motherpher/FFOS/issues/136)  
**Independent assurance dependency:** [WP17 #137](https://github.com/Motherpher/FFOS/issues/137)

## Construction brief

WP18 is the **sole terminal release-coordination WP**. WP16 and WP17 remain enforceable engineering and acceptance subgates; do not close or override them before their actual exit evidence exists. Historical B2–B7 are archived operational sequences, not revoked technical obligations. No WP19 is necessary for completing the AMA **architecture template**.

AMA **1.0.0 operational** means the portable template can be obtained, version-pinned, configured, validated, composed into non-executing minimal and complex blueprints, tested for conformance, migrated or rejected under explicit compatibility rules, and governed by a reproducible release process. It does **not** mean any consumer agent can execute effects, access real host credentials or self-authorize deployment. The internal FF/CDX realm binding rules remain conditional; external distribution must carry explicit host governance obligations.

## One-pass parallel execution plan

| Lane | Mandatory deliverable | Automatic gate |
| --- | --- | --- |
| 18-A: normative modules | All 13 CORE and 19 OPTIONAL complete in each of six dimensions; explicit OFF behavior and authority ceilings | Module acceptance ledger 32×6 with independently authenticated evidence |
| 18-B: operational package | Versioned portable AMA 1.0.0 manifest, schemas, API, validation/blueprint/compatibility tooling, minimal and complex examples, quickstart and migration/rollback | Fresh isolated consumer installation + reference conformance smoke test |
| 18-C: HARP/assurance | FIN-01 96 requirements each evidenced or Director-adjudicated; K02/K03 source-version decisions; exact-head provenance and external Verifier audit | Source traceability report, no unadjudicated gaps, independent reviewer |
| 18-D: release | Frozen RC SHA, complete CI and negative regressions, signed or independently authenticated evidence, Director acceptance, protected merge, tag v1.0.0 and immutable release | Release checklist fails closed if any predecessor absent |
| 18-E: operating handover | Documentation (what/how/functions), compatibility table, versioning policy, runtime boundary, diagnostics, issue triage, retraction/rollback and final report | Post-release verification and formally closed FIN-02 |

Run technical checks and documentation in parallel. Serialize writes to canonical manifest/version and GitHub feature branch. Independent verification may **prepare** in parallel, but source-specific acceptance and publication are serial after RC freeze and Director approval.

## Release gates (no substitutions)

1. 32/32 canonical modules completed, six dimensions each: normative contract, validation, negative/adversarial case, construction blueprint, compatibility/migration and host obligations. Independent attestation separate from implementation.
2. FIN-01 96/96 authoritatively accounted for; previously 70 partially linked and 26 lacking direct test links. Every technical/test requirement supported by actual executed evidence or a formal Director-approved disposition where appropriate.
3. K02 and K03 **J2 STOP** until Director decides among the alternatives in `docs/roadmap/AMA-WP17-DIRECTOR-J2-K02-K03-DECISION-PACKET.md`. This is not a request for the implementation agent to decide interoperability policy.
4. Green immutable-head Python, Node, PostgreSQL, negative/adversarial, portability, optional OFF and host-boundary suites. A synthetic pass never proves live host readiness.
5. Portable external use and conditional FF internal realm/CDX binding both documented and tested at the architecture/adapter boundary; no hidden authority escalation.
6. Independent verifier certifies the exact RC source and artifacts, not just status strings. Director explicitly accepts the same RC SHA.
7. Only then change `packages/agent-model/ama-release-gates.json`/distribution manifests from candidate, merge protected PR, create `v1.0.0` tag/release, and validate fresh consumer installation.
8. Final versioned release report: canonical source and tag SHAs, artifact SHA256, accepted 32×6 ledger, FIN-01/FIN-02 closure, release link, operational quickstart, support/rollback instructions.

## State machine

`IN_PROGRESS → RC_READY → INDEPENDENT_VERIFIED → DIRECTOR_ACCEPTED → RELEASED_V1_0_0 → FIN02_CLOSED`.

Each state requires machine-inspectable provenance. Refuse state changes when a J2 Director decision, host-boundary evidence, independent verifier identity, immutable SHA or protected-branch permission is absent. WP18 is not a bypass around WP16/17.

## Baseline and evidence custody (1 December 2026)

- Draft PR #34 baseline `4803aa4efc124d3518ef8dce54159aaa1f6a88ae`.
- Four-lane run https://github.com/Motherpher/FFOS/actions/runs/46564798636 (CORE/OPTIONAL/INTEGRATION/WP17 PREPARATION successful).
- CORE 13 mapped modules, 26 selected tests and 52 offline guards passed; OPTIONAL 19 modules, 95 offline admission/denial checks passed. **None is independent module acceptance**.
- 0/32 independently complete. FIN-01 unresolved 26 direct-test gaps. K02 and K03 `OPEN_J2_DIRECTOR`. Current release-gate manifest is `0.2.0-candidate`.
- Existing immutable B2 and WP16/17 evidence in FIN-02 #38 and FFOS Cloud Drive Runtime is preserved.

## End condition

**Success requires** a real `v1.0.0` Git tag/release, verifiable distributable package with fresh install/conformance smoke test, 32/32 independent module acceptance, 96/96 FIN-01 authoritative dispositions, resolved Director J2 decisions, exact-SHA independent audit and Director acceptance, and FIN-02 closure.

Until these conditions exist, publish `WP18 IN_PROGRESS / AMA V1 RELEASE HOLD`, not `AMA 1.0 released`.
