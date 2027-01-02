#!/usr/bin/env python3
"""Wall hanger for the cork gluing jig: the jig hangs upright, its printed
1/4-20 knob seated on a slotted arm. Two #8 screws into the wall.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_cork_jig_hanger_stl.py   (needs the repo layout)
Units: mm. Model axes: x across, y out from the wall, z up (arm top at z = 0).
"""
import os
import sys

from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import cork_grip_drawings as G                                   # noqa: E402
import generate_rod_tools_stls as R                              # noqa: E402

IN = 25.4
SEG = 128
KNOB_D, KNOB_T = 40.0, 15.0        # part_cork_press_knob()
PLATEN_R = G.PLATEN_D * IN / 2
ROD = G.ROD_D * IN

W = 60.0                           # overall width
PLATE_T, PLATE_H = 8.0, 72.0       # against the wall
ARM_T = 8.0
AXIS = 35.0                        # wall to rod axis
SEAT_D, SEAT_DEEP = KNOB_D + 1.0, 2.0
REACH = AXIS + SEAT_D / 2 + 3.5    # wall to arm front
SLOT = ROD + 0.8
GUSSET_T, GUSSET_H = 5.0, 55.0
SCREW_D = 4.4                      # #8 clearance
CB_D, CB_DEEP = 10.0, 2.0          # pan or round head
SCREW_Z = (-22.0, -58.0)           # below the arm top


def cyl_y(x, z, d, y0, y1):
    return R.cyl_z(y1 - y0, d, SEG).rotate((-90, 0, 0)).translate((x, y0, z))


def hanger():
    m = R.box(-W / 2, W / 2, 0, PLATE_T, -PLATE_H, 0)
    m += R.box(-W / 2, W / 2, 0, REACH, -ARM_T, 0)
    # side gussets, drawn in (y, z) and extruded across x
    tri = CrossSection([[(PLATE_T - 0.1, -GUSSET_H), (REACH - 4, -ARM_T + 0.1),
                         (PLATE_T - 0.1, -ARM_T + 0.1)]])
    g = tri.extrude(GUSSET_T).rotate((90, 0, 90))
    for x in (-W / 2, W / 2 - GUSSET_T):
        m += g.translate((x, 0, 0))
    # knob seat and rod slot, open to the front
    m -= R.cyl_z(SEAT_DEEP + 1, SEAT_D, SEG).translate((0, AXIS, -SEAT_DEEP))
    m -= R.cyl_z(ARM_T + 2, SLOT, SEG).translate((0, AXIS, -ARM_T - 1))
    m -= R.box(-SLOT / 2, SLOT / 2, AXIS, REACH + 1, -ARM_T - 1, 1)
    for z in SCREW_Z:
        m -= cyl_y(0, z, SCREW_D, -1, PLATE_T + 1)
        m -= cyl_y(0, z, CB_D, PLATE_T - CB_DEEP, PLATE_T + 1)
    return m


def check():
    assert AXIS - PLATE_T >= PLATEN_R + 3, "platen hits the back plate"
    assert W / 2 - GUSSET_T >= PLATEN_R + 2, "platen hits a gusset"
    assert AXIS - SEAT_D / 2 > PLATE_T, "knob seat cuts the back plate"
    assert SEAT_D / 2 < W / 2
    for z in SCREW_Z:
        assert -PLATE_H + CB_D / 2 + 3 <= z <= -ARM_T - CB_D / 2 - 3
    # bare rod needed under the knob, and what the jig leaves spare
    bare = (ARM_T - SEAT_DEEP) / IN
    for name, length, rod in (("7 in grip, 12 in rod", 7.0, G.ROD_L),
                              ("spey fore, 15 in rod", G.SPEY_SHAPES["spey-fore"]["length"], G.SPEY_ROD_L)):
        stack = G.rod_needed(length) - 1.0 + G.NUT_T
        spare = rod - stack - KNOB_T / IN
        print(f"{name}: {spare:.2f} in bare under the hanging knob, needs {bare:.2f}")
        assert spare >= bare, name


def preview(tm, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import numpy as np
    fig = plt.figure(figsize=(5, 5))
    ax = fig.add_subplot(projection="3d")
    shade = 0.35 + 0.65 * np.clip(tm.face_normals @ np.array([0.4, 0.5, 0.77]), 0, 1)
    ax.add_collection3d(Poly3DCollection(tm.triangles, facecolors=[(0.85 * s, 0.6 * s, 0.35 * s) for s in shade],
                                         linewidths=0))
    lo, hi = tm.bounds
    ax.set_xlim(lo[0], hi[0]), ax.set_ylim(lo[1], hi[1]), ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(hi - lo)
    ax.view_init(elev=28, azim=50)
    ax.set_axis_off()
    fig.savefig(path, dpi=130, bbox_inches="tight")


def main():
    import trimesh
    check()
    m = hanger()
    assert len(m.decompose()) == 1
    # print on its back: wall face on the bed, arm and gussets upward
    p = m.rotate((90, 0, 0))
    lo = p.bounding_box()[:3]
    p = p.translate((-lo[0], -lo[1], -lo[2]))
    mesh = p.to_mesh()
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
    assert tm.is_watertight
    tm.export(os.path.join(HERE, "cork_jig_hanger.stl"))
    use = m.to_mesh()
    preview(trimesh.Trimesh(vertices=use.vert_properties[:, :3], faces=use.tri_verts),
            os.path.join(HERE, "previews", "cork_jig_hanger.png"))
    size = tm.bounds[1] - tm.bounds[0]
    print(f"cork_jig_hanger {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm")


if __name__ == "__main__":
    main()
