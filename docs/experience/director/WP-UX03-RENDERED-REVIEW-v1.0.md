# WP-UX03 — Rendered interface review and responsive correction

**Date:** 2026-12-01 · **Source:** [FFOS PR #141](https://github.com/Motherpher/FFOS/pull/141) · **Owner:** FFOS Director Experience #139 · **Review type:** AI visual inspection of **actual authenticated CI browser screenshots** and automated keyboard/responsive checks; not independent human user study, formal WCAG conformance or Director acceptance.

## Evidence chain

- [CI run 46679509895](https://github.com/Motherpher/FFOS/actions/runs/46679509895) verified that the protected Next.js Director screen can render through actual headless Chromium after a **synthetic, ephemeral Director login**. It passed anonymous redirect, protected home, first keyboard focus/skip, task links, mock counter labelling and viewports at **390×844**, **768×1024**, **1440×900**.
- Its short-lived rendered screenshot [artifact 15505342111](https://github.com/Motherpher/FFOS/actions/runs/46679509895/artifacts/15505342111) was downloaded and visually inspected at all three viewport sizes. These images are test evidence, not public release artwork.
- Source-review and FFC Brand & Design House guard also passed on that tested revision, with separate human rendered/Director approval held.
- **Subsequent fix:** the first 768px screenshot exposed unnecessarily narrow tablet content due to the fixed 250px desktop sidebar. The subsequent screenshot confirmed the correction: navigation now stacks above the main content, and primary tasks use a two-column grid. CSS was amended in `apps/web/app/globals.css`: for widths **761–1023px** the sidebar stacks above main content, task/status cards use two columns and navigation spans three columns. The Chrome contract now checks actual computed grid columns at 768px, in addition to horizontal overflow.
- **Post-fix independent browser run:** [CI run 46680002728](https://github.com/Motherpher/FFOS/actions/runs/46680002728) **PASS** on source commit `f7b764d42cbc0190174bb6a77d72141495b9373d`, including actual Chromium at 390 / 768 / 1440 widths and computed grid assertions. [Corrected screenshot artifact 15505472509](https://github.com/Motherpher/FFOS/actions/runs/46680002728/artifacts/15505472509) was downloaded and visually inspected. At 768 px the heading is now readable on two lines or fewer, the main content occupies the full page width, task cards appear in two columns, and the navigation is above the content. The original screenshot is retained as **before** evidence only.

## Visual reading observations

| Viewport | Earlier source screenshot observation | Action / disposition |
| --- | --- | --- |
| Desktop 1440 | Clear question-led heading, 3-column task layout, relevant source links and explicit `NO LIVE QUEUE` notice. Main content legible and not visibly clipped | **CANDIDATE PASS** for layout, not human acceptance |
| Tablet 768 | **Observed UX defect:** sidebar retained desktop left rail; main column was too narrow and primary title split across several lines; cards expanded into unnecessarily long single-column list | **RENDER-VERIFIED CORRECTION** in CI screenshot artifact 15505472509: stacked sidebar/navigation and 2-column cards, with no measured horizontal overflow; human acceptance still required |
| Mobile 390 | Logical top navigation, single-column task cards, clear work/decisions/risks/systems/evidence hierarchy, no measured horizontal overflow | **CANDIDATE PASS** for basic responsive layout; still long scroll and some technical vocabulary |
| Keyboard | Browser test confirmed first tab reaches visible `Skip to main content` link, Enter moves anchor to `#main-content` | **AUTOMATED PASS** only; screen-reader order/focus on all deeper routes untested |

## Findings not solved by visual polish

1. **This is an information front door, not a fully operational workspace.** Most actions still lead to GitHub Issues/PRs/Projects rather than a single FFOS role-aware data view. This is intentionally honest while read/write source adapters and provider status remain constrained.
2. **The Director decision queue has no live personal feed.** Its GitHub Projects destination may be permission-limited, and board status is not a recorded Director approval. Do not silently convert the link into a claimed integrated queue.
3. **Risk and evidence views are source entry points**, not automatic comprehensive registries. A static example such as CDX #7 must not be mistaken for a current estate risk summary.
4. **Explanation is repetitive.** Some task labels appear in both sidebar and cards; further simplification should use real Director task observations before removing useful choice paths.
5. **Current statuses are narrative snapshots**, not provider-refreshed telemetry. Source baseline acceptance, an operational GitHub work surface and a live app remain distinct.
6. **Brand compliance is source-gated; output approval remains human.** This review inspects PNG screenshots but does not confer FFC brand master's integrity, comprehensive contrast testing, WCAG certification or Director signoff.

## Corrective execution scope

- Added `Skip to main content` in the protected layout and visually visible keyboard focus styling.
- Added a real Chrome browser automation test using CI-local credentials, actual Next.js build and protected routes, screenshots and viewport/overflow checks. GitHub artifacts retained temporarily for source review.
- Added tablet reflow and a new regression check for responsive grid semantics.
- Preserved Pius RESERVED, ProjectHub non-deployment, source ownership, CDX policy gates and the no-effect rule. No provider writes or approvals were executed.

## Acceptance and release boundary

**Automated source/HTTP/browser checks** are concrete technical evidence. **Independent human Director/operator usability, screen-reader/contrast review by an authorised reviewer, final visual/brand decision and production deployment remain HOLD.** Review of this branch and merge must remain a separate source-owner decision. The FFOS interface itself is not a substitute for the Director's authority.

**Next evidence requirement:** the post-fix tablet screenshot and automated CI verdict have now been inspected and recorded. Perform independent Director/operator user tasks, assistive-technology checks and final human design/brand approval; none is silently marked complete.
