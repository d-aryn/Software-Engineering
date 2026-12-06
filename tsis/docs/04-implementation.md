# T4. Vibe-coded implementation

## 4.1 AI coding assistant
| Item | Value |
|------|-------|
| Vibe coding tool | **Claude Code** (VS Code extension), free/included tier, no subscription bought for this task |
| Model | **Claude Opus 5.5** (shown in the tool) |
| Dates | 05.12.2026 – 06.12.2026 |
| Working folder | `~/Desktop/SE/tsis` |

## 4.2 Initial prompt and first usable output
The first prompt asked the assistant to read the assignment PDF and explain it (planning, see AI log #1).
The **initial implementation prompt** (exact, in Russian) was:

> «моя специальность это информационные системы, хобби игра на домбре, достижение потом проекты тоже потом крч сначало каркас делай потом остальное сделаем»
>
> *(Translation: "my major is Information Systems, my hobby is playing the dombra, achievements later, projects later too, in short, make the skeleton first and we will do the rest later.")*

Context the assistant already had from the previous exchange: the full assignment (requirements for content, three
languages, InfinityFree hosting, accessibility, privacy rules).

**First usable output (iteration 1, 05.12.2026):** a working static skeleton with
- 6 pages (`index`, `education`, `activities`, `projects`, `contact`, `404`) sharing one header, navigation and footer;
- `js/translations.js` with all strings in kk / ru / en and `js/i18n.js` for switching and remembering the language;
- responsive CSS with a mobile menu, reveal animation and `prefers-reduced-motion` support;
- a contact form with translated validation messages;
- `README.md`, `AGENTS.md`, `.htaccess`, and `tools/check-i18n.js` (translation completeness check, 66 keys, 0 problems).

Unknown personal content was left as visible "To be added" markers instead of being invented.
The complete text of this output (every file as generated) is preserved in the AI conversation export (`03_AI_Evidence.pdf`).
*Note: the Git repository was created by the student after the first iteration, so the first output is preserved through the conversation export rather than a first commit.*

## 4.3 Implementation overview
| Layer | Files | Notes |
|-------|-------|-------|
| Structure | `*.html` | Semantic elements: `header`, `nav`, `main`, `section`, `article`, `footer`, `dl` for subjects; English text as no-JS fallback |
| Presentation | `css/style.css` | CSS variables (design tokens), one breakpoint at 52rem, no framework |
| Content | `js/translations.js` | 113 keys × 3 languages |
| Behaviour | `js/i18n.js`, `js/main.js`, `js/contact.js` | Vanilla JavaScript, no dependencies, no build step |
| Server config | `.htaccess` | UTF-8, custom 404, no directory listing, security headers, HTTPS redirect |
| Quality tools | `tools/check-i18n.js`, `tools/smoke-test.cjs` | Translation check; headless browser test (Playwright) |

No PHP is used: InfinityFree's free plan blocks outgoing mail, and the site needs no server logic (see DD-02, DD-03).

## 4.4 Repository
- Repository: **GitHub, link: _<add link>_** (created and committed by the student).
- `README.md`: purpose, structure, how to run locally, how to test, how to deploy, licence.
- `AGENTS.md`: scope, hard rules for AI agents (all strings in three languages, never invent facts, never publish private data, no third-party code), commands, acceptance criteria.
- Diagram sources: `docs/diagrams/*.mmd` (Mermaid).
- Licence: code MIT; personal text © Daryn Nursadyk; no third-party assets.

## 4.5 Inspection and clean-up of generated code
| Check | Result |
|-------|--------|
| Unused code | Removed after content was filled: `ui.todo` key, `.todo` CSS rule, `contact.unavailable` branch (review RV-08). `check-i18n.js`: 113 keys used, 113 defined. |
| Placeholder text | None left: all "To be added" markers replaced with real content (`grep 'class="todo"'` returns nothing). |
| Fabricated claims | The student has no formal achievements yet, so the Achievements section was **removed** rather than filled. The task-tracker project does not mention the AppSheet version because no evidence of it exists. Subject names are copied from the student's transcript; grades and student ID were deliberately left out. |
| Exposed secrets | None: no API keys, tokens or passwords in any file. Hosting and GitHub passwords were never given to the AI. |
| Dependencies | Zero runtime dependencies, no CDN, no web fonts. Playwright is used only locally for testing and is not deployed. |
| Bugs found in AI output | D-01 (content hidden without JS), D-03 (language links not re-tagged on second switch); both fixed and verified (see T6). |
