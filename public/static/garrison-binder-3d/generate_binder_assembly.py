#!/usr/bin/env python3
"""
Assembled model of the printed Garrison binder: puts every part from
generate_binder_stls.py in place, solves the belt and cord paths, asserts that
nothing collides, prints the numbers for the page, and draws the views.

Usage:   python3 generate_binder_assembly.py [--check]   (--check: no drawings)
Output:  ./views/assembly-{front,rear,cradle}.png, ./views/layout.svg

Frame (mm): X along the rod (0 = board's left edge, seen from the front),
Y toward the operator (0 = board front face), Z up (0 = board top
edge = rail top edge = bench top).
That frame is left-handed, so the drawing step flips the picture to match, and
a part that is not its own mirror image is mirrored as it is placed.
Tags: (est.) sizes are guesses until measured on the real item.
"""
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from manifold3d import Manifold, OpType
import generate_binder_stls as g
from generate_binder_stls import box, cyl_x, cyl_y, cyl_z

VIEW_DIR = os.path.join(g.HERE, "views")

# ── LAYOUT ────────────────────────────────────────────────────────────────
BOARD_W, BOARD_H = 300.0, 300.0
GAP_X = 110.0                                    # middle of the cradle gap
DRIVE = (240.0, -140.0)
GUIDE_A = (127.5, -190.0)                        # rear strand -> drive wheel
GUIDE_B = (127.5, -255.0)                        # drive wheel -> weight
GUIDE_C = (86.0, -175.0)                         # front strand -> weight
WEIGHT_Z = -390.0                                # weight pulley axle, as drawn
RAIL_X = (-490.0, 710.0)                         # 1x4, really 19 x 89 mm
RAIL_T, RAIL_H = 19.0, 89.0
BRACKETS_X = (-450.0, -230.0, 420.0, 660.0)      # middle of each feed bracket
BOARD_SCREWS = ((20.0, -20.0), (280.0, -20.0), (20.0, -70.0), (280.0, -70.0))
BENCH_SCREWS_X = (-400.0, -50.0, 200.0, 560.0)  # rail to bench
BENCH_SCREW_Z = -19.0
BENCH_T = 38.0                                   # (est.) bench top, drawn only
DECK = (-190.0, 100.0, -148.0, -g.BOARD_T)  # x0, x1, y0, y1
DECK_T = 12.0
EYE_Y = -26.0                                    # both eyes' hole line
EYE1_X, TENS_X, EYE2_X = -45.0, 5.0, 50.0
TENS_Y = -37.0                                   # tensioner bolt
SPOOL = (-130.0, -98.0)
SPOOL_D, SPOOL_H = 60.0, 110.0                   # (est.)
LOOP_Z = 235.0                                   # brass loop over the spool
JAR_D, JAR_H = 75.0, 110.0                       # (est.)
CRANK_ANGLE = 35.0                               # as drawn
ROD_FLATS = (2.5, 10.2)                          # 0.10 in tip to 0.40 in butt
ROD_DRAWN = 8.0
CORD_D = 0.6                                     # drawn size
TURNS = 1.5                                      # contact of "one full turn"

BACK = -(g.BOARD_T)
RAIL_BACK = BACK - RAIL_T                        # = the bench's front edge
RI = g.IDLER_OD / 2 - g.GROOVE_DEPTH             # groove root radii
RD = g.DRIVE_OD / 2 - g.GROOVE_DEPTH
_c = max(g.BELT_D / 2, g.BELT_D / 2 * math.sqrt(2) - g.GROOVE_ROOT_W / 2)
RI, RD = RI + _c, RD + _c                        # belt centreline on the wheel
YB = g.BELT_PLANE


def seg(a, b, d, n=16):
    s = Manifold.sphere(d / 2, n)
    return Manifold.batch_hull([s.translate(tuple(map(float, a))),
                                s.translate(tuple(map(float, b)))])

def path(pts, d):
    return Manifold.batch_boolean([seg(a, b, d) for a, b in zip(pts, pts[1:])],
                                  OpType.Add)

def tangent(p1, r1, s1, p2, r2, s2):
    """Tangent from circle 1 to circle 2 in XZ; s=+1 if the circle lies on the
    left of the direction of travel, -1 on the right (r=0: a point)."""
    d = np.subtract(p2, p1).astype(float)
    L = np.hypot(*d); u = d / L
    k = (s2 * r2 - s1 * r1) / L                  # n.u, n = left normal
    assert abs(k) < 1, "wheels overlap: no tangent"
    q = math.sqrt(1 - k * k)
    n = np.array([k * u[0] - q * u[1], k * u[1] + q * u[0]])
    return np.array(p1) - s1 * r1 * n, np.array(p2) - s2 * r2 * n

def arc(c, r, a, b, s):
    """Belt points round a wheel from a to b; s=+1 anticlockwise."""
    t0 = math.atan2(a[1] - c[1], a[0] - c[0]); t1 = math.atan2(b[1] - c[1], b[0] - c[0])
    sweep = (t1 - t0) * s % (2 * math.pi)
    t = t0 + s * np.linspace(0, sweep, max(2, int(sweep / 0.12)))
    return [(c[0] + r * math.cos(x), c[1] + r * math.sin(x)) for x in t], sweep

def solve(flats):
    """Belt centreline for a rod of this size, and its angles."""
    rc = flats / 2 / math.cos(math.radians(30))  # it spins on its corners
    zr = g.TROUGH_Z + rc                # rod axis
    rb = rc + g.BELT_D / 2
    adv = TURNS * g.BELT_D                       # sideways shift, turns touching
    # rear strand drops plumb onto guide A's left side; front one is adv left
    xa = GUIDE_A[0] - RI
    xb = xa - adv
    # travel order: rod -> A -> drive -> B -> weight -> C -> rod
    a1 = np.array([GUIDE_A[0] - RI, GUIDE_A[1]])
    pw = ((GUIDE_B[0] - RI + GUIDE_C[0] - RI) / 2, WEIGHT_Z)
    a2, d1 = tangent(GUIDE_A, RI, 1, DRIVE, RD, -1)
    d2, b1 = tangent(DRIVE, RD, -1, GUIDE_B, RI, 1)
    b2, w1 = tangent(GUIDE_B, RI, 1, pw, RI, -1)
    w2, c1 = tangent(pw, RI, -1, GUIDE_C, RI, -1)
    c2, r0 = tangent(GUIDE_C, RI, -1, (xb, zr), 0, 1)
    wraps = {}
    pts = []
    for nm, c, r, p, q, s in (("A", GUIDE_A, RI, a1, a2, 1),
                              ("drive", DRIVE, RD, d1, d2, -1),
                              ("B", GUIDE_B, RI, b1, b2, 1),
                              ("weight", pw, RI, w1, w2, -1),
                              ("C", GUIDE_C, RI, c1, c2, -1)):
        ps, sw = arc(c, r, p, q, s)
        wraps[nm] = math.degrees(sw); pts += ps
    wheel = [(x, YB, z) for x, z in pts]
    helix = []                                   # front strand up and over to the rear
    for t in np.linspace(0, 1, 60):
        th = t * TURNS * 2 * math.pi
        helix.append((xb + adv * t, YB + rb * math.cos(th), zr + rb * math.sin(th)))
    loop = wheel + helix + [wheel[0]]
    length = sum(math.dist(a, b) for a, b in zip(loop, loop[1:]))
    lean = math.degrees(math.atan2(xb - c2[0], zr - c2[1]))
    return dict(loop=loop, length=length, lean=lean,
                wraps=wraps, pw=pw, zr=zr, rc=rc, xa=xa, xb=xb)


# ── PARTS IN PLACE ────────────────────────────────────────────────────────
PR, PR2, WOOD, STEEL, CANE, BELT, CORD, GLASS, WOOD2, BENCH, BRASS = (
    (74, 134, 196), (232, 150, 62), (222, 196, 156), (150, 154, 160),
    (206, 164, 84), (190, 48, 48), (40, 130, 70), (150, 190, 180),
    (196, 150, 98), (214, 212, 206), (196, 168, 60))

def flat(m):                                     # wheel axis Z -> Y
    return m.rotate((-90, 0, 0))

def bolt(x, z, y0, y1, d=8.0, head=13.0):
    """Head at y0 (behind), nut near y1."""
    nut = 8.0 if d == 8 else 4.7
    h = 5.3 if d == 8 else 4.0
    return (cyl_y(y1 - y0, d).translate((x, y0, z))
            + Manifold.cylinder(h, head / 2 * 1.155, head / 2 * 1.155, 6)
            .rotate((-90, 0, 0)).translate((x, y0 - h, z))), nut

def hexnut(x, y, z, af, h):
    r = af / 2 * 1.155
    return Manifold.cylinder(h, r, r, 6).rotate((-90, 0, 0)).translate((x, y, z))

def build(flats=ROD_DRAWN):
    s = solve(flats)
    P = {}                                       # name -> (solid, colour)
    P["board"] = (box(0, BOARD_W, BACK, 0, -BOARD_H, 0), WOOD)
    P["rail"] = (box(*RAIL_X, RAIL_BACK, BACK, -RAIL_H, 0), WOOD2)
    P["bench"] = (box(RAIL_X[0] - 60, RAIL_X[1] + 60, RAIL_BACK - 170, RAIL_BACK, -BENCH_T, 0), BENCH)
    P["deck"] = (box(*DECK, 0, DECK_T), WOOD)
    scr = [cyl_y(3, 8).translate((x, 0, z)) for x, z in BOARD_SCREWS]
    scr += [cyl_y(3, 10).translate((x, BACK, BENCH_SCREW_Z)) for x in BENCH_SCREWS_X
            if not -12 < x < BOARD_W + 12]
    scr += [cyl_z(3, 8).translate((x, BACK - RAIL_T / 2, DECK_T)) for x in (-150, -90, 85)]
    P["screws"] = (Manifold.batch_boolean(scr, OpType.Add), STEEL)
    cb = g.part_cradle_block()
    for i, x in enumerate((GAP_X - g.CRADLE_GAP / 2 - g.CRADLE_LEN, GAP_X + g.CRADLE_GAP / 2)):
        P[f"cradle{i}"] = (cb.translate((x, 0, g.TROUGH_Z)), PR2)
        P[f"cradle_screws{i}"] = (
            cyl_y(3, 8).translate((x + g.CRADLE_LEN / 2, g.CRADLE_BACK - 4, g.TROUGH_Z + g.CRADLE_SCREWS[0]))
            + cyl_y(3, 8).translate((x + g.CRADLE_LEN / 2, g.CRADLE_BACK - 4, g.TROUGH_Z + g.CRADLE_SCREWS[1])), STEEL)
    # wheels
    y0 = g.WASHER_T
    P["drive"] = (flat(g.part_drive_wheel()).translate((DRIVE[0], y0, DRIVE[1])), PR)
    for nm, c in (("guideA", GUIDE_A), ("guideB", GUIDE_B), ("guideC", GUIDE_C)):
        P[nm] = (flat(g.part_idler_wheel()).translate((c[0], y0, c[1])), PR)
    yw = y0 + g.WHEEL_W
    brg = cyl_y(7, 22) - cyl_y(9, 8).translate((0, -1, 0))
    for nm, c in (("drive", DRIVE), ("guideA", GUIDE_A), ("guideB", GUIDE_B),
                  ("guideC", GUIDE_C), ("weight", s["pw"])):
        P["bearings_" + nm] = (brg.translate((c[0], y0, c[1]))
                               + brg.translate((c[0], yw - 7, c[1])), STEEL)
    for nm, c in (("drive", DRIVE), ("guideA", GUIDE_A), ("guideB", GUIDE_B), ("guideC", GUIDE_C)):
        b, nut = bolt(*c, BACK - g.WASHER_T, BACK - g.WASHER_T + 60)
        P["axle_" + nm] = (b + cyl_y(g.WASHER_T, 16).translate((c[0], yw, c[1]))
                           + hexnut(c[0], yw + g.WASHER_T, c[1], 13, nut), STEEL)
    # crank
    ya = yw
    arm = flat(g.part_crank_arm()).rotate((0, CRANK_ANGLE, 0))
    P["crank_arm"] = (arm.translate((DRIVE[0], ya, DRIVE[1])), PR2)
    ca = math.radians(CRANK_ANGLE)
    gx, gz = DRIVE[0] + 80 * math.cos(ca), DRIVE[1] - 80 * math.sin(ca)
    P["crank_grip"] = (flat(g.part_crank_grip()).translate((gx, ya + 8, gz)), PR2)
    P["grip_bolt"] = (hexnut(gx, ya + 40, gz, 8, 5), STEEL)
    # weight
    wx, wz = s["pw"]
    yi = YB - g.HANGER_IN / 2
    h = g.part_weight_hanger().translate((wx, 0, wz - g.HANGER_L))
    P["hangerF"] = (h.translate((0, yi + g.HANGER_IN, 0)), PR2)
    P["hangerR"] = (h.translate((0, yi - g.HANGER_T, 0)), PR2)
    P["weight_wheel"] = (flat(g.part_idler_wheel()).translate((wx, y0, wz)), PR)
    P["hanger_spacer"] = (flat(g.part_hanger_spacer()).translate((wx, yi, wz - g.HANGER_L)), PR)
    b, _ = bolt(wx, wz, yi - g.HANGER_T, yi - g.HANGER_T + 50)
    b2, _ = bolt(wx, wz - g.HANGER_L, yi - g.HANGER_T, yi - g.HANGER_T + 50, 5.0, 8.0)
    P["hanger_bolts"] = (b + b2 + hexnut(wx, yi + g.HANGER_IN + g.HANGER_T, wz, 13, 8)
                         + hexnut(wx, yi + g.HANGER_IN + g.HANGER_T, wz - g.HANGER_L, 8, 5), STEEL)
    jt = wz - g.HANGER_L - 45
    P["jar"] = (cyl_z(JAR_H, JAR_D).translate((wx, YB, jt - JAR_H)), GLASS)
    P["jar_loop"] = (path([(wx - 20, YB, jt), (wx - 6, YB, wz - g.HANGER_L), (wx, YB, wz - g.HANGER_L + 6),
                           (wx + 6, YB, wz - g.HANGER_L), (wx + 20, YB, jt)], 2.0), STEEL)
    for i, x in enumerate(BRACKETS_X):
        P[f"bracket{i}"] = (g.part_feed_bracket().translate((x - g.FEED_W / 2, BACK, 0)), PR)
    # cord deck
    for nm, x in (("eye1", EYE1_X), ("eye2", EYE2_X)):
        P[nm] = (g.part_cord_eye().translate((x, EYE_Y - g.EYE_T / 2, DECK_T)), PR2)
    P["tens_base"] = (g.part_tensioner_base().translate((-20, 0, -15)).rotate((90, 0, 0))
                      .translate((TENS_X, TENS_Y, DECK_T)), PR)
    zt = DECK_T + 12
    disc = g.part_tensioner_disc()
    P["tens_discs"] = (disc.translate((TENS_X, TENS_Y, zt))
                       + disc.translate((TENS_X, TENS_Y, zt + 4 + CORD_D)), PR2)
    zs = zt + 8 + CORD_D
    P["tens_spring"] = (cyl_z(10, 10).translate((TENS_X, TENS_Y, zs)), STEEL)
    P["tens_knob"] = (g.part_tensioner_knob().translate((TENS_X, TENS_Y, zs + 10)), PR)
    P["spool_base"] = (g.part_spool_base().translate((SPOOL[0], SPOOL[1], DECK_T)), PR2)
    zb = DECK_T + 12
    P["spool_peg"] = (cyl_z(80, 8).translate((SPOOL[0], SPOOL[1], DECK_T + 6)), STEEL)
    P["spool"] = (Manifold.cylinder(SPOOL_H, SPOOL_D / 2, SPOOL_D / 2 * 0.8, 64)
                  .translate((SPOOL[0], SPOOL[1], zb))
                  - cyl_z(SPOOL_H + 2, 12).translate((SPOOL[0], SPOOL[1], zb - 1)), (236, 234, 226))
    # brass rod: straight up from the boss, then bent over to a loop above the spool
    bx = SPOOL[0] - g.ROD_BOSS_R
    bend = [(bx, SPOOL[1], DECK_T + 6), (bx, SPOOL[1], LOOP_Z - 40)]
    bend += [(bx + 36 * (1 - math.cos(a)), SPOOL[1], LOOP_Z - 40 + 40 * math.sin(a))
             for a in np.linspace(0.2, math.pi / 2, 8)]
    bend += [(SPOOL[0] - 4 * math.cos(a), SPOOL[1] + 4 * math.sin(a), LOOP_Z)
             for a in np.linspace(0, 1.8 * math.pi, 12)]
    P["take_off"] = (path(bend, g.BRASS_D), BRASS)
    s["brass_len"] = sum(math.dist(a, b) for a, b in zip(bend, bend[1:]))
    # rod, belt, cord
    r = s["rc"]
    P["rod"] = (Manifold.cylinder(1220, r, r, 6).rotate((0, 90, 0))
                .translate((RAIL_X[0] - 10, YB, s["zr"])), CANE)
    P["belt"] = (path(s["loop"], g.BELT_D), BELT)
    ez = DECK_T + g.EYE_Z
    # the cord passes behind the tensioner bolt, so it cannot slide out of the discs
    yc, zc = TENS_Y - 2.5 - CORD_D, zt + 4 + CORD_D / 2
    end = np.array([GAP_X + 1, YB - r * 0.7, s["zr"] + r * 0.7])
    e2 = np.array([EYE2_X, EYE_Y, ez])
    cord = [(SPOOL[0] + SPOOL_D * 0.4, SPOOL[1], zb + SPOOL_H), (SPOOL[0], SPOOL[1], LOOP_Z),
            (EYE1_X, EYE_Y, ez), (TENS_X - 3, yc, zc), (TENS_X + 3, yc, zc), tuple(e2), tuple(end)]
    P["cord"] = (path(cord, CORD_D), CORD)
    s["cord_drop"] = seg(cord[1], np.add(cord[1], np.multiply(np.subtract(cord[2], cord[1]), 0.9)), CORD_D)
    d = end - e2
    s["cord_angle"] = math.degrees(math.atan2(math.hypot(d[1], d[2]), d[0]))
    s["cord_run"] = seg(e2 + d * 0.2, end, CORD_D)
    return P, s


# ── CHECKS ────────────────────────────────────────────────────────────────
TOUCH = [  # pairs that are meant to touch or run inside each other
    ("belt", "drive"), ("belt", "guideA"), ("belt", "guideB"), ("belt", "guideC"),
    ("belt", "weight_wheel"), ("belt", "rod"), ("axle_", "board"), ("cord", "rod"),
    ("cord", "belt"), ("cord", "eye"), ("cord", "tens"), ("cord", "spool"),
    ("jar_loop", "hanger"), ("jar_loop", "jar"), ("tens_spring", "tens"),
    ("take_off", "spool_base"), ("take_off", "cord"), ("spool_peg", "spool"), ("grip_bolt", "crank"),
    ("hanger_bolts", "hanger"), ("bearings", "axle"), ("bearings", "hanger_bolts"),

]

def allowed(a, b):
    return any((a.startswith(p) and b.startswith(q)) or (b.startswith(p) and a.startswith(q))
               for p, q in TOUCH)

def clashes(P):
    n = list(P)
    bb = {k: P[k][0].bounding_box() for k in n}
    out = []
    for i, a in enumerate(n):
        for b in n[i + 1:]:
            A, B = bb[a], bb[b]
            if allowed(a, b) or any(A[k] > B[k + 3] or B[k] > A[k + 3] for k in range(3)):
                continue
            v = (P[a][0] ^ P[b][0]).volume()
            if v > 0.5:
                out.append((a, b, round(v, 1)))
    return out

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def check():
    for fl in (ROD_FLATS[0], ROD_DRAWN, ROD_FLATS[1]):
        P, s = build(fl)
        c = clashes(P)
        assert not c, f"clashes with a {fl} mm rod: {c}"
        for k in ("cradle0", "cradle1", "board", "deck", "rail"):
            assert (s["cord_run"] ^ P[k][0]).volume() < 1e-6, f"cord rubs {k}"
        for k in ("cradle0", "cradle1", "board"):
            assert P["belt"][0].min_gap(P[k][0], 5) > 0.2, f"belt rubs {k} ({fl} mm rod)"
        assert (s["cord_drop"] ^ P["spool"][0]).volume() < 1e-6, "cord rubs the spool"
        assert s["lean"] >= 10, "front strand must leave at 170 degrees or less"
        assert 35 <= s["cord_angle"] <= 55, s["cord_angle"]
        assert s["wraps"]["drive"] > 150 and s["wraps"]["C"] > 8, s["wraps"]
        print(f"rod {fl:4.1f} mm: front strand leans {s['lean']:.1f} deg, cord meets rod at "
              f"{s['cord_angle']:.0f} deg, belt {s['length']:.0f} mm, belt-cradle gap "
              f"{min(P['belt'][0].min_gap(P[k][0], 9) for k in ('cradle0', 'cradle1')):.2f} mm")
    # the crank and the hand on it, through a full turn (25 mm for knuckles)
    reach = 80 + 11 + 25
    yg = g.WASHER_T + g.WHEEL_W + 8
    sweep = cyl_y(60, 2 * reach, 96).translate((DRIVE[0], yg, DRIVE[1]))
    arm = cyl_y(8, 2 * 92, 96).translate((DRIVE[0], yg - 8, DRIVE[1]))
    for k, (m, _) in P.items():
        if k.startswith("crank") or k in ("grip_bolt", "axle_drive", "drive"):
            continue
        assert (sweep ^ m).volume() < 0.5, f"hand hits {k}"
        assert (arm ^ m).volume() < 0.5, f"crank arm hits {k}"
    wx = s["pw"][0]
    assert YB - JAR_D / 2 - RAIL_BACK > 10, "jar hits the bench edge"
    assert BACK - g.WASHER_T - 5.3 > RAIL_BACK + 5, "bolt heads reach the bench"
    for c in (DRIVE, GUIDE_A, GUIDE_B, GUIDE_C):
        assert c[1] + 9 < -RAIL_H, "axle hole runs into the rail"
        assert 15 < c[0] < BOARD_W - 15 and -c[1] < BOARD_H - 15, "axle too near the board edge"
    assert P["rod"][0].bounding_box()[5] < 0, "rod stands above the bench top"
    assert WEIGHT_Z + 14 < -BOARD_H, "hanger rises behind the board"
    print("belt wrap:", {k: round(v) for k, v in s["wraps"].items()})
    print(f"brass rod {s['brass_len']:.0f} mm; weight pulley x {wx:.1f}; "
          f"jar to bench edge {YB - JAR_D / 2 - RAIL_BACK:.1f} mm; "
          f"rod top {P['rod'][0].bounding_box()[5]:.1f} mm")
    print("no clashes")


# ── DRAWING ───────────────────────────────────────────────────────────────
def project(eye, size, focus=None, half=None, P=None):
    """Isometric projection, fitted to the parts unless focus/half are given."""
    f = -np.array(eye, float); f /= np.linalg.norm(f)
    right = np.cross((0, 0, 1), f); right /= np.linalg.norm(right)   # flipped: see top
    up = np.cross(f, right)
    M = np.stack([right, up, f])
    if focus is None:
        v = np.concatenate([np.asarray(m.to_mesh().vert_properties)[:, :3] for m, _ in P.values()]) @ M.T
        lo, hi = v.min(0), v.max(0)
        c = (lo + hi) / 2
        k = min((size[0] - 60) / (hi[0] - lo[0]), (size[1] - 60) / (hi[1] - lo[1]))
    else:
        c, k = M @ np.array(focus, float), size[0] / 2 / half
    def proj(p, ss=1):
        q = np.atleast_2d(np.asarray(p, float)) @ M.T - c
        return np.column_stack([(size[0] / 2 + q[:, 0] * k) * ss, (size[1] / 2 - q[:, 1] * k) * ss, q[:, 2]])
    return proj, right, up, f

def render(name, eye, size, labels, focus=None, half=None):
    """Orthographic z-buffer render with ink lines at edges."""
    from PIL import Image, ImageDraw, ImageFont
    import matplotlib
    P, _ = build()
    proj, right, up, f = project(eye, size, focus, half, P)
    W, H = size[0] * 2, size[1] * 2
    zb = np.full((H, W), np.inf); idb = np.zeros((H, W), int)
    nb = np.zeros((H, W, 3)); col = np.full((H, W, 3), 255.0)
    L = right * -0.3 + up * 0.6 - f * 0.75; L /= np.linalg.norm(L)
    for pid, (nm, (man, c)) in enumerate(P.items(), 1):
        me = man.to_mesh()
        v = np.asarray(me.vert_properties)[:, :3].astype(float); t = np.asarray(me.tri_verts)
        q = proj(v, 2)
        tri = v[t]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ln = np.linalg.norm(n, axis=1); ok = ln > 1e-9
        n[ok] /= ln[ok, None]
        for i in np.where(ok & (n @ f < -1e-4))[0]:
            a, b, cc = q[t[i]]
            x0 = max(int(min(a[0], b[0], cc[0])), 0); x1 = min(int(max(a[0], b[0], cc[0])) + 2, W)
            y0 = max(int(min(a[1], b[1], cc[1])), 0); y1 = min(int(max(a[1], b[1], cc[1])) + 2, H)
            if x0 >= x1 or y0 >= y1:
                continue
            X = np.arange(x0, x1) + 0.5; Y = (np.arange(y0, y1) + 0.5)[:, None]
            D = (b[1] - cc[1]) * (a[0] - cc[0]) + (cc[0] - b[0]) * (a[1] - cc[1])
            if abs(D) < 1e-9:
                continue
            u = ((b[1] - cc[1]) * (X - cc[0]) + (cc[0] - b[0]) * (Y - cc[1])) / D
            w = ((cc[1] - a[1]) * (X - cc[0]) + (a[0] - cc[0]) * (Y - cc[1])) / D
            z = u * a[2] + w * b[2] + (1 - u - w) * cc[2]
            m = (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6) & (z < zb[y0:y1, x0:x1])
            if m.any():
                zb[y0:y1, x0:x1][m] = z[m]; idb[y0:y1, x0:x1][m] = pid
                nb[y0:y1, x0:x1][m] = n[i]
                col[y0:y1, x0:x1][m] = np.array(c) * (0.62 + 0.42 * max(0.0, float(n[i] @ L)))
    edge = np.zeros((H, W), bool)
    for ax in (0, 1):
        s0 = [slice(None)] * 2; s1 = [slice(None)] * 2
        s0[ax] = slice(None, -1); s1[ax] = slice(1, None); s0, s1 = tuple(s0), tuple(s1)
        with np.errstate(invalid="ignore"):
            e = (idb[s0] != idb[s1]) | ((nb[s0] * nb[s1]).sum(-1) < 0.8) & (idb[s0] > 0)
            e |= np.abs(zb[s0] - zb[s1]) > 12
        edge[s0] |= e; edge[s1] |= e
    col[edge] = col[edge] * 0.25
    im = Image.fromarray(np.clip(col, 0, 255).astype("uint8")).resize(size, Image.LANCZOS)
    dr = ImageDraw.Draw(im)
    font = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), "fonts/ttf/DejaVuSans-Bold.ttf"), 19)
    for txt, p, (lx, ly) in labels:
        x, y = proj(p)[0, :2]
        tw = dr.textlength(txt, font=font)
        cx = min(max(lx, x), lx + tw); cy = ly if y < ly else ly + 24
        dr.line([(cx, cy), (x, y)], fill=(30, 30, 30), width=2)
        dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(30, 30, 30))
        dr.rectangle([lx - 6, ly - 3, lx + tw + 6, ly + 26], fill="white", outline=(120, 120, 120))
        dr.text((lx, ly), txt, fill=(20, 20, 20), font=font)
    im.quantize(128).save(os.path.join(VIEW_DIR, f"{name}.png"), optimize=True)
    return name

def views():
    s = solve(ROD_DRAWN); wx, wz = s["pw"]; zr = s["zr"]
    iso = math.sqrt(2) * math.tan(math.radians(35.264))      # true isometric
    front, rear = (1, 1, iso), (-1, -1, iso)
    ez = DECK_T + g.EYE_Z
    ca = math.radians(CRANK_ANGLE)
    grip = (DRIVE[0] + 80 * math.cos(ca), 62, DRIVE[1] - 80 * math.sin(ca))
    return [
        ("assembly-front", front, (1500, 1350), [
            ("bench top", (-300, -150, 0), (420, 80)),
            ("feed bracket (4)", (BRACKETS_X[1], 38, -20), (60, 640)),
            ("1\u00d74 rail", (-350, BACK, -70), (60, 520)),
            ("brass take-off loop", (SPOOL[0], SPOOL[1], LOOP_Z), (560, 130)),
            ("spool", (SPOOL[0], SPOOL[1] + 20, 90), (570, 250)),
            ("cord deck", (60, -110, DECK_T), (800, 380)),
            ("rod section", (330, YB, zr), (920, 560)),
            ("face board", (30, 0, -240), (290, 860)),
            ("drive wheel", (DRIVE[0] + 10, 12, DRIVE[1] + 30), (672, 690)),
            ("crank", grip, (850, 1080)),
            ("guide wheels (3)", (GUIDE_B[0] + 12, 22, GUIDE_B[1] - 12), (690, 1160)),
            ("weight fork", (wx, 30, wz - 30), (330, 1090)),
            ("weight jar", (wx + 20, YB + 30, wz - 170), (300, 1230)),
        ]),
        ("assembly-rear", rear, (1500, 1200), [
            ("brass take-off loop", (SPOOL[0], SPOOL[1], LOOP_Z), (1150, 110)),
            ("spool, standing still", (SPOOL[0], SPOOL[1] - 25, 60), (560, 830)),
            ("spool base", (SPOOL[0] - 5, SPOOL[1] - 34, DECK_T + 6), (700, 960)),
            ("tensioner", (TENS_X, TENS_Y, 66), (640, 180)),
            ("eye 2", (EYE2_X, EYE_Y, ez + 7), (480, 130)),
            ("cord deck, screwed to the rail", (60, -120, DECK_T), (90, 690)),
            ("bench top", (200, -150, 0), (60, 480)),
            ("1\u00d74 rail", (-300, BACK - 9, 0), (1290, 560)),
        ], (-40, -60, 60), 290),
        ("assembly-cradle", front, (1500, 1200), [
            ("eye 2", (EYE2_X + 7, EYE_Y, ez), (900, 110)),
            ("tensioner", (TENS_X + 12, TENS_Y + 14, 28), (260, 60)),
            ("cord", (EYE2_X + 24, EYE_Y + 14, ez - 19), (930, 330)),
            ("belt, one full turn", (GAP_X, YB, zr + 7), (980, 560)),
            ("45\u00b0 relief", (97, 29, -23), (330, 940)),
            ("front strand, to guide C", (97.7, YB + 5, -60), (150, 1060)),
            ("rear strand, to guide A", (s["xa"], YB - 5, -76), (880, 1120)),
            ("adjusting slots", (134, 7, -52), (1090, 1020)),
        ], (95, 0, -10), 120),
    ]

def layout_svg():
    """Rail elevation, face board elevation with the belt path, and deck plan."""
    W, H = 1150, 1560
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif" font-size="16">',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>']
    view = {}
    def frame(k, ox, oy):
        view.update(X=lambda x: round(ox + x * k, 1), Z=lambda z: round(oy - z * k, 1), k=k)
    X = lambda x: view["X"](x)
    Z = lambda z: view["Z"](z)
    def rect(x0, x1, z0, z1, st):
        o.append(f'<rect x="{X(x0)}" y="{Z(z1)}" width="{(x1-x0)*view["k"]:.1f}" height="{(z1-z0)*view["k"]:.1f}" {st}/>')
    def text(x, y, t, anchor="start", extra=""):
        o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{t}</text>')
    def circ(x, z, rr, st):
        o.append(f'<circle cx="{X(x)}" cy="{Z(z)}" r="{rr*view["k"]:.1f}" {st}/>')
    def line(d, w=1.5, arrow=True):
        o.append(f'<path d="{d}" fill="none" stroke="#222" stroke-width="{w}"' + (' marker-end="url(#a)"/>' if arrow else "/>"))
    def title(y, t, sub):
        text(40, y, t, extra='font-size="21" font-weight="bold"'); text(40, y + 22, sub, extra='fill="#555"')
    n = lambda v: f"{v:g}"
    B = 'font-weight="bold"'
    wood = 'fill="#f3e7d2" stroke="#333" stroke-width="1.5"'
    rail = 'fill="#dcb98a" stroke="#333" stroke-width="1.5"'
    blue = 'fill="#cfe0f2" stroke="#333" stroke-width="1.5"'
    orange = 'fill="#f0a458" fill-opacity="0.8" stroke="#333" stroke-width="1.5"'
    hole = 'fill="#fff" stroke="#000" stroke-width="2"'

    title(34, "1. Rail from the front", f"1\u00d74, {RAIL_X[1]-RAIL_X[0]:.0f} mm long. Distances from the rail\u2019s left end (mm). Top edge flush with the bench top.")
    frame(0.88, 40 - RAIL_X[0] * 0.88, 110)
    L = RAIL_X[0]
    rect(*RAIL_X, -RAIL_H, 0, rail)
    rect(0, BOARD_W, -RAIL_H - 20, 0, wood)
    text(X(70), Z(-60), "face board", "middle")
    for x in BRACKETS_X:
        rect(x - 15, x + 15, -g.FEED_H, 0, blue)
        text(X(x), Z(-RAIL_H) + 22, n(x - L), "middle", B)
    for x in BENCH_SCREWS_X:
        circ(x, BENCH_SCREW_Z, 4, hole)
        text(X(x), Z(BENCH_SCREW_Z) + 24, n(x - L), "middle", 'font-size="14"')
    for x, a in ((0, "end"), (BOARD_W, "start")):
        text(X(x) + (-6 if a == "end" else 6), Z(-RAIL_H) + 22, n(x - L), a, 'fill="#555"')
    rect(DECK[0], DECK[1], 0, DECK_T, wood)
    text(X(DECK[0]), Z(DECK_T) - 6, n(DECK[0] - L), "middle"); text(X(DECK[1]), Z(DECK_T) - 6, n(DECK[1] - L), "middle")
    text(X((DECK[0] + DECK[1]) / 2), Z(DECK_T) - 6, "cord deck", "middle")
    text(X(BRACKETS_X[0]) - 14, Z(-RAIL_H) + 44, "Blue: feed brackets (centres). White circles: screws into the bench.", extra='fill="#555"')

    title(290, "2. Face board from the front", f"{BOARD_W:.0f} \u00d7 {BOARD_H:.0f} \u00d7 {g.BOARD_T:.0f} mm. (from the board\u2019s left edge, down from its top edge)")
    frame(1.7, 330, 370)
    s = solve(ROD_DRAWN)
    rect(-110, 420, -RAIL_H, 0, rail)
    rect(0, BOARD_W, -BOARD_H, 0, 'fill="#f3e7d2" fill-opacity="0.93" stroke="#333" stroke-width="2"')
    rect(-110, 420, s["zr"] - 4, s["zr"] + 4, 'fill="#d9b45f" stroke="#333"')
    for x, z in BOARD_SCREWS:
        circ(x, z, 2.2, hole)
    for sg in (-1, 1):
        e, Lc, leg = GAP_X + sg * g.CRADLE_GAP / 2, g.CRADLE_LEN, g.CRADLE_LEN / 2 - 2.7
        zl, zt = g.TROUGH_Z - g.CRADLE_LAND, g.TROUGH_Z
        for pts in ([(0, zt - g.CRADLE_DROP), (0, zl), (Lc, zl), (Lc, zt - g.CRADLE_DROP)],
                    [(0, zl), (leg, zl - leg), (Lc - leg, zl - leg), (Lc, zl), (Lc, zt + g.TROUGH_R), (0, zt + g.TROUGH_R)]):
            o.append('<polygon points="' + " ".join(f"{X(e + sg * a)},{Z(b)}" for a, b in pts) + f'" {orange}/>')
        for z in g.CRADLE_SCREWS:
            circ(e + sg * Lc / 2, zt + z, 2.2, hole)
    circ(*DRIVE, g.DRIVE_OD / 2, blue)
    circ(*DRIVE, 92, 'fill="none" stroke="#999" stroke-dasharray="3 5"')
    for c in (GUIDE_A, GUIDE_B, GUIDE_C, s["pw"]):
        circ(*c, g.IDLER_OD / 2, blue)
    o.append('<polyline points="' + " ".join(f"{X(q[0])},{Z(q[2])}" for q in s["loop"])
             + '" fill="none" stroke="#c03030" stroke-width="4" stroke-linejoin="round" opacity="0.9"/>')
    for nm, c, tx, ty, an in (("Drive wheel", DRIVE, X(DRIVE[0]), Z(DRIVE[1]) - 62, "middle"),
                              ("Guide A", GUIDE_A, X(188), Z(-236), "start"),
                              ("Guide B", GUIDE_B, X(153), Z(-272), "start"),
                              ("Guide C", GUIDE_C, X(-8), Z(-175) + 6, "end")):
        circ(*c, 4.25, hole)
        text(tx, ty, f"{nm} ({n(c[0])}, {n(-c[1])}) \u00d88.5", an, B)
    line(f"M{X(186)} {Z(-232)}L{X(GUIDE_A[0] + 6)} {Z(GUIDE_A[1] - 4)}")
    line(f"M{X(-6)} {Z(-175)}L{X(GUIDE_C[0] - 7)} {Z(-175)}")
    xs = [GAP_X + q * (g.CRADLE_GAP + g.CRADLE_LEN) / 2 for q in (-1, 1)]
    zs = [-(g.TROUGH_Z + z) for z in g.CRADLE_SCREWS]
    text(X(-8), Z(-112), "Cradle screws", "end", B)
    text(X(-8), Z(-112) + 20, f"x = {n(xs[0])} and {n(xs[1])}", "end")
    text(X(-8), Z(-112) + 40, f"{n(zs[0])} and {n(zs[1])} down", "end")
    line(f"M{X(-6)} {Z(-112)}L{X(xs[0] - 4)} {Z(-zs[1] - 2)}")
    text(X(312), Z(-112), "Board screws to rail", "start", B)
    text(X(312), Z(-112) + 20, "20 mm from each side,", "start"); text(X(312), Z(-112) + 40, "20 and 70 down", "start")
    line(f"M{X(318)} {Z(-104)}L{X(284)} {Z(-73)}")
    a0, a1 = math.radians(-4), math.radians(-50)
    line(f"M{X(DRIVE[0] + 98 * math.cos(a0))} {Z(DRIVE[1] + 98 * math.sin(a0) - 0)}A{98*1.7:.0f} {98*1.7:.0f} 0 0 1 {X(DRIVE[0] + 98 * math.cos(a1))} {Z(DRIVE[1] + 98 * math.sin(a1))}", 2.5)
    text(X(344), Z(-205), "crank clockwise")
    line(f"M{X(320)} {Z(14)}h130", 2.5); text(X(320), Z(20), "rod feeds left to right")
    wx, wz = s["pw"]
    rect(wx - 10, wx + 10, wz - g.HANGER_L, wz, orange)
    text(X(wx + 28), Z(wz) + 6, "weight pulley and fork"); text(X(wx + 28), Z(wz) + 26, f"jar hangs {g.HANGER_L:.0f} mm below the axle", extra='fill="#555"')

    y0 = 1240
    title(y0, "3. Cord deck from above", f"{DECK[1]-DECK[0]:.0f} \u00d7 {DECK[3]-DECK[2]:.0f} \u00d7 {DECK_T:.0f} mm. (from the deck\u2019s left end, back from its front edge)")
    frame(1.6, 200 - DECK[0] * 1.6, y0 + 60 + -DECK[2] * -1.6 + 0)
    # plan: Y toward the operator is down the page
    Zp = lambda y: round(y0 + 50 + (y - DECK[2]) * 1.6, 1)
    def prect(x0, x1, ya, yb, st):
        o.append(f'<rect x="{X(x0)}" y="{Zp(ya)}" width="{(x1-x0)*1.6:.1f}" height="{(yb-ya)*1.6:.1f}" {st}/>')
    def pc(x, y, rr, st):
        o.append(f'<circle cx="{X(x)}" cy="{Zp(y)}" r="{rr*1.6:.1f}" {st}/>')
    prect(DECK[0], DECK[1], DECK[2], DECK[3], wood)
    prect(DECK[0] - 60, DECK[1] + 60, RAIL_BACK, BACK, 'fill="none" stroke="#777" stroke-dasharray="6 4"')
    text(X(DECK[1]) + 8, Zp(BACK - 5), "rail (under)", extra='fill="#555"')
    prect(EYE1_X - 20, EYE1_X + 20, EYE_Y - 7, EYE_Y + 7, orange); prect(EYE2_X - 20, EYE2_X + 20, EYE_Y - 7, EYE_Y + 7, orange)
    prect(TENS_X - 20, TENS_X + 20, TENS_Y - 15, TENS_Y + 15, blue); pc(TENS_X, TENS_Y, 2.5, hole)
    prect(SPOOL[0] - g.ROD_BOSS_R, SPOOL[0], SPOOL[1] - 7, SPOOL[1] + 7, orange)
    pc(*SPOOL, 35, orange); pc(*SPOOL, 4, hole); pc(SPOOL[0] - g.ROD_BOSS_R, SPOOL[1], 2, hole)
    for x in (-150, -90, 85):
        pc(x, BACK - RAIL_T / 2, 2.2, hole)
    cx, cy = TENS_X, TENS_Y - 3.1
    pts = [(SPOOL[0], SPOOL[1]), (EYE1_X, EYE_Y), (cx, cy), (EYE2_X, EYE_Y), (EYE2_X + 27, DECK[3] + 8)]
    o.append('<polyline points="' + " ".join(f"{X(a)},{Zp(b)}" for a, b in pts) + '" fill="none" stroke="#28824a" stroke-width="2.5"/>')
    d = lambda x, y: f"({n(x - DECK[0])}, {n(DECK[3] - y)})"
    text(X(SPOOL[0] + 42), Zp(SPOOL[1] - 22), f"spool peg {d(*SPOOL)}", "start", B)
    text(X(EYE1_X - 6), Zp(EYE_Y - 34), f"eye 1 {d(EYE1_X, EYE_Y)}", "middle", B); line(f"M{X(EYE1_X - 6)} {Zp(EYE_Y - 32)}L{X(EYE1_X)} {Zp(EYE_Y - 8)}")
    text(X(TENS_X + 14), Zp(TENS_Y - 42), f"tensioner bolt {d(TENS_X, TENS_Y)}", "start", B); line(f"M{X(TENS_X + 14)} {Zp(TENS_Y - 40)}L{X(TENS_X + 1)} {Zp(TENS_Y - 4)}")
    text(X(EYE2_X + 14), Zp(EYE_Y - 34), f"eye 2 {d(EYE2_X, EYE_Y)}", "start", B); line(f"M{X(EYE2_X + 14)} {Zp(EYE_Y - 32)}L{X(EYE2_X + 2)} {Zp(EYE_Y - 8)}")
    text(X(DECK[0]), Zp(DECK[3]) + 24, f"screws into the rail at {n(-150-DECK[0])}, {n(-90-DECK[0])} and {n(85-DECK[0])}, {RAIL_T/2:g} back", extra='fill="#555"')
    o.append("</svg>")
    with open(os.path.join(VIEW_DIR, "layout.svg"), "w") as fh:
        fh.write("\n".join(o))

if __name__ == "__main__":
    check()
    if "--check" not in sys.argv:
        os.makedirs(VIEW_DIR, exist_ok=True)
        layout_svg()
        with ProcessPoolExecutor(3) as ex:
            for f in [ex.submit(render, *v) for v in views()]:
                print("drew", f.result())
