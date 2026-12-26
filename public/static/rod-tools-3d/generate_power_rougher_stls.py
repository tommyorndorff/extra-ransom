#!/usr/bin/env python3
"""
Printed parts for the bamboo strip power rougher (designed, not built):
the self-centering infeed guide, the height dial and the two feed rollers.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 public/static/rod-tools-3d/generate_power_rougher_stls.py
Needs the repository layout (imports the drawing script's constants). mm.
"""
import math
import os
import sys

import numpy as np
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
sys.path.insert(0, HERE)
import power_rougher_drawings as D                      # noqa: E402
from generate_rod_tools_stls import box, cyl_z, render_preview, to_trimesh  # noqa: E402

IN = 25.4

# ── self-centering guide: two identical racks on one pinion ──────────────
MOD, Z_TEETH, PA = 1.0, 18, math.radians(20)
RP = MOD * Z_TEETH / 2                   # pitch radius 9
TRAY_X, TRAY_Y = D.GUIDE_L * IN / 2, 30.0
LID_T, FLOOR_T = 3.0, 2.0
RACK_Z0, RACK_Z1 = -7.25, -3.25
TRAY_Z0 = -(LID_T + 4.5 + FLOOR_T)       # -9.5
INNER_X, INNER_Y = 13.5, 22.0
STEM_X0, STEM_X1 = 10.5, 13.1
G_MAX = D.IN_W_MAX * IN / 2 + 0.6        # half opening
BLADE_T, BLADE_H = 3.0, 4.0

assert 2 * G_MAX < D.BED_W * IN / 3
assert RP + 4 > INNER_X - 2 and STEM_X1 < INNER_X


def pinion_profile():
    rb, ra, rf = RP * math.cos(PA), RP + MOD, RP - 1.25 * MOD

    def inv(r):
        a = math.acos(min(1.0, rb / r))
        return math.tan(a) - a

    half_pitch = (math.pi * MOD / 2 - 0.12) / 2 / RP
    pts = []
    for k in range(Z_TEETH):
        c = (k + 0.5) * 2 * math.pi / Z_TEETH
        rs = [max(rb, rf) + (ra - max(rb, rf)) * i / 6 for i in range(7)]
        half = [half_pitch + inv(RP) - inv(r) for r in rs]
        flank = [(rf, half[0])] + list(zip(rs, half))
        pts += [(r * math.cos(c - h), r * math.sin(c - h)) for r, h in flank]
        pts += [(r * math.cos(c + h), r * math.sin(c + h)) for r, h in reversed(flank)]
    return CrossSection([pts])


def pinion():
    return pinion_profile().extrude(RACK_Z1 - RACK_Z0).translate((0, 0, RACK_Z0)) - \
        cyl_z(20, 5.3).translate((0, 0, -15))


def jaw_rack(g=0.0):
    """Jaw A: strip face at y = +g; turn it 180 degrees for jaw B."""
    t = math.pi * MOD / 2 - 0.12
    tip, root = RP - MOD, RP + 1.25 * MOD
    half = lambda x: t / 2 - (RP - x) * math.tan(PA)
    y0, y1 = -20.0, 3.0
    back = box(root, STEM_X1 + 0.2, y0, y1, RACK_Z0, RACK_Z1)
    for n in range(-6, 1):
        yc = n * math.pi * MOD
        if yc - t < y0:
            continue
        # CrossSection wants counter-clockwise points
        tooth = CrossSection([[(tip, yc - half(tip)), (root + 0.01, yc - half(root)),
                               (root + 0.01, yc + half(root)), (tip, yc + half(tip))]])
        back += tooth.extrude(RACK_Z1 - RACK_Z0).translate((0, 0, RACK_Z0))
    back += box(STEM_X0, STEM_X1, 0, BLADE_T, RACK_Z1 - 0.01, 1.5)   # stem through the lid
    return back.translate((0, g, 0))


def jaw_blade(g=0.0):
    """Glued onto the stem above the lid; the post takes a rubber band
    across to the other blade so the pair closes on the strip."""
    m = box(-12.0, STEM_X1 + 0.9, 0, BLADE_T, 0, BLADE_H)
    m -= box(STEM_X0 - 0.1, STEM_X1 + 0.1, -0.01, BLADE_T + 0.01, -0.01, 1.6)
    m += cyl_z(7, 2.6).translate((STEM_X1 - 0.4, BLADE_T / 2, BLADE_H - 0.01))
    return m.translate((0, g, 0))


def turned(m):
    return m.rotate((0, 0, 180))


def guide_tray():
    m = box(-TRAY_X, TRAY_X, -TRAY_Y, TRAY_Y, TRAY_Z0, -LID_T)
    m -= box(-INNER_X, INNER_X, -INNER_Y, INNER_Y, TRAY_Z0 + FLOOR_T, 0)
    m += cyl_z(RACK_Z1 - TRAY_Z0 - FLOOR_T, 5.0).translate((0, 0, TRAY_Z0 + FLOOR_T - 0.01))
    for x in (-TRAY_X + 4, TRAY_X - 4):
        for y in (-TRAY_Y + 4, TRAY_Y - 4):
            m -= cyl_z(12, 2.6).translate((x, y, -12))      # M3 self-tap from the lid
    return m


def guide_lid():
    m = box(-TRAY_X, TRAY_X, -TRAY_Y, TRAY_Y, -LID_T, 0)
    slot = box(STEM_X0 - 0.2, STEM_X1 + 0.2, -0.2, G_MAX + BLADE_T + 0.2, -LID_T - 1, 1)
    m -= slot + turned(slot)
    for x in (-TRAY_X + 4, TRAY_X - 4):
        for y in (-TRAY_Y + 4, TRAY_Y - 4):
            m -= cyl_z(8, 3.4).translate((x, y, -5))
            m -= Manifold.cylinder(1.7, 1.7, 3.2, 48).translate((x, y, -1.69))
    return m


# ── height dial and rollers ──────────────────────────────────────────────
def height_dial():
    """18 marks on a 1/4-28 screw = about .001 in of cutter height each."""
    m = cyl_z(9, 45, 128)
    for i in range(36):
        a = math.radians(i * 10)
        m -= cyl_z(11, 3.0).translate((23.2 * math.cos(a), 23.2 * math.sin(a), -1))
    m -= cyl_z(11, 6.6).translate((0, 0, -1))
    hex_r = 11.3 / 2 / math.cos(math.radians(30))           # 7/16 in nut
    m -= Manifold.cylinder(6, hex_r, hex_r, 6).translate((0, 0, -0.01))
    for i in range(D.DIAL_MARKS):
        length = 6.0 if i == 0 else 4.0
        tick = box(20 - length, 20, -0.45, 0.45, 8.2, 10)
        m -= tick.rotate((0, 0, i * 360 / D.DIAL_MARKS))
    return m


def roller_blank():
    od, w = D.ROLL_D * IN, D.ROLL_W * IN
    return cyl_z(w, od, 128) - cyl_z(w + 2, 6.55).translate((0, 0, -1))


def feed_roller_in():
    m, r = roller_blank(), D.ROLL_D * IN / 2
    for i in range(30):
        a = math.radians(i * 12)
        m -= cyl_z(20, 1.2, 24).translate((r * math.cos(a), r * math.sin(a), -5))
    return m


def feed_roller_out():
    """60-degree rim groove that rides the freshly cut apex. Print in TPU."""
    r, w = D.ROLL_D * IN / 2, D.ROLL_W * IN
    depth = 3.0
    half = depth * math.tan(math.radians(30))
    over = (depth + 1) * math.tan(math.radians(30))
    ring = CrossSection([[(r - depth, w / 2), (r + 1, w / 2 - over), (r + 1, w / 2 + over)]])
    assert half < w / 2
    return roller_blank() - ring.revolve(128)


def check_fit():
    ok = True
    pin = pinion()
    for g in (0.0, 1.3, 3.0, 4.4, G_MAX):
        a, b = jaw_rack(g), turned(jaw_rack(g))
        p = pin.rotate((0, 0, math.degrees(g / RP)))
        clashes = {
            "rack A/pinion": (a ^ p).volume(), "rack B/pinion": (b ^ p).volume(),
            "rack A/B": (a ^ b).volume(), "A/tray": (a ^ guide_tray()).volume(),
            "A/lid": (a ^ guide_lid()).volume(), "blades": (jaw_blade(g) ^ turned(jaw_blade(g))).volume(),
            "blade/stem": (jaw_blade(g) ^ a).volume(),
        }
        bad = {k: round(v, 3) for k, v in clashes.items() if v > 0.02}
        ok &= not bad
        print(f"guide at {2*g:5.2f} mm opening: {'clear' if not bad else bad}")
    return ok


PARTS = {
    "rougher_guide_tray": (guide_tray, 1),
    "rougher_guide_lid": (guide_lid, 1),
    "rougher_guide_rack": (jaw_rack, 2),
    "rougher_guide_blade": (jaw_blade, 2),
    "rougher_guide_pinion": (pinion, 1),
    "rougher_height_dial": (height_dial, 1),
    "rougher_roller_infeed": (feed_roller_in, 1),
    "rougher_roller_outfeed": (feed_roller_out, 1),
}


def main():
    ok = check_fit()
    for name, (fn, qty) in PARTS.items():
        man = fn()
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        dims = " x ".join(f"{d:.1f}" for d in np.ptp(tm.bounds, axis=0))
        good = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0 and len(man.decompose()) == 1
        ok &= good
        print(f"{name:<24} x{qty}  {tm.volume/1000:6.1f} cm3  {dims:<22} {'ok' if good else 'NOT ONE WATERTIGHT BODY'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    print("All parts pass." if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
