# WP17 Director J2 decision packet — K02 / K03

**Status:** `OPEN_J2_DIRECTOR` for both requirements. **Authority:** Director, not implementation agent. **Purpose:** source-grounded alternatives; no choice is made by this document.

## Source lineage

- Canonical FIN-01 register: `docs/roadmap/AMA-REQUIREMENTS-DECISION-REGISTER.json`, IDs **K02** and **K03**, both `SOURCE_REVIEW_REQUIRED`, `PROPOSED_PENDING_INDEPENDENT_HUMAN_ACCEPTANCE`, `test_state=PLAN_ONLY_NOT_EXECUTED`.
- Canonical granular source: `docs/research/AMA-SOURCE-ROUND-GRANULAR-REQUIREMENTS-2026-10-29.md`, lines 143–144 under **K. Interoperability and adapters (X/O)**.
- Both requirements are optional protocol interfaces, not the AMA internal registry and not permission to build/activate a concrete agent.

## K02 — MCP optional endpoint

**Canonical statement:** MCP optional tool/resource/prompt endpoint; if implemented against revision `2026-07-28`, supports stateless core, per-request version/capabilities, explicit state handles, typed tool schemas and transport authorization. Tasks as separately negotiated extension.

**External primary-source check (2026-12-01):**

- Official MCP `2026-07-28` final release: https://blog.modelcontextprotocol.io/posts/2026-07-28/ (published 2026-07-28). Confirms stateless core, per-request revision and extension separation.
- Official Tasks extension schema: https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks (independently negotiated, task handles, `tasks/get`/`tasks/update`/`tasks/cancel`).

**Director decision alternatives:**

- **K02-A:** Adopt optional **MCP `2026-07-28` interface contract** for AMA v1.0; require versioned negotiation, stateless lifecycle, explicit state ownership, per-request auth checks, transport/tool schemas, and Tasks OFF until separately admitted. Scope is *architecture interface*, not a deployed server.
- **K02-B:** Keep external MCP integration non-normative/optional in AMA v1.0 and issue a separately versioned interoperability contract later; the generic adapter boundary stays mandatory CORE.
- **K02-C:** Reject both pending another primary-source and backward-compatibility review.

**Evidence needed before any adoption:** pinned exact normative spec sections, compatibility with existing older-version clients, OAuth/auth decision scope, negative request/replay/version tests, Tasks extension absent/negotiated behavior and source-based independent acceptance.

**Director record:** `UNDECIDED`; implementer may prepare interfaces and tests but MUST NOT choose A/B/C.

## K03 — A2A optional external interoperability

**Canonical statement:** A2A optional externally discoverable agent API, Agent Card, task/multimodal negotiation, authentication, streaming and cancellation; **not** the internal AMA registry.

**External primary-source check (2026-12-01):**

- Official published A2A v1.0.1 specification: https://a2a-protocol.org/v1.0.1/specification/
- Official Agent Card contract: https://a2a-protocol.org/latest/specification/agent-card/ — includes public `.well-known/agent-card.json`, protocolVersion and auth securitySchemes.
- This is a changing external specification; exact pin and signed Agent Card optionality require independent normative verification rather than assumption from a secondary summary.

**Director decision alternatives:**

- **K03-A:** Adopt a pinned **A2A v1.0.1 optional external interface profile** in AMA v1.0, with Agent Card, explicit security scope, streaming and cancellation tests, version negotiation and fail-closed missing-card behavior. No internal registry equivalence.
- **K03-B:** Retain only a generic non-authorizing A2A adapter slot in AMA v1.0; defer pinned external profile to a separately governed release.
- **K03-C:** Hold external A2A until exact source/version, security and Agent Card signing optionality are independently checked.

**Evidence needed before adoption:** pinned spec, canonical Agent Card shape, auth scheme verification, external discovery policy, negative streaming/cancellation tests, external visibility boundary and compat review.

**Director record:** `UNDECIDED`; implementer may prepare interfaces and tests but MUST NOT choose A/B/C.

## Acceptance workflow

1. Independent source reviewer validates exact final spec text and applicable normative clauses for both requirements.
2. Director records each decision **K02** and **K03** with chosen alternative, rationale, risk, source URI/version and acceptance date.
3. WP16 applies only the authorised implementation/contract and executes negative/compatibility tests against exact RC SHA.
4. WP17 independent Verifier attests source concordance; only then FIN-01 K02/K03 evidence may advance.
5. No PR merge, AMA release or agent construction while either J2 remains open.

**Implementation status:** PREPARATION ONLY. **Director acceptance:** NOT GIVEN. **Agent authorization:** NONE.
