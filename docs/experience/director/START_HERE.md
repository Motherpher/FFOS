# FFOS — Director Start Here

**You do not need to understand FFOS architecture to find and act on your work.**

FFOS coordinates work, evidence, decisions and domain integrations across Form & Flöde. **Today, start with the source-linked GitHub work**, not an unverified FFOS app screen. The native ProjectHub has an accepted **internal software baseline**, but its application runtime is **not deployed** in the currently inspected source. This guide is an interpretive navigation layer, not a command, production UI, decision register or new governance authority.

**Guide revision:** 2026-12-01 · **Source review:** [UX execution #139](https://github.com/Motherpher/FFOS/issues/139) · **Canonical source:** [FFOS README](../../../README.md) · **Full manual:** [FFOS Operator Manual](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md).

## Choose what you need to do

| I want to… | Go here | What happens next? |
| --- | --- | --- |
| **See the situation** | [Overview — estate portfolio](https://github.com/orgs/Motherpher/projects/2) (permission required) | Scan work and attention; follow item link to the source Issue. Board status is a planning projection |
| **Continue work** | [Work — FFOS Issues](https://github.com/Motherpher/FFOS/issues) · [all estate Projects](https://github.com/orgs/Motherpher/projects/2) | Select owning repo/WP; verify exact task and allowable effect before changing anything |
| **Make a decision** | [Decisions — Director queue](https://github.com/orgs/Motherpher/projects/2) | Open source Issue/PR and governing evidence; record decision in authorised source, **not** by moving a card |
| **Investigate a blocker** | [Risks — FFOS Issues](https://github.com/Motherpher/FFOS/issues) · [CDX runtime boundary](https://github.com/Hybrismannen/Conductellence-/issues/7) | Identify owner, missing evidence, hold and safe next step |
| **Understand what works** | [Systems — capability map](#what-can-i-actually-use) | Separate available GitHub workflows, code/source baselines, deployed services and reserved integrations |
| **Check what has been verified** | [Evidence — current PRs](https://github.com/Motherpher/FFOS/pulls) · [operator evidence guide](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance) | Inspect source revision, tests, independent runtime receipt and Director decision separately |

**Important:** this page has links, not privileged execution buttons. Clicking a Project link may require signed-in permission. If the link cannot be opened, use the relevant repository Issue and note `ACCESS_HOLD`; do not assume there are no active items.

## Six work patterns you can follow immediately

### Overview — where are we?

Open the [Estate Portfolio](https://github.com/orgs/Motherpher/projects/2), choose *Estate Overview* (if that view is available to your role), and open an item in its **owning repository**. Use the Issue's current comments, linked PRs and evidence; the board does not certify anything. For an auditable current example, open [FFOS Director Experience #139](https://github.com/Motherpher/FFOS/issues/139).

### Work — what do I do next?

Start with the Issue or WP you already own. Identify its scope, owner, constraints, original acceptance conditions and latest source state. Follow [Operator Manual §4](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md#4-operating-a-governed-work-package). When a task requires external effects, a provider connection or sensitive data access, **do not substitute GitHub write permissions for the actual mandate**.

### Decisions — what needs me?

The Estate Portfolio's *Director Decisions* is a **queue**; it is not an approval endpoint. Open the source Issue, inspect the precise request, consequence and applicable policy, then record the actual scoped decision in the owning source. A PR merge or Project Status `Done` does **not** act as a Director signature. Example: [WO-002 #48](https://github.com/Motherpher/FFOS/issues/48), with source-recorded pending DG gates.

### Risks — what is blocked and why?

Find the blocker in its owning repository. For example, [CDX runtime binding #7](https://github.com/Hybrismannen/Conductellence-/issues/7) distinguishes repo-level anchor/CI from a verified runtime enforcement. **HOLD** means determine the missing proof and actual source owner; do not activate or self-accept a restricted effect.

### Systems — what can I actually use?

Use the following **dated source-backed examples**, not an uptime dashboard:

| Surface | Presentation category | Source fact and next action |
| --- | --- | --- |
| **FFOS repository, source Issues/PRs** | **Available as GitHub collaboration** where permissions allow | Source material and work decisions live in [FFOS](https://github.com/Motherpher/FFOS) and domain repos |
| **Estate Portfolio** | **Available subject to Project permissions** | GitHub Projects V2 work projection, not constitutional approval or native ProjectHub |
| **FFOS native ProjectHub model** | **Internal source baseline; app not deployed** | [Module release/deploy distinction](../../../modules/projecthub/README.md) · [production effort #102](https://github.com/Motherpher/FFOS/issues/102) |
| **FFOS web shell** | **STAGED** | [web README](../../../apps/web/README.md) proposes routes; no usable production console asserted |
| **Pius in FFOS** | **RESERVED / PENDING** | [FFOS source](../../../README.md) says integration awaits its own approved boundary |
| **MESSI / Household Family** | **Draft / implementation candidate, not production accepted** | [Agent registry](../../../agent-stable/registry.json); no presumed live agent invocation |
| **Cloud Drive** | **Authorization/deployment separately gated** | [Drive source](../../architecture/GOOGLE-DRIVE-CLOUD-STORAGE-v1.md) — a document/adapter is not proof of admitted upload |

**Status wording:** `AVAILABLE` = a known accessible *surface in the stated role*, not blanket feature acceptance; `SOURCE-ONLY` = source/model exists but deployment unverified; `BLOCKED` = known hold; `NOT VERIFIED` = evidence/access missing; `RESERVED` = future integration. These are **reading aids**, not a new lifecycle vocabulary replacing underlying state.

### Evidence — is this really done?

Before declaring any work done, answer four questions:

1. **Source:** which exact object, document, commit or workorder?
2. **Execution:** which test, deployment/response or operator receipt proves the observed behaviour?
3. **Authority:** which role/decision accepted the specific consequence, if required?
4. **Next state:** what can now safely happen, and what remains HOLD or NOT VERIFIED?

If any field is unknown, record that uncertainty. See [Operator Manual §7](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance).

## A case in 90 seconds — internal baseline vs live application

You see **ProjectHub: RELEASED_INTERNAL_BASELINE**. Does that mean you can open a live project application?

**No.** Open [ProjectHub source](../../../modules/projecthub/README.md). It distinguishes an accepted source baseline, a private restricted database role and the **not-deployed application runtime**. Open [production process #102](https://github.com/Motherpher/FFOS/issues/102) for prerequisites. Until a real authenticated UI endpoint and separate authority are independently verified, work remains in source/normal approved provider processes. Do **not** offer an active Create Project or Approve External Effect button.

## When you need the full technical understanding

- [Full operator manual](../../operator/FFOS-OPERATOR-MANUAL-v1.0.md) — workobject sequence, evidence, dispatch, troubleshooting.
- [FFOS object model](../../specifications/OBJECT-MODEL.md) — programme → project → mission → WP → run → dispatch → output → decision → next state.
- [FFOS architecture](../../architecture/ARCHITECTURE.md) and [authority topology](../../architecture/FFOS-ESTATE-AUTHORITY-TOPOLOGY.md).
- [ProjectHub UX control room design](../../specifications/PROJECTHUB-UX-CONTROL-ROOM-v0.1.md) — **design specification, not a deployed page**.
- [UX task and source map](WP-UX01-ROLE-TASK-MAP-v1.0.md) · [Prototype specification](WP-UX02-INTERACTION-DESIGN-v1.0.md) · [Verification record](WP-UX03-VERIFICATION-v1.0.md).

**If this guide conflicts with the owning source, the owning source prevails.** Report mismatches in [FFOS Issues](https://github.com/Motherpher/FFOS/issues), with source revision and actual observation. Nothing on this page issues or bypasses approval.
