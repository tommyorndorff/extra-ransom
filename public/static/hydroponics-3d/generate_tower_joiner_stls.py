#!/usr/bin/env python3
"""
Parametric STL generator for the tower section joiners: glue-on saddle pads
with heat-set inserts, and the bridge plates that bolt pad-to-pad across a
section seam.  All dimensions in mm.  Parts are exported in print orientation.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_tower_joiner_stls.py

Geometry (tower axis = Z, pad sticks out along +X):

    pad (lower section)      glued to the OUTSIDE of the section, concave face
    gap  (JOINT_GAP)         mates the tube; flat outer face; one insert.
    pad (upper section)      The SAME pad part is used top and bottom.
    bridge plate             bolts on the flat faces of both pads with two
                             M4 screws (one per pad).  It is also the assembly jig: bolt it
                             to both pads dry, glue the pads to the tube with
                             the plate in place, then the pads are exactly
                             JOINT_GAP apart and coplanar.

Dimensions that depend on YOUR hardware (tube OD, insert size, screws) are in
the parameter block and are estimates -- measure the tube and your inserts,
then regenerate.
"""
import math
import os
import numpy as np
from manifold3d import Manifold, CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

SEG = 180

# -- tube (MEASURE THIS with calipers at the seam; it is "approx 177 mm") ----
TUBE_OD = 177.0
GLUE_GAP = 0.35              # radial epoxy bond line, pad face radius = OD/2 + this
TUBE_WALL = 3.0              # only used for the preview stub, not in any printed part

# -- pad ---------------------------------------------------------------------
PAD_W = 26.0                 # width around the tube (chord)
PAD_H = 26.0                 # height along the tube (taller = less peel stress at the pad ends; ~1/3 the old 38 x 56 face)
PAD_CHAMFER = 3.0            # 45-degree corner cuts (no overhang when printed upright)
PAD_T = 12.0                 # flat outer face to the tube's OUTER SURFACE (OD/2); the
                             # concave face sits GLUE_GAP further out
HOLE_XS = (0.0,)             # insert positions across the pad width (centre line); one insert per pad

# -- heat-set insert, M4 x 0.7 (CHECK YOUR DATASHEET; e.g. CNC Kitchen / Ruthex
#    M4 x 8.1 is OD ~6.3 and wants a ~5.6-5.7 mm hole in PETG: print a test coupon)
INS_HOLE_D = 5.6
INS_LEN = 8.1
INS_RELIEF = 1.5             # extra hole depth below the insert for displaced plastic

# -- bridge plate ------------------------------------------------------------
JOINT_GAP = 6.0              # clear gap between the two pads (straddles the seam)
PLATE_T = 8.0
PLATE_W = PAD_W
SCREW_D_CLEAR = 4.3          # M4 close-fit clearance, printed (less slop)
CB_D = 8.4                   # counterbore for an ISO 7380 M4 button head (dia 7.6)
CB_DEPTH = 2.6               # head height 2.2 + clearance
SCREW_LEN = 12.0             # under-head length, M4 x 12 button-head cap screw

PLATE_L = 2 * PAD_H + JOINT_GAP


def prism_yz(w, h, chamfer, x0, x1):
    """Rectangle w (Y) x h (Z) with chamfered corners, extruded along X from x0 to x1."""
    c = chamfer
    pts = [(-w/2 + c, 0), (w/2 - c, 0), (w/2, c), (w/2, h - c),
           (w/2 - c, h), (-w/2 + c, h), (-w/2, h - c), (-w/2, c)]
    ext = Manifold.extrude(CrossSection([pts]), x1 - x0)      # along +Z, coords (u, v, w)
    # map (u, v, w) -> (x=w, y=u, z=v): cyclic permutation, det = +1
    m = np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=float)
    return ext.transform(m)


def hole_x(d, depth, x_top, y, z):
    """Cylinder along -X starting at x_top, going `depth` deep, at (y, z)."""
    cyl = Manifold.cylinder(depth + 1.0, d / 2, d / 2, 64)    # +1 sticks out of the face
    cyl = cyl.rotate((0, -90, 0))      # maps +Z to -X: cylinder spans x in [-(depth+1), 0]
    return cyl.translate((x_top + 1.0, y, z))


R_FACE = TUBE_OD / 2 + GLUE_GAP
X_OUT = TUBE_OD / 2 + PAD_T     # flat outer face of the pad (x), tube axis at origin


def part_pad():
    body = prism_yz(PAD_W, PAD_H, PAD_CHAMFER, R_FACE - 8.0, X_OUT)
    tube = Manifold.cylinder(PAD_H + 4, R_FACE, R_FACE, SEG).translate((0, 0, -2))
    pad = body - tube
    depth = INS_LEN + INS_RELIEF
    for hx in HOLE_XS:
        pad = pad - hole_x(INS_HOLE_D, depth, X_OUT, hx, PAD_H / 2)
    return pad


def part_bridge():
    """Flat plate, print counterbore side up.  Local frame: X = width, Y = length, Z = thickness."""
    c = PAD_CHAMFER
    w, l = PLATE_W, PLATE_L
    pts = [(-w/2 + c, -l/2), (w/2 - c, -l/2), (w/2, -l/2 + c), (w/2, l/2 - c),
           (w/2 - c, l/2), (-w/2 + c, l/2), (-w/2, l/2 - c), (-w/2, -l/2 + c)]
    plate = Manifold.extrude(CrossSection([pts]), PLATE_T)
    for sy in (-1, 1):
        yc = sy * (JOINT_GAP / 2 + PAD_H / 2)
        for xc in HOLE_XS:
            thru = Manifold.cylinder(PLATE_T + 2, SCREW_D_CLEAR / 2, SCREW_D_CLEAR / 2, 48).translate((xc, yc, -1))
            cb = Manifold.cylinder(CB_DEPTH + 1, CB_D / 2, CB_D / 2, 48).translate((xc, yc, PLATE_T - CB_DEPTH))
            plate = plate - thru - cb
    return plate


PARTS = {
    "tower_joiner_pad": (part_pad, "2 per bridge: 6 per joint with 3 bridges, 8 with 4"),
    "tower_joiner_bridge": (part_bridge, "3 or 4 per joint"),
}


def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(
        vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
        faces=np.asarray(mesh.tri_verts, dtype=np.int64),
        process=True,
    )


def render_preview(items, name, view=(24, -58)):
    """items: list of (trimesh, (r, g, b)).  One shared bounding box."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(projection="3d")
    light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
    los, his = [], []
    for tm, rgb in items:
        pc = Poly3DCollection(tm.vertices[tm.faces], edgecolor="none")
        lum = np.clip(tm.face_normals @ light, 0, 1) * 0.7 + 0.3
        pc.set_facecolor(np.column_stack([lum * rgb[0], lum * rgb[1], lum * rgb[2], np.ones_like(lum)]))
        ax.add_collection3d(pc)
        los.append(tm.bounds[0]); his.append(tm.bounds[1])
    lo, hi = np.min(los, axis=0), np.max(his, axis=0)
    c, r = (lo + hi) / 2, (hi - lo).max() / 2 * 1.05
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_axis_off(); ax.view_init(elev=view[0], azim=view[1])
    fig.tight_layout(pad=0)
    fig.savefig(os.path.join(PREVIEW_DIR, f"{name}.png"), dpi=110, bbox_inches="tight", transparent=True)
    plt.close(fig)


def fit_checks():
    """Print and assert the numbers that decide whether the design works."""
    depth = INS_LEN + INS_RELIEF
    # tube surface x at the hole edge nearest / farthest from the centre line
    def tube_x(y):
        return math.sqrt(R_FACE ** 2 - y ** 2)
    x_bottom = X_OUT - depth
    floor_min = min(x_bottom - tube_x(abs(hx) + s * INS_HOLE_D / 2) for hx in HOLE_XS for s in (-1, 1))
    edge_wall = PAD_W / 2 - max(abs(h) for h in HOLE_XS) - INS_HOLE_D / 2
    end_wall = PAD_H / 2 - INS_HOLE_D / 2        # hole to the pad's top/bottom edge
    cb_left = PLATE_T - CB_DEPTH
    engage = SCREW_LEN - cb_left
    rows = [
        ("pad face radius (mm)", R_FACE, None),
        ("pad centre thickness (mm)", X_OUT - R_FACE, None),
        ("pad edge thickness (mm)", X_OUT - tube_x(PAD_W / 2), None),
        ("insert floor to glue face, min (mm)", floor_min, 2.0),
        ("hole to pad edge wall (mm)", edge_wall, 4.0),
        ("hole to pad top/bottom edge (mm)", end_wall, 4.0),
        ("plate under counterbore (mm)", cb_left, 4.0),
        ("screw thread in insert (mm)", engage, 5.0),
        ("insert bottom clearance (mm)", INS_LEN + INS_RELIEF - engage, 1.0),
    ]
    ok = True
    print("\nfit checks")
    for label, val, minimum in rows:
        flag = ""
        if minimum is not None and val < minimum:
            flag = f"  <-- below {minimum}"
            ok = False
        print(f"  {label:<38} {val:7.2f}{flag}")
    return ok


def main():
    print(f"{'part':<22} {'tris':>6} {'vol cm3':>8} {'bbox (mm)':<24} watertight   qty")
    ok = True
    meshes = {}
    for name, (fn, qty) in PARTS.items():
        man = fn()
        tm = to_trimesh(man)
        bb = tm.bounds
        dims = " x ".join(f"{d:.1f}" for d in (bb[1] - bb[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<22} {len(tm.faces):>6} {tm.volume/1000:>8.2f} {dims:<24} {'yes' if wt else 'NO <-- BAD':<12} {qty}")
        meshes[name] = tm.copy()
        out = tm.copy()
        out.apply_translation(-out.bounds[0])
        out.export(os.path.join(HERE, f"{name}.stl"))

    # previews: each part alone, then an assembled pair on a tube stub
    pad = meshes["tower_joiner_pad"]
    render_preview([(pad, (0.55, 0.62, 0.70))], "tower_joiner_pad", view=(20, -35))
    br = meshes["tower_joiner_bridge"].copy()
    br.apply_translation(-br.bounds[0])
    render_preview([(br, (0.55, 0.62, 0.70))], "tower_joiner_bridge", view=(45, -50))

    # assembled: upper pad = pad shifted up by PAD_H + JOINT_GAP; bridge plate on the flat faces
    import trimesh
    up = pad.copy(); up.apply_translation((0, 0, PAD_H + JOINT_GAP))
    plate = part_bridge()
    m = np.array([[0, 0, 1, X_OUT], [1, 0, 0, 0], [0, 1, 0, PLATE_L / 2], [0, 0, 0, 1]], dtype=float)
    pl = to_trimesh(plate.transform(m[:3]))
    h = PLATE_L + 24
    tube_out = Manifold.cylinder(h, TUBE_OD / 2, TUBE_OD / 2, SEG)
    tube_in = Manifold.cylinder(h + 2, TUBE_OD / 2 - TUBE_WALL, TUBE_OD / 2 - TUBE_WALL, SEG).translate((0, 0, -1))
    wedge = box_wedge(h)
    stub = to_trimesh((tube_out - tube_in) ^ wedge).copy()
    stub.apply_translation((0, 0, -12))
    render_preview([(stub, (0.78, 0.82, 0.78)), (pad, (0.55, 0.62, 0.70)),
                    (up, (0.55, 0.62, 0.70)), (pl, (0.85, 0.55, 0.25))],
                   "tower_joiner_assembled", view=(14, -22))

    ok &= fit_checks()
    print("\nAll parts watertight and fit checks pass." if ok else "\nSOME CHECKS FAILED")
    return 0 if ok else 1


def box_wedge(h):
    """Keep only the +X quarter of the tube stub so the preview shows the pads, not the whole tube."""
    return (Manifold.cube((TUBE_OD, TUBE_OD * 0.9, h + 4)).translate((0, -TUBE_OD * 0.45, -2)))


if __name__ == "__main__":
    raise SystemExit(main())
