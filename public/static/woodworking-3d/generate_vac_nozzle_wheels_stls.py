#!/usr/bin/env python3
"""Two-piece wheel frame for a 12" shop-vac nozzle, two 608 bearings (8 x 22 x 7).
Writes vac_nozzle_wheels_*.stl beside this script and a preview in previews/.
The axle and general layout follow "Ridgid Vacuum Nozzle Wheels" by Jimbo70 (Printables);
the meshes here are generated from scratch.
Units mm. z = 0 is the frame's bottom (print face); the nozzle rim sits on z = LEDGE.
pip install manifold3d trimesh numpy matplotlib scipy"""
from pathlib import Path
import numpy as np, trimesh, manifold3d as mf
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# ---- nozzle (measured) ----
IN_L, IN_W, NWALL = 12.125 * 25.4, 1.75 * 25.4, 5.7
CLEAR_DEPTH = 0.25 * 25.4     # depth inside the mouth at the ends before it angles up
WHEEL_IN = 0.5 * 25.4         # inner end wall to the bearing's outer face
MID_W = 1.875 * 25.4          # outside width at mid-length, where one long wall curves in
# ---- fit ----
CLR = 0.3                     # pocket clearance per side
CORNER = 4.0                  # pocket corner radius (not measured)
LEDGE, WALL, RIM_H = 3.0, 3.0, 5.3   # ledge thickness, outer wall, wall height above rim
BUMP = 1.8                    # clip hook past the pocket face
CLIP_X, CLIP_L, CLIP_T, SLOT = 100.0, 26.0, 1.6, 1.5
LAP, LAP_GAP = 20.0, 0.25
PEG_D, PEG_FIT = 3.0, 0.3       # locating pegs in the lap
CHAMFER = 1.0                  # bottom outer edge
# ---- axle, copied from the Ridgid STL ----
PIN_D, BARB_D, TIP_D = 7.3, 8.5, 4.5
SEAT, BARB, TAPER, SPLIT = 7.5, 1.0, 4.0, 2.0
AXLE_Z, POST_T, POST_W, POST_TOP = 7.0, 3.5, 14.0, 11.5
BOSS_D, BOSS_H, PLATE_W = 12.0, 1.0, 38.0   # boss touches the inner ring only
BRG_D, BRG_W = 22.0, 7.0

PL, PW = IN_L + 2 * (NWALL + CLR), IN_W + 2 * (NWALL + CLR)   # pocket
OL, OW = PL + 2 * WALL, PW + 2 * WALL
TOP = LEDGE + RIM_H
FACE = IN_L / 2 - WHEEL_IN + 0.25          # shoulder the bearing runs against
BOW = IN_W + 2 * NWALL - MID_W             # how far the curved wall comes in

def bend(m):
    """pull the +y long side in on a parabola: full BOW at mid-length, none at the ends"""
    def f(v):
        x, y, z = v
        s = BOW * max(0.0, 1 - (2 * x / PL) ** 2)
        w = min(1.0, max(0.0, (y - 20) / 2))     # leaves the brackets and axles alone
        return (x, y - s * w, z)
    return m.refine_to_length(3.0).warp(f)

def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def rrect(l, w, r, z0, z1):
    c = mf.CrossSection.square([l - 2 * r, w - 2 * r], True).offset(r, mf.JoinType.Round, 2.0, 96)
    return mf.Manifold.extrude(c, z1 - z0).translate([0, 0, z0])

def along_x(x, d0, d1, h):
    """cylinder/cone from x toward -x, on the axle line"""
    return mf.Manifold.cylinder(h, d0 / 2, d1 / 2, 64).rotate([0, -90, 0]).translate([x, 0, AXLE_Z])

def frame():
    f = rrect(OL, OW, CORNER + WALL, 0, TOP) - rrect(PL, PW, CORNER, LEDGE, TOP + 1)
    f -= rrect(IN_L, IN_W, CORNER, -1, LEDGE + 1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, face = sx * CLIP_X, PW / 2
            def sbox(x0, x1, y0, y1, z0, z1):        # y measured outward from the centreline
                a, b = sorted((sy * y0, sy * y1))
                return box(cx + x0, cx + x1, a, b, z0, z1)
            h = CLIP_L / 2
            for s in (-1, 1):                        # slots either side of the tongue
                f -= sbox(s * h - SLOT / 2, s * h + SLOT / 2, face - 1.0, OW / 2 + 1, 1.2, TOP + 1)
            f -= sbox(-h, h, face - 1.0, face, 1.2, TOP + 1)            # free the tongue from the ledge
            f -= sbox(-h, h, face + CLIP_T, OW / 2 + 1, 1.2, TOP + 1)   # thin it
            f += sbox(-h + SLOT / 2, h - SLOT / 2, face, face + CLIP_T, TOP - 0.1, TOP + 2.5)
            lip = [(face + 0.05, TOP), (face - BUMP, TOP), (face - BUMP, TOP + 0.5), (face + 0.05, TOP + 2.5)]
            pts = [[cx + x, sy * y, z] for x in (-h + SLOT / 2, h - SLOT / 2) for y, z in lip]
            f += mf.Manifold.hull_points(np.array(pts))
    edge = rrect(OL + 2, OW + 2, CORNER + WALL, -1, CHAMFER) - mf.Manifold.batch_hull([
        rrect(OL - 2 * CHAMFER, OW - 2 * CHAMFER, CORNER + WALL - CHAMFER, -0.01, 0),
        rrect(OL, OW, CORNER + WALL, CHAMFER, CHAMFER + 0.01)])
    for sx in (-1, 1):                               # keep the clip feet full thickness
        edge -= box(sx * CLIP_X - CLIP_L / 2, sx * CLIP_X + CLIP_L / 2, -100, 100, -2, 5)
    f -= edge
    for s in (-1, 1):
        f += wheel_mount().mirror([1, 0, 0]) if s < 0 else wheel_mount()
    return f

def wheel_mount():
    """bracket and split axle at the +x end, axle pointing back toward the middle"""
    end = IN_L / 2
    back = FACE + BOSS_H                                                     # post face behind the boss
    m = box(back, end + 0.5, -PLATE_W / 2, PLATE_W / 2, 0, LEDGE)            # plate from the ledge
    m += box(back, back + POST_T, -POST_W / 2, POST_W / 2, 0, POST_TOP)      # post
    m += along_x(back + 0.1, BOSS_D, BOSS_D, BOSS_H + 0.1) ^ box(FACE, back + 0.1, -10, 10, 0, POST_TOP)
    for s in (-1, 1):                                                        # braces, under the clear depth
        for inner in (POST_W / 2 - 0.1, PLATE_W / 2 - 3):
            y0, y1 = sorted((s * inner, s * (inner + 3)))
            pts = [[x, y, z] for y in (y0, y1) for x, z in
                   ((back, 0), (end, 0), (end, LEDGE), (back + POST_T, LEDGE + CLEAR_DEPTH), (back, LEDGE + CLEAR_DEPTH))]
            m += mf.Manifold.hull_points(np.array(pts))
    pin = along_x(FACE + 0.1, PIN_D, PIN_D, SEAT + 0.1)
    pin += along_x(FACE - SEAT + 0.01, BARB_D, BARB_D, BARB + 0.01)
    pin += along_x(FACE - SEAT - BARB + 0.01, BARB_D, TIP_D, TAPER)
    pin -= box(FACE - 20, FACE, -SPLIT / 2, SPLIT / 2, 0, 20)
    return m + pin

def halves():
    f = frame()
    zm, ym = LEDGE / 2, PW / 2 + WALL / 2
    a = box(-400, -LAP / 2, -100, 100, -5, 40)
    low = box(-LAP / 2 - 1, LAP / 2, -100, 100, -5, zm - LAP_GAP / 2)
    for s in (-1, 1):
        y0, y1 = sorted((s * (ym + LAP_GAP / 2), s * 100))
        low += box(-LAP / 2 - 1, LAP / 2, y0, y1, -5, 40)
    pegs = [(x, s * (PW / 2 - 3)) for x in (-5, 5) for s in (-1, 1)]
    def peg(x, y, d, z0):
        return mf.Manifold.cylinder(LEDGE - z0, d / 2, d / 2, 48).translate([x, y, z0])
    for x, y in pegs:
        low += peg(x, y, PEG_D, zm - 0.5)
    a += low
    b = box(LAP / 2 + LAP_GAP, 400, -100, 100, -5, 40)
    up = box(-LAP / 2 + LAP_GAP, LAP / 2 + 1, -ym + LAP_GAP / 2, ym - LAP_GAP / 2, zm + LAP_GAP / 2, 40)
    for x, y in pegs:
        up -= peg(x, y, PEG_D + PEG_FIT, 0)
    b += up
    return bend(f ^ a), bend(f ^ b)

def mesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)

def check(a, b):
    assert (a ^ b).volume() < 1e-3, "halves overlap"
    for p in (a, b):
        t = mesh(p)
        assert t.is_watertight and len(t.split(only_watertight=False)) == 1
        assert max(t.extents[:2]) < 250, "too big for the P1S bed"
    nozzle = rrect(PL - 2 * CLR, PW - 2 * CLR, CORNER, LEDGE + 0.01, TOP) - rrect(IN_L, IN_W, CORNER, 0, TOP + 1)
    nozzle = bend(nozzle)
    assert ((a + b) ^ nozzle).volume() < 1e-3, "frame cuts into the nozzle wall"
    for s in (-1, 1):
        x0 = IN_L / 2 - WHEEL_IN - BRG_W
        brg = along_x(x0 + BRG_W, BRG_D, BRG_D, BRG_W) - along_x(x0 + BRG_W + 1, 8, 8, BRG_W + 2)
        if s < 0: brg = brg.mirror([1, 0, 0])
        assert ((a + b) ^ brg).volume() < 1e-3, "bearing fouls the frame"
        ring = along_x(x0 + BRG_W, BRG_D, BRG_D, BRG_W) - along_x(x0 + BRG_W + 1, 18, 18, BRG_W + 2)
        ring = ring.translate([0.8, 0, 0])          # pushed toward the post
        if s < 0: ring = ring.mirror([1, 0, 0])
        assert ((a + b) ^ ring).volume() < 1e-3, "outer ring can rub"

def render(parts, path):
    fig = plt.figure(figsize=(16, 10))
    for i, (el, az, xl) in enumerate(((38, -60, None), (25, -150, (80, 170)))):
        ax = fig.add_subplot(1, 2, i + 1, projection="3d")
        tris = np.vstack([mesh(p).triangles for p in parts])
        n = np.vstack([mesh(p).face_normals for p in parts])
        if xl:
            t = mesh(parts[-1] ^ box(*xl, -100, 100, -5, 40)); tris, n = t.triangles, t.face_normals
        shade = 0.3 + 0.6 * np.clip(n @ np.array([0.4, -0.5, 0.77]), 0, 1)
        ax.add_collection3d(Poly3DCollection(tris, facecolors=plt.cm.Oranges(shade), linewidths=0))
        lo, hi = tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0)
        ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
        ax.set_box_aspect(hi - lo, zoom=1.2); ax.view_init(el, az); ax.set_axis_off()
    plt.tight_layout(); plt.savefig(path, dpi=110)

if __name__ == "__main__":
    here = Path(__file__).parent
    a, b = halves()
    check(a, b)
    gauge = a ^ box(-400, 400, -100, 100, -5, LEDGE + 1.5)
    clip = frame() ^ box(CLIP_X - 18, CLIP_X + 18, PW / 2 - 8, OW, -5, 40)
    for name, p in (("clip_test", clip), ("left", a), ("right", b), ("curve_gauge", gauge)):
        t = mesh(p); t.export(here / f"vac_nozzle_wheels_{name}.stl")
        print(name, np.round(t.extents, 1), f"{t.volume / 1000:.1f} cm3", t.is_watertight)
    render([a, b], here / "previews" / "vac_nozzle_wheels.png")
    print("outside", round(OL, 1), "x", round(OW, 1), " wheel centres", round(IN_L - 2 * WHEEL_IN - BRG_W, 1))
