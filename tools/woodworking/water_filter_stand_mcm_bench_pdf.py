#!/usr/bin/env python3
"""Bench sheet for the mid-century water-filter stand: a printable letter-size PDF built from the plan page.

Reads src/content/docs/docs/woodworking/household/water-filter-stand-mcm.md, reorders it
for the shop (cut list, numbers, drawings, build steps as a checklist, taper jig, finish,
stability, open questions) and writes public/static/woodworking/water-stand-mcm-bench.pdf.
Edit the page, not this script; re-run after the page or the drawings change.

Needs pandoc and weasyprint (brew install pandoc weasyprint).
    python3 tools/woodworking/water_filter_stand_mcm_bench_pdf.py
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
PAGE = os.path.join(ROOT, "src/content/docs/docs/woodworking/household/water-filter-stand-mcm.md")
PUBLIC = os.path.join(ROOT, "public")
OUT = os.path.join(PUBLIC, "static/woodworking/water-stand-mcm-bench.pdf")

ORDER = ["Cut list", "The numbers", "Height", "Fit: which filters this takes", "Drawings (true scale)", "Build sequence", "Taper jig", "Finish", "Stability and safety", "Open questions"]

CSS = """
@page { size: letter; margin: 0.55in 0.6in 0.6in;
  @bottom-center { content: "Mid-century water-filter stand (walnut), bench sheet  |  page " counter(page) " of " counter(pages);
                   font: 8pt Helvetica, Arial, sans-serif; color: #666; } }
body { font: 10pt/1.35 Helvetica, Arial, sans-serif; color: #111; }
h1 { font-size: 18pt; margin: 0 0 2pt; }
h2 { font-size: 12.5pt; margin: 12pt 0 4pt; padding-bottom: 2pt; border-bottom: 1.5pt solid #111;
     break-after: avoid; }
p { margin: 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 6pt; break-inside: avoid; }
th, td { border: 0.6pt solid #888; padding: 2.5pt 5pt; text-align: left; vertical-align: top; }
th { background: #e8e8e8; }
blockquote { margin: 4pt 0; padding-left: 8pt; border-left: 2pt solid #999; }
img { width: 84%; display: block; margin: 0 auto; }
p:has(> img) { break-inside: avoid; margin: 4pt 0 8pt; }
figure, .fig { break-inside: avoid; margin: 6pt 0; }
ol.steps { list-style: none; padding-left: 0; counter-reset: s; }
ol.steps > li { counter-increment: s; margin: 0 0 6pt; padding-left: 22pt; position: relative;
                break-inside: avoid; }
ol.steps > li::before { content: ""; position: absolute; left: 0; top: 1.5pt; width: 10pt; height: 10pt;
                        border: 1pt solid #111; }
ol.steps > li::after { content: counter(s); position: absolute; left: 13pt; top: 0; font-weight: bold; }
ol.steps > li { padding-left: 30pt; }
ol.steps > li::after { left: 15pt; }
.pb { break-before: page; }
.lead { color: #333; }
"""


def sections(md):
    """Split the page body into {heading: text}, with the intro under ''."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    parts = re.split(r"^## (.+)$", md, flags=re.M)
    out = {"": parts[0].strip()}
    for i in range(1, len(parts), 2):
        out[parts[i].strip()] = parts[i + 1].strip()
    return out


def to_html(md_text):
    return subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input=md_text,
                          capture_output=True, text=True, check=True).stdout


def main():
    secs = sections(open(PAGE, encoding="utf-8").read())
    intro = secs[""].split("\n\n")
    html = ["<h1>Water-Filter Floor Stand, Mid-Century (Walnut)</h1>",
            "<p class='lead'>Bench sheet. Four tapered legs splayed 6&deg; both ways, four rails, two stretchers and a plank, "
            "for a BOROUX 3-Gallon (9&frac12;&Prime; base) on a 32&frac34;&Prime; seat. Tags: <b>(maker)</b> a filter maker's figure, "
            "<b>(derived)</b> worked out, <b>(chosen)</b> a design decision, <b>(est.)</b> confirm at the dry fit. "
            "Proposed, not built: test the compound cuts and the taper jig on pine first.</p>"]
    for name in ORDER:
        body = secs[name]
        h = to_html(body)
        if name == "Build sequence":
            h = h.replace("<ol", "<ol class='steps'", 1)
        cls = " class='pb'" if name in ("Drawings (true scale)", "Build sequence") else ""
        html.append(f"<h2{cls}>{name}</h2>{h}")
    doc = "<!doctype html><meta charset='utf-8'><title>Mid-century water-filter stand bench sheet</title>" + "".join(html)
    with tempfile.TemporaryDirectory() as tmp:
        # weasyprint mangles these SVGs' text, so rasterise them with rsvg-convert (white background)
        def png(m):
            svg = os.path.join(PUBLIC, m.group(1).lstrip("/"))
            dst = os.path.join(tmp, os.path.basename(svg).replace(".svg", ".png"))
            subprocess.run(["rsvg-convert", "-w", "2200", "-b", "white", "-o", dst, svg], check=True)
            return f'src="file://{dst}"'
        doc = re.sub(r'src="(/static/[^"?]+\.svg)(?:\?[^"]*)?"', png, doc)
        doc = re.sub(r'src="(/static/[^"]+\.png)"', lambda m: f'src="file://{os.path.join(PUBLIC, m.group(1).lstrip("/"))}"', doc)
        doc = re.sub(r'<a href="/static/[^"]+\.svg(?:\?[^"]*)?">(.*?)</a>', r"\1", doc, flags=re.S)
        hp, cp = os.path.join(tmp, "bench.html"), os.path.join(tmp, "bench.css")
        open(hp, "w", encoding="utf-8").write(doc)
        open(cp, "w", encoding="utf-8").write(CSS)
        subprocess.run(["weasyprint", "-s", cp, hp, OUT], check=True)
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
