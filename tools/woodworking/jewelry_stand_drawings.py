#!/usr/bin/env python3
"""Drawings and numbers for the walnut jewelry stand ("bow and spires").

Usage: python3 tools/woodworking/jewelry_stand_drawings.py [compact]
Writes public/static/woodworking/jewelry-stand-{front,plan,parts}.svg and prints
the numbers the page repeats. With `compact` it draws the half-width version
(mast in the middle, spires in front of it, a shorter bow) as
jewelry-stand-compact-{front,plan,parts}.svg.

Wood is in inches, the three printed parts in millimetres. Every constant lives
here; public/static/woodworking-3d/generate_jewelry_stand_stls.py imports this
file for the bow and the spires, so the drawings and the STLs cannot drift.
The page tables are written by hand: re-run, then update them.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

MM = 25.4
COMPACT = "compact" in sys.argv[1:]              # the half-width version


def frac(v):
    """Shared label helper, with a space so 1 1/16″ cannot read as 11/16″."""
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    if whole and "/" in s:
        return f"{whole} {s[len(str(whole)):]}"
    return s


# ---- base: a vesica (pointed oval), walnut --------------------------------------------
BASE_L, BASE_W, BASE_T = (5.5, 4.5, 1.125) if COMPACT else (11.0, 5.5, 1.125)         # chosen
BASE_R = ((BASE_L / 2) ** 2 + (BASE_W / 2) ** 2) / BASE_W   # radius of each arc (derived)
BASE_BEVEL_W, BASE_BEVEL_H = 0.25, 0.375         # underbevel: in from the edge, up from the bottom (chosen)
BASE_EDGE = BASE_T - BASE_BEVEL_H                # visible edge (derived)


def half_width(x):
    """Half the base's width at x along its length (0 at the middle)."""
    return math.sqrt(BASE_R ** 2 - x ** 2) - (BASE_R - BASE_W / 2)


def edge_margin(x, y, r=0.0):
    """Least distance from a circle of radius r at (x, y) to the base's edge (negative = outside)."""
    c = BASE_R - BASE_W / 2                       # the arcs' centres sit at y = +c and y = -c
    return BASE_R - r - max(math.hypot(x, y - c), math.hypot(x, y + c))


# ---- mast: a tapered walnut blade ------------------------------------------------------
MAST_X = 0.0 if COMPACT else -2.25
MAST_Y = 0.0                                     # on the long axis in both versions
MAST_H = 12.75                                   # above the base (chosen)
MAST_T = 0.625                                   # thickness, constant (chosen)
MAST_W0, MAST_W1 = 1.125, 0.625                  # width at the base and at the top (chosen)
MAST_FLAT = 0.25                                 # flat left down the middle of each face at the base (chosen)
SLOT_W, SLOT_D = 0.25, 0.75                      # saw slot in the mast top for the bow (chosen)
PIN_D, PIN_DOWN = 0.125, 0.375                   # brass pin, below the mast top (chosen)
TENON_T, TENON_W, TENON_L = 0.25, 0.75, 0.625    # hand-cut alternative to the Domino (chosen)
DOMINO = (5, 30)                                 # mm; 15 mm into the base, 15 mm into the mast

# ---- printed bow (mm): a recurve bow limb that drops into the slot ---------------------
BOW_HALF = 60.0 if COMPACT else 70.0             # half span
BOW_T = 6.0                                      # thickness = print height
BOW_MID, BOW_TIP = 4.5, 2.0                      # half depth of the limb at the middle and near the tips
BOW_DROP, BOW_RISE = 12.0, 18.0                  # centreline y = -DROP*u^2 + RISE*u^8, u = x / BOW_HALF
BOW_BLOCK_HALF = (MAST_W1 * MM) / 2              # the block in the slot is as wide as the mast top
BOW_BLOCK_DOWN = 18.0                            # block bottom below the centreline at the middle


def bow_center(x):
    u = abs(x) / BOW_HALF
    return -BOW_DROP * u ** 2 + BOW_RISE * u ** 8


def bow_half_depth(x):
    u = abs(x) / BOW_HALF
    t = BOW_MID + (BOW_TIP - BOW_MID) * u
    r = BOW_TIP                                  # round the tip
    d = BOW_HALF - abs(x)
    if d < r:
        t = min(t, math.sqrt(max(r * r - (r - d) ** 2, 0.0)))
    return t


def bow_top(x): return bow_center(x) + bow_half_depth(x)


def bow_bottom(x):
    if abs(x) <= BOW_BLOCK_HALF:
        return -BOW_BLOCK_DOWN
    return bow_center(x) - bow_half_depth(x)


# valley: the lowest point of the limb's top edge, where a chain comes to rest
_xs = [i * 0.05 for i in range(int(BOW_HALF / 0.05) + 1)]
VALLEY_X = min((x for x in _xs if x > BOW_BLOCK_HALF + 5), key=bow_top)
VALLEY_Y = bow_top(VALLEY_X)
TIP_RISE = max(bow_top(x) for x in _xs if x > VALLEY_X) - VALLEY_Y   # how far the tip stands above the valley

# the block sits on the slot's floor, so the bow's centreline is here above the base:
BOW_Y0 = MAST_H - SLOT_D + BOW_BLOCK_DOWN / MM
BOW_PROUD = BOW_Y0 + BOW_MID / MM - MAST_H       # bow above the mast top
HOOK_H = BOW_Y0 + VALLEY_Y / MM                  # chain rest height above the base
HOOK_XS = (MAST_X - VALLEY_X / MM, MAST_X + VALLEY_X / MM)

# ---- printed ring spires (mm): twisted octagonal tapers on a 1/4" dowel ----------------
SPIRES = (                                       # name, x on the base (in), height, corner radius at foot and tip
    ("tall", -0.8 if COMPACT else 2.625, 80.0, 12.0, 2.5),
    ("short", 0.8 if COMPACT else 3.875, 58.0, 12.0, 2.5),
)
SPIRE_Y = 1.15 if COMPACT else 0.0               # compact: both spires stand in front of the mast
SPIRE_TWIST = 60.0                               # degrees, foot to tip
SPIRE_CURVE = 1.6                                # >1 gives the concave, horn-like taper
SPIRE_SOCKET_D, SPIRE_SOCKET_L = 6.6, 12.0       # hole in the foot for the dowel (est. fit, test first)
DOWEL_D, DOWEL_IN_BASE = 0.25, 0.5               # brass rod or walnut dowel


def spire_r(z, h, r0, r1):
    """Corner (circumscribed) radius at height z."""
    return r1 + (r0 - r1) * (1 - z / h) ** SPIRE_CURVE


def spire_z_for_ring(inner_d, h, r0, r1):
    """Height at which a ring of this inside diameter comes to rest (it rests on the corners)."""
    r = inner_d / 2
    if r >= r0:
        return 0.0
    if r <= r1:
        return None
    return h * (1 - ((r - r1) / (r0 - r1)) ** (1 / SPIRE_CURVE))


RING_SMALL, RING_LARGE = 14.9, 22.3              # inside diameter, US size 4 and size 13 (est., from memory)

# ---- necklaces --------------------------------------------------------------------------
PENDANT = 1.25                                   # allowance below the chain (est.)
CHAIN_MAX = 2 * (HOOK_H - PENDANT)               # longest chain whose pendant clears the base (derived)

# ---- weight and tipping (est.) ----------------------------------------------------------
WALNUT = 38.0 / 1728                             # lb per cubic inch (est.)
BALLAST_N, BALLAST_D, BALLAST_DEEP = 3, (1.5 if COMPACT else 1.75), 0.75   # Forstner pockets in the underside (chosen)
BALLAST_XY = ((-1.45, -0.25), (1.45, -0.25), (0.0, -1.1)) if COMPACT else ((-3.65, 0.0), (-0.75, 0.0), (1.15, 0.0))
SHOT_DENSITY = 0.25                              # lb per cubic inch of steel shot set in epoxy (est.)


def base_area():
    n = 2000
    return sum(2 * half_width(-BASE_L / 2 + (i + 0.5) * BASE_L / n) * BASE_L / n for i in range(n))


BASE_WT = base_area() * BASE_T * WALNUT
MAST_WT = MAST_H * MAST_T * (MAST_W0 + MAST_W1) / 2 * WALNUT
BALLAST_WT = BALLAST_N * math.pi * (BALLAST_D / 2) ** 2 * BALLAST_DEEP * (SHOT_DENSITY - WALNUT)
TOTAL_WT = BASE_WT + MAST_WT + 0.1               # + prints and pins
TIP_ARM = half_width(MAST_X) - abs(MAST_Y)       # the mast to the base's nearer edge, across the width
TIP_BARE = TOTAL_WT * TIP_ARM / (MAST_H + BASE_T)
TIP_BALLAST = (TOTAL_WT + BALLAST_WT) * TIP_ARM / (MAST_H + BASE_T)

# ---- checks ------------------------------------------------------------------------------
assert CHAIN_MAX >= 20, "a 20 inch chain with a pendant should hang clear of the base"
assert TIP_RISE >= 8, "the bow's tip should stand at least 8 mm above the valley so a chain can't slide off"
assert (MAST_T - SLOT_W) / 2 >= 0.18, "under 3/16 inch of walnut each side of the slot"
assert BOW_T / MM < SLOT_W, "the bow must drop into the slot"
assert BOW_BLOCK_DOWN / MM <= SLOT_D, "the bow's block is deeper than the slot"
assert PIN_DOWN < SLOT_D - 0.125 and PIN_DOWN > 0.25, "pin too near the mast top or the slot floor"
assert DOMINO[1] / 2 / MM <= BASE_T - 0.375, "the Domino mortise comes within 3/8 inch of the base's underside"
assert 5 / MM <= MAST_T - 0.375, "under 3/16 inch of mast each side of the 5 mm mortise"
assert 19 / MM + 0.25 <= MAST_W0, "the 5 mm Domino (19 mm wide, from memory) does not fit the mast's foot"
assert TENON_L <= BASE_T - 0.25
for _name, _x, _h, _r0, _r1 in SPIRES:
    assert edge_margin(_x, SPIRE_Y, _r0 / MM) >= 0.25, f"{_name} spire is under 1/4 inch from the base's edge"
    assert _r1 * 2 < RING_SMALL and _r0 * 2 >= RING_LARGE - 0.4, f"{_name} spire does not span the ring sizes"
    assert _r0 * math.cos(math.radians(22.5)) - SPIRE_SOCKET_D / 2 >= 5, "thin wall round the dowel socket"
    for _hx in HOOK_XS:
        assert math.hypot(_x - _hx, SPIRE_Y) - _r0 / MM >= 0.5, "a necklace would hang against a spire"
    assert math.hypot(_x - MAST_X, SPIRE_Y - MAST_Y) - _r0 / MM >= MAST_T / 2 + 0.1 or abs(_x - MAST_X) - _r0 / MM >= MAST_W0 / 2, \
        "a spire stands against the mast"
assert math.hypot(SPIRES[1][1] - SPIRES[0][1], 0) >= (SPIRES[0][3] + SPIRES[1][3]) / MM + 0.2, "spires touch"
for _hx in HOOK_XS:
    assert edge_margin(_hx, 0) >= 0.3, "a chain would hang off the end of the base"
assert BALLAST_DEEP <= BASE_T - 0.3
for _x, _y in BALLAST_XY:
    assert edge_margin(_x, _y, BALLAST_D / 2) >= BASE_BEVEL_W + 0.125, "ballast pocket too near the edge"
    assert abs(_y - MAST_Y) >= BALLAST_D / 2 + MAST_T / 2 or abs(_x - MAST_X) >= BALLAST_D / 2 + 19 / MM / 2 + 0.1, \
        "ballast pocket under the mast's mortise"
    for _name, _sx, *_ in SPIRES:
        assert math.hypot(_x - _sx, _y - SPIRE_Y) >= BALLAST_D / 2 + DOWEL_D / 2 + 0.1, "ballast pocket meets a spire dowel hole"
for _i, (_x, _y) in enumerate(BALLAST_XY):
    for _x2, _y2 in BALLAST_XY[_i + 1:]:
        assert math.hypot(_x - _x2, _y - _y2) >= BALLAST_D + 0.1, "ballast pockets meet"

# ---- drawing -----------------------------------------------------------------------------
EXTRA = """
<style>
  .wal{fill:#7a573c;stroke:#2e1d12;stroke-width:1.3;stroke-linejoin:round}
  .wal2{fill:#8d6748;stroke:#2e1d12;stroke-width:1.1;stroke-linejoin:round}
  .prt{fill:#2e2e33;stroke:#0d0d10;stroke-width:1.1;stroke-linejoin:round}
  .prt2{fill:none;stroke:#62626b;stroke-width:.8}
  .brass{fill:#c9a24b;stroke:#6b5215;stroke-width:.9}
  .chain{fill:none;stroke:#9aa0a8;stroke-width:1.4}
  .ring{fill:none;stroke:#c9a24b;stroke-width:2.6}
  .gem{fill:#5f7f8f;stroke:#2c3c46;stroke-width:.8}
  .axis{stroke:#7a5c3a;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
</style>
"""
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")


def bow_outline(n=160):
    """Closed outline of the bow in mm, x right, y up."""
    xs = [-BOW_HALF + 2 * BOW_HALF * i / n for i in range(n + 1)]
    xs = sorted(set(xs + [-BOW_BLOCK_HALF, BOW_BLOCK_HALF, -BOW_BLOCK_HALF - 1e-6, BOW_BLOCK_HALF + 1e-6]))
    top = [(x, bow_top(x)) for x in xs]
    bot = [(x, bow_bottom(x)) for x in reversed(xs)]
    return top + bot


def spire_silhouette(h, r0, r1, n=40):
    """Outline in mm (x, z): the corner radius either side of the axis."""
    left = [(-spire_r(h * i / n, h, r0, r1), h * i / n) for i in range(n + 1)]
    return left + [(-x, z) for x, z in reversed(left)]


def draw_spire(d, cx, zb, h, r0, r1, k=1 / MM):
    """Spire on drawing d with its axis at cx (in) and its foot at height zb (in above the base top)."""
    d.poly([(cx + x * k, -(zb + z * k)) for x, z in spire_silhouette(h, r0, r1)], "prt")
    for j in (-1, 0, 1):                          # the twisting arrises
        pts = []
        for i in range(41):
            z = h * i / 40
            a = math.radians(j * 45 + SPIRE_TWIST * z / h)
            pts.append((cx + spire_r(z, h, r0, r1) * math.sin(a) * k, -(zb + z * k)))
        d.add('<polyline class="prt2" points="' + ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts) + '"/>')


def front(path):
    s = 44
    d = Drawing(900, 800, 450, 700, s=s)
    d.text(20, 26, f"Front elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Walnut base and mast; printed bow and spires in matte black; brass pin and dowels. "
                   "A 20″ chain and two rings shown.", "n", "start")
    d.line(-7.5, BASE_T, 7.5, BASE_T, "floor")
    # base, seen from the front: full length, underbevel at each end
    L2 = BASE_L / 2
    d.poly([(-L2, 0), (L2, 0), (L2, BASE_EDGE), (L2 - BASE_BEVEL_W, BASE_T),
            (-L2 + BASE_BEVEL_W, BASE_T), (-L2, BASE_EDGE)], "wal")
    # mast
    d.poly([(MAST_X - MAST_W0 / 2, 0), (MAST_X + MAST_W0 / 2, 0),
            (MAST_X + MAST_W1 / 2, -MAST_H), (MAST_X - MAST_W1 / 2, -MAST_H)], "wal2")
    for sgn in (-1, 1):                           # the blade's facet lines
        d.line(MAST_X + sgn * MAST_FLAT / 2, 0, MAST_X + sgn * MAST_FLAT / 2 * MAST_W1 / MAST_W0, -MAST_H, "prt2")
    # bow
    d.poly([(MAST_X + x / MM, -(BOW_Y0 + y / MM)) for x, y in bow_outline()], "prt")
    d.add(f'<circle class="brass" cx="{d.x(MAST_X):.1f}" cy="{d.y(-(MAST_H - PIN_DOWN)):.1f}" r="{PIN_D / 2 * s:.1f}"/>')
    # spires and rings
    for name, x, h, r0, r1 in SPIRES:
        draw_spire(d, x, 0, h, r0, r1)
    for (name, x, h, r0, r1), dia in zip(SPIRES, (19.0, 16.5)):
        z = spire_z_for_ring(dia, h, r0, r1)
        d.add(f'<ellipse class="ring" cx="{d.x(x):.1f}" cy="{d.y(-z / MM):.1f}" rx="{dia / 2 / MM * s + 2:.1f}" ry="3.2"/>')
    # a 20 inch chain on the right hook, a 16 inch on the left
    for hx, length in ((HOOK_XS[1], 20.0), (HOOK_XS[0], 16.0)):
        drop = length / 2
        px, top, bot = d.x(hx), d.y(-HOOK_H), d.y(-(HOOK_H - drop))
        d.add(f'<path class="chain" d="M{px - 2:.1f},{top:.1f} C{px - 9:.1f},{top + 60:.1f} {px - 7:.1f},{bot - 30:.1f} {px:.1f},{bot:.1f} '
              f'C{px + 7:.1f},{bot - 30:.1f} {px + 9:.1f},{top + 60:.1f} {px + 2:.1f},{top:.1f}"/>')
        d.add(f'<polygon class="gem" points="{px:.1f},{bot - 2:.1f} {px + 7:.1f},{bot + 14:.1f} {px:.1f},{bot + 34:.1f} {px - 7:.1f},{bot + 14:.1f}"/>')
    # dimensions
    d.dim_h(-L2, L2, d.y(BASE_T) + 34, f"{frac(BASE_L)} base", pyo=d.y(BASE_T))
    d.dim_v(-MAST_H, 0, d.x(-6.6), f"{frac(MAST_H)} mast above the base", pxo=d.x(MAST_X - MAST_W1 / 2))
    d.dim_v(-HOOK_H, 0, d.x(6.4), f"{frac(HOOK_H)} chain rest", pxo=d.x(HOOK_XS[1]), left=False)
    d.dim_v_text(0, BASE_T, d.x(L2) + 20, f"{frac(BASE_T)} base, {frac(BASE_EDGE)} edge", pxo=d.x(L2))
    span = 2 * BOW_HALF / MM
    d.dim_h(MAST_X - span / 2, MAST_X + span / 2, d.y(-MAST_H) - 40, f"bow {2 * BOW_HALF:g} mm ({frac(span)})",
            pyo=d.y(-MAST_H))
    d.leader(d.x(MAST_X) + 3, d.y(-(MAST_H - PIN_DOWN)), d.x(MAST_X) + 70, d.y(-(MAST_H - PIN_DOWN)) + 26,
             f"{frac(PIN_D)} brass pin through the slot")
    d.leader(d.x(MAST_X + MAST_W0 / 2 * 0.8), d.y(-4.5), d.x(MAST_X) + 60, d.y(-5.2),
             f"mast {frac(MAST_T)} thick, {frac(MAST_W0)} to {frac(MAST_W1)} wide")
    tx = SPIRES[0][1]
    if COMPACT:
        d.leader(d.x(tx) - 6, d.y(-SPIRES[0][2] / MM * 0.8), d.x(tx) - 60, d.y(-3.4),
                 f"spires {SPIRES[0][2]:g} and {SPIRES[1][2]:g} mm tall, in front of the mast", "end")
    else:
        d.leader(d.x(tx) + 8, d.y(-SPIRES[0][2] / MM * 0.8), d.x(tx) + 50, d.y(-3.4),
                 f"spires {SPIRES[0][2]:g} and {SPIRES[1][2]:g} mm tall")
    d.text(d.x(0), d.y(BASE_T) + 64, f"Chains rest {frac(VALLEY_X / MM)} either side of the mast; "
           f"the longest chain that hangs clear with a pendant is about {CHAIN_MAX:.0f}″.", "n")
    d.save(path, "Front elevation of the walnut jewelry stand: a pointed-oval base, a tapered blade mast with a printed "
                 "bow across its top for two necklaces, and two printed ring spires", EXTRA)


def plan(path):
    s = 56
    d = Drawing(900, 580, 450, 280, s=s)
    d.text(20, 26, f"Plan — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Dashed circles: ballast pockets in the underside. The bow is drawn over the base; "
                   "crosses mark where the chains hang. Front edge at the bottom.", "n", "start")
    n = 80
    xs = [-BASE_L / 2 + BASE_L * i / n for i in range(n + 1)]
    d.poly([(x, -half_width(x)) for x in xs] + [(x, half_width(x)) for x in reversed(xs)], "wal")
    d.line(-BASE_L / 2 - 0.4, 0, BASE_L / 2 + 0.4, 0, "axis")
    for x, y in BALLAST_XY:
        d.add(f'<circle class="hid" cx="{d.x(x):.1f}" cy="{d.y(y):.1f}" r="{BALLAST_D / 2 * s:.1f}"/>')
    # mast foot (a flattened hexagon) and the bow above it
    w, t, f = MAST_W0 / 2, MAST_T / 2, MAST_FLAT / 2
    d.poly([(MAST_X - w, 0), (MAST_X - f, -t), (MAST_X + f, -t), (MAST_X + w, 0),
            (MAST_X + f, t), (MAST_X - f, t)], "wal2")
    d.rect(MAST_X - BOW_HALF / MM, -BOW_T / MM / 2, MAST_X + BOW_HALF / MM, BOW_T / MM / 2, "prt")
    for hx in HOOK_XS:
        px, py = d.x(hx), d.y(0)
        d.add(f'<path class="dim" d="M{px - 7:.1f},{py - 7:.1f} L{px + 7:.1f},{py + 7:.1f} M{px - 7:.1f},{py + 7:.1f} L{px + 7:.1f},{py - 7:.1f}"/>')
    for name, x, h, r0, r1 in SPIRES:
        pts = [(x + r0 / MM * math.cos(math.radians(22.5 + 45 * j)),
                SPIRE_Y + r0 / MM * math.sin(math.radians(22.5 + 45 * j))) for j in range(8)]
        d.poly(pts, "prt")
        d.add(f'<circle class="brass" cx="{d.x(x):.1f}" cy="{d.y(SPIRE_Y):.1f}" r="{DOWEL_D / 2 * s:.1f}"/>')
    d.dim_h(-BASE_L / 2, BASE_L / 2, d.y(-BASE_W / 2) - 26, f"{frac(BASE_L)}", pyo=d.y(0))
    d.dim_v(-BASE_W / 2, BASE_W / 2, d.x(-BASE_L / 2) - 30, f"{frac(BASE_W)}", pxo=d.x(0))
    yb = d.y(BASE_W / 2) + 30
    if COMPACT:
        d.dim_h(SPIRES[0][1], SPIRES[1][1], yb, f"spires {frac(SPIRES[1][1] - SPIRES[0][1])} apart",
                pyo=d.y(SPIRE_Y), below=True)
        d.dim_v_text(0, SPIRE_Y, d.x(BASE_L / 2) + 24, f"{frac(SPIRE_Y)} in front of the mast", pxo=d.x(SPIRES[1][1]))
    else:
        d.dim_h(MAST_X, 0, yb, f"mast {frac(-MAST_X)} left of centre", pyo=d.y(0), below=True)
        d.dim_h(0, SPIRES[0][1], yb, f"{frac(SPIRES[0][1])}", pyo=d.y(0), below=True)
        d.dim_h(SPIRES[0][1], SPIRES[1][1], yb, f"{frac(SPIRES[1][1] - SPIRES[0][1])}", pyo=d.y(0), below=True)
    d.text(d.x(0), yb + 44, f"Each edge is one arc of {frac(BASE_R)} radius, struck from a centre "
           f"{frac(BASE_R - BASE_W / 2)} beyond the middle of the opposite edge.", "n")
    d.save(path, "Plan of the jewelry stand's pointed-oval walnut base with the mast, the bow, the two ring spires "
                 "and the ballast pockets", EXTRA)


def parts(path):
    s = 72                                         # px per inch: the printed parts at about 2.8 px per mm
    k = 1 / MM
    d = Drawing(1100, 660, 330, 230, s=s)
    d.text(20, 26, "Mast top, bow and spires — printed parts in mm", "h", "start")
    d.text(20, 44, "Left: the bow in the mast's slot. Right: the two spires in section, with the dowel socket.", "n", "start")
    # mast top with the slot, bow in place (front view)
    top = 3.0                                      # inches of mast shown
    wl = MAST_W1 + (MAST_W0 - MAST_W1) * top / MAST_H
    d.poly([(-wl / 2, top), (wl / 2, top), (MAST_W1 / 2, 0), (-MAST_W1 / 2, 0)], "wal2")
    y0 = SLOT_D - BOW_BLOCK_DOWN * k               # bow centreline, down from the mast top
    d.poly([(x * k, y0 - y * k) for x, y in bow_outline()], "prt")
    d.line(-MAST_W1 / 2, SLOT_D, MAST_W1 / 2, SLOT_D, "hid")
    d.add(f'<circle class="brass" cx="{d.x(0):.1f}" cy="{d.y(PIN_DOWN):.1f}" r="{PIN_D / 2 * s:.1f}"/>')
    d.dim_h(-BOW_HALF * k, BOW_HALF * k, d.y(-0.9), f"{2 * BOW_HALF:g} mm span, {BOW_T:g} mm thick", pyo=d.y(-0.2))
    d.dim_h(0, VALLEY_X * k, d.y(-0.45), f"{VALLEY_X:.0f} mm to the valley", pyo=d.y(y0 - VALLEY_Y * k))
    d.dim_v_text(y0 - (VALLEY_Y + TIP_RISE) * k, y0 - VALLEY_Y * k, d.x(BOW_HALF * k) + 16,
                 f"tip rise {TIP_RISE:.0f} mm", pxo=d.x(BOW_HALF * k - 0.1))
    d.leader(d.x(0) + 4, d.y(PIN_DOWN), d.x(0.75), d.y(2.0), f"{frac(PIN_D)} pin, {frac(PIN_DOWN)} down")
    # side view of the mast top: the slot
    sx = -3.5
    d.poly([(sx - MAST_T / 2, top), (sx + MAST_T / 2, top), (sx + MAST_T / 2, 0), (sx - MAST_T / 2, 0)], "wal2")
    d.rect(sx - SLOT_W / 2, 0, sx + SLOT_W / 2, SLOT_D, "bg")
    d.add(f'<rect class="prt" x="{d.x(sx - BOW_T * k / 2):.1f}" y="{d.y(-BOW_PROUD):.1f}" '
          f'width="{BOW_T * k * s:.1f}" height="{(SLOT_D + BOW_PROUD) * s:.1f}"/>')
    d.text(d.x(sx), d.y(top) + 18, f"side: {frac(MAST_T)} thick", "n")
    d.text(d.x(sx), d.y(top) + 34, f"slot {frac(SLOT_W)} × {frac(SLOT_D)} deep", "n")
    d.text(d.x(sx), d.y(top) + 50, f"{frac((MAST_T - SLOT_W) / 2)} cheeks", "n")
    # spires in section
    for (name, x, h, r0, r1), cx in zip(SPIRES, (5.0, 8.0)):
        zb = -top                                  # foot on the same line as the mast's cut-off
        d.poly([(cx + px * k, -(zb + pz * k)) for px, pz in spire_silhouette(h, r0, r1)], "prt")
        d.rect(cx - SPIRE_SOCKET_D * k / 2, top - SPIRE_SOCKET_L * k, cx + SPIRE_SOCKET_D * k / 2, top, "bg")
        d.rect(cx - DOWEL_D / 2, top - SPIRE_SOCKET_L * k + 0.02, cx + DOWEL_D / 2, top + DOWEL_IN_BASE, "brass")
        d.dim_v_text(top - h * k, top, d.x(cx - r0 * k) - 22, f"{h:g} mm", pxo=d.x(cx), side="left")
        d.dim_h(cx - r0 * k, cx + r0 * k, d.y(top) + 58, f"{2 * r0:g} mm across corners", pyo=d.y(top), below=True)
        d.dim_h(cx - r1 * k, cx + r1 * k, d.y(top - h * k) - 14, f"{2 * r1:g} mm", pyo=d.y(top - h * k))
        for dia, lab in ((RING_SMALL, "size 4"), (RING_LARGE, "size 13")):
            z = spire_z_for_ring(dia, h, r0, r1)
            d.line(cx - dia * k / 2 - 0.08, top - z * k, cx + dia * k / 2 + 0.08, top - z * k, "ring")
            d.text(d.x(cx + dia * k / 2) + 12, d.y(top - z * k) + 4, f"{lab}, {z:.0f} mm up", "n", "start")
        d.text(d.x(cx), d.y(top) + 96, f"{name}: socket {SPIRE_SOCKET_D:g} × {SPIRE_SOCKET_L:g} mm", "n")
    d.line(3.9, top, 9.2, top, "floor")
    d.text(d.x(6.5), d.y(top) + 116, f"Octagonal, twisting {SPIRE_TWIST:g}° from foot to tip. "
           f"{frac(DOWEL_D)} dowel, {frac(DOWEL_IN_BASE)} into the base.", "n")
    d.save(path, "Detail of the jewelry stand's printed parts: the bow seated in the slot at the top of the mast with "
                 "its brass pin, and the two ring spires in section with their dowel sockets", EXTRA)


def report():
    print(f"base         {frac(BASE_L)} x {frac(BASE_W)} x {frac(BASE_T)}, arcs of {BASE_R:.3f} in ({frac(BASE_R)}), "
          f"edge {frac(BASE_EDGE)}")
    print(f"mast         {frac(MAST_H)} above the base, {frac(MAST_T)} thick, {frac(MAST_W0)} to {frac(MAST_W1)}; "
          f"cheeks {frac((MAST_T - SLOT_W) / 2)}")
    print(f"overall      {frac(BASE_T + BOW_Y0 + BOW_MID / MM)} high, {frac(BASE_L)} long "
          f"(left bow tip {BASE_L / 2 + HOOK_XS[0] - (BOW_HALF - VALLEY_X) / MM:+.2f} in from the base's end; minus = overhangs)")
    print(f"bow          {2 * BOW_HALF:g} mm span, valley at {VALLEY_X:.1f} mm ({frac(VALLEY_X / MM)}), "
          f"tip rise {TIP_RISE:.1f} mm, proud of the mast {BOW_PROUD:.3f} in ({frac(BOW_PROUD)})")
    print(f"chain rest   {HOOK_H:.2f} in ({frac(HOOK_H)}) above the base at x = {HOOK_XS[0]:+.2f} and {HOOK_XS[1]:+.2f}; "
          f"longest clear chain {CHAIN_MAX:.1f} in")
    for name, x, h, r0, r1 in SPIRES:
        zs, zl = spire_z_for_ring(RING_SMALL, h, r0, r1), spire_z_for_ring(RING_LARGE, h, r0, r1)
        print(f"spire {name:5s}  x = {x:+.2f}, {h:g} mm, {2 * r0:g} to {2 * r1:g} mm across corners; "
              f"size 13 rests {zl:.0f} mm up, size 4 {zs:.0f} mm up; edge margin {edge_margin(x, SPIRE_Y, r0 / MM):.2f} in")
    print(f"weight       base {BASE_WT:.2f} lb, mast {MAST_WT:.2f} lb, total {TOTAL_WT:.2f} lb; "
          f"ballast adds {BALLAST_WT:.2f} lb")
    print(f"tipping      sideways pull at the bow: {TIP_BARE * 16:.1f} oz bare, {TIP_BALLAST * 16:.1f} oz with ballast (est.)")
    bl, bw = math.ceil(BASE_L) + 1, math.ceil(BASE_W) + 0.5
    bf = (bl * bw * 1.5 + 14 * 1.5 * 1.0) / 144
    print(f"walnut       one piece 6/4 x {bw:g} x {bl:g} for the base, one 4/4 x 1 1/2 x 14 for the mast: {bf:.2f} bd ft")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    stem = "jewelry-stand-compact" if COMPACT else "jewelry-stand"
    print("half-width version" if COMPACT else "full version")
    front(os.path.join(OUT, f"{stem}-front.svg"))
    plan(os.path.join(OUT, f"{stem}-plan.svg"))
    parts(os.path.join(OUT, f"{stem}-parts.svg"))
    report()
