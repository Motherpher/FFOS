import Link from "next/link";

/**
 * Director front door: a truthful, non-mutating navigation layer.
 * No operational totals are shown until a live and authorised source exists.
 * Source references are navigation pointers, never approval or provider receipts.
 */
const tasks = [
  {
    label: "Work",
    question: "What am I working on?",
    detail: "Find the owning work package, next step and source evidence.",
    href: "https://github.com/Motherpher/FFOS/issues",
    action: "Open FFOS work",
    helpHref: "https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md#4-operating-a-governed-work-package",
  },
  {
    label: "Decisions",
    question: "What needs my decision?",
    detail: "Inspect the actual request and authority before recording a decision in its source.",
    href: "https://github.com/orgs/Motherpher/projects/2",
    action: "Open decision queue",
    helpHref: "https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance",
  },
  {
    label: "Risks",
    question: "What is blocked?",
    detail: "Follow a blocker to the responsible source owner and the evidence still required.",
    href: "https://github.com/Hybrismannen/Conductellence-/issues/7",
    action: "Inspect CDX runtime hold",
    helpHref: "https://github.com/Motherpher/FFOS/issues",
  },
  {
    label: "Systems",
    question: "What can I use now?",
    detail: "Distinguish source code, internal baselines, deployed services and reserved integrations.",
    href: "/projecthub",
    action: "Inspect ProjectHub status",
    helpHref: "https://github.com/Motherpher/FFOS/blob/main/apps/web/README.md",
  },
  {
    label: "Evidence",
    question: "What has actually been verified?",
    detail: "Find the source revision, test or provider receipt and decision before declaring completion.",
    href: "https://github.com/Motherpher/FFOS/pulls",
    action: "Review source evidence",
    helpHref: "https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md#7-governance-evidence-and-acceptance",
  },
] as const;

export default function DirectorHomePage() {
  return (
    <>
      <header className="topbar">
        <div>
          <p className="eyebrow">FFOS / DIRECTOR EXPERIENCE</p>
          <h1>What do you need to do?</h1>
          <p className="directorLead">Start with your work and decisions. Open the source only when you need the underlying detail.</p>
        </div>
        <span className="runtime">SOURCE-LINKED / NO LIVE QUEUE</span>
      </header>

      <section className="directorNotice" aria-labelledby="source-explainer">
        <h2 id="source-explainer">This is a navigation workspace, not a live operational dashboard.</h2>
        <p>These links open existing sources and currently staged app views. Counts, approval controls and provider effects are deliberately absent until their authoritative runtime bindings are verified. The GitHub Estate Portfolio may require your separate GitHub permissions.</p>
      </section>

      <section aria-labelledby="attention-title">
        <div className="directorSectionHead">
          <div>
            <p className="eyebrow">YOUR NEXT STEP</p>
            <h2 id="attention-title">Choose what you need</h2>
          </div>
          <Link className="directorQuietLink" href="https://github.com/orgs/Motherpher/projects/2">Estate overview (GitHub)</Link>
        </div>

        <div className="directorCardGrid">
          {tasks.map((task, index) => (
            <article key={task.label} className="directorTask">
              <div className="directorTaskHeading"><span className="directorIndex">{String(index + 1).padStart(2, "0")}</span><span className="directorTaskName">{task.label}</span></div>
              <h3>{task.question}</h3>
              <p>{task.detail}</p>
              <div className="directorActions">
                <Link className="directorActionLink" href={task.href}>{task.action}</Link>
                <Link className="directorHelpLink" href={task.helpHref}>How it works</Link>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section aria-labelledby="source-status-title" className="directorStateSection">
        <div className="directorSectionHead">
          <div><p className="eyebrow">KNOW THE BOUNDARIES</p><h2 id="source-status-title">What is currently supported?</h2></div>
          <Link className="directorQuietLink" href="https://github.com/Motherpher/FFOS/blob/main/docs/operator/README.md">Operator manual</Link>
        </div>
        <div className="directorStatusGrid">
          <article className="directorStatus"><span className="directorStateTag">SOURCE WORK</span><h3>GitHub Issues &amp; PRs</h3><p>Work records and review surfaces where your account has access. A closed issue is not a Director approval.</p><Link href="https://github.com/Motherpher/FFOS/issues">View source work</Link></article>
          <article className="directorStatus"><span className="directorStateTag">PLANNING PROJECTION</span><h3>Estate Portfolio</h3><p>Work planning and decision visibility. Status changes do not replace source-recorded authority.</p><Link href="https://github.com/orgs/Motherpher/projects/2">View portfolio</Link></article>
          <article className="directorStatus"><span className="directorStateTag directorStateHold">APP RUNTIME NOT DEPLOYED</span><h3>Native ProjectHub</h3><p>Internal accepted software baseline, with a separate production-admission process. Not a general live project console.</p><Link href="https://github.com/Motherpher/FFOS/issues/102">Review production requirements</Link></article>
          <article className="directorStatus"><span className="directorStateTag directorStateHold">RESERVED</span><h3>Pius integration</h3><p>Its FFOS room is reserved. No Pius runtime command is exposed here.</p><Link href="https://github.com/Motherpher/FFOS/blob/main/README.md">Read the boundary</Link></article>
        </div>
      </section>

      <details className="directorDetails">
        <summary>Need the complete FFOS architecture or technical controls?</summary>
        <p>The existing operator manual, canonical object model and system sources remain authoritative. This interface presents the information without duplicating those controls.</p>
        <ul>
          <li><Link href="https://github.com/Motherpher/FFOS/blob/main/docs/operator/FFOS-OPERATOR-MANUAL-v1.0.md">Operator manual</Link></li>
          <li><Link href="https://github.com/Motherpher/FFOS/blob/main/docs/specifications/OBJECT-MODEL.md">FFOS object model</Link></li>
          <li><Link href="https://github.com/Motherpher/FFOS/blob/main/docs/architecture/FFOS-ESTATE-AUTHORITY-TOPOLOGY.md">Authority topology</Link></li>
          <li><Link href="/counter">Historical dispatch counter demonstration (mock data)</Link></li>
        </ul>
      </details>
    </>
  );
}
