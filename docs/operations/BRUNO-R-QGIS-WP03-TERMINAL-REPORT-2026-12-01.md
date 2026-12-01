# WP03 terminal implementation report — Bruno → R → FF-Spatial/QGIS

**Date:** 2026-12-01  
**Reference:** `FFOS-BRQ-WP03-20261201-001`  
**Scope:** third and final *programme* work package of exactly WP01, WP02, WP03.  
**Implementation disposition:** **COMPLETED ON REVIEW BRANCH, OFFLINE QA PASSED**.  
**Integrated real-data execution disposition:** **HOLD / NOT VERIFIED**.  
**Director release:** **NOT REQUESTED OR GRANTED BY THIS REPORT**.

## Delivery register

| Item | Implementation / evidence | State |
| --- | --- | --- |
| Source-linked programme acceptance protocol | `docs/operations/BRUNO-R-QGIS-WP03-ACCEPTANCE-HANDOVER-2026-12-01.md` | COMMITTED on WP03 review branch |
| Seven-stage fail-closed reviewer | `integrations/acceptance/wp03_e2e_gate.py` | CODE STAGED |
| Negative and synthetic regression tests | `integrations/acceptance/test_wp03_e2e_gate.py` | **CI PASS** |
| Actual evidence-frontier manifest | `integrations/acceptance/examples/wp03-evidence-current.json` | **HOLD**, seven stages not correlated |
| GitHub automated non-networking gate | `.github/workflows/wp03-e2e-contract.yml` | [Run #46545600858](https://github.com/Motherpher/FFOS/actions/runs/46545600858) **SUCCESS**; steps confirm negative live-manifest HOLD check |
| Source review | [FFOS draft PR #133](https://github.com/Motherpher/FFOS/pull/133) | OPEN, not merged |
| Permanent source history | [FFOS archive draft PR #126](https://github.com/Motherpher/FFOS/pull/126) | OPEN, main not reconciled against actual Mac source |

**Evidence rule:** CI PASS means the auditor correctly holds incomplete evidence; **not** that the programme is accepted. The last report/document commit is newer than the tested code+workflow commit; tests do not depend on these Markdown changes.

## Reconciled upstream evidence

- [FFOS run 44228146764](https://github.com/Motherpher/FFOS/actions/runs/44228146764): successful live public Kolada lookup and separate Google Drive publish. Not a complete GIS statistical join or common WP03 run.
- [FF-Spatial run 43789803086](https://github.com/Motherpher/FF-Spatial/actions/runs/43789803086): successful historical headless SWE ADM1 cloud artifact; Drive publish skipped. County ADM1 is not Uppsala municipality 0380 geometry.
- [FF-Spatial PR #53](https://github.com/Motherpher/FF-Spatial/pull/53): independent GIS evidence verification code and offline tests passed; not yet merged or post-change live accepted.
- [FF-Spatial PRs #40](https://github.com/Motherpher/FF-Spatial/pull/40) and [#41](https://github.com/Motherpher/FF-Spatial/pull/41): R spatial pipeline and QGIS local handoff open, with #41 dependent on #40.
- [FFOS PR #52](https://github.com/Motherpher/FFOS/pull/52): bounded Bruno CLI integration open; local manually exercised pilot is separate from durable cloud orchestrator.

## Seven mandatory, currently unresolved evidence links

1. **Director work order:** approved real provider/indicator/geography/vintage/rights, stable `run_id` and scope.
2. **Bruno contract:** reviewed, pinned API request operation and runtime admission.
3. **Provider ingestion:** same-run real provider response identity, coverage, pagination and lawful source.
4. **R transformation:** same-run reproduced method and validated statistical outcome.
5. **Spatial verification:** compatible boundary grain/vintage and independent R/GIS output readback + verified join.
6. **Persistence:** approved durable destination with real object ID/version and independent hash readback of *that same result*.
7. **Terminal FFOS receipt:** successfully correlated terminal result and separate Director review; HARP/HCC/CDX/AMA and privacy applicability.

The current example evidence manifest lacks these correlated receipts by design. The auditor rejects both absent records and apparently successful records with different `run_id` values.

## Release / rollback / restoration

**Release gate: HOLD.** No production status promotion, new agent, secret creation, local Mac modification, dataset substitution, Drive publication, cross-repository dispatch, merge or external write occurred in this WP03 implementation. No fourth WP is created.

**Rollback:** revert the PR branch changes after review, leaving historical PR and Actions evidence preserved. The implementation uses stdlib offline checks and does not create external resources.

**Restoration:** fresh checkout of FFOS at reviewed commit; run `python3 -m unittest integrations/acceptance/test_wp03_e2e_gate.py -v`; run gate against the example and expect exit `2` / `HOLD`; compare against the original GitHub Actions run. Never restore secrets from GitHub.

**Next programmatic admissible step (without a new WP):** complete upstream WP01/WP02 real correlated receipts and rights/approval, then rerun the WP03 evidence and independent review. Do not treat a syntactically complete manifest as proof; physically inspect real artifacts and exact identities.

## Final statement

The **third WP was executed as an auditable implementation and control exercise**. Its core release condition — a single rights-cleared, independently verified Bruno/API → R → compatible GIS → durable object → FFOS run — **is not presently demonstrated**. No Director final release decision is recorded or inferred. The archive and implementation remain review candidates, not an accepted production system.

---

## Subsequent Director implementation acceptance — 2026-12-01

**Superseding, narrow decision:** The Director stated “I accept wp03” after review of the WP03 implementation and terminal report. This accepts the **implementation, test and handover deliverables**, as recorded in [the dated Director decision](BRUNO-R-QGIS-WP03-DIRECTOR-DECISION-2026-12-01.md). This addendum preserves the earlier pre-decision state above as historical evidence.

**Programme interpretation:** WP03 implementation is `DIRECTOR_ACCEPTED_IMPLEMENTATION`; separate end-to-end live **production release remains `HOLD`**. The production evidence manifest must not be changed to `director_decision=APPROVED` because no one-run complete acceptance case or independent artefact readback has been demonstrated. WP01 and WP02 gates remain open. No automatic PR merge or service activation follows from this acceptance.

---

## Post-acceptance execution update — 2026-12-01 (real numerical source-to-GIS milestone)

**Do not rewrite the prior Director acceptance:** the Director accepted the WP03 *implementation and handover deliverables*, not a production end-to-end release. Subsequent WP01/WP02 real executions produced additional credible evidence.

[FF-Spatial source PR #54](https://github.com/Motherpher/FF-Spatial/pull/54) implemented two pinned public Kolada operations matching the **HTTP paths and pagination parameters** of FFOS's Bruno Central API Ledger: municipality `0380` and KPI `N01951` in `2017`. It also added real R `sf` spatial processing and independent numeric/geographic verification with guarded artifact storage.

**Latest actual live run:** [FF-Spatial Actions #46554707914](https://github.com/Motherpher/FF-Spatial/actions/runs/46554707914), source commit `dccf924a64e9948fb78ec57c04e1ea476c9ee44b`, **SUCCESS**. The private downloaded artifact was independently inspected:
- Kolada Uppsala (`0380`) total population **219914** in 2017 (`N01951`), returned by a live API request.
- geoBoundaries SWE ADM2 represented **2017**, 290 original features, CC0 metadata.
- R derived one Uppsala GeoPackage feature in EPSG:3006 with `population_total_2017=219914.0`.
- SQLite integrity `ok`; normalized KPI and derived output hashes match the independent receipt.
- Derived GPKG SHA256: `c086d2f0de2944964b0050768ee3eb00bdf982d3e19967a6f48e1fd731482f7e`.
- Immutable source-independent evidence entry: [`wp01-wp02-bruno-aligned-population-live-46554707914.json`](../../integrations/acceptance/evidence/wp01-wp02-bruno-aligned-population-live-46554707914.json).

**Precisely what this proves:** one genuine, geographically vintage-aligned **direct public API → R transform → GIS numerical attribute and independent readback → private short-lived GitHub artifact** workflow. The cloud request shapes match saved Bruno API definitions, but **Bruno CLI was not executed, FFOS was not the runtime orchestrator, and no real authorised `run_id` was issued by FFOS**. Geographical binding remains unique name only, not a governmental code-to-polygon identity crosswalk. The GitHub Actions artifact is temporary and the Drive job was **SKIPPED**, not a durable cloud object with independent Drive readback.

**WP03 final production disposition remains `HOLD`**. Outstanding gates within the existing three WPs: FFOS runtime/Bruno source admission, authorised municipality polygon code crosswalk and dataset rights, permanent approved storage/run receipt, a correlated FFOS work-order chain and Director separate production acceptance. The successful partial live run must not be used to set `director_decision=APPROVED` in the WP03 production acceptance manifest.
