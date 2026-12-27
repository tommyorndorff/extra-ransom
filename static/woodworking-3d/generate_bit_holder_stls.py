#!/usr/bin/env python3
"""
Parametric STL generator for the drill bit holder: a rounded block with two
hex pockets for 1/4" hex-shank bits, a magnet under each pocket, one M3 screw
hole between them, and a field of diagonal grooves on the front face.  All
dimensions in mm.  Exported in print orientation (pockets up).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_bit_holder_stls.py

Geometry (bit axis = Z = print up, screw axis = Y):

    pockets     hex, HEX_AF across flats, POCKET_D deep, 0.8 mm lead-in
    magnets     one ROUND magnet in a sealed slot under each pocket.  The slot
                is closed by a ROOF layer: PAUSE THE PRINT at MAGNET_PAUSE_Z,
                drop the magnets in, resume.
    screw       M3 clearance hole on the centre line between the pockets, with
                a head counterbore on the +Y (front) face; the -Y face is flat
                and sits against the drill.
    grooves     straight capsule grooves leaning GROOVE_ANGLE from vertical,
                clipped to a window on the front face and kept clear of the
                screw head
"""
import math
import os
import numpy as np
from manifold3d import Manifold, CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

# -- block -------------------------------------------------------------------
WIDTH, THICK = 32.0, 13.0       # X, Y
PITCH = 16.0                    # pocket centre spacing
EDGE_R = 2.5                    # radius on every outer edge and corner (nothing sharp to scratch you)

# -- bit pockets (1/4" hex bits are 6.35 mm across flats) ---------------------
HEX_AF = 6.35 + 0.35            # bit + printed-ASA clearance
POCKET_D = 20.0
LEAD_IN = 0.8                   # 45-degree chamfer at the pocket mouth

# -- magnets (measured: 10.0 x 2.94) -------------------------------------------
MAGNET_D, MAGNET_T = 10.0, 2.94
MAG_CLEAR_D, MAG_CLEAR_T = 0.2, 0.2
SLOT_D, SLOT_T = MAGNET_D + MAG_CLEAR_D, MAGNET_T + MAG_CLEAR_T
FLOOR = 2.0                     # plastic under the magnet
ROOF = 0.8                      # plastic between magnet and pocket
MAGNET_PAUSE_Z = FLOOR + SLOT_T # pause the print here

# -- screw (M3 x 18, head max 6 mm) ---------------------------------------------
SCREW_D = 3.4
HEAD_CB_D, HEAD_CB_DEPTH = 6.4, 2.0
SCREW_Z = 11.0

# -- front-face grooves ---------------------------------------------------------
GROOVE_R = 0.8                  # 1.6 mm wide
GROOVE_DEPTH = 0.65
GROOVE_ANGLE = 30.0             # degrees from vertical
GROOVE_PITCH_X = 3.2            # horizontal spacing
GROOVE_X_LIMIT = 12.4           # stay inside the rounded edges
GROOVE_MIN_LEN = 5.0            # drop short stubs


H = FLOOR + SLOT_T + ROOF + POCKET_D


def sphere(r, seg=48):
    return Manifold.sphere(r, seg)


def rounded_block():
    corners = [
        sphere(EDGE_R).translate([sx * (WIDTH / 2 - EDGE_R), sy * (THICK / 2 - EDGE_R), z])
        for sx in (-1, 1) for sy in (-1, 1) for z in (EDGE_R, H - EDGE_R)
    ]
    return Manifold.batch_hull(corners)


def hex_prism(af, z0, z1, x):
    r = af / math.sqrt(3)       # circumradius; 6 segments puts a corner on +X
    return Manifold.cylinder(z1 - z0, r, r, 6).translate([x, 0, z0])


def part_bit_holder():
    body = rounded_block()
    r_hex = HEX_AF / math.sqrt(3)
    z_pocket = FLOOR + SLOT_T + ROOF
    for x in (-PITCH / 2, PITCH / 2):
        body -= hex_prism(HEX_AF, z_pocket, H + 3, x)
        big = (HEX_AF + 2 * LEAD_IN) / math.sqrt(3)
        ring = lambda r, z: Manifold.cylinder(0.01, r, r, 6).translate([x, 0, z])
        body -= Manifold.batch_hull([ring(r_hex, H - LEAD_IN), ring(big, H), ring(big, H + 1)])
        body -= Manifold.cylinder(SLOT_T, SLOT_D / 2, SLOT_D / 2, 96).translate([x, 0, FLOOR])
    # screw hole + counterbore on the +Y face (cylinders built on Z, laid along Y)
    along_y = lambda m: m.rotate([-90, 0, 0])               # +Z -> +Y
    hole = along_y(Manifold.cylinder(THICK + 2, SCREW_D / 2, SCREW_D / 2, 64)).translate([0, -THICK / 2 - 1, SCREW_Z])
    cb = along_y(Manifold.cylinder(HEAD_CB_DEPTH + 1, HEAD_CB_D / 2, HEAD_CB_D / 2, 64)).translate([0, THICK / 2 - HEAD_CB_DEPTH, SCREW_Z])
    body -= hole
    body -= cb

    # diagonal grooves
    fy = THICK / 2 + GROOVE_R - GROOVE_DEPTH
    z_lo, z_hi = 8.0, H - 4.2
    keep = HEAD_CB_D / 2 + GROOVE_R + 0.9
    tan = math.tan(math.radians(GROOVE_ANGLE))
    ok = lambda x, z: abs(x) <= GROOVE_X_LIMIT and z_lo <= z <= z_hi and math.hypot(x, z - SCREW_Z) > keep
    runs = []
    for k in range(-12, 13):
        x0, run = k * GROOVE_PITCH_X, []
        for z in np.arange(z_lo, z_hi + 1e-9, 0.25):
            x = x0 + tan * (z - z_lo)
            if ok(x, z):
                run.append((x, z))
            else:
                if len(run) >= 2: runs.append((run[0], run[-1]))
                run = []
        if len(run) >= 2: runs.append((run[0], run[-1]))
    for (p, q) in runs:
        if math.hypot(q[0] - p[0], q[1] - p[1]) < GROOVE_MIN_LEN:
            continue
        body -= Manifold.batch_hull([sphere(GROOVE_R, 24).translate([p[0], fy, p[1]]),
                                     sphere(GROOVE_R, 24).translate([q[0], fy, q[1]])])
    return body


PARTS = {
    "bit_holder_2x": (part_bit_holder, 1),
}


def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(
        vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
        faces=np.asarray(mesh.tri_verts, dtype=np.int64),
        process=True,
    )


def render_preview(tm, name, view=(24, -58), rgb=(0.55, 0.62, 0.70), size=720):
    """Tiny z-buffer renderer (numpy only for the raster, matplotlib just writes the PNG).
    matplotlib's 3D polygon sorting shows the grooves through the front face."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    el, az = np.radians(view[0]), np.radians(view[1])
    cam = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    right = np.cross([0, 0, 1], cam); right /= np.linalg.norm(right)
    up = np.cross(cam, right)
    v = tm.vertices - (tm.bounds[0] + tm.bounds[1]) / 2
    sx, sy, depth = v @ right, v @ up, v @ cam
    scale = size * 0.46 / max(np.abs(sx).max(), np.abs(sy).max())
    px, py = sx * scale + size / 2, size / 2 - sy * scale
    light = cam + 0.6 * up - 0.4 * right; light /= np.linalg.norm(light)   # mostly head-on, so the front face reads
    shade = np.clip(tm.face_normals @ light, 0, 1) * 0.75 + 0.25
    zbuf = np.full((size, size), -1e9)
    img = np.zeros((size, size, 4))
    for f, sh in zip(tm.faces, shade):
        x, y, z = px[f], py[f], depth[f]
        x0, x1 = int(max(np.floor(x.min()), 0)), int(min(np.ceil(x.max()), size - 1))
        y0, y1 = int(max(np.floor(y.min()), 0)), int(min(np.ceil(y.max()), size - 1))
        if x1 < x0 or y1 < y0:
            continue
        d = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(d) < 1e-12:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / d
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / d
        c = 1 - a - b
        inside = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6)
        zz = a * z[0] + b * z[1] + c * z[2]
        win = inside & (zz > zbuf[y0:y1 + 1, x0:x1 + 1])
        zbuf[y0:y1 + 1, x0:x1 + 1][win] = zz[win]
        img[y0:y1 + 1, x0:x1 + 1][win] = [sh * rgb[0], sh * rgb[1], sh * rgb[2], 1.0]
    ys, xs = np.where(img[..., 3] > 0)
    img = img[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    plt.imsave(os.path.join(PREVIEW_DIR, f"{name}.png"), img)


def main():
    print(f"{'part':<22} {'tris':>6} {'vol cm3':>8} {'bbox (mm)':<24} watertight   qty")
    ok = True
    for name, (fn, qty) in PARTS.items():
        tm = to_trimesh(fn())
        dims = " x ".join(f"{d:.1f}" for d in (tm.bounds[1] - tm.bounds[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<22} {len(tm.faces):>6} {tm.volume/1000:>8.2f} {dims:<24} {'yes' if wt else 'NO <-- BAD':<12} {qty}")
        out = tm.copy()
        out.apply_translation([0, 0, -out.bounds[0][2]])
        out.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(out, name, view=(22, 58))
    print(f"\nPause the print at Z = {MAGNET_PAUSE_Z:.2f} mm to insert the magnets.")
    print("All parts watertight." if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
