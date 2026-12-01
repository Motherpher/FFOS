# EMH UX-IX-001 — Estatewide UX and Information Experience Audit v1.0

**Audit date:** 2026-12-01 (Europe/Stockholm)  
**Governing home:** Motherpher/FFOS · Estate Meta-Health · [Issue #135](https://github.com/Motherpher/FFOS/issues/135)  
**Related:** [EMH standing Issue #123](https://github.com/Motherpher/FFOS/issues/123); [repository-improvement programme #125](https://github.com/Motherpher/FFOS/issues/125); [WO-002 #48](https://github.com/Motherpher/FFOS/issues/48)  
**Status:** BOUNDED ESTATEWIDE AUDIT — SOURCE IX coverage for 37/37 listed repositories; LIMITED LIVE PUBLIC UX for named apps; missing authorisation/access/tests explicitly held. **Not** an accessibility/WCAG certificate, authenticated audit of all apps or Director acceptance of corrections.

## 1. Main verdict

The estate's primary **information-experience defect** is a missing bridge from **source repository → meaningful product/function → first actual task → present availability → operational evidence → help and ownership**.

The user should not need to understand a module tree, internal governance or development backlog before learning what the app does and whether it is usable. At the same time, a polished app must not conceal incomplete data, restricted access, unaccepted capabilities or evidence gaps. **Design a truthful, task-first entrance into each system**, while preserving separate canonical source and controlled data.

## 2. Scope and evidence tiers

**Current GitHub inventory: 37** accessible repos, **22 Hybrismannen + 15 Motherpher**. Added since 20 Nov's 35: `Hybrismannen/Gama` and `Motherpher/Beredskap`. 37 default-branch README requests; **35 found**, `Hy` and `pius-pwe` not found at root. This is a root-entry review, **not** an exhaustive recursive review of every file in every repository.

**More deeply examined source:** UDL Twin navigation (`src/components/udl/nav.ts`), its source guide, Barnombudet dashboard manual, official site React route registration, FFOS operator guide and ProjectHub distinction, CareerHub body/profile contract, NSLI Lovable implementation/release note, Gama pilot guides, Barnskoj Wiki/source rights gate. **No source edits** to these repos.

**Direct public UX:** three sites examined without login, page writes or changes. StatsVault home/Data Room/About Data/selected objects; UDL Twin root and retry; official formflode.com and nested legal/website pages. Four initial URLs were also tried with independent public fetch; Barnombudet manual returned HTTP 402 in that environment. **No authenticated role test or mobile-device matrix.**

### Source authority notation

- `SRC`: current default-branch README / source file directly read.
- `WEB`: page content independently fetched.
- `BROWSER`: read-only interactive browser observation.
- `SOURCE-REPORTED`: repo, issue or CI states something that has not been independently retested in its provider environment.
- `NOT_TESTED` / `ACCESS_HOLD`: no valid direct observation, *not* PASS/FAIL.
- `INFERENCE`: UX improvement proposal based on supported source / limited observation.

## 3. App-specific audit findings

### A. UDL Twin — critical public-entry availability

**Repo:** https://github.com/Hybrismannen/udl-twin  
**Public product reference:** https://udl-twin.lovable.app  
**Source-defined user path:** Hem (`/`) → Bygg (`/workflow`) → Kör (`/project-run`) → Utvärdera (`/lab`) → Lär (`/learning-lab`) + Guide (`/about`).

**Observed:** 1 Dec browser loads a persistent 'Sidan kunde inte laddas' error shell; initial load and retried button/reloads did not yield app interface. Error offers 'Försök igen' and 'Till startsidan', but retry and return did not enable access. **Not proven:** whether all authenticated sessions fail, exact network/build/backend cause, or full production status. **No usable UX path could be exercised**. Repo guide exists but users at failed entry are not directed to it.

**Actions:** P0 owner investigates published deploy/build/error telemetry and source-vs-published version; confirm safe recovery and independent reload. Once functioning, conduct real persona test from onboarding through one bounded UDL example; check translations, missing-data distinctions, disclosure/privacy. Add a visible fallback link to controlled evaluator guide/support where allowed. **Do not assume source guide acceptance certifies live runtime.**

### B. Green Bell StatsVault — functioning public journey with learnability friction

**Repo:** https://github.com/Hybrismannen/green-bell-statsvault  
**App:** https://green-bell-statsvault.lovable.app  
**Publicly observed:** main navigation Vault, Data Room, Stories, Geo Map, About the Data; supporting Record World and Analytical Room. Landing presents tournament registry and search; Data Room offers dimensional 1D–5D canvas/drawer/build tray, beginning at empty room; About the Data explains coverage, confidence, metric definitions, known gaps and source register; browsing a nation/tournament was possible. No login/write test performed.

**Strength:** Transparency and uncertainty labelling are unusually developed. Public About Data shows 8 tournament rows, 221 source-register entries, and explicit limits; no basis to claim every underlying data row independently verified.

**UX/IX concerns:** first-run 1D–5D/drag-and-drop mental model lacks a concise contextual tutorial; loading status 'Opening the object…' was observed persisting, with limited progress feedback; stage abbreviations (GS, SF, QF etc.) can be opaque; Stories contains no published narrative stories though guided paths exist. App's repo starts as 'Green Bell Insights', presents implementation and metadata dashboards but not the specific **three things a sports researcher can do in the live product**. Name consistency matters: GreenBell company, StatsVault platform, data room, result-vault world, and analytical room.

**Actions P1:** 3 first-task cards: (1) Inspect one tournament record and its confidence, (2) Compare two compatible items in Data Room, (3) Build/export an evidence-aware brief. Add labelled demo/empty-state hint and plain-language glossary and non-blocking loading feedback; link these from README. Verify task success and keyboard/screen-reader state separately before claiming accessibility compliance.

### C. Form & Flöde official website — true published routes vs expected business journey

**Repo:** https://github.com/Hybrismannen/formflode-com  
**Site:** https://formflode.com  
**Source routes confirmed:** `/`, `/policy-governance`, `/privacy`, `/terms`, wildcard NotFound.

**Public browser + independent fetch:** homepage primarily brand statement and a path to 'Policy & Governance Innovation'; `/policy-governance` includes six Swedish service descriptions and contact email; `/privacy` is an actual distinct privacy policy; `/terms` is distinct terms, both specifically related to FFOS Cloud Drive. `/about`, `/services` and `/contact` **currently render 404**, consistent with routes absent in source. Important: these paths were **tested explicitly**, not proven broken links in the site's navigation. An earlier browser narrative incorrectly suggested two were homepage fallback and privacy/terms duplicate; independent page content disproves that. No assertion of broken supported published navigation is warranted. Two different contact email addresses were seen across pages; verify which is correct with source owner before changing.

**UX/IX concern:** new visitor receives limited explanation of Form & Flöde's full practice, audience and first contact path from homepage; a substantial service description exists only under the policy/governance vertical. Publishing dedicated About/Services/Contact routes is a **proposed service-design decision**, not a defect if those pages were never promised. Avoid letting FFOS Cloud Drive-specific policies read as general consultancy terms without a clear audience/scope label.

**Actions P1:** Director-led website information architecture with homepage → what F&F does → expertise/cases → contact; standardise contact destination after human verification; clarify company-vs-Cloud-Drive policy scope; task-test visitor finding relevant service and contact route. Preserve canonical FFC public-provenance/release gate. No automatic website edits.

### D. Barnombudet Funding OS — strong source guide, live access unverified

**Repo:** https://github.com/Hybrismannen/Barnombudet  
**Claimed deployed URL:** https://barnombudet-dashboard.vercel.app/#oversikt  
**Manual source:** `dashboard/manual.html` with actual workflow: Översikt → Att göra/Deadlines → Projekt/Givare → Matchning → Bedömning → Ansökan. Explains human GO/VILLKORAT GO/AVVAKTA/NEJ review, local browser storage and optional configured private repository persistence. This is a **strong example of task-first documentation**.

**Public external fetch** of `/manual.html` returned HTTP 402, so actual page content/user workflow was **not independently accessible from that environment**. The restriction alone is not proof of outage or a broken application. **Actions P1:** authorised browser session later tests guide/open app congruence, local-vs-central storage messaging, autosave, consent, real permissions, assessment gated decisions and export. The repo first screen should foreground the manual and a compact workflow map alongside technical system map. No private/child data used in tests.

### E. CareerHub ecosystem — good software boundary, missing observed whole-person UX evidence

**Central:** https://github.com/Motherpher/CareerHubZero  
**Profiles:** CareerHub-LinusF, Gracey and WPB (and their protected profile rooms). Source user contract `Profile → Search → Analyse → Apply → Track`; separate Library and Improve my CareerHub. Central repo documents 0.2.9-alpha, shared engine, centrally managed web shell, profile compatibility and release gates.

**Audit result:** source establishes product concepts but gives insufficient direct evidence of *live reachable profile hub endpoints*, actual user onboarding, signed-in navigation, geography matching and application state in this audit. **Not a finding that CareerHub is non-functional.** **Actions P1:** per-persona app experience guide with allowed proof, real entry route, first verified-profile workflow, invalid/empty profile states, safe sample matching, fallback and profile privacy. Centre the journey ahead of software distribution topology; do not mirror private career evidence in central docs.

### F. FFOS / ProjectHub — internal product and authoritative-state complexity

**Repo:** https://github.com/Motherpher/FFOS. Source README and operator docs explain agent/control domains, GitHub Estate Portfolio, ProjectHub and cloud flows. Accepted **internal ProjectHub v0.4 baseline** is not a broadly deployed product; separate source-reported bounded read tests and staged writer controls do not establish end-user release. The reader needs to distinguish GitHub Issues, GitHub Projects V2, FFOS ProjectHub, source assets, active FFOS web shell and external Lovable sites.

**Actions P1:** role-oriented Director entry (I want to **find**, **understand**, **authorise**, **execute**, **verify**, **recover**) with exact link and current live/available state for each action. Provide a compact product map and explicit `DEPLOYED?` evidence. No unaccepted ProjectHub capability should be presented as ready.

### G. NSLI Console, Opal, nsliengine, BDNA and other app-linked repositories

- **NSLI:** implementation is linked through a Lovable editor, with documented conformance/release blocker. UX of a public completed NSLI Console was **not tested**. First step is source-to-console and available-use map, then acceptance-dependent inspection—not false deployment.
- **Opal:** `index.html` magazine frontend and Wiki seed exist; README explicitly says hosting/Wiki remain prepared, not activated. User pathway and editorial publishing should be clarified before live-app verdict.
- **nsliengine:** generic uncustomised Lovable README with literal placeholder project ID. This is a **confirmed IX defect**. Owner must provide actual app identity/URL/status and initial task.
- **BDNA:** site implementation repository grounded in Blackprint; published site endpoint was not verified. Needs a visitor/service map and source-to-site trace.
- **GAMA:** headless simulation tool rather than public app; reader/operator UX is guide/run/evidence/recovery, not a responsive consumer UI. Its README provides bounded synthetic pilot paths and no-production claims.
- **Ideburen, FF-Spatial, Politent, Beredskap:** analysis/data/GIS/research systems need explicit research question → source → operation → evidence → output task guidance. A scenario map is appropriate only where actual source geography/logic exists.

## 4. Estate-level IX and UX root causes

| Finding ID | Root cause | Current evidence | Severity / scope | Remedy |
| --- | --- | --- | --- | --- |
| UXIX-01 | UX entry disconnected from source availability | UDL public error, source workflow exists | **P0 UDL only** | Live-site diagnosis, recovery, then role-based tests |
| UXIX-02 | Product README describes internals before user action | StatsVault, CareerHubZero, FFOS, NSLI | P1 active app repos | App-first README / source-to-product contract |
| UXIX-03 | Unclear deployment and product-system identity | ProjectHub vs GitHub Projects vs site; NSLI editor vs public app; Opal source vs Wiki | P1 | Authenticated/versioned status matrix |
| UXIX-04 | Missing initial learning path for complex UI | StatsVault Data Room 1D–5D and abbreviations | P1 | Guided first task and contextual glossary, no feature rewrite by default |
| UXIX-05 | Basic repository first entry missing/stale | Hy, pius-pwe root missing; nsliengine placeholder; MusicGenea one-line | P1 | Proportionate first-screen repair, preserving security holds |
| UXIX-06 | Website navigation underspecifies broad practice | Official F&F site published homepage/service vertical | P1, proposed | Visitor needs and IA redesign, not fabricated broken links |
| UXIX-07 | External accessible audit gaps | Barnombudet fetch 402; private CareerHub/profile apps not signed-in tested | NOT_VERIFIED | Owner-enabled safe role-specific testing |
| UXIX-08 | Browser automation can mischaracterise route content | Conflicting formflode.com /privacy /terms /about reports | P1 audit methodology | Triangulate with independent fetch and source router; record correction |
| UXIX-09 | Architecture-rich archives may be mistaken for app products | Pius Codex, Audit, FFC, Beredskap, other source-only repos | P2 context | 'Read / use / evidence' path; do not invent app UX requirements |

## 5. Priority release-independent corrective actions

**P0 immediately routed to owner, not self-executed:** UDL public landing observed failure; Pius PWE credible secret exposure remains under independent security owner; Barnskoj rights hold retains independent publication gate.

**P1 first improvement pass:** real-app README entrances and tested user tasks for StatsVault, CareerHubZero, FFOS, official site, Barnombudet, NSLI; repair generic nsliengine README, missing Hy/pius-pwe root guides and MusicGenea minimal orientation; integrate source and app status/provenance.

**P2 selective:** reader pathways for Beredskap, Re-Eco, Opal, Texts-n-Lyrics, GreenBell, Pius Universe, Gama, Ideburen and research domains, preserving source and rights governance.

Do not create universal new GitHub Wikis, dashboards, boards or user guides for historical/one-file repos without actual reader benefit.

## 6. Follow-up test design (not falsely completed)

Each *real accessible app* should have:
- **Journey A — first use:** new user sees what this product is and performs one primary task without developer intervention.
- **Journey B — meaningful output:** user completes representative workflow, understands output, uncertainty and next decision.
- **Journey C — failure/recovery:** unavailable data, permission denial, connectivity failure, expired session and keyboard navigation handled intelligibly.
- **Journey D — repo-to-app parity:** precise route, screenshot/recording or direct observed page paired with release version, source commit, feature status and relevant help.
- **Journey E — privacy/access:** only with authorised roles/test identities, no sensitive person or client data.
- **Accessibility:** keyboard, focus order, semantic labels, text alternatives, contrast, responsive breakpoints, screen-reader announcements and error guidance require separate actual device/assistive test or standards tooling; this audit cannot certify WCAG.

For source-only repositories, adapt journeys: locate source, identify authoritative state, run a permitted synthetic reproducible example (if applicable), follow provenance to an output, understand limitations.

## 7. Relationship to existing work and final status

This is an **audit with actionable source conclusions**, not a general proposal and not a release acceptance. Route:
- EMH-REPO-001 WP01: update inventory from 35 to 37 and pin current heads.
- WP03: actionable repository IX and user-guide changes; reuse WO-002's existing D01–D15 and hold its DG gates.
- WP04: app runtime/availability and source-interface parity.
- WP05: owner-authorised corrective PRs only.
- WP06: representative live/signed-in user-task verification and residual unknowns.

**Result:** 37/37 repositories assessed at first-entry/source-level IX, with several deeper cross-system and live public UX findings. **Full behavioural UX of every app remains incomplete** where privacy, deployment, sign-in or technical access prevented inspection. Do not label those apps PASS or FAIL without direct evidence.

[37-repository evidence matrix](REPOSITORY-UX-IX-MATRIX-v1.0.md) · [Reader/Product experience contract](REPO-TO-APP-EXPERIENCE-CONTRACT-v1.0.md).
