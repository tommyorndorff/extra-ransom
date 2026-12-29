#!/usr/bin/env python3
"""
Parametric STL generator for a 3D-printed Garrison-style rod binder.

Architecture follows E. Garrison's binder as documented in Chris Bogart's
"Unlocking the Mysteries of the Garrison Binder" (see garrison-binder page):
a vertical face board hung from a 1x4 rail on the front edge of the bench, a
cradle with a gap for the drive belt, guide wheels + drive wheel on the face,
a weight riding the belt's slack loop, and a disc-drag cord tensioner.

Every rotating part takes two 608 bearings (8 x 22 x 7 mm skateboard
bearings). All mounting holes, counterbores, hex pockets, and adjustment
slots are printed in place - no post-print drilling.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_binder_stls.py
               python3 generate_binder_assembly.py   (clash checks + views)
Output:        ./<part>.stl + ./previews/<part>.png next to this script.

Tune the PARAMETERS block for your hardware (bearing fit, trough, belt)
and re-run.
"""
import math
import os
import numpy as np
from manifold3d import Manifold, CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

SEG = 128          # circular segments for wheels
SEG_SM = 64        # circular segments for small features

# ──────────────────────────────────────────────────────────────────────────
# PARAMETERS - tune for your hardware, then re-run
# ──────────────────────────────────────────────────────────────────────────

BOARD_T = 18.0          # face board thickness (3/4" ply = 18-19; measure yours)

# 608 bearing (8 x 22 x 7). POCKET_D is a light press fit for a well-tuned
# FDM printer; if bearings fall out, reduce to 22.05; if they won't seat,
# raise to 22.25.
BEARING_OD = 22.0
POCKET_D = 22.15
POCKET_DEPTH = 7.1
WHEEL_BORE = 16.0       # clearance bore between pockets (clears inner race)
AXLE_D = 8.0            # M8 axles
HOLE_M8 = 8.4
HOLE_M5 = 5.5
HOLE_M4 = 4.5
HOLE_M4_TAP = 3.6       # self-tap pilot for M4 screws
CB_M4 = 8.8             # counterbore for M4 pan/button head
CB_M5 = 12.0            # counterbore for M5 head (fits an 8 mm socket too)
CRANK_BCD_R = 17.5      # crank bolt circle radius on the drive wheel face
HEX_M5_AF = 8.3         # across-flats pocket for M5 nut / hex head (8.0 nominal)

# Belt: 1/8" (3.2 mm) hollow-braid line, spliced into a loop. A full turn round
# the rod puts two strands side by side in the cradle gap, so a fatter belt
# needs a wider gap (generate_binder_assembly.py checks it).
BELT_D = 3.2
GROOVE_DEPTH = 7.5      # deep groove per the Garrison article
GROOVE_ROOT_W = 2.0     # flat at groove root
GROOVE_HALF_ANGLE = 45  # 90 deg included V: flanks print support-free at 45 deg

# Wheels
DRIVE_OD = 64.0
IDLER_OD = 40.0
WHEEL_W = 20.0

# Cradle (~1" trough per the article)
TROUGH_R = 12.7          # 1" diameter rod trough
CRADLE_LEN = 30.0        # each block's length along the rod axis
CRADLE_GAP = 11.0        # starting belt gap between the blocks (set at assembly)
CRADLE_LAND = 2.0        # slab left under the trough at the gap face
# Belt plane offset: wheels stand off the board front face by a washer
# (2 mm), so the groove centre sits WASHER + WHEEL_W/2 in front of the face.
WASHER_T = 2.0
BELT_PLANE = WASHER_T + WHEEL_W / 2      # 12.0 mm in front of board face
TROUGH_Z = -14.0                         # trough bottom, below the bench top (z = 0)

# Feed brackets (article: 1-3/4" trough, bottoms level with cradle trough)
FEED_TROUGH_R = 22.25    # 1.75" diameter

# ──────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def cyl_z(h, d, seg=SEG_SM):
    """Cylinder along +Z from z=0."""
    return Manifold.cylinder(h, d / 2, d / 2, seg)

def cyl_x(h, d, seg=SEG_SM):
    """Cylinder along +X from x=0."""
    return cyl_z(h, d, seg).rotate((0, 90, 0))

def cyl_y(h, d, seg=SEG_SM):
    """Cylinder along +Y from y=0."""
    return cyl_z(h, d, seg).rotate((-90, 0, 0))

def hex_pocket_y(depth, af, seg_rot=0):
    """Hex prism along +Y from y=0, af = across flats."""
    r = af / 2 / math.cos(math.radians(30))
    h = Manifold.cylinder(depth, r, r, 6).rotate((-90, 0, seg_rot))
    return h

def slot_y(x0, x1, z_c, hole_d, y0, y1):
    """Slot along X (elongated hole), bored through in Y from y0 to y1."""
    l = y1 - y0
    a = cyl_y(l, hole_d).translate((x0, y0, z_c))
    b = cyl_y(l, hole_d).translate((x1, y0, z_c))
    mid = box(x0, x1, y0, y1, z_c - hole_d / 2, z_c + hole_d / 2)
    return a + b + mid

# ──────────────────────────────────────────────────────────────────────────
# Wheels
# ──────────────────────────────────────────────────────────────────────────

def belt_groove_cutter(rim_r, z_center):
    """Revolved V-groove cutter: 90 deg included, flat root, deep flanges."""
    t = math.tan(math.radians(GROOVE_HALF_ANGLE))
    root_r = rim_r - GROOVE_DEPTH
    over = 2.0                       # cutter extends past the rim
    hw_root = GROOVE_ROOT_W / 2
    hw_rim = hw_root + (GROOVE_DEPTH + over) * t
    prof = CrossSection([[
        (root_r, z_center - hw_root),
        (rim_r + over, z_center - hw_rim),
        (rim_r + over, z_center + hw_rim),
        (root_r, z_center + hw_root),
    ]])
    return prof.revolve(SEG)

def bearing_pockets(width):
    """Two 608 pockets w/ 0.8mm lead-in chamfers + clearance bore between."""
    pr = POCKET_D / 2
    cut = cyl_z(POCKET_DEPTH + 0.01, POCKET_D, SEG).translate((0, 0, -0.005))
    cut += Manifold.cylinder(0.8, pr + 0.8, pr, SEG)            # bottom chamfer
    top = cyl_z(POCKET_DEPTH + 0.01, POCKET_D, SEG) \
        .translate((0, 0, width - POCKET_DEPTH - 0.005))
    top += Manifold.cylinder(0.8, pr, pr + 0.8, SEG) \
        .translate((0, 0, width - 0.8))
    bore = cyl_z(width + 2, WHEEL_BORE, SEG).translate((0, 0, -1))
    return cut + top + bore

def make_wheel(od, width, crank_holes=False):
    r = od / 2
    w = Manifold.cylinder(width, r, r, SEG)
    w -= belt_groove_cutter(r, width / 2)
    w -= bearing_pockets(width)
    if crank_holes:
        # M4 self-tap pilots: the crank screws thread 17 mm into the wheel
        # from the arm side, so nothing protrudes from the wheel's back face
        # (which spins 2 mm in front of the board).
        for i in range(4):
            a = math.radians(90 * i)          # 0/90/180/270: opposite pairs
            x, y = CRANK_BCD_R * math.cos(a), CRANK_BCD_R * math.sin(a)
            w -= cyl_z(width + 2, HOLE_M4_TAP).translate((x, y, -1))
    return w

def part_drive_wheel():
    return make_wheel(DRIVE_OD, WHEEL_W, crank_holes=True)

def part_idler_wheel():
    return make_wheel(IDLER_OD, WHEEL_W)

def part_bearing_spacer():
    """Inner-race spacer: clamps between the two bearings' inner races so
    the axle nut can be fully tightened without pinching the outer races."""
    web = WHEEL_W - 2 * POCKET_DEPTH
    length = web + 0.3
    return cyl_z(length, 11.0, SEG_SM) - cyl_z(length + 2, 8.4, SEG_SM).translate((0, 0, -1))


# ──────────────────────────────────────────────────────────────────────────
# Cradle block (print 2): screwed flat to the face board with two #8 wood
# screws in slots, so the pair slides to set the belt gap. Trough axis sits
# BELT_PLANE (12 mm) in front of the board so the rod is centred in the belt
# plane; the board itself closes the top of the trough's back wall. Forward of
# the back plate, both ends are cut back at 45 degrees to a thin land under
# the trough, so the front belt strand can lean away from vertical (the
# article's first-wheel rule) without scraping.
#
# Part frame: X = rod axis (0..CRADLE_LEN), Y = 0 at the board's front face,
# Z = 0 at the trough bottom.
# ──────────────────────────────────────────────────────────────────────────

CRADLE_BACK = 10.0                    # back plate thickness
CRADLE_DROP = 48.0                    # back plate below the trough bottom
CRADLE_SCREWS = (-22.0, -38.0)        # screw heights
CRADLE_SLIDE = 4.5                    # slot travel each way

def part_cradle_block():
    front = BELT_PLANE + TROUGH_R + 4.3
    leg = CRADLE_LEN / 2 - 2.7        # leaves a 5.4 mm foot between the reliefs
    m = box(0, CRADLE_LEN, 0, CRADLE_BACK, -CRADLE_DROP, TROUGH_R - 6)
    m += box(0, CRADLE_LEN, 0, front, -CRADLE_LAND - leg, TROUGH_R - 6)
    m += box(0, CRADLE_LEN, BELT_PLANE, front, 0, TROUGH_R)
    m -= cyl_x(CRADLE_LEN + 4, TROUGH_R * 2, SEG).translate((-2, BELT_PLANE, TROUGH_R))
    tri = CrossSection([[(-1, -CRADLE_LAND + 1), (-1, -CRADLE_LAND - leg - 1),
                         (leg + 1, -CRADLE_LAND - leg - 1)]])
    relief = tri.extrude(front - CRADLE_BACK + 1).rotate((90, 0, 0)) \
        .translate((0, front + 1, 0))
    m -= relief
    m -= relief.mirror((1, 0, 0)).translate((CRADLE_LEN, 0, 0))
    x0, x1 = CRADLE_LEN / 2 - CRADLE_SLIDE, CRADLE_LEN / 2 + CRADLE_SLIDE
    for z in CRADLE_SCREWS:
        m -= slot_y(x0, x1, z, HOLE_M4, -1, CRADLE_BACK + 1)
        m -= slot_y(x0, x1, z, CB_M4, CRADLE_BACK - 4, CRADLE_BACK + 1)
    return m

# ──────────────────────────────────────────────────────────────────────────
# Feed bracket (print 4): screwed to the front of the rail, trough bottom
# level with the cradle's. Upright slots give +/-2.5 mm for lining up.
# Part frame: X = rod axis, Y = 0 at the rail's front face, Z = 0 bench top.
# ──────────────────────────────────────────────────────────────────────────

FEED_W = 30.0
FEED_H = 84.0
FEED_PLATE = 8.0
FEED_Y = BOARD_T + BELT_PLANE         # rod axis in front of the rail
FEED_SCREWS = ((FEED_W / 2, -44.0), (8.0, -74.0), (FEED_W - 8.0, -74.0))

def part_feed_bracket():
    front = FEED_Y + FEED_TROUGH_R + 3.0
    zt = TROUGH_Z
    prof = CrossSection([[(0, -FEED_H), (FEED_PLATE, -FEED_H), (FEED_PLATE, zt - 48),
                          (front, zt - 6), (front, 0), (0, 0)]])
    m = prof.extrude(FEED_W).rotate((90, 0, 90))
    m -= cyl_x(FEED_W + 4, FEED_TROUGH_R * 2, SEG).translate((-2, FEED_Y, zt + FEED_TROUGH_R))
    for x, z in FEED_SCREWS:
        for d, y0 in ((HOLE_M4, -1), (9.5, 4.0)):         # wide part reaches the front
            m -= Manifold.batch_hull([cyl_y(front + 2 - y0, d).translate((x, y0, z + dz))
                                      for dz in (-2.5, 2.5)])
    return m

# ──────────────────────────────────────────────────────────────────────────
# Crank: arm bolts to the drive wheel face (2 of the 4 M4 holes), free-
# spinning printed grip on an M5 bolt at the end.
# ──────────────────────────────────────────────────────────────────────────

def part_crank_arm():
    hub = cyl_z(8.0, 56.0, SEG)
    arm = box(20, 80, -10, 10, 0, 8.0)
    boss = cyl_z(8.0, 24.0, SEG_SM).translate((80, 0, 0))
    m = hub + arm + boss
    m -= cyl_z(10, 24.0, SEG_SM).translate((0, 0, -1))          # axle clearance
    # two clearance holes matching opposite pilots on the wheel's bolt circle
    for x in (-CRANK_BCD_R, CRANK_BCD_R):
        m -= cyl_z(10, HOLE_M4).translate((x, 0, -1))
    m -= cyl_z(10, HOLE_M5 - 0.2).translate((80, 0, -1))        # handle bolt
    return m

def part_crank_grip():
    m = cyl_z(32.0, 22.0, SEG)
    m -= cyl_z(34, 5.8, SEG_SM).translate((0, 0, -1))           # spins on M5
    return m


# ──────────────────────────────────────────────────────────────────────────
# Weight hanger: two identical plates make a fork round the weight pulley
# (M8 axle on top, M5 cross bolt below). The jar hangs from the waisted
# spacer on the cross bolt, in the belt plane, so the pulley hangs square.
# ──────────────────────────────────────────────────────────────────────────

HANGER_T = 6.0
HANGER_L = 62.0                                   # axle to cross bolt
HANGER_IN = WHEEL_W + 2 * WASHER_T                # between the plates

def part_weight_hanger():
    T = HANGER_T
    m = box(-10, 10, 0, T, 0, HANGER_L)
    m += cyl_y(T, 28.0, SEG_SM).translate((0, 0, HANGER_L))
    m += cyl_y(T, 20.0, SEG_SM)
    m -= cyl_y(T + 2, HOLE_M8).translate((0, -1, HANGER_L))
    m -= cyl_y(T + 2, HOLE_M5).translate((0, -1, 0))
    return m

def part_hanger_spacer():
    h, r_end, r_mid = HANGER_IN, 9.0, 5.0
    c = r_end - r_mid                             # 45 deg flanks, no supports
    prof = CrossSection([[(0, 0), (r_end, 0), (r_end, 3), (r_mid, 3 + c),
                          (r_mid, h - 3 - c), (r_end, h - 3), (r_end, h), (0, h)]])
    return prof.revolve(SEG) - cyl_z(h + 2, HOLE_M5).translate((0, 0, -1))

# ──────────────────────────────────────────────────────────────────────────
# Cord tensioner: disc drag. M5 bolt captive in the base, cord runs between
# two discs, knob (captive M5 nut) sets drag. Add a light spring or a stack
# of rubber washers between knob and outer disc for smooth adjustment.
# ──────────────────────────────────────────────────────────────────────────

def part_tensioner_base():
    m = box(0, 40, 0, 12, 0, 30)
    m -= cyl_y(14, HOLE_M5).translate((20, -1, 15))
    m -= hex_pocket_y(4.0, HEX_M5_AF).translate((20, -0.01, 15))   # captive head
    for x in (6, 34):
        m -= cyl_y(14, HOLE_M4).translate((x, -1, 15))
        m -= cyl_y(5, CB_M4).translate((x, 8.0, 15))
    return m

def part_tensioner_disc():
    m = cyl_z(4.0, 32.0, SEG)
    m -= cyl_z(6, HOLE_M5).translate((0, 0, -1))
    return m

def part_tensioner_knob():
    m = cyl_z(14.0, 26.0, SEG)
    for i in range(9):
        a = math.radians(40 * i)
        m -= cyl_z(16, 6.0, SEG_SM).translate((14.5 * math.cos(a), 14.5 * math.sin(a), -1))
    m -= cyl_z(16, HOLE_M5).translate((0, 0, -1))
    hexr = HEX_M5_AF / 2 / math.cos(math.radians(30))
    m -= Manifold.cylinder(4.5, hexr, hexr, 6).translate((0, 0, 14.0 - 4.5))
    return m


# ──────────────────────────────────────────────────────────────────────────
# Cord eye (print 2): a post on a foot, screwed down to the cord deck. The
# eye is flared both ends because the cord enters and leaves at an angle.
# ──────────────────────────────────────────────────────────────────────────

EYE_T = 14.0
EYE_Z = 28.0                                      # eye above the deck

def part_cord_eye():
    m = box(-20, 20, 0, EYE_T, 0, 7)
    m += box(-7, 7, 0, EYE_T, 0, EYE_Z)
    m += cyl_y(EYE_T, 14.0, SEG_SM).translate((0, 0, EYE_Z))
    m -= cyl_x(16, 4.0, SEG_SM).translate((-8, EYE_T / 2, EYE_Z))
    flare = Manifold.cylinder(3.01, 2.0, 5.0, SEG_SM).rotate((0, 90, 0))
    m -= flare.translate((4, EYE_T / 2, EYE_Z))
    m -= flare.mirror((1, 0, 0)).translate((-4, EYE_T / 2, EYE_Z))
    for x in (-13.5, 13.5):
        m -= cyl_z(9, HOLE_M4).translate((x, EYE_T / 2, -1))
        m -= cyl_z(5, CB_M4).translate((x, EYE_T / 2, 4))
    return m

# ──────────────────────────────────────────────────────────────────────────
# Spool base: screwed to the cord deck. An M8 x 80 bolt, head captive
# underneath, is the peg; the spool stands still and the cord comes off over
# its end, up to a loop bent in a 1/8" brass rod that stands in the side boss.
# ──────────────────────────────────────────────────────────────────────────

HEX_M8_AF = 13.4                                  # M8 hex head (13.0 nominal)
ROD_BOSS_R = 44.0                                 # brass rod from the peg
BRASS_D = 3.2

def part_spool_base():
    m = cyl_z(12.0, 70.0, SEG)
    m += box(-ROD_BOSS_R, 0, -7, 7, 0, 12) + cyl_z(30.0, 14.0).translate((-ROD_BOSS_R, 0, 0))
    m -= cyl_z(28, BRASS_D + 0.2).translate((-ROD_BOSS_R, 0, 5))
    m -= cyl_z(14, HOLE_M8).translate((0, 0, -1))
    hexr = HEX_M8_AF / 2 / math.cos(math.radians(30))
    m -= Manifold.cylinder(6.01, hexr, hexr, 6).translate((0, 0, -0.01))
    for i in range(3):
        a = math.radians(120 * i)
        x, y = 26 * math.cos(a), 26 * math.sin(a)
        m -= cyl_z(14, HOLE_M4).translate((x, y, -1))
        m -= cyl_z(6, CB_M4).translate((x, y, 7.0))
    return m

# ──────────────────────────────────────────────────────────────────────────
# Build, validate, export
# ──────────────────────────────────────────────────────────────────────────

PARTS = {
    "drive_wheel":     (part_drive_wheel,     1),
    "idler_wheel":     (part_idler_wheel,     4),
    "bearing_spacer":  (part_bearing_spacer,  5),
    "cradle_block":    (part_cradle_block,    2),
    "feed_bracket":    (part_feed_bracket,    4),
    "crank_arm":       (part_crank_arm,       1),
    "crank_grip":      (part_crank_grip,      1),
    "weight_hanger":   (part_weight_hanger,   2),
    "hanger_spacer":   (part_hanger_spacer,   1),
    "tensioner_base":  (part_tensioner_base,  1),
    "tensioner_disc":  (part_tensioner_disc,  2),
    "tensioner_knob":  (part_tensioner_knob,  1),
    "cord_eye":        (part_cord_eye,        2),
    "spool_base":      (part_spool_base,      1),
}

# STLs are exported pre-rotated into print orientation: import and slice,
# no manual rotation and no supports needed.
#   cradle_block -> lies on its flat side face
#   feed_bracket -> lies on its side, so the layers run along the arm
#   plate parts (hanger, cord eye) -> lie flat
PRINT_ORIENT = {
    "cradle_block":   (0, 90, 0),
    "weight_hanger":  (-90, 0, 0),
    "cord_eye":       (-90, 0, 0),
    "feed_bracket":   (0, 90, 0),
    "tensioner_base": (-90, 0, 0),
}


def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(
        vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
        faces=np.asarray(mesh.tri_verts, dtype=np.int64),
        process=True,
    )


def render_preview(tm, name):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(projection="3d")
    tris = tm.vertices[tm.faces]
    pc = Poly3DCollection(tris, facecolor="#4a90d9", edgecolor="none", alpha=1.0)
    # simple lambert shading
    n = tm.face_normals
    light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
    lum = np.clip(n @ light, 0, 1) * 0.7 + 0.3
    pc.set_facecolor(np.column_stack([lum * 0.29, lum * 0.56, lum * 0.85, np.ones_like(lum)]))
    ax.add_collection3d(pc)
    lo, hi = tm.bounds
    c, r = (lo + hi) / 2, (hi - lo).max() / 2 * 1.1
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_axis_off(); ax.view_init(elev=28, azim=-55)
    fig.tight_layout(pad=0)
    fig.savefig(os.path.join(PREVIEW_DIR, f"{name}.png"), dpi=110,
                bbox_inches="tight", transparent=True)
    plt.close(fig)


def main():
    print(f"{'part':<16} {'tris':>6} {'vol cm3':>8} {'genus':>5}  "
          f"{'bbox (mm)':<26} watertight")
    ok = True
    for name, (fn, qty) in PARTS.items():
        man = fn()
        if name in PRINT_ORIENT:
            man = man.rotate(PRINT_ORIENT[name])
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])          # rest on the build plate
        bb = tm.bounds
        dims = " x ".join(f"{d:.1f}" for d in (bb[1] - bb[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<16} {len(tm.faces):>6} {tm.volume/1000:>8.1f} "
              f"{man.genus():>5}  {dims:<26} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    print("\nAll parts watertight." if ok else "\nSOME PARTS FAILED VALIDATION")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
