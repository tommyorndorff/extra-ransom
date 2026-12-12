#!/usr/bin/env python3
"""
Parametric STL generator for the all-printed pickleball paddle
(src/content/docs/docs/woodworking/projects/printed-pickleball-paddle.md).
All dimensions in mm; parts export in print orientation as printed_paddle_*.stl with
previews in previews/. x runs along the paddle from the butt, y across it, z up from the plate.

  head_shell    -- half the head: a solid face skin on the plate, half the honeycomb on top.
                   Two per paddle, the same part: turn one over about the long axis and its
                   cell walls land on the other's.
  handle_half   -- half the handle, tongue included, printed mating face down. Two per paddle,
                   the same part, turned over the same way.
  grip_sleeve   -- TPU: an octagonal tube that slides over the handle.
  edge_guard    -- TPU, optional: a C-shaped bumper that snaps over the head's chamfered edge.
  butt_cap      -- ASA: closes the butt and holds the sleeve on.
  test_coupon   -- a 100 mm square of the head shell, rim, chamfer and vents included. Weld two.
  guard_test    -- 60 mm of the guard's section, to try on a welded coupon's edge.
  grip_test     -- 20 mm of the grip sleeve, to try on the printed handle.

The design numbers mirror tools/woodworking/printed_paddle_drawings.py; main() imports that
script (when the repo layout is present) and checks they agree. It also checks that the
shells mate wall to wall, that the tongue clears its pocket, that everything fits the plate,
and prints the weight budget the page quotes.

The same STLs print in PETG for the glued version; the budget is printed for both.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_printed_paddle_stls.py
"""
import math
import os
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType, OpType

from generate_woodworking_stls import to_trimesh, render_preview, HERE, IN

# -- outline (inches; must match tools/woodworking/printed_paddle_drawings.py) -------------
L_IN, W_IN = 15.0, 8.0
HANDLE_L_IN, HANDLE_W_IN = 5.5, 1.25
R_TIP_IN, R_SHOULDER_IN, R_NECK_IN = 2.5, 1.75, 0.75
TONGUE_D_IN, TONGUE_TIP_W_IN = 2.25, 1.0
GRIP_T_IN, CHAMFER_IN = 1.05, 5 / 16          # bare handle: 1 1/4 wide x 1.05 thick, octagon
RAMP_IN = (4.75, 5.5)                         # handle thins to the head's thickness as the neck widens
SLEEVE_IN = (0.0, 4.25)                        # TPU sleeve covers this much of the handle

# -- head shell (mm) ----------------------------------------------------------------------
SKIN = 1.2                     # solid face, 6 layers at 0.2
HALF_CORE = 6.0                # honeycomb height in each shell; the core is twice this
CELL = 10.0                    # hex cell flat to flat (wall centre to wall centre)
WALL = 0.45                    # one extrusion line
BASE_FLARE = ((0.4, 0.90), (0.4, 0.675))               # at the skin, lowest first
MATE_FLARE = ((0.4, 1.20), (0.2, 0.95), (0.2, 0.70))   # at the welded face, topmost first
RIM = 1.8                      # solid wall round the head and round the tongue pocket
EDGE_CH = 1.2                  # 45 degree chamfer on the face edge (the guard grips it)
POCKET_CLEAR = 0.2             # gap round the tongue, each side, in plan
WELD_GAP = 0.1                 # gap above and below the tongue, filled with slurry
VENT_Z = (2.2, 3.4)            # band above the plate where every cell wall has a window
VENT_D = 1.6                   # window width
MIN_CELL_AREA = 6.0            # mm2: slivers of cell smaller than this print solid
DOWEL_D, DOWEL_DEPTH, BOSS_D = 1.95, 4.0, 7.0          # holes for 1.75 mm filament dowels
BED = 250.0                    # P1S plate is 256 x 256 less the front-left cutter corner

# -- TPU parts ----------------------------------------------------------------------------
SLEEVE_T = 1.6                 # four 0.4 mm lines
SLEEVE_SQUEEZE = 0.15          # sleeve bore this much under the handle, each face
GUARD_BACK, GUARD_LIP, GUARD_REACH = 1.2, 0.8, 1.0     # thickness at the edge, on the face, past the chamfer
CAP_T = 3.0

# -- weights (g/cm3; all est. until weighed) -------------------------------------------------
ASA, TPU = 1.05, 1.20          # Bambu ASA data sheet; Bambu TPU 95A data sheet (the HF grade is not stated)
PETG = 1.28                    # Bambu PETG HF, for the glued PETG version (same STLs)
HANDLE_INFILL, HANDLE_SHELL = 0.15, 1.2    # gyroid fraction; mean solid shell depth, mm
NECK_FROM_IN, NECK_INFILL = 4.5, 0.50      # a slicer modifier from here to the tongue's tip
SLURRY_G = 4.0                 # dried ASA slurry in the welds
EPOXY_G = 8.0                  # PETG version: epoxy film and fillets in the joints

# -- derived ----------------------------------------------------------------------------
L, W = L_IN * IN, W_IN * IN
U0, HW = HANDLE_L_IN * IN, HANDLE_W_IN * IN / 2
R_TIP, R_SH, R_NECK = R_TIP_IN * IN, R_SHOULDER_IN * IN, R_NECK_IN * IN
TONGUE_D, TIP_R = TONGUE_D_IN * IN, TONGUE_TIP_W_IN * IN / 2
TONGUE_W0 = 2 * (HW + R_NECK)
SHELL_T = SKIN + HALF_CORE
HEAD_T = 2 * SHELL_T
GH, CH = GRIP_T_IN * IN / 2, CHAMFER_IN * IN            # grip half-height, chamfer
TONGUE_HALF = HALF_CORE - WELD_GAP
RC = CELL / math.sqrt(3)
ROW = 1.5 * RC
U_REF = U0 + TONGUE_D + 20.0   # a row of cell centres sits here; any value works, both shells share it


def arc(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mirror(pts):
    return pts + [(x, -y) for x, y in reversed(pts)]


def cs(pts):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def circle(x, y, d, n=24):
    return cs([(x + d / 2 * math.cos(2 * math.pi * i / n), y + d / 2 * math.sin(2 * math.pi * i / n)) for i in range(n)])


def union2(items):
    return CrossSection.batch_boolean(list(items), OpType.Add)


def union3(items):
    return Manifold.batch_boolean(list(items), OpType.Add)


def head_half():
    return (arc(U0 + R_SH, -(W / 2 - R_SH), R_SH, 180, 270)
            + arc(L - R_TIP, -(W / 2 - R_TIP), R_TIP, 270, 360))


def head_pts():
    return mirror(head_half())


def tongue_pts(below=0.0):
    """The tongue in plan. With `below`, only the part inside the head, run on below the
    head's bottom edge by that much (for cutting the pocket)."""
    tip = [(U0 + TONGUE_D - TIP_R, -TIP_R)] + arc(U0 + TONGUE_D - TIP_R, 0, TIP_R, -90, 0, 12)
    if below:
        return mirror([(U0 - below, -TONGUE_W0 / 2), (U0, -TONGUE_W0 / 2)] + tip)
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + tip)


def outline_pts():
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + head_half())


def octagon_pts(w, t, c):
    return [(-w / 2 + c, -t / 2), (w / 2 - c, -t / 2), (w / 2, -t / 2 + c), (w / 2, t / 2 - c),
            (w / 2 - c, t / 2), (-w / 2 + c, t / 2), (-w / 2, t / 2 - c), (-w / 2, -t / 2 + c)]


def hex_centres(x0, x1, y0, y1):
    """Pointy ends along x. Symmetric about y = 0, so a shell turned over about the x axis
    puts its walls on the other's."""
    out = []
    for k in range(int((x0 - U_REF) / ROW) - 2, int((x1 - U_REF) / ROW) + 3):
        cx = U_REF + k * ROW
        for j in range(int(y0 / CELL) - 2, int(y1 / CELL) + 3):
            out.append((cx, j * CELL + (CELL / 2 if k % 2 else 0.0)))
    return out


def hex_holes(centres, wall):
    r = (CELL - wall) / math.sqrt(3)
    return CrossSection([[(cx + r * math.cos(math.radians(60 * i)), cy + r * math.sin(math.radians(60 * i)))
                          for i in range(6)] for cx, cy in centres])


def vent_windows(centres):
    """A small circle on the middle of every wall: cuts a window through it."""
    out = []
    for cx, cy in centres:
        for i in range(3):                        # three of the six walls; the neighbours do the rest
            a = math.radians(30 + 60 * i)
            out.append(circle(cx + CELL / 2 * math.cos(a), cy + CELL / 2 * math.sin(a), VENT_D, 8))
    return union2(out)


def wall_at(z):
    """Wall width at height z above the plate (inside the honeycomb)."""
    h = SKIN
    for dh, w in BASE_FLARE:
        if z < h + dh:
            return w
        h += dh
    h = SHELL_T
    for dh, w in MATE_FLARE:
        if z > h - dh:
            return w
        h -= dh
    return WALL


def breaks():
    zs = {0.0, SKIN, SHELL_T, VENT_Z[0], VENT_Z[1], SHELL_T - DOWEL_DEPTH}
    zs |= {EDGE_CH * i / 3 for i in range(1, 3)}
    h = SKIN
    for dh, _ in BASE_FLARE:
        h += dh; zs.add(round(h, 4))
    h = SHELL_T
    for dh, _ in MATE_FLARE:
        h -= dh; zs.add(round(h, 4))
    return sorted(zs)


def shell(region, pocket=None, dowels=(), edge_keep=None, rim_vents=()):
    """A shell over `region`: skin, then rimmed honeycomb, built in bands of constant section.
    `pocket` is left open above the skin, ringed by RIM. `edge_keep` is where the face edge
    is not chamfered (the pocket mouth). `rim_vents` are rectangles cut through the rim in
    the vent band."""
    x0, y0, x1, y1 = region.bounds()
    centres = hex_centres(x0, x1, y0, y1)
    inner = region.offset(-RIM, JoinType.Round)
    if pocket is not None:
        inner = inner - pocket.offset(RIM, JoinType.Round)
    bosses = union2(circle(x, y, BOSS_D) for x, y in dowels) if dowels else None
    if bosses is not None:
        inner = inner - bosses
    holes_d = union2(circle(x, y, DOWEL_D, 16) for x, y in dowels) if dowels else None
    vents = vent_windows(centres) ^ inner
    zs = breaks()
    parts = []
    for z0, z1 in zip(zs, zs[1:]):
        zm = (z0 + z1) / 2
        if zm < SKIN:
            sec = region
            if zm < EDGE_CH:                            # stepped 45 degree chamfer at the face edge
                inset = EDGE_CH - z1 + (z1 - z0) / 2
                sec = region.offset(-inset, JoinType.Round)
                if edge_keep is not None:
                    sec = sec + (edge_keep ^ region)
        else:
            holes = hex_holes(centres, wall_at(zm)) ^ inner
            keep = [h for h in holes.decompose() if h.area() >= MIN_CELL_AREA]
            sec = region - union2(keep) if keep else region
            if pocket is not None:
                sec = sec - pocket
            if VENT_Z[0] <= zm <= VENT_Z[1]:
                sec = sec - vents
                for rv in rim_vents:
                    sec = sec - rv
        if holes_d is not None and zm > SHELL_T - DOWEL_DEPTH:
            sec = sec - holes_d
        parts.append(Manifold.extrude(sec, z1 - z0).translate((0, 0, z0)))
    return union3(parts)


def pocket_cs():
    return cs(tongue_pts(below=5.0)).offset(POCKET_CLEAR, JoinType.Round)


HEAD_DOWELS = [(U0 + TONGUE_D + 1.25 * IN, 0.0), (L - 1.5 * IN, 0.0),
               (U0 + 5.25 * IN, 2.6 * IN), (U0 + 5.25 * IN, -2.6 * IN)]
HANDLE_DOWELS = [(1.0 * IN, 0.0), (3.0 * IN, 0.0), (U0 + 1.0 * IN, 0.0)]


def part_head_shell():
    """Skin down on the textured plate. Print two per paddle."""
    mouth = cs([(U0 - 1, -TONGUE_W0 / 2 - RIM), (U0 + 2 * EDGE_CH, -TONGUE_W0 / 2 - RIM),
                (U0 + 2 * EDGE_CH, TONGUE_W0 / 2 + RIM), (U0 - 1, TONGUE_W0 / 2 + RIM)])
    tip_vent = cs([(L - RIM - 2, -1.0), (L + 2, -1.0), (L + 2, 1.0), (L - RIM - 2, 1.0)])
    return shell(cs(head_pts()), pocket_cs(), HEAD_DOWELS, mouth, [tip_vent])


def part_test_coupon():
    """100 mm square of the head shell. Print four: two pairs to weld."""
    sq = cs([(U_REF, -50), (U_REF + 100, -50), (U_REF + 100, 50), (U_REF, 50)])
    vent = cs([(U_REF + 100 - RIM - 2, -1.0), (U_REF + 102, -1.0), (U_REF + 102, 1.0), (U_REF + 100 - RIM - 2, 1.0)])
    return shell(sq, None, [(U_REF + 50, 30.0), (U_REF + 50, -30.0)], None, [vent])


def along_x(sec, x0, x1):
    """Extrude a (y, z) section along x from x0 to x1."""
    m = Manifold.extrude(sec, x1 - x0)                    # (y, z, x)
    return m.transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def grip_half_cs():
    return cs([(-HW, 0), (HW, 0), (HW, GH - CH), (HW - CH, GH), (-HW + CH, GH), (-HW, GH - CH)])


def part_handle_half():
    """Mating face down. Print two per paddle; join them with filament dowels and slurry."""
    plan = Manifold.extrude(cs(tongue_pts()), 2 * GH + 2)
    r0, r1 = (v * IN for v in RAMP_IN)
    grip = along_x(grip_half_cs(), 0, r0)
    a = along_x(grip_half_cs(), r0, r0 + 0.01)
    b = along_x(cs([(-TONGUE_W0 / 2, 0), (TONGUE_W0 / 2, 0), (TONGUE_W0 / 2, SHELL_T), (-TONGUE_W0 / 2, SHELL_T)]),
                r1 - 0.01, r1)
    ramp = Manifold.batch_hull([a, b]) ^ plan
    box = lambda x0, x1, z: Manifold.cube((x1 - x0, 4 * W, z)).translate((x0, -2 * W, 0))
    neck = plan ^ box(r1, U0, SHELL_T) if r1 < U0 else None
    tongue = plan ^ box(U0, U0 + TONGUE_D + 1, TONGUE_HALF)
    half = union3([p for p in (grip, ramp, neck, tongue) if p is not None])
    holes = union3(Manifold.cylinder(DOWEL_DEPTH, DOWEL_D / 2, DOWEL_D / 2, 16).translate((x, y, 0))
                   for x, y in HANDLE_DOWELS)
    return half - holes


def grip_cs(off=0.0):
    return cs(octagon_pts(2 * HW, 2 * GH, CH)).offset(off, JoinType.Miter, 4.0)


def sleeve(length):
    """TPU tube, printed standing up."""
    inner = grip_cs(-SLEEVE_SQUEEZE)
    return Manifold.extrude(grip_cs(SLEEVE_T - SLEEVE_SQUEEZE) - inner, length)


def part_grip_sleeve():
    return sleeve((SLEEVE_IN[1] - SLEEVE_IN[0]) * IN)


def part_grip_test():
    return sleeve(20.0)


def part_butt_cap():
    """Weld it to the butt end after the sleeve is on. Print wide face down."""
    return Manifold.extrude(grip_cs(SLEEVE_T - SLEEVE_SQUEEZE), CAP_T, 0, 0, (0.93, 0.93))


def guard_section(z):
    """The guard's section at height z (z = 0 and HEAD_T are the two faces), as (r_in, r_out):
    r is measured outward from the head's outline. Inside, it follows the chamfered edge and
    reaches GUARD_REACH onto each face as a lip GUARD_LIP thick; outside, the corners are
    45 degrees, so the ring prints flat without supports."""
    T, c, g = HEAD_T, EDGE_CH, GUARD_LIP
    if z < 0 or z > T:
        r_in = -c - GUARD_REACH
    else:
        r_in = max(-c + min(z, T - z), -c) if min(z, T - z) < c else 0.0
    r_out = min(GUARD_BACK, -c + 0.3 + min(z + g, T + g - z))
    return r_in, r_out


def guard_rings(path_cs, step=0.2):
    """Stack of rings, one print layer each, following `path_cs`'s outline."""
    parts, z = [], -GUARD_LIP
    while z < HEAD_T + GUARD_LIP - 1e-6:
        r_in, r_out = guard_section(z + step / 2)
        ring = path_cs.offset(r_out, JoinType.Round) - path_cs.offset(r_in, JoinType.Round)
        parts.append(Manifold.extrude(ring, step).translate((0, 0, z + GUARD_LIP)))
        z += step
    return union3(parts)


def part_edge_guard():
    """TPU, optional. Lies flat; it runs round the tip from one side of the neck to the other."""
    cut = Manifold.cube((60, TONGUE_W0 + 2.0, 100)).translate((U0 - 50, -(TONGUE_W0 + 2.0) / 2, -10))
    return guard_rings(cs(head_pts())) - cut


def part_guard_test():
    """60 mm of the guard's section, on a straight edge."""
    sq = cs([(0, -60), (100, -60), (100, 60), (0, 60)])
    keep = Manifold.cube((60, 20, 100)).translate((20, 50, -10))
    return guard_rings(sq) ^ keep


PARTS = {
    "printed_paddle_head_shell":  (part_head_shell, 2),
    "printed_paddle_handle_half": (part_handle_half, 2),
    "printed_paddle_grip_sleeve": (part_grip_sleeve, 1),
    "printed_paddle_edge_guard":  (part_edge_guard, 1),
    "printed_paddle_butt_cap":    (part_butt_cap, 1),
    "printed_paddle_test_coupon": (part_test_coupon, 4),
    "printed_paddle_guard_test":  (part_guard_test, 1),
    "printed_paddle_grip_test":   (part_grip_test, 1),
}
TPU_PARTS = {"printed_paddle_grip_sleeve", "printed_paddle_edge_guard",
             "printed_paddle_guard_test", "printed_paddle_grip_test"}


def flip(m, z_mid):
    """Turn a part over about the long axis, so its top face sits on z_mid."""
    return m.transform([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 2 * z_mid]])


def poly_area(pts):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2


def octagon_girth(w, t, c):
    pts = octagon_pts(w, t, c)
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:] + pts[:1]))


def check_against_drawings():
    tools = os.path.join(HERE, "..", "..", "..", "tools", "woodworking")
    if not os.path.isdir(tools):
        return
    sys.path.insert(0, tools)
    import printed_paddle_drawings as d
    for name, mine, theirs in [
            ("length", L_IN, d.L), ("width", W_IN, d.W), ("handle length", HANDLE_L_IN, d.HANDLE_L),
            ("handle width", HANDLE_W_IN, d.HANDLE_W), ("grip thickness", GRIP_T_IN, d.GRIP_T),
            ("chamfer", CHAMFER_IN, d.CHAMFER), ("skin", SKIN, d.SKIN_MM), ("half core", HALF_CORE, d.HALF_CORE_MM),
            ("cell", CELL, d.CELL_MM), ("wall", WALL, d.WALL_MM), ("rim", RIM, d.RIM_MM),
            ("tongue", TONGUE_D_IN, d.TONGUE_D), ("ramp", sum(RAMP_IN), sum(d.RAMP)),
            ("sleeve", sum(SLEEVE_IN), sum(d.SLEEVE)), ("sleeve wall", SLEEVE_T, d.SLEEVE_T_MM),
            ("head area", poly_area(head_pts()) / IN ** 2, d.area(d.head())),
            ("tongue area", poly_area(tongue_pts()) / IN ** 2, d.area(d.tongue())),
            ("outline area", poly_area(outline_pts()) / IN ** 2, d.area(d.outline()))]:
        tol = 0.05 if name.endswith("area") else 1e-6
        assert abs(mine - theirs) < tol, f"{name}: STL script {mine} vs drawings {theirs} -- re-sync the numbers"
    print("outline, tongue, layup and handle section agree with the drawings")


def fit_check(meshes, mans):
    problems = []
    for name, tm in meshes.items():
        dx, dy, dz = tm.bounds[1] - tm.bounds[0]
        if max(dx, dy) > BED or dz > BED:
            problems.append(f"{name} is {dx:.0f} x {dy:.0f} x {dz:.0f} mm: too big for the plate")
    a = mans["printed_paddle_head_shell"]
    b = flip(a, SHELL_T)
    if (a ^ b).volume() > 1.0:
        problems.append("the two head shells overlap")
    top = a.slice(SHELL_T - 0.05)
    bot = b.slice(SHELL_T + 0.05)
    match = (top ^ bot).area() / top.area()
    if match < 0.97:
        problems.append(f"the shells' welded faces only {match:.0%} coincide")
    head = a + b
    h = mans["printed_paddle_handle_half"]
    handle = h.translate((0, 0, SHELL_T)) + flip(h, 0).translate((0, 0, SHELL_T))
    clash = (head ^ handle).volume()
    if clash > 1.0:
        problems.append(f"the tongue does not clear its pocket ({clash:.1f} mm3 overlap)")
    hb = handle.bounding_box()
    if abs((hb[5] - hb[2]) - 2 * GH) > 0.01:
        problems.append("the handle halves do not make the grip thickness")
    return problems, match


def infilled(mesh, infill, rigid=ASA):
    v = mesh.volume / 1000
    shell_v = min(v, mesh.area * HANDLE_SHELL / 1000)
    return (shell_v + infill * (v - shell_v)) * rigid


def grams(name, mesh, rigid=ASA):
    """Estimated mass of one part. The handle halves print with walls and sparse infill,
    denser from NECK_FROM_IN to the tongue's tip."""
    if name == "printed_paddle_handle_half":
        h = part_handle_half()
        cut = Manifold.cube((NECK_FROM_IN * IN, 4 * W, 100)).translate((0, -2 * W, -10))
        return infilled(to_trimesh(h ^ cut), HANDLE_INFILL, rigid) + infilled(to_trimesh(h - cut), NECK_INFILL, rigid)
    return mesh.volume / 1000 * (TPU if name in TPU_PARTS else rigid)


def budget(meshes, mans):
    """Weight and balance, every figure an estimate until a paddle is on the scale. Printed
    for the ASA version (slurry welds) and the PETG version (glued with epoxy)."""
    cx = lambda n: to_trimesh(mans[n]).center_mass[0]          # parts built in paddle coordinates
    s0, s1 = (v * IN for v in SLEEVE_IN)
    for mat, rigid, joint, joint_g in (("ASA", ASA, "dried slurry in the welds", SLURRY_G),
                                       ("PETG", PETG, "epoxy in the joints", EPOXY_G)):
        gr = lambda n: grams(n, meshes[n], rigid)
        rows = [(f"{mat} head shells, two", 2 * gr("printed_paddle_head_shell"), cx("printed_paddle_head_shell")),
                (f"{mat} handle halves, two ({HANDLE_INFILL:.0%} gyroid, {NECK_INFILL:.0%} at the neck)",
                 2 * gr("printed_paddle_handle_half"), cx("printed_paddle_handle_half")),
                ("TPU grip sleeve", gr("printed_paddle_grip_sleeve"), (s0 + s1) / 2),
                (f"{mat} butt cap", gr("printed_paddle_butt_cap"), -CAP_T / 2),
                (joint, joint_g, U0),
                ("TPU edge guard (optional)", gr("printed_paddle_edge_guard"), cx("printed_paddle_edge_guard"))]
        print(f"\nweight budget, {mat} version (est.; {mat} {rigid}, TPU {TPU} g/cm3):")
        for n, g, _ in rows:
            print(f"  {n:<50} {g:6.1f} g")
        for label, rs in (("without the guard", rows[:-1]), ("with the guard", rows)):
            t = sum(g for _, g, _ in rs)
            bal = sum(g * x for _, g, x in rs) / t
            print(f"  {label:<50} {t:6.1f} g = {t / 28.35:.1f} oz; balance {bal / IN:.1f} in from the butt")
        spool = {"rigid": 0.0, "TPU": 0.0}
        for n, (_, qty) in PARTS.items():
            per_paddle = n in ("printed_paddle_head_shell", "printed_paddle_handle_half", "printed_paddle_grip_sleeve",
                               "printed_paddle_edge_guard", "printed_paddle_butt_cap")
            spool["TPU" if n in TPU_PARTS else "rigid"] += gr(n) * qty * (2 if per_paddle else 1)
        print(f"  filament for two paddles and the test pieces: {mat} {spool['rigid']:.0f} g, TPU {spool['TPU']:.0f} g")
    bare = octagon_girth(2 * HW, 2 * GH, CH) / IN
    print(f"\ngrip: bare {bare:.2f} in round, with the sleeve {bare + 2 * math.pi * SLEEVE_T / IN:.2f} in")
    print(f"honeycomb relative density 2t/s = {2 * WALL / CELL:.3f}")


def render_plan(man, name, z):
    """Plan-view preview of a honeycomb part, cut at height z."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    verts, codes = [], []
    for poly in man.slice(z).to_polygons():
        pts = [tuple(p) for p in poly]
        verts += pts + [pts[0]]
        codes += [Path.MOVETO] + [Path.LINETO] * (len(pts) - 1) + [Path.CLOSEPOLY]
    v = np.array(verts)
    v = np.column_stack([v[:, 1], v[:, 0]])
    span = (v.max(0) - v.min(0)).max()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.add_patch(PathPatch(Path(v, codes), facecolor="#5b6770", edgecolor="none"))
    c = (v.max(0) + v.min(0)) / 2
    ax.set_xlim(c[0] - span * 0.55, c[0] + span * 0.55); ax.set_ylim(c[1] - span * 0.55, c[1] + span * 0.55)
    ax.set_aspect("equal"); ax.set_axis_off()
    fig.savefig(os.path.join(HERE, "previews", f"{name}.png"), dpi=110, bbox_inches="tight", transparent=True)
    plt.close(fig)


def main():
    check_against_drawings()
    print(f"{'part':<28} {'qty':>3} {'tris':>7} {'vol cm3':>8}  {'bbox (mm)':<24} watertight")
    ok, meshes, mans = True, {}, {}
    for name, (fn, qty) in PARTS.items():
        man = fn()
        mans[name] = man
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        meshes[name] = tm
        dims = " x ".join(f"{v:.1f}" for v in (tm.bounds[1] - tm.bounds[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<28} {qty:>3} {len(tm.faces):>7} {tm.volume / 1000:>8.1f}  {dims:<24} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        if name.endswith(("head_shell", "test_coupon")):
            render_plan(man, name, (VENT_Z[0] + VENT_Z[1]) / 2)
        else:
            render_preview(tm, name)
    problems, match = fit_check(meshes, mans)
    print(f"\nwelded faces coincide over {match:.1%} of the shell's top")
    for p in problems:
        print("FIT:", p)
    budget(meshes, mans)
    good = ok and not problems
    print("\nAll parts watertight, fit check clean." if good else "\nSOME PARTS FAILED VALIDATION")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
