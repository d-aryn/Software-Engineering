# T6. Testing, security and quality improvement

Result values: **Pass** / **Fail → fixed (see defect)** / **Not run yet**.

**Who ran the tests:** automated checks (smoke test, live test, Lighthouse, W3C validator, keyboard run, cross-browser run TC-17) were executed by the AI agent (Claude Code, Claude Opus 5.5) at the student's request; the student reviewed the outputs and screenshots. A check on a real phone by the student is still recommended; the test with another person was not required (6.3).
Fill in "Result", "Date" and "Evidence" only after actually running the test.

Environments: Local = `python3 -m http.server`; Live = InfinityFree HTTPS URL.
Browsers: Chrome, Safari, Firefox (desktop); Chrome DevTools device mode 360×800; real phone.

## 6.1 Test cases

| Test | Type | Steps | Expected result | Env | Result | Date | Evidence |
|------|------|-------|-----------------|-----|--------|------|----------|
| TC-01 | Navigation | From Home click every menu item, then every footer link | Each page opens; current item highlighted; no 404 | Local + Live | **Pass** (live, automated, all 4 menu pages in ru) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt` |
| TC-02 | Language switching | On Home click ҚАЗ, РУС, ENG | All texts, buttons, `<title>` change; `html lang` = kk / ru / en | Local + Live | **Pass** (live: kk title/lang verified; ru/en screenshots) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 8.1–8.3 |
| TC-03 | Language persistence | Select РУС on Home, open Projects via menu | Projects opens in Russian | Local + Live | **Pass** (local, also with storage blocked; live) | 06.12.2026 | `smoke-test` + `docs/evidence/live-test-2026-12-06.txt` |
| TC-04 | Language via URL | Open `/education.html?lang=en` in a private window | Page opens in English | Live | **Pass** (live: fresh browser opened `index.html?lang=kk` → Kazakh) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt` |
| TC-05 | Translation completeness (automated) | `node tools/check-i18n.js` | 0 problems | Local | **Pass** (66 keys used, 66 defined, 0 problems) | 05.12.2026 | Terminal output |
| TC-06 | Kazakh/Cyrillic characters | Open every page in kk and ru on the live site | ә ғ қ ң ө ұ ү һ і and Russian letters display correctly, no "�" | Live | **Pass** (live: Kazakh letters render, e.g. «Ақпараттық») | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 8.1 |
| TC-07 | Responsive layout | DevTools: 360, 768, 1280, 1920 px on every page | No horizontal scroll; cards stack on mobile; text readable | Local | 360 px: **Pass** (local all pages; live Education); 768/1280/1920: check manually | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 8.4 |
| TC-08 | Mobile menu | 360 px: tap Menu, tap a link; open again and press Escape | Menu opens/closes; Escape closes and focus returns to button | Local | **Pass** (local + live) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 8.5 |
| TC-09 | Links and assets | Run a link checker (e.g. W3C Link Checker https://validator.w3.org/checklink) on the live URL | No broken links; CSS/JS load (no 404 in DevTools Network) | Live | **Pass** (live: no 4xx/5xx for pages, CSS, JS) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt` |
| TC-10 | Form: empty submit | Contact → Send with empty fields in each language | Errors under all 3 fields in the current language; focus on Name | Local | **Pass** (local + live) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 6.2 |
| TC-11 | Form: invalid email / short message | Enter `abc@` and message `hi` → Send | Email error and "at least 10 characters" error | Local | **Pass** (local, automated) | 06.12.2026 | `docs/evidence/smoke-test-2026-12-06.txt` |
| TC-12 | Form: valid submit | Fill valid data → Send | Status message shown; email app opens with prefilled text | Live | **Pass** (local, automated: mailto to d_nursadyk@kbtu.kz with translated subject); opening a real mail app: check manually | 06.12.2026 | `docs/evidence/quality-checks-2026-12-06.txt` |
| TC-13 | Form: language change with errors on screen | Trigger errors in EN, then click ҚАЗ | Error messages switch to Kazakh | Local | **Pass** (local + live) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 6.2 |
| TC-14 | Accessibility (automated) | Lighthouse → Accessibility on Home and Contact (mobile) | Score ≥ 90; no contrast or label errors | Live | **Pass**: live 100 (before fix, label-in-name issue found → D-05); local after fix 100, label-in-name pass | 06.12.2026 | `docs/evidence/quality-checks-2026-12-06.txt`, Fig. 6.3 |
| TC-15 | Accessibility (keyboard) | Use only Tab / Shift+Tab / Enter on Home and Contact | Skip link appears first; focus always visible; all controls reachable | Local | **Pass** (automated keyboard run: skip link first, Enter → main, outline on 11/11 controls) | 06.12.2026 | `docs/evidence/quality-checks-2026-12-06.txt` |
| TC-16 | HTML validity (automated) | W3C validator https://validator.w3.org on each page | No errors | Live | **Pass**: 0 errors on 6 pages; 1 warning on projects.html fixed → D-07 | 06.12.2026 | `docs/evidence/quality-checks-2026-12-06.txt` |
| TC-17 | Browser compatibility | Open Home + Contact in Chrome, Safari, Firefox and on a phone | Same layout and behaviour | Live | **Pass** 39/39 automated checks on the live site; the WebKit phone screenshot showed D-08, fixed and re-checked live after the second upload: Chromium 159, WebKit 27.2 (Safari engine), Firefox 159, each at 1280px and 360px phone size; automated with `tools/cross-browser-test.cjs` by the AI agent. A real iPhone/Android check by the student is still recommended | 06.12.2026 | `docs/evidence/cross-browser-live-2026-12-06.txt`, `docs/evidence/browsers/*.png` |
| TC-18 | Error handling: 404 | Open `https://<site>/does-not-exist` | Custom translated 404 page with link to Home | Live | **Pass** (live: status 404, translated custom page) | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, Fig. 8.6 |
| TC-19 | Error handling: JavaScript disabled | DevTools → disable JavaScript → reload Home and open the menu on mobile width | English content visible; navigation visible; nothing hidden | Local | **Pass** (local, automated, 360 px) | 06.12.2026 | `docs/evidence/smoke-test-2026-12-06.txt` |
| TC-20 | HTTPS | Open `http://<site>` and `https://<site>` | HTTPS works with a valid padlock; no mixed-content warnings | Live | **Pass**: HTTPS with valid certificate, security headers present; `http://daryn.42web.io/contact.html` ends on `https://` after the second upload | 06.12.2026 | `docs/evidence/live-test-2026-12-06.txt`, `docs/evidence/live-recheck-after-upload-2026-12-06.txt` |
| TC-21 | Performance (automated) | Lighthouse → Performance (mobile) on Home | Score ≥ 90 | Live | **Pass**: Performance 100 (live and local); Best Practices 96 → 100 after favicon fix (D-06) | 06.12.2026 | `docs/evidence/quality-checks-2026-12-06.txt`, Fig. 6.3 |

## 6.2 Requirements traceability

| Acceptance criterion | Requirement(s) | Implemented in | Test(s) | Result |
|----------------------|----------------|----------------|---------|--------|
| AC-01 Switch to Kazakh | FR-02 | `js/i18n.js` `apply()`, `js/translations.js` | TC-02, TC-06 | **Pass** |
| AC-02 Language kept across pages | FR-03 | `i18n.js` `store()` / `detectLang()` | TC-03 | **Pass** |
| AC-03 Language from URL | FR-03 | `i18n.js` `detectLang()`, `history.replaceState` | TC-04 | **Pass** |
| AC-04 University, major, school | FR-04 | `education.html` | TC-01, TC-02 | **Pass** |
| AC-05 Subjects with descriptions | FR-05 | `education.html`, `translations.js` | TC-02 | **Pass** |
| AC-06 Hobbies and activities | FR-06 | `activities.html` | TC-01, TC-02 | **Pass** |
| AC-07 Projects with working links | FR-07 | `projects.html` | TC-09 | **Pass** |
| AC-08 Mobile menu, no horizontal scroll | FR-12, NFR-01 | `css/style.css` (52rem breakpoint), `js/main.js` | TC-07, TC-08 | **Pass** |
| AC-09 Escape closes menu | FR-12 | `js/main.js` keydown handler | TC-08 | **Pass** |
| AC-10 Empty form errors + focus | FR-09 | `js/contact.js` `validate()`, `showErrors()` | TC-10 | **Pass** |
| AC-11 Invalid email message | FR-09 | `js/contact.js` `EMAIL_RE` | TC-11 | **Pass** |
| AC-12 Valid form opens email app | FR-10 | `js/contact.js` mailto | TC-12 | **Pass** |
| AC-13 Privacy link on every page | FR-11, NFR-04 | footer of every page, `contact.html#privacy` | TC-01 | **Pass** |
| AC-14 Custom 404 | FR-13 | `404.html`, `.htaccess` | TC-18 | **Pass** |
| AC-15 Skip link and visible focus | NFR-03 | `.skip-link`, `:focus-visible` in CSS | TC-15, TC-14 | **Pass** |
| — Translation completeness | NFR-07 | `tools/check-i18n.js` | TC-05 | **Pass** |
| — HTTPS, no mixed content | NFR-05 | InfinityFree SSL, `.htaccess` | TC-20 | **Pass** (redirect verified live) |
| — Performance | NFR-06 | no external assets | TC-21 | **Pass** |
| — Works without JS | NFR-09 | `.js` class gating in CSS/JS | TC-19 | **Pass** |

## 6.3 Manual user testing (with another person)

**Not performed.** The teacher told the student orally that a test with another person was not required for this
submission. The planned tasks are kept here for a later run: 1) switch the site to your preferred language; 2) find
where Daryn went to school; 3) find his projects; 4) send him a message; 5) on a phone, open the menu and go to Contact.
The same flows were checked automatically in three browser engines (TC-17).

## 6.4 Defect log

| ID | Found by | Description | Severity | Fix | Verified by |
|----|----------|-------------|----------|-----|-------------|
| D-01 | Self-review of AI output (05.12.2026) | With JavaScript disabled, `.reveal` sections stayed invisible (opacity 0) and the mobile navigation was hidden with no way to open it. | High (content inaccessible) | Animations and collapsed menu apply only under the `.js` class, which `main.js` adds when it runs. | TC-19 PASS (smoke test, 06.12.2026) |
| D-02 | Agentic review RV-01 | Language lost between pages when localStorage is blocked | Medium | `?lang=` added to internal links | Smoke test PASS |
| D-03 | Smoke test while fixing D-02 | First fix skipped absolute links, so a second language switch left old `?lang=` in links | Medium | Skip only `#`, `mailto:`, `tel:`; filter external links by origin | Smoke test "second switch re-tags links" PASS |
| D-05 | Lighthouse (live), accessibility audit "label-content-name-mismatch" | The agent's RV-05 fix used aria-label "Қазақша" for the visible text "ҚАЗ" and claimed WCAG 2.5.3 was met; the tool showed the visible label is not contained in the name | Low | aria-label changed to "ҚАЗ, Қазақша" / "РУС, Русский" / "ENG, English" | Lighthouse local: pass; smoke test "WCAG 2.5.3" PASS |
| D-06 | Lighthouse (live), Best Practices | `/favicon.ico` 404 logged as a console error | Low | Added `favicon.svg` and `<link rel="icon">` on all pages | Best Practices 96 → 100 (local) |
| D-07 | W3C validator | projects.html: "Section lacks heading" warning (after an earlier label clean-up) | Low | `section` replaced with `div` | W3C: 0 errors, 0 warnings |
| D-08 | TC-17 cross-browser run (WebKit, phone size) | After submitting an empty form, focus moved to the Name field but WebKit did not scroll to it: the field stayed above the screen and the sticky header covered the form (WCAG 2.4.11 Focus Not Obscured) | Medium | `scrollIntoView({block:"center"})` after focus in `js/contact.js`; `scroll-padding-top` on `html` | Local re-run in all 3 engines 39/39, screenshot `docs/evidence/browsers/after-fix-local/webkit-phone-contact.png` |
| D-08 | | | | | |

## 6.5 Security and dependability review

| Area | Status / evidence |
|------|-------------------|
| HTTPS | InfinityFree SSL certificate for the subdomain; HTTPS redirect rule prepared in `.htaccess` (enable after the certificate is active). Verify with TC-20. |
| Input validation | Name ≤ 80, email ≤ 120 (format checked), message 10–2000 characters; values are only placed into a `mailto:` URL with `encodeURIComponent`, never inserted into the page as HTML (no XSS path). |
| Secret handling | No API keys, passwords or tokens in the code. Hosting/GitHub credentials are not in the repository or in `04_Demo.txt`. `.gitignore` excludes OS junk and archives. |
| Authentication | Not used (out of scope), so no login to attack and no private area. |
| Third parties | None: no CDN, fonts, analytics or cookies, so no tracking and no supply-chain dependency. |
| Graceful failure | Custom 404; content visible without JavaScript; `localStorage` errors (private mode) are caught; unknown translation keys fall back to English or to the HTML text. |
| Directory listing | Disabled with `Options -Indexes`. |
| Backup | Source in a Git repository on GitHub plus a local copy; the deployed files can be re-uploaded at any time. |
