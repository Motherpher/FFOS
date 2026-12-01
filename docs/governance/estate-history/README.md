# FFOS Estate Development History — Archive navigation

**Snapshot:** 2026-11-20 · **State:** staged for review, not canonical acceptance  
**Record:** FFOS-ESTATE-HIST-20261120-002 · **Coverage:** 35 GitHub repositories discovered; selected historical chat excerpts and selected original files, PRs, CI and GitHub Actions; local applications not fully copied.

This is the **entry point for a future Director or DevOps operator**. The historical source repositories continue to own their own truth. This index does not move all their code or data into FFOS, create a new authority, or claim a complete export of every ChatGPT chat.

## Read in this order

1. **[Cross-chat and 35-repository development history](../../../integrations/bruno/audit/CROSS-CHAT-AND-ESTATE-DEVELOPMENT-HISTORY-2026-11-20.md)** — chronology from foundations to cloud transition, key apps, evidence hierarchy, contradictions and remaining gaps.
2. **[35-repository machine inventory](../../../integrations/bruno/audit/CONNECTED-ESTATE-REPOSITORY-INVENTORY-2026-11-20.json)** — role classification, source URLs and main-HEAD discovery fingerprints for all repositories visible at audit time.
3. **[Bruno/R/QGIS historical technical audit](../../../integrations/bruno/BRUNO-R-QGIS-HISTORICAL-AUDIT-2026-11-20.md)** — detailed primary links, access, runtime tests, historical exceptions and post-audit corrections.
4. **[Bruno archive/restore guide](../../../integrations/bruno/ARCHIVE.md)** — safe request collection versioning, local migration, credential exclusions and independent reproducibility gate.
5. **[FFOS WP01–03 recovery](../../operations/BRUNO-R-QGIS-THREE-WP-RECOVERY-2026-11-20.md)** — lives on [FFOS draft PR #122](https://github.com/Motherpher/FFOS/pull/122), not main at this audit snapshot; companion on [FF-Spatial PR #50](https://github.com/Motherpher/FF-Spatial/pull/50).

## Learning paths

**New operator / beginner:** read glossary in technical audit → distinguish Bruno/CLI/API provider, R/renv, GeoPackage/QGIS, Git/PR/CI, cloud/Drive storage → study one successful [FFOS cloud Kolada→Drive run](https://github.com/Motherpher/FFOS/actions/runs/44228146764) and one successful [FF-Spatial cloud GIS run](https://github.com/Motherpher/FF-Spatial/actions/runs/43789803086), while noting their separate scopes.

**Review / audit:** confirm immutable source URLs and commit pins → inspect historical PR descriptions/diffs and Actions job/artifact metadata → validate provider access/rights and negative tests → identify missing Mac/non-GitHub evidence → add dated, append-only correction with exact run reference. A previous status is *never silently overwritten* by a later run.

**DevOps/implementation:** keep programme capped at **WP01 API & Data**, **WP02 Spatial & Persistence**, **WP03 End-to-End Acceptance & Handover**. Historical FF-Spatial sourcing tasks and other domain work packages stay in their own preexisting registers; they do not increase the cap for this project.

## Evidence and confidentiality

- Git holds **versioned safe definitions, documents, methods and evidence references**, not credentials or an unlimited raw data archive.
- Live run success is not necessarily schema/rights/semantic/final-output acceptance.
- Personal ChatGPT context extraction is **not a full chat export**. Without the exported source transcripts, do not label this corpus exhaustive.
- Mac Bruno `Development` environment, prior untracked files, local R/QGIS projects and private reports still require secret-safe source reconciliation.
- Google Drive publication is separate from immutable storage; no overwrite/delete permission is implied.
- CDX 1.0 / Pius / AMA / HARP / HCC remain separately governed.

## Status

The archive branch and CI provide an **initial auditable estate history with traceable sources**. Promotion to `CANONICAL / COMPLETE` needs source-coverage signoff, local/non-GitHub evidence review, full restoration rehearsal and Director approval.

## WP01 safe local Bruno reconciliation

Read [controlled Mac collection reconciliation runbook](BRUNO-LOCAL-RECONCILIATION-RUNBOOK.md) before touching the local collection. The archive branch adds `integrations/bruno/reconcile_collection.py` with offline tests to compare **two independently sanitized OpenCollection trees**. It does not import any original Mac files, expose environment credentials, execute Bruno APIs, or grant permission to sync automatically.

**Current gate:** GitHub code and offline tests verified, but a vetted copy of the real local collection and Director-reviewed discrepancy ledger are pending. Archive is not complete until those external gates pass.

## Subsequent primary runtime evidence — 2026-12-01

The earlier `2026-11-20` historical reconstruction is preserved as an original snapshot. A newer **quantitative one-run integration** is independently evidenced in [FF-Spatial live run #46554707914](https://github.com/Motherpher/FF-Spatial/actions/runs/46554707914), [FF-Spatial PR #54](https://github.com/Motherpher/FF-Spatial/pull/54) and [FFOS WP03 audit PR #133](https://github.com/Motherpher/FFOS/pull/133).

- Kolada 2017 population `N01951` in Uppsala (`0380`) **219914**; both API requests matched the HTTP request/pagination shapes of the FFOS Bruno Central API Ledger.
- R `sf` created one EPSG:3006 GeoPackage polygon using 2017 geoBoundaries SWE ADM2; independent numeric and geometry readback verified. Derived SHA256: `c086d2f0de2944964b0050768ee3eb00bdf982d3e19967a6f48e1fd731482f7e`.
- GH Actions artifact `ffspatial-population-46554707914` was produced and downloaded/inspected.
- **Critical scope boundary:** this was a direct public API execution, **not** Bruno CLI or FFOS orchestrator activation; geographic join used an exact name, not an authoritative municipality-code crosswalk; Drive publishing was skipped and GitHub artifact is 14-day temporary storage. WP03 **production acceptance remains HOLD**.

This dated addition supersedes stale pre-pilot *component-runtime* statements only; it does not declare the entire archive restored, accepted or live.
