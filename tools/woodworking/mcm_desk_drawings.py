#!/usr/bin/env python3
"""SVG drawings for the mid-century modern desk study (furniture plan).

Usage: python3 tools/woodworking/mcm_desk_drawings.py
Writes public/static/woodworking/mcm-desk-{plan,front,end,leg,joinery,edge,organizer}.svg
and prints the numbers, the cut list, board feet and the 60 / 66 / 72 inch
variants. Geometry is in inches (Domino sizes in mm); edit the constants and
re-run. Reuses the Drawing helper from modern_craftsman_drawings.py. The page
tables are written by hand, so update them from what this script prints.

A writing desk for a laptop, an external monitor, a keyboard and mouse and a
clamp-on boom microphone. The top is underbevelled on the front and the two
ends only; the back edge stays square with a flat underside (the clamp zone).
Legs are plumb, square at the top and tapered on their two inside faces; the
aprons are set back from the leg faces and stop short of the leg tops, so the
top rests on the legs and two cross rails with a shadow line above the aprons.

On the top, at the back, sit two loose organizer units (a pair of small drawers
under an open slot, the unit's top a shelf), one each side of the monitor. They
are not fixed to the top. mcm_desk_pedestal_drawings.py imports this file for
the knee room, so the rolling pedestal is checked against this desk.

Coordinates: x along the length from the centre, y from the front edge to the
back edge, z up from the floor.
"""
import math
import os
import sys
from types import SimpleNamespace
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

MM = 1 / 25.4


def frac(v):
    """Like the shared frac, but with a space between whole and fraction (15 7/16″)."""
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s


# ---- chosen design values ------------------------------------------------------------
LENGTH = 66.0                    # top length (chosen); 60 and 72 are checked as variants
VARIANTS = (60.0, 66.0, 72.0)
TOP_W = 29.0                     # top depth, front to back (chosen)
H = 29.0                         # floor to top surface (chosen; fit to her elbow height)
TOP_T = 0.875                    # top thickness, from 5/4 (chosen)
EDGE_T = 0.5                     # thickness left at the front and end edges (chosen)
BEV_W = 1.25                     # underbevel width, front and ends only (chosen)
OVER_END = 4.0                   # top past the legs' outside faces at each end (chosen)
OVER_FRONT = 2.0                 # top past the front legs' faces (chosen)
OVER_BACK = 4.0                  # top past the back legs' faces: the clamp zone (chosen)
LEG = 1.75                       # leg, square at the top, from 8/4 (chosen)
FOOT = 1.125                     # leg at the floor (chosen)
SETBACK = 0.1875                 # apron face behind the leg face (chosen)
REVEAL = 0.25                    # apron top edge below the leg top: the shadow line (chosen)
FA_T, FA_H = 1.0, 2.75           # front apron: shallow for knees, thick for stiffness (chosen)
BA_T, BA_H = 0.75, 4.5           # back apron: deep, it does most of the lengthwise bracing (chosen)
EA_T, EA_H = 0.75, 3.5           # end aprons (chosen)
TAPER_GAP = 0.5                  # taper starts this far below the deepest apron (chosen)
RAIL_T, RAIL_H, RAIL_N = 0.75, 2.0, 2   # cross rails, top edge level with the leg tops (chosen)
DOM_T, DOM_W, DOM_L = 8, 22, 40  # Domino, mm (maker's nominal size)
DOM_LEG = 20                     # apron Domino plunge into the leg, mm (chosen)
FA_DOM = (2, 1.375)              # front apron: Dominos per end, centre spacing (chosen)
EA_DOM = (2, 1.75)               # end aprons
BA_DOM = (3, 1.25)               # back apron
RAIL_DOM_APRON = 12              # rail Domino plunge into the apron's face, mm (chosen)
MT_T, MT_L, MT_DEPTH = 0.3125, 0.875, 0.9375   # hand-cut alternative: tenon thickness, length, mortise depth
# clamp zone and cables
CLAMP_REACH = 3.5                # how far a desk clamp reaches in from the edge (est.)
CLAMP_MIN_T, CLAMP_MAX_T = 0.5, 2.0   # top thickness most desk clamps accept (est.)
PAD = (0.125, 3.0, 3.0)          # loose hardwood wear pad under a clamp: thickness, width, depth (chosen)
NOTCH_W, NOTCH_D = 3.0, 1.0      # cable notches in the back apron's top edge (chosen)
NOTCH_OFF = 4.5                  # notch centre outboard of each cross rail (chosen)
TRAY_L, TRAY_W, TRAY_T, TRAY_LIP = 40.0, 5.0, 0.5, 1.5   # cable tray: length, inside width, stock, lip height (chosen)
WALL_GAP = 2.0                   # desk back edge off the wall, for clamps and cables (est.)
# fit and ergonomics (all est.; no source was fetched)
KNEE_MIN_H = 24.5                # least clear height under the front rail
KNEE_MIN_W = 30.0                # least clear width between the legs
KNEE_DEPTH = 18.0                # how far knees reach under from the front edge
EYE_BACK = 3.0                   # her eyes sit about this far in front of the front edge
VIEW = 24.0                      # eye to screen (20 to 30 is the usual range)
# the kit on the top, width x depth (est. typical sizes; measure hers)
MONITOR = (24.2, 8.0)            # 27 inch 16:9 monitor: panel width, stand depth front to back
MON_STAND_W = 10.0
MON_SCREEN_AHEAD = 3.0           # screen face ahead of the stand's front edge... of its centre line (est.)
LAPTOP = (12.3, 8.7)             # 14 inch laptop
KEYB = (17.5, 5.5)               # full-size keyboard
MOUSE = (10.0, 9.0)              # mouse area
KEY_IN = 4.0                     # keyboard's front edge in from the desk's front edge: wrist room (chosen)
BOOM_REACH = 30.0                # horizontal reach of a two-link boom arm (est.)
BOOM_X = 17.0                    # clamp position along the back edge, from the centre (chosen)
MON_X = -1.0                     # monitor centre: just left of centre (chosen)
# desktop organizer: two loose units at the back of the top, one each side of the monitor
ORG_L_MAX = 16.0                 # unit length (chosen); shorter on the 60 in desk
ORG_D, ORG_H = 9.5, 5.5          # unit depth and height, without its pads (chosen)
ORG_T = 0.5                      # case stock (chosen)
ORG_BACK_T = 0.25                # plywood back (chosen)
ORG_OPEN_H = 2.5                 # drawer opening height (chosen)
ORG_DADO = 0.125                 # dado depth for the mid shelf and the divider (chosen)
ORG_RAB = 0.25                   # corner rabbet depth in the sides (chosen)
ORG_PAD = 0.125                  # cork pads under each unit (chosen)
ORG_GAP = 1.0                    # unit end to the monitor panel's edge (chosen)
ORG_STRIP = 3.0                  # bare top left behind the units for clamps and cables (chosen)
CLAMP_JAW = 2.75                 # how far a clamp's top jaw and post reach in from the back edge (est.)
DRW_FRONT_T, DRW_SIDE_T, DRW_BOT_T = 0.5, 0.375, 0.25   # small drawers: front, sides and back, plywood bottom (chosen)
DRW_GAP = 1 / 16                 # total play, across the width and in height (chosen)
DRW_NOTCH = (1.5, 0.5)           # finger notch in the top edge of each drawer front: width, depth (chosen)
ORG_LOAD = 6.0                   # what one unit's drawers and slot hold, lb (est.)
LAPTOP_WT, MONITOR_WT = 4.0, 14.0   # lb (est.)
# sight lines, above the desk top (all est.; no source was fetched)
EYE_UP = 17.0                    # her eyes above the top (about 46 in off the floor at a 29 in desk)
MON_PANEL_H = 14.4               # 27 inch monitor: panel height with its bezel
MON_LOW = 2.5                    # panel's lower edge above the stand's foot, stand at its lowest
LAPTOP_SCREEN_UP = 8.5           # top of an open 14 inch laptop's screen above its base
# movement, stiffness and weight
C_TAN = 0.00248                  # black cherry, tangential change per 1% moisture content (est.)
MC_SWING = 4.0                   # seasonal moisture content swing, percent (est.)
DENSITY = 35.0                   # cherry, lb per cubic foot (est.)
E_CHERRY = 1.49e6                # modulus of elasticity, psi (est.)
LEAN = 50.0                      # a forearm lean on the front edge at mid-length, lb (est.)
STRIP = 12.0                     # width of top taken to share that load, in (est.)
BUTTON_GAP = 0.1875              # back-apron button's shoulder off the apron (chosen)
SLOT_DOWN = 0.3125               # button slot's top edge below the apron's top edge (chosen)
SLOT_DEPTH = 12                  # button slot depth into the apron, mm (chosen)
END_SLOT_L, END_TONGUE_W = 1.25, 0.75   # end-apron button slot length and tongue width (chosen)
SCREW_SLOT = 0.375               # slot length for the sliding rail screws (chosen)

# ---- derived (fixed by depth and height, the same for every length) -------------------
LEG_LEN = H - TOP_T
BEV_RISE = TOP_T - EDGE_T
BEV_ANGLE = math.degrees(math.atan(BEV_RISE / BEV_W))
FRAME_W = TOP_W - OVER_FRONT - OVER_BACK            # outside the legs, front to back
Y_FL, Y_BL = OVER_FRONT, TOP_W - OVER_BACK          # outside faces of the front and back legs
TAPER_START = REVEAL + BA_H + TAPER_GAP             # below the leg top, all four legs alike
TAPER_L = LEG_LEN - TAPER_START
TAPER_ANGLE = math.degrees(math.atan((LEG - FOOT) / TAPER_L))
END_SH = FRAME_W - 2 * LEG                          # end apron, shoulder to shoulder
FA_IN = Y_FL + SETBACK + FA_T                       # front apron's inside face, from the front edge
BA_IN = Y_BL - SETBACK - BA_T                       # back apron's inside face
RAIL_L = BA_IN - FA_IN                              # cross rail, shoulder to shoulder
KNEE_H = LEG_LEN - REVEAL - FA_H                    # floor to the underside of the front apron
BA_BOTTOM = LEG_LEN - REVEAL - BA_H                 # floor to the underside of the back apron
EA_BOTTOM = LEG_LEN - REVEAL - EA_H
CLAMP_FLAT = OVER_BACK                              # flat underside from the back edge to the leg faces
TRAY_FRONT = BA_IN - TRAY_W - TRAY_T                # tray lip's front face, from the front edge
TRAY_LOW = BA_BOTTOM - TRAY_T                       # lowest point of the tray above the floor
MOVE = TOP_W * C_TAN * MC_SWING                     # seasonal movement across the full depth
Y_FIX = FA_IN + 1.5                                 # the front (fixed) screw in each rail
Y_SCREWS = [Y_FIX, (Y_FIX + BA_IN - 1.5) / 2, BA_IN - 1.5]
MOVE_BACK = MOVE * (BA_IN - Y_FIX) / TOP_W          # swing at the back apron, top fixed along the front
BUTTON_T = REVEAL + SLOT_DOWN + DOM_T * MM
# use layout, front to back
SCREEN_Y = VIEW - EYE_BACK                          # screen face, from the front edge
STAND_Y0 = SCREEN_Y - MON_SCREEN_AHEAD              # monitor stand, front and back edges
STAND_Y1 = STAND_Y0 + MONITOR[1]
KEY_Y1 = KEY_IN + KEYB[1]
# organizer, front to back and in height
ORG_Y1 = TOP_W - ORG_STRIP                          # units' back faces, from the front edge
ORG_Y0 = ORG_Y1 - ORG_D                             # units' front faces
ORG_SLOT_H = ORG_H - 3 * ORG_T - ORG_OPEN_H         # the open slot above the drawers
ORG_TOTAL_H = ORG_H + ORG_PAD                       # shelf surface above the desk top
DRW_H = ORG_OPEN_H - DRW_GAP                        # drawer box height
DRW_L = ORG_D - ORG_BACK_T - DRW_GAP                # drawer length, front face to back
DRW_IN_H = DRW_H - 2 * DRW_BOT_T                    # inside height: the bottom sits in a groove 1/4 in up
DRW_IN_L = DRW_L - DRW_FRONT_T - DRW_SIDE_T
LAPTOP_TOP = ORG_TOTAL_H + LAPTOP_SCREEN_UP         # top of the laptop's screen, on a unit
MON_TOP_DESK = MON_LOW + MON_PANEL_H                # top of the monitor's screen, stand on the desk
MON_TOP_SHELF = MON_TOP_DESK + ORG_TOTAL_H          # ... if it stood on a unit instead


def org_unit(length):
    """One organizer unit of this length: drawer sizes, parts and weight."""
    u = SimpleNamespace(L=length)
    u.OPEN_W = (length - 3 * ORG_T) / 2             # each of the two drawer openings
    u.DRW_W = u.OPEN_W - DRW_GAP
    u.DRW_IN_W = u.DRW_W - 2 * DRW_SIDE_T
    u.SLOT_W = length - 2 * ORG_T
    u.TB_L = length - 2 * (ORG_T - ORG_RAB)         # top and bottom, between the side rabbets
    u.MID_L = length - 2 * ORG_T + 2 * ORG_DADO
    u.DIV_H = ORG_OPEN_H + 2 * ORG_DADO
    inner_d = ORG_D - ORG_BACK_T
    # (name, qty per unit, t, w, l)
    u.PARTS = [
        ("organizer top, bottom", 2, ORG_T, ORG_D, u.TB_L),
        ("organizer sides", 2, ORG_T, ORG_D, ORG_H),
        ("organizer mid shelf", 1, ORG_T, inner_d, u.MID_L),
        ("organizer divider", 1, ORG_T, inner_d, u.DIV_H),
        ("drawer fronts", 2, DRW_FRONT_T, DRW_H, u.DRW_W),
        ("drawer sides", 4, DRW_SIDE_T, DRW_H, DRW_L - DRW_FRONT_T + 0.25),
        ("drawer backs", 2, DRW_SIDE_T, DRW_H - DRW_BOT_T - 0.25, u.DRW_IN_W + 0.25),
    ]
    u.PLY = [("organizer back", 1, ORG_BACK_T, ORG_H - 2 * (ORG_T - ORG_RAB), length - 2 * (ORG_T - ORG_RAB)),
             ("drawer bottoms", 2, DRW_BOT_T, u.DRW_IN_W + 0.375, DRW_IN_L + 0.375)]
    vol = sum(n * t * w * l for _, n, t, w, l in u.PARTS + u.PLY)
    u.W = vol / 1728 * DENSITY
    return u


def dom_centres(n, spacing, h):
    """Centres of n Dominos below an apron's top edge, the group centred on its height."""
    first = (h - (n - 1) * spacing) / 2
    return [first + i * spacing for i in range(n)]


def corner_clear(long_t, plunge_in):
    """Clearance between the long-apron mortise and the end-apron mortise inside one leg.
    Returns (gap along the length, gap front to back); they miss if either is positive."""
    reach = LEG - plunge_in
    gu = reach - (SETBACK + EA_T / 2 + DOM_T * MM / 2)
    gv = reach - (SETBACK + long_t / 2 + DOM_T * MM / 2)
    return gu, gv


def leg_w(h):
    """Leg width at height h above the floor (tapered on the inside faces only)."""
    return FOOT + (LEG - FOOT) * min(h, TAPER_L) / TAPER_L


def bdft(t, w, l, n=1):
    return n * t * w * l / 144


def derive(L):
    """Everything that depends on the top's length. Asserts what must close."""
    v = SimpleNamespace(L=L)
    v.XF = L / 2 - OVER_END                         # legs' outside faces
    v.FRAME_L = 2 * v.XF
    v.LONG_SH = v.FRAME_L - 2 * LEG                 # long aprons, shoulder to shoulder
    v.RAIL_X = [(-1 + 2 * (i + 1) / (RAIL_N + 1)) * v.LONG_SH / 2 for i in range(RAIL_N)]
    v.BAY = v.LONG_SH / (RAIL_N + 1)                # top's span between supports
    v.NOTCH_X = [v.RAIL_X[0] - NOTCH_OFF, v.RAIL_X[-1] + NOTCH_OFF]
    # a lean on the front edge at mid-length: front apron and a strip of the top bend together
    ya, yb = Y_FL + SETBACK + FA_T / 2, Y_BL - SETBACK - BA_T / 2
    f_front = LEAN * yb / (yb - ya)
    i_front = FA_T * FA_H ** 3 / 12 + STRIP * TOP_T ** 3 / 12
    v.SAG_FRONT = f_front * v.LONG_SH ** 3 / (48 * E_CHERRY * i_front)
    v.SAG_BAY = LEAN * v.BAY ** 3 / (48 * E_CHERRY * STRIP * TOP_T ** 3 / 12)
    # weight
    leg_vol = LEG * LEG * TAPER_START + TAPER_L / 3 * (LEG ** 2 + LEG * FOOT + FOOT ** 2)
    base_vol = (4 * leg_vol + (FA_T * FA_H + BA_T * BA_H) * v.LONG_SH + 2 * EA_T * EA_H * END_SH
                + RAIL_N * RAIL_T * RAIL_H * RAIL_L + TRAY_T * (TRAY_W + TRAY_T + TRAY_LIP) * min(TRAY_L, v.LONG_SH - 4))
    v.W_TOP = L * TOP_W * TOP_T / 1728 * DENSITY
    v.W_BASE = base_vol / 1728 * DENSITY
    v.W = v.W_TOP + v.W_BASE
    com_y = (v.W_TOP * TOP_W / 2 + v.W_BASE * (Y_FL + Y_BL) / 2) / v.W
    v.TIP_FRONT = v.W * (com_y - Y_FL) / OVER_FRONT     # push down on the front edge that lifts the back legs
    v.TIP_BACK = v.W * (Y_BL - com_y) / OVER_BACK
    v.TIP_END = v.W * v.XF / OVER_END
    v.KNEE_W = v.LONG_SH
    # organizer: two units flanking the monitor, as long as the top allows
    v.ORG_L = min(ORG_L_MAX, math.floor(L / 2 - BEV_W - (abs(MON_X) + MONITOR[0] / 2 + ORG_GAP)))
    v.ORG = org_unit(v.ORG_L)
    v.ORG_XL = (MON_X - MONITOR[0] / 2 - ORG_GAP - v.ORG_L, MON_X - MONITOR[0] / 2 - ORG_GAP)   # left unit
    v.ORG_XR = (MON_X + MONITOR[0] / 2 + ORG_GAP, MON_X + MONITOR[0] / 2 + ORG_GAP + v.ORG_L)   # right unit
    v.W_KIT = 2 * (v.ORG.W + ORG_LOAD) + LAPTOP_WT + MONITOR_WT          # everything standing at the back
    y_kit = (ORG_Y0 + ORG_Y1) / 2
    wk = v.W + v.W_KIT
    com_k = (v.W * com_y + v.W_KIT * y_kit) / wk
    v.TIP_FRONT_KIT = wk * (com_k - Y_FL) / OVER_FRONT
    v.TIP_BACK_KIT = wk * (Y_BL - com_k) / OVER_BACK
    v.SAG_ORG = v.SAG_BAY * (v.ORG.W + ORG_LOAD + LAPTOP_WT) / LEAN      # one loaded unit in the middle of a bay
    v.TRAY_L = min(TRAY_L, v.LONG_SH - 4)
    # cut list: (name, qty, t, w, l, stock, rough thickness)
    v.N_BOARDS = 5
    v.CUTS = [
        ("top boards", v.N_BOARDS, TOP_T, (TOP_W + 1) / v.N_BOARDS, L + 1, "5/4", 1.25),
        ("front apron", 1, FA_T, FA_H, v.LONG_SH, "5/4", 1.25),
        ("legs", 4, LEG, LEG, LEG_LEN, "8/4", 2.0),
        ("back apron", 1, BA_T, BA_H, v.LONG_SH, "4/4", 1.0),
        ("end aprons", 2, EA_T, EA_H, END_SH, "4/4", 1.0),
        ("cross rails", RAIL_N, RAIL_T, RAIL_H, RAIL_L, "4/4", 1.0),
        ("tray bottom", 1, TRAY_T, TRAY_W + TRAY_T + BA_T, v.TRAY_L, "4/4", 1.0),
        ("tray lip", 1, TRAY_T, TRAY_LIP + TRAY_T, v.TRAY_L, "4/4", 1.0),
    ]
    v.BF = {}
    for name, n, t, w, l, st, rough in v.CUTS:
        v.BF[st] = v.BF.get(st, 0) + bdft(rough, w + 0.25, l + 1, n)
    # organizer: 1/2 and 3/8 in parts planed from 4/4, both units
    v.ORG_BF = sum(bdft(1.0, w + 0.25, l + 1, 2 * n) for _, n, t, w, l in v.ORG.PARTS)
    v.ORG_PLY = sum(2 * n * w * l for _, n, t, w, l in v.ORG.PLY) / 144   # square feet of 1/4 in plywood
    # ---- checks that depend on the length ----
    assert v.SAG_FRONT <= 3 / 32, f"{L:g}: front edge sags {v.SAG_FRONT:.3f} under a {LEAN:g} lb lean"
    assert v.SAG_BAY <= 1 / 32, f"{L:g}: top sags {v.SAG_BAY:.3f} between the rails"
    assert v.KNEE_W >= KNEE_MIN_W, f"{L:g}: knee width {v.KNEE_W}"
    assert v.TIP_FRONT >= 150 and v.TIP_BACK >= 100 and v.TIP_END >= 150, \
        f"{L:g}: tips too easily ({v.TIP_FRONT:.0f}/{v.TIP_BACK:.0f}/{v.TIP_END:.0f} lb)"
    assert v.NOTCH_X[1] + NOTCH_W / 2 <= v.LONG_SH / 2 - 3, f"{L:g}: cable notch too near the leg joint"
    assert abs(v.NOTCH_X[1]) - NOTCH_W / 2 >= v.RAIL_X[-1] + RAIL_T / 2 + 1, f"{L:g}: cable notch under a rail"
    assert v.TRAY_L / 2 >= v.RAIL_X[-1] + 2, f"{L:g}: tray does not reach the rails that hang it"
    # the kit fits side by side (two rows), with 2 in between things and 2 in at each end
    assert LAPTOP[0] + 2 + MONITOR[0] + 4 <= L, f"{L:g}: laptop and monitor do not fit side by side"
    assert KEYB[0] + 2 + MOUSE[0] + 4 <= L
    assert v.ORG_L >= LAPTOP[0] + 1, f"{L:g}: organizer unit too short to carry the laptop"
    assert v.ORG_XL[0] >= -L / 2 + BEV_W and v.ORG_XR[1] <= L / 2 - BEV_W, f"{L:g}: organizer runs off the end"
    assert v.ORG.DRW_IN_W >= 5.25, f"{L:g}: organizer drawers under 5 1/4 in wide inside"
    assert v.TIP_BACK_KIT >= v.TIP_BACK and v.TIP_FRONT_KIT >= v.TIP_FRONT, f"{L:g}: the kit makes the desk easier to tip"
    assert v.SAG_ORG <= 1 / 64, f"{L:g}: a loaded organizer unit sags the top {v.SAG_ORG:.3f}"
    return v


D = derive(LENGTH)
ALL = {L: derive(L) for L in VARIANTS}
FA_Z, EA_Z, BA_Z = dom_centres(*FA_DOM, FA_H), dom_centres(*EA_DOM, EA_H), dom_centres(*BA_DOM, BA_H)
CLR_FRONT = corner_clear(FA_T, DOM_LEG * MM)
CLR_BACK = corner_clear(BA_T, DOM_LEG * MM)
MT_CLR_FRONT = corner_clear(FA_T, MT_DEPTH)
MT_CLR_BACK = corner_clear(BA_T, MT_DEPTH)
WALL_FRONT = SETBACK + FA_T / 2 - DOM_T * MM / 2    # mortise wall to the leg's outside face
WALL_END = SETBACK + EA_T / 2 - DOM_T * MM / 2
# use layout along the length (x from the centre), for the standard length
LAP_X0 = (D.ORG_XL[0] + D.ORG_XL[1]) / 2 - LAPTOP[0] / 2   # the laptop stands on the left unit
LAP_X1 = LAP_X0 + LAPTOP[0]
LAP_Y0 = ORG_Y0 + (ORG_D - LAPTOP[1]) / 2
KEY_X0, KEY_X1 = MON_X - KEYB[0] / 2, MON_X + KEYB[0] / 2
MOUSE_X0 = KEY_X1 + 2
MIC = (MON_X, KEY_Y1 - 1.0)                          # where the microphone ends up: over the keyboard's back edge
BOOM_Y = TOP_W - 1.0                                 # clamp post, 1 in in from the back edge
BOOM_DIST = math.hypot(BOOM_X - MIC[0], BOOM_Y - MIC[1])

# ---- checks --------------------------------------------------------------------------
assert 28 <= TOP_W <= 30
assert STAND_Y1 <= TOP_W - 1, f"monitor stand runs off the back: {STAND_Y1:.1f}"
assert STAND_Y0 - KEY_Y1 >= 6, "no room between keyboard and monitor stand"
assert KNEE_H >= KNEE_MIN_H, f"knee height {KNEE_H:.2f}"
assert CLAMP_FLAT >= CLAMP_REACH + 0.25, "clamp zone too shallow"
assert ORG_STRIP >= CLAMP_JAW + 0.25, "organizer units sit where a clamp's top jaw goes"
assert ORG_Y0 - KEY_Y1 >= 6 and ORG_Y0 - (KEY_IN - 1 + MOUSE[1]) >= 3, "organizer crowds the keyboard or the mouse"
assert ORG_Y0 <= STAND_Y0 and ORG_Y1 >= STAND_Y1 - 0.01, "organizer and monitor stand are not in one row"
assert MON_STAND_W / 2 + 1 <= MONITOR[0] / 2 + ORG_GAP, "monitor stand does not fit between the units"
assert LAPTOP[1] <= ORG_D - 0.5, "laptop deeper than the organizer's top"
assert ORG_SLOT_H >= 1.25, "open slot too low for a notebook"
assert DRW_IN_H >= 1.75 and DRW_IN_L >= 7.5, "organizer drawers too small for pens and chargers"
assert LAPTOP_TOP <= EYE_UP, "laptop screen on the organizer stands above her eye line"
assert VIEW <= math.hypot(LAP_Y0 + LAPTOP[1] + EYE_BACK, abs((LAP_X0 + LAP_X1) / 2 - MON_X)) <= 40, "laptop screen too near or too far"
assert min(abs(nx) for nx in D.NOTCH_X) - NOTCH_W / 2 >= 0, "cable notches cross the centre"
assert CLAMP_MIN_T <= TOP_T <= CLAMP_MAX_T - PAD[0]
assert BOOM_DIST <= BOOM_REACH - 1, f"boom does not reach the microphone position: {BOOM_DIST:.1f}"
assert abs(BOOM_X) + PAD[1] / 2 <= D.XF - 1, "boom clamp lands on a back leg"
assert min(abs(BOOM_X - nx) for nx in D.NOTCH_X) >= 1, "boom clamp sits over a cable notch"
assert TRAY_FRONT >= KNEE_DEPTH, f"tray reaches into knee space: {TRAY_FRONT:.2f}"
assert BA_H - TRAY_T - TRAY_LIP >= RAIL_H + 0.5, "tray lip fouls the cross rails"
assert TAPER_START >= REVEAL + max(FA_H, BA_H, EA_H) + 0.25, "taper runs into an apron joint"
for name, clr in (("front", CLR_FRONT), ("back", CLR_BACK)):
    assert max(clr) >= 0.1875, f"{name} corner: Dominos meet inside the leg {clr}"
for name, clr in (("front", MT_CLR_FRONT), ("back", MT_CLR_BACK)):
    assert max(clr) >= 0.0625, f"{name} corner: hand-cut mortises meet {clr}"
assert min(WALL_FRONT, WALL_END) >= 0.3125, "mortise wall to the leg face too thin"
for z, (n, sp), h in ((FA_Z, FA_DOM, FA_H), (EA_Z, EA_DOM, EA_H), (BA_Z, BA_DOM, BA_H)):
    assert z[0] - DOM_W * MM / 2 >= 0.25, f"Domino too near the apron's edge ({h})"
    assert sp - DOM_W * MM >= 0.375, "Dominos in one apron end too close together"
assert DOM_L - DOM_LEG in (20, 25, 28)
assert RAIL_DOM_APRON * MM <= min(FA_T, BA_T) - 0.25, "rail Domino nearly through the apron"
assert DOM_L - RAIL_DOM_APRON in (20, 25, 28)
assert RAIL_H - REVEAL >= DOM_W * MM + 0.5, "rail's Domino does not fit in its overlap with the apron"
assert RAIL_H <= REVEAL + FA_H, "cross rails hang below the front apron and cost knee room"
assert NOTCH_D <= BA_H - 3.25, "cable notch leaves too little back apron"
assert BUTTON_T <= TOP_T + 0.01
assert BUTTON_GAP >= MOVE_BACK / 2 + 0.0625, f"back button gap too small for {MOVE_BACK:.3f}"
assert SCREW_SLOT >= MOVE_BACK + 0.17, "rail screw slot too short"
assert (END_SLOT_L - END_TONGUE_W) / 2 >= MOVE_BACK / 2 + 0.0625, "end-apron button slot too short"
assert SLOT_DEPTH * MM <= EA_T - 0.25
assert FRAME_W + 1 <= 30 and LEG_LEN <= 30, "base no longer goes through a 30 in door with the top off"

EXTRA = """
<style>
  .top{fill:#ecd2ac;fill-opacity:.55;stroke:#4a3320;stroke-width:1.5;stroke-linejoin:round}
  .topsolid{fill:#ecd2ac;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .bev{fill:none;stroke:#7a6a5a;stroke-width:1;stroke-dasharray:2 3}
  .zone{fill:#b0452b;fill-opacity:.13;stroke:#b0452b;stroke-width:.8;stroke-dasharray:4 3}
  .kit{fill:#dfe6ee;fill-opacity:.85;stroke:#3d5a7a;stroke-width:1.1}
  .kitline{fill:none;stroke:#3d5a7a;stroke-width:2.2}
  .arc{fill:none;stroke:#b0452b;stroke-width:1;stroke-dasharray:6 4}
  .dom{fill:#b8683f;fill-opacity:.75;stroke:#4a2a18;stroke-width:1}
  .steel{fill:#9aa3ad;stroke:#3a4048;stroke-width:1}
  .axis{stroke:#7a5c3a;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
  .ang{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .k{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#27405c}
  .org{fill:#e3c08e;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .orgin{fill:#f3dfbf;stroke:#4a3320;stroke-width:1}
  .void{fill:#fff;stroke:#4a3320;stroke-width:1}
  .cork{fill:#8a6a4a;stroke:#4a3320;stroke-width:.8}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def R(d, x1, y1, x2, y2, cls):
    """rect from any two opposite corners."""
    d.rect(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2), cls)


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


# ---- plan: use layout and base --------------------------------------------------------
def plan(out):
    s = 12
    a = LENGTH / 2
    W, Hh = 980, 1010
    d = Drawing(W, Hh, W / 2, 110 + TOP_W * s, s=s)      # origin: centre of the front edge; y up the page = toward the back
    Y = lambda y: -y
    d.text(20, 26, f"Plan — what goes on the top, and the base under it, 1 in = {s} px", "h", "start")
    d.text(20, 44, "Front edge at the bottom of each view. Kit sizes are typical figures (est.); measure hers.", "n", "start")

    def top_outline(dd):
        R(dd, -a, Y(0), a, Y(TOP_W), "top")
        # underbevel line: front and ends only
        dd.add(f'<path class="bev" d="M{dd.x(-a + BEV_W):.1f},{dd.y(Y(TOP_W)):.1f} L{dd.x(-a + BEV_W):.1f},{dd.y(Y(BEV_W)):.1f} '
               f'L{dd.x(a - BEV_W):.1f},{dd.y(Y(BEV_W)):.1f} L{dd.x(a - BEV_W):.1f},{dd.y(Y(TOP_W)):.1f}"/>')

    # --- upper view: the kit ---
    top_outline(d)
    R(d, -a + BEV_W, Y(TOP_W - CLAMP_FLAT), a - BEV_W, Y(TOP_W), "zone")
    d.text(d.x(-a + 2), d.y(Y(TOP_W - 1.4)), f"clamp zone: flat underside {frac(CLAMP_FLAT)} deep; the back {frac(ORG_STRIP)} of the top stays bare", "ang", "start")
    # monitor: stand and screen line
    R(d, MON_X - MON_STAND_W / 2, Y(STAND_Y0), MON_X + MON_STAND_W / 2, Y(STAND_Y1), "kit")
    d.line(MON_X - MONITOR[0] / 2, Y(SCREEN_Y), MON_X + MONITOR[0] / 2, Y(SCREEN_Y), "kitline")
    d.text(d.x(KEY_X0) + 40, d.y(Y(12.5)), f"27″ monitor on its stand, screen {frac(SCREEN_Y)} from the front edge", "k", "start")
    # organizer units, one each side of the monitor
    for x0, x1 in (D.ORG_XL, D.ORG_XR):
        R(d, x0, Y(ORG_Y0), x1, Y(ORG_Y1), "org")
        d.line((x0 + x1) / 2, Y(ORG_Y0), (x0 + x1) / 2, Y(ORG_Y0 + 0.6), "dim")
    d.text(d.x((D.ORG_XR[0] + D.ORG_XR[1]) / 2), d.y(Y((ORG_Y0 + ORG_Y1) / 2)) - 2, "organizer unit", "k")
    d.text(d.x((D.ORG_XR[0] + D.ORG_XR[1]) / 2), d.y(Y((ORG_Y0 + ORG_Y1) / 2)) + 12, f"{frac(D.ORG_L)} × {frac(ORG_D)}, loose", "k")
    d.dim_v(Y(TOP_W), Y(ORG_Y1), d.x(D.ORG_XR[1] + 1.6), f"{frac(ORG_STRIP)}", left=False)
    d.dim_h(D.ORG_XL[1], D.ORG_XR[0], d.y(Y(ORG_Y0 - 0.9)), f"{frac(D.ORG_XR[0] - D.ORG_XL[1])} monitor bay", below=True)
    # laptop, on the left unit
    R(d, LAP_X0, Y(LAP_Y0), LAP_X1, Y(LAP_Y0 + LAPTOP[1]), "kit")
    d.text(d.x((LAP_X0 + LAP_X1) / 2), d.y(Y(LAP_Y0 + LAPTOP[1] / 2)) + 4, "laptop, on the unit", "k")
    # keyboard and mouse
    R(d, KEY_X0, Y(KEY_IN), KEY_X1, Y(KEY_Y1), "kit")
    d.text(d.x(MON_X), d.y(Y(KEY_IN + KEYB[1] / 2)) + 4, "keyboard", "k")
    R(d, MOUSE_X0, Y(KEY_IN - 1), MOUSE_X0 + MOUSE[0], Y(KEY_IN - 1 + MOUSE[1]), "kit")
    d.text(d.x(MOUSE_X0 + MOUSE[0] / 2), d.y(Y(KEY_IN - 1 + MOUSE[1] / 2)) + 4, "mouse", "k")
    # boom arm
    circle(d, BOOM_X, Y(BOOM_Y), 0.9, "steel")
    d.add(f'<path class="arc" d="M{d.x(BOOM_X - BOOM_REACH):.1f},{d.y(Y(BOOM_Y)):.1f} '
          f'A{BOOM_REACH * s:.1f},{BOOM_REACH * s:.1f} 0 0 0 {d.x(min(a, BOOM_X + BOOM_REACH * 0.52)):.1f},{d.y(Y(BOOM_Y - BOOM_REACH * 0.854)):.1f}"/>')
    d.line(BOOM_X, Y(BOOM_Y), MIC[0], Y(MIC[1]), "arc")
    circle(d, MIC[0], Y(MIC[1]), 0.6, "steel")
    d.leader(d.x(BOOM_X), d.y(Y(BOOM_Y)), d.x(a), d.y(Y(TOP_W)) - 26,
             f"boom clamp, {frac(BOOM_X)} right of centre; {BOOM_DIST:.0f}″ to the mic; arc = {BOOM_REACH:g}″ reach (est.)", "end")
    # her position
    circle(d, MON_X, Y(-EYE_BACK), 0.5, "steel")
    d.text(d.x(MON_X) + 12, d.y(Y(-EYE_BACK)) + 4, f"eyes, {frac(VIEW)} from the screen", "k", "start")
    d.dim_h(-a, a, d.y(Y(TOP_W)) - 50, f"{frac(LENGTH)}", pyo=d.y(Y(TOP_W)))
    d.dim_v(Y(TOP_W), Y(0), d.x(-a) - 22, f"{frac(TOP_W)}", pxo=d.x(-a))
    d.dim_v(Y(KEY_IN), Y(0), d.x(KEY_X0) - 10, f"{frac(KEY_IN)}")
    d.dim_v(Y(ORG_Y0), Y(KEY_Y1), d.x(KEY_X0) + 16, f"{frac(ORG_Y0 - KEY_Y1)} clear", left=False)

    # --- lower view: the base ---
    d2 = Drawing(W, Hh, W / 2, 110 + TOP_W * s + (TOP_W + 9) * s, s=s)
    d2.p = d.p
    top_outline(d2)
    d2.text(d2.x(0), d2.y(Y(TOP_W)) - 34, "Base under the top (dashed), with the cross rails, cable notches and tray", "h")
    for sx in (-1, 1):
        for y0, sy in ((Y_FL, 1), (Y_BL, -1)):
            R(d2, sx * D.XF, Y(y0), sx * (D.XF - LEG), Y(y0 + sy * LEG), "hid")
        R(d2, sx * (D.XF - SETBACK), Y(Y_FL + LEG), sx * (D.XF - SETBACK - EA_T), Y(Y_BL - LEG), "hid")
    R(d2, -D.LONG_SH / 2, Y(Y_FL + SETBACK), D.LONG_SH / 2, Y(FA_IN), "hid")
    R(d2, -D.LONG_SH / 2, Y(BA_IN), D.LONG_SH / 2, Y(Y_BL - SETBACK), "hid")
    for rx in D.RAIL_X:
        R(d2, rx - RAIL_T / 2, Y(FA_IN), rx + RAIL_T / 2, Y(BA_IN), "hid")
        for ys in Y_SCREWS:
            circle(d2, rx, Y(ys), 0.22, "steel")
    for nx in D.NOTCH_X:
        R(d2, nx - NOTCH_W / 2, Y(BA_IN), nx + NOTCH_W / 2, Y(Y_BL - SETBACK), "zone")
    R(d2, -D.TRAY_L / 2, Y(TRAY_FRONT), D.TRAY_L / 2, Y(BA_IN), "zone")
    d2.text(d2.x(0), d2.y(Y(BA_IN - TRAY_W / 2)) + 4, f"cable tray {frac(D.TRAY_L)} × {frac(TRAY_W)}, {frac(TRAY_FRONT)} back from the front edge", "ang")
    d2.leader(d2.x(D.NOTCH_X[1]), d2.y(Y(BA_IN + 0.4)), d2.x(D.NOTCH_X[1]) + 30, d2.y(Y(TOP_W)) - 12,
              f"cable notch {frac(NOTCH_W)} × {frac(NOTCH_D)} in the back apron")
    d2.leader(d2.x(D.RAIL_X[0]), d2.y(Y(Y_SCREWS[1])), d2.x(D.RAIL_X[0]) - 30, d2.y(Y(Y_SCREWS[1])) + 24,
              "cross rail; front screw fixed, two slotted", "end")
    d2.dim_h(-D.XF, D.XF, d2.y(Y(0)) + 24, f"{frac(D.FRAME_L)} outside the legs", pyo=d2.y(Y(Y_FL)), below=True)
    d2.dim_h(-D.LONG_SH / 2, D.LONG_SH / 2, d2.y(Y(0)) + 52, f"{frac(D.LONG_SH)} between the legs (knee width)", below=True)
    d2.dim_v(Y(Y_BL), Y(Y_FL), d2.x(a) + 22, f"{frac(FRAME_W)} frame", pxo=d2.x(D.XF), left=False)
    d2.dim_h(D.XF, a, d2.y(Y(TOP_W / 2)), f"{frac(OVER_END)}")
    d2.dim_v(Y(Y_FL), Y(0), d2.x(0), f"{frac(OVER_FRONT)}", left=False)
    d2.dim_v(Y(TOP_W), Y(Y_BL), d2.x(-6), f"{frac(OVER_BACK)}", left=False)
    d.save(out, "Plan of the desk: the monitor between two loose organizer units at the back, the laptop on the left unit, keyboard, mouse and boom microphone, and the leg frame, cross rails, cable notches and tray under it", EXTRA)


# ---- elevations ----------------------------------------------------------------------
def leg_elev(d, x_out, sign):
    zt = -LEG_LEN
    d.poly([(x_out, zt), (x_out + sign * LEG, zt), (x_out + sign * LEG, zt + TAPER_START),
            (x_out + sign * FOOT, 0), (x_out, 0)], "leg")


def front(out):
    s = 12
    a = LENGTH / 2
    d = Drawing(980, 610, 490, 530, s=s)
    d.text(20, 26, f"Front elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, f"Top underbevelled on the front and ends to a {frac(EDGE_T)} edge. Behind the front apron: the deeper back apron and the cable tray.", "n", "start")
    d.line(-a - 2, 0, a + 2, 0, "floor")
    zt = -(LEG_LEN - REVEAL)
    R(d, -D.LONG_SH / 2, zt, D.LONG_SH / 2, -BA_BOTTOM, "shelf")                 # back apron, seen below the front one
    R(d, -D.TRAY_L / 2, -KNEE_H, D.TRAY_L / 2, -TRAY_LOW, "face")                 # tray lip and bottom edge
    R(d, -D.LONG_SH / 2, zt, D.LONG_SH / 2, -KNEE_H, "wood")                      # front apron
    for rx in D.RAIL_X:
        R(d, rx - RAIL_T / 2, -LEG_LEN, rx + RAIL_T / 2, -LEG_LEN + RAIL_H, "hid")
    leg_elev(d, -D.XF, 1); leg_elev(d, D.XF, -1)
    zb, ze = -(H - TOP_T), -(H - EDGE_T)
    d.poly([(-a, -H), (a, -H), (a, ze), (a - BEV_W, zb), (-a + BEV_W, zb), (-a, ze)], "topsolid")
    for x0, x1 in (D.ORG_XL, D.ORG_XR):
        org_front(d, x0, -H - ORG_PAD, D.ORG, labels=False)
    d.dim_h(-a, a, d.y(-H - ORG_TOTAL_H) - 18, f"{frac(LENGTH)} top", pyo=d.y(-H))
    d.dim_v_text(-H - ORG_TOTAL_H, -H, d.x(D.ORG_XR[1]) + 14, f"{frac(ORG_TOTAL_H)} shelf", pxo=d.x(D.ORG_XR[1]))
    d.text(d.x(MON_X), d.y(-H - ORG_TOTAL_H / 2) + 4, f"monitor bay, {frac(D.ORG_XR[0] - D.ORG_XL[1])}", "n")
    d.dim_v(-H, 0, d.x(-a) - 20, f"{frac(H)}", pxo=d.x(-D.XF))
    d.dim_h(-D.XF, D.XF, d.y(0) + 26, f"{frac(D.FRAME_L)} outside the legs", pyo=d.y(0), below=True)
    d.dim_h(-D.LONG_SH / 2, D.LONG_SH / 2, d.y(-12), f"{frac(D.LONG_SH)} clear between the legs")
    d.dim_v(-KNEE_H, 0, d.x(-12), f"{frac(KNEE_H)} knee height")
    d.dim_v(-BA_BOTTOM, 0, d.x(a) + 16, f"{frac(BA_BOTTOM)} under back apron", pxo=d.x(D.LONG_SH / 2), left=False)
    d.dim_h(D.XF, a, d.y(-LEG_LEN) + 40, f"{frac(OVER_END)}")
    d.leader(d.x(8), d.y(zt) + 12, d.x(8), d.y(-KNEE_H) + 78,
             f"front apron {frac(FA_T)} × {frac(FA_H)}, set back {frac(SETBACK)}, {frac(REVEAL)} shadow line above", "middle")
    d.leader(d.x(-D.TRAY_L / 2 + 3), d.y(-TRAY_LOW) - 4, d.x(-D.TRAY_L / 2 + 3), d.y(-TRAY_LOW) + 40,
             f"cable tray, lowest point {frac(TRAY_LOW)} off the floor", "middle")
    d.save(out, "Front elevation of the desk: underbevelled top on four tapered legs, a shallow front apron for knee room, a deeper back apron with the cable tray, and the two organizer units on the top either side of the monitor bay", EXTRA)


def end(out):
    s = 18
    d = Drawing(820, 800, 150, 720, s=s)       # x = y from the front edge
    d.text(20, 26, f"End elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Front at the left. The back edge is square and flat underneath for clamps; the desk stands off the wall.", "n", "start")
    d.line(-3, 0, TOP_W + WALL_GAP + 0.3, 0, "floor")
    d.line(TOP_W + WALL_GAP, -H - 3, TOP_W + WALL_GAP, 0, "floor")
    zt = -(LEG_LEN - REVEAL)
    R(d, Y_FL + LEG, zt, Y_BL - LEG, -EA_BOTTOM, "wood")                           # end apron
    # tray and rail, hidden behind the end apron / below it
    R(d, TRAY_FRONT, -BA_BOTTOM - TRAY_LIP, TRAY_FRONT + TRAY_T, -TRAY_LOW, "hid")
    R(d, TRAY_FRONT, -BA_BOTTOM, Y_BL - SETBACK, -TRAY_LOW, "hid")
    R(d, FA_IN, -LEG_LEN, BA_IN, -LEG_LEN + RAIL_H, "hid")
    R(d, Y_FL + SETBACK, zt, FA_IN, -KNEE_H, "hid")
    R(d, BA_IN, zt, Y_BL - SETBACK, -BA_BOTTOM, "hid")
    leg_elev(d, Y_FL, 1); leg_elev(d, Y_BL, -1)
    zb, ze = -(H - TOP_T), -(H - EDGE_T)
    d.poly([(0, -H), (TOP_W, -H), (TOP_W, zb), (BEV_W, zb), (0, ze)], "topsolid")
    R(d, Y_BL, zb, TOP_W, zb + 0.25, "zone")
    org_side(d, ORG_Y0, -H - ORG_PAD, labels=False)
    d.dim_h(0, TOP_W, d.y(-H - ORG_TOTAL_H) - 22, f"{frac(TOP_W)} top", pyo=d.y(-H))
    d.dim_h(0, ORG_Y0, d.y(-H) - 30, f"{frac(ORG_Y0)} to the organizer", pyo=d.y(-H))
    d.dim_h(ORG_Y1, TOP_W, d.y(-H) - 56, f"{frac(ORG_STRIP)} bare", pyo=d.y(-H))
    d.dim_v_text(-H - ORG_TOTAL_H, -H, d.x(ORG_Y0) - 14, f"{frac(ORG_TOTAL_H)}", side="left")
    d.dim_v(-H, 0, d.x(0) - 26, f"{frac(H)}", pxo=d.x(Y_FL))
    d.dim_h(Y_FL, Y_BL, d.y(0) + 26, f"{frac(FRAME_W)} outside the legs", pyo=d.y(0), below=True)
    d.dim_h(0, Y_FL, d.y(-LEG_LEN) + 40, f"{frac(OVER_FRONT)}")
    d.dim_h(Y_BL, TOP_W, d.y(-LEG_LEN) + 40, f"{frac(OVER_BACK)} flat")
    d.dim_h(TOP_W, TOP_W + WALL_GAP, d.y(-H) - 18, f"{frac(WALL_GAP)}")
    d.text(d.x((ORG_Y0 + ORG_Y1) / 2), d.y(-H - ORG_TOTAL_H) - 6, "organizer unit (loose)", "n")
    d.dim_v(-EA_BOTTOM, 0, d.x(11), f"{frac(EA_BOTTOM)} under end apron")
    d.dim_h(0, TRAY_FRONT, d.y(-TRAY_LOW) + 90, f"{frac(TRAY_FRONT)} from the front edge to the tray", pyo=d.y(-TRAY_LOW), below=True)
    d.text(d.x(Y_FL + LEG) + 8, d.y(-EA_BOTTOM) + 18, f"end apron {frac(EA_T)} × {frac(EA_H)}", "n", "start")
    d.text(d.x(Y_FL + LEG) + 8, d.y(-EA_BOTTOM) + 34, "dashed: front apron, cross rail, back apron, tray", "n", "start")
    d.text(d.x(TOP_W + WALL_GAP) + 6, d.y(-H / 2), "wall", "n", "start")
    d.save(out, "End elevation of the desk: bevelled front edge, square back edge with a flat clamp zone, end apron between tapered legs, cable tray hidden behind the back apron", EXTRA)


# ---- leg -----------------------------------------------------------------------------
def leg(out):
    s = 22
    d = Drawing(960, 790, 130, 112, s=s)
    d.text(20, 26, f"Legs — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Each leg is shown from the end of the desk, inside face toward the middle. Both inside faces taper; both outside faces stay straight.", "n", "start")
    L = LEG_LEN

    def one(x0, title, long_z, long_h, long_name, mirror):
        sgn = -1 if mirror else 1
        xo = x0 + (LEG if mirror else 0)                      # outside face
        d.poly([(xo, 0), (xo + sgn * LEG, 0), (xo + sgn * LEG, TAPER_START), (xo + sgn * FOOT, L), (xo, L)], "leg")
        d.text(d.x(x0 + LEG / 2), d.y(0) - 8, title, "t")
        for z in long_z:                                       # long-apron Dominos: on this face, seen end-on
            zc = REVEAL + z
            R(d, xo + sgn * (SETBACK + (FA_T if long_name == "front" else BA_T) / 2 - DOM_T * MM / 2), zc - DOM_W * MM / 2,
              xo + sgn * (SETBACK + (FA_T if long_name == "front" else BA_T) / 2 + DOM_T * MM / 2), zc + DOM_W * MM / 2, "dom")
        for z in EA_Z:                                         # end-apron Dominos: plunged into the inside face
            zc = REVEAL + z
            R(d, xo + sgn * LEG, zc - DOM_W * MM / 2, xo + sgn * (LEG - DOM_LEG * MM), zc + DOM_W * MM / 2, "hid")
        return xo, sgn

    xo, sg = one(0, "front leg", FA_Z, FA_H, "front", False)
    one(8.0, "back leg", BA_Z, BA_H, "back", True)
    tx = d.x(13.5)
    lines = [
        (REVEAL, f"apron tops: {frac(REVEAL)} below the leg top"),
        (REVEAL + FA_H, f"front apron ends {frac(REVEAL + FA_H)} down"),
        (REVEAL + EA_H, f"end aprons end {frac(REVEAL + EA_H)} down"),
        (REVEAL + BA_H, f"back apron ends {frac(REVEAL + BA_H)} down"),
        (TAPER_START + 0.25, f"taper starts {frac(TAPER_START)} below the leg top, on all four legs"),
    ]
    for z, label in lines:
        d.line(-0.6, min(z, TAPER_START), 13.2, min(z, TAPER_START), "ext")
        d.text(tx, d.y(z) + 4, label, "n", "start")
    d.text(tx, d.y(8.2), f"Solid: long-apron Dominos, seen end-on ({DOM_T}×{DOM_L}, {DOM_LEG} mm into the leg).", "n", "start")
    d.text(tx, d.y(8.2) + 16, "Dashed: end-apron Dominos, plunged into the face toward the other leg.", "n", "start")
    d.text(tx, d.y(8.2) + 40, "Centres below the leg top:", "n", "start")
    d.text(tx, d.y(8.2) + 56, "front apron " + ", ".join(frac(REVEAL + z) for z in FA_Z), "n", "start")
    d.text(tx, d.y(8.2) + 72, "end aprons " + ", ".join(frac(REVEAL + z) for z in EA_Z), "n", "start")
    d.text(tx, d.y(8.2) + 88, "back apron " + ", ".join(frac(REVEAL + z) for z in BA_Z), "n", "start")
    d.dim_v(0, L, d.x(-1.6), f"{frac(L)} leg", pxo=d.x(0))
    d.dim_v(TAPER_START, L, d.x(4.2), f"{frac(TAPER_L)} taper, {TAPER_ANGLE:.1f}°", pxo=d.x(LEG), left=False)
    d.dim_h(0, LEG, d.y(0) - 28, f"{frac(LEG)}", pyo=d.y(0))
    d.dim_h(0, FOOT, d.y(L) + 22, f"{frac(FOOT)} foot", pyo=d.y(L), below=True)
    d.dim_h(8.0 + LEG - FOOT, 8.0 + LEG, d.y(L) + 22, f"{frac(FOOT)} foot", pyo=d.y(L), below=True)
    d.save(out, "The desk's front and back legs: square at the top, tapered on the two inside faces, with the Domino positions for each apron", EXTRA)


# ---- joinery: leg corners in plan -----------------------------------------------------
def joinery(out):
    s = 90
    d = Drawing(980, 500, 0, 0, s=s)
    d.text(20, 26, f"Leg corners, seen from above — 1 in = {s} px", "h", "start")
    d.text(20, 44, f"Aprons set back {frac(SETBACK)} from the leg faces. {DOM_T}×{DOM_L} Dominos, {DOM_LEG} mm into the leg and {DOM_L - DOM_LEG} mm into the apron.", "n", "start")

    def corner(ox, oy, long_t, name, clr, tag):
        # leg's outside corner at (ox, oy); long apron runs to the right, end apron runs down the page
        dd = Drawing(980, 500, ox, oy, s=s)
        dd.p = d.p
        dd.rect(0, 0, LEG, LEG, "leg")
        dd.rect(LEG, SETBACK, LEG + 2.0, SETBACK + long_t, "wood")
        dd.rect(SETBACK, LEG, SETBACK + EA_T, LEG + 1.6, "wood")
        c1 = SETBACK + long_t / 2
        dd.rect(LEG - DOM_LEG * MM, c1 - DOM_T * MM / 2, LEG + (DOM_L - DOM_LEG) * MM, c1 + DOM_T * MM / 2, "dom")
        c2 = SETBACK + EA_T / 2
        dd.rect(c2 - DOM_T * MM / 2, LEG - DOM_LEG * MM, c2 + DOM_T * MM / 2, LEG + (DOM_L - DOM_LEG) * MM, "dom")
        dd.text(dd.x(LEG / 2), dd.y(0) - 34, f"{name} leg", "h")
        dd.text(dd.x(LEG + 1.2), dd.y(SETBACK + long_t) + 16, f"{name} apron, {frac(long_t)} thick", "n")
        dd.text(dd.x(SETBACK + EA_T) + 8, dd.y(LEG + 0.35), "end apron, ¾″", "n", "start")
        dd.dim_h(0, LEG, dd.y(0) - 12, f"{frac(LEG)}", pyo=dd.y(0))
        dd.dim_v_text(0, SETBACK, dd.x(LEG + 2.0) + 14, f"{frac(SETBACK)} set-back", pxo=dd.x(LEG + 2.0))
        dd.text(dd.x(LEG) + 14, dd.y(LEG) + 60, f"The two mortises pass {max(clr):.2f}″ apart inside the leg", "n", "start")
        dd.text(dd.x(LEG) + 14, dd.y(LEG) + 76, f"({tag}).", "n", "start")
        dd.text(dd.x(LEG) + 14, dd.y(LEG) + 100, f"Mortise wall to the leg's outside face:", "n", "start")
        dd.text(dd.x(LEG) + 14, dd.y(LEG) + 116, f"{SETBACK + long_t / 2 - DOM_T * MM / 2:.2f}″ ({name} apron), {WALL_END:.2f}″ (end apron).", "n", "start")

    corner(90, 120, FA_T, "front", CLR_FRONT, "no stagger needed")
    corner(540, 120, BA_T, "back", CLR_BACK, "no stagger needed")
    d.save(out, "Plan sections of a front and a back leg corner of the desk, showing the set-back aprons and the Dominos passing inside the leg", EXTRA)


# ---- edge sections: front bevel and back clamp zone -------------------------------------
def edge(out):
    s = 40
    d = Drawing(1000, 500, 0, 0, s=s)
    d.text(20, 26, f"Edge sections — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Cut at mid-length; dashed: a leg beyond. Left: the front edge, underbevelled (the ends are the same). Right: the back edge, square, with a clamp, the cable notch and the tray.", "n", "start")
    # --- front edge: x = y from the front edge, z down from the top surface
    f = Drawing(1000, 500, 70, 170, s=s); f.p = d.p
    f.poly([(0, 0), (7.2, 0), (7.2, TOP_T), (BEV_W, TOP_T), (0, EDGE_T)], "topsolid")
    f.rect(Y_FL, TOP_T, Y_FL + LEG, TOP_T + 5.2, "hid")
    f.rect(Y_FL + SETBACK, TOP_T + REVEAL, FA_IN, TOP_T + REVEAL + FA_H, "wood")
    f.rect(FA_IN, TOP_T, 7.2, TOP_T + RAIL_H, "hid")
    f.text(f.x(3.6), f.y(0) - 46, "Front edge", "h")
    f.dim_h(0, BEV_W, f.y(TOP_T) + 200, f"{frac(BEV_W)} bevel, rising {frac(BEV_RISE)} ({BEV_ANGLE:.0f}°)", pyo=f.y(TOP_T), below=True)
    f.dim_v_text(0, EDGE_T, f.x(0) - 12, f"{frac(EDGE_T)}", side="left")
    f.dim_h(0, Y_FL, f.y(0) - 14, f"{frac(OVER_FRONT)}", pyo=f.y(0))
    f.leader(f.x(Y_FL + SETBACK + 0.5), f.y(TOP_T + REVEAL / 2), f.x(0.1), f.y(TOP_T) + 44, f"{frac(REVEAL)} shadow line", "start")
    f.text(f.x(Y_FL + SETBACK + FA_T / 2), f.y(TOP_T + REVEAL + FA_H) + 16, f"front apron {frac(FA_T)} × {frac(FA_H)}", "n")
    f.text(f.x(6.0), f.y(TOP_T + RAIL_H) + 16, f"cross rail {frac(RAIL_H)} deep,", "n")
    f.text(f.x(6.0), f.y(TOP_T + RAIL_H) + 30, "level with the leg top", "n")
    # --- back edge: x measured from the back edge toward the front, drawn right to left
    b = Drawing(1000, 500, 950, 170, s=s); b.p = d.p
    X = lambda v: -v
    b.poly([(X(0), 0), (X(11.5), 0), (X(11.5), TOP_T), (X(0), TOP_T)], "topsolid")
    yb = OVER_BACK                                                    # back leg's outside face from the back edge
    b.rect(X(yb + LEG), TOP_T, X(yb), TOP_T + 6.4, "hid")
    ba0, ba1 = yb + SETBACK, yb + SETBACK + BA_T
    b.rect(X(ba1), TOP_T + REVEAL + NOTCH_D, X(ba0), TOP_T + REVEAL + BA_H, "wood")
    b.rect(X(ba1), TOP_T + REVEAL, X(ba0), TOP_T + REVEAL + NOTCH_D, "zone")
    # tray: bottom under the apron, lip at the front
    tb = TOP_T + REVEAL + BA_H
    b.rect(X(ba1 + TRAY_W + TRAY_T), tb, X(ba0), tb + TRAY_T, "face")
    b.rect(X(ba1 + TRAY_W + TRAY_T), tb - TRAY_LIP, X(ba1 + TRAY_W), tb, "face")
    b.rect(X(ba1 + TRAY_W - 0.6), tb - 1.3, X(ba1 + 1.4), tb - 0.05, "steel")      # power strip
    # clamp with pad
    b.rect(X(PAD[2]), TOP_T, X(0), TOP_T + PAD[0], "dom")
    cz = TOP_T + PAD[0]
    b.add(f'<path class="steel" d="M{b.x(X(2.6)):.1f},{b.y(-0.25):.1f} L{b.x(X(-0.9)):.1f},{b.y(-0.25):.1f} L{b.x(X(-0.9)):.1f},{b.y(cz + 1.5):.1f} '
          f'L{b.x(X(1.6)):.1f},{b.y(cz + 1.5):.1f} L{b.x(X(1.6)):.1f},{b.y(cz + 1.2):.1f} L{b.x(X(-0.6)):.1f},{b.y(cz + 1.2):.1f} '
          f'L{b.x(X(-0.6)):.1f},{b.y(0):.1f} L{b.x(X(2.6)):.1f},{b.y(0):.1f} Z"/>')
    b.rect(X(1.45), cz, X(1.15), cz + 1.2, "steel")                               # screw
    b.rect(X(2.0), cz, X(0.6), cz + 0.12, "steel")                                # foot
    b.rect(X(1.5), -2.2, X(1.1), -0.25, "steel")                                  # post
    b.text(b.x(X(5.7)), b.y(0) - 46, "Back edge", "h")
    b.dim_h(X(yb), X(0), b.y(-2.7), f"{frac(CLAMP_FLAT)} flat for clamps", pyo=b.y(0))
    b.leader(b.x(X(2.4)), b.y(TOP_T + PAD[0] / 2), b.x(X(-0.9)), b.y(cz + 1.5) + 70,
             f"loose {frac(PAD[0])} hardwood pad under the clamp", "end")
    b.leader(b.x(X(ba0 + BA_T / 2)), b.y(TOP_T + REVEAL + NOTCH_D / 2), b.x(X(ba1 + 1.4)), b.y(TOP_T) + 30,
             f"cable notch {frac(NOTCH_D)} deep", "end")
    b.text(b.x(X(ba1 + TRAY_W / 2)), b.y(tb + TRAY_T) + 18, f"cable tray, {frac(TRAY_W)} inside, power strip", "n")
    b.text(b.x(X(ba0)) + 8, b.y(TOP_T + REVEAL + BA_H - 1.2), f"back apron {frac(BA_T)} × {frac(BA_H)}", "n", "start")
    b.dim_v_text(0, TOP_T, b.x(X(11.5)) - 10, f"{frac(TOP_T)} top, full thickness", side="left")
    d.save(out, "Sections of the desk's edges: the underbevelled front edge with the shadow line, and the square back edge with a clamp on a wear pad, the cable notch in the back apron and the cable tray", EXTRA)


# ---- organizer -------------------------------------------------------------------------
def org_front(d, x0, zb, u, labels=True):
    """Front of one unit; x0 = its left end, zb = drawing y of the case's underside (pads below)."""
    L = u.L
    zt = zb - ORG_H
    R(d, x0, zt, x0 + L, zb, "org")
    R(d, x0 + ORG_T, zt + ORG_T, x0 + L - ORG_T, zt + ORG_T + ORG_SLOT_H, "void")          # open slot
    zd = zb - ORG_T - ORG_OPEN_H                                                            # top of the drawer openings
    for i in range(2):
        ox = x0 + ORG_T + i * (u.OPEN_W + ORG_T)
        g = DRW_GAP / 2
        fx0, fx1, fz0, fz1 = ox + g, ox + u.OPEN_W - g, zd + DRW_GAP, zb - ORG_T
        cx = (fx0 + fx1) / 2
        nw, nd = DRW_NOTCH
        d.poly([(fx0, fz0), (cx - nw / 2, fz0), (cx - nw / 2 + 0.2, fz0 + nd), (cx + nw / 2 - 0.2, fz0 + nd),
                (cx + nw / 2, fz0), (fx1, fz0), (fx1, fz1), (fx0, fz1)], "orgin")
    for px in (x0 + 0.75, x0 + L - 1.75):
        R(d, px, zb, px + 1.0, zb + ORG_PAD, "cork")


def org_side(d, y0, zb, labels=True):
    """Section through a drawer; y0 = the unit's front face, zb = drawing y of the case's underside."""
    zt = zb - ORG_H
    R(d, y0, zt, y0 + ORG_D, zt + ORG_T, "org")                                             # top
    R(d, y0, zb - ORG_T, y0 + ORG_D, zb, "org")                                             # bottom
    R(d, y0, zb - ORG_T - ORG_OPEN_H - ORG_T, y0 + ORG_D - ORG_BACK_T, zb - ORG_T - ORG_OPEN_H, "org")   # mid shelf
    R(d, y0 + ORG_D - ORG_BACK_T, zt + ORG_T - ORG_RAB, y0 + ORG_D, zb - ORG_T + ORG_RAB, "face")        # back
    dz0, dz1 = zb - ORG_T - DRW_H, zb - ORG_T
    R(d, y0, dz0, y0 + DRW_FRONT_T, dz1, "orgin")                                           # drawer front
    R(d, y0 + DRW_FRONT_T, dz0, y0 + DRW_L, dz1, "void")
    R(d, y0 + DRW_L - DRW_SIDE_T, dz0, y0 + DRW_L, dz1 - DRW_BOT_T, "orgin")                # drawer back
    R(d, y0 + DRW_FRONT_T - 0.2, dz1 - 2 * DRW_BOT_T, y0 + DRW_L, dz1 - DRW_BOT_T, "face")  # bottom, in its groove
    for py in (y0 + 0.75, y0 + ORG_D - 1.75):
        R(d, py, zb, py + 1.0, zb + ORG_PAD, "cork")


def organizer(out):
    s = 28
    u = D.ORG
    d = Drawing(1100, 440, 70, 270, s=s)
    d.text(20, 26, f"Desktop organizer, one of two — 1 in = {s} px", "h", "start")
    d.text(20, 44, f"Left: front. Right: section through a drawer, front at the left. {frac(ORG_T)} cherry case, {frac(ORG_BACK_T)} plywood back, cork pads; it stands loose on the top.", "n", "start")
    org_front(d, 0, 0, u)
    zt = -ORG_H
    d.dim_h(0, u.L, d.y(zt) - 30, f"{frac(u.L)}", pyo=d.y(zt))
    d.dim_v(zt, ORG_PAD, d.x(0) - 22, f"{frac(ORG_TOTAL_H)} with pads", pxo=d.x(0))
    d.dim_h(ORG_T, ORG_T + u.OPEN_W, d.y(ORG_PAD) + 26, f"{frac(u.OPEN_W)} opening", pyo=d.y(0), below=True)
    d.dim_v_text(-ORG_T - ORG_OPEN_H, -ORG_T, d.x(u.L) + 14, f"{frac(ORG_OPEN_H)} drawer opening", pxo=d.x(u.L))
    d.dim_v_text(zt + ORG_T, zt + ORG_T + ORG_SLOT_H, d.x(u.L) + 14, f"{frac(ORG_SLOT_H)} open slot, {frac(u.SLOT_W)} wide", pxo=d.x(u.L))
    d.text(d.x(u.L / 2), d.y(zt + ORG_T + ORG_SLOT_H / 2) + 4, "notebooks, a tablet", "n")
    d.text(d.x(u.L / 2), d.y(ORG_PAD) + 66, f"Drawers inside: {frac(u.DRW_IN_W)} wide × {frac(DRW_IN_L)} long × {frac(DRW_IN_H)} high. "
           f"Finger notch {frac(DRW_NOTCH[0])} × {frac(DRW_NOTCH[1])} in each front.", "n")
    d.text(d.x(u.L / 2), d.y(ORG_PAD) + 84, f"Corners: sides rabbeted {frac(ORG_RAB)}, glued and pinned. Mid shelf and divider in {frac(ORG_DADO)} dados.", "n")
    y0 = u.L + 6.5
    org_side(d, y0, 0)
    d.dim_h(y0, y0 + ORG_D, d.y(zt) - 30, f"{frac(ORG_D)}", pyo=d.y(zt))
    d.dim_h(y0, y0 + DRW_L, d.y(ORG_PAD) + 26, f"{frac(DRW_L)} drawer", pyo=d.y(0), below=True)
    d.text(d.x(y0 + ORG_D / 2), d.y(zt) + 12, "top: the shelf", "n")
    d.leader(d.x(y0 + ORG_D - ORG_BACK_T / 2), d.y(-ORG_H / 2), d.x(y0 + ORG_D) + 16, d.y(-ORG_H / 2) - 30, f"{frac(ORG_BACK_T)} back, rabbeted in")
    d.leader(d.x(y0 + ORG_D - 1.25), d.y(ORG_PAD / 2), d.x(y0 + ORG_D) + 16, d.y(ORG_PAD) + 4, f"cork pads, {frac(ORG_PAD)}")
    d.text(d.x(y0 + ORG_D / 2), d.y(ORG_PAD) + 66, f"Drawer: {frac(DRW_FRONT_T)} front rabbeted for {frac(DRW_SIDE_T)} sides,", "n")
    d.text(d.x(y0 + ORG_D / 2), d.y(ORG_PAD) + 84, f"{frac(DRW_BOT_T)} plywood bottom in a groove; the back stops it.", "n")
    d.save(out, "The desktop organizer unit: a front view with two small drawers under an open slot, and a section through a drawer showing the case, the plywood back and the cork pads", EXTRA)


# ---- numbers -------------------------------------------------------------------------
def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "mcm-desk-plan.svg"))
    front(os.path.join(OUT, "mcm-desk-front.svg"))
    end(os.path.join(OUT, "mcm-desk-end.svg"))
    leg(os.path.join(OUT, "mcm-desk-leg.svg"))
    joinery(os.path.join(OUT, "mcm-desk-joinery.svg"))
    edge(os.path.join(OUT, "mcm-desk-edge.svg"))
    organizer(os.path.join(OUT, "mcm-desk-organizer.svg"))

    print(f"top {frac(LENGTH)} x {frac(TOP_W)} x {frac(TOP_T)}, {frac(H)} high")
    print(f"underbevel (front and ends) {frac(BEV_W)} wide x {frac(BEV_RISE)} rise ({BEV_ANGLE:.1f} deg), edge {frac(EDGE_T)}; back edge square")
    print(f"overhang: ends {frac(OVER_END)}, front {frac(OVER_FRONT)}, back {frac(OVER_BACK)}; frame {frac(D.FRAME_L)} x {frac(FRAME_W)}")
    print(f"depth: screen {frac(SCREEN_Y)} from the front edge (eyes {frac(EYE_BACK)} out, {frac(VIEW)} view); stand {frac(STAND_Y0)}-{frac(STAND_Y1)}; "
          f"keyboard {frac(KEY_IN)}-{frac(KEY_Y1)}; clear between {frac(STAND_Y0 - KEY_Y1)}; behind the stand {frac(TOP_W - STAND_Y1)}")
    print(f"length: laptop {LAP_X0:.1f}..{LAP_X1:.1f}, monitor centre {MON_X:g}, keyboard {KEY_X0:.1f}..{KEY_X1:.1f}, mouse {MOUSE_X0:.1f}..{MOUSE_X0 + MOUSE[0]:.1f} (edges at +/-{LENGTH / 2:g})")
    print(f"boom clamp {frac(BOOM_X)} right of centre, {BOOM_DIST:.1f} to the mic position; reach {BOOM_REACH:g} (est.)")
    print(f"leg {frac(LEG)} sq x {frac(LEG_LEN)}; taper from {frac(TAPER_START)} below the top to a {frac(FOOT)} foot, {frac(TAPER_L)} long, {TAPER_ANGLE:.2f} deg per face")
    print(f"front apron {frac(FA_T)} x {frac(FA_H)} x {frac(D.LONG_SH)}; back apron {frac(BA_T)} x {frac(BA_H)} x {frac(D.LONG_SH)}; "
          f"end aprons {frac(EA_T)} x {frac(EA_H)} x {frac(END_SH)}; cross rails {RAIL_N} x {frac(RAIL_T)} x {frac(RAIL_H)} x {frac(RAIL_L)} at x = "
          + ", ".join(f"{x:+.2f}" for x in D.RAIL_X))
    print(f"knee room: {frac(KNEE_H)} high x {frac(D.KNEE_W)} wide (minimums used: {KNEE_MIN_H:g} x {KNEE_MIN_W:g}, est.); under back apron {frac(BA_BOTTOM)}, end {frac(EA_BOTTOM)}")
    print(f"Domino centres below the apron top: front {[round(z, 3) for z in FA_Z]}, end {[round(z, 3) for z in EA_Z]}, back {[round(z, 3) for z in BA_Z]}")
    print(f"  below the leg top: front {', '.join(frac(REVEAL + z) for z in FA_Z)}; end {', '.join(frac(REVEAL + z) for z in EA_Z)}; back {', '.join(frac(REVEAL + z) for z in BA_Z)}")
    print(f"  corner clearance (along, across): front {CLR_FRONT[0]:.3f}, {CLR_FRONT[1]:.3f}; back {CLR_BACK[0]:.3f}, {CLR_BACK[1]:.3f}; "
          f"walls: front apron {WALL_FRONT:.3f}, end/back {WALL_END:.3f}")
    print(f"  hand-cut ({frac(MT_T)} x {frac(MT_L)} tenon, {frac(MT_DEPTH)} mortise): front {MT_CLR_FRONT[0]:.3f}, {MT_CLR_FRONT[1]:.3f}; back {MT_CLR_BACK[0]:.3f}, {MT_CLR_BACK[1]:.3f}")
    n_dom = 2 * (FA_DOM[0] + BA_DOM[0]) + 4 * EA_DOM[0] + 2 * RAIL_N
    print(f"  Dominos: {n_dom} x {DOM_T}x{DOM_L} (rails: {RAIL_DOM_APRON} mm into the apron, {DOM_L - RAIL_DOM_APRON} mm into the rail)")
    print(f"movement across {frac(TOP_W)}: {MOVE:.3f} at {MC_SWING:g}% swing; at the back apron {MOVE_BACK:.3f}; rail screws at y = "
          + ", ".join(frac(y) for y in Y_SCREWS) + f"; slot {frac(SCREW_SLOT)}; back button gap {frac(BUTTON_GAP)}; button {BUTTON_T:.3f} thick")
    print(f"clamp zone {frac(CLAMP_FLAT)} deep, top {frac(TOP_T)} thick; pad {frac(PAD[0])} x {frac(PAD[1])} x {frac(PAD[2])}")
    print(f"cable notches {frac(NOTCH_W)} x {frac(NOTCH_D)} at x = " + ", ".join(f"{x:+.2f}" for x in D.NOTCH_X)
          + f"; tray {frac(D.TRAY_L)} x {frac(TRAY_W)} inside, lip {frac(TRAY_LIP)}, front {frac(TRAY_FRONT)} from the front edge, low point {frac(TRAY_LOW)}")
    u = D.ORG
    print(f"organizer: 2 units, each {frac(u.L)} x {frac(ORG_D)} x {frac(ORG_H)} ({frac(ORG_TOTAL_H)} on its pads), {u.W:.1f} lb empty; "
          f"front {frac(ORG_Y0)} and back {frac(ORG_Y1)} from the desk's front edge; bare strip behind {frac(ORG_STRIP)} (clamp jaw {CLAMP_JAW:g}, est.)")
    print(f"  left unit x {D.ORG_XL[0]:.1f}..{D.ORG_XL[1]:.1f}, right {D.ORG_XR[0]:.1f}..{D.ORG_XR[1]:.1f}; monitor bay {frac(D.ORG_XR[0] - D.ORG_XL[1])}; "
          f"keyboard to units {frac(ORG_Y0 - KEY_Y1)}, mouse area to units {frac(ORG_Y0 - (KEY_IN - 1 + MOUSE[1]))}")
    print(f"  drawer openings {frac(u.OPEN_W)} x {frac(ORG_OPEN_H)}; drawer {frac(u.DRW_W)} x {frac(DRW_H)} x {frac(DRW_L)}; "
          f"inside {frac(u.DRW_IN_W)} x {frac(DRW_IN_L)} x {frac(DRW_IN_H)}; slot {frac(u.SLOT_W)} x {frac(ORG_SLOT_H)} x {frac(ORG_D - ORG_BACK_T)}")
    print(f"  sight lines above the top (est.): eyes {EYE_UP:g}; laptop screen top on a unit {LAPTOP_TOP:.1f}; monitor top on the desk {MON_TOP_DESK:.1f}, "
          f"on a unit {MON_TOP_SHELF:.1f}; laptop screen about {math.hypot(LAP_Y0 + LAPTOP[1] + EYE_BACK, abs((LAP_X0 + LAP_X1) / 2 - MON_X)):.0f} from her eyes")
    print(f"  kit at the back {D.W_KIT:.0f} lb (units, {ORG_LOAD:g} lb in each, laptop, monitor): tip front {D.TIP_FRONT_KIT:.0f}, back {D.TIP_BACK_KIT:.0f} lb; "
          f"a loaded unit mid-bay sags the top {D.SAG_ORG:.4f}")
    print(f"  movement across a unit's {frac(ORG_D)} depth: {ORG_D * C_TAN * MC_SWING:.3f} (all case parts move together)")
    print("  organizer cut list, both units:")
    for name, n, t, w, l in u.PARTS:
        print(f"    {name:22s} {2 * n} x {frac(t)} x {frac(w)} x {frac(l)}")
    for name, n, t, w, l in u.PLY:
        print(f"    {name:22s} {2 * n} x {frac(t)} ply x {frac(w)} x {frac(l)}")
    print(f"    4/4 cherry for both units: {D.ORG_BF:.1f} bd ft rough (buy {D.ORG_BF * 1.3:.1f}); 1/4 in plywood {D.ORG_PLY:.1f} sq ft")
    print("variants (est. where marked on the page):")
    for L, v in ALL.items():
        print(f"  {L:g}: frame {frac(v.FRAME_L)}, long aprons {frac(v.LONG_SH)}, rails at +/-{frac(v.RAIL_X[-1])}, bay {frac(v.BAY)}, "
              f"sag under {LEAN:g} lb at the front edge {v.SAG_FRONT:.3f} ({frac(v.SAG_FRONT)}), in a bay {v.SAG_BAY:.3f}; "
              f"weight {v.W:.0f} lb (top {v.W_TOP:.0f}); tip front {v.TIP_FRONT:.0f}, back {v.TIP_BACK:.0f}, end {v.TIP_END:.0f} lb; "
              f"tray {frac(v.TRAY_L)}; notches +/-{frac(v.NOTCH_X[1])}; bd ft "
              + ", ".join(f"{k} {b:.1f}" for k, b in v.BF.items())
              + f"; organizer units {frac(v.ORG_L)} long, drawers {frac(v.ORG.DRW_IN_W)} inside, {v.ORG_BF:.1f} bd ft")
    print("cut list (Domino version; finished sizes):")
    for name, n, t, w, l, st, rough in D.CUTS:
        print(f"  {name:14s} {n} x {frac(t)} x {frac(w)} x {frac(l)}  ({st})")
    print("board feet, rough, before waste: " + ", ".join(f"{k} {b:.1f}" for k, b in D.BF.items()))
    print("  buy about 30% over: " + ", ".join(f"{k} {b * 1.3:.1f}" for k, b in D.BF.items()))


if __name__ == "__main__":
    main()
