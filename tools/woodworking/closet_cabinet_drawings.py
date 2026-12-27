#!/usr/bin/env python3
"""Closet-alcove cabinet: a frameless plywood case, two full-overlay doors on Blum CLIP top BLUMOTION hinges.

Usage: python3 tools/woodworking/closet_cabinet_drawings.py
Writes public/static/woodworking/closet-cabinet-{plan,front,section,hinge,cuts}.svg and prints the numbers the
page repeats. Inches throughout, except the hinge cup and plate, which are metric by nature (mm with inches).

Axes: x runs from the left wall (x = 0) to the right; y runs out from the back wall (y = 0, the plane the back
of the case sits on); z is height above the floor.
Geometry: the case is a frameless box with a separate plinth. A strip of plywood (the 'filler', blank 2 in,
scribed to about 1 1/2 in) is Domino'd to the left side's outer face, flush with the case front, so the left
door's hinge edge stands far enough from the wall for the door to open to about 90 degrees. The right side
stands 1/8 in from the white unit's panel. The doors cover the sides' front edges (full overlay).
Tags: (stated) from the owner, (est.) read off her photo, a retailer snippet or assumed, (chosen) a design
decision, (derived) worked out from those.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "static", "woodworking")


def frac(v):
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if rem == 0:
        return f"{whole}″"
    g = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
         9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}[rem]
    return (f"{whole} " if whole else "") + g + "″"


def mm(v):
    return f"{v:g} mm ({v / 25.4:.3f}″)"


# ---- the space ---------------------------------------------------------------------------------
G = 28.0                # width of the gap at the back plane, left wall to the white unit's panel (stated)
H_TOTAL = 72.0          # to the top of the 'little shelf' (stated)
D_MAX = 12.0            # about 12 in deep (stated)
PANEL_FRONT_Y = 10.0    # the white unit's side panel stands 10 in out from the back plane (stated)
SWITCH_Y = 14.0         # the light switch is 14 in out from the back wall, on the left wall (stated)
SWITCH_W = 2.75         # plate width, centred on SWITCH_Y unless 14 in is its near edge (est.)
SWITCH_PROJ = 0.45      # how far the plate stands out of the left wall (est.: measure)
CASING_Y = 24.0         # the door casing starts 24 in out on the left wall (stated)
CASING_PROJ = 0.75      # (est.)
BASEBOARD_T = 0.75      # (est.)
BASEBOARD_H = 5.25      # tallest baseboard assumed, 4 to 5½ in (est.: measure)
# ---- sheet goods ---------------------------------------------------------------------------------
PLY = 0.71              # "3/4 in" maple-veneer plywood: measure yours (est.)
BACK_T = 0.25
RABBET_D = 0.375        # the back sits in a 1/4 in wide, 3/8 in deep rabbet
# ---- the Blum CLIP top BLUMOTION 110 deg full overlay hinge (her hinges) ----------------------------------
CUP_D_MM = 35.0         # cup bore (read on a retailer listing: 35 mm bore)
CUP_DEPTH_MM = 13.0     # cup depth on the listing: bore 12.5 mm deep, max 13 (est.)
BORE_MM = 12.5
TAB_MM = 5.0            # boring distance, edge of the cup hole to the door edge: a '5 mm tab' on the listing; Blum's range is 3 to 6 (est.)
CUP_EDGE_MM = CUP_D_MM / 2 + TAB_MM        # cup centre to the door edge: 22.5 mm
OVERLAY_MM = 16.0       # 0 mm plate, full overlay: the door covers 16 mm of the side panel's edge (est.)
PLATE_SETBACK_MM = 37.0 # plate screw line from the case's front edge (est.: the usual frameless figure)
MIN_DOOR_T_MM = 16.0    # minimum door thickness on the listing
HINGE_OPEN = 110.0      # rated opening angle (stated on the package)
# ---- decisions -----------------------------------------------------------------------------------
GAP_R = 0.125           # clear of the white unit's panel (chosen)
FILLER = 1.5            # visible width of the left filler, after scribing (chosen); blank is 2 in
FILLER_BLANK = 2.0
D_C = 11.125            # case depth, back edge to front edge (chosen: what the 12 in budget leaves)
DOOR_T = 0.75
DOOR_GAP = 1 / 16       # door back to the case front edge: the BLUMOTION bumper (est.)
CENTRE_GAP = 0.125
REVEAL = 0.125          # door to the case top and bottom
PLINTH_H = 5.5          # the case passes over the baseboard (chosen)
TOE_RECESS = 2.0
SHELF_SETBACK = 1.25    # adjustable shelves stop short of the case front so the door organizer clears
SHELF_W_CLR = 0.125     # shelf width under the interior so it drops onto the pins
HINGES_PER_DOOR = 4
HINGE_END = 4.0         # first and last hinge centre from the door end (est.: Blum's rule of thumb is about 80-100 mm)
ORG_RAIL_T, ORG_RAIL_W, PEG_PROUD = 0.25, 1.0, 0.75    # door organizer (chosen)
LB_PER_IN3 = 0.0224     # maple-veneer plywood (est.)
SHELF_LB = 35.0         # a loaded shelf (est.)
SHELF_SPAN_MAX = 26.0
BIN = dict(w=11.5, d=9.5, h=5.75)

# ---- derived x positions (from the left wall) ----------------------------------------------------------
X_CASE_L = FILLER                           # the left side's outside face
X_CASE_R = G - GAP_R                        # the right side's outside face
W_C = X_CASE_R - X_CASE_L
W_I = W_C - 2 * PLY
SIDE_L = (X_CASE_L, X_CASE_L + PLY)
SIDE_R = (X_CASE_R - PLY, X_CASE_R)
OVERLAY = OVERLAY_MM / 25.4
OUT_REVEAL = PLY - OVERLAY                  # the door edge stands this far inside the side's outside face
DOOR_W = (W_C - 2 * OUT_REVEAL - CENTRE_GAP) / 2
H_C = H_TOTAL - PLINTH_H
DOOR_H = H_C - 2 * REVEAL
X_DL = (X_CASE_L + OUT_REVEAL, X_CASE_L + OUT_REVEAL + DOOR_W)
X_DR = (X_CASE_R - OUT_REVEAL - DOOR_W, X_CASE_R - OUT_REVEAL)
# ---- y positions (from the back wall) ---------------------------------------------------------------------
Y_DOOR_B = D_C + DOOR_GAP
Y_DOOR_F = Y_DOOR_B + DOOR_T
# ---- plinth ---------------------------------------------------------------------------------------------
PL_X0, PL_X1 = X_CASE_L + 0.125, X_CASE_R - 0.125
W_PL = PL_X1 - PL_X0
PL_Y0 = BASEBOARD_T + 0.125
PL_Y1 = D_C - TOE_RECESS
PL_DEPTH = PL_Y1 - PL_Y0
# ---- interior ------------------------------------------------------------------------------------------
H_I = H_C - 2 * PLY
BAGS, BINS, CLOTHES = 14.0, 7.5, 10.25
N_SHELVES = 5
CAPS = H_I - (BAGS + BINS + 3 * CLOTHES + N_SHELVES * PLY)
BAYS = [("bags", BAGS), ("bins", BINS), ("clothes 1", CLOTHES), ("clothes 2", CLOTHES),
        ("clothes 3", CLOTHES), ("caps", CAPS)]
SHELF_FIXED_W, SHELF_FIXED_D = W_I, D_C - BACK_T
SHELF_ADJ_W, SHELF_ADJ_D = W_I - 2 * SHELF_W_CLR, D_C - BACK_T - SHELF_SETBACK
BACK_W, BACK_H = W_I + 2 * RABBET_D, H_I + 2 * RABBET_D
NAILER_W = 3.0
ORG_PROJ = ORG_RAIL_T + PEG_PROUD
HINGE_Z = [HINGE_END + i * (DOOR_H - 2 * HINGE_END) / (HINGES_PER_DOOR - 1) for i in range(HINGES_PER_DOOR)]
PLATE_Y = PLATE_SETBACK_MM / 25.4          # screw line, measured back from the case's FRONT edge


def shelf_tops():
    z = PLINTH_H + PLY
    out = []
    for name, h in BAYS[:-1]:
        z += h
        out.append((z, z + PLY))
        z += PLY
    return out


SHELVES = shelf_tops()
RAILS_Z = [(SHELVES[2][1] + SHELVES[3][0]) / 2, (SHELVES[3][1] + SHELVES[4][0]) / 2]


# ---- plan geometry ---------------------------------------------------------------------------------------
def slab(side, theta):
    """The open door's slab in plan (4 corners), hinged on its outer back corner (est.)."""
    t = math.radians(theta)
    c, s = math.cos(t), math.sin(t)
    if side == "L":
        px, py = X_DL[0], Y_DOOR_B
        rel = [(0, 0), (DOOR_W, 0), (DOOR_W, DOOR_T), (0, DOOR_T)]
        return [(px + a * c - b * s, py + a * s + b * c) for a, b in rel]
    px, py = X_DR[1], Y_DOOR_B
    rel = [(0, 0), (-DOOR_W, 0), (-DOOR_W, DOOR_T), (0, DOOR_T)]
    return [(px + a * c + b * s, py - a * s + b * c) for a, b in rel]


def overlap(poly, rect, eps=1e-9):
    """Separating-axis test: convex polygon against an axis-aligned rectangle (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = rect
    rp = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    axes = [(1, 0), (0, 1)]
    for i in range(len(poly)):
        ax, ay = poly[(i + 1) % len(poly)][0] - poly[i][0], poly[(i + 1) % len(poly)][1] - poly[i][1]
        axes.append((-ay, ax))
    for nx, ny in axes:
        a = [nx * p[0] + ny * p[1] for p in poly]
        b = [nx * p[0] + ny * p[1] for p in rp]
        if max(a) <= min(b) + eps or max(b) <= min(a) + eps:
            return False
    return True


WALL = (-5.0, 0.0, 0.0, 40.0)
SWITCH = (0.0, SWITCH_Y - SWITCH_W / 2, SWITCH_PROJ, SWITCH_Y + SWITCH_W / 2)
CASING = (0.0, CASING_Y, CASING_PROJ, 40.0)
PANEL = (G, 0.0, G + 6.0, PANEL_FRONT_Y)
OBST = {"L": [("the left wall", WALL), ("the switch plate", SWITCH), ("the door casing", CASING)],
        "R": [("the white unit's panel", PANEL)]}


def free_angle(side, limit=HINGE_OPEN):
    a = 0.0
    while a + 0.1 <= limit + 1e-9:
        if any(overlap(slab(side, a + 0.1), r) for _, r in OBST[side]):
            return round(a, 1)
        a += 0.1
    return limit


def first_hit(side, angle):
    for nm, r in OBST[side]:
        if overlap(slab(side, angle), r):
            return nm
    return None


THETA_L = free_angle("L")
THETA_R = free_angle("R")
R110 = slab("R", HINGE_OPEN)
R_PANEL_CLEAR = min(p[1] for p in R110) - PANEL_FRONT_Y

# ---- weights and loads (est.) -------------------------------------------------------------------------
PLY_PARTS = [
    ("Side", 2, D_C, H_C), ("Top", 1, W_I, D_C), ("Bottom", 1, W_I, D_C),
    ("Fixed shelf", 1, SHELF_FIXED_W, SHELF_FIXED_D), ("Adjustable shelf", 4, SHELF_ADJ_W, SHELF_ADJ_D),
    ("Door", 2, DOOR_W, DOOR_H), ("Nailer", 2, NAILER_W, W_I), ("Filler", 1, FILLER_BLANK, H_C),
    ("Plinth rail", 2, PLINTH_H - 0.125, W_PL), ("Plinth cross piece", 3, PLINTH_H - 0.125, PL_DEPTH - 2 * PLY),
]
PLY_AREA = sum(q * a * b for _, q, a, b in PLY_PARTS)
CASE_LB = (PLY_AREA * PLY + BACK_W * BACK_H * BACK_T) * LB_PER_IN3
DOOR_LB = DOOR_W * DOOR_H * PLY * LB_PER_IN3
LOADED_LB = CASE_LB + N_SHELVES * SHELF_LB
CG_Y = 5.0
TIP_FORCE_60 = CASE_LB * (PL_Y1 - CG_Y) / 60.0
EDGE_BAND_IN = 2 * 2 * (DOOR_W + DOOR_H) + 2 * H_C + 3 * W_I + 4 * SHELF_ADJ_W   # doors all round, the sides' front edges, top/bottom/fixed shelf fronts, shelf fronts
SHELF_SAG = 5 * (SHELF_LB / SHELF_ADJ_W) * SHELF_ADJ_W ** 4 / (384 * 1.2e6 * (SHELF_ADJ_D * PLY ** 3 / 12))

# ---- assertions ------------------------------------------------------------------------------------------
assert abs(PLINTH_H + H_C - H_TOTAL) < 1e-9, "heights must sum to 72 in"
assert Y_DOOR_F <= D_MAX + 1e-9, f"case + doors are {Y_DOOR_F:.4f} in deep, over {D_MAX} in"
assert abs((X_DR[0] - X_DL[1]) - CENTRE_GAP) < 1e-9, "centre gap"
assert abs(2 * DOOR_W + CENTRE_GAP + 2 * OUT_REVEAL - W_C) < 1e-9, "doors plus reveals equal the case width"
assert OUT_REVEAL > 0.0 and OUT_REVEAL < 0.2, f"outside reveal {OUT_REVEAL:.3f}"
assert DOOR_T * 25.4 >= MIN_DOOR_T_MM and DOOR_T * 25.4 - BORE_MM >= 4.0, "door too thin for the cup"
assert BORE_MM <= CUP_DEPTH_MM
assert X_CASE_L > BASEBOARD_T, "the case side must stand clear of the left baseboard"
assert PLINTH_H >= BASEBOARD_H, "the case bottom must pass over the baseboard"
assert PL_X0 > BASEBOARD_T and PL_X1 < G and PL_Y0 > BASEBOARD_T, "the plinth must clear the baseboards and the panel"
assert PL_DEPTH > 6.0
assert FILLER_BLANK >= FILLER + 0.25, "filler blank needs 1/4 in to scribe off"
assert 8.0 <= CAPS <= 10.0, f"cap bay {CAPS:.2f}"
assert SHELF_ADJ_W <= W_I - 0.0625 and SHELF_ADJ_W <= SHELF_SPAN_MAX and SHELF_FIXED_W <= SHELF_SPAN_MAX
assert SHELF_SAG < 0.06, f"shelf sag {SHELF_SAG:.3f}"
ORG_GAP = Y_DOOR_B - (D_C - SHELF_SETBACK)
assert ORG_GAP - ORG_PROJ >= 0.25, "organizer fouls the shelf fronts"
for z in RAILS_Z:
    assert all(not (s0 - 0.5 < z < s1 + 0.5) for s0, s1 in SHELVES), "an organizer rail sits on a shelf"
assert THETA_L >= 88.0, f"left door opens only {THETA_L:.1f} deg before it touches {first_hit('L', THETA_L + 0.1)}"
assert THETA_R >= HINGE_OPEN - 1e-9, f"right door stops at {THETA_R}"
assert R_PANEL_CLEAR > 0.5, "the right door at 110 deg is too close to the white unit's panel"
SW_NEAR_CENTRED = SWITCH_Y - SWITCH_W / 2
SW_CLEAR_CENTRED = SW_NEAR_CENTRED - Y_DOOR_F
SW_CLEAR_EDGE = SWITCH_Y - Y_DOOR_F
assert SW_CLEAR_CENTRED > 0.5 and CASING_Y > Y_DOOR_F
assert all(HINGE_END <= z <= DOOR_H - HINGE_END + 1e-9 for z in HINGE_Z)
GAP_BETWEEN_HINGES = (DOOR_H - 2 * HINGE_END) / (HINGES_PER_DOOR - 1)
assert GAP_BETWEEN_HINGES <= 22.0 and GAP_BETWEEN_HINGES > DOOR_W, "hinge spacing: wider than the door, no more than 22 in"
assert DOOR_LB / HINGES_PER_DOOR <= 4.0, "over 4 lb a hinge"
assert abs(CUP_D_MM / 25.4 - 1.378) < 0.001

CUTS = [
    ("Side", 2, "¾″ ply", D_C, H_C, "¼″ × ⅜″ rabbet on the back inside edge"),
    ("Top", 1, "¾″ ply", W_I, D_C, "rabbeted on the back inside edge"),
    ("Bottom", 1, "¾″ ply", W_I, D_C, "rabbeted on the back inside edge"),
    ("Fixed shelf", 1, "¾″ ply", SHELF_FIXED_W, SHELF_FIXED_D, f"top at {frac(SHELVES[0][1])} above the floor"),
    ("Adjustable shelf", 4, "¾″ ply", SHELF_ADJ_W, SHELF_ADJ_D, "on ¼″ pins; set back 1¼″ from the front"),
    ("Door", 2, "¾″ ply", DOOR_W, DOOR_H, "four edges banded; four 35 mm cups on each"),
    ("Nailer", 2, "¾″ ply", NAILER_W, W_I, "against the back panel, under the top and over the bottom"),
    ("Filler (scribe strip)", 1, "¾″ ply", FILLER_BLANK, H_C, f"blank {frac(FILLER_BLANK)}, planed to the wall to about {frac(FILLER)}"),
    ("Plinth rail", 2, "¾″ ply", PLINTH_H - 0.125, W_PL, "⅛″ short so it can be shimmed"),
    ("Plinth cross piece", 3, "¾″ ply", PLINTH_H - 0.125, PL_DEPTH - 2 * PLY, ""),
    ("Back", 1, "¼″ ply", BACK_W, BACK_H, "sits in the rabbets; flush with the sides' back edges"),
    ("Bin bottom", 2, "¼″ ply", BIN["w"], BIN["d"], "from the same ¼″ sheet"),
    ("Bin front/back", 4, "½″ poplar", BIN["w"], BIN["h"] - 0.25, "¼″ groove for the bottom"),
    ("Bin side", 4, "½″ poplar", BIN["d"] - 1.0, BIN["h"] - 0.25, ""),
    ("Organizer rail", 4, "¼″ hardwood", ORG_RAIL_W, DOOR_W - 1.75, "two per door; ¼″ pegs glued in"),
]
BOM = [
    ("¾″ maple-veneer plywood, 4 × 8 sheet", 2, 90.00),
    ("¼″ plywood, 4 × 8 sheet (or two 2 × 4)", 1, 38.00),
    ("½″ × 5½″ × 4 ft poplar (bins)", 2, 11.00),
    ("¼″ hardwood dowel and strip for the organizer rails", 1, 10.00),
    ("¾″ iron-on edge banding, 100 ft roll (about 56 ft used)", 1, 22.00),
    ("¼″ shelf pins", 20, 0.35),
    ("#8 × 3″ structural screws (case to studs)", 8, 0.80),
    ("#8 × 1¼″ wood screws (plinth, nailers, filler)", 40, 0.12),
    ("#6 × ¾″ pan-head screws (organizer rails)", 8, 0.12),
    ("Self-adhesive felt bumpers", 1, 5.00),
    ("Stain-blocking primer, quart", 1, 17.00),
    ("White paint to match, quart", 1, 28.00),
    ("Glue, sandpaper, rags", 1, 14.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)

EXTRA = """<style>
  .grey{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .ply{fill:#efd9b6;stroke:#4a3320;stroke-width:1.2}
  .fill{fill:#e1bf8c;stroke:#4a3320;stroke-width:1.2}
  .door{fill:#f6f0e2;stroke:#4a3320;stroke-width:1.4}
  .doorg{fill:none;stroke:#8a6a3a;stroke-width:1.2;stroke-dasharray:5 3}
  .sw{fill:#b03a2e;stroke:#6e1f17;stroke-width:1}
  .case{fill:#ffffff;stroke:#4a3320;stroke-width:1.2}
  .white{fill:#f4f4f4;stroke:#888;stroke-width:1.2}
  .arc{fill:none;stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:6 3}
  .bin{fill:#cfe0f0;stroke:#1f5fa8;stroke-width:1.1}
  .warn{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
  .ok{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#2e7d32}
</style>"""


def arc_path(d, cx, cy, r, a0, a1, side):
    def pt(a):
        t = math.radians(a)
        return (cx + r * math.cos(t), cy + r * math.sin(t)) if side == "L" else (cx - r * math.cos(t), cy + r * math.sin(t))
    p0, p1 = pt(a0), pt(a1)
    sweep = 1 if side == "L" else 0
    d.add(f'<path class="arc" d="M{d.x(p0[0]):.1f},{d.y(p0[1]):.1f} A{r * d.s:.1f},{r * d.s:.1f} 0 0 {sweep} {d.x(p1[0]):.1f},{d.y(p1[1]):.1f}"/>')


def plan():
    s = 22
    xmax, ymax = 41.0, 30.0
    d = Drawing(int((xmax + 3) * s), int((ymax + 12) * s), 40, 80, s=s)
    d.text(d.w / 2, 26, "Plan: the cabinet, its doors and what they swing past (seen from above)", "h")
    d.text(d.w / 2, 46, "back wall at the top, the room below; doors solid when closed, dashed when open", "n")
    d.rect(-1.0, -1.0, xmax, 0, "grey")
    d.rect(-1.0, 0, 0, ymax, "grey")
    d.text(d.x(-0.5) + 8, d.y(ymax) + 18, "left wall", "n", "start")
    d.rect(0, 0, BASEBOARD_T, ymax, "wood")
    d.rect(0, 0, xmax, BASEBOARD_T, "wood")
    d.rect(SWITCH[0], SWITCH[1], SWITCH[2], SWITCH[3], "sw")
    d.rect(CASING[0], CASING[1], CASING[2], 30.0, "wood")
    d.text(d.x(SWITCH_PROJ) + 8, d.y(SWITCH_Y) + 4, f"switch plate, {SWITCH_Y:g}″ out (centre)", "n", "start")
    d.text(d.x(CASING_PROJ) + 8, d.y(CASING_Y + 1.2), f"casing from {CASING_Y:g}″ out", "n", "start")
    d.rect(G, 0, G + 8.0, PANEL_FRONT_Y, "white")
    d.text(d.x(G + 4.0), d.y(PANEL_FRONT_Y / 2), "white unit", "n")
    d.text(d.x(G + 4.0), d.y(PANEL_FRONT_Y / 2) + 14, f"panel front {PANEL_FRONT_Y:g}″ out", "n")
    d.rect(SIDE_L[0], 0, SIDE_L[1], D_C, "ply")
    d.rect(SIDE_R[0], 0, SIDE_R[1], D_C, "ply")
    d.rect(SIDE_L[1], 0, SIDE_R[0], BACK_T, "ply")
    d.rect(0, D_C - PLY, FILLER, D_C, "fill")
    d.text(d.x(SIDE_L[1] + 1.0), d.y(3.0), "case interior (shelves)", "n", "start")
    d.text(d.x(0.2) + 4, d.y(D_C - PLY) - 6, "filler", "n", "start")
    d.rect(X_DL[0], Y_DOOR_B, X_DL[1], Y_DOOR_F, "door")
    d.rect(X_DR[0], Y_DOOR_B, X_DR[1], Y_DOOR_F, "door")
    for a in (45.0, THETA_L):
        d.poly(slab("L", a), "doorg")
    for a in (45.0, 90.0, HINGE_OPEN):
        d.poly(slab("R", a), "doorg")
    arc_path(d, X_DL[0], Y_DOOR_B, DOOR_W, 0, THETA_L, "L")
    arc_path(d, X_DR[1], Y_DOOR_B, DOOR_W, 0, HINGE_OPEN, "R")
    d.text(d.x(X_DL[0] + 6.0), d.y(Y_DOOR_B + 15.6), f"left door stops at {THETA_L:.0f}° (casing and wall), not {HINGE_OPEN:.0f}°", "warn", "start")
    d.text(d.x(X_DR[1] - 1.0), d.y(Y_DOOR_B + 16.8), f"right door: full {HINGE_OPEN:.0f}°, clear of the panel", "ok", "end")
    d.dim_h(X_DL[0], X_DR[1], d.y(Y_DOOR_F + 3.0), f"two doors {frac(DOOR_W)} each, ⅛″ between", d.y(Y_DOOR_F), below=True)
    d.dim_v(0, Y_DOOR_F, d.x(xmax - 3.2), f"{Y_DOOR_F:.4f}″ to the door fronts (limit {D_MAX:g}″)", d.x(xmax - 6.0), left=True)
    d.dim_h(0, G, d.y(ymax + 3.0), f"gap {G:g}″ at the back: filler {frac(FILLER)} + case {frac(W_C)} + ⅛″", d.y(ymax))
    d.text(d.w / 2, d.h - 44, f"Switch clearance to the door front: {SW_CLEAR_CENTRED:.2f}″ if the plate is centred on 14″, {SW_CLEAR_EDGE:.2f}″ if 14″ is its near edge.", "n")
    d.text(d.w / 2, d.h - 26, f"At 90° the left door's slab is 0.83″ off the wall; the right door at {HINGE_OPEN:.0f}° clears the panel by {R_PANEL_CLEAR:.2f}″. Pivot points are (est.).", "n")
    d.save(os.path.join(OUT, "closet-cabinet-plan.svg"), "Plan of the closet alcove cabinet with door swings", EXTRA)


def V(z):
    return H_TOTAL - z


def front():
    s = 8.5
    d = Drawing(int(2 * (G + 11) * s) + 120, int(H_TOTAL * s) + 160, 70, 60, s=s)
    d.text(d.w / 2, 24, "Front: doors closed (left), doors off to show the inside (right)", "h")
    for k, ox in enumerate((0.0, G + 10.0)):
        d.rect(PL_X0 + ox, V(PLINTH_H), PL_X1 + ox, V(0), "spacer")
        d.rect(X_CASE_L + ox, V(H_TOTAL), X_CASE_R + ox, V(PLINTH_H), "case" if k == 1 else "ply")
        d.rect(0 + ox, V(H_TOTAL), FILLER + ox, V(PLINTH_H), "fill")
        if k == 0:
            d.rect(X_DL[0], V(PLINTH_H + REVEAL + DOOR_H), X_DL[1], V(PLINTH_H + REVEAL), "door")
            d.rect(X_DR[0], V(PLINTH_H + REVEAL + DOOR_H), X_DR[1], V(PLINTH_H + REVEAL), "door")
            zc = PLINTH_H + REVEAL + DOOR_H * 0.52
            d.text(d.x(G / 2 + 0.2), d.y(V(zc)) - 10, "finger dish at the seam", "n")
            d.dim_v(V(H_TOTAL), V(PLINTH_H), d.x(-3.0), f"case {frac(H_C)}", d.x(0))
            d.dim_v(V(PLINTH_H), V(0), d.x(-3.0), f"plinth {frac(PLINTH_H)}", d.x(0))
            d.dim_v(V(PLINTH_H + REVEAL + DOOR_H), V(PLINTH_H + REVEAL), d.x(G + 2.0), f"door {frac(DOOR_H)}", d.x(X_DR[1]), left=False)
            d.dim_h(X_DL[0], X_DL[1], d.y(V(0)) + 24, f"door {frac(DOOR_W)}", d.y(V(PLINTH_H)), below=True)
            d.dim_h(X_DR[0], X_DR[1], d.y(V(0)) + 24, f"door {frac(DOOR_W)}", d.y(V(PLINTH_H)), below=True)
            d.dim_h(0, G, d.y(V(0)) + 54, f"{frac(G)} gap: filler {frac(FILLER)} + case {frac(W_C)} + ⅛″ to the panel", d.y(V(PLINTH_H)), below=True)
        else:
            d.rect(SIDE_L[1] + ox, V(PLINTH_H + PLY), SIDE_R[0] + ox, V(PLINTH_H), "ply")
            d.rect(SIDE_L[1] + ox, V(H_TOTAL), SIDE_R[0] + ox, V(H_TOTAL - PLY), "ply")
            for i, (a, b) in enumerate(SHELVES):
                w0 = 0 if i == 0 else SHELF_W_CLR
                d.rect(SIDE_L[1] + ox + w0, V(b), SIDE_R[0] + ox - w0, V(a), "ply")
            names = ["bags / backpacks", "two lift-out bins", "folded clothes", "folded clothes", "folded clothes", "caps"]
            z = PLINTH_H + PLY
            cx = (SIDE_L[1] + SIDE_R[0]) / 2 + ox
            for (nm, h), lab in zip(BAYS, names):
                zl = z + h - 1.0 if nm == "bins" else z + h / 2 - (1.4 if nm.startswith("clothes") else 0)
                d.text(d.x(cx), d.y(V(zl)) + 4, f"{lab}  ({frac(h)})", "n")
                z += h + PLY
            z0 = PLINTH_H + PLY + BAGS + PLY
            for j in range(2):
                bx = SIDE_L[1] + 0.3 + j * (BIN["w"] + 0.6)
                d.rect(bx + ox, V(z0 + BIN["h"]), bx + BIN["w"] + ox, V(z0), "bin")
            for z in RAILS_Z:
                d.line(ox + SIDE_L[1], V(z), ox + SIDE_R[0], V(z), "hid")
                d.text(d.x(X_CASE_R + ox) + 6, d.y(V(z)) + 4, "◄ organizer rail", "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-front.svg"), "Front of the closet alcove cabinet, closed and open", EXTRA)


def section():
    s = 9.5
    d = Drawing(int((Y_DOOR_F + 26) * s) + 140, int(H_TOTAL * s) + 190, 70, 120, s=s)
    d.text(d.w / 2, 24, "Side section (wall and back at the left)", "h")
    d.rect(-2.0, V(H_TOTAL + 1), 0, V(-1.0), "grey")
    d.rect(0, V(BASEBOARD_H), BASEBOARD_T, V(0), "wood")
    d.rect(PL_Y0, V(PLINTH_H), PL_Y1, V(0), "spacer")
    d.text(d.x(0), d.y(V(-2.4)), f"baseboard {frac(BASEBOARD_T)} × {frac(BASEBOARD_H)} (est.); plinth {frac(PL_Y1 - PL_Y0)} deep, toe recess {frac(TOE_RECESS)}", "n", "start")
    d.rect(0, V(PLINTH_H + PLY), D_C, V(PLINTH_H), "ply")
    d.rect(0, V(H_TOTAL), D_C, V(H_TOTAL - PLY), "ply")
    d.rect(0, V(H_TOTAL - PLY), BACK_T, V(PLINTH_H + PLY), "case")
    for i, (a, b) in enumerate(SHELVES):
        d.rect(BACK_T, V(b), BACK_T + (SHELF_FIXED_D if i == 0 else SHELF_ADJ_D), V(a), "ply")
    d.rect(BACK_T, V(H_TOTAL - PLY - NAILER_W), BACK_T + PLY, V(H_TOTAL - PLY), "wood")
    d.rect(BACK_T, V(PLINTH_H + PLY), BACK_T + PLY, V(PLINTH_H + PLY + NAILER_W), "wood")
    d.rect(Y_DOOR_B, V(PLINTH_H + REVEAL + DOOR_H), Y_DOOR_F, V(PLINTH_H + REVEAL), "door")
    for z in RAILS_Z:
        d.rect(Y_DOOR_B - ORG_RAIL_T, V(z + ORG_RAIL_W / 2), Y_DOOR_B, V(z - ORG_RAIL_W / 2), "wood")
        for dz in (-0.3, 0.3):
            d.rect(Y_DOOR_B - ORG_PROJ, V(z + dz + 0.1), Y_DOOR_B - ORG_RAIL_T, V(z + dz - 0.1), "pull")
    for z in HINGE_Z:
        zz = PLINTH_H + REVEAL + z
        d.rect(D_C - PLATE_Y - 0.15, V(zz + 0.45), D_C - PLATE_Y + 0.15, V(zz - 0.45), "pull")
    top = d.y(V(H_TOTAL))
    d.dim_h(0, D_C, top - 50, f"case {frac(D_C)}", top - 2)
    d.dim_h(D_C, Y_DOOR_F, top - 26, f"{frac(Y_DOOR_F - D_C)}", top - 2)
    d.dim_h(0, Y_DOOR_F, top - 76, f"{Y_DOOR_F:.4f}″ overall: case + 1/16″ + ¾″ door", top - 2)
    d.dim_v(V(PLINTH_H), V(0), d.x(Y_DOOR_F) + 58, f"plinth {frac(PLINTH_H)}", d.x(PL_Y1))
    d.dim_v(V(H_TOTAL), V(PLINTH_H), d.x(Y_DOOR_F) + 58, f"case {frac(H_C)} (top at 72″)", d.x(Y_DOOR_F))
    tx = d.x(Y_DOOR_F) + 96
    d.text(tx, d.y(V(RAILS_Z[0])) + 4, f"organizer {frac(ORG_PROJ)} proud;", "n", "start")
    d.text(tx, d.y(V(RAILS_Z[0])) + 18, f"{frac(ORG_GAP - ORG_PROJ)} clear of the shelf fronts", "n", "start")
    d.text(tx, d.y(V(SHELVES[0][1] + 2)), "fixed shelf, full depth", "n", "start")
    d.text(tx, d.y(V(SHELVES[1][1] + 2)), f"adjustable shelves {frac(SHELF_ADJ_D)} deep,", "n", "start")
    d.text(tx, d.y(V(SHELVES[1][1] + 2)) + 14, "set back 1¼″ from the front", "n", "start")
    d.text(d.x(0.9), d.y(V(H_TOTAL - PLY - NAILER_W - 1.5)), "back ¼″, in rabbets", "n", "start")
    d.text(d.x(BACK_T + PLY) + 6, d.y(V(H_TOTAL - PLY - 1.5)), "top nailer", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)), "small dark marks near the front:", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)) + 14, f"hinge plates, screw line {PLATE_SETBACK_MM:g} mm", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)) + 28, f"({frac(PLATE_Y)}) from the front edge (est.)", "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-section.svg"), "Side section of the closet alcove cabinet", EXTRA)


def hinge():
    s = 6.0
    d = Drawing(int(1000), int(DOOR_H * s) + 150, 90, 60, s=s)
    d.text(d.w / 2, 24, "Hinge boring: the door seen from the back, hinge edge at the left", "h")
    d.rect(0, 0, DOOR_W, DOOR_H, "door")
    inch = CUP_D_MM / 25.4
    cx = CUP_EDGE_MM / 25.4
    for z in HINGE_Z:
        zz = DOOR_H - z
        d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(zz):.1f}" r="{inch / 2 * s:.1f}" fill="#fff" stroke="#7a6a5a" stroke-width="1.4"/>')
        d.add(f'<line class="ext" x1="{d.x(cx) + inch / 2 * s:.1f}" y1="{d.y(zz):.1f}" x2="{d.x(DOOR_W) + 40:.1f}" y2="{d.y(zz):.1f}"/>')
        d.text(d.x(DOOR_W) + 44, d.y(zz) + 4, f"{frac(z)} up from the door's bottom", "n", "start")
    d.dim_h_small(0, cx, d.y(DOOR_H) + 24, f"cup centre {CUP_EDGE_MM:g} mm ({frac(cx)}) from the edge", d.y(DOOR_H))
    d.dim_v(0, DOOR_H, d.x(DOOR_W) + 22, f"door {frac(DOOR_H)}", d.x(DOOR_W), left=False)
    d.dim_h(0, DOOR_W, d.y(0) - 12, f"{frac(DOOR_W)}", d.y(0) - 2)
    bx, by = d.x(DOOR_W) + 300, 110
    s2 = 14.0
    def X(v): return bx + v * s2
    def Y(v): return by + v * s2
    d.add(f'<rect class="door" x="{X(0):.1f}" y="{Y(0):.1f}" width="{DOOR_T * s2 * 2.2:.1f}" height="{4.2 * s2:.1f}"/>')
    d.add(f'<rect x="{X(0):.1f}" y="{Y(cx - inch / 2):.1f}" width="{BORE_MM / 25.4 * s2 * 2.2:.1f}" height="{inch * s2:.1f}" fill="#fff" stroke="#7a6a5a"/>')
    d.text(bx, Y(-0.7), "35 mm cup bore, section through the door", "n", "start")
    d.text(bx, Y(4.9), f"{mm(CUP_D_MM)} × {mm(BORE_MM)} deep, bored from the back face (est.)", "n", "start")
    d.text(bx, Y(5.8), f"leaves {DOOR_T - BORE_MM / 25.4:.2f}″ of the ¾″ door; Blum's minimum door is 16 mm (⅝″)", "n", "start")
    d.text(bx, Y(6.7), f"edge of the hole to the door edge: {mm(TAB_MM)} (Blum allows 3 to 6 mm) (est.)", "n", "start")
    d.text(bx, Y(8.1), f"Plates: 0 mm cruciform plate, screw line {mm(PLATE_SETBACK_MM)}", "n", "start")
    d.text(bx, Y(9.0), "back from the case's front edge, level with its cup (est.).", "n", "start")
    d.text(bx, Y(10.4), "Plate heights up the case side, from the case's bottom edge", "n", "start")
    d.text(bx, Y(11.3), f"({frac(PLINTH_H)} above the floor); door sits ⅛″ higher:", "n", "start")
    for i, z in enumerate(HINGE_Z):
        d.text(bx, Y(12.4 + i * 0.95), f"hinge {i + 1}: {z + REVEAL:.3f}″ ({frac(z + REVEAL)})", "n", "start")
    d.text(bx, Y(17.2), "Every figure here is (est.) until read from her hinge sheet.", "warn", "start")
    d.save(os.path.join(OUT, "closet-cabinet-hinge.svg"), "Hinge boring detail for the closet alcove cabinet doors", EXTRA)


def cuts():
    s = 4.0
    d = Drawing(int(3 * 52 * s) + 60, int(96 * s) + 220, 40, 60, s=s)
    d.text(d.w / 2, 24, "Cut layout: grain runs the long way on every piece (kerf ⅛″)", "h")
    k = 0.125
    y2 = H_C + k
    sheets = [
        ("¾″ sheet 1", 0, [
            ("door", 0.0, 0.0, DOOR_W, DOOR_H), ("door", DOOR_W + k, 0.0, DOOR_W, DOOR_H),
            ("side", 2 * DOOR_W + 2 * k, 0.0, D_C, H_C), ("filler", 2 * DOOR_W + D_C + 3 * k, 0.0, FILLER_BLANK, H_C),
            ("top", 0.0, DOOR_H + k, D_C, W_I), ("bottom", DOOR_W + k, DOOR_H + k, D_C, W_I),
            ("fixed shelf", 2 * DOOR_W + 2 * k, y2, SHELF_FIXED_D, SHELF_FIXED_W),
            ("nailer", 2 * DOOR_W + D_C + FILLER_BLANK + 4 * k, 0.0, NAILER_W, W_I),
            ("nailer", 2 * DOOR_W + D_C + FILLER_BLANK + NAILER_W + 5 * k, 0.0, NAILER_W, W_I)]),
        ("¾″ sheet 2", 1, [
            ("side", 0.0, 0.0, D_C, H_C),
            ("shelf", D_C + k, 0.0, SHELF_ADJ_D, SHELF_ADJ_W), ("shelf", D_C + k, SHELF_ADJ_W + k, SHELF_ADJ_D, SHELF_ADJ_W),
            ("shelf", D_C + k, 2 * SHELF_ADJ_W + 2 * k, SHELF_ADJ_D, SHELF_ADJ_W),
            ("shelf", D_C + SHELF_ADJ_D + 2 * k, 0.0, SHELF_ADJ_D, SHELF_ADJ_W),
            ("plinth rail", D_C + 2 * SHELF_ADJ_D + 3 * k, 0.0, PLINTH_H - 0.125, W_PL),
            ("plinth rail", D_C + 2 * SHELF_ADJ_D + 3 * k, W_PL + k, PLINTH_H - 0.125, W_PL),
            ("cross", D_C + SHELF_ADJ_D + 2 * k, SHELF_ADJ_W + k, PLINTH_H - 0.125, PL_DEPTH - 2 * PLY),
            ("cross", D_C + SHELF_ADJ_D + 2 * k, SHELF_ADJ_W + PL_DEPTH - 2 * PLY + 2 * k, PLINTH_H - 0.125, PL_DEPTH - 2 * PLY),
            ("cross", D_C + SHELF_ADJ_D + 2 * k, SHELF_ADJ_W + 2 * (PL_DEPTH - 2 * PLY) + 3 * k, PLINTH_H - 0.125, PL_DEPTH - 2 * PLY)]),
        ("¼″ sheet", 2, [
            ("back", 0.0, 0.0, BACK_W, BACK_H), ("bin bottom", BACK_W + k, 0.0, BIN["w"], BIN["d"]),
            ("bin bottom", BACK_W + k, BIN["d"] + k, BIN["w"], BIN["d"])]),
    ]
    for title, idx, pcs in sheets:
        ox = idx * 52
        d.add(f'<rect class="case" x="{d.x(ox):.1f}" y="{d.y(0):.1f}" width="{48 * s:.1f}" height="{96 * s:.1f}"/>')
        d.text(d.x(ox + 24), d.y(0) - 8, title, "t")
        for i, (nm, x, y, w, h) in enumerate(pcs):
            assert x + w <= 48.0 + 1e-6 and y + h <= 96.0 + 1e-6, f"{nm} off the sheet"
            for nm2, x2, y2_, w2, h2 in pcs[:i]:
                assert x + w <= x2 + 1e-9 or x2 + w2 <= x + 1e-9 or y + h <= y2_ + 1e-9 or y2_ + h2 <= y + 1e-9, f"{nm} overlaps {nm2} on {title}"
            d.add(f'<rect class="ply" x="{d.x(ox + x):.1f}" y="{d.y(y):.1f}" width="{w * s:.1f}" height="{h * s:.1f}"/>')
            if w * s >= 36 and h * s >= 36:
                d.text(d.x(ox + x + w / 2), d.y(y + h / 2), nm, "n")
        seen = {}
        for nm, x, y, w, h in pcs:
            seen.setdefault(nm, [w, h, 0])[2] += 1
        for j, (nm, (w, h, c)) in enumerate(seen.items()):
            d.text(d.x(ox), d.y(96) + 18 + 14 * j, f"{nm} ×{c}: {frac(w)} × {frac(h)}", "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-cuts.svg"), "Cut layout for the closet alcove cabinet", EXTRA)


def report():
    print(f"Gap {G:g}: filler {FILLER} + case {W_C:.3f} + {GAP_R} to the panel; case x {X_CASE_L}..{X_CASE_R}")
    print(f"Case outside {W_C:.3f} wide x {D_C} deep x {H_C} tall; inside {W_I:.3f} x {D_C - BACK_T:.3f} x {H_I:.2f}")
    print(f"Hinge: cup {mm(CUP_D_MM)}, centre {mm(CUP_EDGE_MM)} from the door edge, bore {mm(BORE_MM)} deep, overlay {mm(OVERLAY_MM)}, plate line {mm(PLATE_SETBACK_MM)}")
    print(f"Door {DOOR_W:.3f} x {DOOR_H}; edges at {X_DL[0]:.3f}..{X_DL[1]:.3f} and {X_DR[0]:.3f}..{X_DR[1]:.3f}; outside reveal {OUT_REVEAL:.3f}; centre gap {X_DR[0] - X_DL[1]:.3f}")
    print(f"Depth: case {D_C} + {DOOR_GAP:.4f} + door {DOOR_T} = {Y_DOOR_F:.4f} (limit {D_MAX})")
    print(f"Switch: plate centred on {SWITCH_Y}: near edge {SW_NEAR_CENTRED:.3f}, clearance to the door front {SW_CLEAR_CENTRED:.3f}; if 14 is the near edge: {SW_CLEAR_EDGE:.3f}")
    l90 = slab("L", 90.0)
    print(f"Left door free to {THETA_L:.1f} deg, then hits {first_hit('L', THETA_L + 0.1)}; at 90 deg its slab spans x {min(p[0] for p in l90):.3f}..{max(p[0] for p in l90):.3f}, tip y {max(p[1] for p in l90):.3f}")
    print(f"Right door free to {THETA_R:.1f} deg (hinge {HINGE_OPEN:g}); at {HINGE_OPEN:g} its lowest corner is {R_PANEL_CLEAR:.3f} in front of the panel's front")
    print(f"Plinth {W_PL:.3f} wide x {PL_DEPTH:.3f} deep, x {PL_X0:.3f}..{PL_X1:.3f}, y {PL_Y0:.3f}..{PL_Y1:.3f}")
    print("Bays and shelf tops above the floor:")
    z = PLINTH_H + PLY
    for (nm, h), sh in zip(BAYS, SHELVES + [None]):
        print(f"   {nm:10s} {h:6.2f}  bay floor {z:6.2f}" + (f"  shelf {sh[0]:.2f}..{sh[1]:.2f}" if sh else ""))
        z += h + PLY
    print(f"Organizer rails at {RAILS_Z[0]:.2f} and {RAILS_Z[1]:.2f}; projection {ORG_PROJ}; gap {ORG_GAP:.4f}; clear {ORG_GAP - ORG_PROJ:.4f}")
    print(f"Shelves: adjustable {SHELF_ADJ_W:.3f} x {SHELF_ADJ_D:.3f}, fixed {SHELF_FIXED_W:.3f} x {SHELF_FIXED_D:.3f}; sag at {SHELF_LB:g} lb {SHELF_SAG:.3f} in")
    print(f"Hinges {HINGES_PER_DOOR} a door at {', '.join(f'{z:.3f}' for z in HINGE_Z)} (from the door bottom), {GAP_BETWEEN_HINGES:.2f} apart; plates on the case at {', '.join(f'{z + REVEAL:.3f}' for z in HINGE_Z)} above the case bottom")
    print(f"Door {DOOR_LB:.1f} lb = {DOOR_LB * 0.4536:.1f} kg ({DOOR_LB / HINGES_PER_DOOR:.1f} lb a hinge)")
    print(f"Weights (est.): case {CASE_LB:.0f} lb, loaded {LOADED_LB:.0f} lb; unanchored a {TIP_FORCE_60:.1f} lb pull at 60 in tips it")
    print(f"Plywood 3/4 area {PLY_AREA:.0f} sq in = {PLY_AREA / 144:.1f} sq ft; edge banding {EDGE_BAND_IN:.0f} in = {EDGE_BAND_IN / 12:.0f} ft")
    print("Cut list:")
    for c in CUTS:
        print(f"   {c[0]:24s} x{c[1]}  {c[2]:12s} {c[3]:.3f} x {c[4]:.3f}  {c[5]}")
    print("Bill of materials:")
    for item, q, c in BOM:
        print(f"   {q:>3} x ${c:6.2f} = ${q * c:7.2f}  {item}")
    print(f"   total ${BOM_TOTAL:.2f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    plan()
    front()
    section()
    hinge()
    cuts()
    report()


if __name__ == "__main__":
    main()
