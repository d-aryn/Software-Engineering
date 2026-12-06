# T5. Multilingual and accessible experience

## 5.1 Language coverage
| What is translated | kk | ru | en | Where |
|--------------------|----|----|----|-------|
| All page content (intro, education, subjects, activities, projects, plans, privacy) | ✅ | ✅ | ✅ | `js/translations.js` |
| Navigation labels, menu button, skip link, footer | ✅ | ✅ | ✅ | `nav.*`, `ui.*` |
| Buttons (Send, Back to home, language buttons' accessible names) | ✅ | ✅ | ✅ | `contact.send`, `notfound.back`, `aria-label` |
| Form validation and status messages | ✅ | ✅ | ✅ | `contact.err.*`, `contact.ok` |
| Email subject created by the form | ✅ | ✅ | ✅ | `contact.subject` |
| Page metadata: `<title>` and `<meta name="description">` for all 6 pages | ✅ | ✅ | ✅ | `meta.*` |
| ARIA labels (navigation, language group) | ✅ | ✅ | ✅ | `ui.navLabel`, `ui.langLabel` |

Completeness is checked automatically: `node tools/check-i18n.js` → *113 keys used, 113 keys defined, 0 problem(s)*.

## 5.2 Switching without getting lost
- The ҚАЗ / РУС / ENG switch is in the header of **every** page, including 404, and visible without scrolling on mobile.
- Switching keeps the visitor **on the same page** and the same scroll position (no reload).
- The choice is remembered (localStorage) **and** written into the URL and every internal link (`?lang=ru`), so it also
  survives when storage is blocked and when a link is shared (review fix RV-01).
- The same page structure and section order is used in all languages; terms are consistent
  (e.g. "Information Systems / Ақпараттық жүйелер / Информационные системы" everywhere).

## 5.3 Encoding and language declaration
- Every page starts with `<meta charset="UTF-8">`; `.htaccess` adds `AddDefaultCharset UTF-8` on the server.
- `<html lang>` is set to `kk`, `ru` or `en` on every switch (screen readers change pronunciation; browsers pick correct hyphenation and fonts).
- Kazakh-specific letters (ә ғ қ ң ө ұ ү һ і) appear in the content, e.g. "Нұрсадық", "Ақпараттық", "Қазақша". Check on the deployed site: TC-06.

## 5.4 Translation review
The AI assistant produced the first translations. On 06.12.2026 the AI agent (Claude Code) re-read all 113 keys side by side
in kk / ru / en and corrected Kazakh wording; the student, a native Kazakh and Russian speaker, confirms or rejects each change.

| Language | Reviewed by | Corrections made |
|----------|-------------|------------------|
| Kazakh | AI agent (re-read); student to confirm | `act.dombra.text`: apposition reordered ("Мен домбыра тартамын — бұл қазақтың дәстүрлі екі ішекті аспабы"); `act.tumar.text`: club name put in the genitive ("…Tumar Orchestra-ның мүшесі болдым"); `edu.subj.web.desc`: tautology "беттерді беттеу" replaced by "бет макетін жасау" |
| Russian | AI agent (re-read); student to confirm | none |
| English | AI agent (re-read); student to confirm | none |

Notes: the official Kazakh school name was given by the student; a hyphen was added ("лицей-интернаты") and must be
confirmed against the official name. Course names follow the KBTU transcript.

## 5.5 Accessibility features
| Feature | Implementation |
|---------|----------------|
| Skip link | First focusable element; target `<main tabindex="-1">` (RV-04) |
| Keyboard | All controls are native `<a>`/`<button>`/form fields; visible `:focus-visible` outline; Escape closes the mobile menu and returns focus |
| Screen readers | Landmarks, `aria-current="page"`, `aria-expanded` on menu, `aria-pressed` on language buttons, full language names as `aria-label` (RV-05), errors linked with `aria-describedby` and announced with `aria-live` |
| Forms | Every field has a `<label>`; `aria-invalid` on errors; focus moves to the first invalid field |
| Contrast | Text #1f2328 and accent #0e5e6f on #f7f3ec background (both well above 4.5:1) |
| Motion | Reveal animation disabled with `prefers-reduced-motion` |
| Touch targets | Language buttons 40 × 44 px; menu links ≥ 44 px tall on mobile (RV-06) |
| Without JavaScript | All content and navigation visible in English (D-01 fix, TC-19) |
| Images | No content images are used; any future image must have `alt` text (AGENTS.md rule) |
