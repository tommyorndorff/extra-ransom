#!/usr/bin/env python3
"""Drawings for the steam-bent teardrop landing net with a curved handle
(src/content/docs/docs/rods-and-fishing/making/accessories/teardrop-net.md).

Usage: python3 tools/woodworking/teardrop_net_drawings.py
Writes public/static/woodworking/teardrop-net-{overview,form,details,form-template,handle-template}.svg
and prints the numbers the page quotes.

Plan view (the hoop's plane): x across, y along the net, the head arc's centre at the origin and
the far end at +y. The hoop is one strip, every curve convex except a short reverse curve each side
of the throat:
  head arc     radius R1 (centreline), over the far end, down to angle PHI0 each side
  side arcs    radius R2 = R2_K * R1, tangent to the head arc, until the sides converge at ALPHA
  throat curve radius R3 (reverse), turning the sides from ALPHA to BETA
  legs         straight at half-angle BETA, glued either side of the handle's wedge-shaped core
R1 is solved from the bag's rim and ALPHA from the core's width at the shoulder.

The handle is one piece: the wedge between the legs (the head), then a grip that curves SWEEP in the
hoop's own plane over its first CURVE_L and runs straight to the butt.

The strip's section (T x D), groove and holes are the tamo's (tamo_net_drawings.py), so the tamo's
printed drill guide and groove scraper fit this hoop too. The main() asserts check that.

For the 1:1 paper templates:
  python3 tools/woodworking/print_tiles.py public/static/woodworking/teardrop-net-form-template.svg --ppi 40 --grid
  python3 tools/woodworking/print_tiles.py public/static/woodworking/teardrop-net-handle-template.svg --ppi 40 --grid
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
import tamo_net_drawings as tamo
from tamo_net_drawings import frac, pchip, section, girth, area, poly, polyline

OUT = tamo.OUT
EXTRA = tamo.EXTRA + '<style>.trim{stroke:#d9b55a;stroke-width:1.6}</style>'

# -- the bag ------------------------------------------------------------------------------------
BAG_RIM = 39.0            # Fishpond 12.5 in replacement bag: one retailer listing (est.); measure it
BAG_DEPTH = 9.0           # FishUSA's sizing table (stated)

# -- strip: the tamo's section, so its jigs fit ---------------------------------------------------
T, D = tamo.T, tamo.D
GROOVE_W, GROOVE_D, HOLE_D = tamo.GROOVE_W, tamo.GROOVE_D, tamo.HOLE_D

# -- hoop shape (chosen) ----------------------------------------------------------------------------
R2_K = 2.2                # side arcs' radius over the head arc's: sets how pointed the teardrop is
PHI0 = 0.0                # degrees: the side arcs take over at the head's widest point
R3 = 5.5                  # throat reverse curve, centreline
BETA = 12.0               # degrees: the legs' half-angle along the handle's head
LEG = 3.0                 # legs along the head, throat to shoulder, measured along each leg
C_S = 0.625               # core width at the shoulder, between the legs' inside faces
END_ALLOW = 0.5
HOLE_PITCH, HOLE_END = 1.0, 0.375

# -- handle (chosen) ----------------------------------------------------------------------------------
GRIP_L = 6.0              # shoulder to butt along the centreline
CURVE_L = 3.0             # the grip's curve, from the shoulder
SWEEP = 20.0              # degrees, in the hoop's plane (read off the photo as roughly 20 to 25, est.)
WRAP_BAND = (2.5, 5.3)    # optional thread-wrap accent band on the grip, s from the shoulder
BUTT_PIN = 1 / 8          # brass pin in the butt for a lanyard or a magnetic release
BLANK = (1.0, 4.0, 10.0)  # handle blank: thickness (depth), width (plan), length
WOOD_HANDLE = 0.56        # cherry, g/cm3 (est.)

BASE = (14.0, 22.0)
CAUL_W = 1.25
KEEPER_GAP = 0.375
KEEPER_AT = [0.22, 0.45, 0.68]   # keepers as fractions of the way from the tip to the throat curve

B = math.radians(BETA)


def build(r1, alpha):
    """Forward construction of the right half. Returns the key points and lengths."""
    p0a = math.radians(PHI0)
    r2 = R2_K * r1
    c2 = ((r1 - r2) * math.cos(p0a), (r1 - r2) * math.sin(p0a))
    p1 = (c2[0] + r2 * math.cos(alpha), c2[1] - r2 * math.sin(alpha))
    c3 = (p1[0] + R3 * math.cos(alpha), p1[1] - R3 * math.sin(alpha))
    p2 = (c3[0] - R3 * math.cos(B), c3[1] + R3 * math.sin(B))
    x_in = p2[0] - T / 2 / math.cos(B)                 # inside face of the leg, level with the throat
    c_t = 2 * x_in
    c_s = 2 * (x_in - LEG * math.sin(B))
    arc_head = (math.pi / 2 - p0a)
    arc_side = p0a + alpha
    arc_rev = alpha - B
    inside = 2 * ((r1 - T / 2) * arc_head + (r2 - T / 2) * arc_side + (R3 + T / 2) * arc_rev) + c_t
    centre = 2 * (r1 * arc_head + r2 * arc_side + R3 * arc_rev)
    return dict(r1=r1, r2=r2, alpha=alpha, c2=c2, p1=p1, c3=c3, p2=p2, c_t=c_t, c_s=c_s,
                inside=inside, centre=centre, arc_head=arc_head, arc_side=arc_side, arc_rev=arc_rev)


def solve_alpha(r1):
    lo, hi = B + math.radians(1), math.radians(80)
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if build(r1, mid)["c_s"] > C_S else (lo, mid)
    return (lo + hi) / 2


def solve():
    lo, hi = 2.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if build(mid, solve_alpha(mid))["inside"] < BAG_RIM else (lo, mid)
    r1 = round((lo + hi) / 2 * 16) / 16
    return build(r1, solve_alpha(r1))


G = solve()
R1, R2, ALPHA = G["r1"], G["r2"], G["alpha"]
C2, P1, C3, P2 = G["c2"], G["p1"], G["c3"], G["p2"]
C_T = G["c_t"]
LEG_DIR = (-math.sin(B), -math.cos(B))               # down the right leg
OUT_N = (math.cos(B), -math.sin(B))                  # out of the hoop, on the right leg
Y_THROAT = P2[1]
Y_SHOULDER = P2[1] - LEG * math.cos(B)
Y_END = P2[1] - (LEG + END_ALLOW) * math.cos(B)
A_W = C_S + 2 * T / math.cos(B)                      # handle width at the shoulder = outside of the legs
L_HALF = R1 * G["arc_head"] + R2 * G["arc_side"] + R3 * G["arc_rev"]
STRIP_L = 2 * (L_HALF + LEG + END_ALLOW)
N_HALF = round((L_HALF - HOLE_END) / HOLE_PITCH + 0.5)
PITCH = (L_HALF - HOLE_END) / (N_HALF - 0.5)

STATIONS = [("A", 0.0, A_W, D),
            ("B", 1.25, 1.06, 0.80),
            ("C", 3.0, 1.12, 0.92),
            ("D", 5.2, 1.02, 0.86),
            ("E", GRIP_L, 1.16, 0.95)]
_S = [st[1] for st in STATIONS]
WIDTH = pchip(_S, [st[2] for st in STATIONS])
DEPTH = pchip(_S, [st[3] for st in STATIONS])
PINS = (0.75, 2.25)       # two 1/8 in dowels through leg, core, leg: distance above the shoulder
PIN_D = 1 / 8


# -- strip ------------------------------------------------------------------------------------------
def strip_path(n=90, y_end=None):
    """Centreline from the left leg's end round the far end to the right leg's end:
    (x, y, nx, ny, s), (nx, ny) out of the hoop, s from the tip (negative on the left)."""
    leg_len = LEG + END_ALLOW if y_end is None else (P2[1] - y_end) / math.cos(B)
    right = []
    p0a = math.radians(PHI0)
    for i in range(n + 1):
        a = math.pi / 2 - (math.pi / 2 - p0a) * i / n
        right.append((R1 * math.cos(a), R1 * math.sin(a), math.cos(a), math.sin(a)))
    for i in range(1, n + 1):
        a = p0a - (p0a + ALPHA) * i / n
        right.append((C2[0] + R2 * math.cos(a), C2[1] + R2 * math.sin(a), math.cos(a), math.sin(a)))
    m = 24
    for i in range(1, m + 1):
        th = (math.pi - ALPHA) + (ALPHA - B) * i / m
        right.append((C3[0] + R3 * math.cos(th), C3[1] + R3 * math.sin(th), -math.cos(th), -math.sin(th)))
    for i in range(1, 13):
        k = leg_len * i / 12
        right.append((P2[0] + LEG_DIR[0] * k, P2[1] + LEG_DIR[1] * k, *OUT_N))
    left = [(-x, y, -nx, ny) for x, y, nx, ny in reversed(right[1:])]
    path = left + right
    out, s = [], 0.0
    for i, p in enumerate(path):
        if i:
            s += math.dist(p[:2], path[i - 1][:2])
        out.append((*p, s))
    tip = next(q[4] for q in out if abs(q[0]) < 1e-9 and q[1] > 0)
    return [(x, y, nx, ny, s - tip) for x, y, nx, ny, s in out]


offset, strip_outline, flip = tamo.offset, tamo.strip_outline, tamo.flip


def holes(path):
    out = []
    for k in range(N_HALF):
        for sgn in (-1, 1):
            st = sgn * (k + 0.5) * PITCH
            out.append(min(path, key=lambda q: abs(q[4] - st))[:4])
    return out


def form_outline(path):
    return offset([q for q in path if q[1] >= Y_THROAT - 1e-9], -T / 2)


def core_top(n=16):
    """The core's top edge across the throat: a shallow concave arc between the legs' inside faces."""
    x = C_T / 2
    sag = C_T * 0.12
    r = (x * x + sag * sag) / (2 * sag)
    cy = Y_THROAT - sag + r
    a0 = math.atan2(Y_THROAT - cy, -x)
    a1 = math.atan2(Y_THROAT - cy, x)
    return [(r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n))
            for i in range(n + 1)]


def wedge_spacer():
    """The hardwood spacer between the legs on the form: the core's wedge, run on past the leg ends."""
    k = LEG + END_ALLOW + 0.25
    xi = C_T / 2
    return [(-xi, Y_THROAT), (xi, Y_THROAT),
            (xi - k * math.sin(B), Y_THROAT - k * math.cos(B)), (-xi + k * math.sin(B), Y_THROAT - k * math.cos(B))]


def caul(side=1):
    """Hugs the outside face down the leg and round the throat curve, up to the side arc."""
    xo = lambda p: (p[0] + OUT_N[0] * T / 2, p[1] + OUT_N[1] * T / 2)
    k = LEG + END_ALLOW + 0.5
    bot = xo((P2[0] + LEG_DIR[0] * k, P2[1] + LEG_DIR[1] * k))
    pts = [bot, xo(P2)]
    m = 16
    ro = R3 - T / 2
    for i in range(1, m + 1):
        th = (math.pi - B) - (ALPHA - B) * i / m
        pts.append((C3[0] + ro * math.cos(th), C3[1] + ro * math.sin(th)))
    xc = max(p[0] for p in pts) + CAUL_W
    pts += [(xc, pts[-1][1]), (xc, bot[1])]
    return [(side * x, y) for x, y in pts]


def keepers(path):
    """(polygon, wedge polygon) pairs: keepers outside the head and sides, mirrored."""
    out = []
    for f in KEEPER_AT:
        st = f * (R1 * G["arc_head"] + R2 * G["arc_side"])
        for sgn in (-1, 1):
            x, y, nx, ny, _ = min(path, key=lambda q: abs(q[4] - sgn * st))
            tx, ty = -ny, nx
            r0 = T / 2 + KEEPER_GAP
            ox, oy = x + nx * r0, y + ny * r0
            w, h = 1.25, 0.75
            kp = [(ox - tx * w / 2, oy - ty * w / 2), (ox + tx * w / 2, oy + ty * w / 2),
                  (ox + tx * w / 2 + nx * h, oy + ty * w / 2 + ny * h), (ox - tx * w / 2 + nx * h, oy - ty * w / 2 + ny * h)]
            ix, iy = x + nx * (T / 2 + 0.03), y + ny * (T / 2 + 0.03)
            wd = [(ix - tx * 0.55, iy - ty * 0.55), (ox - tx * 0.55, oy - ty * 0.55), (ox + tx * 0.55, oy + ty * 0.55),
                  (ix + tx * 0.06, iy + ty * 0.06)]
            out.append((kp, wd))
    return out


def tip_block():
    y0 = R1 + T / 2 + KEEPER_GAP
    return [(-0.75, y0), (0.75, y0), (0.75, y0 + 0.75), (-0.75, y0 + 0.75)]


# -- handle -------------------------------------------------------------------------------------------
RC_GRIP = CURVE_L / math.radians(SWEEP)


def centre(s):
    """Grip centreline in the hoop's plane, s from the shoulder: (x, y, phi); phi is its turn."""
    if s <= 0:
        return 0.0, Y_SHOULDER - s, 0.0
    sw = math.radians(SWEEP)
    if s <= CURVE_L:
        p = s / RC_GRIP
        u, v = RC_GRIP * math.sin(p), RC_GRIP * (1 - math.cos(p))
    else:
        p = sw
        u = RC_GRIP * math.sin(sw) + (s - CURVE_L) * math.cos(sw)
        v = RC_GRIP * (1 - math.cos(sw)) + (s - CURVE_L) * math.sin(sw)
    return v, Y_SHOULDER - u, p


def handle_plan():
    """The whole handle in plan (x, y): core wedge between the legs, shoulders, curved grip."""
    n = 60
    ss = sorted(set([GRIP_L * i / n for i in range(n + 1)] + [CURVE_L]))
    right, left = [], []
    for s in ss:
        x, y, p = centre(s)
        h = WIDTH(s) / 2
        nx, ny = math.cos(p), math.sin(p)          # across the grip, to its right
        right.append((x + nx * h, y + ny * h))
        left.append((x - nx * h, y - ny * h))
    xs = C_S / 2
    top = core_top()
    return ([(-xs, Y_SHOULDER), (-C_T / 2, Y_THROAT)] + top[1:-1] + [(C_T / 2, Y_THROAT), (xs, Y_SHOULDER)]
            + right + list(reversed(left)))


def side_profile():
    """Depth along the handle, straightened: (along, z) with along from the throat."""
    top, bot = [], []
    n = 60
    for i in range(n + 1):
        a = -LEG + (LEG + GRIP_L) * i / n
        dd = D if a <= 0 else DEPTH(a)
        top.append((a, dd / 2))
        bot.append((a, -dd / 2))
    return top + list(reversed(bot))


def volumes():
    hoop = (G["centre"] + 2 * LEG) * T * D
    core = (C_T + C_S) / 2 * LEG * D
    n = 200
    grip = sum(area(section(WIDTH(GRIP_L * (i + 0.5) / n), DEPTH(GRIP_L * (i + 0.5) / n), 64)) * GRIP_L / n
               for i in range(n))
    return hoop, core + grip


# -- drawings -------------------------------------------------------------------------------------------
def wraps(d):
    """Two thread wraps over the head, square to the axis, covering legs and core."""
    for a0, a1 in ((0.3, 1.1), (LEG - 1.0, LEG - 0.15)):
        y0, y1 = Y_THROAT - a0 * math.cos(B), Y_THROAT - a1 * math.cos(B)
        x0 = C_T / 2 + T / math.cos(B) - a0 * math.sin(B)
        x1 = C_T / 2 + T / math.cos(B) - a1 * math.sin(B)
        d.poly([(-x0, -y0), (x0, -y0), (x1, -y1), (-x1, -y1)], "wrap")


def band(d):
    n = 20
    a, b = WRAP_BAND
    ss = [a + (b - a) * i / n for i in range(n + 1)]
    r, l = [], []
    for s in ss:
        x, y, p = centre(s)
        h = WIDTH(s) / 2
        r.append((x + math.cos(p) * h, y + math.sin(p) * h))
        l.append((x - math.cos(p) * h, y - math.sin(p) * h))
    d.poly(flip(r + list(reversed(l))), "wrap")
    for k in range(1, 6):
        s = a + (b - a) * k / 6
        x, y, p = centre(s)
        h = WIDTH(s) / 2
        d.line(x + math.cos(p) * h, -(y + math.sin(p) * h), x - math.cos(p) * h, -(y - math.sin(p) * h), "trim")


def overview(path):
    s = 22
    tip = R1 + T / 2
    xb, yb, _ = centre(GRIP_L)
    H = (tip - yb + 0.8) * s
    d = Drawing(1000, int(90 + H + 60), 0, 0, s=s)
    d.ox, d.oy = 120 + (R1 * 1.05) * s, 80 + tip * s
    d.text(30, 30, "Finished net: plan (in the hoop's plane) and side view", "h", "start")
    p = strip_path(y_end=Y_SHOULDER)
    d.poly(flip(handle_plan()), "oakd")
    d.poly(flip(strip_outline(p)), "oak")
    wraps(d)
    band(d)
    for x, y, nx, ny in holes(p):
        d.add(f'<circle class="hole" cx="{d.x(x):.1f}" cy="{d.y(-y):.1f}" r="1.6"/>')
    d.add(f'<circle class="hole" cx="{d.x(0):.1f}" cy="{d.y(-(Y_THROAT - 0.22)):.1f}" r="1.6"/>')
    x_out = max(q[0] + q[2] * T / 2 for q in p)
    lx = d.x(-x_out) - 14
    d.dim_v(-tip, -Y_THROAT, lx, f"inside {frac(R1 - T / 2 - Y_THROAT)} to the throat", d.x(-1))
    d.dim_v(-Y_THROAT, -yb, lx, f"{frac(Y_THROAT - yb)}", d.x(-1))
    d.dim_h(-x_out + T, x_out - T, d.y(-C2[1]) + 4, f"{frac(2 * (x_out - T))} inside", None, below=True)
    d.dim_h(-x_out, x_out, d.y(-tip) - 12, f"{frac(2 * x_out)} outside")
    rx = d.x(x_out) + 30
    d.leader(d.x(R1 * 0.7), d.y(-R1 * 0.7), rx, d.y(-R1 * 0.75), f"strip {frac(T)} × {frac(D)}, {2 * N_HALF} holes", "start")
    d.leader(d.x(P1[0]), d.y(-P1[1]), rx, d.y(-P1[1]) + 10, f"throat: reverse curve R {frac(R3)}", "start")
    d.leader(d.x(C_T / 2 + T), d.y(-(Y_THROAT - 0.7)), rx, d.y(-(Y_THROAT - 0.7)) + 16,
             "cherry head: legs glued to its sides, two wraps", "start")
    xc, yc, _ = centre((WRAP_BAND[0] + WRAP_BAND[1]) / 2)
    d.leader(d.x(xc + 0.5), d.y(-yc), rx, d.y(-yc), "optional thread-wrap band", "start")
    xm, ym, _ = centre(1.5)
    d.leader(d.x(xm + 0.55), d.y(-ym), rx, d.y(-ym) - 20, f"grip curves {SWEEP:g}° in the hoop's plane", "start")
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-tip - 0.4):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-yb + 0.6):.1f}"/>')
    # side view: the hoop edge-on and the handle's depth, straightened
    ox = d.x(0) + 560
    sv = Drawing(0, 0, ox, d.oy, s=s)
    sv.p = d.p
    sv.text(ox - 70, 52, "Side view, bag to the right", "h", "start")
    sv.rect(-D / 2, -tip, D / 2, -Y_THROAT, "oak")
    sv.poly([(-z, -(Y_THROAT - a)) for a, z in side_profile()], "oakd")
    x0 = D / 2
    sv.add('<path class="bag" d="M{:.1f},{:.1f} C{:.1f},{:.1f} {:.1f},{:.1f} {:.1f},{:.1f}"/>'.format(
        sv.x(x0), sv.y(-tip + 0.3), sv.x(x0 + BAG_DEPTH * 1.2), sv.y(-tip + 1.5),
        sv.x(x0 + BAG_DEPTH * 0.9), sv.y(-Y_THROAT - 1.0), sv.x(x0), sv.y(-Y_THROAT - 0.2)))
    sv.text(sv.x(x0 + BAG_DEPTH * 0.45), sv.y(-(tip + Y_THROAT) / 2), f"bag about {frac(BAG_DEPTH)} deep", "n", "middle")
    sv.leader(sv.x(-D / 2), sv.y(-tip * 0.3), sv.x(-D / 2) - 26, sv.y(-tip * 0.3), f"hoop {frac(D)} deep", "end")
    sv.leader(sv.x(-DEPTH(3.0) / 2), sv.y(-(Y_THROAT - LEG - 3.0)), sv.x(-D / 2) - 26, sv.y(-(Y_THROAT - LEG - 3.0)),
              "grip swells to 15/16″", "end")
    d.save(path, "Plan and side view of the teardrop net: egg-shaped hoop, swollen cherry head, grip curving in the hoop's plane", EXTRA)


def form(path):
    s = 30
    xmax = BASE[0] / 2
    ytop = R1 + T / 2 + KEEPER_GAP + 1.4
    ybot = ytop - BASE[1]
    d = Drawing(int(BASE[0] * s + 470), int(BASE[1] * s + 130), 0, 0, s=s)
    d.ox, d.oy = 40 + xmax * s, 80 + ytop * s
    d.text(30, 30, f"Bending form, in plan: {frac(0.75)} ply form on a {frac(0.75)} ply base, strap round the outside", "h", "start")
    d.text(30, 50, "every curve but the throat is strapped; the cauls bend the throat and close the legs on the wedge", "n", "start")
    d.poly(flip([(-xmax, ytop), (xmax, ytop), (xmax, ybot), (-xmax, ybot)]), "base")
    p = strip_path()
    d.poly(flip(form_outline(p)), "ply")
    d.poly(flip(wedge_spacer()), "hard")
    for sd in (-1, 1):
        d.poly(flip(caul(sd)), "hard")
    d.poly(flip(strip_outline(p)), "oak")
    polyline(d, flip(offset(p, T / 2 + 0.06)), "strap")
    for sd in (-1, 1):
        q = p[0] if sd < 0 else p[-1]
        x, y = q[0] + q[2] * (T / 2 + 0.06), q[1]
        d.rect(x - 0.22, -(y - 0.05), x + 0.22, -(y - 0.6), "stop")
    for kp, wd in keepers(p):
        d.poly(flip(kp), "hard")
        d.poly(flip(wd), "oakd")
    d.poly(flip(tip_block()), "hard")
    yc = Y_SHOULDER + 0.6
    xc = max(x for x, _ in caul(1))
    d.add(f'<line class="clamp" x1="{d.x(-xc - 0.4):.1f}" y1="{d.y(-yc):.1f}" x2="{d.x(xc + 0.4):.1f}" y2="{d.y(-yc):.1f}"/>')
    lx = d.x(xmax) + 18
    d.leader(d.x(0), d.y(-R1 * 0.3), lx, d.y(-R1 * 0.3), "form: one layer of ¾″ ply, edge = inside of the hoop", "start")
    d.leader(d.x(0), d.y(-(R1 + 0.9)), lx, d.y(-(R1 + 0.9)), "tip block: strip and strap clamped here first", "start")
    kp, _ = keepers(p)[1]
    d.leader(d.x(kp[2][0]), d.y(-kp[2][1]), lx, d.y(-kp[2][1]), "keepers and wedges", "start")
    d.leader(d.x(xc), d.y(-(Y_THROAT + 0.5)), lx, d.y(-(Y_THROAT + 0.5)), "caul: bends the throat, presses the leg", "start")
    d.leader(d.x(0.3), d.y(-(Y_SHOULDER - 0.3)), lx, d.y(-(Y_SHOULDER - 0.3)) + 20,
             "wedge spacer, hardwood: stands in for the handle's head", "start")
    d.leader(d.x(xc + 0.4), d.y(-yc), lx, d.y(-yc) - 4, "one clamp across both cauls", "start")
    d.dim_h(-xmax, xmax, d.y(-ybot) + 30, f"base {frac(BASE[0])} × {frac(BASE[1])}", d.y(-ybot), below=True)
    d.save(path, "Bending form for the teardrop hoop: ply form, keepers and wedges, throat cauls, wedge spacer, steel strap", EXTRA)


def details(path):
    d = Drawing(1060, 640, 0, 0, s=1)
    d.text(30, 30, "Details", "h", "start")
    # section through the head at the throat and at the shoulder, 3:1
    k = 3 * 40
    for i, (name, a) in enumerate((("at the throat", 0.0), ("at the shoulder", LEG))):
        cx, cy = 200 + i * 250, 170
        e = Drawing(0, 0, cx, cy, s=k)
        e.p = d.p
        cw = C_T - 2 * a * math.sin(B)
        lw = T / math.cos(B)
        e.rect(-cw / 2, -D / 2, cw / 2, D / 2, "oakd")
        e.rect(-cw / 2 - lw, -D / 2, -cw / 2, D / 2, "oak")
        e.rect(cw / 2, -D / 2, cw / 2 + lw, D / 2, "oak")
        e.dim_h(-cw / 2 - lw, cw / 2 + lw, e.y(D / 2) + 24, frac(cw + 2 * lw), None, below=True)
        e.dim_h(-cw / 2, cw / 2, e.y(-D / 2) - 12, f"core {frac(cw)}")
        e.text(cx, cy + D / 2 * k + 58, f"Section {name}, 3:1", "h")
    d.text(60, 290, f"The legs converge at {BETA:g}° each side, so the head tapers from", "n", "start")
    d.text(60, 306, f"{frac(C_T + 2 * T / math.cos(B))} at the throat to {frac(A_W)} at the shoulder. Two ⅛″ dowels pin", "n", "start")
    d.text(60, 322, "legs to core; two thread wraps cover the joint. The bag crosses the throat", "n", "start")
    d.text(60, 338, f"through one {frac(HOLE_D)} hole through the core's depth, 7/32″ below its top edge.", "n", "start")
    d.text(60, 370, "The hoop's section, groove and holes are the tamo's: see that page's details.", "n", "start")
    # grip sections
    x = 600
    d.text(x, 64, "Grip sections at the stations, 2:1", "h", "start")
    k3 = 2 * 40
    for i, (name, s_, w, dd) in enumerate(STATIONS):
        cx = x + 50 + (i % 3) * 150
        cy = 160 + (i // 3) * 170
        g = Drawing(0, 0, cx, cy, s=k3)
        g.p = d.p
        if name == "A":
            g.rect(-w / 2, -dd / 2, w / 2, dd / 2, "oakd")
        else:
            poly(g, section(w, dd), "oakd")
        g.text(cx, cy + dd / 2 * k3 + 22, f"{name}: s = {frac(s_)}", "t")
        g.text(cx, cy + dd / 2 * k3 + 38, f"{frac(w)} × {frac(dd)}", "n")
        g.text(cx, cy + dd / 2 * k3 + 53, f"{girth(w, dd):.2f}″ round" if name != "A" else "legs + core", "n")
    d.text(x, 520, "s is measured along the grip's centreline from the shoulder;", "n", "start")
    d.text(x, 536, f"E is the butt, {frac(GRIP_L)} from it. Width is in the hoop's plane.", "n", "start")
    d.save(path, "Sections through the handle's head at the throat and shoulder, and grip sections at the stations", EXTRA)


def form_template(path):
    s = 40
    xmax = BASE[0] / 2 - 0.5
    ytop = R1 + T / 2 + KEEPER_GAP + 1.0
    ybot = Y_END - 1.0
    d = Drawing(int(2 * xmax * s + 80), int((ytop - ybot) * s + 80), 0, 0, s=s)
    d.ox, d.oy = 40 + xmax * s, 40 + ytop * s
    p = strip_path()
    d.poly(flip(form_outline(p)), "cut")
    d.poly(flip(strip_outline(p)), "thin")
    d.poly(flip(wedge_spacer()), "cut")
    for sd in (-1, 1):
        d.poly(flip(caul(sd)), "cut")
    for kp, _ in keepers(p):
        d.poly(flip(kp), "thin")
    d.poly(flip(tip_block()), "thin")
    for x, y, nx, ny in holes(p):
        o = (x + nx * T / 2, y + ny * T / 2)
        q = (x + nx * (T / 2 + 0.22), y + ny * (T / 2 + 0.22))
        d.add(f'<line class="tick" x1="{d.x(o[0]):.1f}" y1="{d.y(-o[1]):.1f}" x2="{d.x(q[0]):.1f}" y2="{d.y(-q[1]):.1f}"/>')
    for y in (Y_THROAT, Y_SHOULDER):
        d.add(f'<line class="cl" x1="{d.x(-C_T - 1):.1f}" y1="{d.y(-y):.1f}" x2="{d.x(C_T + 1):.1f}" y2="{d.y(-y):.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-ytop + 0.3):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-ybot - 0.3):.1f}"/>')
    d.text(d.x(0), d.y(-R1 * 0.4), "Teardrop net bending form, full size", "h")
    d.text(d.x(0), d.y(-R1 * 0.4) + 18, "solid: cut lines (form, cauls, wedge spacer)", "n")
    d.text(d.x(0), d.y(-R1 * 0.4) + 34, "thin: the strip, keepers and tip block", "n")
    d.text(d.x(0), d.y(-R1 * 0.4) + 50, f"red ticks: {2 * N_HALF} lacing holes, {PITCH:.3f}″ apart", "n")
    d.text(d.x(0), d.y(-R1 * 0.4) + 66, "print at 100 % and check the scale bar", "n")
    d.text(d.x(C_T + 1.1), d.y(-Y_THROAT) + 4, "throat", "n", "start")
    d.text(d.x(C_T + 1.1), d.y(-Y_SHOULDER) + 4, "shoulder: cut the legs here", "n", "start")
    d.save(path, "Full-size bending form template for the teardrop net with cauls, wedge spacer and lacing hole stations", EXTRA)


def handle_template(path):
    s = 40
    th, bw, bl = BLANK
    d = Drawing(int((bw + 10.5) * s), int((bl + 2.8) * s), 0, 0, s=s)
    # plan profile, upright: blank outline around it
    xs = [x for x, _ in handle_plan()]
    ys = [y for _, y in handle_plan()]
    bx0 = min(xs) - (bw - (max(xs) - min(xs))) / 2
    by1 = max(ys) + 0.4
    d.ox, d.oy = s * (1.0 - bx0), s * (1.0 + by1)
    d.text(d.x(bx0), d.y(-by1) - 12, "PLAN PROFILE (wide face)", "h", "start")
    d.rect(bx0, -by1, bx0 + bw, -(by1 - bl), "thin")
    d.poly(flip(handle_plan()), "cut")
    for name, s_, w, dd in STATIONS:
        x, y, p = centre(s_)
        h = w / 2 + 0.15
        d.line(x + math.cos(p) * h, -(y + math.sin(p) * h), x - math.cos(p) * h, -(y - math.sin(p) * h), "tick")
        d.text(d.x(x + math.cos(p) * h) + 12, d.y(-(y + math.sin(p) * h)) + 4, name, "nb")
    for a in PINS:
        y = Y_SHOULDER + a * math.cos(B)
        d.add(f'<line class="cl" x1="{d.x(-1.0):.1f}" y1="{d.y(-y):.1f}" x2="{d.x(1.0):.1f}" y2="{d.y(-y):.1f}"/>')
    d.add(f'<circle class="cut" cx="{d.x(0):.1f}" cy="{d.y(-(Y_THROAT - 0.22)):.1f}" r="{HOLE_D / 2 * s:.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-(Y_THROAT + 0.3)):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-(Y_SHOULDER - 0.5)):.1f}"/>')
    # side profile beside it, straightened along the grip
    ox2 = d.x(bx0 + bw) + 4.2 * s
    e = Drawing(0, 0, ox2, d.y(-Y_THROAT), s=s)
    e.p = d.p
    e.text(ox2 - 1.2 * s, d.y(-by1) - 12, "DEPTH PROFILE", "h", "start")
    e.rect(-th / 2, 0, th / 2, LEG + GRIP_L + 0.4, "thin")
    e.poly([(z, a + LEG) for a, z in side_profile()], "cut")
    for name, s_, w, dd in STATIONS:
        e.line(-dd / 2 - 0.15, LEG + s_, dd / 2 + 0.15, LEG + s_, "tick")
        e.text(e.x(dd / 2 + 0.15) + 12, e.y(LEG + s_) + 4, name, "nb")
    e.text(e.x(th / 2) + 8, e.y(LEG / 2), f"head {frac(D)}", "n", "start")
    e.text(e.x(th / 2) + 8, e.y(LEG / 2) + 14, "(flush with legs)", "n", "start")
    e.text(e.x(th / 2) + 26, e.y(LEG) + 4, "(shoulder)", "n", "start")
    e.text(e.x(-th / 2) - 6, e.y(LEG + GRIP_L + 0.9), "lengths along the grip", "n", "start")
    d.text(d.x(bx0), d.y(-(by1 - bl)) + 22,
           f"Teardrop net handle, full size. Blank {frac(th)} × {frac(bw)} × {frac(bl)}, cherry.", "n", "start")
    d.text(d.x(bx0), d.y(-(by1 - bl)) + 38, "Print at 100 % and check the scale bar.", "n", "start")
    d.save(path, "Full-size handle templates for the teardrop net: plan profile with the curve, and the depth profile", EXTRA)


def report():
    hv, gv = volumes()
    g = hv * 16.387 * tamo.WOOD + gv * 16.387 * WOOD_HANDLE
    p = strip_path(y_end=Y_SHOULDER)
    x_out = max(q[0] + q[2] * T / 2 for q in p)
    xb, yb, _ = centre(GRIP_L)
    print(f"bag rim {BAG_RIM:g} -> R1 {R1:.4f} ({frac(R1)}), R2 {R2:.3f}, alpha {math.degrees(ALPHA):.1f} deg; "
          f"inside perimeter {G['inside']:.2f}")
    print(f"hoop inside {2 * (x_out - T):.3f} wide, {R1 - T / 2 - Y_THROAT:.3f} far end to throat; outside {2 * x_out:.3f}")
    print(f"arcs: head {math.degrees(2 * G['arc_head']):.1f} deg, sides {math.degrees(G['arc_side']):.1f} deg each, "
          f"throat reverse {math.degrees(G['arc_rev']):.1f} deg each")
    print(f"R/t: head {R1 / T:.1f}, sides {R2 / T:.1f}, throat {R3 / T:.1f}")
    print(f"core {C_T:.3f} at the throat, {C_S:.3f} at the shoulder; head outside {C_T + 2 * T / math.cos(B):.3f} -> {A_W:.3f}")
    print(f"strip cut {STRIP_L:.2f} in ({frac(STRIP_L)}); holes {2 * N_HALF} at {PITCH:.3f}, plus one across the core")
    print(f"handle throat to butt {LEG * math.cos(B) + GRIP_L:.2f} along; grip curve R {RC_GRIP:.2f} through {SWEEP:g} deg; "
          f"butt offset {xb:.2f} in; overall tip to butt {R1 + T / 2 - yb:.2f} (along the axis)")
    for name, s_, w, dd in STATIONS:
        print(f"  station {name}: s {s_:.2f}  {w:.3f} x {dd:.3f}  girth {girth(w, dd):.2f}")
    print(f"wood: hoop {hv:.2f} cu in oak, handle {gv:.2f} cu in cherry -> frame about {g:.0f} g ({g / 28.35:.1f} oz)")
    print(f"form: base {BASE[0]} x {BASE[1]}, strip end y {Y_END:.2f}, base bottom y {R1 + T / 2 + KEEPER_GAP + 1.4 - BASE[1]:.2f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    assert abs(G["inside"] - BAG_RIM) < 0.5, "hoop perimeter does not match the bag's rim"
    assert abs(G["c_s"] - C_S) < 1e-4, "could not close the legs on the core's shoulder width"
    assert min(R1, R2, R3) / T >= 20, "a bend is tighter than 20 x thickness"
    assert ALPHA > B + math.radians(5), "the sides barely converge: raise R2_K or lower C_S"
    assert 0.75 <= PITCH <= 1.25, "lacing pitch out of range"
    assert (T, D) == (tamo.T, tamo.D), "strip section must match the tamo's so its drill guide and scraper fit"
    assert abs(STATIONS[0][2] - A_W) < 1e-9 and STATIONS[0][3] == D, "station A must equal legs + core"
    assert C_T + 2 * T < 2.6, "head too wide at the throat"
    hp = handle_plan()
    xs, ys = [x for x, _ in hp], [y for _, y in hp]
    assert max(xs) - min(xs) < BLANK[1] - 0.25 and max(ys) - min(ys) < BLANK[2] - 0.25, "handle does not fit its blank"
    assert max(dd for *_, dd in STATIONS) < BLANK[0] - 0.03, "grip deeper than the blank"
    assert Y_END - 0.6 > R1 + T / 2 + KEEPER_GAP + 1.4 - BASE[1], "form does not fit its base"
    assert all(0.4 < a < LEG - 0.4 for a in PINS), "dowels must sit in the head"
    ws = wedge_spacer()
    assert ws[2][0] - ws[3][0] > 0.3, "wedge spacer runs to a point: shorten END_ALLOW or lower BETA"
    w = lambda n: os.path.join(OUT, n)
    overview(w("teardrop-net-overview.svg"))
    form(w("teardrop-net-form.svg"))
    details(w("teardrop-net-details.svg"))
    form_template(w("teardrop-net-form-template.svg"))
    handle_template(w("teardrop-net-handle-template.svg"))
    report()


if __name__ == "__main__":
    main()
