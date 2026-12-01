# FFOS Estate UX/IX — Repo-to-Application Experience Contract v1.0

**Status:** proposed human-oriented estate guidance, **not** a new mandatory constitutional law, CI gate or automatic repo write. Applies selectively to app-bearing repos; adapted for archives, data pipelines and governance sources.  
**Audit:** [EMH UX-IX-001 Issue #135](https://github.com/Motherpher/FFOS/issues/135) · [full report](ESTATE-UX-IX-AUDIT-v1.0.md) · [37-repo matrix](REPOSITORY-UX-IX-MATRIX-v1.0.md).

## 1. Governing idea: explain the journey before explaining the repository

The repository is *not* the experience. It owns/source-documents some or all of an experience. The audience may be an end user, maintainer, Director, researcher, developer, editor or verifier. Each should have the shortest accurate path to the product or material relevant to them, without having to reconstruct architecture from folders.

**Seven user questions every app-bearing repo should answer above the fold:**

1. **WHAT IS IT?** One short plain-language proposition, intended user and benefit—not the tech stack.
2. **OPEN IT:** Exact application URL, whether it is public, gated, preview-only, unhosted or blocked; developer editor ≠ app URL.
3. **WHAT WORKS TODAY?** Tested visible workflows, accepted limitations and sources for status; differentiate proposed, source implemented, tested, live, deployed, accepted.
4. **FIRST TASK:** How to accomplish one tangible meaningful outcome from a real scenario (with safe sample or read-only task).
5. **HOW IT WORKS:** Simple source → actor/task → action → evidence/output → decision/next-step model.
6. **HOW TO LEARN / TROUBLESHOOT:** User guide, terms/glossary, known issues, errors, safe recovery, contact/support path.
7. **WHERE IS TRUTH?** Canonical owner, source/release ref, human approval/rights/privacy boundaries, issue reporting and latest as-of verification.

If no app exists, say so plainly and replace OPEN IT with OPEN THE KNOWLEDGE / RUN SYNTHETIC EXAMPLE / READ SOURCE.

## 2. Recommended first-screen layout

```text
SYSTEM NAME · audience · 1-sentence value
[OPEN LIVE PRODUCT] [START FIRST TASK] [READ OPERATOR GUIDE]
[PRODUCT STATUS: deployed / login required / preview / blocked / no public app]
[Verified as-of & source revision; do not imply source commit == deployed build]

What a user can do today:
  ① Primary action → tangible output
  ② Secondary action → insight/decision
  ③ Limits and unavailable features (explicit)

How it works:
  Source/input → core interactions → result/evidence → next action

Choose a reading route:
  I'm a USER | I'm an OPERATOR | I'm a DEVELOPER | I'm an AUDITOR

Canonical / source reference | releases and gates | help / report issue
```

These need not be literal buttons in GitHub; Markdown links and headings are preferable. Avoid placing logo, huge dashboard, developer boilerplate and raw directory tree ahead of the first useful user answer.

## 3. User journeys mapped to source

For each real app, choose **three evidence-backed journeys** and test at the actual deployed version.

| Journey | Task | Needed in repo | Proof |
| --- | --- | --- | --- |
| Discover | Identify correct app and reach primary route | Exact website, intended role, URL status | Page actually loaded/appropriate access denial |
| Perform | Complete representative safe task | Short worked step sequence, expected output/state | Tested user-role actions; no fictive output |
| Interpret | Understand result, provenance, uncertainty, limitations | Data definitions and source links, explanatory glossary | Trace output to source/data status |
| Recover | Resolve blocked/empty/error state | Error meaning, fallback, support, known holds | Failure-state test |
| Maintain | Update/configure safely | Operational runbook and release/rollback/authority | Source and approved runtime readback, not guide prose |

**Proposed reusable artifact:** a compact `docs/experience/START-HERE.md` or existing local equivalent. For advanced apps additional `USER_JOURNEYS.md`, `FEATURE-STATUS.md`, `ROUTE-MAP.md` and `KNOWN-LIMITATIONS.md` are optional; don't create four files for a simple archive. Link authoritative source; never copy policy text.

## 4. UX and IX verification ledger for real apps

Each product registry entry must distinguish:

```yaml
repository: owner/repo
audience: public | internal | restricted
product_name: exact_name
app_url: exact_verified_url_or_null
editor_url: exact_source_editor_or_null
app_state: deployed | login_gated | preview | unpublished | blocked | unknown
app_state_evidence: source_ref_or_live_receipt
source_main_sha: exact_repo_commit_sha
deployed_version_or_sha: null  # unknown until independently verified
verified_at: ISO_8601
test_actor: anonymous_public | authorised_operator | synthetic_test
journey_results:
  onboarding: PASS | PARTIAL | FAIL | NOT_TESTED | ACCESS_HOLD
  primary_task: PASS | PARTIAL | FAIL | NOT_TESTED | ACCESS_HOLD
  output_interpretation: PASS | PARTIAL | FAIL | NOT_TESTED | ACCESS_HOLD
  error_recovery: PASS | PARTIAL | FAIL | NOT_TESTED | ACCESS_HOLD
  accessibility: NOT_TESTED
current_limits: []
canonical_owner: owner/repo
help_path: repo_source_link_or_live_help
```

**Status grammar:** `APP DEPLOYED` does not mean every feature works, `SOURCE IMPLEMENTED` does not mean deployment, `EDITOR CONNECTED` does not mean public site exists, `WIKI SOURCE` does not mean remote native Wiki, `PROJECT BOARD COMPLETE` does not mean Director acceptance.

Keep protected environments/private paths private. Never publish named people, credentials, personal profile data or operational secrets via experience ledgers.

## 5. Real app-specific application

| App/source | Journey-first front door | Critical caveat |
| --- | --- | --- |
| UDL Twin | Bygg → Kör → Utvärdera → Lär using synthetic worked example | 2026-12-01 public root error: first restore/verify |
| StatsVault | Search record → read coverage → compare two in Data Room → pin brief | 1D–5D first-use help, unknown/coverage and loading feedback |
| Barnombudet Funding OS | Översikt → Projekt/Givare → Matchning → Bedömning → Ansökan | Private/authorised checks and human Fit/GO, source manual exists, external test 402 |
| CareerHub | Profile → Search → Analyse → Apply → Track | Central engine vs protected profile; deployed URL not confirmed in audit |
| FFOS ProjectHub | Director: Find → Understand → Authorise → Verify | Internal baseline and bounded read tests ≠ broadly deployed app/writes |
| Official Form & Flöde | Understand offer → find relevant service → make contact | `/policy-governance` exists; `/about`, `/services`, `/contact` not implemented (404); no implication site promises these URLs |
| NSLI Console | Input Entity → engine → dot-field → surface derivative | Development editor linked, release conformance blocked |
| Opal | Find object → inspect provenance → browse editorial atlas | Public hosting and native Wiki not independently verified |
| BDNA | Understand Blackprint → mission/components → participate | Published site URL not independently identified in review |

For tools without human-facing app (Gama, Ideburen in pre-release, FF-Spatial pilot), make **workflow recipes** rather than pretend to have clickable product UI.

## 6. Information-experience acceptance questions

### Reader entry
- Can a new intended reader explain **who the system is for and what it currently does** from the first screen?
- Can they reach the correct live product or learn why there is no product?
- Can they choose user/operator/developer/evidence route without reading unrelated private technical architecture?
- Can they identify which documentation is maintained and what is historic/draft?

### Application use
- Can intended users complete at least one core journey with expected result and recover from an empty/denied/failed state?
- Does the app explain its terminology, data quality, missingness and consequences of actions?
- Does the interface match an exact, currently deployed version—not merely a source route?
- Are keyboard and screen-reader behaviour, mobile/responsive layout and error/permission states genuinely tested where applicable?

### Source-to-app parity
- Which GitHub repo produces this app, who publishes it, and which commit/version is deployed?
- Are links and feature status truthful when inspected anonymously and as an authorised user?
- Is the public product, developer editor, private dashboard, GitHub Projects board, internal ProjectHub and canonical data registry clearly distinguished?
- Are all consequential interactions appropriately governed by source owner and existing CDX/FFC/domain rules?

## 7. Immediate rollout and non-effects

- First fix **actual broken public entry** for UDL through its existing source owner; do not spin up a new generic UX work package to replace engineering.
- Publish one **application information map** in the audit home and link it from FFOS once source-review accepted.
- Start with top-impact app repos and validate user experience before applying a repowide template.
- In source-only repositories, a concise scope and evidence entry is sufficient. No universal Wiki, no forced screens, no new independent GitHub Projects, no new automatic release condition.
- Reuse [EMH-REPO-001 WP03/04/05/06](https://github.com/Motherpher/FFOS/issues/125) for follow-through. Document suggestions do not execute external actions.

**Source review and Director/owner decisions remain distinct from the existence of this proposed contract.**
