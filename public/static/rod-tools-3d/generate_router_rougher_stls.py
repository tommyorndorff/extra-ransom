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
BOLT = 4.3                    # M4 axle and pivot
NOZZLE_OD = 25.0              # outlet: add your own hose adapter
WALL = 1.6


def part_wheel():
    """Axis along z. Rim is a V with a small flat, so it enters the groove."""
    r, t, flat = D.WHEEL_D * IN / 2, D.WHEEL_T * IN, D.WHEEL_FLAT * IN
    depth = (t - flat) / 2 / math.tan(math.radians(D.WHEEL_HALF))
    assert r - depth > BOLT / 2 + 1.5, "no material left at the hub"
    prof = [(BOLT / 2, -t / 2), (r - depth, -t / 2), (r, -flat / 2), (r, flat / 2),
            (r - depth, t / 2), (BOLT / 2, t / 2)]
    return Manifold.revolve(CrossSection([prof]), SEG).translate((0, 0, t / 2))


def part_arm():
    """Flat lever: wheel axle, pivot, spring hole. Pivot is at the arm geometry."""
    length = math.hypot(D.ARM_DX, D.ARM_DZ) * IN
    tail = math.hypot(0.3, 0.2) * IN
    wide, thick = D.ARM_W * IN + 2.5, (D.ARM_Y1 - D.ARM_Y0) * IN
    eye = lambda x, rad: R.cyl_z(thick, 2 * rad).translate((x, 0, 0))
    m = R.box(0, length + tail, -wide / 2, wide / 2, 0, thick) + eye(0, 5.0) + eye(length, 5.5) + eye(length + tail, wide / 2)
    for x, d in ((0, BOLT), (length, BOLT), (length + tail, 2.2)):
        m -= R.cyl_z(thick + 2, d).translate((x, 0, -1))
    return m


def part_nozzle():
    """Rectangular mouth over the bit rising to a round outlet; flange on the plate (y = 0)."""
    mx, my, h = 0.8 * IN, 0.85 * IN, 60.0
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
