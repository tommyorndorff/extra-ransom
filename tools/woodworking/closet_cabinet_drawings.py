#!/usr/bin/env python3
"""Closet-alcove cabinet: a frameless plywood case and a pair of equal rail-and-panel doors on Blum CLIP top BLUMOTION hinges.

Usage: python3 tools/woodworking/closet_cabinet_drawings.py
Writes public/static/woodworking/closet-cabinet-{plan,front,section,door,hinge,cuts}.svg and the two OptiCutter import files
(closet-cabinet-opticutter-*.csv), and prints the numbers the page repeats. Inches throughout, except the hinge cup and plate
and the Dominos, which are metric by nature (mm with inches).

Axes: x runs from the left wall (x = 0) to the right; y runs out from the back wall (y = 0, the plane the back
of the case sits on); z is height above the floor. Heights on the door run up from the door's bottom edge.
Geometry: the case is a frameless box with a separate plinth. A strip of plywood (the 'filler', blank 2 in,
scribed to about 1 7/16 in) is Domino'd to the left side's outer face, flush with the case front, and closes the gap
to the wall. The right side stands 1/8 in from the white unit's panel. Two equal doors meet in the middle with a 1/8 in gap,
each hinged on its own side (full overlay), and leave the filler showing. The left one hinges beside the wall, so its knob
decides how far it opens: it is held at STOP_L. Each frame is 3/4 in hardwood with two 1/4 in plywood panels loose in
grooves; 6 x 40 Dominos join the rails to the stiles.
Tags: (stated) from the owner, (est.) read off her photo, a retailer snippet or assumed, (chosen) a design
decision, (derived) worked out from those.
Cut sizes are the chosen, tape-friendly numbers. The plywood's real thickness is (est.), so whatever depends on it (the
case's outside width, the filler's visible width, the plinth's depth, the cap bay) is derived and takes up the odd fractions.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from optimizer_csv import write_csv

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
W_I = 25.0              # top, bottom, fixed shelf and nailers: the inside width (chosen by the owner)
FILLER_BLANK = 2.0      # the filler as cut; its visible width is derived below
D_C = 11.0              # case depth, back edge to front edge (chosen by the owner)
DOORS_W = 26.25         # (chosen) both doors and the gap: the 25 in inside width plus 5/8 in of overlay on each side, 0.1 mm short of the hinge's 16 mm
CENTRE_GAP = 0.125      # between the doors (chosen)
DOOR_W = (DOORS_W - CENTRE_GAP) / 2         # two equal doors: 13 1/16 in
DOOR_T = 0.75
DOOR_GAP = 1 / 16       # door back to the case front edge: the BLUMOTION bumper (est.)
REVEAL = 0.125          # door to the case top and bottom
PLINTH_H = 5.5          # the case passes over the baseboard (chosen)
TOE_RECESS = 2.0
W_PL = 26.0             # plinth rail length (chosen)
CROSS_L = 6.5           # plinth cross piece length (chosen)
SHELF_SETBACK = 1.25    # adjustable shelves stop short of the case front so the door organizer clears
SHELF_W_CLR = 0.125     # shelf width under the interior so it drops onto the pins
# ---- each door: a hardwood frame with two loose plywood panels (all chosen) -----------------------------------
STILE_W, TOP_RAIL_W, MID_RAIL_W, BOT_RAIL_W = 2.5, 3.0, 3.0, 5.25
OPEN_LO, OPEN_UP = 22.0, 33.0               # panel openings, lower and upper: 2 to 3
PANEL_T = 0.25
GROOVE_W, GROOVE_D, PANEL_CLR = 0.25, 0.375, 0.0625     # PANEL_CLR: panel edge to groove bottom, each edge
GROOVE_STOP = 0.5       # the stile grooves stop this far past the rail's edge (a 1/4 in straight bit leaves round ends)
DOM_T_MM, DOM_L_MM, DOM_W_MM = 6.0, 40.0, 20.0          # Festool 6 x 40; about 20 mm wide (est.)
DOM_DEPTH_MM = 20.0     # mortise depth in each piece
DOM_TOP = (0.75, 1.75)          # Domino centres down from the top rail's outside edge
DOM_MID = (1.0, 2.0)            # up from the mid-rail's lower edge
DOM_BOT = (0.75, 2.25, 3.75)    # up from the bottom rail's outside edge
KNOB_X = 1.25           # knob centre from the free edge, i.e. mid-stile; level with the middle of the mid-rail
KNOB_D, KNOB_PROJ = 1.25, 1.0               # (est.)
STOP_L = 86.0           # the left door is held here so its knob stays off the wall (chosen: Blum's 70T3553 clip)
HINGES = 3              # on each door (chosen by the owner: 2 or 3)
HINGE_Z = [6.875, 37.125, 61.625]   # cup centres up from the door's bottom edge (chosen): the plates land on 7, 37 1/4 and 61 3/4 in
                        # up the case side. The middle one is as near halfway as the mid-rail joint, organizer rails and shelves allow
JOINT_CLEAR = 0.25      # cup edge to the nearest rail-to-stile joint, at least
HINGE_END_MAX = 7.0     # Blum's rule of thumb is about 80-100 mm (est.); the rails push these further in
PLATE_CLEAR = 1.25      # plate centre to the nearest shelf face (est.: the plate is taken as about 2 in tall)
PIN_HOLES = [15.5 + 1.5 * i for i in range(28)]     # shelf-pin holes up from the side's bottom edge
PIN_USE = (23.0, 33.5, 45.5, 56.0)                  # the holes that suit the drawn bays
ORG_RAIL_T, ORG_RAIL_W, PEG_PROUD = 0.375, 1.0, 0.625   # door organizer (chosen)
ORG_RAIL_L = 10.5       # two on each door: spans the panel opening and laps about 1 1/4 in onto each stile
ORG_SCREWS = (0.5,)     # screw position in from each end
ORG_PEGS, ORG_PEG_PITCH = 4, 2.25
ORG_RAIL_UP = (39.5, 50.5)   # rail centres up from the door's bottom edge (chosen)
POPLAR_LB_PER_IN3 = 0.0162   # about 28 lb a cubic foot (est.)
DOOR_LOAD_LB = 2.5      # organizer, belts and ties, each door (est.)
WASTE = 1.15
LB_PER_IN3 = 0.0224     # maple-veneer plywood (est.)
SHELF_LB = 35.0         # a loaded shelf (est.)
SHELF_SPAN_MAX = 26.0
BIN = dict(w=11.5, d=9.5, h=5.75)

# ---- derived x positions (from the left wall) ----------------------------------------------------------
W_C = W_I + 2 * PLY                         # outside width: moves with the real plywood
X_CASE_R = G - GAP_R                        # the right side's outside face
X_CASE_L = X_CASE_R - W_C                   # the left side's outside face
FILLER = X_CASE_L                           # visible width of the left filler, after scribing
SIDE_L = (X_CASE_L, X_CASE_L + PLY)
SIDE_R = (X_CASE_R - PLY, X_CASE_R)
OUT_REVEAL = (W_C - DOORS_W) / 2   # the door edge stands this far inside the side's outside face
OVERLAY = PLY - OUT_REVEAL                  # what the hinges are adjusted to; must stay close to OVERLAY_MM
H_C = H_TOTAL - PLINTH_H
DOOR_H = H_C - 2 * REVEAL
X_DL = (X_CASE_L + OUT_REVEAL, X_CASE_L + OUT_REVEAL + DOOR_W)    # left door: hinge edge, free edge
X_DR = (X_DL[1] + CENTRE_GAP, X_DL[1] + CENTRE_GAP + DOOR_W)      # right door: free edge, hinge edge
RAIL_L = DOOR_W - 2 * STILE_W               # rails are cut to the shoulder: Dominos, no tenons
Z_MID = (BOT_RAIL_W + OPEN_LO, BOT_RAIL_W + OPEN_LO + MID_RAIL_W)   # up from the door's bottom edge
Z_TOP = Z_MID[1] + OPEN_UP
OPENINGS = [(BOT_RAIL_W, Z_MID[0]), (Z_MID[1], Z_TOP)]
PANEL_W = RAIL_L + 2 * (GROOVE_D - PANEL_CLR)
PANEL_LO, PANEL_UP = (h + 2 * (GROOVE_D - PANEL_CLR) for h in (OPEN_LO, OPEN_UP))
# ---- y positions (from the back wall) ---------------------------------------------------------------------
Y_DOOR_B = D_C + DOOR_GAP
Y_DOOR_F = Y_DOOR_B + DOOR_T
# ---- plinth ---------------------------------------------------------------------------------------------
PL_X0 = X_CASE_L + (W_C - W_PL) / 2         # centred under the case
PL_X1 = PL_X0 + W_PL
PL_DEPTH = CROSS_L + 2 * PLY
PL_Y1 = D_C - TOE_RECESS
PL_Y0 = PL_Y1 - PL_DEPTH
PL_H = PLINTH_H - 0.125                     # 1/8 in short so it can be shimmed
# ---- interior ------------------------------------------------------------------------------------------
H_I = H_C - 2 * PLY
BAGS, BINS, CLOTHES = 14.0, 7.5, 10.25
N_SHELVES = 5
CAPS = H_I - (BAGS + BINS + 3 * CLOTHES + N_SHELVES * PLY)
BAYS = [("bags", BAGS), ("bins", BINS), ("clothes 1", CLOTHES), ("clothes 2", CLOTHES),
        ("clothes 3", CLOTHES), ("caps", CAPS)]
SHELF_FIXED_W, SHELF_FIXED_D = W_I, D_C - BACK_T
SHELF_ADJ_W, SHELF_ADJ_D = W_I - 2 * SHELF_W_CLR, D_C - BACK_T - SHELF_SETBACK
BACK_W, BACK_H = W_I + 2 * RABBET_D, 65.75       # height (chosen): a hair under the rabbets' opening
NAILER_W = 3.0
ORG_PROJ = ORG_RAIL_T + PEG_PROUD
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
RAILS_Z = [PLINTH_H + REVEAL + z for z in ORG_RAIL_UP]


# ---- plan geometry ---------------------------------------------------------------------------------------
def place(side, theta, rel):
    """Points on a door turned to its place in plan. rel: (from the hinge edge, out from the back face). Pivot: the hinge edge's back corner (est.)."""
    t = math.radians(theta)
    c, s = math.cos(t), math.sin(t)
    px, k = (X_DL[0], 1) if side == "L" else (X_DR[1], -1)
    return [(px + k * (a * c - b * s), Y_DOOR_B + a * s + b * c) for a, b in rel]


def slab(side, theta):
    """The open door's slab in plan (4 corners)."""
    return place(side, theta, [(0, 0), (DOOR_W, 0), (DOOR_W, DOOR_T), (0, DOOR_T)])


def knob(side, theta):
    """The knob in plan, as its bounding box."""
    a0, a1 = DOOR_W - KNOB_X - KNOB_D / 2, DOOR_W - KNOB_X + KNOB_D / 2
    return place(side, theta, [(a0, DOOR_T), (a1, DOOR_T), (a1, DOOR_T + KNOB_PROJ), (a0, DOOR_T + KNOB_PROJ)])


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


def first_hit(side, angle, with_knob=True):
    for nm, rc in OBST[side]:
        if overlap(slab(side, angle), rc):
            return f"the door meets {nm}"
        if with_knob and overlap(knob(side, angle), rc):
            return f"the knob meets {nm}"
    return None


def free_angle(side, with_knob=True, limit=HINGE_OPEN):
    a = 0.0
    while a + 0.1 <= limit + 1e-9:
        if first_hit(side, a + 0.1, with_knob):
            return round(a, 1)
        a += 0.1
    return limit


THETA_L, THETA_L_BARE, THETA_R = free_angle("L"), free_angle("L", False), free_angle("R")
HIT_L = first_hit("L", THETA_L + 0.1)
KNOB_WALL = min(p[0] for p in knob("L", STOP_L))                              # knob to the left wall with the left door at its stop
CASING_CLEAR = place("L", STOP_L, [(DOOR_W, DOOR_T)])[0][0] - CASING_PROJ     # the left door's free front corner to the casing's face, at its stop
D90, D110 = slab("R", 90.0), slab("R", HINGE_OPEN)
PANEL_CLEAR = min(p[1] for p in D110) - PANEL_FRONT_Y
OVER_90, OVER_110 = (max(p[0] for p in q) - G for q in (D90, D110))           # how far the right door stands in front of the white unit
REACH = max(p[1] for sd, top in (("L", STOP_L), ("R", HINGE_OPEN)) for a in range(int(top) + 1) for p in slab(sd, a) + knob(sd, a))   # furthest out, knobs included
OPEN_W = X_DR[1] - max(p[0] for p in slab("L", STOP_L))                       # clear width between the doors, left at its stop, right at 90 or more

# ---- weights and loads (est.) -------------------------------------------------------------------------
PLY_PARTS = [
    ("Side", 2, D_C, H_C), ("Top", 1, W_I, D_C), ("Bottom", 1, W_I, D_C),
    ("Fixed shelf", 1, SHELF_FIXED_W, SHELF_FIXED_D), ("Adjustable shelf", 4, SHELF_ADJ_W, SHELF_ADJ_D),
    ("Nailer", 2, NAILER_W, W_I), ("Filler", 1, FILLER_BLANK, H_C),
    ("Plinth rail", 2, PL_H, W_PL), ("Plinth cross piece", 3, PL_H, CROSS_L),
]
PLY_AREA = sum(q * a * b for _, q, a, b in PLY_PARTS)
HARDWOOD = [("Door stile", 4, STILE_W, DOOR_H), ("Door top rail", 2, TOP_RAIL_W, RAIL_L),
            ("Door mid-rail", 2, MID_RAIL_W, RAIL_L), ("Door bottom rail", 2, BOT_RAIL_W, RAIL_L)]
BOARD_W, BOARD_L, N_BOARDS = 7.0, 96.0, 2   # the boards to buy, surfaced two sides
HW_AREA = sum(q * a * b for _, q, a, b in HARDWOOD)
BOARD_FT = HW_AREA / 144.0                  # as 4/4 stock, before waste
FRAME_LB = HW_AREA / 2 * DOOR_T * POPLAR_LB_PER_IN3      # each door
PANELS_LB = PANEL_W * (PANEL_LO + PANEL_UP) * PANEL_T * LB_PER_IN3
DOOR_LB = FRAME_LB + PANELS_LB
DOOR_KG, DOOR_KG_LOADED = DOOR_LB * 0.4536, (DOOR_LB + DOOR_LOAD_LB) * 0.4536
N_DOMINOS = 2 * 2 * (len(DOM_TOP) + len(DOM_MID) + len(DOM_BOT))
BODY_LB = (PLY_AREA * PLY + BACK_W * BACK_H * BACK_T) * LB_PER_IN3
CASE_LB = BODY_LB + 2 * DOOR_LB
LOADED_LB = CASE_LB + N_SHELVES * SHELF_LB
CG_Y = 5.0
TIP_FORCE_60 = CASE_LB * (PL_Y1 - CG_Y) / 60.0
DOOR_ARM = Y_DOOR_B + DOOR_W / 2 - PL_Y1     # the open door's centre, this far in front of the plinth's front edge
TIP_FORCE_60_OPEN = (BODY_LB * (PL_Y1 - CG_Y) - 2 * DOOR_LB * DOOR_ARM) / 60.0
EDGE_BAND_IN = 2 * H_C + 3 * W_I + 4 * SHELF_ADJ_W   # the sides' front edges, top/bottom/fixed shelf fronts, shelf fronts
SHELF_SAG = 5 * (SHELF_LB / SHELF_ADJ_W) * SHELF_ADJ_W ** 4 / (384 * 1.2e6 * (SHELF_ADJ_D * PLY ** 3 / 12))

# ---- assertions ------------------------------------------------------------------------------------------
assert abs(PLINTH_H + H_C - H_TOTAL) < 1e-9, "heights must sum to 72 in"
assert Y_DOOR_F <= D_MAX + 1e-9, f"case + door is {Y_DOOR_F:.4f} in deep, over {D_MAX} in"
assert abs(2 * DOOR_W + CENTRE_GAP + 2 * OUT_REVEAL - W_C) < 1e-9 and abs(X_CASE_R - OUT_REVEAL - X_DR[1]) < 1e-9, "doors, gap and reveals equal the case width"
assert X_DL[0] > FILLER, "the doors leave the filler showing"
assert abs(BOT_RAIL_W + OPEN_LO + MID_RAIL_W + OPEN_UP + TOP_RAIL_W - DOOR_H) < 1e-9, "rails and openings must sum to the door height"
assert OPEN_LO < OPEN_UP and TOP_RAIL_W >= STILE_W and BOT_RAIL_W > TOP_RAIL_W, "shorter panel and heavier rail at the bottom"
# the groove, the Dominos and the hinge cups inside the 3/4 in frame
MM = 1 / 25.4
CUP_IN = (CUP_EDGE_MM + CUP_D_MM / 2) * MM                  # the cup's inner edge, from the hinge edge
MORT_IN = STILE_W - DOM_DEPTH_MM * MM                       # how close a stile mortise comes to the hinge edge
assert MORT_IN - CUP_IN >= 0.125 and STILE_W - GROOVE_D - CUP_IN >= 0.5, "a cup reaches a mortise or the panel groove"   # the cups are also clear of every rail in height, below
assert RAIL_L - 2 * DOM_DEPTH_MM * MM >= 3.0, "the Dominos from a rail's two ends come too close"
assert (DOOR_T - DOM_T_MM * MM) / 2 >= 0.25 and 2 * DOM_DEPTH_MM >= DOM_L_MM, "Domino in the 3/4 in stock"
assert GROOVE_STOP >= GROOVE_D - PANEL_CLR + GROOVE_W / 2, "square panel corners must clear the round groove ends"
for nm, w, cs, grooved in (("top", TOP_RAIL_W, DOM_TOP, 1), ("mid", MID_RAIL_W, DOM_MID, 2), ("bottom", BOT_RAIL_W, DOM_BOT, 1)):
    h = DOM_W_MM * MM / 2
    lo = GROOVE_STOP if grooved == 2 else 0.25
    assert min(cs) - h >= lo and max(cs) + h <= w - GROOVE_STOP, f"{nm} rail: a mortise runs into a groove"
    assert all(b - a - 2 * h >= 0.1875 for a, b in zip(cs, cs[1:])), f"{nm} rail: mortises too close together"
assert abs(OVERLAY * 25.4 - OVERLAY_MM) <= 0.5, f"overlay {OVERLAY * 25.4:.1f} mm is not the hinge's {OVERLAY_MM:g} mm"
assert OUT_REVEAL > 0.0 and OUT_REVEAL < 0.2, f"outside reveal {OUT_REVEAL:.3f}"
assert DOOR_T * 25.4 >= MIN_DOOR_T_MM and DOOR_T * 25.4 - BORE_MM >= 4.0, "door too thin for the cup"
assert BORE_MM <= CUP_DEPTH_MM
assert X_CASE_L > BASEBOARD_T, "the case side must stand clear of the left baseboard"
assert PLINTH_H >= BASEBOARD_H, "the case bottom must pass over the baseboard"
assert PL_X0 > BASEBOARD_T and PL_X1 < G and PL_Y0 > BASEBOARD_T, "the plinth must clear the baseboards and the panel"
assert PL_DEPTH > 6.0
assert 0.0 <= H_I + 2 * RABBET_D - BACK_H <= 0.125 and 0.0 <= W_I + 2 * RABBET_D - BACK_W <= 0.125, "the back must fit its rabbets"
assert FILLER_BLANK >= FILLER + 0.25, "filler blank needs 1/4 in to scribe off"
assert 8.0 <= CAPS <= 10.0, f"cap bay {CAPS:.2f}"
assert SHELF_ADJ_W <= W_I - 0.0625 and SHELF_ADJ_W <= SHELF_SPAN_MAX and SHELF_FIXED_W <= SHELF_SPAN_MAX
assert SHELF_SAG < 0.06, f"shelf sag {SHELF_SAG:.3f}"
ORG_GAP = Y_DOOR_B - (D_C - SHELF_SETBACK)
assert ORG_RAIL_L > RAIL_L + 2 and (DOOR_W - ORG_RAIL_L) / 2 >= PLY - OUT_REVEAL + 0.5, "organizer rails land on the stiles and pass inside the case sides"
ORG_X0 = (DOOR_W - ORG_RAIL_L) / 2
assert ORG_X0 + max(ORG_SCREWS) + 0.07 < STILE_W - GROOVE_D, "an organizer screw would pin the panel"
assert (ORG_PEGS - 1) * ORG_PEG_PITCH <= RAIL_L - 1
assert all(OPENINGS[1][0] + 1 < z < OPENINGS[1][1] - 1 for z in ORG_RAIL_UP), "organizer rails cross the upper panel"
assert ORG_GAP - ORG_PROJ >= 0.25, "organizer fouls the shelf fronts"
for z in RAILS_Z:
    assert all(not (s0 - 0.5 < z < s1 + 0.5) for s0, s1 in SHELVES), "an organizer rail sits on a shelf"
assert THETA_R >= HINGE_OPEN - 1e-9, f"the right door stops at {THETA_R}"
assert STOP_L <= THETA_L - 2.0, f"the left door is free only to {THETA_L}: {HIT_L}"
assert KNOB_WALL >= 0.5 and CASING_CLEAR >= 0.5, "at its stop the left door is too close to the wall or the casing"
assert OPEN_W >= SHELF_ADJ_W, "a shelf must pass between the open doors"
assert PANEL_CLEAR > 0.5, "the door at 110 deg is too close to the white unit's panel"
SW_NEAR_CENTRED = SWITCH_Y - SWITCH_W / 2
SW_CLEAR_CENTRED = SW_NEAR_CENTRED - Y_DOOR_F
SW_CLEAR_EDGE = SWITCH_Y - Y_DOOR_F
assert SW_CLEAR_CENTRED > 0.5 and CASING_Y > Y_DOOR_F
assert len(HINGE_Z) == HINGES and HINGE_Z[0] <= HINGE_END_MAX and DOOR_H - HINGE_Z[-1] <= HINGE_END_MAX
for z in HINGE_Z:
    c = CUP_D_MM * MM / 2 + JOINT_CLEAR
    assert any(a + c <= z <= b - c for a, b in OPENINGS), f"the cup at {z} is in a rail-to-stile joint"
PLATES = [z + REVEAL for z in HINGE_Z]       # up from the case's bottom edge
for pin, (s0, s1) in zip(PIN_USE, SHELVES[1:]):
    u = pin + 0.125                          # the shelf's underside on a 1/4 in pin
    assert pin in PIN_HOLES and abs(u - (s0 - PLINTH_H)) <= 1.0, "pin hole far from the drawn shelf"
    assert all(q <= u - PLATE_CLEAR or q >= u + PLY + PLATE_CLEAR for q in PLATES), f"the shelf on pin {pin} meets a hinge plate"
    assert all(not (u + PLINTH_H - 0.5 < z < u + PLY + PLINTH_H + 0.5) for z in RAILS_Z), "an organizer rail sits on a pinned shelf"
for z in HINGE_Z:
    zf = PLINTH_H + REVEAL + z
    assert all(zf <= s0 - PLATE_CLEAR or zf >= s1 + PLATE_CLEAR for s0, s1 in SHELVES), f"the hinge plate at {zf:.2f} meets a shelf"
    assert all(abs(zf - r) >= ORG_RAIL_W / 2 + CUP_D_MM / 25.4 / 2 + 0.25 for r in RAILS_Z), "an organizer rail meets a hinge cup"
HINGE_GAPS = [b - a for a, b in zip(HINGE_Z, HINGE_Z[1:])]
HINGE_SPAN = HINGE_Z[-1] - HINGE_Z[0]
assert max(HINGE_GAPS) <= 32.0 and HINGE_SPAN >= 2 * DOOR_W, "hinge spacing: top to bottom at least twice the door's width, no gap over 32 in"
assert DOOR_LB / HINGES <= 4.0, "over 4 lb a hinge"
assert DOOR_KG_LOADED <= 6.0, "outside Blum's 2-hinge weight band (one is added for the height)"
assert abs(CUP_D_MM / 25.4 - 1.378) < 0.001

CUTS = [
    ("Side", 2, "¾″ ply", D_C, H_C, "¼″ × ⅜″ rabbet on the back inside edge"),
    ("Top", 1, "¾″ ply", W_I, D_C, "rabbeted on the back inside edge"),
    ("Bottom", 1, "¾″ ply", W_I, D_C, "rabbeted on the back inside edge"),
    ("Fixed shelf", 1, "¾″ ply", SHELF_FIXED_W, SHELF_FIXED_D, f"top at {frac(SHELVES[0][1])} above the floor"),
    ("Adjustable shelf", 4, "¾″ ply", SHELF_ADJ_W, SHELF_ADJ_D, "on ¼″ pins; set back 1¼″ from the front"),
    ("Nailer", 2, "¾″ ply", NAILER_W, W_I, "against the back panel, under the top and over the bottom"),
    ("Filler (scribe strip)", 1, "¾″ ply", FILLER_BLANK, H_C, f"blank {frac(FILLER_BLANK)}, planed to the wall to about {frac(FILLER)}"),
    ("Plinth rail", 2, "¾″ ply", PL_H, W_PL, "⅛″ short so it can be shimmed"),
    ("Plinth cross piece", 3, "¾″ ply", PL_H, CROSS_L, ""),
    ("Back", 1, "¼″ ply", BACK_W, BACK_H, "sits in the rabbets; flush with the sides' back edges"),
    ("Door panel, upper", 2, "¼″ ply", PANEL_W, PANEL_UP, "loose in the grooves"),
    ("Door panel, lower", 2, "¼″ ply", PANEL_W, PANEL_LO, "loose in the grooves"),
    ("Door stile", 4, "¾″ poplar", STILE_W, DOOR_H, "stopped groove on the inside edge; three 35 mm cups in each hinge stile"),
    ("Door top rail", 2, "¾″ poplar", TOP_RAIL_W, RAIL_L, "finished length; 2 Dominos each end"),
    ("Door mid-rail", 2, "¾″ poplar", MID_RAIL_W, RAIL_L, "finished length; grooved both edges; 2 Dominos each end"),
    ("Door bottom rail", 2, "¾″ poplar", BOT_RAIL_W, RAIL_L, "finished length; 3 Dominos each end"),
    ("Organizer rail", 4, "⅜″ hardwood", ORG_RAIL_W, ORG_RAIL_L, f"{ORG_PEGS} pegs each, ¼″ dowel glued in"),
]
BOM = [
    ("¾″ maple-veneer plywood, 4 × 8 sheet", 1, 90.00),
    ("¼″ plywood, 4 × 8 sheet (the back and the four door panels)", 1, 38.00),
    ("4/4 poplar for the door frames, board feet (two 7″ × 8′ boards are 9.3)", 10, 7.00),
    ("Dominos: 6 × 40 for the doors (28), 4 × 20 for the case (about 24)", 52, 0.25),
    ("¼″ dowel and ⅜″ × 1″ hardwood strip for the organizer rails", 1, 10.00),
    ("¾″ iron-on edge banding, 50 ft roll (about 26 ft used)", 1, 14.00),
    ("¼″ shelf pins", 20, 0.35),
    ("#8 × 3″ structural screws (case to studs)", 8, 0.80),
    ("#8 × 1¼″ wood screws (plinth, nailers, filler)", 40, 0.12),
    ("#6 × 1″ pan-head screws (organizer rails)", 8, 0.12),
    ("Knob, about 1¼″", 2, 6.00),
    ("Blum 70T3553 86° opening-angle stops, left door", 2, 2.00),
    ("Self-adhesive felt bumpers", 1, 5.00),
    ("Stain-blocking primer, quart", 1, 17.00),
    ("White paint to match, quart", 1, 28.00),
    ("Glue, sandpaper, rags", 1, 14.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)
assert BOARD_FT * WASTE <= N_BOARDS * BOARD_W * BOARD_L / 144 <= 10.0 and N_DOMINOS == 28 and EDGE_BAND_IN / 12 <= 45, "update the bill of materials"

# the poplar: two stiles side by side in each board, then the rails crosswise in pairs after them
assert 2 * STILE_W + 0.25 <= BOARD_W and 2 * TOP_RAIL_W + 0.25 <= BOARD_W and BOT_RAIL_W <= BOARD_W
assert DOOR_H + 3 * (RAIL_L + 0.25) + 0.5 <= BOARD_L, "a board must hold two stiles and three rows of rails"

EXTRA = """<style>
  .grey{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .ply{fill:#efd9b6;stroke:#4a3320;stroke-width:1.2}
  .fill{fill:#e1bf8c;stroke:#4a3320;stroke-width:1.2}
  .door{fill:#f6f0e2;stroke:#4a3320;stroke-width:1.4}
  .panel{fill:#e6dabd;stroke:#4a3320;stroke-width:1.1}
  .shade{fill:none;stroke:#b7a47c;stroke-width:1.6}
  .knob{fill:#8c8c8c;stroke:#444;stroke-width:1}
  .hole{fill:none;stroke:#7a6a5a;stroke-width:1.3;stroke-dasharray:4 2}
  .dom{fill:#d9b27a;stroke:#6b4a22;stroke-width:1.1;stroke-dasharray:4 2}
  .doorg{fill:none;stroke:#8a6a3a;stroke-width:1.2;stroke-dasharray:5 3}
  .sw{fill:#b03a2e;stroke:#6e1f17;stroke-width:1}
  .case{fill:#ffffff;stroke:#4a3320;stroke-width:1.2}
  .white{fill:#f4f4f4;stroke:#888;stroke-width:1.2}
  .arc{fill:none;stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:6 3}
  .bin{fill:#cfe0f0;stroke:#1f5fa8;stroke-width:1.1}
  .warn{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
  .ok{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#2e7d32}
</style>"""


def draw_door(d, x0, yb, knob_at="left"):
    """One door's front (or back) elevation; knob_at is 'left', 'right' or None. x0 is its left edge, yb its bottom edge in drawing inches (y down)."""
    d.rect(x0, yb - DOOR_H, x0 + DOOR_W, yb, "door")
    a, b = x0 + STILE_W, x0 + DOOR_W - STILE_W
    for lo, hi in OPENINGS:
        d.rect(a, yb - hi, b, yb - lo, "panel")
        d.line(a + 0.18, yb - lo, a + 0.18, yb - hi + 0.18, "shade")      # shadow line, top and left of the recess
        d.line(a + 0.18, yb - hi + 0.18, b, yb - hi + 0.18, "shade")
    for z in (BOT_RAIL_W, *Z_MID, Z_TOP):                                 # the stiles run through: rail shoulders only
        d.line(a, yb - z, b, yb - z, "shade")
    for x in (a, b):
        d.add(f'<line x1="{d.x(x):.1f}" y1="{d.y(yb - DOOR_H):.1f}" x2="{d.x(x):.1f}" y2="{d.y(yb):.1f}" stroke="#4a3320" stroke-width="1.1"/>')
    if knob_at:
        kx = x0 + (KNOB_X if knob_at == "left" else DOOR_W - KNOB_X)
        d.add(f'<circle class="knob" cx="{d.x(kx):.1f}" cy="{d.y(yb - sum(Z_MID) / 2):.1f}" r="{KNOB_D / 2 * d.s:.1f}"/>')


def plan():
    s = 22
    xmax, ymax = 40.0, 29.0
    d = Drawing(int((xmax + 1.5) * s) + 190, int((ymax + 11) * s), 190, 80, s=s)
    d.text(d.w / 2, 26, "Plan: the cabinet, its doors and what they swing past (seen from above)", "h")
    d.text(d.w / 2, 46, "back wall at the top, the room below; doors solid when closed, dashed when open", "n")
    d.rect(-1.0, -1.0, xmax, 0, "grey")
    d.rect(-1.0, 0, 0, ymax, "grey")
    d.text(d.x(-0.5) - 6, d.y(ymax) + 18, "left wall", "n", "start")
    d.rect(0, 0, BASEBOARD_T, ymax, "wood")
    d.rect(0, 0, xmax, BASEBOARD_T, "wood")
    d.rect(*SWITCH, "sw")
    d.rect(CASING[0], CASING[1], CASING[2], ymax, "wood")
    d.text(d.x(-1.0) - 8, d.y(SWITCH_Y), "switch plate,", "n", "end")
    d.text(d.x(-1.0) - 8, d.y(SWITCH_Y) + 14, f"{SWITCH_Y:g}″ out (centre)", "n", "end")
    d.text(d.x(-1.0) - 8, d.y(CASING_Y + 1.5), f"casing from {CASING_Y:g}″ out", "n", "end")
    d.rect(G, 0, G + 12.0, PANEL_FRONT_Y, "white")
    d.text(d.x(G + 6.0), d.y(PANEL_FRONT_Y / 2), "white unit", "n")
    d.text(d.x(G + 6.0), d.y(PANEL_FRONT_Y / 2) + 14, f"panel front {PANEL_FRONT_Y:g}″ out", "n")
    d.rect(SIDE_L[0], 0, SIDE_L[1], D_C, "ply")
    d.rect(SIDE_R[0], 0, SIDE_R[1], D_C, "ply")
    d.rect(SIDE_L[1], 0, SIDE_R[0], BACK_T, "ply")
    d.rect(0, D_C - PLY, FILLER, D_C, "fill")
    d.text(d.x(SIDE_L[1] + 1.0), d.y(3.0), "case interior (shelves)", "n", "start")
    d.leader(d.x(FILLER / 2), d.y(D_C - PLY / 2), d.x(SIDE_L[1] + 1.0), d.y(D_C - 2.4), f"filler, {frac(FILLER)} showing")
    pm = (Y_DOOR_B + Y_DOOR_F) / 2
    for side, (x0, x1) in (("L", X_DL), ("R", X_DR)):
        d.rect(x0 + STILE_W - GROOVE_D + PANEL_CLR, pm - PANEL_T / 2, x1 - STILE_W + GROOVE_D - PANEL_CLR, pm + PANEL_T / 2, "panel")
        d.rect(x0, Y_DOOR_B, x0 + STILE_W, Y_DOOR_F, "door")
        d.rect(x1 - STILE_W, Y_DOOR_B, x1, Y_DOOR_F, "door")
        d.poly(knob(side, 0.0), "knob")
        last = STOP_L if side == "L" else HINGE_OPEN
        for a in (45.0, last) if side == "L" else (45.0, 90.0, last):
            d.poly(slab(side, a), "doorg")
            d.poly(knob(side, a), "doorg")
            (tx, ty), = place(side, a, [(DOOR_W + 1.0, DOOR_T / 2)])
            d.text(d.x(tx), d.y(ty) + 4, f"{a:.0f}°", "n")
        (ax, ay), (bx, by) = place(side, 0.0, [(DOOR_W, 0)])[0], place(side, last, [(DOOR_W, 0)])[0]
        d.add(f'<path class="arc" d="M{d.x(ax):.1f},{d.y(ay):.1f} A{DOOR_W * s:.1f},{DOOR_W * s:.1f} 0 0 {1 if side == "L" else 0} {d.x(bx):.1f},{d.y(by):.1f}"/>')
    xm = d.x((X_DL[1] + X_DR[0]) / 2)
    d.text(xm, d.y(26.0), f"left door: held at {STOP_L:.0f}° (its knob would meet the wall at {THETA_L:.0f}°)", "warn")
    d.text(xm, d.y(26.0) + 17, f"right door: opens the full {HINGE_OPEN:.0f}°, clear of the panel", "ok")
    d.dim_h(*X_DL, d.y(Y_DOOR_F + 2.0), f"{frac(DOOR_W)}", d.y(Y_DOOR_F), below=True)
    d.dim_h(*X_DR, d.y(Y_DOOR_F + 2.0), f"{frac(DOOR_W)}", d.y(Y_DOOR_F), below=True)
    d.dim_v(0, Y_DOOR_F, d.x(xmax - 0.4), f"{frac(Y_DOOR_F)} to the door fronts (limit {D_MAX:g}″)", d.x(X_DR[1]), left=True)
    d.dim_h(0, G, d.y(ymax + 2.6), f"gap {G:g}″ at the back: filler {frac(FILLER)} + case {frac(W_C)} + ⅛″", d.y(ymax))
    d.text(d.w / 2, d.h - 62, f"Door fronts to the switch plate: {SW_CLEAR_CENTRED:.2f}″ if the plate is centred on 14″, {SW_CLEAR_EDGE:.2f}″ if 14″ is its near edge.", "n")
    d.text(d.w / 2, d.h - 44, f"At {STOP_L:.0f}° the left knob is {KNOB_WALL:.2f}″ off the wall. At {HINGE_OPEN:.0f}° the right door clears the panel by {PANEL_CLEAR:.2f}″ and covers the first {OVER_110:.1f}″ of the white unit; at 90°, {OVER_90:.2f}″.", "n")
    d.text(d.w / 2, d.h - 26, f"The doors sweep out to {REACH:.1f}″ from the back wall, knobs included. The pivot points and the knobs' size are (est.).", "n")
    d.save(os.path.join(OUT, "closet-cabinet-plan.svg"), "Plan of the closet alcove cabinet with the doors' swing", EXTRA)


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
            draw_door(d, X_DL[0], V(PLINTH_H + REVEAL), "right")
            draw_door(d, X_DR[0], V(PLINTH_H + REVEAL), "left")
            d.dim_v(V(H_TOTAL), V(PLINTH_H), d.x(-3.0), f"case {frac(H_C)}", d.x(0))
            d.dim_v(V(PLINTH_H), V(0), d.x(-3.0), f"plinth {frac(PLINTH_H)}", d.x(0))
            d.dim_v(V(PLINTH_H + REVEAL + DOOR_H), V(PLINTH_H + REVEAL), d.x(G + 2.0), f"doors {frac(DOOR_H)}", d.x(X_DR[1]), left=False)
            for x0, x1 in (X_DL, X_DR):
                d.dim_h(x0, x1, d.y(V(0)) + 24, f"{frac(DOOR_W)}", d.y(V(PLINTH_H)), below=True)
            d.dim_h(0, G, d.y(V(0)) + 54, f"{frac(G)} gap: filler {frac(FILLER)} + case {frac(W_C)} + ⅛″ to the panel", d.y(V(PLINTH_H)), below=True)
        else:
            d.rect(SIDE_L[1] + ox, V(PLINTH_H + PLY), SIDE_R[0] + ox, V(PLINTH_H), "ply")
            d.rect(SIDE_L[1] + ox, V(H_TOTAL), SIDE_R[0] + ox, V(H_TOTAL - PLY), "ply")
            for i, (a, b) in enumerate(SHELVES):
                w0 = 0 if i == 0 else SHELF_W_CLR
                d.rect(SIDE_L[1] + ox + w0, V(b), SIDE_R[0] + ox - w0, V(a), "ply")
            names = ["bags / backpacks", "bin bay (bins added later)", "folded clothes", "folded clothes", "folded clothes", "caps"]
            z = PLINTH_H + PLY
            cx = (SIDE_L[1] + SIDE_R[0]) / 2 + ox
            for (nm, h), lab in zip(BAYS, names):
                zl = z + h - 1.0 if nm == "bins" else z + h / 2 - (1.4 if nm.startswith("clothes") else 0)
                d.text(d.x(cx), d.y(V(zl)) + 4, f"{lab}  ({frac(h)})", "n")
                z += h + PLY
            z0 = PLINTH_H + PLY + BAGS + PLY       # the bins are not in the cut list: outlines only, to show the largest size that fits
            for j in range(2):
                bx = SIDE_L[1] + 0.3 + j * (BIN["w"] + 0.6)
                x0, x1, zt = bx + ox, bx + BIN["w"] + ox, z0 + BIN["h"]
                for (ax, az, bx2, bz) in ((x0, z0, x1, z0), (x1, z0, x1, zt), (x1, zt, x0, zt), (x0, zt, x0, z0)):
                    d.line(ax, V(az), bx2, V(bz), "hid")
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
    d.rect(BACK_T, V(H_TOTAL - PLY), BACK_T + PLY, V(H_TOTAL - PLY - NAILER_W), "wood")
    d.rect(BACK_T, V(PLINTH_H + PLY + NAILER_W), BACK_T + PLY, V(PLINTH_H + PLY), "wood")
    zb, pm = PLINTH_H + REVEAL, (Y_DOOR_B + Y_DOOR_F) / 2
    for lo, hi in OPENINGS:
        d.rect(pm - PANEL_T / 2, V(zb + hi + GROOVE_D - PANEL_CLR), pm + PANEL_T / 2, V(zb + lo - GROOVE_D + PANEL_CLR), "panel")
    for lo, hi in ((0, BOT_RAIL_W), Z_MID, (Z_TOP, DOOR_H)):
        d.rect(Y_DOOR_B, V(zb + hi), Y_DOOR_F, V(zb + lo), "door")
    for z in RAILS_Z:
        d.rect(Y_DOOR_B - ORG_RAIL_T, V(z + ORG_RAIL_W / 2), Y_DOOR_B, V(z - ORG_RAIL_W / 2), "wood")
        d.rect(Y_DOOR_B - ORG_PROJ, V(z + 0.125), Y_DOOR_B - ORG_RAIL_T, V(z - 0.125), "pull")
    for z in HINGE_Z:
        zz = PLINTH_H + REVEAL + z
        d.rect(D_C - PLATE_Y - 0.15, V(zz + 0.45), D_C - PLATE_Y + 0.15, V(zz - 0.45), "pull")
    top = d.y(V(H_TOTAL))
    d.dim_h(0, D_C, top - 50, f"case {frac(D_C)}", top - 2)
    d.dim_h(D_C, Y_DOOR_F, top - 26, f"{frac(Y_DOOR_F - D_C)}", top - 2)
    d.dim_h(0, Y_DOOR_F, top - 76, f"{frac(Y_DOOR_F)} overall: case + 1/16″ + ¾″ door", top - 2)
    d.dim_v(V(PLINTH_H), V(0), d.x(Y_DOOR_F) + 58, f"plinth {frac(PLINTH_H)}", d.x(PL_Y1))
    d.dim_v(V(H_TOTAL), V(PLINTH_H), d.x(Y_DOOR_F) + 58, f"case {frac(H_C)} (top at 72″)", d.x(Y_DOOR_F))
    tx = d.x(Y_DOOR_F) + 96
    d.text(tx, d.y(V(RAILS_Z[0])) + 4, f"organizer {frac(ORG_PROJ)} behind the frame;", "n", "start")
    d.text(tx, d.y(V(RAILS_Z[0])) + 18, f"{frac(ORG_GAP - ORG_PROJ)} clear of the shelf fronts", "n", "start")
    d.text(tx, d.y(V(zb + sum(Z_MID) / 2)) + 4, "door mid-rail; ¼″ panels above and below", "n", "start")
    d.text(tx, d.y(V(SHELVES[0][1] + 2)), "fixed shelf, full depth", "n", "start")
    d.text(tx, d.y(V(SHELVES[1][1] + 2)), f"adjustable shelves {frac(SHELF_ADJ_D)} deep,", "n", "start")
    d.text(tx, d.y(V(SHELVES[1][1] + 2)) + 14, "set back 1¼″ from the front", "n", "start")
    d.text(d.x(0.9), d.y(V(H_TOTAL - PLY - NAILER_W - 4.0)), "back ¼″, in rabbets", "n", "start")
    d.text(d.x(BACK_T + PLY) + 6, d.y(V(H_TOTAL - PLY - 1.5)), "top nailer", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)), "small dark marks near the front:", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)) + 14, f"hinge plates, screw line {PLATE_SETBACK_MM:g} mm", "n", "start")
    d.text(tx, d.y(V(PLINTH_H + 3.0)) + 28, f"({frac(PLATE_Y)}) from the front edge (est.)", "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-section.svg"), "Side section of the closet alcove cabinet", EXTRA)


def hinge():
    s = 6.0
    d = Drawing(1060, int(DOOR_H * s) + 150, 60, 76, s=s)
    d.text(d.w / 2, 24, "Hinge boring: the right door from the back, hinge edge at the left; the left door is its mirror image", "h")
    draw_door(d, 0, DOOR_H, None)
    for z in ORG_RAIL_UP:
        d.rect(ORG_X0, DOOR_H - z - ORG_RAIL_W / 2, ORG_X0 + ORG_RAIL_L, DOOR_H - z + ORG_RAIL_W / 2, "wood")
        d.text(d.x(DOOR_W) + 44, d.y(DOOR_H - z) + 4, f"organizer rail centre {frac(z)} up", "n", "start")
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
    bx, by = d.x(DOOR_W) + 290, 110
    s2 = 14.0
    def X(v): return bx + v * s2
    def Y(v): return by + v * s2
    d.add(f'<rect class="door" x="{X(0):.1f}" y="{Y(0):.1f}" width="{DOOR_T * s2 * 2.2:.1f}" height="{STILE_W * s2:.1f}"/>')
    d.add(f'<rect x="{X(0):.1f}" y="{Y(cx - inch / 2):.1f}" width="{BORE_MM / 25.4 * s2 * 2.2:.1f}" height="{inch * s2:.1f}" fill="#fff" stroke="#7a6a5a"/>')
    d.text(bx, Y(-0.7), "35 mm cup bore, section through the hinge stile", "n", "start")
    d.text(bx, Y(4.9), f"{mm(CUP_D_MM)} × {mm(BORE_MM)} deep, bored from the back face (est.)", "n", "start")
    d.text(bx, Y(5.8), f"leaves {DOOR_T - BORE_MM / 25.4:.2f}″ of the ¾″ stile; Blum's minimum door is 16 mm (⅝″)", "n", "start")
    d.text(bx, Y(6.7), f"edge of the hole to the door edge: {mm(TAB_MM)} (Blum allows 3 to 6 mm) (est.)", "n", "start")
    d.text(bx, Y(8.1), f"Plates: 0 mm cruciform plate, screw line {mm(PLATE_SETBACK_MM)}", "n", "start")
    d.text(bx, Y(9.0), "back from the case's front edge, level with its cup (est.), on both sides.", "n", "start")
    d.text(bx, Y(10.4), "Plate heights up both case sides, from the case's bottom edge", "n", "start")
    d.text(bx, Y(11.3), f"({frac(PLINTH_H)} above the floor); the doors sit ⅛″ higher:", "n", "start")
    for i, z in enumerate(HINGE_Z):
        d.text(bx, Y(12.4 + i * 0.95), f"hinge {i + 1}: {frac(z + REVEAL)}", "n", "start")
    d.text(bx, Y(16.8), f"The cup stops {MORT_IN - CUP_IN:.2f}″ short of the Domino mortises and {STILE_W - GROOVE_D - CUP_IN:.2f}″ short", "n", "start")
    d.text(bx, Y(17.7), "of the panel groove, and no cup is beside a rail joint.", "n", "start")
    d.text(bx, Y(19.2), "Every hinge figure here is (est.) until read from her hinge sheet.", "warn", "start")
    d.save(os.path.join(OUT, "closet-cabinet-hinge.svg"), "Hinge boring detail for the closet alcove cabinet doors", EXTRA)


def door():
    s = 9.0
    d = Drawing(1000, int(DOOR_H * s) + 170, 150, 90, s=s)
    d.text(d.w / 2, 24, "The doors from the front: each a ¾″ poplar frame with two ¼″ plywood panels", "h")
    xr = DOOR_W + CENTRE_GAP
    draw_door(d, 0, DOOR_H, "right")
    draw_door(d, xr, DOOR_H, "left")
    top, bot = d.y(0), d.y(DOOR_H)
    for x0 in (0, xr):
        d.dim_h(x0, x0 + DOOR_W, top - 36, frac(DOOR_W), top - 2)
        d.dim_h(x0 + STILE_W, x0 + DOOR_W - STILE_W, top - 12, f"{frac(RAIL_L)}", top - 2)
    d.dim_h_small(0, STILE_W, bot + 22, f"stiles {frac(STILE_W)}", bot + 2)
    d.text(d.x(xr) + 10, bot + 26, f"{frac(CENTRE_GAP)} between the doors", "n", "start")
    d.dim_v(0, DOOR_H, d.x(0) - 76, frac(DOOR_H), d.x(0) - 2)
    marks = [(0, BOT_RAIL_W), OPENINGS[0], Z_MID, OPENINGS[1], (Z_TOP, DOOR_H)]
    for lo, hi in marks:
        d.dim_v_text(DOOR_H - hi, DOOR_H - lo, d.x(0) - 16, frac(hi - lo), d.x(0) - 2, side="left")
    for (lo, hi), h in zip(OPENINGS, (PANEL_LO, PANEL_UP)):
        for x0, lines in ((0, ("panel", f"{frac(PANEL_W)} ×", frac(h))), (xr, ("opening", f"{frac(RAIL_L)} ×", frac(hi - lo)))):
            for i, line in enumerate(lines):
                d.text(d.x(x0 + DOOR_W / 2), d.y(DOOR_H - (lo + hi) / 2) - 10 + 15 * i, line, "n")
    for z in HINGE_Z:
        for cx in (CUP_EDGE_MM * MM, xr + DOOR_W - CUP_EDGE_MM * MM):
            d.add(f'<circle class="hole" cx="{d.x(cx):.1f}" cy="{d.y(DOOR_H - z):.1f}" r="{CUP_D_MM * MM / 2 * s:.1f}"/>')
        d.leader(d.x(cx) + 7, d.y(DOOR_H - z), d.x(xr + DOOR_W) + 22, d.y(DOOR_H - z), f"cups {frac(z)} up")
    d.text(d.x(xr), bot + 44, "Dashed circles: hinge cups, bored from the back. All heights from the doors' bottom edge.", "n")
    d.text(d.x(xr), bot + 60, f"Knobs: {frac(KNOB_X)} in from each free edge, {frac(sum(Z_MID) / 2)} up.", "n")

    def detail(ox, oy, k):
        e = Drawing(0, 0, ox, oy, s=k)
        e.p = d.p
        return e
    # bottom rail joint, seen from the front, at a left-hand stile
    h, g = 7.4, detail(580, 116, 30.0)
    dep = DOM_DEPTH_MM * MM
    d.text(580, 98, "Bottom rail joint, from the front (dashed = inside the wood)", "t", "start")
    ry = h - BOT_RAIL_W
    g.rect(STILE_W, 0, STILE_W + 3.6, ry, "panel")
    g.rect(0, 0, STILE_W, h, "door")
    g.rect(STILE_W, ry, STILE_W + 3.6, h, "door")
    g.line(STILE_W - GROOVE_D, 0, STILE_W - GROOVE_D, ry + GROOVE_STOP, "hid")
    g.line(STILE_W - GROOVE_D, ry + GROOVE_STOP, STILE_W, ry + GROOVE_STOP, "hid")
    g.line(STILE_W, ry + GROOVE_D, STILE_W + 3.6, ry + GROOVE_D, "hid")
    for c in DOM_BOT:
        w = DOM_W_MM * MM / 2
        g.rect(STILE_W - dep, h - c - w, STILE_W + dep, h - c + w, "dom")
    tx = g.x(STILE_W + 3.6) + 10
    d.text(tx, g.y(ry / 2) + 4, "panel", "n", "start")
    d.text(tx, g.y(ry + GROOVE_D) + 2, f"rail groove {frac(GROOVE_D)} deep,", "n", "start")
    d.text(tx, g.y(ry + GROOVE_D) + 16, "runs out at the ends", "n", "start")
    d.text(tx, g.y(h - DOM_BOT[1]) + 4, "6 × 40 Dominos,", "n", "start")
    d.text(tx, g.y(h - DOM_BOT[1]) + 18, "20 mm into each side", "n", "start")
    y = g.y(h) + 20
    for line in (f"Stile groove stops {frac(GROOVE_STOP)} past the rail's edge, so the Dominos sit in solid wood.",
                 "Domino centres, bottom rail: " + ", ".join(frac(c) for c in DOM_BOT) + " up from the door's bottom;",
                 "mid-rail: " + ", ".join(frac(c) for c in DOM_MID) + " up from its lower edge;",
                 "top rail: " + ", ".join(frac(c) for c in DOM_TOP) + " down from the door's top."):
        d.text(580, y, line, "n", "start")
        y += 15
    # section across the hinge stile at a cup
    y += 26
    d.text(580, y, "Section across a hinge stile at a cup (back face at the top)", "t", "start")
    g = detail(580, y + 14, 60.0)
    g.rect(STILE_W - GROOVE_D + PANEL_CLR, 0.25, 5.0, 0.5, "panel")
    g.poly([(0, 0), (STILE_W, 0), (STILE_W, 0.25), (STILE_W - GROOVE_D, 0.25), (STILE_W - GROOVE_D, 0.5), (STILE_W, 0.5), (STILE_W, DOOR_T), (0, DOOR_T)], "door")
    g.rect(STILE_W - GROOVE_D, 0.25, STILE_W, 0.5, "case")
    g.rect(STILE_W - GROOVE_D + PANEL_CLR, 0.25, STILE_W, 0.5, "panel")
    g.rect(TAB_MM * MM, 0, CUP_IN, BORE_MM * MM, "case")
    d.text(g.x(CUP_EDGE_MM * MM), g.y(0.28), "cup", "n")
    d.text(g.x(4.0), g.y(0.5) + 16, "¼″ panel", "n")
    by = g.y(DOOR_T)
    g.dim_h_small(TAB_MM * MM, CUP_IN, by + 18, "", by + 2)
    d.text(g.x(CUP_IN) + 20, by + 22, f"cup {TAB_MM:g} to {TAB_MM + CUP_D_MM:g} mm from the hinge edge", "n", "start")
    for line in (f"Groove {frac(GROOVE_W)} wide × {frac(GROOVE_D)} deep, centred; the panel stops {frac(PANEL_CLR)} short of its bottom.",
                 f"The cup clears the groove by {STILE_W - GROOVE_D - CUP_IN:.2f}″ and the Domino mortises by {MORT_IN - CUP_IN:.2f}″."):
        by += 18
        d.text(580, by + 24, line, "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-door.svg"), "Elevation and joint details of the closet alcove cabinet doors", EXTRA)


def cuts():
    s = 4.0
    d = Drawing(int(2 * 52 * s) + 60, int(96 * s) + 220, 40, 60, s=s)
    d.text(d.w / 2, 24, "Plywood cut layout (grain long, kerf ⅛″)", "h")
    k = 0.125
    # one 4 x 8 sheet, after an opticutter.com layout (kerf 1/8), re-placed by hand for the current sizes: X runs along the 96 in grain, Y across the 48 in
    def pc(nm, X, Y, L, Wd):
        return (nm, Y, X, Wd, L)          # drawn with the 96 in vertical
    PH = PL_H
    XC = W_I + k                          # second column starts here
    SH = SHELF_ADJ_D + k
    sheets = [
        ("¾″ sheet (case, filler, plinth)", 0, [
            pc("side", 0.0, 0.0, H_C, D_C),
            pc("plinth rail", H_C + k, 0.0, W_PL, PH), pc("plinth rail", H_C + k, PH + k, W_PL, PH),
            pc("top", 0.0, D_C + k, W_I, D_C), pc("side", XC, D_C + k, H_C, D_C),
            pc("nailer", 0.0, 2 * D_C + 2 * k, W_I, NAILER_W),
            pc("bottom", 0.0, 2 * D_C + NAILER_W + 3 * k, W_I, D_C),
            pc("fixed", 0.0, 3 * D_C + NAILER_W + 4 * k, SHELF_FIXED_W, SHELF_FIXED_D),
            pc("filler", XC, 2 * D_C + 2 * k, H_C, FILLER_BLANK),
            pc("shelf", XC, 2 * D_C + FILLER_BLANK + 3 * k, SHELF_ADJ_W, SHELF_ADJ_D),
            pc("shelf", XC + SHELF_ADJ_W + k, 2 * D_C + FILLER_BLANK + 3 * k, SHELF_ADJ_W, SHELF_ADJ_D),
            pc("shelf", XC, 2 * D_C + FILLER_BLANK + 3 * k + SH, SHELF_ADJ_W, SHELF_ADJ_D),
            pc("shelf", XC + SHELF_ADJ_W + k, 2 * D_C + FILLER_BLANK + 3 * k + SH, SHELF_ADJ_W, SHELF_ADJ_D),
            pc("nailer", XC, 2 * D_C + FILLER_BLANK + 3 * k + 2 * SH, W_I, NAILER_W)] +
            [pc("cross", XC + 2 * (SHELF_ADJ_W + k) + i * (CROSS_L + k), 2 * D_C + FILLER_BLANK + 3 * k, CROSS_L, PH) for i in range(3)]),
        ("¼″ sheet", 1, [
            ("back", 0.0, 0.0, BACK_W, BACK_H),
            *[(nm, BACK_W + k + i * (PANEL_W + k), y, PANEL_W, h) for i in range(2)
              for nm, y, h in (("upper", 0.0, PANEL_UP), ("lower", PANEL_UP + k, PANEL_LO))]]),
    ]
    used = {}
    for title, idx, pcs in sheets:
        ox = idx * 52
        d.add(f'<rect class="case" x="{d.x(ox):.1f}" y="{d.y(0):.1f}" width="{48 * s:.1f}" height="{96 * s:.1f}"/>')
        d.text(d.x(ox + 24), d.y(0) - 8, title, "t")
        for i, (nm, x, y, w, h) in enumerate(pcs):
            used[title] = max(used.get(title, 0.0), x + w)
            assert x + w <= 48.0 + 1e-6 and y + h <= 96.0 + 1e-6, f"{nm} off the sheet"
            for nm2, x2, y2_, w2, h2 in pcs[:i]:
                assert x + w <= x2 + 1e-9 or x2 + w2 <= x + 1e-9 or y + h <= y2_ + 1e-9 or y2_ + h2 <= y + 1e-9, f"{nm} overlaps {nm2} on {title}"
            d.add(f'<rect class="ply" x="{d.x(ox + x):.1f}" y="{d.y(y):.1f}" width="{w * s:.1f}" height="{h * s:.1f}"/>')
            if w * s >= 34 and h * s >= 36:
                d.text(d.x(ox + x + w / 2), d.y(y + h / 2), nm, "n")
        seen = {}
        for nm, x, y, w, h in pcs:
            seen.setdefault(nm, [w, h, 0])[2] += 1
        for j, (nm, (w, h, c)) in enumerate(seen.items()):
            d.text(d.x(ox), d.y(96) + 18 + 14 * j, f"{nm} ×{c}: {frac(w)} × {frac(h)}", "n", "start")
    d.save(os.path.join(OUT, "closet-cabinet-cuts.svg"), "Cut layout for the closet alcove cabinet", EXTRA)
    for title, u in used.items():
        print(f"{title}: {48.0 - u:.3f} in spare across the 48 in")


def csvs():
    """OptiCutter imports: length runs along the grain. The doors' frames are hardwood and are not here; their panels are on the 1/4 in sheet."""
    three_q = [("Side", 2, H_C, D_C), ("Top", 1, W_I, D_C), ("Bottom", 1, W_I, D_C),
               ("Fixed shelf", 1, SHELF_FIXED_W, SHELF_FIXED_D), ("Adjustable shelf", 4, SHELF_ADJ_W, SHELF_ADJ_D),
               ("Nailer", 2, W_I, NAILER_W), ("Filler (scribe to wall)", 1, H_C, FILLER_BLANK),
               ("Plinth rail", 2, W_PL, PL_H), ("Plinth cross piece", 3, CROSS_L, PL_H)]
    write_csv(os.path.join(OUT, "closet-cabinet-opticutter-three-quarter-ply.csv"), "Closet cabinet 3/4 ply", "3/4 in maple plywood", 1, three_q)
    write_csv(os.path.join(OUT, "closet-cabinet-opticutter-quarter-ply.csv"), "Closet cabinet 1/4 ply", "1/4 in plywood", 1,
              [("Back", 1, BACK_H, BACK_W), ("Door panel upper", 2, PANEL_UP, PANEL_W), ("Door panel lower", 2, PANEL_LO, PANEL_W)])


def report():
    print(f"Gap {G:g}: filler {FILLER:.3f} + case {W_C:.3f} + {GAP_R} to the panel; case x {X_CASE_L:.3f}..{X_CASE_R}")
    print(f"Case outside {W_C:.3f} wide x {D_C} deep x {H_C} tall; inside {W_I:.3f} x {D_C - BACK_T:.3f} x {H_I:.2f}")
    print(f"Hinge: cup {mm(CUP_D_MM)}, centre {mm(CUP_EDGE_MM)} from the door edge, bore {mm(BORE_MM)} deep, overlay {mm(OVERLAY_MM)}, plate line {mm(PLATE_SETBACK_MM)}")
    print(f"Doors {DOOR_W} x {DOOR_H} each; left {X_DL[0]:.3f}..{X_DL[1]:.3f}, right {X_DR[0]:.3f}..{X_DR[1]:.3f}; outside reveal {OUT_REVEAL:.3f}; overlay {OVERLAY:.3f} in = {OVERLAY * 25.4:.1f} mm")
    print(f"   stiles {STILE_W}, rails top {TOP_RAIL_W} mid {MID_RAIL_W} bottom {BOT_RAIL_W}, all {RAIL_L} long; openings {RAIL_L} x {OPEN_LO} and {OPEN_UP}; mid-rail {Z_MID[0]}..{Z_MID[1]} up")
    print(f"   panels {PANEL_W} x {PANEL_LO} and {PANEL_UP}; {N_DOMINOS} Dominos; cup clears the mortises by {MORT_IN - CUP_IN:.3f} and the groove by {STILE_W - GROOVE_D - CUP_IN:.3f}")
    print(f"Depth: case {D_C} + {DOOR_GAP:.4f} + door {DOOR_T} = {Y_DOOR_F:.4f} (limit {D_MAX})")
    print(f"Switch: plate centred on {SWITCH_Y}: near edge {SW_NEAR_CENTRED:.3f}, clearance to the door front {SW_CLEAR_CENTRED:.3f}; if 14 is the near edge: {SW_CLEAR_EDGE:.3f}")
    print(f"Left door: free to {THETA_L:.1f} deg, then {HIT_L} (without a knob {THETA_L_BARE:.1f}); held at {STOP_L:g}: knob {KNOB_WALL:.3f} off the wall, door face {CASING_CLEAR:.3f} clear of the casing")
    print(f"Right door: free to {THETA_R:.1f} deg (hinge {HINGE_OPEN:g}); at {HINGE_OPEN:g} its lowest corner is {PANEL_CLEAR:.3f} in front of the panel's front")
    print(f"   stands {OVER_90:.2f} in front of the white unit at 90 deg, {OVER_110:.2f} at {HINGE_OPEN:g}; the doors sweep out to {REACH:.2f} from the back wall, knobs included; {OPEN_W:.2f} clear between the open doors")
    print(f"Plinth {W_PL:.3f} wide x {PL_DEPTH:.3f} deep, x {PL_X0:.3f}..{PL_X1:.3f}, y {PL_Y0:.3f}..{PL_Y1:.3f}")
    print("Bays and shelf tops above the floor:")
    z = PLINTH_H + PLY
    for (nm, h), sh in zip(BAYS, SHELVES + [None]):
        print(f"   {nm:10s} {h:6.2f}  bay floor {z:6.2f}" + (f"  shelf {sh[0]:.2f}..{sh[1]:.2f}" if sh else ""))
        z += h + PLY
    print(f"Organizer rails at {RAILS_Z[0]:.2f} and {RAILS_Z[1]:.2f}; projection {ORG_PROJ}; gap {ORG_GAP:.4f}; clear {ORG_GAP - ORG_PROJ:.4f}")
    print(f"Shelves: adjustable {SHELF_ADJ_W:.3f} x {SHELF_ADJ_D:.3f}, fixed {SHELF_FIXED_W:.3f} x {SHELF_FIXED_D:.3f}; sag at {SHELF_LB:g} lb {SHELF_SAG:.3f} in")
    print(f"Hinges {HINGES} a door at {', '.join(f'{z:.3f}' for z in HINGE_Z)} (from the door bottom), {', '.join(f'{g:g}' for g in HINGE_GAPS)} apart; plates on the case at {', '.join(f'{z:.3f}' for z in PLATES)} above the case bottom")
    print(f"Each door {DOOR_LB:.1f} lb (frame {FRAME_LB:.1f}, panels {PANELS_LB:.1f}) = {DOOR_KG:.1f} kg, {DOOR_KG_LOADED:.1f} kg with {DOOR_LOAD_LB:g} lb on it ({DOOR_LB / HINGES:.1f} lb a hinge)")
    print(f"Weights (est.): case {CASE_LB:.0f} lb, loaded {LOADED_LB:.0f} lb; unanchored a {TIP_FORCE_60:.1f} lb pull at 60 in tips it, {TIP_FORCE_60_OPEN:.1f} lb with both doors open at 90 deg")
    print(f"Plywood 3/4 area {PLY_AREA:.0f} sq in = {PLY_AREA / 144:.1f} sq ft; edge banding {EDGE_BAND_IN:.0f} in = {EDGE_BAND_IN / 12:.0f} ft")
    print(f"Door frames hardwood {HW_AREA:.0f} sq in = {BOARD_FT:.2f} board feet, {BOARD_FT * WASTE:.1f} with 15% waste")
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
    door()
    hinge()
    cuts()
    csvs()
    report()


if __name__ == "__main__":
    main()
