# Instructions for AI coding agents

## Scope
Static personal website of a KBTU Information Systems student. Pages: Home, Education,
Hobbies & activities, Projects, Contact, 404. No backend, no database, no login.

## Hard rules
- Every visible string goes into `js/translations.js` under **all three** languages `kk`, `ru`, `en`.
  In HTML use `data-i18n="key"` (text) or `data-i18n-attr="attr:key"` (attributes). Keep an English fallback in the HTML.
- Never invent facts about the owner (achievements, grades, projects, dates). If something is unknown, ask the owner or leave it out.
- Never publish: national ID (ИИН), home address, phone number, grades, scanned documents.
- No external CDNs, trackers, analytics or cookies. No secrets in the repository.
- Semantic HTML, visible focus styles, `alt` on every image, works without JavaScript (English text).
- Header/nav/footer are duplicated in each page: change them in **every** `.html` file.

## Commands
- Local server: `python3 -m http.server 8000`
- Translation check (must pass): `node tools/check-i18n.js`
- Browser smoke test: serve on port 8765, then `node tools/smoke-test.cjs <path-to-playwright>`

## Acceptance criteria (summary)
- Language can be switched from every page; choice persists between pages.
- Layout works at 360px, 768px and 1280px widths.
- No broken links or missing assets; site served over HTTPS.
- Contact form shows translated validation messages.
