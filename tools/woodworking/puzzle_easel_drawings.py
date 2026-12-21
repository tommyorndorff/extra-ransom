#!/usr/bin/env python3
"""SVG drawings for the tilting jigsaw-puzzle easel (cherry, felt-faced board).

Usage: python3 tools/woodworking/puzzle_easel_drawings.py
Writes public/static/woodworking/puzzle-easel-{side,plan,rail-section,corner,rack,base-section,open-section,open-perspective,pivot,stay}.svg
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
from modern_craftsman_drawings.py. Prints the numbers the page quotes.
"""
import math
import os
import random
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
BASE_D = 24.0                     # front to back
CROSS_L = BASE_W - 2 * SIDE_T     # cross rails between the side rails

# ---- the prop (pivoted under the board near its far edge, foot rod in notches on the base side rails) ----
SP = BOARD_L - 1.25               # pivot pin, measured up the board from the board's hinge line (near the far edge)
LP = 11.75                        # pivot pin to rod centre (short enough that the folded rod clears the arm's own notch, see RELIEF)
ROD = 0.375                       # foot rod diameter: store-bought 3/8 in oak dowel (chosen)
ANGLES = (15.0, 22.5, 30.0)       # tilt stops
ARM_W, ARM_T = 1.5, 0.75          # arm: 1-1/2 across, 3/4 in the swing plane
GAP = 1 / 16                      # arm to side rail
PIN_D = ARM_T / 2                 # pivot pin centre below the board's underside: the folded arm lies flat against it (chosen)
PIN_R = 3 / 32                    # 3/16 in brass pivot pin (chosen)
CHEEK_T = 0.375                   # cherry cheek each side of the arm's tongue, glued to the underside
TONGUE_T = 0.375                  # the arm's top end is thinned to this
TONGUE_FIT = 1 / 32               # clearance each side of the tongue
TONGUE_L = 1.5                    # tongue length from the pin to the arm's shoulders
CHEEK_R = ARM_T / 2               # the cheek's round end about the pin
CHEEK_BACK = 1.1875                  # flat tail running from the pin toward the board's low edge, carries the screws
CHEEK_LEN = CHEEK_BACK + CHEEK_R
SCREW_AT = (0.55, 0.95)           # #6 screws, distance behind the pin
SCREW_CLEAR = 0.15                # #6 clearance hole through the cheek (3.8 mm)
SCREW_PILOT = 3 / 32              # pilot in the board's underside
SCREW_LEN = 5 / 8                 # #6 x 5/8 pan head: 3/8 through the cheek, 1/4 into the board
BLOCK_W = 2 * CHEEK_T + TONGUE_T + 2 * TONGUE_FIT       # cheek, tongue, cheek
PIN_L = BLOCK_W + 1 / 16          # pin length: a hair proud each side


def foot_x(theta):
    t = math.radians(theta)
    px = SP * math.cos(t) + PIN_D * math.sin(t)      # the pin hangs PIN_D below the underside
    qy = SP * math.sin(t) - PIN_D * math.cos(t)
    return px - math.sqrt(LP ** 2 - qy ** 2)


FOOT = [foot_x(a) for a in ANGLES]
NOTCH_D = ROD / 2                 # half-round notch, depth = radius, centre on the rail top
ARM_L = PIN_D + LP + 0.75         # round end beyond the pin, pin to rod centre, rod hole to the arm's foot end
RELIEF_W = ROD + 1 / 16           # folded-rod pocket length along the rail
RELIEF_D = ARM_T / 2 + ROD / 2 + 1 / 16   # pocket depth below the block's top edge
Y_FOLD = SP - LP                  # where the rod lies, from the front, with the board folded flat

# ---- the printed rack block: on the INSIDE face of each base side rail, flush with its top, where the oak dowel seats (chosen) ----
# The block hangs from the top edge of the rail and is screwed sideways into it, so the rail stays a plain 3/4 x 2 stick.
# The arms fold inboard of the blocks.
RACK_T = 3 / 8                    # block thickness, measured in from the rail's inner face
RACK_H = 7 / 8                    # block height: the folded-rod pocket (RELIEF_D) plus 1/4 of floor under it
RACK_TAB = 5 / 8                  # plastic from each end of the block to the nearest notch or pocket edge
RACK_Y0 = math.floor((Y_FOLD - RELIEF_W / 2 - RACK_TAB) * 16) / 16     # from the front
RACK_Y1 = math.ceil((FOOT[2] + ROD / 2 + RACK_TAB) * 16) / 16          # to just past the 30 degree notch
RACK_L = RACK_Y1 - RACK_Y0
RACK_SCREW_END = 5 / 16           # two #6 x 1 flat-head screws, horizontal through the block into the rail, this far from each end
RACK_SCREW_LEN = 1.0              # 3/8 through the block, 5/8 into the 3/4 rail
RACK_CLR_MM = 0.3                 # notch and pocket oversize on the dowel's diameter, mm
ROD_END = 1 / 16                  # rod end to the rail's inner face; the rod rests on the block for RACK_T - ROD_END
ROD_L = CROSS_L - 2 * ROD_END
ARM_X = SIDE_T + RACK_T + GAP     # outside of the base to the arm's outer face: the arms fold inboard of the blocks
ARM_SPAN = BASE_W - 2 * ARM_X     # outside of arm to outside of arm

# ---- lid stays: a chain each side stops the open board at STAY_ANGLE so it cannot swing past vertical ----
STAY_A = 8.0                      # screw-eye distance from the hinge line, on the board and on the base (chosen)
STAY_ANGLE = 100.0                # board stops 10 degrees past vertical (est.: the empty easel tips forward from about 130)
STAY_L = 2 * STAY_A * math.sin(math.radians(STAY_ANGLE / 2))     # eye to eye when taut: 12-1/4

# ---- the base bottom: a felted plywood floor in a rabbet, for trays of pieces ----------------
BOT_T = 0.25                      # 1/4 in Baltic birch (est.: real stock is 6 mm = 0.236)
BOT_RAB_W, BOT_RAB_D = 0.375, BOT_T     # rabbet in the underside, inner edge, routed after the base is glued up;
                                        # the panel sits flush with the rail bottoms
BOT_PLAY = 1 / 16                 # panel play in the rabbet, total
BOT_FELT = 1 / 16
FLOOR_W, FLOOR_D = CROSS_L, BASE_D - 2 * FRONT_T      # open floor between the four rails: 30-1/2 x 22-1/2
BOT_W, BOT_L = FLOOR_W + 2 * BOT_RAB_W - BOT_PLAY, FLOOR_D + 2 * BOT_RAB_W - BOT_PLAY
FLOOR_TOP = BOT_T + BOT_FELT      # felt surface above the rail bottoms
UNDER_PROP = BASE_H - FLOOR_TOP - ARM_T                   # clear height under a folded arm (cheeks hang no lower)
TRAY_H, TRAY_W, TRAY_D = 0.75, 7.5, 7.375                 # (chosen) shallow sorting tray, printed: 190.5 x 187.3 mm fits a 256 mm bed
TRAYS_ACROSS, TRAYS_DEEP = 4, 3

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
def SCREW_FIT(length):
    """A rack screw goes through the block and into the rail, leaving at least 1/8 of rail beyond its point."""
    return length - RACK_T <= SIDE_T - 0.125 + 1e-9


assert LP > SP * math.sin(math.radians(max(ANGLES))) - PIN_D * math.cos(math.radians(max(ANGLES))), "prop too short for the top stop"
assert PIN_D == ARM_T / 2 and BLOCK_W <= ARM_W - 0.25, "pivot block does not sit inside the arm's width"
assert TONGUE_T + 2 * TONGUE_FIT < ARM_W - 2 * 0.3, "arm shoulders too narrow"
assert CHEEK_R <= RAIL_W - 0.25 + 0.5, "cheek runs off the rail"
assert SCREW_AT[0] - SCREW_CLEAR / 2 - PIN_R >= 0.3, "screw hole too near the pin hole"
assert SCREW_AT[1] + SCREW_CLEAR / 2 <= CHEEK_BACK - 0.15, "screw too near the cheek's end"
assert SP - SCREW_AT[1] < BOARD_L - RAIL_W + RAB_W - PLAY / 2, "screws miss the plywood panel"
assert TONGUE_L - CHEEK_BACK >= 0.25, "cheek tail runs into the arm's shoulders"
assert SCREW_LEN - CHEEK_T <= PANEL_T - 0.2, "screw point reaches the felt side"
assert (CHEEK_T - SCREW_CLEAR) / 2 >= 0.1, "too little cherry around the screw hole"
assert SP + CHEEK_R + 1 / 16 <= BASE_D - FRONT_T, "folded board: the pivot cheek hits the base back rail"
assert SCREW_LEN > CHEEK_T + 0.2, "screw barely bites the board"
assert (FOOT[0] - ROD / 2) - (Y_FOLD + RELIEF_W / 2) >= 0.25, "wall between the relief pocket and the 15 degree notch is too thin"
assert RACK_H - RELIEF_D >= 0.25, "printed rack block too shallow under the rod pocket"
assert FLOOR_TOP + TRAY_H <= BASE_H - RACK_H, "trays do not slide under the rack blocks"
assert SCREW_FIT(RACK_SCREW_LEN), "rack screw would break through the rail's outer face"
assert RACK_TAB - RACK_SCREW_END >= 0.14 + 0.1, "screw head too near the pocket or notch"
assert Y_FOLD - RELIEF_W / 2 - RACK_Y0 >= RACK_TAB and RACK_Y1 - (FOOT[2] + ROD / 2) >= RACK_TAB, "block ends too close to the pocket or the 30 degree notch"
assert RACK_SCREW_END >= 0.14 + 0.1, "screw head too near the block's end"
assert RACK_T - ROD_END >= 0.25, "rod bearing on the block too short"
assert ARM_SPAN > 2 * ARM_W + 1, "arms crowd each other"
assert RACK_L * 25.4 <= 240, f"rack block {RACK_L * 25.4:.0f} mm will not fit a 256 mm bed"
assert RACK_Y0 > FRONT_T + 0.5 and RACK_Y1 < BASE_D - FRONT_T - 0.5, "rack block runs into a cross rail's Domino"
assert Y_FOLD - RELIEF_W / 2 > FRONT_T + 0.5, "relief pocket too near the front rail"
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
  .oak{fill:#d9b98a;stroke:#7a5a2c;stroke-width:1}
  .print{fill:#9fb8c8;stroke:#34505f;stroke-width:1}
  .tray{fill:#dde7ee;stroke:#3d5a73;stroke-width:1.2}
  .beyond{fill:#f6efe3;stroke:#9a8a7a;stroke-width:1.1}
  .relief{fill:#d9c9b0;stroke:#6b5a48;stroke-width:1.1;stroke-dasharray:4 3}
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
def arm_outline(piv, foot):
    """Prop arm in side view (2-D, any orthonormal axes with y up): centred on the line pin -> rod,
    a full round of radius ARM_T/2 about the pin, ending 3/4 in beyond the rod centre."""
    dx, dy = foot[0] - piv[0], foot[1] - piv[1]
    n = math.hypot(dx, dy)
    ex, ey = dx / n, dy / n
    px, py = -ey, ex
    h = ARM_T / 2
    end = (foot[0] + 0.75 * ex, foot[1] + 0.75 * ey)
    pts = [(end[0] + px * h, end[1] + py * h), (piv[0] + px * h, piv[1] + py * h)]
    a0 = math.atan2(py, px)
    for j in range(1, 12):
        a = a0 + math.pi * j / 12
        pts.append((piv[0] + h * math.cos(a), piv[1] + h * math.sin(a)))
    pts += [(piv[0] - px * h, piv[1] - py * h), (end[0] - px * h, end[1] - py * h)]
    return pts


def cheek_uv():
    """Pivot cheek in board coordinates (u up the slope, v off the underside): flat on the underside,
    a full round about the pin below, and a flat tail toward the low edge that carries the screws."""
    r = CHEEK_R
    pts = [(SP - CHEEK_BACK, 0.0), (SP + r, 0.0), (SP + r, -PIN_D)]
    for j in range(1, 12):
        a = math.pi * j / 12
        pts.append((SP + r * math.cos(a), -PIN_D - r * math.sin(a)))
    pts.append((SP - CHEEK_BACK, -PIN_D))
    return pts


def swing_deg(theta=30.0):
    """How far the arm turns about its pin between folded and the given stop."""
    t = math.radians(theta)
    f = FOOT[ANGLES.index(theta)]
    vu, vv = f * math.cos(t) - SP, -f * math.sin(t) + PIN_D
    return math.degrees(math.acos(-vu / math.hypot(vu, vv)))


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
    d.rect(Y_FOLD - RELIEF_W / 2, Y(BASE_H), Y_FOLD + RELIEF_W / 2, Y(BASE_H - RELIEF_D), "relief")     # folded rod's pocket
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
        piv = (P[0] + SP * u[0] - PIN_D * n[0], P[1] + SP * u[1] - PIN_D * n[1])
        foot = (FOOT[k], BASE_H)
        if top:
            d.poly([(x, Y(h)) for x, h in arm_outline(piv, foot)], "leg")
            d.poly([(P[0] + a * u[0] + b * n[0], Y(P[1] + a * u[1] + b * n[1])) for a, b in cheek_uv()], "face")
            d.add(f'<circle cx="{d.x(piv[0]):.1f}" cy="{d.y(Y(piv[1])):.1f}" r="{PIN_R * s:.1f}" class="brass"/>')
            d.add(f'<circle cx="{d.x(foot[0]):.1f}" cy="{d.y(Y(foot[1])):.1f}" r="{ROD / 2 * s:.1f}" class="pull"/>')
        else:
            d.poly([(x, Y(h)) for x, h in arm_outline(piv, foot)], "ghost")
        far = (B[0], B[1])
        d.text(d.x(far[0]) + 8, d.y(Y(far[1])) + 4, f"{th:g}°  (far edge {frac(far[1])} up)", "angt", "start")
    # hinge
    d.add(f'<circle cx="{d.x(0):.1f}" cy="{d.y(Y(BASE_H)):.1f}" r="4" class="brass"/>')
    d.leader(d.x(0), d.y(Y(BASE_H)), d.x(0) - 28, d.y(Y(BASE_H)) - 80, "board hinges (4 × 1″ broad butt)", "start")
    # dims
    d.dim_h(0, BASE_D, d.y(FLOOR) + 30, f"base {frac(BASE_D)} front to back", pyo=d.y(FLOOR))
    d.dim_h(FOOT[0], FOOT[-1], d.y(FLOOR) + 62,
            f"notches: {frac(FOOT[0])}, {frac(FOOT[1])}, {frac(FOOT[2])} from the front", pyo=d.y(Y(BASE_H)))
    d.dim_v(Y(BASE_H), Y(0), d.x(BASE_D) + 30, f"{frac(BASE_H)}", pxo=d.x(BASE_D))
    d.text(d.x(BASE_D / 2), d.y(Y(BASE_H / 2)) + 4, f"base side rail {frac(SIDE_T)} × {frac(BASE_H)} × {frac(BASE_D)}", "n")
    d.text(d.x(0), d.y(FLOOR) + 98,
           f"prop: pivot pin {frac(SP)} up the board and {frac(PIN_D)} below its underside, pin to rod centre {frac(LP)}; rod {frac(ROD)} dia rests in a half-round notch (depth = radius).", "n", "start")
    d.text(d.x(0), d.y(FLOOR) + 116, "Dashed = the other two stops. Felt face up; the board lies flat on the base rails when the prop is folded.", "n", "start")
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
    d.text(d.x(BOARD_W / 2), d.y(0) - 56, "HIGH EDGE (prop pivots on cheeks glued to the underside here)", "n")
    d.text(d.x(BOARD_W / 2), d.y(BOARD_L) + 92, "LOW EDGE (hinged to the base front rail, puzzle pieces stop against this lip)", "n")
    d.text(d.x(BOARD_W / 2), d.y(BOARD_L) + 114,
           f"panel {frac(PANEL_W)} × {frac(PANEL_L)} × {frac(PANEL_T)} in a {frac(RAB_W)} × {frac(RAB_D)} rabbet (dashed); red lines = mitres", "n")
    d.save(path, "Plan of the puzzle easel board: 32 by 24 inch frame, 30 by 22 inch felt opening, 29 by 21 inch puzzle outlined", EXTRA)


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
    d.save(path, "Section through a frame rail: 1 by 3/4 inch cherry, 3/8 by 1/2 inch rabbet, 1/2 inch plywood panel, felt, 3/16 inch lip", EXTRA)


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
    d = Drawing(1060, 800, 90, 110, s=s)
    d.text(20, 26, f"Base side rail (cut 2), elevation, inside face — 1 in = {s} px", "h", "start")
    d.rect(0, 0, BASE_D, BASE_H, "wood")
    d.rect(RACK_Y0, 0, RACK_Y1, RACK_H, "print")          # the printed block hangs from the top edge of the rail's inside face (y is down from the rail top here)
    for k, fx in enumerate(FOOT):
        d.add(f'<path class="hid" d="M{d.x(fx - ROD / 2):.1f},{d.y(0):.1f} A{ROD / 2 * s:.1f},{ROD / 2 * s:.1f} 0 0 0 {d.x(fx + ROD / 2):.1f},{d.y(0):.1f}" '
              f'style="fill:#fff"/>')
        d.text(d.x(fx), d.y(0) - 12, f"{ANGLES[k]:g}°", "angt")
    d.rect(Y_FOLD - RELIEF_W / 2, 0, Y_FOLD + RELIEF_W / 2, RELIEF_D, "relief")
    for e in (RACK_Y0 + RACK_SCREW_END, RACK_Y1 - RACK_SCREW_END):
        d.add(f'<circle cx="{d.x(e):.1f}" cy="{d.y(RACK_H / 2):.1f}" r="{0.135 * s:.1f}" class="brass"/>')
    d.leader(d.x(Y_FOLD), d.y(0), d.x(Y_FOLD) - 24, d.y(0) - 40, "folded-rod pocket", "end")
    d.dim_h(RACK_Y0, RACK_Y1, d.y(BASE_H) + 24, f"{frac(RACK_L)} printed block", pyo=d.y(BASE_H))
    d.dim_h(0, FOOT[0], d.y(BASE_H) + 54, f"{frac(FOOT[0])}", pyo=d.y(BASE_H))
    d.dim_h(FOOT[0], FOOT[1], d.y(BASE_H) + 80, f"{frac(FOOT[1] - FOOT[0])}", pyo=d.y(BASE_H))
    d.dim_h(FOOT[1], FOOT[2], d.y(BASE_H) + 106, f"{frac(FOOT[2] - FOOT[1])}", pyo=d.y(BASE_H))
    d.dim_h(0, BASE_D, d.y(BASE_H) + 148, f"{frac(BASE_D)} overall", pyo=d.y(BASE_H))
    d.dim_v(0, BASE_H, d.x(BASE_D) + 34, f"{frac(BASE_H)}", pxo=d.x(BASE_D))
    d.dim_v(0, RACK_H, d.x(BASE_D) + 70, f"{frac(RACK_H)} block", pxo=d.x(BASE_D))
    y = d.y(BASE_H) + 184
    for t in (
        f"Cherry rail: {frac(SIDE_T)} × {frac(BASE_H)} × {frac(BASE_D)}, plain stick, no rebate. The printed block hangs from the top of its inside face, flush with the top.",
        f"Printed block: {frac(RACK_L)} × {frac(RACK_H)} × {frac(RACK_T)}, held by two #6 × 1 flat-head screws driven sideways through it into the rail, {frac(RACK_SCREW_END)} from each end, {frac(RACK_H / 2)} below the top (3/32 in pilots, 5/8 in deep).",
        f"Notches (in the block): {frac(ROD)} half-round, {frac(NOTCH_D)} deep, centres on the top edge, cut right through the block's thickness; the oak dowel rests in them.",
        f"Pocket for the folded rod: {frac(Y_FOLD)} from the front, {frac(RELIEF_W)} long, {frac(RELIEF_D)} deep, open to the top and the inner face; the rail's face is its back wall.",
        "Print one block and one mirrored (puzzle_easel_rack_block_left.stl and _right.stl). Clamp both rails together and mark the block ends from the front so the notches line up.",
    ):
        d.text(d.x(0), y, t, "n", "start"); y += 22
    # end section across the rail and block, 90 px to the inch
    dd = Drawing(1060, 800, 90, 560, s=90)
    X0 = 0.0
    dd.text(0, 540, "Section across the rail and block (through a screw), looking toward the front", "h", "start")
    dd.rect(X0, 0, X0 + SIDE_T, BASE_H, "wood")
    dd.rect(X0 + SIDE_T, 0, X0 + SIDE_T + RACK_T, RACK_H, "print")
    dd.add(f'<line class="hid" x1="{dd.x(X0 + RACK_T / 2 + SIDE_T / 2 + 0.2):.1f}" y1="{dd.y(RACK_H / 2):.1f}" x2="{dd.x(X0 + SIDE_T + RACK_T - 0.05):.1f}" y2="{dd.y(RACK_H / 2):.1f}"/>')
    dd.add(f'<rect class="brass" x="{dd.x(X0 + SIDE_T + RACK_T - RACK_SCREW_LEN):.1f}" y="{dd.y(RACK_H / 2) - 3:.1f}" width="{RACK_SCREW_LEN * 90:.1f}" height="6"/>')
    dd.dim_h(X0, X0 + SIDE_T, dd.y(BASE_H) + 28, f"rail {frac(SIDE_T)}", pyo=dd.y(BASE_H))
    dd.dim_h(X0 + SIDE_T, X0 + SIDE_T + RACK_T, dd.y(BASE_H) + 28, f"block {frac(RACK_T)}", pyo=dd.y(BASE_H))
    dd.dim_v(0, RACK_H, dd.x(X0 + SIDE_T + RACK_T) + 36, f"{frac(RACK_H)}", pxo=dd.x(X0 + SIDE_T + RACK_T))
    dd.text(dd.x(X0 + SIDE_T + RACK_T) + 130, dd.y(RACK_H / 2) + 4, f"#6 × {frac(RACK_SCREW_LEN)} flat-head screw, point {frac(SIDE_T - (RACK_SCREW_LEN - RACK_T))} short of the outer face", "n", "start")
    dd.text(dd.x(X0 + SIDE_T + RACK_T) + 130, dd.y(BASE_H) - 8, f"arm's outer face {frac(GAP)} inboard of the block; rod end {frac(ROD_END)} short of the rail", "n", "start")
    d.p.extend(dd.p)
    d.save(path, "Base side rail with a printed rack block screwed to its inside face, flush with the top, carrying three half-round rod notches at the 15, 22.5 and 30 degree stops", EXTRA)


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
        ax = ARM_X
        xs = (BASE_W - ax - ARM_W, BASE_W - ax) if m else (ax, ax + ARM_W)
        d.rect(xs[0], Zo(BASE_H), xs[1], Zo(BASE_H - ARM_T), "leg")
        bx_ = (BASE_W - SIDE_T - RACK_T, BASE_W - SIDE_T) if m else (SIDE_T, SIDE_T + RACK_T)
        d.rect(bx_[0], Zo(BASE_H), bx_[1], Zo(BASE_H - RACK_H), "print")
    rod_x0, rod_x1 = ARM_X + ARM_W, BASE_W - ARM_X - ARM_W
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
    dd.rect(ARM_X, Zd(BASE_H), ARM_X + ARM_W, Zd(BASE_H - ARM_T), "leg")
    dd.rect(SIDE_T, Zd(BASE_H), SIDE_T + RACK_T, Zd(BASE_H - RACK_H), "print")
    dd.line(XM, Zd(0), XM, Zd(BASE_H + RAIL_T), "hid")
    dd.text(dd.x(XM) - 6, dd.y(Zd(0)) + 18, "section continues across the width", "n", "end")
    px_, py_ = dd.x, (lambda h: dd.y(Zd(h)))
    LX, RX = 320, 730
    dd.leader(px_(0.2), py_(1.2), LX, py_(1.2), f"base side rail {frac(SIDE_T)} × {frac(BASE_H)}", "end")
    dd.leader(px_(0.56), py_(0.125), LX, py_(0.125), f"{frac(BOT_RAB_W)} × {frac(BOT_RAB_D)} rabbet, routed after glue-up", "end")
    dd.leader(px_(0.2), py_(2.4), LX, py_(2.4), f"board rail {frac(RAIL_W)} × {frac(RAIL_T)}, rabbet beneath", "end")
    dd.leader(px_(2.5), py_(2.25), RX, py_(2.25), f"{frac(PANEL_T)} board panel, felt {frac(FELT_T)}", "start")
    dd.leader(px_(1.6), py_(BASE_H - ARM_T / 2), RX, py_(BASE_H - ARM_T / 2), f"folded prop arm {frac(ARM_W)} × {frac(ARM_T)}", "start")
    dd.leader(px_(SIDE_T + RACK_T / 2), py_(BASE_H - RACK_H + 0.12), LX, py_(1.62), f"printed rack block {frac(RACK_T)} × {frac(RACK_H)}", "end")
    dd.leader(px_(2.7), py_(FLOOR_TOP + TRAY_H / 2), RX, py_(FLOOR_TOP + TRAY_H / 2), f"tray, {frac(TRAY_H)} tall", "start")
    dd.leader(px_(2.5), py_(BOT_T + BOT_FELT / 2), RX, py_(BOT_T + BOT_FELT / 2) - 14, f"felt {frac(BOT_FELT)}, glued on after the panel", "start")
    dd.leader(px_(2.5), py_(BOT_T / 2), RX, py_(BOT_T / 2) + 10, f"{frac(BOT_T)} Baltic birch bottom, flush with the rail bottoms", "start")
    dd.dim_v(Zd(BASE_H), Zd(FLOOR_TOP), dd.x(XM) + 36, f"{frac(BASE_H - FLOOR_TOP)} above the felt", pxo=dd.x(XM))
    d.p.extend(dd.p)

    notes = [
        f"Floor between the rails {frac(FLOOR_W)} × {frac(FLOOR_D)}. Bottom panel {frac(BOT_W)} × {frac(BOT_L)} × {frac(BOT_T)}, {frac(BOT_PLAY)} play; the rabbet leaves {frac(SIDE_T - BOT_RAB_W)} of full-thickness rail outside it.",
        f"Clear height under a folded arm: {frac(BASE_H)} − {frac(FLOOR_TOP)} floor − {frac(ARM_T)} arm = {frac(UNDER_PROP)}; a {frac(TRAY_H)} tray leaves {frac(UNDER_PROP - TRAY_H)}.",
        f"Trays: {TRAYS_ACROSS} across × {TRAYS_DEEP} deep, {frac(TRAY_W)} × {frac(TRAY_D)} each, in the {frac(FLOOR_W)} × {frac(FLOOR_D)} floor. The rack blocks hang {frac(RACK_T)} in from each rail with {frac(BASE_H - RACK_H - FLOOR_TOP - TRAY_H)} under them: slide the outer trays in under a block, do not drop them past it.",
    ]
    for i, t in enumerate(notes):
        d.text(20, 604 + 20 * i, t, "n", "start")
    d.save(path, "Section across the puzzle easel base: quarter inch plywood bottom with felt in a rabbet, three shallow trays, and the folded prop arms above", EXTRA)


# ---- the opened easel: side section and perspective ---------------------------------------
def section_open(path, theta=30.0):
    s = 24
    d = Drawing(1000, 730, 90, 80, s=s)
    FLOORH = 16.0
    Y = lambda h: FLOORH - h
    th = math.radians(theta)
    cu, su = math.cos(th), math.sin(th)
    P = (0.0, BASE_H)
    W = lambda u, v: (P[0] + u * cu - v * su, Y(P[1] + u * su + v * cu))      # board (u up the slope, v off the underside) -> drawing
    k = ANGLES.index(theta)
    r = ROD / 2
    d.text(20, 26, f"Section through a prop arm, board open at {theta:g}° — 1 in = {s} px", "h", "start")
    d.text(20, 46, "Cut plane runs front to back through the middle of an arm; the side rail beyond it is pale, with its printed rack block (blue) on the inside face.", "n", "start")
    d.add(f'<line class="floor" x1="{d.x(-3):.1f}" y1="{d.y(Y(0)):.1f}" x2="{d.x(BASE_D + 5):.1f}" y2="{d.y(Y(0)):.1f}"/>')
    # side rail beyond, with its three half-round notches
    d.rect(0, Y(BASE_H), BASE_D, Y(0), "beyond")
    pts = [(RACK_Y0, Y(BASE_H - RACK_H)), (RACK_Y1, Y(BASE_H - RACK_H)), (RACK_Y1, Y(BASE_H))]
    for fx in sorted(FOOT, reverse=True):
        for j in range(0, 13):
            a = math.pi * j / 12
            pts.append((fx + r * math.cos(a), Y(BASE_H - r * math.sin(a))))
    pts.append((RACK_Y0, Y(BASE_H)))
    d.poly(pts, "print")
    d.rect(Y_FOLD - RELIEF_W / 2, Y(BASE_H), Y_FOLD + RELIEF_W / 2, Y(BASE_H - RELIEF_D), "relief")
    d.text(d.x(Y_FOLD) - 14, d.y(Y(BASE_H - RELIEF_D)) + 16, "rod pocket", "n", "end")
    # cross rails (cut), with the bottom rabbet
    for m in (False, True):
        f = (lambda x: BASE_D - x) if m else (lambda x: x)
        d.poly([(f(x), Y(h)) for x, h in [(0, 0), (FRONT_T - BOT_RAB_W, 0), (FRONT_T - BOT_RAB_W, BOT_RAB_D),
                                          (FRONT_T, BOT_RAB_D), (FRONT_T, BASE_H), (0, BASE_H)]], "wood")
    bx0 = FRONT_T - BOT_RAB_W + BOT_PLAY / 2
    d.rect(bx0, Y(BOT_T), BASE_D - bx0, Y(0), "ply")
    d.rect(FRONT_T, Y(FLOOR_TOP), BASE_D - FRONT_T, Y(BOT_T), "felt")
    gy = (FLOOR_D - TRAYS_DEEP * TRAY_D) / (TRAYS_DEEP + 1)
    for j in range(TRAYS_DEEP):
        y0 = FRONT_T + gy + j * (TRAY_D + gy)
        d.rect(y0, Y(FLOOR_TOP + TRAY_H), y0 + TRAY_D, Y(FLOOR_TOP), "tray")
    # the board (cut through the low and high rails and the panel)
    low = [(0, 0), (RAIL_W - RAB_W, 0), (RAIL_W - RAB_W, RAB_D), (RAIL_W, RAB_D), (RAIL_W, RAIL_T), (0, RAIL_T)]
    ux = BOARD_L
    d.poly([W(u, v) for u, v in [(RAIL_W - RAB_W + PLAY / 2, 0), (ux - RAIL_W + RAB_W - PLAY / 2, 0),
                                 (ux - RAIL_W + RAB_W - PLAY / 2, PANEL_T), (RAIL_W - RAB_W + PLAY / 2, PANEL_T)]], "ply")
    d.poly([W(u, v) for u, v in [(RAIL_W, PANEL_T), (ux - RAIL_W, PANEL_T), (ux - RAIL_W, PANEL_T + FELT_T), (RAIL_W, PANEL_T + FELT_T)]], "felt")
    d.poly([W(u, v) for u, v in low], "wood")
    d.poly([W(ux - u, v) for u, v in low], "wood")
    # prop arm: pin PIN_D below the underside, full round end, tongue in the cut plane; cheek beyond
    pin = (SP, -PIN_D)
    foot = (FOOT[k] * cu, -FOOT[k] * su)                                # rod centre in board coordinates
    d.poly([W(u, v) for u, v in cheek_uv()], "beyond")
    d.poly([W(u, v) for u, v in arm_outline(pin, foot)], "leg")
    wx, wy = W(*pin)
    d.add(f'<circle cx="{d.x(wx):.1f}" cy="{d.y(wy):.1f}" r="{PIN_R * s:.1f}" class="brass"/>')
    d.add(f'<circle cx="{d.x(FOOT[k]):.1f}" cy="{d.y(Y(BASE_H)):.1f}" r="{r * s:.1f}" class="oak"/>')
    hx, hy = W(0, 0)
    d.add(f'<circle cx="{d.x(hx):.1f}" cy="{d.y(hy):.1f}" r="4" class="brass"/>')
    # labels
    d.leader(d.x(hx), d.y(hy), d.x(-0.3), d.y(hy) - 45, "board hinge", "end")
    tx, ty = W(SP, ARM_T)
    d.leader(d.x(wx), d.y(wy), d.x(wx) + 60, d.y(wy) - 50, f"{frac(PIN_R * 2)} brass pivot pin, {frac(SP)} up the board", "start")
    d.text(d.x(wx) + 63, d.y(wy) - 34, f"cheeks ({frac(CHEEK_T)}) beyond the cut, arm tongue cut", "n", "start")
    mx_, my_ = (pin[0] + foot[0]) / 2, (pin[1] + foot[1]) / 2
    amx, amy = W(mx_, my_)
    d.leader(d.x(amx) - 6, d.y(amy), d.x(amx) - 40, d.y(amy) + 40, f"prop arm {frac(ARM_W)} × {frac(ARM_T)},", "end")
    d.text(d.x(amx) - 43, d.y(amy) + 56, f"top end a full round, thinned to a {frac(TONGUE_T)} tongue", "n", "end")
    d.leader(d.x(FOOT[k]) - 5, d.y(Y(BASE_H)) - 3, d.x(FOOT[k] - 1.0), d.y(Y(BASE_H)) - 36, f"{frac(ROD)} oak dowel in a", "end")
    d.text(d.x(FOOT[k] - 1.0) - 3, d.y(Y(BASE_H)) - 20, f"{frac(NOTCH_D)}-deep half-round notch", "n", "end")
    lx, ly = W(8.0, PANEL_T / 2)
    d.text(d.x(lx) - 20, d.y(ly) - 30, f"board: {frac(PANEL_T)} birch panel, felt, 1 in rails", "n", "end")
    d.text(d.x(BASE_D - 4), d.y(Y(FLOOR_TOP + TRAY_H)) - 6, f"trays, {frac(TRAY_H)} tall", "n")
    # dimensions
    d.dim_h(0, BASE_D, d.y(Y(0)) + 34, f"base {frac(BASE_D)} front to back", pyo=d.y(Y(0)))
    d.dim_h(FOOT[0], FOOT[2], d.y(Y(0)) + 66, frac(FOOT[2] - FOOT[0]), pyo=d.y(Y(BASE_H)))
    d.text(d.x(FOOT[0]) - 12, d.y(Y(0)) + 70, f"notches at {frac(FOOT[0])}, {frac(FOOT[1])}, {frac(FOOT[2])} from the front", "t", "end")
    fx, fy = W(BOARD_L, 0)
    d.dim_v(Y(BASE_H + BOARD_L * su), Y(0), d.x(fx) + 70, f"far edge {frac(BASE_H + BOARD_L * su)} up", pxo=d.x(fx))
    # angle arc at the hinge
    rr = 4.0
    a = [(P[0] + rr * math.cos(t * th / 10), Y(P[1] + rr * math.sin(t * th / 10))) for t in range(11)]
    d.add('<polyline class="ang" points="' + " ".join(f"{d.x(x):.1f},{d.y(y):.1f}" for x, y in a) + '"/>')
    d.line(0, Y(P[1]), rr + 1.0, Y(P[1]), "ang")
    d.text(d.x(rr + 0.5), d.y(Y(P[1] + rr * math.sin(th / 2) * 0.3)) + 4, f"{theta:g}°", "angt", "start")
    notes = [
        f"The board's weight pushes the rod forward into the front wall of its notch; the arm leans toward the hinge (pin to rod {frac(LP)}; the arm turns {swing_deg(theta):.0f}° from folded).",
        f"Pivot: {frac(PIN_R * 2)} brass pin through two {frac(CHEEK_T)} cherry cheeks glued to the underside and the arm's {frac(TONGUE_T)} tongue; see the pivot detail.",
        f"Under the closed board the base keeps {frac(BASE_H)} of depth: {frac(BOT_T)} bottom, {frac(BOT_FELT)} felt, {frac(TRAY_H)} trays, then the folded prop.",
        "Rod: ⅜″ oak dowel epoxied through both arms; its ends rest in the same notch of the printed rack block on each side rail.".replace("⅜″", frac(ROD)),
    ]
    for i, t in enumerate(notes):
        d.text(20, 630 + 20 * i, t, "n", "start")
    d.save(path, f"Side section of the puzzle easel open at {theta:g} degrees, showing the prop arm, the three eighths inch oak dowel in its printed notch, the felted bottom and trays", EXTRA)


# ---- perspective --------------------------------------------------------------------------
def _sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def _add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def _mul(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def _dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def _cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def _norm(a):
    n = math.sqrt(_dot(a, a))
    return (a[0] / n, a[1] / n, a[2] / n)


LIGHT = _norm((-0.4, -0.5, 0.75))
CHERRY, PLY_C, FELT_C, BRASS_C, TRAY_C, GROUND_C = "#d7a074", "#e6c79c", "#8e9a98", "#d4ab3c", "#dfe9f0", "#f1efe9"
OAK_C = "#d9b98a"
PRINT_C = "#7d9db3"
PIECE_C = ["#c0504d", "#4f81bd", "#9bbb59", "#f2c14e", "#8064a2", "#e08d3c", "#6aa5a0"]


def shade(color, d):
    f = 0.72 + 0.4 * max(0.0, d)
    return "#%02x%02x%02x" % tuple(min(255, int(int(color[i:i + 2], 16) * f)) for i in (1, 3, 5))


class Frame:
    def __init__(self, o=(0.0, 0.0, 0.0), ex=(1.0, 0.0, 0.0), ey=(0.0, 1.0, 0.0), ez=(0.0, 0.0, 1.0)):
        self.o, self.ex, self.ey, self.ez = o, ex, ey, ez

    def pt(self, a, b, c):
        return (self.o[0] + a * self.ex[0] + b * self.ey[0] + c * self.ez[0],
                self.o[1] + a * self.ex[1] + b * self.ey[1] + c * self.ez[1],
                self.o[2] + a * self.ex[2] + b * self.ey[2] + c * self.ez[2])


class Scene3D:
    def __init__(self, eye, target):
        self.eye = eye
        self.f = _norm(_sub(target, eye))
        self.r = _norm(_cross(self.f, (0, 0, 1)))
        self.up = _cross(self.r, self.f)
        self.items = []

    def poly(self, pts, fill, stroke="#4a3320", sw=1.0, dash=None, fit=True):
        self.items.append((pts, fill, stroke, sw, dash, fit))

    def facing(self, n, c):
        return _dot(n, _sub(self.eye, c)) > 0

    def quad(self, fr, pts, normal, color, sw=1.0, stroke="#4a3320"):
        w = [fr.pt(*p) for p in pts]
        cen = _mul(_add(_add(w[0], w[1]), _add(w[2], w[3])), 0.25)
        if self.facing(normal, cen):
            self.poly(w, shade(color, _dot(normal, LIGHT)), stroke=stroke, sw=sw)

    def box(self, fr, a0, a1, b0, b1, c0, c1, color, skip=(), sw=1.0):
        axes = (fr.ex, fr.ey, fr.ez)
        for axis in range(3):
            for side in (0, 1):
                if (axis, side) in skip:
                    continue
                v = (a0, a1, b0, b1, c0, c1)[axis * 2 + side]
                if axis == 0:
                    q = [(v, b0, c0), (v, b1, c0), (v, b1, c1), (v, b0, c1)]
                elif axis == 1:
                    q = [(a0, v, c0), (a1, v, c0), (a1, v, c1), (a0, v, c1)]
                else:
                    q = [(a0, b0, v), (a1, b0, v), (a1, b1, v), (a0, b1, v)]
                self.quad(fr, q, _mul(axes[axis], -1 if side == 0 else 1), color, sw)

    def rod(self, fr, a0, a1, b, c, r, color, n=14, stroke="#8a6d1f"):
        ring = [(b + r * math.cos(2 * math.pi * k / n), c + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
        for k in range(n):
            p0, p1 = ring[k], ring[(k + 1) % n]
            m = 2 * math.pi * (k + 0.5) / n
            nrm = _add(_mul(fr.ey, math.cos(m)), _mul(fr.ez, math.sin(m)))
            self.quad(fr, [(a0, *p0), (a1, *p0), (a1, *p1), (a0, *p1)], nrm, color, 0.5, stroke=stroke)
        for a, sg in ((a0, -1), (a1, 1)):
            w = [fr.pt(a, *p) for p in ring]
            if self.facing(_mul(fr.ex, sg), w[0]):
                self.poly(w, shade(color, _dot(_mul(fr.ex, sg), LIGHT)), stroke=stroke, sw=0.5)

    def tray(self, fr, a0, a1, b0, b1, c0, c1, wall, seed):
        self.box(fr, a0, a1, b0, b1, c0, c1, TRAY_C, skip=((2, 1),), sw=0.8)
        fl = c0 + 0.08
        self.quad(fr, [(a0 + wall, b0 + wall, fl), (a1 - wall, b0 + wall, fl), (a1 - wall, b1 - wall, fl), (a0 + wall, b1 - wall, fl)],
                  (0, 0, 1), "#b9c6d0", 0.5)
        rnd = random.Random(seed)
        for _ in range(16):
            px = rnd.uniform(a0 + wall + 0.2, a1 - wall - 0.9)
            py = rnd.uniform(b0 + wall + 0.2, b1 - wall - 0.9)
            sz = rnd.uniform(0.55, 0.8)
            self.quad(fr, [(px, py, fl + 0.01), (px + sz, py, fl + 0.01), (px + sz, py + sz * 0.9, fl + 0.01), (px, py + sz * 0.9, fl + 0.01)],
                      (0, 0, 1), rnd.choice(PIECE_C), 0.4)
        for axis, v, n, q in (
                (0, a0 + wall, (1, 0, 0), [(a0 + wall, b0 + wall, fl), (a0 + wall, b1 - wall, fl), (a0 + wall, b1 - wall, c1), (a0 + wall, b0 + wall, c1)]),
                (0, a1 - wall, (-1, 0, 0), [(a1 - wall, b0 + wall, fl), (a1 - wall, b1 - wall, fl), (a1 - wall, b1 - wall, c1), (a1 - wall, b0 + wall, c1)]),
                (1, b0 + wall, (0, 1, 0), [(a0 + wall, b0 + wall, fl), (a1 - wall, b0 + wall, fl), (a1 - wall, b0 + wall, c1), (a0 + wall, b0 + wall, c1)]),
                (1, b1 - wall, (0, -1, 0), [(a0 + wall, b1 - wall, fl), (a1 - wall, b1 - wall, fl), (a1 - wall, b1 - wall, c1), (a0 + wall, b1 - wall, c1)])):
            self.quad(fr, q, n, "#c5d2dc", 0.5)
        w = wall
        for q in ([(a0, b0, c1), (a1, b0, c1), (a1 - w, b0 + w, c1), (a0 + w, b0 + w, c1)],
                  [(a1, b0, c1), (a1, b1, c1), (a1 - w, b1 - w, c1), (a1 - w, b0 + w, c1)],
                  [(a1, b1, c1), (a0, b1, c1), (a0 + w, b1 - w, c1), (a1 - w, b1 - w, c1)],
                  [(a0, b1, c1), (a0, b0, c1), (a0 + w, b0 + w, c1), (a0 + w, b1 - w, c1)]):
            self.quad(fr, q, (0, 0, 1), TRAY_C, 0.8)

    def render(self, d, x0, y0, w, h):
        def p2(p):
            dv = _sub(p, self.eye)
            zc = _dot(dv, self.f)
            return (_dot(dv, self.r) / zc, -_dot(dv, self.up) / zc)
        proj = [[p2(p) for p in it[0]] for it in self.items]
        xs = [x for pl, it in zip(proj, self.items) if it[5] for x, _ in pl]
        ys = [y for pl, it in zip(proj, self.items) if it[5] for _, y in pl]
        sc = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys)))
        ox = x0 + (w - (max(xs) - min(xs)) * sc) / 2 - min(xs) * sc
        oy = y0 + (h - (max(ys) - min(ys)) * sc) / 2 - min(ys) * sc
        for pl, (pts, fill, stroke, sw, dash, fit) in zip(proj, self.items):
            pp = " ".join(f"{ox + x * sc:.1f},{oy + y * sc:.1f}" for x, y in pl)
            da = f' stroke-dasharray="{dash}"' if dash else ""
            d.add(f'<polygon points="{pp}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{da}/>')


def perspective(path):
    d = Drawing(1000, 700, 0, 0)
    G = Frame()
    d.text(20, 26, "Perspective, in use (left) and opened for the trays (right)", "h", "start")

    def ground(sc):
        sc.poly([(-4, -4, 0), (BASE_W + 4, -4, 0), (BASE_W + 4, BASE_D + 4, 0), (-4, BASE_D + 4, 0)], GROUND_C, stroke="#cfc9bd")

    def rail(sc, name, slots=True):
        if name in ("left", "right"):
            x0 = 0 if name == "left" else BASE_W - SIDE_T
            sc.box(G, x0, x0 + SIDE_T, 0, BASE_D, 0, BASE_H, CHERRY)
            b0 = x0 + SIDE_T if name == "left" else x0 - RACK_T          # the printed block on the inside face, flush with the top
            sc.box(G, b0, b0 + RACK_T, RACK_Y0, RACK_Y1, BASE_H - RACK_H, BASE_H, PRINT_C)
            if slots:
                for fx in FOOT:
                    sc.quad(G, [(b0, fx - ROD / 2, BASE_H + 0.003), (b0 + RACK_T, fx - ROD / 2, BASE_H + 0.003),
                                (b0 + RACK_T, fx + ROD / 2, BASE_H + 0.003), (b0, fx + ROD / 2, BASE_H + 0.003)], (0, 0, 1), "#1f3340", 0.5)
                sc.quad(G, [(b0, Y_FOLD - RELIEF_W / 2, BASE_H + 0.003), (b0 + RACK_T, Y_FOLD - RELIEF_W / 2, BASE_H + 0.003),
                            (b0 + RACK_T, Y_FOLD + RELIEF_W / 2, BASE_H + 0.003), (b0, Y_FOLD + RELIEF_W / 2, BASE_H + 0.003)], (0, 0, 1), "#1f3340", 0.5)
        elif name == "front":
            sc.box(G, SIDE_T, BASE_W - SIDE_T, 0, FRONT_T, 0, BASE_H, CHERRY)
        else:
            sc.box(G, SIDE_T, BASE_W - SIDE_T, BASE_D - FRONT_T, BASE_D, 0, BASE_H, CHERRY)

    def board(sc, theta):
        t = math.radians(theta)
        fr = Frame((0, 0, BASE_H), (1, 0, 0), (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))
        bx = RAIL_W - RAB_W + PLAY / 2
        sc.box(fr, bx, BOARD_W - bx, bx, BOARD_L - bx, 0, PANEL_T, PLY_C)
        sc.box(fr, RAIL_W, BOARD_W - RAIL_W, RAIL_W, BOARD_L - RAIL_W, PANEL_T, PANEL_T + FELT_T, FELT_C)
        for a0, a1, b0, b1 in ((0, BOARD_W, 0, RAIL_W), (0, BOARD_W, BOARD_L - RAIL_W, BOARD_L),
                               (0, RAIL_W, RAIL_W, BOARD_L - RAIL_W), (BOARD_W - RAIL_W, BOARD_W, RAIL_W, BOARD_L - RAIL_W)):
            sc.box(fr, a0, a1, b0, b1, 0, RAIL_T, CHERRY)
        return fr

    # ---- left: in use at 30 degrees, from the front right
    A = Scene3D((85, -75, 52), (16, 12, 6))
    ground(A)
    rail(A, "left"); rail(A, "back"); rail(A, "right"); rail(A, "front")
    fr = board(A, 30.0)
    z = 0.002 + PANEL_T + FELT_T
    A.poly([fr.pt(a, b, z) for a, b in ((RAIL_W + SLACK, RAIL_W + SLACK), (RAIL_W + SLACK + PUZ_W, RAIL_W + SLACK),
                                         (RAIL_W + SLACK + PUZ_W, RAIL_W + SLACK + PUZ_H), (RAIL_W + SLACK, RAIL_W + SLACK + PUZ_H))],
           "none", stroke="#4f7a4a", sw=1.4, dash="6 4")
    A.render(d, 10, 60, 480, 560)

    # ---- right: opened, board up at 90 degrees, prop folded against it, from the back left
    B = Scene3D((-55, 85, 62), (16, 6, 8))
    ground(B)
    fr = board(B, 90.0)
    rail(B, "front"); rail(B, "right")
    B.quad(G, [(3, 0, BASE_H + 0.003), (5.5, 0, BASE_H + 0.003), (5.5, 0.6, BASE_H + 0.003), (3, 0.6, BASE_H + 0.003)], (0, 0, 1), BRASS_C, 0.6)
    B.quad(G, [(BASE_W - 5.5, 0, BASE_H + 0.003), (BASE_W - 3, 0, BASE_H + 0.003), (BASE_W - 3, 0.6, BASE_H + 0.003), (BASE_W - 5.5, 0.6, BASE_H + 0.003)], (0, 0, 1), BRASS_C, 0.6)
    ax = ARM_X
    DK = "#4a3320"
    for a0 in (ax, BASE_W - ax - ARM_W):
        xc = a0 + ARM_W / 2
        t0, t1 = xc - TONGUE_T / 2, xc + TONGUE_T / 2
        B.box(fr, a0, a0 + ARM_W, SP - LP - 0.75, SP - TONGUE_L, -ARM_T, 0, CHERRY)
        B.box(fr, t0, t1, SP - TONGUE_L, SP, -ARM_T, 0, CHERRY)
        B.rod(fr, t0, t1, SP, -PIN_D, ARM_T / 2, CHERRY, stroke=DK)
        for c0 in (t0 - TONGUE_FIT - CHEEK_T, t1 + TONGUE_FIT):
            B.box(fr, c0, c0 + CHEEK_T, SP - CHEEK_BACK, SP + CHEEK_R, -PIN_D, 0, CHERRY)
            B.rod(fr, c0, c0 + CHEEK_T, SP, -PIN_D, CHEEK_R, CHERRY, stroke=DK)
        B.rod(fr, t0 - TONGUE_FIT - CHEEK_T - 0.03, t1 + TONGUE_FIT + CHEEK_T + 0.03, SP, -PIN_D, PIN_R, BRASS_C, n=10)
    B.rod(fr, (BASE_W - ROD_L) / 2, (BASE_W + ROD_L) / 2, SP - LP, -ARM_T / 2, ROD / 2, OAK_C)
    bx0 = SIDE_T - BOT_RAB_W + BOT_PLAY / 2
    B.box(G, bx0, BASE_W - bx0, bx0, BASE_D - bx0, 0, BOT_T, PLY_C)
    B.box(G, SIDE_T, BASE_W - SIDE_T, FRONT_T, BASE_D - FRONT_T, BOT_T, FLOOR_TOP, FELT_C)
    gx = (FLOOR_W - TRAYS_ACROSS * TRAY_W) / (TRAYS_ACROSS + 1)
    gy = (FLOOR_D - TRAYS_DEEP * TRAY_D) / (TRAYS_DEEP + 1)
    trays = []
    for i in range(TRAYS_ACROSS):
        for j in range(TRAYS_DEEP):
            x0 = SIDE_T + gx + i * (TRAY_W + gx)
            y0 = FRONT_T + gy + j * (TRAY_D + gy)
            cen = (x0 + TRAY_W / 2, y0 + TRAY_D / 2, 0.7)
            trays.append((-_dot(_sub(cen, B.eye), _sub(cen, B.eye)), x0, y0, 11 * i + j))
    for _, x0, y0, seed in sorted(trays):
        B.tray(G, x0, x0 + TRAY_W, y0, y0 + TRAY_D, FLOOR_TOP, FLOOR_TOP + TRAY_H, 0.1, seed)
    rail(B, "left"); rail(B, "back")
    B.render(d, 500, 60, 490, 560)

    d.text(250, 640, f"In use: board at 30°, rod in the third notch", "n")
    d.text(745, 640, "Opened: board lifted past the top stop, arms and rod folded against its underside", "n")
    d.text(500, 668, f"Cherry frame, birch panels, gray felt, {frac(ROD)} oak dowel. Dashed green = the largest puzzle ({frac(PUZ_W)} × {frac(PUZ_H)}).", "n")
    d.save(path, "Perspective views of the puzzle easel: in use at 30 degrees, and opened with the board up to show the felted base and three by two trays of puzzle pieces", EXTRA)


# ---- pivot detail --------------------------------------------------------------------------
def pivot_detail(path):
    d = Drawing(1000, 720, 0, 0)
    d.text(20, 26, "Pivot knuckle: a brass pin through two cherry cheeks and the arm's tongue", "h", "start")
    # A: section across the width, cut through the pin (x across the board, y down from the underside)
    sa = 100
    A = Drawing(1000, 720, 130, 210, s=sa)
    xc = ARM_W / 2
    t0, t1 = xc - TONGUE_T / 2, xc + TONGUE_T / 2
    ca0, cb1 = t0 - TONGUE_FIT - CHEEK_T, t1 + TONGUE_FIT + CHEEK_T
    d.text(130, 118, "Section across the width, cut through the pin", "h", "start")
    A.rect(-0.35, -0.5, ARM_W + 0.35, 0, "wood")
    A.rect(ca0, 0, ca0 + CHEEK_T, ARM_T, "wood")
    A.rect(t1 + TONGUE_FIT, 0, cb1, ARM_T, "wood")
    A.rect(t0, 0, t1, ARM_T, "leg")
    A.rect(0, 0, ARM_W, ARM_T, "hid")
    A.rect(ca0 - 0.03, PIN_D - PIN_R, cb1 + 0.03, PIN_D + PIN_R, "brass")
    A.leader(A.x(-0.2), A.y(-0.25), A.x(-0.2) - 10, A.y(-0.25) - 40, "underside of the plywood panel", "start")
    A.leader(A.x(ca0 + CHEEK_T / 2), A.y(0.62), A.x(ca0) - 40, A.y(0.95), f"cheek {frac(CHEEK_T)}, cherry", "end")
    A.leader(A.x(xc), A.y(0.62), A.x(xc) + 20, A.y(1.15), f"tongue {frac(TONGUE_T)}, part of the arm", "start")
    A.leader(A.x(cb1 + 0.01), A.y(PIN_D), A.x(ARM_W) + 80, A.y(PIN_D) + 30, f"{frac(PIN_R * 2)} brass pin", "start")
    A.dim_h(ca0, cb1, A.y(ARM_T) + 40 + 30, f"{frac(BLOCK_W)} across the cheeks", pyo=A.y(ARM_T))
    A.dim_h(0, ARM_W, A.y(ARM_T) + 40 + 70, f"{frac(ARM_W)} arm, dashed", pyo=A.y(ARM_T) + 40 + 30)
    A.dim_v(0, ARM_T, A.x(-0.35) - 30, f"{frac(ARM_T)}", pxo=A.x(-0.35))
    d.p.extend(A.p)

    # B: the folded arm and the swung arm, side view (u across, y down from the underside)
    sb = 80
    B = Drawing(1000, 720, 770, 230, s=sb)
    d.text(560, 118, "Side view at the pin: folded, and at the 30° stop", "h", "start")
    B.rect(-3.4, -0.5, 1.2, 0, "wood")
    om = swing_deg(30.0)
    pin = (0.0, -PIN_D)
    folded = arm_outline(pin, (-2.3, -PIN_D))
    sw = (-2.3 * math.cos(math.radians(om)), -PIN_D - 2.3 * math.sin(math.radians(om)))
    B.poly([(x, -y) for x, y in arm_outline(pin, sw)], "ghost")
    B.poly([(x, -y) for x, y in folded], "leg")
    B.poly([(a - SP, -b) for a, b in cheek_uv()], "face")
    B.add(f'<circle cx="{B.x(0):.1f}" cy="{B.y(PIN_D):.1f}" r="{PIN_R * sb:.1f}" class="brass"/>')
    B.line(-TONGUE_L, 0, -TONGUE_L, ARM_T, "hid")
    B.text(B.x(-TONGUE_L) - 6, B.y(0.62), "shoulders", "n", "end")
    B.text(B.x(-TONGUE_L) + 6, B.y(0.62), "tongue", "n", "start")
    gx, gy = -1.5 * math.cos(math.radians(om)), PIN_D + 1.5 * math.sin(math.radians(om))
    B.leader(B.x(gx), B.y(gy), B.x(-2.6), B.y(2.2), f"dashed: the arm at the 30° stop, turned {om:.0f}° about the pin", "start")
    for sa in SCREW_AT:
        sx = -sa
        B.rect(sx - SCREW_CLEAR / 2, -0.25, sx + SCREW_CLEAR / 2, PIN_D, "brass")                  # shank, through the cheek, 1/4 into the board
        B.rect(sx - 0.135, PIN_D, sx + 0.135, PIN_D + 0.09, "brass")                              # pan head, proud of the cheek
    B.leader(B.x(-SCREW_AT[0]), B.y(PIN_D + 0.09), B.x(0.55), B.y(1.15), f"#6 × {frac(SCREW_LEN)} screws, 2 per cheek", "start")
    B.leader(B.x(0.1), B.y(PIN_D + 0.55), B.x(0.55), B.y(1.5), "cheek: flat on the underside,", "start")
    B.text(B.x(0.55) + 3, B.y(1.5) + 15, "a full round about the pin", "n", "start")
    B.leader(B.x(-1.6), B.y(0.35), B.x(-2.3), B.y(-0.9), "folded arm lies flat against the underside", "start")
    B.dim_v(0, ARM_T, B.x(-3.4) - 14, f"{frac(ARM_T)}", pxo=B.x(-3.4))
    d.p.extend(B.p)

    notes = [
        f"Cheeks (cut 4): cherry, or printed (see the page), {frac(CHEEK_T)} thick × {frac(CHEEK_LEN)} long, flat on top, rounded about the pin hole, with a tail toward the low edge.",
        f"Screws: two #6 × {frac(SCREW_LEN)} pan-head per cheek, {SCREW_AT[0]:g}″ and {SCREW_AT[1]:g}″ behind the pin; {SCREW_CLEAR:.2f}″ clearance hole through the cheek, 3/32″ pilot in the panel. Glue and screw, {frac(TONGUE_T)} + 1/32″ either side of the tongue.",
        f"Arm end: thinned to a {frac(TONGUE_T)} tongue for {frac(TONGUE_L)} from the pin, end cut to a full round (radius {frac(ARM_T / 2)}). Ream its pin hole 1/64″ oversize so the arm turns freely.",
        f"Pin ({frac(PIN_R * 2)} brass, {frac(PIN_L)} long): epoxy it into the two cheeks, free in the tongue, a hair proud of the cheeks' outer faces. Pin centre {frac(SP)} up the board and {frac(PIN_D)} below the underside.",
        "Drill the cheeks' pin holes together in a stack so they line up; set the first cheek, slip the arm in, then set the second.",
    ]
    for i, t in enumerate(notes):
        d.text(20, 560 + 22 * i, t, "n", "start")
    d.save(path, "Pivot knuckle for the puzzle easel prop arm: a three sixteenths inch brass pin through two cherry cheeks and the arm's thinned tongue, in section across the width and in side view", EXTRA)


def stay(path):
    s = 17
    d = Drawing(900, 600, 150, 40, s=s)
    FLOORH = 27.0
    Y = lambda h: FLOORH - h
    d.text(20, 26, f"Lid stay: the board stops at {STAY_ANGLE:g}° — side view, 1 in = {s} px", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-4):.1f}" y1="{d.y(Y(0)):.1f}" x2="{d.x(BASE_D + 4):.1f}" y2="{d.y(Y(0)):.1f}"/>')
    d.rect(0, Y(BASE_H), BASE_D, Y(0), "wood")
    th = math.radians(STAY_ANGLE)
    u, n = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    P = (0.0, BASE_H)
    pts = [P, (P[0] + BOARD_L * u[0], P[1] + BOARD_L * u[1]),
           (P[0] + BOARD_L * u[0] + RAIL_T * n[0], P[1] + BOARD_L * u[1] + RAIL_T * n[1]), (P[0] + RAIL_T * n[0], P[1] + RAIL_T * n[1])]
    d.poly([(x, Y(h)) for x, h in pts], "leg")
    d.poly([(x, Y(h)) for x, h in [(0, BASE_H), (BOARD_L, BASE_H), (BOARD_L, BASE_H + RAIL_T), (0, BASE_H + RAIL_T)]], "ghost")
    eb = (P[0] + STAY_A * u[0], P[1] + STAY_A * u[1])           # eye on the board
    ea = (STAY_A, BASE_H)                                       # eye on the base
    d.add(f'<line x1="{d.x(ea[0]):.1f}" y1="{d.y(Y(ea[1])):.1f}" x2="{d.x(eb[0]):.1f}" y2="{d.y(Y(eb[1])):.1f}" stroke="#8a6d1f" stroke-width="3" stroke-dasharray="5 2"/>')
    for e in (ea, eb):
        d.add(f'<circle cx="{d.x(e[0]):.1f}" cy="{d.y(Y(e[1])):.1f}" r="4" class="brass"/>')
    d.add(f'<circle cx="{d.x(0):.1f}" cy="{d.y(Y(BASE_H)):.1f}" r="5" class="brass"/>')
    d.text(d.x(-0.5), d.y(Y(BASE_H)) + 20, "hinge", "n", "end")
    d.text(d.x(P[0] + BOARD_L * u[0]) + 18, d.y(Y(BASE_H + BOARD_L * u[1])) + 4, f"board stopped at {STAY_ANGLE:g}°", "angt", "start")
    d.text(d.x(BOARD_L / 2), d.y(Y(BASE_H + RAIL_T)) - 6, "closed (dashed)", "n")
    d.leader(d.x((ea[0] + eb[0]) / 2), d.y(Y((ea[1] + eb[1]) / 2)), d.x(ea[0]) + 70, d.y(Y(11)),
             f"brass chain, {frac(STAY_L)} eye to eye when taut", "start")
    d.dim_h(0, STAY_A, d.y(Y(0)) + 36, f"{frac(STAY_A)} from the hinge line", pyo=d.y(Y(0)))
    notes = [
        f"One chain each side, on the outside faces: a #6 screw eye in the board's side rail and one in the base's side rail, each {frac(STAY_A)} from the hinge line, 2 × {frac(STAY_L)} brass chain.",
        f"Chain length = 2 × {frac(STAY_A)} × sin({STAY_ANGLE / 2:g}°). Trim at the dry fit; hook it up before loading the trays and unhook it to close.",
        "Past vertical the board's weight and the folded prop swing it forward; the empty easel can tip from about 130° (est.).",
    ]
    for i, t in enumerate(notes):
        d.text(20, 550 + 20 * i, t, "n", "start")
    d.save(path, "Side view of the puzzle easel with the board stopped at 100 degrees by a brass chain from the board's side rail to the base's side rail", EXTRA)


def main():
    os.makedirs(OUT, exist_ok=True)
    side(os.path.join(OUT, "puzzle-easel-side.svg"))
    plan(os.path.join(OUT, "puzzle-easel-plan.svg"))
    rail_section(os.path.join(OUT, "puzzle-easel-rail-section.svg"))
    corner(os.path.join(OUT, "puzzle-easel-corner.svg"))
    rack(os.path.join(OUT, "puzzle-easel-rack.svg"))
    base_section(os.path.join(OUT, "puzzle-easel-base-section.svg"))
    section_open(os.path.join(OUT, "puzzle-easel-open-section.svg"))
    perspective(os.path.join(OUT, "puzzle-easel-open-perspective.svg"))
    pivot_detail(os.path.join(OUT, "puzzle-easel-pivot.svg"))
    stay(os.path.join(OUT, "puzzle-easel-stay.svg"))
    print(f"board {BOARD_W} x {BOARD_L}, opening {OPEN_W} x {OPEN_H}, panel {PANEL_W:.4f} x {PANEL_L:.4f}")
    print(f"ceiling {CEIL}, lip {LIP:.4f}, cross rail {CROSS_L}, arm span {ARM_SPAN}, rod {ROD_L}, arm length {ARM_L:.3f}")
    print(f"base bottom {BOT_W:.4f} x {BOT_L:.4f} x {BOT_T}, floor {FLOOR_W} x {FLOOR_D}, felt top {FLOOR_TOP}, clear under arms {UNDER_PROP}")
    print(f"pivot: pin {PIN_D} below the underside, block {BLOCK_W} wide, arm turns {swing_deg(30.0):.1f} deg at the 30 stop, arm length {ARM_L}")
    for a, f in zip(ANGLES, FOOT):
        print(f"  {a:>5}°: foot {f:.3f} in from the front, far edge {BASE_H + BOARD_L * math.sin(math.radians(a)):.2f} in up")


if __name__ == "__main__":
    main()
