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
A-B (the stem runs through the seat centre, square to A-B).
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
SEAT_D = 14.0            # seat diameter (chosen)
SEAT_T = 1.75            # seat thickness (chosen)
SEAT_H = 18.0            # floor to seat top (chosen)
SPLAY = 15.0             # leg lean from vertical, degrees (chosen; check vs the Brown book)
R_TOP = 5.5              # leg axis radius where it meets the seat underside (chosen)
TENON_D = 1.0            # wedged through tenon on each leg (chosen)
LEG_TOP_W = 1.5          # octagon, across flats, at the seat (chosen)
LEG_FOOT_W = 1.0         # octagon, across flats, at the floor (chosen)
STR_H = 7.0              # cross post height above the floor, axis (chosen)
STR_D = 0.75             # cross post diameter (chosen)
STR_TENON_D = 0.5        # cross post tenon diameter (chosen)
STR_TENON_L = 0.75       # cross post tenon length (chosen)
LEG_BLANK_EXTRA = 0.25   # leg blank left long at the foot (chosen)

# ---- derived -------------------------------------------------------------------------
TH = math.radians(SPLAY)
UNDER = SEAT_H - SEAT_T                      # floor to seat underside
LEG_VIS = UNDER / math.cos(TH)               # leg axis length, floor to underside
TENON_L = SEAT_T / math.cos(TH) + 0.25       # through the seat, left 1/4 proud to trim
LEG_BLANK = LEG_VIS + TENON_L + LEG_BLANK_EXTRA
R_FOOT = R_TOP + UNDER * math.tan(TH)        # foot radius
INRADIUS = R_FOOT * math.cos(math.radians(60))   # tip-over distance, centre to the foot triangle edge
ANG = {"A": 30.0, "B": 150.0, "C": 270.0}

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
AB_SHOULDER = AB_CC - W_STR                      # shoulder to shoulder
STEM_SHOULDER = STEM_CC - W_STR / 2 - STR_D / 2
AB_CUT = AB_SHOULDER + 2 * STR_TENON_L
STEM_CUT = STEM_SHOULDER + 2 * STR_TENON_L
# compound angle between the A-B post and leg A's axis: post is 30 deg off leg A's radial plane
AB_ANGLE = math.degrees(math.acos(-math.cos(math.radians(30)) * math.sin(TH)))   # ~103 deg, i.e. 90 + COMP
COMP = AB_ANGLE - 90.0
TOP_WALL = SEAT_D / 2 - (R_TOP + (TENON_D / 2) / math.cos(TH))   # seat wood outside the underside hole
STR_WALL = (W_STR - STR_TENON_D / math.cos(math.radians(30))) / 2

assert SEAT_H - SEAT_T == UNDER and UNDER > STR_H + 4
assert INRADIUS >= 4.5, f"stool too tippy: {INRADIUS:.2f}"
assert TOP_WALL >= 0.75, f"seat wall at the holes too thin: {TOP_WALL:.2f}"
assert STR_WALL >= 0.3, f"leg wall at the cross post mortise too thin: {STR_WALL:.2f}"
assert LEG_TOP_W > TENON_D + 0.375
assert STEM_SHOULDER > 4 and AB_SHOULDER > 4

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

# ---- plan ----------------------------------------------------------------------------
def plan(path):
    s = 30
    d = Drawing(900, 760, 450, 380, s=s)
    d.text(20, 26, f"Plan view (seen from above) — 1 in = {s} px", "h", "start")
    circle(d, 0, 0, R_FOOT + 0.8, "ext")
    d.text(d.x(0), d.y(-R_FOOT - 0.8) - 6, f"foot circle {frac(2 * R_FOOT)} across", "n")
    circle(d, 0, 0, SEAT_D / 2, "seat")
    for k, a in ANG.items():
        tx, ty = pol(R_TOP, a)
        fx, fy = pol(R_FOOT, a)
        d.line(tx, -ty, fx, -fy, "axis")
        circle(d, tx, -ty, TENON_D / 2, "hid")
        circle(d, fx, -fy, LEG_FOOT_W / 2, "leg")
        d.text(d.x(fx) + (30 if fx > 0 else -30 if fx < 0 else 0), d.y(-fy) + (4 if fy != -R_FOOT else 34), f"leg {k}", "n")
    pts = {k: pol(R_STR, a) for k, a in ANG.items()}
    ax, ay = pts["A"]; bx, by = pts["B"]; cx, cy = pts["C"]
    d.line(ax, -ay, bx, -by, "face")
    d.add(f'<line class="face" x1="{d.x(ax):.1f}" y1="{d.y(-ay):.1f}" x2="{d.x(bx):.1f}" y2="{d.y(-by):.1f}" stroke-width="5"/>')
    d.add(f'<line class="face" x1="{d.x(cx):.1f}" y1="{d.y(-cy):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-ay):.1f}" stroke-width="5"/>')
    d.text(d.x(0), d.y(-ay) - 10, f"A–B post, {frac(AB_CUT)} cut length", "n")
    d.text(d.x(0.25), d.y(0) + 18, "T stem", "n", "start")
    d.dim_h(-SEAT_D / 2, SEAT_D / 2, d.y(SEAT_D / 2) + 0 - 150, f"{frac(SEAT_D)} seat")
    d.add(f'<text class="ang" x="{d.x(-8.8):.1f}" y="{d.y(8.2):.1f}">splay {SPLAY:g}° radial, post at {STR_H:g}″</text>')
    d.text(d.x(0), d.y(R_FOOT + 0.8) + 60,
           f"Dashed circles: tenon holes in the seat underside, {frac(2 * R_TOP)} across.  Solid small circles: feet.", "n")
    d.save(path, "Plan view of the three-legged stick stool: round seat, three legs splayed out along their radial planes, and the T cross post", EXTRA)

# ---- elevations ----------------------------------------------------------------------
def elevation(path, front=True):
    s = 24
    d = Drawing(780, 560, 390, 500, s=s)
    d.text(20, 26, f"{'Front' if front else 'Side'} elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, ("Leg C toward the viewer; A–B post runs left to right." if front
                    else "Seen from the right: legs A and B overlap; the T stem runs left to right."), "n", "start")
    d.line(-9.5, 0, 9.5, 0, "floor")

    def u(rad_xy):                    # horizontal axis in the view
        x, y = rad_xy
        return x if front else y

    def pt(r, a, z):
        x, y = pol(r, a)
        return (u((x, y)) if front else u((x, y))), -z

    # seat
    d.rect(-SEAT_D / 2, -SEAT_H, SEAT_D / 2, -UNDER, "seat")
    # cross posts (drawn behind the legs)
    ax, _ = pt(R_STR, ANG["A"], STR_H); bx, _ = pt(R_STR, ANG["B"], STR_H)
    if front:
        d.rect(bx, -STR_H - STR_D / 2, ax, -STR_H + STR_D / 2, "str")
    else:
        sx, _ = pt(R_STR, ANG["C"], STR_H)
        mx = R_STR * math.sin(math.radians(30))     # middle of A-B, plan y
        d.rect(sx, -STR_H - STR_D / 2, mx, -STR_H + STR_D / 2, "str")
    for k in ("A", "B", "C"):
        tx, tz = pt(R_TOP, ANG[k], UNDER)
        fx, fz = pt(R_FOOT, ANG[k], 0)
        d.poly(leg_quad((tx, tz), (fx, fz), LEG_TOP_W, LEG_FOOT_W), "leg")
        d.line(tx, tz, tx, tz + 0, "axis")
    # dims
    d.dim_v(-SEAT_H, 0, d.x(-8.3), f"{frac(SEAT_H)} seat height", pxo=d.x(-SEAT_D / 2))
    d.dim_v(-UNDER, 0, d.x(-9.4), f"{frac(UNDER)} to underside", pxo=d.x(-SEAT_D / 2 - 0.3))
    d.dim_v(-STR_H, 0, d.x(9.0), f"{frac(STR_H)} post", pxo=d.x(8.0))
    d.dim_h(-SEAT_D / 2, SEAT_D / 2, d.y(-SEAT_H) - 22, f"{frac(SEAT_D)}", pyo=d.y(-SEAT_H))
    d.text(d.x(0), d.y(0) + 28, f"foot spread {frac(2 * R_FOOT * math.cos(math.radians(30)))} across A–B"
           if front else f"foot spread {frac(R_FOOT * 1.5)} front to back", "t")
    d.save(path, "Front elevation of the stick stool" if front else "Side elevation of the stick stool", EXTRA)

# ---- leg detail ----------------------------------------------------------------------
def leg(path):
    s = 26
    d = Drawing(820, 740, 260, 90, s=s)
    d.text(20, 26, f"Leg, one of three — 1 in = {s} px (axis length, straight)", "h", "start")
    # axis runs vertical on the page: y = distance from the foot end of the blank
    L = LEG_BLANK
    foot_cut = LEG_BLANK_EXTRA
    w_end = LEG_FOOT_W + (LEG_TOP_W - LEG_FOOT_W) * (-foot_cut) / LEG_VIS      # blank end width
    pts = [(-w_end / 2, 0), (w_end / 2, 0), (LEG_TOP_W / 2, LEG_BLANK - TENON_L), (-LEG_TOP_W / 2, LEG_BLANK - TENON_L)]
    pts = [(a, L - b) for a, b in pts]
    d.poly(pts, "leg")
    d.rect(-TENON_D / 2, 0, TENON_D / 2, TENON_L, "face")
    d.line(-LEG_TOP_W / 2 - 0.4, TENON_L, LEG_TOP_W / 2 + 0.4, TENON_L, "hid")
    d.text(d.x(LEG_TOP_W / 2 + 0.55), d.y(TENON_L) + 4, "shoulder (seat underside)", "n", "start")
    # foot line
    yf = L - LEG_BLANK_EXTRA
    d.line(-1.2, yf, 1.2, yf, "hid")
    d.text(d.x(1.3), d.y(yf) + 4, f"foot, cut parallel to the floor (blank {frac(LEG_BLANK_EXTRA)} long)", "n", "start")
    # post mortise position along the axis
    ym = yf - STR_H / math.cos(TH)
    mw = leg_w(STR_H)
    d.rect(-STR_TENON_D / 2, ym - STR_TENON_D / 2, 0, ym + STR_TENON_D / 2, "hid")
    d.text(d.x(mw / 2 + 0.4), d.y(ym) + 4, f"post mortise, {frac(STR_TENON_D)} round, {frac(STR_H)} up the floor", "n", "start")
    d.dim_v(0, L, d.x(-2.4), f"{frac(LEG_BLANK)} blank", pxo=d.x(-w_end / 2 - 0.3))
    d.dim_v(0, TENON_L, d.x(-1.5), f"{frac(TENON_L)} tenon", pxo=d.x(-TENON_D / 2))
    d.dim_v(TENON_L, yf, d.x(-3.4), f"{frac(LEG_VIS)} shoulder to floor", pxo=d.x(-LEG_TOP_W / 2 - 0.1))
    d.dim_h(-LEG_TOP_W / 2, LEG_TOP_W / 2, d.y(0) - 16, f"{frac(LEG_TOP_W)} flats", pyo=d.y(TENON_L))
    d.dim_h(-w_end / 2, w_end / 2, d.y(L) + 22, f"{frac(w_end)}", pyo=d.y(L))
    # octagon section at the shoulder
    oc = LEG_TOP_W / 2 / math.cos(math.radians(22.5))
    o = [(oc * math.cos(math.radians(22.5 + 45 * i)), oc * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    ox, oy_ = 8.0, 3.0
    d.poly([(ox + a, oy_ + b) for a, b in o], "leg")
    circle(d, ox, oy_, TENON_D / 2, "hid")
    d.text(d.x(ox), d.y(oy_ - oc) - 12, "section at the shoulder", "n")
    d.text(d.x(ox), d.y(oy_ + oc) + 14, f"{frac(LEG_TOP_W)} across flats, {frac(2 * oc)} across corners", "t")
    d.save(path, "One leg of the stick stool: an octagonal taper with a wedged round tenon at the top and the cross post mortise marked", EXTRA)

# ---- joinery -------------------------------------------------------------------------
def joinery(path):
    s = 40
    d = Drawing(900, 620, 260, 110, s=s)
    d.text(20, 26, f"Wedged through tenon, seat section — 1 in = {s} px", "h", "start")
    half = 3.0
    d.rect(-half, 0, half, SEAT_T, "seat")          # y down = toward the floor: the seat's top face at y=0
    # leg axis tilted: moves outward (right) toward the floor
    tn = math.tan(TH)
    cxu = 0.0                                       # axis at the underside
    cxt = cxu - SEAT_T * tn                         # axis at the top face
    t_out = (TENON_D / 2) / math.cos(TH)
    d.poly([(cxt - t_out, 0), (cxt + t_out, 0), (cxu + t_out, SEAT_T), (cxu - t_out, SEAT_T)], "leg")
    d.poly([(cxu - LEG_TOP_W / 2, SEAT_T), (cxu + LEG_TOP_W / 2, SEAT_T),
            (cxu + LEG_TOP_W / 2 + 1.4 * tn, SEAT_T + 1.4), (cxu - LEG_TOP_W / 2 + 1.4 * tn, SEAT_T + 1.4)], "leg")
    # kerf and wedge, kerf across the seat's grain direction
    d.line(cxt, 0, cxu + 0.0, SEAT_T + 0.0, "hid")
    d.add(f'<polygon class="wedge" points="{d.x(cxt - 0.06):.1f},{d.y(-0.2):.1f} {d.x(cxt + 0.06):.1f},{d.y(-0.2):.1f} {d.x(cxt + 0.03):.1f},{d.y(0.75):.1f} {d.x(cxt - 0.03):.1f},{d.y(0.75):.1f}"/>')
    d.text(d.x(cxt) + 14, d.y(-0.25), "wedge, driven across the seat grain", "n", "start")
    d.text(d.x(-half) + 4, d.y(0) - 8, "seat top", "t", "start")
    d.dim_v(0, SEAT_T, d.x(-half) - 36, f"{frac(SEAT_T)} seat", pxo=d.x(-half))
    d.dim_h_small(cxu - TENON_D / 2 / math.cos(TH), cxu + TENON_D / 2 / math.cos(TH), d.y(SEAT_T + 1.9),
                  f"{frac(TENON_D)} tenon", pyo=d.y(SEAT_T + 1.5))
    d.add(f'<text class="ang" x="{d.x(1.2):.1f}" y="{d.y(SEAT_T + 1.2):.1f}">{SPLAY:g}° from vertical</text>')
    d.text(d.x(0), d.y(SEAT_T + 3.6), "Bore from the top at the splay angle; fit the tenon, saw the kerf, drive the wedge, trim flush.", "n")
    d.text(d.x(0), d.y(SEAT_T + 4.1), f"Tenon is cut {frac(TENON_L)} long along the leg's axis so it stands about ¼″ proud to trim.", "n")
    # the T joint, plan detail
    ox = 0.0
    d.text(d.x(-half), d.y(SEAT_T + 5.8), "Cross post T, plan detail", "h", "start")
    y0 = SEAT_T + 7.3
    d.rect(-3, y0 - STR_D / 2, 3, y0 + STR_D / 2, "str")
    d.rect(-STR_D / 2, y0 + STR_D / 2, STR_D / 2, y0 + 3.2, "str")
    d.text(d.x(3) + 10, d.y(y0) + 4, "A–B post", "n", "start")
    d.text(d.x(STR_D / 2) + 10, d.y(y0 + 1.8) + 4, f"stem, {frac(STR_TENON_D)} tenon {frac(STR_TENON_L)} into a mortise in the post", "n", "start")
    d.save(path, "Section through the seat showing the wedged through tenon at the splay angle, and a plan detail of the T cross post joint", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "stick-stool-plan.svg"))
    elevation(os.path.join(OUT, "stick-stool-front.svg"), True)
    elevation(os.path.join(OUT, "stick-stool-side.svg"), False)
    leg(os.path.join(OUT, "stick-stool-leg.svg"))
    joinery(os.path.join(OUT, "stick-stool-joinery.svg"))
    print(f"seat {frac(SEAT_D)} dia x {frac(SEAT_T)}, top at {frac(SEAT_H)}; underside {frac(UNDER)}")
    print(f"splay {SPLAY:g} deg; leg axis radius {frac(R_TOP)} at the seat, {frac(R_FOOT)} at the floor ({frac(2 * R_FOOT)} foot circle)")
    print(f"tip-over distance (centre to foot triangle edge): {frac(INRADIUS)}")
    print(f"leg: shoulder to floor {frac(LEG_VIS)}; tenon {frac(TENON_L)}; blank {frac(LEG_BLANK)}; flats {frac(LEG_TOP_W)} -> {frac(LEG_FOOT_W)}")
    print(f"post at {frac(STR_H)}: leg radius {frac(R_STR)}, leg width {frac(W_STR)}")
    print(f"A-B post: c-c {frac(AB_CC)}, shoulder-to-shoulder {frac(AB_SHOULDER)}, cut {frac(AB_CUT)} incl. tenons")
    print(f"T stem:   c-c {frac(STEM_CC)}, shoulder-to-shoulder {frac(STEM_SHOULDER)}, cut {frac(STEM_CUT)} incl. tenons")
    print(f"compound angle, A-B post to leg A: {AB_ANGLE:.1f} deg (90 + {COMP:.1f}); stem to leg C: {90 + SPLAY:g} deg")
    print(f"seat wall at the underside holes {frac(TOP_WALL)}; leg wall at post mortise {frac(STR_WALL)}")

if __name__ == "__main__":
    main()
