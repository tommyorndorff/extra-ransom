#!/usr/bin/env python3
"""
Parametric STL generator for the puzzle easel's pivot knuckle (all dimensions in mm).

Four parts:
  puzzle_easel_cheek.stl          print FOUR (two per prop arm). Flat on top, a full round about
                                  the pivot pin below, a 1/4 in pin hole through it, and a flat tail
                                  toward the board's low edge with two teardrop #6 clearance holes.
  puzzle_easel_pivot_spacer.stl   print ONE (reuse it for the second arm). The setting jig: the
                                  same round end as the cheek (no tail), as thick as the arm's tongue plus
                                  its clearance. Slide it onto the waxed pin between two cheeks
                                  so the cheeks are the right distance apart and their holes line
                                  up while the epoxy cures. It is not part of the finished easel.
  puzzle_easel_rack_block_left.stl / _right.stl
                                  print ONE of each (mirror images). A thin block screwed to the inside
                                  face of a base side rail, flush with its top: the three half-round
                                  notches the 3/8 in oak dowel seats in and the pocket its end rests in
                                  when folded, cut straight through the block. Exported lying on its
                                  back face (the one against the rail): the notches and pocket stand
                                  vertical, so no overhangs, no supports.

  puzzle_easel_tray.stl           print TWELVE (4 across x 3 deep). A shallow open tray for sorted pieces,
                                  sized from the drawing script's TRAY_W x TRAY_D x TRAY_H, with a thumb
                                  scoop in one long wall. Flat on the bed, open side up; no supports.
                                  The script asserts it fits a Bambu P1S bed (256 x 256 mm) with margin.

Print the cheek and spacer as exported: large face on the bed, pin hole vertical. No overhangs, no supports. The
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
from manifold3d import CrossSection, Manifold, OpType

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import puzzle_easel_drawings as P   # noqa: E402  (inches)

PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
IN = 25.4
mm = lambda v: v * IN

PIN_CLEAR = 0.25                    # mm of clearance on the pin hole (epoxy and wax need room)
SEGMENTS = 96
EDGE_R = 2.0                        # mm, roundover on the rack blocks' vertical and top edges
TRAY_WALL, TRAY_FLOOR, TRAY_CORNER = 2.4, 1.2, 8.0   # mm: six 0.4 mm perimeters (thick enough to flute), 6 layers at 0.2, outside corner radius
FLUTE_R, FLUTE_DEPTH, FLUTE_PITCH, FLUTE_FOOT = 1.5, 0.9, 5.5, 2.5   # mm: vertical half-round grooves up the outside, running open through the rim; they start FLUTE_FOOT above the bed, leaving a plain plinth
TRAY_WALL_PLAIN = 1.6               # mm, plain variant: four perimeters, faster to print
TRAY_SCOOP_R = 22.0                  # mm, radius of the thumb scoop cut into the front wall
P1S_BED = 256.0                      # mm, Bambu P1S build plate (X and Y); Z is 256 too
BED_MARGIN = 6.0                     # mm kept free on every side for skirt/brim and the purge line
NOTCH_CHAMFER = 1.0                 # mm, ease on the notch rims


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


def rounded_block(L, T, H, r):
    """A box whose inner face (y = T) has its two end edges and its top edge rounded to radius r. The back
    face (y = 0, against the rail) and the bottom stay square, so the block sits flush on the rail's inside
    face and its top lines up with the rail's top."""
    e = 0.01
    pts = []
    for x in (r, L - r):
        pts.append(Manifold.sphere(r, 32).translate((x, T - r, H - r)))
        pts.append(Manifold.cylinder(H - r, r, r, 32).translate((x, T - r, 0)))
    for x in (0.0, L - e):                                       # square back corners
        for z in (0.0, H - e):
            pts.append(Manifold.cube((e, e, e)).translate((x, 0, z)))
    return Manifold.batch_hull(pts)

def rack_block(mirror):
    """Printed block on the inside face of a base side rail. x along the rail from the front, y across its
    thickness (0 = the face against the rail, T = the inside face), z up (0 = bottom, H = flush with the top
    of the rail). The notches and the folded-rod pocket cut straight through the thickness; the pocket and
    the notches open on the top. Right-hand block: as built here; the left one is its mirror image."""
    L, T, H = mm(P.RACK_L), mm(P.RACK_T), mm(P.RACK_H)
    body = rounded_block(L, T, H, EDGE_R)
    r = mm(P.ROD) / 2 + P.RACK_CLR_MM / 2
    for fx in P.FOOT:                                           # half-round notches, centres on the top edge
        c = Manifold.cylinder(T + 2, r, r, SEGMENTS).rotate((90, 0, 0)).translate((mm(fx - P.RACK_Y0), T + 1, H))
        body = body - c
        for y0, y1 in ((0.0, 1), (T, -1)):                      # 1 mm chamfer on each notch's two rims, easy on the hand and the dowel
            cone = Manifold.cylinder(NOTCH_CHAMFER + 0.01, r + NOTCH_CHAMFER, r, 64).rotate((-90 * y1, 0, 0)) \
                .translate((mm(fx - P.RACK_Y0), y0 - 0.01 * y1, H))
            body = body - cone
    pw, pd = mm(P.RELIEF_W) + P.RACK_CLR_MM, mm(P.RELIEF_D)
    pocket = Manifold.cube((pw, T + 2, pd + 1)).translate((mm(P.Y_FOLD - P.RACK_Y0) - pw / 2, -1, H - pd))
    body = body - pocket
    for e in (P.RACK_SCREW_END, P.RACK_L - P.RACK_SCREW_END):  # #6 flat-head screws, sideways through the block into the rail, countersunk on the inside face
        x = mm(e)
        hole = Manifold.cylinder(T + 2, mm(P.SCREW_CLEAR) / 2, mm(P.SCREW_CLEAR) / 2, 48).rotate((-90, 0, 0)).translate((x, -1, H / 2))
        cone = Manifold.cylinder(2.0, 3.6, mm(P.SCREW_CLEAR) / 2, 48).rotate((90, 0, 0)).translate((x, T + 0.1, H / 2))
        body = body - hole - cone
    if mirror:
        body = body.mirror((0, 1, 0)).translate((0, T, 0))
    return body

def make_rack(name, mirror):
    tm = to_trimesh(rack_block(mirror))
    tm.apply_translation(-tm.bounds[0])
    H = mm(P.RACK_H)
    render_preview(tm, name)                                    # the preview shows the block as installed
    # print pose: lie it on its back face (the one against the rail), top edge toward the front of the bed.
    # The notches and the pocket then stand vertical, so nothing overhangs and nothing needs support.
    tm.apply_transform(np.array([[1, 0, 0, 0], [0, 0, -1, H], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=float))
    cm3 = tm.volume / 1000
    dims = " x ".join(f"{d:.2f}" for d in tm.bounds[1])
    print(f"{name}: qty 1, {len(tm.faces)} tris, {cm3:.2f} cm3, {dims} mm, "
          f"watertight {'yes' if tm.is_watertight else 'NO <-- BAD'}; about {cm3 * 1.27:.0f} g PETG solid.")
    tm.export(os.path.join(HERE, f"{name}.stl"))
    return bool(tm.is_watertight and tm.volume > 0), tm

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


def tray(fluted=True):
    """Open tray, lying on its floor (z = 0 is the underside). Rounded outside corners, a small
    radius where the walls meet the floor, and a half-round thumb scoop cut down into the front wall
    (the y = 0 side) so a fingertip can sweep pieces out. Outside size comes from the drawing script."""
    W, D, H = mm(P.TRAY_W), mm(P.TRAY_D), mm(P.TRAY_H)
    wall = TRAY_WALL if fluted else TRAY_WALL_PLAIN
    outer = CrossSection.square((W, D)).offset(-TRAY_CORNER, quality=SEGMENTS)
    outer = outer.offset(TRAY_CORNER, quality=SEGMENTS)
    inner = CrossSection.square((W - 2 * wall, D - 2 * wall)).translate((wall, wall))
    inner = inner.offset(-(TRAY_CORNER - wall), quality=SEGMENTS)
    inner = inner.offset(TRAY_CORNER - wall, quality=SEGMENTS)
    body = Manifold.extrude(outer, H) - Manifold.extrude(inner, H).translate((0, 0, TRAY_FLOOR))
    # vertical flutes on all four outside walls, between the corner radii; the plinth keeps the first layers plain
    span = lambda L: L - 2 * TRAY_CORNER
    flutes = []
    for L, horizontal, far in ((W, True, D), (D, False, W)):
        n = int(span(L) // FLUTE_PITCH) + 1
        x0 = L / 2 - (n - 1) * FLUTE_PITCH / 2
        for k in range(n):
            t = x0 + k * FLUTE_PITCH
            for side in (0, far):
                off = -(FLUTE_R - FLUTE_DEPTH) if side == 0 else far + (FLUTE_R - FLUTE_DEPTH)
                c = Manifold.cylinder(H - FLUTE_FOOT + 1, FLUTE_R, FLUTE_R, 32).translate((0, 0, FLUTE_FOOT))
                flutes.append(c.translate((t, off, 0) if horizontal else (off, t, 0)))
    if fluted:
        body = body - Manifold.batch_boolean(flutes, OpType.Add)
    # thumb scoop: a sphere-ish dish sunk into the top of the front wall and the floor edge, centred on x
    r = TRAY_SCOOP_R
    scoop = Manifold.sphere(r, SEGMENTS).scale((1.0, 0.9, 0.55)).translate((W / 2, wall / 2, H + r * 0.55 - 9.0))
    return body - scoop


def make_tray(fluted=True):
    name = "puzzle_easel_tray" if fluted else "puzzle_easel_tray_plain"
    tm = to_trimesh(tray(fluted))
    tm.apply_translation(-tm.bounds[0])
    x, y, z = tm.bounds[1]
    usable = P1S_BED - 2 * BED_MARGIN
    assert x <= usable and y <= usable, f"tray {x:.1f} x {y:.1f} mm does not fit a {P1S_BED:.0f} mm bed with a {BED_MARGIN:.0f} mm margin"
    assert abs(x - mm(P.TRAY_W)) < 0.05 and abs(y - mm(P.TRAY_D)) < 0.05 and abs(z - mm(P.TRAY_H)) < 0.05, "tray size drifted from the drawing script"
    cm3 = tm.volume / 1000
    n = P.TRAYS_ACROSS * P.TRAYS_DEEP
    print(f"{name}: qty {n}, {len(tm.faces)} tris, {cm3:.1f} cm3, {x:.1f} x {y:.1f} x {z:.1f} mm "
          f"(bed {P1S_BED:.0f} x {P1S_BED:.0f}, {usable - max(x, y):.0f} mm to spare after a {BED_MARGIN:.0f} mm margin each side), "
          f"watertight {'yes' if tm.is_watertight else 'NO <-- BAD'}; {n} = about {n * cm3 * 1.27:.0f} g PETG solid.")
    tm.export(os.path.join(HERE, f"{name}.stl"))
    render_preview(tm, name)
    return bool(tm.is_watertight and tm.volume > 0)


def main():
    ok = True
    # geometry the finished knuckle depends on
    cheek_t, gap_t = mm(P.CHEEK_T), mm(P.TONGUE_T + 2 * P.TONGUE_FIT)
    assert abs(2 * P.CHEEK_T + P.TONGUE_T + 2 * P.TONGUE_FIT - P.BLOCK_W) < 1e-9, "block width drifted"
    hole_r = mm(2 * P.PIN_R) / 2 + PIN_CLEAR / 2
    wall = mm(P.PIN_D) - hole_r
    assert P.PIN_R * 2 * IN + 0.2 <= 2 * hole_r, "pin hole smaller than the pin"
    assert wall >= 4.0, f"only {wall:.1f} mm of plastic above the pin hole"
    sw = (cheek_t - mm(P.SCREW_CLEAR)) / 2
    assert sw >= 2.4, f"only {sw:.1f} mm of plastic beside a screw hole"
    ok1, cheek = make("puzzle_easel_cheek", cheek_t, 4, f"{wall:.1f} mm of plastic above and around the pin hole, {sw:.1f} mm beside each screw hole.")
    ok2, spacer = make("puzzle_easel_pivot_spacer", gap_t, 1, "Setting jig, not part of the easel.", tail=False)
    ok3, _ = make_rack("puzzle_easel_rack_block_right", False)
    ok4, _ = make_rack("puzzle_easel_rack_block_left", True)
    ok5 = make_tray() and make_tray(False)
    ok &= ok1 and ok2 and ok3 and ok4 and ok5
    notch_wall = mm(P.RACK_H - P.NOTCH_D)
    assert notch_wall >= 15, f"only {notch_wall:.1f} mm of plastic under a notch"
    assert mm(P.RACK_H - P.RELIEF_D) >= 6, "pocket too near the block's bottom"
    assert mm(P.RACK_T) - 2.0 >= 6, "block too thin for its countersink"
    print(f"gap between cheeks {gap_t:.2f} mm = tongue {mm(P.TONGUE_T):.2f} + 2 x {mm(P.TONGUE_FIT):.2f} mm; "
          f"pin {mm(2 * P.PIN_R):.2f} mm in a {2 * hole_r:.2f} mm hole")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
