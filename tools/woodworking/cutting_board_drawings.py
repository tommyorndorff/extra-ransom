#!/usr/bin/env python3
"""SVG drawings for the cutting boards project plan.

Usage: python3 tools/woodworking/cutting_board_drawings.py
Writes public/static/woodworking/cutting-board-{plan,section,cutoff,endgrain}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
from modern_craftsman_drawings.py.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

def frac(v):
    """Like the shared frac, but with a space between whole and fraction (15 7/16″)."""
    s = _frac(v)
    whole = round(v * 16) // 16
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s

# ---- the edge-grain board (chosen) ----------------------------------------------------
B_W, B_L, B_T = 12.0, 18.0, 1.5      # finished board
STRIP = 1.5                          # strip height = board thickness (8/4 stock)
TRIM = 0.25                          # extra length each end, cut off after glue-up
NSTRIP = round(B_W / STRIP)          # 8 strips of 1-1/2
HALF = 0.75                          # 4/4 cutoff, milled
NHALF = round(B_W / HALF)            # 16 strips of 3/4
KERF = 1 / 8
CUT_W = 7.0                          # example cutoff width
CUT_N = 4
# ---- end-grain board (chosen) ---------------------------------------------------------
E_T = 2.0                            # finished thickness
E_SQ = 1.5                           # strip, and checker square
E_N = round(B_W / E_SQ)              # 8 strips, 8 slices
SLICE_CUT = 2.125                      # cut slices 1/8 over, then flatten to 2
assert NSTRIP * STRIP == B_W and NHALF * HALF == B_W and E_N * E_SQ == B_W
assert CUT_N * STRIP + (CUT_N - 1) * KERF <= CUT_W - 1 / 16     # leaves room to joint the cutoff
assert E_N * SLICE_CUT < 18.5                                    # panel length needed

EXTRA = """
<style>
  .oak{fill:#e6cd9a;stroke:#5b4630;stroke-width:1.1}
  .cherry{fill:#b8683f;stroke:#4a2a18;stroke-width:1.1}
  .grain{stroke:#7a5c3a;stroke-width:.6;fill:none;opacity:.55}
  .cut{stroke:#b0452b;stroke-width:1.2;stroke-dasharray:7 4;fill:none}
  .angt{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

def species(i):
    return "oak" if i % 2 == 0 else "cherry"

def legend(d, px, py):
    d.add(f'<rect class="oak" x="{px}" y="{py}" width="16" height="12"/>')
    d.text(px + 22, py + 11, "oak or ash (light)", "n", "start")
    d.add(f'<rect class="cherry" x="{px + 150}" y="{py}" width="16" height="12"/>')
    d.text(px + 172, py + 11, "cherry or walnut (dark)", "n", "start")

def plan(path):
    s = 40
    d = Drawing(900, 640, 100, 100, s=s)
    d.text(20, 26, f"Plan view, edge grain — 1 in = {s} px", "h", "start")
    legend(d, 20, 40)
    for i in range(NSTRIP):
        d.rect(-TRIM, i * STRIP, B_L + TRIM, (i + 1) * STRIP, species(i))
    d.line(0, -0.15, 0, B_W + 0.15, "cut")
    d.line(B_L, -0.15, B_L, B_W + 0.15, "cut")
    d.text(d.x(0) - 6, d.y(B_W) + 36, f"trim cuts: strips {frac(B_L + 2 * TRIM)} long", "n", "start")
    d.dim_h(0, B_L, d.y(0) - 26, f"{frac(B_L)} finished", pyo=d.y(0) - 4)
    d.dim_v(0, B_W, d.x(B_L + TRIM) + 40, f"{frac(B_W)}", pxo=d.x(B_L + TRIM))
    d.dim_v(0, STRIP, d.x(-TRIM) - 30, f"{frac(STRIP)}", pxo=d.x(-TRIM))
    d.text(d.x(B_L / 2), d.y(B_W / 2) + 4, f"{NSTRIP} strips, glued in pairs, then fours", "n")
    d.text(d.x(0) - 6, d.y(B_W) + 58, f"after glue-up: flatten, trim to {frac(B_L)}, ease edges ⅛″, sand to 220, mineral oil", "n", "start")
    d.save(path, "Plan view of a 12 by 18 inch edge-grain cutting board of eight alternating strips with the trim cuts marked", EXTRA)

def section(path):
    s = 50
    d = Drawing(880, 470, 120, 100, s=s)
    d.text(20, 26, f"End view — 1 in = {s} px", "h", "start")
    legend(d, 20, 40)
    # A: 8/4 stock, strips 1-1/2 square
    d.text(d.x(0), d.y(0) - 22, f"A. From 8/4 stock: {NSTRIP} strips, {frac(STRIP)} × {frac(STRIP)}", "n", "start")
    for i in range(NSTRIP):
        d.rect(i * STRIP, 0, (i + 1) * STRIP, B_T, species(i))
    d.dim_h(0, B_W, d.y(B_T) + 28, f"{frac(B_W)}", pyo=d.y(B_T))
    d.dim_v(0, B_T, d.x(B_W) + 30, f"{frac(B_T)}", pxo=d.x(B_W))
    # B: 4/4 cutoffs turned 90 degrees
    y0 = 3.4
    d.text(d.x(0), d.y(y0) - 22, f"B. From 4/4 cutoffs, turned 90°: {NHALF} strips, {frac(HALF)} × {frac(STRIP)}", "n", "start")
    for i in range(NHALF):
        d.rect(i * HALF, y0, (i + 1) * HALF, y0 + B_T, species(i))
    d.dim_h(0, HALF, d.y(y0 + B_T) + 28, f"{frac(HALF)}", pyo=d.y(y0 + B_T))
    d.dim_h(0, B_W, d.y(y0 + B_T) + 56, f"{frac(B_W)}", pyo=d.y(y0 + B_T))
    d.dim_v(y0, y0 + B_T, d.x(B_W) + 30, f"{frac(B_T)}", pxo=d.x(B_W))
    d.text(d.x(0), d.y(y0 + B_T) + 100, "Same board, same face; B has twice the glue lines. Rings are not alternated here (cup is not a risk at 1½″).", "n", "start")
    d.save(path, "End view of the cutting board two ways: eight 1-1/2 inch square strips, or sixteen 3/4 by 1-1/2 inch strips cut from 4/4 cutoffs turned 90 degrees", EXTRA)

def cutoff(path):
    s = 64
    d = Drawing(900, 420, 90, 90, s=s)
    d.text(20, 26, f"Turning a 4/4 cutoff 90° — 1 in = {s} px", "h", "start")
    d.text(d.x(0), d.y(0) - 24, f"1. Cutoff, {frac(HALF)} milled × {frac(CUT_W)} wide (end view). Rip at {frac(STRIP)}, {frac(KERF)} kerf", "n", "start")
    x = 0.0
    xs = []
    for i in range(CUT_N):
        d.rect(x, 0, x + STRIP, HALF, species(i))
        xs.append(x)
        if i < CUT_N - 1:
            d.line(x + STRIP + KERF / 2, -0.12, x + STRIP + KERF / 2, HALF + 0.12, "cut")
        x += STRIP + KERF
    d.rect(x - KERF, 0, CUT_W, HALF, "bg")
    d.add(f'<rect class="grain" x="{d.x(x - KERF):.1f}" y="{d.y(0):.1f}" width="{(CUT_W - x + KERF) * s:.1f}" height="{HALF * s:.1f}"/>')
    d.text(d.x((x - KERF + CUT_W) / 2), d.y(HALF) + 22, "scrap", "n")
    d.dim_h(0, CUT_W, d.y(HALF) + 40, f"{frac(CUT_W)}", pyo=d.y(HALF))
    d.dim_v(0, HALF, d.x(CUT_W) + 24, f"{frac(HALF)}", pxo=d.x(CUT_W))
    y1 = 3.0
    d.text(d.x(0), d.y(y1) - 18, "2. Stand the strips on edge: each is now 1½″ tall, which sets the board thickness", "n", "start")
    for i in range(CUT_N):
        d.rect(i * HALF, y1, (i + 1) * HALF, y1 + STRIP, species(i))
    d.dim_v_text(y1, y1 + STRIP, d.x(CUT_N * HALF) + 28, f"{frac(STRIP)} = board thickness", pxo=d.x(CUT_N * HALF))
    d.dim_h(0, HALF, d.y(y1 + STRIP) + 28, f"{frac(HALF)} each", pyo=d.y(y1 + STRIP))
    d.text(d.x(0), d.y(y1 + STRIP) + 62, "Face or edge of the original cutoff no longer matters; each strip must be flat, square and the same height.", "n", "start")
    d.save(path, "A 4/4 cutoff ripped into 1-1/2 inch strips and turned 90 degrees so each strip is 3/4 inch wide and 1-1/2 inches tall", EXTRA)

def endgrain(path):
    s = 28
    d = Drawing(1020, 620, 70, 110, s=s)
    d.text(20, 26, f"End-grain board — 1 in = {s} px", "h", "start")
    legend(d, 20, 40)
    # left: edge-grain panel, strips run vertically, slices cut across
    d.text(d.x(0), d.y(0) - 28, f"1. Edge-grain panel {frac(B_W)} × {frac(E_SQ)} (strips {frac(E_SQ)} × {frac(E_SQ)})", "n", "start")
    plen = E_N * SLICE_CUT
    for i in range(E_N):
        d.rect(i * E_SQ, 0, (i + 1) * E_SQ, plen, species(i))
    for k in range(1, E_N):
        d.line(-0.2, k * SLICE_CUT, B_W + 0.2, k * SLICE_CUT, "cut")
    d.text(d.x(B_W) + 8, d.y(SLICE_CUT * 1.5) + 4, f"cut slices {frac(SLICE_CUT)} wide", "n", "start")
    d.text(d.x(B_W) + 8, d.y(SLICE_CUT * 1.5) + 20, f"({frac(E_T)} after flattening)", "n", "start")
    d.dim_v(0, SLICE_CUT, d.x(0) - 26, f"{frac(SLICE_CUT)}", pxo=d.x(0))
    # right: checkerboard, end grain up
    ox = B_W + 7
    d.text(d.x(ox), d.y(0) - 28, "2. Turn slices end-grain up; shift every other slice one strip", "n", "start")
    for r in range(E_N):
        for c in range(E_N):
            d.rect(ox + c * E_SQ, r * E_SQ, ox + (c + 1) * E_SQ, (r + 1) * E_SQ, species(r + c))
    d.dim_h(ox, ox + B_W, d.y(B_W) + 28, f"{frac(B_W)}", pyo=d.y(B_W))
    d.dim_v(0, B_W, d.x(ox + B_W) + 30, f"{frac(B_W)}", pxo=d.x(ox + B_W))
    d.text(d.x(ox), d.y(B_W) + 58, f"{frac(B_W)} × {frac(B_W)} × {frac(E_T)} checkerboard, {E_N * E_N} squares", "n", "start")
    d.text(d.x(0), d.y(plen) + 28, f"Flatten the panel before slicing and the glued-up board before finishing; oil end grain until it stops drinking.", "n", "start")
    d.save(path, "End-grain cutting board: an edge-grain panel is cut into slices that are turned end-grain up and offset one strip to make a checkerboard", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "cutting-board-plan.svg"))
    section(os.path.join(OUT, "cutting-board-section.svg"))
    cutoff(os.path.join(OUT, "cutting-board-cutoff.svg"))
    endgrain(os.path.join(OUT, "cutting-board-endgrain.svg"))
    print(f"edge grain {B_W:g} x {B_L:g} x {B_T:g}: {NSTRIP} strips or {NHALF} half strips; "
          f"end grain {B_W:g} x {B_W:g} x {E_T:g}: panel {E_N * SLICE_CUT:g} long")

if __name__ == "__main__":
    main()
