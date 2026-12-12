#!/usr/bin/env python3
"""
Parametric STL generator for the corner cups of the Corsi-Rosenthal air-cleaner box
(four 20x20x1 furnace filters in a pinwheel, fan on top). All dimensions in mm.

One part, cr_box_corner.stl, printed EIGHT times (four at the bottom, four at the top).
It is a flat floor with an L-shaped slot that holds the end of one filter and the side of
its neighbour, and a square socket at the inside corner for a plywood post.

Why one part serves all eight: the pinwheel looks the same from all four corners (turn the
cup 90 degrees), and the cup's plan is symmetric about the diagonal, so turning it over for
the top gives the mirror image of the same plan, which is the same plan. The script asserts
the symmetry.

Print as exported: floor on the bed, slot opening up. No overhangs, no supports.

The numbers are shared with tools/woodworking/cr_box_drawings.py (inches); this script
imports them, so it needs the repo layout.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_cr_box_stls.py
"""
import math
import os
import sys
import numpy as np
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import cr_box_drawings as C   # noqa: E402  (inches)

PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
IN = 25.4
mm = lambda v: v * IN


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def part_corner():
    t, clr, w = mm(C.FILT_T), mm(C.CLR), mm(C.WALL)
    arm, fl, h = mm(C.ARM), mm(C.FLOOR), mm(C.FLOOR + C.CUP_D)
    sock = mm(C.SOCKET)
    sx = t + clr + w                       # socket starts behind the two inner walls
    ox = clr + w                           # outer wall thickness out to the filter's corner
    # footprint (filter-corner coordinates): two arms plus the socket block
    body = (box(-ox, arm, -ox, t + clr + w, 0, h)
            + box(-ox, t + clr + w, -ox, arm, 0, h)
            + box(t + clr, sx + sock + w, t + clr, sx + sock + w, 0, h))
    slot = (box(-clr, arm + 1, -clr, t + clr, fl, h + 1)
            + box(-clr, t + clr, -clr, arm + 1, fl, h + 1))
    hole = box(sx, sx + sock, sx, sx + sock, -1, h + 1)
    body = body - slot - hole
    return body.translate((ox, ox, 0))     # origin at the cup's outer corner


def to_trimesh(man):
    import trimesh
    m = man.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(m.vert_properties, dtype=np.float64),
                           faces=np.asarray(m.tri_verts, dtype=np.int64), process=True)


def render_preview(tm, name, size=700, elev=38, azim=225):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    e, a = math.radians(elev), math.radians(azim)
    d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    right = np.cross([0, 0, 1], d); right /= np.linalg.norm(right)
    up = np.cross(d, right)
    P = tm.vertices - tm.bounds.mean(axis=0)
    sx, sy, depth = P @ right, P @ up, P @ d
    sc = (size * 0.9) / max(np.ptp(sx), np.ptp(sy))
    px, py = size / 2 + sx * sc, size / 2 - sy * sc
    light = np.array([-0.3, 0.55, 0.8]); light /= np.linalg.norm(light)
    img = np.ones((size, size, 4)); img[..., 3] = 0
    zb = np.full((size, size), -1e18)
    for f, n in zip(tm.faces, tm.face_normals):
        if n @ d <= 0:
            continue
        x, y, z = px[f], py[f], depth[f]
        x0, x1 = int(max(0, x.min())), int(min(size - 1, x.max() + 1))
        y0, y1 = int(max(0, y.min())), int(min(size - 1, y.max() + 1))
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-9:
            continue
        w0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        w1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        w2 = 1 - w0 - w1
        m = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
        zz = w0 * z[0] + w1 * z[1] + w2 * z[2]
        sl = (slice(y0, y1 + 1), slice(x0, x1 + 1))
        upd = m & (zz > zb[sl])
        lum = max(0.0, n @ light) * 0.7 + 0.3
        zb[sl][upd] = zz[upd]
        img[sl][upd] = (lum * 0.62, lum * 0.47, lum * 0.30, 1.0)
    plt.imsave(os.path.join(PREVIEW_DIR, f"{name}.png"), img)


def main():
    tm = to_trimesh(part_corner())
    tm.apply_translation(-tm.bounds[0])
    ok = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
    # symmetric about the diagonal (swap x and y): the same solid
    sw = tm.copy()
    sw.vertices = sw.vertices[:, [1, 0, 2]]
    sw.invert()
    sym = abs(sw.volume - tm.volume) < 1e-6 and np.allclose(sw.bounds, tm.bounds)
    ok &= bool(sym)
    dims = " x ".join(f"{d:.1f}" for d in tm.bounds[1])
    cm3 = tm.volume / 1000
    print(f"cr_box_corner: qty 8, {len(tm.faces)} tris, {cm3:.1f} cm3, {dims} mm, "
          f"watertight {'yes' if tm.is_watertight else 'NO <-- BAD'}, diagonal-symmetric {'yes' if sym else 'NO <-- BAD'}")
    print(f"8 cups: {8 * cm3:.0f} cm3 = about {8 * cm3 * 1.27:.0f} g PETG, {8 * cm3 * 1.07:.0f} g ASA (solid; less with sparse infill)")
    tm.export(os.path.join(HERE, "cr_box_corner.stl"))
    render_preview(tm, "cr_box_corner")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
