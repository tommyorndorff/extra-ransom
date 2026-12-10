#!/usr/bin/env python3
"""Drawings for a barrel-sauna backrest, a hook-on headrest, and an outdoor foot pad (duckboard).

The benches in a 6 ft barrel run along its length, so you lean back against the CURVED wall.
Above the bench that wall first bows away from you (to the barrel's widest point) and then
curves back toward your head. The backrest's two ribs are cut so their back edges follow
that circle, and their front edges carry slats on a reclined line with a lumbar bulge. That
moves you forward off the wall far enough that your head has room. The headrest hooks over
the backrest's top slat and leans on the wall where it curves back in.

Usage: python3 tools/woodworking/sauna_backrest_drawings.py
Writes public/static/woodworking/sauna-*.svg and prints the numbers the page quotes.
Section coordinates: x = horizontal distance from the barrel's axis toward the wall you lean
on, h = height above the bench top. Inches. MEASURE YOUR SAUNA (see the page) and set
R_IN and C before cutting; everything else follows from them.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from water_filter_stand_drawings import Iso, frac, shade
from meditation_bench_drawings import extrude_x

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- the sauna (measure yours) -------------------------------------------------------
R_IN = 34.625        # inside radius: 72" outside diameter less 1 3/8" staves (maker figure for the Pinnacle; est.)
C = 14.5             # barrel axis height above the bench top (est.; see the page for how to measure it)
BENCH_D = 16.0       # bench depth, front edge to the wall (maker lists 16-18"; est.)
BENCH_T = 1.5        # bench board thickness, for the drawing only (est.)

# ---- backrest (chosen) ---------------------------------------------------------------
S0 = 4.5             # slat face in front of the wall at bench level
RECLINE = 8.0        # degrees back from vertical
LUMB, L0, L1 = 0.75, 3.0, 13.0   # lumbar bulge: forward this much, between these heights
ST = 0.75            # slat thickness
SW = 2.5             # backrest slat width
GAP = 0.375          # between slats
N_SLAT = 7
SLAT_START = 1.0     # bottom slat's lower edge above the bench
BR_W = 20.0          # backrest width (slat length)
RIB_T = 1.5          # rib thickness (cedar 2x)
RIB_IN = 1.5         # rib outside face in from the slat ends
RIB_MAX = 4.25       # rib never deeper than this: where the wall bows away, the rib's back stands off it (fits a 2x6)

# ---- headrest (chosen) ---------------------------------------------------------------
HEAD_FWD = 1.5       # headrest face in front of the backrest's line at its bottom slat
HEAD_GAP = 3.25      # open neck space between the backrest's top slat and the headrest's bottom slat
H_SW, H_N = 2.0, 3   # headrest slats: width, count
HR_W = 12.0          # headrest width
HRIB_T = 0.75        # headrest rib thickness (cedar 1x)
HRIB_IN = 1.5        # headrest rib outside face in from the slat ends
HOOK_D = 2.0         # tongue reaches this far down behind the backrest's top slat

# ---- foot pad (chosen) ---------------------------------------------------------------
FP_W, FP_L = 24.0, 32.0          # slat length (across) and pad depth (the way you walk)
FP_ST, FP_SW, FP_GAP = 0.75, 2.5, 0.375
FP_BT, FP_BH = 1.5, 2.5          # battens: width, height (on edge)
FP_NB = 3
FP_BIN = 2.0                     # outer battens in from the slat ends

DENS = {"cedar": 0.0134, "white oak": 0.0272}   # lb per cubic inch, air-dry (est.)

EXTRA = """
<style>
  .wall{fill:#efe6d8;stroke:#7a5a3a;stroke-width:1.6}
  .bench{fill:#e4cfa8;stroke:#6b5136;stroke-width:1.2}
  .ced{fill:#e3b48a;stroke:#5a3a22;stroke-width:1.2}
  .cedl{fill:#efcaa4;stroke:#5a3a22;stroke-width:1.2}
  .oak{fill:#d8bc8c;stroke:#4a3320;stroke-width:1.2}
  .ghost{fill:none;stroke:#8a8a8a;stroke-width:1.2;stroke-dasharray:6 4}
  .screw{fill:#fff;stroke:#4a3320;stroke-width:1}
  .angt{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""


# ======================================================================================
# geometry
# ======================================================================================
def wall(h):
    """x of the barrel wall at height h above the bench."""
    return math.sqrt(R_IN ** 2 - (h - C) ** 2)


X0 = wall(0) - S0
TA = math.tan(math.radians(RECLINE))


def backline(h):
    return X0 + h * TA


def lumbar(h):
    return LUMB * math.sin(math.pi * (h - L0) / (L1 - L0)) if L0 < h < L1 else 0.0


def face(h):
    """Backrest slat face (front surface), x at height h."""
    return backline(h) - lumbar(h)


def walk(f, h0, length, n=400):
    """Height reached after walking `length` along the curve x = f(h), starting at h0."""
    h, s, dh = h0, 0.0, 0.01
    while s < length:
        s += math.hypot(f(h + dh) - f(h), dh)
        h += dh
    return h


def slat_spans(f, h0, w, gap, n):
    spans, h = [], h0
    for _ in range(n):
        h1 = walk(f, h, w)
        spans.append((h, h1))
        h = walk(f, h1, gap)
    return spans


def slat_poly(f, a, b):
    """Section of a flat slat whose front face is the chord of the curve from h=a to h=b."""
    p, q = (f(a), a), (f(b), b)
    dx, dh = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dh)
    nx, nh = dh / L, -dx / L                 # normal toward the wall (+x)
    return [p, q, (q[0] + nx * ST, q[1] + nh * ST), (p[0] + nx * ST, p[1] + nh * ST)]


BR_SPANS = slat_spans(face, SLAT_START, SW, GAP, N_SLAT)
H_TOP = BR_SPANS[-1][1]                      # top of the backrest


def rib_front(h):
    return face(h) + ST


def rib_poly(n=60):
    """Backrest rib: front edge carries the slats, back edge is the wall, flat foot on the bench."""
    front = [(rib_front(H_TOP * i / n), H_TOP * i / n) for i in range(n + 1)]
    back = [(rib_back(H_TOP * i / n), H_TOP * i / n) for i in range(n, -1, -1)]
    return front + back


def rib_back(h):
    """The wall, except where it bows away: there the rib stops RIB_MAX behind its front edge."""
    return min(wall(h), rib_front(h) + RIB_MAX)


def contact():
    """Height ranges where the rib's back bears on the wall."""
    hs = [H_TOP * i / 400 for i in range(401)]
    on = [h for h in hs if wall(h) <= rib_front(h) + RIB_MAX + 1e-9]
    lo = [h for h in on if h < C]
    hi = [h for h in on if h >= C]
    return (min(lo), max(lo)) if lo else None, (min(hi), max(hi)) if hi else None


HS_H0 = H_TOP + HEAD_GAP                     # headrest bottom slat, lower edge


def hface(h):
    """Headrest face: plumb, HEAD_FWD in front of the backrest line at its bottom slat."""
    return backline(HS_H0) - HEAD_FWD


HR_SPANS = slat_spans(hface, HS_H0, H_SW, GAP, H_N)
HR_TOP = HR_SPANS[-1][1]


def hrib_poly(n=40):
    """Headrest rib: a tongue behind the backrest's top slat, a ledge that sits on that slat,
    a plumb front carrying the head slats, and a back edge on the wall."""
    tb = H_TOP - HOOK_D
    pts = [(rib_front(tb + (H_TOP - tb) * i / n), tb + (H_TOP - tb) * i / n) for i in range(n + 1)]
    pts.append((hface(0) + ST, H_TOP))
    pts.append((hface(0) + ST, HR_TOP))
    pts += [(wall(HR_TOP - (HR_TOP - tb) * i / n), HR_TOP - (HR_TOP - tb) * i / n) for i in range(n + 1)]
    return pts


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def slim(poly):
    """Turn a part to its narrowest orientation (grain along its length); return (angle, length, width)."""
    best = None
    for k in range(0, 1800):
        a = math.radians(k / 10)
        ca, sa = math.cos(a), math.sin(a)
        xs = [x * ca - h * sa for x, h in poly]
        hs = [x * sa + h * ca for x, h in poly]
        w, L = max(xs) - min(xs), max(hs) - min(hs)
        if best is None or w < best[2]:
            best = (a, L, w)
    return best


def rib_depth(h):
    return rib_back(h) - rib_front(h)


def hrib_depth(h):
    return wall(h) - (hface(h) + ST)


FP_N = int((FP_L + FP_GAP) // (FP_SW + FP_GAP))
FP_LL = FP_N * FP_SW + (FP_N - 1) * FP_GAP   # actual pad depth


# ======================================================================================
# drawings
# ======================================================================================
def section(path):
    s = 16
    top = HR_TOP + 4
    d = Drawing(1060, 860, 0, 0, s=s)
    ox = lambda x: 430 + (x - 20) * s
    oy = lambda h: 70 + (top - h) * s
    d.text(20, 30, f"Section across the barrel, your side — 1 in = {s} px. Wall: {frac(2 * R_IN)} inside diameter (est.)", "h", "start")
    # wall band (stave), from below the bench to above the headrest
    hs = [(-C + 0.2) + i * (top + C - 0.4) / 120 for i in range(121)]
    hs = [h for h in hs if abs(h - C) < R_IN]
    inner = [(wall(h), h) for h in hs]
    outer = [(math.sqrt((R_IN + 1.375) ** 2 - (h - C) ** 2), h) for h in reversed(hs)]
    d.add('<polygon class="wall" points="' + " ".join(f"{ox(x):.1f},{oy(h):.1f}" for x, h in inner + outer) + '"/>')
    # bench
    bx1 = wall(0)
    d.add(f'<rect class="bench" x="{ox(bx1 - BENCH_D):.1f}" y="{oy(0):.1f}" width="{BENCH_D * s:.1f}" height="{BENCH_T * s:.1f}"/>')
    # backrest rib and slats, headrest rib and slats
    poly = lambda pts, cls: d.add(f'<polygon class="{cls}" points="' + " ".join(f"{ox(x):.1f},{oy(h):.1f}" for x, h in pts) + '"/>')
    poly(rib_poly(), "ced")
    for a, b in BR_SPANS:
        poly(slat_poly(face, a, b), "cedl")
    poly(hrib_poly(), "ced")
    for a, b in HR_SPANS:
        poly(slat_poly(hface, a, b), "cedl")
    # ghost sitter: back line and head
    gx = lambda h: face(h) - 0.1
    d.add('<polyline class="ghost" points="' + " ".join(f"{ox(gx(h)):.1f},{oy(h):.1f}" for h in [i * H_TOP / 30 for i in range(31)]) + '"/>')
    hc_x, hc_h = hface(0) - 3.9, HR_SPANS[1][0] + 2.5
    d.add(f'<ellipse class="ghost" cx="{ox(hc_x):.1f}" cy="{oy(hc_h):.1f}" rx="{3.9 * s:.1f}" ry="{4.6 * s:.1f}"/>')
    # barrel axis mark
    d.add(f'<line class="ghost" x1="{ox(20):.1f}" y1="{oy(C):.1f}" x2="{ox(R_IN + 2):.1f}" y2="{oy(C):.1f}"/>')
    d.text(ox(20) - 4, oy(C) + 4, "barrel axis height", "n", "end")
    # dimensions (drawn by hand: this view has its own origin)
    def vdim(h0, h1, px):
        d.add(f'<line class="dim" x1="{px:.1f}" y1="{oy(h0):.1f}" x2="{px:.1f}" y2="{oy(h1):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    def hdim(x0, x1, py):
        d.add(f'<line class="dim" x1="{ox(x0):.1f}" y1="{py:.1f}" x2="{ox(x1):.1f}" y2="{py:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    vdim(0, C, ox(R_IN + 3.0))
    d.add(f'<text class="t" x="{ox(R_IN + 3.3):.1f}" y="{oy(C / 2) + 4:.1f}">{frac(C)} bench top to axis (measure)</text>')
    py = oy(-BENCH_T) + 30
    hdim(face(0), wall(0), py)
    for x in (face(0), wall(0)):
        d.add(f'<line class="ext" x1="{ox(x):.1f}" y1="{oy(0):.1f}" x2="{ox(x):.1f}" y2="{py + 4:.1f}"/>')
    d.text(ox(face(0)) - 6, py + 4, f"{frac(S0)} off the wall at the bench", "t", "end")
    vdim(0, H_TOP, ox(face(0) - 2.4))
    d.text(ox(face(0) - 2.6), oy(H_TOP / 2) + 4, f"backrest {frac(H_TOP)}", "t", "end")
    for h in (0, H_TOP):
        d.add(f'<line class="ext" x1="{ox(face(0) - 2.6):.1f}" y1="{oy(h):.1f}" x2="{ox(face(h)):.1f}" y2="{oy(h):.1f}"/>')
    vdim(HS_H0, HR_TOP, ox(hface(0) - 9.5))
    for h in (HS_H0, HR_TOP):
        d.add(f'<line class="ext" x1="{ox(hface(0) - 9.7):.1f}" y1="{oy(h):.1f}" x2="{ox(hface(0)):.1f}" y2="{oy(h):.1f}"/>')
    d.text(ox(hface(0) - 9.8), oy((HS_H0 + HR_TOP) / 2) + 4, f"head slats {frac(HS_H0)}–{frac(HR_TOP)} up", "t", "end")
    d.add(f'<text class="angt" x="{ox(face(H_TOP / 2) - 5):.1f}" y="{oy(H_TOP * 0.75):.1f}" text-anchor="end">{RECLINE:g}° recline</text>')
    d.text(ox(face(8) - 5), oy(8) + 4, f"{frac(LUMB)} lumbar bulge", "n", "end")
    d.leader(ox(rib_back(H_TOP / 2)) - 2, oy(H_TOP / 2), ox(R_IN + 3.6), oy(H_TOP / 2 + 7), "rib back follows the wall, standing off where it bows away", "start")
    d.leader(ox(rib_front(H_TOP) + 0.6), oy(H_TOP - 0.8), ox(R_IN + 3.6), oy(H_TOP + 3), "headrest tongue hooks behind the top slat", "start")
    d.text(ox(bx1 - BENCH_D / 2), oy(-BENCH_T) + 18, f"bench, {frac(BENCH_D)} deep (est.)", "n")
    d.text(ox(20) - 60, oy(-BENCH_T) + 70,
           f"Dashed: a sitter's back and head. Seat left in front of the backrest: about {frac(BENCH_D - S0)}.", "n", "start")
    d.save(path, "Section across the barrel: the backrest rib follows the curved wall, its slats recline 8 degrees with a lumbar bulge, and the headrest hooks over the top slat", EXTRA)


def rib_template(path, head=False):
    """1:1 template of a rib, drawn as it stands in the sauna (front to the left)."""
    s = 48
    poly = hrib_poly() if head else rib_poly()
    xs, hs = [x for x, _ in poly], [h for _, h in poly]
    x0, h1 = min(xs) - 2.5, max(hs) + 1.0
    w = max((max(xs) - x0 + 2.0) * s, 820)
    hgt = (h1 - min(hs) + 4.0) * s
    d = Drawing(int(w), int(hgt), 0, 0, s=s)
    ox = lambda x: (x - x0) * s
    oy = lambda h: 60 + (h1 - h) * s
    name = "Headrest rib" if head else "Backrest rib"
    d.text(16, 28, f"{name} (make 2) — 1 in = {s} px, print 1:1", "h", "start")
    d.text(16, 46, "Front (slats) on the left, wall side on the right, as it stands", "n", "start")
    d.add('<polygon class="ced" points="' + " ".join(f"{ox(x):.1f},{oy(h):.1f}" for x, h in poly) + '"/>')
    # 1" grid
    gx0, gx1 = math.floor(x0), math.ceil(max(xs) + 1)
    for gx in range(gx0, gx1 + 1):
        d.add(f'<line x1="{ox(gx):.1f}" y1="{oy(h1):.1f}" x2="{ox(gx):.1f}" y2="{oy(min(hs) - 0.5):.1f}" stroke="#d9e3ef" stroke-width=".6"/>')
    for gh in range(math.floor(min(hs) - 0.5), math.ceil(h1) + 1):
        d.add(f'<line x1="{ox(gx0):.1f}" y1="{oy(gh):.1f}" x2="{ox(gx1):.1f}" y2="{oy(gh):.1f}" stroke="#d9e3ef" stroke-width=".6"/>')
    d.add('<polygon class="ced" fill-opacity=".85" points="' + " ".join(f"{ox(x):.1f},{oy(h):.1f}" for x, h in poly) + '"/>')
    f = hface if head else face
    spans = HR_SPANS if head else BR_SPANS
    for a, b in spans:
        sp = slat_poly(f, a, b)
        d.add('<polygon class="ghost" points="' + " ".join(f"{ox(x):.1f},{oy(h):.1f}" for x, h in sp) + '"/>')
        m = (a + b) / 2
        d.add(f'<circle class="screw" cx="{ox(f(m) + ST + 0.55):.1f}" cy="{oy(m):.1f}" r="4"/>')
    if not head:
        d.text(ox(wall(0)) - 4, oy(0) + 18, "foot: flat on the bench", "n", "end")
        (a0, a1), (b0, b1) = contact()
        d.text(16, hgt - 50, f"Back edge bears on the wall {frac(a0)}–{frac(a1)} and {frac(b0)}–{frac(b1)} above the bench, and stands off it in between.", "n", "start")
        d.text(ox(rib_front(H_TOP)), oy(H_TOP) - 8, "top", "n", "start")
    else:
        d.text(ox(hface(0) + ST) + 4, oy(H_TOP) + 16, "ledge: sits on the backrest's top slat", "n", "start")
        d.text(ox(rib_front(H_TOP - HOOK_D)) + 4, oy(H_TOP - HOOK_D) + 16, "tongue", "n", "start")
    d.text(16, hgt - 34, "Dashed: the slats. Circles: screw positions (stainless, from the slat face, counterbored and plugged).", "n", "start")
    d.text(16, hgt - 18, "Grid: 1 inch. Check one printed square with a ruler; cut a cardboard copy and try it against your wall first.", "n", "start")
    d.save(path, f"{name} template: front edge carries the slats, back edge follows the barrel wall", EXTRA)
    return s


def front_view(path):
    s = 18
    d = Drawing(620, 760, 0, 0, s=s)
    ox = lambda x: 120 + x * s
    oy = lambda h: 60 + (HR_TOP + 1 - h) * s
    d.text(20, 30, f"Backrest and headrest, seen from the front — 1 in = {s} px (heights along the slope)", "h", "start")
    for x0 in (RIB_IN, BR_W - RIB_IN - RIB_T):
        d.add(f'<rect class="hid" x="{ox(x0):.1f}" y="{oy(H_TOP):.1f}" width="{RIB_T * s:.1f}" height="{H_TOP * s:.1f}"/>')
    for a, b in BR_SPANS:
        d.add(f'<rect class="cedl" x="{ox(0):.1f}" y="{oy(b):.1f}" width="{BR_W * s:.1f}" height="{(b - a) * s:.1f}" rx="3"/>')
    hx = (BR_W - HR_W) / 2
    for x0 in (hx + HRIB_IN, hx + HR_W - HRIB_IN - HRIB_T):
        d.add(f'<rect class="ced" x="{ox(x0):.1f}" y="{oy(HR_TOP):.1f}" width="{HRIB_T * s:.1f}" height="{(HR_TOP - H_TOP) * s:.1f}"/>')
    for a, b in HR_SPANS:
        d.add(f'<rect class="cedl" x="{ox(hx):.1f}" y="{oy(b):.1f}" width="{HR_W * s:.1f}" height="{(b - a) * s:.1f}" rx="3"/>')
    d.dim_h(0, BR_W, oy(0) + 30, f"backrest {frac(BR_W)}", pyo=oy(BR_SPANS[0][0]))
    d.dim_h(hx, hx + HR_W, oy(HR_TOP) - 14, f"headrest {frac(HR_W)}", pyo=oy(HR_TOP))
    gap_in = BR_W - 2 * (RIB_IN + RIB_T)
    d.text(ox(BR_W / 2), oy(0) + 62, f"backrest ribs dashed, {frac(RIB_IN)} in from the ends; {frac(gap_in)} between them,", "n")
    d.text(ox(BR_W / 2), oy(0) + 78, f"so the headrest slides about {frac((gap_in - (HR_W - 2 * HRIB_IN)) / 2)} each way to centre on you", "n")
    d.save(path, "Front view: seven backrest slats on two ribs, the headrest's three slats on two thin ribs above", EXTRA)


def foot_pad(path):
    s = 16
    d = Drawing(1000, 660, 70, 80, s=s)
    ox, oy = d.x, d.y
    d.text(20, 30, f"Outdoor foot pad — plan, and section across the slats — 1 in = {s} px", "h", "start")
    bxs = [FP_BIN + i * (FP_W - 2 * FP_BIN - FP_BT) / (FP_NB - 1) for i in range(FP_NB)]
    for bx in bxs:
        d.add(f'<rect class="hid" x="{ox(bx):.1f}" y="{oy(0):.1f}" width="{FP_BT * s:.1f}" height="{FP_LL * s:.1f}"/>')
    y = 0.0
    for i in range(FP_N):
        d.add(f'<rect class="oak" fill-opacity=".9" x="{ox(0):.1f}" y="{oy(y):.1f}" width="{FP_W * s:.1f}" height="{FP_SW * s:.1f}" rx="2"/>')
        for bx in bxs:
            for dy in (0.7, FP_SW - 0.7):
                d.add(f'<circle class="screw" cx="{ox(bx + FP_BT / 2):.1f}" cy="{oy(y + dy):.1f}" r="2.5"/>')
        y += FP_SW + FP_GAP
    d.dim_h(0, FP_W, oy(0) - 14, f"{frac(FP_W)}", pyo=oy(0))
    d.dim_v(0, FP_LL, ox(0) - 18, f"{frac(FP_LL)}", pxo=ox(0))
    d.text(ox(FP_W) + 16, oy(2), f"{FP_N} slats, {frac(FP_ST)} × {frac(FP_SW)} × {frac(FP_W)}", "n", "start")
    d.text(ox(FP_W) + 16, oy(3.2), f"{frac(FP_GAP)} gaps for drainage", "n", "start")
    d.text(ox(FP_W) + 16, oy(4.4), f"{FP_NB} battens (dashed), {frac(FP_BT)} × {frac(FP_BH)} on edge × {frac(FP_LL)}", "n", "start")
    d.text(ox(FP_W) + 16, oy(5.6), "2 stainless screws per slat per batten", "n", "start")
    # section across the slats (looking along a slat)
    sx = lambda y: 520 + y * 13
    sy = lambda z: 560 - z * 13
    d.text(500, 470, "Section along a batten (1 in = 13 px)", "h", "start")
    d.add(f'<rect class="oak" x="{sx(0):.1f}" y="{sy(FP_BH):.1f}" width="{FP_LL * 13:.1f}" height="{FP_BH * 13:.1f}"/>')
    y = 0.0
    for i in range(FP_N):
        d.add(f'<rect class="oak" x="{sx(y):.1f}" y="{sy(FP_BH + FP_ST):.1f}" width="{FP_SW * 13:.1f}" height="{FP_ST * 13:.1f}" rx="2"/>')
        y += FP_SW + FP_GAP
    d.add(f'<line class="floor" x1="{sx(-1):.1f}" y1="{sy(0):.1f}" x2="{sx(FP_LL + 1):.1f}" y2="{sy(0):.1f}"/>')
    d.text(sx(FP_LL / 2), sy(0) + 20, f"{frac(FP_BH + FP_ST)} tall; set it on gravel or three pavers, not bare dirt", "n")
    d.save(path, "Outdoor foot pad: slats with drainage gaps on three battens set on edge", EXTRA)


def render(path):
    iso = Iso(640, 640, 250, 470, 13)
    ced, cedl, wallc = "#d9a06a", "#e9be8e", "#efe2cc"
    yb = lambda pts: [(30 - x, h) for x, h in pts]        # depth back from a line 30" from the axis: front toward the viewer
    # a strip of bench
    iso.box(-4, BR_W + 4, -(30 - (wall(0) - BENCH_D)), -(30 - wall(0)), -BENCH_T, 0, "#e4cfa8", -100)
    for x0 in (RIB_IN, BR_W - RIB_IN - RIB_T):
        extrude_x(iso, yb(rib_poly()), x0, x0 + RIB_T, ced, x0 * 0.01)
    for i, (a, b) in enumerate(BR_SPANS):
        extrude_x(iso, yb(slat_poly(face, a, b)), 0, BR_W, cedl, 1 + i * 0.01)
    hx = (BR_W - HR_W) / 2
    for x0 in (hx + HRIB_IN, hx + HR_W - HRIB_IN - HRIB_T):
        extrude_x(iso, yb(hrib_poly()), x0, x0 + HRIB_T, ced, 0.5 + x0 * 0.01)
    for i, (a, b) in enumerate(HR_SPANS):
        extrude_x(iso, yb(slat_poly(hface, a, b)), hx, hx + HR_W, cedl, 2 + i * 0.01)
    iso.save(path, "Concept view of the backrest with the headrest hooked on, standing on a bench",
             ["Concept rendering drawn from the plan dimensions, not a photograph. The barrel wall behind is left out.",
              "Cedar backrest (seven slats, two wall-shaped ribs) with the headrest hooked over its top slat."])


def render_pad(path):
    iso = Iso(700, 460, 240, 150, 11)
    oak = "#cfae7a"
    bxs = [FP_BIN + i * (FP_W - 2 * FP_BIN - FP_BT) / (FP_NB - 1) for i in range(FP_NB)]
    for k, bx in enumerate(bxs):
        iso.box(bx, bx + FP_BT, -FP_LL, 0, 0, FP_BH, shade(oak, .9), k * 0.01)
    y = 0.0
    for i in range(FP_N):
        iso.box(0, FP_W, -(y + FP_SW), -y, FP_BH, FP_BH + FP_ST, oak, 1 + (FP_N - i) * 0.01)
        y += FP_SW + FP_GAP
    iso.save(path, "Concept view of the outdoor foot pad: white-oak slats on three battens",
             ["Concept rendering drawn from the plan dimensions, not a photograph.", "White-oak foot pad, slats on three battens set on edge."])


# ======================================================================================
def report():
    print(f"wall: at the bench {wall(0):.3f}, widest {R_IN:.3f} at h={C:.2f}, back to the bench line at h={2 * C:.2f}")
    print(f"backrest: face at the bench {X0:.3f} ({frac(S0)} off the wall), recline {RECLINE} deg, top {frac(H_TOP)} ({H_TOP:.2f})")
    for i, (a, b) in enumerate(BR_SPANS):
        print(f"   slat {i + 1}: {a:.2f}-{b:.2f}")
    a, L, w = slim(rib_poly())
    dmin = min(rib_depth(h) for h in [H_TOP * i / 100 for i in range(101)])
    dmax = max(rib_depth(h) for h in [H_TOP * i / 100 for i in range(101)])
    print(f"   rib: {frac(L)} long x {frac(w)} wide at its slimmest (turned {math.degrees(a):.1f} deg); depth {dmin:.2f}-{dmax:.2f}")
    print(f"   rib depth at the bench {rib_depth(0):.2f}, at the top {rib_depth(H_TOP):.2f}")
    print(f"   seat left in front: {BENCH_D - S0:.2f}; rib bears on the wall at {contact()}")
    a2, L2, w2 = slim(hrib_poly())
    print(f"headrest: slats {HS_H0:.2f}-{HR_TOP:.2f}; face {hface(0):.3f} = {HEAD_FWD} in front of the backrest line; "
          f"rib {frac(L2)} x {frac(w2)}; depth at top {hrib_depth(HR_TOP):.2f}, behind the top slat {wall(H_TOP) - rib_front(H_TOP):.2f}")
    print(f"   head room: wall at {HR_TOP:.1f} is {wall(HR_TOP) - backline(HR_TOP):+.2f} from the backrest line extended")
    v_rib = area(rib_poly()) * RIB_T
    v_sl = N_SLAT * SW * ST * BR_W
    v_hr = area(hrib_poly()) * HRIB_T * 2 + H_N * H_SW * ST * HR_W
    print(f"   weights: backrest {(2 * v_rib + v_sl) * DENS['cedar']:.1f} lb, headrest {v_hr * DENS['cedar']:.1f} lb (cedar)")
    vb = FP_NB * FP_BT * FP_BH * FP_LL
    vs = FP_N * FP_ST * FP_SW * FP_W
    print(f"foot pad: {FP_N} slats, {frac(FP_W)} x {frac(FP_LL)} x {frac(FP_BH + FP_ST)}; {FP_N * FP_NB * 2} screws; "
          f"{(vb + vs) * DENS['white oak']:.1f} lb white oak, {(vb + vs) * DENS['cedar']:.1f} lb cedar")
    print(f"   batten spacing {(FP_W - 2 * FP_BIN - FP_BT) / (FP_NB - 1):.2f} on centre")


def main():
    os.makedirs(OUT, exist_ok=True)
    hs = [H_TOP * i / 100 for i in range(101)]
    assert min(rib_depth(h) for h in hs) >= 1.25, "backrest rib too thin somewhere: lower RECLINE or raise S0"
    assert HR_TOP < 2 * C + R_IN, "headrest above the wall's reach"
    assert hrib_depth(HR_TOP) >= 0.75, "headrest rib too thin at the top: raise HEAD_FWD or lower the headrest"
    assert hface(0) + ST < rib_front(H_TOP), "headrest face must stand in front of the backrest's top slat"
    assert BENCH_D - S0 >= 10.0, "backrest leaves too little seat"
    assert BR_W - 2 * (RIB_IN + RIB_T) > HR_W - 2 * HRIB_IN, "headrest ribs don't fit between the backrest ribs"
    assert FP_N >= 3
    w = lambda n: os.path.join(OUT, n)
    section(w("sauna-backrest-section.svg"))
    rib_template(w("sauna-backrest-rib.svg"))
    rib_template(w("sauna-headrest-rib.svg"), head=True)
    front_view(w("sauna-backrest-front.svg"))
    foot_pad(w("sauna-foot-pad.svg"))
    render(w("sauna-backrest-render.svg"))
    render_pad(w("sauna-foot-pad-render.svg"))
    report()


if __name__ == "__main__":
    main()
