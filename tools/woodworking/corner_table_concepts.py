#!/usr/bin/env python3
"""Concept mock-ups for a three-legged corner table (a 16 x 16 x 22.6 in right triangle, 34 in tall).

Usage: python3 tools/woodworking/corner_table_concepts.py
Writes public/static/woodworking/corner-table-concepts.svg and prints the balance numbers.

Plan coordinates: the right-angle corner is the origin, the walls run along +x and +y.
The sheet draws the plan and the elevation from the room looking into the corner, so the
corner is at the top of each plan and the long (front) edge is at the bottom:
    u = (y - x) / sqrt(2)   across, to the viewer's right
    v = (x + y) / sqrt(2)   distance out from the corner toward the viewer
Edit the constants and re-run; the drawings and the numbers come from the same constants.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

R2 = math.sqrt(2)
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

SIDE = 16.0                    # the two wall sides (stated "maybe 16 in")
H = 34.0                       # overall height (stated "something like 34 in")
TOP_T = 0.75                   # top thickness (chosen)
LEG_L = H - TOP_T              # leg length, shoulder to foot, tenon not counted
LEG_TOP, LEG_FOOT = 1.5, 0.875 # 1 1/2 in square stock (stated), tapered to this at the foot (chosen)
CHERRY = 35 / 1728             # lb per cubic inch, cherry about 35 lb/ft3
TAN_HALF = math.tan(math.radians(22.5))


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
    """Leg centre m in from the back wall edge and m in from the hypotenuse (on the acute-corner bisector)."""
    return (SIDE - m / TAN_HALF, m)


def top_outline(bow):
    """Right triangle; the front edge is straight (bow = 0) or an arc bulging `bow` in beyond the chord."""
    a, b = (SIDE, 0.0), (0.0, SIDE)
    pts = [(0.0, 0.0), a]
    if bow > 0:
        c = math.dist(a, b)
        r = (c * c / 4 + bow * bow) / (2 * bow)
        mid, n = (SIDE / 2, SIDE / 2), (1 / R2, 1 / R2)
        ctr = (mid[0] - n[0] * (r - bow), mid[1] - n[1] * (r - bow))
        a0 = math.atan2(a[1] - ctr[1], a[0] - ctr[0])
        a1 = math.atan2(b[1] - ctr[1], b[0] - ctr[0])
        for i in range(1, 24):
            t = a0 + (a1 - a0) * i / 24
            pts.append((ctr[0] + r * math.cos(t), ctr[1] + r * math.sin(t)))
    pts.append(b)
    return pts


def poly_area_centroid(pts):
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        k = x0 * y1 - x1 * y0
        a += k
        cx += (x0 + x1) * k
        cy += (y0 + y1) * k
    a /= 2
    return abs(a), (cx / (6 * a), cy / (6 * a))


# ---- the concepts ------------------------------------------------------------
def concepts():
    M = 1.75
    A = acute_leg(M)
    B = (A[1], A[0])
    C = (M, M)
    shift = LEG_L * math.tan(math.radians(5))            # 5 degree splay, in the plane of the wall
    M4 = 2.0
    A4 = acute_leg(M4)
    return [
        dict(key="A", name="Plumb trio",
             blurb="Legs plumb, 1¾″ in from every edge, arris to the room. The calm one.",
             bow=0, face_on=False,
             legs=[dict(top=C, foot=C), dict(top=A, foot=A), dict(top=B, foot=B)]),
        dict(key="B", name="Open fan",
             blurb="Corner leg plumb; the two front legs splay 5° outward in the plane of their wall. No compound angles.",
             bow=0, face_on=False,
             legs=[dict(top=C, foot=C),
                   dict(top=A, foot=(A[0] + shift, A[1])),
                   dict(top=B, foot=(B[0], B[1] + shift))]),
        dict(key="C", name="Pinwheel",
             blurb="One leg on each edge, each slid the same way round, so the table looks like it is turning.",
             bow=0, face_on=False,
             legs=[dict(top=(9.5, M), foot=(9.5, M)),
                   dict(top=(4.8, SIDE - M * R2 - 4.8), foot=(4.8, SIDE - M * R2 - 4.8)),
                   dict(top=(M, 4.5), foot=(M, 4.5))]),
        dict(key="D", name="Bowfront, flat faces",
             blurb="Front edge bowed 1½″; legs turned 45° so a flat face looks into the room; wedged through-tenons.",
             bow=1.5, face_on=True,
             legs=[dict(top=(M4, M4), foot=(M4, M4)),
                   dict(top=A4, foot=A4), dict(top=(A4[1], A4[0]), foot=(A4[1], A4[0]))]),
    ]


# ---- balance -----------------------------------------------------------------
def leg_mass():
    return (LEG_TOP ** 2 + LEG_TOP * LEG_FOOT + LEG_FOOT ** 2) / 3 * LEG_L * CHERRY


def balance(c):
    pts = top_outline(c["bow"])
    area, g = poly_area_centroid(pts)
    mt = area * TOP_T * CHERRY
    ml = leg_mass()
    mids = [((l["top"][0] + l["foot"][0]) / 2, (l["top"][1] + l["foot"][1]) / 2) for l in c["legs"]]
    W = mt + 3 * ml
    com = ((mt * g[0] + ml * sum(p[0] for p in mids)) / W, (mt * g[1] + ml * sum(p[1] for p in mids)) / W)
    feet = [l["foot"] for l in c["legs"]]
    # signed distance, positive when p is outside the foot triangle's edge e
    cx = sum(f[0] for f in feet) / 3
    cy = sum(f[1] for f in feet) / 3

    def out(e, p):
        (x0, y0), (x1, y1) = e
        L = math.hypot(x1 - x0, y1 - y0)
        d = ((x1 - x0) * (p[1] - y0) - (y1 - y0) * (p[0] - x0)) / L
        inside = ((x1 - x0) * (cy - y0) - (y1 - y0) * (cx - x0)) / L
        return -d if inside > 0 else d

    edges = [(feet[i], feet[(i + 1) % 3]) for i in range(3)]
    n = (1 / R2, 1 / R2)
    s = c["bow"]
    q = {
        "front edge, mid": (SIDE / 2 + n[0] * (s - 1), SIDE / 2 + n[1] * (s - 1)),
        "acute corner": (SIDE - 1 / TAN_HALF, 1.0),
        "right-angle corner": (1.0, 1.0),
    }
    res = {}
    for name, p in q.items():
        best = math.inf
        for e in edges:
            do = out(e, p)
            if do > 1e-9:
                dc = -out(e, com)
                best = min(best, W * dc / do if dc > 0 else 0.0)
        res[name] = best
    fa = abs((feet[1][0] - feet[0][0]) * (feet[2][1] - feet[0][1]) - (feet[2][0] - feet[0][0]) * (feet[1][1] - feet[0][1])) / 2
    margin = min(-out(e, com) for e in edges)
    return dict(W=W, com=com, area=area, tip=res, foot_area=fa, margin=margin, g=g)


# ---- drawing -----------------------------------------------------------------
EXTRA = """
<style>
  .wall{stroke:#9a9a9a;stroke-width:6;stroke-linecap:butt;fill:none}
  .topf{fill:#f1dcb8;stroke:#4a3320;stroke-width:1.4;stroke-linejoin:round}
  .lt{fill:#7a4f2a;stroke:#2b1a0f;stroke-width:1}
  .lf{fill:#dcb988;stroke:#4a3320;stroke-width:1}
  .tip{fill:rgba(31,95,168,.07);stroke:#1f5fa8;stroke-width:1.3;stroke-dasharray:6 3}
  .com{stroke:#c0392b;stroke-width:2;fill:none}
  .lg{fill:#dcb988;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .arr{stroke:#4a3320;stroke-width:.8;fill:none}
  .slab{fill:#f1dcb8;stroke:#4a3320;stroke-width:1.4}
  .pt{font:600 16px 'Helvetica Neue',Arial,sans-serif;fill:#222}
  .ps{font:12px 'Helvetica Neue',Arial,sans-serif;fill:#555}
  .m{font:11.5px 'Helvetica Neue',Arial,sans-serif;fill:#333}
  .mb{font:600 11.5px 'Helvetica Neue',Arial,sans-serif;fill:#333}
</style>
"""


def sq(center, w, rot45):
    """Corners (x, y) of a square of side w; aligned with the walls, or turned 45 degrees."""
    cx, cy = center
    h = w / 2
    pts = [(-h, -h), (h, -h), (h, h), (-h, h)]
    if rot45:
        k = math.cos(math.radians(45))
        pts = [((x - y) * k, (x + y) * k) for x, y in pts]
    return [(cx + x, cy + y) for x, y in pts]


def panel(d, c, bal, ox, oy):
    sp, se = 10.5, 7.2
    cx = ox + 290
    P = lambda p: (cx + uv(p)[0] * sp, oy + 92 + uv(p)[1] * sp)
    pts = lambda ps: " ".join(f"{P(p)[0]:.1f},{P(p)[1]:.1f}" for p in ps)
    d.add(f'<text class="pt" x="{ox + 14}" y="{oy + 24}">{c["key"]} · {c["name"]}</text>')
    d.add(f'<text class="ps" x="{ox + 14}" y="{oy + 43}">{c["blurb"]}</text>')
    # walls
    for end in ((SIDE + 6, 0), (0, SIDE + 6)):
        d.add(f'<line class="wall" x1="{P((0, 0))[0]:.1f}" y1="{P((0, 0))[1]:.1f}" x2="{P(end)[0]:.1f}" y2="{P(end)[1]:.1f}"/>')
    d.add(f'<polygon class="topf" points="{pts(top_outline(c["bow"]))}"/>')
    feet = [l["foot"] for l in c["legs"]]
    d.add(f'<polygon class="tip" points="{pts(feet)}"/>')
    for l in c["legs"]:
        if l["top"] != l["foot"]:
            d.add(f'<line class="arr" x1="{P(l["top"])[0]:.1f}" y1="{P(l["top"])[1]:.1f}" x2="{P(l["foot"])[0]:.1f}" y2="{P(l["foot"])[1]:.1f}"/>')
        d.add(f'<polygon class="lf" points="{pts(sq(l["foot"], LEG_FOOT, c["face_on"]))}"/>')
        d.add(f'<polygon class="lt" points="{pts(sq(l["top"], LEG_TOP, c["face_on"]))}"/>')
    gx, gy = P(bal["com"])
    d.add(f'<path class="com" d="M{gx-6:.1f},{gy:.1f}h12M{gx:.1f},{gy-6:.1f}v12"/>')
    d.add(f'<text class="ps" x="{gx+9:.1f}" y="{gy+4:.1f}">CoM</text>')
    # elevation
    floor = oy + 330 + H * se - 20
    top_y = floor - H * se
    E = lambda u, z: (cx + u * se, floor - z * se)
    order = sorted(c["legs"], key=lambda l: uv(l["top"])[1])
    for l in order:
        ut, uf = uv(l["top"])[0], uv(l["foot"])[0]
        k = 1.0 if c["face_on"] else R2
        ht, hf = LEG_TOP * k / 2, LEG_FOOT * k / 2
        t, f = E(ut, H - TOP_T), E(uf, 0)
        d.add(f'<polygon class="lg" points="{t[0]-ht*se:.1f},{t[1]:.1f} {t[0]+ht*se:.1f},{t[1]:.1f} {f[0]+hf*se:.1f},{f[1]:.1f} {f[0]-hf*se:.1f},{f[1]:.1f}"/>')
        if not c["face_on"]:
            d.add(f'<line class="arr" x1="{t[0]:.1f}" y1="{t[1]:.1f}" x2="{f[0]:.1f}" y2="{f[1]:.1f}"/>')
    us = [uv(p)[0] for p in top_outline(c["bow"])]
    x0, x1 = E(min(us), 0)[0], E(max(us), 0)[0]
    d.add(f'<rect class="slab" x="{x0:.1f}" y="{top_y:.1f}" width="{x1-x0:.1f}" height="{TOP_T*se:.1f}"/>')
    d.add(f'<line class="floor" x1="{ox+20}" y1="{floor:.1f}" x2="{ox+560}" y2="{floor:.1f}"/>')
    # height dimension
    dx = ox + 24
    d.add(f'<line class="dim" x1="{dx}" y1="{top_y:.1f}" x2="{dx}" y2="{floor:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="t" transform="translate({dx-6},{(top_y+floor)/2:.1f}) rotate(-90)" text-anchor="middle">{frac(H)}</text>')
    d.add(f'<text class="ps" x="{ox+560}" y="{floor-6:.1f}" text-anchor="end">leg {frac(LEG_TOP)} → {frac(LEG_FOOT)}</text>')
    # numbers
    t = bal["tip"]
    y = floor + 22
    d.add(f'<text class="mb" x="{ox+14}" y="{y:.0f}">Whole table ≈ {bal["W"]:.1f} lb (cherry); feet triangle {bal["foot_area"]:.0f} in²</text>')
    d.add(f'<text class="m" x="{ox+14}" y="{y+16:.0f}">Load that tips it, 1″ in from the edge: front edge {fmt(t["front edge, mid"])} · acute corner {fmt(t["acute corner"])} · right-angle corner {fmt(t["right-angle corner"])}</text>')


def fmt(v):
    return "never" if math.isinf(v) else f"{v:.1f} lb"


def main():
    cs = concepts()
    W_, H_ = 1200, 1440
    d = Drawing(W_, H_, 0, 0)
    d.add(f'<text class="h" x="20" y="28">Three-legged corner table: four concepts (16″ × 16″ walls, 22⅝″ front, {frac(H)} tall)</text>')
    d.add('<text class="ps" x="20" y="47">Top view (corner at the top, walls grey) and elevation from the room. Dashed blue = triangle the feet make. Red + = centre of mass. Concept sketch, not a build drawing.</text>')
    out = {}
    for i, c in enumerate(cs):
        bal = balance(c)
        out[c["key"]] = bal
        panel(d, c, bal, 10 + (i % 2) * 595, 70 + (i // 2) * 715)
    # the walls are not drawn to the tops of the plans, so check the legs stay clear of them
    for c in cs:
        for l in c["legs"]:
            for p in (l["top"], l["foot"]):
                assert p[0] - LEG_TOP / 2 >= 0.5 and p[1] - LEG_TOP / 2 >= 0.5, (c["key"], p)
    d.save(os.path.join(OUT, "corner-table-concepts.svg"), "Three-legged corner table, four concepts", extra=EXTRA)
    for c in cs:
        b = out[c["key"]]
        print(c["key"], c["name"], f"W={b['W']:.2f} lb  foot area={b['foot_area']:.0f}  CoM=({b['com'][0]:.2f},{b['com'][1]:.2f})",
              {k: fmt(v) for k, v in b["tip"].items()})


if __name__ == "__main__":
    main()
