# FFOS Director Experience — WP-UX01 Role–Task & Information Architecture Map

**Process:** FFOS-UX-DIRECTOR-001 · **Issue:** [#139](https://github.com/Motherpher/FFOS/issues/139) · **Source audit:** [#135](https://github.com/Motherpher/FFOS/issues/135) · **Date:** 2026-12-01  
**Scope:** information/navigation diagnosis from current FFOS source and six role-task scenarios. **Evidence class:** source inspected, not independently observed human use. This document does not modify canonical objects, create a new work board or deploy an app.

## 1. Diagnosis: where the experience currently breaks

The existing root README foregrounds DevOps 1.1, Drive OAuth, cloud execution and control architecture. The accepted bounded operator guide contains practical instructions, but the first-time Director must traverse GitHub Projects, issues, policy docs, contracts, registry state and deployment descriptions to determine what can actually be acted on. The source interface `apps/web/README.md` declares **STAGED**. The ProjectHub module README calls its internal baseline accepted while the **application runtime is not deployed**; a private restricted database role is not the same thing as a user-accessible console. This is a **wayfinding and disclosure failure**, not evidence that FFOS needs simplified governance.

**Frictions (source-derived, not stopwatch measurements):**

| Friction | Where observed | Design treatment |
| --- | --- | --- |
| The first paragraph is about infrastructure rather than what a Director can do now | Root README | Put task-first Director entry above technical detail |
| One item can be an Issue, Project V2 card, ProjectHub object and domain-controlled deliverable | Operator Manual §§1, 2, 5; ProjectHub README | Introduce an explicit 'which surface am I in?' distinction |
| `COMPLETE`, CI `PASS`, `RELEASED_INTERNAL_BASELINE` and `DEPLOYED` can be conflated | Operator Manual §§3,7; ProjectHub module | Show separate **work / evidence / authority / service** states |
| Source-only agents or reserved domains resemble usable capabilities | Root README, AMA registry, `apps/web/README.md` | Present safe unavailable/blocked state with source and next owner step |
| Task explanation is buried in a 19k-character manual | Operator Manual §§2–9 | Provide 6 task journeys, keeping manual as deeper evidence |
| ProjectHub UX Control Room design may be read as an already running interface | `docs/specifications/PROJECTHUB-UX-CONTROL-ROOM-v0.1.md` | Distinguish ProjectHub **design** from operational FFOS **front door** |

## 2. Audience and actual job-to-be-done

| Role | Real question | First source surface | Completion proof |
| --- | --- | --- | --- |
| **Human Director** | What needs my decision, what am I authorising, and what remains blocked? | Source-owned Issue/decision record via Director front door / Portfolio | Explicit scoped decision + actual evidence reference; Project `Status` alone does not count |
| **Operating coordinator** | Where is an assigned WP, what can I safely perform, where do I record progress? | Owning Issue / WP + operator manual | Bounded source change/receipt + correct source owner |
| **Verifier / reviewer** | Is a capability implemented, tested, connected, deployed and accepted? | Exact repo commit, relevant tests/PR, provider receipt and decision | Evidence-specific disposition; never extrapolate from one test |
| **Domain maintainer** | Which domain source owns the data and what is the cross-system handoff? | Domain repo, FFOS boundary, relevant Issue | No duplicated canon, explicit consumer/provider status |
| **New reader** | What is FFOS for and what works today? | Task-first Start Here + capability map | Correctly identifies GitHub portfolio vs native ProjectHub vs staged shell |

## 3. Experience organisation

Six **reader questions** map to entry sections, *not deployed app routes*:

1. **Overview** — What is live in the source estate, what has been verified, where are the current attention points?
2. **Work** — Which workorder/programme/repository owns the work and what is next?
3. **Decisions** — What is proposed, what needs Director disposition, and where must the decision be recorded?
4. **Risks** — Which bounded HOLD is active, with owner, missing evidence and safe next step?
5. **Systems** — Which domains/apps are source-only, runtime-bound, reserved, restricted or verified live?
6. **Evidence** — Which exact source/commit/test/receipt supports the claimed state?

**Progressive disclosure:** Level 1 intent/action → Level 2 relevant WP and owner → Level 3 evidence/authority → Level 4 full architecture. Do not copy policy texts into this view; link to them.

### Five distinct surfaces, not synonyms

| Surface | Correct use | What it is NOT |
| --- | --- | --- |
| Canonical domain GitHub repo | Source truth, domain data/code/approvals and release receipts | A dashboard for all other domains |
| Source Issue/PR | Bounded work history, evidence, decision record, review | An automatically valid approval merely because issue closed |
| Motherpher Estate Portfolio (GitHub Projects V2) | Cross-repository work planning and decision queue **projection** | FFOS ProjectHub database, deployment proof, Director signature |
| FFOS native ProjectHub | Internal accepted software/model baseline with governed data and role design; runtime admission separate | Generally accessible production app today |
| Actual provider/deployed runtime | Observed service behaviour, only when independently reachable and authorized | Merged code or a theoretical route |

## 4. Six concrete role/task journeys

### J1 Director — Find a work item requiring a decision
**Start:** [Director front door](START_HERE.md) → Decisions → [Estate Portfolio](https://github.com/orgs/Motherpher/projects/2) (if authorised) → canonical source Issue.  
**Example:** [Estate documentation WO-002 #48](https://github.com/Motherpher/FFOS/issues/48) retains `DG-01/DG-02 PENDING` in its documented source snapshot.  
**Check:** Project card/queue does not become an acceptance event; verify source Issue/PR and Director decision reference at the point of action. **No decision is issued by navigating.**

### J2 Director — Distinguish accepted internal baseline from deployed app
**Start:** Start Here → Systems → [ProjectHub source](https://github.com/Motherpher/FFOS/blob/main/modules/projecthub/README.md) → [production workorder #102](https://github.com/Motherpher/FFOS/issues/102).  
**Finding:** ProjectHub internal baseline accepted; source says private database role/scoped access reached, **application runtime not deployed**. No generic "Open ProjectHub" live link or executable 'Approve' button may be shown.  
**Check:** requires separate current provider, role, UI endpoint and Director release evidence before status can change.

### J3 Director — Locate a risk/hold and safe next owner
**Start:** Risks → [CDX runtime binding issue](https://github.com/Hybrismannen/Conductellence-/issues/7) → current policy/effect verification requirements.  
**Finding:** repository-level anchors/CI do not prove consequential runtime enforcement.  
**Check:** remains an external domain-controlled issue; FFOS reader surface must not self-declare `ALLOW` or close CDX issue.

### J4 Operator — Continue an actual FFOS WP
**Start:** Work → [FFOS UX workorder #139](https://github.com/Motherpher/FFOS/issues/139) → bounded source branch/PR → [operator manual §4](https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md#4-operating-a-governed-work-package).  
**Check:** clearly distinguishes this source-controlled docs implementation from a deployed application UX or external domain change.

### J5 Reviewer — Verify the provenance of a claim
**Start:** Evidence → [FFOS source](https://github.com/Motherpher/FFOS/blob/main/README.md) → [web shell](https://github.com/Motherpher/FFOS/blob/main/apps/web/README.md) → [ProjectHub module](https://github.com/Motherpher/FFOS/blob/main/modules/projecthub/README.md).  
**Check:** both source statements may be true: the web shell is **STAGED** and ProjectHub internal baseline is accepted. Neither proves deployed interactive experience.

### J6 Operator — Encounter an unavailable reserved capability
**Start:** Systems → Pius reserved source → [FFOS root README](https://github.com/Motherpher/FFOS/blob/main/README.md) / [AMA registry](https://github.com/Motherpher/FFOS/blob/main/agent-stable/registry.json).  
**Check:** no invented Pius 'Run' action, command or Director bypass; show RESERVED/PENDING with source and condition for review.

## 5. Design constraints and scope boundaries

- Never create local FFOS copies of CDX, FFC, UDL or Pius canonical contract.
- On a public or untrusted surface, link only to public-safe material. Private GitHub Project URLs remain permission-gated; no sensitive details copied into demo.
- Labels **available, limited, source-only, blocked, unverified** are *presentation categories*, not new constitutional lifecycle states.
- Recorded decisions and provider claims require source links, exact revision and as-of date; examples are historical snapshots, not a live feed.
- Preserve the native ProjectHub Control Room's own scoped project views and controls. The Director front door is an **estate-wide navigation layer**, not a replacement product.
- User/developer/admin role access must be checked before live implementation.

## WP-UX01 execution disposition

**Completed as source-based role/task design:** role matrix, surface separation, six task paths, operating status and source mapping. **Not performed:** independent user interviews or live app role-access studies; such findings must not be manufactured. Handover to WP-UX02/03 and the documented human usability follow-up.
