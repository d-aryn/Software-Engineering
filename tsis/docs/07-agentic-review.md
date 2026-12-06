# T7. Agentic code review

**Agent:** Claude Code (VS Code extension), model Claude Opus 5.5 · **Date:** 06.12.2026
**Prompt (exact):** «да, запускай ревью» (after the agent proposed: "review the code against requirements, security and accessibility")
**Context given to the agent:** the whole repository: `AGENTS.md` (rules and acceptance criteria), `docs/01-requirements.md` (FR/NFR/AC), all HTML, CSS and JS files.
**Scope:** requirements (FR/NFR/AC), security, accessibility, maintainability.

## Findings

| ID | Area | Finding (with evidence) | Severity | Agent's suggested fix |
|----|------|------------------------|----------|-----------------------|
| RV-01 | Requirements (AC-02) | The language is carried between pages **only** through `localStorage`. Menu links are plain `education.html` etc. If storage is blocked (some privacy settings, embedded browsers), the visitor's choice is lost on every click. `js/i18n.js` `store()` silently ignores the failure. | Medium | When applying a language, also add `?lang=xx` to every internal link. |
| RV-02 | Security | No security headers are sent: no Content-Security-Policy, `X-Content-Type-Options` or `Referrer-Policy` (`.htaccess`). The site has no third-party code, so a strict CSP costs nothing and blocks injected scripts. | Medium | Add headers in `.htaccess`: `default-src 'self'`, `frame-ancestors 'none'`, `nosniff`, `Referrer-Policy: no-referrer`. |
| RV-03 | Security (NFR-05) | The HTTP→HTTPS redirect is commented out (`.htaccess` lines 7–10), so `http://` visitors are not upgraded. | Medium | Enable the redirect after the InfinityFree SSL certificate is active. |
| RV-04 | Accessibility (AC-15) | The skip link points to `<main id="main">` (`index.html:37`), but `main` is not focusable. In Safari and some screen readers the page scrolls but keyboard focus stays at the top. | Low | Add `tabindex="-1"` to `<main>` on all pages. |
| RV-05 | Accessibility | Language buttons are labelled only with abbreviations "ҚАЗ / РУС / ENG". Screen readers spell them out, and the purpose is unclear. | Low | Add `aria-label` with the native language name: "Қазақша", "Русский", "English". |
| RV-06 | Accessibility | Language buttons are 32 px high (`css/style.css:98`). Recommended touch target size is **44 × 44 px**. | Low | Increase the buttons to 44 px height. |
| RV-07 | Requirements (T5) | The email subject created by the form is always English: `"Website message from "` (`js/contact.js:60`). The assignment requires every essential string to be translated. | Low | Move the subject text into `translations.js`. |
| RV-08 | Maintainability | Unused code after the content was filled: key `ui.todo` (`js/translations.js:13, 140, 267`), CSS rule `.todo` (`css/style.css:137`), and the `contact.unavailable` branch in `contact.js` (the email is now set). The assignment asks to remove unused code. | Low | Delete them and update AGENTS.md / README. |
| RV-09 | Maintainability | The header, navigation and footer are copied into six HTML files, so a menu change must be made six times. | Low | Use PHP includes (`<?php include 'header.php'; ?>`), which InfinityFree supports. |
| RV-10 | UX | Pages first render in English and then switch to the chosen language (scripts are `defer`), causing a short flash of English text. | Low | Hide `<body>` until the translation has been applied. |

## Decisions (fill in: Accepted / Corrected / Rejected, reason, evidence)
Required: at least **3 accepted, 1 corrected, 1 rejected**. The recommendations below are the agent's; the decisions are the student's.

| ID | Decision | Reason | Evidence after the change |
|----|----------|--------|---------------------------|
| RV-01 | **Accepted** | Real defect against AC-02 for visitors whose browser blocks storage. | `i18n.js` now adds `?lang=` to internal links on every switch. Smoke test: "RV-01: language survives with localStorage blocked" PASS. While verifying, a bug in the agent's own first fix was found (absolute links were skipped on the second switch) and fixed; test "second switch re-tags links" PASS. |
| RV-02 | **Accepted** | No third-party code exists, so a strict policy costs nothing and limits damage from any injected script. Checked first: no inline styles/scripts in the HTML that CSP would block. | Headers added in `.htaccess` (`mod_headers`). To verify on the live site: DevTools → Network → response headers (TC-20). |
| RV-03 | **Accepted, postponed to deployment** | Enabling the redirect before the SSL certificate is issued would make the site unreachable. | Uncomment the rule after SSL is active; verify with TC-20. |
| RV-04 | **Accepted** | Cheap fix for AC-15. | `tabindex="-1"` on `<main>` in all 6 pages; `main:focus` has no outline because it is only a skip target. |
| RV-05 | **Accepted** | Abbreviations are unclear to screen readers. The labels "Қазақша / Русский / English" contain the visible text (Қаз / Рус / Eng), so WCAG 2.5.3 "Label in Name" is respected. **Later corrected:** Lighthouse showed this claim was wrong (defect D-05); labels changed to "ҚАЗ, Қазақша" etc. | `aria-label` added to the 3 buttons on all pages; fixed again after Lighthouse. |
| RV-06 | **Corrected** | The agent claimed 44 px is required. Checked WCAG 2.2: 44 px is criterion 2.5.5 (AAA); level AA (2.5.8) needs 24 px. At 44 px the header becomes crowded on 360 px screens, so a middle value was chosen. | Buttons now 40 × 44 px (`min-height: 2.5rem; min-width: 2.75rem`). Smoke test: "language button height >= 40px" PASS (40 px); no horizontal scroll at 360 px on all pages. |
| RV-07 | **Accepted** | All visible strings must be translated (T5). | New key `contact.subject` with `{name}` placeholder in kk/ru/en. |
| RV-08 | **Accepted** | The assignment requires removing unused code. | Removed `ui.todo`, `contact.unavailable`, the `.todo` CSS rule and the dead branch in `contact.js`. `check-i18n.js`: 113 keys used, 113 defined, 0 problems. |
| RV-09 | **Rejected** | Contradicts DD-03: pages must open without a PHP server (double-click and the Python test server). PHP would also add server-side code to secure. With 6 pages, duplication is manageable; AGENTS.md tells agents to edit every page. | — (no change) |
| RV-10 | **Rejected** | Hiding `<body>` until JavaScript runs would leave the page blank if a script fails, breaking NFR-09. The flash lasts only a few milliseconds on a page this small. | Smoke test with JavaScript disabled: content and navigation visible (PASS). |

### Notes for deciding (verification hints)
- **RV-06:** WCAG 2.2 has two levels. 2.5.8 Target Size (Minimum, **AA**) requires **24 × 24 px**; 44 × 44 px is 2.5.5 (**AAA**). So the 44 px claim is a best practice, not an AA requirement. A smaller increase may fit the header better on 360 px screens.
- **RV-09:** contradicts design decision DD-03 (pages must open without a server, e.g. by double-click and in the local test server). PHP includes would also make the Python local server unusable for testing.
- **RV-10:** hiding `<body>` until JS runs breaks NFR-09 (content must be visible without JavaScript). If the script fails, the page stays blank.

## Additional finding while applying the fixes
**RV-11 (found by the agent, accepted).** The privacy statement said "This website uses no cookies". InfinityFree's
free hosting runs its own anti-bot check, which can set a technical cookie that the site owner does not control.
The statement was changed in all three languages to "This website itself uses no cookies … the free hosting provider
may set its own technical cookie", so the site makes no false claim.

**Summary:** 7 accepted (RV-01, 02, 04, 05, 07, 08, 11) · 1 accepted for deployment (RV-03) · 1 corrected (RV-06) · 2 rejected (RV-09, RV-10).
Evidence: `docs/evidence/smoke-test-2026-12-06.txt` (26/26 checks passed, 0 console errors).
