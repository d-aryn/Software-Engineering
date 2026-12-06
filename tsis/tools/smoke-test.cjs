/*
 * Headless browser smoke test (Playwright, Chromium).
 * 1) python3 -m http.server 8765 --bind 127.0.0.1   2) node tools/smoke-test.cjs <path-to-playwright-package>
 * Example: node tools/smoke-test.cjs ../ass5/node_modules/playwright
 */
const { chromium } = require(process.argv[2]);
const base = "http://127.0.0.1:8765";
(async () => {
  const b = await chromium.launch();
  const out = [];
  const ok = (name, cond, extra = "") => out.push(`${cond ? "PASS" : "FAIL"}  ${name} ${extra}`);
  const errors = [];
  const ctx = await b.newContext({ locale: "en-US" });
  const p = await ctx.newPage();
  p.on("pageerror", e => errors.push(e.message));
  p.on("console", m => m.type() === "error" && errors.push(m.text()));

  await p.goto(base + "/index.html");
  ok("default lang from browser (en)", await p.getAttribute("html", "lang") === "en");
  await p.click('[data-lang="kk"]');
  ok("switch to kk: html lang", await p.getAttribute("html", "lang") === "kk");
  ok("switch to kk: title", (await p.title()).includes("Басты бет"), await p.title());
  ok("nav link tagged kk", (await p.getAttribute('nav a[href*="education"]', "href")).includes("lang=kk"));
  await p.click('[data-lang="ru"]');
  ok("second switch re-tags links (RV-01 fix)", (await p.getAttribute('nav a[href*="education"]', "href")).includes("lang=ru"));
  await p.click('nav a[href*="education"]');
  ok("language kept on next page", await p.getAttribute("html", "lang") === "ru");
  ok("education shows school (ru)", (await p.textContent("main")).includes("Смагулова"));
  ok("subjects listed", (await p.locator(".subjects dt").count()) === 13);

  // storage blocked: fresh context with localStorage throwing
  const ctx2 = await b.newContext();
  await ctx2.addInitScript(() => { Object.defineProperty(window, "localStorage", { get() { throw new Error("blocked"); } }); });
  const q = await ctx2.newPage();
  await q.goto(base + "/index.html?lang=kk");
  await q.click('nav a[href*="projects"]');
  ok("RV-01: language survives with localStorage blocked", await q.getAttribute("html", "lang") === "kk");

  // contact form
  await p.goto(base + "/contact.html?lang=en");
  await p.click('button[type="submit"]');
  ok("empty form: 3 errors", (await p.locator(".error:not(:empty)").count()) === 3);
  ok("focus on first invalid field", await p.evaluate(() => document.activeElement.id) === "cf-name");
  await p.click('[data-lang="kk"]');
  ok("errors re-translated to kk", (await p.textContent("#cf-name-error")).includes("толтырыңыз"));
  await p.fill("#cf-name", "Test"); await p.fill("#cf-email", "abc@"); await p.fill("#cf-message", "hi");
  await p.click('button[type="submit"]');
  ok("invalid email + short message errors", (await p.locator(".error:not(:empty)").count()) === 2);

  // mobile
  await p.setViewportSize({ width: 360, height: 800 });
  await p.goto(base + "/index.html");
  ok("mobile: nav hidden before toggle", !(await p.isVisible("#site-nav")));
  await p.click(".menu-toggle");
  ok("mobile: nav opens", await p.isVisible("#site-nav"));
  await p.keyboard.press("Escape");
  ok("mobile: Escape closes", !(await p.isVisible("#site-nav")));
  for (const pg of ["index","education","activities","projects","contact","404"]) {
    await p.goto(`${base}/${pg}.html`);
    const w = await p.evaluate(() => document.documentElement.scrollWidth);
    ok(`mobile 360px no horizontal scroll: ${pg}`, w <= 360, `(scrollWidth ${w})`);
  }
  // lang button size
  const h = await p.evaluate(() => document.querySelector('[data-lang="kk"]').getBoundingClientRect().height);
  ok("RV-06: language button height >= 40px", h >= 40, `(${h}px)`);

  // no JS
  const ctx3 = await b.newContext({ javaScriptEnabled: false, viewport: { width: 360, height: 800 } });
  const r = await ctx3.newPage();
  await r.goto(base + "/index.html");
  ok("no JS: content visible", await r.isVisible("h1") && await r.isVisible(".card"));
  ok("no JS: nav visible on mobile", await r.isVisible("#site-nav"));

  // keyboard (TC-15 / AC-15)
  const k = await b.newPage({ viewport: { width: 1280, height: 800 } });
  await k.goto(base + "/index.html?lang=en");
  await k.keyboard.press("Tab");
  ok("TC-15 first Tab focuses skip link", await k.evaluate(() => document.activeElement.classList.contains("skip-link")));
  ok("TC-15 skip link visible when focused", await k.evaluate(() => document.activeElement.getBoundingClientRect().top >= 0));
  await k.keyboard.press("Enter");
  ok("TC-15 Enter moves focus to main", await k.evaluate(() => document.activeElement.id === "main"));
  let outlines = 0, checked = 0;
  for (let i = 0; i < 12; i++) {
    await k.keyboard.press("Tab");
    // when focus leaves the page (end of tab order) document.body is active: not a control, skip it
    const r = await k.evaluate(() => document.activeElement === document.body ? null : getComputedStyle(document.activeElement).outlineStyle !== "none");
    if (r === null) continue;
    checked++; if (r) outlines++;
  }
  ok("TC-15 visible focus outline on every focused control", outlines === checked && checked > 0, `(${outlines}/${checked})`);
  // label in name (WCAG 2.5.3) for language buttons
  ok("WCAG 2.5.3 language button names contain visible text", await k.evaluate(() =>
    [...document.querySelectorAll("[data-lang]")].every(bt => bt.getAttribute("aria-label").startsWith(bt.textContent.trim()))));
  // mailto (TC-12 / AC-12)
  await k.goto(base + "/contact.html?lang=ru");
  const cdp = await k.context().newCDPSession(k);
  await cdp.send("Page.enable");
  let mailto = "";
  cdp.on("Page.frameRequestedNavigation", e => { if (e.url.startsWith("mailto:")) mailto = e.url; });
  await k.fill("#cf-name", "Тест"); await k.fill("#cf-email", "test@example.com"); await k.fill("#cf-message", "Проверка формы обратной связи.");
  await k.click('button[type="submit"]'); await k.waitForTimeout(500);
  ok("TC-12 valid form opens mailto to the site owner", mailto.startsWith("mailto:d_nursadyk@kbtu.kz?subject="), decodeURIComponent(mailto).slice(0, 80));
  ok("TC-12 subject translated (ru)", decodeURIComponent(mailto).includes("Сообщение с сайта: Тест"));
  // favicon present
  const fav = await k.goto(base + "/favicon.svg");
  ok("favicon.svg served", fav.status() === 200);

  ok("no JS errors in console", errors.length === 0, errors.join(" | "));
  console.log(out.join("\n"));
  await b.close();
})();
