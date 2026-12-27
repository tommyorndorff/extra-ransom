#!/usr/bin/env python3
"""Horizontal wall rack for fly-rod tubes: two rails of 3D-printed comb modules on plywood backers, two tubes deep.

Usage: python3 tools/woodworking/rod_tube_wall_rack_drawings.py
Writes public/static/woodworking/rod-tube-wall-rack-{layout,rail,plan,module,backer}.svg and prints the numbers
the page repeats. Inches throughout (the STL script converts to mm). Edit the constants and re-run.

Geometry. Each rail is a stack of identical printed MODULES screwed to the front of a plywood BACKER, and the
backer hangs on a French cleat. A module is a comb tooth: a back strip plus one sloped finger. The finger of
module k is the floor of slot k and the ceiling of slot k-1, so N slots need N+1 modules. Slot floors FALL
toward the wall (the mouth is the high end), so a tube settles back against the end of the slot and cannot
roll out. A slot is a channel W_S wide and L_S long, long enough for two tubes end to end (front to back).
Screws are driven from the BACK of the backer, through it, into blind pilot holes printed in each strip.
Tags: (stated) from the owner; (est.) measured off the owner's photo or assumed; (chosen); (derived).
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


def frac32(v):
    """Nearest 1/32 in, as a label such as 2 11/16″ or 1 3/32″ (for the drilling table)."""
    n = round(v * 32)
    whole, rem = divmod(n, 32)
    if rem == 0:
        return f"{whole}″"
    num, den = rem, 32
    while num % 2 == 0:
        num //= 2
        den //= 2
    return (f"{whole} " if whole else "") + f"{num}/{den}″"


# ---- the wall (stated, or est. from the owner's photo scaled by an 80″ door) ---------------
ZONE_W = 48.0           # tool wall to door trim (stated)
ZONE_Z0 = 53.0          # bottom of the usable zone, above the floor (est.)
TRACK_Z = 96.0          # underside of the garage-door track at the rack's depth (est.: measure)
TRACK_PROJ = None       # how far the track sticks out from the wall (unknown: measure)
TRIM_TOP = 83.0         # top of the door trim, right side (est.)
STUD_OC = 16.0          # studs on centre (assumed: find them)
# ---- tubes (stated by the fiberglass-tube page: closed length, cap diameter) -----------------
T4 = {"name": "9′ 4-piece", "L": 31.98, "D": 3.00}
T2 = {"name": "7′ 2-piece", "L": 45.48, "D": 2.75}
TUBE_LB = 3.0           # a loaded tube with its rod (est.)
# ---- chosen ------------------------------------------------------------------------------
PLY = 0.71              # the backer: "3/4 in" plywood (measure yours); a 1 x 4 board is 0.75
T_MOD = 0.625           # module thickness along the wall = 5/8 in (chosen)
CLEAT_T = 0.75          # French cleat thickness = standoff from the wall
BACKER_W = 3.5
ALPHA = 12.0            # slot slope, degrees, falling toward the wall (10 to 15 asked for)
SLOT_CLR = 0.25         # slot width over the largest tube
WEB = 0.75              # wood between slots, measured square to the floor (stated: the owner asked for 3/4)
WOOD_BEHIND = 1.0       # wood left behind the slot's innermost point = the strip's depth
BOT_CLR = 1.0           # module stack bottom above the bottom of the zone
N_WANT = 5              # levels wanted: the owner needs 10 tubes, two deep (stated)
DOORBELL_X = 36.0       # in from the tool wall (est., read off the photo)
DOORBELL_TOP = 57.0     # top of the black doorbell button (est., read off the photo)
TRACK_CLR = 3.0         # backer top below the track
RAIL_SPACING = 24.0     # rail centre to rail centre
CLEAT_L = 44.0          # wall cleat length (rails slide along it)
GAP_TUBE = 0.4          # least gap between tubes in neighbouring slots
EDGE_X = 0.5            # a tube end stays this far from the tool wall and the trim
BACKER_EXT = 3.0        # backer above the top module: carries the backer cleat clear of every screw head
BC_DROP = 0.75          # backer top to the backer cleat's top edge
SPACER_H, SPACER_Z = 1.25, 0.85   # bottom spacer height and its bottom above the backer's bottom (clears both pilot screws)
CLEAT_SCREW_X = 1.125   # cleat and spacer screws sit this far off the backer's centre line (the strip is 5/8 wide)
# ---- fasteners: gauge numbers and inches only (nothing the owner must buy is metric) -------------
SC_LEN = 1.25           # #8 x 1-1/4 flat-head wood screw
SC_SHANK = 0.164        # #8 shank diameter
SC_HEAD = 0.322         # #8 flat-head diameter
SC_PILOT = 9 / 64       # pilot printed blind in each module strip
SC_CLEAR = 11 / 64      # clearance hole in the backer (3/16 if you want a little play)
HOLES_Z = (0.55, 2.7)   # screw heights above each module's bottom: through the finger root, behind the end wall
PILOT_DEPTH = 0.625     # pilot depth, from the strip's back face
SHELL_MIN = 0.3         # least plastic behind a pilot's end
# ---- printing (est.) -----------------------------------------------------------------------
WALLS, NOZZLE = 6, 0.42  # perimeters and their width in mm (a 0.4 mm nozzle prints about 0.42)
INFILL = 0.40
SKIN_MM = 1.0            # top and bottom skins, mm
DENSITY_G_CM3 = 1.27     # PETG; ASA is about 1.07
E_PRINT_PSI = 2.2e5      # PETG-like, in the plane of the layers, about 1.5 GPa (est., not looked up)
ULT_PRINT_PSI = 4000.0   # printed PETG in bending, in the plane of the layers: tensile about 5800 psi, derated (est.)
PULLOUT_LB = 40.0        # a #8 wood screw, 0.54 in into a 9/64 pilot in PETG or ASA (est.; pull-test one)

# ---- derived -------------------------------------------------------------------------------
AL = math.radians(ALPHA)
COS, SIN, TAN = math.cos(AL), math.sin(AL), math.tan(AL)
D_MAX = max(T4["D"], T2["D"])
W_S = D_MAX + SLOT_CLR                      # slot width
L_S = 2 * D_MAX + 0.5                       # slot length: two tubes end to end, plus slack
XA = WOOD_BEHIND + (W_S / 2) * SIN          # slot axis, inner end, distance from the module's back face
D_R = math.ceil((XA + L_S * COS) * 4) / 4   # module depth
PITCH_V = (W_S + WEB) / COS                 # vertical pitch of slots = height of one module's band
Z_BOT = max(ZONE_Z0 + BOT_CLR, DOORBELL_TOP + 1.0)    # stack bottom: above the doorbell the right rail passes over
DEPTH = CLEAT_T + PLY + D_R                 # rack depth from the wall
LOW = (W_S / 2) * COS                       # lowest point of a slot below its inner-end axis point
HIGH = (D_R - XA) * TAN + (W_S / 2) / COS   # highest point above it (at the mouth)
EDGE = PITCH_V - W_S * COS                  # module wood under the lowest slot corner (derived)
ZA0 = Z_BOT + EDGE + LOW                    # axis height, inner end, of the lowest slot
RAIL_LIMIT = TRACK_Z - TRACK_CLR
N = N_WANT                                  # levels (slots per rail)
N_MOD = N + 1                               # modules per rail: the top finger is the top slot's ceiling
H_STACK = N_MOD * PITCH_V                   # height of the stack of modules
H_BACKER = math.ceil((H_STACK + BACKER_EXT) * 16) / 16
Z_TOP = Z_BOT + H_STACK
Z_BTOP = Z_BOT + H_BACKER
Z_CT = Z_BTOP - BC_DROP                     # top edge of the backer cleat (and of the wall cleat's pair)
H_RAIL = H_STACK


def n_levels():
    """The most levels that fit under the track with this bottom and a 3 in backer extension."""
    n = 1
    while Z_BOT + (n + 2) * PITCH_V + BACKER_EXT <= RAIL_LIMIT:
        n += 1
    return n


N_FIT = n_levels()


def za(k):
    return ZA0 + k * PITCH_V


def slot_poly(k):
    """Slot outline in rail coordinates (x from the module's back face, z world height), open at x = D_R."""
    a = (XA, za(k))
    p1 = (a[0] + (W_S / 2) * SIN, a[1] - (W_S / 2) * COS)
    p2 = (a[0] - (W_S / 2) * SIN, a[1] + (W_S / 2) * COS)
    q1 = (D_R, p1[1] + (D_R - p1[0]) * TAN)
    q2 = (D_R, p2[1] + (D_R - p2[0]) * TAN)
    return [p1, q1, q2, p2]


def tube_centre(k, D, rear=True):
    r = D / 2
    s = r if rear else 3 * r
    off = -W_S / 2 + r
    return (XA + s * COS - off * SIN, za(k) + s * SIN + off * COS)


def rail_x_to_wall(x):
    return CLEAT_T + PLY + x


def module_outline():
    """Counter-clockwise outline of one module: (depth from its back face, height above its band's bottom), inches.

    The strip is x 0..WOOD_BEHIND and the full band height; the finger runs forward between the ceiling line of the
    slot below (from the strip's bottom corner) and the floor line of this module's slot."""
    p1, q1, q2, p2 = slot_poly(0)
    b = Z_BOT
    xs = p2[0]
    return [(0.0, 0.0), (xs, 0.0), (D_R, (D_R - xs) * TAN), (q1[0], q1[1] - b),
            (p1[0], p1[1] - b), (p2[0], p2[1] - b), (0.0, p2[1] - b)]


def poly_area(poly):
    return 0.5 * sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                     for i in range(len(poly)))


def poly_perimeter(poly):
    return sum(math.hypot(poly[(i + 1) % len(poly)][0] - poly[i][0], poly[(i + 1) % len(poly)][1] - poly[i][1])
               for i in range(len(poly)))


def solid_depth(poly, h):
    """How far from the back face (x = 0) the horizontal line at height h stays inside the module."""
    xs = []
    for i in range(len(poly)):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % len(poly)]
        if (z0 - h) * (z1 - h) < 0:
            xs.append(x0 + (h - z0) / (z1 - z0) * (x1 - x0))
    xs = sorted(x for x in xs if x > 1e-9)
    return xs[0]


MOD = module_outline()
MOD_AREA = poly_area(MOD)                       # in2, positive when counter-clockwise
XS = MOD[1][0]                                  # strip depth
FINGER_V = MOD[3][1] - MOD[2][1]                # finger height measured straight up at the front
P1X = slot_poly(0)[0][0]                        # the finger's root: the slot's lower inner corner

# ---- weights and loads (est.) -----------------------------------------------------------------
HW = 0.0208
IN3_TO_CM3 = 16.387
MOD_VOL_IN3 = (MOD_AREA - 0.0) * T_MOD - len(HOLES_Z) * math.pi * (SC_PILOT / 2) ** 2 * PILOT_DEPTH
t_mm = T_MOD * 25.4
area_mm2 = MOD_AREA * 25.4 ** 2
perim_mm = poly_perimeter(MOD) * 25.4
wall_mm = WALLS * NOZZLE
vol_core = (t_mm - 2 * SKIN_MM)
MOD_VOL_CM3_SOLID = MOD_VOL_IN3 * IN3_TO_CM3
MOD_G_SOLID = MOD_VOL_CM3_SOLID * DENSITY_G_CM3
MOD_G_INFILL = (2 * area_mm2 * SKIN_MM + perim_mm * wall_mm * vol_core
                + (area_mm2 - perim_mm * wall_mm) * vol_core * INFILL) / 1000.0 * DENSITY_G_CM3
MOD_LB = MOD_G_INFILL / 453.6
BACKER_LB = PLY * BACKER_W * H_BACKER * 0.0224
RAIL_LB = 2 * (N_MOD * MOD_LB + BACKER_LB)
CLEAT_LB = 0.75 * 3.5 * CLEAT_L * HW
TUBES_LB = 2 * N * TUBE_LB
TOTAL_LB = RAIL_LB + CLEAT_LB + TUBES_LB
LEVER = sum(rail_x_to_wall(tube_centre(k, 3.0, r)[0]) for k in range(N) for r in (True, False)) / (2 * N)
CLEAT_TO_SPACER = H_BACKER - BC_DROP - 1.75 - (SPACER_Z + SPACER_H / 2)
PULL_LB = (TUBES_LB + RAIL_LB) * LEVER / CLEAT_TO_SPACER
SCREWS_MIN = 4
PER_SCREW_LB = TOTAL_LB / SCREWS_MIN
SCREW_CAP_LB = 100.0    # a #10 x 3 in structural screw in a stud, shear, with margin (est.)

# ---- checks: the slot --------------------------------------------------------------------------
assert 10 <= ALPHA <= 15
assert W_S >= D_MAX + 0.2, "slot too narrow for the largest tube"
assert L_S >= 2 * D_MAX + 0.4, "two tubes end to end must fit the slot"
assert WEB >= 0.5 and WOOD_BEHIND >= 0.9
assert N == 5 and N_MOD == 6, (N, N_MOD)
assert (D_R - XA) / COS >= L_S - 1e-9, "slot does not run out of the front edge"
assert XA - (W_S / 2) * SIN >= WOOD_BEHIND - 1e-9, "wood behind the slot too thin"
assert Z_BTOP <= RAIL_LIMIT + 1e-9, "backer runs into the track clearance"
assert N <= N_FIT, (N, N_FIT)

# ---- checks: the module is one simple polygon, with the finger at the right thickness ----------------
assert MOD_AREA > 0, "module outline is not counter-clockwise"
assert abs(MOD[5][1] - PITCH_V) < 1e-9, "the strip is not exactly one pitch tall: modules would not butt"
assert abs(MOD[1][0] - MOD[5][0]) < 1e-9 and abs(MOD[0][0]) < 1e-12, "strip bottom and top widths differ"
assert abs(FINGER_V * COS - WEB) < 1e-9, (FINGER_V * COS, WEB)
assert EDGE >= WEB, "the finger under the bottom slot is thinner than the web"
assert abs(H_STACK - N_MOD * PITCH_V) < 1e-12
# the front tips of two stacked fingers leave exactly the slot's mouth between them
mouth = slot_poly(0)[2][1] - slot_poly(0)[1][1]
assert abs(mouth - W_S / COS) < 1e-9
assert abs((PITCH_V - FINGER_V) - mouth) < 1e-9, "finger front + slot mouth must equal the pitch"

# ---- checks: screws -------------------------------------------------------------------------------
ENGAGE = SC_LEN - PLY                               # screw length that reaches into the strip
assert PILOT_DEPTH >= ENGAGE + 0.04, "pilot too shallow for the screw tip"
assert (T_MOD - SC_PILOT) / 2 >= 0.2, "pilot too close to a face of the strip"
HOLE_SHELL = []
for h in HOLES_Z:
    sd = solid_depth(MOD, h)
    HOLE_SHELL.append(sd - PILOT_DEPTH)
    assert sd - PILOT_DEPTH >= SHELL_MIN, f"pilot at {h} leaves {sd - PILOT_DEPTH:.2f} in behind it"
    assert SC_PILOT / 2 + 0.2 <= h <= PITCH_V - 0.2
assert SC_CLEAR >= SC_SHANK and SC_PILOT < SC_SHANK
# the backer cleat, its screws and the bottom spacer stay clear of every module screw head
module_screw_z = [k * PITCH_V + h for k in range(N_MOD) for h in HOLES_Z]
CLEAT_ZB, CLEAT_ZT = Z_CT - 1.75 - Z_BOT, Z_CT - Z_BOT
assert all(z + SC_HEAD / 2 < CLEAT_ZB for z in module_screw_z), "backer cleat would cover a module screw"
assert all(not (SPACER_Z - SC_HEAD / 2 <= z <= SPACER_Z + SPACER_H + SC_HEAD / 2) for z in module_screw_z), \
    "bottom spacer would cover a module screw"
assert CLEAT_SCREW_X > T_MOD / 2 + SC_HEAD / 2 + 0.1, "cleat screws collide with the strip"
# tension on the upper screw from the tubes: the strip pivots about its bottom edge
M_JOINT = sum(TUBE_LB / 2 * tube_centre(0, 3.0, r)[0] for r in (True, False))
T_UPPER = M_JOINT / HOLES_Z[1]
PULL_MARGIN = PULLOUT_LB / T_UPPER
assert PULL_MARGIN >= 6.0, ("upper screw margin", PULL_MARGIN)
TIP_PULL_LB = PULLOUT_LB * HOLES_Z[1] / (D_R)       # tip load that pulls the upper screw out (est.)

# ---- checks: bending of one finger (printed, 6 walls; the infill is ignored, so this is conservative) --------
FIN_B, FIN_H = T_MOD * 25.4, WEB * 25.4             # mm: finger width along the wall, height square to the floor
wt = wall_mm
I_SOLID = FIN_B * FIN_H ** 3 / 12
I_SHELL = (FIN_B * FIN_H ** 3 - (FIN_B - 2 * wt) * (FIN_H - 2 * wt) ** 3) / 12
SHELL_FRAC = I_SHELL / I_SOLID
S_EFF = I_SHELL / (FIN_H / 2) / 25.4 ** 3           # in3
I_EFF = I_SHELL / 25.4 ** 4                         # in4
ARMS = (1.5 * COS, 4.5 * COS)                       # rear and front tube contact points along the floor, from the finger's root
M_F = sum(TUBE_LB / 2 * a for a in ARMS)
FINGER_PSI = M_F / S_EFF
L_TIP = D_R - P1X                                   # root to the finger's front tip, along the wall's perpendicular
FINGER_SAG = sum(TUBE_LB / 2 * a * a * (3 * L_TIP - a) / (6 * E_PRINT_PSI * I_EFF) for a in ARMS)
TIP_FAIL_LB = ULT_PRINT_PSI * S_EFF / L_TIP
assert WALLS >= 4
assert FINGER_PSI <= ULT_PRINT_PSI / 10, "finger overstressed by the tubes alone"
assert TIP_FAIL_LB >= 25.0, ("a 25 lb yank on one finger tip should not break it", TIP_FAIL_LB)
assert FINGER_SAG <= 0.04, "finger sags more than 0.04 in under the tubes"

# both tube types sit properly: inside the channel, and both tubes inside its length
for t in (T4, T2):
    r = t["D"] / 2
    assert t["D"] <= W_S - 0.2
    s_far = 3 * r + r
    assert s_far <= L_S + 1e-9, "two tubes overrun the slot"
# no tube touches a neighbouring slot's tubes, and each stays under the slot's own ceiling
pair_gap = min(math.hypot(a[0] - b[0], a[1] - b[1]) - 3.0
               for k in range(N - 1) for a in (tube_centre(k, 3.0, True), tube_centre(k, 3.0, False))
               for b in (tube_centre(k + 1, 3.0, True), tube_centre(k + 1, 3.0, False)))
assert pair_gap >= GAP_TUBE, pair_gap
# the rear tube's back stays clear of the wall and the cleat, the front stays inside the module
rear_back = rail_x_to_wall(tube_centre(0, 3.0, True)[0]) - 1.5
assert rear_back > CLEAT_T + 0.5, rear_back
front_tube_front = rail_x_to_wall(tube_centre(0, 3.0, False)[0]) + 1.5
assert front_tube_front <= DEPTH + 1e-9
# the rack stays under the track at its own depth, whatever the track's projection
top_tube = max(tube_centre(N - 1, 3.0, False)[1], tube_centre(N - 1, 3.0, True)[1]) + 1.5
assert top_tube <= TRACK_Z - 2.0, top_tube
# the long tube fits the zone, and between the rails with room to slide
assert T2["L"] + 2 * EDGE_X <= ZONE_W
X1_MIN = max(BACKER_W / 2 + EDGE_X, (ZONE_W - EDGE_X - T2["L"] / 2) - RAIL_SPACING + 4.0)
X1_MAX = min(ZONE_W - EDGE_X - BACKER_W / 2 - RAIL_SPACING, (EDGE_X + T2["L"] / 2) - 4.0)
assert X1_MIN < X1_MAX
X1_CENTRE = (ZONE_W - RAIL_SPACING) / 2
assert X1_MIN <= X1_CENTRE <= X1_MAX
OVERHANG_4 = (T4["L"] - RAIL_SPACING) / 2
OVERHANG_2 = (T2["L"] - RAIL_SPACING) / 2
assert OVERHANG_4 >= 3.5 and OVERHANG_2 <= 12
assert PER_SCREW_LB * 4 <= SCREW_CAP_LB, "cleat screws overloaded"

# ---- hardware, cost, cut list ---------------------------------------------------------------------
N_PRINT = 2 * N_MOD                                 # modules to print
N_SCREW_MOD = N_PRINT * len(HOLES_Z)                # #8 x 1-1/4 for the modules
N_SCREW_CLEAT = 2 * 2 + 2 * 2                       # backer cleat pieces and bottom spacers: 2 screws each
BOM = [
    ("ASA or PETG filament, one 1 kg spool (12 modules need about 1.0 kg at 40% infill)", 1, 24.00),
    ("3/4″ hardwood plywood, 12″ × 30″ piece (two backers); or one 1 × 4 hardwood board, 5′ long", 1, 14.00),
    ("Hardwood board for the cleats and spacers: 1 × 4 × 48″, maple or oak (or from your stock)", 1, 10.00),
    ("#10 × 3″ structural wood screws (wall cleat into studs)", 8, 0.80),
    (f"#8 × 1¼″ flat-head wood screws (modules {N_SCREW_MOD}, cleat pieces and spacers {N_SCREW_CLEAT})",
     N_SCREW_MOD + N_SCREW_CLEAT, 0.12),
    ("Self-adhesive felt or cork sheet to line the slot floors (optional)", 1, 6.00),
    ("Finish for the backers (optional)", 1, 4.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)
BACKER_H_LABEL = frac(H_BACKER)

CUTS = [
    ("Module (printed)", N_PRINT, f"{T_MOD:g} × {D_R:g} × {PITCH_V:.3f}", "ASA or PETG, plate flat on the bed; one STL"),
    ("Backer", 2, f"{PLY} × {BACKER_W:g} × {BACKER_H_LABEL}", "plywood or a 1 × 4 board; drill from the table"),
    ("Wall cleat", 1, f"{CLEAT_T} × 1¾ (after the 45° rip) × {CLEAT_L:g}", "hardwood; bevel facing up and out"),
    ("Backer cleat", 2, f"{CLEAT_T} × 1¾ × {BACKER_W:g}", "hardwood; bevel facing down and in"),
    ("Bottom spacer", 2, f"{CLEAT_T} × {SPACER_H:g} × {BACKER_W:g}", "hardwood or ply scrap"),
]

EXTRA = """<style>
  .gray{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .trim{fill:#e9dfc9;stroke:#7a6a4a;stroke-width:1.2}
  .t4{fill:#d3e6f6;stroke:#1f5fa8;stroke-width:1.2}
  .t2{fill:#f6dfcb;stroke:#a85f1f;stroke-width:1.2}
  .slot{fill:#fff;stroke:#4a3320;stroke-width:1.2}
  .ghost{fill:none;stroke:#8a8a8a;stroke-width:1.1;stroke-dasharray:5 3}
  .stud{stroke:#b0a080;stroke-width:1;stroke-dasharray:2 4}
  .warn{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
  .ma{fill:#bfe3d6;stroke:#1d6b55;stroke-width:1.4;stroke-linejoin:round}
  .mb{fill:#c6d8f0;stroke:#2a5a99;stroke-width:1.4;stroke-linejoin:round}
  .hole{fill:#fff;stroke:#222;stroke-width:1.2}
  .head{fill:none;stroke:#b03a2e;stroke-width:1.1}
</style>"""
MODCLS = ("ma", "mb")


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def module_poly_at(k, off_x=0.0, V=lambda z: z):
    """Module k's outline in rail coordinates (x depth from the module's back face), z world height via V."""
    zb = Z_BOT + k * PITCH_V
    return [(off_x + x, V(zb + z)) for x, z in MOD]


def layout():
    s = 10
    zt = 100.0
    V = lambda z: zt - z
    d = Drawing(int(90 * s), int((zt - 48) * s + 150), 70, 70, s=s)
    d.text(d.w / 2, 24, f"The wall zone, seen from the garage: two rails, {N} levels, two tubes deep: {2 * N} tubes", "h")
    d.rect(-6, V(zt), 0, V(48), "gray")
    d.text(d.x(-3), d.y(V(zt - 24)), "tool wall", "n")
    d.rect(ZONE_W, V(TRIM_TOP), ZONE_W + 3.5, V(48), "trim")
    d.text(d.x(ZONE_W + 1.75), d.y(V(70)), "door trim", "n")
    d.rect(ZONE_W + 3.5, V(TRACK_Z), ZONE_W + 3.5 + 17, V(TRIM_TOP), "ghost")
    d.text(d.x(ZONE_W + 4.5), d.y(V(85.5)), "wall above the trim runs on ~17″", "n", "start")
    d.rect(-6, V(zt), ZONE_W + 20.5, V(TRACK_Z), "gray")
    d.text(d.x(24), d.y(V(TRACK_Z + 2)), f"garage-door track, underside about {TRACK_Z:g}″ (est.); projection unknown: measure", "n")
    d.line(-6, V(ZONE_Z0), ZONE_W, V(ZONE_Z0), "hid")
    d.rect(DOORBELL_X - 0.8, V(DOORBELL_TOP), DOORBELL_X + 0.8, V(DOORBELL_TOP - 1.6), "pull")
    d.text(d.x(DOORBELL_X + 2.6), d.y(V(DOORBELL_TOP - 0.2)), "doorbell (est.)", "n", "start")
    d.text(d.x(ZONE_W + 4.5), d.y(V(ZONE_Z0)) + 4, f"zone bottom {ZONE_Z0:g}″ (est.)", "n", "start")
    xs = (X1_CENTRE, X1_CENTRE + RAIL_SPACING)
    mid = ZONE_W / 2
    for k in range(N):                      # front tubes alternate 2-piece and 4-piece
        t = T2 if (k % 2 == 0) else T4
        cx, cz = tube_centre(k, t["D"], False)
        r = t["D"] / 2
        d.rect(mid - t["L"] / 2, V(cz + r), mid + t["L"] / 2, V(cz - r), "t2" if t is T2 else "t4")
    for x in xs:                            # backer, then the module stack seen end-on with slot mouths
        d.rect(x - BACKER_W / 2, V(Z_BTOP), x + BACKER_W / 2, V(Z_BOT), "face")
        d.rect(x - T_MOD / 2, V(Z_TOP), x + T_MOD / 2, V(Z_BOT), "wood")
        for k in range(N):
            q = slot_poly(k)
            d.rect(x - T_MOD / 2, V(q[2][1]), x + T_MOD / 2, V(q[1][1]), "slot")
        for k in range(1, N_MOD):           # the joints between modules
            d.line(x - T_MOD / 2, V(Z_BOT + k * PITCH_V), x + T_MOD / 2, V(Z_BOT + k * PITCH_V), "hid")
    d.rect(X1_MIN - BACKER_W / 2, V(Z_BTOP), X1_MIN + BACKER_W / 2, V(Z_BOT), "ghost")
    d.rect(X1_MAX + RAIL_SPACING - BACKER_W / 2, V(Z_BTOP), X1_MAX + RAIL_SPACING + BACKER_W / 2, V(Z_BOT), "ghost")
    d.rect((ZONE_W - CLEAT_L) / 2, V(Z_CT - 1.0), (ZONE_W + CLEAT_L) / 2, V(Z_CT - 2.75), "ghost")
    d.text(d.x(ZONE_W / 2), d.y(V(Z_CT - 4.2)), "wall cleat (dashed), behind the backers", "n")
    d.dim_h(xs[0], xs[1], d.y(V(Z_BOT)) + 28, f"rails {frac(RAIL_SPACING)} apart", d.y(V(Z_BOT)))
    d.dim_h(0, ZONE_W, d.y(V(Z_BOT)) + 58, f"{frac(ZONE_W)} between the tool wall and the door trim (stated)", d.y(V(Z_BOT)))
    d.dim_h(mid - T2["L"] / 2, mid + T2["L"] / 2, d.y(V(Z_BTOP)) - 22,
            f"7′ 2-piece tube {frac(T2['L'])}: {frac((ZONE_W - T2['L']) / 2)} to spare each end", d.y(V(Z_BTOP)))
    d.dim_v(V(Z_BTOP), V(Z_BOT), d.x(-8.5), f"{frac(H_BACKER)} backer", d.x(0))
    d.text(d.x(xs[0]), d.y(V(Z_BOT)) + 84, f"dashed backers: the cleat lets the pair slide from {X1_MIN - BACKER_W / 2:.1f}″ to {X1_MAX - BACKER_W / 2:.1f}″ off the tool wall", "n", "start")
    d.text(d.x(0), d.y(V(Z_BOT)) + 104, "blue = 4-piece, orange = 2-piece; the front tube is drawn, a second tube sits behind it at every level", "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-layout.svg"), "Wall zone with the rod-tube rack", EXTRA)


def rail():
    s = 11
    d = Drawing(int(60 * s), int((H_BACKER + 11) * s), 40, 40, s=s)
    d.text(d.w / 2, 24, f"One rail: {N_MOD} printed modules on a backer, {N} slots", "h")
    off = CLEAT_T + PLY
    Vv = lambda z: Z_BTOP - z + 2.0
    d.rect(-1.5, Vv(Z_BTOP + 1.0), 0, Vv(Z_BOT - 1), "gray")
    d.text(d.x(-0.75), d.y(Vv(Z_BTOP + 1.0)) - 6, "wall", "n")
    # French cleat pair, to the section in the plan view: wall cleat below, backer cleat above
    d.poly([(0, Vv(Z_CT - 1.75)), (CLEAT_T, Vv(Z_CT - 1.0)), (CLEAT_T, Vv(Z_CT - 2.75)), (0, Vv(Z_CT - 2.75))], "shelf")
    d.poly([(CLEAT_T, Vv(Z_CT - 1.0)), (0, Vv(Z_CT - 1.75)), (0, Vv(Z_CT)), (CLEAT_T, Vv(Z_CT))], "pull")
    d.rect(0, Vv(Z_BOT + SPACER_Z + SPACER_H), CLEAT_T, Vv(Z_BOT + SPACER_Z), "shelf")
    d.rect(CLEAT_T, Vv(Z_BTOP), off, Vv(Z_BOT), "face")
    for k in range(N_MOD):
        d.poly(module_poly_at(k, off, Vv), MODCLS[k % 2])
        d.text(d.x(off + 0.5) , d.y(Vv(Z_BOT + k * PITCH_V + PITCH_V / 2)) + 4, str(k + 1), "n")
        for h in HOLES_Z:                    # screw: the shank through the backer into the pilot
            zc = Z_BOT + k * PITCH_V + h
            d.rect(CLEAT_T, Vv(zc) - SC_SHANK / 2, off + PILOT_DEPTH - 0.04, Vv(zc) + SC_SHANK / 2, "pull")
    for k in range(N):
        for rear in (True, False):
            t = T4 if (k % 2 == 0) else T2
            cx, cz = tube_centre(k, t["D"], rear)
            circle(d, off + cx, Vv(cz), t["D"] / 2, "t4" if t is T4 else "t2")
    d.dim_v(Vv(Z_TOP), Vv(Z_BOT), d.x(off + D_R) + 40, f"{frac(H_STACK)} stack", d.x(off + D_R))
    d.dim_h(off, off + D_R, d.y(Vv(Z_BOT)) + 22, f"module {frac(D_R)} deep", d.y(Vv(Z_BOT)))
    d.dim_h(0, off + D_R, d.y(Vv(Z_BOT)) + 44, f"{frac(DEPTH)} from the wall", d.y(Vv(Z_BOT)))
    d.text(d.x(off + 0.3), d.y(Vv(Z_TOP + 1.0)), "3″ of backer above", "n", "start")
    d.text(d.x(off + 0.3), d.y(Vv(Z_TOP + 1.0)) + 13, "the top module", "n", "start")
    # detail of the top two slots, scaled up, to the right
    S2 = 30
    ox2, oy2 = d.x(off + D_R) + 130, d.y(Vv(za(N - 1) + HIGH + 1.2))
    def X(x): return ox2 + x * S2
    def Y(z): return oy2 + (za(N - 1) + HIGH + 1.2 - z) * S2
    for k in (N, N - 1):
        pts = " ".join(f"{X(x):.1f},{Y(Z_BOT + k * PITCH_V + z):.1f}" for x, z in MOD)
        d.add(f'<polygon class="{MODCLS[k % 2]}" points="{pts}"/>')
    for k in (N - 1,):
        for rear in (True, False):
            cx, cz = tube_centre(k, T4["D"], rear)
            d.add(f'<circle class="t4" cx="{X(cx):.1f}" cy="{Y(cz):.1f}" r="{T4["D"] / 2 * S2:.1f}"/>')
    base = Y(Z_BOT + (N - 1) * PITCH_V) + 40
    for i, line in enumerate((f"slot {frac(W_S)} wide × {frac(L_S)} long, {ALPHA:g}° down toward the wall",
                              f"finger {frac(WEB)} thick square to the floor; pitch {frac(PITCH_V)}",
                              "each module's finger is a slot's floor and the one below's ceiling",
                              "the rear tube rests on the slot's end; the front tube comes out first")):
        d.text(ox2 - 20, base + i * 18, line, "warn" if i == 3 else "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-rail.svg"), "Rail of printed modules on a backer, side view", EXTRA)


def plan():
    s = 11
    d = Drawing(int((ZONE_W + 24) * s), int(44 * s), 40, 80, s=s)
    d.text(d.w / 2, 24, "Plan: rails, cleat and the top-level tubes (looking down)", "h")
    d.rect(-4, -2, ZONE_W + 20, 0, "gray")
    for xs in range(0, int(ZONE_W) + 1, int(STUD_OC)):
        d.line(xs + 0.8, 0, xs + 0.8, DEPTH + 3, "stud")
    d.text(d.x(0.8), d.y(DEPTH + 4.5), f"studs probably {STUD_OC:g}″ on centre (find yours)", "n", "start")
    cl0 = (ZONE_W - CLEAT_L) / 2
    d.rect(cl0, 0, cl0 + CLEAT_L, CLEAT_T, "shelf")
    d.text(d.x(ZONE_W / 2), d.y(-0.8), f"wall (the {frac(CLEAT_L)} cleat, screwed to the studs, is the strip just below)", "n")
    xs2 = (X1_CENTRE, X1_CENTRE + RAIL_SPACING)
    for x in xs2:
        d.rect(x - BACKER_W / 2, CLEAT_T, x + BACKER_W / 2, CLEAT_T + PLY, "face")
        d.rect(x - T_MOD / 2, CLEAT_T + PLY, x + T_MOD / 2, DEPTH, "ma")
    k = N - 1
    for rear, label in ((True, "rear"), (False, "front")):
        cz_x = rail_x_to_wall(tube_centre(k, 3.0, rear)[0])
        t = T2 if (k % 2 == 0) else T4
        if rear:
            t = T4 if (k % 2 == 0) else T2
        r = t["D"] / 2
        d.rect(ZONE_W / 2 - t["L"] / 2, cz_x - r, ZONE_W / 2 + t["L"] / 2, cz_x + r, "t2" if t is T2 else "t4")
        d.text(d.x(ZONE_W / 2), d.y(cz_x) + 4, f"{label} tube, {frac(t['L'])}", "n")
    d.rect(ZONE_W, 0, ZONE_W + 3.5, DEPTH + 2, "trim")
    d.rect(-4, 0, 0, DEPTH + 2, "gray")
    d.dim_v(0, DEPTH, d.x(-6), f"{frac(DEPTH)}", d.x(0))
    d.dim_h(0, ZONE_W, d.y(DEPTH + 7), f"{frac(ZONE_W)}", d.y(DEPTH + 2))
    # section through the cleat, enlarged
    S2 = 36
    ox, oy = d.x(0) + 60, d.y(DEPTH + 11.5)
    def P(x, y): return f"{ox + x * S2:.1f},{oy + y * S2:.1f}"
    d.add(f'<rect class="gray" x="{ox - 0.6 * S2:.1f}" y="{oy:.1f}" width="{0.6 * S2:.1f}" height="{4.4 * S2:.1f}"/>')
    d.add(f'<polygon class="shelf" points="{P(0, 0.95)} {P(CLEAT_T, 0.2)} {P(CLEAT_T, 1.95)} {P(0, 1.95)}"/>')
    d.add(f'<polygon class="pull" points="{P(CLEAT_T, 0.2)} {P(0, 0.95)} {P(0, -0.8)} {P(CLEAT_T, -0.8)}"/>')
    d.add(f'<rect class="face" x="{ox + CLEAT_T * S2:.1f}" y="{oy - 1.6 * S2:.1f}" width="{PLY * S2:.1f}" height="{5.4 * S2:.1f}"/>')
    d.text(ox + 3.0 * S2, oy + 0.1 * S2, "section through the French cleat", "t", "start")
    d.text(ox + 3.0 * S2, oy + 0.7 * S2, "light: wall cleat, screwed to the studs (its slope rises away from the wall)", "n", "start")
    d.text(ox + 3.0 * S2, oy + 1.2 * S2, "dark: backer cleat on the backer; gravity pulls it down the slope into the wall", "n", "start")
    d.text(ox + 3.0 * S2, oy + 1.7 * S2, "a bottom spacer of the same thickness keeps the backer plumb", "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-plan.svg"), "Plan of the rod-tube wall rack", EXTRA)


def module():
    s = 62
    Vh = lambda z: PITCH_V - z
    d = Drawing(int((D_R + 9.0) * s), int((PITCH_V + 8.2) * s), 90, 100, s=s)
    d.text(d.w / 2, 26, f"One printed module (print {N_PRINT} of the same part): a back strip and a sloped finger", "h")
    d.poly([(x, Vh(z)) for x, z in MOD], "ma")
    # the pilot holes, drawn as blind bores from the back face
    for i, h in enumerate(HOLES_Z):
        d.rect(0, Vh(h) - SC_PILOT / 2, PILOT_DEPTH, Vh(h) + SC_PILOT / 2, "hole")
    # outside dimensions
    d.dim_h(0, D_R, d.y(Vh(0)) + 34, f"{frac(D_R)} deep", d.y(Vh(0)))
    d.dim_v(Vh(PITCH_V), Vh(0), d.x(-0.55), f"{frac32(PITCH_V)} band", d.x(0))
    d.dim_h(0, XS, d.y(Vh(PITCH_V)) - 30, f"strip {frac(XS)}", d.y(Vh(PITCH_V)))
    # finger thickness, square to the floor, at x = 5
    xf = 5.0
    zf = MOD[4][1] + (xf - MOD[4][0]) * TAN
    x2, z2 = xf + WEB * SIN, zf - WEB * COS
    d.add(f'<line class="dim" x1="{d.x(xf):.1f}" y1="{d.y(Vh(zf)):.1f}" x2="{d.x(x2):.1f}" y2="{d.y(Vh(z2)):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(d.x(xf) + 8, d.y(Vh(zf)) - 10, f"{frac(WEB)} square to the floor", "t", "start")
    d.text(d.x(D_R) - 4, d.y(Vh(MOD[3][1])) - 8, f"{ALPHA:g}° rise to the mouth", "n", "end")
    d.text(d.x(P1X + 0.25), d.y(Vh(MOD[4][1] + 0.05)) - 16, "slot end wall", "n", "start")
    # holes: numbered tags, explained in the legend below
    for i, h in enumerate(HOLES_Z):
        d.text(d.x(PILOT_DEPTH) + 14, d.y(Vh(h)) + 4, str(i + 1), "t", "start")
    base = d.y(Vh(0)) + 78
    legend = [f"pilot {i + 1}: blind hole 9/64″ × {frac(PILOT_DEPTH)} deep, {frac32(h)} up from the band's bottom, "
              f"{solid_depth(MOD, h) - PILOT_DEPTH:.2f}″ of plastic behind it" for i, h in enumerate(HOLES_Z)]
    for i, line in enumerate(legend):
        d.text(d.x(0), base + i * 20, line, "n", "start")
    base += 20 * len(legend) + 10
    for i, line in enumerate((f"Print with the plate flat on the bed ({frac(T_MOD)} thick), {WALLS} walls, {INFILL * 100:.0f}% infill, no supports.",
                              "ASA or PETG: not PLA, which creeps in a hot garage.",
                              f"Mass about {MOD_G_INFILL:.0f} g each at that infill ({MOD_G_SOLID:.0f} g solid, PETG) (est.).",
                              "Stacked, modules butt along the strip; the strip is exactly one pitch tall.",
                              "Print ONE, screw it to a scrap of backer, and hang 25 lb from the finger tip before printing the rest.")):
        d.text(d.x(0), base + i * 20, line, "warn" if i == 4 else "n", "start")
    # back face, to the right
    bx0 = d.x(D_R) + 90
    d.text(bx0, d.y(Vh(PITCH_V)) - 26, "back face (against the backer)", "n", "start")
    d.add(f'<rect class="ma" x="{bx0:.1f}" y="{d.y(Vh(PITCH_V)):.1f}" width="{T_MOD * s:.1f}" height="{PITCH_V * s:.1f}"/>')
    for h in HOLES_Z:
        d.add(f'<circle class="hole" cx="{bx0 + T_MOD * s / 2:.1f}" cy="{d.y(Vh(h)):.1f}" r="{SC_PILOT / 2 * s:.1f}"/>')
    d.add(f'<line class="dim" x1="{bx0:.1f}" y1="{d.y(Vh(0)) + 18:.1f}" x2="{bx0 + T_MOD * s:.1f}" y2="{d.y(Vh(0)) + 18:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(bx0 + T_MOD * s / 2, d.y(Vh(0)) + 36, frac(T_MOD), "t")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-module.svg"), "One printed module", EXTRA)


def drill_rows():
    return [tuple(k * PITCH_V + h for h in HOLES_Z) for k in range(N_MOD)]


def backer():
    s = 20
    Vb = lambda z: H_BACKER - z
    d = Drawing(int((BACKER_W + 24) * s), int((H_BACKER + 5.5) * s), 60, 60, s=s)
    d.text(d.w / 2, 24, f"Backer, seen from the BACK (the face against the wall): {frac(H_BACKER)} × {frac(BACKER_W)}", "h")
    d.rect(0, Vb(H_BACKER), BACKER_W, Vb(0), "face")
    cx = BACKER_W / 2
    d.line(cx, Vb(H_BACKER) - 0.3, cx, Vb(0) + 0.3, "hid")
    d.text(d.x(cx), d.y(Vb(H_BACKER)) - 8, "centre line", "n")
    for k in range(N_MOD + 1):                    # module bands
        d.line(-0.4, Vb(k * PITCH_V), BACKER_W + 0.4, Vb(k * PITCH_V), "ghost")
    for k, (z1, z2) in enumerate(drill_rows()):
        d.text(d.x(BACKER_W + 0.9), d.y(Vb(k * PITCH_V + PITCH_V / 2)) + 4, f"module {k + 1}", "t", "start")
        for z in (z1, z2):
            d.add(f'<circle class="head" cx="{d.x(cx):.1f}" cy="{d.y(Vb(z)):.1f}" r="{SC_HEAD / 2 * s:.1f}"/>')
            d.add(f'<circle class="hole" cx="{d.x(cx):.1f}" cy="{d.y(Vb(z)):.1f}" r="{SC_CLEAR / 2 * s:.1f}"/>')
            d.add(f'<line class="ext" x1="{d.x(cx) + SC_HEAD / 2 * s:.1f}" y1="{d.y(Vb(z)):.1f}" x2="{d.x(BACKER_W + 0.9) + 112:.1f}" y2="{d.y(Vb(z)):.1f}"/>')
            d.text(d.x(BACKER_W + 0.9) + 120, d.y(Vb(z)) + 4, f"{z:6.3f}″  ({frac32(z)})", "n", "start")
    # cleat and spacer, on the back face (dashed), and their screws from the front
    d.rect(0, Vb(Z_CT - Z_BOT), BACKER_W, Vb(Z_CT - Z_BOT - 1.75), "ghost")
    d.text(d.x(BACKER_W + 0.9), d.y(Vb(Z_CT - Z_BOT - 0.875)) + 4, "backer cleat (on the back, dashed)", "n", "start")
    d.rect(0, Vb(SPACER_Z + SPACER_H), BACKER_W, Vb(SPACER_Z), "ghost")
    d.text(d.x(BACKER_W + 0.9) + 120, d.y(Vb(SPACER_Z + SPACER_H / 2)) + 4, "bottom spacer (on the back, dashed)", "n", "start")
    for sx in (cx - CLEAT_SCREW_X, cx + CLEAT_SCREW_X):
        for zz in (Z_CT - Z_BOT - 0.5, SPACER_Z + SPACER_H / 2):
            d.add(f'<circle class="hole" cx="{d.x(sx):.1f}" cy="{d.y(Vb(zz)):.1f}" r="{SC_PILOT / 2 * s:.1f}"/>')
    d.text(d.x(0), d.y(Vb(0)) + 24, f"small circles: cleat and spacer screws, driven from the FRONT, ±{frac(CLEAT_SCREW_X)} off the centre line", "n", "start")
    d.text(d.x(0), d.y(Vb(0)) + 42, "large circles: #8 clearance 11/64″ with a countersink for the flat head, drilled from the back", "n", "start")
    d.text(d.x(0), d.y(Vb(0)) + 60, f"heights are from the backer's bottom edge; the stack's bottom edge sits on that edge", "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-backer.svg"), "Backer drilling sheet", EXTRA)


def report():
    print(f"Zone {ZONE_W:g} wide, {ZONE_Z0:g} to {TRACK_Z:g} up (est.); stack {Z_BOT:g} to {Z_TOP:.2f} = {H_STACK:.3f} tall; backer {H_BACKER:g} to {Z_BTOP:.2f}; backer top {TRACK_Z - Z_BTOP:.2f} under the track")
    print(f"Slot {W_S:g} wide x {L_S:g} long at {ALPHA:g} deg; module depth {D_R:g}; rack depth {DEPTH:.2f} from the wall")
    print(f"Pitch {PITCH_V:.4f} ({W_S + WEB:.2f} square to the floor); finger front {FINGER_V:.4f} vertical; mouth {mouth:.4f}; edge under slot 1 {EDGE:.4f}")
    print(f"Levels {N}; tubes {2 * N}; modules per rail {N_MOD}; modules {N_PRINT} (10-module option: leave off the top one of each rail)")
    print(f"Gap between tubes of neighbouring slots (3.00 dia): {pair_gap:.2f}")
    print(f"Top tube top {top_tube:.2f}; rear tube back {rear_back:.2f} from the wall; front tube front {front_tube_front:.2f}")
    print(f"Overhang beyond a rail: 4-piece {OVERHANG_4:.2f}, 2-piece {OVERHANG_2:.2f}; tube spare in zone {(ZONE_W - T2['L']) / 2:.2f} each end")
    print(f"Rail centre x1 range {X1_MIN:.2f} to {X1_MAX:.2f}; centred {X1_CENTRE:.2f}; left backer edge {X1_CENTRE - BACKER_W / 2:.2f}")
    print(f"Module: area {MOD_AREA:.3f} in2, volume {MOD_VOL_IN3 * IN3_TO_CM3:.1f} cm3; solid {MOD_G_SOLID:.0f} g; {WALLS} walls + {INFILL * 100:.0f}% infill {MOD_G_INFILL:.0f} g; all {N_PRINT}: {N_PRINT * MOD_G_INFILL / 1000:.2f} kg ({N_PRINT * MOD_G_SOLID / 1000:.2f} kg solid); 10 modules {10 * MOD_G_INFILL / 1000:.2f} kg")
    print(f"Weights (est.): tubes {TUBES_LB:.0f} lb, rails {RAIL_LB:.1f}, cleat {CLEAT_LB:.1f}, total {TOTAL_LB:.0f}; lever {LEVER:.2f}\"; pull at the cleat {PULL_LB:.1f} lb;"
          f" {PER_SCREW_LB:.0f} lb per screw with {SCREWS_MIN} screws")
    print(f"Finger bending ({WALLS} walls of {NOZZLE} mm, infill ignored): shell carries {SHELL_FRAC * 100:.0f}% of the solid I; S {S_EFF:.4f} in3; arms {ARMS[0]:.2f}, {ARMS[1]:.2f} in; M {M_F:.2f} lb-in")
    print(f"   stress under the tubes {FINGER_PSI:.0f} psi of an assumed {ULT_PRINT_PSI:.0f} (1 in {ULT_PRINT_PSI / FINGER_PSI:.0f}); tip sag {FINGER_SAG * 25.4:.2f} mm; tip load to break it {TIP_FAIL_LB:.0f} lb (est.)")
    print(f"Screws: #8 x 1-1/4; engagement {ENGAGE:.2f} in; pilots at {HOLES_Z[0]} and {HOLES_Z[1]} in, {PILOT_DEPTH} deep; plastic behind: " + ", ".join(f"{x:.2f}" for x in HOLE_SHELL) + " in")
    print(f"   joint moment {M_JOINT:.1f} lb-in -> {T_UPPER:.1f} lb on the upper screw; pull-out {PULLOUT_LB:.0f} lb (est.) = {PULL_MARGIN:.1f}x; a yank at the finger tip that pulls it out: {TIP_PULL_LB:.0f} lb (est.)")
    print("Backer drilling (heights from the backer's bottom edge):")
    for k, (z1, z2) in enumerate(drill_rows(), 1):
        print(f"   module {k}: {z1:.3f} ({frac32(z1)})   {z2:.3f} ({frac32(z2)})")
    print(f"   cleat top {Z_CT - Z_BOT:.3f} up the backer; cleat bottom {CLEAT_ZB:.3f}; stack top {H_STACK:.3f}; spacer {SPACER_Z}..{SPACER_Z + SPACER_H}")
    print("Levels and tubes, stack height needed:")
    for n in range(3, N_FIT + 1):
        print(f"   {n} levels = {2 * n} tubes, {n + 1} modules per rail, {2 * (n + 1)} to print, stack {(n + 1) * PITCH_V:.2f}\" tall")
    print("Cut list:")
    for c in CUTS:
        print("  ", c)
    print("Bill of materials:")
    for item, q, c in BOM:
        print(f"   {q:>3} x ${c:5.2f}  {item}")
    print(f"   total ${BOM_TOTAL:.2f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    layout()
    rail()
    plan()
    module()
    backer()
    report()


if __name__ == "__main__":
    main()
