import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { resolve } from "node:path";

const root = resolve(import.meta.dirname, "../../..");
const read = (file) => readFileSync(resolve(root, file), "utf8");

const home = read("apps/web/app/(protected)/page.tsx");
const navigation = read("apps/web/app/(protected)/layout.tsx");
const demo = read("apps/web/app/(protected)/counter/page.tsx");
const css = read("apps/web/app/globals.css");
const middleware = read("apps/web/middleware.ts");
const projectHub = read("apps/web/app/(protected)/projecthub/page.tsx");
const prototype = read("docs/experience/director/PROTOTYPE.html");
const guide = read("docs/experience/director/START_HERE.md");
const verification = read("docs/experience/director/WP-UX03-VERIFICATION-v1.0.md");

test("Director first view shows all intended tasks without fabricated status counts", () => {
  for (const task of ["Work", "Decisions", "Risks", "Systems", "Evidence"]) {
    assert.match(home, new RegExp('label: "' + task + '"'));
    assert.match(navigation, new RegExp('"' + task + '"'));
  }
  assert.match(home, /What do you need to do\?/);
  assert.match(home, /NO LIVE QUEUE/);
  assert.match(home, /not a live operational dashboard/);
  assert.doesNotMatch(home, /counters\.map|dispatches\.map|ready to dispatch.+07/i);
});

test("Protected Director shell includes a keyboard skip link with visible focus treatment", () => {
  assert.match(navigation, /className="skipToContent"/);
  assert.match(navigation, /href="#main-content"/);
  assert.match(navigation, /id="main-content"/);
  assert.match(css, /\.skipToContent:focus/);
});

test("Historical counter remains navigable but cannot be mistaken for live data", () => {
  assert.ok(existsSync(resolve(root, "apps/web/app/(protected)/counter/page.tsx")));
  assert.match(demo, /MOCK DATA \/ NOT OPERATIONAL/);
  assert.match(demo, /hard-coded design fixtures/);
  assert.match(home, /href="\/counter"/);
  assert.match(navigation, /href="\/counter"/);
});

test("Protected middleware, existing ProjectHub fail-closed states and logout remain in place", () => {
  assert.match(middleware, /verifyDirectorSession/);
  assert.match(middleware, /return NextResponse\.redirect\(loginUrl\)/);
  assert.match(projectHub, /projectHubRuntimeStatus/);
  assert.match(projectHub, /runtime\.state!=="READ_CANDIDATE"/);
  assert.match(navigation, /action="\/api\/logout"/);
  assert.doesNotMatch(home, /onClick=|fetch\(|method="post"|action="\/api\/approve"/);
});

test("All new Director links are explicitly navigational and internal routes exist", () => {
  const localLinks = [
    ...home.matchAll(/href:\s*"(\/[^"]*)"/g),
    ...home.matchAll(/href="(\/[^"]*)"/g),
  ].map((match) => match[1]);
  assert.ok(localLinks.includes("/counter"));
  assert.ok(localLinks.includes("/projecthub"));
  assert.ok(existsSync(resolve(root, "apps/web/app/(protected)/projecthub/page.tsx")));
  assert.ok(localLinks.every((link) => ["/counter", "/projecthub"].includes(link)));
  const urls = [...home.matchAll(/https?:\/\/[^"]+/g)].map((match) => match[0]);
  assert.ok(urls.every((url) => url.startsWith("https://github.com/")));
});

test("Prototype tab relationships are coherent and remain non-mutating", () => {
  const controls = [...prototype.matchAll(/role="tab"[^>]+aria-controls="([^"]+)"/g)].map((m) => m[1]);
  const panels = [...prototype.matchAll(/<section id="([^"]+)" role="tabpanel"/g)].map((m) => m[1]);
  assert.equal(controls.length, 6);
  assert.deepEqual(controls, panels);
  assert.match(prototype, /ArrowRight/);
  assert.match(prototype, /ArrowLeft/);
  assert.match(prototype, /Home/);
  assert.match(prototype, /End/);
  assert.match(prototype, /Read-only interaction prototype/);
  assert.doesNotMatch(prototype, /fetch\(|XMLHttpRequest|method="post"/i);
});

test("Source docs preserve six real work journeys and explicit absence of runtime authority", () => {
  for (const scenario of ["D1", "D2", "D3", "O1", "O2", "R1"]) {
    assert.match(verification, new RegExp("\\| " + scenario + " \\|"));
  }
  assert.match(guide, /ProjectHub.*not deployed/is);
  assert.match(guide, /GitHub Projects V2|Estate Portfolio/);
  assert.match(guide, /not a command|not a live/i);
});

test("Changed visual files contain only locked FFC colours, no prohibited pairs", () => {
  const allowed = new Set([
    "#018C8B", "#E36811", "#8E3B00", "#E5F4F1", "#F9E7D8",
    "#F8F7F5", "#FFFFFF", "#000000", "#00D5D2", "#F5A8CA",
  ]);
  for (const [name, content] of [["globals.css", css], ["PROTOTYPE.html", prototype]]) {
    const found = [...content.matchAll(/#(?:[0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{4}|[0-9a-f]{3})(?![0-9a-f])/gi)]
      .map((m) => m[0].toUpperCase());
    for (const color of found) assert.ok(allowed.has(color), "Unapproved " + color + " in " + name);
    assert.ok(!(found.includes("#018C8B") && found.includes("#00D5D2")), "Forbidden teal + light-blue pair");
    assert.ok(!(found.includes("#E36811") && found.includes("#F5A8CA")), "Forbidden orange + pink pair");
  }
  assert.match(css, /@media\(max-width:850px\)/);
  assert.match(css, /focus-visible/);
});
