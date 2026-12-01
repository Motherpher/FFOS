# WP01 — Bruno archive reconciliation handoff (operator runbook)

**State:** READY FOR CONTROLLED LOCAL PREFLIGHT, NOT YET PERFORMED ON THE DIRECTOR'S MAC.  
**Programme:** WP01 of exactly three.  
**Canonical versioned collection:** `Motherpher/FFOS/integrations/bruno/central-api-ledger/`.  
**Original local collection:** `/Users/linusfast/Documents/bruno/Central API Ledger` — preserved untouched.

## What this solves

Historical source audit already demonstrates that the local Bruno screenshot (18 requests, selected `Development` environment) and FFOS versioned OpenCollection are not independently proven to be identical. Their folder names are not a safe proxy for the exact saved definitions. Before import, overwrite, Git binding or API execution, compare safe copies under an auditable decision.

This runbook compares **non-secret, manually vetted definitions** only. The tool does not copy files from the original Mac folder, parse secret environments or execute an API. It does not claim that a file missing from the GitHub copy should automatically be added.

## Preconditions / approvals

1. Ensure local Bruno and FFOS Git checkouts are not running automated syncs that may mutate the collection. Do not initialize Git in the original collection solely for this task.
2. Keep the existing collection as-is. Make a separate private, offline backup in an owner-controlled location outside the repository. Treat backup as confidential until reviewed.
3. Identify the FFOS branch/tag/commit SHA against which to compare; record its exact full 40-character SHA in the local operator report.
4. Create an **empty independent directory** for `SANITIZED_EXPORT` outside `Central API Ledger` and the FFOS checkout. Manually copy only vetted `opencollection.yml`, `folder.yml`, and safe API request `.yml` definitions, preserving relative paths. Do not copy entire directories indiscriminately.
5. Inspect contents locally first. Exclude all `Development` files, `environments/`, `.env*`, key stores, cookies, tokens, credentials, raw responses, historical logs, profiles, certificates, user records, and provider payloads. A secret/reference-looking field needs manual review even if an automated checker passes.

**Important:** The offline scanner can miss secrets in nonstandard encodings or nested structures. It is an additional guard, not a credential-safety guarantee. The file names and SHA hashes may themselves reveal metadata: do not publish them before review.

## Commands — after manually preparing a sanitised export

From a trusted FFOS checkout at the correct reviewed branch:

```bash
cd /path/to/FFOS
python3 integrations/bruno/validate_collection.py
python3 integrations/bruno/archive_inventory.py --output /tmp/ffos-bruno-approved-inventory.json
python3 -m unittest integrations/bruno/test_archive_inventory.py integrations/bruno/test_reconcile_collection.py -v

python3 integrations/bruno/reconcile_collection.py \
  --reference integrations/bruno/central-api-ledger \
  --candidate /path/to/PRIVATE_SANITIZED_EXPORT \
  --output /path/to/PRIVATE_LOCAL_RECONCILIATION.json
```

The `--candidate` must **not** be the live Bruno original or an unscreened folder copy. The `PRIVATE_LOCAL_RECONCILIATION.json` report remains local until independently reviewed. A result containing `MATCH` applies only to admitted definitions in the two inspected trees; it does not prove `Development` secrets, API entitlement, provider requests, or the real desktop state match.

**CLI exit codes:** `0` = admitted definitions identical; `1` = differences requiring review; `2` = invalid/unsafe input or other error. A difference is not a failure of the original project: it identifies work that needs classification.

## Operator reconciliation ledger

For each path listed as `reference_only`, `candidate_only`, or `modified`, record:

| Field | Required information |
| --- | --- |
| `request_id` | Stable, non-secret path/operation ID |
| `historical_source` | Local-only / versioned / both; exact observed timestamp |
| `change_class` | Intended development, outdated, duplicate, unsafe, or unknown |
| `source_status` | Confirmed / inferred / unverified |
| `decision` | Keep original, promote reviewed definition, defer, or reject |
| `reason` | Why, related ticket/PR and owner approval |
| `validation` | Static QA and, separately, any actual provider test/receipt |
| `rollback` | Reference commit/backup ID without exposing backup contents |

No unreviewed content or environment is merged. Promote selected safe definitions via **new PR**, not uncontrolled automatic sync. Maintain existing history unchanged.

## Acceptance checks

- Original local Bruno collection untouched and backup confirmed (private).
- Approved sanitized comparison covers the expected request/folder set, with every difference resolved or explicitly deferred.
- Credential exposure prevention reviewed by operator, not only regex.
- Fresh checkout restores Bruno OpenCollection structure, `Development` template (not secrets), and offline tests.
- Provider connection identity/access tests remain separate; no claim that a saved collection implies operational API access.
- Director explicitly reviews the reconciliation ledger and acceptance state.

## Current hold

No tool in this ChatGPT session can read the original Mac folder or its private Bruno `Development` environment. **Local source comparison is pending operator-controlled execution**. This document and comparator are safe preparatory implementation, not an actual migration or final WP01 acceptance.
