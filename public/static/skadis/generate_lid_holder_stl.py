#!/usr/bin/env python3
"""Skadis holder for mason-jar lids (skadis-organizers.md): a cradle that holds lids on edge, faces parallel to the board.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_lid_holder_stl.py   (needs the repo layout: it borrows the preview code from tools/skadis)
Writes mason_lid_holder.stl (mm, because slicers read mm) and previews/mason_lid_holder.png, and prints the numbers
the page quotes. Edit the constants and re-run.

SHAPE: X runs out from the board, Y across, Z up, as in the Round Shelf STL. A back plate (4 mm) carries two L-hooks
behind it; a cradle whose inside is a circle of the lid's radius plus clearance (cut off at WALL_TOP) holds the lids; a
front lip (4 mm, lower than the walls) stops the stack sliding out. The underside is cut flat so it prints on the bed.
HOOKS are copied from the Round Shelf STL (measured, not tested): 4.5 wide, 10 long behind the plate, the last 5 mm the
tab that drops 12 mm below the arm top (arm 5 thick); two hooks 20.5 apart sideways and 20 up, as the 105 mm shelf has.
Print as modelled: floor on the bed, opening up, tree supports under the hooks, PETG, 0.2 mm, 3 walls.
"""
import os
import sys

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "skadis"))
import stl_report  # noqa: E402

IN = 25.4
SEG = 128

# ---- inputs (inches unless said) ----
LID_D = 3.50          # lid (or band) diameter to hold: the page says to measure yours
SIDE_CLR = 0.10       # clearance each side of the lid
DEPTH = 1.25          # inside length front to back: the stack's depth
WALL_TOP = 1.25       # height of the side walls above the bed
LIP_H = 0.875         # height of the front lip
BACK_H = 1.75         # height of the back plate (carries the hooks)
# ---- printed thicknesses, mm ----
WALL = 4.0
FLOOR = 3.0           # floor under the lowest point of the lids
BACK = 4.0
FRONT = 4.0
# ---- hooks, mm, from the Round Shelf STL ----
HOOK_W = 4.5
HOOK_LEN = 10.0
HOOK_TAB = 5.0
HOOK_ARM = 5.0
HOOK_DROP = 12.0       # arm top down to the tab's tip
HOOK_DY = 10.25        # hooks sit +-this from the centreline
HOOK_DZ = 20.0         # upper hook is this much higher
HOOK_Z0 = 0.0          # lower hook's tip height
TIP_CHAMFER = 2.0


def cyl_x(r, x0, x1, zc):
    c = Manifold.cylinder(x1 - x0, r, r, SEG).rotate((0, 90, 0))
    return c.translate((x0, 0, zc))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def hook(yc, z0):
    zt = z0 + HOOK_DROP
    pts = [(1.0, zt), (-HOOK_LEN, zt), (-HOOK_LEN, z0 + TIP_CHAMFER), (-HOOK_LEN + TIP_CHAMFER, z0),
           (-HOOK_LEN + HOOK_TAB, z0), (-HOOK_LEN + HOOK_TAB, zt - HOOK_ARM), (1.0, zt - HOOK_ARM)]
    prof = CrossSection([np.array(pts, dtype=float)]).extrude(HOOK_W).rotate((90, 0, 0))
    return prof.translate((0, yc + HOOK_W / 2, 0))


def build():
    r_lid = LID_D * IN / 2
    r_in = r_lid + SIDE_CLR * IN
    r_out = r_in + WALL
    zc = FLOOR + r_in
    depth, wall_top, lip_h, back_h = DEPTH * IN, WALL_TOP * IN, LIP_H * IN, BACK_H * IN
    x_front = BACK + depth
    x_end = x_front + FRONT
    wide = 2 * r_out + 2
    ring = cyl_x(r_out, 0, x_end, zc)
    # back plate, cradle walls, front lip: the outer circle cut at three heights
    back = (ring ^ box(0, BACK, -wide, wide, 0, back_h))
    walls = (ring ^ box(BACK, x_front, -wide, wide, 0, wall_top)) - cyl_x(r_in, BACK - 1, x_front + 1, zc)
    front = (ring ^ box(x_front, x_end, -wide, wide, 0, lip_h))
    body = back + walls + front
    h1, h2 = hook(-HOOK_DY, HOOK_Z0), hook(HOOK_DY, HOOK_Z0 + HOOK_DZ)
    body = body + h1 + h2
    nums = dict(r_lid=r_lid, r_in=r_in, r_out=r_out, zc=zc, x_end=x_end, wall_top=wall_top, lip_h=lip_h, back_h=back_h)
    return body, nums


def check(body, n):
    mesh_data = body.to_mesh()
    m = trimesh.Trimesh(np.asarray(mesh_data.vert_properties)[:, :3], np.asarray(mesh_data.tri_verts))
    assert m.is_watertight and m.is_winding_consistent, "not watertight"
    assert len(m.split(only_watertight=False)) == 1, "more than one body"
    zc, r_in, r_lid = n["zc"], n["r_in"], n["r_lid"]
    # lids stand on the cradle's lowest point; their centre must be above the wall top so they lift straight out
    lid_c = FLOOR + r_lid
    assert lid_c > n["wall_top"], "wall top reaches the lid's widest point: the lid would be trapped"
    # the opening at the wall top must pass the lid's width at that height
    opening = 2 * np.sqrt(r_in ** 2 - (zc - n["wall_top"]) ** 2)
    lid_w = 2 * np.sqrt(r_lid ** 2 - (lid_c - n["wall_top"]) ** 2)
    assert opening > lid_w, "opening too narrow"
    assert n["lip_h"] < n["wall_top"] < n["back_h"], "heights out of order"
    hook_top = HOOK_Z0 + HOOK_DZ + HOOK_DROP
    assert n["back_h"] >= hook_top + 8, "back plate too short for the upper hook"
    assert zc - n["r_out"] < 0, "no flat underside: the cradle would not sit on the bed"
    flat = 2 * np.sqrt(n["r_out"] ** 2 - (zc) ** 2)
    return m, opening, lid_w, flat


def main():
    body, n = build()
    m, opening, lid_w, flat = check(body, n)
    out = os.path.join(HERE, "mason_lid_holder.stl")
    m.export(out)
    lo, hi = m.bounds
    print(f"bbox {np.round(hi - lo, 1)} mm  = {np.round((hi - lo) / IN, 2)} in")
    print(f"lid {2 * n['r_lid']:.1f} mm, cradle inside {2 * n['r_in']:.1f}, outside {2 * n['r_out']:.1f}")
    print(f"opening at wall top {opening:.1f}, lid there {lid_w:.1f}; flat underside {flat:.1f} wide")
    print(f"heights: lip {n['lip_h']:.1f}, walls {n['wall_top']:.1f}, back {n['back_h']:.1f}; lid stands {2 * n['r_lid'] - (n['wall_top'] - FLOOR):.1f} above the walls")
    print(f"volume {m.volume / 1000:.1f} cm3 = {m.volume / 1000 * stl_report.PETG_G_PER_CM3:.0f} g if solid PETG")
    tris = stl_report.load(out)
    pdir = os.path.join(HERE, "previews")
    os.makedirs(pdir, exist_ok=True)
    stl_report.preview(tris, tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0), os.path.join(pdir, "mason_lid_holder.png"))


if __name__ == "__main__":
    main()
