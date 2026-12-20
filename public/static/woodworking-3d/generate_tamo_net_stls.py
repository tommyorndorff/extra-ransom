#!/usr/bin/env python3
"""
Parametric STL generator for the printed jigs of the steam-bent white oak tamo
(src/content/docs/docs/rods-and-fishing/making/accessories/tamo-net.md). The net itself is wood; these are
the shop aids. All dimensions in mm; parts export in print orientation as tamo_*.stl with
previews in previews/.

  handle_side_template -- the handle's side profile (the curve), 6 mm thick, with the lanyard
                          hole and awl holes on the centreline at each station
  handle_plan_template -- the plan profile (tongue, shoulders, grip), with awl holes for the dowels
  grip_gauge           -- a plate with the grip's section cut out at stations B to E: each one
                          slides on when the grip there is right (one to four dots name them)
  drill_guide          -- a saddle that straddles the hoop and drills each lacing hole square to
                          the outside face and centred in the strip's depth; takes a 1/8 in brass
                          tube as a bushing for a 3/32 in drill
  groove_scraper       -- a scratch-stock body that straddles the hoop and holds a scraper-steel
                          cutter for the cord groove; its sole is the depth stop

The geometry comes from tools/woodworking/tamo_net_drawings.py, which this script imports (it
needs the repo layout), so the templates and gauges cannot drift from the drawings.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_tamo_net_stls.py

PETG or PLA, 0.2 mm layers, 4 walls, 30 % infill. The templates print flat. Print the drill
guide and the scraper standing as modelled (sole down); neither needs supports.
"""
import math
import os
import sys
from manifold3d import Manifold, CrossSection

from generate_woodworking_stls import to_trimesh, render_preview, HERE, IN

sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import tamo_net_drawings as net          # noqa: E402

# -- jig settings (mm) ------------------------------------------------------------------------
TEMPLATE_T = 6.0
AWL = 1.6                 # awl holes in the templates
GAUGE_T, GAUGE_CLEAR, GAUGE_MARGIN, GAUGE_GAP = 3.0, 0.3, 8.0, 8.0
DOT = 2.0                 # station dots on the gauge
CHEEK_CLEAR = 0.3         # total play across the strip's depth for the saddles
CHEEK_W = 4.0             # cheek wall thickness
DRILL_LEN = 22.0          # drill guide length along the hoop
DRILL_BODY = 14.0         # body height above the outside face: the bushing's length
LINER_OD = 0.125 * IN + 0.15    # 1/8 in brass tube, pressed in
PAD = 6.0                 # sole pad length along the hoop (the only part that touches the outside face)
SCRAPER_LEN = 50.0
SCRAPER_BODY = 12.0
SLOT_T, SLOT_W = 1.0, 12.0      # cutter slot: thickness (for 0.6-0.8 mm steel), width across the depth
M3, M3_NUT_AF, M3_NUT_T = 3.3, 5.7, 2.6
BED = 250.0

T, D = net.T * IN, net.D * IN
R_OUT_MIN = (net.R_REV - net.T / 2) * IN    # tightest outside-face radius: the neck (concave)


def cs(pts):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def circle(x, y, d, n=40):
    return CrossSection.circle(d / 2, n).translate((x, y))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl_y(d, length, x, z, y0=0.0, n=40):
    """Cylinder along y."""
    return Manifold.cylinder(length, d / 2, d / 2, n).rotate((-90, 0, 0)).translate((x, y0, z))


def cyl_z(d, length, x, y, z0=0.0, n=40):
    return Manifold.cylinder(length, d / 2, d / 2, n).translate((x, y, z0))


# -- templates ----------------------------------------------------------------------------------
def part_handle_side_template():
    """Print flat. Lay it on the blank's 3 in face with the tongue along one edge."""
    prof = cs([(u * IN, z * IN) for u, z in net.side_outline()])
    holes = []
    for _, s, _, _ in net.STATIONS:
        u, z, _ = net.centre(s)
        holes.append(circle(u * IN, z * IN, AWL))
    u, z, _ = net.centre(net.LANYARD[0])
    holes.append(circle(u * IN, z * IN, net.LANYARD[1] * IN))
    for h in holes:
        prof = prof - h
    return Manifold.extrude(prof, TEMPLATE_T)


def part_handle_plan_template():
    """Print flat. Lay it on the 1 3/8 in face after the side cut, offcuts taped back."""
    prof = cs([(u * IN, v * IN) for u, v in net.plan_outline()])
    for s in net.PINS[:2]:
        prof = prof - circle(s * IN, 0, AWL)
    return Manifold.extrude(prof, TEMPLATE_T)


def grip_stations():
    return [st for st in net.STATIONS if st[0] != "A"]


def part_grip_gauge():
    """Plate with stations B..E cut out, B on the left. The dots above each opening count them."""
    sts = grip_stations()
    cells = [(w * IN + GAUGE_CLEAR, d * IN + GAUGE_CLEAR) for _, _, w, d in sts]
    width = sum(w for w, _ in cells) + GAUGE_GAP * (len(cells) - 1) + 2 * GAUGE_MARGIN
    height = max(d for _, d in cells) + 2 * GAUGE_MARGIN + 6
    plate = cs([(0, 0), (width, 0), (width, height), (0, height)])
    x = GAUGE_MARGIN
    for i, (w, d) in enumerate(cells):
        cx, cy = x + w / 2, GAUGE_MARGIN + max(dd for _, dd in cells) / 2
        opening = net.section(w / IN, d / IN, 96)          # the drawn section, grown by the clearance
        plate = plate - cs([(cx + px * IN, cy + py * IN) for px, py in opening])
        for k in range(i + 1):
            plate = plate - circle(cx + (k - i / 2) * (DOT + 2), height - 5, DOT)
        x += w + GAUGE_GAP
    return Manifold.extrude(plate, GAUGE_T)


# -- saddles: x across the strip's depth (centred), y along the hoop, z up from the outside face --
def saddle(length, body_h):
    """Body above the outside face, cheeks down both flat faces of the strip, and a short sole pad
    in the middle so it sits true on the head's convex face and on the neck's concave one."""
    gap = D + CHEEK_CLEAR
    xo = gap / 2 + CHEEK_W
    relief = 1.2                                       # sole relieved this much except at the pad
    body = box(-xo, xo, -length / 2, length / 2, relief, body_h)
    pad = box(-gap / 2, gap / 2, -PAD / 2, PAD / 2, 0, relief + 0.01)
    cheeks = [box(sx * gap / 2 if sx > 0 else -xo, xo if sx > 0 else -gap / 2, -length / 2, length / 2, -T * 0.8, relief + 0.01)
              for sx in (-1, 1)]
    return body + pad + cheeks[0] + cheeks[1]


def part_drill_guide():
    """Bushing on the strip's centre line, square to the outside face. A notch in each cheek's
    end marks the hole's line: set it on the pencil tick transferred from the template."""
    g = saddle(DRILL_LEN, DRILL_BODY)
    g = g - cyl_z(LINER_OD, DRILL_BODY + 20, 0, 0, -10)
    gap = D + CHEEK_CLEAR
    xo = gap / 2 + CHEEK_W
    for sx in (-1, 1):                                  # sight notches on the cheeks' outer faces
        notch = Manifold.extrude(cs([(0, -1.2), (1.6, 0), (0, 1.2)]), DRILL_BODY + T + 2).translate((0, 0, -T - 1))
        g = g - notch.rotate((0, 0, 180 if sx > 0 else 0)).translate((sx * xo + (0 if sx > 0 else 0), 0, 0))
    return g


def part_groove_scraper():
    """Cutter slot across the middle, square to the hoop; an M3 screw from the end, with a nut in
    a trap, pinches the cutter against the slot's far wall. File the cutter to the groove's width
    and set it to stand proud of the pad by the groove's depth."""
    g = saddle(SCRAPER_LEN, SCRAPER_BODY)
    g = g - box(-SLOT_W / 2, SLOT_W / 2, -SLOT_T / 2, SLOT_T / 2, -1, SCRAPER_BODY + 1)
    zc = SCRAPER_BODY * 0.6
    g = g - cyl_y(M3, SCRAPER_LEN / 2 + 1, 0, zc, -SCRAPER_LEN / 2 - 0.5)
    nut = Manifold.extrude(CrossSection.circle(M3_NUT_AF / math.sqrt(3), 6), M3_NUT_T).rotate((-90, 0, 0))
    trap = nut.translate((0, -SCRAPER_LEN / 2 + 8, zc)) + box(-M3_NUT_AF / 2, M3_NUT_AF / 2, -SCRAPER_LEN / 2 + 8,
                                                              -SCRAPER_LEN / 2 + 8 + M3_NUT_T, zc, SCRAPER_BODY + 1)
    return g - trap


PARTS = {
    "tamo_handle_side_template": (part_handle_side_template, 1),
    "tamo_handle_plan_template": (part_handle_plan_template, 1),
    "tamo_grip_gauge":           (part_grip_gauge, 1),
    "tamo_drill_guide":          (part_drill_guide, 1),
    "tamo_groove_scraper":       (part_groove_scraper, 1),
}


def fit_check(meshes):
    problems = []
    for name, tm in meshes.items():
        dx, dy, _ = tm.bounds[1] - tm.bounds[0]
        if max(dx, dy) > BED:
            problems.append(f"{name} is {dx:.0f} x {dy:.0f} mm: too big for the plate")
    # the gauge's openings are the drawing's sections plus the clearance
    for _, s, w, d in grip_stations():
        if abs(w - net.WIDTH(s)) > 1e-6 or abs(d - net.DEPTH(s)) > 1e-6:
            problems.append(f"station at s = {s} does not lie on the drawn grip")
    # the templates are the drawings' outlines
    for name, pts in (("tamo_handle_side_template", net.side_outline()), ("tamo_handle_plan_template", net.plan_outline())):
        a = net.area(pts) * IN ** 2 * TEMPLATE_T
        v = meshes[name].volume
        if not (0.95 * a < v <= a + 1):
            problems.append(f"{name}: volume {v:.0f} does not match the drawn outline ({a:.0f})")
    # the saddles' pads must sit on the neck's concave face without rocking on the body
    sag = (PAD / 2) ** 2 / (2 * R_OUT_MIN)
    if sag > 0.15:
        problems.append(f"sole pad rocks {sag:.2f} mm on the neck: shorten PAD")
    body_sag = (DRILL_LEN / 2) ** 2 / (2 * R_OUT_MIN)
    if body_sag > 1.2:
        problems.append(f"drill guide body ({body_sag:.2f} mm sag) hits the neck's face: shorten DRILL_LEN")
    scr_sag = (SCRAPER_LEN / 2) ** 2 / (2 * R_OUT_MIN)
    if scr_sag > T * 0.8 + 1.2:
        problems.append("scraper's ends ride off the strip in the neck: shorten SCRAPER_LEN")
    if SLOT_W < net.GROOVE_W * IN * 3:
        problems.append("cutter slot too narrow for the groove")
    return problems


def main():
    print(f"{'part':<28} {'qty':>3} {'tris':>7} {'vol cm3':>8} {'PETG g':>7}  {'bbox (mm)':<24} watertight")
    ok, meshes = True, {}
    for name, (fn, qty) in PARTS.items():
        man = fn()
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        meshes[name] = tm
        dims = " x ".join(f"{v:.1f}" for v in (tm.bounds[1] - tm.bounds[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<28} {qty:>3} {len(tm.faces):>7} {tm.volume / 1000:>8.1f} {tm.volume / 1000 * 1.27:>7.1f}  "
              f"{dims:<24} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    problems = fit_check(meshes)
    for p in problems:
        print("FIT:", p)
    print(f"neck outside-face radius {R_OUT_MIN:.0f} mm; pad rocks {(PAD / 2) ** 2 / (2 * R_OUT_MIN):.3f} mm there")
    good = ok and not problems
    print("\nAll parts watertight, fit check clean." if good else "\nSOME PARTS FAILED VALIDATION")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
