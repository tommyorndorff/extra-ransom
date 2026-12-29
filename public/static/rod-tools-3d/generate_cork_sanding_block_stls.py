#!/usr/bin/env python3
"""Sanding blocks for turning cork grips: one per grip pattern in
cork_grip_drawings.SHAPES. One long face is the pattern's finished outline
(sandpaper stuck on, held against the spinning cork); the back is flat, for
truing the cylinder first.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_cork_sanding_block_stls.py   (needs the repo layout)
Units: mm. X runs from the grip's front end to its rear, Y away from the grip,
Z across the paper. The block prints lying on its side, as drawn.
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
import generate_cork_caliper_stls as C                           # noqa: E402

IN = 25.4
WIDTH = 1.125 * IN      # block and paper width; 9 x 11 in sheet cut across its 9 in side
END = 0.25 * IN         # straight run past each end of the cork
THIN = 25.0             # block thickness where the grip is fattest
GROOVE_W, GROOVE_D = 12.0, 4.0   # finger grooves, both sides
GROOVE_Y = 10.0         # groove centre from the flat back
PAPER = 0.4             # cloth-backed paper plus tape (est.)
WASHER_OD = 0.625 * IN  # washer that holds the cork on the mandrel
BED = 220.0


def face(key, n=260):
    """Working face as (x, y): y falls where the grip is fat."""
    sh = G.SHAPES[key]
    pts = [(x * IN, v * IN / 2) for x, v in G.profile(sh, n)]
    rmax = max(r for _, r in pts)
    pts = [(-END, pts[0][1])] + pts + [(pts[-1][0] + END, pts[-1][1])]
    return [(x, THIN + rmax - r) for x, r in pts], THIN + rmax


def part_block(key):
    sh = G.SHAPES[key]
    L = sh["length"] * IN
    f, _ = face(key)
    cs = CrossSection([[(-END, 0), (L + END, 0)] + f[::-1]])
    m = cs.extrude(WIDTH)
    # finger grooves: 45 degree V-sided, so the one underneath needs no supports
    g = CrossSection([[(-GROOVE_W / 2, -0.01), (GROOVE_W / 2, -0.01),
                       (GROOVE_W / 2 - GROOVE_D, GROOVE_D), (-GROOVE_W / 2 + GROOVE_D, GROOVE_D)]])
    bar = g.extrude(L + 2 * END - 24).rotate((90, 0, 90)).translate((12 - END, GROOVE_Y, 0))
    m -= bar
    m -= bar.mirror((0, 0, 1)).translate((0, 0, WIDTH))
    # lines at the two ends of the cork, and the names, engraved in the upper side
    for x in (0, L):
        y = f[1][1] if x == 0 else f[-2][1]
        m -= Manifold.cube((0.8, 7, 0.7)).translate((x - 0.4, y - 7, WIDTH - 0.6))
    def label(s, x, y, h):
        return C.text(s, h).extrude(0.7).translate((x, y, WIDTH - 0.6))
    y = THIN - 5.0
    m -= label("FRONT", 14, y, 4.0)
    m -= label(sh["name"].split(" (")[0].upper(), L / 2 + 8, y, 4.0)
    return m


def arc_length(key):
    f, _ = face(key)
    return sum(math.dist(a, b) for a, b in zip(f, f[1:]))


def hollow_radius(key):
    """Tightest bend the paper has to follow into a hollow of the block."""
    f, _ = face(key)
    best = math.inf
    p = np.array(f[1:-1])
    for a, b, c in zip(p, p[4:], p[8:]):
        u, v = b - a, c - b
        cr = u[0] * v[1] - u[1] * v[0]
        if cr > 1e-9:
            best = min(best, np.linalg.norm(u) * np.linalg.norm(v) * np.linalg.norm(c - a) / (2 * cr))
    return best


def grip(key, axis_y, grow=0.0):
    """The finished grip as a solid, on its axis over the middle of the block."""
    prof = [(0, 0)] + [(v * IN / 2 + grow, x * IN) for x, v in G.profile(G.SHAPES[key], 260)]
    prof += [(0, G.SHAPES[key]["length"] * IN)]
    return CrossSection([[(r, z) for r, z in prof]]).revolve(256) \
        .rotate((0, 90, 0)).translate((0, axis_y, WIDTH / 2))


def checks(blocks):
    for key, m in blocks.items():
        sh = G.SHAPES[key]
        f, axis = face(key)
        L = sh["length"] * IN
        assert len(m.decompose()) == 1, key
        # the block is the grip's outline: it touches along the whole length and never digs in
        assert (m ^ grip(key, axis, -0.03)).volume() < 0.01, f"{key}: block cuts into the grip"
        fat = m ^ grip(key, axis, 0.10)
        b = fat.bounding_box()
        assert b[0] < 0.5 and b[3] > L - 0.5, f"{key}: face misses part of the grip"
        for x in np.arange(2, L - 2, 4.0):
            s = Manifold.cube((1.0, 200, 200)).translate((x, 0, -50))
            assert (fat ^ s).volume() > 0, f"{key}: gap at {x:.0f} mm"
        r_end = min(sh["points"][0][1], sh["points"][-1][1]) * IN / 2
        assert r_end - WASHER_OD / 2 > PAPER, f"{key}: block end hits the washer"
        assert arc_length(key) < 9 * IN, f"{key}: paper longer than a sheet is wide"
        assert hollow_radius(key) > 20, f"{key}: hollow too tight for the paper"
        assert L + 2 * END < BED, f"{key}: too long to print"
        assert min(y for _, y in f) - (GROOVE_Y + GROOVE_W / 2) > 6, "groove too near the face"
        fatx, fatd = max(sh["points"], key=lambda p: p[1])
        print(f"{sh['name']:<36} block {(L + 2 * END) / IN:.2f} in, paper {arc_length(key) / IN:.2f} in, "
              f"true to {fatd:.3f} in, fattest at {fatx * sh['length']:.2f} in, "
              f"tightest hollow R{hollow_radius(key):.0f} mm, {m.volume() / 1000:.0f} cm3")


def preview(blocks):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(13, 8.6))
    # pictorial view: the block is an extrusion, so draw its side and its face
    ax = fig.add_axes([0.05, 0.58, 0.90, 0.38])
    f, _ = face("ritz")
    L = G.SHAPES["ritz"]["length"] * IN
    q = lambda x, y, z: (x * 0.94 + z * 0.55, y * 0.95 + z * 0.5 + x * 0.10)     # z = 0 nearest
    def fill(pts, c, **k):
        ax.fill(*zip(*[q(*a) for a in pts]), fc=c, ec="#24382e", lw=1.1, **k)
    fill([(x, y, 0) for x, y in f] + [(x, y, WIDTH) for x, y in f[::-1]], "#6b4a33")
    end = L + END
    fill([(-END, 0, 0), (end, 0, 0)] + [(x, y, 0) for x, y in f[::-1]], "#88b59d")
    fill([(end, 0, 0), (end, 0, WIDTH), (end, f[-1][1], WIDTH), (end, f[-1][1], 0)], "#5f8a74")
    a, b, h = 12 - END, end - 12, GROOVE_W / 2
    fill([(a, GROOVE_Y - h, 0), (b, GROOVE_Y - h, 0), (b, GROOVE_Y - h + GROOVE_D, 0), (a, GROOVE_Y - h + GROOVE_D, 0)], "#a9cdb9")
    fill([(a, GROOVE_Y - h + GROOVE_D, 0), (b, GROOVE_Y - h + GROOVE_D, 0), (b, GROOVE_Y + h - GROOVE_D, 0), (a, GROOVE_Y + h - GROOVE_D, 0)], "#7aa790")
    fill([(a, GROOVE_Y + h - GROOVE_D, 0), (b, GROOVE_Y + h - GROOVE_D, 0), (b, GROOVE_Y + h, 0), (a, GROOVE_Y + h, 0)], "#567f6a")
    for x, y in ((0, f[1][1]), (L, f[-2][1])):
        ax.plot(*zip(q(x, y - 7, 0), q(x, y, 0)), color="#1e2e26", lw=2)
    rot = math.degrees(math.atan2(0.10, 0.94))
    for t, x in (("FRONT", 14), ("RITZ", L / 2 + 8)):
        ax.text(*q(x, THIN - 5, 0), t, ha="center", va="center", rotation=rot, fontsize=11, weight="bold", color="#1e2e26")
    def note(t, at, to, ha="center"):
        ax.annotate(t, q(*at), q(*to), ha=ha, va="center", fontsize=11, arrowprops=dict(arrowstyle="-", lw=0.9))
    note("sandpaper on the\nshaped face", (40, THIN + 1.5, WIDTH * 0.6), (8, THIN + 16, WIDTH))
    note("line for the end\nof the cork", (0, f[1][1] - 5, 0), (-32, 10, 0))
    note("finger groove,\nboth sides", (120, GROOVE_Y, 0), (120, -14, 0))
    note("flat back, for\ntruing first", (165, 0.3, 0), (182, -14, 0))
    ax.set_xlim(-55, 215); ax.set_ylim(-8, 68)
    ax.set_aspect("equal"); ax.axis("off")

    # block against the cork, seen from above
    ax = fig.add_axes([0.05, 0.27, 0.90, 0.32])
    f, axis = face("ritz")
    L = G.SHAPES["ritz"]["length"] * IN
    bx = [-END, L + END] + [x for x, _ in f[::-1]]
    by = [0, 0] + [y for _, y in f[::-1]]
    ax.fill(bx, by, "#88b59d", ec="#2f4a3c")
    ax.plot([x for x, _ in f], [y + 0.3 for _, y in f], color="#33261b", lw=3)
    r = [v * IN / 2 for _, v in G.profile(G.SHAPES["ritz"])]
    gx = [x * IN for x, _ in G.profile(G.SHAPES["ritz"])]
    ax.fill(gx + gx[::-1], [axis - q + 0.9 for q in r] + [axis + q + 0.9 for q in r[::-1]], "#c98f56", ec="#5a3a1a")
    ax.plot([-22, L + 22], [axis + 0.9] * 2, color="#777", lw=5, zorder=0)
    ax.plot([-22, L + 22], [axis + 0.9] * 2, color="#444", lw=0.8, ls="-.")
    ax.text(L / 2, axis + 0.9 + 5, "cork, turning in the lathe", ha="center", fontsize=11)
    ax.text(L / 2, 10, "sanding block, pushed straight at the grip", ha="center", fontsize=11)
    for x, s, ha in ((0, "front end", "right"), (L, "rear end", "left")):
        ax.plot([x, x], [f[1][1] - 7, f[1][1]], color="#1e2e26", lw=2)
        ax.annotate(s, (x, f[1][1] - 4), (x + (-12 if ha == "right" else 12), 4), ha=ha, fontsize=10,
                    arrowprops=dict(arrowstyle="-", lw=0.8))
    ax.set_aspect("equal"); ax.axis("off")

    # the four faces
    for i, (key, sh) in enumerate(G.SHAPES.items()):
        ax = fig.add_axes([0.03 + 0.24 * i, 0.02, 0.22, 0.2])
        f, _ = face(key)
        ax.fill([-END, sh["length"] * IN + END] + [x for x, _ in f[::-1]], [0, 0] + [y for _, y in f[::-1]],
                "#88b59d", ec="#2f4a3c")
        ax.plot([x for x, _ in f], [y for _, y in f], color="#33261b", lw=2)
        ax.set_title(sh["name"].split(" (")[0], fontsize=11); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(HERE, "previews", "cork_sanding_block.png"), dpi=100, facecolor="white")
    plt.close(fig)


def main():
    import trimesh
    blocks = {k: part_block(k) for k in G.SHAPES}
    checks(blocks)
    for k, m in blocks.items():
        me = m.to_mesh()
        tm = trimesh.Trimesh(vertices=np.asarray(me.vert_properties)[:, :3], faces=np.asarray(me.tri_verts))
        assert tm.is_watertight and tm.volume > 0, k
        tm.apply_translation(-tm.bounds[0])
        tm.export(os.path.join(HERE, f"cork_sanding_block_{k.replace('-', '_')}.stl"))
    preview(blocks)


if __name__ == "__main__":
    main()
