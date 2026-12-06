#!/usr/bin/env python3
"""
Builds docs/report/01_Report.html from the markdown files in docs/.
Then render to PDF with:  node tools/render-pdf.cjs <path-to-playwright>
Only a small markdown subset is supported (headings, paragraphs, lists, tables,
blockquotes, code blocks, bold/italic/code/links) - enough for these docs.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = DOCS / "report"
OUT.mkdir(exist_ok=True)

SECTIONS = [
    "01-requirements.md",
    "02-content-privacy-ethics.md",
    "03-design.md",
    "04-implementation.md",
    "05-multilingual-accessibility.md",
    "06-testing.md",
    "07-agentic-review.md",
    "08-deployment.md",
    "09-reflection.md",
]
DIAGRAMS = [
    ("sitemap.mmd", "Figure 3.1 Sitemap"),
    ("sequence-language-switch.mmd", "Figure 3.2 Sequence diagram: switching the language"),
    ("component.mmd", "Figure 3.3 Component diagram"),
    ("class-js-modules.mmd", "Figure 3.4 Class view of the JavaScript modules"),
]
SCREENSHOTS = {
    "06-testing.md": [
        "Fig. 6.2 TC-10/TC-13 Contact form errors after switching to Kazakh (live site)",
        "Fig. 6.3 TC-14/TC-21 Lighthouse report, live site, mobile (before fixes D-05, D-06)",
        "Fig. 6.6 TC-17 Contact form in WebKit (Safari engine), 360 px, live site after the D-08 fix",
    ],
    "08-deployment.md": [
        "Fig. 8.1 Home page, Kazakh, desktop, address bar with https://",
        "Fig. 8.2 Home page, Russian, desktop",
        "Fig. 8.3 Home page, English, desktop",
        "Fig. 8.4 Education page, mobile 360 px",
        "Fig. 8.5 Mobile menu open",
        "Fig. 8.6 Custom 404 page",
        "Fig. 8.7 Files in htdocs (File Manager, no account details visible)",
    ],
}


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)
    return text


def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            out.append("<pre>" + html.escape("\n".join(buf)) + "</pre>")
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1)) + 1  # file "#" becomes <h2>; <h1> is the report title
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            t = ["<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells(rows[0])) + "</tr></thead><tbody>"]
            for r in rows[2:]:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(r)) + "</tr>")
            out.append("".join(t) + "</tbody></table>")
            continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").strip())
                i += 1
            paras = "\n".join(buf).split("\n\n")
            out.append("<blockquote>" + "".join(f"<p>{inline(p)}</p>" for p in paras if p.strip()) + "</blockquote>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            items = []
            while i < len(lines) and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or (lines[i].startswith("  ") and items)):
                if re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                    items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if not line.strip():
            i += 1
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|```|\s*([-*]|\d+\.)\s)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


IMG = OUT / "img"


def placeholder(caption: str) -> str:
    """Embeds docs/report/img/fig-6-1.png (etc.) if it exists, otherwise leaves an empty slot."""
    num = re.match(r"Fig\. (\d+)\.(\d+)", caption)
    fname = f"fig-{num.group(1)}-{num.group(2)}.png" if num else ""
    if fname and (IMG / fname).exists():
        return f'<figure class="shot"><img src="img/{fname}" alt="{html.escape(caption)}"><figcaption>{html.escape(caption)}</figcaption></figure>'
    return f'<figure class="shot"><div class="slot">Insert screenshot: docs/report/img/{fname}</div><figcaption>{html.escape(caption)}</figcaption></figure>'


body = []
for name in SECTIONS:
    md = (DOCS / name).read_text(encoding="utf-8")
    body.append(f'<section class="chapter">{md_to_html(md)}')
    if name == "03-design.md":
        body.append("<h3>Rendered diagrams</h3>")
        for f, cap in DIAGRAMS:
            src = (DOCS / "diagrams" / f).read_text(encoding="utf-8")
            src = "\n".join(l for l in src.splitlines() if not l.startswith("%%"))
            body.append(f'<figure class="diagram"><pre class="mermaid">{html.escape(src)}</pre><figcaption>{cap} (source: <code>docs/diagrams/{f}</code>)</figcaption></figure>')
    for cap in SCREENSHOTS.get(name, []):
        body.append(placeholder(cap))
    body.append("</section>")

ai_log = (DOCS / "ai-log.md").read_text(encoding="utf-8")
smoke = (DOCS / "evidence" / "smoke-test-2026-12-06.txt").read_text(encoding="utf-8")
body.append('<section class="chapter"><h2>Appendix A. AI-use record</h2>' + md_to_html(ai_log.split("\n", 1)[1]) +
            "<p>Full prompts and responses: <code>03_AI_Evidence.pdf</code>.</p></section>")
body.append('<section class="chapter"><h2>Appendix B. Automated test output</h2><pre>' + html.escape(smoke) + "</pre>")
for extra in ["live-test-2026-12-06.txt", "quality-checks-2026-12-06.txt"]:
    body.append(f"<h3>{extra}</h3><pre>" + html.escape((DOCS / "evidence" / extra).read_text(encoding="utf-8")) + "</pre>")
body.append("</section>")

cover = """
<section class="cover">
  <p class="kicker">Kazakh-British Technical University · Software Engineering</p>
  <h1>TSIS #01: Vibe-Coded Personal Website</h1>
  <p class="sub">Report (01_Report.pdf)</p>
  <table class="meta">
    <tr><th>Student</th><td>Nursadyk Daryn</td></tr>
    <tr><th>Programme</th><td>Information Systems, 3rd year</td></tr>
    <tr><th>Public URL</th><td>https://daryn.42web.io</td></tr>
    <tr><th>Repository</th><td>https://github.com/d-aryn/Software-Engineering (folder tsis/)</td></tr>
    <tr><th>Final commit</th><td>5ec8287 (website code)</td></tr>
    <tr><th>Vibe coding tool</th><td>Claude Code (VS Code extension), model Claude Opus 5.5</td></tr>
    <tr><th>Hosting</th><td>InfinityFree, free subdomain</td></tr>
    <tr><th>Date</th><td>06.12.2026</td></tr>
  </table>
  <h2 class="toc-title">Contents</h2>
  <ol class="toc">
    <li>Requirements baseline and Agile plan</li><li>Content, privacy and ethical review</li>
    <li>Software design and UML</li><li>Vibe-coded implementation</li>
    <li>Multilingual and accessible experience</li><li>Testing, security and quality</li>
    <li>AI workflow and agentic code review</li><li>Deployment and launch</li><li>Reflection</li>
    <li>Appendices: AI-use record, automated test output</li>
  </ol>
</section>
"""

CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1f2328; }
h1 { font-size: 24pt; margin: 0 0 6pt; color: #0a4652; }
h2 { font-size: 15pt; color: #0e5e6f; border-bottom: 2px solid #0e5e6f; padding-bottom: 3pt; margin-top: 0; }
h3 { font-size: 12pt; color: #0a4652; margin-top: 14pt; }
h4, h5 { font-size: 10.5pt; margin-top: 10pt; }
.chapter { break-before: page; }
.cover { padding-top: 40mm; }
.kicker { color: #9a5216; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; font-size: 9pt; }
.sub { font-size: 13pt; color: #555e69; margin-bottom: 18pt; }
.meta { width: auto; } .meta th { text-align: left; width: 40mm; background: none; }
.toc-title { margin-top: 24pt; border: 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 8.6pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #cfc8bb; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #efe9df; }
code { font-family: Menlo, Consolas, monospace; font-size: 8.5pt; background: #f2eee7; padding: 0 2pt; border-radius: 2pt; }
pre { font-family: Menlo, Consolas, monospace; font-size: 7.8pt; background: #f7f3ec; border: 1px solid #e3dccf; padding: 6pt; white-space: pre-wrap; page-break-inside: avoid; }
pre.mermaid { background: #fff; border: 0; text-align: center; }
blockquote { margin: 6pt 0; padding: 4pt 10pt; border-left: 3px solid #9a5216; background: #faf7f2; }
figure { margin: 10pt 0; page-break-inside: avoid; }
figcaption { font-size: 8.5pt; color: #555e69; text-align: center; margin-top: 3pt; }
.shot img { max-width: 100%; max-height: 120mm; display: block; margin: 0 auto; border: 1px solid #cfc8bb; }
.shot .slot { height: 55mm; border: 2px dashed #9a5216; display: flex; align-items: center; justify-content: center; color: #9a5216; font-weight: 600; }
a { color: #0e5e6f; }
"""

doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>TSIS #01 Report: Nursadyk Daryn</title>
<style>{CSS}</style>
<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js"></script>
<script>mermaid.initialize({{ startOnLoad: true, theme: "neutral", securityLevel: "strict" }});</script>
</head><body>
{cover}
{''.join(body)}
</body></html>"""

(OUT / "01_Report.html").write_text(doc, encoding="utf-8")
print("wrote", OUT / "01_Report.html")
