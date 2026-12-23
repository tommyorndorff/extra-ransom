#!/usr/bin/env python3
"""
Parametric STL generator for the grow-light shutter's servo drive. All dimensions in mm.

  shutter_shoe.stl     slips over the end of the driven slat; its D-shaft passes through the stile
  shutter_coupler.stl  D-socket on the shaft, bolted to a round 25T servo horn
  shutter_bracket.stl  holds the servo outside the stile, in line with the pivot

The numbers come from tools/woodworking/light_shutter_drawings.py, which this script imports, so
it needs the repo layout. Measure your servo and horn, change them there, and run both.

Print as exported. PETG, 5 walls. The shoe stands on its slat end, the coupler on its disc, the
bracket on its servo plate. No supports.

Requirements:  pip install manifold3d trimesh numpy scipy networkx
Usage:         python3 generate_light_shutter_stls.py
"""
import math
import os
import sys
from manifold3d import Manifold, CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import light_shutter_drawings as C                                  # noqa: E402
from generate_cr_box_stls import box, to_trimesh    # noqa: E402

SLAT_T = C.SLAT_T * 25.4
SOCKET_CLR = 0.15          # per side, coupler on shaft
M3, M4 = 3.4, 4.4          # clearance holes
FOOT = 14.0                # bracket foot width
PLATE = 4.0                # servo plate and walls
BODY_CLR = 0.5             # servo body cut-out, per side


def cyl(d, z0, z1, x=0.0, y=0.0):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, 64).translate((x, y, z0))


def d_shaft(d, flat, z0, z1):
    return cyl(d, z0, z1) - box(flat, d, -d, d, z0 - 1, z1 + 1)


def shoe():
    """z up along the slat's axis; the slat enters from below. x = slat width, y = its thickness."""
    ty = SLAT_T / 2 + C.SHOE_CLR
    top = C.SHOE_IN + C.SHOE_END
    b = box(-C.SHOE_W / 2, C.SHOE_W / 2, -ty - C.SHOE_WALL, ty + C.SHOE_WALL, 0, top)
    b -= box(-C.SHOE_W, C.SHOE_W, -ty, ty, -1, C.SHOE_IN)
    for x in (-15, 15):
        b -= cyl(M3, -30, 30).rotate((90, 0, 0)).translate((x, 0, C.SHOE_IN / 2))
    round_part = cyl(C.SHAFT_D, top - 1, top + C.SHAFT_L)
    flat_from = top + C.SHAFT_L - C.SOCKET_D           # round in the stile, D only in the coupler
    return b + round_part - box(C.SHAFT_FLAT, 20, -20, 20, flat_from, top + C.SHAFT_L + 1)


def coupler():
    """Disc down (against the horn), socket up."""
    od = C.COUP_OD
    b = cyl(od, 0, C.DISC_T + C.SOCKET_D)
    b -= d_shaft(C.SHAFT_D + 2 * SOCKET_CLR, C.SHAFT_FLAT + SOCKET_CLR, C.DISC_T, C.DISC_T + C.SOCKET_D + 1)
    b -= cyl(6.5, -1, C.DISC_T + 1)                    # room for the horn's centre screw
    # Two flat-head M3s, flush so the shaft can seat over them, at 90 degrees to the D's flat so the
    # access holes don't cut into it.
    for y in (-C.HORN_BC / 2, C.HORN_BC / 2):
        b -= cyl(M3, -1, 40, 0, y)
        b -= Manifold.cylinder(1.6, M3 / 2, 3.2, 64).translate((0, y, C.DISC_T - 1.6))
        b -= cyl(6.4, C.DISC_T, 40, 0, y)
    return b


def bracket():
    """Servo plate down; the feet are up and screw to the stile. Output shaft at the origin."""
    near, far = -C.SERVO_SHAFT_OFF, C.SERVO_L - C.SERVO_SHAFT_OFF
    w = C.SERVO_W / 2 + 6
    x0, x1, h = near - C.BRKT_END, far + C.BRKT_END, C.STANDOFF
    b = box(x0, x1, -w, w, 0, PLATE)
    b -= box(near - BODY_CLR, far + BODY_CLR, -C.SERVO_W / 2 - BODY_CLR, C.SERVO_W / 2 + BODY_CLR, -1, PLATE + 1)
    mid = (near + far) / 2
    for x in (-1, 1):
        for y in (-1, 1):
            b -= cyl(M4, -1, PLATE + 1, mid + x * C.SERVO_HOLES[0] / 2, y * C.SERVO_HOLES[1] / 2)
    for a, z in ((x0, -1), (x1, 1)):                   # walls, then feet pointing outward
        b += box(min(a, a - z * PLATE), max(a, a - z * PLATE), -w, w, 0, h)
        f = box(min(a, a + z * FOOT), max(a, a + z * FOOT), -w, w, h - PLATE, h)
        # 45 degree gusset under each foot so it prints without support
        g = CrossSection([[(0, 0), (FOOT, FOOT), (0, FOOT)]] if z > 0 else [[(0, 0), (0, FOOT), (-FOOT, FOOT)]])
        g = Manifold.extrude(g, 2 * w).rotate((90, 0, 0)).translate((a, w, h - PLATE - FOOT))
        foot = f + g
        for y in (-8, 8):
            c = a + z * FOOT * 0.55
            foot -= cyl(M4, h - 40, h + 1, c, y) + cyl(9, h - 40, h - PLATE, c, y)
        b += foot
    return b


def main():
    parts = {"shutter_shoe": shoe(), "shutter_coupler": coupler(), "shutter_bracket": bracket()}
    # assembled fit, axis = z, stile's inner face at z = 0
    g, st = C.END_GAP * 25.4, C.BOARD * 25.4
    top = C.SHOE_IN + C.SHOE_END
    s = parts["shutter_shoe"].translate((0, 0, -g + C.SHOE_END - top))
    flip = st + C.COUP_GAP + C.SOCKET_D + C.DISC_T
    # half turn about y puts the socket toward the stile; the D flat then needs a half turn about z
    c = parts["shutter_coupler"].rotate((0, 180, 0)).rotate((0, 0, 180)).translate((0, 0, flip))
    br = parts["shutter_bracket"].rotate((0, 180, 0)).translate((0, 0, st + C.STANDOFF))
    stile = box(-57, 57, -57, 57, 0, st) - cyl(C.STILE_HOLE, -1, st + 1)
    horn = cyl(C.HORN_OD, flip, flip + 5)
    ok = True
    for a, b, n in ((s, stile, "shoe/stile"), (s, c, "shoe/coupler"), (c, stile, "coupler/stile"),
                    (br, stile, "bracket/stile"), (br, c, "bracket/coupler"), (br, horn, "bracket/horn")):
        v = (a ^ b).volume()
        good = v < 0.01
        ok &= good
        print(f"clash {n}: {v:.2f} mm3 {'ok' if good else '<-- BAD'}")
    # torsion in the shaft at servo stall
    tau = 16 * C.SERVO_STALL * 98.07 / (math.pi * C.SHAFT_D ** 3)
    print(f"shaft shear at stall: {tau:.1f} MPa")
    for n, m in parts.items():
        tm = to_trimesh(m)
        tm.apply_translation(-tm.bounds[0])
        good = tm.is_watertight and tm.volume > 0 and len(tm.split()) == 1
        ok &= good
        print(f"{n}: {' x '.join(f'{d:.1f}' for d in tm.bounds[1])} mm, {tm.volume / 1000 * 1.27:.0f} g PETG solid, "
              f"{'watertight, one piece' if good else 'NOT WATERTIGHT OR SPLIT <-- BAD'}")
        tm.export(os.path.join(HERE, f"{n}.stl"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
