#!/usr/bin/env python3
"""Measure and preview a Skadis round-shelf STL (binary STL, mm).

Requirements:  pip install numpy matplotlib
Usage:         python3 tools/skadis/stl_report.py public/static/skadis/round-shelf-105mm.stl
Prints the sizes the page's Numbers table quotes, and writes previews/<name>.png next to the STL.

These STLs are other people's models, so nothing here generates them: the script only reads them. Its assumptions
(round tray with its axis along Z, floor on Z=0, two L-hooks behind the tray along -X) hold for the Round Shelf files.
"""
import os
import struct
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

PETG_G_PER_CM3 = 1.27  # solid PETG, (est.)


def load(path):
    d = open(path, "rb").read()
    n = struct.unpack("<I", d[80:84])[0]
    assert len(d) == 84 + 50 * n, "not a binary STL"
    a = np.frombuffer(d[84:84 + n * 50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    return a["v"].reshape(-1, 3, 3).astype(float)


def report(t):
    v = t.reshape(-1, 3)
    lo, hi = v.min(0), v.max(0)
    out_d = hi[1] - lo[1]                       # tray outside diameter (hooks sit inside this Y range)
    zs, counts = np.unique(np.round(v[:, 2], 3), return_counts=True)
    floor_top = zs[(counts > 300) & (zs > 0.5)][0]  # lowest flat level above the bed with many vertices
    ring = v[np.isclose(v[:, 2], floor_top)]    # inner edge of the floor
    in_d = ring[:, 1].max() - ring[:, 1].min()
    cx = (ring[:, 0].max() + ring[:, 0].min()) / 2
    back_x = cx - out_d / 2                     # tray's back edge (where the hook arms leave it)
    hooks = v[v[:, 0] < back_x - 0.5]
    ys = np.sort(np.unique(np.round(hooks[:, 1], 2)))
    groups = np.split(ys, np.where(np.diff(ys) > 10)[0] + 1)
    vol = np.einsum("ij,ij->i", t[:, 0], np.cross(t[:, 1], t[:, 2])).sum() / 6 / 1000
    print(f"bbox {np.round(hi - lo, 2)} mm  triangles {len(t)}")
    print(f"outside diameter {out_d:.1f}  inside diameter at the floor {in_d:.1f}  wall {(out_d - in_d) / 2:.1f}  floor {floor_top:.1f}")
    print(f"front rim height {v[v[:, 0] > cx + out_d / 2 - 0.5][:, 2].max():.1f}  back height {hi[2]:.1f}")
    print(f"hooks stick out {back_x - lo[0]:.1f} behind the tray")
    for g in groups:
        sel = hooks[(hooks[:, 1] >= g[0] - .01) & (hooks[:, 1] <= g[-1] + .01)]
        print(f"hook y {g[0] - (lo[1] + hi[1]) / 2:+.2f}..{g[-1] - (lo[1] + hi[1]) / 2:+.2f} from centre  z {sel[:, 2].min():.1f}..{sel[:, 2].max():.1f}")
    print(f"solid volume {vol:.1f} cm3  = {vol * PETG_G_PER_CM3:.0f} g if solid PETG")
    return lo, hi


def preview(t, lo, hi, path, views=None):
    """Render the mesh from each (elevation, azimuth, title) view side by side; the plan view (elevation 90) is drawn flat."""
    views = views or [(28, -62, "three-quarter"), (90, -90, "plan")]
    fig = plt.figure(figsize=(4.5 * len(views), 3.6), dpi=110)
    for i, (el, az, title) in enumerate(views):
        ax = fig.add_subplot(1, len(views), i + 1, projection="3d")
        ax.add_collection3d(Poly3DCollection(t, facecolor="#c9b99a", edgecolor="#6b5f4a", linewidth=0.05))
        span = max(hi - lo)
        c = (hi + lo) / 2
        ax.set_xlim(c[0] - span / 2, c[0] + span / 2)
        ax.set_ylim(c[1] - span / 2, c[1] + span / 2)
        zmax = hi[2]
        ax.set_zlim(0, zmax)
        ax.set_box_aspect((span, span, zmax * (0.01 if el == 90 else 1.0)))
        ax.view_init(el, az)
        ax.set_axis_off()
        ax.set_title(title, fontsize=9)
    fig.patch.set_facecolor("white")
    fig.savefig(path, bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    p = sys.argv[1]
    tris = load(p)
    lo_, hi_ = report(tris)
    d = os.path.join(os.path.dirname(os.path.abspath(p)), "previews")
    os.makedirs(d, exist_ok=True)
    preview(tris, lo_, hi_, os.path.join(d, os.path.splitext(os.path.basename(p))[0] + ".png"))
