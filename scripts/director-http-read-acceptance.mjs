// FFOS Director Experience UX03: local CI-only authenticated, read-only UI acceptance.
// Uses ephemeral credentials from the parent ProjectHub HTTP test job.
// Never prints secrets, cookies, private data, or sensitive provider responses.
import assert from "node:assert/strict";

const origin = "http://127.0.0.1:31981";
const report = {
  schema: "ffos.director-ux.http-read.v1",
  outcome: "HOLD",
  anonymous_root_redirects_to_login: false,
  bad_session_root_redirects_to_login: false,
  authenticated_director_home_200: false,
  source_tasks_visible: false,
  no_live_queue_claim: false,
  mock_counter_isolated_and_labelled: false,
  protected_projecthub_route_reachable: false
};

const get = (path, cookie) => fetch(origin + path, {
  method: "GET",
  headers: cookie ? { cookie } : undefined,
  redirect: "manual",
  signal: AbortSignal.timeout(15000)
});
let step = "START";

try {
  assert(process.env.FFOS_DIRECTOR_USER && process.env.FFOS_DIRECTOR_PASSWORD, "EPHEMERAL_DIRECTOR_CREDENTIALS_REQUIRED");

  step = "ANONYMOUS_ROOT";
  const anonymous = await get("/");
  assert([302, 303, 307, 308].includes(anonymous.status), "ANONYMOUS_ROOT_EXPOSED");
  assert.equal(new URL(anonymous.headers.get("location"), origin).pathname, "/login");
  report.anonymous_root_redirects_to_login = true;

  step = "TAMPERED_SESSION";
  const bad = await get("/", "ffos_session=invalid-signature");
  assert([302, 303, 307, 308].includes(bad.status), "INVALID_SESSION_EXPOSED");
  assert.equal(new URL(bad.headers.get("location"), origin).pathname, "/login");
  report.bad_session_root_redirects_to_login = true;

  step = "LOGIN_WITH_EPHEMERAL_CI_DIRECTOR";
  const login = await fetch(origin + "/api/session", {
    method: "POST",
    body: new URLSearchParams({
      user: process.env.FFOS_DIRECTOR_USER,
      password: process.env.FFOS_DIRECTOR_PASSWORD,
      next: "/"
    }),
    redirect: "manual",
    signal: AbortSignal.timeout(15000)
  });
  assert.equal(login.status, 303, "DIRECTOR_LOGIN_FAILED");
  const setCookie = login.headers.get("set-cookie") ?? "";
  assert.match(setCookie, /ffos_session=/);
  assert.match(setCookie, /httponly/i);
  assert.match(setCookie, /samesite=strict/i);
  const cookie = setCookie.split(";")[0];

  step = "DIRECTOR_HOME";
  const root = await get("/", cookie);
  assert.equal(root.status, 200, "AUTHENTICATED_HOME_NOT_AVAILABLE");
  report.authenticated_director_home_200 = true;
  const html = await root.text();
  assert(html.includes("What do you need to do?"), "DIRECTOR_HOME_JOB_QUESTION_MISSING");
  for (const word of ["Work", "Decisions", "Risks", "Systems", "Evidence"]) {
    assert(html.includes(word), "DIRECTOR_TASK_MISSING_" + word);
  }
  report.source_tasks_visible = true;
  assert(html.includes("NO LIVE QUEUE") && html.includes("not a live operational dashboard"), "LIVE_CLAIM_INSTEAD_OF_SOURCE_CAVEAT");
  report.no_live_queue_claim = true;

  step = "HISTORICAL_COUNTER";
  const counter = await get("/counter", cookie);
  assert.equal(counter.status, 200, "HISTORICAL_COUNTER_NOT_AVAILABLE");
  const counterHtml = await counter.text();
  assert(counterHtml.includes("MOCK DATA / NOT OPERATIONAL"), "UNLABELLED_MOCK_COUNTER");
  report.mock_counter_isolated_and_labelled = true;

  step = "PROJECTHUB_EXISTING_GUARD";
  const projectHub = await get("/projecthub", cookie);
  assert.equal(projectHub.status, 200, "PROJECTHUB_PROTECTED_ROUTE_REGRESSION");
  report.protected_projecthub_route_reachable = true;

  report.outcome = "PASS";
  console.log(JSON.stringify(report));
} catch {
  // Avoid logging HTML, credentials, cookies or provider responses.
  console.error(JSON.stringify({ ...report, step }));
  process.exitCode = 1;
}
