# Estate App Experience Index — Actual Products, Source, Journeys and Proof

**Edition:** 2026-12-01 · **Source:** [EMH UX/IX Audit #135](https://github.com/Motherpher/FFOS/issues/135). **Not a deployment registry or source of release authorisation.** For current availability recheck endpoint/commit and user-role each time.

## The estate has different surfaces — never conflate them

- **PUBLIC APPLICATION:** a browser route tested without login; does not prove signed-in flows.
- **RESTRICTED APPLICATION:** an operator/product app may exist but user access and execution need authorised test.
- **DEVELOPMENT EDITOR:** a Lovable/Figma project URL is authoring access, not proof the app is published.
- **INTERNAL PRODUCT SOURCE:** technically implemented programme with governed deployment still pending.
- **REPOSITORY INTERFACE:** GitHub README, Markdown manual, index.html or dashboard is itself the current human reading surface, but not a hosted app.
- **HEADLESS SYSTEM:** data/CLI/model operates through reproducible tasks and outputs, no interactive web user experience expected.

## Main product/source index (verified as-of and outstanding evidence)

| Product / surface | Canonical repo | Entry | Source-defined first meaningful task | 1 Dec verified UX | Needed proof/next action |
| --- | --- | --- | --- | --- | --- |
| **UDL Twin** | [udl-twin](https://github.com/Hybrismannen/udl-twin) | [Public app](https://udl-twin.lovable.app) | Hem → Bygg → Kör → Utvärdera → Lär, Guide | **Error on root and retries** | [Owner issue #31](https://github.com/Hybrismannen/udl-twin/issues/31): fix/verify deployment, then synthetic authenticated user journey |
| **Green Bell StatsVault** | [green-bell-statsvault](https://github.com/Hybrismannen/green-bell-statsvault) | [Public app](https://green-bell-statsvault.lovable.app) | Find tournament/nation → inspect source/coverage → compare in Data Room → pin brief | **Public browse PASS scoped**, write/export/sign-in not tested | [Owner issue #20](https://github.com/Hybrismannen/green-bell-statsvault/issues/20): first-use tasks/glossary/loading feedback |
| **Form & Flöde website** | [formflode-com](https://github.com/Hybrismannen/formflode-com) | [Public site](https://formflode.com) | Understand offer → policy/governance vertical → contact | **Home, vertical and distinct legal routes load**; /about /services /contact absent | [IA proposal #40](https://github.com/Hybrismannen/formflode-com/issues/40): decide relevant visitor path and exact contact |
| **Barnombudet Funding OS** | [Barnombudet](https://github.com/Hybrismannen/Barnombudet) | [Claimed public dashboard](https://barnombudet-dashboard.vercel.app/#oversikt) and [manual](https://barnombudet-dashboard.vercel.app/manual.html) | Översikt → Projekt/Givare → Matchning → Bedömning → Ansökan | **Unverified**, manual fetch HTTP 402 in audit environment | Owner-approved protected UI and manual parity tests, privacy-safe sample, inspect local vs central persistence |
| **CareerHub central web shell** | [CareerHubZero](https://github.com/Motherpher/CareerHubZero) | **No independent live URL found/verified in README audit** | Profile → Search → Analyse → Apply → Track | **NOT LIVE TESTED**; central source has 0.2.9-alpha and release controls | Actual deployment URL/role, sample first-run path, capture profile-shell body version and safe access |
| **CareerHub user profiles** | [CareerHub-LinusF](https://github.com/Motherpher/CareerHub-LinusF), [Gracey](https://github.com/Motherpher/Gracey), [WPB](https://github.com/Motherpher/wpb) | Private/personalised source rooms, no independently verified live browser | Verify sources → profile → matching and application | **NOT LIVE TESTED** | Owner-approved role access, no private career data in audit, central vs profile separation |
| **FFOS ProjectHub** | [FFOS](https://github.com/Motherpher/FFOS) | Internal product source; **no generally accepted deployed user endpoint** evidenced | Director find project → understand state → approve permissible action → verify | **NOT LIVE UX TESTED** | Governed production release and real signed-in tests under existing ProjectHub gates |
| **NSLI Console** | [NSLI](https://github.com/Hybrismannen/NSLI) | [Lovable development editor](https://lovable.dev/projects/987af8d2-9991-4445-9f2e-a96147ebd269), **not proven public app** | Input Entity → structural engine → dot field → controlled derivative | **NOT TESTED**; README records conformance/release hold | Exact safe preview target and Engine 2.0 conformance remediation before user acceptance |
| **Opal magazine / editorial atlas** | [Opal-Sense-I](https://github.com/Hybrismannen/Opal-Sense-I) | [Source index](https://github.com/Hybrismannen/Opal-Sense-I/blob/main/index.html), [Wiki-source](https://github.com/Hybrismannen/Opal-Sense-I/blob/main/docs/wiki-seed/Home.md) | Find brand/object → evidence → editorial reading | **SOURCE-ONLY**, hosted site/wiki publication not verified | Actual static preview/publication, editorial rights and task-based reader audit |
| **BDNA public website implementation** | [BDNA](https://github.com/Motherpher/BDNA) | No independently verified published URL in root README | Visitor understands Blackprint, mission and components | **SOURCE-ONLY** | Site release URL, Blackprint-to-page trace, visitor task tests |
| **NSLIEngine prototype** | [nsliengine](https://github.com/Hybrismannen/nsliengine) | README has unresolved Lovable placeholder | Undefined until owner describes use | **NOT TESTED** | [Owner #7](https://github.com/Hybrismannen/nsliengine/issues/7): identify exact product/URL/first task |
| **Pius PWE** | [pius-pwe](https://github.com/Hybrismannen/pius-pwe) | Private source, no verified safe deployed app | Undefined until safety/remediation | **SAFETY HOLD / NOT TESTED** | Existing [security #7](https://github.com/Hybrismannen/pius-pwe/issues/7) and source-owner docs |
| **METOYO / Gift Whisperer** | [metoyo](https://github.com/Hybrismannen/metoyo) | Public concept/source, no verified live app | Understand gift ritual, distinguish user-facing brand from internal assistant | **CONCEPT SOURCE ONLY** | Decide whether interactive interface exists; test only after verified release |

## Tool and knowledge interfaces (not falsely scored as consumer web apps)

| System | Repo | Correct experience to audit |
| --- | --- | --- |
| GAMA simulation | [Gama](https://github.com/Hybrismannen/Gama) | Operator can run synthetic model, inspect seed/metrics and explain limits. Source v0.1 bounded headless pilot, production HOLD |
| FF-Spatial | [FF-Spatial](https://github.com/Motherpher/FF-Spatial) | Analyst selects geographic source, reproduces headless map/evidence, interprets licence/vintage, recovers failure |
| Ideburen | [Ideburen](https://github.com/Motherpher/Ideburen) | Researcher identifies inventories vs full census, missingness, provenance and reproducible ingest |
| Politent | [Politent](https://github.com/Motherpher/Politent) | Research reader traces data/method/uncertainty to a candidate political-potential analysis |
| Beredskap | [Beredskap](https://github.com/Motherpher/Beredskap) | Reader uses Dashboard / START_HERE / Index → evidence → decision; GIS still separate proposed work |
| Re-Eco | [Re-Eco](https://github.com/Motherpher/Re-Eco) | Reader sees mobile-friendly dashboard, intelligence and actual work-package status versus decisions |
| Pius Universe & CDX | [pius-universe](https://github.com/Hybrismannen/pius-universe) and [Conductellence](https://github.com/Hybrismannen/Conductellence-) | Director/operator navigates authority, mandate, evidence and acceptance without imaginary runtime |

**All other archives/conceptual repositories:** apply appropriate reader-first GitHub navigation, not invented interactive app requirements. [37-repo matrix](REPOSITORY-UX-IX-MATRIX-v1.0.md) covers the entire connected estate.

## Practical reader contract for source/app interfaces

**Every real-app README should show:**

1. One-sentence product user value and intended audience.
2. Actual link: **Open app** (with exact status: public / authorised / not deployed / editor only).
3. Three meaningful user tasks, not just `npm run dev`.
4. App route/feature/capability state, date, and **source-to-deployed version trace where verified**.
5. Link to practical guide, glossary, privacy, error/recovery and support.
6. Who owns product, canonical data, service deployment and release approval.

**Every knowledge/data/CLI repo:** show Read / Run safe example / Inspect evidence / What is NOT ready / Owner. Minimal archives should remain minimal.

The app index is **source-controlled navigation and audit context only**; not an automatically updated factual uptime dashboard, repository list membership contract or authorisation ledger.
