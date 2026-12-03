#!/usr/bin/env python3
"""SVG drawings for the board-stock creepie (Shetland-style, all from flat boards).

Usage: python3 tools/woodworking/creepie_drawings.py
Writes public/static/woodworking/creepie-{plan,side,end,leg}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
(via modern_craftsman_drawings.py) and `frac`/EXTRA from stick_stool_drawings.py.

A top board and two leg boards. Each leg board has an arched cutout in its foot
and is joined to the underside of the top with three Festool Dominos (a
stopped-dado alternative is noted on the page).
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from stick_stool_drawings import frac, EXTRA

# ---- chosen design values ------------------------------------------------------------
TOP_L, TOP_W, TOP_T = 14.0, 7.5, 1.0     # top board (chosen)
LEG_T, LEG_W, LEG_H = 0.75, 5.5, 8.5     # leg boards (chosen)
INSET = 2.5                              # end of top to the outside face of a leg (chosen)
ARCH_C, ARCH_R = 3.5, 1.0                # arched cutout in the foot: chord and rise (chosen)
SLOT_L, SLOT_W = 2.0, 0.5                # finger slot in the middle of the top (chosen)
DOM_W, DOM_L, DOM_N = 5 / 25.4, 30 / 25.4, 3   # Festool Domino 5 x 30, three per leg (chosen)
DOM_SPACE = 1.75                         # between Domino centres along the leg (chosen)

# ---- derived -------------------------------------------------------------------------
HEIGHT = LEG_H + TOP_T
OVERHANG_W = (TOP_W - LEG_W) / 2
LEG_SPAN = TOP_L - 2 * INSET             # outside face to outside face
FOOT_FLAT = (LEG_W - ARCH_C) / 2         # flat foot left each side of the arch
ARCH_RAD = (ARCH_C ** 2 / 4 + ARCH_R ** 2) / (2 * ARCH_R)
TOP_LEFT = DOM_L / 2 - 0.0               # Domino depth into the top (half its length)
TOP_WALL = TOP_T - DOM_L / 2             # top wood left past the Domino
DOM_SPREAD = (DOM_N - 1) * DOM_SPACE
BF = TOP_L * TOP_W * TOP_T + 2 * (LEG_H * LEG_W - ARCH_C * ARCH_R * 2 / 3) * LEG_T   # rough in^3 (arch ~ 2/3 chord x rise)

assert TOP_WALL >= 0.3, f"Domino too deep for the top: {TOP_WALL:.2f}"
assert DOM_SPREAD + DOM_L < LEG_W, "Dominos don't fit across the leg"
assert FOOT_FLAT >= 0.75, "feet too thin at the arch"
assert OVERHANG_W >= 0.5
assert SLOT_L < LEG_SPAN - 1

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

def arch_pts(cx, base_y, sign=1, n=24):
    """Points along the arched cutout, from left foot to right foot (inches, z up)."""
    cy = ARCH_R - ARCH_RAD
    pts = []
    for i in range(n + 1):
        x = -ARCH_C / 2 + ARCH_C * i / n
        z = cy + math.sqrt(ARCH_RAD ** 2 - x ** 2)
        pts.append((cx + x, z))
    return pts

def leg_outline(cx):
    """Leg board seen face-on, centred at cx, with the foot on z=0 (z up)."""
    pts = [(cx - LEG_W / 2, 0), (cx - ARCH_C / 2, 0)] + arch_pts(cx, 0)[1:-1] + [(cx + ARCH_C / 2, 0), (cx + LEG_W / 2, 0),
           (cx + LEG_W / 2, LEG_H), (cx - LEG_W / 2, LEG_H)]
    return pts

def plan(path):
    s = 36
    d = Drawing(780, 440, 390, 220, s=s)
    d.text(20, 26, f"Plan view (from above) — 1 in = {s} px", "h", "start")
    d.rect(-TOP_L / 2, -TOP_W / 2, TOP_L / 2, TOP_W / 2, "seat")
    d.rect(-SLOT_L / 2, -SLOT_W / 2, SLOT_L / 2, SLOT_W / 2, "bg")
    d.text(d.x(0), d.y(SLOT_W / 2) + 16, "finger slot", "t")
    for sx in (-1, 1):
        x0 = sx * (TOP_L / 2 - INSET)
        x1 = x0 - sx * LEG_T
        d.rect(min(x0, x1), -LEG_W / 2, max(x0, x1), LEG_W / 2, "hid")
    d.dim_h(-TOP_L / 2, TOP_L / 2, d.y(TOP_W / 2) + 42, f"{frac(TOP_L)}", pyo=d.y(TOP_W / 2))
    d.dim_v(-TOP_W / 2, TOP_W / 2, d.x(-TOP_L / 2) - 30, f"{frac(TOP_W)}", pxo=d.x(-TOP_L / 2))
    d.dim_h(-TOP_L / 2, -TOP_L / 2 + INSET, d.y(-TOP_W / 2) - 24, f"{frac(INSET)}", pyo=d.y(-TOP_W / 2))
    d.dim_v(-LEG_W / 2, LEG_W / 2, d.x(TOP_L / 2) + 34, f"{frac(LEG_W)} leg", pxo=d.x(TOP_L / 2 - INSET))
    d.text(d.x(0), d.y(TOP_W / 2) + 82, "Dashed: the two leg boards on the underside, set in from each end and centered across the top.", "n")
    d.save(path, "Plan view of the board-stock creepie: a rectangular top with a finger slot and the two leg boards shown dashed underneath", EXTRA)

def side(path):
    s = 40
    d = Drawing(780, 460, 390, 390, s=s)
    d.text(20, 26, f"Side elevation (long side) — 1 in = {s} px", "h", "start")
    d.line(-8, 0, 8, 0, "floor")
    d.rect(-TOP_L / 2, -HEIGHT, TOP_L / 2, -LEG_H, "seat")
    for sx in (-1, 1):
        x0 = sx * (TOP_L / 2 - INSET)
        x1 = x0 - sx * LEG_T
        d.rect(min(x0, x1), -LEG_H, max(x0, x1), 0, "leg")
    d.dim_v(-HEIGHT, 0, d.x(-TOP_L / 2) - 36, f"{frac(HEIGHT)}", pxo=d.x(-TOP_L / 2))
    d.dim_h(-TOP_L / 2, TOP_L / 2, d.y(-HEIGHT) - 22, f"{frac(TOP_L)}", pyo=d.y(-HEIGHT))
    d.dim_h(-LEG_SPAN / 2, LEG_SPAN / 2, d.y(0) + 26, f"{frac(LEG_SPAN)} outside the legs", pyo=d.y(0))
    d.dim_v_text(-HEIGHT, -LEG_H, d.x(TOP_L / 2) + 30, f"{frac(TOP_T)}", pxo=d.x(TOP_L / 2))
    d.save(path, "Side elevation of the board-stock creepie: a thick top and two thin leg boards seen edge-on", EXTRA)

def end(path):
    s = 40
    d = Drawing(780, 480, 390, 410, s=s)
    d.text(20, 26, f"End elevation — 1 in = {s} px", "h", "start")
    d.line(-6, 0, 6, 0, "floor")
    d.rect(-TOP_W / 2, -HEIGHT, TOP_W / 2, -LEG_H, "seat")
    d.poly([(x, -z) for x, z in leg_outline(0)], "leg")
    d.dim_v(-HEIGHT, 0, d.x(-TOP_W / 2) - 36, f"{frac(HEIGHT)}", pxo=d.x(-TOP_W / 2))
    d.dim_h(-TOP_W / 2, TOP_W / 2, d.y(-HEIGHT) - 22, f"{frac(TOP_W)}", pyo=d.y(-HEIGHT))
    d.dim_h(-LEG_W / 2, LEG_W / 2, d.y(0) + 28, f"{frac(LEG_W)}", pyo=d.y(0))
    d.dim_h(-ARCH_C / 2, ARCH_C / 2, d.y(-ARCH_R) - 14, f"{frac(ARCH_C)} arch", pyo=d.y(-ARCH_R) + 10)
    d.dim_v_text(-ARCH_R, 0, d.x(ARCH_C / 2) + 24, f"{frac(ARCH_R)} rise", pxo=d.x(ARCH_C / 2) + 4)
    d.dim_v_text(-LEG_H, 0, d.x(LEG_W / 2) + 30, f"{frac(LEG_H)} leg", pxo=d.x(LEG_W / 2))
    d.text(d.x(0), d.y(-LEG_H) + 18, "top overhangs each side", "t")
    d.save(path, "End elevation of the board-stock creepie: the top overhanging the leg board, which has an arched cutout in its foot", EXTRA)

def leg(path):
    s = 44
    d = Drawing(760, 560, 380, 440, s=s)
    d.text(20, 26, f"Leg board with Domino positions — 1 in = {s} px", "h", "start")
    d.poly([(x, -z) for x, z in leg_outline(0)], "leg")
    for i in range(DOM_N):
        x = (i - (DOM_N - 1) / 2) * DOM_SPACE
        d.rect(x - DOM_L / 2, -LEG_H - 0.0, x + DOM_L / 2, -LEG_H + DOM_W, "hid")
    d.text(d.x(0), d.y(-LEG_H) + 40, f"{DOM_N} × Domino 5 × 30 mm, {frac(DOM_SPACE)} apart, in the top edge", "n")
    d.dim_h(-LEG_W / 2, LEG_W / 2, d.y(0) + 28, f"{frac(LEG_W)}", pyo=d.y(0))
    d.dim_v(-LEG_H, 0, d.x(-LEG_W / 2) - 30, f"{frac(LEG_H)}", pxo=d.x(-LEG_W / 2))
    d.dim_h(-LEG_W / 2, -ARCH_C / 2, d.y(0) + 58, f"{frac(FOOT_FLAT)} foot")
    d.text(d.x(0), d.y(0) + 86, f"Arch: {frac(ARCH_C)} chord, {frac(ARCH_R)} rise, about {frac(ARCH_RAD)} radius. Thickness {frac(LEG_T)}.", "n")
    d.save(path, "One leg board of the creepie with the arched foot and three Domino positions along its top edge", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "creepie-plan.svg"))
    side(os.path.join(OUT, "creepie-side.svg"))
    end(os.path.join(OUT, "creepie-end.svg"))
    leg(os.path.join(OUT, "creepie-leg.svg"))
    print(f"top {frac(TOP_L)} x {frac(TOP_W)} x {frac(TOP_T)}; legs {frac(LEG_W)} x {frac(LEG_H)} x {frac(LEG_T)}; height {frac(HEIGHT)}")
    print(f"legs {frac(LEG_SPAN)} apart outside to outside; top overhangs {frac(INSET)} at the ends, {frac(OVERHANG_W)} at the sides")
    print(f"arch: chord {frac(ARCH_C)}, rise {frac(ARCH_R)}, radius {frac(ARCH_RAD)}; flat foot each side {frac(FOOT_FLAT)}")
    print(f"Dominos 5 x 30: {DOM_N} per leg, {frac(DOM_SPACE)} apart; top wood left past the Domino {frac(TOP_WALL)}")
    print(f"roughly {BF:.0f} cubic inches of wood, about {BF / 1728 * 30:.1f} lb at 30 lb/ft3 (est.)")

if __name__ == "__main__":
    main()
