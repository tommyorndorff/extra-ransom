#!/usr/bin/env python3
"""SVG drawings for the three-legged stick stool (vernacular-furniture plan).

Usage: python3 tools/woodworking/stick_stool_drawings.py
Writes public/static/woodworking/stick-stool-{plan,front,side,leg,joinery}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
from modern_craftsman_drawings.py. The page tables are written by hand, so
update them from the numbers this script prints.

Layout: three legs 120 degrees apart, splayed straight out along their radial
planes. Leg C is at the front (plan angle 270 deg); A and B are at 30 and 150
deg. Cross post (T): one stretcher A-B, and a stem from leg C to the middle of
A-B (the stem runs through the seat centre, square to A-B). Seat grain runs
front to back (along the stem). Legs A and B are turned so a flat faces the
A-B post. milk_stool_drawings.py and creepie_drawings.py import frac, circle,
leg_quad and EXTRA from here: leave those four as they are.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

def frac(v):
    """Like the shared frac, but with a space between whole and fraction (15 7/16″)."""
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s

# ---- chosen design values ------------------------------------------------------------
SEAT_D = 15.0            # seat diameter (chosen)
SEAT_T = 1.75            # seat thickness (chosen)
SEAT_EDGE = 0.75         # visible edge left by the underbevel (chosen)
BEVEL_W = 0.875          # underbevel width, measured in from the rim (chosen)
SEAT_H = 18.0            # floor to seat top (chosen)
SPLAY = 15.0             # leg lean from vertical, degrees (chosen; check vs the Brown book)
R_TOP = 5.5              # leg axis radius where it meets the seat underside (chosen)
TENON_D = 1.0            # wedged through tenon on each leg (chosen)
TENON_PROUD = 0.25       # tenon left proud of the seat top at its LOW side, to trim (chosen)
LEG_TOP_W = 1.75         # octagon, across flats, at the seat (chosen)
LEG_FOOT_W = 1.125       # octagon, across flats, at the floor (chosen)
STR_H = 7.0              # cross post height above the floor, axis (chosen)
STR_MID = 1.125          # cross post diameter at mid-length (chosen)
STR_END = 0.75           # cross post diameter at the shoulders (chosen)
STR_TENON_D = 0.625      # cross post through tenon into the legs (chosen)
STR_TENON_L = 1.625      # ... cut length, through the leg and a little proud (chosen)
STEM_TENON_D = 0.5       # stem tenon through the swelled middle of the A-B post (chosen)
STEM_TENON_L = 1.25      # ... cut length (chosen)
TENON_SHOW = 0.0625      # stretcher tenon ends left proud and chamfered (chosen)
LEG_BLANK_EXTRA = 0.25   # leg blank left long at the foot (chosen)
SEAT_JOINT_X = 2.5       # glue lines of a three-board seat, each side of the centre line (chosen)
LEG_WEDGE_T = 0.21875    # leg wedge thickness at the thick end, 3/16 to 1/4 (chosen)
DENSITY = {"cherry": 35.0, "ash": 41.0}     # lb/ft^3 at 12% MC (est.)

# ---- derived -------------------------------------------------------------------------
TH = math.radians(SPLAY)
UNDER = SEAT_H - SEAT_T                      # floor to seat underside
LEG_VIS = UNDER / math.cos(TH)               # leg axis length, floor to underside
# The shoulder is cut at the splay angle, so it lies flat on the seat underside and the
# axis lengths below hold. The tenon end is square to the axis, so its low side sits
# (TENON_D/2)*tan below the axis point: add that so even the low side stands proud.
TENON_L = SEAT_T / math.cos(TH) + (TENON_D / 2) * math.tan(TH) + TENON_PROUD
TENON_PROUD_AXIS = TENON_L - SEAT_T / math.cos(TH)
SHOULDER_RUN = (LEG_TOP_W / 2) * math.tan(TH)    # the angled shoulder runs this far up and down the axis
TENON_ROUND = TENON_L + SHOULDER_RUN         # longest side of the round, at the shoulder's low point
LEG_BLANK = LEG_VIS + TENON_L + LEG_BLANK_EXTRA
R_FOOT = R_TOP + UNDER * math.tan(TH)        # foot radius
INRADIUS = R_FOOT * math.cos(math.radians(60))   # tip-over distance, centre to the foot triangle edge
RIM_OVER = SEAT_D / 2 - INRADIUS             # seat rim beyond the tip line, midway between two feet
ANG = {"A": 30.0, "B": 150.0, "C": 270.0}
R_FLAT = SEAT_D / 2 - BEVEL_W                # flat part of the seat underside
BEVEL_RISE = SEAT_T - SEAT_EDGE
BEVEL_ANG = math.degrees(math.atan2(BEVEL_RISE, BEVEL_W))
R_TOPFACE = R_TOP - SEAT_T * math.tan(TH)    # tenon centre where it comes out of the seat top

def r_at(h):
    """Leg axis radius at height h above the floor."""
    return R_FOOT - h * math.tan(TH)

def leg_w(h):
    """Octagon across flats at height h (linear taper along the axis)."""
    return LEG_FOOT_W + (LEG_TOP_W - LEG_FOOT_W) * (h / math.cos(TH)) / LEG_VIS

R_STR = r_at(STR_H)
W_STR = leg_w(STR_H)
AB_CC = 2 * R_STR * math.sin(math.radians(60))   # leg A to leg B axis to axis at STR_H
STEM_CC = 1.5 * R_STR                            # leg C to the middle of A-B
# compound angle between the A-B post and leg A's axis: post is 30 deg off leg A's radial plane
AB_ANGLE = math.degrees(math.acos(-math.cos(math.radians(30)) * math.sin(TH)))   # ~103 deg, i.e. 90 + COMP
COMP = AB_ANGLE - 90.0
# Legs A and B are turned so a flat faces the post; the post then crosses the leg flat to flat.
AB_THRU = W_STR / math.cos(math.radians(COMP))   # length of the mortise through leg A or B
STEM_THRU = W_STR / math.cos(TH)                 # ... through leg C
AB_SHOULDER = AB_CC - AB_THRU                    # shoulder to shoulder (est.: take it from the dry fit)
STEM_SHOULDER = STEM_CC - STEM_THRU / 2 - STR_MID / 2
AB_CUT = AB_SHOULDER + 2 * STR_TENON_L
STEM_CUT = STEM_SHOULDER + STR_TENON_L + STEM_TENON_L
SHOULDER_OUT = R_TOP + (LEG_TOP_W / 2) / math.cos(TH)     # outer edge of the leg shoulder on the underside
TOP_WALL = SEAT_D / 2 - (R_TOP + (TENON_D / 2) / math.cos(TH))   # seat wood outside the underside hole
SHOULDER_FLAT = R_FLAT - SHOULDER_OUT            # flat left between the shoulder and the underbevel
STR_WALL = (W_STR - STR_TENON_D) / 2             # leg wood each side of the through mortise
POST_WALL = (STR_MID - STEM_TENON_D) / 2         # A-B post wood each side of the stem mortise

def _oct_area(w):
    return 2 * (math.sqrt(2) - 1) * w * w

def _frustum(d1, d2, length):
    return math.pi * length * (d1 * d1 + d1 * d2 + d2 * d2) / 12

SEAT_VOL = (math.pi * (SEAT_D / 2) ** 2 * SEAT_T
            - 0.5 * BEVEL_W * BEVEL_RISE * 2 * math.pi * (SEAT_D / 2 - BEVEL_W / 3))
LEG_VOL = (LEG_VIS * (_oct_area(LEG_TOP_W) + _oct_area(LEG_FOOT_W)
                      + 2 * (math.sqrt(2) - 1) * LEG_TOP_W * LEG_FOOT_W) / 3
           + math.pi * (TENON_D / 2) ** 2 * SEAT_T / math.cos(TH))
STR_VOL = sum(2 * _frustum(STR_END, STR_MID, L / 2) for L in (AB_CC, STEM_CC))
WEIGHT = (SEAT_VOL * DENSITY["cherry"] + (3 * LEG_VOL + STR_VOL) * DENSITY["ash"]) / 1728
RIM_LOAD = WEIGHT * INRADIUS / RIM_OVER      # load on the rim, midway between two feet, that lifts the third

assert SEAT_H - SEAT_T == UNDER and UNDER > STR_H + 4
assert INRADIUS >= 4.5, f"stool too tippy: {INRADIUS:.2f}"
assert RIM_OVER <= 3.0, f"seat rim overhangs the tip line too far: {RIM_OVER:.2f}"
assert TOP_WALL >= 0.75, f"seat wall at the holes too thin: {TOP_WALL:.2f}"
assert SHOULDER_FLAT >= 0.125, f"underbevel runs under the leg shoulder: {SHOULDER_FLAT:.2f}"
assert 0.5 <= SEAT_EDGE <= SEAT_T / 2 + 0.01
assert STR_WALL >= 0.34, f"leg wall at the cross post mortise too thin: {STR_WALL:.2f}"
assert POST_WALL >= 0.3, f"A-B post wall at the stem mortise too thin: {POST_WALL:.2f}"
assert STR_END - STR_TENON_D >= 0.125 and STR_END - STEM_TENON_D >= 0.125     # a shoulder to seat
assert STR_TENON_L >= max(AB_THRU, STEM_THRU) + TENON_SHOW + 0.0625, "leg-end stretcher tenon too short"
assert STEM_TENON_L >= STR_MID + TENON_SHOW + 0.0625, "stem tenon does not come through the post"
assert TENON_PROUD_AXIS - (TENON_D / 2) * math.tan(TH) >= 0.249, "leg tenon not proud at its low side"
assert LEG_TOP_W > TENON_D + 0.375
assert STEM_SHOULDER > 4 and AB_SHOULDER > 4
assert SEAT_JOINT_X + 1.0 < R_TOP * math.cos(math.radians(30)) - TENON_D / 2 and SEAT_JOINT_X > TENON_D / 2 + 1.0
assert 0.1875 <= LEG_WEDGE_T <= 0.25

EXTRA = """
<style>
  .seat{fill:#e8d3a8;stroke:#4a3320;stroke-width:1.3}
  .str{fill:#d9b98a;stroke:#4a3320;stroke-width:1.2}
  .wedge{fill:#b8683f;stroke:#4a2a18;stroke-width:1}
  .axis{stroke:#7a5c3a;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
  .ang{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

def pol(r, ang):
    a = math.radians(ang)
    return r * math.cos(a), r * math.sin(a)

def circle(d, cx, cy, r, cls="hid"):
    fill = '' if cls in ("seat", "leg") else ' fill="none"'
    d.add(f'<circle class="{cls}"{fill} cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')

def leg_quad(top, foot, wt, wf, horiz=True):
    """Outline of a tapered leg seen in elevation; top/foot are (u, z) axis points."""
    (u1, z1), (u2, z2) = top, foot
    return [(u1 - wt / 2, z1), (u1 + wt / 2, z1), (u2 + wf / 2, z2), (u2 - wf / 2, z2)]

# ---- helpers for this stool ------------------------------------------------------------
def spindle(p, q, w_end=STR_END, w_mid=STR_MID):
    """Outline of a cross post swelled at mid-length, from point p to point q."""
    (x1, y1), (x2, y2) = p, q
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return [(x1 + nx * w_end / 2, y1 + ny * w_end / 2), (mx + nx * w_mid / 2, my + ny * w_mid / 2),
            (x2 + nx * w_end / 2, y2 + ny * w_end / 2), (x2 - nx * w_end / 2, y2 - ny * w_end / 2),
            (mx - nx * w_mid / 2, my - ny * w_mid / 2), (x1 - nx * w_end / 2, y1 - ny * w_end / 2)]

def octagon(cx, cy, w, rot=0.0):
    """Octagon w across flats; rot=0 puts a flat square to the +x direction."""
    r = w / 2 / math.cos(math.radians(22.5))
    return [(cx + r * math.cos(math.radians(rot + 22.5 + 45 * i)),
             cy + r * math.sin(math.radians(rot + 22.5 + 45 * i))) for i in range(8)]

def seat_section(d, top=-SEAT_H):
    """Seat in elevation, with the underbevel (z is negative upward, as in the elevations)."""
    R = SEAT_D / 2
    d.poly([(-R, top), (R, top), (R, top + SEAT_EDGE), (R_FLAT, top + SEAT_T),
            (-R_FLAT, top + SEAT_T), (-R, top + SEAT_EDGE)], "seat")

# ---- plan ----------------------------------------------------------------------------
def plan(path):
    s = 30
    d = Drawing(900, 800, 450, 390, s=s)
    d.text(20, 26, f"Plan view (seen from above) — 1 in = {s} px", "h", "start")
    circle(d, 0, 0, R_FOOT + 0.8, "ext")
    d.text(d.x(0), d.y(-R_FOOT - 0.8) - 6, f"foot circle {frac(2 * R_FOOT)} across", "n")
    circle(d, 0, 0, SEAT_D / 2, "seat")
    circle(d, 0, 0, R_FLAT, "hid")                      # where the underbevel starts
    # seat grain (front to back) and the glue lines of a three-board seat
    for gx in (-SEAT_JOINT_X, SEAT_JOINT_X):
        h = math.sqrt((SEAT_D / 2) ** 2 - gx * gx)
        d.add(f'<line x1="{d.x(gx):.1f}" y1="{d.y(-h):.1f}" x2="{d.x(gx):.1f}" y2="{d.y(h):.1f}" '
              f'stroke="#7a5c3a" stroke-width="1" stroke-dasharray="14 5"/>')
    d.add(f'<line x1="{d.x(3.6):.1f}" y1="{d.y(4.6):.1f}" x2="{d.x(3.6):.1f}" y2="{d.y(0.6):.1f}" stroke="#b0452b" stroke-width="1.6"/>')
    for yy, dy in ((0.6, 0.35), (4.6, -0.35)):
        d.add(f'<polyline fill="none" stroke="#b0452b" stroke-width="1.6" points="{d.x(3.45):.1f},{d.y(yy + dy):.1f} '
              f'{d.x(3.6):.1f},{d.y(yy):.1f} {d.x(3.75):.1f},{d.y(yy + dy):.1f}"/>')
    d.add(f'<text class="ang" x="{d.x(3.85):.1f}" y="{d.y(2.4):.1f}">seat grain,</text>')
    d.add(f'<text class="ang" x="{d.x(3.85):.1f}" y="{d.y(2.9):.1f}">front to back</text>')
    pts = {k: pol(R_STR, a) for k, a in ANG.items()}
    ax, ay = pts["A"]; bx, by = pts["B"]; cx, cy = pts["C"]
    # cross posts, below the seat (drawn over it so the T reads)
    d.poly(spindle((bx, -by), (ax, -ay)), "str")
    d.poly(spindle((cx, -cy), (0, -ay)), "str")
    for k, a in ANG.items():
        tx, ty = pol(R_TOP, a)
        fx, fy = pol(R_FOOT, a)
        ux, uy = pol(R_TOPFACE, a)
        d.line(tx, -ty, fx, -fy, "axis")
        circle(d, tx, -ty, TENON_D / 2, "hid")          # hole in the underside
        circle(d, ux, -uy, TENON_D / 2, "leg")          # tenon end in the seat top
        d.add(f'<line class="wedge" x1="{d.x(ux - TENON_D / 2):.1f}" y1="{d.y(-uy):.1f}" x2="{d.x(ux + TENON_D / 2):.1f}" '
              f'y2="{d.y(-uy):.1f}" stroke="#b8683f" stroke-width="3"/>')
        # legs A and B are turned so a flat faces the A-B post (the post runs along x)
        d.poly(octagon(fx, -fy, LEG_FOOT_W, 0.0 if k in ("A", "B") else 90.0), "leg")
        d.text(d.x(fx) + (34 if fx > 0.1 else -34 if fx < -0.1 else 0), d.y(-fy) + (4 if k != "C" else 36), f"leg {k}", "n")
    d.text(d.x(0), d.y(-ay) - 22, f"A–B post, {frac(AB_CUT)} cut length", "n")
    d.text(d.x(0.75), d.y(2.6), "T stem", "n", "start")
    d.dim_h(-SEAT_D / 2, SEAT_D / 2, d.y(-SEAT_D / 2) - 18, f"{frac(SEAT_D)} seat", pyo=d.y(-1.5))
    d.add(f'<text class="ang" x="{d.x(-13.8):.1f}" y="{d.y(-10.6):.1f}">splay {SPLAY:g}° radial, posts at {STR_H:g}″</text>')
    yb = d.y(R_FOOT + 0.8) + 40
    d.text(d.x(0), yb, f"Small solid circles: tenon ends in the seat top, wedge kerfs all square to the grain.  "
                       f"Dashed small circles: holes in the underside, {frac(2 * R_TOP)} across.", "n")
    d.text(d.x(0), yb + 18, f"Dashed ring: the underbevel starts {frac(BEVEL_W)} in from the rim.  Long dashes: glue lines of a three-board seat, "
                            f"{frac(SEAT_JOINT_X)} each side of centre (never through a hole).", "n")
    d.text(d.x(0), yb + 36, "Octagons: feet. Legs A and B are turned so a flat faces the A–B post.", "n")
    d.save(path, "Plan view of the three-legged stick stool: round seat with its grain running front to back, three legs splayed out along their radial planes, and the T cross post", EXTRA)

# ---- elevations ----------------------------------------------------------------------
def elevation(path, front=True):
    s = 24
    d = Drawing(780, 590, 390, 530, s=s)
    d.text(20, 26, f"{'Front' if front else 'Side'} elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, ("Leg C toward the viewer; A–B post runs left to right." if front
                    else "Seen from the right: legs A and B overlap; the T stem runs left to right; dashed circle: the A–B post behind them."), "n", "start")
    d.line(-11.5, 0, 11.5, 0, "floor")

    def pt(r, a, z):
        x, y = pol(r, a)
        return (x if front else y), -z

    seat_section(d)
    ax, _ = pt(R_STR, ANG["A"], STR_H); bx, _ = pt(R_STR, ANG["B"], STR_H)
    if front:
        d.poly(spindle((bx, -STR_H), (ax, -STR_H)), "str")
    else:
        sx, _ = pt(R_STR, ANG["C"], STR_H)
        mx = R_STR * math.sin(math.radians(30))     # middle of A-B, plan y
        d.poly(spindle((sx, -STR_H), (mx, -STR_H)), "str")
    for k in ("A", "B", "C"):
        tx, tz = pt(R_TOP, ANG[k], UNDER)
        fx, fz = pt(R_FOOT, ANG[k], 0)
        d.poly(leg_quad((tx, tz), (fx, fz), LEG_TOP_W, LEG_FOOT_W), "leg")
    if front:
        circle(d, 0, -STR_H, STEM_TENON_D / 2, "hid")   # stem tenon end showing in the post
    else:
        circle(d, mx, -STR_H, STR_MID / 2, "hid")       # A-B post, end on, hidden behind legs A and B
    d.dim_v(-SEAT_H, 0, d.x(-9.6), f"{frac(SEAT_H)} seat height", pxo=d.x(-SEAT_D / 2))
    d.dim_v(-UNDER, 0, d.x(-10.8), f"{frac(UNDER)} to underside", pxo=d.x(-R_FLAT))
    d.dim_v(-STR_H, 0, d.x(11.0), f"{frac(STR_H)} post", pxo=d.x(9.0))
    d.dim_v(-SEAT_H, -SEAT_H + SEAT_EDGE, d.x(9.4), f"{frac(SEAT_EDGE)} edge", pxo=d.x(SEAT_D / 2))
    d.dim_h(-SEAT_D / 2, SEAT_D / 2, d.y(-SEAT_H) - 22, f"{frac(SEAT_D)}", pyo=d.y(-SEAT_H))
    d.text(d.x(0), d.y(0) + 28, f"foot spread {frac(2 * R_FOOT * math.cos(math.radians(30)))} across A–B"
           if front else f"foot spread {frac(R_FOOT * 1.5)} front to back", "t")
    d.save(path, "Front elevation of the stick stool" if front else "Side elevation of the stick stool", EXTRA)

# ---- leg detail ----------------------------------------------------------------------
def leg(path):
    s = 26
    d = Drawing(860, 760, 280, 90, s=s)
    d.text(20, 26, f"Leg, one of three — 1 in = {s} px (axis length, straight)", "h", "start")
    # axis runs vertical on the page: y = distance from the tenon end. Left = toward the seat centre.
    L = LEG_BLANK
    sh = SHOULDER_RUN
    w_end = LEG_FOOT_W + (LEG_TOP_W - LEG_FOOT_W) * (-LEG_BLANK_EXTRA) / LEG_VIS      # blank end width
    d.poly([(-LEG_TOP_W / 2, TENON_L - sh), (LEG_TOP_W / 2, TENON_L + sh), (w_end / 2, L), (-w_end / 2, L)], "leg")
    d.poly([(-TENON_D / 2, 0), (TENON_D / 2, 0), (TENON_D / 2, TENON_L + sh * TENON_D / LEG_TOP_W),
            (-TENON_D / 2, TENON_L - sh * TENON_D / LEG_TOP_W)], "face")
    d.line(0, -0.3, 0, L + 0.3, "axis")
    d.text(d.x(LEG_TOP_W / 2 + 0.35), d.y(TENON_L + sh) + 4,
           f"shoulder, cut at {SPLAY:g}° so it lies flat on the seat underside", "n", "start")
    d.text(d.x(LEG_TOP_W / 2 + 0.35), d.y(TENON_L + sh) + 20,
           f"(runs {frac(sh)} up and down from the axis; outer side of the leg is this one)", "t", "start")
    yf = L - LEG_BLANK_EXTRA
    d.line(-1.3, yf, 1.3, yf, "hid")
    d.text(d.x(1.4), d.y(yf) + 4, f"foot, cut parallel to the floor (blank {frac(LEG_BLANK_EXTRA)} long)", "n", "start")
    ym = yf - STR_H / math.cos(TH)
    mw = leg_w(STR_H)
    d.rect(-mw / 2, ym - STR_TENON_D / 2, mw / 2, ym + STR_TENON_D / 2, "hid")
    d.text(d.x(mw / 2 + 0.4), d.y(ym) + 4,
           f"post mortise, {frac(STR_TENON_D)} round, through, {frac(STR_H)} up from the floor", "n", "start")
    d.text(d.x(mw / 2 + 0.4), d.y(ym) + 20, f"leg is {frac(mw)} across flats here; {frac(STR_WALL)} of wood each side", "t", "start")
    d.dim_v(0, L, d.x(-3.3), f"{frac(LEG_BLANK)} blank", pxo=d.x(-w_end / 2 - 0.3))
    d.dim_v(0, TENON_L, d.x(-2.3), f"{frac(TENON_L)} tenon at the axis", pxo=d.x(0))
    d.dim_v(TENON_L, yf, d.x(-4.3), f"{frac(LEG_VIS)} shoulder to floor", pxo=d.x(0))
    d.dim_h(-LEG_TOP_W / 2, LEG_TOP_W / 2, d.y(0) - 16, f"{frac(LEG_TOP_W)} flats", pyo=d.y(TENON_L))
    d.dim_h(-w_end / 2, w_end / 2, d.y(L) + 22, f"{frac(w_end)}", pyo=d.y(L))
    ox, oy_ = 11.5, 6.6
    oc = LEG_TOP_W / 2 / math.cos(math.radians(22.5))
    d.poly(octagon(ox, oy_, LEG_TOP_W), "leg")
    circle(d, ox, oy_, TENON_D / 2, "hid")
    d.text(d.x(ox), d.y(oy_ - oc) - 12, "section at the shoulder", "n")
    d.text(d.x(ox), d.y(oy_ + oc) + 14, f"{frac(LEG_TOP_W)} across flats, {frac(2 * oc)} across corners", "t")
    d.text(d.x(ox), d.y(oy_ + oc) + 30, "arrises eased to about 1/16″", "t")
    d.text(d.x(ox), d.y(oy_ + oc) + 62, f"Round the tenon {frac(TENON_ROUND)} down the outer side,", "t")
    d.text(d.x(ox), d.y(oy_ + oc) + 78, f"{frac(TENON_L - SHOULDER_RUN)} down the inner side.", "t")
    d.save(path, "One leg of the stick stool: an octagonal taper with a wedged round tenon at the top, a shoulder cut at the splay angle and the through mortise for the cross post marked", EXTRA)

# ---- joinery -------------------------------------------------------------------------
def joinery(path):
    s = 40
    d = Drawing(1000, 700, 260, 110, s=s)
    d.text(20, 26, f"Wedged through tenon, seat section — 1 in = {s} px", "h", "start")
    half = 3.0
    d.rect(-half, 0, half, SEAT_T, "seat")          # y down = toward the floor: the seat's top face at y=0
    tn = math.tan(TH)
    cxu = 0.0                                       # axis at the underside
    cxt = cxu - SEAT_T * tn                         # axis at the top face
    t_out = (TENON_D / 2) / math.cos(TH)
    l_out = (LEG_TOP_W / 2) / math.cos(TH)          # the angled shoulder, measured along the underside
    # tenon, standing proud: its end is square to the axis
    ex, ey = cxt - TENON_PROUD_AXIS * math.sin(TH), -TENON_PROUD_AXIS * math.cos(TH)
    hx, hy = (TENON_D / 2) * math.cos(TH), -(TENON_D / 2) * math.sin(TH)
    d.poly([(ex - hx, ey - hy), (ex + hx, ey + hy), (cxu + t_out, SEAT_T), (cxu - t_out, SEAT_T)], "leg")
    d.poly([(cxu - l_out, SEAT_T), (cxu + l_out, SEAT_T),
            (cxu + l_out + 1.4 * tn - 0.03, SEAT_T + 1.4), (cxu - l_out + 1.4 * tn + 0.03, SEAT_T + 1.4)], "leg")
    d.line(-half, 0, half, 0, "hid")
    # kerf and wedge: this section is cut ALONG the seat grain, so the kerf is seen face on
    wl = 1.25
    d.add(f'<polygon class="wedge" points="{d.x(ex - LEG_WEDGE_T / 2):.1f},{d.y(ey - 0.12):.1f} {d.x(ex + LEG_WEDGE_T / 2):.1f},{d.y(ey - 0.12):.1f} '
          f'{d.x(ex + wl * math.sin(TH) + 0.02):.1f},{d.y(ey + wl * math.cos(TH)):.1f} {d.x(ex + wl * math.sin(TH) - 0.02):.1f},{d.y(ey + wl * math.cos(TH)):.1f}"/>')
    d.text(d.x(ex) + 22, d.y(ey) - 4, f"wedge, {frac(TENON_D)} wide, 3/16 to ¼″ thick; kerf square to the seat grain", "n", "start")
    d.text(d.x(-half) + 4, d.y(0) - 8, "seat top", "t", "start")
    d.text(d.x(cxu + l_out) + 10, d.y(SEAT_T) + 16, "shoulder flat on the underside", "t", "start")
    d.dim_v(0, SEAT_T, d.x(-half) - 36, f"{frac(SEAT_T)} seat", pxo=d.x(-half))
    d.text(d.x(1.6), d.y(SEAT_T + 1.2) + 20, f"{frac(TENON_D)} round tenon on a {frac(LEG_TOP_W)} octagon", "t", "start")
    d.add(f'<text class="ang" x="{d.x(1.6):.1f}" y="{d.y(SEAT_T + 1.2):.1f}">{SPLAY:g}° from vertical</text>')
    d.text(d.x(1.2), d.y(SEAT_T + 3.3), "Bore from the top at the splay angle; fit the tenon, saw the kerf, drive the wedge, trim flush.", "n")
    d.text(d.x(1.2), d.y(SEAT_T + 3.75), f"Tenon is {frac(TENON_L)} long at the axis, so even its low side stands ¼″ proud to trim.", "n")
    # the T joint, plan detail
    d.text(d.x(-half), d.y(SEAT_T + 5.0), "Cross post T, plan detail (legs cut away)", "h", "start")
    y0 = SEAT_T + 6.6
    ox = 2.4                                        # shift the detail right so the left tenon shows
    hl = AB_SHOULDER / 2
    d.poly(spindle((ox - hl, y0), (ox + hl, y0)), "str")
    for sgn in (-1, 1):                             # through tenons into legs A and B
        x1, x2 = sorted((ox + sgn * hl, ox + sgn * (hl + STR_TENON_L)))
        d.rect(x1, y0 - STR_TENON_D / 2, x2, y0 + STR_TENON_D / 2, "str")
    ya, yb = y0 + STR_MID / 2, y0 + STR_MID / 2 + 3.0
    wb = STR_END + (STR_MID - STR_END) * 3.0 / (STEM_SHOULDER / 2)
    d.poly([(ox - STR_END / 2, ya), (ox + STR_END / 2, ya), (ox + wb / 2, yb), (ox - wb / 2, yb)], "str")
    d.rect(ox - STEM_TENON_D / 2, y0 - STR_MID / 2 - TENON_SHOW, ox + STEM_TENON_D / 2, y0 + STR_MID / 2, "face")
    d.add(f'<line x1="{d.x(ox):.1f}" y1="{d.y(y0 - STR_MID / 2 - TENON_SHOW):.1f}" x2="{d.x(ox):.1f}" y2="{d.y(y0 - 0.1):.1f}" stroke="#b8683f" stroke-width="3"/>')
    d.dim_h_small(ox - STR_MID / 2, ox + STR_MID / 2, d.y(y0 - STR_MID / 2) - 26, f"{frac(STR_MID)} at the middle", pyo=d.y(y0 - STR_MID / 2))
    d.text(d.x(ox - hl), d.y(y0) - 38, f"A–B post: {frac(STR_END)} at the shoulders,", "n", "start")
    d.text(d.x(ox - hl), d.y(y0) - 22, f"{frac(STR_TENON_D)} tenons through the legs", "n", "start")
    d.text(d.x(ox + STR_MID / 2) + 16, d.y(y0 + 2.2) + 4,
           f"stem: {frac(STEM_TENON_D)} tenon through the swelled middle, wedged; {frac(POST_WALL)} of post left each side", "n", "start")
    d.text(d.x(ox + STR_MID / 2) + 16, d.y(y0 + 2.2) + 22,
           "every stretcher tenon is wedged across the grain of the part it passes through", "t", "start")
    d.save(path, "Section through the seat showing the wedged through tenon at the splay angle with its shoulder flat on the underside, and a plan detail of the T cross post with its swelled middle and through tenons", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "stick-stool-plan.svg"))
    elevation(os.path.join(OUT, "stick-stool-front.svg"), True)
    elevation(os.path.join(OUT, "stick-stool-side.svg"), False)
    leg(os.path.join(OUT, "stick-stool-leg.svg"))
    joinery(os.path.join(OUT, "stick-stool-joinery.svg"))
    print(f"seat {frac(SEAT_D)} dia x {frac(SEAT_T)}, top at {frac(SEAT_H)}; underside {frac(UNDER)}")
    print(f"underbevel {frac(BEVEL_W)} wide x {frac(BEVEL_RISE)} rise ({BEVEL_ANG:.0f} deg off the underside), {frac(SEAT_EDGE)} edge; "
          f"flat underside {frac(2 * R_FLAT)} across; flat outside the leg shoulder {frac(SHOULDER_FLAT)} ({SHOULDER_FLAT:.2f})")
    print(f"splay {SPLAY:g} deg; leg axis radius {frac(R_TOP)} at the seat, {frac(R_FOOT)} at the floor ({frac(2 * R_FOOT)} foot circle)")
    print(f"tip-over distance (centre to foot triangle edge): {frac(INRADIUS)}; rim beyond the tip line {frac(RIM_OVER)}; "
          f"about {RIM_LOAD:.0f} lb on the rim there lifts the third foot")
    print(f"leg: shoulder to floor {frac(LEG_VIS)}; tenon {frac(TENON_L)} at the axis ({frac(TENON_PROUD_AXIS)} proud at the axis, "
          f"{frac(TENON_PROUD)} at its low side); round {frac(TENON_ROUND)} outer side / {frac(TENON_L - SHOULDER_RUN)} inner side; "
          f"blank {frac(LEG_BLANK)}; flats {frac(LEG_TOP_W)} -> {frac(LEG_FOOT_W)}")
    print(f"tenon ends in the seat top on a {frac(2 * R_TOPFACE)} circle")
    print(f"post at {frac(STR_H)}: leg radius {frac(R_STR)}, leg width {frac(W_STR)}; mortise through {frac(AB_THRU)} (A, B) / {frac(STEM_THRU)} (C)")
    print(f"A-B post: c-c {frac(AB_CC)}, shoulder-to-shoulder {frac(AB_SHOULDER)}, cut {frac(AB_CUT)} incl. tenons")
    print(f"T stem:   c-c {frac(STEM_CC)}, shoulder-to-shoulder {frac(STEM_SHOULDER)}, cut {frac(STEM_CUT)} incl. tenons")
    print(f"compound angle, A-B post to leg A: {AB_ANGLE:.1f} deg (90 + {COMP:.1f}); stem to leg C: {90 + SPLAY:g} deg")
    print(f"seat wall at the underside holes {frac(TOP_WALL)}; leg wall at post mortise {frac(STR_WALL)} ({STR_WALL:.3f}); "
          f"A-B post wall at the stem mortise {frac(POST_WALL)}")
    print(f"weight about {WEIGHT:.1f} lb (cherry seat {SEAT_VOL * DENSITY['cherry'] / 1728:.1f}, ash legs and posts)")

if __name__ == "__main__":
    main()
