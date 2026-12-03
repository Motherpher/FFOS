# FFOS Web Application — Source Status and Director Experience

**Application deployment:** NOT INDEPENDENTLY VERIFIED AS LIVE.  
**Director Experience WP-UX02:** task-first source implementation staged in [PR #141](https://github.com/Motherpher/FFOS/pull/141), no production release implied.

## What the UI source now provides

The protected root route `/` is a **Director front door**, asking what the user needs to do, with direct source-linked access to:

- **Work** — source-owned FFOS issues and bounded work packages.
- **Decisions** — GitHub Estate Portfolio planning queue; decisions remain in authorised source records.
- **Risks** — source-owned blocker and missing-evidence cases.
- **Systems** — runtime/source status, including native ProjectHub and reserved Pius.
- **Evidence** — PRs, tests, receipts and governing source documents.

**Overview** is the default front door itself. The UI shows **no invented live counters**, and has no direct approval, dispatch, agent or provider-effect actions. The existing `/counter` route preserves the old metrics example with prominent **MOCK DATA** warnings; it must never be treated as operational.

### Navigation and permissions

The sidebar now prioritises Director questions instead of technical rooms. External links lead to GitHub source records and the private Motherpher Estate Portfolio, where the normal GitHub authorisation still applies. FFOS middleware remains unchanged; a valid session is required for protected routes. The interface does not claim that a GitHub session is a CDX/domain decision mandate.

### ProjectHub is not the GitHub Estate Portfolio

- `/projecthub` presents the native **internal source baseline** with strict backend runtime checks; it is not publicly accepted/deployed as an operational app.
- GitHub Projects V2 is a **planning projection**, not a substitute for ProjectHub data, Director acceptance or policy enforcement.
- The Pius FFOS room remains reserved; no callable Pius runtime is added through UX02.

## Read the source-linked user guide

- [Director Start Here](../../docs/experience/director/START_HERE.md)
- [UX02 interaction design](../../docs/experience/director/WP-UX02-INTERACTION-DESIGN-v1.0.md)
- [Original and source-level verification](../../docs/experience/director/WP-UX03-VERIFICATION-v1.0.md)
- [FFOS operator manual](../../docs/operator/README.md)

## Development

The package is Next.js 15 using the workspace's established build scripts. A source change or local successful build does not prove a deployed web session. Prior to an authorised release, check the exact branch/build, authentication/permissions, keyboard and mobile usage, source-link freshness, approved runtime controls and explicit Director acceptance. Do not enable provider writes to pass a UX test.

**Historical route plan (not all routes verified):** Counter, Work, FFC, Conductellence, UDL, Pius, Knowledge and System were proposed earlier. The new user-oriented sidebar does not claim those individual routes are all implemented.
