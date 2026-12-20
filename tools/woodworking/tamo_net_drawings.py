#!/usr/bin/env python3
"""Drawings for the steam-bent white oak tamo (Japanese-style hand landing net)
(src/content/docs/docs/rods-and-fishing/making/accessories/tamo-net.md).

Usage: python3 tools/woodworking/tamo_net_drawings.py
Writes public/static/woodworking/tamo-net-{overview,form,details,form-template,handle-template}.svg
and prints the numbers the page quotes.

Geometry is in inches. Plan view (the hoop's own plane): x across the net, y along it, with the
centre of the hoop's round head at the origin and the tip at +y. The handle runs down -y. Side
view: the handle is parametrised by s, its length along the centreline from the shoulder (where
the hoop's legs end), and curves out of the hoop's plane by SWEEP over the grip.

The hoop is one strip, bent on edge: a round head (radius R_IN inside), a reverse curve each side
(the neck, radius R_REV on the strip's centreline) and two straight legs that lie either side of
the handle's tongue. R_IN is solved so the hoop's inside perimeter matches the bag's rim.

public/static/woodworking-3d/generate_tamo_net_stls.py imports this script for the handle
profiles and the hoop section, so the printed templates and gauges cannot drift from it.

For the 1:1 paper templates:
  python3 tools/woodworking/print_tiles.py public/static/woodworking/tamo-net-form-template.svg --ppi 40 --grid
  python3 tools/woodworking/print_tiles.py public/static/woodworking/tamo-net-handle-template.svg --ppi 40 --grid
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# -- the bag (Fishpond Nomad replacement rubber net, 12.5 in size, model NRRN-12.5) ---------
BAG_RIM = 39.0            # rim circumference: one retailer listing (est.); measure yours and re-run
BAG_DEPTH = 9.0           # FishUSA's sizing table (stated)

# -- hoop strip (chosen) --------------------------------------------------------------------
T = 0.25                  # radial thickness: the dimension that bends
D = 0.625                 # depth, square to the hoop's plane
R_REV = 5.5               # neck reverse curve, on the strip's centreline
W_TONGUE = 0.625          # gap between the legs = width of the handle's tongue
LEG = 3.0                 # straight leg glued to the tongue, throat to shoulder
END_ALLOW = 1.0           # extra strip at each end for the strap's end stops, cut off later
GROOVE_W, GROOVE_D = 3 / 32, 1 / 16   # cord groove on the outside face
HOLE_D = 3 / 32           # lacing holes, groove to inside face
HOLE_PITCH = 1.0          # aimed-for spacing along the strip's centreline
HOLE_END = 0.375          # last hole this far above the throat on each side

# -- handle (chosen) --------------------------------------------------------------------------
HANDLE_L = 9.5            # throat to butt along the centreline; includes the tongue
SWEEP = 25.0              # degrees the grip turns out of the hoop's plane, away from the bag
GRIP_L = HANDLE_L - LEG   # 6 1/2: shoulder to butt (derived)
# stations along the grip: s from the shoulder, width (in the hoop's plane), depth (across it)
STATIONS = [("A", 0.0, W_TONGUE + 2 * T, D),
            ("B", 1.5, 1.125, 0.81),
            ("C", 3.75, 1.19, 0.94),
            ("D", 5.9, 1.09, 0.84),
            ("E", GRIP_L, 1.16, 0.91)]
SECTION_N = 2.6           # superellipse exponent of the grip's section (2 = ellipse)
LANYARD = (GRIP_L - 0.5, 3 / 16)      # lanyard hole: s, diameter (through the width)
PINS = (-2.25, -0.75, 1 / 8)          # two dowels across leg, tongue, leg: s, s, diameter
BLANK = (1.375, 3.0, HANDLE_L + 1.0)  # handle blank: width, depth (side profile), length

# -- bending form (chosen) ----------------------------------------------------------------------
PLY = 0.75
CAUL_W = 1.75             # caul width outside the leg
BASE = (16.0, 22.0)       # baseboard, across x along
KEEPER_GAP = 0.375        # wedge space between the strip's outside face and a keeper
KEEPERS = [45, 0, -35, 135, 180, 215]   # keeper positions round the head, degrees (the tip block is at 90)
WOOD = 0.68               # white oak, g/cm3 at about 12 % moisture (est.)

GRIP_PHI = math.radians(SWEEP)
RH = GRIP_L / GRIP_PHI    # radius of the grip's curve (derived)
A = W_TONGUE / 2 + T / 2  # leg centreline, x


def neck(r_in):
    """Throat height and the angle at which the head's arc hands over to the reverse curve."""
    rc = r_in + T / 2
    cx = A + R_REV
    yr = -math.sqrt((rc + R_REV) ** 2 - cx ** 2)
    return yr, abs(math.atan2(yr, cx))


def inside_perimeter(r_in):
    """The bag's line: inside face from throat to throat, plus the span across the tongue."""
    _, th = neck(r_in)
    return r_in * (math.pi + 2 * th) + 2 * (R_REV + T / 2) * th + W_TONGUE


def solve_r_in():
    lo, hi = 2.0, 12.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if inside_perimeter(mid) < BAG_RIM else (lo, mid)
    return round(lo * 16) / 16


R_IN = solve_r_in()
RC = R_IN + T / 2
CXR = A + R_REV
YR, TH = neck(R_IN)       # throat y (negative) and handover angle (radians)
Y_SHOULDER = YR - LEG
Y_END = Y_SHOULDER - END_ALLOW
L_MAIN = RC * (math.pi + 2 * TH)
L_REV = R_REV * TH
L_HALF = L_MAIN / 2 + L_REV            # centreline, tip to throat
STRIP_L = L_MAIN + 2 * L_REV + 2 * (LEG + END_ALLOW)
N_HALF = round((L_HALF - HOLE_END) / HOLE_PITCH + 0.5)
PITCH = (L_HALF - HOLE_END) / (N_HALF - 0.5)


def frac(v, sign=False):
    """Inches to the nearest 1/16 as 5 ½″ or 12 11/16″ (or an exact 32nd such as 3/32″)."""
    n32 = round(abs(v) * 32)
    if n32 % 2 and abs(abs(v) * 32 - n32) < 1e-6:
        whole, rem = divmod(n32, 32)
        return ("−" if v < 0 else "") + (f"{whole} " if whole else "") + f"{rem}/32″"
    glyph = {8: "½", 4: "¼", 12: "¾", 2: "⅛", 6: "⅜", 10: "⅝", 14: "⅞"}
    n = round(abs(v) * 16)
    whole, rem = divmod(n, 16)
    neg = "−" if v < 0 and n else ""
    if rem == 0:
        return f"{neg}{whole}″"
    f = glyph.get(rem, f"{rem}/16")
    return f"{neg}{whole} {f}″" if whole else f"{neg}{f}″"


# -- the strip ------------------------------------------------------------------------------
def strip_path(n=240, y_end=None):
    """Centreline samples from the left leg's end, round the head, to the right leg's end.
    Each is (x, y, nx, ny, s): (nx, ny) points out of the hoop, s is the arc length from the tip
    (negative on the left)."""
    m = 12
    right = []                                                 # the right half; the left is its mirror
    for i in range(n + 1):                                     # head arc, tip to the right handover
        a = math.pi / 2 - (math.pi / 2 + TH) * i / n
        right.append((RC * math.cos(a), RC * math.sin(a), math.cos(a), math.sin(a)))
    for i in range(1, m * 2 + 1):                              # right reverse curve
        p = (math.pi - TH) + TH * i / (m * 2)
        right.append((CXR + R_REV * math.cos(p), YR + R_REV * math.sin(p), -math.cos(p), -math.sin(p)))
    for i in range(1, m + 1):                                  # right leg, going down
        right.append((A, YR + ((Y_END if y_end is None else y_end) - YR) * i / m, 1.0, 0.0))
    left = [(-x, y, -nx, ny) for x, y, nx, ny in reversed(right[1:])]
    path = left + right
    out, s = [], 0.0
    for i, p in enumerate(path):
        if i:
            s += math.dist(p[:2], path[i - 1][:2])
        out.append((*p, s))
    tip = next(q[4] for q in out if abs(q[0]) < 1e-9 and q[1] > 0)
    return [(x, y, nx, ny, s - tip) for x, y, nx, ny, s in out]


def offset(path, k):
    """The strip's face k inches out from its centreline (k = T/2: outside, -T/2: inside)."""
    return [(x + nx * k, y + ny * k) for x, y, nx, ny, _ in path]


def strip_outline(path):
    return offset(path, T / 2) + list(reversed(offset(path, -T / 2)))


def flip(pts):
    """Plan (x, y up) to drawing (x, y down)."""
    return [(x, -y) for x, y in pts]


def holes(path):
    """Hole stations: (x, y, nx, ny) on the centreline, symmetric about the tip."""
    out = []
    for k in range(N_HALF):
        for sgn in (-1, 1):
            st = sgn * (k + 0.5) * PITCH
            best = min(path, key=lambda q: abs(q[4] - st))
            out.append(best[:4])
    return out


def form_outline(path):
    """The form: inside face from throat to throat, closed straight across the throat."""
    inside = offset([q for q in path if q[1] >= YR - 1e-9], -T / 2)
    return inside


def caul(side=1):
    """A caul: hugs the outside face down the leg and up the neck as far as x = A + T/2 + CAUL_W."""
    xo = A + T / 2
    xc = xo + CAUL_W
    ro = R_REV - T / 2
    cmin = (xc - CXR) / ro                     # cos of the angle where the arc reaches xc
    p_cut = math.acos(max(-1.0, min(1.0, cmin)))
    pts = [(xo, Y_END - 0.5), (xo, YR)]
    m = 16
    for i in range(1, m + 1):
        p = math.pi - (math.pi - p_cut) * i / m
        pts.append((CXR + ro * math.cos(p), YR + ro * math.sin(p)))
    pts += [(xc, pts[-1][1]), (xc, Y_END - 0.5)]
    return [(side * x, y) for x, y in pts]


def keeper(angle_deg, w=1.25, h=0.75):
    """A keeper block outside the head, KEEPER_GAP clear of the strip, as a polygon."""
    a = math.radians(angle_deg)
    r0 = RC + T / 2 + KEEPER_GAP
    ux, uy = math.cos(a), math.sin(a)
    tx, ty = -uy, ux
    c = [(r0 * ux, r0 * uy), ((r0 + h) * ux, (r0 + h) * uy)]
    return [(c[0][0] - tx * w / 2, c[0][1] - ty * w / 2), (c[0][0] + tx * w / 2, c[0][1] + ty * w / 2),
            (c[1][0] + tx * w / 2, c[1][1] + ty * w / 2), (c[1][0] - tx * w / 2, c[1][1] - ty * w / 2)]


def wedge(angle_deg, w=1.1):
    a = math.radians(angle_deg)
    r0, r1 = RC + T / 2 + 0.03, RC + T / 2 + KEEPER_GAP
    ux, uy = math.cos(a), math.sin(a)
    tx, ty = -uy, ux
    return [(r0 * ux - tx * w / 2, r0 * uy - ty * w / 2), (r1 * ux - tx * w / 2, r1 * uy - ty * w / 2),
            (r1 * ux + tx * w / 2, r1 * uy + ty * w / 2), (r0 * ux + tx * w * 0.1, r0 * uy + ty * w * 0.1)]


# -- the handle -----------------------------------------------------------------------------------
def pchip(xs, ys):
    """Monotone cubic through the stations (Fritsch-Carlson), as a function."""
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    dl = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [dl[0]] + [0.0] * (n - 2) + [dl[-1]]
    for i in range(1, n - 1):
        if dl[i - 1] * dl[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])
    m[0], m[-1] = 0.0, 0.0

    def f(x):
        x = max(xs[0], min(xs[-1], x))
        i = max(j for j in range(n - 1) if xs[j] <= x) if x < xs[-1] else n - 2
        t = (x - xs[i]) / h[i]
        h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
        return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1]
    return f


_S = [st[1] for st in STATIONS]
WIDTH = pchip(_S, [st[2] for st in STATIONS])
DEPTH = pchip(_S, [st[3] for st in STATIONS])


def width(s):
    return W_TONGUE if s < 0 else WIDTH(s)


def depth(s):
    return D if s < 0 else DEPTH(s)


def centre(s):
    """Side view: (u, z, phi). u along the hoop's axis from the shoulder toward the butt, z out of
    the hoop's plane on the side away from the bag, phi the centreline's angle."""
    if s <= 0:
        return s, 0.0, 0.0
    p = s / RH
    return RH * math.sin(p), RH * (1 - math.cos(p)), p


def handle_samples(n=80):
    return sorted(set([-LEG + HANDLE_L * i / n for i in range(n + 1)] + [0.0]))


def side_outline():
    """Side profile of the whole handle, tongue included, as a closed polygon in (u, z)."""
    top, bot = [], []
    for s in handle_samples():
        u, z, p = centre(s)
        h = depth(s) / 2
        nx, nz = -math.sin(p), math.cos(p)
        top.append((u + nx * h, z + nz * h))
        bot.append((u - nx * h, z - nz * h))
    return top + list(reversed(bot))


def plan_outline():
    """Plan profile, projected on the hoop's plane, as a closed polygon in (u, v): the tongue,
    the shoulders and the grip. This is what is traced on the blank's wide face."""
    half = [(-LEG, W_TONGUE / 2), (0.0, W_TONGUE / 2)]
    for s in handle_samples():
        if s >= 0:
            half.append((centre(s)[0], width(s) / 2))
    return half + [(u, -v) for u, v in reversed(half)]


def section(w, d, n=48):
    """Grip cross-section: a superellipse w wide and d deep."""
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s_ = math.cos(t), math.sin(t)
        out.append((w / 2 * math.copysign(abs(c) ** (2 / SECTION_N), c),
                    d / 2 * math.copysign(abs(s_) ** (2 / SECTION_N), s_)))
    return out


def girth(w, d):
    p = section(w, d, 400)
    return sum(math.dist(a, b) for a, b in zip(p, p[1:] + p[:1]))


def area(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def volumes():
    """Cubic inches: hoop strip as trimmed, and handle (tongue plus grip)."""
    hoop = (L_MAIN + 2 * L_REV + 2 * LEG) * T * D
    tongue = LEG * W_TONGUE * D
    n = 200
    grip = sum(area(section(WIDTH(GRIP_L * (i + 0.5) / n), DEPTH(GRIP_L * (i + 0.5) / n), 64)) * GRIP_L / n
               for i in range(n))
    return hoop, tongue + grip


EXTRA = """
<style>
  .oak{fill:#e3c48f;stroke:#4a3320;stroke-width:1.2;stroke-linejoin:round}
  .oakd{fill:#cfa76a;stroke:#4a3320;stroke-width:1.2;stroke-linejoin:round}
  .ply{fill:#efe2c4;stroke:#6b5434;stroke-width:1.2;stroke-linejoin:round}
  .hard{fill:#d8b47c;stroke:#5a3f22;stroke-width:1.2;stroke-linejoin:round}
  .base{fill:#f7f1e3;stroke:#a08a62;stroke-width:1}
  .strap{fill:none;stroke:#5b6a78;stroke-width:3}
  .stop{fill:#7d8b98;stroke:#3a444d;stroke-width:1}
  .wrap{fill:url(#thread);stroke:#2f3e2a;stroke-width:1}
  .bag{fill:none;stroke:#333;stroke-width:1.2;stroke-dasharray:6 4}
  .cord{fill:none;stroke:#b03a2e;stroke-width:1.6}
  .hole{fill:#fff;stroke:#b03a2e;stroke-width:1}
  .tick{stroke:#b03a2e;stroke-width:1.4}
  .cl{stroke:#888;stroke-width:.8;stroke-dasharray:14 4 3 4;fill:none}
  .cut{fill:none;stroke:#111;stroke-width:1.3}
  .thin{fill:none;stroke:#777;stroke-width:.9}
  .void{fill:#fff;stroke:#4a3320;stroke-width:1}
  .clamp{fill:none;stroke:#2c5d8f;stroke-width:2.2}
  .nb{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#333;stroke:#fff;stroke-width:4px;paint-order:stroke}
  .big{font:600 13px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
</style>
<defs>
  <pattern id="thread" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(90)">
    <rect width="5" height="5" fill="#3f6b3a"/><rect width="1.2" height="5" fill="#2a4a27"/>
  </pattern>
</defs>
"""


def poly(d, pts, cls, ox=0.0, oy=0.0):
    d.poly([(x + ox, y + oy) for x, y in pts], cls)


def polyline(d, pts, cls):
    d.add(f'<polyline class="{cls}" points="' + " ".join(f"{d.x(a):.1f},{d.y(b):.1f}" for a, b in pts) + '"/>')


def handle_plan_in_hoop(u_shift=0.0):
    """Plan outline of the handle placed under the hoop (drawing coordinates, y down)."""
    return [(v, -(Y_SHOULDER - u)) for u, v in plan_outline()]


def wraps(d, shift=0.0):
    """Thread wraps over the leg-and-tongue joint, in drawing coordinates."""
    x = A + T / 2
    for y0, y1 in ((YR - 0.25, YR - 1.15), (Y_SHOULDER + 1.0, Y_SHOULDER + 0.1)):
        d.rect(-x + shift, -y0, x + shift, -y1, "wrap")


# -- drawings -------------------------------------------------------------------------------------
def overview(path):
    s = 22
    top_pad = 70
    tip = RC + T / 2
    butt_u = centre(GRIP_L)[0]
    y_butt = Y_SHOULDER - butt_u
    H = (tip - y_butt) * s
    d = Drawing(int(1000), int(top_pad + H + 80), 0, 0, s=s)
    d.ox, d.oy = 90 + (tip + 0.6) * s, top_pad + tip * s
    d.text(30, 30, "Finished net: plan (in the hoop's plane) and side view", "h", "start")
    path_ = strip_path(y_end=Y_SHOULDER)
    poly(d, flip(strip_outline(path_)), "oak")
    poly(d, flip([(v, Y_SHOULDER - u) for u, v in plan_outline()]), "oakd")
    poly(d, flip(strip_outline(path_)), "thin")
    wraps(d)
    for x, y, nx, ny in holes(path_):
        d.add(f'<circle class="hole" cx="{d.x(x):.1f}" cy="{d.y(-y):.1f}" r="1.6"/>')
    lx = d.x(-RC - T / 2) - 12
    d.dim_v(-tip, -YR, lx, f"inside {frac(R_IN + (-YR))} to the throat", d.x(-0.5))
    d.dim_v(-YR, -y_butt, lx, f"handle {frac(HANDLE_L)}", d.x(-0.5))
    d.dim_h(-R_IN, R_IN, d.y(0) + 4, f"{frac(2 * R_IN)} inside", None, below=True)
    d.dim_h(-RC - T / 2, RC + T / 2, d.y(-tip) - 12, f"{frac(2 * (RC + T / 2))} outside")
    d.leader(d.x(R_IN * 0.72), d.y(-R_IN * 0.72), d.x(R_IN + 1.2), d.y(-R_IN) - 2,
             f"strip {frac(T)} × {frac(D)}, {2 * N_HALF} lacing holes", "start")
    d.leader(d.x(CXR - R_REV - 0.12), d.y(-YR - 1.6), d.x(R_IN + 1.0), d.y(-YR - 1.0),
             f"neck: reverse curve R {frac(R_REV)}", "start")
    d.leader(d.x(A + T / 2), d.y(-(YR - 0.7)), d.x(R_IN + 1.0), d.y(-(YR - 0.7)),
             "thread wraps over legs and tongue", "start")
    d.leader(d.x(0.6), d.y(-(Y_SHOULDER - 3)), d.x(R_IN + 1.0), d.y(-(Y_SHOULDER - 3)),
             f"grip curves {SWEEP:g}° out of the hoop's plane", "start")
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-tip - 0.4):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-y_butt + 0.4):.1f}"/>')

    # side view, to the right: hoop edge-on, bag hanging below, grip curving up
    ox = d.x(0) + 520
    sv = Drawing(0, 0, ox, d.oy, s=s)
    sv.p = d.p
    # in side view, horizontal = along the net (tip at the top as in plan), so rotate: drawing x = z, y = -yplan
    def sp(u, z):          # handle coords (u from shoulder toward butt, z away from bag) -> drawing
        return (-z, -(Y_SHOULDER - u))
    hoop = [(-D / 2, -tip), (D / 2, -tip), (D / 2, -YR), (-D / 2, -YR)]
    poly(sv, hoop, "oak")
    poly(sv, [sp(u, z) for u, z in side_outline()], "oakd")
    x0 = D / 2
    bag = [(x0, -tip + 0.4), (x0 + BAG_DEPTH * 0.75, -tip + 1.6), (x0 + BAG_DEPTH, -(tip + YR) / 2 - 0.6),
           (x0 + BAG_DEPTH * 0.8, -YR - 2.4), (x0, -YR - 0.2)]
    sv.add('<path class="bag" d="M{:.1f},{:.1f} C{:.1f},{:.1f} {:.1f},{:.1f} {:.1f},{:.1f} S{:.1f},{:.1f} {:.1f},{:.1f}"/>'.format(
        sv.x(bag[0][0]), sv.y(bag[0][1]), sv.x(bag[1][0]), sv.y(bag[1][1]), sv.x(bag[2][0]), sv.y(bag[2][1] - 3),
        sv.x(bag[2][0]), sv.y(bag[2][1]), sv.x(bag[3][0]), sv.y(bag[3][1]), sv.x(bag[4][0]), sv.y(bag[4][1])))
    sv.text(sv.x(x0 + BAG_DEPTH * 0.55), sv.y(-(tip + YR) / 2), f"rubber bag, about {frac(BAG_DEPTH)} deep", "n", "middle")
    sv.text(sv.x(x0 + BAG_DEPTH * 0.55), sv.y(-(tip + YR) / 2) + 15, "(dashed: hangs below the hoop)", "n", "middle")
    # the angle: hoop line extended, grip's end tangent
    ue, ze, pe = centre(GRIP_L)
    bx, by = sp(ue, ze)
    sv.add(f'<line class="cl" x1="{sv.x(0):.1f}" y1="{sv.y(-Y_SHOULDER):.1f}" x2="{sv.x(0):.1f}" y2="{sv.y(by) + 30:.1f}"/>')
    sv.leader(sv.x(bx) + 4, sv.y(by) - 10, sv.x(bx) + 40, sv.y(by) - 40, f"{SWEEP:g}° from the hoop's plane", "start")
    sv.leader(sv.x(-D / 2), sv.y(-tip * 0.3), sv.x(-D / 2) - 30, sv.y(-tip * 0.3), f"hoop {frac(D)} deep", "end")
    sv.dim_h(-ze - depth(GRIP_L) / 2 - 0.05, 0, sv.y(by) + 26, f"{frac(ze)} offset at the butt", None, below=True)
    sv.text(ox - 60, 52, "Side view, bag side to the right", "h", "start")
    d.save(path, "Plan and side view of the finished tamo: round hoop with a pinched neck, curved handle, bag", EXTRA)


def form(path):
    s = 30
    xmax = BASE[0] / 2
    ytop = RC + T / 2 + KEEPER_GAP + 1.6
    ybot = ytop - BASE[1]
    d = Drawing(int(2 * xmax * s + 420), int((ytop - ybot) * s + 130), 0, 0, s=s)
    d.ox, d.oy = 40 + xmax * s, 80 + ytop * s
    d.text(30, 30, f"Bending form, in plan: {frac(PLY)} ply on a {frac(PLY)} ply base, strap round the outside", "h", "start")
    d.text(30, 50, "the strip stands on edge on the base; keepers and wedges hold it once the strap comes off", "n", "start")
    base = [(-xmax, -ytop), (xmax, -ytop), (xmax, -ybot), (-xmax, -ybot)]
    poly(d, base, "base")
    path_ = strip_path()
    poly(d, flip(form_outline(path_)), "ply")
    d.rect(-W_TONGUE / 2, -YR, W_TONGUE / 2, -(Y_END - 0.5), "hard")
    for sd in (-1, 1):
        poly(d, flip(caul(sd)), "hard")
    poly(d, flip(strip_outline(path_)), "oak")
    strap = offset(path_, T / 2 + 0.06)
    polyline(d, flip(strap), "strap")
    for sd in (-1, 1):
        x = sd * (A + T / 2 + 0.06)
        d.rect(x - 0.35, -(Y_END - 0.05), x + 0.35, -(Y_END - 0.6), "stop")
    for a in KEEPERS:
        poly(d, flip(keeper(a)), "hard")
        poly(d, flip(wedge(a)), "oakd")
    # tip clamp block
    poly(d, flip(keeper(90, 1.5, 0.75)), "hard")
    # clamp across the cauls
    yc = Y_SHOULDER + 1.0
    xc = A + T / 2 + CAUL_W
    d.add(f'<line class="clamp" x1="{d.x(-xc - 0.4):.1f}" y1="{d.y(-yc):.1f}" x2="{d.x(xc + 0.4):.1f}" y2="{d.y(-yc):.1f}"/>')
    for sd in (-1, 1):
        d.add(f'<line class="clamp" x1="{d.x(sd * (xc + 0.4)):.1f}" y1="{d.y(-yc) - 12:.1f}" '
              f'x2="{d.x(sd * (xc + 0.4)):.1f}" y2="{d.y(-yc) + 12:.1f}"/>')
    lx = d.x(xmax) + 18
    d.leader(d.x(0), d.y(-R_IN * 0.4), lx, d.y(-R_IN * 0.4), "form: one layer of ¾″ ply, edge = inside of the hoop", "start")
    d.leader(d.x(0), d.y(-(RC + T / 2 + KEEPER_GAP + 0.4)), lx, d.y(-(RC + 1.6)), "tip block: strip and strap clamped here first", "start")
    k = keeper(0)
    d.leader(d.x(k[2][0]), d.y(-k[2][1]), lx, d.y(-0.6), "keeper (screwed to the base) and wedge", "start")
    d.leader(d.x(RC * math.cos(math.radians(-60)) + 0.25), d.y(-RC * math.sin(math.radians(-60))), lx, d.y(2.4),
             "steel strap on the outside face, end stops at both ends", "start")
    d.leader(d.x(xc), d.y(-(YR - 0.5)), lx, d.y(-(YR - 0.5)), "caul: presses the neck and the leg", "start")
    d.leader(d.x(W_TONGUE / 2), d.y(-(Y_SHOULDER + 0.3)), lx, d.y(-(Y_SHOULDER + 0.3)) + 24,
             f"spacer bar {frac(W_TONGUE)} wide, hardwood (stands in for the tongue)", "start")
    d.leader(d.x(xc + 0.4), d.y(-yc), lx, d.y(-yc) - 6, "one clamp across both cauls", "start")
    d.leader(d.x(A + T / 2 + 0.4), d.y(-(Y_END - 0.3)), lx, d.y(-(Y_END - 0.3)) + 30, "strap end stop", "start")
    d.dim_h(-xmax, xmax, d.y(-ybot) + 30, f"base {frac(BASE[0])} × {frac(BASE[1])}", d.y(-ybot), below=True)
    d.save(path, "Bending form in plan: ply form, keepers and wedges, cauls at the neck, spacer bar, steel strap", EXTRA)


def details(path):
    d = Drawing(1060, 720, 0, 0, s=1)
    d.text(30, 30, "Details", "h", "start")
    # 1. hoop section with the groove, a hole, the cord and the bag's rim, 8:1
    k = 8 * 40
    c = Drawing(0, 0, 200, 230, s=k)
    c.p = d.p
    c.text(60, 64, "Hoop section through a lacing hole, 8:1", "h", "start")
    # radial direction across (x: inside face at -T/2, outside at +T/2), depth vertical
    gx = T / 2 - GROOVE_D
    sec = [(-T / 2, -D / 2), (T / 2, -D / 2), (T / 2, -GROOVE_W / 2), (gx, -GROOVE_W / 2), (gx, GROOVE_W / 2),
           (T / 2, GROOVE_W / 2), (T / 2, D / 2), (-T / 2, D / 2)]
    poly(c, sec, "oak")
    c.rect(-T / 2, -HOLE_D / 2, gx, HOLE_D / 2, "void")
    c.add(f'<path class="cord" d="M{c.x(gx + 0.012):.1f},{c.y(-0.012):.1f} L{c.x(-T / 2 - 0.05):.1f},{c.y(-0.012):.1f} '
          f'q{-0.05 * k:.1f},{0.03 * k:.1f} 0,{0.05 * k:.1f} L{c.x(gx + 0.012):.1f},{c.y(0.035):.1f}"/>')
    c.add(f'<ellipse class="thin" cx="{c.x(-T / 2 - 0.09):.1f}" cy="{c.y(0.012):.1f}" rx="{0.04 * k:.1f}" ry="{0.06 * k:.1f}"/>')
    c.dim_h(-T / 2, T / 2, c.y(-D / 2) - 14, frac(T))
    c.dim_v(-D / 2, D / 2, c.x(T / 2) + 30, frac(D), c.x(T / 2), left=False)
    c.leader(c.x(T / 2 - GROOVE_D / 2), c.y(-GROOVE_W / 2), c.x(T / 2) + 70, c.y(-D / 2) + 10,
             f"groove {frac(GROOVE_W)} × {frac(GROOVE_D)}: cord lies below the surface", "start")
    c.leader(c.x(-0.02), c.y(0), c.x(T / 2) + 70, c.y(0.12), f"hole {frac(HOLE_D)}, groove to inside face", "start")
    c.leader(c.x(-T / 2 - 0.12), c.y(0.06), c.x(-T / 2) - 30, c.y(D / 2) + 34, "bag rim, 50 lb Dacron", "start")
    c.text(c.x(-T / 2) - 20, c.y(-D / 2) - 30, "inside (bag)", "n", "middle")
    c.text(c.x(T / 2) + 6, c.y(-D / 2) - 30, "outside", "n", "start")

    # 2. throat section A-A through legs + tongue, 4:1
    k2 = 4 * 40
    e = Drawing(0, 0, 200, 560, s=k2)
    e.p = d.p
    e.text(60, 420, "Section through the joint, 4:1", "h", "start")
    x0 = W_TONGUE / 2
    e.rect(-x0, -D / 2, x0, D / 2, "oakd")
    e.rect(-x0 - T, -D / 2, -x0, D / 2, "oak")
    e.rect(x0, -D / 2, x0 + T, D / 2, "oak")
    e.add(f'<rect class="wrap" x="{e.x(-x0 - T - 0.03):.1f}" y="{e.y(-D / 2 - 0.03):.1f}" '
          f'width="{(2 * (x0 + T) + 0.06) * k2:.1f}" height="{0.03 * k2:.1f}"/>')
    e.add(f'<rect class="wrap" x="{e.x(-x0 - T - 0.03):.1f}" y="{e.y(D / 2):.1f}" '
          f'width="{(2 * (x0 + T) + 0.06) * k2:.1f}" height="{0.03 * k2:.1f}"/>')
    e.add(f'<rect class="void" x="{e.x(-x0 - T):.1f}" y="{e.y(-PINS[2] / 2):.1f}" '
          f'width="{2 * (x0 + T) * k2:.1f}" height="{PINS[2] * k2:.1f}" style="stroke-dasharray:3 2"/>')
    e.dim_h(-x0 - T, x0 + T, e.y(D / 2) + 28, f"{frac(W_TONGUE + 2 * T)}", None, below=True)
    e.dim_h(-x0, x0, e.y(-D / 2) - 14, f"tongue {frac(W_TONGUE)}")
    e.dim_v(-D / 2, D / 2, e.x(x0 + T) + 26, frac(D), e.x(x0 + T), left=False)
    e.leader(e.x(x0 + T / 2), e.y(D / 4), e.x(x0 + T) + 50, e.y(D / 2) + 30, "leg (the hoop's end)", "start")
    e.leader(e.x(-x0 - T / 2), e.y(0), e.x(-x0 - T) + 10, e.y(D / 2) + 64, f"{frac(PINS[2])} dowel, two of them", "start")
    e.leader(e.x(0), e.y(-D / 2 - 0.02), e.x(x0 + T) + 50, e.y(-D / 2) - 20, "thread wrap, varnished", "start")

    # 3. grip sections at the stations, 2:1
    k3 = 2 * 40
    x = 560
    d.text(x, 64, "Grip sections at the stations, 2:1 (width across, depth up)", "h", "start")
    for i, (name, s_, w, dd) in enumerate(STATIONS):
        cx = x + 50 + (i % 3) * 160
        cy = 160 + (i // 3) * 170
        g = Drawing(0, 0, cx, cy, s=k3)
        g.p = d.p
        if name == "A":
            g.rect(-w / 2, -dd / 2, w / 2, dd / 2, "oakd")
        else:
            poly(g, section(w, dd), "oakd")
        g.text(cx, cy + dd / 2 * k3 + 22, f"{name}: s = {frac(s_)}", "t")
        g.text(cx, cy + dd / 2 * k3 + 38, f"{frac(w)} × {frac(dd)}", "n")
        g.text(cx, cy + dd / 2 * k3 + 53, f"{girth(w, dd):.2f}″ round" if name != "A" else "legs + tongue", "n")
    d.text(x, 520, "s is measured along the centreline from the shoulder. A is where the legs end;", "n", "start")
    d.text(x, 536, f"E is the butt, {frac(GRIP_L)} from it. The section is a superellipse (n = {SECTION_N:g}):", "n", "start")
    d.text(x, 552, "fuller than an ellipse, so it does not turn in the hand.", "n", "start")
    d.save(path, "Hoop section with groove, hole and cord; section through the leg and tongue joint; grip sections", EXTRA)


def form_template(path):
    """1:1 template for the bending form, with the strip, the cauls, the spacer and the hole
    stations. Tile with print_tiles.py --ppi 40 --grid."""
    s = 40
    xmax = RC + T / 2 + KEEPER_GAP + 1.0
    ytop = RC + T / 2 + KEEPER_GAP + 1.0
    ybot = Y_END - 1.0
    d = Drawing(int(2 * xmax * s + 80), int((ytop - ybot) * s + 80), 0, 0, s=s)
    d.ox, d.oy = 40 + xmax * s, 40 + ytop * s
    path_ = strip_path()
    poly(d, flip(form_outline(path_)), "cut")
    poly(d, flip(strip_outline(path_)), "thin")
    d.rect(-W_TONGUE / 2, -YR, W_TONGUE / 2, -(Y_END - 0.5), "cut")
    for sd in (-1, 1):
        poly(d, flip(caul(sd)), "cut")
    for a in KEEPERS:
        poly(d, flip(keeper(a)), "thin")
    poly(d, flip(keeper(90, 1.5, 0.75)), "thin")
    for i, (x, y, nx, ny) in enumerate(sorted(holes(path_), key=lambda q: math.atan2(q[0], q[1]))):
        o = (x + nx * (T / 2), y + ny * (T / 2))
        q = (x + nx * (T / 2 + 0.22), y + ny * (T / 2 + 0.22))
        d.add(f'<line class="tick" x1="{d.x(o[0]):.1f}" y1="{d.y(-o[1]):.1f}" x2="{d.x(q[0]):.1f}" y2="{d.y(-q[1]):.1f}"/>')
    for y in (YR, Y_SHOULDER):
        d.add(f'<line class="cl" x1="{d.x(-A - 1.2):.1f}" y1="{d.y(-y):.1f}" x2="{d.x(A + 1.2):.1f}" y2="{d.y(-y):.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-ytop + 0.3):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-ybot - 0.3):.1f}"/>')
    d.text(d.x(0), d.y(-R_IN * 0.55), "Tamo bending form, full size", "h")
    d.text(d.x(0), d.y(-R_IN * 0.55) + 18, "solid: cut lines (form, cauls, spacer bar)", "n")
    d.text(d.x(0), d.y(-R_IN * 0.55) + 34, "thin: the strip and the keepers", "n")
    d.text(d.x(0), d.y(-R_IN * 0.55) + 50, f"red ticks: {2 * N_HALF} lacing holes, {PITCH:.3f}″ apart", "n")
    d.text(d.x(0), d.y(-R_IN * 0.55) + 66, "print at 100 % and check the scale bar", "n")
    d.text(d.x(A + 1.3), d.y(-YR) + 4, "throat", "n", "start")
    d.text(d.x(A + 1.3), d.y(-Y_SHOULDER) + 4, "shoulder: cut the legs here", "n", "start")
    d.save(path, "Full-size bending form template with cauls, spacer bar, strip outline and lacing hole stations", EXTRA)


def handle_template(path):
    """1:1 side and plan profiles of the handle, both on the blank's outline. Tile with --ppi 40."""
    s = 40
    bw, bd, bl = BLANK
    d = Drawing(int((bl + 2) * s), int((bd + bw + 4.6) * s), 0, 0, s=s)
    u0 = -LEG - 0.5
    # side profile on the blank's deep face; the tongue sits near one edge so the grip can rise
    zc = -(bd / 2) + D / 2 + 0.3
    d.ox, d.oy = s * (1 - u0), s * (1.2 + bd / 2)
    d.text(d.x(u0), d.y(-bd / 2) - 12, f"SIDE PROFILE, on the {frac(BLANK[1])} face: grip curves away from the bag", "h", "start")
    d.rect(u0, -bd / 2, u0 + bl, bd / 2, "thin")
    side = [(u, -(z + zc)) for u, z in side_outline()]
    poly(d, side, "cut")
    for name, s_, w, dd in STATIONS:
        u, z, p = centre(s_)
        h = dd / 2 + 0.15
        d.line(u + math.sin(p) * h, -(z + zc) - math.cos(p) * h, u - math.sin(p) * h, -(z + zc) + math.cos(p) * h, "tick")
        d.text(d.x(u - math.sin(p) * h), d.y(-(z + zc) + math.cos(p) * h) + 13, name, "nb")
    u, z, p = centre(LANYARD[0])
    d.add(f'<circle class="cut" cx="{d.x(u):.1f}" cy="{d.y(-(z + zc)):.1f}" r="{LANYARD[1] / 2 * s:.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(u0):.1f}" y1="{d.y(-zc):.1f}" x2="{d.x(0.8):.1f}" y2="{d.y(-zc):.1f}"/>')
    d.text(d.x(-LEG / 2), d.y(-zc) - D / 2 * s - 6, f"tongue, {frac(D)} deep", "n")
    # plan profile below
    oy2 = s * (1.2 + bd + 1.6 + bw / 2)
    p_ = Drawing(0, 0, d.ox, oy2, s=s)
    p_.p = d.p
    p_.text(p_.x(u0), p_.y(-bw / 2) - 12, f"PLAN PROFILE, on the {frac(BLANK[0])} face, after the side cut with offcuts taped back", "h", "start")
    p_.rect(u0, -bw / 2, u0 + bl, bw / 2, "thin")
    poly(p_, plan_outline(), "cut")
    for name, s_, w, dd in STATIONS:
        u = centre(s_)[0]
        p_.line(u, -w / 2 - 0.15, u, w / 2 + 0.15, "tick")
        if name != "A":
            p_.text(p_.x(u), p_.y(w / 2 + 0.15) + 13, name, "nb")
    for ps in PINS[:2]:
        p_.add(f'<line class="cl" x1="{p_.x(ps):.1f}" y1="{p_.y(-W_TONGUE / 2 - 0.3):.1f}" '
               f'x2="{p_.x(ps):.1f}" y2="{p_.y(W_TONGUE / 2 + 0.3):.1f}"/>')
    p_.text(p_.x(-LEG / 2), p_.y(W_TONGUE / 2) + 14, f"tongue {frac(W_TONGUE)} wide", "n")
    p_.text(p_.x(-LEG / 2), p_.y(W_TONGUE / 2) + 28, "dowels at the dash-dot lines", "n")
    p_.text(p_.x(0.1), p_.y(bw / 2) + 34, "A: shoulder, the legs butt here", "n", "start")
    p_.text(p_.x(u0), p_.y(bw / 2) + 62,
            f"Tamo handle, full size. Blank {frac(bw)} × {frac(bd)} × {frac(bl)}, white oak, grain along it.", "n", "start")
    p_.text(p_.x(u0), p_.y(bw / 2) + 78, "Print at 100 % and check the scale bar.", "n", "start")
    d.save(path, "Full-size handle templates: side profile with the curve and plan profile with the tongue", EXTRA)


def report():
    hoop_v, handle_v = volumes()
    g = (hoop_v + handle_v) * 16.387 * WOOD
    _, ze, _ = centre(GRIP_L)
    print(f"bag rim {BAG_RIM:g} in -> R_IN {R_IN:.4f} ({frac(R_IN)}); inside perimeter {inside_perimeter(R_IN):.2f} in")
    print(f"hoop inside {2 * R_IN:.3f} wide, {R_IN - YR:.3f} tip to throat; outside {2 * (RC + T / 2):.3f} wide")
    print(f"throat y {YR:.3f}; head arc {math.degrees(math.pi + 2 * TH):.1f} deg, neck reverse {math.degrees(TH):.1f} deg each")
    print(f"bend ratios R/t: head {RC / T:.1f}, neck {R_REV / T:.1f} (centreline over thickness)")
    print(f"strip centreline: head {L_MAIN:.2f}, necks 2 x {L_REV:.2f}, legs 2 x {LEG:g}, allowance 2 x {END_ALLOW:g}"
          f" -> cut {STRIP_L:.2f} in ({frac(STRIP_L)})")
    print(f"holes: {2 * N_HALF} at {PITCH:.3f} in on the centreline; last one {HOLE_END} in above the throat")
    print(f"handle: {HANDLE_L:g} in, grip {GRIP_L:g} in on R {RH:.2f} through {SWEEP:g} deg; butt offset {ze:.2f} in; "
          f"plan length of grip {centre(GRIP_L)[0]:.2f}")
    for name, s_, w, dd in STATIONS:
        print(f"  station {name}: s {s_:.2f}  {w:.3f} x {dd:.3f}  girth {girth(w, dd):.2f}")
    print(f"overall length tip to butt (plan) {RC + T / 2 - (Y_SHOULDER - centre(GRIP_L)[0]):.2f} in")
    print(f"wood: hoop {hoop_v:.2f} cu in, handle {handle_v:.2f} cu in, frame about {g:.0f} g ({g / 28.35:.1f} oz) at {WOOD}")


def main():
    os.makedirs(OUT, exist_ok=True)
    assert abs(inside_perimeter(R_IN) - BAG_RIM) < 0.5, "hoop perimeter does not match the bag's rim"
    assert R_REV / T >= 20 and RC / T >= 20, "bend tighter than 20 x thickness: the unstrapped neck may crack"
    assert HOLE_D < D / 3 and GROOVE_D < T / 3, "groove or hole leaves too little wood in the strip"
    assert 0.75 <= PITCH <= 1.25, "lacing pitch out of range: change HOLE_PITCH"
    assert abs(STATIONS[0][2] - (W_TONGUE + 2 * T)) < 1e-9 and STATIONS[0][3] == D, "station A must equal legs + tongue"
    assert Y_END - 0.6 > RC + T / 2 + KEEPER_GAP + 1.6 - BASE[1] and RC + 2 < BASE[0] / 2, "form does not fit its base"
    assert LEG < HANDLE_L - 5.5, "grip too short for a hand"
    bw, bd, bl = BLANK
    side = side_outline()
    zc = -(bd / 2) + D / 2 + 0.3
    assert all(-bd / 2 < z + zc < bd / 2 for _, z in side), "side profile does not fit the blank's depth"
    assert max(w for _, _, w, _ in STATIONS) < bw - 0.1, "plan profile does not fit the blank's width"
    assert all(PINS[0] > -LEG + 0.4 and p < -0.4 for p in PINS[:2]), "dowels must sit in the tongue, clear of the ends"
    w = lambda n: os.path.join(OUT, n)
    overview(w("tamo-net-overview.svg"))
    form(w("tamo-net-form.svg"))
    details(w("tamo-net-details.svg"))
    form_template(w("tamo-net-form-template.svg"))
    handle_template(w("tamo-net-handle-template.svg"))
    report()


if __name__ == "__main__":
    main()
