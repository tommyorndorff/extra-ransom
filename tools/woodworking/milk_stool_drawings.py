#!/usr/bin/env python3
"""SVG drawings for the milk stool (low four-legged stool) first-build plan.

Usage: python3 tools/woodworking/milk_stool_drawings.py
Writes public/static/woodworking/milk-stool-{plan,side,end,leg}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
(via modern_craftsman_drawings.py) and a few helpers from stick_stool_drawings.py.

Four legs, each splayed straight out along the diagonal from the seat centre to
its hole, so every bore is a compound angle: a lean along the long side and a
lean along the short side. The script prints both, for a jig or a sliding bevel.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from stick_stool_drawings import frac, circle, leg_quad, EXTRA

# ---- chosen design values ------------------------------------------------------------
SEAT_L, SEAT_W, SEAT_T = 13.0, 8.0, 1.25   # seat blank (chosen)
SEAT_H = 10.0                              # floor to seat top (chosen)
CORNER_R = 1.5                             # seat corner radius (chosen)
HX, HY = 4.75, 2.75                        # leg hole centres from the seat centre, at the underside (chosen)
SPLAY = 12.0                               # lean from vertical, along the diagonal, degrees (chosen)
TENON_D = 0.75                             # wedged through tenon (chosen)
LEG_TOP_W, LEG_FOOT_W = 1.25, 0.75         # octagon across flats (chosen)
FINGER_D = 1.25                            # carrying hole in the middle of the seat (chosen)
FOOT_EXTRA = 0.25                          # leg blank left long at the foot (chosen)

# ---- derived -------------------------------------------------------------------------
TH = math.radians(SPLAY)
UNDER = SEAT_H - SEAT_T
PHI = math.atan2(HY, HX)                   # plan angle of each leg's diagonal
LEG_VIS = UNDER / math.cos(TH)
TENON_L = SEAT_T / math.cos(TH) + 0.25
LEG_BLANK = LEG_VIS + TENON_L + FOOT_EXTRA
REACH = UNDER * math.tan(TH)               # horizontal run of the leg
FOOT_X = HX + REACH * math.cos(PHI)
FOOT_Y = HY + REACH * math.sin(PHI)
TILT_LONG = math.degrees(math.atan(math.tan(TH) * math.cos(PHI)))    # lean seen from the side
TILT_SHORT = math.degrees(math.atan(math.tan(TH) * math.sin(PHI)))   # lean seen from the end
WALL_Y = SEAT_W / 2 - (HY + TENON_D / 2 / math.cos(TH))
WALL_X = SEAT_L / 2 - (HX + TENON_D / 2 / math.cos(TH))
SIGNS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]

assert WALL_Y >= 0.75 and WALL_X >= 0.75, (WALL_X, WALL_Y)
assert FOOT_Y >= 3.25, f"too tippy side to side: {FOOT_Y:.2f}"
assert LEG_TOP_W > TENON_D + 0.375
assert FINGER_D / 2 < min(HX, HY) - TENON_D / 2 - 0.5

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

def seat_rect(d, px_w, cls="seat"):
    d.add(f'<rect class="{cls}" x="{d.x(-SEAT_L / 2):.1f}" y="{d.y(-SEAT_W / 2):.1f}" width="{SEAT_L * d.s:.1f}" '
          f'height="{SEAT_W * d.s:.1f}" rx="{CORNER_R * d.s:.1f}"/>')

def plan(path):
    s = 40
    d = Drawing(800, 520, 400, 270, s=s)
    d.text(20, 26, f"Plan view (from above) — 1 in = {s} px", "h", "start")
    seat_rect(d, SEAT_L)
    circle(d, 0, 0, FINGER_D / 2, "hid")
    d.text(d.x(0), d.y(0) + 4, "finger hole", "t")
    for sx, sy in SIGNS:
        hx, hy = sx * HX, sy * HY
        fx, fy = sx * FOOT_X, sy * FOOT_Y
        d.line(hx, -hy, fx, -fy, "axis")
        circle(d, hx, -hy, TENON_D / 2, "hid")
        circle(d, fx, -fy, LEG_FOOT_W / 2, "leg")
    d.dim_h(-SEAT_L / 2, SEAT_L / 2, d.y(SEAT_W / 2) + 48, f"{frac(SEAT_L)}", pyo=d.y(SEAT_W / 2))
    d.dim_v(-SEAT_W / 2, SEAT_W / 2, d.x(-SEAT_L / 2) - 30, f"{frac(SEAT_W)}", pxo=d.x(-SEAT_L / 2))
    d.dim_h(0, HX, d.y(-SEAT_W / 2) - 28, f"{frac(HX)}", pyo=d.y(-HY))
    d.dim_v(0, HY, d.x(SEAT_L / 2) + 46, f"{frac(HY)}", pxo=d.x(HX))
    d.text(d.x(0), d.y(SEAT_W / 2) + 90, f"Dashed: {frac(TENON_D)} tenon holes in the underside. Solid: feet, {frac(2 * FOOT_X)} × {frac(2 * FOOT_Y)} apart.", "n")
    d.save(path, "Plan view of the milk stool: a rounded rectangular seat with a finger hole and four leg holes, and where the feet land", EXTRA)

def elevation(path, side=True):
    s = 36
    d = Drawing(760, 480, 380, 400, s=s)
    d.text(20, 26, f"{'Side (long side)' if side else 'End'} elevation — 1 in = {s} px", "h", "start")
    half = SEAT_L / 2 if side else SEAT_W / 2
    d.line(-8, 0, 8, 0, "floor")
    d.rect(-half, -SEAT_H, half, -UNDER, "seat")
    for sx, sy in SIGNS:
        hu, fu = (sx * HX, sx * FOOT_X) if side else (sy * HY, sy * FOOT_Y)
        d.poly(leg_quad((hu, -UNDER), (fu, 0), LEG_TOP_W, LEG_FOOT_W), "leg")
    d.dim_v(-SEAT_H, 0, d.x(-half) - 40, f"{frac(SEAT_H)}", pxo=d.x(-half))
    d.dim_h(-half, half, d.y(-SEAT_H) - 22, f"{frac(2 * half)}", pyo=d.y(-SEAT_H))
    fu = FOOT_X if side else FOOT_Y
    d.dim_h(-fu, fu, d.y(0) + 28, f"feet {frac(2 * fu)}", pyo=d.y(0))
    lean = TILT_LONG if side else TILT_SHORT
    d.add(f'<text class="ang" x="{d.x(half) + 12:.1f}" y="{d.y(-UNDER / 2):.1f}">leans {lean:.1f}°</text>')
    d.save(path, "Side elevation of the milk stool" if side else "End elevation of the milk stool", EXTRA)

def leg(path):
    s = 32
    d = Drawing(700, 500, 200, 60, s=s)
    d.text(20, 26, f"Leg, one of four — 1 in = {s} px", "h", "start")
    L = LEG_BLANK
    w_end = LEG_FOOT_W + (LEG_TOP_W - LEG_FOOT_W) * (-FOOT_EXTRA) / LEG_VIS
    pts = [(-w_end / 2, 0), (w_end / 2, 0), (LEG_TOP_W / 2, L - TENON_L), (-LEG_TOP_W / 2, L - TENON_L)]
    d.poly([(a, L - b) for a, b in pts], "leg")
    d.rect(-TENON_D / 2, 0, TENON_D / 2, TENON_L, "face")
    d.dim_v(0, L, d.x(-1.6), f"{frac(LEG_BLANK)} blank", pxo=d.x(-w_end / 2 - 0.2))
    d.dim_v(0, TENON_L, d.x(-1.0), f"{frac(TENON_L)}", pxo=d.x(-TENON_D / 2))
    d.dim_v(TENON_L, L - FOOT_EXTRA, d.x(-2.4), f"{frac(LEG_VIS)} shoulder to floor", pxo=d.x(-LEG_TOP_W / 2 - 0.1))
    d.dim_h(-LEG_TOP_W / 2, LEG_TOP_W / 2, d.y(0) - 16, f"{frac(LEG_TOP_W)} flats", pyo=d.y(TENON_L))
    d.dim_h(-w_end / 2, w_end / 2, d.y(L) + 22, f"{frac(w_end)}", pyo=d.y(L))
    yf = L - FOOT_EXTRA
    d.line(-1, yf, 1, yf, "hid")
    d.text(d.x(1.1), d.y(yf) + 4, f"foot, cut level to the floor on the bench", "n", "start")
    d.text(d.x(1.0), d.y(TENON_L) + 4, "shoulder", "n", "start")
    d.save(path, "One leg of the milk stool: a short octagonal taper with a wedged round tenon at the top", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "milk-stool-plan.svg"))
    elevation(os.path.join(OUT, "milk-stool-side.svg"), True)
    elevation(os.path.join(OUT, "milk-stool-end.svg"), False)
    leg(os.path.join(OUT, "milk-stool-leg.svg"))
    print(f"seat {frac(SEAT_L)} x {frac(SEAT_W)} x {frac(SEAT_T)}, top at {frac(SEAT_H)}; underside {frac(UNDER)}")
    print(f"holes at {frac(HX)} x {frac(HY)} from centre; diagonal at {math.degrees(PHI):.1f} deg; splay {SPLAY:g} deg")
    print(f"foot reach {frac(REACH)}; feet {frac(2 * FOOT_X)} x {frac(2 * FOOT_Y)} apart")
    print(f"bore leans {TILT_LONG:.1f} deg seen from the side and {TILT_SHORT:.1f} deg seen from the end (compound; one 12 deg bore along the diagonal)")
    print(f"leg: shoulder to floor {frac(LEG_VIS)}, tenon {frac(TENON_L)}, blank {frac(LEG_BLANK)}; flats {frac(LEG_TOP_W)} -> {frac(LEG_FOOT_W)}")
    print(f"seat wall outside the underside holes: {frac(WALL_X)} at the ends, {frac(WALL_Y)} at the sides")

if __name__ == "__main__":
    main()
