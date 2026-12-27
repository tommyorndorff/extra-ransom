#!/usr/bin/env python3
"""
Parametric STL generator for the plywood board socket: a rectangular sleeve
that slides over the end of a 3/4" x 1-1/4" board, topped by a short round
peg set at a slight angle.  All dimensions in mm.  The part is exported in
print orientation (open end on the bed, peg up).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_board_socket_stl.py

Geometry (board axis = Z, peg leans toward +X):

    peg            round, PEG_D x PEG_L, perpendicular to the shoulder
    shoulder       flat face tilted TILT degrees from the board axis; it
                   falls toward +X (the 1-1/4" wide face), so the peg leans
                   straight out of that face
    ceiling        at least FLOOR_MIN of plastic between the board end and
                   the shoulder at the low side
    socket         SOCKET_W x SOCKET_L, DEPTH deep, open at the bottom, with a
                   lead-in chamfer at the mouth

The peg size, length and angle are copied from the part this replaces; the
socket is new.  MEASURE YOUR BOARD: plywood sold as 3/4" is often 0.70".
"""
import math
import os
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

IN = 25.4

# -- board and socket ----------------------------------------------------------
BOARD_W, BOARD_L = 0.75 * IN, 1.25 * IN      # 19.05 x 31.75
CLEARANCE = 0.3                              # total, added to each dimension (ASA)
SOCKET_W, SOCKET_L = BOARD_W + CLEARANCE, BOARD_L + CLEARANCE
DEPTH = 40.0                                 # how far the board goes in
WALL = 3.0
FLOOR_MIN = 4.0                              # plastic over the board end, at the low side
LEAD_IN = 0.8                                # 45-degree chamfer at the socket mouth
OUTER_R = 3.0                                # rounded vertical corners

# -- peg and angle (measured from the original part) ------------------------------
PEG_D = 9.64
PEG_L = 4.0                                  # along the peg axis, above the shoulder
TILT = 8.0                                   # degrees from the board axis
TILT_AZIMUTH = 0.0                           # 0 = falls toward +X (the wide face); 45 = diagonal

OUT_W, OUT_L = SOCKET_W + 2 * WALL, SOCKET_L + 2 * WALL


def rrect(w, l, r, seg=32):
    """Centered w x l rectangle with corner radius r."""
    if r <= 0:
        return CrossSection.square([w, l], center=True)
    return CrossSection.square([w - 2 * r, l - 2 * r], center=True).offset(r, JoinType.Round, 2.0, seg)


def slab(cs, z0, z1):
    return Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])


def part_board_socket():
    # shoulder height at the body centre so the LOW side still clears the board end
    slope = math.tan(math.radians(TILT))
    low_run = abs(OUT_W / 2 * math.cos(math.radians(TILT_AZIMUTH))) + abs(OUT_L / 2 * math.sin(math.radians(TILT_AZIMUTH)))
    z_shoulder = DEPTH + FLOOR_MIN + slope * low_run

    body = slab(rrect(OUT_W, OUT_L, OUTER_R), 0, z_shoulder + 20)
    body -= slab(rrect(SOCKET_W, SOCKET_L, 0.6), -1, DEPTH)
    lead = Manifold.batch_hull([
        slab(rrect(SOCKET_W + 2 * LEAD_IN, SOCKET_L + 2 * LEAD_IN, 1.0), -0.01, 0.0),
        slab(rrect(SOCKET_W, SOCKET_L, 0.6), LEAD_IN, LEAD_IN + 0.01),
    ])
    body -= lead

    def to_plane(m):
        """Rotate a part built on the +Z axis onto the tilted shoulder normal."""
        return m.rotate([0, TILT, 0]).rotate([0, 0, TILT_AZIMUTH]).translate([0, 0, z_shoulder])

    cutter = Manifold.cube([300, 300, 100]).translate([-150, -150, 0])
    body -= to_plane(cutter)
    peg = Manifold.cylinder(PEG_L + 1.0, PEG_D / 2, PEG_D / 2, 96).translate([0, 0, -1.0])
    body += to_plane(peg)
    return body


PARTS = {
    "board_socket_peg": (part_board_socket, 1),
}


def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(
        vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
        faces=np.asarray(mesh.tri_verts, dtype=np.int64),
        process=True,
    )


def render_preview(tm, name, view=(24, -58), rgb=(0.55, 0.62, 0.70)):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(projection="3d")
    light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
    # drop faces that point away from the camera: matplotlib sorts polygons by
    # depth only, so interior walls would otherwise show through the outside
    el, az = np.radians(view[0]), np.radians(view[1])
    cam = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    front = tm.face_normals @ cam > -0.02
    pc = Poly3DCollection(tm.vertices[tm.faces[front]], edgecolor="none")
    lum = np.clip(tm.face_normals[front] @ light, 0, 1) * 0.7 + 0.3
    pc.set_facecolor(np.column_stack([lum * rgb[0], lum * rgb[1], lum * rgb[2], np.ones_like(lum)]))
    ax.add_collection3d(pc)
    lo, hi = tm.bounds
    c, r = (lo + hi) / 2, (hi - lo).max() / 2 * 1.05
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_axis_off(); ax.view_init(elev=view[0], azim=view[1])
    fig.tight_layout(pad=0)
    fig.savefig(os.path.join(PREVIEW_DIR, f"{name}.png"), dpi=110, bbox_inches="tight", transparent=True)
    plt.close(fig)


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
        render_preview(out, name, view=(22, -52))
    print("\nAll parts watertight." if ok else "\nSOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
