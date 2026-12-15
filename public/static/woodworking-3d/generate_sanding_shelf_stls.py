#!/usr/bin/env python3
"""
Parametric STL generator for a small wall shelf that holds a round sanding-disc organizer.
All dimensions in mm.

One part, sanding_shelf.stl: a round shelf with a 130 mm x 5 mm pocket in its top that the
organizer drops into, on a back plate that screws to the wall with two screws. The shelf is
joined to the plate by a tongue (the hull of the disc and the plate's foot) and two gussets that
stand on the tongue beside the pocket, so nothing is in the organizer's way.

The plate rises ABOVE the shelf, not below it, so the part prints as it hangs: shelf flat on
the bed, pocket open upward, plate and gussets standing on it. No supports; the only overhangs
are the two small screw holes. The screws sit high on the plate: the load in front of the wall
makes the plate want to tip forward at the top, so a screw there is in tension while the back of
the shelf bears on the wall.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_sanding_shelf_stls.py
"""
import math
import os
import numpy as np
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
SEG = 192

# =============================== PARAMETERS ===================================
POCKET_D = 130.0      # pocket diameter: 4 mm over the organizer's 126 mm base so it drops in loose.
                      # Printed holes run ~0.2 mm tight, so this still leaves ~1.9 mm a side
POCKET_DEPTH = 5.0    # pocket depth
LEAD_IN = 0.8         # 45 deg chamfer on the pocket's top edge (the full POCKET_D holds below it)
FLOOR = 4.0           # solid shelf under the pocket
RIM = 5.0             # wall around the pocket, so the shelf is POCKET_D + 2*RIM across
PLATE_W = 100.0       # back plate width; also the width of the tongue where the shelf meets it
PLATE_T = 8.0         # back plate thickness
PLATE_H = 70.0        # back plate height, from the underside of the shelf
GUSSET_T = 5.0        # gusset thickness (across)
GUSSET_L = 18.0       # how far the gusset runs out along the shelf
GUSSET_H = 30.0       # how far the gusset runs up the plate, above the shelf top
SCREW_D = 4.5         # clearance for a #8 screw
SCREW_HEAD_D = 9.5    # countersink diameter at the plate face (#8 flat head is ~8.1)
SCREW_DX = 35.0       # each screw this far either side of centre
SCREW_Z = PLATE_H - 12.0  # high, so the load puts the screws in tension
# ==============================================================================

T = FLOOR + POCKET_DEPTH                  # shelf thickness
OD = POCKET_D + 2 * RIM                   # shelf diameter
XC = OD / 2                               # centre line (x runs across, y out from the wall, z up)
CY = PLATE_T + RIM + POCKET_D / 2         # pocket centre, distance from the wall
DEPTH = CY + OD / 2                       # wall to front of the shelf
GX_IN = PLATE_W / 2 - GUSSET_T            # gusset inner face, from the centre line

assert PLATE_W <= OD, "back plate wider than the shelf"
assert RIM >= 3.0, "less than 3 mm of rim around the pocket"
assert FLOOR >= 3.0, "pocket floor thinner than 3 mm"
assert SCREW_DX + SCREW_HEAD_D / 2 + 2 <= PLATE_W / 2, "countersink runs off the end of the plate"
assert SCREW_Z - SCREW_HEAD_D / 2 >= T + GUSSET_H + 2, "countersink would cut into a gusset"
# gussets must clear the pocket (plus its lead-in) by 2 mm, measured from their nearest corner
_gap = math.hypot(GX_IN, CY - (PLATE_T + GUSSET_L)) - (POCKET_D / 2 + LEAD_IN)
assert _gap >= 2.0, f"gusset is {_gap:.1f} mm from the pocket edge; shorten GUSSET_L or widen PLATE_W"

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def cyl(h, d, d2=None):
    return Manifold.cylinder(h, d / 2, (d if d2 is None else d2) / 2, SEG)

def footprint(h):
    """The shelf's outline (disc plus a tongue running back to the plate's foot), extruded h tall."""
    disc = cyl(h, OD).translate((XC, CY, 0))
    foot = box(XC - PLATE_W / 2, XC + PLATE_W / 2, 0, PLATE_T, 0, h)
    return (disc + foot).hull()

def screw_hole(x, z):
    """Countersunk screw hole through the plate along +y (axis horizontal): wide end at the plate face."""
    cs_h = (SCREW_HEAD_D - SCREW_D) / 2         # 45 deg flank
    shaft = cyl(PLATE_T + 2, SCREW_D)
    cone = cyl(cs_h, SCREW_D, SCREW_HEAD_D).translate((0, 0, PLATE_T - cs_h))
    both = (shaft + cone).translate((0, 0, -1)).rotate((-90, 0, 0))   # local +z to +y
    return both.translate((x, 0, z))

def gusset(x0, x1):
    """Triangle in the y-z plane, on the shelf top against the plate."""
    eps = 0.01
    base = box(x0, x1, PLATE_T - eps, PLATE_T + GUSSET_L, T - eps, T)
    upright = box(x0, x1, PLATE_T - eps, PLATE_T, T - eps, T + GUSSET_H)
    return (base + upright).hull()

def part_sanding_shelf():
    body = footprint(T) + box(XC - PLATE_W / 2, XC + PLATE_W / 2, 0, PLATE_T, 0, PLATE_H)
    gussets = gusset(XC - PLATE_W / 2, XC - GX_IN) + gusset(XC + GX_IN, XC + PLATE_W / 2)
    body = body + (gussets ^ footprint(PLATE_H))      # trimmed to the shelf so nothing hangs over its edge
    body = body - cyl(POCKET_DEPTH + 1, POCKET_D).translate((XC, CY, FLOOR))
    body = body - cyl(LEAD_IN + 0.01, POCKET_D, POCKET_D + 2 * LEAD_IN).translate((XC, CY, T - LEAD_IN))
    for sx in (-SCREW_DX, SCREW_DX):
        body = body - screw_hole(XC + sx, SCREW_Z)
    return body

PARTS = {"sanding_shelf": (part_sanding_shelf, 1)}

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
    print(f"shelf {OD:.0f} mm across x {T:.0f} mm thick, pocket {POCKET_D} x {POCKET_DEPTH} mm deep "
          f"with a {RIM} mm rim, pocket centre {CY:.0f} mm off the wall, wall to front {DEPTH:.0f} mm, "
          f"gussets {_gap:.1f} mm clear of the pocket")
    ok = True
    for name, (fn, qty) in PARTS.items():
        tm = to_trimesh(fn())
        tm.apply_translation(-tm.bounds[0])
        dims = " x ".join(f"{d:.1f}" for d in tm.bounds[1])
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name}: qty {qty}, {len(tm.faces)} tris, {tm.volume/1000:.1f} cm3, {dims} mm, "
              f"watertight {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
