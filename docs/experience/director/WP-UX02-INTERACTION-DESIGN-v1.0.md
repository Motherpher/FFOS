# WP-UX02 — Director Front Door Interaction Design v1.0

**Date:** 2026-12-01 · **Source:** [Director UX #139](https://github.com/Motherpher/FFOS/issues/139) · **Current implementation:** [source-linked Start Here](START_HERE.md) and [static interactive prototype](PROTOTYPE.html). Neither page is a production FFOS web application.

## 1. Information architecture

```text
Director Start Here (GitHub Markdown, read-only)
├── Overview ──→ Estate Portfolio (planning projection) → actual owning source Issue
├── Work ──────→ FFOS/domain Issues and WPs → PR / procedure
├── Decisions ─→ Queue (visibility only) → source evidence → Director recorded decision
├── Risks ─────→ source-owned HOLD/blocker → reason/owner/missing proof
├── Systems ───→ source version / real deployment and availability / restrictions
└── Evidence ──→ source commit / test / provider response / authorised decision

Every path exposes:
  [WHY THIS ITEM] [WHO OWNS IT] [WHAT WORKS] [WHAT IS UNKNOWN]
  [NEXT SAFE ACTION] [SOURCE / DATE / REVISION]
```

This task vocabulary is independent of underlying repository folder structure. It should not be confused with the native [ProjectHub Control Room UX v0.1](../../specifications/PROJECTHUB-UX-CONTROL-ROOM-v0.1.md), which has deeper project-specific design and is not deployed.

## 2. Primary concept: one decision-level surface

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ FFOS | DIRECTOR START HERE                           SOURCE VIEW · NOT LIVE │
├──────────────────────────────────────────────────────────────────────────────┤
│ What needs me today?                                                       │
│ Select a task: [Overview] [Work] [Decisions] [Risks] [Systems] [Evidence]   │
├──────────────────────────────────────────────────────────────────────────────┤
│ EXAMPLE CASE  ·  Not a live queue                                           │
│ Director Experience #139  →  source-owned issue                             │
│ Current work: human navigation, not production release                      │
│ Next safe action: open Issue, inspect evidence and work-package scope       │
│ [Open source] [Read how to interpret it]                                     │
├──────────────────────────────────────────────────────────────────────────────┤
│ CAN I USE IT?                                                               │
│ GitHub Issue/Portfolio: permission-dependent work access                    │
│ ProjectHub: released internal source baseline · app runtime NOT DEPLOYED    │
│ FFOS web console: STAGED    Pius: RESERVED                                  │
├──────────────────────────────────────────────────────────────────────────────┤
│ Need details? [Work procedure] [Evidence standard] [Architecture]           │
└──────────────────────────────────────────────────────────────────────────────┘
```

The concrete source-backed task links are maintained in `START_HERE.md`. The prototype has **static, illustrative data** and real outward links; it performs no writes. No source changes have been made to ProjectHub, CDX or the staged web runtime.

## 3. Interaction behaviours

- **Default entry:** a one-sentence user job statement, six clear task choices and a single non-live example. Keep architecture behind an expandable reference/details region.
- **Status:** display `Available as GitHub collaboration`, `Source-only`, `Not deployed`, `Reserved`, `Unknown`, without turning these labels into canonical states.
- **Decision affordance:** only **Open source record**, **Read required evidence** and **View decision requirements** are offered in the prototype. Never simulate an active `Approve` or `Dispatch` mutation while no controlled runtime is connected.
- **Failure/HOLD:** show what cannot be executed, why, who owns the next step and which source can establish release; don't leave an empty call-to-action.
- **Deep link:** hand off to exact repo Issue/PR and owner, not to an unrelated dashboard.
- **Accessibility:** semantic headings/nav/buttons, focus-visible styling, active tab context, keyboard-operable controls and legible language. These are source design choices, **not** screen-reader/contrast certification.
- **Mobile:** horizontal navigation wraps; one stacked main region; source links remain directly accessible.
- **Dates:** distinguish case-example source snapshot from live status and update only after provider/source readback.

## 4. Roles and permission guards

| Role | Initial presentation | Permitted action in the documentation/prototype | Not implied |
| --- | --- | --- | --- |
| Director | Decisions, attention, blocked work | Open source/Portfolio, inspect evidence | An automatically registered Director approval |
| Operator | Work, troubleshooting, evidence | Open source, follow manual, prepare authorised change | Permission to deploy/dispatch without gate |
| Reviewer | Evidence and source linkage | Open public/authorised exact sources | Independent runtime verification without provider readback |
| Reader | What FFOS is/does | Read task-first entry and limitations | Access to restricted internal Project/records |

Private/project links may be invisible or return access denial. UI must identify **access limited**, not hide it as zero work.

## 5. Component handoff if an actual FFOS console is later authorised

**Keep the current web-shell route contract separate.** A real front door may ultimately use a human-oriented presentation layer, but the existing staged route plan (`/counter`, `/work`, `/ffc`, `/conducellence`, `/udl`, `/pius`, `/knowledge`, `/system`) is source-defined and may be updated only through proper app architecture review. The six task tabs are not automatically new routes. A deployed app must supply current capability evidence, auth, role filtering, provenance and fail-closed effect controls before exposing interactive actions.

**Suggested projection data shape** (design only):

```yaml
experience_item:
  source_owner: Motherpher/FFOS
  source_ref: exact_issue_or_pr
  observed_at: ISO_8601
  role_visibility: authorised_role
  job: "Why does this item matter to me?"
  work_state: source_reported_state
  evidence_state: source_reported_or_independently_verified
  authority_state: director_decision_ref_or_missing
  runtime_state: live_verified_or_not_deployed_or_unknown
  safe_next_action: "Open source and review"
  action_requires_separate_authorisation: true
```

**Not** a new database table, provider schema or source object.

## 6. Desktop/mobile prototype acceptance

The prototype should demonstrate: tab-select navigation; links from each view to real source records; explicit no-live-data notice; a reserved/system HOLD view; no action that writes to provider or auto-accepts decisions; visible focus and stackable layout. The [WP-UX03 verification](WP-UX03-VERIFICATION-v1.0.md) records which parts are statically checked and which real-person tests are outstanding.

**WP-UX02 implementation (2026-12-01 supplement):** the Director direction to execute WP2 was followed by an **actual protected Next.js source implementation** on this review branch, in addition to the documentation and static HTML prototype. The protected root and sidebar now expose task-first navigation; the prior mock dispatch counter is labelled and isolated at `/counter`. See [app implementation receipt](WP-UX02-APP-IMPLEMENTATION-RECEIPT-v1.0.md) and [PR #141](https://github.com/Motherpher/FFOS/pull/141). This is **code implemented/source readback verified**, not build/interactive UX tested, merged, deployed, or Director-accepted. No runtime gate has changed.
