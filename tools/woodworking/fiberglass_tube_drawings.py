#!/usr/bin/env python3
"""Numbers and drawings for the Fiberglass Rod Tube (rods-and-fishing/making/accessories/fiberglass-rod-tube.md).

Usage: python3 tools/woodworking/fiberglass_tube_drawings.py
Prints the plan numbers for both tubes and writes
public/static/woodworking/fgtube-{9ft,7ft}-ends.svg (half sections through both ends).

Geometry is in millimetres. This file holds every constant; the printed ends come from
public/static/woodworking-3d/generate_fiberglass_tube_stls.py, which imports it (so it needs the
repo layout). Change a constant, re-run both, then update the page's tables by hand.
Standard library only; reuses the Drawing helper from modern_craftsman_drawings.py.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

IN = 25.4

# ---- the laminate (est.: cloth weight, cured ply thickness and wall are to be measured) ------
LAYERS = 4                 # plies of 6 oz/yd2 E-glass, bias cut
T_LAYER = 0.25             # mm cured thickness per ply, wet layup (est.)
CLOTH_GSM = 203            # 6 oz/yd2
RESIN_PER_GLASS = 1.0      # mass of mixed epoxy per mass of glass, wet layup (est.)
TRIM = 38.0                # mm cut off each end of the cured tube
WASTE = 1.3                # cloth and resin waste factor

# ---- the printed ends (chosen) ---------------------------------------------------------------
BOND_GAP = 0.30            # radial epoxy line between tube OD and collar/cup bore
BOND = 30.0                # bonded length, collar and cup
LIP = 2.0                  # ledge the tube end butts against, radial, collar mouth
LEDGE = 4.0                # ledge thickness
FLANGE = 6.0               # collar flange the cap seats on
THREAD_Z0 = 10.0           # collar thread starts here (a multiple of PITCH, so the cap's phase matches)
PITCH = 5.0                # axial spacing of crests
STARTS = 2
LEAD = PITCH * STARTS      # axial travel per turn
T_H = 2.0                  # thread height, 45 degree flanks
T_CREST = 0.6              # crest flat
T_CLR = 0.25               # radial clearance in the cap (tune with the test coupon)
ROOT_WALL = 3.0            # collar wall under the thread root
CAP_WALL = 3.0             # cap wall outside the thread crest
HEAD = 3.0                 # space above the collar inside the cap
CAP_TOP = 5.0
CUP_FLOOR = 5.0
FELT_T, FELT_RECESS = 1.6, 1.0     # 1/16" felt in a 1 mm recess in the cap; flat on the cup floor
VENT_D = 2.5

COLLAR_H = BOND + LEDGE
assert abs(THREAD_Z0 % PITCH) < 1e-9 and COLLAR_H > THREAD_Z0 > FLANGE
ROOT_FLAT = PITCH - T_CREST - 2 * T_H
assert ROOT_FLAT > 0.2, "flanks leave no root flat"

# ---- the two tubes ---------------------------------------------------------------------------
TUBES = {
    "9ft": dict(label="9′ 4-piece", bore_in=2.25, clear_in=31.5, bundle_in=1.77),
    "7ft": dict(label="7′ 2-piece cane", bore_in=2.00, clear_in=45.0, bundle_in=1.64),
}


def geom(key):
    t = TUBES[key]
    g = dict(t)
    g["bore"] = t["bore_in"] * IN
    g["wall"] = LAYERS * T_LAYER
    g["tube_od"] = t.get("tube_od_mm", g["bore"] + 2 * g["wall"])   # set tube_od_mm once you have measured the real tube
    g["db"] = g["tube_od"] + 2 * BOND_GAP
    g["r_root"] = g["db"] / 2 + ROOT_WALL
    g["r_crest"] = g["r_root"] + T_H
    g["r_out"] = g["r_crest"] + T_CLR + CAP_WALL
    g["mouth"] = g["bore"] - 2 * LIP
    g["cap_h"] = (COLLAR_H + HEAD - FLANGE) + CAP_TOP
    g["tube_len"] = t["clear_in"] * IN - LEDGE - HEAD + (FELT_T - FELT_RECESS) + FELT_T
    g["closed"] = g["tube_len"] + CUP_FLOOR + LEDGE + HEAD + CAP_TOP
    g["mandrel"] = g["tube_len"] + 2 * TRIM
    area = LAYERS * math.pi * (g["bore"] + g["wall"]) * g["mandrel"] * WASTE / 1e6      # m2
    g["glass_g"] = area * CLOTH_GSM
    g["resin_g"] = g["glass_g"] * RESIN_PER_GLASS
    g["cloth_m2"] = area
    assert g["mouth"] >= (t["bundle_in"] + 0.1) * IN, "mouth too small for the rod bundle"
    return g


def thread_profile(u):
    """Radius above the root at axial phase u in [0, PITCH): flat root, 45 degree flank up, flat crest, flank down."""
    rf = ROOT_FLAT / 2
    if u < rf or u >= PITCH - rf:
        return 0.0
    if u < rf + T_H:
        return u - rf
    if u < rf + T_H + T_CREST:
        return T_H
    return T_H - (u - rf - T_H - T_CREST)


def teeth(z0, z1):
    """(z, height) breakpoints of an axial section's tooth line from z0 to z1 (crest/root corners)."""
    pts, z = [], z0
    rf = ROOT_FLAT / 2
    while z < z1 - 1e-9:
        for dz, h in ((rf, 0), (rf + T_H, T_H), (rf + T_H + T_CREST, T_H), (rf + 2 * T_H + T_CREST, 0)):
            if z + dz <= z1:
                pts.append((z + dz, h))
        z += PITCH
    return pts


EXTRA = """
<style>
  .glass{fill:#bcd7c4;stroke:#2f4a38;stroke-width:1.2}
  .cap{fill:#e9a95b;stroke:#6b3f10;stroke-width:1.3;stroke-linejoin:round}
  .pet{fill:#f0d27d;stroke:#6b5420;stroke-width:1.3;stroke-linejoin:round}
  .felt{fill:#9a8a6a;stroke:#4a3320;stroke-width:.8}
  .axis{stroke:#b0452b;stroke-width:1;stroke-dasharray:10 4 2 4;fill:none}
  .brk{stroke:#555;stroke-width:1.2;fill:none}
</style>
"""

S = 9   # px per mm


def draw(key, path):
    g = geom(key)
    r_out = g["r_out"]
    zl, zr = -34, COLLAR_H + HEAD + CAP_TOP + 14
    W = int((zr - zl) * S + 150)
    PANEL = 480
    H = 2 * PANEL + 40
    ox = 60 - zl * S
    # panel 1 (open end): baseline y = 330; panel 2 (plug end): baseline y = 330 + 400
    d = Drawing(W, H, ox, 440, s=S)

    def poly(pts, cls, dy=0):
        d.add(f'<polygon class="{cls}" points="' +
              ' '.join(f'{d.x(z):.1f},{d.y(-r) + dy:.1f}' for z, r in pts) + '"/>')

    def ln(z1, r1, z2, r2, cls, dy=0):
        d.add(f'<line class="{cls}" x1="{d.x(z1):.1f}" y1="{d.y(-r1) + dy:.1f}" x2="{d.x(z2):.1f}" y2="{d.y(-r2) + dy:.1f}"/>')

    rb, rt, rr, rc = g["bore"] / 2, g["tube_od"] / 2, g["r_root"], g["r_crest"]
    rd, rm, rcl = g["db"] / 2, g["mouth"] / 2, g["r_crest"] + T_CLR

    def tooth_line(z0, z1, r_base, sign=1):
        pts = [(z0, r_base)]
        pts += [(z, r_base + sign * h) for z, h in teeth(z0, z1)]
        return pts

    # ------------------------- panel 1: open end (collar + cap) -------------------------
    dy = 0
    d.text(d.x(zl), 34, f"{g['label']}: open end, half section", "h", "start")
    poly([(zl, rt), (BOND, rt), (BOND, rb), (zl, rb)], "glass", dy)
    # collar
    th = tooth_line(THREAD_Z0, COLLAR_H - 1.0, rr)
    pts = [(0, rd), (0, rc), (FLANGE, rc), (FLANGE, rr), (THREAD_Z0, rr)] + th[1:] + \
          [(COLLAR_H, rr), (COLLAR_H, rm), (BOND, rm), (BOND, rd)]
    pts[2] = (FLANGE, r_out)
    pts[1] = (0, r_out)
    poly(pts, "pet", dy)
    # cap
    top = COLLAR_H + HEAD
    cavity = tooth_line(THREAD_Z0 - PITCH, top, rr + T_CLR)
    cav = [(z, r + 0.0) for z, r in cavity if z >= FLANGE] or []
    capp = [(FLANGE, r_out), (top + CAP_TOP, r_out), (top + CAP_TOP, 0), (top, 0), (top, rr + T_CLR + T_H)]
    capp += [(z, r) for z, r in reversed(cav)] + [(FLANGE, rr + T_CLR)]
    poly(capp, "cap", dy)
    d.add(f'<rect class="felt" x="{d.x(top):.1f}" y="{d.y(-rm) + dy:.1f}" width="{FELT_T * S:.1f}" height="{rm * S:.1f}"/>')
    ln(zl, 0, zr, 0, "axis", dy)
    # break marks and labels
    d.text(d.x(zl) + 4, d.y(-rt) - 8, "fiberglass tube (cut off here)", "n", "start")
    d.leader(d.x(-4), d.y(-(rb + rt) / 2), d.x(-12), d.y(-rt) - 70, f"wall {g['wall']:.1f} mm ({LAYERS} plies, est.)", "start")
    d.leader(d.x(14), d.y(-rd - 1), d.x(8), d.y(-rt) - 125, f"bond {BOND:.0f} mm, {BOND_GAP:.1f} mm epoxy line", "middle")
    d.leader(d.x(22), d.y(-rc), d.x(40), d.y(-r_out) - 62, f"thread: {STARTS}-start, {PITCH:.0f} mm pitch, {T_H:.0f} mm tall, 45° flanks", "end")
    d.leader(d.x(top + CAP_TOP / 2), d.y(-r_out + 2), d.x(top + 4), d.y(-r_out) - 30, f"cap Ø{2 * r_out:.1f} mm, fluted", "middle")
    d.leader(d.x(BOND + LEDGE / 2), d.y(-rm), d.x(BOND + 6), d.y(-rm) + 110, f"mouth Ø{g['mouth']:.1f} mm ({g['mouth'] / IN:.2f}″)", "end")
    d.add(f'<text class="n" x="{d.x(top + CAP_TOP + 3):.1f}" y="{d.y(0) - 4:.1f}">felt 1/16″ in a 1 mm recess</text>')

    # ------------------------- panel 2: plug end (cup) ----------------------------------
    dy = PANEL
    d.text(d.x(zl), 34 + dy, f"{g['label']}: permanent plug end, half section", "h", "start")
    zc0 = 0.0     # cup floor outside face at z = 0; tube butts the felt at z = CUP_FLOOR + FELT_T
    poly([(CUP_FLOOR + FELT_T, rt), (zr - 14, rt), (zr - 14, rb), (CUP_FLOOR + FELT_T, rb)], "glass", dy)
    cup = [(zc0, 0), (zc0, r_out), (CUP_FLOOR + BOND, r_out), (CUP_FLOOR + BOND, rd), (CUP_FLOOR, rd), (CUP_FLOOR, VENT_D / 2),
           (zc0, VENT_D / 2)]
    # the vent hole opens the floor, so the cup section is a half-ring at the axis; drawn without the hole's far side
    cup = [(zc0, VENT_D / 2), (zc0, r_out), (CUP_FLOOR + BOND, r_out), (CUP_FLOOR + BOND, rd), (CUP_FLOOR, rd), (CUP_FLOOR, VENT_D / 2)]
    poly(cup, "pet", dy)
    d.add(f'<rect class="felt" x="{d.x(CUP_FLOOR):.1f}" y="{d.y(-rb) + dy:.1f}" width="{FELT_T * S:.1f}" height="{rb * S:.1f}"/>')
    ln(zc0 - 8, 0, zr, 0, "axis", dy)
    d.leader(d.x(CUP_FLOOR + 14), d.y(-rd - 1) + dy, d.x(CUP_FLOOR + 14), d.y(-r_out) + dy - 30, f"bond {BOND:.0f} mm, same {BOND_GAP:.1f} mm line", "middle")
    d.leader(d.x(0.5), d.y(-VENT_D / 2) + dy, d.x(-14), d.y(-8) + dy, f"Ø{VENT_D:.1f} vent, fill with epoxy once bonded", "end")
    d.leader(d.x(CUP_FLOOR / 2), d.y(-r_out + 3) + dy, d.x(CUP_FLOOR / 2 + 1), d.y(-r_out) + dy - 30, f"floor {CUP_FLOOR:.0f} mm", "end")
    d.text(d.x(zr - 14) - 8, d.y(-rt) + dy - 8, "fiberglass tube (cut off here)", "n", "end")

    d.save(path, f"Half sections through both ends of the {g['label']} fiberglass rod tube: the threaded collar and cap, and the bonded plug cup", EXTRA)


def report():
    for key in TUBES:
        g = geom(key)
        print(f"\n=== {g['label']} ===")
        print(f"mandrel / bore           {g['bore']:.2f} mm = {g['bore'] / IN:.3f} in  (bundle {g['bundle_in']} in, mouth {g['mouth'] / IN:.2f} in)")
        print(f"tube wall / OD           {g['wall']:.2f} mm / {g['tube_od']:.2f} mm = {g['tube_od'] / IN:.3f} in  ({LAYERS} plies x {T_LAYER} mm, est.)")
        print(f"collar bond bore         {g['db']:.2f} mm;  root dia {2 * g['r_root']:.1f};  crest dia {2 * g['r_crest']:.1f};  cap dia {2 * g['r_out']:.1f} mm = {2 * g['r_out'] / IN:.2f} in")
        print(f"clear length             {g['clear_in']} in")
        print(f"tube length (glass)      {g['tube_len']:.1f} mm = {g['tube_len'] / IN:.2f} in")
        print(f"closed length overall    {g['closed']:.1f} mm = {g['closed'] / IN:.2f} in")
        print(f"mandrel length           {g['mandrel']:.0f} mm = {g['mandrel'] / IN:.1f} in  (tube + {TRIM:.0f} mm trim each end)")
        print(f"cloth {LAYERS} plies          {g['cloth_m2']:.2f} m2 incl. {int((WASTE - 1) * 100)}% waste = {g['cloth_m2'] / 0.8361:.2f} yd2 -> {g['glass_g']:.0f} g glass")
        print(f"mixed epoxy              about {g['resin_g']:.0f} g (est., {RESIN_PER_GLASS}:1 resin to glass, includes waste)")


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    for key in TUBES:
        draw(key, os.path.join(out, f"fgtube-{key}-ends.svg"))
    report()
