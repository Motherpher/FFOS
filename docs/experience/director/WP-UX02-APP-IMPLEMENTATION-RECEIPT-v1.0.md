# WP-UX02 — FFOS Director Experience App Implementation Receipt

**Director command:** `execute wp2`, interpreted against active [FFOS Director Experience #139](https://github.com/Motherpher/FFOS/issues/139) as execution of UX02 **inside the existing FFOS web shell** beyond earlier documentation and prototype work.  
**Date:** 2026-12-01 · **Source branch:** `ux/director-front-door-wp01-wp03-20261201` · **PR:** [#141](https://github.com/Motherpher/FFOS/pull/141) (draft review)  
**Deployment:** NOT DEPLOYED / NOT LIVE TESTED. **Build:** CI build proof not available at this review; `next build` not independently executed. No automatic release claim or Director signoff.

## 1. Concrete code changes

| File | Action | Actual behaviour |
| --- | --- | --- |
| `apps/web/app/(protected)/page.tsx` | Replaced static counter mock | Root protected UI now opens **Director task-first home**: Work, Decisions, Risks, Systems, Evidence; Overview is the home itself. All actions are navigation to source-owned GitHub issues/portfolio/docs or the existing ProjectHub route. No mutable service actions |
| `apps/web/app/(protected)/layout.tsx` | Reorganised sidebar | Director home + five user task links; operator guide and historical counter moved to secondary navigation. Existing logout flow retained |
| `apps/web/app/(protected)/counter/page.tsx` | Created separate route | Historical hard-coded counts and dispatch examples retained **only as labelled mock** at `/counter`, with explicit return to home and warning not to use for approvals or runtime operations |
| `apps/web/app/globals.css` | Added scoped styles | Dark-system style preserved; task cards, status panels, readable user labels, responsive single-column fallback, visible focus states |
| `apps/web/README.md` | Updated source-operational description | Distinguishes new UI implementation from deployment, GitHub Projects from native ProjectHub, reserved Pius, and historical staged route plan |

Earlier related source documents and README/guide links remain part of the same review PR.

## 2. Source verification actually run

The GitHub connector read back all seven relevant source files from the exact branch (root page, counter, layout, CSS, web README, auth middleware and native ProjectHub page). Checks established:

- Primary task collection **contains all five** Work / Decisions / Risks / Systems / Evidence; default Overview supplied by the root view.
- Home no longer contains original fabricated counter numbers or the hard-coded dispatch list. The legacy counter is clearly labeled `MOCK DATA / NOT OPERATIONAL`.
- Home explicitly states `SOURCE-LINKED / NO LIVE QUEUE` and says it is not a live operational dashboard.
- Protected middleware still calls `verifyDirectorSession`; source of logout remains `/api/logout`.
- Existing ProjectHub fail-closed `projectHubRuntimeStatus` guard remains intact (source not edited).
- Local links in the new presentation lead to existing `/`, `/counter`, `/projecthub` paths; external links target GitHub source URLs.
- No `fetch(`, client `onClick` effect handler, or approval/dispatch form added to home; responsive style declarations checked.

**These are source-level assertions, not a compiled build or browser-user test.** They establish change presence and obvious guard preservation, but not that Next.js production build, authenticated route flows, accessibility or actual user completion pass.

## 3. UX rationale

The old initial page was styled as live operational traffic but used fixture counters like Director action 04 and ready to dispatch 07, which were **not tied to a registry**. That is particularly hazardous in an authoritative control plane: an operator might mistake illustration for activity. The new page offers *real source navigation* before technical system ontology, with an explicit data/authority boundary. The original demonstration remains inspectable, with stronger labelling.

The app now presents **progressive disclosure**: user job → bounded source link → evidence/authority documentation → deep system architecture. It neither creates a second truth nor pretends that the ProjectHub runtime is live.

## 4. Outstanding verification gates

- [ ] Next.js build and typecheck using the repository's exact dependency lock and CI environment; no PASS asserted.
- [ ] Authenticated browser route check: `/`, `/counter`, `/projecthub`, session expiry, logout and no permission bypass.
- [ ] Real Director usability walkthrough of three tasks; operator and reviewer walkthroughs against current source authority.
- [ ] Keyboard/screen-reader/responsive viewport test and accessibility remediation if observed.
- [ ] Check GitHub access for each role; handle private portfolio denial without describing it as no work.
- [ ] Source-owner/Director review and merge under existing FFOS governance.
- [ ] Production rollout only via separate accepted app/runtime process; ProjectHub/CDX/Pius/AMA release boundaries unchanged.

**Disposition:** UX02 source implementation **COMPLETED ON REVIEW BRANCH**, with static readback verification. **BUILD / HUMAN UX / DEPLOYMENT / ACCEPTANCE remain open.** No new WPs or source ownership authority introduced.
