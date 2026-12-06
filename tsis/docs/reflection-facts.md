# Facts for the reflection (prepared by the AI agent: NOT the reflection itself)

The reflection (section 9, 400–600 words) and the "Student evaluation" fields in 03_AI_Evidence must be written by
the student. This sheet only lists what happened, so the student can check it and give their own opinion.

## What the AI did well (facts)
- Built the 6-page skeleton with kk/ru/en switching in the first exchange.
- Found its own bug in the first version: content was hidden when JavaScript was off (D-01).
- Ran checks: smoke test (34 checks), Lighthouse 100/100/100 after fixes, W3C validator with 0 errors.

## Where the AI was wrong (facts)
- D-03: its own review fix (RV-01) broke language links on the second switch; caught by its browser test.
- D-05: it claimed the language-button labels met WCAG 2.5.3; Lighthouse proved this wrong.
- D-06 / D-07: missing favicon and a validator warning were only found when real tools were run.
- Lesson: the AI's statements about its own code had to be checked with tools.

## Where the student decided (facts)
- Gave the real data: major, school, Tumar Orchestra, current year, plans, list of subjects.
- Asked whether the content could be invented; the AI refused because the assignment requires truthful information. Only real data was used.
- Removed grades and the ID from the transcript screenshot before anything was published.
- Accepted or rejected each review finding (RV-01…RV-11): RV-09 and RV-10 rejected.
- Uploaded the site to InfinityFree. The AI could not use the File Manager because the browser extension timed out.

## Questions to answer in your own words
1. What would you have done differently without AI? What was faster, and what was slower?
2. Which AI mistake surprised you most, and how would you catch it next time?
3. What did you learn about i18n, accessibility, testing or hosting?
4. Is it fair to call this site "your" work? What part was yours?
5. What would you improve next (for example, server-side includes for the header, or a real contact backend)?

## Student evaluation fields (03_AI_Evidence), per exchange
For each exchange, write 1–2 lines:
- **Output used:** what you kept.
- **Problems found:** what was wrong.
- **Changes I made / verification:** what you did yourself.

The `docs/ai-log.md` table is a summary you can use.
