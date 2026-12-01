# AMA v1.0 — Two-WP terminal execution control

**Authority scope:** AMA portable architecture template, never a concrete agent or host policy authority.  
**Canonical controls:** M0–M7, 13 CORE, 19 OPTIONAL, FIN-01 and FIN-02, Pius/HARP source validation, immutable-head verification, independent Verifier, external Director.  
**Execution root:** [FIN-02 #38](https://github.com/Motherpher/FFOS/issues/38). **Working source:** [PR #34](https://github.com/Motherpher/FFOS/pull/34), stays DRAFT until gates are met.  
**Transition:** B2–B7 are **RETIRED AS SEPARATE OPERATIONAL WPs**, not deleted as historical technical gates or evidence. No new B-number work packages. **Only WP16 and WP17 remain.**

## Work package 16 — Complete construction

Tracking: [WP16 #136](https://github.com/Motherpher/FFOS/issues/136). **Owner:** implementation. **State:** IN_PROGRESS.

Parallel lanes **inside** WP16, not additional WPs:

| Lane | Inventory | Work | Barrier |
| --- | --- | --- | --- |
| 16-A CORE | 13 mandatory | normative executable contracts, type/authority boundaries, failure cases, migration | all CORE fixed to ON |
| 16-B OPTIONAL | 19 optional | complete interface, safe OFF semantics, explicit admission, negative and migration checks | no implicit enable |
| 16-C INTEGRATION | M0–M7, FIN-01 | reference construction, compatibility, negative integration, 96-requirement coverage and source reconciliation | J2 K02/K03 Director STOP |
| 16-D EVIDENCE | 32 modules | six-dimension evidence + full exact-head CI and artifact provenance | no false completion |

A module is **not complete** until its normative contract, executable validation, negative/adversarial case, construction blueprint, compatibility/migration and host-obligation assessment are each evidenced against an immutable commit and independently verified under WP17. Existing mapped tests alone cannot substitute for missing contract semantics.

**WP16 exit:** 32-module RC source + six-dimension ledger, zero unaccounted technical gaps, immutable RC SHA, complete required CI/negative/host-boundary evidence; unresolved J2 requires explicit Director record. No agent construction or release.

## Work package 17 — Independent audit, governance and release

Tracking: [WP17 #137](https://github.com/Motherpher/FFOS/issues/137). **Owner:** independent verifier + external Director. **State:** PREPARATION / RELEASE HOLD.

WP17 preparation (verification criteria, provenance register, negative acceptance tests, decision packet, host obligations) **runs in parallel** with WP16 implementation. WP17's **acceptance and release** is strictly downstream of the frozen WP16 RC.

**WP17 hard sequence:**

1. Receive an immutable WP16 RC SHA and artifact manifest (source and trusted CI provenance).
2. Independent Verifier checks six dimensions × 32 modules, tests, migration, construction, provenance and host obligations; no self-attestation by implementer.
3. Independently resolve/source-adjudicate FIN-01 and FIN-02 including K02/K03 by the Director when J2.
4. Director explicitly accepts **that exact SHA** and the closed evidence register.
5. Only then authorise GitHub PR merge, version/tag and distribution following branch protection.
6. Close FIN-02 with exact release SHA and final report. Agent development starts in a separate governed work package.

A green CI run or a synthetic test receipt is never Director/host acceptance. If any gate is missing, **HOLD**, not self-promotion.

## Historical source custody and continuity

- B1 / #506: https://github.com/Motherpher/FFOS/actions/runs/46554642376
- B2 / #507: https://github.com/Motherpher/FFOS/actions/runs/46558247959
- B2 / #510: https://github.com/Motherpher/FFOS/actions/runs/46560959093
- B2 latest at pre-transition head `3c2b604c6fc308b1f682107bafd9facbe8a66a33`: https://github.com/Motherpher/FFOS/actions/runs/46562941085
- Preserved B2 artifact: https://drive.google.com/file/d/1iKlGqzSNsapTcJG1PqN_g3wE02kCU7VT/view
- 32-module work-item register: `docs/roadmap/AMA-FIN-02-32-MODULE-EXECUTION-QUEUE.json`
- 13 CORE candidate crosswalk: `docs/roadmap/AMA-FIN-02-B2-CORE-EVIDENCE-CROSSWALK.json`
- FIN-02 root issue #38 remains the canonical evidence and decision log.

**Baseline at transition:** exact-head synthetic CI 45/45, mapped CORE tests 26/26, offline host/migration denials 52/52, **32/32 partial implementations and 0/32 independently accepted**; FIN-01 70 partial direct test links + 26 missing links; K02/K03 Director J2 outstanding.

## Operating rules

- Every change: J0 inspect sources; J1 bounded implementation; J2 STOP and escalate constitutional/authority conflicts.
- Parallel work never shares an unstaged write or silently changes a frozen SHA. Serialize commits to one GitHub branch; execute independent tests in parallel as jobs.
- All acceptance reports fail closed; an in-progress job cannot certify its own CI success.
- Each exact-head evidence report is tied to a specific immutable source SHA; any source change requires re-verification of affected gates.
- Do not merge PR #34, build Household Family, activate an agent, or claim AMA v1.0 release without WP17 approval.
