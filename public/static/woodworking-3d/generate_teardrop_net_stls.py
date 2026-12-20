#!/usr/bin/env python3
"""
Parametric STL generator for the printed jigs of the steam-bent teardrop net with a curved
handle (src/content/docs/docs/rods-and-fishing/making/accessories/teardrop-net.md). All dimensions in mm;
parts export in print orientation as teardrop_*.stl with previews in previews/.

  handle_template -- the handle's plan profile: the wedge-shaped head that fills the gap between
                     the legs, the shoulders and the grip's curve; awl holes for the dowels, the
                     lacing hole across the head and each station on the centreline
  grip_gauge      -- a plate with the grip's section cut out at stations B to E (one to four dots)

The hoop's strip is the tamo's section, so the tamo's drill guide and groove scraper
(generate_tamo_net_stls.py) fit this hoop: print those from that script.

The geometry comes from tools/woodworking/teardrop_net_drawings.py, which this script imports
(it needs the repo layout).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_teardrop_net_stls.py
"""
import os
import sys
from manifold3d import Manifold, CrossSection

from generate_woodworking_stls import to_trimesh, render_preview, HERE, IN
import generate_tamo_net_stls as tj                     # cs(), circle(), gauge settings, plate size

sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import teardrop_net_drawings as net                     # noqa: E402

TEMPLATE_T = tj.TEMPLATE_T
AWL = tj.AWL


def part_handle_template():
    """Print flat. Lay it on the blank's wide face, grain along the head."""
    prof = tj.cs([(x * IN, y * IN) for x, y in net.handle_plan()])
    for a in net.PINS:
        prof = prof - tj.circle(0, (net.Y_SHOULDER + a * net.math.cos(net.B)) * IN, AWL)
    prof = prof - tj.circle(0, (net.Y_THROAT - 0.22) * IN, AWL)
    for _, s, _, _ in net.STATIONS[1:]:
        x, y, _ = net.centre(s)
        prof = prof - tj.circle(x * IN, y * IN, AWL)
    return Manifold.extrude(prof, TEMPLATE_T)


def part_grip_gauge():
    sts = net.STATIONS[1:]
    cells = [(w * IN + tj.GAUGE_CLEAR, d * IN + tj.GAUGE_CLEAR) for _, _, w, d in sts]
    width = sum(w for w, _ in cells) + tj.GAUGE_GAP * (len(cells) - 1) + 2 * tj.GAUGE_MARGIN
    height = max(d for _, d in cells) + 2 * tj.GAUGE_MARGIN + 6
    plate = tj.cs([(0, 0), (width, 0), (width, height), (0, height)])
    x = tj.GAUGE_MARGIN
    for i, (w, d) in enumerate(cells):
        cx, cy = x + w / 2, tj.GAUGE_MARGIN + max(dd for _, dd in cells) / 2
        plate = plate - tj.cs([(cx + px * IN, cy + py * IN) for px, py in net.section(w / IN, d / IN, 96)])
        for k in range(i + 1):
            plate = plate - tj.circle(cx + (k - i / 2) * (tj.DOT + 2), height - 5, tj.DOT)
        x += w + tj.GAUGE_GAP
    return Manifold.extrude(plate, tj.GAUGE_T)


PARTS = {
    "teardrop_handle_template": (part_handle_template, 1),
    "teardrop_grip_gauge":      (part_grip_gauge, 1),
}


def fit_check(meshes):
    problems = []
    for name, tm in meshes.items():
        dx, dy, _ = tm.bounds[1] - tm.bounds[0]
        if max(dx, dy) > tj.BED:
            problems.append(f"{name} is {dx:.0f} x {dy:.0f} mm: too big for the plate")
    a = net.area(net.handle_plan()) * IN ** 2 * TEMPLATE_T
    v = meshes["teardrop_handle_template"].volume
    if not (0.97 * a < v <= a + 1):
        problems.append(f"handle template volume {v:.0f} does not match the drawn outline ({a:.0f})")
    if (net.T, net.D) != (tj.net.T, tj.net.D):
        problems.append("strip section differs from the tamo's: its drill guide and scraper will not fit")
    return problems


def main():
    print(f"{'part':<26} {'qty':>3} {'tris':>7} {'vol cm3':>8} {'PETG g':>7}  {'bbox (mm)':<24} watertight")
    ok, meshes = True, {}
    for name, (fn, qty) in PARTS.items():
        tm = to_trimesh(fn())
        tm.apply_translation(-tm.bounds[0])
        meshes[name] = tm
        dims = " x ".join(f"{v:.1f}" for v in (tm.bounds[1] - tm.bounds[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<26} {qty:>3} {len(tm.faces):>7} {tm.volume / 1000:>8.1f} {tm.volume / 1000 * 1.27:>7.1f}  "
              f"{dims:<24} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    problems = fit_check(meshes)
    for p in problems:
        print("FIT:", p)
    good = ok and not problems
    print("\nAll parts watertight, fit check clean." if good else "\nSOME PARTS FAILED VALIDATION")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
