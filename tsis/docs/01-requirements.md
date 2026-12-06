# T1. Requirements baseline and Agile plan

## 1.1 Project vision
A small, trustworthy personal website that presents Daryn Nursadyk, an Information Systems student at
Kazakh-British Technical University (KBTU), in **Kazakh, Russian and English**, on desktop and mobile.

## 1.2 Target audience and user goals

| Audience | Goal on the site |
|----------|------------------|
| Course teacher / teaching assistants | Check the required content, the three languages and the engineering evidence |
| Potential employers / internship recruiters | Quickly see education, skills, projects and a way to get in touch |
| Classmates and university community | Learn about interests (dombra), activities and projects |
| Family and friends (Kazakh/Russian speakers) | Read the site in their own language |

## 1.3 Scope
**In scope:** 5 content pages + 404 page; kk/ru/en for all texts, navigation, buttons, validation messages
and page metadata; responsive layout; contact form (client-side, mailto); privacy statement;
deployment on InfinityFree free subdomain over HTTPS.

**Exclusions (out of scope):** login/authentication and private areas; server-side database; blog or CMS;
analytics, cookies, advertising; comments; paid hosting or domain; languages beyond kk/ru/en.

## 1.4 Constraints
- Free InfinityFree hosting only (static files + PHP, no outgoing PHP `mail()`, shared server, possible downtime).
- No purchases: hosting, domain or AI subscriptions. Free AI tiers only.
- Individual work; deadline 06.12.2026 23:59.
- Only truthful information; no ID number, home address, phone, grades or documents.

## 1.5 Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|----|------|-----------|--------|------------|
| R-01 | AI generates false or exaggerated personal claims | High | High | Every fact is supplied by the owner; unknown items stay marked `todo` |
| R-02 | Machine translation is wrong or unnatural in Kazakh | Medium | Medium | Owner reviews all kk/ru texts; one key per string |
| R-03 | Personal data is overshared | Medium | High | Public/private/omitted classification (T2) before publishing |
| R-04 | InfinityFree outage or slow SSL activation | Medium | Medium | Deploy early; keep local copy and Git backup; record limitations |
| R-05 | Missing deadline | Medium | High | Two short iterations, prioritised backlog (MoSCoW) |
| R-06 | Site breaks when JavaScript fails | Low | Medium | English text in HTML as fallback; content visible without JS |

## 1.6 Functional requirements

| ID | Requirement |
|----|-------------|
| FR-01 | The Home page shows a short introduction and a clearly visible language selector. |
| FR-02 | Every page lets the visitor switch between Kazakh, Russian and English with one click. |
| FR-03 | The chosen language is remembered across pages and is reflected in the URL (`?lang=`), so a shared link opens in the same language. |
| FR-04 | The Education page shows KBTU, the major (Information Systems) and the previous high school. |
| FR-05 | The Education page lists completed subjects with short, accurate descriptions. |
| FR-06 | The Hobbies & activities page shows hobbies (dombra) and extracurricular activities (Tumar Orchestra). Achievements are shown only if they are real; none are claimed in this release. |
| FR-07 | The Projects page presents projects or evidence of skills, with links only when they are safe to publish. |
| FR-08 | The Home page shows future study or career plans. |
| FR-09 | The Contact page provides a form that validates name, email and message and shows error messages in the current language. |
| FR-10 | A valid contact form opens the visitor's email app with a prefilled message; no data is stored on the server. |
| FR-11 | Every page links to a privacy statement. |
| FR-12 | Every page has the same main navigation, marks the current page, and on small screens collapses into a menu button. |
| FR-13 | A non-existent URL shows a translated 404 page with a link back to Home. |

## 1.7 Non-functional requirements

| ID | Category | Requirement (measurable) |
|----|----------|--------------------------|
| NFR-01 | Responsiveness | Layout works from 360 px to 1920 px width with no horizontal scrolling. |
| NFR-02 | Usability | Any page is reachable from any other page in one click; the language switch is visible without scrolling. |
| NFR-03 | Accessibility | Text contrast ≥ 4.5:1; all controls usable by keyboard with visible focus; skip link; correct `lang` attribute; `alt` on all images; Lighthouse Accessibility ≥ 90. |
| NFR-04 | Privacy | No cookies, analytics or third-party requests; no ID number, address, phone, grades or documents published. Only the language choice is stored, in localStorage. |
| NFR-05 | Security | Site served over HTTPS; no secrets in the repository; form input validated and length-limited; no server-side processing of visitor data. |
| NFR-06 | Performance | No external libraries or fonts; each page < 200 KB excluding photos; Lighthouse Performance (mobile) ≥ 90. |
| NFR-07 | Maintainability | All visible strings live in `js/translations.js`; `node tools/check-i18n.js` passes; README and AGENTS.md describe structure and commands. |
| NFR-08 | Compatibility | Works in current Chrome, Firefox, Safari and Edge, and on Android/iOS mobile browsers. |
| NFR-09 | Dependability | Without JavaScript the content stays visible (English fallback); a custom 404 page handles wrong URLs; text uses UTF-8. |

## 1.8 User stories and acceptance criteria

**US-01** — As a Kazakh-speaking visitor, I want to switch the site to Kazakh so that I can read it in my language. *(FR-02, FR-03)*
- **AC-01** Given any page shown in English, When I click "ҚАЗ", Then the navigation, content, buttons and page title change to Kazakh and `<html lang="kk">` is set.
- **AC-02** Given I selected Russian on one page, When I open another page from the menu, Then that page opens in Russian.
- **AC-03** Given I copy a URL containing `?lang=en`, When someone opens it, Then the page opens in English.

**US-02** — As a recruiter, I want to see Daryn's university, major and school quickly so that I can judge his background. *(FR-04, FR-05)*
- **AC-04** Given the Home page, When I click "Education", Then I see KBTU, the major "Information Systems" and the previous high school.
- **AC-05** Given the Education page, When I scroll to "Completed subjects", Then each subject has a name and a short description in the current language.

**US-03** — As a classmate, I want to learn about Daryn's hobbies and activities so that I know what he does outside class. *(FR-06)*
- **AC-06** Given the Hobbies & activities page, When it loads, Then I see the hobbies section (dombra) and the extracurricular section (Tumar Orchestra) in the current language.

**US-04** — As a recruiter, I want to see projects so that I can assess practical skills. *(FR-07)*
- **AC-07** Given the Projects page, When it loads, Then each project shows a title, a short description and the technologies used in the current language; source code of graded coursework is not linked.

**US-05** — As a mobile visitor, I want a menu that fits my phone so that I can navigate easily. *(FR-12, NFR-01)*
- **AC-08** Given a 360 px wide screen, When I tap the menu button, Then the links appear in a vertical list and the page has no horizontal scroll.
- **AC-09** Given the mobile menu is open, When I press Escape, Then the menu closes and focus returns to the menu button.

**US-06** — As a visitor, I want to contact Daryn without needing his phone number so that I can reach him safely. *(FR-09, FR-10)*
- **AC-10** Given the empty contact form, When I press "Send", Then an error appears next to each empty field in the current language and focus moves to the first invalid field.
- **AC-11** Given an invalid email such as `abc@`, When I press "Send", Then the message "Please enter a valid email address" (or its kk/ru version) appears.
- **AC-12** Given all fields are valid, When I press "Send", Then my email app opens with the message prefilled.

**US-07** — As a privacy-conscious visitor, I want to know what data the site collects so that I can trust it. *(FR-11, NFR-04)*
- **AC-13** Given any page, When I click "Privacy" in the footer, Then I see the privacy statement in the current language.

**US-08** — As a visitor who followed a broken link, I want a helpful error page so that I am not lost. *(FR-13)*
- **AC-14** Given the deployed site, When I open a non-existent URL, Then I see the translated 404 page with a link back to Home.

**US-09** — As a keyboard user, I want to navigate without a mouse so that the site is accessible to me. *(NFR-03)*
- **AC-15** Given any page, When I press Tab once, Then a "Skip to main content" link appears, and every following control shows a visible focus outline.

## 1.9 Prioritised backlog (MoSCoW)

| # | Item | Stories / reqs | Priority | Iteration | Status |
|---|------|----------------|----------|-----------|--------|
| B-01 | Page skeleton, shared navigation, footer | FR-12 | Must | 1 | Done |
| B-02 | kk/ru/en dictionary and language switcher with memory | US-01, FR-02, FR-03 | Must | 1 | Done |
| B-03 | Responsive layout and mobile menu | US-05, NFR-01 | Must | 1 | Done |
| B-04 | Contact form with translated validation | US-06 | Must | 1 | Done |
| B-05 | Privacy statement and 404 page | US-07, US-08 | Must | 1 | Done |
| B-06 | Real content: education, subjects | US-02 | Must | 2 | Done |
| B-07 | Real content: hobbies, activities | US-03 | Must | 2 | Done |
| B-08 | Projects and future plans | US-04, FR-08 | Must | 2 | Done (3 projects, plans) |
| B-09 | Deployment to InfinityFree over HTTPS | NFR-05 | Must | 2 | To do |
| B-10 | Testing, agentic review and fixes | T6, T7 | Must | 2 | To do |
| B-11 | Accessibility polish (Lighthouse ≥ 90) | NFR-03 | Should | 2 | To do |
| B-12 | Profile photo with alt text | — | Could | 2 | To do |
| B-13 | Fourth language, dark theme | — | Won't (this release) | — | — |

## 1.10 Iterations

| Iteration | Dates | Goal | Delivered |
|-----------|-------|------|-----------|
| 1 | 05.12.2026 | Working trilingual skeleton | B-01 … B-05, README, AGENTS.md, i18n check script |
| 2 | 06.12.2026 | Real content, deployment, testing, review, report | B-06 … B-11 |

## 1.11 Changes after teacher supervision checkpoints
No supervision checkpoints took place during this project.

| Checkpoint | Date | Feedback received | What changed |
|------------|------|-------------------|--------------|
| #01 Requirements approval | — | No checkpoint held | — |
| #02 Design approval | — | No checkpoint held | — |
| #03 Prototype review | — | No checkpoint held | — |
| #04 Quality review | — | No checkpoint held | — |
| #05 Launch review | — | No checkpoint held | — |
