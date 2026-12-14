#!/usr/bin/env python3
"""Drawings for the gravity water-filter floor stand, Prouve study (BOROUX 3-Gallon class filters).

TWO "COMPAS" LEG FRAMES, ONE EACH SIDE, CARRYING A FOLDED-STEEL CRADLE.
Each side frame is a pair of tapered oak legs set as an inverted V (deep at the top, slim at the
foot), tied near the floor by a Domino'd rail, and clasped at the top by a bent-steel "crown": a
U channel whose two gusset flanges are bolted through both leg tops. A laser-cut, four-side-folded
steel tray (the cradle) sits on the two crowns and is bolted to them through its deep end flanges;
the filter stands on the tray. A low oak stretcher Domino'd between the two tie rails makes an H at
the floor, and an oak tumbler shelf hangs between the two front legs on two bent-steel gusset
brackets with visible bolts.

Usage: python3 tools/woodworking/water_filter_stand_prouve_drawings.py
Writes public/static/woodworking/water-stand-prouve-*.svg
Geometry is in inches. x = left/right (the two frames stand at x = +/-XF), y = back(-)/front(+)
(the spigot faces +y), z = up from the floor. Edit the constants and re-run; the drawings, the
assertions and the numbers printed at the end come from the same constants. The tables on the plan
page are written by hand, so update them after a re-run.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing


def frac(v):
    """Inches -> a label such as 13⅜″ or 12 11/16″ (a space keeps sixteenths readable after a whole number)."""
    glyph = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
             9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}
    neg = v < 0
    whole, rem = divmod(round(abs(v) * 16), 16)
    if rem == 0:
        s = f"{whole}″"
    else:
        g = glyph[rem]
        s = (f"{whole}" + (" " if "/" in g else "") if whole else "") + g + "″"
    return ("-" if neg else "") + s


def dec(v):
    """Steel dimensions go to the laser shop in decimal inches."""
    return f"{v:.3f}″"


OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
MM = 1 / 25.4

# ---- the one hard requirement -------------------------------------------------
BASE_Z = 20.75                 # top of the steel cradle = underside of the filter body (owner's figure)

# ---- sheet steel (laser-cut and press-brake bent by an online shop) ----------
T = 0.120                      # 11 ga (0.120″, about 3.0 mm) hot- or cold-rolled mild steel
R_IN = 0.120                   # inside bend radius = 1 T (check the shop's bend table for 11 ga)
K_FACTOR = 0.42                # bend allowance K factor (est.; the shop recomputes it from its own tooling)
MIN_FLANGE = 0.375             # shortest flange to the outside of the bend a brake can hold at 11 ga (est.)

# ---- side frames ("Compas" legs) ------------------------------------------------
LEG_T = 1.25                   # leg thickness (x): 6/4 oak milled to 1¼
XF = 8.25                      # each frame's centre plane, x = +/-XF; sets the side-to-side tip angle
GAP_TOP = 0.25                 # shadow gap between the front and back leg tops under the crown
LEG_TOP_W = 3.5                # horizontal width of a leg's level top cut (deep where the bending is)
FOOT_Y = 10.5                  # outside of the feet, front and back; sets the front-to-back tip angle
FOOT_W = 1.75                  # horizontal width of a leg's level foot cut (slim at the floor)

# ---- crown: U channel clasping the two leg tops of one frame --------------------
CROWN_CLR = 1 / 32             # leg thickness + this = inside width of the U
CROWN_D = 4.0                  # flange depth, from the top of the web down
CROWN_INSET = 1 / 16           # flange edges sit this far inside the legs' outer edges (wood stands proud)
CROWN_BOLTS = (1.875, 3.25)      # bolt rows, inches below the leg top, on each leg's centreline

# ---- cradle: four-side folded tray, flanges down --------------------------------
PLATE_D = 10.25                # front-to-back, outside
PLATE_FB = 1.25                # front and back flanges, outside depth
PLATE_END = 2.75               # end flanges (bolted to the crowns), outside depth
RELIEF = 0.12                  # square corner relief at each bend intersection

# ---- bolts ------------------------------------------------------------------------
BOLT_D = 0.25                  # 1/4-20 hex bolts, heads outside
HOLE_D = 0.281                 # 9/32 clearance holes in the steel and the wood
WASHER_T, NUT_H = 0.065, 0.30  # SAE flat washer, nylon-insert lock nut (approx.)

# ---- low tie rails and H stretcher (oak, Domino'd) ------------------------------
TIE_TOP, TIE_H, TIE_T = 6.5, 2.5, 1.25     # tie rail between each frame's legs, flush with the leg faces
STR_T = 1.0                                # stretcher thickness (y); same height as the ties, tops flush

# ---- tumbler shelf on two bent-steel gusset brackets -----------------------------
SHELF_TOP = 12.5
SHELF_T = 0.75
SHELF_FRONT_OVH = 0.25         # shelf front edge beyond the bracket tip
BR_DEPTH = 3.25                # bracket vertical leaf, below the shelf underside
BR_LEAF = 1.0                  # bracket horizontal leaf (under the shelf), outside width
BR_FRONT = 9.25                # bracket tip, y
BR_MARGIN = 0.25               # leaf edges this far inside the leg's edges where they lie on the leg
BR_BOLTS = (1.0, 2.5)          # bolt rows below the shelf underside, on the leg centreline
BR_SCREW_IN = 1.0              # #8 screws up into the shelf, this far in from each end of the leaf

# ---- Festool Domino ---------------------------------------------------------------
DOM_T, DOM_W, DOM_PITCH = 8 * MM, 22 * MM, 30 * MM    # 8x40: 8 mm thick, ~22 mm wide; two stacked 30 mm apart
DOM_LEG = 20 * MM              # depth into a leg's inside edge (and 20 mm into the tie's end)
DOM_TIE, DOM_STR = 15 * MM, 25 * MM   # stretcher joint: 15 mm into the tie's face, 25 mm into the stretcher end

# ---- the filter, tumbler and loads (est. unless noted) ----------------------------
GHOST_D, GHOST_H = 9.5, 23.0   # BOROUX 3-Gallon: base limit 9½″ (maker), 23″ tall (derived)
SPIGOT_OUT = 2.6               # nozzle reach from the body (est.)
SPIGOT_UP = 0.25               # nozzle underside above the filter base (maker: spigot 34″ on a 33¾″ base)
CUP_D, CUP_H = 3.3, 7.5        # 30 oz tumbler (est.)
CUP_BACK = 0.2                 # cup centre this far inboard of the nozzle
FILTER_LB = 35.0               # full 3-Gallon with water (est.)
FILTER_COM = 10.25             # its centre of mass above its base (est.): about 31″ above the floor
TIP_MIN = 15.0                 # degrees, worst axis, full filter, stand's own weight ignored
OAK_LB_IN3 = 47 / 1728         # white oak, about 47 lb/ft³ (est.)
STEEL_LB_IN3 = 0.2836

MODELS = [  # name, base diameter, height with lid (maker figures, rounded; measure yours)
    ("BOROUX 1.8-Gallon", 9.5, 17.5),
    ("BOROUX 3-Gallon", 9.5, 23.0),
    ("Travel Berkey", 7.5, 18.0),
    ("Big Berkey", 8.5, 19.25),
    ("Royal Berkey", 9.5, 23.0),
    ("Imperial Berkey", 10.0, 26.0),
    ("British Berkefeld 8.5 L", 10.25, 19.3),
    ("British Berkefeld 12 L", 9.7, 23.75),
    ("Crown Berkey", 11.0, 30.0),
]

# ===========================================================================
# derived geometry
# ===========================================================================
ZT = BASE_Z - 2 * T                           # leg tops: under the crown web and the cradle
IN_TOP, OUT_TOP = GAP_TOP / 2, GAP_TOP / 2 + LEG_TOP_W
IN_FOOT, OUT_FOOT = FOOT_Y - FOOT_W, FOOT_Y
SLOPE_IN = (IN_FOOT - IN_TOP) / ZT            # horizontal run per inch of height, inside edge
SLOPE_OUT = (OUT_FOOT - OUT_TOP) / ZT
TH_IN, TH_OUT = math.atan(SLOPE_IN), math.atan(SLOPE_OUT)
BA = math.pi / 2 * (R_IN + K_FACTOR * T)      # bend allowance, one 90 degree bend
SB = T + R_IN                                 # setback: outside corner to bend tangent


def inner(z):
    """y of a front leg's inside edge at height z (the back legs mirror it)."""
    return IN_TOP + SLOPE_IN * (ZT - z)


def outer(z):
    return OUT_TOP + SLOPE_OUT * (ZT - z)


def yc(z):
    """y of the leg's centreline at height z (bolt holes go on it)."""
    return (inner(z) + outer(z)) / 2


def leg_yz(sg=1):
    """Leg outline in its own plane (y, z): level top and foot."""
    return [(sg * inner(ZT), ZT), (sg * outer(ZT), ZT), (sg * outer(0), 0.0), (sg * inner(0), 0.0)]


X_LEG_IN, X_LEG_OUT = XF - LEG_T / 2, XF + LEG_T / 2
X_CR_IN0 = X_LEG_IN - CROWN_CLR / 2 - T        # crown inner flange, x range [X_CR_IN0, X_CR_IN0 + T]
X_CR_OUT0 = X_LEG_OUT + CROWN_CLR / 2          # crown outer flange, x range [X_CR_OUT0, X_CR_OUT0 + T]
CROWN_W_OUT = LEG_T + CROWN_CLR + 2 * T
Z_CR_BOT = ZT + T - CROWN_D
PX = X_CR_OUT0 + 2 * T                         # cradle half-width, outside of its end flanges
PY = PLATE_D / 2
ZB_SH = SHELF_TOP - SHELF_T                    # shelf underside = top of the brackets' horizontal leaves
X_BR = X_LEG_IN - T                            # bracket vertical leaf, x range [X_BR, X_LEG_IN]
SHELF_L = 2 * (X_BR - 1 / 32)                  # between the two brackets' vertical leaves, 1/32 slack each end
STR_L = 2 * (XF - TIE_T / 2)


def crown_half(z):
    """Half-length (y) of a crown flange at height z: it follows the legs' outer edges, set in a little."""
    return outer(min(z, ZT)) - CROWN_INSET


def br_back(z):
    return inner(z) + BR_MARGIN


def br_front(z):
    """Bracket's front edge: a straight gusset line from its tip on the shelf down to the leg's outer edge."""
    zl = ZB_SH - BR_DEPTH
    yl = outer(zl) - BR_MARGIN
    return yl + (BR_FRONT - yl) * (z - zl) / BR_DEPTH


def br_yz():
    zl = ZB_SH - BR_DEPTH
    return [(br_back(ZB_SH), ZB_SH), (BR_FRONT, ZB_SH), (br_front(zl), zl), (br_back(zl), zl)]


SHELF_Y0, SHELF_Y1 = br_back(ZB_SH), BR_FRONT + SHELF_FRONT_OVH


def nozzle():
    return GHOST_D / 2 + SPIGOT_OUT, BASE_Z + SPIGOT_UP


def cup_y():
    return nozzle()[0] - CUP_BACK


def tie_len(z):
    return 2 * inner(z)


def leg_blank():
    """The leg drawn on a blank whose jointed edge is the leg's outer edge: (width, length) of that blank."""
    ax, az = outer(ZT) - outer(0), ZT
    L = math.hypot(ax, az)
    ux, uz = ax / L, az / L
    pts = leg_yz()
    along = [(y - outer(0)) * ux + z * uz for y, z in pts]
    perp = [abs((y - outer(0)) * uz - z * ux) for y, z in pts]
    return max(perp), max(along) - min(along)


def leg_perp_w(z):
    """Leg width measured square to its inside edge, at height z."""
    return (outer(z) - inner(z)) * math.cos(TH_IN)


def pt_line(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    return abs((bx - ax) * (ay - py) - (ax - px) * (by - ay)) / math.hypot(bx - ax, by - ay)


def min_edge(p, poly):
    return min(pt_line(p, poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly)))


def crown_holes():
    """(y, z) of the crown bolts on one frame: two per leg."""
    return [(sg * yc(ZT - b), ZT - b) for sg in (-1, 1) for b in CROWN_BOLTS]


def br_holes():
    return [(yc(ZB_SH - b), ZB_SH - b) for b in BR_BOLTS]


def crown_flange_yz():
    """Crown flange outline in (y, z)."""
    return [(-crown_half(ZT), ZT + T), (crown_half(ZT), ZT + T), (crown_half(Z_CR_BOT), Z_CR_BOT), (-crown_half(Z_CR_BOT), Z_CR_BOT)]


# ---- flat patterns: (u, v) in inches, u across the bends --------------------------
def crown_flat():
    web = CROWN_W_OUT / 2 - SB
    u0 = web + BA
    ue = u0 + (CROWN_D - SB)
    h1, hb = crown_half(ZT), crown_half(Z_CR_BOT)
    outline = [(-ue, -hb), (-u0, -h1), (u0, -h1), (ue, -hb), (ue, hb), (u0, h1), (-u0, h1), (-ue, hb)]
    holes = []
    for y, z in crown_holes():
        d = (ZT + T) - z
        for s in (-1, 1):
            holes.append((s * (u0 + d - SB), y))
    bends = [(-web, -web - BA), (web, web + BA)]
    return outline, holes, bends, (2 * ue, 2 * hb)


def plate_flat():
    cx, cy, r = PX - SB, PY - SB, RELIEF
    ue = cx + BA + (PLATE_END - SB)
    vf = cy + BA + (PLATE_FB - SB)
    a, b = cx - r, cy - r
    outline = [(-a, vf), (a, vf), (a, b), (ue, b), (ue, -b), (a, -b), (a, -vf), (-a, -vf), (-a, -b), (-ue, -b), (-ue, b), (-a, b)]
    holes = []
    for y, z in crown_holes():
        if z < BASE_Z - PLATE_END:
            continue
        d = BASE_Z - z
        for s in (-1, 1):
            holes.append((s * (cx + BA + d - SB), y))
    return outline, holes, (cx, cy), (2 * ue, 2 * vf)


def bracket_flat():
    """u = along the bracket (y), v = across the bend: v = 0 at the vertical leaf's bend tangent,
    positive down the vertical leaf; the horizontal leaf is at negative v past the bend zone."""
    zt = ZB_SH - SB
    zl = ZB_SH - BR_DEPTH
    vl = BR_DEPTH - SB
    vh = -BA - (BR_LEAF - SB)
    y0, y1 = br_back(zt), br_front(zt)
    outline = [(y0, vh), (y1, vh), (y1, 0.0), (br_front(zl), vl), (br_back(zl), vl), (y0, 0.0)]
    holes = [(y, ZB_SH - z - SB) for y, z in br_holes()]
    screws = [(y0 + BR_SCREW_IN, (vh - BA) / 2), (y1 - BR_SCREW_IN, (vh - BA) / 2)]
    return outline, holes, screws, (-BA, 0.0)


EXTRA = """
<style>
  .post{fill:#d9b07a;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .ap{fill:#ecd2ac;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .shelfp{fill:#e6c79c;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .steel{fill:#4d5257;stroke:#1d2023;stroke-width:1.2;stroke-linejoin:round}
  .steel2{fill:#6b7177;stroke:#1d2023;stroke-width:1.2;stroke-linejoin:round}
  .flat{fill:#dfe3e7;stroke:#1d2023;stroke-width:1.3;stroke-linejoin:round}
  .bend{stroke:#b0452b;stroke-width:1;stroke-dasharray:8 3 2 3;fill:none}
  .bolt{fill:#1d2023;stroke:#000;stroke-width:.6}
  .hole{fill:#fff;stroke:#1d2023;stroke-width:1}
  .ghost{fill:#eef1f4;fill-opacity:.55;stroke:#6b7885;stroke-width:1.2;stroke-dasharray:6 4}
  .cup{fill:none;stroke:#b0452b;stroke-width:1.2;stroke-dasharray:3 3}
  .ctr{stroke:#999;stroke-width:.8;stroke-dasharray:10 3 2 3}
  .cut{fill:#fff;stroke:#4a3320;stroke-width:1.3}
  .blank{fill:none;stroke:#9a8a7a;stroke-width:1;stroke-dasharray:3 3}
</style>
"""

# ===========================================================================
# Elevations
# ===========================================================================
def elevations(path):
    S = 10
    zmax = BASE_Z + GHOST_H + 2.5
    W, HGT = 1120, int(zmax * S + 290)
    d = Drawing(W, HGT, 280, 70, s=S)
    zy = lambda z: zmax - z
    SX = 54.0                                    # the side view's centre, inches right of the front view's
    d.text(20, 26, f"Prouvé-study stand — elevations (1 in = {S} px)", "h", "start")
    fl = d.y(zy(0))
    d.add(f'<line class="floor" x1="{d.x(-14):.1f}" y1="{fl:.1f}" x2="{d.x(SX + 16):.1f}" y2="{fl:.1f}"/>')
    nz_y, nz_z = nozzle()
    zl = ZB_SH - BR_DEPTH

    # ---- FRONT (from the spigot side): the two frames are seen edge-on --------------------
    d.text(d.x(0), d.y(zy(zmax - 0.4)), "FRONT, from the spigot side", "h")
    d.rect(-STR_L / 2, zy(TIE_TOP), STR_L / 2, zy(TIE_TOP - TIE_H), "ap")
    for sg in (-1, 1):
        lo, hi = sorted((sg * X_LEG_IN, sg * X_LEG_OUT))
        d.rect(lo, zy(ZT), hi, zy(0), "post")
        for x0 in (X_CR_IN0, X_CR_OUT0):
            a, b = sorted((sg * x0, sg * (x0 + T)))
            d.rect(a, zy(ZT + T), b, zy(Z_CR_BOT), "steel")
        a, b = sorted((sg * X_CR_IN0, sg * (X_CR_OUT0 + T)))
        d.rect(a, zy(ZT + T), b, zy(ZT), "steel")
        a, b = sorted((sg * X_BR, sg * X_LEG_IN))
        d.rect(a, zy(ZB_SH), b, zy(zl), "steel2")
        a, b = sorted((sg * (X_LEG_IN - BR_LEAF), sg * X_LEG_IN))
        d.rect(a, zy(ZB_SH), b, zy(ZB_SH - T), "steel2")
        a, b = sorted((sg * (PX - T), sg * PX))
        d.rect(a, zy(BASE_Z), b, zy(BASE_Z - PLATE_END), "steel")
    d.rect(-SHELF_L / 2, zy(SHELF_TOP), SHELF_L / 2, zy(ZB_SH), "shelfp")
    d.rect(-(PX - SB), zy(BASE_Z), PX - SB, zy(BASE_Z - PLATE_FB), "steel2")
    d.rect(-PX, zy(BASE_Z), PX, zy(BASE_Z - T), "steel")
    d.rect(-GHOST_D / 2, zy(BASE_Z + GHOST_H), GHOST_D / 2, zy(BASE_Z), "ghost")
    d.rect(-CUP_D / 2, zy(SHELF_TOP + CUP_H), CUP_D / 2, zy(SHELF_TOP), "cup")
    d.add(f'<circle class="bolt" cx="{d.x(0):.1f}" cy="{d.y(zy(nz_z + 0.35)):.1f}" r="{0.4 * S:.1f}"/>')
    d.text(d.x(0), d.y(zy(BASE_Z + GHOST_H / 2)), "BOROUX 3-gal", "n")
    d.text(d.x(0), d.y(zy(BASE_Z + GHOST_H / 2)) + 14, f"base ⌀{frac(GHOST_D)} × {frac(GHOST_H)}", "n")
    d.text(d.x(0), d.y(zy(SHELF_TOP + CUP_H / 2)), "30 oz", "n")
    # dimensions, front view
    xr = d.x(PX) + 36
    d.dim_v(zy(BASE_Z), zy(0), xr, f"{frac(BASE_Z)} filter base", pxo=d.x(PX) + 4, left=False)
    d.dim_v(zy(BASE_Z + GHOST_H), zy(0), xr + 38, f"{frac(BASE_Z + GHOST_H)} overall with filter", pxo=d.x(GHOST_D / 2) + 4, left=False)
    xl = d.x(-PX) - 30
    d.dim_v(zy(SHELF_TOP), zy(0), xl, f"{frac(SHELF_TOP)} shelf top", pxo=d.x(-X_LEG_IN) - 4)
    d.dim_v(zy(nz_z), zy(SHELF_TOP), xl - 36, f"{frac(nz_z - SHELF_TOP)} clear", pxo=d.x(-CUP_D / 2) - 4)
    d.dim_v(zy(TIE_TOP), zy(0), xl - 72, f"{frac(TIE_TOP)} H top", pxo=d.x(-X_LEG_OUT) - 4)
    yb = fl + 30
    d.dim_h(-PX, PX, yb, f"{frac(2 * PX)} cradle", pyo=d.y(zy(BASE_Z - PLATE_END)), below=True)
    d.dim_h(-X_LEG_OUT, X_LEG_OUT, yb + 32, f"{frac(2 * X_LEG_OUT)} outside the feet", pyo=fl, below=True)
    d.dim_h(-X_LEG_IN, X_LEG_IN, yb + 64, f"{frac(2 * X_LEG_IN)} between the frames", pyo=fl, below=True)

    # ---- SIDE (from the right): one Compas frame face-on, spigot to the right --------------
    d.text(d.x(SX), d.y(zy(zmax - 0.4)), "SIDE, from the right (front to the right)", "h")
    d.rect(SX + SHELF_Y0, zy(SHELF_TOP), SX + SHELF_Y1, zy(ZB_SH), "shelfp")
    d.poly([(SX + y, zy(z)) for y, z in br_yz()], "steel2")
    d.poly([(SX - inner(TIE_TOP), zy(TIE_TOP)), (SX + inner(TIE_TOP), zy(TIE_TOP)),
            (SX + inner(TIE_TOP - TIE_H), zy(TIE_TOP - TIE_H)), (SX - inner(TIE_TOP - TIE_H), zy(TIE_TOP - TIE_H))], "ap")
    for sg in (-1, 1):
        d.poly([(SX + y, zy(z)) for y, z in leg_yz(sg)], "post")
    d.poly([(SX + y, zy(z)) for y, z in crown_flange_yz()], "steel")
    d.rect(SX - PY, zy(BASE_Z), SX + PY, zy(BASE_Z - PLATE_FB), "steel2")
    d.rect(SX - (PY - SB - RELIEF), zy(BASE_Z), SX + (PY - SB - RELIEF), zy(BASE_Z - PLATE_END), "steel")
    for y, z in crown_holes() + br_holes():
        d.add(f'<circle class="bolt" cx="{d.x(SX + y):.1f}" cy="{d.y(zy(z)):.1f}" r="{0.22 * S:.1f}"/>')
    d.rect(SX - GHOST_D / 2, zy(BASE_Z + GHOST_H), SX + GHOST_D / 2, zy(BASE_Z), "ghost")
    d.add(f'<line x1="{d.x(SX + GHOST_D / 2):.1f}" y1="{d.y(zy(nz_z + 0.35)):.1f}" x2="{d.x(SX + nz_y):.1f}" '
          f'y2="{d.y(zy(nz_z + 0.35)):.1f}" stroke="#1d2023" stroke-width="7"/>')
    cy_ = cup_y()
    d.rect(SX + cy_ - CUP_D / 2, zy(SHELF_TOP + CUP_H), SX + cy_ + CUP_D / 2, zy(SHELF_TOP), "cup")
    d.text(d.x(SX), d.y(zy(BASE_Z + GHOST_H / 2)), "BOROUX 3-gal", "n")
    d.leader(d.x(SX + crown_half(Z_CR_BOT)) - 6, d.y(zy(Z_CR_BOT + 0.6)), d.x(SX + FOOT_Y) + 6, d.y(zy(Z_CR_BOT + 0.6)) + 6, "steel crown, bolted")
    d.leader(d.x(SX + PY), d.y(zy(BASE_Z - 0.5)), d.x(SX + FOOT_Y) + 6, d.y(zy(BASE_Z - 0.5)) - 14, "folded-steel cradle")
    d.leader(d.x(SX + br_front(zl + 1)), d.y(zy(zl + 1)), d.x(SX + FOOT_Y) + 6, d.y(zy(zl + 1)) + 22, "gusset bracket")
    d.leader(d.x(SX + inner(TIE_TOP - 1)) - 10, d.y(zy(TIE_TOP - 1)), d.x(SX + FOOT_Y) + 6, d.y(zy(TIE_TOP - 1)) + 34, "tie rail (Domino)")
    # dimensions, side view
    d.dim_h(SX - FOOT_Y, SX + FOOT_Y, yb, f"{frac(2 * FOOT_Y)} outside the feet", pyo=fl, below=True)
    d.dim_h(SX - PY, SX + PY, yb + 32, f"{frac(PLATE_D)} cradle", pyo=d.y(zy(BASE_Z - PLATE_FB)), below=True)
    d.dim_h(SX - OUT_TOP, SX + OUT_TOP, yb + 64, f"{frac(2 * OUT_TOP)} across the leg tops", pyo=d.y(zy(ZT)), below=True)
    xl2 = d.x(SX - FOOT_Y) - 24
    d.dim_v(zy(ZT), zy(0), xl2, f"{frac(ZT)} legs", pxo=d.x(SX - outer(ZT)) - 4)
    d.text(20, HGT - 50, f"Dashed grey = a BOROUX 3-Gallon (base ⌀{frac(GHOST_D)}, {frac(GHOST_H)} tall) standing on the cradle. Dashed red = a 30 oz tumbler on the shelf, under the spigot. "
           "Dark grey = 11 ga steel.", "n", "start")
    d.text(20, HGT - 34, f"Each side frame is two tapered oak legs, {frac(LEG_TOP_W)} wide at the top cut and {frac(FOOT_W)} at the foot, leaning "
           f"{math.degrees(TH_OUT):.1f}° (outer edge) and {math.degrees(TH_IN):.1f}° (inner edge) from vertical, top and foot cut level.", "n", "start")
    d.text(20, HGT - 18, "The steel crown clasps both leg tops with four bolts; the cradle's end flange laps the crown and shares its upper bolts. "
           "Bolt heads (black dots) are on the outside.", "n", "start")
    d.save(path, "Prouvé-study water-filter stand, front and side elevations", EXTRA)


# ===========================================================================
# Plan
# ===========================================================================
def plan(path):
    S = 22
    Wd, Hd = 940, 800
    d = Drawing(Wd, Hd, 420, 385, s=S)
    d.text(20, 26, f"Prouvé-study stand — plan, looking down (1 in = {S} px); front (spigot side) at the bottom", "h", "start")
    for sx in (-1, 1):                                   # legs: top face plus the outer face leaning out to the foot
        a, b = sorted((sx * X_LEG_IN, sx * X_LEG_OUT))
        for sy in (-1, 1):
            p, q = sorted((sy * inner(ZT), sy * outer(0)))
            d.rect(a, p, b, q, "post")
            d.line(a, sy * outer(ZT), b, sy * outer(ZT), "hid")
            p, q = sorted((sy * inner(0), sy * outer(0)))
            d.rect(a, p, b, q, "ap")                     # the foot
    d.rect(-SHELF_L / 2, SHELF_Y0, SHELF_L / 2, SHELF_Y1, "shelfp")
    for sx in (-1, 1):
        a, b = sorted((sx * X_BR, sx * X_LEG_IN))
        d.rect(a, SHELF_Y0, b, BR_FRONT, "steel2")
    d.rect(-PX, -PY, PX, PY, "flat")
    d.add(f'<rect class="hid" x="{d.x(-STR_L / 2):.1f}" y="{d.y(-STR_T / 2):.1f}" width="{STR_L * S:.1f}" height="{STR_T * S:.1f}"/>')
    for v in (-(PX - SB), PX - SB):
        d.line(v, -PY, v, PY, "bend")
    for v in (-(PY - SB), PY - SB):
        d.line(-PX, v, PX, v, "bend")
    for sx in (-1, 1):
        a, b = sorted((sx * X_CR_IN0, sx * (X_CR_OUT0 + T)))
        d.add(f'<rect class="hid" x="{d.x(a):.1f}" y="{d.y(-crown_half(ZT)):.1f}" width="{(b - a) * S:.1f}" height="{2 * crown_half(ZT) * S:.1f}"/>')
        for y, z in crown_holes():
            if z >= BASE_Z - PLATE_END:
                d.add(f'<circle class="bolt" cx="{d.x(sx * (PX + 0.15)):.1f}" cy="{d.y(y):.1f}" r="4"/>')
    d.add(f'<circle class="ghost" cx="{d.x(0):.1f}" cy="{d.y(0):.1f}" r="{GHOST_D / 2 * S:.1f}"/>')
    for k in range(4):
        a = math.radians(45 + 90 * k)
        r = GHOST_D / 2 + 0.3
        d.add(f'<circle fill="#b58a5a" stroke="#4a3320" cx="{d.x(r * math.cos(a)):.1f}" cy="{d.y(r * math.sin(a)):.1f}" r="5"/>')
    d.text(d.x(0), d.y(-2.4), "filter on the cradle", "t")
    d.text(d.x(0), d.y(-2.4) + 15, f"base ⌀{frac(GHOST_D)}", "n")
    nz_y = nozzle()[0]
    d.add(f'<line x1="{d.x(0):.1f}" y1="{d.y(GHOST_D / 2):.1f}" x2="{d.x(0):.1f}" y2="{d.y(nz_y):.1f}" stroke="#1d2023" stroke-width="7"/>')
    d.add(f'<circle class="cup" cx="{d.x(0):.1f}" cy="{d.y(cup_y()):.1f}" r="{CUP_D / 2 * S:.1f}"/>')
    d.text(d.x(0) + CUP_D / 2 * S + 6, d.y(cup_y()) + 4, "cup", "n", "start")
    d.text(d.x(-SHELF_L / 2 + 0.4), d.y(SHELF_Y1 - 0.5), "shelf", "n", "start")
    d.dim_h(-PX, PX, d.y(-FOOT_Y) - 26, f"{frac(2 * PX)} cradle (outside the end flanges)", pyo=d.y(-PY))
    d.dim_h(-X_LEG_OUT, X_LEG_OUT, d.y(FOOT_Y) + 30, f"{frac(2 * X_LEG_OUT)} outside the feet", pyo=d.y(FOOT_Y), below=True)
    d.dim_h(-SHELF_L / 2, SHELF_L / 2, d.y(FOOT_Y) + 62, f"{frac(SHELF_L)} shelf", pyo=d.y(SHELF_Y1), below=True)
    xr = d.x(PX) + 50
    d.dim_v(-PY, PY, xr, f"{frac(PLATE_D)} cradle", pxo=d.x(PX) + 4, left=False)
    d.dim_v(-FOOT_Y, FOOT_Y, xr + 44, f"{frac(2 * FOOT_Y)} outside the feet", pxo=d.x(X_LEG_OUT) + 4, left=False)
    d.dim_v(SHELF_Y0, SHELF_Y1, d.x(-PX) - 40, f"{frac(SHELF_Y1 - SHELF_Y0)}", pxo=d.x(-SHELF_L / 2) - 4)
    d.text(20, Hd - 52, "Two side frames (legs shown with the outer faces leaning out to the feet) carry the cradle on their steel crowns (dashed, under it). "
           "Dash-dot red = the cradle's bend lines.", "n", "start")
    d.text(20, Hd - 36, "The H stretcher (dashed) joins the two tie rails near the floor. The shelf hangs between the front legs on two steel brackets; "
           "the spigot points at it.", "n", "start")
    d.text(20, Hd - 20, "Brown dots: four cork stops glued to the cradle just outside the base ring. Black dots: the bolts through the cradle's end flanges.", "n", "start")
    d.save(path, "Prouvé-study water-filter stand, plan view", EXTRA)


# ===========================================================================
# Parts / joinery sheet (wood)
# ===========================================================================
def _pg(d, pts, cls):
    d.add(f'<polygon class="{cls}" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')


def _mortise(d, p0, e, n, w, depth, cls="cut"):
    """Mortise outline in pixels: centred at p0 on an edge, e = unit along the edge, n = unit into the part (pixel scaled)."""
    a = (p0[0] - e[0] * w / 2, p0[1] - e[1] * w / 2)
    b = (p0[0] + e[0] * w / 2, p0[1] + e[1] * w / 2)
    _pg(d, [a, b, (b[0] + n[0] * depth, b[1] + n[1] * depth), (a[0] + n[0] * depth, a[1] + n[1] * depth)], cls)


def parts(path):
    d = Drawing(1120, 820, 0, 0, s=12)
    d.text(20, 26, "Prouvé-study stand — wood parts and joinery (oak)", "h", "start")
    sc, LX, LY = 13, 70, 92
    px = lambda y: LX + y * sc
    pz = lambda z: LY + (ZT - z) * sc
    d.text(LX - 40, LY - 30, f"LEG ×4, front leg shown (inside edge on the left; 1 in = {sc} px)", "h", "start")
    # blank, aligned to the outer edge
    bw, bl = leg_blank()
    ax, az = outer(ZT) - outer(0), ZT
    L = math.hypot(ax, az)
    u = (ax / L, az / L)
    n = (-u[1], u[0])
    O = (outer(0), 0.0)
    al = [(y - O[0]) * u[0] + z * u[1] for y, z in leg_yz()]
    a0, a1 = min(al) - 0.125, max(al) + 0.125
    corners = [(O[0] + a * u[0] + p * n[0], O[1] + a * u[1] + p * n[1]) for a, p in ((a0, 0), (a1, 0), (a1, bw + 0.06), (a0, bw + 0.06))]
    _pg(d, [(px(y), pz(z)) for y, z in corners], "blank")
    _pg(d, [(px(y), pz(z)) for y, z in leg_yz()], "post")
    # Domino mortises on the inside edge, at the tie rail
    zm = TIE_TOP - TIE_H / 2
    eu = (-math.sin(TH_IN), math.cos(TH_IN))        # up the inside edge, (y, z)
    for s in (-1, 1):
        zc = zm + s * DOM_PITCH / 2 * eu[1]
        p0 = (px(inner(zc)), pz(zc))
        _mortise(d, p0, (eu[0] * sc, -eu[1] * sc), (math.cos(TH_IN) * sc, -math.sin(TH_IN) * sc), DOM_W, DOM_LEG)
    for y, z in [h for h in crown_holes() if h[0] > 0] + br_holes():
        d.add(f'<circle class="hole" cx="{px(y):.1f}" cy="{pz(z):.1f}" r="{HOLE_D / 2 * sc + 0.5:.1f}"/>')
    xr = px(FOOT_Y) + 26
    yh = crown_holes()[2]
    d.leader(px(yh[0]) + 4, pz(yh[1]), xr, pz(ZT) + 6, "crown bolts: 2 × 9/32″ holes,")
    d.text(xr + 3, pz(ZT) + 24, f"{frac(CROWN_BOLTS[0])} and {frac(CROWN_BOLTS[1])} below the top, on the leg centreline", "n", "start")
    bh = br_holes()[0]
    d.leader(px(bh[0]) + 4, pz(bh[1]), xr, pz(bh[1]) + 4, "bracket bolts (front legs only): 2 × 9/32″,")
    d.text(xr + 3, pz(bh[1]) + 22, f"{frac(SHELF_TOP - SHELF_T - BR_BOLTS[0])} and {frac(SHELF_TOP - SHELF_T - BR_BOLTS[1])} above the floor, on the centreline", "n", "start")
    d.leader(px(inner(zm)) + 8, pz(zm), xr, pz(zm) - 10, "2 Domino mortises 8×40, 20 mm deep,")
    d.text(xr + 3, pz(zm) + 8, f"square to the inside edge, centred {frac(zm / math.cos(TH_IN))} up it from the foot", "n", "start")
    d.leader(px(outer(0)) - 2, pz(0), xr, pz(0) + 6, f"foot cut level, {frac(FOOT_W)} wide")
    d.leader(px(outer(ZT)), pz(ZT), xr, pz(ZT) - 18, f"top cut level, {frac(LEG_TOP_W)} wide")
    d.text(LX - 40, pz(0) + 30, f"blank (dashed) {frac(bw + 0.06)} × {frac(LEG_T)} × {frac(a1 - a0)}: joint one edge, that is the leg's outer edge;", "n", "start")
    d.text(LX - 40, pz(0) + 46, f"band-saw the inside edge ({math.degrees(TH_IN - TH_OUT):.1f}° off it) and plane it straight; cut top and foot level", "n", "start")
    d.text(LX - 40, pz(0) + 62, f"({math.degrees(TH_OUT):.1f}° off square to the outer edge). Back legs: the same, without the bracket holes.", "n", "start")
    # section across one frame at the crown, true scale
    sx0, sy0, s2 = 120, 520, 30
    d.text(30, sy0 - 34, f"CROWN, section across a frame (1 in = {s2} px; bolts projected onto it)", "h", "start")
    sp_ = lambda x, z: (sx0 + (x - X_CR_IN0) * s2, sy0 + (BASE_Z - z) * s2)

    def srect(x0, x1, z0, z1, cls):
        (a, b), (c, e) = sp_(x0, z1), sp_(x1, z0)
        d.add(f'<rect class="{cls}" x="{a:.1f}" y="{b:.1f}" width="{c - a:.1f}" height="{e - b:.1f}"/>')
    zbrk = ZT - 4.6
    srect(X_LEG_IN, X_LEG_OUT, zbrk, ZT, "post")
    a, b = sp_(X_LEG_IN - 0.15, zbrk)
    d.add(f'<path class="hid" d="M{a:.1f},{b:.1f} l{(LEG_T + 0.3) * s2 / 3:.1f},-6 l{(LEG_T + 0.3) * s2 / 3:.1f},12 l{(LEG_T + 0.3) * s2 / 3:.1f},-6"/>')
    srect(X_CR_IN0, X_CR_IN0 + T, Z_CR_BOT, ZT + T, "steel")
    srect(X_CR_OUT0, X_CR_OUT0 + T, Z_CR_BOT, ZT + T, "steel")
    srect(X_CR_IN0, X_CR_OUT0 + T, ZT, ZT + T, "steel")
    srect(X_CR_IN0 - 1.6, PX, BASE_Z - T, BASE_Z, "steel2")
    srect(PX - T, PX, BASE_Z - PLATE_END, BASE_Z, "steel2")
    hh = 0.43
    for b_, x_out in ((CROWN_BOLTS[0], PX), (CROWN_BOLTS[1], X_CR_OUT0 + T)):
        z = ZT - b_
        x_in = X_CR_IN0 - WASHER_T - NUT_H - 0.1
        srect(x_in, x_out + WASHER_T, z - BOLT_D / 2, z + BOLT_D / 2, "bolt")
        srect(x_out + WASHER_T, x_out + WASHER_T + 0.16, z - hh / 2, z + hh / 2, "bolt")
        srect(X_CR_IN0 - WASHER_T - NUT_H, X_CR_IN0 - WASHER_T, z - hh / 2, z + hh / 2, "bolt")
    tx = sp_(PX, 0)[0] + 40
    rows = [f"crown: U {dec(CROWN_W_OUT)} outside, {dec(CROWN_D)} deep, on a {frac(LEG_T)} leg (1/32″ slack)",
            f"cradle (lighter grey) on the web; end flange laps the crown",
            f"upper bolt, {frac(CROWN_BOLTS[0])} below the leg top: cradle + crown + leg + crown,",
            f"   1/4-20 × {frac(bolt_len(GRIP_CROWN_UP))} hex bolt, washers, nylon-insert nut inside",
            f"lower bolt, {frac(CROWN_BOLTS[1])} below: crown + leg + crown, 1/4-20 × {frac(bolt_len(GRIP_CROWN_LO))}",
            "heads outside, nuts inside; two of each per leg"]
    for i, r_ in enumerate(rows):
        d.text(tx, sy0 + 10 + 16 * i, r_, "n", "start")
    # tie rail
    ax0, ay0, s3 = 560, 110, 24
    d.text(ax0, ay0 - 34, f"TIE RAIL ×2 (1 in = {s3} px)", "h", "start")
    Lb, Lt = tie_len(TIE_TOP - TIE_H), tie_len(TIE_TOP)
    off = (Lb - Lt) / 2
    tp = lambda x, z: (ax0 + x * s3 * 0.5, ay0 + (TIE_H - z) * s3)
    _pg(d, [tp(0, 0), tp(Lb, 0), tp(Lb - off, TIE_H), tp(off, TIE_H)], "ap")
    d.text(ax0, ay0 + TIE_H * s3 + 18, f"{frac(TIE_T)} × {frac(TIE_H)}; {frac(Lb)} on the bottom edge, {frac(Lt)} on the top; ends bevelled {math.degrees(TH_IN):.1f}°", "n", "start")
    d.text(ax0, ay0 + TIE_H * s3 + 34, "(drawn at half scale along its length). Two 8×40 Dominos in each end, 20 mm deep;", "n", "start")
    d.text(ax0, ay0 + TIE_H * s3 + 50, f"one 8×40 pair centred on the inside face for the stretcher, 15 mm deep (dashed)", "n", "start")
    for s in (-1, 1):
        zc = TIE_H / 2 + s * DOM_PITCH / 2
        p = tp(Lb / 2, zc)
        d.add(f'<rect class="hid" x="{p[0] - DOM_T * s3 * 0.25:.1f}" y="{p[1] - DOM_W / 2 * s3:.1f}" width="{DOM_T * s3 * 0.5:.1f}" height="{DOM_W * s3:.1f}"/>')
    # stretcher
    bx0, by0 = 560, 290
    d.text(bx0, by0 - 18, f"STRETCHER ×1 (half scale along its length)", "h", "start")
    sp = lambda x, z: (bx0 + x * s3 * 0.5, by0 + (TIE_H - z) * s3)
    _pg(d, [sp(0, 0), sp(STR_L, 0), sp(STR_L, TIE_H), sp(0, TIE_H)], "ap")
    for xe, sgn in ((0, 1), (STR_L, -1)):
        for s in (-1, 1):
            zc = TIE_H / 2 + s * DOM_PITCH / 2
            p0 = sp(xe, zc)
            _mortise(d, p0, (0, s3), (sgn * s3 * 0.5, 0), DOM_W, DOM_STR, "hid")
    d.text(bx0, by0 + TIE_H * s3 + 18, f"{frac(STR_T)} × {frac(TIE_H)} × {frac(STR_L)}, square ends; two 8×40 Dominos in each end, 25 mm deep;", "n", "start")
    d.text(bx0, by0 + TIE_H * s3 + 34, "tops flush with the tie rails, centred front to back (y = 0)", "n", "start")
    # shelf
    cx0, cy0, s4 = 610, 460, 18
    d.text(cx0, cy0 - 18, f"SHELF ×1 (1 in = {s4} px)", "h", "start")
    dep = SHELF_Y1 - SHELF_Y0
    d.add(f'<rect class="shelfp" x="{cx0:.1f}" y="{cy0:.1f}" width="{SHELF_L * s4:.1f}" height="{dep * s4:.1f}"/>')
    xs_ = X_BR - 1 / 32 - (X_LEG_IN - (BR_LEAF + SB) / 2)       # screw line in from each shelf end (leaf centre)
    for xe in (xs_, SHELF_L - xs_):
        for yy in [u - SHELF_Y0 for u, _ in bracket_flat()[2]]:
            d.add(f'<circle class="hid" cx="{cx0 + xe * s4:.1f}" cy="{cy0 + yy * s4:.1f}" r="3"/>')
    d.add(f'<circle class="cup" cx="{cx0 + SHELF_L / 2 * s4:.1f}" cy="{cy0 + (cup_y() - SHELF_Y0) * s4:.1f}" r="{CUP_D / 2 * s4:.1f}"/>')
    d.text(cx0, cy0 + dep * s4 + 18, f"{frac(SHELF_T)} × {frac(dep)} × {frac(SHELF_L)}; ends square, ease the lower end arrises ⅛″ to clear the bend radius;", "n", "start")
    d.text(cx0, cy0 + dep * s4 + 34, "rests on the brackets' leaves; two #8 × ⅝″ pan-head screws up through each leaf (dashed).", "n", "start")
    d.text(cx0, cy0 + dep * s4 + 50, "Dashed red = the tumbler under the spigot.", "n", "start")
    d.text(20, 800, "The only glued joints are the Domino'd tie rails and stretcher (the H). Everything above them is bolted steel, so the top comes off with twelve bolts.", "n", "start")
    d.save(path, "Prouvé-study stand, wood parts and joinery", EXTRA)


# ===========================================================================
# Steel flat patterns
# ===========================================================================
def _flat(d, outline, holes, bends, P, cls="flat", small=()):
    _pg(d, [P(u, v) for u, v in outline], cls)
    for (u1, v1), (u2, v2) in bends:
        a, b = P(u1, v1), P(u2, v2)
        d.add(f'<line class="bend" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
    for u, v in holes:
        p = P(u, v)
        d.add(f'<circle class="hole" cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{HOLE_D / 2 * (P(1, 0)[0] - P(0, 0)[0]):.1f}"/>')
    for u, v, r in small:
        p = P(u, v)
        d.add(f'<circle class="hole" cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r * (P(1, 0)[0] - P(0, 0)[0]):.1f}"/>')


def steel(path):
    d = Drawing(1120, 900, 0, 0, s=12)
    d.text(20, 26, f"Prouvé-study stand — steel flat patterns, 11 ga ({dec(T)}) mild steel, all bends 90°, inside radius {dec(R_IN)}", "h", "start")
    d.text(20, 44, f"Flat sizes use a bend allowance of {dec(BA)} per bend (K = {K_FACTOR}, est.); send the folded (outside) sizes too and let the shop develop "
           "its own flat. Holes 9/32″ (0.281″). Dash-dot red = bend centre lines.", "n", "start")
    # ---- crown ----
    o, holes, bends, (fw, fh) = crown_flat()
    sc, cx0, cy0 = 30, 230, 330
    P = lambda u, v: (cx0 + u * sc, cy0 + v * sc)
    h1 = crown_half(ZT)
    bl = [((s * (abs(b0) + abs(b1)) / 2, -h1), (s * (abs(b0) + abs(b1)) / 2, h1)) for s, (b0, b1) in zip((-1, 1), bends)]
    _flat(d, o, holes, bl, P)
    d.text(cx0, cy0 - fh / 2 * sc - 40, f"CROWN ×2 (1 in = {sc} px)", "h")
    d.ox, d.oy, d.s = cx0, cy0, sc
    d.dim_h(-fw / 2, fw / 2, cy0 + fh / 2 * sc + 26, f"{dec(fw)} flat", pyo=cy0 + fh / 2 * sc, below=True)
    d.dim_v(-fh / 2, fh / 2, cx0 + fw / 2 * sc + 30, f"{dec(fh)} at the flange edges", pxo=cx0 + fw / 2 * sc + 4, left=False)
    d.text(cx0, cy0 - fh / 2 * sc - 20, f"web {dec(2 * crown_half(ZT))} long; flanges taper to {dec(fh)}; both bends the same way (a U)", "n")
    d.text(cx0, cy0 + fh / 2 * sc + 62, f"folded: U {dec(CROWN_W_OUT)} outside × {dec(CROWN_D)} deep; holes on each leg's centreline,", "n")
    d.text(cx0, cy0 + fh / 2 * sc + 78, f"{dec(CROWN_BOLTS[0] + T)} and {dec(CROWN_BOLTS[1] + T)} below the web's top (folded), "
           f"{dec(abs(holes[0][1]))} / {dec(abs(holes[2][1]))} off centre", "n")
    # ---- cradle ----
    o, holes, (fcx, fcy), (pw, ph) = plate_flat()
    sc2, px0, py0 = 19, 790, 300
    P2 = lambda u, v: (px0 + u * sc2, py0 + v * sc2)
    bl = [((-(fcx + BA / 2), -(fcy - RELIEF)), (-(fcx + BA / 2), fcy - RELIEF)), ((fcx + BA / 2, -(fcy - RELIEF)), (fcx + BA / 2, fcy - RELIEF)),
          ((-(fcx - RELIEF), -(fcy + BA / 2)), (fcx - RELIEF, -(fcy + BA / 2))), ((-(fcx - RELIEF), fcy + BA / 2), (fcx - RELIEF, fcy + BA / 2))]
    _flat(d, o, holes, bl, P2)
    d.text(px0, py0 - ph / 2 * sc2 - 40, f"CRADLE ×1 (1 in = {sc2} px)", "h")
    d.text(px0, py0 - ph / 2 * sc2 - 20, "four flanges bent DOWN; square corner reliefs", "n")
    d.ox, d.oy, d.s = px0, py0, sc2
    d.dim_h(-pw / 2, pw / 2, py0 + ph / 2 * sc2 + 26, f"{dec(pw)} flat", pyo=py0 + ph / 2 * sc2, below=True)
    d.dim_v(-ph / 2, ph / 2, px0 + pw / 2 * sc2 + 22, f"{dec(ph)} flat", pxo=px0 + pw / 2 * sc2 + 4, left=False)
    d.text(px0, py0 + ph / 2 * sc2 + 62, f"folded: {dec(2 * PX)} × {dec(PLATE_D)} outside; end flanges {dec(PLATE_END)} deep, front/back {dec(PLATE_FB)}", "n")
    d.text(px0, py0 + ph / 2 * sc2 + 78, f"end-flange holes {dec(BASE_Z - crown_holes()[0][1])} below the top (folded), {dec(abs(holes[0][1]))} off centre", "n")
    d.text(px0, py0 + ph / 2 * sc2 + 94, f"relief {dec(RELIEF)} square at each corner", "n")
    # ---- bracket ----
    o, holes, screws, _ = bracket_flat()
    sc3 = 30
    y0 = o[0][0]
    vh = o[0][1]
    bx0, by0 = 120, 640
    P3 = lambda u, v: (bx0 + (u - y0) * sc3, by0 + (v - vh) * sc3)
    bl = [((o[5][0], -BA / 2), (o[2][0], -BA / 2))]
    _flat(d, o, holes, bl, P3, small=[(u, v, 0.177 / 2) for u, v in screws])
    bw_ = max(u for u, v in o) - y0
    bh_ = max(v for u, v in o) - vh
    d.text(bx0 - 40, by0 - 40, f"SHELF BRACKET ×2, a mirrored pair (1 in = {sc3} px)", "h", "start")
    d.text(bx0 - 40, by0 - 22, "order one as drawn and one mirrored, so both leaves turn in under the shelf", "n", "start")
    d.ox, d.oy, d.s = bx0 - y0 * sc3, by0 - vh * sc3, sc3
    d.dim_h(y0, y0 + bw_, by0 + bh_ * sc3 + 24, f"{dec(bw_)} flat", pyo=by0 + bh_ * sc3, below=True)
    d.dim_v(vh, vh + bh_, bx0 + bw_ * sc3 + 26, f"{dec(bh_)} flat", pxo=bx0 + bw_ * sc3 + 4, left=False)
    tx = bx0 + bw_ * sc3 + 90
    d.text(tx, by0 + 8, f"folded: leaf {dec(BR_LEAF)} under the shelf, gusset {dec(BR_DEPTH)} down the leg", "n", "start")
    d.text(tx, by0 + 24, "the long top edge is the bend; the back edge runs parallel to the leg's inside edge,", "n", "start")
    d.text(tx, by0 + 40, "the front edge is the gusset line from the tip down to the leg's outer edge", "n", "start")
    d.text(tx, by0 + 56, f"2 × 9/32″ bolt holes on the leg centreline; 2 × 0.177″ (#8) screw holes in the leaf", "n", "start")
    for i, (u, v) in enumerate(holes):
        d.text(tx, by0 + 80 + 16 * i, f"bolt {i + 1}: {dec(u - y0)} from the back end, {dec(v + SB)} below the leaf's top (folded)", "n", "start")
    for i, (u, v) in enumerate(screws):
        d.text(tx, by0 + 112 + 16 * i, f"screw {i + 1}: {dec(u - y0)} from the back end, centred on the leaf", "n", "start")
    d.text(20, 880, "Finish all three after cutting and bending: powder coat (or paint) before assembly; mild steel will rust where the filter drips.", "n", "start")
    d.save(path, "Prouvé-study stand, steel flat patterns", EXTRA)


# ===========================================================================
# Isometric concept rendering
# ===========================================================================
def shade(hex_, f):
    h = hex_.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))


class Iso:
    """Same projection as the floor stand's render; convex solids are drawn by back-face culling
    and placed in an explicit back-to-front order (the list order)."""
    C, SN = math.cos(math.radians(30)), 0.5
    VIEW = (1.0, 1.0, 1.0)                     # toward the camera

    def __init__(self, w, h, ox, oy, k):
        self.w, self.h, self.ox, self.oy, self.k, self.items = w, h, ox, oy, k, []

    def P(self, x, y, z):
        return (self.ox + (x - y) * self.C * self.k, self.oy + (x + y) * self.SN * self.k - z * self.k)

    def _poly(self, pts, fill, sw=1.0, stroke="#2a1d10"):
        s = " ".join(f"{a:.1f},{b:.1f}" for a, b in (self.P(*q) for q in pts))
        return f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

    def solid(self, faces, color, stroke="#2a1d10"):
        cx = [sum(p[i] for f in faces for p in f) / sum(len(f) for f in faces) for i in range(3)]
        out = ""
        for f in faces:
            n = [0.0, 0.0, 0.0]
            for i in range(len(f)):                # Newell normal
                (x1, y1, z1), (x2, y2, z2) = f[i], f[(i + 1) % len(f)]
                n[0] += (y1 - y2) * (z1 + z2)
                n[1] += (z1 - z2) * (x1 + x2)
                n[2] += (x1 - x2) * (y1 + y2)
            fc = [sum(p[i] for p in f) / len(f) for i in range(3)]
            if sum(n[i] * (fc[i] - cx[i]) for i in range(3)) < 0:
                n = [-v for v in n]
            if sum(n[i] * self.VIEW[i] for i in range(3)) <= 1e-9:
                continue
            ax = max(range(3), key=lambda i: abs(n[i]))
            out += self._poly(f, shade(color, (.78, .90, 1.05)[ax]), stroke=stroke)
        self.items.append(out)

    def raw(self, s):
        self.items.append(s)

    def ellipse(self, cx, cy, z, r):
        a, b = self.P(cx, cy, z)
        return a, b, r * self.C * math.sqrt(2) * self.k, r * self.SN * math.sqrt(2) * self.k

    def cylinder(self, cx, cy, z0, z1, r, fill, r_top=None, stroke="#4b5560"):
        rt = r if r_top is None else r_top
        xb, yb, rxb, ryb = self.ellipse(cx, cy, z0, r)
        xt, yt, rxt, ryt = self.ellipse(cx, cy, z1, rt)
        self.items.append(f'<path d="M{xb-rxb:.1f},{yb:.1f} L{xt-rxt:.1f},{yt:.1f} A{rxt:.1f},{ryt:.1f} 0 0 1 {xt+rxt:.1f},{yt:.1f} '
                          f'L{xb+rxb:.1f},{yb:.1f} A{rxb:.1f},{ryb:.1f} 0 0 1 {xb-rxb:.1f},{yb:.1f} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>'
                          f'<ellipse cx="{xt:.1f}" cy="{yt:.1f}" rx="{rxt:.1f}" ry="{ryt:.1f}" fill="url(#lid)" stroke="{stroke}" stroke-width="1.1"/>')

    def dot(self, x, y, z, r=2.6, fill="#111"):
        a, b = self.P(x, y, z)
        self.items.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r:.1f}" fill="{fill}" stroke="#000" stroke-width=".5"/>')

    def save(self, path, title, notes=()):
        defs = ('<defs><linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#9aa4ad"/><stop offset=".35" stop-color="#eef1f3"/>'
                '<stop offset=".7" stop-color="#c3cbd2"/><stop offset="1" stop-color="#7f8a94"/></linearGradient>'
                '<linearGradient id="lid" x1="0" x2="1"><stop offset="0" stop-color="#d7dde2"/><stop offset="1" stop-color="#aab3bb"/></linearGradient></defs>')
        txt = "".join(f'<text x="20" y="{self.h-18-14*(len(notes)-1-i)}" font-family="Helvetica Neue,Arial,sans-serif" font-size="12" fill="#444">{n}</text>'
                      for i, n in enumerate(notes))
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                    f'width="{self.w}" height="{self.h}" role="img" aria-label="{title}"><title>{title}</title>{defs}'
                    f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>{"".join(self.items)}{txt}</svg>\n')


def ext_x(poly_yz, x0, x1):
    """Faces of a polygon in (y, z) extruded along x."""
    a = [(x0, y, z) for y, z in poly_yz]
    b = [(x1, y, z) for y, z in poly_yz]
    n = len(poly_yz)
    return [a, b] + [[a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]] for i in range(n)]


def box(x0, x1, y0, y1, z0, z1):
    return ext_x([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], x0, x1)


OAK, STEEL = "#c99a62", "#3d4247"


def build_iso(path):
    iso = Iso(860, 800, 430, 625, 12.0)
    zl = ZB_SH - BR_DEPTH

    def frame(sx):
        lo, hi = sorted((sx * X_LEG_IN, sx * X_LEG_OUT))
        iso.solid(ext_x(leg_yz(-1), lo, hi), OAK)
        tz = TIE_TOP - TIE_H
        iso.solid(ext_x([(-inner(tz), tz), (inner(tz), tz), (inner(TIE_TOP), TIE_TOP), (-inner(TIE_TOP), TIE_TOP)], lo, hi), shade(OAK, 1.06))
        iso.solid(ext_x(leg_yz(1), lo, hi), OAK)

    def crown(sx):
        for x0 in (X_CR_IN0, X_CR_OUT0):
            a, b = sorted((sx * x0, sx * (x0 + T)))
            iso.solid(ext_x(crown_flange_yz(), a, b), STEEL, stroke="#111")
        a, b = sorted((sx * X_CR_IN0, sx * (X_CR_OUT0 + T)))
        iso.solid(box(a, b, -crown_half(ZT), crown_half(ZT), ZT, ZT + T), STEEL, stroke="#111")

    def bracket(sx):
        a, b = sorted((sx * X_BR, sx * X_LEG_IN))
        iso.solid(ext_x(br_yz(), a, b), STEEL, stroke="#111")
        a, b = sorted((sx * (X_LEG_IN - BR_LEAF), sx * X_LEG_IN))
        iso.solid(box(a, b, br_back(ZB_SH), BR_FRONT, ZB_SH - T, ZB_SH), STEEL, stroke="#111")

    # back to front
    iso.solid(box(-(PX - SB), PX - SB, -PY, -PY + T, BASE_Z - PLATE_FB, BASE_Z), STEEL, stroke="#111")      # back flange
    iso.solid(box(-PX, -PX + T, -(PY - SB - RELIEF), PY - SB - RELIEF, BASE_Z - PLATE_END, BASE_Z), STEEL, stroke="#111")  # left end flange
    frame(-1)
    crown(-1)
    for y, z in crown_holes():                                   # nuts on the left crown's inner flange
        iso.dot(-X_CR_IN0, y, z, 2.4, "#222")
    bracket(-1)
    iso.solid(box(-STR_L / 2, STR_L / 2, -STR_T / 2, STR_T / 2, TIE_TOP - TIE_H, TIE_TOP), shade(OAK, 1.1))
    iso.solid(box(-SHELF_L / 2, SHELF_L / 2, SHELF_Y0, SHELF_Y1, ZB_SH, SHELF_TOP), shade(OAK, 1.12))
    bracket(1)
    frame(1)
    for y, z in br_holes():
        iso.dot(X_LEG_OUT, y, z)
    crown(1)
    for y, z in crown_holes():
        if z < BASE_Z - PLATE_END:
            iso.dot(X_CR_OUT0 + T, y, z)
    iso.solid(box(PX - T, PX, -(PY - SB - RELIEF), PY - SB - RELIEF, BASE_Z - PLATE_END, BASE_Z), STEEL, stroke="#111")   # right end flange
    for y, z in crown_holes():
        if z >= BASE_Z - PLATE_END:
            iso.dot(PX, y, z)
    iso.solid(box(-(PX - SB), PX - SB, PY - T, PY, BASE_Z - PLATE_FB, BASE_Z), STEEL, stroke="#111")        # front flange
    iso.solid(box(-PX, PX, -PY, PY, BASE_Z - T, BASE_Z), STEEL, stroke="#111")                             # cradle top
    r = GHOST_D / 2
    iso.cylinder(0, 0, BASE_Z, BASE_Z + 1.0, r, "#26292c", stroke="#111")
    iso.cylinder(0, 0, BASE_Z + 1.0, BASE_Z + GHOST_H, r, "url(#steel)")
    cy_ = cup_y()
    iso.cylinder(0, cy_, SHELF_TOP, SHELF_TOP + CUP_H, CUP_D / 2, "url(#steel)", r_top=CUP_D / 2 + 0.2)
    nz_y, nz_z = nozzle()
    iso.solid(box(-0.35, 0.35, r - 0.2, nz_y + 0.35, nz_z - 0.0, nz_z + 0.8), "#2a2d30", stroke="#111")
    iso.save(path, "Prouvé-study water-filter stand with a BOROUX 3-Gallon, three-quarter concept view",
             ["Concept rendering drawn from the plan dimensions: oak frames, dark powder-coated steel. Not a photograph.",
              f"Filter on the cradle at {frac(BASE_Z)}, {frac(BASE_Z + GHOST_H)} overall; shelf at {frac(SHELF_TOP)} with a tumbler under the spigot; "
              f"feet {frac(2 * FOOT_Y)} front to back, {frac(2 * X_LEG_OUT)} across."])


# ===========================================================================
# numbers
# ===========================================================================
def area(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2


def centroid_z(poly):
    return sum(z for _, z in poly) / len(poly)


def weights():
    """(lb, centre-of-mass height) of each part of the stand (est.)."""
    hole = math.pi * HOLE_D ** 2 / 4
    co, ch, *_ = crown_flat()
    po, ph, *_ = plate_flat()
    bo, bh, bs, _ = bracket_flat()
    tz = TIE_TOP - TIE_H
    tie = [(-inner(tz), tz), (inner(tz), tz), (inner(TIE_TOP), TIE_TOP), (-inner(TIE_TOP), TIE_TOP)]
    return {
        "legs": (4 * area(leg_yz()) * LEG_T * OAK_LB_IN3, centroid_z(leg_yz())),
        "tie rails": (2 * area(tie) * TIE_T * OAK_LB_IN3, TIE_TOP - TIE_H / 2),
        "stretcher": (STR_L * TIE_H * STR_T * OAK_LB_IN3, TIE_TOP - TIE_H / 2),
        "shelf": (SHELF_L * (SHELF_Y1 - SHELF_Y0) * SHELF_T * OAK_LB_IN3, SHELF_TOP - SHELF_T / 2),
        "crowns": (2 * (area(co) - len(ch) * hole) * T * STEEL_LB_IN3, ZT - CROWN_D / 3),
        "cradle": ((area(po) - len(ph) * hole) * T * STEEL_LB_IN3, BASE_Z - 0.4),
        "brackets": (2 * (area(bo) - len(bh) * hole) * T * STEEL_LB_IN3, ZB_SH - BR_DEPTH / 3),
    }


def bolt_len(grip):
    """Shortest 1/4-in-step bolt that passes a washer each side, the nut and two threads."""
    need = grip + 2 * WASHER_T + NUT_H + 0.1
    return math.ceil(need * 4 - 1e-9) / 4


GRIP_CROWN_UP = LEG_T + CROWN_CLR + 3 * T
GRIP_CROWN_LO = LEG_T + CROWN_CLR + 2 * T
GRIP_BR = LEG_T + T


def tip():
    com = BASE_Z + FILTER_COM
    ws = weights()
    W = sum(w for w, _ in ws.values())
    com2 = (FILTER_LB * com + sum(w * z for w, z in ws.values())) / (FILTER_LB + W)
    nz = nozzle()[1]
    out = {}
    for name, dist in (("side to side", X_LEG_OUT), ("front to back", FOOT_Y)):
        out[name] = (math.degrees(math.atan(dist / com)), math.degrees(math.atan(dist / com2)),
                     FILTER_LB * dist / nz, (FILTER_LB + W) * dist / nz)
    return com, com2, W, out


def checks():
    # the filter
    assert GHOST_D <= PLATE_D - 2 * SB, "filter base overhangs the cradle's flat"
    assert GHOST_D <= 2 * (PX - SB)
    # tumbler under the spigot, on the shelf, clear of the cradle's front flange
    nz_y, nz_z = nozzle()
    assert nz_z - SHELF_TOP >= CUP_H + 0.5, "the tumbler doesn't fit under the spigot"
    assert cup_y() - CUP_D / 2 >= SHELF_Y0 + 0.25 and cup_y() + CUP_D / 2 <= SHELF_Y1 - 0.25, "cup hangs off the shelf"
    assert CUP_D / 2 + 0.5 <= SHELF_L / 2
    assert cup_y() - CUP_D / 2 >= PY + 0.25, "cup rubs the cradle's front flange"
    assert nz_y > PY, "spigot must reach past the cradle"
    # tipping
    com, com2, W, t = tip()
    for name, (a, *_r) in t.items():
        assert a >= TIP_MIN, f"tips at {a:.1f} deg {name}"
    # legs
    assert SLOPE_IN > SLOPE_OUT > 0, "legs must taper toward the foot and lean out"
    assert outer(0) - inner(0) == FOOT_W
    # Domino joints
    zm = TIE_TOP - TIE_H / 2
    assert DOM_PITCH + DOM_W + 0.2 <= TIE_H / math.cos(TH_IN), "two Dominos don't fit the tie's bevelled end"
    assert leg_perp_w(zm + DOM_PITCH) - DOM_LEG >= 0.75, "Domino leaves too little leg"
    assert DOM_T <= LEG_T / 2 and DOM_T <= STR_T / 2
    assert TIE_T - DOM_TIE >= 0.5, "stretcher Domino breaks through the tie"
    assert DOM_PITCH + DOM_W + 0.2 <= TIE_H
    # bolts in the wood: end distance along the grain 7d, spacing 4d, edge 1.5d (NDS-style rules of thumb)
    for b in CROWN_BOLTS:
        assert b / math.cos((TH_IN + TH_OUT) / 2) >= 7 * BOLT_D, "crown bolt too near the leg's end grain"
    assert CROWN_BOLTS[1] - CROWN_BOLTS[0] >= 4 * BOLT_D and BR_BOLTS[1] - BR_BOLTS[0] >= 4 * BOLT_D
    for y, z in crown_holes() + br_holes():
        assert min_edge((abs(y), z), leg_yz()) >= 1.5 * BOLT_D, "bolt too near a leg edge"
    # bolts in the steel: 2d to any edge, and clear of the bends
    for y, z in crown_holes():
        assert min_edge((y, z), crown_flange_yz()) >= 2 * BOLT_D, "crown hole too near a flange edge"
        assert (ZT + T) - z - SB >= 2.5 * T + R_IN, "crown hole too near the bend"
        if z >= BASE_Z - PLATE_END:
            assert z - (BASE_Z - PLATE_END) >= 2 * BOLT_D, "hole too near the cradle end flange's edge"
            assert abs(y) <= PY - SB - RELIEF - 2 * BOLT_D
    assert sum(1 for _, z in crown_holes() if z >= BASE_Z - PLATE_END) == 2, "the cradle should share the upper bolt row"
    for y, z in br_holes():
        assert min_edge((y, z), br_yz()) >= 2 * BOLT_D, "bracket hole too near its edge"
    # bends
    assert R_IN >= T, "inside bend radius below 1 T: 11 ga mild steel may crack"
    for f in (CROWN_D, PLATE_FB, PLATE_END, BR_LEAF):
        assert f - SB >= MIN_FLANGE, "flange too short for the brake"
    # nothing collides
    assert crown_half(BASE_Z - PLATE_FB) < PY - T, "crown flange hits the cradle's front flange"
    assert outer(BASE_Z - PLATE_FB) < PY - T, "leg hits the cradle's front flange"
    assert br_back(ZB_SH) < BR_FRONT and br_front(ZB_SH - BR_DEPTH) > br_back(ZB_SH - BR_DEPTH)
    assert ZB_SH - BR_DEPTH > TIE_TOP + 0.5, "bracket runs into the tie rail"
    assert SHELF_TOP + CUP_H < BASE_Z - PLATE_FB + 1.0


def report():
    bw, bl = leg_blank()
    print(f"Legs: {frac(ZT)} tall, {frac(LEG_T)} thick; top cut {frac(LEG_TOP_W)} wide (from {frac(IN_TOP)} to {frac(OUT_TOP)} off centre), "
          f"foot {frac(FOOT_W)} ({frac(IN_FOOT)} to {frac(OUT_FOOT)})")
    print(f"  outer edge {math.degrees(TH_OUT):.1f} deg, inner edge {math.degrees(TH_IN):.1f} deg from vertical; taper {math.degrees(TH_IN - TH_OUT):.1f} deg")
    print(f"  square to the inside edge: {frac(leg_perp_w(ZT))} at the top, {frac(leg_perp_w(0))} at the foot")
    print(f"  outer edge length {frac(math.hypot(OUT_FOOT - OUT_TOP, ZT))}, inner edge {frac(math.hypot(IN_FOOT - IN_TOP, ZT))}; blank {frac(bw)} x {frac(LEG_T)} x {frac(bl)} (net)")
    print(f"  frames at x = +/-{frac(XF)}: {frac(2 * X_LEG_IN)} between, {frac(2 * X_LEG_OUT)} outside; feet {frac(2 * FOOT_Y)} outside front to back, {frac(2 * IN_FOOT)} inside")
    print(f"  crown bolts {[frac(b) for b in CROWN_BOLTS]} below the top at y = {[frac(yc(ZT - b)) for b in CROWN_BOLTS]}")
    print(f"  bracket bolts at z = {[frac(z) for _, z in br_holes()]}, y = {[frac(y) for y, _ in br_holes()]}")
    zm = TIE_TOP - TIE_H / 2
    print(f"  leg Domino pair centred {frac(zm / math.cos(TH_IN))} up the inside edge from the foot ({frac(zm)} up), {frac(DOM_PITCH)} apart; leg left beyond {frac(leg_perp_w(zm) - DOM_LEG)}")
    print(f"Tie rails: {frac(TIE_T)} x {frac(TIE_H)}, {frac(tie_len(TIE_TOP - TIE_H))} bottom / {frac(tie_len(TIE_TOP))} top, ends {math.degrees(TH_IN):.1f} deg; top at {frac(TIE_TOP)}")
    print(f"Stretcher: {frac(STR_T)} x {frac(TIE_H)} x {frac(STR_L)}")
    print(f"Shelf: {frac(SHELF_T)} x {frac(SHELF_Y1 - SHELF_Y0)} x {frac(SHELF_L)}, y {frac(SHELF_Y0)} to {frac(SHELF_Y1)}, top {frac(SHELF_TOP)}")
    nz_y, nz_z = nozzle()
    print(f"Spigot nozzle at y {frac(nz_y)}, z {frac(nz_z)}; cup centre y {frac(cup_y())}; clear under the spigot {frac(nz_z - SHELF_TOP)}; "
          f"cup back to cradle flange {frac(cup_y() - CUP_D / 2 - PY)}")
    print(f"Steel 11 ga {T} in, R {R_IN}, BA {BA:.3f}")
    o, h, b, (fw, fh) = crown_flat()
    print(f"  crown x2: folded U {CROWN_W_OUT:.3f} outside x {CROWN_D} deep x {2 * crown_half(ZT):.3f} at the web, {fh:.3f} at the flange edge; flat {fw:.3f} x {fh:.3f}; {len(h)} holes")
    for u, v in h:
        print(f"     hole u {u:+.3f} v {v:+.3f}")
    o, h, _, (pw, ph) = plate_flat()
    print(f"  cradle x1: folded {2 * PX:.3f} x {PLATE_D:.3f}, end flanges {PLATE_END}, front/back {PLATE_FB}; flat {pw:.3f} x {ph:.3f}; {len(h)} holes")
    for u, v in h:
        print(f"     hole u {u:+.3f} v {v:+.3f}")
    o, h, s, _ = bracket_flat()
    us = [p[0] for p in o]
    vs = [p[1] for p in o]
    print(f"  bracket x2 (mirror pair): flat {max(us) - min(us):.3f} x {max(vs) - min(vs):.3f}; outline {[(round(a, 3), round(b, 3)) for a, b in o]}")
    print(f"     bolt holes {[(round(a - min(us), 3), round(b, 3)) for a, b in h]}, screw holes {[(round(a - min(us), 3), round(b, 3)) for a, b in s]}")
    print(f"Bolts 1/4-20: crown upper grip {GRIP_CROWN_UP:.2f} -> {bolt_len(GRIP_CROWN_UP)} in (x4); crown lower grip {GRIP_CROWN_LO:.2f} -> {bolt_len(GRIP_CROWN_LO)} in (x4); "
          f"bracket grip {GRIP_BR:.2f} -> {bolt_len(GRIP_BR)} in (x4)")
    com, com2, W, t = tip()
    print("Weights (est.): " + ", ".join(f"{k} {w:.1f} lb" for k, (w, _) in weights().items()) + f"; total {W:.1f} lb")
    print(f"Tip, full filter {FILTER_LB:.0f} lb at CoM {com:.1f} in (stand ignored) / with the stand, CoM {com2:.1f} in:")
    for name, (a1, a2, f1, f2) in t.items():
        print(f"  {name:14s} {a1:.1f} deg / {a2:.1f} deg; push at the spigot {f1:.1f} lb / {f2:.1f} lb")
    print(f"Overall with a 3-Gallon: {frac(BASE_Z + GHOST_H)}")
    for name, dia, hgt in MODELS:
        print(f"  {name:26s} base {dia:5.2f}  on the flat {'fits' if dia <= PLATE_D - 2 * SB else 'OVERHANGS'} (flat {PLATE_D - 2 * SB:.2f})  total {BASE_Z + hgt:5.2f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    checks()
    w = lambda n: os.path.join(OUT, n)
    elevations(w("water-stand-prouve-elevations.svg"))
    plan(w("water-stand-prouve-plan.svg"))
    parts(w("water-stand-prouve-parts.svg"))
    steel(w("water-stand-prouve-steel.svg"))
    build_iso(w("water-stand-prouve-render.svg"))
    report()


if __name__ == "__main__":
    main()
