#!/usr/bin/env python3
"""Outside caliper for cork grips: a 3.8:1 lever caliper that reads 0.01" directly.

Two printed arms turn on a cone, held by one 1/4-20 bolt. The jaws are short and
the pointer is long, so 0.01" at the jaws is about 1 mm at the scale. The scale
is laid out from the exact chord formula, not evenly spaced.

    d = 2 * LJ * sin(theta / 2) - 2 * RHO      (theta = angle between the jaws)

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_cork_caliper_stls.py   (needs the repo layout)
Units: mm; the scale reads inches.

Frame: pivot at the origin, scale up (+y), arm A (jaw right, scale) below arm B
(jaw left, pointer). Both print flat with no supports; B prints upside down.
"""
import math
import os
import sys

import numpy as np
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import cork_grip_drawings as G                                   # noqa: E402
import generate_rod_tools_stls as R                              # noqa: E402

IN = 25.4
SEG = 128

# ── parameters ───────────────────────────────────────────────────────────
D_MIN, D_MAX = 0.45, 1.40     # scale range, inches (0.45 so a 1/2" shank reads)
LJ = 42.0                     # pivot to tip centre
RHO = 4.0                     # tip radius, in the plane of the caliper
LAND = 0.8                    # width of the tip's contact band, along the grip
TIP_SLOPE = 20.0              # tip falls away from the band at this angle
R_BAR0, R_BAR1 = 146.0, 156.0 # scale bars
R_NUM, NUM_H = 161.6, 4.6     # numerals
R_SEC0, R_SEC1 = 141.0, 167.0 # scale plate
T = 5.0                       # arm thickness
GAP = 0.6                     # between the arms when the cone is seated
ENGRAVE = 0.6
HUB_R = 14.0
CONE_R, CONE_H = 11.0, 4.2    # 45 deg cone on arm A
BOLT_HOLE = R.HOLE_QTR20
HEAD_T = 4.3                  # 1/4-20 hex head, 0.163" max, plus clearance
MEMBRANE = 0.3                # bridge over the head pocket, punched out by the bolt
BOLT_L = 1.0 * IN
WASHER_T, WASHER_OD = 1.65, 0.625 * IN
WING_T, WING_SPAN = 8.0, 1.2 * IN   # 1/4-20 wing nut (est.)

H = 2 * T + GAP
JAW_F = 1.0                   # N at the jaws, the drag to aim for (est.)
E_PRINT = 1800.0              # MPa, printed PETG (est.)

# ── geometry of the reading ──────────────────────────────────────────────
def theta(d_in):
    return 2 * math.asin((d_in * IN / 2 + RHO) / LJ)

T_MIN, T_MAX = theta(D_MIN), theta(D_MAX)
T_MID = (T_MIN + T_MAX) / 2
JAW_A = -math.pi / 2 + T_MID / 2                 # direction of A's jaw, fixed

def jaw_b(d_in):
    return JAW_A - theta(d_in)

def pointer(d_in):
    """Direction of the index edge, seen from above."""
    return math.pi / 2 - (theta(d_in) - T_MID)

def polar(r, a):
    return (r * math.cos(a), r * math.sin(a))

def sector(r0, r1, a0, a1):
    a0, a1 = min(a0, a1), max(a0, a1)
    n = max(2, int((a1 - a0) / math.radians(0.5)) + 2)
    an = np.linspace(a0, a1, n)
    return CrossSection([[polar(r1, a) for a in an] + [polar(r0, a) for a in an[::-1]]])

def disc(x, y, r):
    return CrossSection.circle(r, 96).translate((x, y))

def stroke(pts):
    """Union of tapered links through (x, y, r) points."""
    out = CrossSection()
    for p, q in zip(pts, pts[1:]):
        out += CrossSection.batch_hull([disc(*p), disc(*q)])
    return out

def text(s, h):
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextPath
    tp = TextPath((0, 0), s, size=10, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    cs = CrossSection()
    for p in tp.to_polygons():                    # even-odd, whatever the winding
        x, y = p[:-1, 0], p[:-1, 1]
        ccw = np.dot(x, np.roll(y, -1)) > np.dot(y, np.roll(x, -1))
        c = CrossSection([(p[:-1] if ccw else p[-2::-1]).tolist()])
        cs = (cs - c) + (c - cs)
    x0, y0, x1, y1 = cs.bounds()
    k = h / (y1 - y0)
    return cs.translate((-(x0 + x1) / 2, -(y0 + y1) / 2)).scale((0.75 * k, k))   # narrowed so 1.0-1.4 do not run together

# A jaw in its own frame: tip centre straight down, the work on the -x side.
JAW = [(0, 0, HUB_R), (15.0, -21.0, 6.5), (6.5, -38.0, 5.0), (0.8, -LJ, 3.0)]
JAW_ARM = JAW[1:]

def jaw_solid(z0):
    """Arm body z0..z0+T plus a tip column the full height, so the tips meet level."""
    m = stroke(JAW).extrude(T).translate((0, 0, z0))
    k = math.tan(math.radians(TIP_SLOPE))
    half = (H - LAND) / 2
    small = RHO - half * k
    assert small > 2.0, "tip column too thin at its ends"
    tip = Manifold.cylinder(half, small, RHO, SEG) \
        + Manifold.cylinder(LAND, RHO, RHO, SEG).translate((0, 0, half)) \
        + Manifold.cylinder(half, RHO, small, SEG).translate((0, 0, half + LAND))
    m += tip.translate((0, -LJ, 0))
    m += stroke([(1.2, -LJ, small - 0.2), (6.5, -38.0, 4.0)]).extrude(H)
    return m

def turn(m, a_rad):
    return m.rotate((0, 0, math.degrees(a_rad)))

def part_a():
    """Fixed jaw, cone and scale. Prints as drawn."""
    m = turn(jaw_solid(0), JAW_A + math.pi / 2)
    margin = math.radians(3.0)
    lo, hi = pointer(D_MAX) - margin, pointer(D_MIN) + margin
    flat = sector(R_SEC0, R_SEC1, lo, hi)
    for a in (lo + math.radians(2.2), hi - math.radians(2.2)):
        flat += stroke([(0, 0, 6.0), (*polar(R_SEC0 + 6, a), 5.0)])
    m += flat.extrude(T)
    m += Manifold.cylinder(CONE_H, CONE_R, CONE_R - CONE_H, SEG).translate((0, 0, T))
    # bolt head pocket from below, with a membrane so its roof bridges cleanly
    m -= R.hexagon_z(HEAD_T + 1, R.HEX_QTR20_AF).translate((0, 0, -1))
    m -= R.cyl_z(H, BOLT_HOLE, SEG).translate((0, 0, HEAD_T + MEMBRANE))
    # scale: bars are 0.01" wide with 0.01" between, so every edge is a hundredth
    cut = CrossSection()
    n0, n1 = round(D_MIN * 100), round(D_MAX * 100)
    for n in range(n0, n1 + 1):
        if n % 2 == 0 and n < n1:
            cut += sector(R_BAR0, R_BAR1, pointer(n / 100), pointer((n + 1) / 100))
        if n % 5 == 0:
            wide = 0.8 / R_BAR1
            cut += sector(R_BAR1 - 0.01, R_BAR1 + (2.4 if n % 10 == 0 else 1.4),
                          pointer(n / 100), pointer(n / 100) - wide)
        if n % 10 == 0:
            a = pointer(n / 100)
            cut += text(f"{n / 100:.1f}".lstrip("0"), NUM_H) \
                .rotate(math.degrees(a) - 90).translate(polar(R_NUM, a))
    m -= cut.extrude(ENGRAVE + 1).translate((0, 0, T - ENGRAVE))
    return m

def part_b():
    """Moving jaw and pointer, in assembled height with the pointer straight up."""
    z0 = T + GAP
    # mirror of A's jaw, then set so the index edge is the +y axis
    j = jaw_solid(0).mirror((1, 0, 0)).mirror((0, 0, 1)).translate((0, 0, H))
    m = turn(j, jaw_b(D_MIN) - pointer(D_MIN) + math.pi)
    body = CrossSection([[(-13, 0), (0, 0), (0, R_BAR1), (-4.5, R_BAR1)]])
    m += body.extrude(T).translate((0, 0, z0))
    # bevel the index edge from above, leaving 1.2 mm of square edge by the scale
    b = T - 1.2
    wedge = CrossSection([[(0.01, z0 + 1.2), (0.01, H + 1), (-0.8 * b, H + 1), (-0.8 * b, H)]]) \
        .extrude(R_BAR1 - 122).rotate((90, 0, 0)).translate((0, R_BAR1 + 1, 0))
    m -= wedge
    # female cone; offset by GAP so it seats before the faces touch
    r = CONE_R - GAP
    m -= Manifold.cylinder(T, r, r - T, SEG).translate((0, 0, z0))
    m -= Manifold.cylinder(1, r, r, SEG).translate((0, 0, z0 - 0.999))
    m -= Manifold.cylinder(1, r - T, r - T, SEG).translate((0, 0, H - 0.001))
    return m

def b_at(m, d_in):
    return turn(m, pointer(d_in) - math.pi / 2)

def work(d_in, clear=0.0):
    """The grip as a cylinder, centred between the tip centres."""
    a, b = polar(LJ, JAW_A), polar(LJ, jaw_b(d_in))
    c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return R.cyl_z(H + 20, d_in * IN - 2 * clear, 512).translate((*c, -10))

# ── checks ───────────────────────────────────────────────────────────────
def jaw_flex():
    """Opening of both jaws per newton at the tips (bending along the arm's centre line)."""
    total = 0.0
    for d in (D_MIN, D_MAX):
        h = theta(d) / 2
        f = np.array([math.cos(h), -math.sin(h)])        # force on the tip, away from the work
        s = 0.0
        pts = [(0, 0, 11.0)] + JAW_ARM
        for (x0, y0, r0), (x1, y1, r1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            for t in (np.arange(40) + 0.5) / 40:
                p = np.array([x0 + t * (x1 - x0), y0 + t * (y1 - y0)])
                arm = np.array([0.0, -LJ]) - p
                M = arm[0] * f[1] - arm[1] * f[0]
                I = T * (2 * (r0 + t * (r1 - r0))) ** 3 / 12
                s += M * M / (E_PRINT * I) * L / 40
        total = max(total, 2 * s)
    return total

def checks(a, b):
    out = {}
    # the formula and the solids agree: the work just touches both tips
    for d in np.linspace(D_MIN, D_MAX, 9):
        bb = b_at(b, d)
        # lifted 0.02 so the seated cones' facets do not count as a clash
        assert (a ^ bb.translate((0, 0, 0.02))).volume() < 1e-3, f"arms collide at {d:.2f}"
        for arm in (a, bb):
            assert (arm ^ work(d, 0.05)).volume() < 1e-3, f"jaw fouls the work at {d:.2f}"
            hit = arm ^ work(d, -0.05)
            assert hit.volume() > 1e-6, f"tip misses the work at {d:.2f}"
            x0, y0, z0, x1, y1, z1 = hit.bounding_box()
            assert z1 - z0 < LAND + 0.5 and abs((z0 + z1) / 2 - H / 2) < 0.1, "contact is not on the band"
        # everything but the tips stays 0.6 mm clear of the work
        away = work(d, -0.6)
        for arm, ang in ((a, JAW_A), (bb, jaw_b(d))):
            tip = R.cyl_z(H + 2, 2 * RHO + 0.02, SEG).translate((*polar(LJ, ang), -1))
            assert ((arm - tip) ^ away).volume() < 1e-3, f"arm too close to the work at {d:.2f}"
    # cone: seated at GAP with no overlap, seats at once if pushed down
    assert (a ^ b.translate((0, 0, -0.05))).volume() > 1.0, "cone does not seat"
    out["cone band"] = min(CONE_H, T) - GAP
    # scale
    p = [(pointer(n / 100) - pointer((n + 1) / 100)) * R_BAR0 for n in range(45, 140)]
    out["bar min"], out["bar max"] = min(p), max(p)
    assert min(p) >= 0.85, "bars too fine for a 0.4 mm nozzle"
    out["ratio"] = R_BAR1 / LJ
    # grip slope across the contact band
    slope = max(abs(G.diameter(s, x + 0.01) - G.diameter(s, x)) / 0.01
                for s in G.SHAPES.values() for x in np.arange(0, s["length"] - 0.01, 0.01))
    out["slope"] = slope
    out["slope err"] = slope * LAND / 2 / IN
    assert slope / 2 < math.tan(math.radians(TIP_SLOPE)), "steep grips touch the tip's shoulder"
    assert out["slope err"] < 0.005
    for s in G.SHAPES.values():
        for _, v in G.profile(s):
            assert D_MIN + 0.05 < v < D_MAX - 0.05, "a grip is outside the scale"
    out["flex"] = jaw_flex() * JAW_F / IN
    assert out["flex"] < 0.005, "jaws too springy"
    # what a wrong angle costs: 0.1 mm at the index edge
    out["index"] = 0.1 / R_BAR1 * LJ / IN
    # hardware
    assert WASHER_OD / 2 > CONE_R - GAP - T + 1.5, "washer falls into the cone"
    stack = (H - HEAD_T) + 2 * WASHER_T + WING_T
    out["bolt spare"] = BOLT_L - stack
    assert 0 < out["bolt spare"] < 12, "bolt length"
    # the nut stands above the plane of the jaws, so the grip must pass beside it
    out["nut clear"] = LJ * math.cos(theta(D_MAX) / 2) - D_MAX * IN / 2 - WING_SPAN / 2
    assert out["nut clear"] > 1.5, "wing nut hits the grip"
    # rejected: a 5 deg half-angle V slot, for comparison
    out["wedge force"] = 1 / (2 * math.sin(math.radians(5)))
    return out

# ── picture ──────────────────────────────────────────────────────────────
def preview(a, b, d=0.94):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    def add(ax, cs, **kw):
        v, c = [], []
        for poly in cs.to_polygons():
            v += poly.tolist() + [poly[0].tolist()]
            c += [Path.MOVETO] + [Path.LINETO] * (len(poly) - 1) + [Path.CLOSEPOLY]
        if v:
            ax.add_patch(PathPatch(Path(v, c), **kw))
    bb = b_at(b, d)
    fig, axs = plt.subplots(1, 2, figsize=(11, 8.6), width_ratios=[1.15, 1], facecolor="white")
    for ax in axs:
        add(ax, a.project(), fc="#d9c9a3", ec="#4a4030", lw=0.8)
        add(ax, a.project() - a.slice(T - ENGRAVE / 2), fc="#33291c", ec="none")
        add(ax, bb.project(), fc="#6f9f86", ec="#24402f", lw=0.8)
        add(ax, bb.slice(H - 0.05), fc="#86b59c", ec="none")
        ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]
    m = [(x + y) / 2 for x, y in zip(polar(LJ, JAW_A), polar(LJ, jaw_b(d)))]
    ax.add_patch(plt.Circle(m, d * IN / 2, fc="#c98f56", ec="#5c3a18", lw=0.8))
    ax.add_patch(plt.Circle((0, 0), 3.2, fc="#999", ec="#333"))
    ax.text(*m, "grip", ha="center", va="center", fontsize=9)
    ax.set_xlim(-72, 72); ax.set_ylim(-52, 172)
    ax = axs[1]
    c = polar(155, pointer(d))
    ax.set_xlim(c[0] - 17, c[0] + 17); ax.set_ylim(c[1] - 15, c[1] + 15)
    ax.set_title(f'Read the right-hand edge of the pointer: {d:.2f}"', fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(R.PREVIEW_DIR, "cork_caliper.png"), dpi=110)
    plt.close(fig)

def main():
    import trimesh
    a, b = part_a(), part_b()
    out = checks(a, b)
    parts = {"cork_caliper_scale_arm": a,
             "cork_caliper_pointer_arm": b.rotate((180, 0, 0)).translate((0, 0, H))}
    for name, m in parts.items():
        mesh = m.to_mesh()
        tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
        assert tm.is_watertight and m.volume() > 0, name
        assert len(m.decompose()) == 1, name + " is in pieces"
        size = tm.bounds[1] - tm.bounds[0]
        assert max(size) <= 220, name + " too big for a 220 mm bed"
        assert abs(tm.bounds[0][2]) < 1e-3, name + " is not on the bed"
        tm.export(os.path.join(HERE, name + ".stl"))
        print(f"{name:28s} {size[0]:6.1f} x {size[1]:5.1f} x {size[2]:5.1f} mm  {m.volume() / 1000:5.1f} cm3")
    for k, v in out.items():
        print(f"  {k:12s} {v:.4f}")
    preview(a, b)

if __name__ == "__main__":
    main()
