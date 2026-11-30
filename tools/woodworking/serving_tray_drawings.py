#!/usr/bin/env python3
"""SVG drawings for the 6 x 16 serving tray plan.

Usage: python3 tools/woodworking/serving_tray_drawings.py
Writes public/static/woodworking/serving-tray-{plan,section,long-side,end-piece}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
from modern_craftsman_drawings.py.
"""
import math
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

# ---- the tray (stated / chosen) -----------------------------------------------------
L, WID = 16.0, 6.0          # overall at the rim (stated)
H = 2.0                     # height (est.)
T = 0.75                    # stock thickness (est.)
TILT = 8.0                  # end tilt, degrees (stated)
G_W, G_D, G_UP = 0.25, 0.375, 0.375   # groove width, depth, bottom of groove above the base (est.)
PLAY = 1 / 32               # floor clearance per edge

# ---- derived ------------------------------------------------------------------------
TAN = math.tan(math.radians(TILT))
INSET = H * TAN                         # base inset at each end
L_BASE = L - 2 * INSET                  # long side, bottom edge
END_T_H = T / math.cos(math.radians(TILT))   # horizontal thickness of a tilted end piece
END_W = H / math.cos(math.radians(TILT))     # end piece width, edge to edge along the slope
END_LEN = WID - 2 * T                   # end piece length between the long sides
G_Y1, G_Y2 = H - G_UP - G_W, H - G_UP   # groove, y down from the rim
G_MID = (G_Y1 + G_Y2) / 2
INNER_X = G_MID * TAN + END_T_H         # inner face of an end piece at the groove
FLOOR_L = L - 2 * (INNER_X - G_D) - 2 * PLAY
FLOOR_W = END_LEN + 2 * G_D - 2 * PLAY
assert abs(FLOOR_L - 14.75) < 0.05 and abs(FLOOR_W - 5.1875) < 0.05, (FLOOR_L, FLOOR_W)

EXTRA = """
<style>
  .ply{fill:#c9a36a;stroke:#4a3320;stroke-width:1.3}
  .wedge{fill:#cfc3b4;stroke:#6b5b4b;stroke-width:1}
  .ang{stroke:#b0452b;stroke-width:1.3;fill:none}
  .angt{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def dec(v):
    return f"{v:.3f}″"


def plan(path):
    s = 50
    d = Drawing(900, 440, 50, 90, s=s)
    d.text(20, 26, f"Plan view — 1 in = {s} px", "h", "start")
    # rim outline pieces
    d.rect(0, 0, L, T, "wood")
    d.rect(0, WID - T, L, WID, "wood")
    d.poly([(0, T), (END_T_H, T), (END_T_H, WID - T), (0, WID - T)], "wood")
    d.poly([(L - END_T_H, T), (L, T), (L, WID - T), (L - END_T_H, WID - T)], "wood")
    # base footprint and floor, hidden
    d.line(INSET, 0, INSET, WID, "hid")
    d.line(L - INSET, 0, L - INSET, WID, "hid")
    fx0 = (L - FLOOR_L) / 2
    fy0 = (WID - FLOOR_W) / 2
    d.add(f'<rect class="hid" x="{d.x(fx0):.1f}" y="{d.y(fy0):.1f}" width="{FLOOR_L * s:.1f}" height="{FLOOR_W * s:.1f}"/>')
    d.dim_h(0, L, d.y(0) - 24, f"{frac(L)} at the rim", pyo=d.y(0))
    d.dim_h(INSET, L - INSET, d.y(WID) + 30, f"{frac(L_BASE)} at the base (each end inset {dec(INSET)})", pyo=d.y(WID))
    d.dim_v(0, WID, d.x(L) + 36, f"{frac(WID)}", pxo=d.x(L))
    d.text(d.x(L / 2), d.y(WID / 2) + 4, f"floor {frac(FLOOR_L)} × {frac(FLOOR_W)} (dashed, hidden)", "n")
    d.text(d.x(L / 2), d.y(T) + 22, "long side, vertical (top and bottom)", "n")
    d.text(d.x(END_T_H) + 12, d.y(WID / 2) - 40, "end piece, tilted out", "n", "start")
    d.save(path, "Plan view of the serving tray: 16 by 6 inches at the rim, with the base footprint and the plywood floor dashed", EXTRA)


def section(path):
    s = 52
    d = Drawing(1040, 420, 110, 110, s=s)
    d.text(20, 26, f"Section along the length, center of the tray — 1 in = {s} px", "h", "start")
    # end pieces: parallelograms, outer face tilts in toward the base
    left = [(0, 0), (END_T_H, 0), (END_T_H + INSET, H), (INSET, H)]
    right = [(L - x, y) for x, y in left]
    d.poly(left, "wood")
    d.poly(right, "wood")
    # floor
    fx0 = (L - FLOOR_L) / 2
    d.rect(fx0, G_Y1, fx0 + FLOOR_L, G_Y2, "ply")
    # grooves (hidden) inside the end pieces
    for x0, x1 in ((INNER_X - G_D, INNER_X), (L - INNER_X, L - INNER_X + G_D)):
        d.rect(x0, G_Y1, x1, G_Y2, "hid")
    # tilt marker
    d.line(0, 0, 0, H, "hid")
    d.add(f'<text class="angt" x="{d.x(0) + 38:.1f}" y="{d.y(0.55):.1f}">{TILT:g}°</text>')
    d.dim_h(0, L, d.y(0) - 24, f"{frac(L)} at the rim", pyo=d.y(0))
    d.dim_h(INSET, L - INSET, d.y(H) + 34, f"{frac(L_BASE)} at the base", pyo=d.y(H))
    d.dim_v(0, H, d.x(L) + 40, f"{frac(H)} high", pxo=d.x(L - 0))
    d.dim_v(G_Y2, H, d.x(0) - 40, f"{frac(G_UP)} to the groove", pxo=d.x(INSET))
    d.dim_h(fx0, fx0 + FLOOR_L, d.y(G_Y1) - 30, f"floor {frac(FLOOR_L)} long, ¼″ plywood", pyo=d.y(G_Y1))
    d.text(d.x(L / 2), d.y(H) + 82, "groove: ¼″ wide × ⅜″ deep, level, in all four pieces; the floor floats (no glue)", "n")
    d.save(path, "Lengthwise section of the serving tray: end pieces tilted 8 degrees, level plywood floor in a groove", EXTRA)


def long_side(path):
    s = 52
    d = Drawing(1040, 300, 110, 100, s=s)
    d.text(20, 26, f"Long side (cut 2) — 1 in = {s} px, inside face shown", "h", "start")
    d.poly([(0, 0), (L, 0), (L - INSET, H), (INSET, H)], "wood")
    # groove runs the full length (through), shown dashed on the end-cut edges
    d.line((G_Y1) * TAN, G_Y1, L - (G_Y1) * TAN, G_Y1, "hid")
    d.line((G_Y2) * TAN, G_Y2, L - (G_Y2) * TAN, G_Y2, "hid")
    d.add(f'<text class="angt" x="{d.x(0) - 40:.1f}" y="{d.y(H) + 22:.1f}" text-anchor="start">{TILT:g}° off square</text>')
    d.dim_h(0, L, d.y(0) - 24, f"{frac(L)} top edge", pyo=d.y(0))
    d.dim_h(INSET, L - INSET, d.y(H) + 40, f"{frac(L_BASE)} bottom edge", pyo=d.y(H))
    d.dim_v(0, H, d.x(L) + 40, f"{frac(H)}", pxo=d.x(L))
    d.dim_v(G_Y2, H, d.x(0) - 36, f"{frac(G_UP)}", pxo=d.x(INSET))
    d.text(d.x(L / 2), d.y(G_MID) + 4, "¼″ × ⅜″ groove, through; plug the two ends after glue-up", "n")
    d.save(path, "Long side of the serving tray: a trapezoid, 16 inches at the top, with both end cuts 8 degrees off square and a through groove", EXTRA)


def end_piece(path):
    s = 130
    d = Drawing(1000, 520, 150, 120, s=s)
    d.text(20, 26, f"End piece (cut 2), section — 1 in = {s} px", "h", "start")
    poly = [(0, 0), (END_T_H, 0), (END_T_H + INSET, H), (INSET, H)]
    d.poly(poly, "wood")
    # groove cut into the inner face, level
    gx1 = G_Y1 * TAN + END_T_H
    gx2 = G_Y2 * TAN + END_T_H
    d.poly([(gx1, G_Y1), (gx1 - G_D, G_Y1), (gx2 - G_D, G_Y2), (gx2, G_Y2)], "bg")
    d.add(f'<text class="angt" x="{d.x(0) - 6:.1f}" y="{d.y(0.6):.1f}" text-anchor="end">{TILT:g}°</text>')
    d.text(d.x(END_T_H / 2), d.y(0) - 44, "top bevel, parallel to the bottom", "n")
    d.dim_h(0, END_T_H, d.y(0) - 12, f"{dec(END_T_H)} at the top bevel ({frac(T)} thick)", pyo=d.y(0))
    d.dim_v(0, H, d.x(END_T_H + INSET) + 56, f"{frac(H)} high", pxo=d.x(END_T_H + INSET))
    d.dim_v(G_Y2, H, d.x(INSET) - 80, f"{frac(G_UP)}", pxo=d.x(INSET))
    d.text(d.x(0) - 20, d.y(H) + 56, f"length {frac(END_LEN)} (square ends); width {dec(END_W)} edge to edge along the slope", "n", "start")
    d.text(d.x(0) - 20, d.y(H) + 76, "groove ¼″ × ⅜″, level: cut with the bottom bevel flat on the router table", "n", "start")
    d.text(d.x(0) - 20, d.y(H) + 96, "and the inside face against an 8° wedge fence", "n", "start")
    d.save(path, "End piece section: a parallelogram with 8 degree top and bottom bevels and a level groove in the inner face", EXTRA)


def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "serving-tray-plan.svg"))
    section(os.path.join(OUT, "serving-tray-section.svg"))
    long_side(os.path.join(OUT, "serving-tray-long-side.svg"))
    end_piece(os.path.join(OUT, "serving-tray-end-piece.svg"))
    print(f"base {L_BASE:.3f}, end piece {END_T_H:.3f} x {END_W:.3f}, floor {FLOOR_L:.3f} x {FLOOR_W:.4f}")


if __name__ == "__main__":
    main()
