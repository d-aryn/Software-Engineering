/*
 * Checks that every data-i18n / data-i18n-attr key used in the HTML exists
 * in all three languages, and that the three dictionaries have the same keys.
 * Usage: node tools/check-i18n.js
 */
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const root = path.join(__dirname, "..");
const ctx = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(root, "js/translations.js"), "utf8"), ctx);
const dicts = ctx.window.I18N;
const langs = ["kk", "ru", "en"];
let problems = 0;

const used = new Set();
for (const f of fs.readdirSync(root).filter((n) => n.endsWith(".html"))) {
  const html = fs.readFileSync(path.join(root, f), "utf8");
  for (const m of html.matchAll(/data-i18n="([^"]+)"/g)) used.add(m[1]);
  for (const m of html.matchAll(/data-i18n-attr="([^"]+)"/g))
    m[1].split(";").forEach((p) => used.add(p.split(":")[1].trim()));
}
// keys used from JS
for (const f of ["js/contact.js"]) {
  const js = fs.readFileSync(path.join(root, f), "utf8");
  for (const m of js.matchAll(/"(contact\.[a-z.]+)"/g)) used.add(m[1]);
}

for (const key of used)
  for (const l of langs)
    if (!(key in dicts[l])) { console.error(`missing ${l}: ${key}`); problems++; }

const all = new Set(langs.flatMap((l) => Object.keys(dicts[l])));
for (const key of all)
  for (const l of langs)
    if (!(key in dicts[l])) { console.error(`dictionary ${l} lacks ${key}`); problems++; }

console.log(`${used.size} keys used, ${all.size} keys defined, ${problems} problem(s)`);
process.exit(problems ? 1 : 0);
