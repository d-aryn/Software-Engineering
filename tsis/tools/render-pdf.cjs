/*
 * Renders docs/report/01_Report.html to docs/report/01_Report.pdf with Playwright (Chromium).
 * Usage: node tools/render-pdf.cjs <path-to-playwright-package> [html] [pdf]
 */
const path = require("path");
const { chromium } = require(process.argv[2]);
const root = path.join(__dirname, "..");
const htmlFile = process.argv[3] || path.join(root, "docs/report/01_Report.html");
const pdfFile = process.argv[4] || path.join(root, "docs/report/01_Report.pdf");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto("file://" + htmlFile, { waitUntil: "networkidle" });
  const diagrams = await page.locator("pre.mermaid").count();
  if (diagrams) {
    await page.waitForFunction(
      (n) => document.querySelectorAll("pre.mermaid svg").length === n, diagrams, { timeout: 20000 }
    ).catch(() => console.warn("warning: not all Mermaid diagrams rendered"));
  }
  const rendered = await page.locator("pre.mermaid svg").count();
  await page.pdf({ path: pdfFile, format: "A4", printBackground: true,
    margin: { top: "16mm", bottom: "16mm", left: "14mm", right: "14mm" },
    displayHeaderFooter: true, headerTemplate: "<span></span>",
    footerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#888">TSIS #01 · Nursadyk Daryn · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  console.log(`wrote ${pdfFile} (${rendered}/${diagrams} diagrams rendered)`);
  await browser.close();
})();
