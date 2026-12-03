// Read-only rendered browser UX smoke test against CI-only synthetic Director.
import assert from "node:assert/strict";
import { mkdirSync } from "node:fs";
import { join } from "node:path";
import { chromium } from "playwright";

const origin = process.env.FFOS_DIRECTOR_TEST_ORIGIN ?? "http://localhost:31981";
const artifactDir = process.env.FFOS_UX_SCREENSHOT_DIR ?? "/tmp/ffos-ux-screenshots";
const username = process.env.FFOS_DIRECTOR_USER;
const password = process.env.FFOS_DIRECTOR_PASSWORD;
assert(username && password, "Ephemeral test credentials required");
mkdirSync(artifactDir, { recursive: true });

const report = {
  schema: "ffos.director.browser-ux.v1", outcome: "HOLD",
  anonymous_redirect: false, authenticated_director_home: false,
  keyboard_skip_link: false, task_card_navigation: false,
  mock_counter_label: false, viewport_checks: [],
};
let browser;
let activePage;
let step = "BROWSER_START";
try {
  browser = await chromium.launch({ channel: "chrome", headless: true, args: ["--no-sandbox"] });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: "reduce" });
  const page = await context.newPage();
  activePage = page;

  step = "ANONYMOUS_DENIAL";
  await page.goto(origin + "/", { waitUntil: "domcontentloaded" });
  assert.equal(new URL(page.url()).pathname, "/login");
  report.anonymous_redirect = true;

  step = "EPHEMERAL_LOGIN";
  await page.getByLabel("User").fill(username);
  await page.getByLabel("Password").fill(password);
  await page.getByRole("button", { name: "Enter FFOS" }).click();
  await page.waitForURL(origin + "/", { timeout: 15000 });

  step = "DIRECTOR_HOME";
  await page.getByRole("heading", { name: "What do you need to do?" }).waitFor();
  assert.equal(await page.locator(".directorTask").count(), 5);
  assert(await page.getByText("SOURCE-LINKED / NO LIVE QUEUE").isVisible());
  report.authenticated_director_home = true;

  step = "KEYBOARD_SKIP";
  await page.goto(origin + "/");
  await page.keyboard.press("Tab");
  const focus = await page.evaluate(() => ({
    text: document.activeElement?.textContent?.trim(),
    href: document.activeElement?.getAttribute("href"),
  }));
  assert.equal(focus.href, "#main-content", "First keyboard focus should be the skip link");
  await page.keyboard.press("Enter");
  assert.equal(new URL(page.url()).hash, "#main-content");
  report.keyboard_skip_link = true;

  step = "TASK_LINKS";
  const tasks = page.locator(".directorTask");
  for (const label of ["Work", "Decisions", "Risks", "Systems", "Evidence"]) {
    assert(await tasks.filter({ hasText: label }).count() >= 1);
  }
  assert.equal(await page.getByRole("link", { name: "Inspect ProjectHub status" }).getAttribute("href"), "/projecthub");
  report.task_card_navigation = true;

  step = "VIEWPORTS";
  for (const [label, width, height] of [
    ["mobile-390", 390, 844],
    ["tablet-768", 768, 1024],
    ["desktop-1440", 1440, 900],
  ]) {
    await page.setViewportSize({ width, height });
    await page.waitForTimeout(100);
    const dimensions = await page.evaluate(() => ({
      innerWidth: window.innerWidth,
      scrollWidth: document.documentElement.scrollWidth,
      mainVisible: Boolean(document.querySelector("#main-content")?.getBoundingClientRect().width),
      shellColumns: getComputedStyle(document.querySelector(".shell")).gridTemplateColumns.split(" ").length,
      taskColumns: getComputedStyle(document.querySelector(".directorCardGrid")).gridTemplateColumns.split(" ").length,
    }));
    assert(dimensions.mainVisible);
    if (label === "tablet-768") {
      assert.equal(dimensions.shellColumns, 1, "Tablet sidebar must reflow above content");
      assert.equal(dimensions.taskColumns, 2, "Tablet cards should use two columns");
    }
    if (label === "mobile-390") {
      assert.equal(dimensions.shellColumns, 1);
      assert.equal(dimensions.taskColumns, 1);
    }
    assert(dimensions.scrollWidth <= dimensions.innerWidth + 2, "Horizontal overflow at " + label);
    assert(await page.getByRole("heading", { name: "What do you need to do?" }).isVisible());
    await page.screenshot({ path: join(artifactDir, label + ".png"), fullPage: true, animations: "disabled" });
    report.viewport_checks.push({ label, viewport: width + "x" + height, no_horizontal_overflow: true, screenshot: true });
  }

  step = "HISTORICAL_COUNTER";
  await page.goto(origin + "/counter");
  assert(await page.getByText("MOCK DATA / NOT OPERATIONAL").isVisible());
  report.mock_counter_label = true;

  report.outcome = "PASS";
  console.log(JSON.stringify(report));
} catch (error) {
  const safePath = activePage ? new URL(activePage.url()).pathname : "NONE";
  console.error(JSON.stringify({ ...report, step, errorClass: error?.name ?? "Unknown", safePath }));
  process.exitCode = 1;
} finally {
  if (browser) await browser.close();
}
