#!/usr/bin/env python3
"""SVG drawings for the tilting jigsaw-puzzle easel (cherry, felt-faced board).

Usage: python3 tools/woodworking/puzzle_easel_drawings.py
Writes public/static/woodworking/puzzle-easel-{side,plan,rail-section,corner,rack,base-section}.svg
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
from modern_craftsman_drawings.py. Prints the numbers the page quotes.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    """Shared frac, with a space between whole and fraction (15 7/16″)."""
    s = _frac(v)
    whole = int(round(v * 16) // 16)
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s


# ---- the puzzle and the board (stated / chosen) ----------------------------------------
PUZ_W, PUZ_H = 29.0, 21.0         # largest puzzle, landscape: 29 across x 21 up the slope (stated, 54 x 74 cm class)
SLACK = 0.5                       # per side around the puzzle
OPEN_W, OPEN_H = PUZ_W + 2 * SLACK, PUZ_H + 2 * SLACK     # 30 x 22 visible felt
RAIL_W, RAIL_T = 1.0, 0.75        # frame rails: 4/4 planed to 3/4, 1 in wide (chosen)
RAB_W, RAB_D = 0.375, 0.5         # rabbet on the underside, inner edge (chosen)
PANEL_T = 0.5                     # 1/2 in Baltic birch (est.: real stock is 12 mm = 0.47)
PLAY = 1 / 16                     # panel play in the rabbet, total
FELT_T = 1 / 16                   # felt, compressed (est.)
BOARD_W, BOARD_L = OPEN_W + 2 * RAIL_W, OPEN_H + 2 * RAIL_W     # 34 x 26 outside
PANEL_W, PANEL_L = OPEN_W + 2 * RAB_W - PLAY, OPEN_H + 2 * RAB_W - PLAY
CEIL = RAIL_T - RAB_D             # cherry left over the panel edge
LIP = RAIL_T - PANEL_T - FELT_T   # lip standing above the felt

# ---- the base -------------------------------------------------------------------------
BASE_W = BOARD_W                  # flush with the board
BASE_H = 2.0                      # base rail height (chosen)
SIDE_T, FRONT_T = 0.75, 0.75      # base rails 3/4 (chosen); hinge leaves must be narrow (<= 5/8)
BASE_D = 27.0                     # front to back
CROSS_L = BASE_W - 2 * SIDE_T     # cross rails between the side rails

# ---- the prop (hinged to the far rail, foot rod in notches on the base side rails) ----
SP = BOARD_L - 0.5                # hinge pin, measured up the board from the board's hinge line (near the far edge)
LP = 13.5                         # hinge pin to rod centre
ROD = 0.5                         # foot rod diameter
ANGLES = (15.0, 22.5, 30.0)       # tilt stops
ARM_W, ARM_T = 1.5, 0.75          # arm: 1-1/2 across, 3/4 in the swing plane
GAP = 1 / 16                      # arm to side rail


def foot_x(theta):
    t = math.radians(theta)
    qy = SP * math.sin(t)
    return SP * math.cos(t) - math.sqrt(LP ** 2 - qy ** 2)


FOOT = [foot_x(a) for a in ANGLES]
NOTCH_D = ROD / 2                 # half-round notch, depth = radius, centre on the rail top
ARM_L = LP - 0.125 + 0.75         # pin to rod centre, less hinge offset, plus the rod hole's distance to the arm end
ROD_L = BASE_W - 0.125            # rod ends sit over the side rails
ARM_SPAN = CROSS_L - 2 * GAP      # outside of arm to outside of arm

# ---- the base bottom: a felted plywood floor in a rabbet, for trays of pieces ----------------
BOT_T = 0.25                      # 1/4 in Baltic birch (est.: real stock is 6 mm = 0.236)
BOT_RAB_W, BOT_RAB_D = 0.375, BOT_T     # rabbet in the underside, inner edge, routed after the base is glued up;
                                        # the panel sits flush with the rail bottoms
BOT_PLAY = 1 / 16                 # panel play in the rabbet, total
BOT_FELT = 1 / 16
FLOOR_W, FLOOR_D = CROSS_L, BASE_D - 2 * FRONT_T      # open floor between the four rails: 30-1/2 x 25-1/2
BOT_W, BOT_L = FLOOR_W + 2 * BOT_RAB_W - BOT_PLAY, FLOOR_D + 2 * BOT_RAB_W - BOT_PLAY
FLOOR_TOP = BOT_T + BOT_FELT      # felt surface above the rail bottoms
HINGE_ALLOW = 1 / 16              # (est.) a folded arm hangs a little below its own thickness for the hinge
UNDER_PROP = BASE_H - FLOOR_TOP - (ARM_T + HINGE_ALLOW)   # clear height under a folded arm
TRAY_H, TRAY_W, TRAY_D = 0.75, 10.0, 12.0                 # (chosen) shallow sorting tray
TRAYS_ACROSS, TRAYS_DEEP = 3, 2

# Mitre spline: one 1/8 in kerf through the full rail thickness, crossing the joint near the outside corner. 1/8 in kerf from the outside corner, along the diagonal. A 5 x 30 Domino (19 mm wide)
# does NOT fit a 1 in rail: it would break into the rabbet (checked below).
SPLINE_T, SPLINE_A, SPLINE_HALF = 0.125, 0.45, 0.3   # kerf, distance along the mitre from the outside corner, half-length across it
MITER_FACE = RAIL_W * math.sqrt(2)
RAB_ON_MITER = RAB_W * math.sqrt(2)
DOM_W = 19 / 25.4
assert MITER_FACE / 2 + DOM_W / 2 > MITER_FACE - RAB_ON_MITER - 0.1, "a Domino would now fit; revisit"
assert SPLINE_A + SPLINE_T / 2 < MITER_FACE - RAB_ON_MITER - 0.2, "spline breaks into the rabbet"
assert SPLINE_HALF < SPLINE_A - 0.1, "spline runs out of the rail"
assert (SPLINE_A + SPLINE_HALF) / math.sqrt(2) < RAIL_W - RAB_W - 0.05, "spline reaches the rabbet"

# ---- checks ----------------------------------------------------------------------------
assert LP > SP * math.sin(math.radians(max(ANGLES))), "prop too short for the top stop"
assert all(b - a > ROD + 0.4 for a, b in zip(FOOT, FOOT[1:])), f"notches too close: {FOOT}"
assert FOOT[-1] < BASE_D - 6, "notches run off the rack"
assert CEIL >= 0.25 and LIP >= 0.1875 - 1e-9
assert BOARD_L * math.cos(math.radians(min(ANGLES))) < BASE_D, "board overhangs the base"
assert RAIL_W - RAB_W >= 0.625, "no room for a hinge leaf on the board rails"
assert SIDE_T - BOT_RAB_W >= 0.375, "the bottom rabbet leaves too little rail outside it"
assert (BASE_H - DOM_W) / 2 >= BOT_RAB_D + 0.25, "a centred Domino would reach the bottom rabbet"
assert 2 * DOM_W + 0.3 > BASE_H - BOT_RAB_D, "two Dominos would fit above the bottom rabbet; revisit the cut list"
assert TRAY_H + 1 / 16 <= UNDER_PROP + 1e-9, "trays do not clear the folded prop arms"
assert TRAYS_ACROSS * TRAY_W <= FLOOR_W and TRAYS_DEEP * TRAY_D <= FLOOR_D, "trays do not fit the floor"

EXTRA = """
<style>
  .ply{fill:#c9a36a;stroke:#4a3320;stroke-width:1.3}
  .felt{fill:#9aa3a6;stroke:#4d5558;stroke-width:1}
  .ang{stroke:#b0452b;stroke-width:1.3;fill:none}
  .angt{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .ghost{fill:none;stroke:#8a7a68;stroke-width:1.1;stroke-dasharray:6 4}
  .puz{fill:#e8f0e6;stroke:#4f7a4a;stroke-width:1.2;stroke-dasharray:6 3}
  .brass{fill:#c9a24a;stroke:#6b5420;stroke-width:1}
  .tray{fill:#dde7ee;stroke:#3d5a73;stroke-width:1.2}
</style>
"""
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def quad(p, q, w, side=1):
    """Polygon for a stick from p to q (inches), w thick, offset to one side of the centre line."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * w * side, dx / n * w * side
    return [p, q, (q[0] + nx, q[1] + ny), (p[0] + nx, p[1] + ny)]


# ---- side elevation ----------------------------------------------------------------------
def side(path):
    s = 22
    FLOOR = 18.5
    d = Drawing(1000, 620, 90, 60, s=s)
    Y = lambda h: FLOOR - h               # height above the table -> drawing y (in)
    d.text(20, 26, f"Side elevation, three stops — 1 in = {s} px", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-3):.1f}" y1="{d.y(FLOOR):.1f}" x2="{d.x(BASE_D + 5):.1f}" y2="{d.y(FLOOR):.1f}"/>')
    # base side rail with the three notches
    d.rect(0, Y(BASE_H), BASE_D, Y(0), "wood")
    d.rect(0, Y(BASE_H), FRONT_T, Y(0), "leg")                       # front cross rail behind it, shown hidden-ish
    for fx in FOOT:
        d.add(f'<circle cx="{d.x(fx):.1f}" cy="{d.y(Y(BASE_H)):.1f}" r="{ROD / 2 * s:.1f}" class="face"/>')
    # board at each stop
    for k, th in enumerate(ANGLES):
        t = math.radians(th)
        u, n = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        P = (0.0, BASE_H)
        A = P
        B = (P[0] + BOARD_L * u[0], P[1] + BOARD_L * u[1])
        C = (B[0] + RAIL_T * n[0], B[1] + RAIL_T * n[1])
        D = (P[0] + RAIL_T * n[0], P[1] + RAIL_T * n[1])
        pts = [(x, Y(h)) for x, h in (A, B, C, D)]
        top = k == len(ANGLES) - 1
        d.poly(pts, "wood" if top else "ghost")
        # prop
        piv = (P[0] + SP * u[0], P[1] + SP * u[1])
        foot = (FOOT[k], BASE_H)
        if top:
            d.poly([(x, Y(h)) for x, h in quad(piv, foot, ARM_T, side=-1)], "leg")
            d.add(f'<circle cx="{d.x(piv[0]):.1f}" cy="{d.y(Y(piv[1])):.1f}" r="3.5" class="brass"/>')
            d.add(f'<circle cx="{d.x(foot[0]):.1f}" cy="{d.y(Y(foot[1])):.1f}" r="{ROD / 2 * s:.1f}" class="pull"/>')
        else:
            d.poly([(x, Y(h)) for x, h in quad(piv, foot, ARM_T, side=-1)], "ghost")
        far = (B[0], B[1])
        d.text(d.x(far[0]) + 8, d.y(Y(far[1])) + 4, f"{th:g}°  (far edge {frac(far[1])} up)", "angt", "start")
    # hinge
    d.add(f'<circle cx="{d.x(0):.1f}" cy="{d.y(Y(BASE_H)):.1f}" r="4" class="brass"/>')
    d.leader(d.x(0), d.y(Y(BASE_H)), d.x(0) - 28, d.y(Y(BASE_H)) - 80, "board hinge (2 × 2″ butt)", "start")
    # dims
    d.dim_h(0, BASE_D, d.y(FLOOR) + 30, f"base {frac(BASE_D)} front to back", pyo=d.y(FLOOR))
    d.dim_h(FOOT[0], FOOT[-1], d.y(FLOOR) + 62,
            f"notches: {frac(FOOT[0])}, {frac(FOOT[1])}, {frac(FOOT[2])} from the front", pyo=d.y(Y(BASE_H)))
    d.dim_v(Y(BASE_H), Y(0), d.x(BASE_D) + 30, f"{frac(BASE_H)}", pxo=d.x(BASE_D))
    d.text(d.x(BASE_D / 2), d.y(Y(BASE_H / 2)) + 4, f"base side rail {frac(SIDE_T)} × {frac(BASE_H)} × {frac(BASE_D)}", "n")
    d.text(d.x(15), d.y(FLOOR) + 98,
           f"prop: hinge pin {frac(SP)} up the board, pin to rod centre {frac(LP)}; rod {frac(ROD)} dia rests in a half-round notch (depth = radius).", "n", "start")
    d.text(d.x(15), d.y(FLOOR) + 116, "Dashed = the other two stops. Felt face up; the board lies flat on the base rails when the prop is folded.", "n", "start")
    d.save(path, "Side elevation of the puzzle easel at 15, 22.5 and 30 degrees, with the prop and foot-rod notches", EXTRA)


# ---- plan --------------------------------------------------------------------------------
def plan(path):
    s = 19
    d = Drawing(980, 700, 140, 90, s=s)
    d.text(20, 26, f"Plan, board shown flat (0°) — 1 in = {s} px", "h", "start")
    # frame rails (miter corners drawn as the four rails butt-drawn with miter lines)
    d.rect(0, 0, BOARD_W, BOARD_L, "wood")
    d.rect(RAIL_W, RAIL_W, BOARD_W - RAIL_W, BOARD_L - RAIL_W, "felt")
    # puzzle outline
    px0 = RAIL_W + SLACK
    d.rect(px0, RAIL_W + SLACK, px0 + PUZ_W, RAIL_W + SLACK + PUZ_H, "puz")
    d.text(d.x(BOARD_W / 2), d.y(BOARD_L / 2) + 4, f"puzzle {frac(PUZ_W)} × {frac(PUZ_H)} (dashed)", "n")
    # miter lines
    for (x1, y1, x2, y2) in ((0, 0, RAIL_W, RAIL_W), (BOARD_W, 0, BOARD_W - RAIL_W, RAIL_W),
                             (0, BOARD_L, RAIL_W, BOARD_L - RAIL_W), (BOARD_W, BOARD_L, BOARD_W - RAIL_W, BOARD_L - RAIL_W)):
        d.line(x1, y1, x2, y2, "ang")
    # rabbet and panel (hidden)
    d.add(f'<rect class="hid" x="{d.x(RAIL_W - RAB_W):.1f}" y="{d.y(RAIL_W - RAB_W):.1f}" '
          f'width="{(BOARD_W - 2 * (RAIL_W - RAB_W)) * s:.1f}" height="{(BOARD_L - 2 * (RAIL_W - RAB_W)) * s:.1f}"/>')
    # hinge lines: low edge is at the bottom of the drawing
    d.dim_h(0, BOARD_W, d.y(0) - 26, f"{frac(BOARD_W)} board", pyo=d.y(0))
    d.dim_h(RAIL_W, BOARD_W - RAIL_W, d.y(BOARD_L) + 32, f"{frac(OPEN_W)} felt opening", pyo=d.y(BOARD_L - RAIL_W))
    d.dim_v(0, BOARD_L, d.x(BOARD_W) + 38, f"{frac(BOARD_L)} board (up the slope)", pxo=d.x(BOARD_W))
    d.dim_v(RAIL_W, BOARD_L - RAIL_W, d.x(0) - 38, f"{frac(OPEN_H)} felt", pxo=d.x(RAIL_W))
    d.dim_h(0, RAIL_W, d.y(BOARD_L) + 62, f"rail {frac(RAIL_W)}", pyo=d.y(BOARD_L))
    d.text(d.x(BOARD_W / 2), d.y(0) - 56, "HIGH EDGE (prop hinged to the underside of this rail)", "n")
    d.text(d.x(BOARD_W / 2), d.y(BOARD_L) + 92, "LOW EDGE (hinged to the base front rail, puzzle pieces stop against this lip)", "n")
    d.text(d.x(BOARD_W / 2), d.y(BOARD_L) + 114,
           f"panel {frac(PANEL_W)} × {frac(PANEL_L)} × {frac(PANEL_T)} in a {frac(RAB_W)} × {frac(RAB_D)} rabbet (dashed); red lines = mitres", "n")
    d.save(path, "Plan of the puzzle easel board: 34 by 26 inch frame, 30 by 22 inch felt opening, 29 by 21 inch puzzle outlined", EXTRA)


# ---- rail section ------------------------------------------------------------------------
def rail_section(path):
    s = 90
    d = Drawing(980, 400, 150, 130, s=s)
    d.text(20, 26, f"Rail section at the felt edge — 1 in = {s} px (full height is the top)", "h", "start")
    TOP = 0                                    # top of the rail at y = 0, bottom at y = RAIL_T
    # cherry: outer part full height, then ceiling over the rabbet
    d.poly([(0, 0), (RAIL_W, 0), (RAIL_W, CEIL), (RAIL_W - RAB_W, CEIL),
            (RAIL_W - RAB_W, RAIL_T), (0, RAIL_T)], "wood")
    # panel: top flush with the rabbet's roof line? no: the roof is CEIL below the top; panel fills RAB_D
    px0 = RAIL_W - RAB_W + PLAY / 2
    d.rect(px0, CEIL, RAIL_W + 3.2, CEIL + PANEL_T, "ply")
    # felt on the panel from the rail's inner face
    d.rect(RAIL_W, CEIL - FELT_T, RAIL_W + 3.2, CEIL, "felt")
    d.dim_v(0, RAIL_T, d.x(0) - 50, f"{frac(RAIL_T)}", pxo=d.x(0))
    d.dim_h(0, RAIL_W, d.y(0) - 24, f"{frac(RAIL_W)} rail", pyo=d.y(0))
    d.dim_h(RAIL_W - RAB_W, RAIL_W, d.y(RAIL_T) + 36, f"{frac(RAB_W)} rabbet", pyo=d.y(RAIL_T))
    d.dim_v_text(CEIL, RAIL_T, d.x(RAIL_W - RAB_W) - 30, f"{frac(RAB_D)} deep", pxo=d.x(RAIL_W - RAB_W), side="left")
    d.leader(d.x(RAIL_W - RAB_W / 2), d.y(CEIL / 2), d.x(0.5), d.y(-0.75), f"{frac(CEIL)} cherry over the panel edge", "middle")
    d.dim_v_text(0, CEIL - FELT_T, d.x(RAIL_W + 3.2) + 24, f"{frac(LIP)} lip above the felt", pxo=d.x(RAIL_W + 3.2))
    d.text(d.x(RAIL_W + 1.6), d.y(CEIL + PANEL_T / 2) + 4, f"{frac(PANEL_T)} Baltic birch panel, glued in", "n")
    d.leader(d.x(RAIL_W + 1.2), d.y(CEIL - FELT_T / 2), d.x(RAIL_W + 1.2), d.y(-0.45), f"felt {frac(FELT_T)}, glued on after finishing", "middle")
    d.text(d.x(0.2), d.y(RAIL_T) + 78, "Cut the rabbet in each rail before the mitres; the panel drops in from below and is glued, then held with brads in the rail's underside.", "n", "start")
    d.save(path, "Section through a frame rail: 2 by 3/4 inch cherry, 5/8 by 1/2 inch rabbet, 1/2 inch plywood panel, felt, 3/16 inch lip", EXTRA)


# ---- mitred corner -----------------------------------------------------------------------
def corner(path):
    s = 90
    d = Drawing(900, 480, 130, 90, s=s)
    d.text(20, 26, f"Mitred corner (from the underside), spline — 1 in = {s} px", "h", "start")
    L = 3.0
    d.poly([(0, 0), (L, 0), (L, RAIL_W), (RAIL_W, RAIL_W), (RAIL_W, L), (0, L)], "wood")
    d.line(0, 0, RAIL_W, RAIL_W, "ang")
    d.line(RAIL_W - RAB_W, RAIL_W - RAB_W, L, RAIL_W - RAB_W, "hid")
    d.line(RAIL_W - RAB_W, RAIL_W - RAB_W, RAIL_W - RAB_W, L, "hid")
    r = 1 / math.sqrt(2)
    tx, ty = r, r          # along the miter
    nx, ny = r, -r         # across the miter
    pts = [(tx * a + nx * b, ty * a + ny * b) for a, b in
           ((SPLINE_A - SPLINE_T / 2, -SPLINE_HALF), (SPLINE_A + SPLINE_T / 2, -SPLINE_HALF),
            (SPLINE_A + SPLINE_T / 2, SPLINE_HALF), (SPLINE_A - SPLINE_T / 2, SPLINE_HALF))]
    d.poly(pts, "ang")
    d.text(d.x(0.2), d.y(L) + 36, f"Spline: {frac(SPLINE_T)} kerf through the full thickness, {frac(SPLINE_A)} from the outside corner along the mitre, {frac(2 * SPLINE_HALF)} long across the joint; glue in a cherry key.", "n", "start")
    d.text(d.x(0.2), d.y(L) + 58, f"A 5 × 30 Domino does not fit a {frac(RAIL_W)} rail: it would break into the rabbet.", "n", "start")
    d.dim_h(0, RAIL_W, d.y(0) - 24, f"rail {frac(RAIL_W)}", pyo=d.y(0))
    d.text(d.x(RAIL_W) + 10, d.y(RAIL_W) + 18, "inside corner", "n", "start")
    d.text(d.x(0) - 14, d.y(0) - 6, "outside corner", "n", "end")
    d.save(path, "Mitred frame corner with a spline key near the outside corner and the rabbet dashed", EXTRA)


# ---- rack rail ---------------------------------------------------------------------------
def rack(path):
    s = 32
    d = Drawing(1060, 420, 90, 110, s=s)
    d.text(20, 26, f"Base side rail (cut 2), elevation, inside face — 1 in = {s} px", "h", "start")
    d.rect(0, 0, BASE_D, BASE_H, "wood")
    for k, fx in enumerate(FOOT):
        d.add(f'<path class="hid" d="M{d.x(fx - ROD / 2):.1f},{d.y(0):.1f} A{ROD / 2 * s:.1f},{ROD / 2 * s:.1f} 0 0 0 {d.x(fx + ROD / 2):.1f},{d.y(0):.1f}" '
              f'style="fill:#fff"/>')
        d.text(d.x(fx), d.y(0) - 12, f"{ANGLES[k]:g}°", "angt")
    d.dim_h(0, FOOT[0], d.y(BASE_H) + 36, f"{frac(FOOT[0])}", pyo=d.y(BASE_H))
    d.dim_h(FOOT[0], FOOT[1], d.y(BASE_H) + 62, f"{frac(FOOT[1] - FOOT[0])}", pyo=d.y(BASE_H))
    d.dim_h(FOOT[1], FOOT[2], d.y(BASE_H) + 88, f"{frac(FOOT[2] - FOOT[1])}", pyo=d.y(BASE_H))
    d.dim_h(0, BASE_D, d.y(BASE_H) + 130, f"{frac(BASE_D)} overall", pyo=d.y(BASE_H))
    d.dim_v(0, BASE_H, d.x(BASE_D) + 34, f"{frac(BASE_H)}", pxo=d.x(BASE_D))
    d.text(d.x(0), d.y(BASE_H) + 170, f"Notches: {frac(ROD)} half-round, {frac(NOTCH_D)} deep, centres on the top edge, cut across the full rail thickness.", "n", "start")
    d.text(d.x(0), d.y(BASE_H) + 190, "Drill {} holes on the drill press with the rail on its edge, then saw/chisel away the top half (or use a ½″ core-box bit).".format(frac(ROD)), "n", "start")
    d.text(d.x(0), d.y(BASE_H) + 210, "Do the notches in both rails clamped together so the rod sits level.", "n", "start")
    d.save(path, "Base side rail with three half-round rod notches at the 15, 22.5 and 30 degree stops", EXTRA)


# ---- base section ------------------------------------------------------------------------
def base_section(path):
    so, sd = 28, 105
    d = Drawing(1000, 670, 50, 80, s=so)
    Zo = lambda h: 3.0 - h                       # height above the table -> drawing y (in)
    mx = lambda x, m: BASE_W - x if m else x
    d.text(20, 26, "Section across the base, board closed, cut through the folded prop arms", "h", "start")
    d.text(20, 46, f"Overview 1 in = {so} px, detail 1 in = {sd} px. Looking toward the front.", "n", "start")
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(Zo(0)):.1f}" x2="{d.x(BASE_W + 1):.1f}" y2="{d.y(Zo(0)):.1f}"/>')
    rail = [(0, 0), (BOT_RAB_W, 0), (BOT_RAB_W, BOT_RAB_D), (SIDE_T, BOT_RAB_D), (SIDE_T, BASE_H), (0, BASE_H)]
    brail = [(0, BASE_H), (RAIL_W - RAB_W, BASE_H), (RAIL_W - RAB_W, BASE_H + RAIL_T - CEIL),
             (RAIL_W, BASE_H + RAIL_T - CEIL), (RAIL_W, BASE_H + RAIL_T), (0, BASE_H + RAIL_T)]
    bx = RAIL_W - RAB_W + PLAY / 2
    d.rect(bx, Zo(BASE_H + PANEL_T), BOARD_W - bx, Zo(BASE_H), "ply")
    d.rect(RAIL_W, Zo(BASE_H + PANEL_T + FELT_T), BOARD_W - RAIL_W, Zo(BASE_H + PANEL_T), "felt")
    for m in (False, True):
        d.poly([(mx(x, m), Zo(h)) for x, h in rail], "wood")
        d.poly([(mx(x, m), Zo(h)) for x, h in brail], "wood")
    px0 = SIDE_T - BOT_RAB_W + BOT_PLAY / 2
    d.rect(px0, Zo(BOT_T), BASE_W - px0, Zo(0), "ply")
    d.rect(SIDE_T, Zo(FLOOR_TOP), BASE_W - SIDE_T, Zo(BOT_T), "felt")
    gap = (FLOOR_W - TRAYS_ACROSS * TRAY_W) / (TRAYS_ACROSS + 1)
    for k in range(TRAYS_ACROSS):
        x0 = SIDE_T + gap + k * (TRAY_W + gap)
        d.rect(x0, Zo(FLOOR_TOP + TRAY_H), x0 + TRAY_W, Zo(FLOOR_TOP), "tray")
        d.text(d.x(x0 + TRAY_W / 2), d.y(Zo(FLOOR_TOP + TRAY_H / 2)) + 4, f"{frac(TRAY_W)} × {frac(TRAY_D)} × {frac(TRAY_H)} tray", "n")
    for m in (False, True):
        ax = SIDE_T + GAP
        xs = (BASE_W - ax - ARM_W, BASE_W - ax) if m else (ax, ax + ARM_W)
        d.rect(xs[0], Zo(BASE_H), xs[1], Zo(BASE_H - ARM_T), "leg")
    rod_x0, rod_x1 = SIDE_T + GAP + ARM_W, BASE_W - SIDE_T - GAP - ARM_W
    d.rect(rod_x0, Zo(BASE_H - ARM_T / 2 + ROD / 2), rod_x1, Zo(BASE_H - ARM_T / 2 - ROD / 2), "hid")
    d.text(d.x(BASE_W / 2), d.y(Zo(BASE_H - ARM_T / 2)) + 4, f"foot rod, folded, {frac(SP - LP)} from the front (behind the cut)", "n")
    d.text(d.x(BASE_W / 2), d.y(Zo(BASE_H + RAIL_T)) - 10, "board, closed, felt face up", "n")
    d.dim_h(0, BASE_W, d.y(Zo(0)) + 34, f"{frac(BASE_W)} base and board", pyo=d.y(Zo(0)))

    # detail of the left rail, 105 px to the inch
    dd = Drawing(1000, 670, 340, 250, s=sd)
    Zd = lambda h: 2.95 - h
    XM = 3.0
    dd.text(20, 232, "Detail at the left rail", "h", "start")
    dd.add(f'<line class="floor" x1="{dd.x(-0.2):.1f}" y1="{dd.y(Zd(0)):.1f}" x2="{dd.x(XM + 0.2):.1f}" y2="{dd.y(Zd(0)):.1f}"/>')
    dd.rect(RAIL_W - RAB_W + PLAY / 2, Zd(BASE_H + PANEL_T), XM, Zd(BASE_H), "ply")
    dd.rect(RAIL_W, Zd(BASE_H + PANEL_T + FELT_T), XM, Zd(BASE_H + PANEL_T), "felt")
    dd.poly([(x, Zd(h)) for x, h in rail], "wood")
    dd.poly([(x, Zd(h)) for x, h in brail], "wood")
    dd.rect(px0, Zd(BOT_T), XM, Zd(0), "ply")
    dd.rect(SIDE_T, Zd(FLOOR_TOP), XM, Zd(BOT_T), "felt")
    dd.rect(SIDE_T + gap, Zd(FLOOR_TOP + TRAY_H), XM, Zd(FLOOR_TOP), "tray")
    dd.rect(SIDE_T + GAP, Zd(BASE_H), SIDE_T + GAP + ARM_W, Zd(BASE_H - ARM_T), "leg")
    dd.line(XM, Zd(0), XM, Zd(BASE_H + RAIL_T), "hid")
    dd.text(dd.x(XM) - 6, dd.y(Zd(0)) + 18, "section continues across the width", "n", "end")
    px_, py_ = dd.x, (lambda h: dd.y(Zd(h)))
    LX, RX = 320, 730
    dd.leader(px_(0.2), py_(1.2), LX, py_(1.2), f"base side rail {frac(SIDE_T)} × {frac(BASE_H)}", "end")
    dd.leader(px_(0.56), py_(0.125), LX, py_(0.125), f"{frac(BOT_RAB_W)} × {frac(BOT_RAB_D)} rabbet, routed after glue-up", "end")
    dd.leader(px_(0.2), py_(2.4), LX, py_(2.4), f"board rail {frac(RAIL_W)} × {frac(RAIL_T)}, rabbet beneath", "end")
    dd.leader(px_(2.5), py_(2.25), RX, py_(2.25), f"{frac(PANEL_T)} board panel, felt {frac(FELT_T)}", "start")
    dd.leader(px_(1.6), py_(BASE_H - ARM_T / 2), RX, py_(BASE_H - ARM_T / 2), f"folded prop arm {frac(ARM_W)} × {frac(ARM_T)}", "start")
    dd.leader(px_(2.7), py_(FLOOR_TOP + TRAY_H / 2), RX, py_(FLOOR_TOP + TRAY_H / 2), f"tray, {frac(TRAY_H)} tall", "start")
    dd.leader(px_(2.5), py_(BOT_T + BOT_FELT / 2), RX, py_(BOT_T + BOT_FELT / 2) - 14, f"felt {frac(BOT_FELT)}, glued on after the panel", "start")
    dd.leader(px_(2.5), py_(BOT_T / 2), RX, py_(BOT_T / 2) + 10, f"{frac(BOT_T)} Baltic birch bottom, flush with the rail bottoms", "start")
    dd.dim_v(Zd(BASE_H), Zd(FLOOR_TOP), dd.x(XM) + 36, f"{frac(BASE_H - FLOOR_TOP)} above the felt", pxo=dd.x(XM))
    d.p.extend(dd.p)

    notes = [
        f"Floor between the rails {frac(FLOOR_W)} × {frac(FLOOR_D)}. Bottom panel {frac(BOT_W)} × {frac(BOT_L)} × {frac(BOT_T)}, {frac(BOT_PLAY)} play; the rabbet leaves {frac(SIDE_T - BOT_RAB_W)} of full-thickness rail outside it.",
        f"Clear height under a folded arm: {frac(BASE_H)} − {frac(FLOOR_TOP)} floor − {frac(ARM_T + HINGE_ALLOW)} arm and hinge = {frac(UNDER_PROP)}; a {frac(TRAY_H)} tray leaves {frac(UNDER_PROP - TRAY_H)}.",
        f"Trays: {TRAYS_ACROSS} across × {TRAYS_DEEP} deep, {frac(TRAY_W)} × {frac(TRAY_D)} each, in the {frac(FLOOR_W)} × {frac(FLOOR_D)} floor. Load them with the board lifted well past the top stop.",
    ]
    for i, t in enumerate(notes):
        d.text(20, 604 + 20 * i, t, "n", "start")
    d.save(path, "Section across the puzzle easel base: quarter inch plywood bottom with felt in a rabbet, three shallow trays, and the folded prop arms above", EXTRA)


def main():
    os.makedirs(OUT, exist_ok=True)
    side(os.path.join(OUT, "puzzle-easel-side.svg"))
    plan(os.path.join(OUT, "puzzle-easel-plan.svg"))
    rail_section(os.path.join(OUT, "puzzle-easel-rail-section.svg"))
    corner(os.path.join(OUT, "puzzle-easel-corner.svg"))
    rack(os.path.join(OUT, "puzzle-easel-rack.svg"))
    base_section(os.path.join(OUT, "puzzle-easel-base-section.svg"))
    print(f"board {BOARD_W} x {BOARD_L}, opening {OPEN_W} x {OPEN_H}, panel {PANEL_W:.4f} x {PANEL_L:.4f}")
    print(f"ceiling {CEIL}, lip {LIP:.4f}, cross rail {CROSS_L}, arm span {ARM_SPAN}, rod {ROD_L}, arm length {ARM_L:.3f}")
    print(f"base bottom {BOT_W:.4f} x {BOT_L:.4f} x {BOT_T}, floor {FLOOR_W} x {FLOOR_D}, felt top {FLOOR_TOP}, clear under arms {UNDER_PROP}")
    for a, f in zip(ANGLES, FOOT):
        print(f"  {a:>5}°: foot {f:.3f} in from the front, far edge {BASE_H + BOARD_L * math.sin(math.radians(a)):.2f} in up")


if __name__ == "__main__":
    main()
