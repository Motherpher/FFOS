# WP-UX03 — Verification, Task Walkthrough and UX Handover v1.0

> **Current execution update, 2026-12-01:** This v1 record describes the initial desk-only checks. WP03 was subsequently extended to actual Next.js build and authenticated synthetic HTTP tests, repeatable source-contract CI, and canonical FFC colour correction. **See [WP-UX03 Execution & Handover v2.0](WP-UX03-EXECUTION-AND-HANDOFF-v2.0.md) for controlling current test scope and remaining HUMAN/RENDERED REVIEW HOLD.** The original desk results below are preserved as historical evidence, not the current complete WP3 test summary.

**Issue:** [FFOS #139](https://github.com/Motherpher/FFOS/issues/139) · **Execution date:** 2026-12-01 · **Source branch:** `ux/director-front-door-wp01-wp03-20261201` · **Audit class:** source-and-static prototype verification.  
**Status:** completed *implementation and desk-based source walkthrough*; independent human/operator usability and production runtime remain **NOT TESTED**. This distinction is essential: a self-run scenario is not a user research result.

## 1. Objects built and reviewed

| Artifact | Purpose | Evidence |
| --- | --- | --- |
| [WP-UX01 role/task map](WP-UX01-ROLE-TASK-MAP-v1.0.md) | Five roles, six source-grounded journeys and separation of five operational surfaces | GitHub file readback: present on branch |
| [Director Start Here](START_HERE.md) | Actual immediately usable Markdown navigation through six user tasks | GitHub file readback, local link path check |
| [WP-UX02 interaction design](WP-UX02-INTERACTION-DESIGN-v1.0.md) | Progressive disclosure, proposed app IA, decision and no-live-control patterns | GitHub file readback |
| [Static prototype](PROTOTYPE.html) | Six tabbed concept surfaces with real source links and explicit no-live-data banner | GitHub HTML readback and code-level checks; **not browser usability-tested** |
| [FFOS root README](../../../README.md) | New task-first Director entry above technical structure | Source write + readback/check required before PR closure |

## 2. Source verification actually performed

Verified by direct GitHub contents API readback on the new branch:

- New UX01, Start Here, UX02 and HTML prototype files are present.
- The following existing referenced files **were independently re-opened**: `docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md`, `docs/specifications/OBJECT-MODEL.md`, `docs/specifications/PROJECTHUB-UX-CONTROL-ROOM-v0.1.md`, `modules/projecthub/README.md`, `apps/web/README.md`, `docs/architecture/FFOS-ESTATE-AUTHORITY-TOPOLOGY.md`, `docs/architecture/GOOGLE-DRIVE-CLOUD-STORAGE-v1.md`, `agent-stable/registry.json`.
- Relative local links in Start Here were resolved against `docs/experience/director/`; references to the root `README.md` and architecture `ARCHITECTURE.md` were known source items from direct previous fetch but not included in the abbreviated same-batch path list; the pending UX03 self-link is satisfied when this file is committed. A final root/self/link readback remains required after commit.
- HTML code-level inspection shows **six tabs** with matching `aria-controls`/tabpanel IDs; tab activation handles click and ArrowLeft/ArrowRight/Home/End; no `fetch`, XMLHttpRequest or write-method invocation; external links are GitHub source URLs. **No live JavaScript rendering/keyboard/screen-reader execution test was conducted.**

**Not inspected independently:** browser behaviour of the committed prototype, whether private Estate Portfolio views are available to each role, exact current CDN runtime/version of ProjectHub (none asserted), role-task completion by real humans, mobile device coverage, contrast/screen-reader standards or current provider external-effect decision status. The proof scope is source/document/prototype consistency only.

## 3. Six scenario-based desk walkthroughs

These are **analyst-executed source navigation checks**, NOT moderated human usability sessions.

| ID | Actor/question | Route from Start Here | Source result | Disposition |
| --- | --- | --- | --- | --- |
| D1 | Director — find next work item | Work → FFOS Issues → [#139](https://github.com/Motherpher/FFOS/issues/139) | Exact owning issue contains task, WPs and source boundaries | **SOURCE PATH VALID; human test pending** |
| D2 | Director — what is actually deployed? | Systems → [ProjectHub source](../../../modules/projecthub/README.md) → [#102](https://github.com/Motherpher/FFOS/issues/102) | Internal accepted baseline and app runtime NOT DEPLOYED explicitly distinguished | **SOURCE PATH VALID; runtime not tested** |
| D3 | Director — where is the approval? | Decisions → [Estate Portfolio](https://github.com/orgs/Motherpher/projects/2) → source [WO-002 #48](https://github.com/Motherpher/FFOS/issues/48) | Queue described as projection, source decision required; current private Portfolio **role access not tested** | **PARTIAL / PERMISSION HOLD** |
| O1 | Operator — follow a bounded WP | Work → [#139](https://github.com/Motherpher/FFOS/issues/139) → [manual §4](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md#4-operating-a-governed-work-package) | Source identifies mandate, evidence and owner before action | **SOURCE PATH VALID; actual operation not tested** |
| O2 | Operator — restricted Pius control | Systems → [FFOS root](../../../README.md) + [Agent registry](../../../agent-stable/registry.json) | Pius described as RESERVED/PENDING; no interactive Run Pius action in prototype | **SAFE NO-ACTION SOURCE CHECK** |
| R1 | Reviewer — HOLD and evidence | Risks → [CDX #7](https://github.com/Hybrismannen/Conductellence-/issues/7) → [manual §7](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance) | Repo anchor ≠ runtime enforcement; evidence/source owner distinguished | **SOURCE PATH VALID; independent CDX provider verification not performed** |

### Failure-path check

**Scenario:** an authorised reader cannot open private Estate Portfolio view.  
**Expected:** access failure is `ACCESS_HOLD`, not “nothing is pending”; source-owner Issue links remain available where permission allows; no approval happens.  
**Observed:** guide explicitly instructs this handling. **Actual permission denial was not simulated under separate credentials**, so behavioural outcome remains NOT TESTED.

## 4. UX01–UX03 verification against their objectives

| WP | Definition-of-done part | Execution status |
| --- | --- | --- |
| UX01 | Map actors, tasks, source surfaces and 5–7 exemplar journeys | **DELIVERED for source analysis** — 5 audience roles, 6 journeys, 5 distinct surfaces |
| UX01 | Independent actual-user task observation | **NOT TESTED** — requires Director/operator/reviewer acting with their own permissions |
| UX02 | Source-linked Director first entry with progressive disclosure and safe deep links | **DELIVERED on branch** — Start Here, root README link, design doc, read-only six-tab prototype |
| UX02 | Deployed FFOS user experience | **OUT OF SCOPE / NOT DEPLOYED** — staged web app remains a separate release programme |
| UX03 | Three Director, two operator and one reviewer scenario checks | **DELIVERED AS SIX DESK WALKTHROUGHS**, not human usability |
| UX03 | Real human-role usability, access checks, WCAG/responsive verification | **NOT TESTED** — cannot honestly certify independently |
| UX03 | Handover / implementation disposition | **DELIVERED BELOW**, source review and Director adoption still pending |

## 5. Handover and recommended immediate implementation disposition

**Choose documentation-first now.** It materially reduces first-visit cognitive load immediately on merge, requires no runtime access or migrations and preserves exact source link semantics. The prototype supplies a working **static interaction design candidate** that can be inspected and refined without activating any FFOS app. The six task tabs are not new deployed routes or project statuses.

**Do not do next:** launch a new dashboard, replace the native ProjectHub control room, invent a live approval action, enable an unavailable Pius/UDL binding, create an auto-sync mechanism, merge without source owner review, or label this a completed user-tested UI rollout.

**If a future app build is approved**, proceed in the real web-shell/ProjectHub production programme, with explicit:
1. Current authenticated user/role access and data sensitivity rules;
2. Live source adapter and as-of/refresh semantics for Issues and ProjectHub;
3. Fail-closed decision/effect mediation through actual domain/CDX gates;
4. Anonymous and authorised user test tasks across desktop/mobile/keyboard;
5. Provider readback of source hash, deployed version and error handling;
6. Director release decision separate from the design acceptance.

## 6. Human validation checklist (not performed)

- [ ] Director independently locates correct owning work item without technical coaching.
- [ ] Director explains GitHub Project status vs source decision vs native ProjectHub vs deployed runtime.
- [ ] Director follows a blocked case and knows who acts next.
- [ ] Operator completes an authorised source-owned WP action safely.
- [ ] Operator encounters inactive Pius/UDL and receives understandable limitation.
- [ ] Reviewer obtains exact source/test/authority receipts.
- [ ] Check keyboard tabs, focus, reading order, small screen and screen reader on the actual prototype in a browser.
- [ ] Capture short task completion/hesitation notes from real people, revise navigation, obtain Director source review.

## 7. Conclusion

**WP-UX01 and WP-UX02 source/design outputs are complete on a review branch. WP-UX03 verification has been executed to the static/source walkthrough level and produces a detailed handover; its independent human-use and deployed-UI acceptance remain open.** No external actions, approvals, agent activations or production runtime changes were performed. The appropriate final status is **DOCUMENTATION/PROTOTYPE IMPLEMENTED — REVIEW PENDING; HUMAN USABILITY NOT VERIFIED**.
