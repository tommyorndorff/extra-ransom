#!/usr/bin/env python3
"""Straight-on (orthographic) front view of the water-filter floor stand beside a 5'10" person, to show scale.

The camera stands on the spigot side (the stand's 45 degree azimuth), so the shelf and tumbler face the viewer and the
two near legs frame the filter. Every dimension comes from water_filter_stand_drawings.py; edit constants there and re-run:
    python3 tools/woodworking/water_stand_scale_render.py
"""
import math
import os

import water_filter_stand_drawings as W
from water_filter_stand_drawings import (F_H, F_BAR_TOP, F_SHELF_TOP, BAR_H, BAR_T, LEG_T, SHELF_T, CUP_D, CUP_H,
                                         GHOST_D, GHOST_H, SPIGOT_UP, inner, outer, shelf_pts, cup_xy, shade, frac)

PERSON_IN = 70.0           # 5'10"
K = 10.0                   # pixels per inch
WIDTH, HEIGHT = 840, 840
GROUND = 770               # pixel row of the floor
S2 = math.sqrt(2)
WOOD, WOOD2, SHELF = "#c98b57", "#d9a06a", "#e5c08e"
STAND_U = 250              # pixel column of the stand's axis
PERSON_U = 590             # pixel column of the person's centre line

items = []                 # (depth key, svg string)


def proj(x, y, z):
    """Orthographic, camera on the +x +y side looking at the origin: screen right = (y - x)/sqrt2."""
    return STAND_U + (y - x) / S2 * K, GROUND - z * K


def depth(x, y):
    return (x + y) / S2


def solid(verts, faces, color, key):
    """Convex solid: draw the faces whose outward normal points at the camera, shaded by orientation."""
    cx = sum(v[0] for v in verts) / len(verts)
    cy = sum(v[1] for v in verts) / len(verts)
    cz = sum(v[2] for v in verts) / len(verts)
    out = ""
    for f in faces:
        p = [verts[i] for i in f]
        a, b, c = p[0], p[1], p[2]
        u = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
        v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        fx, fy, fz = (sum(q[i] for q in p) / len(p) for i in range(3))
        if n[0] * (fx - cx) + n[1] * (fy - cy) + n[2] * (fz - cz) < 0:
            n = tuple(-t for t in n)
        if n[0] + n[1] <= 1e-9 and n[2] <= 1e-9:
            continue
        ln = math.sqrt(sum(t * t for t in n))
        shade_f = 1.06 if n[2] / ln > .5 else (.80 if n[0] > n[1] else .92)
        pts = " ".join("%.1f,%.1f" % proj(*q) for q in p)
        out += f'<polygon points="{pts}" fill="{shade(color, shade_f)}" stroke="#3a2815" stroke-width="1" stroke-linejoin="round"/>'
    items.append((key, out))


BOX_FACES = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def hexa(bot, top, color, key):
    solid(bot + top, BOX_FACES, color, key)


def box(x0, x1, y0, y1, z0, z1, color, key):
    c = lambda z: [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    hexa(c(z0), c(z1), color, key)


def leg(axis, sg):
    t = LEG_T / 2

    def corners(a, b, z):
        lo, hi = sorted((a, b))
        return ([(lo, -t, z), (hi, -t, z), (hi, t, z), (lo, t, z)] if axis == "x"
                else [(-t, lo, z), (t, lo, z), (t, hi, z), (-t, hi, z)])
    hexa(corners(sg * inner(0, F_H), sg * outer(0, F_H), 0), corners(sg * inner(F_H, F_H), sg * outer(F_H, F_H), F_H),
         WOOD, (-5 if sg < 0 else 5) + 0 * depth(0, 0))


def stand():
    H, BT = F_H, F_BAR_TOP
    for sg in (-1, 1):                                   # far legs first
        if sg < 0:
            leg("x", sg); leg("y", sg)
    g, gb, b = inner(BT, H), inner(BT - BAR_H, H), BAR_T / 2
    hexa([(-gb, -b, BT - BAR_H), (gb, -b, BT - BAR_H), (gb, b, BT - BAR_H), (-gb, b, BT - BAR_H)],
         [(-g, -b, BT), (g, -b, BT), (g, b, BT), (-g, b, BT)], WOOD2, -2)
    hexa([(-b, -gb, BT - BAR_H), (b, -gb, BT - BAR_H), (b, gb, BT - BAR_H), (-b, gb, BT - BAR_H)],
         [(-b, -g, BT), (b, -g, BT), (b, g, BT), (-b, g, BT)], WOOD2, -1.9)
    # filter: dark base ring, steel body (a vertical cylinder seen from the side is a rectangle with a flat dome)
    r = GHOST_D / 2
    rb = min(r + 0.1, inner(BT, H) - 0.02)
    cx0, base_y = proj(0, 0, BT)[0], proj(0, 0, BT)[1]
    items.append((-1, f'<rect x="{cx0 - rb * K:.1f}" y="{base_y - 1.0 * K:.1f}" width="{2 * rb * K:.1f}" height="{1.0 * K:.1f}" fill="#26292c" stroke="#111" stroke-width="1"/>'))
    top_y = proj(0, 0, BT + GHOST_H)[1]
    items.append((-0.9, f'<rect x="{cx0 - r * K:.1f}" y="{top_y:.1f}" width="{2 * r * K:.1f}" height="{(GHOST_H - 1.0) * K:.1f}" fill="url(#steel)" stroke="#4b5560" stroke-width="1.1"/>'
                        f'<rect x="{cx0 - r * K:.1f}" y="{top_y - 0.45 * K:.1f}" width="{2 * r * K:.1f}" height="{0.6 * K:.1f}" rx="{0.3 * K:.1f}" fill="#c3cbd2" stroke="#4b5560" stroke-width="1.1"/>'
                        f'<line x1="{cx0 - r * K:.1f}" x2="{cx0 + r * K:.1f}" y1="{proj(0, 0, BT + 11.5)[1]:.1f}" y2="{proj(0, 0, BT + 11.5)[1]:.1f}" stroke="#6b7885" stroke-width="1"/>'))
    # spigot, pointing at the camera, with the push-button tap body
    sy = proj(0, 0, BT + SPIGOT_UP)[1]
    items.append((-0.8, f'<rect x="{cx0 - 0.9 * K:.1f}" y="{sy - 1.7 * K:.1f}" width="{1.8 * K:.1f}" height="{1.7 * K:.1f}" rx="3" fill="#2a2d30" stroke="#111" stroke-width="1"/>'
                        f'<circle cx="{cx0:.1f}" cy="{sy - 0.8 * K:.1f}" r="{0.55 * K:.1f}" fill="#8a949c" stroke="#111" stroke-width="1"/>'))
    for ax in ("x", "y"):                                # near legs
        leg(ax, 1)
    # shelf and tumbler
    pts = shelf_pts()
    n = len(pts)
    z0, z1 = F_SHELF_TOP - SHELF_T, F_SHELF_TOP
    vb = [(x, y, z0) for x, y in pts]
    vt = [(x, y, z1) for x, y in pts]
    faces = [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    solid(vb + vt, faces, SHELF, 20)
    cx, cy = cup_xy()
    px, py = proj(cx, cy, 0)
    items.append((21, f'<path d="M{px - CUP_D / 2 * K:.1f},{GROUND - (F_SHELF_TOP + CUP_H) * K:.1f} L{px + CUP_D / 2 * K:.1f},{GROUND - (F_SHELF_TOP + CUP_H) * K:.1f} '
                      f'L{px + (CUP_D / 2 - 0.4) * K:.1f},{GROUND - F_SHELF_TOP * K:.1f} L{px - (CUP_D / 2 - 0.4) * K:.1f},{GROUND - F_SHELF_TOP * K:.1f} Z" fill="url(#steel)" stroke="#4b5560" stroke-width="1.1"/>'))


def person():
    """A plain, front-facing silhouette 5'10" tall; proportions follow a standard figure (head about 1/7.5 of height)."""
    cx = PERSON_U
    Z = lambda z: GROUND - z * K
    X = lambda dx: cx + dx * K
    shirt, pants, skin, shoe = "#5b7893", "#3a4150", "#d9b08c", "#2b2b2b"
    o = ""
    st = 'stroke="#222" stroke-width="1" stroke-linejoin="round"'

    def poly(pts, fill):
        return f'<polygon points="{" ".join("%.1f,%.1f" % (X(a), Z(b)) for a, b in pts)}" fill="{fill}" {st}/>'
    # legs and shoes
    for s in (-1, 1):
        o += poly([(s * 0.4, 35), (s * 8.2, 35), (s * 7.6, 19), (s * 6.0, 3), (s * 1.6, 3), (s * 1.0, 19)], pants)
        o += poly([(s * 1.4, 3), (s * 6.2, 3), (s * 6.6, 0.9), (s * 7.0, 0), (s * 0.8, 0), (s * 0.9, 1.4)], shoe)
    # arms (behind the torso edge), hands
    for s in (-1, 1):
        o += poly([(s * 8.6, 56.5), (s * 11.8, 54.5), (s * 12.6, 41), (s * 12.9, 30), (s * 10.4, 30), (s * 9.6, 41), (s * 8.4, 50)], shirt)
        o += f'<ellipse cx="{X(s * 11.6):.1f}" cy="{Z(27.0):.1f}" rx="{1.7 * K:.1f}" ry="{3.2 * K:.1f}" fill="{skin}" {st}/>'
    # torso
    o += poly([(-9.2, 56.8), (-5.0, 59.0), (5.0, 59.0), (9.2, 56.8), (8.6, 50), (8.0, 40), (8.6, 34.6), (-8.6, 34.6), (-8.0, 40), (-8.6, 50)], shirt)
    # neck and head
    o += poly([(-2.0, 59.2), (2.0, 59.2), (2.0, 62.6), (-2.0, 62.6)], skin)
    o += f'<ellipse cx="{X(0):.1f}" cy="{Z(66.0):.1f}" rx="{3.6 * K:.1f}" ry="{4.0 * K:.1f}" fill="{skin}" {st}/>'
    o += f'<path d="M{X(-3.6):.1f},{Z(66.8):.1f} Q{X(0):.1f},{Z(72.6):.1f} {X(3.6):.1f},{Z(66.8):.1f} Q{X(0):.1f},{Z(69.6):.1f} {X(-3.6):.1f},{Z(66.8):.1f} Z" fill="#4a3a2c" {st}/>'
    items.append((100, o))


def ruler():
    x = 60
    o = f'<line x1="{x}" y1="{GROUND}" x2="{x}" y2="{GROUND - 72 * K:.1f}" stroke="#555" stroke-width="1.2"/>'
    for ft in range(0, 7):
        y = GROUND - ft * 12 * K
        o += f'<line x1="{x - 8}" y1="{y:.1f}" x2="{x + 8}" y2="{y:.1f}" stroke="#555" stroke-width="1.4"/>'
        o += f'<line x1="{x + 8}" y1="{y:.1f}" x2="{WIDTH - 40}" y2="{y:.1f}" stroke="#e3e3e3" stroke-width="1"/>' if ft else ''
        o += f'<text x="{x - 12}" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="#555">{ft}′</text>'
    for inch in range(0, 72, 6):
        if inch % 12:
            y = GROUND - inch * K
            o += f'<line x1="{x - 4}" y1="{y:.1f}" x2="{x + 4}" y2="{y:.1f}" stroke="#888" stroke-width="1"/>'
    # reference heights
    top_stand = F_BAR_TOP + GHOST_H
    for z, label, col in ((top_stand, f"stand + full BOROUX 3-Gallon: {frac(top_stand)}", "#b0452b"),
                          (PERSON_IN, "person: 5′10″", "#2d5d86")):
        y = GROUND - z * K
        o += f'<line x1="{x + 8}" y1="{y:.1f}" x2="{WIDTH - 40}" y2="{y:.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="6 4"/>'
        o += f'<text x="{x + 14}" y="{y - 5:.1f}" font-size="12" font-weight="600" fill="{col}">{label}</text>'
    o += f'<line x1="{x}" y1="{GROUND}" x2="{WIDTH - 40}" y2="{GROUND}" stroke="#777" stroke-width="1.5"/>'
    items.append((-100, o))


def main():
    W.OUT  # imported for the shared output folder
    stand(); person(); ruler()
    body = "".join(s for _, s in sorted(items, key=lambda t: t[0]))
    defs = ('<defs><linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#9aa4ad"/><stop offset=".35" stop-color="#eef1f3"/>'
            '<stop offset=".7" stop-color="#c3cbd2"/><stop offset="1" stop-color="#7f8a94"/></linearGradient></defs>')
    notes = ["Straight-on view from the spigot side, same scale for both (10 px per inch). Concept rendering from the plan; not a photograph.",
             f"Stand: legs {frac(F_H)}, filter base on the X at {frac(F_BAR_TOP)}, shelf at {frac(F_SHELF_TOP)}, BOROUX 3-Gallon {frac(GHOST_H)} tall. Person: 5′10″ (70″)."]
    txt = "".join(f'<text x="30" y="{HEIGHT - 36 + 16 * i}" font-family="Helvetica Neue,Arial,sans-serif" font-size="12" fill="#444">{t}</text>' for i, t in enumerate(notes))
    title = "Water-filter floor stand with a BOROUX 3-Gallon beside a 5 foot 10 inch person, straight-on view"
    path = os.path.join(W.OUT, "water-stand-floor-scale.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
                f'font-family="Helvetica Neue,Arial,sans-serif" role="img" aria-label="{title}"><title>{title}</title>{defs}'
                f'<rect width="{WIDTH}" height="{HEIGHT}" fill="#fff"/>{body}{txt}</svg>\n')
    print(path)


if __name__ == "__main__":
    main()
