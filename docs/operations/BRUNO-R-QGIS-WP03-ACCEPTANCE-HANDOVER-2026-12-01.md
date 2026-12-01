# WP03 — Cross-system integration acceptance and operator handover

**Date:** 2026-12-01  
**Scope:** final programme work package **WP03** of exactly three: WP01 API & Data, WP02 Spatial Execution & Persistence, WP03 End-to-End Acceptance & Handover. Existing FF-Spatial SRC-WP00–39 and other existing repo WPs are not additional programme WPs.  
**Status:** IMPLEMENTATION OF AUDIT/HANDOVER GATE IN REVIEW; **END-TO-END RELEASE ON HOLD**.  
**Coordinator:** FFOS. Source of spatial data: FF-Spatial. FFC is method/semantic authority. Human Director remains the release/permission authority. HARP, HCC, CDX/AMA constraints remain as independently applicable.

## 1. Goal and definition of done

A *single* real, rights-cleared, attributable analytical work order must move across:
`Director-approved work order → approved Bruno/API contract → provider ingestion → reproducible R transformation → compatible FF-Spatial geographic data/derived GeoPackage → independent GIS verification → authorised durable persistence/readback → FFOS terminal receipt → separate human Director release`.

A collection of separately successful runs is **not** an accepted end-to-end run. Each stage must carry the same `run_id`, pinned full source commits and artifact SHA-256, independently reviewed source rights and timestamps, geographic level/vintage and observation period. An HTTP 200, synthetic test, GitHub workflow success, Drive object ID or merge cannot substitute for end-to-end semantic acceptance.

### Select the actual analytical case

**Preferred case (not yet sourced or authorised):** a specific **municipality-level** indicator for Uppsala (`0380`) with a chosen **real observation year**, explicitly identified KPI, provider and licence, paired with a municipality geographic boundary of a compatible vintage. The current example manifest uses `2025` as a *test placeholder*, **not as an assertion that a 2025 indicator or municipality boundary exists**. It must be replaced with real rights-cleared data and verified vintage before any acceptance run.

**Reject false substitute:** historical 21-feature SWE ADM1/county geography cannot establish a municipality- or DeSO-level statistical join. The two successful historical cloud workflows are *different* pipelines and lack a shared run ID, source/grain and artifact lineage.

## 2. Current primary evidence (inspected 1 December)

| Primary source | Confirmed evidence | WP03 boundary |
| --- | --- | --- |
| [FFOS Kolada cloud run 44228146764](https://github.com/Motherpher/FFOS/actions/runs/44228146764) | 2026-11-18: `lookup` and `drive-publish` jobs and live Kolada provider step succeeded; private evidence artifacts advertised | API/Drive *component*, not R/spatial or this run |
| [FF-Spatial headless GIS run 43789803086](https://github.com/Motherpher/FF-Spatial/actions/runs/43789803086) | 2026-11-16: geoBoundaries SWE ADM1 reprojection and GitHub artifact job succeeded; Drive step skipped | spatial *component*, not municipal indicator join |
| [FFOS Bruno runner PR #52](https://github.com/Motherpher/FFOS/pull/52) | OPEN, hash-pinned local runner; historical user-reported Mac pilot | cannot claim admitted integrated producer runtime |
| [FF-Spatial R PR #40](https://github.com/Motherpher/FF-Spatial/pull/40) | OPEN R pipeline candidate with historical local smoke and GPKG proof | no same-run R transformation |
| [FF-Spatial QGIS PR #41](https://github.com/Motherpher/FF-Spatial/pull/41) | OPEN; dependent on R #40 | typed job generator, no live terminal QGIS readback |
| [FF-Spatial WP02 PR #53](https://github.com/Motherpher/FF-Spatial/pull/53) | OPEN; new cloud structural/re-verification gate, CI successful on PR branch | no authorised live post-change cloud run / FF-Spatial Drive readback |
| [FFOS archive PR #126](https://github.com/Motherpher/FFOS/pull/126) | OPEN; safe Bruno reconciliation scripts, archive docs, CI | actual Mac Bruno Development still not independently reconciled |
| [FFOS recovery PR #122](https://github.com/Motherpher/FFOS/pull/122) / [FF-Spatial #50](https://github.com/Motherpher/FF-Spatial/pull/50) | OPEN, three-WP plan candidates | planning records, not Director release |

These are snapshot labels. Verify current PR and Actions state before promotion; later evidence may supersede them without erasing history.

## 3. Implemented machine evidence gate

**Code:** `integrations/acceptance/wp03_e2e_gate.py` (Python standard library; no provider/network/auth calls).  
**Tests:** `integrations/acceptance/test_wp03_e2e_gate.py` and `.github/workflows/wp03-e2e-contract.yml`.  
**Current evidence:** `integrations/acceptance/examples/wp03-evidence-current.json`, with seven pending stage records and links to the two unrelated prior cloud runs.

The validator requires these **seven** stages, as linked independent receipts: `director_work_order`, `bruno_contract`, `provider_ingestion`, `r_transformation`, `spatial_verification`, `persistent_storage`, `ffos_terminal_receipt`. It checks correlation run ID, commit and asset SHA-256 shapes, common geography and observation period, source rights review, independent readback, compatible spatial grain, EPSG:3006, a proven join, storage object version and readback hash, HARP, AMA/HCC/CDX, privacy/security and Director decision.

**Important:** The machine checks claims **offline**; it cannot independently authenticate the URLs, signed human approval, provider rights, actual geographic data or runtime effects. Its only non-HOLD state is **`MANUAL_INDEPENDENT_REVIEW_REQUIRED`**, never `ACCEPTED`. A self-reported, syntactically complete manifest still demands independent human validation.

### Audit commands (no credentials)

```bash
cd /path/to/FFOS
python3 -m unittest integrations/acceptance/test_wp03_e2e_gate.py -v

python3 integrations/acceptance/wp03_e2e_gate.py \
  --manifest integrations/acceptance/examples/wp03-evidence-current.json \
  --output /tmp/wp03-review-result.json
```

**Expected for the actual recorded current manifest:** exit code **2** and `decision=HOLD`. This is a **successful negative acceptance test**, not a failed build. Exit 0 means only that the supplied manifest's structured claims are coherent enough for human review; exit 3 means invalid/unsafe input. No command performs network calls or external writes. It refuses to overwrite an existing report.

Do not submit secrets, private API response bodies, personal records or unreviewed content as evidence manifests. Store private run receipts in approved restricted storage and put non-secret immutable identifiers and exact source references in the manifest.

## 4. Live execution protocol — explicitly gated

1. **Director mandate:** lock selected provider, KPI, municipality/DeSO level, observation year, exact geography vintage, result type, rights, limitations, storage destination and cost envelope. Allocate unique `run_id` and work order.
2. **WP01 acceptance:** review FFOS #52 and FF-Spatial #40, reconcile local Bruno definition against source-controlled request hash, verify provider contract, safe credential injection, actual semantics and R importer. The run must produce verified data with stable geographic keys and observation period.
3. **WP02 acceptance:** review FF-Spatial #41/#53, execute an independently verified real GIS output at *the same geographic grain*. A headless GDAL path is permitted where a QGIS GUI is not necessary; if QGIS Desktop is required, use approved local bridge with `qgis_live_readback` receipt. Record source rights and complete coverage/joins. Avoid historical 2009 ADM1 substitution.
4. **Persistence acceptance:** only under existing approved create-only environment/policy, publish the *same* verified GIS artifact to approved durable storage and **read back** bytes, SHA-256, Drive/file IDs, version and parent/root identity; preserve data residency/retention/access rules. GitHub Actions' 14-day artifacts alone do not satisfy durability.
5. **Terminal validation:** FFOS writes an independently correlated terminal receipt for the same `run_id`. Verify all source and method versions, coverage, quantitative result, geography, join semantics and errors.
6. **Independent review:** reproduce the complete run from a fresh checkout with pinned versions, non-secret environment template and separately provisioned credentials. Use the machine validator. Reviewer must inspect real receipts against actual provider/GitHub/Drive artifacts; false/partial success remains HOLD.
7. **HARP / HCC / AMA / CDX and Director acceptance:** apply current authoritative governance, record applicability, rights/privacy and distinct human release decision with exact source. No automatic release from passing CI or a model conclusion.
8. **Handover:** update programme status, provenance graph, source registry, versioned dataset catalog and operator guide. Maintain immutable snapshots of previous failures and superseding corrections.

**The above is a controlled runbook, not evidence that these eight operations occurred.**

## 5. Failure and recovery

| Failure | System response | Recovery evidence |
| --- | --- | --- |
| Incomplete upstream Bruno/API or R connection | HOLD WP03, leave WP01 gate open | original request and reporter/transform receipt, source review |
| Incompatible geographic grain/vintage | REJECT without creating spatial join | corrected source version, stable crosswalk and coverage QA |
| Missing/tampered hash or terminal receipt | HOLD and quarantine output from release | source and output hashes independently recomputed |
| FF-Spatial cloud job SUCCESS but artifact failed readback | HOLD | downloaded actual GPKG, layer/CRS/count/identity verification |
| Drive disabled/failed/no versioned object | HOLD | approved publication and independent version/hash readback |
| Missing rights/privacy/Director authority | HOLD; no publication or provider writes | explicit human policy and authorisation record |
| Expired GitHub Actions artifact | HOLD if not independently archived | restored object with verified provenance and checksums |
| Unknown runtime change/failed re-run | Preserve last accepted state, no automatic overwrite | recovery PR, cause, corrective test, fresh run ID |

A failed gate stays within the existing WP01, WP02 or WP03 — no fourth work package.

## 6. Handover checklist

- [x] Historical component runs identified, with exact links and non-equivalence documented.
- [x] FFOS WP03 evidence coherence validator and negative tests staged.
- [x] A current **HOLD** evidence manifest authored with per-stage gaps.
- [ ] WP01 reviewed/merged or otherwise authorised with live same-run provider→R receipts.
- [ ] WP02 reviewed and live same-grain R→GIS receipt and persistence readback.
- [ ] Exact one-run integrated work order and cross-system receipt chain.
- [ ] Signed or independently confirmable Director approval and rights/source validations.
- [ ] Fresh-checkout reproduction; actual source and data artifacts reopened.
- [ ] Complete cross-app archive reconciliation, including Mac Bruno source.
- [ ] Final terminal report, decision and repository release/change record.

**Release decision: HOLD (as of 2026-12-01).** This is an explicit governance-safe outcome, not a false claim of production acceptance.
