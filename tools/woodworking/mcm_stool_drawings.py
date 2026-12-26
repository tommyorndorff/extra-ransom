#!/usr/bin/env python3
"""SVG drawings for the MCM entry stool (furniture-plans/mcm-entry-stool.md).

Usage: python3 tools/woodworking/mcm_stool_drawings.py
Writes public/static/woodworking/mcm-stool-{plan,front,side,leg,joinery}.svg and
prints the numbers and cut list. Geometry is in inches; edit the constants and
re-run, then update the page's tables by hand. Uses only the Drawing helper and
frac from modern_craftsman_drawings.py (it does not import the stick stool).

Layout: three legs 120 degrees apart, splayed straight out along their radial
planes. Leg C is at the front (plan angle 270 deg); A and B are at 30 and 150
deg. The seat grain runs front to back (the plan's y axis). Stretcher (T): one
post A-B and a stem from leg C to the middle of A-B, both cigar-shaped.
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


def frac32(v):
    """Thirty-seconds, for the thin walls where a sixteenth rounds the wrong way."""
    n = round(v * 32)
    if n % 2 == 0:
        return frac(v)
    return (f"{n // 32} " if n >= 32 else "") + f"{n % 32}/32″"


# ---- chosen design values ------------------------------------------------------------
SEAT_D = 15.0            # seat diameter (chosen)
SEAT_T = 1.5             # seat thickness at the joints (chosen)
SEAT_H = 17.5            # floor to seat top (chosen)
EDGE_T = 0.75            # visible edge left by the underbevel (chosen)
BEVEL_W = 1.125          # underbevel width, measured in from the rim (chosen)
DISH_D = 9.0             # optional dish diameter (chosen)
DISH_DEPTH = 0.25        # optional dish depth at the centre (chosen)
BOARDS = 3               # seat glue-up, equal boards, joints parallel to the grain (chosen)
SPLAY = 13.0             # leg lean from vertical, degrees, radial (chosen)
R_TOP = 5.5              # leg axis radius at the seat underside (chosen)
TENON_D = 1.0            # wedged through tenon (chosen)
PROUD = 0.125            # least the tenon stands above the seat before trimming (chosen)
LEG_TOP_W = 1.375        # octagon across flats at the seat (chosen)
LEG_FOOT_W = 0.875       # octagon across flats at the floor (chosen)
LEG_BLANK_EXTRA = 0.5    # blank left long at the foot (chosen)
STR_H = 6.0              # stretcher axis height above the floor (chosen)
STR_MID = 1.0            # stretcher diameter at mid-length (chosen)
STR_END = 0.625          # stretcher diameter at the leg shoulders (chosen)
STEM_POST_END = 0.75     # stem diameter where it meets the A-B post (chosen)
LEG_TENON_D = 0.375      # stretcher tenon into a leg (chosen)
LEG_TENON_L = 0.75       # its length, blind (chosen)
STEM_TENON_D = 0.5       # stem tenon into the swelled centre of the A-B post (chosen)
STEM_TENON_L = 0.625     # its length, blind (chosen)
WEDGE_T = 0.1875         # wedge thickness at the head (chosen)
KERF_DEPTH = 1.0         # wedge kerf depth from the tenon's end (chosen)

# ---- estimates for the load checks (est.) --------------------------------------------
SITTER = 250.0           # lb
DROP_FACTOR = 2.0        # someone dropping onto the seat
MOR = {"cherry": 12300.0, "white ash": 15000.0}   # psi, modulus of rupture at 12% MC (from memory)
DENSITY = 35.0 / 1728    # lb per cubic inch, cherry (from memory)

# ---- derived -------------------------------------------------------------------------
TH = math.radians(SPLAY)
UNDER = SEAT_H - SEAT_T                      # floor to seat underside
LEG_VIS = UNDER / math.cos(TH)               # leg axis, floor to the shoulder plane
# the shoulder is cut at the splay angle, so it lies in the seat's underside; the tenon's
# end is square to the axis, so its low edge is (D/2) tan(splay) below the axis point
TENON_L = SEAT_T / math.cos(TH) + (TENON_D / 2) * math.tan(TH) + PROUD
SHOULDER_RISE = LEG_TOP_W * math.tan(TH)     # how far the shoulder line climbs across the leg
LEG_BLANK = LEG_VIS + TENON_L + LEG_BLANK_EXTRA
R_FOOT = R_TOP + UNDER * math.tan(TH)
R_HOLE_TOP = R_TOP - SEAT_T * math.tan(TH)   # hole centre on the seat's top face
INRADIUS = R_FOOT * math.cos(math.radians(60))   # tip-over distance, centre to the foot triangle edge
FOOT_OUT = R_FOOT - SEAT_D / 2               # foot axis outside the seat rim
RIM_OVER = SEAT_D / 2 - INRADIUS             # rim overhang beyond the tip line between two feet
ANG = {"A": 30.0, "B": 150.0, "C": 270.0}
BEVEL_RISE = SEAT_T - EDGE_T
BEVEL_ANG = math.degrees(math.atan2(BEVEL_RISE, BEVEL_W))
BEVEL_R = SEAT_D / 2 - BEVEL_W               # where the underbevel starts on the underside
OCT_RC = lambda w: w / 2 / math.cos(math.radians(22.5))    # octagon half-diagonal
# legs A and B are turned so a flat faces the A-B post; a corner then sits 7.5 deg off the radial line
SHOULDER_R = R_TOP + OCT_RC(LEG_TOP_W) * math.cos(math.radians(7.5)) / math.cos(TH)
BEVEL_CLEAR = BEVEL_R - SHOULDER_R
DISH_CLEAR = (R_HOLE_TOP - (TENON_D / 2) / math.cos(TH)) - DISH_D / 2
BOARD_W = SEAT_D / BOARDS
JOINTS = [-SEAT_D / 2 + BOARD_W * i for i in range(1, BOARDS)]     # x positions of the glue lines
HOLE_X = {k: R_HOLE_TOP * math.cos(math.radians(a)) for k, a in ANG.items()}
JOINT_CLEAR = min(abs(j - hx) for j in JOINTS for hx in HOLE_X.values()) - TENON_D / 2


def r_at(h):
    """Leg axis radius at height h above the floor."""
    return R_FOOT - h * math.tan(TH)


def leg_w(h):
    """Octagon across flats at height h (linear taper along the axis)."""
    return LEG_FOOT_W + (LEG_TOP_W - LEG_FOOT_W) * h / UNDER


R_STR = r_at(STR_H)
W_STR = leg_w(STR_H)
FLAT_STR = W_STR * math.tan(math.radians(22.5))     # width of one octagon flat at the stretcher
AB_CC = 2 * R_STR * math.sin(math.radians(60))
STEM_CC = 1.5 * R_STR
AB_ANGLE = math.degrees(math.acos(-math.cos(math.radians(30)) * math.sin(TH)))
COMP = AB_ANGLE - 90.0
# with a flat square to the post, the flat is W/2 from the leg axis, measured square to the axis
AB_SHOULDER = AB_CC - W_STR / math.cos(math.radians(COMP))
STEM_SHOULDER = STEM_CC - (W_STR / 2) / math.cos(TH) - STR_MID / 2
AB_CUT = AB_SHOULDER + 2 * LEG_TENON_L
STEM_CUT = STEM_SHOULDER + LEG_TENON_L + STEM_TENON_L
LEG_WALL = (W_STR - LEG_TENON_D) / 2                 # leg wood each side of the stretcher mortise
LEG_BACK = W_STR - LEG_TENON_L                       # leg wood behind the blind mortise
POST_SIDE = (STR_MID - STEM_TENON_D) / 2             # post wood each side of the stem mortise
POST_BACK = STR_MID - STEM_TENON_L                   # post wood behind the stem mortise
SEAT_WALL = SEAT_D / 2 - (R_TOP + (TENON_D / 2) / math.cos(TH))

# load checks (est.): floor reaction taken as vertical, stretchers ignored
ARM = R_FOOT - R_TOP
SECTION = math.pi * TENON_D ** 3 / 32
STRESS_STATIC = (SITTER / 3) * ARM / SECTION
STRESS_DROP = STRESS_STATIC * DROP_FACTOR
OCT_AREA = lambda w: 2 * math.tan(math.radians(22.5)) * w * w
SEAT_VOL = math.pi * (SEAT_D / 2) ** 2 * SEAT_T - math.pi * (SEAT_D - BEVEL_W) * BEVEL_W * BEVEL_RISE / 2
LEG_VOL = 3 * (LEG_VIS * OCT_AREA((LEG_TOP_W + LEG_FOOT_W) / 2) + math.pi / 4 * TENON_D ** 2 * SEAT_T)
STR_VOL = math.pi / 4 * ((STR_MID + STR_END) / 2) ** 2 * (AB_SHOULDER + STEM_SHOULDER)
WEIGHT = (SEAT_VOL + LEG_VOL + STR_VOL) * DENSITY
RIM_TIP_LOAD = WEIGHT * INRADIUS / RIM_OVER          # push straight down on the rim between two feet

assert UNDER > STR_H + 4
assert INRADIUS >= 4.5, f"stool too tippy: {INRADIUS:.2f}"
assert 1.5 <= FOOT_OUT <= 2.0, f"feet {FOOT_OUT:.2f} outside the rim, want about 1 3/4"
assert BEVEL_CLEAR >= 1 / 16, f"leg shoulder runs onto the underbevel: {BEVEL_CLEAR:.3f}"
assert DISH_CLEAR >= 1 / 16, f"dish reaches the tenons: {DISH_CLEAR:.3f}"
assert JOINT_CLEAR >= 0.75, f"a glue line is within {JOINT_CLEAR:.2f} of a leg hole"
assert SEAT_WALL >= 1.0, f"seat wall outside the holes too thin: {SEAT_WALL:.2f}"
assert SEAT_T - DISH_DEPTH >= 1.25
assert LEG_TOP_W >= TENON_D + 0.375, "no shoulder left around the tenon"
assert LEG_WALL >= 0.3, f"leg wall beside the stretcher mortise too thin: {LEG_WALL:.3f}"
assert LEG_BACK >= 0.3, f"leg wood behind the stretcher mortise too thin: {LEG_BACK:.3f}"
assert POST_SIDE >= 0.25, f"post wall beside the stem mortise too thin: {POST_SIDE:.3f}"
assert POST_BACK >= 0.375, f"stem mortise nearly through the post: {POST_BACK:.3f}"
assert STR_END > LEG_TENON_D + 0.125 and STEM_POST_END > STEM_TENON_D + 0.125
assert STRESS_DROP <= MOR["cherry"] / 1.8, f"cherry leg tenon too highly stressed: {STRESS_DROP:.0f} psi"
assert WEDGE_T <= 0.25 and KERF_DEPTH < SEAT_T

EXTRA = """
<style>
  .seat{fill:#e9c9a4;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .str{fill:#d9b08a;stroke:#4a3320;stroke-width:1.2;stroke-linejoin:round}
  .wedge{fill:#8a4a2c;stroke:#4a2a18;stroke-width:1}
  .axis{stroke:#7a5c3a;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
  .grain{stroke:#b08a62;stroke-width:.7;fill:none}
  .glue{stroke:#8a4a2c;stroke-width:1;stroke-dasharray:2 3;fill:none}
  .kerf{stroke:#8a2a18;stroke-width:2.2;fill:none}
  .ang{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def pol(r, ang):
    a = math.radians(ang)
    return r * math.cos(a), r * math.sin(a)


def circle(d, cx, cy, r, cls="hid"):
    fill = '' if cls in ("seat", "leg", "str", "face") else ' fill="none"'
    d.add(f'<circle class="{cls}"{fill} cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def octagon(cx, cy, w):
    """Octagon with flats square to the page axes (every leg ends up this way in plan)."""
    rc = OCT_RC(w)
    return [(cx + rc * math.cos(math.radians(22.5 + 45 * i)), cy + rc * math.sin(math.radians(22.5 + 45 * i)))
            for i in range(8)]


def cigar(p1, p2, d_end1, d_mid, d_end2, n=12):
    """Outline of a swelled stretcher between two page points (inches)."""
    (x1, y1), (x2, y2) = p1, p2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    up, dn = [], []
    for i in range(n + 1):
        t = i / n
        base = d_end1 + (d_end2 - d_end1) * t
        dia = base + (d_mid - (d_end1 + d_end2) / 2) * (1 - (2 * t - 1) ** 2)
        px, py = x1 + ux * L * t, y1 + uy * L * t
        up.append((px + nx * dia / 2, py + ny * dia / 2))
        dn.append((px - nx * dia / 2, py - ny * dia / 2))
    return up + dn[::-1]


# ---- plan ----------------------------------------------------------------------------
def plan(path):
    s = 30
    d = Drawing(960, 800, 480, 395, s=s)
    d.text(20, 26, f"Plan view (seen from above) — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Leg C is the front. Seat grain runs front to back; every wedge kerf runs left to right, across it.", "n", "start")
    circle(d, 0, 0, R_FOOT, "ext")
    circle(d, 0, 0, SEAT_D / 2, "seat")
    # grain lines and glue lines
    for i in range(-14, 15):
        gx = i * 0.5
        if any(abs(gx - j) < 0.01 for j in JOINTS):
            continue
        half = math.sqrt(max(0, (SEAT_D / 2 - 0.15) ** 2 - gx ** 2))
        d.line(gx, -half, gx, half, "grain")
    for j in JOINTS:
        half = math.sqrt((SEAT_D / 2) ** 2 - j ** 2)
        d.line(j, -half, j, half, "glue")
    circle(d, 0, 0, BEVEL_R, "hid")
    circle(d, 0, 0, DISH_D / 2, "hid")
    # stretchers (under the seat, drawn dashed-free for clarity)
    pts = {k: pol(R_STR, a) for k, a in ANG.items()}
    ax, ay = pts["A"]; bx, by = pts["B"]; cx, cy = pts["C"]
    d.poly(cigar((bx + W_STR / 2, -by), (ax - W_STR / 2, -ay), STR_END, STR_MID, STR_END), "str")
    d.poly(cigar((cx, -cy - W_STR / 2), (0, -ay + STR_MID / 2), STR_END, STR_MID, STEM_POST_END), "str")
    for k, a in ANG.items():
        tx, ty = pol(R_TOP, a)
        hx, hy = pol(R_HOLE_TOP, a)
        fx, fy = pol(R_FOOT, a)
        sx, sy = pol(R_STR, a)
        d.line(hx, -hy, fx, -fy, "axis")
        d.poly(octagon(sx, -sy, W_STR), "leg")           # leg section at the stretcher
        d.poly(octagon(fx, -fy, LEG_FOOT_W), "leg")      # foot
        circle(d, hx, -hy, TENON_D / 2, "face")          # tenon end on the top face
        d.add(f'<line class="kerf" x1="{d.x(hx - TENON_D / 2):.1f}" y1="{d.y(-hy):.1f}" '
              f'x2="{d.x(hx + TENON_D / 2):.1f}" y2="{d.y(-hy):.1f}"/>')
        lx = d.x(fx) + (38 if fx > 0.1 else -38 if fx < -0.1 else 0)
        ly = d.y(-fy) + (4 if abs(fx) > 0.1 else 30)
        d.text(lx, ly, f"leg {k}", "n")
    d.text(d.x(0), d.y(-ay) - 22, f"A–B post, {frac(AB_SHOULDER)} between shoulders", "n")
    d.leader(d.x(0.3), d.y(-ay / 2 + 1.4), d.x(1.1), d.y(-ay / 2 + 1.0), f"T stem, {frac(STEM_SHOULDER)}", "start")
    d.dim_h(-SEAT_D / 2, SEAT_D / 2, d.y(-SEAT_D / 2) - 38, f"{frac(SEAT_D)} seat", pyo=d.y(0))
    d.leader(d.x(-BEVEL_R * 0.72), d.y(BEVEL_R * 0.69), d.x(-9.4), d.y(8.2),
             f"underbevel starts {frac(BEVEL_W)} in from the rim", "start")
    d.leader(d.x(DISH_D / 2 * 0.72), d.y(DISH_D / 2 * 0.69), d.x(5.2), d.y(8.9),
             f"optional dish, {frac(DISH_D)} across", "start")
    d.leader(d.x(JOINTS[-1]), d.y(-2.2), d.x(8.3), d.y(-3.0), "glue line", "start")
    d.leader(d.x(R_FOOT * 0.72), d.y(R_FOOT * 0.69), d.x(7.4), d.y(7.5), f"foot circle {frac(2 * R_FOOT)}", "start")
    d.add(f'<text class="ang" x="{d.x(-14.5):.1f}" y="{d.y(-9.6):.1f}">splay {SPLAY:g}° radial; stretcher at {frac(STR_H)}</text>')
    d.text(d.x(0), d.y(R_FOOT) + 52,
           f"Three boards of {frac(BOARD_W)}: the glue lines miss the leg holes by {frac(JOINT_CLEAR)}. "
           f"Red bars: wedge kerfs. Octagons: legs at the stretcher and at the floor.", "n")
    d.text(d.x(0), d.y(R_FOOT) + 84, "The stretcher is under the seat; it is drawn solid so its shape reads.", "n")
    d.text(d.x(0), d.y(R_FOOT) + 68,
           "A flat of each leg squarely faces its stretcher, so in plan all three octagons sit square to the page.", "n")
    d.save(path, "Plan view of the MCM entry stool: round seat with grain direction, glue lines, wedge kerfs, underbevel and dish, three splayed legs and the cigar-shaped T stretcher", EXTRA)


# ---- elevations ----------------------------------------------------------------------
def seat_profile():
    r = SEAT_D / 2
    return [(-r, -SEAT_H), (r, -SEAT_H), (r, -SEAT_H + EDGE_T), (BEVEL_R, -UNDER),
            (-BEVEL_R, -UNDER), (-r, -SEAT_H + EDGE_T)]


def elevation(path, front=True):
    s = 24
    d = Drawing(820, 600, 410, 520, s=s)
    d.text(20, 26, f"{'Front' if front else 'Side'} elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, ("Leg C toward the viewer; the A–B post runs left to right behind it." if front
                    else "Seen from the right: front (leg C) at the left; legs A and B overlap at the right."), "n", "start")
    d.line(-11, 0, 11, 0, "floor")

    def u(r, a):
        x, y = pol(r, a)
        return x if front else y

    # stretchers behind the legs
    if front:
        d.poly(cigar((u(R_STR, ANG["B"]), -STR_H), (u(R_STR, ANG["A"]), -STR_H), STR_END, STR_MID, STR_END), "str")
    else:
        mid = R_STR * math.sin(math.radians(30))
        d.poly(cigar((u(R_STR, ANG["C"]), -STR_H), (mid - STR_MID / 2, -STR_H), STR_END, STR_MID, STEM_POST_END), "str")
        circle(d, mid, -STR_H, STR_MID / 2, "str")
    for k in ("A", "B", "C"):
        tx, fx = u(R_TOP, ANG[k]), u(R_FOOT, ANG[k])
        d.poly([(tx - LEG_TOP_W / 2, -UNDER), (tx + LEG_TOP_W / 2, -UNDER),
                (fx + LEG_FOOT_W / 2, 0), (fx - LEG_FOOT_W / 2, 0)], "leg")
    if front:
        circle(d, 0, -STR_H, STEM_POST_END / 2, "str")       # stem, end on
    d.poly(seat_profile(), "seat")
    r = SEAT_D / 2
    d.dim_v(-SEAT_H, 0, d.x(-10.2), f"{frac(SEAT_H)} seat height", pxo=d.x(-r))
    d.dim_v(-UNDER, 0, d.x(-11.6), f"{frac(UNDER)} to underside", pxo=d.x(-BEVEL_R))
    d.dim_v(-STR_H, 0, d.x(10.6), f"{frac(STR_H)} stretcher", pxo=d.x(8.6))
    d.dim_h(-r, r, d.y(-SEAT_H) - 22, f"{frac(SEAT_D)}", pyo=d.y(-SEAT_H))
    d.dim_v_text(-SEAT_H, -SEAT_H + EDGE_T, d.x(r) + 16, f"{frac(EDGE_T)} edge", pxo=d.x(r), side="right")
    d.leader(d.x(r - BEVEL_W / 2), d.y(-UNDER - BEVEL_RISE / 2), d.x(r) + 16, d.y(-UNDER) + 16,
             f"underbevel {frac(BEVEL_W)} × {frac(BEVEL_RISE)} ({BEVEL_ANG:.0f}°)", "start")
    d.text(d.x(0), d.y(0) + 28, (f"foot spread {frac(2 * R_FOOT * math.cos(math.radians(30)))} across A–B" if front
                                 else f"foot spread {frac(R_FOOT * 1.5)} front to back"), "t")
    d.text(d.x(0), d.y(0) + 46, f"legs lean {SPLAY:g}° in their own radial planes, so they look steeper or shallower in this view", "n")
    d.save(path, ("Front" if front else "Side") + " elevation of the MCM entry stool with the underbevelled seat, tapered legs and swelled stretcher", EXTRA)


# ---- leg detail ----------------------------------------------------------------------
def leg(path):
    s = 26
    d = Drawing(900, 680, 300, 96, s=s)
    d.text(20, 26, f"Leg, one of three — 1 in = {s} px (drawn straight, along its axis)", "h", "start")
    L = LEG_BLANK
    ysh = TENON_L                       # shoulder plane at the axis
    yf = ysh + LEG_VIS                  # floor point on the axis
    w_end = LEG_FOOT_W - (LEG_TOP_W - LEG_FOOT_W) * LEG_BLANK_EXTRA / LEG_VIS
    rise = (LEG_TOP_W / 2) * math.tan(TH)
    d.poly([(-LEG_TOP_W / 2, ysh - rise), (LEG_TOP_W / 2, ysh + rise), (w_end / 2, L), (-w_end / 2, L)], "leg")
    d.poly([(-TENON_D / 2, 0), (TENON_D / 2, 0), (TENON_D / 2, ysh + TENON_D / 2 * math.tan(TH)),
            (-TENON_D / 2, ysh - TENON_D / 2 * math.tan(TH))], "face")
    d.line(0, -0.5, 0, L + 0.4, "axis")
    d.add(f'<line class="kerf" x1="{d.x(0):.1f}" y1="{d.y(0):.1f}" x2="{d.x(0):.1f}" y2="{d.y(KERF_DEPTH):.1f}"/>')
    d.leader(d.x(0), d.y(KERF_DEPTH * 0.5), d.x(2.2), d.y(0.2), f"wedge kerf, {frac(KERF_DEPTH)} deep; mark its direction at the dry fit", "start")
    d.leader(d.x(LEG_TOP_W / 2), d.y(ysh + rise), d.x(2.2), d.y(ysh + 0.5),
             f"shoulder sawn at {SPLAY:g}°: it climbs {frac(SHOULDER_RISE)} across the leg", "start")
    d.text(d.x(2.2) + 3, d.y(ysh + 0.5) + 18, "left here = the side facing the middle of the seat (shorter tenon); right = the outside", "n", "start")
    # foot line (parallel to the floor = tilted like the shoulder)
    rf = (LEG_FOOT_W / 2 + 0.35) * math.tan(TH)
    d.line(-LEG_FOOT_W / 2 - 0.35, yf - rf, LEG_FOOT_W / 2 + 0.35, yf + rf, "hid")
    d.leader(d.x(LEG_FOOT_W / 2 + 0.35), d.y(yf + rf), d.x(2.2), d.y(yf), f"foot, sawn parallel to the floor (blank is {frac(LEG_BLANK_EXTRA)} long)", "start")
    # stretcher mortise
    ym = yf - STR_H / math.cos(TH)
    d.add(f'<ellipse class="hid" cx="{d.x(0):.1f}" cy="{d.y(ym):.1f}" rx="{LEG_TENON_D / 2 * s:.1f}" ry="{LEG_TENON_D / 2 / math.cos(TH) * s:.1f}"/>')
    d.leader(d.x(LEG_TENON_D / 2), d.y(ym), d.x(2.2), d.y(ym - 0.4),
             f"stretcher mortise, {frac(LEG_TENON_D)} round × {frac(LEG_TENON_L)} deep, in the middle of a flat", "start")
    d.text(d.x(2.2) + 3, d.y(ym - 0.4) + 18, f"{frac(STR_H)} above the floor = {frac(STR_H / math.cos(TH))} up the axis; leg is {frac(W_STR)} here", "n", "start")
    d.dim_v(0, L, d.x(-3.6), f"{frac(LEG_BLANK)} blank", pxo=d.x(-w_end / 2 - 0.2))
    d.dim_v(0, ysh, d.x(-1.6), f"{frac(TENON_L)} tenon", pxo=d.x(-TENON_D / 2))
    d.dim_v(ysh, yf, d.x(-2.6), f"{frac(LEG_VIS)} shoulder to floor, on the axis", pxo=d.x(-LEG_TOP_W / 2 - 0.1))
    d.dim_h_small(-TENON_D / 2, TENON_D / 2, d.y(0) - 14, f"{frac(TENON_D)} round", pyo=d.y(0))
    d.dim_h(-w_end / 2, w_end / 2, d.y(L) + 22, f"{frac(LEG_FOOT_W)} at the floor", pyo=d.y(L), below=True)
    # sections
    ox = 15.0
    for oy_, w, label in ((4.0, LEG_TOP_W, "section at the shoulder"), (9.5, W_STR, "at the stretcher"),
                          (14.5, LEG_FOOT_W, "at the floor")):
        d.poly(octagon(ox, oy_, w), "leg")
        d.text(d.x(ox), d.y(oy_ - OCT_RC(w)) - 10, label, "n")
        d.text(d.x(ox), d.y(oy_ + OCT_RC(w)) + 16, f"{frac(w)} across flats, flat {frac(w * math.tan(math.radians(22.5)))} wide", "t")
    circle(d, ox, 4.0, TENON_D / 2, "hid")
    d.rect(ox - W_STR / 2, 9.5 - LEG_TENON_D / 2, ox - W_STR / 2 + LEG_TENON_L, 9.5 + LEG_TENON_D / 2, "hid")
    d.text(d.x(ox), d.y(17.2), "Ease every arris to about a 1/16″ radius.", "n")
    d.text(d.x(ox), d.y(17.8), "Alternative: spokeshave the octagon round.", "n")
    d.save(path, "One leg of the MCM entry stool: an octagonal taper with a round tenon, a shoulder sawn at the splay angle, the wedge kerf and the stretcher mortise", EXTRA)


# ---- joinery -------------------------------------------------------------------------
def joinery(path):
    s = 44
    d = Drawing(960, 700, 70, 120, s=s)
    d.text(20, 26, f"Wedged through tenon, radial section through the seat — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Middle of the seat to the left, rim to the right. Seat top at the top.", "n", "start")
    x0 = 0.5                                    # section starts this far from the seat centre
    X = lambda r: r - x0
    r = SEAT_D / 2
    d.poly([(X(x0), 0), (X(r), 0), (X(r), EDGE_T), (X(BEVEL_R), SEAT_T), (X(x0), SEAT_T)], "seat")
    ax_, ay_ = math.sin(TH), math.cos(TH)       # axis direction, pointing down and out
    px_, py_ = math.cos(TH), -math.sin(TH)      # across the leg
    cu = X(R_TOP)                               # axis at the underside
    tc = (cu - ax_ * TENON_L, SEAT_T - ay_ * TENON_L)        # centre of the tenon's end
    to = (TENON_D / 2) / math.cos(TH)
    d.poly([(tc[0] - px_ * TENON_D / 2, tc[1] - py_ * TENON_D / 2), (tc[0] + px_ * TENON_D / 2, tc[1] + py_ * TENON_D / 2),
            (cu + to, SEAT_T), (cu - to, SEAT_T)], "face")
    lo = (LEG_TOP_W / 2) / math.cos(TH)
    ll = 2.6
    wl = LEG_TOP_W - (LEG_TOP_W - LEG_FOOT_W) * ll / LEG_VIS
    bc = (cu + ax_ * ll, SEAT_T + ay_ * ll)
    d.poly([(cu - lo, SEAT_T), (cu + lo, SEAT_T), (bc[0] + px_ * wl / 2, bc[1] + py_ * wl / 2),
            (bc[0] - px_ * wl / 2, bc[1] - py_ * wl / 2)], "leg")
    d.line(tc[0] - ax_ * 0.5, tc[1] - ay_ * 0.5, bc[0] + ax_ * 0.4, bc[1] + ay_ * 0.4, "axis")
    # wedge in the kerf
    kb = (tc[0] + ax_ * KERF_DEPTH, tc[1] + ay_ * KERF_DEPTH)
    wt = (tc[0] - ax_ * 0.35, tc[1] - ay_ * 0.35)
    d.add('<polygon class="wedge" points="' + ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in (
        (wt[0] - px_ * WEDGE_T / 2, wt[1] - py_ * WEDGE_T / 2), (wt[0] + px_ * WEDGE_T / 2, wt[1] + py_ * WEDGE_T / 2),
        (kb[0] + px_ * 0.02, kb[1] + py_ * 0.02), (kb[0] - px_ * 0.02, kb[1] - py_ * 0.02))) + '"/>')
    d.leader(d.x(wt[0]), d.y(wt[1]), d.x(X(r) + 0.3), d.y(-0.95),
             f"wedge {frac(TENON_D)} wide, {frac(WEDGE_T)} at the head, in a kerf {frac(KERF_DEPTH)} deep, driven across the seat grain", "start")
    d.leader(d.x(tc[0] + px_ * TENON_D / 2), d.y(tc[1] + py_ * TENON_D / 2), d.x(X(r) + 0.3), d.y(-0.45),
             f"tenon end at least {frac(PROUD)} proud all round; trim flush after wedging", "start")
    d.dim_v(0, SEAT_T, d.x(X(x0)) - 16, f"{frac(SEAT_T)} seat", pxo=d.x(X(x0)))
    d.dim_v_text(0, EDGE_T, d.x(X(r)) + 16, f"{frac(EDGE_T)} edge", pxo=d.x(X(r)))
    d.dim_h(X(BEVEL_R), X(r), d.y(SEAT_T) + 26, f"{frac(BEVEL_W)}", pyo=d.y(SEAT_T), below=True)
    d.leader(d.x(X(r - BEVEL_W / 2)), d.y(SEAT_T - BEVEL_RISE / 2), d.x(X(r)) + 24, d.y(SEAT_T + 0.2),
             f"underbevel, {BEVEL_ANG:.0f}°; about {frac(BEVEL_CLEAR)} of flat is left between it and the leg shoulder", "start")
    d.leader(d.x(cu - lo), d.y(SEAT_T), d.x(cu - lo) - 30, d.y(SEAT_T + 0.7), "shoulder lies flat on the underside", "end")
    d.text(d.x(cu - lo) - 33, d.y(SEAT_T + 0.7) + 18, f"(sawn at {SPLAY:g}° to the leg)", "n", "end")
    d.add(f'<text class="ang" x="{d.x(bc[0] + 0.8):.1f}" y="{d.y(bc[1] - 0.3):.1f}">leg leans {SPLAY:g}° outward</text>')
    d.text(d.x(X(x0)), d.y(SEAT_T + 3.3), f"Tenon {frac(TENON_L)} long on the axis = {frac(SEAT_T / math.cos(TH))} through the seat + "
           f"{frac((TENON_D / 2) * math.tan(TH))} for the tilt + {frac(PROUD)} proud.", "n", "start")
    # T joint, plan detail
    y0 = SEAT_T + 6.2
    d.text(d.x(X(x0)), d.y(SEAT_T + 4.3), "Stretcher joints, seen from above (true scale)", "h", "start")
    half = AB_SHOULDER / 2
    cxm = 8.6
    d.poly(cigar((cxm - half, y0), (cxm + half, y0), STR_END, STR_MID, STR_END), "str")
    stem_len = 2.8
    d.poly(cigar((cxm, y0 + STR_MID / 2 + stem_len), (cxm, y0 + STR_MID / 2), (STR_MID + STEM_POST_END) / 2, (STR_MID + STEM_POST_END) / 2 + 0.02, STEM_POST_END, n=6), "str")
    d.rect(cxm - STEM_TENON_D / 2, y0 + STR_MID / 2 - STEM_TENON_L, cxm + STEM_TENON_D / 2, y0 + STR_MID / 2, "hid")
    for sign in (-1, 1):                         # legs at each end, octagon with a flat to the post
        lx = cxm + sign * (half + W_STR / 2)
        d.poly(octagon(lx, y0, W_STR), "leg")
        x1 = cxm + sign * half
        d.rect(min(x1, x1 + sign * LEG_TENON_L), y0 - LEG_TENON_D / 2, max(x1, x1 + sign * LEG_TENON_L), y0 + LEG_TENON_D / 2, "hid")
    d.dim_h(cxm - half, cxm + half, d.y(y0 - 1.0), f"A–B post, {frac(AB_SHOULDER)} between shoulders (check against the dry fit)", pyo=d.y(y0 - STR_END / 2))
    d.leader(d.x(cxm + 0.25), d.y(y0 + 0.1), d.x(cxm + 1.6), d.y(y0 + 1.3),
             f"stem tenon {frac(STEM_TENON_D)} × {frac(STEM_TENON_L)}: {frac(POST_BACK)} left behind it, {frac(POST_SIDE)} each side", "start")
    d.leader(d.x(cxm + half + 0.2), d.y(y0 + 0.19), d.x(cxm + half - 2.0), d.y(y0 + 2.2),
             f"leg tenon {frac(LEG_TENON_D)} × {frac(LEG_TENON_L)}: leg wall {frac32(LEG_WALL)} each side, {frac(LEG_BACK)} behind", "start")
    d.leader(d.x(cxm - 1.6), d.y(y0 - STR_MID / 2 + 0.05), d.x(cxm - half), d.y(y0 + 1.5),
             f"{frac(STR_MID)} at mid-length, {frac(STR_END)} at the shoulders", "start")
    d.text(d.x(X(x0)), d.y(y0 + 4.1), f"The post's {frac(STR_END)} shoulder is wider than the leg's {frac(FLAT_STR)} flat: "
           "undercut the shoulder a little so its rim bears on the two arrises.", "n", "start")
    d.save(path, "Section through the seat showing the wedged through tenon, the shoulder sawn at the splay angle and the underbevel; and a plan detail of the swelled T stretcher joints", EXTRA)


def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "mcm-stool-plan.svg"))
    elevation(os.path.join(OUT, "mcm-stool-front.svg"), True)
    elevation(os.path.join(OUT, "mcm-stool-side.svg"), False)
    leg(os.path.join(OUT, "mcm-stool-leg.svg"))
    joinery(os.path.join(OUT, "mcm-stool-joinery.svg"))
    print(f"seat {frac(SEAT_D)} dia x {frac(SEAT_T)}, top at {frac(SEAT_H)}; underside {frac(UNDER)}")
    print(f"underbevel {frac(BEVEL_W)} wide x {frac(BEVEL_RISE)} rise ({BEVEL_ANG:.1f} deg), edge {frac(EDGE_T)}; "
          f"flat left outside the leg shoulder {frac(BEVEL_CLEAR)} ({BEVEL_CLEAR:.3f})")
    print(f"dish {frac(DISH_D)} dia x {frac(DISH_DEPTH)} deep, clears the tenons by {frac(DISH_CLEAR)} ({DISH_CLEAR:.3f})")
    print(f"seat boards: {BOARDS} x {frac(BOARD_W)}; glue lines clear the holes by {frac(JOINT_CLEAR)}; seat wall outside the holes {frac(SEAT_WALL)}")
    print(f"splay {SPLAY:g} deg; leg axis radius {frac(R_TOP)} at the underside, {frac(R_HOLE_TOP)} on the top face, "
          f"{frac(R_FOOT)} at the floor ({frac(2 * R_FOOT)} foot circle)")
    print(f"feet {frac(FOOT_OUT)} outside the rim; tip-over distance {frac(INRADIUS)} ({INRADIUS:.2f}); rim overhangs the tip line by {frac(RIM_OVER)}")
    print(f"leg: shoulder to floor {frac(LEG_VIS)}; tenon {frac(TENON_L)} ({TENON_L:.3f}); shoulder rise {frac(SHOULDER_RISE)}; "
          f"blank {frac(LEG_BLANK)}; flats {frac(LEG_TOP_W)} -> {frac(LEG_FOOT_W)}")
    print(f"stretcher at {frac(STR_H)}: leg radius {frac(R_STR)}, leg width {frac(W_STR)}, flat {frac(FLAT_STR)}")
    print(f"A-B post: c-c {frac(AB_CC)}, shoulders {frac(AB_SHOULDER)}, cut {frac(AB_CUT)}")
    print(f"T stem:   c-c {frac(STEM_CC)}, shoulders {frac(STEM_SHOULDER)}, cut {frac(STEM_CUT)}")
    print(f"angles: A-B post to leg {AB_ANGLE:.1f} deg (90 + {COMP:.1f}); stem to leg C {90 + SPLAY:g} deg")
    print(f"walls: leg beside mortise {frac32(LEG_WALL)} ({LEG_WALL:.3f}), behind {frac(LEG_BACK)}; post beside stem mortise {frac(POST_SIDE)}, behind {frac(POST_BACK)}")
    print(f"weight (cherry, est.) {WEIGHT:.1f} lb; rim load that lifts a foot {RIM_TIP_LOAD:.0f} lb")
    for wood, mor in MOR.items():
        print(f"leg tenon bending, {SITTER:g} lb sitter (est.): {STRESS_STATIC:.0f} psi seated, {STRESS_DROP:.0f} psi at {DROP_FACTOR:g}x; "
              f"{wood} MOR {mor:.0f} -> factor {mor / STRESS_STATIC:.1f} / {mor / STRESS_DROP:.1f}")
    print("cut list:")
    print(f"  seat   centre board {frac(BOARD_W)} + 2 outer boards {frac(BOARD_W + 0.5)}, each {frac(SEAT_D + 1)} long x {frac(SEAT_T)} (from 8/4), glued to {frac(SEAT_D + 1)} wide")
    print(f"  bore from the top face at {frac32(R_HOLE_TOP)} radius ({R_HOLE_TOP:.3f}); bevel angle {BEVEL_ANG:.1f}; stretcher up the axis {frac(STR_H / math.cos(TH))}")
    print(f"  legs   3 x {frac(LEG_TOP_W)} sq x {frac(math.ceil(LEG_BLANK * 2) / 2)}")
    print(f"  post   1 x {frac(STR_MID)} sq x {frac(math.ceil(AB_CUT) + 1)} (finished {frac(AB_CUT)})")
    print(f"  stem   1 x {frac(STR_MID)} sq x {frac(math.ceil(STEM_CUT) + 1)} (finished {frac(STEM_CUT)})")
    print(f"  wedges 3 x {frac(WEDGE_T)} x {frac(TENON_D)} x 1 1/2")


if __name__ == "__main__":
    main()
