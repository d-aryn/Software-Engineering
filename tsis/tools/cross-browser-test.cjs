// TC-17: Home + Contact on the live site in Chromium, WebKit (Safari engine) and Firefox, desktop and phone size.
// Usage: node tools/cross-browser-test.cjs <path-to-playwright> [baseUrl]
const pw = require(process.argv[2]);
const BASE = process.argv[3] || "https://daryn.42web.io";
const OUT = __dirname + "/../docs/evidence/browsers/";
const results = [];
const check = (name, ok, extra = "") => { results.push(`${ok ? "PASS" : "FAIL"}  ${name} ${extra}`); };

(async () => {
  for (const engine of ["chromium", "webkit", "firefox"]) {
    const browser = await pw[engine].launch();
    const ver = browser.version();
    for (const [label, vp] of [["desktop", { width: 1280, height: 800 }], ["phone", { width: 360, height: 740 }]]) {
      const tag = `${engine} ${ver} ${label}`;
      const ctx = await browser.newContext({ viewport: vp, locale: "en-US", hasTouch: label === "phone", isMobile: label === "phone" && engine !== "firefox" });
      const page = await ctx.newPage();
      const errors = [];
      page.on("pageerror", e => errors.push(e.message));
      try {
        await page.goto(BASE + "/index.html", { waitUntil: "load", timeout: 60000 });
        await page.waitForSelector("header .lang-switch", { timeout: 60000 }); // after the host's anti-bot redirect
        const sw = await page.evaluate(() => document.documentElement.scrollWidth);
        check(`${tag}: home loads, no horizontal scroll`, sw <= vp.width, `(scrollWidth ${sw})`);
        await page.click('button[data-lang="kk"]');
        const lang = await page.evaluate(() => document.documentElement.lang);
        check(`${tag}: switch to kk`, lang === "kk");
        await page.screenshot({ path: `${OUT}${engine}-${label}-home.png` });
        if (label === "phone") {
          await page.click(".menu-toggle");
          check(`${tag}: mobile menu opens`, await page.isVisible("#site-nav a[href*='contact']"));
          await page.click("#site-nav a[href*='contact']");
        } else {
          await page.click("#site-nav a[href*='contact']");
        }
        await page.waitForURL(/contact\.html/, { timeout: 60000 });
        await page.waitForLoadState("load");
        await page.waitForSelector("header .lang-switch", { timeout: 60000 });
        await page.waitForTimeout(500); // let i18n.js and contact.js finish
        check(`${tag}: Contact URL keeps ?lang`, /lang=kk/.test(page.url()), `(${page.url().replace(BASE, "")})`);
        check(`${tag}: language kept on Contact`, (await page.evaluate(() => document.documentElement.lang)) === "kk");
        await page.click("#contact-form button[type=submit]");
        const errs = await page.$$eval("#contact-form .error", els => els.filter(e => e.textContent.trim()).length);
        check(`${tag}: empty form shows translated errors`, errs === 3, `(${errs})`);
        await page.screenshot({ path: `${OUT}${engine}-${label}-contact.png`, fullPage: false });
        check(`${tag}: no JS errors`, errors.length === 0, errors.join("; "));
      } catch (e) {
        check(`${tag}: run`, false, e.message.split("\n")[0]);
      }
      await ctx.close();
    }
    await browser.close();
  }
  console.log(`TC-17 cross-browser run against ${BASE} on ${new Date().toISOString()}`);
  console.log(results.join("\n"));
  process.exit(results.some(r => r.startsWith("FAIL")) ? 1 : 0);
})();
