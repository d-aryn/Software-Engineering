# T3. Software design and UML

Editable diagram sources (Mermaid) are in `docs/diagrams/`. They render on GitHub and in https://mermaid.live.

| Diagram | File | Assignment item |
|---------|------|-----------------|
| Sitemap | `sitemap.mmd` | Sitemap |
| Sequence: language switching | `sequence-language-switch.mmd` | Use-case **or sequence** diagram |
| Component diagram | `component.mmd` | **Component** or class diagram |
| Class view of JS modules (extra) | `class-js-modules.mmd` | — |

## 3.1 Sitemap
Flat structure: every page is one click from every other page through the shared navigation bar.

```
Home (index.html)
├── Education (education.html)
├── Hobbies & activities (activities.html)
├── Projects (projects.html)
└── Contact (contact.html)  ← footer "Privacy" link on every page → contact.html#privacy
404 (404.html)  → Home
```

## 3.2 Low-fidelity wireframes

**Desktop (≥ 52rem / 832 px)**
```
+--------------------------------------------------------------------------+
| ● Daryn Nursadyk   Home Education Hobbies Projects Contact  [ҚАЗ|РУС|ENG] |
+--------------------------------------------------------------------------+
|  INFORMATION SYSTEMS · KBTU                                              |
|  Hi, I'm Daryn                          (large heading)                  |
|  Short introduction paragraph ...                                        |
|                                                                          |
|  Explore                                                                 |
|  +-------------+ +-------------+ +-------------+ +-------------+         |
|  | Education   | | Hobbies     | | Projects    | | Contact     |         |
|  | short text  | | short text  | | short text  | | short text  |         |
|  +-------------+ +-------------+ +-------------+ +-------------+         |
|                                                                          |
|  Future plans                                                            |
|  paragraph ...                                                           |
+--------------------------------------------------------------------------+
| © 2026 Daryn Nursadyk · Privacy                                          |
+--------------------------------------------------------------------------+
```

**Mobile (360 px)**
```
+------------------------------+
| ● Daryn N.  [Menu] [ҚАЗ|РУС|ENG]
+------------------------------+
|  (menu open:)                |
|  Home                        |
|  Education                   |
|  Hobbies & activities      |
|  Projects                    |
|  Contact                     |
+------------------------------+
| INFORMATION SYSTEMS · KBTU   |
| Hi, I'm Daryn                |
| Intro text ...               |
| +--------------------------+ |
| | Education                | |
| +--------------------------+ |
| | Hobbies                  | |   cards stack in one column
| +--------------------------+ |
| | Projects                 | |
| +--------------------------+ |
| | Contact                  | |
| +--------------------------+ |
| Future plans ...             |
+------------------------------+
| © 2026 · Privacy             |
+------------------------------+
```

**Contact page (both sizes):** heading → intro → form (Name, Email, Message, each with an error line
under it, Send button, status line) → Professional links → Privacy statement.

## 3.3 Architecture
- **Type:** static multi-page website (HTML + CSS + vanilla JavaScript). No build step, no backend, no database.
- **Hosting:** InfinityFree (Apache). `.htaccess` sets UTF-8, the custom 404 page and disables directory listing.
- **Separation of concerns:**
  - *Structure:* `*.html`, semantic elements (`header`, `nav`, `main`, `section`, `article`, `footer`), with English text as a fallback.
  - *Presentation:* `css/style.css`, design tokens as CSS variables, one mobile breakpoint (52rem).
  - *Content:* `js/translations.js`, a single dictionary with identical keys for `kk`, `ru`, `en`.
  - *Behaviour:* `js/i18n.js` (languages), `js/main.js` (menu, animation), `js/contact.js` (form).

## 3.4 Page and component structure
Each page = skip link → header (brand, menu button, navigation, language switch) → `main` with page sections →
footer (copyright, Privacy link). Reusable visual components in CSS: `.block` (content panel),
`.card` (link tile on Home), `.item` (entry inside a block), `.subjects` (subject list), `.tags`, `.btn`.

## 3.5 Navigation
The same five links are in every page header; the current page is marked with `aria-current="page"`
(underline + colour). Below 52rem the navigation collapses behind a "Menu" button (`aria-expanded`,
closes on Escape). Without JavaScript, the menu is always shown, so nothing is hidden.

## 3.6 Language-switching mechanism
1. HTML elements carry keys: `data-i18n="nav.home"` for text, `data-i18n-attr="content:meta.home.desc"` for attributes.
2. On load `i18n.js` chooses the language: `?lang=` in the URL → saved choice in `localStorage` → browser language → Kazakh (default).
3. `apply(lang)` sets `<html lang>`, replaces text and attributes (including `<title>` and meta description),
   sets `aria-pressed` on the active button and writes `?lang=` into the URL with `history.replaceState`.
4. Clicking ҚАЗ / РУС / ENG calls `setLang()`, which saves the choice and re-applies it instantly (no reload).
5. A `languagechange` event lets other scripts (contact form) re-translate messages already on screen.
6. `tools/check-i18n.js` fails if any key is missing in any language.

## 3.7 Storage approach
- Only one value is stored: `localStorage["lang"]` in the visitor's own browser. No cookies.
- No server-side storage: the contact form builds a `mailto:` link, so messages travel through the visitor's email app.
- Source code is kept in a Git repository (GitHub) as the backup and version history.

## 3.8 Design decisions and trade-offs

**DD-01. Client-side translation dictionary instead of three copies of every page (`/kk/`, `/ru/`, `/en/`).**
- *Chosen because:* one HTML file per page, so structure cannot drift between languages; switching is instant;
  adding a string means adding one key in three places, enforced by the check script.
- *Trade-off:* search engines and visitors without JavaScript only see the English fallback; there is a short
  flash of English before the translation is applied. Acceptable for a personal site where SEO is not a goal.

**DD-02. `mailto:` contact form instead of a PHP mail form or a third-party form service.**
- *Chosen because:* InfinityFree's free plan blocks PHP `mail()`; a third-party service would send visitor data to
  another company and require an account; `mailto:` stores nothing, so there is no data to leak or spam to filter.
- *Trade-off:* visitors need a configured email app; the destination address is visible in the generated link.
  Mitigated by using a dedicated public address.

**DD-03. Static HTML with a duplicated header/footer instead of PHP `include`.**
- *Chosen because:* pages open locally without a server and behave the same everywhere; nothing to execute on the server.
- *Trade-off:* a navigation change must be made in six files. Mitigated by AGENTS.md rule and the small number of pages.

**DD-04. No CSS framework, web fonts or CDNs.**
- *Chosen because:* zero third-party requests (privacy, NFR-04), small pages (NFR-06), no licences to track.
- *Trade-off:* more hand-written CSS; design relies on system fonts.

## 3.9 Reuse and licences
| Component | Reused? | Licence |
|-----------|---------|---------|
| Site code (HTML/CSS/JS) | Written for this project with AI assistance | MIT (own) |
| Fonts | System fonts, nothing distributed | — |
| Mermaid (docs only, not on the site) | Rendering tool for diagrams | MIT |
| Browser APIs (`localStorage`, `IntersectionObserver`, `URLSearchParams`) | Standard platform | — |
