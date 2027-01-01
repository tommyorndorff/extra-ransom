#!/usr/bin/env python3
"""3D model of the couch fly-tying table: isometric renders, clash check and the printed cup.

Imports tools/woodworking/fly_tying_table_drawings.py for every dimension, so it needs the
repo layout. Writes fly_tying_cup.stl (mm) beside this script and
fly-tying-table-{couch,tray,fold,exploded}.png into ../woodworking/. The vise is modelled on
the owner's photo with guessed sizes; the light, can and couch are stand-ins.

Usage: pip install manifold3d numpy matplotlib pillow
       python3 generate_fly_tying_table.py [view ...]
"""
import math
import os
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import fly_tying_table_drawings as t  # noqa: E402

VIEWS = os.path.join(HERE, "..", "woodworking")
CHERRY, CHERRY2, PLY = (196, 128, 82), (214, 150, 102), (236, 214, 172)
STEEL, DARK, PAD, GREEN = (176, 186, 194), (74, 80, 88), (120, 138, 122), (113, 158, 135)
COUCH, LAMP, BRASS = (186, 196, 182), (250, 226, 130), (206, 168, 84)

# printed cup, mm
CUP_D, RIM_D, CUP_WALL, CUP_FLOOR = 80.5, 92.0, 1.6, 2.0
CUP_RIM_T = 2.4


def box(x0, y0, z0, x1, y1, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl(x, y, z0, z1, d, n=48):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, n).translate([x, y, z0])


def tube(pts, d):
    """Round bar along a polyline."""
    out = Manifold()
    ball = Manifold.sphere(d / 2, 20)
    for a, b in zip(pts, pts[1:]):
        out += Manifold.hull(ball.translate(list(a)) + ball.translate(list(b)))
    return out


def cup_mm():
    h = (t.DECK_TOP - t.FLOOR_TOP) * 25.4 + CUP_RIM_T - 0.5      # hangs by its rim, 0.5 off the floor
    r, R = CUP_D / 2, RIM_D / 2
    return Manifold.revolve(CrossSection([[
        (0, 0), (r - 2, 0), (r, 2), (r, h - CUP_RIM_T), (R, h - CUP_RIM_T), (R, h),
        (r - CUP_WALL, h), (r - CUP_WALL, CUP_FLOOR + 6), (r - CUP_WALL - 6, CUP_FLOOR),
        (0, CUP_FLOOR)]]), 180), h


def tenon(lo, hi):
    """Loose tenon as a box, a hair short so its ends don't touch the mortise."""
    return box(*lo, *hi)


def dominos():
    """{name: solid}, tray in tray coordinates lifted onto the stand."""
    out, z0 = {}, t.TRAY_Z
    d = t.DOM_F
    for s, x in ((-1, t.T), (1, t.W - t.T)):
        for n, y, zs in (("front", t.DOM_OFF, [t.FRONT_H / 2]), ("back", t.D - t.DOM_OFF, [.85, t.BACK_H - .75])):
            for z in zs:
                out[f"domino tray {n} {s}{z}"] = tenon((x - d["side"] + .02, y - d["t"] / 2, z0 + z - d["w"] / 2),
                                                       (x + d["side"] - .02, y + d["t"] / 2, z0 + z + d["w"] / 2))
    d = t.DOM_R
    for n, x0 in (("near", t.LEG_X + t.LEG_T), ("far", t.X_IN + t.LEG_T)):
        y0, z0, y1, z1 = t.rail(n)
        y, z = (y0 + y1) / 2, (z0 + z1) / 2
        for s, x in ((-1, x0), (1, t.W - x0)):
            a, b = (d["side"], d["other"]) if s < 0 else (d["other"], d["side"])
            out[f"domino {n} {s}"] = tenon((x - a + .02, y - d["w"] / 2, z - d["t"] / 2),
                                           (x + b - .02, y + d["w"] / 2, z + d["t"] / 2))
    return out


def extrude_x(profile, x0, x1):
    """Extrude a (y, z) outline along x."""
    c = CrossSection([profile])
    if c.area() < 1e-9:
        c = CrossSection([profile[::-1]])
    return Manifold.extrude(c, x1 - x0).rotate([90, 0, 90]).translate([x0, 0, 0])


def tray():
    """The tray's parts sitting on the stand: {name: (solid, colour)}."""
    g, p, up = t.GROOVE, t.PLAY, [0, 0, t.TRAY_Z]
    dom = Manifold()
    for m in dominos().values():
        dom += m
    groove = box(t.T - g, t.T - g, t.FLOOR_Z, t.W - t.T + g, t.D - t.T + g, t.FLOOR_TOP)
    dado = box(t.T - g, t.DECK_Y, t.DECK_Z, t.W - t.T + g, t.D - t.T, t.DECK_TOP)
    y0, y1, z0, z1 = t.SLOT
    r = (z1 - z0) / 2
    bar = Manifold.cylinder(t.W + 2, r, r, 48).rotate([0, 90, 0])
    slot = Manifold.hull(bar.translate([-1, y0 + r, z0 + r]) + bar.translate([-1, y1 - r, z0 + r]))
    side = extrude_x(t.side_profile(), 0, t.T)
    deck = box(t.T - g + p, t.DECK_Y, t.DECK_Z, t.W - t.T + g - p, t.D - t.T, t.DECK_TOP)
    for d, y, xs in (t.HOLES_S, t.HOLES_L, (t.CUP_HOLE, t.CUP_Y, t.CUP_X)):
        for x in xs:
            deck -= cyl(x, y, 0, 9, d)
    floor = box(t.T - g + p, t.T - g + p, t.FLOOR_Z, t.W - t.T + g - p, t.D - t.T + g - p, t.FLOOR_TOP)
    cut = groove + dado + slot
    P = {
        "left side": (side - cut, CHERRY), "right side": (side.translate([t.W - t.T, 0, 0]) - cut, CHERRY),
        "front": (box(t.T, 0, 0, t.W - t.T, t.T, t.FRONT_H) - groove, CHERRY),
        "back": (box(t.T, t.D - t.T, 0, t.W - t.T, t.D, t.BACK_H) - groove, CHERRY),
        "floor": (floor, PLY), "deck": (deck, PLY)}
    for i, (x, y) in enumerate(t.MAG_FLOOR):
        m = cyl(x, y, t.FLOOR_TOP - t.MAG_T, t.FLOOR_TOP, t.MAG_D)
        P["floor"] = (P["floor"][0] - m, PLY)
        P[f"magnet {i}"] = (m, DARK)
    a, b, c, e = t.packer()
    x = t.X_IN
    P["packer"] = (box(x, a, c, t.W - x, b, e).translate([0, 0, -t.TRAY_Z]), CHERRY)
    x = (t.W - t.CLEAT_L) / 2
    for i, (y0, y1, z0, z1) in enumerate(t.cleats()):
        P[f"cleat {i}"] = (box(x, y0, z0, t.W - x, y1, z1).translate([0, 0, -t.TRAY_Z]), CHERRY2)
    out = {}
    for n, (m, c) in P.items():
        m = m.translate(up)
        out[n] = (m - dom if c == CHERRY else m, c)
    return out


def frame(n):
    """One X frame, open: two legs and a top rail; the near one also has the stretcher."""
    dom = Manifold()
    for m in dominos().values():
        dom += m
    y, z = t.pivot()
    x = t.LEG_X if n == "near" else t.X_IN
    hole = Manifold.cylinder(t.W + 2, t.BOLT / 2, t.BOLT / 2, 32).rotate([0, 90, 0]).translate([-1, y, z])
    P, c = {}, CHERRY if n == "near" else CHERRY2
    for s, a in (("left", x), ("right", t.W - x - t.LEG_T)):
        P[f"{n} leg {s}"] = (extrude_x(t.leg(n), a, a + t.LEG_T) - hole - dom, c)
        for y0 in (t.LINE[n][0],):
            P[f"{n} glide {s}"] = (cyl(a + t.LEG_T / 2, y0, 0, t.GLIDE, .7), DARK)
    y0, z0, y1, z1 = t.rail(n)
    P[f"{n} rail"] = (box(x + t.LEG_T, y0, z0, t.W - x - t.LEG_T, y1, z1) - dom, c)
    if n == "near":
        P["near stretcher"] = (extrude_x(t.stretcher(), t.LEG_X, t.W - t.LEG_X), CHERRY)
    return P


def bolts():
    """Carriage bolt, washer between the legs, washer and lock nut, each side."""
    y, z = t.pivot()
    def rod(x0, x1, d, n=32):
        return Manifold.cylinder(x1 - x0, d / 2, d / 2, n).rotate([0, 90, 0]).translate([x0, y, z])
    a, b = t.LEG_X, t.X_IN + t.LEG_T
    left = rod(a, b + .4, t.BOLT - .01) + rod(a - .16, a, .68) + rod(t.X_IN - t.WASHER, t.X_IN, .75) \
        + rod(b, b + .06, .75) + rod(b + .06, b + .36, .55, 6)
    return {"bolt left": (left, STEEL), "bolt right": (left.mirror([1, 0, 0]).translate([t.W, 0, 0]), STEEL)}


def straps():
    """Two webbing straps, rail to rail, that stop the stand spreading with the tray off."""
    (_, a0, a1, a2), (b0, b1, _, b2) = t.rail("near"), t.rail("far")
    P = {}
    for s, x in (("left", t.X_IN + t.LEG_T + .1), ("right", t.W - t.X_IN - t.LEG_T - 1.1)):
        ends = [box(x, a1, a0 + .1, x + 1, a1 + .06, a0 + .2), box(x, b0 - .06, b1 + .1, x + 1, b0, b1 + .2)]
        P[f"strap {s}"] = (Manifold.hull(ends[0] + ends[1]), DARK)
    return P


def stand():
    return {**frame("near"), **frame("far"), **bolts(), **straps()}


def turn(P, deg, dz=0):
    """Turn parts about the pivot bolts."""
    y, z = t.pivot()
    return {k: (m.translate([0, -y, -z]).rotate([deg, 0, 0]).translate([0, y, z + dz]), c) for k, (m, c) in P.items()}


def folding(q):
    """The stand folded by fraction q, standing upright on the floor."""
    P = {**turn(frame("near"), -q * t.tilt("near")), **turn({**frame("far"), **bolts()}, q * t.tilt("far"))}
    lo = min(m.bounding_box()[2] for m, _ in P.values())
    return {k: (m.translate([0, 0, -lo]), c) for k, (m, c) in P.items()}


def check_fold():
    """Close the X in 1 degree steps: the inner frame may not touch the outer one."""
    def solid(P):
        out = Manifold()
        for m, _ in P.values():
            out += m
        return out
    A, B = solid(frame("near")), solid(frame("far"))
    n = math.ceil(t.fold_deg())
    for i in range(n + 1):
        a = t.fold_deg() * i / n
        v = (A ^ turn({"m": (B, 0)}, a)["m"][0]).volume()
        if v > 2e-3:
            raise SystemExit(f"CHECK FAILED: the frames touch {a:.0f} deg into the fold ({v:.3f} in3)")
    bb = solid(folding(1)).bounding_box()
    print("folds clear; folded {:.2f} wide x {:.2f} thick x {:.2f} long with glides and bolts".format(*(bb[i + 3] - bb[i] for i in range(3))))


def gear():
    """The vise from the owner's photo (sizes guessed), and stand-ins for the rest."""
    P, (bx, by), (bw, bd, bh) = {}, t.BASE_AT, t.BASE
    f = t.TRAY_Z + t.FLOOR_TOP
    px, py, top = bx + 1.0, by + bd / 2, f + bh + 8.2
    base = box(bx, by, f, bx + bw, by + bd, f + bh)
    for y in (by + .35, by + bd / 2 + .15):
        base -= box(bx + bw - 2.5, y, f + bh - .12, bx + bw - .35, y + bd / 2 - .5, f + bh + 1)
    P["vise base"] = (base, DARK)
    P["vise socket"] = (cyl(px, py, f + bh, f + bh + 1.3, .85)
                        + tube([(px, py, f + bh + .8), (px, py - .95, f + bh + .8)], .5), DARK)
    P["vise stem"] = (cyl(px, py, f + bh + 1.3, top, .42), STEEL)
    P["vise head"] = (tube([(px - .5, py, top + .35), (px + .5, py, top + .35)], .95), STEEL)
    P["vise knob"] = (cyl(0, 0, 0, 1.1, .7).rotate([0, -90, 0]).translate([px - .85, py, top + .35]), BRASS)
    P["vise crank"] = (tube([(px - 1.5, py, top + .2), (px - 1.5, py, top - 1.4)], .26), STEEL)
    jx, jz = px + 2.5, top - .55
    P["vise arm"] = (tube([(px + .8, py, top + .35), (px + 1.3, py, top + .3), (jx - .3, py, jz - .35)], .3), STEEL)
    P["vise jaws"] = (Manifold.hull(box(jx - .5, py - .2, jz - .75, jx + .05, py + .2, jz - .15)
                                    + box(jx + .3, py - .05, jz + .1, jx + .45, py + .05, jz + .2)), DARK)
    hx, hz = jx + .45, jz + .15
    P["vise hook"] = (tube([(hx - .1, py, hz), (hx + .05, py, hz + .15), (hx, py, hz + .4),
                            (hx + .25, py, hz + .45), (hx + .95, py, hz + .45)], .07), STEEL)
    mz = f + bh + 3.6
    P["vise material clip"] = (tube([(px - 1.2, py - .35, mz), (px + 3.9, py - .35, mz), (px + 4.2, py - .35, mz + .4),
                                     (px + 4.2, py - .35, mz + 3.6)], .12)
                               + box(px - .3, py - .45, mz - .22, px + .3, py + .3, mz + .22)
                               + cyl(0, 0, 0, .6, .3).rotate([0, 90, 0]).translate([px + 3.9, py - .35, mz + 3.6]), STEEL)
    z = t.TRAY_Z + t.SIDE_H
    y = 7.9
    P["light clip"] = (box(-.35, y - .7, z - .55, -.02, y + .7, z + .35) + box(-.35, y - .7, z + .02, t.T + .35, y + .7, z + .35)
                       + box(t.T + .02, y - .7, z - .55, t.T + .35, y + .7, z + .35), DARK)
    neck = [(.4 + 9.5 * a ** 2.1, y + 1.6 * math.sin(math.pi * a) - 1.0 * a, z + .3 + 14.5 * math.sin(a * 1.9))
            for a in (i / 24 for i in range(25))]
    P["light neck"] = (tube(neck, .4), DARK)
    e = neck[-1]
    P["light head"] = (Manifold.cylinder(1.7, 1.5, .55, 40).translate([e[0], e[1], e[2] - 1.6]), (238, 240, 242))
    P["light lens"] = (cyl(e[0], e[1], e[2] - 1.66, e[2] - 1.61, 2.6), LAMP)
    c, _ = cup_mm()
    k = 1 / 25.4
    P["printed cup"] = (c.scale([k, k, k]).translate([t.CUP_X[1], t.CUP_Y, f + .5 * k]), GREEN)
    P["can"] = (cyl(t.CUP_X[0], t.CUP_Y, f, f + 4.8, 2.6), (200, 92, 72))
    d, hy, xs = t.HOLES_L
    for i, x in enumerate(xs[:3]):
        P[f"bobbin {i}"] = (cyl(x, hy, f, f + 3.4, .3) + cyl(x, hy, f + 3.3, f + 4.1, .65),
                            [(190, 60, 60), (60, 110, 160), (200, 160, 60)][i])
    d, hy, xs = t.HOLES_S
    for i in (0, 2, 3, 5):
        P[f"tool {i}"] = (cyl(xs[i], hy, f, f + 4.3 + .3 * (i % 3), .3), STEEL)
    return P


def couch():
    x0, x1, e = -7, t.W + 7, t.COUCH_EDGE
    m = {"couch base": box(x0, -22, t.COUCH_GAP, x1, e - .6, 12.5), "couch back": box(x0, -28, t.COUCH_GAP, x1, -22.05, 33)}
    for i, (a, b) in enumerate(((x0 + .1, t.W / 2 - .1), (t.W / 2 + .1, x1 - .1))):
        m[f"couch cushion {i}"] = box(a, -21.9, 12.6, b, e, t.SEAT_Z)
    for i, (x, y) in enumerate(((x0 + 2, e - 4), (x1 - 2, e - 4))):
        m[f"couch leg {i}"] = cyl(x, y, 0, t.COUCH_GAP, 1.8)
    return {n: (v, DARK if "leg" in n else COUCH) for n, v in m.items()}


def check(P, G, C):
    for n, (m, _) in P.items():
        if m.volume() <= 0 or len(m.decompose()) != 1:
            raise SystemExit(f"CHECK FAILED: {n} is not one solid")
    A = {**{k: v[0] for k, v in {**P, **G, **C}.items()}, **dominos()}
    bb = {n: m.bounding_box() for n, m in A.items()}
    names = list(A)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a.split()[0] == b.split()[0] and a in G and b in G:      # parts of one vise or light
                continue
            p, q = bb[a], bb[b]
            if any(p[k] > q[k + 3] or q[k] > p[k + 3] for k in range(3)):
                continue
            v = (A[a] ^ A[b]).volume()
            if v > 2e-4:
                raise SystemExit(f"CHECK FAILED: {a} overlaps {b} by {v:.4f} in3")
    c, h = cup_mm()
    if not (CUP_D < t.CUP_HOLE * 25.4 - 1 and RIM_D > t.CUP_HOLE * 25.4 + 5):
        raise SystemExit("CHECK FAILED: printed cup doesn't hang in its hole")
    if t.CUP_X[1] + RIM_D / 50.8 > t.W - t.T or t.CUP_Y + RIM_D / 50.8 > t.D - t.T:
        raise SystemExit("CHECK FAILED: cup rim hits the tray")
    print(f"no clashes; cup {CUP_D:.1f} body, {RIM_D:.0f} rim, {h:.1f} tall (mm), "
          f"holds about {math.pi * (CUP_D / 2 - CUP_WALL) ** 2 * (h - 4) / 1000:.0f} ml")


def save_stl(m, path):
    me = m.to_mesh()
    V, F = np.array(me.vert_properties)[:, :3], np.array(me.tri_verts)
    with open(path, "wb") as f:
        f.write(b"fly tying cup".ljust(80, b"\0") + struct.pack("<I", len(F)))
        for p, q, r in V[F]:
            n = np.cross(q - p, r - p)
            f.write(struct.pack("<12fH", *(n / (np.linalg.norm(n) or 1)), *p, *q, *r, 0))
    print("wrote", os.path.basename(path), len(F), "triangles")


def render(name, P, eye, size, labels, title):
    """True isometric z-buffer render with ink edges, fitted to the parts."""
    import matplotlib
    from PIL import Image, ImageDraw, ImageFont
    f = -np.array(eye, float); f /= np.linalg.norm(f)
    right = np.cross(f, (0, 0, 1)); right /= np.linalg.norm(right)
    up = np.cross(right, f)
    M = np.stack([right, up, f])
    mesh = {n: (np.asarray(m.to_mesh().vert_properties)[:, :3].astype(float),
                np.asarray(m.to_mesh().tri_verts), c) for n, (m, c) in P.items()}
    v = np.concatenate([a for a, _, _ in mesh.values()]) @ M.T
    lo, hi = v.min(0), v.max(0)
    c = (lo + hi) / 2
    k = min((size[0] - 330) / (hi[0] - lo[0]), (size[1] - 150) / (hi[1] - lo[1]))

    def proj(p, ss=1):
        q = np.atleast_2d(np.asarray(p, float)) @ M.T - c
        return np.column_stack([(size[0] / 2 + q[:, 0] * k) * ss, (size[1] / 2 + 20 - q[:, 1] * k) * ss, q[:, 2]])
    W, H = size[0] * 2, size[1] * 2
    zb, idb = np.full((H, W), np.inf), np.zeros((H, W), int)
    nb, col = np.zeros((H, W, 3)), np.full((H, W, 3), 255.0)
    L = -right * .45 + up * .75 - f * .55; L /= np.linalg.norm(L)
    for pid, (V, T, rgb) in enumerate(mesh.values(), 1):
        q, tri = proj(V, 2)[T], V[T]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ln = np.linalg.norm(n, axis=1); ok = ln > 1e-12
        n[ok] /= ln[ok, None]
        for i in np.where(ok & (n @ f < -1e-4))[0]:
            a, b, d = q[i]
            x0, x1 = max(int(q[i][:, 0].min()), 0), min(int(q[i][:, 0].max()) + 2, W)
            y0, y1 = max(int(q[i][:, 1].min()), 0), min(int(q[i][:, 1].max()) + 2, H)
            D = (b[1] - d[1]) * (a[0] - d[0]) + (d[0] - b[0]) * (a[1] - d[1])
            if x0 >= x1 or y0 >= y1 or abs(D) < 1e-9:
                continue
            X, Y = np.arange(x0, x1) + .5, (np.arange(y0, y1) + .5)[:, None]
            u = ((b[1] - d[1]) * (X - d[0]) + (d[0] - b[0]) * (Y - d[1])) / D
            w = ((d[1] - a[1]) * (X - d[0]) + (a[0] - d[0]) * (Y - d[1])) / D
            z = u * a[2] + w * b[2] + (1 - u - w) * d[2]
            m = (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6) & (z < zb[y0:y1, x0:x1])
            zb[y0:y1, x0:x1][m] = z[m]; idb[y0:y1, x0:x1][m] = pid; nb[y0:y1, x0:x1][m] = n[i]
            col[y0:y1, x0:x1][m] = np.array(rgb) * (.6 + .45 * max(0., float(n[i] @ L)))
    edge = np.zeros((H, W), bool)
    for s0, s1 in (((slice(None, -1),), (slice(1, None),)),
                   ((slice(None), slice(None, -1)), (slice(None), slice(1, None)))):
        with np.errstate(invalid="ignore"):
            e = (idb[s0] != idb[s1]) | ((nb[s0] * nb[s1]).sum(-1) < .85) & (idb[s0] > 0) | (np.abs(zb[s0] - zb[s1]) > .5)
        edge[s0] |= e; edge[s1] |= e
    col[edge] *= .3
    im = Image.fromarray(np.clip(col, 0, 255).astype("uint8")).resize(size, Image.LANCZOS)
    dr = ImageDraw.Draw(im)
    face = lambda b, s: ImageFont.truetype(os.path.join(matplotlib.get_data_path(), f"fonts/ttf/DejaVuSans{b}.ttf"), s)
    font = face("", 20)
    dr.text((24, 18), title, fill=(20, 20, 20), font=face("-Bold", 24))
    for txt, p, (lx, ly) in labels:
        x, y = proj(p)[0, :2]
        tw = dr.textlength(txt, font=font)
        cx, cy = min(max(x, lx), lx + tw), (ly + 26 if y > ly + 26 else ly - 2 if y < ly else ly + 12)
        dr.line([(cx, cy), (x, y)], fill=(40, 40, 40), width=2)
        dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(40, 40, 40))
        dr.rectangle([lx - 6, ly - 3, lx + tw + 6, ly + 26], fill="white", outline=(130, 130, 130))
        dr.text((lx, ly), txt, fill=(20, 20, 20), font=font)
    im.save(os.path.join(VIEWS, f"fly-tying-table-{name}.png"), optimize=True)
    print("wrote", name)


def main():
    T, L, G, C = tray(), stand(), gear(), couch()
    check({**T, **L}, G, C)
    check_fold()
    c, _ = cup_mm()
    save_stl(c, os.path.join(HERE, "fly_tying_cup.stl"))
    iso = math.sqrt(2) * math.tan(math.radians(35.264))
    H, f = t.TRAY_Z, t.TRAY_Z + t.FLOOR_TOP
    jaw = (t.BASE_AT[0] + 3.5, t.BASE_AT[1] + 3, f + t.JAW_UP)
    only = sys.argv[1:] or ["couch", "tray", "fold", "exploded"]
    if "couch" in only:
        render("couch", {**T, **L, **G, **C}, (1, 1, iso), (1500, 1400), LABELS["couch"](H, f, jaw),
               "Pulled up to the couch, seen from across the room")
    if "tray" in only:
        render("tray", {**T, **G}, (-1, -1, iso), (1500, 1200), LABELS["tray"](H, f, jaw),
               "The tray, seen over your left shoulder (right-handed layout)")
    if "fold" in only:
        E = {}
        for i, q in enumerate((0, .5, 1)):
            k = i * 25
            for n, (m, c0) in (folding(q) if q else stand()).items():
                E[f"{n} {i}"] = (m.translate([k, -k, 0]), c0)
        render("fold", E, (-1, -1, iso), (1900, 1050), LABELS["fold"](H, f, jaw),
               "Tray off, then close the X")
    if "exploded" in only:
        mv = {"near leg left": (-9, 0, 0), "near leg right": (9, 0, 0), "near glide left": (-9, 0, -2),
              "near glide right": (9, 0, -2), "near rail": (0, -5, 3), "near stretcher": (0, 7, 0),
              "far leg left": (-4, 0, 0), "far leg right": (4, 0, 0), "far glide left": (-4, 0, -2),
              "far glide right": (4, 0, -2), "far rail": (0, 2, 3), "bolt left": (-13, 0, 0), "bolt right": (13, 0, 0)}
        E = {n: (m.translate(list(mv[n])), c0) for n, (m, c0) in L.items() if n in mv}
        for n, m in dominos().items():
            w = n.split()
            if w[1] != "tray":
                s, near = int(w[2]), w[1] == "near"
                E[n] = (m.translate([s * (4.5 if near else 2), -2.5 if near else 1, 1.5]), (150, 96, 60))
        tv = {"left side": (-6, 0, 33), "right side": (6, 0, 33), "front": (0, -5, 33), "back": (0, 6, 33),
              "floor": (0, 0, 33), "deck": (0, 0, 42), "packer": (0, 0, 17),
              **{f"cleat {i}": (0, 0, 17 if i < 2 else 13) for i in range(4)}}
        for n, (m, c0) in T.items():
            E[n] = (m.translate(list(tv.get(n, (0, 0, 35)))), c0)
        render("exploded", E, (-1, -1, iso), (1500, 1900), LABELS["exploded"](H, f, jaw), "Exploded: tray above, X stand below")


LABELS = {
    "couch": lambda H, f, j: [
        ("your clip-on light", (9.7, 6.9, f + 15.5), (1130, 200)),
        ("your vise", (t.BASE_AT[0] + 1, 5, f + 7), (700, 300)),
        ("crossed legs, two pivot bolts", (t.LEG_X, *t.pivot()), (1080, 1290)),
        ("tray lifts off", (t.W, 14, H + 1.5), (60, 1180)),
    ],
    "tray": lambda H, f, j: [
        ("your clip-on light", (1.2, 8.9, f + 9), (60, 330)),
        ("drink", (t.CUP_X[0], t.CUP_Y, f + 4.8), (60, 480)),
        ("tools and bobbins", (t.HOLES_L[2][1], 14, f + 4.1), (480, 340)),
        ("your vise, on non-slip liner", (t.BASE_AT[0] + 3, 2, f + .25), (780, 1080)),
        ("hook patch: 8 magnets", (23, 3.5, f), (1170, 900)),
        ("printed cup", (t.CUP_X[1], t.CUP_Y + 1.7, H + t.DECK_TOP), (790, 200)),
        ("hand slot", (t.W - .4, 8, H + 3.8), (1290, 330)),
        ("low front for your wrists", (4, 0, H + .6), (60, 1080)),
    ],
    "fold": lambda H, f, j: [
        ("open", (t.LEG_X, 2, H - 1), (60, 330)),
        ("pivot bolt", (t.LEG_X, *t.pivot()), (60, 560)),
        ("webbing straps", (t.X_IN + t.LEG_T + .6, 7.4, 25.1), (330, 200)),
        ("flat: 2 1/2 in thick", (50 + 12, t.pivot()[0] - 50 - .5, 31), (1480, 130)),
    ],
    "exploded": lambda H, f, j: [
        ("tool deck, 3/8 ply", (6, 12, H + t.DECK_TOP + 42), (160, 110)),
        ("tray side", (-6, 10, H + 34.3), (60, 560)),
        ("floor, 3/8 ply", (20, 2, H + 33.6), (1240, 520)),
        ("front", (22, -5, H + 33.6), (1260, 610)),
        ("packer", (t.X_IN, 12.7, H + 17 - .4), (60, 800)),
        ("cleats trap each rail", (20, t.cleats()[0][0], H + 17 - .2), (1160, 860)),
        ("near rail", (20, t.rail("near")[0] - 5, H + 2.7), (1300, 1120)),
        ("near leg", (t.LEG_X - 9, t.line_y("near", 9), 9), (60, 1350)),
        ("far leg", (t.X_IN - 4, t.line_y("far", 5), 5), (330, 1840)),
        ("stretcher", (12, t.stretcher()[1][0] + 6.6, min(z for _, z in t.stretcher()) + 1), (1240, 1700)),
    ],
}

if __name__ == "__main__":
    main()
