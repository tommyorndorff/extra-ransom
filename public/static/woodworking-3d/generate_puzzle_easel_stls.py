#!/usr/bin/env python3
"""
Parametric STL generator for the puzzle easel's pivot knuckle (all dimensions in mm).

Two parts:
  puzzle_easel_cheek.stl          print FOUR (two per prop arm). Flat on top, a full round about
                                  the pivot pin below, a 1/4 in pin hole through it, and a flat tail
                                  toward the board's low edge with two teardrop #6 clearance holes.
  puzzle_easel_pivot_spacer.stl   print ONE (reuse it for the second arm). The setting jig: the
                                  same round end as the cheek (no tail), as thick as the arm's tongue plus
                                  its clearance. Slide it onto the waxed pin between two cheeks
                                  so the cheeks are the right distance apart and their holes line
                                  up while the epoxy cures. It is not part of the finished easel.

Print as exported: large face on the bed, pin hole vertical. No overhangs, no supports. The
cheek carries the arm's push in the plane of its layers, which is the strong direction.

The numbers come from tools/woodworking/puzzle_easel_drawings.py (inches); this script imports
them, so it needs the repo layout. Change the pivot there, re-run both scripts.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_puzzle_easel_stls.py
"""
import math
import os
import sys
import numpy as np
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import puzzle_easel_drawings as P   # noqa: E402  (inches)

PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
IN = 25.4
mm = lambda v: v * IN

PIN_CLEAR = 0.25                    # mm of clearance on the pin hole (epoxy and wax need room)
SEGMENTS = 96


def profile(tail=True):
    """Outline in the print plane: x along the board, y down from the underside (y = 0 is the flat
    top that is glued on). Rectangle down to the pin centre plus a full round about it; the cheek
    also has a flat tail running toward the board's low edge (the spacer does not)."""
    r = mm(P.CHEEK_R)
    pin_y = mm(P.PIN_D)
    back = mm(P.CHEEK_BACK) if tail else r
    rect = CrossSection.square((r + back, pin_y)).translate((-back, 0))
    rnd = CrossSection.circle(r, SEGMENTS).translate((0, pin_y))
    hole = CrossSection.circle(mm(2 * P.PIN_R) / 2 + PIN_CLEAR / 2, SEGMENTS).translate((0, pin_y))
    return (rect + rnd) - hole


def screw_holes(t):
    """Two #6 clearance holes through the tail, from the glued face to the open edge. They run
    sideways in the print, so each is a teardrop (point up) that prints without supports."""
    r = mm(P.SCREW_CLEAR) / 2
    pin_y = mm(P.PIN_D)
    k = r * math.sqrt(0.5)
    drop = CrossSection.circle(r, 48) + CrossSection([[(-k, k), (k, k), (0, r * math.sqrt(2))]])
    cut = None
    for a in P.SCREW_AT:
        m = Manifold.extrude(drop.translate((-mm(a), t / 2)), pin_y + 2).rotate((90, 0, 0)).translate((0, pin_y + 1, 0))
        cut = m if cut is None else cut + m
    return cut


def extrude(cs, t):
    return cs.extrude(t)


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
    Pt = tm.vertices - tm.bounds.mean(axis=0)
    sx, sy, depth = Pt @ right, Pt @ up, Pt @ d
    sc = (size * 0.8) / max(np.ptp(sx), np.ptp(sy))
    cx, cy = (sx.min() + sx.max()) / 2, (sy.min() + sy.max()) / 2
    px, py = size / 2 + (sx - cx) * sc, size / 2 - (sy - cy) * sc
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


def make(name, thickness, qty, note, tail=True):
    body = extrude(profile(tail), thickness)
    if tail:
        body = body - screw_holes(thickness)
    tm = to_trimesh(body)
    tm.apply_translation(-tm.bounds[0])
    ok = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
    dims = " x ".join(f"{d:.2f}" for d in tm.bounds[1])
    cm3 = tm.volume / 1000
    print(f"{name}: qty {qty}, {len(tm.faces)} tris, {cm3:.2f} cm3, {dims} mm, "
          f"watertight {'yes' if tm.is_watertight else 'NO <-- BAD'}; {qty} = about "
          f"{qty * cm3 * 1.27:.0f} g PETG solid. {note}")
    tm.export(os.path.join(HERE, f"{name}.stl"))
    render_preview(tm, name)
    return bool(ok), tm


def main():
    ok = True
    # geometry the finished knuckle depends on
    cheek_t, gap_t = mm(P.CHEEK_T), mm(P.TONGUE_T + 2 * P.TONGUE_FIT)
    assert abs(2 * P.CHEEK_T + P.TONGUE_T + 2 * P.TONGUE_FIT - P.BLOCK_W) < 1e-9, "block width drifted"
    hole_r = mm(2 * P.PIN_R) / 2 + PIN_CLEAR / 2
    wall = mm(P.PIN_D) - hole_r
    assert wall >= 4.0, f"only {wall:.1f} mm of plastic above the pin hole"
    sw = (cheek_t - mm(P.SCREW_CLEAR)) / 2
    assert sw >= 2.4, f"only {sw:.1f} mm of plastic beside a screw hole"
    ok1, cheek = make("puzzle_easel_cheek", cheek_t, 4, f"{wall:.1f} mm of plastic above and around the pin hole, {sw:.1f} mm beside each screw hole.")
    ok2, spacer = make("puzzle_easel_pivot_spacer", gap_t, 1, "Setting jig, not part of the easel.", tail=False)
    ok &= ok1 and ok2
    print(f"gap between cheeks {gap_t:.2f} mm = tongue {mm(P.TONGUE_T):.2f} + 2 x {mm(P.TONGUE_FIT):.2f} mm; "
          f"pin {mm(2 * P.PIN_R):.2f} mm in a {2 * hole_r:.2f} mm hole")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
