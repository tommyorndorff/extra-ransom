#!/usr/bin/env python3
"""Printable module for the garage rod-tube wall rack (rod-tube-wall-rack.md).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_rod_tube_rack_module_stl.py   (needs the repo layout)
Writes rod_tube_rack_module.stl and previews/rod_tube_rack_module.png. The STL is in mm (that is what slicers
read); every dimension the builder must buy or drill is in inches and gauge numbers on the page.

What it is: a comb tooth. A back strip (5/8 in thick along the wall, 1 in deep, one pitch tall) and one sloped
finger, which is the floor of one slot and the ceiling of the slot below it. Twelve identical modules make two
rails of six. The strip has two counterbored holes in the slot's END WALL, running along the slot's axis (12 degrees
below horizontal, square to the wall) through to the back face: you drive #8 x 1-1/2 pan-head wood screws from inside
the slot, into the plywood backer, so a module can be added or removed with the backer on the wall. The two
counterbores are different depths so one screw length serves both holes. Modules just butt: no alignment bosses.

Print it with the plate FLAT on the bed (the modelled orientation: X is the depth, Y the height, Z the 5/8 in
thickness), no supports, ASA or PETG, 6 walls, 40% infill, 0.2 mm layers. The layers then run along the finger,
which is the strong direction for the bending it sees, and the screw holes lie in the layer plane too, so the head
bears on the plastic along its layers.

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


def hole_cutters():
    """Counterbore then through hole, for each screw, as manifolds in the module's mm frame (X depth, Y height, Z up)."""
    t = R.T_MOD * IN
    ang = math.degrees(math.atan2(R.AXIS[1], R.AXIS[0]))               # the axis points toward the wall, 12 deg below -X
    cutters = []
    for h in R.HOLES:
        ex, ez = h["E"][0] * IN, h["E"][1] * IN

        def along(radius_in, u0_in, u1_in):
            length = (u1_in - u0_in) * IN
            c = Manifold.cylinder(length, radius_in * IN, radius_in * IN, SEG).rotate((0, 90, 0)).rotate((0, 0, ang))
            return c.translate((ex + R.AXIS[0] * u0_in * IN, ez + R.AXIS[1] * u0_in * IN, t / 2))

        # the counterbore starts half an inch out in the slot (air), the through hole runs past the back face (air)
        cutters.append((along(R.CB_D / 2, -0.5, h["recess"]), along(R.HOLE_D / 2, h["recess"] - 0.02, h["t_w"] + 0.4)))
    return cutters


def build():
    t = R.T_MOD * IN
    body = CrossSection([poly_mm()]).extrude(t)                 # X depth, Y height, Z thickness up from the bed
    for cb, th in hole_cutters():
        body = body - cb - th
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
    top = [p for p in poly if abs(p[1] - R.PITCH_V * IN) < 1e-6]
    bot = [p for p in poly if abs(p[1]) < 1e-6]
    assert abs(max(p[0] for p in top) - max(p[0] for p in bot)) < 1e-6, "strip top and bottom widths differ"
    # finger thickness square to the floor: front-top corner to the ceiling line through the strip's bottom corner
    (x1, y1), (x2, y2), (x3, y3) = poly[1], poly[2], poly[3]
    dist = abs((x2 - x1) * (y1 - y3) - (x1 - x3) * (y2 - y1)) / math.hypot(x2 - x1, y2 - y1)
    assert abs(dist - R.WEB * IN) < 1e-6, (dist / IN, R.WEB)
    # volume = outline area x thickness, less the two stepped bores (each cut square to its own end faces)
    bore = sum(math.pi * (R.CB_D * IN / 2) ** 2 * h["recess"] * IN + math.pi * (R.HOLE_D * IN / 2) ** 2 * R.T_FLOOR * IN
               for h in R.HOLES)
    want = R.MOD_AREA * IN * IN * t - bore
    assert abs(m.volume() - want) / want < 8e-3, (m.volume(), want)
    # each bore: on the axis, counterbore from the end wall, floor at the stated recess, through hole out of the back face
    v = tm.vertices
    ax = np.array([R.AXIS[0], R.AXIS[1], 0.0])
    for h in R.HOLES:
        o = np.array([h["E"][0] * IN, h["E"][1] * IN, t / 2])
        rel = v - o
        u = rel @ ax
        perp = np.linalg.norm(rel - np.outer(u, ax), axis=1)
        cb = u[np.abs(perp - R.CB_D * IN / 2) < 2e-3]
        th = u[np.abs(perp - R.HOLE_D * IN / 2) < 2e-3]
        assert len(cb) > 8 and len(th) > 8, "bore not found"
        assert abs(cb.min()) < 1e-3, "counterbore does not start at the end wall"
        assert abs(cb.max() - h["recess"] * IN) < 1e-3, "counterbore floor depth"
        assert abs(th.min() - h["recess"] * IN) < 1e-3, "through hole does not start at the counterbore floor"
        assert abs(th.max() - h["t_w"] * IN) < 0.6, "through hole does not leave through the back face"
        # the hole leaves the back face where the script says
        back = v[(np.abs(v[:, 0]) < 1e-6) & (np.abs(np.hypot(v[:, 1] - h["exit_z"] * IN, v[:, 2] - t / 2) - R.HOLE_D * IN / 2) < 1.5)]
        assert len(back) > 4, "no bore edge found on the back face"
    # no thin wall left beside a counterbore (the strip is 5/8 wide, the counterbore 3/8)
    assert (t - R.CB_D * IN) / 2 >= 0.1 * IN - 1e-6
    return tm, size


def preview(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.add_patch(plt.Polygon(poly_mm(), fc="#3a9a62", ec="#1d5b38"))
    n = R.ALONG_WALL
    for h in R.HOLES:
        ex, ez = h["E"][0] * IN, h["E"][1] * IN

        def pt(u, w):
            return (ex + R.AXIS[0] * u * IN + n[0] * w * IN, ez + R.AXIS[1] * u * IN + n[1] * w * IN)

        ax.add_patch(plt.Polygon([pt(0, -R.CB_D / 2), pt(h["recess"], -R.CB_D / 2), pt(h["recess"], R.CB_D / 2), pt(0, R.CB_D / 2)], fc="white", ec="#1d5b38"))
        ax.add_patch(plt.Polygon([pt(h["recess"], -R.HOLE_D / 2), pt(h["t_w"], -R.HOLE_D / 2), pt(h["t_w"], R.HOLE_D / 2), pt(h["recess"], R.HOLE_D / 2)], fc="white", ec="#1d5b38"))
    ax.set_xlim(-8, R.D_R * IN + 8)
    ax.set_ylim(-8, R.PITCH_V * IN + 8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("One module, side view (plate lies flat on the bed); screws go in along the slot axis", fontsize=9)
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
    for i, h in enumerate(R.HOLES, 1):
        print(f"hole {i}: {R.CB_D * 64:.0f}/64 in counterbore {h['recess']:.3f} in deep, then {R.HOLE_D * 64:.0f}/64 in through; "
              f"on the end wall {h['s']:.3f} in from the floor; leaves the back face {h['exit_z']:.3f} in up the band")

if __name__ == "__main__":
    main()
