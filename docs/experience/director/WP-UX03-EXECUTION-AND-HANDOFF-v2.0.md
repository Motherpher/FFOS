# WP-UX03 — Execution, CI Assurance and Usability Handover v2.0

**Date:** 2026-12-01 · **Programme:** FFOS-UX-DIRECTOR-001 · **Mandate:** [FFOS #139](https://github.com/Motherpher/FFOS/issues/139) · **Review:** [Draft PR #141](https://github.com/Motherpher/FFOS/pull/141)  
**Execution status:** **AUTOMATED SOURCE CONTRACT PASS + AUTHENTICATED TEST-ENVIRONMENT HTTP PASS; INDEPENDENT HUMAN UX AND RENDER REVIEW HOLD**. No production deployment, final release or Director source-acceptance is asserted.

## 1. WP3 delivered beyond the previous desk review

WP2 implemented an actual Next.js Director home and source-first navigation on the PR branch. WP3 then:

1. Reopened the exact current Next.js source and original operator/ProjectHub requirements.
2. Inspected GitHub Actions for the PR. Identified a genuine **FFC Brand & Design House guard failure**: unapproved CSS/prototype paint values and missing source-output review record. This was previously undisclosed.
3. Inspected the actual bound guard `.ff-brand/guard.mjs`, local `.ff-brand/anchor.json` and canonical FFC `COLOUR-PALETTE.md`/`REVIEW-PROTOCOL.md`. **No change to the guard, canonical palette, anchoring or governance was made.**
4. Changed the app CSS and prototype source to the **pinned approved corporate colours only**, eliminated the `#139` literal issue reference which erroneously matched the palette hex scanner, and tightened contrast of small text/button states (dark text on teal and higher-contrast dark-brown text on pale backgrounds). This is **code-level colour assurance**, not a human visual WCAG audit.
5. Added a qualified `.ff-brand/output-review.json` **source review record**, explicitly **REVIEW_REQUIRED** for actual rendered screenshots and Director output acceptance. A structurally passing source guard is not a brand or accessibility release certificate.
6. Added `apps/web/tests/director-experience.test.mjs` and a dedicated PR workflow `.github/workflows/ffos-director-ux-contract.yml`.
7. Added `scripts/director-http-read-acceptance.mjs` and wired it into the existing **offline synthetic ProjectHub authenticated HTTP read acceptance** (not the protected production canary). The old ProjectHub test still runs first in the same short-lived local Next.js session/database fixture.
8. Read back current source and source-linked task flows; ran cross-linked six-scenario desk analysis from [original WP-UX03](WP-UX03-VERIFICATION-v1.0.md).

## 2. CI receipts and factual test coverage

| Receipt | Exact scope | Recorded result |
| --- | --- | --- |
| [Authenticated read acceptance — run 46652718690](https://github.com/Motherpher/FFOS/actions/runs/46652718690) | Actual Next.js production build/type validation, ephemeral session/CI PostgreSQL, existing ProjectHub security and new Director HTTP route tests, against commit `1b318b4432de093a0e6cde6d8604ce34dd297cd5` | **PASS**; source-reported CI log includes both `ffos.projecthub.http-read-acceptance.v1` and `ffos.director-ux.http-read.v1` with `outcome=PASS` |
| [Director source contract — run 46653001294](https://github.com/Motherpher/FFOS/actions/runs/46653001294) | Source task labels, mock isolation, auth guard retention, route/link targets, six tab relationships, full-allowed corporate colours, responsive/focus declarations | **PASS** at commit `28e9b336694e4553065372db5b0f7194f205bebf` |
| [FFC Brand & Design House guard — run 46653001205](https://github.com/Motherpher/FFOS/actions/runs/46653001205) | Source palette/anchor/changed-file record and source warnings | **PASS in automated source guard** at above later commit; recorded human render/release **HOLD** remains |
| [FFOS DevOps model release watch — run 46653001268](https://github.com/Motherpher/FFOS/actions/runs/46653001268) | Existing DevOps model assurance | **PASS** at above later commit |

**Latest-authenticated-build caveat:** the successful authenticated HTTP result predates the final **CSS/HTML contrast-only correction** at `28e9b336...`. The new exact-head HTTP check [run 46653000991](https://github.com/Motherpher/FFOS/actions/runs/46653000991) was pending when this report was prepared. Inspect its actual conclusion before claiming exact-head green. Source task/auth business logic is unchanged by that styling correction, but a prior PASS must not be silently promoted to the newer SHA.

## 3. What the actual HTTP test proved

The standalone test `scripts/director-http-read-acceptance.mjs` was run as part of the CI job against a **built and running Next.js server** with temporary, randomly generated test credentials. No real user data was used.

It reported:
```json
{
  "schema": "ffos.director-ux.http-read.v1",
  "outcome": "PASS",
  "anonymous_root_redirects_to_login": true,
  "bad_session_root_redirects_to_login": true,
  "authenticated_director_home_200": true,
  "source_tasks_visible": true,
  "no_live_queue_claim": true,
  "mock_counter_isolated_and_labelled": true,
  "protected_projecthub_route_reachable": true
}
```

The existing ProjectHub HTTP script independently returned PASS for valid synthetic Director session, denial of anonymous/tampered access, DB-backed selected-project read, blocked unscopeable portfolio and blocked writes. All tests are **bounded local CI**, not live-app deployment.

## 4. Six task-path checks — precise disposition

| Case | Expected user outcome | Evidence found | Actual disposition |
| --- | --- | --- | --- |
| **D1 Director / Work** | Find the bounded WP and owning Issue | New home Work route to source Issues and #139 source task map | **SOURCE ROUTE PASS**; person-level speed/understanding untested |
| **D2 Director / Systems** | Distinguish accepted ProjectHub baseline from deployed runtime | App route guard unchanged; ProjectHub source states app runtime not deployed | **SOURCE/LOCAL HTTP PASS**; provider deployment not tested |
| **D3 Director / Decisions** | Find genuine request, not mistake Project Status for Director approval | Home links to GitHub Project; explicit text says no live queue and approval happens only in source | **PARTIAL**: private Portfolio role access and actual decision-queue usability not tested |
| **O1 Operator / WP** | Continue specific work safely | Source Issue/guide source links and original manual §4; no mutation action from new UI | **SOURCE PATH PASS**; actual operator task not observed |
| **O2 Operator / unavailable Pius** | Fail clearly without invented call | Home System state RESERVED, source link; no 'Run Pius' action | **SAFE SOURCE ASSERTION**; not live Pius test |
| **R1 Reviewer / CDX HOLD** | Trace cause/owner/evidence | Risk link to source-owned CDX runtime #7; original manual §7 | **SOURCE PATH PASS**; no independent CDX provider enforcement tested |

### Navigation usability limitations discovered

- **Decisions** links to the general (permission-gated) Estate Portfolio; its exact personal decision-queue view is not dynamically queried or deep-linked. A new user may still need one further manual selection.
- **Risks** gives one grounded example (CDX #7), **not** a comprehensive estate risk feed.
- **Work** opens FFOS Issues; cross-estate ownership still requires the separate Estate Portfolio and user knowledge.
- **Evidence** opens general PRs and guides, **not** a cross-estate evidence-index filter.
- **Systems** presents fixed source/report states, not provider-readback telemetry. No 'live update' or current-state indicator should be implied.
  
These are **functional-scope limitations**, not grounds to invent an ungoverned aggregator. They should be investigated in a future separately authorised connected-data UX increment, once reliable role-aware source adapters exist.

## 5. Brand and accessibility findings

Initial FFC Brand House run **FAIL** due to numerous legacy/unapproved hex paints present in changed CSS, new prototype colours and absent review file. The actual governing palette was inspected; all amended CSS/prototype literal paints were remapped to approved values and two forbidden corporate pairings avoided. Subsequent brand source guard **PASS**.

**Important:** teal `#018C8B` on white has approximately **4.1:1** static contrast, below the WCAG AA 4.5:1 normal-text benchmark. The remaining small-text links were shifted to dark brown `#8E3B00` on white, and text on teal buttons to black; no claim that all combinations or accessibility requirements have been exhaustively assessed. Full rendered-page colour, focus, keyboard, mobile and assistive-technology inspection remain **REVIEW_REQUIRED**.

The `.ff-brand/output-review.json` record identifies an **AI source-only reviewer**, the exact output files and evidence, and explicitly withholds rendered/Director brand acceptance. The technical guard reading that file as valid is not independent rendering evidence.

## 6. Required further tests (gates, not retroactively called complete)

- [ ] Inspect the **latest source SHA** Next.js build and authenticated HTTP success before merge.
- [ ] Render the actual Director home and counter at desktop/tablet/mobile; inspect focus, contrast and layout against canonical FFC brand rules.
- [ ] Exercise keyboard-only navigation, tab order, skip-link behaviour, screen-reader announcements and session-expired/denied states with a browser.
- [ ] Three **actual Director** tasks (find WP, find decision, understand system availability), two operator tasks (continue WP, blocked Pius) and one reviewer task (trace CDX HOLD). Record task duration, hesitation, misinterpretations and learning notes; no fictitious user participants.
- [ ] Verify correct GitHub role permissions and private Portfolio view availability; a restricted view is `ACCESS_HOLD`, not “no decisions”.
- [ ] Director/source-owner review of design output and scope; merge PR under existing process.
- [ ] Independently authorised production app/runtime release, if any, using existing CDX/ProjectHub/AMA boundaries. This WP never creates or approves deployment.

## 7. Closure semantics and handover

**Implemented:** application source changes + repeatable source and authenticated HTTP verification; canonical palette correction without guard bypass; explicit receipts and truthful source-to-app navigation.

**Not accepted:** human usability outcomes, actual rendered visual approval, production deployment and Director release. These remain **OPEN** until inspected.

**WP-UX03 disposition:** **AUTOMATED VERIFICATION COMPLETE FOR TESTED PR REVISION; HUMAN/RENDERED UX ASSURANCE HOLD.** Review [PR #141](https://github.com/Motherpher/FFOS/pull/141); do not conflate source-level CI green with accepted deployed UX.
