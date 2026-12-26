#!/usr/bin/env python3
"""Printed parts for the trim-router rougher: V-rimmed hold-down wheel, arm and
dust nozzle.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_router_rougher_stls.py   (needs the repo layout)
Units: mm.
"""
import math
import os
import sys

import trimesh
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import router_rougher_drawings as D                              # noqa: E402
import generate_rod_tools_stls as R                              # noqa: E402

IN = 25.4
SEG = 128
BOLT = 4.3                    # M4 screw clearance (spring post, nozzle flange)
SHOULDER = 5.1                # 5 mm shoulder bolts (M4 thread): wheel axle and arm pivot
NOZZLE_OD = 25.0              # outlet: add your own hose adapter
WALL = 1.6


def part_wheel():
    """Axis along z. Rim is a V with a small flat, so it enters the groove."""
    r, t, flat = D.WHEEL_D * IN / 2, D.WHEEL_T * IN, D.WHEEL_FLAT * IN
    depth = (t - flat) / 2 / math.tan(math.radians(D.WHEEL_HALF))
    assert r - depth > SHOULDER / 2 + 1.5, "no material left at the hub"
    prof = [(SHOULDER / 2, -t / 2), (r - depth, -t / 2), (r, -flat / 2), (r, flat / 2),
            (r - depth, t / 2), (SHOULDER / 2, t / 2)]
    return Manifold.revolve(CrossSection([prof]), SEG).translate((0, 0, t / 2))


def part_arm():
    """Flat lever, wheel eye at x = 0, pivot at ARM_L, spring post at ARM_L + TAIL_L.
    A boss on the wheel eye carries the wheel out to its plane (print it boss up;
    both arms are the same part)."""
    length, tail = D.ARM_L * IN, D.TAIL_L * IN
    wide, thick = D.ARM_W * IN, (D.ARM_Y1 - D.ARM_Y0) * IN
    boss = D.WHEEL_BOSS_L * IN
    eye = lambda x, rad: R.cyl_z(thick, 2 * rad).translate((x, 0, 0))
    m = R.box(0, length + tail, -wide / 2, wide / 2, 0, thick) + eye(0, wide / 2) + eye(length, 4.5) + eye(length + tail, wide / 2)
    m += R.cyl_z(boss, wide).translate((0, 0, thick))                       # wheel axle boss
    for x, d, z0, z1 in ((0, SHOULDER, -1, thick + boss + 1), (length, SHOULDER, -1, thick + 1), (length + tail, BOLT, -1, thick + 1)):
        m -= R.cyl_z(z1 - z0, d).translate((x, 0, z0))
    assert wide / 2 - SHOULDER / 2 >= 1.2, "wall round the axle too thin"
    assert abs(wide / 2 - D.EYE_R * IN) < 1e-6, "eye radius disagrees with the drawing script"
    return m

def part_nozzle():
    """Rectangular mouth over the bit rising to a round outlet; flange on the plate (y = 0)."""
    mx, my, h = D.NOZZLE_MX * IN, 0.85 * IN, D.NOZZLE_H * IN
    ro = NOZZLE_OD / 2

    def shell(inset):
        mouth = R.box(-mx / 2 + inset, mx / 2 - inset, inset, my - inset, -0.01 if inset else 0, 0.6 if inset else 0.5)
        neck = R.cyl_z(0.5, NOZZLE_OD - 2 * inset, SEG).translate((0, ro, h * 0.65 - 0.5))
        return (mouth + neck).hull()

    body = shell(0) + R.cyl_z(h * 0.35 + 0.5, NOZZLE_OD, SEG).translate((0, ro, h * 0.65 - 0.5))
    bore = shell(WALL) + R.cyl_z(h * 0.35 + 2, NOZZLE_OD - 2 * WALL, SEG).translate((0, ro, h * 0.65 - 0.6))
    flange = R.box(-24, 24, 0, 4, 18, 30)
    for x in (-18, 18):
        flange -= R.cyl_y(8, BOLT).translate((x, -2, 24))
    m = (body + flange) - bore
    assert m.bounding_box()[4] <= D.PORT_Y1 * IN + 1e-6, "nozzle reaches into the arm plane"
    return m


def main():
    parts = {"router_holddown_wheel": part_wheel(), "router_holddown_arm": part_arm(),
             "router_dust_nozzle": part_nozzle()}
    for name, m in parts.items():
        mesh = m.to_mesh()
        tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
        assert tm.is_watertight and m.volume() > 0, name
        assert len(m.decompose()) == 1, name + " is in pieces"
        size = tm.bounds[1] - tm.bounds[0]
        tm.export(os.path.join(HERE, name + ".stl"))
        print(f"{name:24s} {size[0]:6.1f} x {size[1]:5.1f} x {size[2]:5.1f} mm")


if __name__ == "__main__":
    main()
