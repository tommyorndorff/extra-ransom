#!/usr/bin/env python3
"""Drawings for the three-legged cherry corner table ("Open fan" with a bowed front and a T of sticks).

A 16 in x 16 in right-triangle top with a front edge bowed out 1 1/2 in, 34 in tall. Three legs of 1 1/2 in
square stock cut to straight octagons (no taper), round tenons into blind round mortises in the top. The corner
leg C is plumb; the two front legs A and B splay 5 degrees outward in the plane of their wall (no compound
angles). A T of two 7/8 in sticks joins the legs: a crossbar A-B and a stem from C to the middle of the
crossbar, half-lapped where they meet. The sticks have round tenons into stopped chamfers on the legs'
inside arrises.

Usage: python3 tools/woodworking/corner_table_drawings.py
Writes public/static/woodworking/corner-table-{plan,front,side,details,top}.svg and prints the numbers
the plan page uses. Edit the constants and re-run; the tables on the page are written by hand, so update them.

Plan coordinates: the right-angle corner is the origin, the walls run along +x and +y, z is up from the floor.
The drawings look from the room into the corner:  u = (y - x)/sqrt(2) (to the viewer's right),
v = (x + y)/sqrt(2) (out from the corner toward the viewer).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

R2 = math.sqrt(2)
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- the table ----------------------------------------------------------------
SIDE = 16.0                    # the two wall sides (stated: "maybe 16 in")
H = 34.0                       # overall height (stated: "something like 34 in")
TOP_T = 1.0                    # top thickness (chosen; 5/4 stock planed to 1 in)
BOW = 1.5                      # front edge bowed out this far beyond the straight chord (chosen, from concept D)
Z_UNDER = H - TOP_T            # underside of the top, 33 in (vertical rise of every leg)
LEG_TOP, LEG_FOOT = 1.5, 1.5     # across flats: 1 1/2 in square stock (stated), straight (no taper), cut to an octagon (chosen)
OCT = 2 * (math.sqrt(2) - 1)   # area of a regular octagon = OCT x (across-flats width)^2 = 0.828 of the square
SPLAY = 5.0                    # degrees, front legs, in the plane of their wall (chosen)
M = 2.0                        # leg centre in from every edge it sits near (chosen)
BASEBOARD = 1.0                # assumed baseboard + shoe thickness (user has baseboard; thickness is est.)
TAN_HALF = math.tan(math.radians(22.5))
TS = math.tan(math.radians(SPLAY))
CS = math.cos(math.radians(SPLAY))

TENON_D, TENON_L = 1.0, 0.75   # round tenon on the leg top: dia, length; blind in the 1 in top (1/4 in floor)
BLIND = TENON_L + 1 / 16       # mortise depth, a hair deeper than the tenon so glue has room

# ---- the T of sticks ----------------------------------------------------------
STICK = 7 / 8                  # square section (chosen)
STICK_TOP = 12.0               # top of the sticks above the floor (chosen)
STICK_Z = STICK_TOP - STICK / 2
ST_TEN_D, ST_TEN_L = 3 / 8, 3 / 4   # stick round tenons
FLAT_K = math.sqrt(2) - 1      # an octagon's flat is this x its across-flats width (0.414); the diagonal flats face the other legs

CHERRY = 35 / 1728             # lb per cubic inch


def frac(v):
    glyph = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
             9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}
    whole, rem = divmod(round(v * 16), 16)
    if rem == 0:
        return f"{whole}″"
    g = glyph[rem]
    return (f"{whole}" + (" " if "/" in g else "") if whole else "") + g + "″"


def uv(p):
    return ((p[1] - p[0]) / R2, (p[0] + p[1]) / R2)


def acute_leg(m):
    return (SIDE - m / TAN_HALF, m)


# ---- geometry -----------------------------------------------------------------
C_TOP = (M, M)
A_TOP = acute_leg(M)
B_TOP = (A_TOP[1], A_TOP[0])
SHIFT = Z_UNDER * TS                                   # how far the foot moves out, along the wall
A_FOOT = (A_TOP[0] + SHIFT, A_TOP[1])
B_FOOT = (B_TOP[0], B_TOP[1] + SHIFT)
C_FOOT = C_TOP
LEGS = [dict(n="C", top=C_TOP, foot=C_FOOT, tilt=0.0),
        dict(n="A", top=A_TOP, foot=A_FOOT, tilt=SPLAY),
        dict(n="B", top=B_TOP, foot=B_FOOT, tilt=SPLAY)]
for _l in LEGS:
    _l["axis"] = Z_UNDER / math.cos(math.radians(_l["tilt"]))     # shoulder to foot along the axis


def pos_at(leg, z):
    """Leg centre (x, y) at height z above the floor."""
    t = z / Z_UNDER
    return (leg["foot"][0] + (leg["top"][0] - leg["foot"][0]) * t,
            leg["foot"][1] + (leg["top"][1] - leg["foot"][1]) * t)


def width_at(leg, z):
    """Leg width (square section) at height z."""
    s = (z / Z_UNDER) * leg["axis"]
    return LEG_FOOT + (LEG_TOP - LEG_FOOT) * s / leg["axis"]


def flat_dist(w):
    """Distance from the leg axis to a flat of an octagon w across flats (all eight flats are w/2 out)."""
    return w / 2


def octagon(center, w):
    """Octagon w across flats, flats parallel to the walls (so the diagonal flats face the other legs)."""
    cx, cy = center
    r = w / 2 / math.cos(math.radians(22.5))
    return [(cx + r * math.cos(math.radians(22.5 + 45 * k)), cy + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]


def top_outline(n=40):
    a, b = (SIDE, 0.0), (0.0, SIDE)
    pts = [(0.0, 0.0), a]
    c = math.dist(a, b)
    r = (c * c / 4 + BOW * BOW) / (2 * BOW)
    mid, nrm = (SIDE / 2, SIDE / 2), (1 / R2, 1 / R2)
    ctr = (mid[0] - nrm[0] * (r - BOW), mid[1] - nrm[1] * (r - BOW))
    a0 = math.atan2(a[1] - ctr[1], a[0] - ctr[0])
    a1 = math.atan2(b[1] - ctr[1], b[0] - ctr[0])
    for i in range(1, n):
        t = a0 + (a1 - a0) * i / n
        pts.append((ctr[0] + r * math.cos(t), ctr[1] + r * math.sin(t)))
    pts.append(b)
    return pts, r, ctr


def poly_area_centroid(pts):
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        k = x0 * y1 - x1 * y0
        a += k
        cx += (x0 + x1) * k
        cy += (y0 + y1) * k
    a /= 2
    return abs(a), (cx / (6 * a), cy / (6 * a))


def sq(center, w, rot45=False):
    cx, cy = center
    h = w / 2
    pts = [(-h, -h), (h, -h), (h, h), (-h, h)]
    return [(cx + x, cy + y) for x, y in pts]


# ---- the sticks, derived from the legs -----------------------------------------
LA = next(l for l in LEGS if l["n"] == "A")
LB = next(l for l in LEGS if l["n"] == "B")
LC = next(l for l in LEGS if l["n"] == "C")
A_Z, B_Z, C_Z = pos_at(LA, STICK_Z), pos_at(LB, STICK_Z), pos_at(LC, STICK_Z)
W_A, W_C = width_at(LA, STICK_Z), width_at(LC, STICK_Z)
D_A, D_C = flat_dist(W_A), flat_dist(W_C)                      # axis to flat
CROSS_CC = math.dist(A_Z, B_Z)                                  # leg axis to leg axis
CROSS_SHOULDER = CROSS_CC - 2 * D_A                             # flat to flat
CROSS_LEN = CROSS_SHOULDER + 2 * ST_TEN_L
V_CROSS = ((A_Z[0] + A_Z[1]) + (B_Z[0] + B_Z[1])) / 2 / R2   # crossbar centre-line, distance out along the bisector
V_FRONT = V_CROSS + STICK / 2
V_C_FLAT = (C_Z[0] + C_Z[1]) / R2 + D_C                         # C's flat, along the bisector
STEM_SHOULDER = V_FRONT - V_C_FLAT                              # flat to the stem's end (flush with the crossbar front)
STEM_LEN = STEM_SHOULDER + ST_TEN_L
LAP = STICK / 2                                                 # half-lap depth
# the flat on A and B leans: how far the leg's tilt turns the flat off vertical
FLAT_LEAN = math.degrees(math.asin(math.sin(math.radians(SPLAY)) / R2))


def main():
    outline, bow_r, bow_c = top_outline()
    area, g = poly_area_centroid(outline)

    # --- checks that must hold -------------------------------------------------
    for l in LEGS:
        for p, w in ((l["top"], LEG_TOP), (l["foot"], LEG_FOOT)):
            assert p[0] - w / 2 >= BASEBOARD * 0 + 0.0, l["n"]
    # feet clear the baseboard: the nearest foot face to a wall
    foot_face = min(min(l["foot"][0], l["foot"][1]) - LEG_FOOT / 2 for l in LEGS)
    assert foot_face >= BASEBOARD, f"foot face {foot_face:.2f} in from the wall; baseboard {BASEBOARD}"
    # wood left around the 1 in mortise in the top, nearest edge (the two walls and the bow)
    for l in LEGS:
        x, y = l["top"]
        d_wall = min(x, y)
        d_bow = bow_r - math.dist((x, y), bow_c)
        assert min(d_wall, d_bow) - TENON_D / 2 >= 0.75, (l["n"], d_wall, d_bow)
    # a tilted flat-bottomed hole is deeper by radius*tan(splay) on its low side
    assert TOP_T - (BLIND * 1.0 + TENON_D / 2 * TS) >= 0.125, "mortise too deep for the top"
    # the diagonal flat at the sticks must be wider than the stick tenon, with a little wood each side
    assert (W_A * FLAT_K - ST_TEN_D) / 2 >= 0.03 and (W_C * FLAT_K - ST_TEN_D) / 2 >= 0.03
    # the tenon must fit the 7/8 stick with a shoulder, and the legs must be wider than the tenon
    assert (STICK - ST_TEN_D) / 2 >= 0.2 and LEG_FOOT - TENON_D >= -0.2

    # --- mass and balance --------------------------------------------------------
    m_top = area * TOP_T * CHERRY - 3 * math.pi * (TENON_D / 2) ** 2 * BLIND * CHERRY * 0   # mortises ignored
    m_leg = {l["n"]: OCT * (LEG_TOP ** 2 + LEG_TOP * LEG_FOOT + LEG_FOOT ** 2) / 3 * l["axis"] * CHERRY for l in LEGS}
    m_cross, m_stem = STICK ** 2 * CROSS_LEN * CHERRY, STICK ** 2 * STEM_LEN * CHERRY
    mids = {l["n"]: ((l["top"][0] + l["foot"][0]) / 2, (l["top"][1] + l["foot"][1]) / 2) for l in LEGS}
    cross_c = ((A_Z[0] + B_Z[0]) / 2, (A_Z[1] + B_Z[1]) / 2)
    stem_c = ((C_Z[0] + cross_c[0]) / 2, (C_Z[1] + cross_c[1]) / 2)
    parts = [(m_top, g)] + [(m_leg[n], mids[n]) for n in m_leg] + [(m_cross, cross_c), (m_stem, stem_c)]
    W = sum(m for m, _ in parts)
    com = (sum(m * p[0] for m, p in parts) / W, sum(m * p[1] for m, p in parts) / W)
    feet = [l["foot"] for l in LEGS]
    cx, cy = (sum(f[0] for f in feet) / 3, sum(f[1] for f in feet) / 3)

    def out(e, p):
        (x0, y0), (x1, y1) = e
        L = math.hypot(x1 - x0, y1 - y0)
        d = ((x1 - x0) * (p[1] - y0) - (y1 - y0) * (p[0] - x0)) / L
        ins = ((x1 - x0) * (cy - y0) - (y1 - y0) * (cx - x0)) / L
        return -d if ins > 0 else d

    edges = [(feet[i], feet[(i + 1) % 3]) for i in range(3)]
    n = (1 / R2, 1 / R2)
    probes = {"front edge, middle": (SIDE / 2 + n[0] * (BOW - 1), SIDE / 2 + n[1] * (BOW - 1)),
              "acute corner": (SIDE - 1 / TAN_HALF, 1.0),
              "right-angle corner": (1.0, 1.0)}
    tip = {}
    for name, p in probes.items():
        best = math.inf
        for e in edges:
            do = out(e, p)
            if do > 1e-9:
                dc = -out(e, com)
                best = min(best, W * dc / do if dc > 0 else 0.0)
        tip[name] = best
    fa = abs((feet[1][0] - feet[0][0]) * (feet[2][1] - feet[0][1]) - (feet[2][0] - feet[0][0]) * (feet[1][1] - feet[0][1])) / 2
    # tipping angle of the bare table about the nearest foot-triangle edge, CoM height ~ 0.56 of H (legs and top)
    zc = (m_top * (H - TOP_T / 2) + sum(m_leg.values()) * Z_UNDER / 2.3 + (m_cross + m_stem) * STICK_Z) / W
    margin = min(-out(e, com) for e in edges)
    tip_deg = math.degrees(math.atan(margin / zc))

    D = {"outline": outline, "bow_r": bow_r, "bow_c": bow_c, "area": area, "W": W, "com": com, "zc": zc,
         "tip": tip, "foot_area": fa, "margin": margin, "tip_deg": tip_deg}
    plan(os.path.join(OUT, "corner-table-plan.svg"), D)
    front(os.path.join(OUT, "corner-table-front.svg"), D)
    side(os.path.join(OUT, "corner-table-side.svg"), D)
    details(os.path.join(OUT, "corner-table-details.svg"), D)
    top_template(os.path.join(OUT, "corner-table-top.svg"), D)

    p = lambda k, v: print(f"{k:34s} {v}")
    print("--- numbers for the page ---")
    p("front chord", f"{math.dist((SIDE, 0), (0, SIDE)):.3f} in; bow {BOW}; arc radius {bow_r:.2f} in")
    p("top area", f"{area:.1f} in2; top blank bounding box", )
    xs = [uv(q) for q in outline]
    p("top bounding box (u x v)", f"{max(a for a, _ in xs) - min(a for a, _ in xs):.2f} x {max(b for _, b in xs):.2f} in")
    p("leg tops (x, y)", {l["n"]: tuple(round(c, 3) for c in l["top"]) for l in LEGS})
    p("leg feet (x, y)", {l["n"]: tuple(round(c, 3) for c in l["foot"]) for l in LEGS})
    p("foot shift (front legs)", f"{SHIFT:.3f} in")
    p("leg axis length A/B, C", f"{LA['axis']:.3f}, {LC['axis']:.3f} in")
    p("foot face from wall (min)", f"{foot_face:.3f} in (baseboard {BASEBOARD})")
    p("leg width at stick height A, C", f"{W_A:.3f}, {W_C:.3f}")
    p("flat distance from axis A, C", f"{D_A:.3f}, {D_C:.3f}")
    p("diagonal flat width at sticks A, C; top; foot", f"{W_A * FLAT_K:.3f}, {W_C * FLAT_K:.3f}; {LEG_TOP * FLAT_K:.3f}; {LEG_FOOT * FLAT_K:.3f}")
    p("flat lean on A and B", f"{FLAT_LEAN:.2f} deg")
    p("crossbar: cc, shoulder, long", f"{CROSS_CC:.3f}, {CROSS_SHOULDER:.3f}, {CROSS_LEN:.3f} in")
    p("stem: shoulder, long", f"{STEM_SHOULDER:.3f}, {STEM_LEN:.3f} in")
    p("stick centre height", f"{STICK_Z:.4f} in")
    p("feet span in u", f"{2 * abs(uv(A_FOOT)[0]):.2f} in; tops {2 * abs(uv(A_TOP)[0]):.2f} in")
    p("mass total / top / leg / sticks", f"{W:.2f} / {m_top:.2f} / {m_leg['A']:.2f}, {m_leg['C']:.2f} / {m_cross + m_stem:.2f} lb")
    p("CoM (x, y), height", f"({com[0]:.2f}, {com[1]:.2f}), {zc:.1f} in")
    p("foot triangle area", f"{fa:.0f} in2; CoM margin {margin:.2f} in; tips at {tip_deg:.1f} deg")
    for k, v in tip.items():
        p(f"tip load, {k}", "never" if math.isinf(v) else f"{v:.1f} lb")


# ---- drawing helpers ------------------------------------------------------------
EXTRA = """
<style>
  .wall{stroke:#9a9a9a;stroke-width:7;fill:none}
  .bb{stroke:#c0866b;stroke-width:1.2;stroke-dasharray:5 3;fill:none}
  .topf{fill:#f1dcb8;stroke:#4a3320;stroke-width:1.5;stroke-linejoin:round}
  .lt{fill:#7a4f2a;stroke:#2b1a0f;stroke-width:1}
  .lf{fill:#dcb988;stroke:#4a3320;stroke-width:1}
  .stk{fill:#e8c692;stroke:#4a3320;stroke-width:1.3}
  .stkh{fill:#e8c692;stroke:#4a3320;stroke-width:1.3;stroke-dasharray:4 2}
  .tip{fill:rgba(31,95,168,.06);stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:6 3}
  .com{stroke:#c0392b;stroke-width:2;fill:none}
  .lg{fill:#dcb988;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .arr{stroke:#4a3320;stroke-width:.8;fill:none}
  .cen{stroke:#7a6a5a;stroke-width:.8;stroke-dasharray:10 3 2 3;fill:none}
  .slab{fill:#f1dcb8;stroke:#4a3320;stroke-width:1.5}
  .flat{fill:#b98c5b;stroke:#4a3320;stroke-width:1}
  .hole{fill:#5a3b26;stroke:#2b1a0f;stroke-width:1}
  .endg{fill:#cfa06b;stroke:#4a3320;stroke-width:1.2}
  .lab{font:12px 'Helvetica Neue',Arial,sans-serif;fill:#1f3a5f}
  .sm{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#555}
  .hd{font:600 14px 'Helvetica Neue',Arial,sans-serif;fill:#222}
</style>
"""


class V:
    """Room-view mapping from plan inches to pixels (corner at the top, front at the bottom)."""

    def __init__(self, d, ox, oy, s):
        self.d, self.ox, self.oy, self.s = d, ox, oy, s

    def P(self, p):
        u, v = uv(p)
        return (self.ox + u * self.s, self.oy + v * self.s)

    def pts(self, ps):
        return " ".join(f"{self.P(p)[0]:.1f},{self.P(p)[1]:.1f}" for p in ps)


def dim_px(d, p1, p2, label, off=18, cls="lab", flip=False):
    """Dimension line between two pixel points, offset sideways by `off` px, label along it."""
    (x1, y1), (x2, y2) = p1, p2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    if flip:
        nx, ny = -nx, -ny
    a = (x1 + nx * off, y1 + ny * off)
    b = (x2 + nx * off, y2 + ny * off)
    for (px, py), (qx, qy) in (((x1, y1), a), ((x2, y2), b)):
        ex, ey = qx + nx * 3, qy + ny * 3
        d.add(f'<line class="ext" x1="{px + nx * 2:.1f}" y1="{py + ny * 2:.1f}" x2="{ex:.1f}" y2="{ey:.1f}"/>')
    d.add(f'<line class="dim" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    ang = math.degrees(math.atan2(uy, ux))
    if ang > 90:
        ang -= 180
    if ang < -90:
        ang += 180
    mx, my = (a[0] + b[0]) / 2 + nx * 8, (a[1] + b[1]) / 2 + ny * 8
    d.add(f'<text class="{cls}" transform="translate({mx:.1f},{my + 4:.1f}) rotate({ang:.1f})" text-anchor="middle">{label}</text>')


def txt(d, x, y, s, cls="sm", anchor="middle"):
    d.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>')


def arrow_label(d, p, q, label, anchor="start", cls="sm"):
    d.add(f'<line class="ext" x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}"/>')
    txt(d, q[0] + (4 if anchor == "start" else -4 if anchor == "end" else 0), q[1] + 4, label, cls, anchor)


# ---- plan -----------------------------------------------------------------------
def plan(path, D):
    s = 25.0
    d = Drawing(900, 640, 0, 0)
    v = V(d, 450, 70, s)
    txt(d, 20, 28, "Corner table, plan: looking down, corner at the top, front (bowed) at the bottom", "hd", "start")
    txt(d, 20, 46, f"Scale 1 square ≈ {frac(1)}: {s:.0f} px = 1 in. Dark octagons = leg tops at the underside of the top; light octagons = feet; blue dashed = the triangle the feet make.", "sm", "start")
    for end in ((SIDE + 5, 0), (0, SIDE + 5)):
        a, b = v.P((0, 0)), v.P(end)
        d.add(f'<line class="wall" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
    # baseboard line
    for (p, q) in (((0, BASEBOARD), (SIDE + 5, BASEBOARD)), ((BASEBOARD, 0), (BASEBOARD, SIDE + 5))):
        a, b = v.P(p), v.P(q)
        d.add(f'<line class="bb" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
    d.add(f'<polygon class="topf" points="{v.pts(D["outline"])}"/>')
    feet = [l["foot"] for l in LEGS]
    d.add(f'<polygon class="tip" points="{v.pts(feet)}"/>')
    # sticks (under the top): crossbar and stem, drawn as rectangles in plan
    def stick_rect(p0, p1, w):
        (x0, y0), (x1, y1) = p0, p1
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L * w / 2, (x1 - x0) / L * w / 2
        return [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
    ux = ((B_Z[0] - A_Z[0]) / CROSS_CC, (B_Z[1] - A_Z[1]) / CROSS_CC)
    ca = (A_Z[0] + ux[0] * D_A, A_Z[1] + ux[1] * D_A)
    cb = (B_Z[0] - ux[0] * D_A, B_Z[1] - ux[1] * D_A)
    cross = stick_rect((ca[0] - ux[0] * ST_TEN_L, ca[1] - ux[1] * ST_TEN_L), (cb[0] + ux[0] * ST_TEN_L, cb[1] + ux[1] * ST_TEN_L), STICK)
    bis = (1 / R2, 1 / R2)
    c0 = (C_Z[0] + bis[0] * D_C, C_Z[1] + bis[1] * D_C)
    c1 = (c0[0] + bis[0] * STEM_SHOULDER, c0[1] + bis[1] * STEM_SHOULDER)
    stem = stick_rect((c0[0] - bis[0] * ST_TEN_L, c0[1] - bis[1] * ST_TEN_L), c1, STICK)
    d.add(f'<polygon class="stkh" points="{v.pts(cross)}"/>')
    d.add(f'<polygon class="stkh" points="{v.pts(stem)}"/>')
    for l in LEGS:
        if l["top"] != l["foot"]:
            a, b = v.P(l["top"]), v.P(l["foot"])
            d.add(f'<line class="arr" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
        d.add(f'<polygon class="lf" points="{v.pts(octagon(l["foot"], LEG_FOOT))}"/>')
        d.add(f'<polygon class="lt" points="{v.pts(octagon(l["top"], LEG_TOP))}"/>')
        a = v.P(l["top"])
        d.add(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{TENON_D / 2 * s:.1f}" fill="none" stroke="#f1dcb8" stroke-width="1.2"/>')
        txt(d, a[0], a[1] + 4, l["n"], "sm")
    gx, gy = v.P(D["com"])
    d.add(f'<path class="com" d="M{gx - 6:.1f},{gy:.1f}h12M{gx:.1f},{gy - 6:.1f}v12"/>')
    txt(d, gx + 10, gy + 4, "CoM", "sm", "start")
    # dimensions
    fa, fb = v.P((SIDE, 0)), v.P((0, SIDE))
    dim_px(d, fa, fb, f"front chord {frac(math.dist((SIDE, 0), (0, SIDE)))}", off=78, flip=False)
    dim_px(d, v.P((0, 0)), v.P((SIDE, 0)), f"{frac(SIDE)} along the wall", off=22, flip=True)
    dim_px(d, v.P((0, 0)), v.P((0, SIDE)), f"{frac(SIDE)} along the wall", off=22, flip=False)
    # bow
    mid = v.P((SIDE / 2, SIDE / 2))
    m2 = v.P((SIDE / 2 + (BOW) / R2, SIDE / 2 + BOW / R2))
    d.add(f'<line class="dim" x1="{mid[0] + 40:.1f}" y1="{mid[1]:.1f}" x2="{mid[0] + 40:.1f}" y2="{m2[1]:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    txt(d, mid[0] + 48, (mid[1] + m2[1]) / 2 + 4, f"bow {frac(BOW)}", "lab", "start")
    # captions instead of leaders (the plan is busy enough)
    foot_face = min(min(l['foot'][0], l['foot'][1]) - LEG_FOOT / 2 for l in LEGS)
    cap = [f"Leg centres: C is {frac(M)} from each wall; A and B are {frac(M)} from their wall and {frac(M)} from the front chord (on the corner bisector).",
           f"A and B splay {SPLAY:g}° along their wall: each foot lands {frac(SHIFT)} further out than its top, so the feet span {frac(2 * abs(uv(A_FOOT)[0]))} across, the tops {frac(2 * abs(uv(A_TOP)[0]))}.",
           f"Dashed brown lines are the assumed {frac(BASEBOARD)} of baseboard and shoe; the nearest foot face is {frac(foot_face)} from the wall.",
           "Dashed rectangles are the T of sticks under the top: crossbar A–B and stem C to the crossbar's front face."]
    for i, line in enumerate(cap):
        txt(d, 450, 560 + 17 * i, line, "sm")
    d.save(path, "Corner table, plan", extra=EXTRA)


# ---- front elevation ----------------------------------------------------------------
def leg_quad(se, E, leg, z0, z1, k):
    """Polygon (px) of a leg between heights z0..z1, seen from the room, k = silhouette factor."""
    def at(z):
        p = pos_at(leg, z)
        return uv(p)[0], width_at(leg, z) * k / 2
    (u0, h0), (u1, h1) = at(z0), at(z1)
    a, b, c, e = E(u0 - h0, z0), E(u0 + h0, z0), E(u1 + h1, z1), E(u1 - h1, z1)
    return f"{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {e[0]:.1f},{e[1]:.1f}"


def front(path, D):
    se = 12.0
    d = Drawing(820, 560, 0, 0)
    ox, floor = 430, 520
    E = lambda u, z: (ox + u * se, floor - z * se)
    txt(d, 20, 28, "Corner table, front elevation (from the room, looking into the corner)", "hd", "start")
    txt(d, 20, 46, f"12 px = 1 in. The corner leg C is plumb; the front legs A and B splay {SPLAY:g}° outward in the plane of their wall.", "sm", "start")
    order = [LC, LA, LB]
    for l in order:
        if l["n"] == "C":
            d.add(f'<polygon class="lg" points="{leg_quad(se, E, l, 0, Z_UNDER, 1.0)}"/>')
            a, b = E(uv(pos_at(l, Z_UNDER))[0], Z_UNDER), E(uv(pos_at(l, 0))[0], 0)
            d.add(f'<line class="arr" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
    # stem is behind the crossbar: its end shows as the half-lap in the crossbar's face
    ua, ub = uv(A_Z)[0], uv(B_Z)[0]
    for l in (LA, LB):
        d.add(f'<polygon class="lg" points="{leg_quad(se, E, l, 0, Z_UNDER, 1.0)}"/>')
        a, b = E(uv(pos_at(l, Z_UNDER))[0], Z_UNDER), E(uv(pos_at(l, 0))[0], 0)
        d.add(f'<line class="arr" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
    # crossbar (in front of C, between A and B)
    p0, p1 = E(ua, STICK_TOP), E(ub, STICK_Z - STICK / 2)
    d.add(f'<rect class="stk" x="{p0[0]:.1f}" y="{p0[1]:.1f}" width="{p1[0] - p0[0]:.1f}" height="{STICK * se:.1f}"/>')
    # stem end lapped into the crossbar face, upper half
    sx, sy = E(-STICK / 2 * R2 / R2, STICK_TOP)
    d.add(f'<rect class="endg" x="{E(-STICK / 2, 0)[0]:.1f}" y="{sy:.1f}" width="{STICK * se:.1f}" height="{LAP * se:.1f}"/>')
    # top slab
    xs = [uv(q)[0] for q in D["outline"]]
    x0, x1 = E(min(xs), 0)[0], E(max(xs), 0)[0]
    d.add(f'<rect class="slab" x="{x0:.1f}" y="{E(0, H)[1]:.1f}" width="{x1 - x0:.1f}" height="{TOP_T * se:.1f}"/>')
    d.add(f'<line class="floor" x1="40" y1="{floor}" x2="800" y2="{floor}"/>')
    # dimensions
    dx = 52
    for z0, z1, lab in ((0, H, frac(H)), ):
        d.add(f'<line class="dim" x1="{dx}" y1="{E(0, z1)[1]:.1f}" x2="{dx}" y2="{E(0, z0)[1]:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        d.add(f'<text class="lab" transform="translate({dx - 6},{(E(0, z0)[1] + E(0, z1)[1]) / 2:.1f}) rotate(-90)" text-anchor="middle">{lab}</text>')
    dx2 = 82
    d.add(f'<line class="dim" x1="{dx2}" y1="{E(0, STICK_TOP)[1]:.1f}" x2="{dx2}" y2="{E(0, 0)[1]:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="lab" transform="translate({dx2 - 6},{(E(0, STICK_TOP)[1] + E(0, 0)[1]) / 2:.1f}) rotate(-90)" text-anchor="middle">sticks: top at {frac(STICK_TOP)}</text>')
    fa, fb = uv(A_FOOT)[0], uv(B_FOOT)[0]
    d.add(f'<line class="dim" x1="{E(fa, 0)[0]:.1f}" y1="{floor + 20}" x2="{E(fb, 0)[0]:.1f}" y2="{floor + 20}" marker-start="url(#a)" marker-end="url(#a)"/>')
    txt(d, ox, floor + 16, f"feet of A and B {frac(2 * abs(fa))} apart (across the front)", "lab")
    ta, tb = uv(A_TOP)[0], uv(B_TOP)[0]
    d.add(f'<line class="dim" x1="{E(ta, 0)[0]:.1f}" y1="{E(0, H + 1.6)[1]:.1f}" x2="{E(tb, 0)[0]:.1f}" y2="{E(0, H + 1.6)[1]:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    txt(d, ox, E(0, H + 1.6)[1] - 5, f"tops of A and B {frac(2 * abs(ta))} apart", "lab")
    arrow_label(d, E(ub + 1.2, 25), (E(ub + 6, 28)[0], E(ub + 6, 28)[1]), f"legs {frac(LEG_TOP)} across flats, straight, octagonal", "start")
    arrow_label(d, E(-0.1, STICK_TOP - LAP / 2), (E(-9, 8.6)[0], E(-9, 8.6)[1]), "stem half-lapped into the crossbar,", "end")
    txt(d, E(-9, 8.6)[0] - 4, E(-9, 8.6)[1] + 17, "its end showing flush in the front face", "sm", "end")
    arrow_label(d, E(xs and max(xs) - 0.2, H + 0.5), (E(max(xs) + 1.5, H + 3)[0], E(max(xs) + 1.5, H + 3)[1]), f"top {frac(TOP_T)} thick, front bowed {frac(BOW)}", "start")
    d.save(path, "Corner table, front elevation", extra=EXTRA)


# ---- side elevation (looking at the back wall) -------------------------------------------
def side(path, D):
    se = 12.0
    d = Drawing(820, 560, 0, 0)
    ox, floor = 700, 520
    E = lambda x, z: (ox - x * se, floor - z * se)          # looking toward the back wall: the other wall is on the right
    txt(d, 20, 28, "Corner table, side elevation (looking at the back wall; the other wall is at the right)", "hd", "start")
    txt(d, 20, 46, "12 px = 1 in. Leg B stands exactly behind leg C in this view. Only A leans here, so there is no compound angle.", "sm", "start")
    xs = [q[0] for q in D["outline"]]
    d.add(f'<line x1="{E(-0.0, 0)[0]:.1f}" y1="60" x2="{E(0, 0)[0]:.1f}" y2="{floor}" stroke="#9a9a9a" stroke-width="6"/>')
    for l in (LC, LA):
        a, b = pos_at(l, Z_UNDER)[0], pos_at(l, 0)[0]
        h0, h1 = LEG_TOP / 2, LEG_FOOT / 2
        pts = f"{E(a - h0, Z_UNDER)[0]:.1f},{E(0, Z_UNDER)[1]:.1f} {E(a + h0, Z_UNDER)[0]:.1f},{E(0, Z_UNDER)[1]:.1f} {E(b + h1, 0)[0]:.1f},{floor} {E(b - h1, 0)[0]:.1f},{floor}"
        d.add(f'<polygon class="lg" points="{pts}"/>')
    # sticks (crossbar spans A..B in x; stem from C towards the middle)
    xa, xb = A_Z[0], B_Z[0]
    p0 = E(xa + STICK / 2, STICK_TOP)
    d.add(f'<rect class="stk" x="{E(xa, 0)[0]:.1f}" y="{p0[1]:.1f}" width="{(xa - xb) * se:.1f}" height="{STICK * se:.1f}" opacity="0.9"/>')
    x_stem = (C_Z[0] + D_C / R2, cross_mid_x := (A_Z[0] + B_Z[0]) / 2 + STICK / 2 / R2)
    d.add(f'<rect class="stk" x="{E(x_stem[1], 0)[0]:.1f}" y="{p0[1]:.1f}" width="{(x_stem[1] - x_stem[0]) * se:.1f}" height="{STICK * se:.1f}" opacity="0.9"/>')
    sl_x0, sl_x1 = E(max(xs), 0)[0], E(0, 0)[0]
    d.add(f'<rect class="slab" x="{sl_x0:.1f}" y="{E(0, H)[1]:.1f}" width="{sl_x1 - sl_x0:.1f}" height="{TOP_T * se:.1f}"/>')
    d.add(f'<line class="floor" x1="40" y1="{floor}" x2="810" y2="{floor}"/>')
    # splay angle marker
    ta = E(A_TOP[0], Z_UNDER)
    fb = E(A_FOOT[0], 0)
    d.add(f'<line class="cen" x1="{ta[0]:.1f}" y1="{ta[1]:.1f}" x2="{ta[0]:.1f}" y2="{floor}"/>')
    d.add(f'<line class="dim" x1="{ta[0]:.1f}" y1="{floor + 18}" x2="{fb[0]:.1f}" y2="{floor + 18}" marker-start="url(#a)" marker-end="url(#a)"/>')
    txt(d, (ta[0] + fb[0]) / 2, floor + 36, f"foot {frac(SHIFT)} out ({SPLAY:g}°)", "lab")
    arrow_label(d, (ta[0], E(0, 22)[1]), (ta[0] - 60, E(0, 22)[1] - 10), f"{SPLAY:g}° from plumb, in the wall's plane", "end")
    arrow_label(d, (E(1.75, 0)[0], E(0, 20)[1]), (E(1.75, 0)[0] + 30, E(0, 20)[1] + 18), "C and B plumb", "start")
    dx = 52
    d.add(f'<line class="dim" x1="{dx}" y1="{E(0, H)[1]:.1f}" x2="{dx}" y2="{floor}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="lab" transform="translate({dx - 6},{(E(0, H)[1] + floor) / 2:.1f}) rotate(-90)" text-anchor="middle">{frac(H)}</text>')
    d.save(path, "Corner table, side elevation", extra=EXTRA)


# ---- details ---------------------------------------------------------------------------
def details(path, D):
    d = Drawing(1000, 820, 0, 0)
    txt(d, 20, 28, "Corner table: leg, stick joints and the tee half-lap", "hd", "start")
    # (a) leg A/B along its own axis, 8 px/in
    s = 8.0
    cx, top = 130, 130
    L = LA["axis"]
    t = math.radians(SPLAY)
    y = lambda dz: top + dz * s
    hw0, hw1 = LEG_TOP / 2, LEG_FOOT / 2
    drop = lambda x: math.tan(t) * (x - cx) / s            # inches the end plane drops going right
    pts = [(cx - hw0 * s, y(-drop(cx - hw0 * s) * -1 + 0)), (cx + hw0 * s, y(drop(cx + hw0 * s))),
           (cx + hw1 * s, y(L + drop(cx + hw1 * s))), (cx - hw1 * s, y(L + drop(cx - hw1 * s)))]
    # the shoulder and foot planes are parallel: both drop to the right by SPLAY degrees
    pts[0] = (cx - hw0 * s, y(drop(cx - hw0 * s)))
    d.add('<polygon class="lg" points="' + " ".join(f"{a_:.1f},{b_:.1f}" for a_, b_ in pts) + '"/>')
    d.add(f'<line class="cen" x1="{cx}" y1="{y(-TENON_L) - 14:.1f}" x2="{cx}" y2="{y(L) + 14:.1f}"/>')
    d.add(f'<rect class="endg" x="{cx - TENON_D / 2 * s:.1f}" y="{y(-TENON_L):.1f}" width="{TENON_D * s:.1f}" height="{TENON_L * s:.1f}"/>')
    zs = (Z_UNDER - STICK_Z) / CS
    d.add(f'<circle class="hole" cx="{cx}" cy="{y(zs):.1f}" r="{ST_TEN_D / 2 * s:.1f}"/>')
    lx = cx + 60
    arrow_label(d, (cx + 8, y(zs)), (lx, y(zs)), f"⅜″ mortise, {frac(ST_TEN_L)} deep, centred {frac(STICK_Z)} above the floor", "start")
    arrow_label(d, (cx + 8, y(zs) - 40), (lx, y(zs) - 60), f"the diagonal flats run the full length, {frac(LEG_TOP * FLAT_K)} wide", "start")
    arrow_label(d, (cx + 6, y(-TENON_L / 2)), (lx, y(-TENON_L / 2) - 4), f"round tenon {frac(TENON_D)} dia × {frac(TENON_L)}, from a {frac(TENON_D)} octagon", "start")
    arrow_label(d, (cx + hw0 * s - 2, y(drop(cx + hw0 * s)) + 1), (lx, y(0) + 30), f"shoulder cut {SPLAY:g}° off square; the foot is cut the same, parallel", "start")
    txt(d, lx, y(L * 0.8), f"leg A or B, seen from the wall: {frac(LEG_TOP)} across flats, straight (no taper),", "sm", "start")
    txt(d, lx, y(L * 0.8) + 15, f"an octagon; {frac(L)} shoulder to foot along the axis.", "sm", "start")
    txt(d, lx, y(L * 0.8) + 30, f"Leg C is the same, but plumb: axis {frac(LC['axis'])}, both ends square.", "sm", "start")
    d.add(f'<line class="dim" x1="{cx - 50}" y1="{y(0):.1f}" x2="{cx - 50}" y2="{y(L):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="lab" transform="translate({cx - 56},{y(L / 2):.1f}) rotate(-90)" text-anchor="middle">{frac(L)}</text>')
    # (b) section through the leg at the stick, 90 px = 1 in
    s2 = 90.0
    bx, by = 700, 200
    w = W_A
    h = w / 2
    ff = w * FLAT_K
    octp = [(h / math.cos(math.radians(22.5)) * math.cos(math.radians(22.5 + 45 * k)), h / math.cos(math.radians(22.5)) * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    txt(d, 560, 82, f"Section at the stick mortise, leg A, 90 px = 1 in", "hd", "start")
    d.add('<polygon class="endg" points="' + " ".join(f"{bx + a_ * s2:.1f},{by + b_ * s2:.1f}" for a_, b_ in octp) + '"/>')
    fx = fy = h / R2
    d.add(f'<circle class="hole" cx="{bx + fx * s2:.1f}" cy="{by + fy * s2:.1f}" r="{ST_TEN_D / 2 * s2:.1f}"/>')
    d.add(f'<line class="cen" x1="{bx + (fx - 0.5) * s2:.1f}" y1="{by + (fy - 0.5) * s2:.1f}" x2="{bx + (fx + 0.5) * s2:.1f}" y2="{by + (fy + 0.5) * s2:.1f}"/>')
    arrow_label(d, (bx + fx * s2 + 20, by + fy * s2 + 20), (bx + fx * s2 - 10, by + fy * s2 + 56), f"diagonal flat {frac(ff)} wide, facing the others", "start")
    arrow_label(d, (bx + fx * s2 + 14, by + fy * s2 - 14), (bx + 110, by + 10), f"⅜″ hole: {(ff - ST_TEN_D) / 2:.2f}″ of flat each side", "start")
    arrow_label(d, (bx - h * s2 + 6, by - h * s2 + 20), (bx - 150, by - h * s2 + 20), f"{w:.2f}″ across flats here", "end")
    txt(d, 560, by + 120, f"Flat leans {FLAT_LEAN:.1f}° off vertical on A and B (the 5° splay seen across a 45° face),", "sm", "start")
    txt(d, 560, by + 135, f"so bevel each stick shoulder {FLAT_LEAN:.1f}° or plane it to fit; C's flat is plumb.", "sm", "start")
    # (c) the T half-lap: plan and end view, 18 px/in
    s3 = 18.0
    qx, qy = 560, 480
    txt(d, 20, 440, f"Tee half-lap, seen from above ({s3:.0f} px = 1 in)", "hd", "start")
    cw = STICK * s3
    d.add(f'<rect class="stk" x="{qx - 190}" y="{qy}" width="380" height="{cw:.1f}"/>')
    d.add(f'<rect class="endg" x="{qx - cw / 2:.1f}" y="{qy - 70}" width="{cw:.1f}" height="{70 + cw:.1f}"/>')
    d.add(f'<line class="cen" x1="{qx}" y1="{qy - 80}" x2="{qx}" y2="{qy + cw + 14:.1f}"/>')
    txt(d, qx, qy - 86, "stem, from corner leg C", "sm")
    txt(d, qx - 195, qy + cw / 2 + 4, "to A", "sm", "end")
    txt(d, qx + 195, qy + cw / 2 + 4, "to B", "sm", "start")
    # elevation of the lap, exploded
    ex, ey = 200, 470
    sc = 36.0
    tw = STICK * sc
    d.add(f'<rect class="stk" x="{ex - 130}" y="{ey}" width="260" height="{tw:.1f}"/>')
    d.add(f'<rect class="endg" x="{ex - 130 + 130 - tw / 2:.1f}" y="{ey}" width="{tw:.1f}" height="{tw / 2:.1f}" fill="#fff"/>')
    txt(d, 20, 458, "Crossbar, side view, 36 px = 1 in: notch the top, half the depth, one stick wide, centred", "sm", "start")
    d.add(f'<rect class="stk" x="{ex - 130}" y="{ey + 90}" width="{130 - tw / 2 + 0:.1f}" height="{tw:.1f}" opacity="0"/>')
    sx0, sy0 = ex - tw / 2, ey + 120
    d.add(f'<path d="M{sx0:.1f},{sy0:.1f}h{tw:.1f}v{tw:.1f}h{-tw:.1f}z" fill="#e8c692" stroke="#4a3320" stroke-width="1.3"/>')
    d.add(f'<rect x="{sx0:.1f}" y="{sy0 + tw / 2:.1f}" width="{tw:.1f}" height="{tw / 2:.1f}" fill="#fff" stroke="#4a3320" stroke-width="1.3"/>')
    txt(d, 20, ey + 112, "Stem, end view: notch the underside, same depth, so the two lap with their tops flush", "sm", "start")
    cap_y = 640
    for i, line in enumerate([
        f"Lap depth {frac(LAP)} (half of the {frac(STICK)} stick) in each; the stem's end is flush with the crossbar's front face, so its end grain shows as a small square in the front.",
        "Glue the lap; hold it with a #6 screw from below or a ⅛″ cherry pin while the glue sets. Cut the lap before the tenons and fit the stem last.",
        f"Cut the sticks to the assembled legs: the numbers (crossbar {frac(CROSS_LEN)}, stem {frac(STEM_LEN)} with tenons) are for the drawing, the legs decide the fit."]):
        txt(d, 20, cap_y + 18 * i, line, "sm", "start")
    d.save(path, "Corner table, details", extra=EXTRA)


# ---- top template, 1:1 printable -----------------------------------------------------------
def top_template(path, D):
    s = 24.0
    xs = [uv(q) for q in D["outline"]]
    umin, umax = min(a for a, _ in xs), max(a for a, _ in xs)
    vmax = max(b for _, b in xs)
    w = (umax - umin) * s + 60
    h = vmax * s + 150
    d = Drawing(math.ceil(w), math.ceil(h), 0, 0)
    ox, oy = 30 - umin * s, 40
    P = lambda p: (ox + uv(p)[0] * s, oy + uv(p)[1] * s)
    pts = " ".join(f"{P(p)[0]:.1f},{P(p)[1]:.1f}" for p in D["outline"])
    d.add(f'<polygon class="topf" points="{pts}"/>')
    for i in range(0, int(vmax) + 2):
        d.add(f'<line class="ext" x1="{30}" y1="{oy + i * s:.1f}" x2="{w - 30:.1f}" y2="{oy + i * s:.1f}"/>')
    for i in range(int(math.floor(umin)), int(math.ceil(umax)) + 1):
        d.add(f'<line class="ext" x1="{ox + i * s:.1f}" y1="{oy}" x2="{ox + i * s:.1f}" y2="{oy + vmax * s:.1f}"/>')
    for l in LEGS:
        a = P(l["top"])
        d.add(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{TENON_D / 2 * s:.1f}" fill="#fff" stroke="#222" stroke-width="1.2"/>')
        d.add(f'<path d="M{a[0] - 8:.1f},{a[1]:.1f}h16M{a[0]:.1f},{a[1] - 8:.1f}v16" stroke="#c0392b" stroke-width="1.2"/>')
        txt(d, a[0], a[1] + TENON_D / 2 * s + 14, f"{l['n']}", "sm")
    txt(d, w / 2, 24, "Top, 1:1: 1 square = 1 in, corner at the top, grain across the page", "hd")
    txt(d, w / 2, h - 70, f"Round mortises: {frac(TENON_D)} dia × {frac(BLIND)} deep, centres {frac(M)} from the walls.", "sm")
    txt(d, w / 2, h - 54, f"A and B lean {SPLAY:g}°: the blind end of the hole is toward the corner.", "sm")
    txt(d, w / 2, h - 38, f"Bow: an arc of radius {frac(D['bow_r'])} through both front corners, {frac(BOW)} out at the middle.", "sm")
    txt(d, w / 2, h - 22, f"Print at 100% with print_tiles.py --ppi {s:g} --crop 0,0,{math.ceil(w)},{math.ceil(vmax * s + 60)}.", "sm")
    d.save(path, "Corner table, top template", extra=EXTRA)


if __name__ == "__main__":
    main()
