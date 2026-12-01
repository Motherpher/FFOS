# FFOS Director Experience — priority and interaction brief v1.0
**Director direction:** 2026-12-01. **Source:** [FFOS #139](https://github.com/Motherpher/FFOS/issues/139). **Audit:** [#135](https://github.com/Motherpher/FFOS/issues/135). **Class:** user-centred information architecture / UX design candidate, not runtime deployment or a new constitutional contract.

## Priority correction
**Immediate:** FFOS information experience and navigation. **Deferred to product build readiness:** UDL Twin, StatsVault, CareerHub. The prior 2026-12-01 UDL public entry observation and StatsVault first-use findings remain valid historical checks, but they no longer drive immediate UX engineering. The UDL error does not create an override of the Director's build sequence; consequential safety exposures remain separately governed.

## UX diagnosis: system architecture is not interaction architecture
Current FFOS README opens with DevOps 1.1, Drive OAuth, cloud execution and technical governance before providing a practical operator path. The current [operator manual](https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md) gives strong source-linked explanations of Director decisions, Issues, Projects, WPs and runtime, but it expects the reader to navigate many layers and interpret governance terminology without a unifying experience. The [web shell](https://github.com/Motherpher/FFOS/blob/main/apps/web/README.md) is STAGED, so none of the proposed navigation zones below are asserted as working routes.

**Design objective:** an authorised Director should be able to locate the relevant work, understand the present truth state, see the next meaningful action, know the permissible decision, and inspect proof without learning internal architecture first. Do not lose the architecture or convert source status into authority.

## Director mental model — six questions before six systems
| Director question | Proposed interaction surface | Canonical evidence beneath it |
| --- | --- | --- |
| What is going on? | **Overview**: active work, changes, attention points, recent verified outcomes | source Issues, workpackages, exact dated references |
| What am I working on? | **Work**: programme/project → current WP → next step | source-owned Issues/WPs and, where applicable, ProjectHub accepted internal model |
| What needs me? | **Decisions**: pending approvals, HOLD/waiver/review and explicit consequences | decision authority, actual source record, CDX checks where applicable |
| What is blocking progress? | **Risks**: source-owned blockers, missing proof, dependency path | source Issues, test receipts, actual risk owners |
| What can I use now? | **Systems**: capabilities labelled usable/restricted/source-only/blocked/not verified | repo/product/runtime version and independent published-state evidence |
| What has really happened? | **Evidence**: inspectable outputs, run receipts, decisions, limitations | exact commit and provider evidence, source-of-truth links |

These are a proposed **conceptual navigation vocabulary**. They are NOT implemented routes, accepted domain states, actual live dashboard panels or new ProjectHub fields.

## Progressive disclosure instead of removing complexity
1. **Decision layer (default):** plain-language question, current action/need, ownership, concise real status and next safe step.
2. **Work layer (on selection):** relevant programme/WP, dependencies, current blocker, source evidence, pending authority and available actions.
3. **Assurance layer (when required):** exact source versions, policy/mandate/decision, run logs, provider proof, negative tests, recovery, cross-system provenance.
4. **Architecture layer (optional):** full CDX, AMA, Pius/HCC, FFC, FFOS, ProjectHub/registry documentation. Always discoverable, not the initial screen.

## Suggested first-run tasks
1. Director opens FFOS and finds the single highest-priority actionable work requiring human decision.
2. Director distinguishes a newly opened issue from a WP actually accepted and a service actually deployed.
3. Director traces a blocked dispatch to its source, missing evidence and responsible owner.
4. Operator records a bounded implementation outcome and brings evidence to the right source issue.
5. Reviewer checks a claim of runtime availability against actual independently tested provider status.
6. Operator encounters a reserved capability (Pius) and receives a truthful inactive explanation instead of a dead-end button.

## Three bounded deliverables (use existing #139, no new programme)
**UX01 Diagnose:** map actors, real tasks, current routes, nonfunctional affordances, source/permission differences. **UX02 Design:** source-linked Director front door and task-first start guide, with user journeys and wireframe; no runtime effect. **UX03 Verify:** safe, observable role-task usability test, then decide separately whether docs-only first pass or an authorised UI implementation is appropriate.

## Anti-patterns to prevent
- Presenting raw GitHub Projects board/status as an approval interface.
- Presenting a merged source module as a live deployable feature.
- Showing all technical terms and policies on the first screen.
- Making the Director open five repositories to understand one action.
- Inventing a universal dashboard if the underlying data is not connected.
- Hiding uncertainty or HOLD to make the UI appear simple.
- Adding a new agent, Wiki, board or data store when one source-linked reader path suffices.

## Acceptance tests
**Director:** identify source-owned next action within three navigation decisions; explain ready/blocked/unknown state; find exact recorded decision/approval; follow one real workorder from issue to evidence; refuse an unavailable effect in a legible way.
**Operator:** find correct source repo and procedure; distinguish safe task from consequential effect; report error and recovery.
**Auditor:** locate exact source revision and test provider claim independently; prove no dashboard state was substituted for approval.
These are **proposed tests, not observed PASS results**. Use non-sensitive real source artefacts/synthetic examples, not access to personal records.

## Source boundaries
FFOS remains operational coordination rather than canonical owner of every domain; [authority topology](https://github.com/Motherpher/FFOS/blob/main/docs/architecture/FFOS-ESTATE-AUTHORITY-TOPOLOGY.md) is a target, not proof of deployed delegation. [Operator manual](https://github.com/Motherpher/FFOS/blob/main/docs/operator/README.md) is interpretive (bounded DG-03 documentation accepted, independent UX not done). GitHub Issue/Projects V2, FFOS ProjectHub and the provider/runtime interface are different sources. The web shell is STAGED. No production implementation or Director release/acceptance is asserted by this brief.

**Programme sequence:** FFOS front door → tested navigation/design → source-owned optional implementation. UDL/StatsVault/CareerHub remain future iteration inputs at their natural release readiness.