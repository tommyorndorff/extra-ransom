#!/usr/bin/env python3
"""Skadis hook for a cup's finger loop (skadis-organizers.md): the two-tab backplate hook, its arm going out, then right, then up.

Requirements:  pip install manifold3d trimesh numpy matplotlib scipy networkx
Usage:         python3 generate_cup_hook_stl.py   (needs the repo layout: it borrows the preview code from tools/skadis)
Writes cup_hook.stl (mm) and previews/cup_hook.png, and prints the numbers the page quotes. Edit the constants and re-run.

STYLE, measured from a hook file the owner supplied (~/Downloads/hook.stl, source unknown, so its geometry is not copied,
only its sizes): a flat backplate 5 x 50 x 7 mm that sits against the board's front face, two tabs 40 mm apart that go
through two slots one above the other in the same column (each an arm through the board and a drop behind it, 4.5 thick),
and an arm of 7 x 7 mm square section that leaves the backplate with 10 mm root fillets.
AXES: X out from the board (its front face is X = 0, the board is X -5..0), Y up, Z across. Seen in this frame the walker's
right, facing away from the board, is +Z, so the arm turns toward +Z.
PATH: from the backplate's front face the arm goes OUT so that its centre line is 10 mm out, TURNS RIGHT across a clear gap
of 15 mm (between the arm's side face and the lip), then goes UP 5 mm above the leg's top face as a lip.
PRINT as modelled: Z=0 on the bed, so the backplate and the arm lie flat. Leg 2 then stands 29 mm tall and the lip's inner
face bridges 5 mm. PETG, 0.2 mm, 4 walls, supports only if the bridge sags.
"""
import os
import sys

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "skadis"))
import stl_report  # noqa: E402

SEG = 96
# ---- backplate and tabs, measured from the supplied hook (mm) ----
PLATE_X = 5.0          # backplate depth: X 0..5
PLATE_Y0, PLATE_Y1 = 3.0, 53.0
PLATE_Z = 7.0
PLATE_R = 0.7          # corner rounding in plan
TAB_Z = 4.5            # tab thickness (the slot is 5)
TAB_PITCH = 40.0
TAB_DROP_X0 = -10.0    # tab tip; the drop is X -10..-5 behind the board, the arm X -5..+1 through it
TAB_ARM_X1 = 1.0       # 1 mm into the backplate
TAB_DROP_H = 13.0      # drop height, from its tip up to the top of the arm
TAB_ARM_H = 6.5        # arm thickness along Y
# ---- the arm ----
ARM_Y0, ARM_SQ = 18.0, 7.0    # 7 x 7 square section; Y 18..25
ROOT_R = 10.0                 # fillet where the arm meets the backplate
# ---- what the cup needs ----
OUT = 10.0             # arm's centre line, out from the backplate's front face
CLEAR = 15.0           # clear gap along Z between the arm's side face and the lip
LIP_H = 5.0            # lip above the top face of leg 2
# ---- chosen ----
LIP_T = 7.0            # lip thickness along Z (the arm's section)
R_OUT = 3.0            # outer corner rounding, plan and side
R_IN = 2.0             # inside fillets, so the loop doesn't catch
LOAD_KG = 0.6          # design load (est.)
PETG_ACROSS = 20.0     # MPa, PETG across layers, a cautious figure (est.)

X_C = PLATE_X + OUT                    # leg 2's centre line
X_R0, X_R1 = X_C - ARM_SQ / 2, X_C + ARM_SQ / 2
Y_TOP = ARM_Y0 + ARM_SQ                # top face of the arm and of leg 2
Z_LIP0 = ARM_SQ + CLEAR                # the lip's inner face
Z_END = Z_LIP0 + LIP_T


def rect(x0, x1, y0, y1):
    return CrossSection([np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], dtype=float)])


def circle(r, cx, cy):
    return CrossSection.circle(r, SEG).translate((cx, cy))


def rounded(cs, r_out, r_in):
    """Round convex corners by r_out, then fill concave corners by r_in."""
    cs = cs.offset(-r_out, JoinType.Round, 2.0, SEG).offset(r_out, JoinType.Round, 2.0, SEG)
    return cs.offset(r_in, JoinType.Round, 2.0, SEG).offset(-r_in, JoinType.Round, 2.0, SEG)


def along_z(cs, z0, z1):
    return cs.extrude(z1 - z0).translate((0, 0, z0))


def along_x(cs_yz, x0, x1):
    """cs_yz is drawn in (Y, Z); extrude it over X x0..x1."""
    m = cs_yz.extrude(x1 - x0).transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=float))
    return m.translate((x0, 0, 0))


def along_y(cs_zx, y0, y1):
    """cs_zx is drawn in (Z, X); extrude it over Y y0..y1."""
    m = cs_zx.extrude(y1 - y0).transform(np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]], dtype=float))
    return m.translate((0, y0, 0))


def tab(y0):
    prof = rect(TAB_DROP_X0, -5.0, y0, y0 + TAB_DROP_H) + rect(-5.0, TAB_ARM_X1, y0 + TAB_DROP_H - TAB_ARM_H, y0 + TAB_DROP_H)
    return along_z(prof, 0, TAB_Z)


def build():
    plate_prof = rect(0, PLATE_X, PLATE_Y0, PLATE_Y1).offset(-PLATE_R, JoinType.Round, 2.0, SEG).offset(PLATE_R, JoinType.Round, 2.0, SEG)
    plate = along_z(plate_prof, 0, PLATE_Z)
    tabs = tab(0.0) + tab(TAB_PITCH)
    # leg 1 and its root fillets, in plan (X, Y), lying flat 7 thick
    y0, y1 = ARM_Y0, Y_TOP
    lo = rect(PLATE_X, PLATE_X + ROOT_R, y0 - ROOT_R, y0) - circle(ROOT_R, PLATE_X + ROOT_R, y0 - ROOT_R)
    hi = rect(PLATE_X, PLATE_X + ROOT_R, y1, y1 + ROOT_R) - circle(ROOT_R, PLATE_X + ROOT_R, y1 + ROOT_R)
    leg1 = along_z(rect(PLATE_X - 1, X_R1, y0, y1) + lo + hi, 0, ARM_SQ)
    # leg 2 and the lip, in side view (Y, Z), standing 29 tall
    side = rect(y0, y1, 0, Z_END) + rect(y0, y1 + LIP_H, Z_LIP0, Z_END)
    side = rounded(side, R_OUT, R_IN)
    leg2 = along_x(side, X_R0, X_R1)
    # plan shape of both legs (Z, X), with its outer corners rounded: trims the legs' far corners
    plan = rect(0, ARM_SQ, PLATE_X - 1, X_R1) + rect(0, Z_END, X_R0, X_R1)
    plan = rounded(plan, R_OUT, R_IN)
    trim = along_y(plan, 0, 80)
    arm = (leg1 + leg2) ^ trim
    return plate + tabs + arm


def probe_empty(body, x, y, z0, z1):
    return (body ^ Manifold.cube((1.0, 1.0, z1 - z0)).translate((x, y, z0))).volume() < 1e-3


def probe_full(body, x, y, z0, z1):
    p = Manifold.cube((1.0, 1.0, z1 - z0)).translate((x, y, z0))
    return abs((body ^ p).volume() - p.volume()) < 1e-3


def check(body):
    md = body.to_mesh()
    m = trimesh.Trimesh(np.asarray(md.vert_properties)[:, :3], np.asarray(md.tri_verts))
    assert m.is_watertight and m.is_winding_consistent, "not watertight"
    assert len(m.split(only_watertight=False)) == 1, "more than one body"
    lo, hi = m.bounds
    assert abs(lo[0] - TAB_DROP_X0) < 1e-6 and abs(lo[2]) < 1e-6 and abs(lo[1]) < 1e-6, "tab tip or bed not where expected"
    assert abs(hi[2] - Z_END) < 1e-6, "arm does not reach its end"
    # the gap: empty from the arm's side face to the lip, solid either side (probed above the leg, clear of fillets)
    xm, ym = X_C - 0.5, Y_TOP + 2.5
    assert probe_empty(body, xm, ym, ARM_SQ + 0.05, Z_LIP0 - 0.05), "something stands in the gap"
    assert probe_full(body, xm, Y_TOP - 2, ARM_SQ - 0.5, ARM_SQ - 0.05), "leg 1 missing at the gap's edge"
    assert probe_full(body, xm, ym, Z_LIP0 + 1.0, Z_LIP0 + 1.5), "lip missing"
    # the lip stands LIP_H above leg 2's top face (rounded top corners, so test the middle of the lip)
    zl = (Z_LIP0 + Z_END) / 2
    assert probe_full(body, xm, Y_TOP + LIP_H - 1.0, zl - 0.5, zl + 0.5), "lip too short"
    assert probe_empty(body, xm, Y_TOP + LIP_H + 0.1, zl - 0.5, zl + 0.5), "lip too tall"
    # the tabs are 40 apart and the arm is clear of both
    assert ARM_Y0 > TAB_DROP_H and Y_TOP < TAB_PITCH, "arm must sit between the tabs' arms"
    # the arm's centre line is OUT from the plate's front face
    assert abs((X_R0 + X_R1) / 2 - (PLATE_X + OUT)) < 1e-9
    return m


def main():
    m = check(build())
    out = os.path.join(HERE, "cup_hook.stl")
    m.export(out)
    lo, hi = m.bounds
    print(f"bbox {np.round(hi - lo, 1)} mm, volume {m.volume / 1000:.2f} cm3 = {m.volume / 1000 * stl_report.PETG_G_PER_CM3:.1f} g if solid PETG")
    print(f"arm centre line {OUT:g} out from the plate ({PLATE_X + OUT:g} from the board); leg 2 X {X_R0:g}..{X_R1:g}; gap Z {ARM_SQ:g}..{Z_LIP0:g}; lip to Z {Z_END:g}; lip top Y {Y_TOP + LIP_H:g}")
    w = LOAD_KG * 9.81
    s_mod = ARM_SQ * ARM_SQ ** 2 / 6
    for label, lever in (("load at the middle of the gap", CLEAR / 2), ("load at the lip", CLEAR)):
        sig = w * lever / s_mod
        print(f"leg 2 ({LOAD_KG} kg, {label}): {sig:.2f} MPa across layers vs {PETG_ACROSS:g}, factor {PETG_ACROSS / sig:.0f}")
    tris = stl_report.load(out)
    v = tris.reshape(-1, 3)
    pdir = os.path.join(HERE, "previews")
    os.makedirs(pdir, exist_ok=True)
    stl_report.preview(tris, v.min(0), v.max(0), os.path.join(pdir, "cup_hook.png"),
                       views=[(30, -50, "three-quarter"), (90, -90, "plan (as printed)"), (0, -90, "front")])


if __name__ == "__main__":
    main()
