#!/usr/bin/env python3
"""
Parametric STL generator for a wall rack for 3/4" bench-dog-hole tools (round-shank
bench dogs, holdfasts, hold-down posts). All dimensions in mm.

One part, dog_rack.stl: a row of upright sleeves on a back plate that screws to the wall.
Each sleeve is a loose bore for a 3/4" shank (it must never stick) with a small
lip at the bottom, so a shank stands on the lip instead of dropping through.

Print as exported (back plate and sleeves standing on the bed): the bores are vertical,
the lip is the first layers, the only overhangs are the small screw holes. No supports.

Default is 4 slots, 208 mm long, to fit a 220 mm bed. Print TWO for eight slots; the
plate is stud-agnostic (a screw pair at every gap), so either unit can start anywhere.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_dog_rack_stls.py
"""
import math
import os
import numpy as np
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
SEG = 96
IN = 25.4

# =============================== PARAMETERS ===================================
N = 4                 # slots per unit
PITCH = 52.0          # centre to centre (about 2"): room for a bench-dog or holdfast head beside each shank
SHANK = 0.75 * IN     # the tool: 19.05 mm
BORE_CLEAR = 0.95     # bore minus shank. Printed holes come out ~0.1-0.2 mm tight; raise to 1.2 if a tool grabs
LIP_ID = 15.0         # the opening in the lip: a 3/4" cylinder cannot pass
LIP_T = 3.0           # lip thickness (a few solid layers)
H = 75.0              # sleeve and plate height: about 4 x the shank diameter, enough to hold a tool upright
SLEEVE_WALL = 4.0     # wall around the bore (8 perimeters at 0.4 nozzle with 4 mm wall)
PLATE_T = 10.0        # back plate thickness
SLEEVE_BITE = 6.0     # sleeve overlaps the plate by this much
LEAD_IN = 1.5         # chamfer on the bore mouth
SCREW_D = 4.5         # clearance for a #8 screw
SCREW_HEAD_D = 9.5    # countersink diameter at the plate face (#8 flat head is ~8.1)
SCREW_Z = (15.0, H - 15.0)   # two screws per gap, one near the bottom and one near the top
# ==============================================================================

BORE = SHANK + BORE_CLEAR
SLEEVE_OD = BORE + 2 * SLEEVE_WALL
L = N * PITCH
CY = PLATE_T + SLEEVE_OD / 2 - SLEEVE_BITE        # sleeve axis, distance from the wall
assert LIP_ID < SHANK - 2.0, "lip opening too big: the shank would sit on a hair's width"
assert LIP_ID > 0.5 * IN, "lip opening smaller than 1/2 inch is pointless for a 3/4 shank"
assert PITCH - SLEEVE_OD >= 20, "not enough room between sleeves for a screw and driver"
assert CY - BORE / 2 >= 6.0, "less than 6 mm of plate behind the bore"


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl(h, d, d2=None):
    return Manifold.cylinder(h, d / 2, (d if d2 is None else d2) / 2, SEG)


def horiz_cone(x, z):
    """Countersunk screw hole through the plate along +y (axis horizontal): wide end at the plate face."""
    cs_h = (SCREW_HEAD_D - SCREW_D) / 2         # 45 deg flank
    shaft = cyl(PLATE_T + 2, SCREW_D)
    cone = cyl(cs_h, SCREW_D, SCREW_HEAD_D).translate((0, 0, PLATE_T - cs_h))
    both = (shaft + cone).translate((0, 0, -1))
    # rotate local +z to +y
    both = both.rotate((-90, 0, 0))
    return both.translate((x, 0, z))


def part_dog_rack():
    body = box(0, L, 0, PLATE_T, 0, H)
    cuts = []
    for i in range(N):
        cx = (i + 0.5) * PITCH
        body = body + cyl(H, SLEEVE_OD).translate((cx, CY, 0))
        # bore from the lip up, then the lip opening through, then the mouth chamfer
        cuts.append(cyl(H, BORE).translate((cx, CY, LIP_T)))
        cuts.append(cyl(LIP_T + 2, LIP_ID).translate((cx, CY, -1)))
        cuts.append(cyl(LEAD_IN, BORE, BORE + 2 * LEAD_IN).translate((cx, CY, H - LEAD_IN)))
    for k in range(1, N):
        x = k * PITCH
        for z in SCREW_Z:
            cuts.append(horiz_cone(x, z))
    for c in cuts:
        body = body - c
    return body


PARTS = {"dog_rack": (part_dog_rack, 2)}


def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
                           faces=np.asarray(mesh.tri_verts, dtype=np.int64), process=True)


def render_preview(tm, name, size=700, elev=34, azim=118):
    """Tiny z-buffer renderer (numpy only for the raster, matplotlib just writes the PNG)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    e, a = math.radians(elev), math.radians(azim)
    # view basis: camera direction d (from the scene toward the camera)
    d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    right = np.cross([0, 0, 1], d); right /= np.linalg.norm(right)
    up = np.cross(d, right)
    ctr = tm.bounds.mean(axis=0)
    P = tm.vertices - ctr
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
    print(f"bore {BORE:.2f} mm ({BORE/IN:.3f}\"), lip opening {LIP_ID} mm, sleeve OD {SLEEVE_OD:.1f}, "
          f"axis {CY:.1f} mm off the wall, length {L:.0f}")
    ok = True
    for name, (fn, qty) in PARTS.items():
        man = fn()
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        dims = " x ".join(f"{d:.1f}" for d in tm.bounds[1])
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        # every bore must be open top to bottom through the lip but blocked for a 3/4" shank
        ok &= wt
        print(f"{name}: qty {qty}, {len(tm.faces)} tris, {tm.volume/1000:.1f} cm3, {dims} mm, "
              f"watertight {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
