#!/usr/bin/env python3
"""Printable module for the garage rod-tube wall rack (rod-tube-wall-rack.md).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_rod_tube_rack_module_stl.py   (needs the repo layout)
Writes rod_tube_rack_module.stl and previews/rod_tube_rack_module.png. The STL is in mm (that is what slicers
read); every dimension the builder must buy or drill is in inches and gauge numbers on the page.

What it is: a comb tooth. A back strip (5/8 in thick along the wall, 1 in deep, one pitch tall) and one sloped
finger, which is the floor of one slot and the ceiling of the slot below it. Twelve identical modules make two
rails of six. Each strip has two blind 9/64 in pilot holes in its back face for #8 x 1-1/4 wood screws driven
through the plywood backer.

Print it with the plate FLAT on the bed (the modelled orientation: X is the depth, Y the height, Z the 5/8 in
thickness), no supports, ASA or PETG, 6 walls, 40% infill, 0.2 mm layers. The layers then run along the finger,
which is the strong direction for the bending it sees.

It imports the drawing script (so it needs the repo layout) and uses its constants, so a change to the slot
width, slope, web, strip depth or screw positions changes the part.
"""
import math
import os
import sys

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import rod_tube_wall_rack_drawings as R  # noqa: E402

IN = 25.4
BED_MM = 250.0           # largest printed dimension we accept (a 256 mm bed less a brim)
SEG = 48


def poly_mm():
    return [(x * IN, z * IN) for x, z in R.MOD]


def build():
    t = R.T_MOD * IN
    body = CrossSection([poly_mm()]).extrude(t)                 # X depth, Y height, Z thickness up from the bed
    r = R.SC_PILOT * IN / 2
    for h in R.HOLES_Z:
        # a blind bore from the back face (x = 0), axis along +X, centred in the thickness
        bore = Manifold.cylinder(R.PILOT_DEPTH * IN + 1.0, r, r, SEG).rotate((0, 90, 0)).translate((-1.0, h * IN, t / 2))
        body -= bore
    return body


def checks(m):
    t = R.T_MOD * IN
    poly = poly_mm()
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
    assert tm.is_watertight, "module is not watertight"
    assert len(m.decompose()) == 1, "module is in pieces: the finger does not meet the strip"
    size = tm.bounds[1] - tm.bounds[0]
    assert max(size) <= BED_MM, f"module {size} too big for a {BED_MM:g} mm bed"
    assert abs(size[0] - R.D_R * IN) < 1e-3 and abs(size[1] - R.PITCH_V * IN) < 1e-3 and abs(size[2] - t) < 1e-3
    # the strip is exactly one pitch tall and its top and bottom are the same width: modules butt
    assert abs(tm.bounds[1][1] - tm.bounds[0][1] - R.PITCH_V * IN) < 1e-6
    top = [p for p in poly if abs(p[1] - R.PITCH_V * IN) < 1e-6]
    bot = [p for p in poly if abs(p[1]) < 1e-6]
    assert abs(max(p[0] for p in top) - max(p[0] for p in bot)) < 1e-6, "strip top and bottom widths differ"
    # finger thickness square to the floor: front-top corner to the ceiling line through the strip's bottom corner
    (x1, y1), (x2, y2), (x3, y3) = poly[1], poly[2], poly[3]
    dist = abs((x2 - x1) * (y1 - y3) - (x1 - x3) * (y2 - y1)) / math.hypot(x2 - x1, y2 - y1)
    assert abs(dist - R.WEB * IN) < 1e-6, (dist / IN, R.WEB)
    # volume = outline area x thickness, less the two blind bores
    r = R.SC_PILOT * IN / 2
    bore_vol = len(R.HOLES_Z) * math.pi * r * r * R.PILOT_DEPTH * IN
    want = R.MOD_AREA * IN * IN * t - bore_vol
    assert abs(m.volume() - want) / want < 5e-3, (m.volume(), want)
    # the bores: on the table's heights, from the back face, to the stated depth
    v = tm.vertices
    for h in R.HOLES_Z:
        d = np.hypot(v[:, 1] - h * IN, v[:, 2] - t / 2)
        wall = v[np.abs(d - r) < 2e-3]
        assert len(wall) > 8, f"no bore found at {h} in"
        assert abs(wall[:, 0].min()) < 1e-6 and abs(wall[:, 0].max() - R.PILOT_DEPTH * IN) < 1e-6, "bore depth"
    return tm, size


def preview(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    pts = poly_mm()
    ax.add_patch(plt.Polygon(pts, fc="#3a9a62", ec="#1d5b38"))
    for h in R.HOLES_Z:
        ax.add_patch(plt.Rectangle((0, h * IN - R.SC_PILOT * IN / 2), R.PILOT_DEPTH * IN, R.SC_PILOT * IN, fc="white", ec="#1d5b38"))
    ax.set_xlim(-8, R.D_R * IN + 8)
    ax.set_ylim(-8, R.PITCH_V * IN + 8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("One module, side view (plate lies flat on the bed)", fontsize=9)
    fig.savefig(path, dpi=110, bbox_inches="tight")


def main():
    m = build()
    tm, size = checks(m)
    tm.export(os.path.join(HERE, "rod_tube_rack_module.stl"))
    os.makedirs(os.path.join(HERE, "previews"), exist_ok=True)
    preview(os.path.join(HERE, "previews", "rod_tube_rack_module.png"))
    print(f"rod_tube_rack_module.stl  {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm  "
          f"({size[0] / IN:.2f} x {size[1] / IN:.3f} x {size[2] / IN:.3f} in), {len(tm.faces)} triangles, watertight, one body")
    print(f"volume {m.volume() / 1000:.1f} cm3 (drawing script: {R.MOD_VOL_IN3 * R.IN3_TO_CM3:.1f} cm3); "
          f"{R.MOD_G_SOLID:.0f} g solid PETG, about {R.MOD_G_INFILL:.0f} g at {R.WALLS} walls and {R.INFILL * 100:.0f}% infill")
    print(f"pilot bores: {', '.join(f'{h} in up' for h in R.HOLES_Z)}; 9/64 in x {R.PILOT_DEPTH} in deep, from the back face")


if __name__ == "__main__":
    main()
