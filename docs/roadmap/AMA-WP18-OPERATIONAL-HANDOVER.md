# AMA operational handover — WP18 candidate to v1.0.0

**Source:** WP18 #140; FIN-02 #38; implementation PR #34. **Status:** candidate operational distribution only; release HOLD.

## What is already executable

The portable AMA architecture has a deterministic source archive builder, digest verification, isolated temporary-directory schema smoke check, M0–M7 blueprint construction tests, CORE and OPTIONAL module candidate tests, FIN-01 audit, and a fail-closed release preflight. There is **no instantiated agent, authorized tool, production runtime, or live credential** in this distribution.

### Candidate distribution — from the FFOS repository root

```bash
python -m pip install -r packages/agent-model/conformance/requirements.txt
python packages/agent-model/conformance/ama_wp18_package.py \
  --output /tmp/ama-portable-0.2.0-candidate.zip \
  --report /tmp/ama-package-report.json
python packages/agent-model/conformance/ama_wp18_package.py \
  --verify /tmp/ama-portable-0.2.0-candidate.zip
python packages/agent-model/conformance/ama_wp18_smoke.py \
  --archive /tmp/ama-portable-0.2.0-candidate.zip
python packages/agent-model/conformance/ama_blueprint_reference.py \
  --output-dir /tmp/ama-synthetic-blueprints
```

The smoke extracts the archive into a fresh temporary directory, validates the portable JSON schemas, checks the M0–M7 milestone inventory and 32-module coverage and rejects attempted deployment authority. The synthetic blueprints may be validated; they may **not** be registered or activated.

### Release readiness — always output evidence, never self-approve

```bash
HEAD_SHA="$(git rev-parse HEAD)"
python packages/agent-model/conformance/ama_wp18_release_preflight.py \
  --source-head "$HEAD_SHA" \
  --output /tmp/ama-wp18-release-HOLD.json
python packages/agent-model/conformance/ama_wp_terminal_gate.py \
  --source-head "$HEAD_SHA" \
  --output /tmp/ama-wp18-independent-acceptance-HOLD.json
```

These reports are non-authorizing. Both may exit successfully when the report correctly says **HOLD**. Check the JSON `status` and `release_blockers`, not only the shell exit code. This is intentional and prevents a green CI job being confused with Director acceptance.

## Automated CI evidence

- `.github/workflows/ama-conformance.yml` — baseline Python, Node and PostgreSQL conformance.
- `.github/workflows/ama-wp16-wp17-parallel.yml` — four parallel WP16/WP17 evidence lanes.
- `.github/workflows/ama-wp18-finalization.yml` — four parallel WP18 module, distribution, HARP and release-gate lanes.
- Exact-head WP18 initial run: https://github.com/Motherpher/FFOS/actions/runs/46649678859
- Evidence archive URLs registered in issue #140 and FIN-02 #38.

## Distinguish template readiness from agent operational readiness

The architecture template `v1.0.0` may be distributed only after source, contract, provenance and external-governance acceptance. A concrete agent later needs its own mandate, independent policy authorization, credentials, runtime execution boundary, host evidence custody and separate activation gate. For the FF-owned internal estate, F8/CDX is compulsory; external consumers may detach that binding only with their own explicit host governance. AMA template readiness never grants effects.

## Remaining work to achieve actual v1.0.0

1. Close all six evidence dimensions for each of the 32 canonical modules with real contract/test/host evidence and independent verifier receipts.
2. Close all remaining FIN-01 source/test gaps. Every J2 source question must receive an external Director record; particularly MCP K02 and A2A K03.
3. Build and freeze an immutable RC SHA, complete exact-head CI and security/compatibility, verify provenance independently.
4. Obtain independent Verifier technical acceptance and explicit Director acceptance of the same RC SHA.
5. Update distribution version from `0.2.0-candidate` to `1.0.0` **only once gates are met**, then rerun full verification on that final source.
6. Merge the protected PR, create and verify Git tag `v1.0.0`, publish release artifacts with SHA256 and complete fresh consumer smoke test.
7. Record the public release/tag SHA and rollback/retraction plan; close WP16, WP17, WP18 and FIN-02 only after all hard gates pass.

## Rollback and recovery

Before the first release, a failed candidate must remain on the draft feature branch. Retain the last verified immutable SHA and test artifacts. Do not fast-forward or forge a signed release. After a published release, halt promotion, preserve evidence and trigger the governed rollback/retraction procedure; a fix requires a new patch version and new independent approval.

## Support and change policy

Report bugs with repository, exact commit SHA, failing CI job and artifact digest. Do not reopen legacy B2–B7 as separate WPs; dispatch technical remediation to WP18 while it is open. Proposed API, source, transport, permission or compatibility changes must receive HARP/J0–J2 classification. Only external Director authority can adopt J2 resolutions.

**Current disposition:** `WP18 IN_PROGRESS / AMA V1 RELEASE HOLD`; no agent activated, no tag `v1.0.0` claimed.
