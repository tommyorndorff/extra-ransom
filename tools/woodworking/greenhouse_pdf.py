#!/usr/bin/env python3
"""Build the five-page greenhouse summary PDF (front, side, top, specs, seasons).

Usage: python3 tools/woodworking/greenhouse_drawings.py && python3 tools/woodworking/greenhouse_pdf.py
Crops the generated SVGs, prints greenhouse_pdf.html with headless Chrome (set CHROME to override)
and writes public/static/hydroponics/greenhouse-18x12.pdf. The specs and seasons text in the
HTML is hand-written: update it when the drawing script's numbers change.
"""
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "static", "hydroponics")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
CROPS = {"south": (20, 45, 1100, 725), "east": (60, 75, 925, 815), "plan-rows": (0, 60, 1330, 755)}

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    for name, (x, y, w, h) in CROPS.items():
        with open(os.path.join(OUT, f"greenhouse-{name}.svg")) as f:
            svg = f.read()
        svg = svg[svg.index("<svg"):]
        svg = re.sub(r'<text class="h".*?</text>', "", svg, count=1)      # the page has its own heading
        head = re.match(r"<svg[^>]*>", svg)[0]
        bare = re.sub(r'\s(width|height|viewBox)="[^"]*"', "", head)[:-1]
        svg = svg.replace(head, f'{bare} viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">', 1)
        with open(os.path.join(tmp, f"{name}.svg"), "w") as f:
            f.write(svg)
    shutil.copy(os.path.join(HERE, "greenhouse_pdf.html"), os.path.join(tmp, "g.html"))
    pdf = os.path.join(tmp, "out.pdf")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                    "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={pdf}", f"file://{tmp}/g.html"], check=True, timeout=60)
    shutil.copy(pdf, os.path.join(OUT, "greenhouse-18x12.pdf"))
