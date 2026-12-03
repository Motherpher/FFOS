import Link from "next/link";

/** Navigation is organised by Director tasks, not technical subsystem names. */
const taskNav = [
  ["Director home", "/"],
  ["Work", "https://github.com/Motherpher/FFOS/issues"],
  ["Decisions", "https://github.com/orgs/Motherpher/projects/2"],
  ["Risks", "https://github.com/Hybrismannen/Conductellence-/issues/7"],
  ["Systems", "/projecthub"],
  ["Evidence", "https://github.com/Motherpher/FFOS/pulls"],
] as const;

export default function ProtectedLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="shell">
      <a className="skipToContent" href="#main-content">Skip to main content</a>
      <aside className="sidebar">
        <div className="brand">
          <div className="brandMark">FF</div>
          <div><strong>FFOS</strong><span>Director workspace · source-linked</span></div>
        </div>

        <div className="directorNavGroup">
          <p className="directorNavLabel">Find your next step</p>
          <nav aria-label="Director tasks">
            {taskNav.map(([label, href], index) => (
              <Link key={label} href={href} className="navItem">
                <span aria-hidden="true">{String(index + 1).padStart(2, "0")}</span>
                {label}
              </Link>
            ))}
          </nav>
        </div>

        <div className="directorNavGroup directorSecondary">
          <p className="directorNavLabel">Deep sources &amp; examples</p>
          <nav aria-label="Technical and demonstration references">
            <Link href="https://github.com/Motherpher/FFOS/blob/main/docs/operator/README.md" className="navItem"><span aria-hidden="true">↗</span>Operator manual</Link>
            <Link href="/counter" className="navItem"><span aria-hidden="true">↳</span>Dispatch demo</Link>
          </nav>
          <p className="directorNavCaveat">Some links open permission-gated GitHub work. This shell does not issue approvals or run domain integrations.</p>
        </div>

        <div className="sideFooter">
          <div className="sideStatus"><span className="dot" />DIRECTOR SESSION · RESTRICTED</div>
          <form action="/api/logout" method="post"><button className="logoutButton" type="submit">Sign out</button></form>
        </div>
      </aside>
      <main className="main" id="main-content">{children}</main>
    </div>
  );
}
