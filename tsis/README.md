# Daryn Nursadyk — personal website (TSIS #01, Software Engineering)

A static personal website in **Kazakh, Russian and English**, built with an AI coding assistant
(vibe coding) and hosted on InfinityFree.


## Structure

```
index.html          Home: intro + future plans
education.html      KBTU, major (Information Systems), high school, completed subjects
activities.html     Hobbies (dombra), extracurricular activities (Tumar Orchestra)
projects.html       Projects / evidence of skills
contact.html        Contact form (mailto), professional links, privacy statement
404.html            Error page
css/style.css       All styles (mobile-first breakpoints at 52rem)
js/translations.js  All texts in kk / ru / en (content separated from markup)
js/i18n.js          Language detection, switching and saving (localStorage + ?lang=)
js/main.js          Mobile menu, reveal animation
js/contact.js       Form validation + mailto
tools/check-i18n.js Checks every translation key exists in all three languages
tools/smoke-test.cjs Headless browser test (Playwright): languages, form, mobile, no-JS
docs/               Report material, diagrams, AI log
```

## Run locally

No build step and no dependencies.

```sh
python3 -m http.server 8000   # then open http://localhost:8000
node tools/check-i18n.js      # translation completeness check
# browser smoke test (needs Playwright): serve on port 8765, then
node tools/smoke-test.cjs <path-to-playwright-package>
```

## Deploy

Upload everything except `docs/`, `tools/`, `README.md`, `AGENTS.md` into `htdocs/` on InfinityFree
(File Manager or FTP). Open the site via `https://`.

## License

Code: MIT. Personal text and photos: © Daryn Nursadyk, all rights reserved.
No third-party libraries or fonts are used.
