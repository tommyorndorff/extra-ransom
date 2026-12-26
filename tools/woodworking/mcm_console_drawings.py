#!/usr/bin/env python3
"""True-scale SVGs for the MCM Hallway Console study.

Usage: python3 tools/woodworking/mcm_console_drawings.py
Writes public/static/woodworking/mcm-console-{front,side,plan,leg,details}.svg
and prints the numbers, cut list, board feet, weight and the checks.

Geometry in inches (Domino sizes in mm). Reuses the Drawing helper from
modern_craftsman_drawings.py. Every label is built from the constants below,
so edit them and re-run, then update the page's tables by hand.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    """The shared frac(), with a space in mixed numbers such as 1 1/16 (it writes 11/16)."""
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if whole and rem % 2:
        return f"{whole} {_frac(rem / 16)}"
    return _frac(v)

MM = 1 / 25.4

# ---- chosen ---------------------------------------------------------------
LENGTH, DEPTH, H = 42.0, 14.0, 30.0     # overall; LENGTH 48 also closes (see page)
TOP_T = 0.75
BEV_W, BEV_RISE = 0.875, 0.375          # underbevel: 7/8 wide, rising 3/8 -> 3/8 edge
OV_END, OV_FB = 3.0, 1.0                # leg outer faces set in from the top's edges
LEG = 1.5                               # leg, square at the top
FOOT = 0.875                            # leg at the floor
REVEAL = 0.25                           # apron top edge below the leg top (shadow gap)
AP_H, AP_T = 3.0, 0.75                  # aprons
SETBACK = 0.1875                        # apron face behind the leg face
TAPER_BELOW_APRON = 0.5                 # taper starts this far under the apron
SHELF_TOP = 9.0                         # slat tops above the floor
SLAT_T, SLAT_W, SLAT_N, SLAT_GAP = 0.75, 1.25, 6, 0.375
STR_T, STR_H = 0.75, 1.5                # end stretchers
STR_SET = 0.125                         # stretcher behind the leg's end face
BAT_T, BAT_W = 0.75, 1.25               # batten under the slats at mid-span
CLEAT_T, CLEAT_H, CLEAT_N = 0.75, 1.5, 3
CLEAT_SPACING = 10.0
DOM_T, DOM_L, DOM_W = 8 * MM, 40 * MM, 22 * MM   # Domino 8 x 40; tenon width (est.)
DOM_LEG = 15 * MM                       # plunge into the leg (25 mm into the rail)
DOM_APRON_C = (19 * MM, 57 * MM)        # two per apron end, centres below the apron top
STR_PLUNGE = 28 * MM                    # stretcher mortise, plunged before the leg is tapered
DOM_CLEAT_APRON = 12 * MM               # cleat Domino: 12 mm into the apron, 28 into the cleat
SLOT = 0.1875                           # screw slot length each way in the cleats

# ---- est. -----------------------------------------------------------------
DENSITY = 35 / 1728                     # lb per cubic inch, cherry at about 35 lb/ft3
E_CHERRY = 1.49e6                       # psi
MOVE_COEF, MC_SWING = 0.00248, 4.0      # flatsawn cherry, per inch per 1% MC; yearly swing
BASKET_H, SHOE_H = 12.0, 5.0            # what has to fit above / below the shelf
STOOL_H, STOOL_SEAT, STOOL_FEET = 17.5, 15.0, 18.375   # companion stool (its page: 18 3/8 foot circle)
SHELF_LOAD = 40.0                       # lb, spread over the slats

# ---- derived --------------------------------------------------------------
LEG_L = H - TOP_T                                   # 29 1/4
FR_L, FR_D = LENGTH - 2 * OV_END, DEPTH - 2 * OV_FB  # 36 x 12 over the legs
SH_LONG, SH_END = FR_L - 2 * LEG, FR_D - 2 * LEG     # 33 / 9 apron lengths (no tenons)
AP_TOP = TOP_T + REVEAL                             # below the table top
AP_BOT = AP_TOP + AP_H
TAPER_TOP = AP_BOT + TAPER_BELOW_APRON              # below the table top
TAPER_LEN = H - TAPER_TOP
EDGE = TOP_T - BEV_RISE
UNDER_APRON = H - AP_BOT                            # floor to apron underside
STR_TOP = SHELF_TOP - SLAT_T                        # stretcher top above the floor
STR_BOT = STR_TOP - STR_H
FIELD = SLAT_N * SLAT_W + (SLAT_N - 1) * SLAT_GAP   # slat field, front to back
SLAT_L = FR_L - 2 * STR_SET                         # slat ends flush with the stretchers
SLAT_SPAN = FR_L - 2 * (STR_SET + STR_T)
CLEAT_L = FR_D - 2 * (SETBACK + AP_T)
DOM_Y0 = SETBACK + AP_T / 2 - DOM_T / 2             # apron mortise, from the leg's outer face
DOM_Y1 = DOM_Y0 + DOM_T
DOM_WALL = DOM_Y0                                   # leg wood outside the apron mortise
DOM_CLEAR = (LEG - DOM_LEG) - DOM_Y1                # between the two mortises in one leg
STR_M0 = STR_SET + STR_T / 2 - DOM_T / 2            # stretcher mortise, from the leg end face
STR_M1 = STR_M0 + DOM_T


def leg_w(h):
    """Leg width at height h above the floor (two inside faces taper)."""
    if h >= TAPER_LEN:
        return LEG
    return FOOT + (LEG - FOOT) * h / TAPER_LEN


import math
TAPER_DEG = math.degrees(math.atan((LEG - FOOT) / TAPER_LEN))
GAP_AT_SHELF = FR_D - 2 * leg_w(SHELF_TOP)          # between front and back legs
SLAT_REVEAL = (GAP_AT_SHELF - FIELD) / 2
STR_SH_TOP = FR_D - 2 * leg_w(STR_TOP)              # stretcher shoulder lengths
STR_SH_BOT = FR_D - 2 * leg_w(STR_BOT)
STR_WALL_IN = leg_w(STR_BOT) - STR_M1               # wood between mortise and tapered face
STR_MID = (STR_TOP + STR_BOT) / 2                   # stretcher mortise centre above the floor
STR_REMAIN = STR_PLUNGE - (LEG - leg_w(STR_MID))    # mortise depth left after the taper is cut
STR_BEHIND = LEG - STR_PLUNGE                       # wood behind the stretcher mortise
MOVE_TOP = DEPTH * MOVE_COEF * MC_SWING
MOVE_AT_SLOT = (CLEAT_L / 2 - 1.0) * MOVE_COEF * MC_SWING   # at the outer cleat screws

# slat sag under the shelf load, each slat carrying its share, simply supported
SLAT_I = SLAT_W * SLAT_T ** 3 / 12
SAG = 5 * (SHELF_LOAD / SLAT_N) * SLAT_SPAN ** 3 / (384 * E_CHERRY * SLAT_I)

# weight and tipping
LEG_VOL = LEG ** 2 * (LEG_L - TAPER_LEN) + TAPER_LEN * (LEG ** 2 + LEG * FOOT + FOOT ** 2) / 3
PARTS = [  # name, qty, T, W, L, stock, note
    ("Top", 1, TOP_T, DEPTH, LENGTH, "4/4", "underbevelled all round"),
    ("Leg", 4, LEG, LEG, LEG_L, "8/4", "two inside faces tapered"),
    ("Long apron", 2, AP_T, AP_H, SH_LONG, "4/4", "square ends, 2 Dominos each end"),
    ("End apron", 2, AP_T, AP_H, SH_END, "4/4", "square ends, 2 Dominos each end"),
    ("End stretcher", 2, STR_T, STR_H, math.ceil(STR_SH_BOT * 8) / 8 + 0.25, "4/4",
     "cut long, scribe to the legs"),
    ("Shelf slat", SLAT_N, SLAT_T, SLAT_W, SLAT_L, "4/4", "lapped on the stretchers"),
    ("Slat batten", 1, BAT_T, BAT_W, FIELD, "4/4", "under the slats at mid-span"),
    ("Top cleat", CLEAT_N, CLEAT_T, CLEAT_H, CLEAT_L, "4/4", "1 Domino each end, slotted for screws"),
]
VOL = sum(p[1] * p[2] * p[3] * p[4] for p in PARTS) - 4 * LEG * LEG * LEG_L + 4 * LEG_VOL
WEIGHT = VOL * DENSITY
TIP_ARM = FR_D / 2                                  # centre of mass to the front feet's outer edge
TIP_PULL = WEIGHT * TIP_ARM / H                     # horizontal pull at the top edge
TIP_PRESS = WEIGHT * TIP_ARM / OV_FB                # downward load on the front edge

# ---- checks ---------------------------------------------------------------
assert BEV_W <= OV_FB, "underbevel would cut into the leg tops front and back"
assert EDGE >= 0.3125, "top edge too thin"
assert AP_BOT <= TAPER_TOP, "apron joint must stay in the square part of the leg"
assert DOM_WALL >= 0.375, f"leg wall outside the apron mortise {DOM_WALL:.3f} < 3/8"
assert DOM_CLEAR >= 0.125, f"apron mortises meet inside the leg (clear {DOM_CLEAR:.3f})"
assert LEG - DOM_LEG - DOM_Y0 > 0 and DOM_LEG < LEG - 0.5, "apron mortise too deep for the leg"
assert REVEAL + DOM_APRON_C[0] - DOM_W / 2 >= 0.5, "top Domino too near the leg top"
assert DOM_APRON_C[0] - DOM_W / 2 >= 0.25 and AP_H - DOM_APRON_C[1] - DOM_W / 2 >= 0.25, \
    "Domino too near an apron edge"
assert DOM_APRON_C[1] - DOM_APRON_C[0] - DOM_W >= 0.375, "the two apron Dominos are too close"
assert STR_M0 >= 0.3125 and STR_WALL_IN >= 0.3125, "leg wall beside the stretcher mortise < 5/16"
assert STR_BEHIND >= 0.375, "stretcher mortise nearly through the leg"
assert 12 * MM <= STR_REMAIN <= 20 * MM, f"stretcher mortise depth after tapering {STR_REMAIN / MM:.1f} mm"
assert STR_REMAIN + 25 * MM >= DOM_L, "stretcher Domino bottoms out"
assert 0.125 <= SLAT_REVEAL <= 0.5, f"slat field does not sit between the legs ({SLAT_REVEAL:.3f})"
assert SAG <= 1 / 16, f"slats sag {SAG:.3f} under {SHELF_LOAD} lb"
assert SLOT >= 2 * MOVE_AT_SLOT, "cleat slots too short for the top's movement"
assert UNDER_APRON - SHELF_TOP >= BASKET_H + 1, "no room for a basket on the shelf"
assert min(STR_BOT, STR_TOP - BAT_T) >= SHOE_H + 1, "no room for shoes under the shelf"
assert TIP_PRESS >= 100, "a hand on the front edge could tip it"
assert CLEAT_H - REVEAL >= DOM_W + 0.25, "cleat does not overlap the apron enough for a Domino"

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

EXTRA = """
<style>
  .mort{fill:#6b4a2e;fill-opacity:.35;stroke:#4a3320;stroke-width:1;stroke-dasharray:4 2}
  .gap{fill:#333;fill-opacity:.55;stroke:none}
  .slat{fill:#e6c79c;stroke:#4a3320;stroke-width:1.1}
  .cut{fill:#f3dfbf;stroke:#4a3320;stroke-width:1.3}
  .ghost{fill:none;stroke:#9a8a7a;stroke-width:1;stroke-dasharray:6 4}
</style>
"""


def frac32(v):
    """Label to the nearest 1/32 inch."""
    n = round(v * 32)
    if n % 2 == 0:
        return frac(n / 32)
    whole, rem = divmod(n, 32)
    return (f"{whole} " if whole else "") + f"{rem}/32″"


class C(Drawing):
    def floor(self, x1, x2):
        self.line(x1, H, x2, H, "floor")

    def dim_v_small(self, y1, y2, px, label, pxo=None, anchor="start"):
        a, b = self.y(y1), self.y(y2)
        if pxo is not None:
            for yy in (a, b):
                self.add(f'<line class="ext" x1="{px:.1f}" y1="{yy:.1f}" x2="{pxo:.1f}" y2="{yy:.1f}"/>')
        self.add(f'<line class="dim" x1="{px:.1f}" y1="{a-14:.1f}" x2="{px:.1f}" y2="{a:.1f}" marker-end="url(#a)"/>')
        self.add(f'<line class="dim" x1="{px:.1f}" y1="{b+14:.1f}" x2="{px:.1f}" y2="{b:.1f}" marker-end="url(#a)"/>')
        self.text(px + (6 if anchor == "start" else -6), a - 3, label, "t", anchor)


def top_profile(length):
    """Section/edge view of the top: square upper edge, underbevel below."""
    return [(0, 0), (length, 0), (length, EDGE), (length - BEV_W, TOP_T), (BEV_W, TOP_T), (0, EDGE)]


def leg_poly(outer, inward):
    """Leg in elevation. outer = position of the plumb outer face; inward = +1 or -1."""
    return [(outer, TOP_T), (outer + inward * LEG, TOP_T), (outer + inward * LEG, TAPER_TOP),
            (outer + inward * FOOT, H), (outer, H)]


def front(path):
    d = C(800, 560, 110, 105)
    d.text(20, 24, "Front elevation, 1 in = 12 px", "h", "start")
    L0, L1 = OV_END, LENGTH - OV_END
    sy = H - SHELF_TOP
    d.rect(L0 + STR_SET, sy, L1 - STR_SET, sy + SLAT_T, "slat")          # front slat
    d.rect(LENGTH / 2 - BAT_W / 2, sy + SLAT_T, LENGTH / 2 + BAT_W / 2, sy + SLAT_T + BAT_T, "shelf")
    d.rect(L0 + LEG, AP_TOP, L1 - LEG, AP_BOT, "face")                    # front apron
    d.rect(L0 + LEG, TOP_T, L1 - LEG, AP_TOP, "gap")                      # shadow gap
    d.poly(leg_poly(L0, 1), "leg")
    d.poly(leg_poly(L1, -1), "leg")
    for x0 in (L0 + STR_SET, L1 - STR_SET - STR_T):                       # stretchers, hidden
        d.rect(x0, sy + SLAT_T, x0 + STR_T, sy + SLAT_T + STR_H, "hid")
    d.poly(top_profile(LENGTH), "wood")
    d.floor(-3, LENGTH + 3)
    d.text(d.x(LENGTH / 2), d.y(AP_TOP + AP_H / 2) + 4,
           f"apron {frac(AP_T)} × {frac(AP_H)}, set back {frac(SETBACK)}, {frac(REVEAL)} shadow gap above", "n")
    d.text(d.x(LENGTH / 2), d.y(sy) - 7, f"slatted shelf, {SLAT_N} slats {frac(SLAT_T)} × {frac(SLAT_W)}", "n")
    d.text(d.x(LENGTH / 2), d.y(sy + SLAT_T + BAT_T) + 14, "batten under the slats", "n")
    # top
    d.dim_h(0, LENGTH, 44, f"{frac(LENGTH)} overall", pyo=d.y(0))
    d.dim_h(0, L0, 70, frac(OV_END), pyo=d.y(0))
    d.dim_h(L0, L1, 70, f"{frac(FR_L)} over the legs", pyo=d.y(TOP_T))
    d.dim_h(L1, LENGTH, 70, frac(OV_END), pyo=d.y(0))
    # left
    d.dim_v(0, H, 50, f"{frac(H)} overall", pxo=d.x(0))
    d.dim_v(TOP_T, H, 78, f"{frac(LEG_L)} leg", pxo=d.x(L0))
    # right
    c1 = d.x(LENGTH) + 20
    d.dim_v_small(0, TOP_T, c1, f"{frac(TOP_T)} top, {frac(EDGE)} edge", pxo=d.x(LENGTH))
    d.dim_v_text(AP_TOP, AP_BOT, c1, f"{frac(AP_H)} apron", pxo=d.x(L1))
    d.dim_v(AP_BOT, H, c1 + 62, f"{frac(UNDER_APRON)} floor to apron", pxo=d.x(L1), left=False)
    d.dim_v(sy, H, c1 + 26, f"{frac(SHELF_TOP)} shelf top", pxo=d.x(L1), left=False)
    d.dim_v(TAPER_TOP, H, c1 + 96, f"{frac(TAPER_LEN)} taper, {TAPER_DEG:.1f}°", pxo=d.x(L1 - LEG), left=False)
    # bottom
    yb = d.y(H) + 28
    d.dim_h_small(L0, L0 + FOOT, yb, f"{frac(FOOT)} foot", pyo=d.y(H), side="left")
    d.dim_h(L0 + LEG, L1 - LEG, yb + 4, f"{frac(SH_LONG)} apron, shoulder to shoulder = cut length",
            pyo=d.y(AP_BOT), below=True)
    d.save(path, "MCM hallway console, front elevation", EXTRA)


def side(path):
    d = C(470, 560, 110, 105)
    d.text(20, 24, "Side elevation, 1 in = 12 px", "h", "start")
    F0, B1 = OV_FB, DEPTH - OV_FB
    sy = H - SHELF_TOP
    y0 = DEPTH / 2 - FIELD / 2
    for i in range(SLAT_N):
        a = y0 + i * (SLAT_W + SLAT_GAP)
        d.rect(a, sy, a + SLAT_W, sy + SLAT_T, "slat")
    st, sb = sy + SLAT_T, sy + SLAT_T + STR_H
    d.poly([(F0 + leg_w(STR_TOP), st), (B1 - leg_w(STR_TOP), st),
            (B1 - leg_w(STR_BOT), sb), (F0 + leg_w(STR_BOT), sb)], "face")
    d.rect(F0 + LEG, AP_TOP, B1 - LEG, AP_BOT, "face")
    d.rect(F0 + LEG, TOP_T, B1 - LEG, AP_TOP, "gap")
    d.poly(leg_poly(F0, 1), "leg")
    d.poly(leg_poly(B1, -1), "leg")
    d.poly(top_profile(DEPTH), "wood")
    d.floor(-3, DEPTH + 3)
    d.text(d.x(DEPTH / 2), d.y(AP_TOP + AP_H / 2) + 4, "end apron", "n")
    d.text(d.x(DEPTH / 2), d.y((st + sb) / 2) + 4, f"stretcher {frac(STR_T)} × {frac(STR_H)}", "n")
    d.text(d.x(F0) - 6, d.y(H) - 8, "front", "n", "end")
    d.text(d.x(B1) + 6, d.y(H) - 8, "wall", "n", "start")
    d.dim_h(0, DEPTH, 44, f"{frac(DEPTH)} overall", pyo=d.y(0))
    d.dim_h(F0, B1, 70, f"{frac(FR_D)} over the legs", pyo=d.y(TOP_T))
    d.text(d.x(0) - 5, 74, frac(OV_FB), "t", "end")
    d.text(d.x(DEPTH) + 5, 74, frac(OV_FB), "t", "start")
    d.dim_v(0, H, 50, f"{frac(H)} overall", pxo=d.x(0))
    c1 = d.x(DEPTH) + 22
    d.dim_v(AP_BOT, sy, c1, f"{frac(UNDER_APRON - SHELF_TOP)} clear above the shelf", pxo=d.x(B1), left=False)
    d.dim_v(sy, H, c1, f"{frac(SHELF_TOP)}", pxo=d.x(B1), left=False)
    d.dim_v(sb, H, c1 + 34, f"{frac(STR_BOT)} clear below", pxo=d.x(B1 - leg_w(STR_BOT)), left=False)
    yb = d.y(H) + 28
    d.dim_h(y0, y0 + FIELD, yb, f"{frac(FIELD)} slat field ({frac(SLAT_GAP)} gaps)", pyo=d.y(sy + SLAT_T), below=True)
    d.save(path, "MCM hallway console, side elevation", EXTRA)


def plan(path):
    d = C(800, 330, 110, 90)
    d.text(20, 24, "Plan, top removed (its outline dashed), 1 in = 12 px", "h", "start")
    L0, L1, F0, B1 = OV_END, LENGTH - OV_END, OV_FB, DEPTH - OV_FB
    y0 = DEPTH / 2 - FIELD / 2
    for i in range(SLAT_N):                                    # slats, below
        a = y0 + i * (SLAT_W + SLAT_GAP)
        d.rect(L0 + STR_SET, a, L1 - STR_SET, a + SLAT_W, "slat")
    d.rect(0, 0, LENGTH, DEPTH, "ghost")
    d.rect(BEV_W, BEV_W, LENGTH - BEV_W, DEPTH - BEV_W, "ghost")
    d.rect(L0 + LEG, F0 + SETBACK, L1 - LEG, F0 + SETBACK + AP_T, "face")
    d.rect(L0 + LEG, B1 - SETBACK - AP_T, L1 - LEG, B1 - SETBACK, "face")
    d.rect(L0 + SETBACK, F0 + LEG, L0 + SETBACK + AP_T, B1 - LEG, "face")
    d.rect(L1 - SETBACK - AP_T, F0 + LEG, L1 - SETBACK, B1 - LEG, "face")
    for k in range(CLEAT_N):
        cx = LENGTH / 2 + (k - (CLEAT_N - 1) / 2) * CLEAT_SPACING
        d.rect(cx - CLEAT_T / 2, F0 + SETBACK + AP_T, cx + CLEAT_T / 2, B1 - SETBACK - AP_T, "wood")
        for yy in (DEPTH / 2, F0 + SETBACK + AP_T + 1.0, B1 - SETBACK - AP_T - 1.0):
            d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(yy):.1f}" r="2.2" fill="#1f5fa8"/>')
    for lx in (L0, L1 - LEG):
        for ly in (F0, B1 - LEG):
            d.rect(lx, ly, lx + LEG, ly + LEG, "leg")
    d.text(d.x(LENGTH), d.y(DEPTH) + 16, "top cleats (3): fixed screw at the centre, slotted front and back", "n", "end")
    d.text(d.x(F0) + 0, d.y(DEPTH) + 16, "front", "n", "start")
    d.text(d.x(0), d.y(0) - 6, "wall side", "n", "start")
    d.dim_h(0, LENGTH, 48, f"{frac(LENGTH)} top", pyo=d.y(0))
    d.dim_h(L0, L1, 68, f"{frac(FR_L)} over the legs", pyo=d.y(F0))
    d.dim_v(0, DEPTH, 50, f"{frac(DEPTH)} top", pxo=d.x(0))
    d.dim_v(F0, B1, 78, f"{frac(FR_D)}", pxo=d.x(L0))
    yb = d.y(DEPTH) + 30
    d.dim_h(L0 + LEG, L1 - LEG, yb, f"{frac(SH_LONG)} long apron", pyo=d.y(B1), below=True)
    c1 = d.x(LENGTH) + 22
    d.dim_v(F0 + LEG, B1 - LEG, c1, f"{frac(SH_END)} end apron", pxo=d.x(L1), left=False)
    d.save(path, "MCM hallway console, plan with the top removed", EXTRA)


def leg(path):
    """One leg seen from the end of the table, with the mortise positions."""
    s = 16
    d = C(760, 620, 120, 80, s=s)
    d.text(20, 24, "Leg, 1 in = 16 px. Cut every mortise while the leg is still square, then taper.", "h", "start")
    d.text(20, 44, "A front leg seen from the end of the table: front (outer) face at left. The face at right takes the end apron "
           "and the stretcher.", "n", "start")
    d.text(20, 59, "The other inside face takes the long apron at the same heights and has no stretcher mortise.", "n", "start")
    lt = TAPER_TOP - TOP_T                      # leg-top datum from here on
    d.poly([(0, 0), (LEG, 0), (LEG, lt), (FOOT, LEG_L), (0, LEG_L)], "leg")
    for c in DOM_APRON_C:
        y = REVEAL + c
        d.rect(LEG - DOM_LEG, y - DOM_W / 2, LEG, y + DOM_W / 2, "mort")
    tx = d.x(LEG) + 34
    d.leader(d.x(LEG), d.y(REVEAL), tx, d.y(REVEAL) - 12, f"apron top edge, {frac(REVEAL)} below the leg top")
    d.leader(d.x(LEG), d.y(REVEAL + DOM_APRON_C[0]), tx, d.y(REVEAL + DOM_APRON_C[0]) + 2,
             f"apron mortises: 8 mm cutter, {DOM_LEG / MM:.0f} mm deep, centres {REVEAL + DOM_APRON_C[0]:.2f}″ and "
             f"{REVEAL + DOM_APRON_C[1]:.2f}″ below the leg top")
    d.text(tx + 3, d.y(REVEAL + DOM_APRON_C[0]) + 21,
           f"({DOM_APRON_C[0] / MM:.0f} and {DOM_APRON_C[1] / MM:.0f} mm below the apron's top edge), "
           f"centred {frac(SETBACK + AP_T / 2)} from the outer face", "n", "start")
    d.text(tx + 3, d.y(lt) + 14, f"taper starts {frac(TAPER_BELOW_APRON)} below the apron, on both inside faces:", "n", "start")
    d.text(tx + 3, d.y(lt) + 29, f"{frac(LEG - FOOT)} in {frac(TAPER_LEN)} = {TAPER_DEG:.1f}° per face", "n", "start")
    sm = LEG_L - STR_MID
    wm = leg_w(STR_MID)
    d.rect(wm - STR_REMAIN, sm - DOM_W / 2, wm, sm + DOM_W / 2, "mort")
    d.line(0, LEG_L - STR_TOP, leg_w(STR_TOP), LEG_L - STR_TOP, "hid")
    d.line(0, LEG_L - STR_BOT, leg_w(STR_BOT), LEG_L - STR_BOT, "hid")
    d.leader(d.x(wm), d.y(sm), tx, d.y(sm) - 26,
             f"stretcher mortise: centre {frac(STR_MID)} above the floor ({frac(sm)} below the leg top),")
    d.text(tx + 3, d.y(sm) - 7, f"plunged {STR_PLUNGE / MM:.0f} mm before tapering, which leaves about "
           f"{STR_REMAIN / MM:.0f} mm; centred {frac(STR_SET + STR_T / 2)} from the end face", "n", "start")
    d.text(tx + 3, d.y(sm) + 8, f"leg is {frac32(leg_w(STR_TOP))} wide at the stretcher's top edge, "
           f"{frac32(leg_w(STR_BOT))} at its bottom edge", "n", "start")
    d.dim_v(0, lt, d.x(0) - 22, f"{frac(lt)} square", pxo=d.x(0))
    d.dim_v(lt, LEG_L, d.x(0) - 22, f"{frac(TAPER_LEN)} taper", pxo=d.x(0))
    d.dim_v(0, LEG_L, d.x(0) - 54, f"{frac(LEG_L)}", pxo=d.x(0))
    d.dim_h_small(0, FOOT, d.y(LEG_L) + 22, f"{frac(FOOT)} foot", pyo=d.y(LEG_L))
    d.dim_h_small(0, LEG, d.y(0) - 10, frac(LEG), pyo=d.y(0), side="left")
    d.save(path, "MCM hallway console, leg with taper and mortise positions", EXTRA)


def details(path):
    """Left: section through the front edge. Right: plan section of a leg at the apron Dominos."""
    s = 80
    d = C(1120, 470, 70, 110, s=s)
    d.text(20, 24, "Details, 1 in = 80 px", "h", "start")
    d.text(d.x(0), 52, "Section through the front edge (looking along the table)", "n", "start")
    # x = depth from the top's front edge, y = down from the table top
    span = 4.2
    d.poly([(0, 0), (span, 0), (span, TOP_T), (BEV_W, TOP_T), (0, EDGE)], "wood")
    d.rect(OV_FB, TOP_T, OV_FB + LEG, 4.3, "leg")
    d.rect(OV_FB + SETBACK, AP_TOP, OV_FB + SETBACK + AP_T, AP_BOT, "cut")
    cl0 = OV_FB + SETBACK + AP_T
    d.rect(cl0, TOP_T, span, TOP_T + CLEAT_H, "shelf")
    d.leader(d.x(OV_FB + LEG - 0.2), d.y(4.1), d.x(OV_FB + LEG) + 30, d.y(4.1), "leg (beyond)")
    d.text(d.x(OV_FB + SETBACK + AP_T / 2), d.y(AP_BOT) + 14, "apron", "n")
    d.text(d.x((cl0 + span) / 2 + 0.35), d.y(TOP_T + CLEAT_H / 2) + 4, "top cleat", "n")
    d.dim_h(0, BEV_W, d.y(TOP_T) + 30, f"{frac(BEV_W)} bevel", pyo=d.y(TOP_T), below=True)
    d.dim_h(0, OV_FB, d.y(0) - 14, f"{frac(OV_FB)} overhang", pyo=d.y(0))
    d.dim_v(0, EDGE, d.x(0) - 16, f"{frac(EDGE)}", pxo=d.x(0))
    d.dim_v(0, TOP_T, d.x(0) - 44, f"{frac(TOP_T)}", pxo=d.x(0))
    d.dim_v_text(TOP_T, AP_TOP, d.x(OV_FB) - 30, f"{frac(REVEAL)} gap", pxo=d.x(OV_FB + SETBACK), side="left")
    d.dim_h_small(OV_FB, OV_FB + SETBACK, d.y(AP_BOT) + 34, f"{frac(SETBACK)} set back", pyo=d.y(AP_BOT), side="left")

    # plan section of a front leg, origin at its outer corner
    ox = 6.4
    d.text(d.x(ox - 0.6), 52, "Plan section of a leg at the apron Dominos (outer corner at lower left)", "n", "start")

    def X(v): return ox + v
    def Y(v): return 1.9 + LEG - v          # v measured up from the front (outer) face
    d.rect(X(0), Y(LEG), X(LEG), Y(0), "leg")
    d.rect(X(LEG), Y(SETBACK + AP_T), X(LEG + 1.6), Y(SETBACK), "cut")          # front apron
    d.rect(X(LEG - DOM_LEG), Y(DOM_Y1), X(LEG + 25 * MM), Y(DOM_Y0), "mort")
    d.rect(X(SETBACK), Y(LEG + 1.6), X(SETBACK + AP_T), Y(LEG), "cut")          # end apron
    d.rect(X(DOM_Y0), Y(LEG + 25 * MM), X(DOM_Y1), Y(LEG - DOM_LEG), "mort")
    d.text(d.x(X(LEG + 1.25)), d.y(Y(SETBACK + AP_T)) - 8, "front apron", "n")
    d.text(d.x(X(SETBACK + AP_T)) + 8, d.y(Y(LEG + 1.3)), "end apron", "n", "start")
    d.dim_h(X(0), X(LEG), d.y(Y(0)) + 34, frac(LEG), pyo=d.y(Y(0)), below=True)
    d.dim_v_text(Y(DOM_Y0), Y(0), d.x(X(LEG + 1.6)) + 16, f"{frac32(DOM_WALL)} wall", pxo=d.x(X(LEG)))
    lx, ly = d.x(X(LEG)) + 30, d.y(Y(LEG)) - 40
    d.leader(d.x(X((DOM_Y1 + LEG - DOM_LEG) / 2)), d.y(Y((DOM_Y1 + LEG - DOM_LEG) / 2)), lx, ly,
             f"{DOM_CLEAR:.2f}″ of leg between the two mortises")
    d.text(lx + 3, ly + 19, f"8 × 40 Domino: {DOM_LEG / MM:.0f} mm in the leg, 25 mm in the apron", "n", "start")
    d.save(path, "MCM hallway console, top edge and leg joint details", EXTRA)


def report():
    print("MCM hallway console")
    print(f"  overall {LENGTH:g} x {DEPTH:g} x {H:g}; frame over legs {FR_L:g} x {FR_D:g}")
    print(f"  leg {LEG_L} long, square for {TAPER_TOP - TOP_T}, taper {TAPER_LEN} at {TAPER_DEG:.2f} deg to {FOOT}")
    print(f"  top edge {EDGE}, apron underside {UNDER_APRON} off the floor")
    print(f"  shelf top {SHELF_TOP}, clear above {UNDER_APRON - SHELF_TOP}, below stretcher {STR_BOT}, below batten {STR_TOP - BAT_T}")
    print(f"  leg width at shelf top {leg_w(SHELF_TOP):.3f}, stretcher top {leg_w(STR_TOP):.3f}, bottom {leg_w(STR_BOT):.3f}")
    print(f"  gap between legs at the shelf {GAP_AT_SHELF:.3f}; slat field {FIELD}; reveal each side {SLAT_REVEAL:.3f}")
    print(f"  stretcher shoulders {STR_SH_TOP:.3f} (top edge) / {STR_SH_BOT:.3f} (bottom edge)")
    print(f"  slat length {SLAT_L}, span {SLAT_SPAN}; sag {SAG:.3f} at {SHELF_LOAD:g} lb spread")
    print(f"  apron Domino: wall {DOM_WALL:.3f}, mortise {DOM_Y0:.3f}-{DOM_Y1:.3f} from the outer face, "
          f"clear between mortises {DOM_CLEAR:.3f}")
    print(f"  stretcher Domino: wall outside {STR_M0:.3f}, inside {STR_WALL_IN:.3f}, behind {STR_BEHIND:.3f}; "
          f"plunge {STR_PLUNGE / MM:.0f} mm, {STR_REMAIN / MM:.1f} mm left after tapering")
    print(f"  top movement {MOVE_TOP:.3f} over {DEPTH:g} in; at the slotted screws {MOVE_AT_SLOT:.3f}")
    print(f"  weight about {WEIGHT:.1f} lb; tips at {TIP_PULL:.1f} lbf pulling at the top, "
          f"or {TIP_PRESS:.0f} lb pressing on the front edge")
    print(f"  stool: {STOOL_H} high vs {STR_BOT:.2f} under the shelf -> does not go under; beside it the pair needs "
          f"{LENGTH + 2 + STOOL_FEET:.1f} of wall and the stool stands {STOOL_FEET - DEPTH:.1f} proud of the console")
    print(f"  without the shelf: {UNDER_APRON} under the apron and {SH_LONG} between legs vs stool {STOOL_H} x {STOOL_FEET}")
    print("\nCut list (finished sizes)")
    bf4 = bf8 = 0.0
    for name, q, t, w, l, stock, note in PARTS:
        print(f"  {name:14s} {q}  {frac(t)} x {frac(w)} x {frac(l)}  {stock}  {note}")
        if stock == "8/4":
            bf8 += q * 2 * (w + 0.25) * (l + 1) / 144
        else:
            bf4 += q * 1 * (w + 0.25) * (l + 1) / 144
    ndom = 2 * 8 + 4 + 2 * CLEAT_N
    print(f"  Domino 8 x 40: {ndom}")
    print(f"\nBoard feet (parts + 1/4 width, 1 length): 4/4 {bf4:.1f}, 8/4 {bf8:.1f}; "
          f"buy 4/4 {bf4 * 1.4:.0f}, 8/4 {bf8 * 1.5:.0f}")


if __name__ == "__main__":
    report()
    for name, fn in (("front", front), ("side", side), ("plan", plan), ("leg", leg), ("details", details)):
        fn(os.path.join(OUT, f"mcm-console-{name}.svg"))
    print("\nwrote public/static/woodworking/mcm-console-{front,side,plan,leg,details}.svg")
