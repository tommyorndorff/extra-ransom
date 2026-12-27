#!/usr/bin/env python3
"""Printable label strip for the reel-seat rack (reel-seat-rack.md).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_reel_seat_rack_strip_stl.py   (needs the repo layout)
Writes reel_seat_rack_strip.stl and previews/reel_seat_rack_strip.png. The STL is in mm because slicers read mm;
every size the builder buys or drills is in inches and gauge numbers on the page.

What it is: a 1/4 in plate, 5.23 in x 3 in, that lies on a shelf against the back panel. It carries three peg
holes (the 1/4 in pegs pass through them into the shelf, so the holes are also the drill guide for the shelf),
three dishes for a loose nut or ring, three label recesses, and two #6 pan-head counterbores on the seams for the
screws that hold it down. Print 6 (4 for the first two bays, 2 more when you add the third).

Print it flat, top face up, no supports, ASA or PETG, 3 walls, about 20% infill, 0.2 mm layers.

It imports the drawing script (so it needs the repo layout) and uses its constants.
"""
import os
import sys

import numpy as np
import trimesh
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import reel_seat_rack_drawings as R  # noqa: E402

IN = 25.4
BED_MM = 250.0
SEG = 64


def cyl(x, y, d, z0, z1):
    return Manifold.cylinder((z1 - z0) * IN, d / 2 * IN, d / 2 * IN, SEG).translate((x * IN, y * IN, z0 * IN))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube(((x1 - x0) * IN, (y1 - y0) * IN, (z1 - z0) * IN)).translate((x0 * IN, y0 * IN, z0 * IN))


def build():
    t = R.STRIP_T
    m = box(0, R.STRIP_L, 0, R.STRIP_D, 0, t)             # X along the strip, Y from the back edge, Z up
    for i in range(3):
        u = R.PITCH * (i + 0.5)
        m -= cyl(u, R.PEG_X, R.PEG_HOLE_CLR, -0.1, t + 0.1)                                   # peg hole, through
        m -= cyl(u, R.DISH_X, R.DISH_D, t - R.DISH_DEEP, t + 0.1)                             # dish for a loose bit
        m -= box(u - R.LAB_W / 2, u + R.LAB_W / 2, R.LAB_X0, R.LAB_X1, t - R.LAB_DEEP, t + 0.1)  # label recess
    for k in (1, 2):
        u = k * R.PITCH
        m -= cyl(u, R.DISH_X, R.SC_SHANK_CLR, -0.1, t + 0.1)                                  # screw clearance
        m -= cyl(u, R.DISH_X, R.SC_CBORE_D, t - R.SC_CBORE_DEEP, t + 0.1)                     # pan-head counterbore
    return m


def checks(m):
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
    assert tm.is_watertight, "strip is not watertight"
    assert len(m.decompose()) == 1, "strip is in pieces"
    size = tm.bounds[1] - tm.bounds[0]
    assert max(size[:2]) <= BED_MM, f"strip {size} too big for the bed"
    assert abs(size[0] - R.STRIP_L * IN) < 1e-3 and abs(size[1] - R.STRIP_D * IN) < 1e-3 and abs(size[2] - R.STRIP_T * IN) < 1e-3
    # thinnest wall: a dish floor, a label floor, and the web between a counterbore and its neighbours
    assert (R.STRIP_T - R.DISH_DEEP) * IN >= 1.0, "dish floor under 1 mm"
    assert (R.STRIP_T - R.LAB_DEEP) * IN >= 3.0
    assert (R.STRIP_T - R.SC_CBORE_DEEP) * IN >= 2.0, "counterbore leaves under 2 mm under the head"
    # volume sanity: plate less the cut features (cylinders and boxes do not overlap, checked in the drawing script)
    plate = R.STRIP_L * R.STRIP_D * R.STRIP_T
    cuts = 3 * (np.pi * (R.PEG_HOLE_CLR / 2) ** 2 * R.STRIP_T + np.pi * (R.DISH_D / 2) ** 2 * R.DISH_DEEP
                + R.LAB_W * (R.LAB_X1 - R.LAB_X0) * R.LAB_DEEP)
    cuts += 2 * (np.pi * (R.SC_SHANK_CLR / 2) ** 2 * (R.STRIP_T - R.SC_CBORE_DEEP) + np.pi * (R.SC_CBORE_D / 2) ** 2 * R.SC_CBORE_DEEP)
    want = (plate - cuts) * IN ** 3
    assert abs(m.volume() - want) / want < 5e-3, (m.volume(), want)
    # features keep clear of each other and of the edges
    for i in range(3):
        u = R.PITCH * (i + 0.5)
        assert u - R.LAB_W / 2 >= 0.1 and u + R.LAB_W / 2 <= R.STRIP_L - 0.1
        assert u - R.DISH_D / 2 >= 0.1
    return tm, size


def preview(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.add_patch(Rectangle((0, 0), R.STRIP_L, R.STRIP_D, fc="#3a9a62", ec="#1d5b38"))
    for i in range(3):
        u = R.PITCH * (i + 0.5)
        ax.add_patch(Circle((u, R.PEG_X), R.PEG_HOLE_CLR / 2, fc="white", ec="#1d5b38"))
        ax.add_patch(Circle((u, R.DISH_X), R.DISH_D / 2, fc="white", ec="#1d5b38"))
        ax.add_patch(Rectangle((u - R.LAB_W / 2, R.LAB_X0), R.LAB_W, R.LAB_X1 - R.LAB_X0, fc="white", ec="#1d5b38"))
    for k in (1, 2):
        ax.add_patch(Circle((k * R.PITCH, R.DISH_X), R.SC_CBORE_D / 2, fc="white", ec="#1d5b38"))
    ax.set_xlim(-0.2, R.STRIP_L + 0.2)
    ax.set_ylim(R.STRIP_D + 0.2, -0.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Strip, seen from above (back at the top)", fontsize=9)
    fig.savefig(path, dpi=110, bbox_inches="tight")


def main():
    m = build()
    tm, size = checks(m)
    tm.export(os.path.join(HERE, "reel_seat_rack_strip.stl"))
    os.makedirs(os.path.join(HERE, "previews"), exist_ok=True)
    preview(os.path.join(HERE, "previews", "reel_seat_rack_strip.png"))
    solid_g = m.volume() / 1000 * 1.27
    print(f"reel_seat_rack_strip.stl  {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm "
          f"({size[0] / IN:.2f} x {size[1] / IN:.2f} x {size[2] / IN:.2f} in), {len(tm.faces)} triangles, watertight, "
          f"{m.volume() / 1000:.1f} cm3 = {solid_g:.0f} g solid PETG (about {solid_g * 0.55:.0f} g at 3 walls, 20% infill)")


if __name__ == "__main__":
    main()
