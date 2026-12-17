#!/usr/bin/env python3
"""Orthographic renders of the mid-century floor stand beside a 5'10" person (straight-on, and three-quarter).

Imported by water_filter_stand_mcm_drawings.py, which holds every dimension; run that script, not this one.
Geometry in inches: x = left/right, y = back(-)/front(+), z = up. The spigot faces +y.
"""
import math
import os

from water_filter_stand_drawings import frac, shade
from water_filter_stand_mcm_drawings import (OUT, FIL_D, FIL_H, BASE_RING_H, SPIGOT_UP, CUP_D, CUP_H, CUP_Y, SEAT, HORN,
                                             SPLAY_DEG, A, LEG_TOP, LEG_FOOT, RAIL_H, RAIL_T, RAIL_INSET, ZT, SHELF_TOP,
                                             SHELF_T, SHELF_W, STR_H, STR_T, STR_TOP, outer, leg_w, str_inset, plank_outline,
                                             FOOT_OUT)

PERSON_IN = 70.0
K = 10.0                       # px per inch
WIDTH, HEIGHT = 840, 840
GROUND = 770
WOOD, WOOD_RAIL, WOOD_SHELF = "#8f5f3c", "#9a6943", "#a5734a"   # oiled walnut
EDGE = "#2c1a0e"

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def norm(v):
    n = math.sqrt(dot(v, v))
    return (v[0] / n, v[1] / n, v[2] / n)


class View:
    """Orthographic camera: az = degrees round from straight-on (0 = facing the spigot side), el = degrees above level."""

    def __init__(self, az, el, cu, ground=GROUND):
        a, e = math.radians(az), math.radians(el)
        self.c = (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))      # scene -> camera
        self.r = (math.cos(a), -math.sin(a), 0.0)                                         # screen right
        self.u = (-math.sin(a) * math.sin(e), -math.cos(a) * math.sin(e), math.cos(e))    # screen up
        self.L = norm(tuple(0.55 * self.c[i] - 0.5 * self.r[i] + (0.75 if i == 2 else 0) for i in range(3)))
        self.cu, self.el, self.ground = cu, e, ground
        self.items = []

    def p(self, q):
        return self.cu + dot(q, self.r) * K, self.ground - dot(q, self.u) * K

    def pts(self, poly):
        return " ".join("%.1f,%.1f" % self.p(q) for q in poly)

    def lit(self, n):
        return 0.60 + 0.52 * max(0.0, dot(n, self.L))

    # -- flat-faced convex solid ----------------------------------------------------------------------------
    def solid(self, verts, faces, color, key):
        cen = tuple(sum(v[i] for v in verts) / len(verts) for i in range(3))
        out = ""
        for f in faces:
            pl = [verts[i] for i in f]
            a, b, c = pl[0], pl[1], pl[2]
            u = tuple(b[i] - a[i] for i in range(3))
            v = tuple(c[i] - a[i] for i in range(3))
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            fc = tuple(sum(q[i] for q in pl) / len(pl) for i in range(3))
            if dot(n, tuple(fc[i] - cen[i] for i in range(3))) < 0:
                n = tuple(-t for t in n)
            n = norm(n)
            if dot(n, self.c) <= 1e-6:
                continue
            out += (f'<polygon points="{self.pts(pl)}" fill="{shade(color, self.lit(n))}" stroke="{EDGE}" '
                    f'stroke-width="0.9" stroke-linejoin="round"/>')
        self.items.append((key, out))

    # -- smooth lofted solid (cylinder, cone frustum, round-ended plank): bottom ring -> top ring ------------------
    def loft(self, bot, top, color, key, steel=False, edge=EDGE, cap=None, smooth=None):
        n = len(bot)
        cx = sum(q[0] for q in bot) / n
        cy = sum(q[1] for q in bot) / n
        out, vis = "", []
        for i in range(n):
            j = (i + 1) % n
            mx, my = (bot[i][0] + bot[j][0]) / 2 - cx, (bot[i][1] + bot[j][1]) / 2 - cy
            ex, ey = bot[j][0] - bot[i][0], bot[j][1] - bot[i][1]
            nn = norm((ey, -ex, 0.0))
            if nn[0] * mx + nn[1] * my < 0:
                nn = (-nn[0], -nn[1], 0.0)
            v = dot(nn, self.c) > 1e-6
            vis.append(v)
            if not v:
                continue
            if steel:
                s = dot(nn, self.r)                      # -1 at the left limb .. +1 at the right limb
                f = 0.70 + 0.30 * math.exp(-((s + 0.42) / 0.22) ** 2) + 0.10 * math.exp(-((s - 0.55) / 0.18) ** 2) \
                    - 0.16 * max(0.0, abs(s) - 0.8) / 0.2
            else:
                f = self.lit(nn)
            col = shade(color, f)
            sm = smooth is None or smooth[i]
            out += (f'<polygon points="{self.pts([bot[i], bot[j], top[j], top[i]])}" fill="{col}" '
                    f'stroke="{col if sm else edge}" stroke-width="{0.7 if sm else 0.9}" stroke-linejoin="round"/>')
        seg = ""
        for i in range(n):
            j = (i + 1) % n
            if vis[i]:
                for a, b in ((bot[i], bot[j]), (top[i], top[j])):
                    seg += "M%.1f,%.1f L%.1f,%.1f " % (self.p(a) + self.p(b))
                if not vis[i - 1]:
                    seg += "M%.1f,%.1f L%.1f,%.1f " % (self.p(bot[i]) + self.p(top[i]))
                if not vis[j]:
                    seg += "M%.1f,%.1f L%.1f,%.1f " % (self.p(bot[j]) + self.p(top[j]))
        out += f'<path d="{seg}" fill="none" stroke="{edge}" stroke-width="0.9" stroke-linecap="round"/>'
        if self.el > 1e-6:
            out += (f'<polygon points="{self.pts(top)}" fill="{cap or shade(color, self.lit((0, 0, 1)))}" stroke="{edge}" '
                    f'stroke-width="0.9" stroke-linejoin="round"/>')
        self.items.append((key, out))

    def raw(self, key, s):
        self.items.append((key, s))


def ring(r, z, cx=0.0, cy=0.0, n=96):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]


# ---------------------------------------------------------------------------------------------------------------
# parts
# ---------------------------------------------------------------------------------------------------------------
def leg(V, sx, sy, key, horn_key=None):
    def sec(z):
        o, w = outer(z), leg_w(z)
        return [(sx * o, sy * o, z), (sx * (o - w), sy * o, z), (sx * (o - w), sy * (o - w), z), (sx * o, sy * (o - w), z)]
    b, m, t = sec(0), sec(ZT), sec(SEAT + HORN)
    verts = b + m + t                                    # 0-3 floor, 4-7 taper start, 8-11 top
    faces = [(0, 1, 2, 3), (8, 9, 10, 11),
             (0, 1, 5, 9, 8), (0, 3, 7, 11, 8),          # the two outside faces: flat from floor to top
             (1, 2, 6, 10, 9, 5), (3, 2, 6, 10, 11, 7)]  # the two inside faces: tapered below the rails
    V.solid(verts, faces, WOOD, key)
    if horn_key is not None:
        # this leg is drawn before the rail that meets it, so the filter would paint over its horn: draw the horn (the
        # part above the seat) once more after the filter, without a line where it joins the rest of the leg
        s = sec(SEAT - 0.08)                             # a hair low, to cover the base ring's outline
        o = ""
        for i, n in enumerate(((0, sy, 0), (-sx, 0, 0), (0, -sy, 0), (sx, 0, 0))):
            j = (i + 1) % 4
            if dot(n, V.c) <= 1e-6:
                continue
            col = shade(WOOD, V.lit(n))
            o += f'<polygon points="{V.pts([s[i], s[j], t[j], t[i]])}" fill="{col}" stroke="{col}" stroke-width="0.5"/>'
            o += (f'<polyline points="{V.pts([s[j], t[j], t[i], s[i]])}" fill="none" stroke="{EDGE}" stroke-width="0.9" '
                  f'stroke-linejoin="round" stroke-linecap="round"/>')
        if V.el > 1e-6:
            o += (f'<polygon points="{V.pts(t)}" fill="{shade(WOOD, V.lit((0, 0, 1)))}" stroke="{EDGE}" stroke-width="0.9" '
                  f'stroke-linejoin="round"/>')
        V.raw(horn_key, o)


def rail(V, axis, sg, z0, z1, thick, inset_fn, color, key):
    """A rail between two legs, lying in the legs' tilted plane. axis 'x': runs along x at y = sg * ...; 'y': the other way."""
    def sec(z):
        o = outer(z)
        f = o - inset_fn(z)                              # outside face
        h = o - leg_w(z)                                 # between the legs' inside faces
        q = [(-h, sg * f, z), (h, sg * f, z), (h, sg * (f - thick), z), (-h, sg * (f - thick), z)]
        return q if axis == "x" else [(b, a, c) for a, b, c in q]
    V.solid(sec(z0) + sec(z1), [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], color, key)


def box(V, x0, x1, y0, y1, z0, z1, color, key):
    c = lambda z: [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    V.solid(c(z0) + c(z1), [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], color, key)


def build(V):
    # painter's order: far back leg, back rail and stretcher, near back leg, side rails, far front leg, front rail and
    # stretcher, plank, filter, spigot, near front leg, tumbler (each rail is drawn after the leg whose visible face it meets)
    corners = sorted(((sx, sy) for sx in (-1, 1) for sy in (-1, 1)), key=lambda s: s[0] * V.c[0] + s[1] * V.c[1])
    back_legs = [s for s in corners if s[1] < 0]
    front_legs = [s for s in corners if s[1] > 0]
    leg(V, back_legs[0][0], back_legs[0][1], 10)
    leg(V, back_legs[1][0], back_legs[1][1], 20.6)
    no_inset = lambda z: RAIL_INSET
    sides = sorted((-1, 1), key=lambda s: s * V.c[0])
    rail(V, "x", -1, ZT, SEAT, RAIL_T, no_inset, WOOD_RAIL, 20)
    for i, s in enumerate(sides):
        rail(V, "y", s, ZT, SEAT, RAIL_T, no_inset, WOOD_RAIL, 21 + i)
    rail(V, "x", 1, ZT, SEAT, RAIL_T, no_inset, WOOD_RAIL, 30)
    rail(V, "x", -1, STR_TOP - STR_H, STR_TOP, STR_T, str_inset, WOOD_RAIL, 20.5)
    rail(V, "x", 1, STR_TOP - STR_H, STR_TOP, STR_T, str_inset, WOOD_RAIL, 31)
    leg(V, front_legs[0][0], front_legs[0][1], 25, horn_key=48)
    pts, _ = plank_outline()
    smooth = [False] + [True] * (len(pts) - 3) + [False, False]
    V.loft([(x, y, STR_TOP) for x, y in pts], [(x, y, SHELF_TOP) for x, y in pts], WOOD_SHELF, 33, smooth=smooth)

    # the filter: dark base ring, two steel chambers, lid and knob
    r = FIL_D / 2
    V.loft(ring(r, SEAT), ring(r, SEAT + BASE_RING_H), "#33373b", 40, edge="#111")
    V.loft(ring(r - 0.05, SEAT + BASE_RING_H), ring(r - 0.05, SEAT + 11.4), "#dfe4e8", 41, steel=True, edge="#4b5560")
    V.loft(ring(r - 0.05, SEAT + 11.4), ring(r - 0.05, SEAT + 11.7), "#aab3bb", 42, steel=True, edge="#4b5560")
    V.loft(ring(r - 0.05, SEAT + 11.7), ring(r - 0.05, SEAT + 21.7), "#dfe4e8", 43, steel=True, edge="#4b5560")
    V.loft(ring(r + 0.05, SEAT + 21.7), ring(r + 0.05, SEAT + 22.2), "#cdd4da", 44, steel=True, edge="#4b5560", cap="#d6dce1")
    V.loft(ring(0.75, SEAT + 22.2), ring(0.6, SEAT + FIL_H), "#2a2d30", 45, edge="#111", cap="#3a3e42")
    # spigot: a stub out of the lower chamber, a down-turned nozzle, a tab lever
    z = SEAT + SPIGOT_UP
    V.loft(ring(0.5, z + 0.75, 0, CUP_Y), ring(0.5, z + 1.7, 0, CUP_Y), "#c9d0d6", 46, steel=True, edge="#4b5560", cap="#aab3bb")
    box(V, -0.4, 0.4, r - 0.1, CUP_Y, z + 0.85, z + 1.6, "#b9c1c8", 45.5)
    V.loft(ring(0.38, z, 0, CUP_Y), ring(0.38, z + 0.75, 0, CUP_Y), "#2a2d30", 45.8, edge="#111")
    box(V, -0.3, 0.3, CUP_Y - 0.2, CUP_Y + 0.75, z + 1.7, z + 1.95, "#2a2d30", 47)

    leg(V, front_legs[1][0], front_legs[1][1], 50)
    # tumbler
    V.loft(ring(CUP_D / 2 - 0.35, SHELF_TOP, 0, CUP_Y, 64), ring(CUP_D / 2, SHELF_TOP + CUP_H, 0, CUP_Y, 64), "#dfe4e8", 60,
           steel=True, edge="#4b5560", cap="#9aa4ad")


def person(V, pu, zs=1.0, ground=GROUND):
    """A plain, front-facing silhouette 5'10" tall (from water_stand_scale_render.py); zs foreshortens it with the view."""
    Z = lambda z: ground - z * K * zs
    X = lambda dx: pu + dx * K
    shirt, pants, skin, shoe = "#5b7893", "#3a4150", "#d9b08c", "#2b2b2b"
    o = ""
    st = 'stroke="#222" stroke-width="1" stroke-linejoin="round"'

    def poly(pts, fill):
        return f'<polygon points="{" ".join("%.1f,%.1f" % (X(a), Z(b)) for a, b in pts)}" fill="{fill}" {st}/>'
    for s in (-1, 1):
        o += poly([(s * 0.4, 35), (s * 8.2, 35), (s * 7.6, 19), (s * 6.0, 3), (s * 1.6, 3), (s * 1.0, 19)], pants)
        o += poly([(s * 1.4, 3), (s * 6.2, 3), (s * 6.6, 0.9), (s * 7.0, 0), (s * 0.8, 0), (s * 0.9, 1.4)], shoe)
    for s in (-1, 1):
        o += poly([(s * 8.6, 56.5), (s * 11.8, 54.5), (s * 12.6, 41), (s * 12.9, 30), (s * 10.4, 30), (s * 9.6, 41), (s * 8.4, 50)], shirt)
        o += f'<ellipse cx="{X(s * 11.6):.1f}" cy="{Z(27.0):.1f}" rx="{1.7 * K:.1f}" ry="{3.2 * K * zs:.1f}" fill="{skin}" {st}/>'
    o += poly([(-9.2, 56.8), (-5.0, 59.0), (5.0, 59.0), (9.2, 56.8), (8.6, 50), (8.0, 40), (8.6, 34.6), (-8.6, 34.6), (-8.0, 40), (-8.6, 50)], shirt)
    o += poly([(-2.0, 59.2), (2.0, 59.2), (2.0, 62.6), (-2.0, 62.6)], skin)
    o += f'<ellipse cx="{X(0):.1f}" cy="{Z(66.0):.1f}" rx="{3.6 * K:.1f}" ry="{4.0 * K * zs:.1f}" fill="{skin}" {st}/>'
    o += (f'<path d="M{X(-3.6):.1f},{Z(66.8):.1f} Q{X(0):.1f},{Z(72.6):.1f} {X(3.6):.1f},{Z(66.8):.1f} '
          f'Q{X(0):.1f},{Z(69.6):.1f} {X(-3.6):.1f},{Z(66.8):.1f} Z" fill="#4a3a2c" {st}/>')
    V.raw(100, o)


def ruler(V):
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
    top = SEAT + FIL_H
    for z, label, col in ((top, f"lid of a BOROUX 3-Gallon on the stand: {frac(top)}", "#b0452b"),
                          (PERSON_IN, "person: 5′10″", "#2d5d86")):
        y = GROUND - z * K
        o += f'<line x1="{x + 8}" y1="{y:.1f}" x2="{WIDTH - 40}" y2="{y:.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="6 4"/>'
        o += f'<text x="{x + 14}" y="{y - 5:.1f}" font-size="12" font-weight="600" fill="{col}">{label}</text>'
    o += f'<line x1="{x}" y1="{GROUND}" x2="{WIDTH - 40}" y2="{GROUND}" stroke="#777" stroke-width="1.5"/>'
    V.raw(-100, o)


def write(V, name, title, notes):
    body = "".join(s for _, s in sorted(V.items, key=lambda t: t[0]))
    txt = "".join(f'<text x="30" y="{HEIGHT - 36 + 16 * i}" font-size="12" fill="#444">{t}</text>' for i, t in enumerate(notes))
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
                f'width="{WIDTH}" height="{HEIGHT}" font-family="Helvetica Neue,Arial,sans-serif" role="img" aria-label="{title}">'
                f'<title>{title}</title><rect width="{WIDTH}" height="{HEIGHT}" fill="#fff"/>{body}{txt}</svg>\n')
    print(path)


def main():
    dims = (f"Legs {frac(LEG_TOP)} square tapering to {frac(LEG_FOOT)}, splayed {SPLAY_DEG:g}°; filter base at {frac(SEAT)}, "
            f"shelf at {frac(SHELF_TOP)}, footprint {frac(2 * outer(0))} square. Person: 5′10″ (70″).")
    V = View(0, 0, 250)
    build(V); person(V, 590); ruler(V)
    write(V, "water-stand-mcm-render.svg",
          "Mid-century modern water-filter floor stand with a BOROUX 3-Gallon beside a 5 foot 10 inch person, straight-on view",
          ["Straight-on view from the spigot side, same scale for both (10 px per inch). Concept rendering; not a photograph.", dims])
    V = View(32, 14, 270, 735)
    zs = math.cos(V.el)
    V.raw(-50, f'<ellipse cx="{V.cu:.0f}" cy="{V.ground}" rx="150" ry="50" fill="#000" opacity=".07"/>'
               f'<ellipse cx="600" cy="{V.ground}" rx="105" ry="20" fill="#000" opacity=".07"/>')
    build(V); person(V, 600, zs, V.ground)
    write(V, "water-stand-mcm-render-34.svg",
          "Mid-century modern water-filter floor stand with a BOROUX 3-Gallon beside a 5 foot 10 inch person, three-quarter view",
          ["Three-quarter view, 32° round from the front and 14° above level, orthographic at 10 px per inch. Concept rendering.", dims])


if __name__ == "__main__":
    main()
