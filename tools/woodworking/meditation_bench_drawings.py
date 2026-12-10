#!/usr/bin/env python3
"""Drawings for the folding seiza (kneeling) meditation bench, two options.

OPTION A, BOARD BENCH: a solid seat tilted forward, with two end legs on butt hinges that
fold flat under it. The leg's top end bears straight on the seat underside, so the hinges
carry no weight; magnets hold the legs open and folded.

OPTION B, X-FRAME SLING: two U-shaped frames (two legs + one top rail each, Domino'd)
cross in an X at each end on a 1/4-20 pivot bolt. A canvas sling spans the two rails, and a
cord between the feet at each end sets how far the X opens. Folds into a bundle of sticks.

Usage: python3 tools/woodworking/meditation_bench_drawings.py
Writes public/static/woodworking/meditation-bench-*.svg and prints the numbers the plan
page quotes. Geometry is in inches. x = along the bench (left to right as you kneel),
y (option B) or u (option A) = front to back, front = knee side, z = up from the floor.
Edit the constants and re-run; the tables on the page are written by hand, so update them.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from water_filter_stand_drawings import Iso, frac, shade

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- shared ergonomics (stated / chosen) --------------------------------------------
Z_FRONT, Z_BACK = 6.0, 7.0      # seat top at the front (knee) edge and the back edge (stated)
W_DESIGN = 250.0                # design load, lb: a 200 lb sitter with some margin (chosen)
DENS = {"cherry": 0.0203, "white oak": 0.0272}   # lb per cubic inch, air-dry (est.)

# ---- option A: board bench ---------------------------------------------------------
A_L = 18.0                      # seat length (chosen; the common commercial size)
A_D = 7.0                       # seat board width, measured across its face (chosen)
A_T = 0.75                      # seat thickness, from 4/4 (chosen)
A_LEG_T = 0.875                 # leg thickness, 4/4 milled to 7/8 (chosen: thicker = harder to kick shut)
A_END_IN = 0.5                  # leg outer face in from the seat end (chosen)
A_LEG_IN = 0.125                # leg front/back edges in from the seat's underside edges (chosen)
A_FOOT = 1.25                   # foot length at each end of the leg's arched bottom (chosen)
A_ARCH = 0.375                  # arch rise (chosen)
KNUCKLE = 3 / 16                # hinge knuckle diameter, 1 1/2" brass butt hinge (est.)
HINGE_L = 1.5                   # hinge length along the leg's top edge
HINGE_IN = 0.75                 # hinge end in from the leg's front/back edge
MAG_D, MAG_T = 0.5, 0.125       # rare-earth disc magnets
MAG_UP = 1.75                   # fold-detent magnet in the leg's inside face, height above the floor at mid-width

# ---- option B: X-frame sling -------------------------------------------------------
B_L = 19.0                      # outside length, outer legs (chosen: gives ~15" between the inner legs)
B_LT, B_LW = 1.0, 1.75          # leg thickness (x) and width (in its own plane) (chosen)
B_RW, B_RH = 1.0, 1.25          # rail width (y) and height (z) (chosen)
B_WASH = 1 / 8                  # nylon washer between the crossed legs (thick enough that the cord isn't pinched)
B_RAIL_SPAN = 7.0               # rail centres, front to back (chosen)
B_FEET = 7.0                    # foot centres, front to back (chosen: same footprint depth as A)
B_ZF_TOP, B_ZB_TOP = 6.25, 8.0   # rail tops: front (knee side) and back (est.: front rail about 1/8" above the sling's low point)
B_SAG = 0.75                    # sling sag under load (est.; set by the wrap at the test sit)
B_HORN = 0.25                   # leg top trimmed plumb this far outside the rail's outer face
B_CORD_Z = 1.0                  # cord hole height above the floor, on the leg axis
B_HEM, B_SIDE_HEM = 1.5, 0.75   # sling hems: rail edges (folded over a cord) and sides
DOM_DEPTH = 20 / 25.4           # an 8x40 Domino goes 20 mm into each part

MM = 1 / 25.4

EXTRA = """
<style>
  .hinge{fill:#c9a640;stroke:#6b5420;stroke-width:1}
  .mag{fill:#6b7480;stroke:#2f353c;stroke-width:1}
  .rail{fill:#d9b080;stroke:#4a3320;stroke-width:1.3}
  .legI{fill:#e9cfa6;stroke:#4a3320;stroke-width:1.3}
  .sling{fill:#e9e4d6;stroke:#8a8270;stroke-width:1.3}
  .slingl{fill:none;stroke:#8a8270;stroke-width:2.2}
  .cord{fill:none;stroke:#b0452b;stroke-width:1.6}
  .bolt{fill:#9aa4ad;stroke:#2f353c;stroke-width:1}
  .ang{stroke:#b0452b;stroke-width:1.3;fill:none}
  .angt{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .mort{fill:#fff;stroke:#4a3320;stroke-width:1;stroke-dasharray:3 2}
</style>
"""

# ======================================================================================
# Option A geometry (end view: u = horizontal distance back from the seat's front top corner)
# ======================================================================================
A_TH = math.asin((Z_BACK - Z_FRONT) / A_D)          # seat tilt
A_DH = A_D * math.cos(A_TH)                          # horizontal depth of the seat's top face
A_TAN = math.tan(A_TH)


def a_under(u):
    """Height of the seat's underside at horizontal position u."""
    return Z_FRONT - A_T / math.cos(A_TH) + u * A_TAN


A_SEAT = [(0.0, Z_FRONT), (A_DH, Z_BACK),
          (A_DH + A_T * math.sin(A_TH), Z_BACK - A_T * math.cos(A_TH)),
          (A_T * math.sin(A_TH), Z_FRONT - A_T * math.cos(A_TH))]
A_U0 = A_SEAT[3][0] + A_LEG_IN                       # leg front edge (plumb)
A_U1 = A_SEAT[2][0] - A_LEG_IN                       # leg back edge (plumb)
A_LEG_W = A_U1 - A_U0
A_H0, A_H1 = a_under(A_U0), a_under(A_U1)            # leg front and back heights
A_XC = A_END_IN + A_LEG_T                            # leg inside face, from the seat end
A_CLEAR = A_L - 2 * A_XC                             # between the legs
A_R = KNUCKLE / 2


def arch_pts(u0, u1, rise, n=24):
    c = u1 - u0
    R = (c * c / 4 + rise * rise) / (2 * rise)
    m = (u0 + u1) / 2
    zc = rise - R
    return [(m + R * math.sin(a), zc + R * math.cos(a))
            for a in (math.asin(c / 2 / R) * (2 * i / n - 1) for i in range(n + 1))]


def a_leg_poly():
    pts = [(A_U0, A_H0), (A_U0, 0.0), (A_U0 + A_FOOT, 0.0)]
    pts += arch_pts(A_U0 + A_FOOT, A_U1 - A_FOOT, A_ARCH)
    pts += [(A_U1 - A_FOOT, 0.0), (A_U1, 0.0), (A_U1, A_H1)]
    return pts


def a_perp(u, z):
    """Distance of a point on the leg from the leg's top edge (the hinge axis), measured square to it."""
    return (a_under(u) - z) * math.cos(A_TH)


A_REACH = max(a_perp(A_U0, 0), a_perp(A_U1, 0))      # how far a folded leg reaches in from its hinge
A_MAG_U = (A_U0 + A_U1) / 2
A_MAG_S = a_perp(A_MAG_U, MAG_UP)                    # fold magnet, distance down the leg from the hinge line
A_FOLD_T = A_T + KNUCKLE + A_LEG_T                   # folded thickness (surface-mounted hinges)
A_FOLD_GAP = A_L - 2 * (A_XC + A_REACH)              # between the two folded legs' feet


def a_volume():
    seat = A_L * A_D * A_T
    leg = A_LEG_T * (A_LEG_W * (A_H0 + A_H1) / 2 - (A_LEG_W - 2 * A_FOOT) * A_ARCH * 2 / 3)
    return seat, leg


def a_kick_ratio(h):
    """Sideways push at a foot, as a fraction of that leg's load, that starts to fold it.
    The leg pivots on the hinge pin (KNUCKLE/2 inboard of and below its inside top corner); folding
    must first lift the load over the leg's outside bottom corner."""
    return (A_LEG_T + A_R) / (h - A_R)


# ======================================================================================
# Option B geometry (end view: y front(-)/back(+), z up)
# ======================================================================================
def line_x(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


B_RC_F = (-B_RAIL_SPAN / 2, B_ZF_TOP - B_RH / 2)    # front rail centre (inner frame)
B_RC_B = (B_RAIL_SPAN / 2, B_ZB_TOP - B_RH / 2)     # back rail centre (outer frame)
B_FT_O = (-B_FEET / 2, 0.0)                          # outer-frame foot (front)
B_FT_I = (B_FEET / 2, 0.0)                           # inner-frame foot (back)
B_P = line_x(B_FT_O, B_RC_B, B_FT_I, B_RC_F)         # pivot


def ang_from_vertical(foot, rc):
    return math.degrees(math.atan2(abs(rc[0] - foot[0]), rc[1] - foot[1]))


B_A_O = ang_from_vertical(B_FT_O, B_RC_B)
B_A_I = ang_from_vertical(B_FT_I, B_RC_F)


def clip(poly, a, b, c):
    """Keep the part of a convex polygon where a*y + b*z <= c (Sutherland-Hodgman, one edge)."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def b_leg_poly(outer):
    foot, rc = (B_FT_O, B_RC_B) if outer else (B_FT_I, B_RC_F)
    top = B_ZB_TOP if outer else B_ZF_TOP
    dy, dz = rc[0] - foot[0], rc[1] - foot[1]
    L = math.hypot(dy, dz)
    ny, nz = dz / L, -dy / L                              # unit normal to the leg axis
    c0 = ny * foot[0] + nz * foot[1]
    poly = [(-30, -30), (30, -30), (30, 30), (-30, 30)]
    poly = clip(poly, ny, nz, c0 + B_LW / 2)
    poly = clip(poly, -ny, -nz, -(c0 - B_LW / 2))
    poly = clip(poly, 0, -1, 0)                           # foot: z >= 0
    poly = clip(poly, 0, 1, top)                          # top: z <= rail top
    edge = rc[0] + (B_RW / 2 + B_HORN) * (1 if outer else -1)
    poly = clip(poly, 1, 0, edge) if outer else clip(poly, -1, 0, -edge)
    return poly


def b_rail_rect(outer):
    (yc, zc) = B_RC_B if outer else B_RC_F
    return [(yc - B_RW / 2, zc - B_RH / 2), (yc + B_RW / 2, zc - B_RH / 2),
            (yc + B_RW / 2, zc + B_RH / 2), (yc - B_RW / 2, zc + B_RH / 2)]


def inside(poly, p, eps=1e-9):
    n = len(poly)
    s = 0
    for i in range(n):
        (ax, ay), (bx, by) = poly[i], poly[(i + 1) % n]
        cr = (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)
        if abs(cr) < eps:
            continue
        if s == 0:
            s = 1 if cr > 0 else -1
        elif (cr > 0) != (s > 0):
            return False
    return True


def overlap(p1, p2):
    """Separating-axis test for two convex polygons (touching counts as clear)."""
    for poly in (p1, p2):
        for i in range(len(poly)):
            (ax, ay), (bx, by) = poly[i], poly[(i + 1) % len(poly)]
            nx, ny = by - ay, ax - bx
            a = [nx * x + ny * y for x, y in p1]
            b = [nx * x + ny * y for x, y in p2]
            if max(a) <= min(b) + 1e-6 or max(b) <= min(a) + 1e-6:
                return False
    return True


def rot(pts, ang, c=None):
    c = c or B_P
    ca, sa = math.cos(ang), math.sin(ang)
    return [(c[0] + (y - c[0]) * ca - (z - c[1]) * sa, c[1] + (y - c[0]) * sa + (z - c[1]) * ca) for y, z in pts]


def b_fold():
    """Close the X by turning the inner frame toward the outer one until the inner leg meets the
    outer rail or the rails meet. Returns the turn (radians) and the folded parts."""
    legO, legI, railO, railI = b_leg_poly(True), b_leg_poly(False), b_rail_rect(True), b_rail_rect(False)
    psi, step = 0.0, math.radians(0.25)
    while True:
        nxt = psi + step
        li, ri = rot(legI, -nxt), rot(railI, -nxt)
        if overlap(li, railO) or overlap(ri, railO) or nxt > math.radians(B_A_O + B_A_I):
            break
        psi = nxt
    return psi, legO, railO, rot(legI, -psi), rot(railI, -psi)


def b_bundle(parts):
    """Turn the folded bundle to its slimmest orientation; return (angle, height, thickness)."""
    best = None
    for k in range(0, 1800):
        a = math.radians(k / 10 - 90)
        pts = [p for poly in parts for p in rot(poly, a)]
        ys, zs = [p[0] for p in pts], [p[1] for p in pts]
        w, h = max(ys) - min(ys), max(zs) - min(zs)
        if best is None or w < best[2]:
            best = (a, h, w)
    return best


def b_leg_len(outer):
    poly = b_leg_poly(outer)
    foot, rc = (B_FT_O, B_RC_B) if outer else (B_FT_I, B_RC_F)
    dy, dz = rc[0] - foot[0], rc[1] - foot[1]
    L = math.hypot(dy, dz)
    t = [((y - foot[0]) * dy + (z - foot[1]) * dz) / L for y, z in poly]
    return max(t) - min(t), poly


def b_axis_point(outer, z):
    foot, rc = (B_FT_O, B_RC_B) if outer else (B_FT_I, B_RC_F)
    t = z / rc[1]
    return (foot[0] + t * (rc[0] - foot[0]), z)


B_CORD_O, B_CORD_I = b_axis_point(True, B_CORD_Z), b_axis_point(False, B_CORD_Z)
B_CORD_LEN = math.hypot(B_CORD_O[0] - B_CORD_I[0], B_LT + B_WASH)   # between the holes, open
B_INNER_RAIL = B_L - 2 * (2 * B_LT + B_WASH)
B_OUTER_RAIL = B_L - 2 * B_LT
B_CLEAR = B_INNER_RAIL                                # between the inner legs
B_SLING_W = B_INNER_RAIL - 0.5


def b_sling():
    p1 = (B_RC_F[0] + B_RW / 2, B_ZF_TOP)
    p2 = (B_RC_B[0] - B_RW / 2, B_ZB_TOP)
    c = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    free = c + 8 * B_SAG ** 2 / (3 * c)
    wrap = B_RW + B_RH + 0.75 * B_RW
    cut_l = free + 2 * wrap + 2 * B_HEM
    cut_w = B_SLING_W + 2 * B_SIDE_HEM
    low = min(z for _, z in b_sling_curve(200, p1, p2))
    return p1, p2, c, free, cut_l, cut_w, low


def b_sling_curve(n=20, p1=None, p2=None):
    if p1 is None:
        p1, p2, *_ = b_sling()
    pts = []
    for i in range(n + 1):
        t = i / n
        y = p1[0] + t * (p2[0] - p1[0])
        z = p1[1] + t * (p2[1] - p1[1]) - 4 * B_SAG * t * (1 - t)
        pts.append((y, z))
    return pts


def b_tie_tension(with_sling=True):
    """Cord tension at one end, frictionless feet. Each leg carries a quarter of the load down at its rail,
    which tries to open the X; the sling's pull on the rails (load spread across it) tries to close it.
    Returns the cord force needed, 0 if the sling alone holds the X (the sling is then the stop)."""
    V = W_DESIGN / 4
    _, _, c, *_ = b_sling()
    H = W_DESIGN * c / (8 * B_SAG) / 2 if with_sling else 0.0     # sling's horizontal pull per rail end
    out = []
    for foot, rc, top in ((B_FT_O, B_RC_B, B_ZB_TOP), (B_FT_I, B_RC_F, B_ZF_TOP)):
        m = V * (abs(rc[0] - B_P[0]) + abs(foot[0] - B_P[0])) - H * (top - B_P[1])
        out.append(max(0.0, m) / (B_P[1] - B_CORD_Z))
    return max(out)


def b_volume():
    lo, po = b_leg_len(True)
    li, pi = b_leg_len(False)

    def area(p):
        return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
    legs = 2 * B_LT * (area(po) + area(pi))
    rails = B_RW * B_RH * (B_OUTER_RAIL + B_INNER_RAIL)
    return legs, rails


# ======================================================================================
# Drawings: option A
# ======================================================================================
def a_front(path):
    s = 40
    d = Drawing(900, 470, 70, 80, s=s)
    d.text(20, 28, f"Option A, front view (knee side), open — 1 in = {s} px", "h", "start")
    zt = lambda z: Z_BACK - z                          # drawing y runs down from the seat's back top
    d.rect(0, zt(Z_BACK), A_L, zt(Z_FRONT), "face")
    d.rect(0, zt(Z_FRONT), A_L, zt(A_SEAT[3][1]), "wood")
    for x0 in (A_END_IN, A_L - A_END_IN - A_LEG_T):
        d.rect(x0, zt(A_SEAT[3][1]), x0 + A_LEG_T, zt(0), "leg")
        d.line(x0, zt(A_ARCH), x0 + A_LEG_T, zt(A_ARCH), "hid")
    for xc, sg in ((A_XC, 1), (A_L - A_XC, -1)):
        cx, cz = d.x(xc + sg * A_R), d.y(zt(A_SEAT[3][1] - A_R))
        d.add(f'<circle class="hinge" cx="{cx:.1f}" cy="{cz:.1f}" r="{A_R * s:.1f}"/>')
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(zt(0)):.1f}" x2="{d.x(A_L + 1):.1f}" y2="{d.y(zt(0)):.1f}"/>')
    d.dim_h(0, A_L, d.y(0) - 22, f"{frac(A_L)} seat", pyo=d.y(0))
    d.dim_h(A_XC, A_L - A_XC, d.y(zt(A_H0)) + 60, f"{frac(A_CLEAR)} clear between the legs (shins go here)", pyo=d.y(zt(A_H0)))
    d.dim_h(0, A_END_IN, d.y(zt(0)) + 30, "", pyo=d.y(zt(0)))
    d.text(d.x(A_END_IN) + 6, d.y(zt(0)) + 34, f"{frac(A_END_IN)} in from the end", "n", "start")
    d.dim_v(zt(Z_BACK), zt(0), d.x(A_L) + 50, f"{frac(Z_BACK)} at the back", pxo=d.x(A_L))
    d.dim_v(zt(Z_FRONT), zt(0), d.x(A_L) + 22, f"{frac(Z_FRONT)} front", pxo=d.x(A_L))
    d.leader(d.x(A_XC + A_R) + 4, d.y(zt(A_SEAT[3][1] - A_R)) + 2, d.x(3.5), d.y(zt(3.6)),
             "hinge knuckle at the leg's inside top corner")
    d.leader(d.x(A_END_IN + A_LEG_T / 2), d.y(zt(A_SEAT[3][1])) + 2, d.x(3.5), d.y(zt(2.6)),
             "leg end grain bears on the seat (the hinge carries no weight)")
    d.text(d.x(A_L / 2), d.y(zt(Z_BACK)) + 22, "top face (seen tilted)", "n")
    d.text(d.x(A_L / 2), d.y(zt(Z_FRONT)) + 19, "front edge", "n")
    d.text(d.x(A_L / 2), d.y(zt(0)) + 60, f"legs fold inward, toward each other; dashed: the {frac(A_ARCH)} arch under each leg", "n")
    d.save(path, "Option A front view: an 18 inch seat on two end legs, 7 inches high at the back, 6 at the front, with the hinge at each leg's inside top corner", EXTRA)


def a_end(path):
    s = 52
    d = Drawing(760, 560, 150, 70, s=s)
    d.text(20, 28, f"Option A, end view, open — 1 in = {s} px (front / knees on the left)", "h", "start")
    zt = lambda z: Z_BACK + 0.4 - z
    d.poly([(u, zt(z)) for u, z in a_leg_poly()], "leg")
    d.poly([(u, zt(z)) for u, z in A_SEAT], "wood")
    # hinges along the leg's top edge, magnet at mid-width
    for a, b in ((A_U0 + HINGE_IN, A_U0 + HINGE_IN + HINGE_L), (A_U1 - HINGE_IN - HINGE_L, A_U1 - HINGE_IN)):
        pts = [(a, a_under(a)), (b, a_under(b)), (b, a_under(b) - 0.32), (a, a_under(a) - 0.32)]
        d.poly([(u, zt(z)) for u, z in pts], "hinge")
    mz = a_under(A_MAG_U)
    d.rect(A_MAG_U - MAG_D / 2, zt(mz + MAG_T), A_MAG_U + MAG_D / 2, zt(mz - MAG_T), "mag")
    d.add(f'<circle class="mag" cx="{d.x(A_MAG_U):.1f}" cy="{d.y(zt(MAG_UP)):.1f}" r="{MAG_D / 2 * s:.1f}"/>')
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(zt(0)):.1f}" x2="{d.x(A_DH + 1):.1f}" y2="{d.y(zt(0)):.1f}"/>')
    d.dim_v(zt(Z_FRONT), zt(0), d.x(0) - 70, f"{frac(Z_FRONT)} front", pxo=d.x(0))
    d.dim_v(zt(A_H0), zt(0), d.x(0) - 30, f"{frac(A_H0)}", pxo=d.x(A_U0))
    d.dim_v(zt(Z_BACK), zt(0), d.x(A_SEAT[2][0]) + 80, f"{frac(Z_BACK)} back", pxo=d.x(A_DH))
    d.dim_v(zt(A_H1), zt(0), d.x(A_SEAT[2][0]) + 40, f"{frac(A_H1)}", pxo=d.x(A_U1))
    d.dim_h(A_U0, A_U1, d.y(zt(0)) + 34, f"leg {frac(A_LEG_W)} wide, front and back edges plumb", pyo=d.y(zt(0)))
    d.dim_h(A_U0, A_U0 + A_FOOT, d.y(zt(0)) + 64, f"{frac(A_FOOT)} foot", pyo=d.y(zt(0)))
    d.text(d.x((A_U0 + A_U1) / 2), d.y(zt(A_ARCH)) + 16, f"{frac(A_ARCH)} arch", "n")
    d.add(f'<text class="angt" x="{d.x(A_DH / 2):.1f}" y="{d.y(zt(Z_BACK)) - 18:.1f}" text-anchor="middle">seat {math.degrees(A_TH):.1f}° forward; {frac(A_D)} × {frac(A_T)} board</text>')
    d.leader(d.x(A_U0 + HINGE_IN + HINGE_L / 2), d.y(zt(a_under(A_U0 + 1.5))) + 10, d.x(1.3), d.y(zt(2.9)),
             "two 1½″ butt hinges per leg, on its inside face", "start")
    d.leader(d.x(A_MAG_U) + 8, d.y(zt(mz)) + 6, d.x(4.4), d.y(zt(4.3)), "½″ magnet: holds the leg open", "start")
    d.leader(d.x(A_MAG_U) + 10, d.y(zt(MAG_UP)), d.x(4.4), d.y(zt(1.3)), "½″ magnet: holds it folded", "start")
    d.save(path, "Option A end view: seat tilted forward over a leg with plumb front and back edges, a sloped top, an arched foot, two hinges and two magnets", EXTRA)


def a_folded(path):
    s = 40
    d = Drawing(960, 260, 70, 80, s=s)
    d.text(20, 28, f"Option A, folded, legs tucked under the seat — 1 in = {s} px", "h", "start")
    z_seat0 = A_LEG_T + KNUCKLE
    d.rect(0, 0, A_L, A_T, "wood")
    for sg in (1, -1):
        x0 = A_XC if sg > 0 else A_L - A_XC - A_REACH
        d.rect(x0, A_T + KNUCKLE, x0 + A_REACH, A_T + KNUCKLE + A_LEG_T, "leg")
        hx = A_XC if sg > 0 else A_L - A_XC
        d.add(f'<circle class="hinge" cx="{d.x(hx):.1f}" cy="{d.y(A_T + A_R):.1f}" r="{A_R * s:.1f}"/>')
    d.dim_h(0, A_L, d.y(0) - 22, f"{frac(A_L)}", pyo=d.y(0))
    d.dim_v(0, A_FOLD_T, d.x(A_L) + 30, "", pxo=d.x(A_L))
    d.text(d.x(A_L) + 40, d.y(A_FOLD_T / 2) + 4, f"{frac(A_FOLD_T)} thick", "t", "start")
    d.dim_h(A_XC + A_REACH, A_L - A_XC - A_REACH, d.y(A_FOLD_T) + 30, f"{frac(A_FOLD_GAP)} between the feet", pyo=d.y(A_FOLD_T))
    d.dim_h(A_XC, A_XC + A_REACH, d.y(A_FOLD_T) + 30, f"leg {frac(A_REACH)}", pyo=d.y(A_FOLD_T))
    d.text(d.x(A_L / 2), d.y(A_FOLD_T) + 80,
           f"folded: {frac(A_L)} × {frac(A_D)} × {frac(A_FOLD_T)}; the {frac(KNUCKLE)} gap is the hinge knuckle (surface-mounted leaves)", "n")
    d.save(path, "Option A folded: the two legs lie flat under the seat, toward each other, about 1 3/4 inches thick overall", EXTRA)


def a_leg(path):
    s = 70
    d = Drawing(820, 600, 120, 70, s=s)
    d.text(20, 28, f"Option A leg (make 2), inside face — 1 in = {s} px; grain runs up and down", "h", "start")
    zt = lambda z: A_H1 + 0.3 - z
    d.poly([(u, zt(z)) for u, z in a_leg_poly()], "leg")
    for a, b in ((A_U0 + HINGE_IN, A_U0 + HINGE_IN + HINGE_L), (A_U1 - HINGE_IN - HINGE_L, A_U1 - HINGE_IN)):
        pts = [(a, a_under(a)), (b, a_under(b)), (b, a_under(b) - 0.6), (a, a_under(a) - 0.6)]
        d.poly([(u, zt(z)) for u, z in pts], "hinge")
    d.add(f'<circle class="mag" cx="{d.x(A_MAG_U):.1f}" cy="{d.y(zt(MAG_UP)):.1f}" r="{MAG_D / 2 * s:.1f}"/>')
    d.add(f'<circle class="mort" cx="{d.x(A_MAG_U):.1f}" cy="{d.y(zt(a_under(A_MAG_U))) + 4:.1f}" r="5"/>')
    d.dim_h(A_U0, A_U1, d.y(zt(0)) + 34, f"{frac(A_LEG_W)}", pyo=d.y(zt(0)))
    d.dim_h(A_U0, A_U0 + A_FOOT, d.y(zt(0)) + 64, f"{frac(A_FOOT)}", pyo=d.y(zt(0)))
    d.dim_h(A_U1 - A_FOOT, A_U1, d.y(zt(0)) + 64, f"{frac(A_FOOT)}", pyo=d.y(zt(0)))
    d.dim_v(zt(A_H0), zt(0), d.x(A_U0) - 26, f"{frac(A_H0)} front", pxo=d.x(A_U0))
    d.dim_v(zt(A_H1), zt(0), d.x(A_U1) + 30, f"{frac(A_H1)} back", pxo=d.x(A_U1))
    d.dim_v_text(zt(MAG_UP), zt(0), d.x(A_MAG_U) + 70, f"{frac(MAG_UP)}", pxo=d.x(A_MAG_U))
    d.text(d.x((A_U0 + A_U1) / 2), d.y(zt(A_ARCH)) - 8, f"arch, {frac(A_ARCH)} rise", "n")
    d.add(f'<text class="angt" x="{d.x((A_U0 + A_U1) / 2):.1f}" y="{d.y(zt(A_H1)) - 10:.1f}" text-anchor="middle">top edge {math.degrees(A_TH):.1f}° off square (it sits on the tilted seat)</text>')
    d.text(d.x(A_U0) + 6, d.y(zt(A_H0)) + 52, "hinge leaves on this face,", "n", "start")
    d.text(d.x(A_U0) + 6, d.y(zt(A_H0)) + 66, f"knuckle at the top edge; {frac(HINGE_IN)} in from each edge", "n", "start")
    d.text(d.x(A_MAG_U), d.y(zt(MAG_UP)) + 34, "½″ × ⅛″ magnet, flush (fold detent)", "n")
    d.leader(d.x(A_MAG_U) + 4, d.y(zt(a_under(A_MAG_U))) + 8, d.x(A_MAG_U) + 10, d.y(zt(a_under(A_MAG_U) - 1.9)),
             "small circle: ½″ magnet in the top end grain (open detent)", "middle")
    d.save(path, "Option A leg: a 7/8 inch board with plumb front and back edges, a top edge sloped to match the seat, an arched bottom, hinge and magnet positions", EXTRA)


# ======================================================================================
# Drawings: option B
# ======================================================================================
def b_end(path):
    s = 52
    d = Drawing(820, 640, 410, 80, s=s)
    d.text(20, 28, f"Option B, end view, open — 1 in = {s} px (front / knees on the left)", "h", "start")
    zt = lambda z: B_ZB_TOP + 0.5 - z
    legO, legI = b_leg_poly(True), b_leg_poly(False)
    d.poly([(y, zt(z)) for y, z in legI], "legI")
    d.poly([(y, zt(z)) for y, z in legO], "leg")
    for outer in (True, False):
        d.poly([(y, zt(z)) for y, z in b_rail_rect(outer)], "rail")
    sl = b_sling_curve()
    d.add('<polyline class="slingl" points="' + " ".join(f"{d.x(y):.1f},{d.y(zt(z)):.1f}" for y, z in sl) + '"/>')
    d.add(f'<circle class="bolt" cx="{d.x(B_P[0]):.1f}" cy="{d.y(zt(B_P[1])):.1f}" r="{0.25 * s:.1f}"/>')
    d.add(f'<line class="cord" x1="{d.x(B_CORD_O[0]):.1f}" y1="{d.y(zt(B_CORD_Z)):.1f}" x2="{d.x(B_CORD_I[0]):.1f}" y2="{d.y(zt(B_CORD_Z)):.1f}"/>')
    d.add(f'<line class="floor" x1="{d.x(-6):.1f}" y1="{d.y(zt(0)):.1f}" x2="{d.x(6):.1f}" y2="{d.y(zt(0)):.1f}"/>')
    d.dim_h(B_RC_F[0], B_RC_B[0], d.y(zt(B_ZB_TOP)) - 30, f"rails {frac(B_RAIL_SPAN)} on centre", pyo=d.y(zt(B_ZF_TOP)))
    d.dim_h(B_FT_O[0], B_FT_I[0], d.y(zt(0)) + 26, f"feet {frac(B_FEET)} on centre", pyo=d.y(zt(0)))
    d.dim_v(zt(B_ZB_TOP), zt(0), d.x(6.2), f"{frac(B_ZB_TOP)} back rail", pxo=d.x(B_RC_B[0] + B_RW / 2))
    d.dim_v(zt(B_ZF_TOP), zt(0), d.x(-6.2), f"{frac(B_ZF_TOP)} front rail", pxo=d.x(B_RC_F[0] - B_RW / 2))
    _, _, _, _, _, _, low = b_sling()
    d.dim_v(zt(B_P[1]), zt(0), d.x(-4.9), f"pivot {frac(B_P[1])}", pxo=d.x(B_P[0]))
    d.leader(d.x(0) + 4, d.y(zt(low)) + 2, d.x(1.6), d.y(zt(4.6)), f"sling, ~{frac(B_SAG)} sag when sat on (low point ~{frac(low)})", "start")
    d.leader(d.x(B_P[0]) + 12, d.y(zt(B_P[1])) + 4, d.x(1.2), d.y(zt(2.6)), "¼-20 pivot bolt, nylon washer between legs", "start")
    d.leader(d.x(0.6), d.y(zt(B_CORD_Z)), d.x(0.9), d.y(zt(-1.05)), f"cord, foot to foot: limits the empty X; backup stop ({frac(B_CORD_LEN)} between holes)", "start")
    d.add(f'<text class="angt" x="{d.x(B_FT_O[0]) + 30:.1f}" y="{d.y(zt(0)) - 10:.1f}" text-anchor="start">{B_A_O:.1f}°</text>')
    d.add(f'<text class="angt" x="{d.x(B_FT_I[0]) - 30:.1f}" y="{d.y(zt(0)) - 10:.1f}" text-anchor="end">{B_A_I:.1f}°</text>')
    d.text(d.x(-5.6), d.y(zt(-1.75)), "dark: outer frame (back rail); light: inner frame (front rail). Angles from vertical.", "n", "start")
    d.save(path, "Option B end view: two legs crossed in an X on a pivot bolt, the back rail higher than the front, a sagging sling between them and a cord between the feet", EXTRA)


def b_front(path):
    s = 40
    d = Drawing(920, 500, 70, 80, s=s)
    d.text(20, 28, f"Option B, front view (knee side), open — 1 in = {s} px", "h", "start")
    zt = lambda z: B_ZB_TOP - z
    p1, p2, c, free, cut_l, cut_w, low = b_sling()
    x_s0 = (B_L - B_SLING_W) / 2
    d.rect(B_LT, zt(B_ZB_TOP), B_L - B_LT, zt(B_ZB_TOP - B_RH), "rail")
    d.rect(x_s0, zt(B_ZB_TOP - B_RH), B_L - x_s0, zt(low), "sling")
    xi = 2 * B_LT + B_WASH
    d.rect(xi, zt(B_ZF_TOP), B_L - xi, zt(B_ZF_TOP - B_RH), "rail")
    for x0, top, cls in ((0, B_ZB_TOP, "leg"), (B_L - B_LT, B_ZB_TOP, "leg"),
                         (B_LT + B_WASH, B_ZF_TOP, "legI"), (B_L - 2 * B_LT - B_WASH, B_ZF_TOP, "legI")):
        d.rect(x0, zt(top), x0 + B_LT, zt(0), cls)
    for x0 in (0, B_L - 2 * B_LT - B_WASH):
        d.rect(x0 - 0.15, zt(B_P[1] + 0.125), x0 + 2 * B_LT + B_WASH + 0.15, zt(B_P[1] - 0.125), "bolt")
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(zt(0)):.1f}" x2="{d.x(B_L + 1):.1f}" y2="{d.y(zt(0)):.1f}"/>')
    d.dim_h(0, B_L, d.y(0) - 22, f"{frac(B_L)} outside", pyo=d.y(0))
    d.dim_h(xi, B_L - xi, d.y(zt(0)) + 34, f"{frac(B_CLEAR)} clear between the inner legs (shins go here)", pyo=d.y(zt(0)))
    d.dim_h(x_s0, B_L - x_s0, d.y(zt(B_ZF_TOP - B_RH)) + 22, f"sling {frac(B_SLING_W)} wide", pyo=d.y(zt(low)))
    d.dim_v(zt(B_ZB_TOP), zt(0), d.x(B_L) + 40, f"{frac(B_ZB_TOP)}", pxo=d.x(B_L))
    d.text(d.x(B_L / 2), d.y(zt(B_ZB_TOP)) + 15, f"back rail (outer frame), {frac(B_OUTER_RAIL)} between the outer legs", "n")
    d.text(d.x(B_L / 2), d.y(zt(B_ZF_TOP)) + 15, f"front rail (inner frame), {frac(B_INNER_RAIL)}", "n")
    d.text(d.x(B_L / 2), d.y(zt(0)) + 72, "each rail: one 8×40 Domino into each leg, glued; the frames cross on two ¼-20 bolts", "n")
    d.save(path, "Option B front view: outer legs and back rail, inner legs and front rail, the sling between, and the pivot bolts", EXTRA)


def b_folded(path):
    s = 40
    psi, legO, railO, legI, railI = b_fold()
    a, h, w = b_bundle([legO, railO, legI, railI])
    parts = [rot(p, a) for p in (legI, railI, legO, railO)]
    ys = [y for p in parts for y, _ in p]
    zs = [z for p in parts for _, z in p]
    y0, z1 = min(ys), max(zs)
    d = Drawing(480, 720, 150, 80, s=s)
    d.text(20, 28, f"Option B, folded, end view — 1 in = {s} px", "h", "start")
    for p, cls in zip(parts, ("legI", "rail", "leg", "rail")):
        d.poly([(y - y0, z1 - z) for y, z in p], cls)
    d.dim_v(0, h, d.x(w) + 40, f"{frac(h)}", pxo=d.x(w))
    d.dim_h(0, w, d.y(h) + 30, f"{frac(w)}", pyo=d.y(h))
    d.text(d.x(w / 2), d.y(h) + 70, f"folded: {frac(B_L)} long × {frac(h)} × {frac(w)}", "n")
    d.text(d.x(w / 2), d.y(h) + 86, "the sling folds between the rails; wrap the cord round the bundle", "n")
    d.save(path, "Option B folded: the two frames closed together into a bundle of sticks", EXTRA)
    return h, w, math.degrees(psi)


def b_legs(path):
    s = 48
    d = Drawing(820, 640, 0, 0, s=s)
    d.text(20, 28, f"Option B legs, laid flat, inside face up (make 2 of each) — 1 in = {s} px", "h", "start")
    for k, outer in enumerate((True, False)):
        foot, rc = (B_FT_O, B_RC_B) if outer else (B_FT_I, B_RC_F)
        L, poly = b_leg_len(outer)
        dy, dz = rc[0] - foot[0], rc[1] - foot[1]
        ln = math.hypot(dy, dz)
        ty, tz = dy / ln, dz / ln                         # along the axis, foot to rail
        ny, nz = -tz, ty                                  # across it
        tn = lambda y, z: ((y - foot[0]) * ty + (z - foot[1]) * tz, (y - foot[0]) * ny + (z - foot[1]) * nz)
        flat = [tn(y, z) for y, z in poly]
        t0 = min(t for t, _ in flat)
        ox, oy = 60 - t0 * s, 150 + k * 270
        P = lambda t, n: (ox + t * s, oy - n * s)
        d.add('<polygon class="' + ("leg" if outer else "legI") + '" points="' +
              " ".join(f"{P(t, n)[0]:.1f},{P(t, n)[1]:.1f}" for t, n in flat) + '"/>')
        for pt, r, cls in ((B_P, 0.125, "bolt"), (b_axis_point(outer, B_CORD_Z), 0.125, "mort")):
            X, Y = P(*tn(*pt))
            d.add(f'<circle class="{cls}" cx="{X:.1f}" cy="{Y:.1f}" r="{r * s:.1f}"/>')
        X, Y = P(*tn(*rc))
        vt, vn = tz, nz                                   # world vertical in the leg's frame
        a_scr = math.degrees(math.atan2(-vn, vt))
        hl, ht = 11 * MM * s, 4 * MM * s
        d.add(f'<rect class="mort" x="{X - hl:.1f}" y="{Y - ht:.1f}" width="{2 * hl:.1f}" height="{2 * ht:.1f}" '
              f'transform="rotate({a_scr:.1f} {X:.1f} {Y:.1f})"/>')
        rr = [tn(y, z) for y, z in b_rail_rect(outer)]
        d.add('<polygon class="hid" points="' + " ".join(f"{P(t, n)[0]:.1f},{P(t, n)[1]:.1f}" for t, n in rr) + '"/>')
        lab = "Outer leg (carries the back rail)" if outer else "Inner leg (carries the front rail)"
        ang = B_A_O if outer else B_A_I
        d.text(20, oy - 62, f"{lab}: {frac(B_LT)} × {frac(B_LW)} × {frac(L)} overall", "h", "start")
        tp = tn(*B_P)[0]
        d.text(60, oy + 70, f"Pivot hole (drill to fit the bolt's barrel) {frac(tp)} from the foot centre; ¼″ cord hole {frac(B_CORD_Z)} above the floor; foot and top cut {ang:.1f}° off square, parallel.", "n", "start")
        d.text(60, oy + 86, "Dashed box: where the rail end lands. Slot: the 8×40 Domino mortise, long axis plumb when the leg stands.", "n", "start")
    d.text(20, 615, "Foot at the left of each leg. The short plumb cut at the top end trims the point off beside the rail.", "n", "start")
    d.save(path, "Option B legs laid flat: straight bars with parallel angled ends, a pivot hole, a cord hole and a Domino mortise", EXTRA)


# ======================================================================================
# Concept renderings
# ======================================================================================
def extrude_x(iso, poly_yz, x0, x1, color, key):
    """A polygon in the (depth, z) plane, depth measured back from the front, extruded along x.
    Iso y = -depth, so the front faces the camera."""
    pts = [(-u, z) for u, z in poly_yz]
    area = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area < 0:
        pts = pts[::-1]

    def draw():
        out = ""
        n = len(pts)
        for i in range(n):
            (ya, za), (yb, zb) = pts[i], pts[(i + 1) % n]
            ny, nz = (zb - za), -(yb - ya)
            if ny + nz > 1e-9:
                f = .9 if ny > nz else 1.05
                out += iso._poly([(x0, ya, za), (x0, yb, zb), (x1, yb, zb), (x1, ya, za)], shade(color, f))
        out += iso._poly([(x1, y, z) for y, z in pts], shade(color, .78))
        return out
    iso.items.append((key, draw))


def render_a(path):
    iso = Iso(600, 530, 40, 275, 22)
    wood, woodl = "#c98b57", "#d9a06a"
    for x0 in (A_END_IN, A_L - A_END_IN - A_LEG_T):
        extrude_x(iso, a_leg_poly(), x0, x0 + A_LEG_T, wood, x0)
    extrude_x(iso, A_SEAT, 0, A_L, woodl, 100)
    iso.save(path, "Concept view of option A: a cherry board bench with its two legs folded open",
             ["Concept rendering drawn from the plan dimensions, not a photograph.",
              "Option A, cherry board bench, legs open. Front (knee side) toward you."])


def render_b(path):
    iso = Iso(640, 590, 30, 325, 22)
    oak, oakl = "#c9a36a", "#dcbc87"
    dep = lambda poly: [(y + 6, z) for y, z in poly]    # depth back from the front
    xi = 2 * B_LT + B_WASH
    for x0, outer, k in ((0, True, 0), (B_LT + B_WASH, False, 1)):
        extrude_x(iso, dep(b_leg_poly(outer)), x0, x0 + B_LT, oak if outer else oakl, k)
    extrude_x(iso, dep(b_rail_rect(True)), B_LT, B_L - B_LT, oakl, 2)
    sl = b_sling_curve(16)
    x_s0 = (B_L - B_SLING_W) / 2
    for i in range(len(sl) - 1):
        (ya, za), (yb, zb) = sl[i], sl[i + 1]
        da, db = ya + 6, yb + 6
        pts = [(x_s0, -da, za), (x_s0 + B_SLING_W, -da, za), (x_s0 + B_SLING_W, -db, zb), (x_s0, -db, zb)]
        iso.items.append((3 + i * 0.001, lambda pts=pts: iso._poly(pts, "#ece6d6", 0.6)))
    extrude_x(iso, dep(b_rail_rect(False)), xi, B_L - xi, oakl, 4)
    for x0, outer, k in ((B_L - 2 * B_LT - B_WASH, False, 5), (B_L - B_LT, True, 6)):
        extrude_x(iso, dep(b_leg_poly(outer)), x0, x0 + B_LT, oak if outer else oakl, k)
    iso.save(path, "Concept view of option B: a white-oak X-frame bench with a canvas sling",
             ["Concept rendering drawn from the plan dimensions, not a photograph.",
              "Option B, white-oak X-frame with a canvas sling. Front (knee side) toward you."])


# ======================================================================================
def report():
    seat_v, leg_v = a_volume()
    wa = (seat_v + 2 * leg_v) * DENS["cherry"]
    print(f"A: seat {frac(A_L)} x {frac(A_D)} x {frac(A_T)}, tilt {math.degrees(A_TH):.2f} deg, horizontal depth {A_DH:.3f}")
    print(f"   legs {frac(A_LEG_T)} x {frac(A_LEG_W)} wide, front {frac(A_H0)} ({A_H0:.3f}), back {frac(A_H1)} ({A_H1:.3f}); blank length {frac(A_H1 + 0.25)}")
    print(f"   clear between legs {frac(A_CLEAR)}; leg inside face {frac(A_XC)} from the end")
    print(f"   folded {frac(A_L)} x {frac(A_D)} x {frac(A_FOLD_T)}; folded leg reach {frac(A_REACH)}, gap between feet {frac(A_FOLD_GAP)}")
    print(f"   fold magnet {frac(MAG_UP)} up the leg = {frac(A_MAG_S)} from the hinge line; seat magnet {frac(A_XC + A_MAG_S)} from the seat end")
    print(f"   open magnet in seat {frac(A_END_IN + A_LEG_T / 2)} from the end")
    print(f"   kick-to-fold ratio: front {a_kick_ratio(A_H0):.2f}, back {a_kick_ratio(A_H1):.2f}")
    print(f"   weight ~{wa:.1f} lb cherry")
    c6 = A_L / 2
    M = W_DESIGN * (A_L - 2 * (A_END_IN + A_LEG_T / 2)) / 4
    S_mod = A_D * A_T ** 2 / 6
    I = A_D * A_T ** 3 / 12
    span = A_L - 2 * (A_END_IN + A_LEG_T / 2)
    print(f"   seat: span {span:.2f}, point-load {W_DESIGN:.0f} lb: stress {M / S_mod:.0f} psi, deflection {W_DESIGN * span ** 3 / (48 * 1.49e6 * I):.3f} in (cherry E 1.49e6)")
    L_o, _ = b_leg_len(True)
    L_i, _ = b_leg_len(False)
    p1, p2, c, free, cut_l, cut_w, low = b_sling()
    legs_v, rails_v = b_volume()
    wb = (legs_v + rails_v) * DENS["white oak"]
    print(f"B: pivot at y {B_P[0]:.3f}, z {B_P[1]:.3f}; outer leg {B_A_O:.2f} deg, inner {B_A_I:.2f} deg from vertical")
    print(f"   legs {frac(B_LT)} x {frac(B_LW)}: outer {frac(L_o)} ({L_o:.3f}), inner {frac(L_i)} ({L_i:.3f}) long")
    print(f"   pivot from foot along axis: outer {frac(math.hypot(B_P[0] - B_FT_O[0], B_P[1]))}, inner {frac(math.hypot(B_P[0] - B_FT_I[0], B_P[1]))}")
    print(f"   rails {frac(B_RW)} x {frac(B_RH)}: outer {frac(B_OUTER_RAIL)}, inner {frac(B_INNER_RAIL)}; clear {frac(B_CLEAR)}")
    print(f"   sling chord {c:.3f}, free length {free:.3f}, cut {frac(cut_l)} x {frac(cut_w)}, finished width {frac(B_SLING_W)}, low point {frac(low)}")
    print(f"   cord between holes {frac(B_CORD_LEN)}; at {W_DESIGN:.0f} lb, frictionless feet: {b_tie_tension(False):.0f} lb per end if the sling were slack, {b_tie_tension():.0f} lb with the sling taut")
    print(f"   weight ~{wb:.1f} lb white oak + sling")
    return wa, wb


def main():
    os.makedirs(OUT, exist_ok=True)
    # A: the folded legs must not overlap, the magnet must sit on the leg, the arch must leave feet
    assert A_FOLD_GAP > 0.5, "option A: folded legs overlap; shorten them or lengthen the seat"
    assert A_LEG_W > 2 * A_FOOT + 1, "option A: arch leaves no span"
    assert MAG_UP - MAG_D / 2 > A_ARCH + 0.25, "option A: fold magnet runs into the arch"
    assert MAG_D + 0.25 < A_LEG_T, "option A: open-detent magnet too big for the leg's end grain"
    assert 2 * HINGE_IN + 2 * HINGE_L < A_LEG_W, "option A: two hinges don't fit along the leg's top"
    assert A_CLEAR >= 14.5, "option A: too narrow for the shins"
    # B: rails sit on their legs, the frames clear each other open and through the fold, the Domino leaves wood
    for outer in (True, False):
        poly = b_leg_poly(outer)
        for p in b_rail_rect(outer):
            assert inside(poly, p), f"option B: rail end hangs off the {'outer' if outer else 'inner'} leg"
    assert not overlap(b_leg_poly(False), b_rail_rect(True)), "option B: inner leg hits the back rail when open"
    assert B_LT - DOM_DEPTH > 0.2, "option B: Domino mortise breaks through the leg"
    assert B_P[1] > B_CORD_Z + 1, "option B: pivot too low"
    assert B_CLEAR >= 14.5, "option B: too narrow for the shins"
    w = lambda n: os.path.join(OUT, n)
    a_front(w("meditation-bench-a-front.svg"))
    a_end(w("meditation-bench-a-end.svg"))
    a_folded(w("meditation-bench-a-folded.svg"))
    a_leg(w("meditation-bench-a-leg.svg"))
    b_end(w("meditation-bench-b-end.svg"))
    b_front(w("meditation-bench-b-front.svg"))
    h, wd, turn = b_folded(w("meditation-bench-b-folded.svg"))
    b_legs(w("meditation-bench-b-legs.svg"))
    render_a(w("meditation-bench-a-render.svg"))
    render_b(w("meditation-bench-b-render.svg"))
    report()
    print(f"B folded: {frac(B_L)} x {frac(h)} x {frac(wd)} (inner frame turned {turn:.1f} deg of {B_A_O + B_A_I:.1f})")


if __name__ == "__main__":
    main()
