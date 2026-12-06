#!/usr/bin/env python3
"""
Builds docs/report/03_AI_Evidence.html from the local Claude Code transcript (JSONL).
Keeps the exact user prompts and the assistant's complete text replies; tool calls are listed
as actions (tool + file/command). Images and system/IDE tags are not copied: one image was a
university transcript with private data.
Usage: python3 tools/build-ai-evidence.py <session.jsonl>
Render: node tools/render-pdf.cjs <playwright> docs/report/03_AI_Evidence.html docs/report/03_AI_Evidence.pdf
"""
import html
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "report" / "03_AI_Evidence.html"
TZ = timezone(timedelta(hours=5))  # Almaty

STRIP = re.compile(r"<(system-reminder|ide_opened_file|ide_selection|browser_instruction|command-[a-z-]+)>.*?</\1>", re.S)

# Stage labels for the assignment's required categories (by exchange number, filled after reading the log).
STAGES = {
    1: "Planning (reading the assignment)", 2: "Implementation: first version (skeleton)", 3: "Planning (truthful content)",
    4: "Planning (evidence)", 5: "Planning (running locally)", 6: "Planning (remaining work)",
    7: "Planning / design documentation (T1, T2, T3, T6)", 8: "Implementation: content", 9: "Implementation: content (projects, plans)",
    10: "Implementation: content (subjects)", 11: "Review (agentic code review)", 12: "Refactoring + debugging (review fixes, D-03)",
    13: "Planning (browser automation)", 14: "Deployment (tool setup)", 15: "Deployment (tool setup)", 16: "Deployment",
    17: "Deployment", 18: "Deployment", 19: "Testing (live site) / debugging (HTTPS)", 20: "Documentation (report)",
    21: "Testing (live site, security headers) / deployment", 22: "Testing (Lighthouse, W3C, keyboard) + debugging (D-05…D-07)",
    23: "Review (translation review)", 24: "Documentation (reflection: AI declined to ghost-write)",
    25: "Testing (cross-browser, TC-17) + debugging (D-08)", 26: "Deployment (release record)", 27: "Deployment (explanation)",
    28: "Deployment (explanation)", 29: "Testing (live re-check after upload)", 30: "Documentation (figures, section 6.3)",
    31: "Documentation (reflection from the student's answers)",
}

# Evaluation rows: prefilled by the AI agent from the session log (output used, problems, what the student did).
EVAL = {
    1: ("Summary of the TSIS PDF and a plan", "—", "Compared the summary with the PDF slides"),
    2: ("6-page skeleton, kk/ru/en i18n, CSS, form", "Content hidden without JavaScript (D-01), found by the AI's self-review", "Gave my major and hobby; checked the pages in the browser"),
    3: ("Advice to use only real information", "I asked whether facts could be invented; the AI said no (truthful info required)", "Decided to give real data; git left to me"),
    4: ("List of required screenshots", "—", "—"),
    5: ("How to run the site locally", "—", "Ran it with python3 -m http.server"),
    6: ("List of remaining tasks", "—", "Chose to start the documentation"),
    7: ("Docs 01, 02, 03, 06 and Mermaid diagrams", "Test results left 'Not run yet' instead of being invented", "Read against the assignment slides"),
    8: ("School, Tumar Orchestra, email on the site", "Achievements section removed (nothing real to show)", "Gave the facts myself"),
    9: ("Project descriptions from my coursework folders, plans", "—", "Confirmed the project descriptions and my year"),
    10: ("Subject list from my transcript (names only)", "Transcript contained ID and grades: not published", "Checked that no grades/ID appear on the site"),
    11: ("11 review findings RV-01…RV-11", "Some findings conflicted with my requirements", "Accepted the proposed decisions; RV-09, RV-10 rejected"),
    12: ("Review fixes applied", "AI's own RV-01 fix broke links on the 2nd switch (D-03)", "Fixed after the browser test; smoke test passed"),
    13: ("Explanation of browser automation", "—", "Installed the browser extension"),
    14: ("Extension connection check", "—", "—"),
    15: ("Opened InfinityFree pages", "Extension could not take screenshots (timeouts)", "Logged in myself"),
    16: ("—", "Extension timeouts in the File Manager", "Uploaded the files myself"),
    17: ("—", "Zip upload did not extract the first time", "Re-uploaded"),
    18: ("—", "htdocs showed only the placeholder file", "Re-uploaded"),
    19: ("Live test, HTTPS diagnosis", "HTTPS first returned an empty reply", "Checked the SSL page; HTTPS later worked"),
    20: ("Report builder and PDF", "—", "Reviewed the report"),
    21: ("Security headers verified on live pages", "First response is the host's anti-bot page, without headers", "—"),
    22: ("Lighthouse, W3C, keyboard and mailto checks; D-05…D-07 fixed", "AI's earlier WCAG 2.5.3 claim was wrong (D-05)", "AI declined to record its checks as mine; accepted"),
    23: ("Translation review: 3 Kazakh phrases fixed", "Browser extension failed again", "Confirm the Kazakh changes"),
    24: ("Facts sheet for the reflection", "AI declined to write the reflection in my name", "Answered the questions myself (exchange 31)"),
    25: ("Cross-browser test in Chromium, WebKit, Firefox; D-08 fixed", "Focused field hidden under the header in WebKit (D-08)", "Allowed the browser engine download"),
    26: ("Repository link and commit in the report", "—", "Created the GitHub repository and commits myself"),
    27: ("Explanation of htdocs", "—", "—"),
    28: ("Advice: overwrite, no need to delete", "—", "Uploaded the new files"),
    29: ("Live re-check: 12/12 files identical, redirect works", "Wrong SSL statement in section 8 corrected", "Uploaded the files myself"),
    30: ("htdocs figure, section 6.3 updated", "—", "Teacher said orally that the test with another person was not required"),
    31: ("Reflection text from my answers", "—", "Gave the answers; checked the text"),
}


def clean(text):
    return STRIP.sub("", text).strip()


def main(path):
    records = [json.loads(l) for l in open(path, encoding="utf-8")]
    exchanges, cur = [], None
    model = None
    for d in records:
        t = d.get("type")
        if t == "user" and not d.get("isSidechain"):
            content = d.get("message", {}).get("content")
            if isinstance(content, str):
                blocks = [{"type": "text", "text": content}]
            else:
                blocks = content or []
            if any(b.get("type") == "tool_result" for b in blocks):
                continue  # tool output, not a human prompt
            texts, images = [], 0
            for b in blocks:
                if b.get("type") == "text":
                    c = clean(b["text"])
                    if c and not c.startswith("[Image"):
                        texts.append(c)
                elif b.get("type") == "image":
                    images += 1
            if not texts and not images:
                continue
            if texts and all(x.startswith(("Base directory for this skill", "This session is being continued")) or x == "Tool loaded." for x in texts):
                continue  # internal skill/tool loading messages, not typed by the student
            cur = {"time": d.get("timestamp"), "prompt": "\n\n".join(texts), "images": images, "replies": [], "actions": []}
            exchanges.append(cur)
        elif t == "assistant" and cur is not None and not d.get("isSidechain"):
            model = model or d.get("message", {}).get("model")
            for b in d.get("message", {}).get("content", []) or []:
                if b.get("type") == "text" and b["text"].strip():
                    cur["replies"].append(b["text"].strip())
                elif b.get("type") == "tool_use":
                    inp = b.get("input", {})
                    what = inp.get("file_path") or inp.get("description") or inp.get("url") or inp.get("query") or inp.get("skill") or inp.get("action") or ""
                    cur["actions"].append(f"{b.get('name')}: {what}")
    return exchanges, model


def fmt_time(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(TZ).strftime("%d.%m.%Y %H:%M")
    except Exception:
        return ts or ""


def md_light(text):
    """Very small markdown → HTML for replies (paragraphs, code, bold, lists, tables kept as text)."""
    esc = html.escape(text)
    esc = re.sub(r"```[a-z]*\n(.*?)```", lambda m: "<pre>" + m.group(1) + "</pre>", esc, flags=re.S)
    esc = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", esc)
    esc = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", esc)
    return esc.replace("\n", "<br>")


def build(path):
    exchanges, model = main(path)
    rows = []
    for n, ex in enumerate(exchanges, 1):
        img = f'<p class="note">[{ex["images"]} image(s) attached by the student, not reproduced here; one was a university transcript containing private data]</p>' if ex["images"] else ""
        actions = ""
        if ex["actions"]:
            items = "".join(f"<li>{html.escape(a)}</li>" for a in ex["actions"][:60])
            more = f"<li>… {len(ex['actions']) - 60} more</li>" if len(ex["actions"]) > 60 else ""
            actions = f"<details open><summary>Actions taken by the agent ({len(ex['actions'])} tool calls)</summary><ul class='actions'>{items}{more}</ul></details>"
        reply = "<hr>".join(md_light(r) for r in ex["replies"]) or "<em>(no text reply)</em>"
        rows.append(f"""
<section class="ex">
  <h2>Exchange {n} <span class="time">{fmt_time(ex['time'])}</span></h2>
  <h3>Prompt (exact)</h3><blockquote>{html.escape(ex['prompt']) or '<em>(image only)</em>'}</blockquote>{img}
  <h3>Response (complete text)</h3><div class="reply">{reply}</div>
  {actions}
  <h3>Evaluation <span class="time">(prefilled by the AI agent from the session log)</span></h3>
  <table class="eval"><tr><th>Stage</th><td>{html.escape(STAGES.get(n, ""))}</td></tr><tr><th>Output used</th><td>{html.escape(EVAL.get(n, ("", "", ""))[0])}</td></tr>
  <tr><th>Problems found</th><td>{html.escape(EVAL.get(n, ("", "", ""))[1])}</td></tr><tr><th>What the student did / verification</th><td>{html.escape(EVAL.get(n, ("", "", ""))[2])}</td></tr></table>
</section>""")

    doc = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="UTF-8"><title>03_AI_Evidence: Nursadyk Daryn</title>
<style>
@page {{ size: A4; margin: 14mm; }}
body {{ font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif; font-size: 9.5pt; line-height: 1.45; color: #1f2328; }}
h1 {{ color: #0a4652; font-size: 20pt; }} h2 {{ color: #0e5e6f; border-bottom: 2px solid #0e5e6f; font-size: 13pt; }}
h3 {{ font-size: 10pt; color: #9a5216; margin: 10pt 0 3pt; }}
.time {{ font-weight: 400; color: #555e69; font-size: 9pt; }}
.ex {{ break-before: page; }}
blockquote {{ margin: 0; padding: 6pt 10pt; background: #faf7f2; border-left: 3px solid #9a5216; white-space: pre-wrap; }}
.reply {{ border: 1px solid #e3dccf; padding: 6pt 10pt; }}
pre {{ font-family: Menlo, monospace; font-size: 8pt; background: #f7f3ec; padding: 5pt; white-space: pre-wrap; }}
code {{ font-family: Menlo, monospace; font-size: 8.5pt; background: #f2eee7; }}
.actions {{ font-family: Menlo, monospace; font-size: 7.5pt; color: #555e69; columns: 1; }}
details summary {{ font-weight: 600; margin-top: 6pt; }}
table {{ border-collapse: collapse; width: 100%; }} th, td {{ border: 1px solid #cfc8bb; padding: 4pt; text-align: left; vertical-align: top; }}
.eval th {{ width: 40mm; background: #efe9df; }} .eval td {{ height: 14pt; }}
.note {{ color: #555e69; font-style: italic; }}
.summary th {{ background: #efe9df; }}
</style></head><body>
<h1>03_AI_Evidence: AI-use record</h1>
<table class="summary">
<tr><th>Student</th><td>Nursadyk Daryn, Information Systems, KBTU</td></tr>
<tr><th>Assignment</th><td>Software Engineering, TSIS #01: Vibe-Coded Personal Website</td></tr>
<tr><th>Vibe coding tool</th><td>Claude Code (VS Code extension, agentic mode with file, terminal and browser tools)</td></tr>
<tr><th>Model</th><td>{html.escape(model or 'Claude Opus 5.5')} (Claude Opus 5.5)</td></tr>
<tr><th>Period</th><td>{fmt_time(exchanges[0]['time'])} – {fmt_time(exchanges[-1]['time'])} (Asia/Almaty)</td></tr>
<tr><th>Exchanges</th><td>{len(exchanges)}</td></tr>
<tr><th>Source</th><td>Exported from the local Claude Code session log. Prompts are exact; replies are the assistant's complete text;
tool calls are listed as actions (tool + file or command) instead of full tool output. Attached images are not reproduced.</td></tr>
</table>
<h2>Mapping to the required categories</h2>
<p>See <code>docs/ai-log.md</code> and the "Stage" row of each exchange. Required: planning, implementation, testing, debugging, refactoring, review.</p>
{''.join(rows)}
</body></html>"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({len(exchanges)} exchanges, model {model})")
    for n, ex in enumerate(exchanges, 1):
        print(f"{n:2d} {fmt_time(ex['time'])}  {ex['prompt'][:70].replace(chr(10), ' ')!r}  img={ex['images']} replies={len(ex['replies'])} actions={len(ex['actions'])}")


if __name__ == "__main__":
    build(sys.argv[1])
