#!/usr/bin/env python3
"""Printed parts for the cork-grip pages: two gluing platens, two V saddles and
a half-profile gauge per grip shape (the 11 in spey fore grip's in two pieces).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_cork_grip_stls.py   (needs the repo layout)
Units: mm.
"""
import math
import os
import sys

from manifold3d import CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import cork_grip_drawings as G                                   # noqa: E402
import generate_rod_tools_stls as R                              # noqa: E402

IN = 25.4
SEG = 128
ROD_CLEAR = G.ROD_D * IN + 0.4
RING_R = G.RING_OD * IN / 2
AXIS_H = 30.0          # rod axis above the bench, saddles
GAUGE_T = 3.0
EYE_D = 8.0            # hole for a storage ring
EYE_R = 8.5            # outside radius of the eye
EYE_OUT = 5.0          # hole centre beyond the gauge's front end


def part_platen():
    m = R.cyl_z(G.PLATEN_T * IN, G.PLATEN_D * IN, SEG)
    return m - R.cyl_z(G.PLATEN_T * IN + 2, ROD_CLEAR, SEG).translate((0, 0, -1))


def part_saddle():
    """90° V that holds 1¼″ rings with their bore on the rod axis. Prints on its side."""
    vertex = AXIS_H - RING_R * math.sqrt(2)
    assert vertex > 6, "V too deep for the base"
    top = AXIS_H - 4.0
    half = top - vertex
    prof = CrossSection([[(-32, 0), (32, 0), (32, top), (half, top), (0, vertex),
                          (-half, top), (-32, top)]])
    return prof.extrude(14.0)


def part_gauge(sh, span=None, deep_in=0.95):
    """`span` (inches) cuts one piece of a gauge too long for the bed."""
    lo, hi = span or (0, sh["length"])
    L, depth, end = sh["length"] * IN, deep_in * IN, 0.25 * IN
    a, b = lo * IN, hi * IN
    left, right = lo == 0, hi == sh["length"]       # which real ends this piece has
    x0, x1 = (-end if left else a), (L + end if right else b)
    xs = [lo] + [x for x, _ in G.profile(sh) if lo < x < hi] + [hi]
    pts = [(x * IN, depth - G.diameter(sh, x) * IN / 2) for x in xs] if span \
        else [(x * IN, depth - v * IN / 2) for x, v in G.profile(sh)]
    outline = [(x0, 0), (x1, 0)] + ([(x1, depth), (b, depth)] if right else []) \
        + list(reversed(pts)) + ([(a, depth), (x0, depth)] if left else [])
    # reverse for counter-clockwise winding
    m = CrossSection([list(reversed(outline))]).extrude(GAUGE_T)
    if m.volume() <= 0:
        m = CrossSection([outline]).extrude(GAUGE_T)
    # hanging eye off the front end, clear of the curve and the notches
    # (a rear piece carries it off the rear end instead)
    eye = (-end - EYE_OUT if left else x1 + EYE_OUT, depth / 2)
    lug = CrossSection.circle(EYE_R, SEG).translate(eye) \
        + CrossSection.square((EYE_OUT + 0.1, 2 * EYE_R)).translate(
            (eye[0] if left else x1 - 0.1, eye[1] - EYE_R))
    m += lug.extrude(GAUGE_T)
    m -= R.cyl_z(GAUGE_T + 2, EYE_D, SEG).translate((*eye, -1))
    # one notch per half inch on the straight edge, from the front end
    for i in range(math.ceil(lo / 0.5), int(hi / 0.5) + 1):
        deep = 4.0 if i % 2 == 0 else 2.0
        m -= R.box(i * 0.5 * IN - 0.4, i * 0.5 * IN + 0.4, -1, deep, -1, GAUGE_T + 1)
    return m


def main():
    parts = {"cork_glue_platen": part_platen(), "cork_glue_saddle": part_saddle()}
    for key in G.SHAPES:
        parts["cork_gauge_" + key.replace("-", "_")] = part_gauge(G.SHAPES[key])
    for key, sh in G.SPEY_SHAPES.items():
        name, half = "cork_gauge_" + key.replace("-", "_"), sh["length"] / 2
        if sh["length"] * IN + 30 <= 220:
            parts[name] = part_gauge(sh, deep_in=1.05)
        else:
            parts[name + "_front"] = part_gauge(sh, (0, half), 1.05)
            parts[name + "_rear"] = part_gauge(sh, (half, sh["length"]), 1.05)
    for name, m in parts.items():
        import trimesh
        mesh = m.to_mesh()
        tm = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)
        assert tm.is_watertight and m.volume() > 0, name
        assert len(m.decompose()) == 1, name + " is in pieces"
        size = tm.bounds[1] - tm.bounds[0]
        assert max(size) <= 220, name + " too big for a 220 mm bed"
        tm.export(os.path.join(HERE, name + ".stl"))
        print(f"{name:32s} {size[0]:6.1f} x {size[1]:5.1f} x {size[2]:5.1f} mm")


if __name__ == "__main__":
    main()
