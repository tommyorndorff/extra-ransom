#!/usr/bin/env python3
"""Printable parts for the fly-reel gallery (reel-gallery.md): the fork that holds a reel's foot, and the label holder.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_reel_gallery_stls.py   (needs the repo layout)
Writes reel_gallery_fork.stl, reel_gallery_label.stl and previews/reel_gallery_{fork,label}.png. The STLs are in mm
because slicers read mm; every size the builder buys or drills is in inches and gauge numbers on the page.

FORK: a 1/4 in plate that lies on the back panel and two arms that stand out from it. The foot's two ends rest on
the arms, its stem passes down between them; a step behind and a lip in front make a 1 in pocket that keeps the foot
centred, and a lift of 1/4 in clears the lip. Two #6 pan-head counterbores take it to the back panel. Print 18
(12 now, 6 when you add the third row).
LABEL HOLDER: a 1/4 in plate with a shallow recess for a paper label and two #6 counterbores. Print 18.

Print orientation: the FORK on its back, plate flat on the bed, arms standing up (about 2.3 in tall), no supports; the
lip's inner face is a 3/16 in bridge. The LABEL HOLDER flat, recess up. ASA or PETG, 3 walls, 20% infill, 0.2 mm layers.
It imports the drawing script (so it needs the repo layout) and uses its constants.
"""
import os
import sys

import numpy as np
import trimesh
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import reel_gallery_drawings as R  # noqa: E402

IN = 25.4
BED_MM = 250.0
SEG = 64


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube(((x1 - x0) * IN, (y1 - y0) * IN, (z1 - z0) * IN)).translate((x0 * IN, y0 * IN, z0 * IN))


def cyl_z(x, y, d, z0, z1):
    return Manifold.cylinder((z1 - z0) * IN, d / 2 * IN, d / 2 * IN, SEG).translate((x * IN, y * IN, z0 * IN))


def fork():
    """x across (centre 0), y up (the arms' top is 0), z out from the back panel: the plate's back face is z = 0."""
    plate = box(-R.ARM_OUT, R.ARM_OUT, -R.PLATE_DROP, R.RIDGE, 0, R.PLATE_T)
    m = plate
    for x0, x1 in ((-R.ARM_OUT, -R.GAP / 2), (R.GAP / 2, R.ARM_OUT)):
        m = m + box(x0, x1, -R.ARM_T, 0, R.PLATE_T, R.ARM_ENDS)                  # the arm
        m = m + box(x0, x1, 0, R.RIDGE, R.PLATE_T, R.POCKET_Z0)                  # the step behind the pocket
        m = m + box(x0, x1, 0, R.RIDGE, R.POCKET_Z1, R.ARM_ENDS)                 # the lip
    for sx in (-R.SCREW_X, R.SCREW_X):
        m = m - cyl_z(sx, -R.SCREW_DROP, R.SHANK_CLR, -0.01, R.PLATE_T + 0.01)
        m = m - cyl_z(sx, -R.SCREW_DROP, R.CBORE_D, R.PLATE_T - R.CBORE_DEEP, R.PLATE_T + 0.01)
    return m


def label():
    """x across, y up; the plate lies flat, the recess in its front (z = top) face."""
    w, h, t = R.LABEL_W, R.LABEL_H, R.LABEL_PLATE_T
    m = box(-w / 2, w / 2, -h / 2, h / 2, 0, t)
    rw, rh, rd = R.LABEL_RECESS
    m = m - box(-rw / 2, rw / 2, -rh / 2, rh / 2, t - rd, t + 0.01)
    for sx in (-(w / 2 - 0.2), (w / 2 - 0.2)):
        m = m - cyl_z(sx, 0, R.SHANK_CLR, -0.01, t + 0.01)
        m = m - cyl_z(sx, 0, R.CBORE_D, t - R.CBORE_DEEP, t + 0.01)
    return m


def to_mesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)


def check_fork(m):
    tm = to_mesh(m)
    assert tm.is_watertight and len(m.decompose()) == 1, "fork is not one watertight body"
    size = tm.bounds[1] - tm.bounds[0]
    assert abs(size[0] - 2 * R.ARM_OUT * IN) < 1e-3 and abs(size[2] - R.ARM_ENDS * IN) < 1e-3
    assert abs(size[1] - (R.PLATE_DROP + R.RIDGE) * IN) < 1e-3
    assert max(size) <= BED_MM
    # the pocket: arm top y = 0 between the step and the lip, so the foot sits on the arms at the same level
    plate = (2 * R.ARM_OUT) * (R.PLATE_DROP + R.RIDGE) * R.PLATE_T
    arms = 2 * R.ARM_W * (R.ARM_T * (R.ARM_ENDS - R.PLATE_T) + R.RIDGE * (R.POCKET_Z0 - R.PLATE_T) + R.RIDGE * (R.ARM_ENDS - R.POCKET_Z1))
    holes = 2 * (np.pi * (R.SHANK_CLR / 2) ** 2 * (R.PLATE_T - R.CBORE_DEEP) + np.pi * (R.CBORE_D / 2) ** 2 * R.CBORE_DEEP)
    want = (plate + arms - holes) * IN ** 3
    assert abs(m.volume() - want) / want < 5e-3, (m.volume(), want)
    # the bridge over the pocket's open top is nothing (the pocket is open above); the lip's inner face overhangs by RIDGE
    assert R.RIDGE * IN <= 6.0, "lip bridge over 6 mm"
    return tm, size


def check_label(m):
    tm = to_mesh(m)
    assert tm.is_watertight and len(m.decompose()) == 1
    size = tm.bounds[1] - tm.bounds[0]
    assert abs(size[0] - R.LABEL_W * IN) < 1e-3 and abs(size[2] - R.LABEL_PLATE_T * IN) < 1e-3
    assert (R.LABEL_PLATE_T - R.LABEL_RECESS[2]) * IN >= 3.0, "recess leaves under 3 mm"
    return tm, size


def preview(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon, Rectangle
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
    ax = axs[0]
    ax.add_patch(Rectangle((-R.ARM_OUT, -R.PLATE_DROP), 2 * R.ARM_OUT, R.PLATE_DROP + R.RIDGE, fc="#9ad6b9", ec="#14543a"))
    for x0, x1 in ((-R.ARM_OUT, -R.GAP / 2), (R.GAP / 2, R.ARM_OUT)):
        ax.add_patch(Rectangle((x0, -R.ARM_T), x1 - x0, R.ARM_T, fc="#2e9e6b", ec="#14543a"))
    for sx in (-R.SCREW_X, R.SCREW_X):
        ax.add_patch(Circle((sx, -R.SCREW_DROP), R.CBORE_D / 2, fc="white", ec="#14543a"))
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.5, 0.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Fork, seen from the front", fontsize=9)
    ax = axs[1]
    pts = [(R.PLATE_T, -R.ARM_T), (R.ARM_ENDS, -R.ARM_T), (R.ARM_ENDS, R.RIDGE), (R.POCKET_Z1, R.RIDGE), (R.POCKET_Z1, 0),
           (R.POCKET_Z0, 0), (R.POCKET_Z0, R.RIDGE), (R.PLATE_T, R.RIDGE)]
    ax.add_patch(Polygon(pts, fc="#2e9e6b", ec="#14543a"))
    ax.add_patch(Rectangle((0, -R.PLATE_DROP), R.PLATE_T, R.PLATE_DROP + R.RIDGE, fc="#2e9e6b", ec="#14543a"))
    ax.set_xlim(-0.2, 2.6)
    ax.set_ylim(-1.5, 0.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("From the side (back panel at the left)", fontsize=9)
    fig.savefig(path, dpi=110, bbox_inches="tight")


def main():
    f, lb = fork(), label()
    tf, sf = check_fork(f)
    tl, sl = check_label(lb)
    tf.export(os.path.join(HERE, "reel_gallery_fork.stl"))
    tl.export(os.path.join(HERE, "reel_gallery_label.stl"))
    os.makedirs(os.path.join(HERE, "previews"), exist_ok=True)
    preview(os.path.join(HERE, "previews", "reel_gallery_fork.png"))
    for name, size, m, tm in (("reel_gallery_fork", sf, f, tf), ("reel_gallery_label", sl, lb, tl)):
        g = m.volume() / 1000 * 1.27
        print(f"{name}.stl  {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm ({size[0] / IN:.2f} x {size[1] / IN:.2f} x {size[2] / IN:.2f} in), "
              f"{len(tm.faces)} triangles, watertight, {m.volume() / 1000:.1f} cm3 = {g:.0f} g solid PETG (about {g * 0.55:.0f} g at 3 walls, 20% infill)")


if __name__ == "__main__":
    main()
