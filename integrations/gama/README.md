# GAMA candidate dispatch (WP03)
This is a non-consequential, synthetic-only integration candidate. FFOS owns transport and reconciliation; GAMA owns the model; the consumer owns domain state. The candidate capability descriptor is not central Estate admission. GAMA WP02 remains a development revision; the exact successfully tested public commit is pinned, not main or latest.

## Execution and controls
The workflow reads the public pinned source into an isolated runner; it executes the local adapter with a pinned container, verifies process completion, result state and artifact checksums, and produces a candidate FFOS receipt. No cross-repository workflow POST, token provisioning, publication or database writes. A remote dispatch request always HOLDs, including policy unavailable, revocation, missing admission or missing mandate; even caller-asserted approval cannot enable execution. No CDX ALLOW or SPETL event is fabricated. Existing FFOS CDX enforcement points do not certify this new route. For future live dispatch, require independently resolved admission, authority/mandate, current revocation, pinned policy evaluation, SPETL evidence, exact target receipt, idempotency and approved durable evidence custody. The current development receipt is not a production Dispatch object or an approval.

ProjectHub may hold a REFERENCE or DERIVED link after governed adoption; no canonical ProjectHub state is written here. Domain adapters consume the review-only receipt and verify hashes; no automatic result adoption. CI artifacts expire; durable store not bound. Rollback: discard this branch, or revert reviewed integration changes; do not mutate source scenario or historical evidence.

Authority: docs/specifications/DISPATCH.md, docs/specifications/PROJECTHUB-CONTRACT-v0.4.md, CDX-RUNTIME-001. WP01 FFOS admission #131 remains open; source-owner review needed.

## Shared capability reference (2026-12-01)

[ GAMA_SIMULATION — capability and Estate interfaces ](https://github.com/Hybrismannen/Gama/blob/4ba0843f8b0c0b5d0c5b0b30e87bdba738dd5077/docs/estate-capability.md) is the GAMA-owned explanatory reference, pinned for review. Documentation PR: [GAMA #5](https://github.com/Hybrismannen/Gama/pull/5). FFOS retains transport, work state and reconciliation; the reference explains GAMA's computational role, not admission. The existing pinned executable source and HOLD controls remain unchanged.
