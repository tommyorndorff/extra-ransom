#!/usr/bin/env python3
"""SVG drawings for the mid-century modern coffee table study (furniture plan).

Usage: python3 tools/woodworking/mcm_coffee_table_drawings.py
Writes public/static/woodworking/mcm-coffee-table-{plan,front,end,leg,joinery,edge,template}.svg
and prints the numbers, cut list and board feet. Geometry is in inches (Domino
sizes in mm); edit the constants and re-run. Reuses the Drawing helper from
modern_craftsman_drawings.py. The page tables are written by hand, so update
them from what this script prints.

One base, two tops of the same overall size: an oblong oval (a superellipse,
the lead version) and a soft-cornered rectangle. The legs are plumb, square at
the top and tapered on their two inside faces; the aprons are set back from the
leg faces and stop short of the leg tops, so the top sits on the four legs with
a shadow line above the aprons.

1:1 template: python3 tools/woodworking/print_tiles.py \
    public/static/woodworking/mcm-coffee-table-template.svg --ppi 40 --grid
"""
import math
import os
import sys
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
TOP_L, TOP_W = 48.0, 22.0        # overall top, both versions (chosen)
H = 17.0                         # floor to top surface (chosen)
TOP_T = 0.875                    # top thickness, from 5/4 (chosen)
EDGE_T = 0.375                   # thickness left at the edge after the underbevel (chosen)
BEV_W = 1.0                      # underbevel width, measured in from the edge (chosen)
N_EXP = 2.5                      # superellipse exponent (chosen; 2 = ellipse, higher = squarer)
RECT_R = 3.0                     # corner radius of the rectangular top (chosen)
FRAME_L, FRAME_W = 34.0, 15.0    # outside of the leg frame (chosen)
LEG = 1.75                       # leg, square at the top, from 8/4 (chosen)
FOOT = 1.0                       # leg at the floor (chosen)
APRON_T, APRON_H = 0.75, 3.0     # aprons (chosen)
SETBACK = 0.1875                 # apron face behind the leg face (chosen)
REVEAL = 0.25                    # apron top edge below the leg top: the shadow line (chosen)
TAPER_GAP = 0.5                  # taper starts this far below the apron (chosen)
DOM_T, DOM_W, DOM_L = 8, 22, 40  # apron Domino, mm (maker's nominal size)
DOM_LEG = 20                     # plunge depth into the leg, mm (chosen); the rest goes in the apron
DOM_SPACING = 1.5                # centre to centre of the two Dominos in an apron end (chosen)
MT_T, MT_L, MT_W = 0.3125, 0.875, 2.25 # hand-cut alternative: tenon thickness, length, width (chosen)
MT_DEPTH = 0.9375                # hand-cut mortise depth: the tenon plus 1/16 for glue (chosen)
# optional shelf
STR_T, STR_H = 0.75, 1.25        # end stretchers (chosen)
STR_TOP = 6.0                    # stretcher top edge above the floor (chosen)
SLAT_T, SLAT_W, SLAT_GAP, SLAT_N = 0.75, 1.875, 0.5, 5   # slats (chosen)
SDOM_T, SDOM_W, SDOM_L, SDOM_LEG = 6, 20, 40, 15          # stretcher Domino, mm
# movement and weight
C_TAN = 0.00248                  # black cherry, tangential change per 1% moisture content (est.)
MC_SWING = 4.0                   # seasonal moisture content swing, percent (est.)
DENSITY = 35.0                   # cherry, lb per cubic foot (est.)
BUTTON_GAP = 0.125               # gap between a long-apron button's shoulder and the apron (chosen)
SLOT_DOWN = 0.3125               # button slot's top edge below the apron's top edge (chosen)
SLOT_DEPTH = 12                  # button slot depth into the apron, mm (chosen)

# ---- derived -------------------------------------------------------------------------
A, B = TOP_L / 2, TOP_W / 2
XF, YF = FRAME_L / 2, FRAME_W / 2
LEG_LEN = H - TOP_T
BEV_RISE = TOP_T - EDGE_T
BEV_ANGLE = math.degrees(math.atan(BEV_RISE / BEV_W))
TAPER_START = REVEAL + APRON_H + TAPER_GAP          # below the leg top
TAPER_L = LEG_LEN - TAPER_START
TAPER_ANGLE = math.degrees(math.atan((LEG - FOOT) / TAPER_L))
APRON_BOTTOM = LEG_LEN - REVEAL - APRON_H           # above the floor
LONG_SH = FRAME_L - 2 * LEG                         # long apron, shoulder to shoulder
END_SH = FRAME_W - 2 * LEG
OVER_END, OVER_SIDE = A - XF, B - YF


def leg_w(h):
    """Leg width at height h above the floor (tapered on the inside faces only)."""
    return FOOT + (LEG - FOOT) * min(h, TAPER_L) / TAPER_L


def oval(t):
    """Point on the superellipse |x/A|^n + |y/B|^n = 1."""
    c, s = math.cos(t), math.sin(t)
    e = 2 / N_EXP
    return (A * math.copysign(abs(c) ** e, c), B * math.copysign(abs(s) ** e, s))


def oval_y(x):
    return B * (1 - (abs(x) / A) ** N_EXP) ** (1 / N_EXP)


OVAL_PTS = [oval(2 * math.pi * i / 720) for i in range(720)]
# least distance from a leg's outside corner to the oval's edge
CORNER_GAP = min(math.hypot(px - XF, py - YF) for px, py in OVAL_PTS if px > 0 and py > 0)
OVAL_AREA = 4 * A * B * math.gamma(1 + 1 / N_EXP) ** 2 / math.gamma(1 + 2 / N_EXP)
RECT_AREA = TOP_L * TOP_W - (4 - math.pi) * RECT_R ** 2
RECT_CORNER_GAP = math.hypot(A - RECT_R - XF, B - RECT_R - YF) + RECT_R if (XF > A - RECT_R and YF > B - RECT_R) \
    else min(A - XF, B - YF)

# apron Domino in the leg (plan section; distances from the leg's two outside faces)
DOM_C = SETBACK + APRON_T / 2                       # mortise centre from the outside face
DOM_NEAR, DOM_FAR = DOM_C - DOM_T * MM / 2, DOM_C + DOM_T * MM / 2
DOM_REACH = LEG - DOM_LEG * MM                      # how close a mortise comes to the opposite outside face
DOM_CLEAR = DOM_REACH - DOM_FAR                     # wood between the two mortises at a corner
DOM_APRON = DOM_L - DOM_LEG                         # mm into the apron
DOM_Z = [(APRON_H - DOM_SPACING) / 2, (APRON_H + DOM_SPACING) / 2]   # centres below the apron's top edge
DOM_EDGE = DOM_Z[0] - DOM_W * MM / 2                # apron wood above the top Domino
# hand-cut alternative
MT_NEAR, MT_FAR = DOM_C - MT_T / 2, DOM_C + MT_T / 2
MT_CLEAR = (LEG - MT_DEPTH) - MT_FAR                # wood between the two hand-cut mortises
BUTTON_T = REVEAL + SLOT_DOWN + DOM_T * MM          # button thickness: top underside to the slot's lower edge

# movement
MOVE = TOP_W * C_TAN * MC_SWING

# optional shelf
STR_BOT = STR_TOP - STR_H
STR_SH_TOP = FRAME_W - 2 * leg_w(STR_TOP)           # shoulder to shoulder along the top edge
STR_SH_BOT = FRAME_W - 2 * leg_w(STR_BOT)
STR_WALL = leg_w(STR_BOT) - (SETBACK + STR_T)       # leg wood inside the stretcher at its lowest point
SLAT_TOP = STR_TOP + SLAT_T
SLAT_FIELD = SLAT_N * SLAT_W + (SLAT_N - 1) * SLAT_GAP
SLAT_L = FRAME_L - 2 * SETBACK                      # to the stretchers' outside faces
SLAT_SIDE = (FRAME_W - 2 * leg_w(SLAT_TOP) - SLAT_FIELD) / 2   # clear between the slat field and a leg
SHELF_CLEAR = APRON_BOTTOM - SLAT_TOP
SLAT_SPAN = FRAME_L - 2 * (SETBACK + STR_T)

# weight (est.)
LEG_VOL = LEG * LEG * TAPER_START + TAPER_L / 3 * (LEG ** 2 + LEG * FOOT + FOOT ** 2)
BASE_VOL = 4 * LEG_VOL + 2 * APRON_T * APRON_H * (LONG_SH + END_SH)
SHELF_VOL = 2 * STR_T * STR_H * STR_SH_TOP + SLAT_N * SLAT_T * SLAT_W * SLAT_L
W_TOP_OVAL = OVAL_AREA * TOP_T / 1728 * DENSITY
W_TOP_RECT = RECT_AREA * TOP_T / 1728 * DENSITY
W_BASE = BASE_VOL / 1728 * DENSITY
W_SHELF = SHELF_VOL / 1728 * DENSITY
W_OVAL = W_TOP_OVAL + W_BASE
# downward push on the very edge that lifts the far legs (no shelf, nothing on the table)
TIP_END = W_OVAL * XF / OVER_END
TIP_SIDE = W_OVAL * YF / OVER_SIDE

# ---- checks --------------------------------------------------------------------------
assert abs((XF / A) ** N_EXP + (YF / B) ** N_EXP) < 1, "leg corners fall outside the oval"
assert CORNER_GAP >= BEV_W + 0.125, f"leg top runs into the underbevel: {CORNER_GAP:.2f}"
assert OVER_SIDE >= BEV_W + 0.125 and OVER_END >= BEV_W + 0.125
assert DOM_CLEAR >= 0.125, f"apron Dominos meet inside the leg: {DOM_CLEAR:.3f}"
assert DOM_NEAR >= 0.3125, f"mortise wall to the leg face too thin: {DOM_NEAR:.3f}"
assert DOM_APRON in (20, 25, 28), "apron plunge depth is not a Domino stop"
assert DOM_EDGE >= 0.25 and REVEAL + DOM_EDGE >= 0.5, "top Domino too near the apron edge or the leg top"
assert DOM_Z[1] + DOM_W * MM / 2 <= APRON_H - 0.25
assert TAPER_START >= REVEAL + APRON_H + 0.25, "taper runs into the apron joint"
assert MT_CLEAR >= 0.0625, f"hand-cut mortises meet: {MT_CLEAR:.3f} (shorten the tenons)"
assert MT_DEPTH > MT_L
assert BUTTON_T <= TOP_T + 0.01, "buttons no longer come out of the top's offcuts"
assert SLOT_DEPTH * MM <= APRON_T - 0.25
assert (APRON_H - MT_W) / 2 >= 0.375
assert MOVE / 2 <= BUTTON_GAP, f"button gap {BUTTON_GAP} too small for {MOVE:.3f} of movement"
assert STR_WALL >= 0.125, f"stretcher wider than the leg where it lands: {STR_WALL:.3f}"
assert leg_w(STR_BOT) - SDOM_LEG * MM >= 0.375, "stretcher Domino nearly through the leg"
assert SLAT_SIDE >= 0.25, f"slats foul the legs: {SLAT_SIDE:.3f}"
assert SHELF_CLEAR >= 5, "shelf too close under the aprons"
assert min(TIP_END, TIP_SIDE) >= 40, f"tips too easily: {TIP_END:.0f} / {TIP_SIDE:.0f} lb"
assert 16 <= H <= 18

EXTRA = """
<style>
  .top{fill:#ecd2ac;fill-opacity:.55;stroke:#4a3320;stroke-width:1.5;stroke-linejoin:round}
  .topsolid{fill:#ecd2ac;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .bev{fill:none;stroke:#7a6a5a;stroke-width:1;stroke-dasharray:2 3}
  .slat{fill:#f3dfbf;stroke:#4a3320;stroke-width:1.1}
  .dom{fill:#b8683f;fill-opacity:.75;stroke:#4a2a18;stroke-width:1}
  .axis{stroke:#7a5c3a;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
  .ang{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .cut{fill:none;stroke:#111;stroke-width:1.6}
  .tick{stroke:#b0452b;stroke-width:1}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def path(d, pts, cls, close=True):
    d.add(f'<path class="{cls}" d="M' + ' L'.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts)
          + (' Z' if close else '') + '"/>')


def rrect_pts(a, b, r, n=14):
    """Outline of a rectangle 2a x 2b with corner radius r, centred on the origin."""
    pts = []
    for cx, cy, a0 in ((a - r, b - r, 0), (-a + r, b - r, 90), (-a + r, -b + r, 180), (a - r, -b + r, 270)):
        for i in range(n + 1):
            t = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


def inset_pts(pts, inset):
    """A closed outline moved inward by `inset` along its normals (the bevel line)."""
    out = []
    n = len(pts)
    for i, (px, py) in enumerate(pts):
        (ax, ay), (bx, by) = pts[i - 1], pts[(i + 1) % n]
        tx, ty = bx - ax, by - ay
        ln = math.hypot(tx, ty) or 1
        nx, ny = ty / ln, -tx / ln                  # one of the two normals
        if nx * px + ny * py > 0:                   # make it point toward the centre
            nx, ny = -nx, -ny
        out.append((px + nx * inset, py + ny * inset))
    return out


def base_plan(d, shelf=True):
    """The leg frame seen from above, as hidden lines under a top."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = sx * XF, sy * YF
            d.rect(min(x0, x0 - sx * LEG), min(y0, y0 - sy * LEG), max(x0, x0 - sx * LEG), max(y0, y0 - sy * LEG), "hid")
    for sy in (-1, 1):
        y1 = sy * (YF - SETBACK)
        d.rect(-XF + LEG, min(y1, y1 - sy * APRON_T), XF - LEG, max(y1, y1 - sy * APRON_T), "hid")
    for sx in (-1, 1):
        x1 = sx * (XF - SETBACK)
        d.rect(min(x1, x1 - sx * APRON_T), -YF + LEG, max(x1, x1 - sx * APRON_T), YF - LEG, "hid")


# ---- plan: both tops -----------------------------------------------------------------
def plan(out):
    s = 14
    d = Drawing(900, 990, 450, 270, s=s)
    d.text(20, 26, f"Plan — both tops on the same base, 1 in = {s} px", "h", "start")
    d.text(20, 44, "Dashed: legs and aprons under the top.  Dotted: where the underbevel starts.", "n", "start")
    # oval
    path(d, OVAL_PTS, "top")
    path(d, inset_pts(OVAL_PTS, BEV_W), "bev")
    base_plan(d)
    d.line(-A - 1, 0, A + 1, 0, "axis"); d.line(0, -B - 1, 0, B + 1, "axis")
    d.text(d.x(0), d.y(-B) - 46, f"Oval top (lead version): superellipse, exponent {N_EXP:g}", "h")
    d.dim_h(-A, A, d.y(-B) - 18, f"{frac(TOP_L)}", pyo=d.y(0))
    d.dim_v(-B, B, d.x(-A) - 22, f"{frac(TOP_W)}", pxo=d.x(0))
    d.dim_h(-XF, XF, d.y(B) + 22, f"{frac(FRAME_L)} leg frame", pyo=d.y(YF), below=True)
    d.dim_v(-YF, YF, d.x(A) + 22, f"{frac(FRAME_W)} frame", pxo=d.x(XF), left=False)
    d.dim_h(XF, A, d.y(0) - 8, f"{frac(OVER_END)}")
    d.leader(d.x(XF), d.y(-YF), d.x(XF) + 40, d.y(-B) + 4, f"{frac(CORNER_GAP)} from leg corner to the edge")
    # grain / boards
    for i in range(1, 4):
        yb = -B + i * TOP_W / 4
        x = A * (1 - (abs(yb) / B) ** N_EXP) ** (1 / N_EXP)
        d.line(-x, yb, x, yb, "ext")
    d.text(d.x(-A + 9), d.y(-B / 4) - 4, "four boards, grain along the length", "n", "start")
    # rectangle
    oy = 34.0
    d2 = Drawing(900, 990, 450, 270 + oy * s, s=s)
    d2.p = d.p
    R = rrect_pts(A, B, RECT_R)
    path(d2, R, "top")
    path(d2, rrect_pts(A - BEV_W, B - BEV_W, max(RECT_R - BEV_W, 0.1)), "bev")
    base_plan(d2)
    d2.line(-A - 1, 0, A + 1, 0, "axis"); d2.line(0, -B - 1, 0, B + 1, "axis")
    d2.text(d2.x(0), d2.y(-B) - 30, f"Rectangular top (alternate): {frac(RECT_R)} corner radius", "h")
    d2.dim_h(-A, A, d2.y(-B) - 10, f"{frac(TOP_L)}", pyo=d2.y(0))
    d2.dim_v(-B, B, d2.x(-A) - 22, f"{frac(TOP_W)}", pxo=d2.x(0))
    d2.dim_h(XF, A, d2.y(0) - 8, f"{frac(OVER_END)}")
    d2.dim_v(YF, B, d2.x(0) + 60, f"{frac(OVER_SIDE)}", left=False)
    d2.leader(d2.x(A - 0.9), d2.y(B - 0.9), d2.x(A - 4), d2.y(B - 1.7), f"R {frac(RECT_R)} corners", "end")
    d2.text(d2.x(0), d2.y(B) + 40,
            f"Same base under both: legs {frac(OVER_END)} in from the ends and {frac(OVER_SIDE)} in from the sides.", "n")
    d.save(out, "Plan of the coffee table showing the oval superellipse top and the alternate rectangular top over the same leg frame", EXTRA)


# ---- shared elevation parts ----------------------------------------------------------
def top_section(d, half, z_top):
    """The top seen edge-on: full thickness in the field, underbevelled to a thin edge."""
    zt, zb, ze = -z_top, -(z_top - TOP_T), -(z_top - EDGE_T)
    d.poly([(-half, zt), (half, zt), (half, ze), (half - BEV_W, zb), (-half + BEV_W, zb), (-half, ze)], "topsolid")


def leg_elev(d, x_out, sign):
    """A leg in elevation; x_out is its outside face, sign +1 if the leg extends toward +x."""
    zt = -LEG_LEN
    pts = [(x_out, zt), (x_out + sign * LEG, zt), (x_out + sign * LEG, zt + TAPER_START),
           (x_out + sign * FOOT, 0), (x_out, 0)]
    d.poly(pts, "leg")


def elevation(out, front=True):
    s = 14 if front else 22
    half_top, half_fr = (A, XF) if front else (B, YF)
    name = "Front" if front else "End"
    d = Drawing(900 if front else 760, 470 if front else 600, 450 if front else 380, 380 if front else 500, s=s)
    d.text(20, 26, f"{name} elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, f"Shown with the optional slatted shelf. Top underbevelled {frac(BEV_W)} wide to a {frac(EDGE_T)} edge.",
           "n", "start")
    d.line(-half_top - 2, 0, half_top + 2, 0, "floor")
    # apron (behind the leg faces, below the reveal)
    za_top, za_bot = -(LEG_LEN - REVEAL), -APRON_BOTTOM
    d.rect(-half_fr + LEG, za_top, half_fr - LEG, za_bot, "wood")
    # shelf
    if front:
        d.rect(-XF + SETBACK, -SLAT_TOP, XF - SETBACK, -STR_TOP, "slat")          # slats, edge on
        for sx in (-1, 1):                                                           # stretcher ends
            x1 = sx * (XF - SETBACK)
            d.rect(min(x1, x1 - sx * STR_T), -STR_TOP, max(x1, x1 - sx * STR_T), -STR_BOT, "shelf")
    else:
        d.poly([(-STR_SH_TOP / 2, -STR_TOP), (STR_SH_TOP / 2, -STR_TOP),
                (STR_SH_BOT / 2, -STR_BOT), (-STR_SH_BOT / 2, -STR_BOT)], "shelf")
        x = -SLAT_FIELD / 2
        for _ in range(SLAT_N):
            d.rect(x, -SLAT_TOP, x + SLAT_W, -STR_TOP, "slat")
            x += SLAT_W + SLAT_GAP
    leg_elev(d, -half_fr, 1)
    leg_elev(d, half_fr, -1)
    top_section(d, half_top, H)
    # dims
    xl = d.x(-half_top)
    d.dim_v(-H, 0, xl - 18, f"{frac(H)}", pxo=d.x(-half_fr))
    d.dim_h(-half_top, half_top, d.y(-H) - 18, f"{frac(2 * half_top)} top", pyo=d.y(-H))
    d.dim_h(-half_fr, half_fr, d.y(0) + 26, f"{frac(2 * half_fr)} outside the legs", pyo=d.y(0), below=True)
    xr = d.x(half_top)
    d.dim_v(-APRON_BOTTOM, 0, xr + 14, f"{frac(APRON_BOTTOM)} under apron", pxo=d.x(half_fr - LEG), left=False)
    d.dim_v(-SLAT_TOP, 0, xr + 46, f"{frac(SLAT_TOP)} shelf", pxo=d.x(half_fr - 2), left=False)
    d.leader(d.x(0), d.y(za_top) - 1, d.x(0), d.y(za_bot) + 30,
             f"{frac(REVEAL)} shadow line: aprons stop below the leg tops", "middle")
    d.text(d.x(-half_top) - 6, d.y(-(H - EDGE_T)) + 18, f"{frac(EDGE_T)} edge", "n", "end")
    d.dim_h(half_fr, half_top, d.y(-LEG_LEN) + 34, f"{frac(half_top - half_fr)}")
    d.save(out, f"{name} elevation of the coffee table: underbevelled top on four tapered legs, aprons set back with a shadow line, optional slatted shelf", EXTRA)


# ---- leg -----------------------------------------------------------------------------
def leg(out):
    s = 30
    d = Drawing(860, 640, 250, 80, s=s)
    d.text(20, 26, f"Leg, four alike in mirrored pairs — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Inside face shown at the right. Both inside faces taper; both outside faces stay straight.", "n", "start")
    L = LEG_LEN
    d.poly([(0, 0), (LEG, 0), (LEG, TAPER_START), (FOOT, L), (0, L)], "leg")
    # apron zone and Dominos on the inside face (seen through the leg, on the mortised face)
    d.line(-0.5, REVEAL, LEG + 3.2, REVEAL, "ext")
    d.line(-0.5, REVEAL + APRON_H, LEG + 3.2, REVEAL + APRON_H, "ext")
    for z in DOM_Z:
        zc = REVEAL + z
        d.rect(DOM_REACH, zc - DOM_W * MM / 2, LEG, zc + DOM_W * MM / 2, "dom")
    d.text(d.x(LEG + 0.3), d.y(REVEAL + APRON_H / 2) + 4,
           f"apron zone: two {DOM_T}×{DOM_L} Dominos, {DOM_LEG} mm deep, centres {frac(REVEAL + DOM_Z[0])} and {frac(REVEAL + DOM_Z[1])} below the leg top",
           "n", "start")
    d.text(d.x(LEG + 0.3), d.y(TAPER_START) + 4, f"taper starts {frac(TAPER_START)} below the leg top", "n", "start")
    # stretcher mortise
    zs = L - STR_TOP + STR_H / 2
    w = leg_w(STR_TOP - STR_H / 2)
    d.rect(w - SDOM_LEG * MM, zs - SDOM_W * MM / 2, w, zs + SDOM_W * MM / 2, "dom")
    d.text(d.x(LEG + 0.3), d.y(zs) + 4,
           f"optional stretcher: one {SDOM_T}×{SDOM_L} Domino, {SDOM_LEG} mm deep, centre {frac(STR_TOP - STR_H / 2)} off the floor",
           "n", "start")
    d.add(f'<text class="ang" x="{d.x(LEG + 0.3):.1f}" y="{d.y(L - 3):.1f}">taper {TAPER_ANGLE:.1f}° on each inside face '
          f'({frac(LEG - FOOT)} in {frac(TAPER_L)})</text>')
    d.dim_v(0, L, d.x(-1.6), f"{frac(LEG_LEN)} leg", pxo=d.x(0))
    d.dim_v(0, TAPER_START, d.x(-0.8), f"{frac(TAPER_START)}", pxo=d.x(0))
    d.dim_h(0, LEG, d.y(0) - 14, f"{frac(LEG)} square", pyo=d.y(0))
    d.dim_h(0, FOOT, d.y(L) + 24, f"{frac(FOOT)} foot", pyo=d.y(L), below=True)
    # sections
    for label, wsec, ox, oy in (("section at the top", LEG, 15.5, 3.0), ("section at the foot", FOOT, 15.5, 9.5)):
        d.rect(ox, oy, ox + wsec, oy + wsec, "leg")
        d.text(d.x(ox + wsec / 2), d.y(oy) - 8, label, "n")
        d.text(d.x(ox + wsec / 2), d.y(oy + wsec) + 16, f"{frac(wsec)} × {frac(wsec)}", "t")
    d.text(d.x(15.5 + LEG / 2), d.y(3.0 + LEG) + 34, "outside corner stays at the top left", "n")
    d.save(out, "One leg of the coffee table: square at the top, tapered on the two inside faces below the apron, with the Domino mortise positions", EXTRA)


# ---- joinery -------------------------------------------------------------------------
def joinery(out):
    s = 110
    d = Drawing(820, 660, 170, 120, s=s)
    d.text(20, 26, f"Leg corner, plan section through the apron Dominos — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Outside corner of the leg at the top left. Each mortise stops short of the other.", "n", "start")
    d.rect(0, 0, LEG, LEG, "leg")
    d.rect(LEG, SETBACK, LEG + 2.3, SETBACK + APRON_T, "wood")       # long apron, running right
    d.rect(SETBACK, LEG, SETBACK + APRON_T, LEG + 2.3, "wood")       # end apron, running down
    da = DOM_APRON * MM
    d.rect(DOM_REACH, DOM_NEAR, LEG + da, DOM_FAR, "dom")
    d.rect(DOM_NEAR, DOM_REACH, DOM_FAR, LEG + da, "dom")
    d.text(d.x(LEG + 1.6), d.y(SETBACK + APRON_T) + 16, "long apron", "n")
    d.text(d.x(SETBACK + APRON_T) + 8, d.y(LEG + 1.9), "end apron", "n", "start")
    d.dim_h(0, LEG, d.y(0) - 34, f"{frac(LEG)} leg", pyo=d.y(0))
    d.dim_v_text(0, SETBACK, d.x(LEG + 2.5), f"{frac(SETBACK)} set-back", pxo=d.x(LEG))
    d.dim_v_text(0, DOM_NEAR, d.x(-0.3), f"{DOM_NEAR:.2f}″ wall", pxo=d.x(DOM_REACH), side="left")
    d.dim_h_small(DOM_FAR, DOM_REACH, d.y(1.25), f"{DOM_CLEAR:.2f}″ between", pyo=d.y(DOM_FAR))
    tx, ty = d.x(LEG + 0.5), d.y(LEG + 0.5)
    for i, line in enumerate((
            f"Domino {DOM_T}×{DOM_L}: {DOM_LEG} mm into the leg, {DOM_APRON} mm into the apron,",
            f"two per joint, {frac(DOM_SPACING)} apart, centred on the apron's thickness.",
            f"Mortise sits {DOM_NEAR:.2f}″ to {DOM_FAR:.2f}″ from the leg's outside face.",
            f"Hand-cut alternative: {frac(MT_T)} × {frac(MT_W)} tenon, {frac(MT_L)} long,",
            f"mortise {frac(MT_DEPTH)} deep on the same centre line; the two",
            f"mortises pass with {MT_CLEAR:.2f}″ between them, so no mitred tips.")):
        d.text(tx, ty + 18 * i, line, "n", "start")
    d.save(out, "Plan section of a leg corner: two apron Dominos entering from adjacent faces and stopping short of each other, aprons set back from the leg faces", EXTRA)


def edge(out):
    s = 90
    e = Drawing(900, 640, 380, 200, s=s)
    e.text(20, 26, f"Top edge, apron and button, section across a long side — 1 in = {s} px", "h", "start")
    e.text(20, 44, "Cut midway along a long apron. The leg (dashed) is beyond; the top rests on the four leg tops.", "n", "start")
    over = OVER_SIDE
    zt = -TOP_T
    e.rect(-LEG, 0, 0, 4.2, "hid")
    bx1 = -SETBACK - APRON_T
    e.rect(bx1, REVEAL, -SETBACK, REVEAL + APRON_H, "wood")
    st = REVEAL + SLOT_DOWN
    R = bx1 - BUTTON_GAP
    Lb = R - 1.4
    e.poly([(Lb, 0), (R, 0), (R, st + 0.03), (bx1 + SLOT_DEPTH * MM - 0.08, st + 0.03),
            (bx1 + SLOT_DEPTH * MM - 0.08, BUTTON_T), (Lb, BUTTON_T)], "shelf")
    e.line((Lb + R) / 2, BUTTON_T, (Lb + R) / 2, -0.5, "axis")
    e.poly([(-3.6, zt), (over, zt), (over, zt + EDGE_T), (over - BEV_W, 0), (-3.6, 0)], "topsolid")
    e.dim_v_text(zt, 0, e.x(-3.6) - 12, f"{frac(TOP_T)}", side="left")
    e.dim_v_text(zt, zt + EDGE_T, e.x(over) + 14, f"{frac(EDGE_T)} edge", pxo=e.x(over))
    e.dim_h(over - BEV_W, over, e.y(0) + 28, f"{frac(BEV_W)} bevel, {BEV_ANGLE:.0f}°", pyo=e.y(0), below=True)
    e.dim_h(0, over, e.y(zt) - 14, f"{frac(over)} overhang at the sides", pyo=e.y(0))
    e.dim_v_text(0, REVEAL, e.x(0.5), f"{frac(REVEAL)} shadow line", pxo=e.x(-SETBACK))
    e.dim_h_small(R, bx1, e.y(REVEAL + 0.12), f"{frac(BUTTON_GAP)} gap", side="left")
    e.leader(e.x(Lb + 0.3), e.y(BUTTON_T), e.x(-3.2), e.y(1.7), "button", "end")
    e.text(e.x(-3.6), e.y(4.35),
           f"Button: {frac(BUTTON_T)} thick (a top offcut), screwed up into the top; its tongue sits in an {DOM_T} mm Domino slot "
           f"{SLOT_DEPTH} mm deep, {frac(SLOT_DOWN)} below the apron's top edge.", "n", "start")
    e.leader(e.x(-SETBACK - APRON_T / 2), e.y(REVEAL + APRON_H - 0.3), e.x(0.5), e.y(REVEAL + APRON_H - 0.3),
             f"apron, {frac(APRON_T)} × {frac(APRON_H)}, set back {frac(SETBACK)}", "start")
    e.text(e.x(-LEG / 2), e.y(4.0), "leg, beyond", "n")
    e.text(e.x(-3.6), e.y(4.7),
           f"The top moves about {MOVE:.2f}″ across its {frac(TOP_W)} width through the year ({MC_SWING:g}% moisture swing, est.), "
           f"half of it at each long side.", "n", "start")
    e.save(out, "Section of the top edge: underbevel to a thin edge, shadow line above the set-back apron, and a button in a Domino slot holding the top", EXTRA)


# ---- 1:1 template (one quarter of the oval) ------------------------------------------
def template(out):
    s = 40
    d = Drawing(1060, 600, 50, 80, s=s)
    d.text(20, 26, "Oval top, one quarter at full size — print with print_tiles.py --ppi 40 --grid", "h", "start")
    d.text(20, 44, "Centre of the top is the lower left corner. Flip the pattern on the two centre lines to mark all four quarters.",
           "n", "start")
    q = [(0, 0)] + [(px, B - py) for px, py in (oval(math.pi / 2 * i / 180) for i in range(180, -1, -1))]
    # y measured down from the long centre line's far side: put the centre at the bottom left
    pts = [(px, py) for px, py in q[1:]]
    path(d, [(0, B)] + pts + [(A, B)], "cut", close=False)
    d.line(0, 0, 0, B, "axis"); d.line(0, B, A, B, "axis")
    d.text(d.x(0) + 6, d.y(B) + 16, "centre of the top", "n", "start")
    d.text(d.x(A / 2), d.y(B) + 16, "long centre line", "n")
    for x in range(0, int(A) + 1, 2):
        y = oval_y(x)
        d.line(x, B, x, B - y, "ext")
        d.add(f'<line class="tick" x1="{d.x(x) - 5:.1f}" y1="{d.y(B - y):.1f}" x2="{d.x(x) + 5:.1f}" y2="{d.y(B - y):.1f}"/>')
        if x < A:
            d.text(d.x(x) + 4, d.y(B - y / 2), frac(y), "t", "start")
    # the alternate rectangle's corner, for comparison
    rc = [(A - RECT_R + RECT_R * math.cos(math.radians(a)), B - (B - RECT_R + RECT_R * math.sin(math.radians(a))))
          for a in range(0, 91, 5)]
    path(d, [(A, B)] + rc + [(0, 0)], "bev", close=False)
    d.text(d.x(A) - 8, d.y(0) + 16, f"dotted: rectangular top, R {frac(RECT_R)}", "n", "end")
    # leg position
    d.rect(XF - LEG, B - YF, XF, B - YF + LEG, "hid")
    d.text(d.x(XF - LEG / 2), d.y(B - YF + LEG) + 14, "leg", "n")
    d.dim_h(0, A, d.y(B) + 44, f"{frac(A)} half length", below=True)
    d.dim_v(0, B, d.x(A) + 30, f"{frac(B)} half width", left=False)
    d.save(out, "Full-size quarter template of the oval superellipse top with offsets every 2 inches", EXTRA)


def bdft(t, w, l, n=1):
    return n * t * w * l / 144


def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "mcm-coffee-table-plan.svg"))
    elevation(os.path.join(OUT, "mcm-coffee-table-front.svg"), True)
    elevation(os.path.join(OUT, "mcm-coffee-table-end.svg"), False)
    leg(os.path.join(OUT, "mcm-coffee-table-leg.svg"))
    joinery(os.path.join(OUT, "mcm-coffee-table-joinery.svg"))
    edge(os.path.join(OUT, "mcm-coffee-table-edge.svg"))
    template(os.path.join(OUT, "mcm-coffee-table-template.svg"))

    print(f"top {frac(TOP_L)} x {frac(TOP_W)} x {frac(TOP_T)}, {frac(H)} high; oval exponent {N_EXP:g}; rectangle R {frac(RECT_R)}")
    print(f"underbevel {frac(BEV_W)} wide x {frac(BEV_RISE)} rise ({BEV_ANGLE:.1f} deg), edge {frac(EDGE_T)}")
    print(f"leg frame {frac(FRAME_L)} x {frac(FRAME_W)}; overhang {frac(OVER_END)} ends, {frac(OVER_SIDE)} sides")
    print(f"oval: leg corner to edge {CORNER_GAP:.2f} ({frac(CORNER_GAP)}); area {OVAL_AREA:.0f} sq in (rectangle {RECT_AREA:.0f})")
    print(f"leg {frac(LEG)} sq x {frac(LEG_LEN)}; taper from {frac(TAPER_START)} below the top to a {frac(FOOT)} foot, "
          f"{TAPER_ANGLE:.2f} deg over {frac(TAPER_L)}")
    print(f"aprons {frac(APRON_T)} x {frac(APRON_H)}: long {frac(LONG_SH)}, end {frac(END_SH)} shoulder to shoulder; "
          f"bottom edge {frac(APRON_BOTTOM)} off the floor")
    print(f"Domino {DOM_T}x{DOM_L}: {DOM_LEG} mm in the leg, {DOM_APRON} mm in the apron; centres {frac(DOM_Z[0])} and {frac(DOM_Z[1])} "
          f"below the apron top ({frac(REVEAL + DOM_Z[0])}, {frac(REVEAL + DOM_Z[1])} below the leg top)")
    print(f"  mortise {DOM_NEAR:.3f}-{DOM_FAR:.3f} from the leg face; wall {DOM_NEAR:.3f}; between mortises {DOM_CLEAR:.3f}")
    print(f"hand-cut: tenon {frac(MT_T)} x {frac(MT_W)} x {frac(MT_L)}, mortise {frac(MT_DEPTH)} deep; between mortises {MT_CLEAR:.3f}; "
          f"cut lengths {frac(LONG_SH + 2 * MT_L)} and {frac(END_SH + 2 * MT_L)}")
    print(f"movement across {frac(TOP_W)}: {MOVE:.3f} at {MC_SWING:g}% swing; button {BUTTON_T:.3f} thick ({frac(BUTTON_T)}), slot top {frac(REVEAL + SLOT_DOWN)} below the leg top")
    print(f"shelf: stretchers {frac(STR_T)} x {frac(STR_H)}, top edge {frac(STR_TOP)}; shoulders {STR_SH_TOP:.3f} top / {STR_SH_BOT:.3f} bottom "
          f"({frac(STR_SH_TOP)} / {frac(STR_SH_BOT)}), ends {TAPER_ANGLE:.1f} deg off square; leg {leg_w(STR_TOP):.3f}-{leg_w(STR_BOT):.3f} wide there")
    print(f"  slats {SLAT_N} x {frac(SLAT_T)} x {frac(SLAT_W)} x {frac(SLAT_L)}, {frac(SLAT_GAP)} gaps, field {frac(SLAT_FIELD)}; "
          f"{SLAT_SIDE:.2f} clear of the legs; top {frac(SLAT_TOP)}; {frac(SHELF_CLEAR)} under the aprons; span {frac(SLAT_SPAN)}")
    print(f"weight (est.): oval top {W_TOP_OVAL:.1f} lb (rectangle {W_TOP_RECT:.1f}), base {W_BASE:.1f}, shelf {W_SHELF:.1f}; "
          f"table {W_OVAL:.0f} lb, {W_OVAL + W_SHELF:.0f} with shelf")
    print(f"tip load on the edge (est., oval, no shelf): {TIP_END:.0f} lb at an end, {TIP_SIDE:.0f} lb at a side; "
          f"with shelf {(W_OVAL + W_SHELF) * XF / OVER_END:.0f} / {(W_OVAL + W_SHELF) * YF / OVER_SIDE:.0f}")
    print("oval offsets from the long centre line, every 2 in from the centre:")
    print("  " + ", ".join(f"{x}: {frac(oval_y(x))}" for x in range(0, int(A) + 1, 2)))

    board_w = (TOP_W + 1) / 4
    cut = [
        ("Top boards", 4, TOP_T, board_w, TOP_L + 1, "5/4"),
        ("Legs", 4, LEG, LEG, LEG_LEN, "8/4"),
        ("Long aprons", 2, APRON_T, APRON_H, LONG_SH, "4/4"),
        ("End aprons", 2, APRON_T, APRON_H, END_SH, "4/4"),
        ("Buttons (top offcuts)", 8, BUTTON_T, 1.25, 1.75, "5/4"),
        ("(shelf) end stretchers", 2, STR_T, STR_H, STR_SH_BOT, "4/4"),
        ("(shelf) slats", SLAT_N, SLAT_T, SLAT_W, SLAT_L, "4/4"),
    ]
    rough = {"5/4": 1.25, "8/4": 2.0, "4/4": 1.0}
    tot = {}
    print("cut list (Domino version; finished sizes):")
    for name, n, t, w, l, st in cut:
        bf = bdft(rough[st], w + 0.25, l + 1, n)
        key = st + (" shelf" if name.startswith("(shelf)") else "")
        tot[key] = tot.get(key, 0) + bf
        print(f"  {name:24s} {n} x {frac(t)} x {frac(w)} x {frac(l)}  ({st}, {bf:.1f} bd ft rough)")
    print("board feet, net of waste: " + ", ".join(f"{k} {v:.1f}" for k, v in tot.items()))
    print("  buy about 30% over: " + ", ".join(f"{k} {v * 1.3:.1f}" for k, v in tot.items()))


if __name__ == "__main__":
    main()
