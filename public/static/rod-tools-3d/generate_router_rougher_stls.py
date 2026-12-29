#!/usr/bin/env python3
"""Printed parts for the trim-router rougher: V-rimmed hold-down wheel, arm,
two dust nozzles (over the bit, and a taller one for the infeed side) and six
triangular gauge sticks. After building them it clash-checks the nozzles, arms
and hood against each other over the machine's whole travel.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_router_rougher_stls.py   (needs the repo layout)
Units: mm.
"""
import math
import os
import sys

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import router_rougher_drawings as D                              # noqa: E402
import generate_rod_tools_stls as R                              # noqa: E402

IN = 25.4
SEG = 128
BOLT = 4.5                    # #8 screw clearance (spring post, nozzle flange)
SHOULDER = D.SHOULDER_D * IN  # 3/16″ shoulder bolts (#8-32 thread) or #10 screws: wheel axle and arm pivot
NOZZLE_OD = D.NOZZLE_OD * IN
WALL = 1.6
GAUGE_L = 200.0               # long enough to lie from the infeed baffle's slot to under the bit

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
    both arms are the same part). The post screw's head is the lift handle."""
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

def part_nozzle(height_in):
    """Rectangular mouth rising to a round outlet; flange on the plate (y = 0).
    The mouth is narrower than the bit is wide: it sits above the bit, not round it."""
    mx, my, h = D.NOZZLE_MX * IN, 0.85 * IN, height_in * IN
    ro = NOZZLE_OD / 2

    def shell(inset):
        mouth = R.box(-mx / 2 + inset, mx / 2 - inset, inset, my - inset, -0.01 if inset else 0, 0.6 if inset else 0.5)
        neck = R.cyl_z(0.5, NOZZLE_OD - 2 * inset, SEG).translate((0, ro, h * 0.65 - 0.5))
        return (mouth + neck).hull()

    body = shell(0) + R.cyl_z(h * 0.35 + 0.5, NOZZLE_OD, SEG).translate((0, ro, h * 0.65 - 0.5))
    bore = shell(WALL) + R.cyl_z(h * 0.35 + 2, NOZZLE_OD - 2 * WALL, SEG).translate((0, ro, h * 0.65 - 0.6))
    flange = R.box(-D.NOZZLE_FLANGE_HALF * IN, D.NOZZLE_FLANGE_HALF * IN, 0, 4, 18, 30)
    for x in (-18, 18):
        flange -= R.cyl_y(8, BOLT).translate((x, -2, 24))
    m = (body + flange) - bore
    assert m.bounding_box()[4] <= D.PORT_Y1 * IN + 1e-6, "nozzle reaches into the arm plane"
    return m

def part_gauge(height_in):
    """A strip-shaped gauge stick: apex down in the groove, flat top at `height`. Print it on its top face."""
    h = height_in * IN
    w = 2 * h * math.tan(math.radians(30))
    tri = CrossSection([[(-w / 2, 0), (w / 2, 0), (0, h)]])
    return tri.extrude(GAUGE_L).rotate((90, 0, 0)).translate((0, GAUGE_L, 0))

# ── clash checks over the machine's whole travel ────────────────────────────
def as_trimesh(m, scale=1.0):
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3] * scale, faces=mesh.tri_verts)
    return tm

def box_in(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b

def overlap(a, b):
    r = trimesh.boolean.intersection([a, b], engine="manifold")
    return 0.0 if r.is_empty else float(r.volume)

def clash_checks(nozzle, port, arm):
    n, p, a = (as_trimesh(m, 1 / IN) for m in (nozzle, port, arm))
    baf_in = box_in(*D.BAFFLE_X_IN, D.BAFFLE_Y0, D.BED_W, D.BAFFLE_Z0, D.HOOD_TOP_Z)
    baf_out = box_in(*D.BAFFLE_X_OUT, D.BAFFLE_Y0, D.BED_W, D.BAFFLE_Z0, D.HOOD_TOP_Z)
    # the top strip with a U notch round each outlet, open to the plate edge
    top = box_in(D.GUARD_X0, D.GUARD_X1, D.BAFFLE_Y0, D.BED_W + D.GUARD_T, D.HOOD_TOP_Z, D.HOOD_TOP_Z + D.HOOD_T)
    for cx in (0.0, D.LOW_PORT_X):
        notch = box_in(cx - D.NOZZLE_NOTCH_W / 2, cx + D.NOZZLE_NOTCH_W / 2, D.BAFFLE_Y0 - 0.1,
                       D.NOZZLE_OD / 2 + D.NOZZLE_NOTCH_W / 2, D.HOOD_TOP_Z - 0.1, D.HOOD_TOP_Z + D.HOOD_T + 0.1)
        top = trimesh.boolean.difference([top, notch], engine="manifold")
    worst = {}
    low_off = D.low_mouth_z(D.H_LEVEL) - D.nozzle_mouth_z(D.H_LEVEL)     # the low port's mouth sits lower than the over-bit one
    for i in range(int(D.H_MIN * 100), int(D.H_OPEN * 100) + 1, 8):
        h = i / 100
        th = math.radians(D.tilt_deg(h))
        placed = {}
        for name, mesh, cx, dz in (("over-bit nozzle", n, 0.0, 0.0), ("low port", p, D.LOW_PORT_X, low_off)):
            m = mesh.copy()
            m.apply_translation((cx, 0, D.nozzle_mouth_z(D.H_LEVEL) + dz))      # in the bed's frame at the level setting
            rot = trimesh.transformations.rotation_matrix(th, (0, 1, 0), (D.PIVOT_X, 0, D.nozzle_mouth_z(D.H_LEVEL) + dz))
            m.apply_transform(rot)                                              # the plate tilts as the bed swings on its pivot
            placed[name] = m
            v = overlap(m, top)
            worst[(name, "top strip")] = max(worst.get((name, "top strip"), 0), v)
            for bn, b in (("infeed baffle", baf_in), ("outfeed baffle", baf_out)):
                worst[(name, bn)] = max(worst.get((name, bn), 0), overlap(m, b))
        low = placed["low port"]
    # the infeed arm, placed over the range of strip heights, against the infeed baffle
    for bottom in (0.04, 0.2, 0.4, 0.62):
        (wx, wz), (px, pz), _ = D.arm_pose(D.PIVOT_X_IN, bottom)
        ang = math.atan2(pz - wz, px - wx)
        M = np.eye(4)
        M[:3, 0] = (math.cos(ang), 0, math.sin(ang))
        M[:3, 1] = (-math.sin(ang), 0, math.cos(ang))
        M[:3, 2] = (0, -1, 0)
        M[:3, 3] = (wx, D.ARM_Y1, wz)
        aa = a.copy(); aa.apply_transform(M)
        if aa.volume < 0:
            aa.invert()
        worst[("infeed arm", "infeed baffle")] = max(worst.get(("infeed arm", "infeed baffle"), 0), overlap(aa, baf_in))
        worst[("infeed arm", "low port")] = max(worst.get(("infeed arm", "low port"), 0), overlap(aa, low))
    for k, v in worst.items():
        print(f"  clash {k[0]:16s} vs {k[1]:14s} {v:.5f} in³")
        assert v < 1e-6, f"{k[0]} clashes with the {k[1]}"

def main():
    parts = {"router_holddown_wheel": part_wheel(), "router_holddown_arm": part_arm(),
             "router_dust_nozzle": part_nozzle(D.NOZZLE_H), "router_dust_port_low": part_nozzle(D.NOZZLE_H_LOW)}
    for name, h, w, t in D.SIZES:
        parts[f"router_gauge_{name}_p1"] = part_gauge(D.stop1(h, w, t))
        parts[f"router_gauge_{name}_p2"] = part_gauge(h)
    for name, m in parts.items():
        tm = as_trimesh(m)
        assert tm.is_watertight and m.volume() > 0, name
        assert len(m.decompose()) == 1, name + " is in pieces"
        size = tm.bounds[1] - tm.bounds[0]
        assert max(size) <= 220, name + " is too big for a 220 mm bed"
        tm.export(os.path.join(HERE, name + ".stl"))
        print(f"{name:26s} {size[0]:6.1f} x {size[1]:5.1f} x {size[2]:5.1f} mm")
    print("clash checks:")
    clash_checks(parts["router_dust_nozzle"], parts["router_dust_port_low"], parts["router_holddown_arm"])
    print("all clear")

if __name__ == "__main__":
    main()
