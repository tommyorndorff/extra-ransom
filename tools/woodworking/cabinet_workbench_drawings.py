#!/usr/bin/env python3
"""Drawings for the cabinet-base workbench: a 60 x 24 x 35 bench with light legs, a 3-thick solid
top, a plywood drawer case inside the base for mass, a flush front and a Benchcrafted Classic Leg
Vise on a Crisscross (owned). No tail vise; the right end is laid out for a Veritas Inset Vise later.

Usage: python3 tools/woodworking/cabinet_workbench_drawings.py
Writes public/static/woodworking/cabinet-bench-*.svg and prints the numbers the page repeats.
Inches throughout. x runs along the bench: 0 = the leg-vise end. y runs from the rear face (0) to
the front face (W). z is height above the floor.
Edit the constants and re-run; everything else is derived, and checks() guards the fits.

Sibling of roubo_workbench_drawings.py (the heavy split-top bench).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

_G = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
      9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}


def frac(v):
    """Inches -> 11-3/16″ style label (hyphen between whole and a plain fraction)."""
    whole, rem = divmod(round(v * 16), 16)
    if rem == 0:
        return f"{whole}″"
    g = _G[rem]
    if not whole:
        return g + "″"
    return f"{whole}{'-' if '/' in g else ''}{g}″"


OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- chosen -----------------------------------------------------------------------------------
L, W = 60.0, 24.0                 # overall
TOP_T = 3.0                       # solid slab
TOP_H = 35.0                      # finished top height
N_STRIPS = 15                     # 8/4 strips on edge
OVH_L = 8.0                       # overhang at the leg-vise end
VLEG_W = 5.0                      # vise leg, along the bench
LEG_W = 3.0                       # the three plain legs, along the bench
LEG_T = 3.5                       # all legs, front to back (two 8/4 plies)
OVH_R = 11.5                      # overhang at the far end (room for an inset vise)
BETWEEN = L - OVH_L - VLEG_W - LEG_W - OVH_R    # between the front legs = the case bay
RAIL_T, RAIL_H = 1.75, 3.5        # end rails and long stretchers, from 8/4
STR_Z = 4.0                       # underside of the long stretchers
END_Z = 8.5                       # underside of the lower end rails (staggered above the stretchers)
STR_TEN, END_TEN = 1.0, 2.5       # tenon lengths: stretcher into leg (dry, bolted), end rail into leg (drawbored)
TEN_T = 0.625                     # end-rail tenon thickness
STR_TEN_T = 1.0                   # stretcher tenon thickness (the bolt hole runs down its middle)
STUB_T, STUB_L = 1.0, 1.5         # stub tenon on each front leg into the top: front to back, height
STUB_W_V, STUB_W_P = 3.0, 2.0     # its width along the bench: vise leg, plain front leg
STUB_Y = 2.0                      # stub tenon centre, from the front face
PEG_Z = [14.0, 18.0, 22.0, 26.0]  # 3/4 peg holes in the right front leg, heights above the floor
LAG_L, LAG_CBORE = 4.5, 1.0       # 3/8 lag up through the upper rail, counterbored
LAG_FRONT, LAG_REAR = 18.5, 5.5   # lag positions, y from the rear (both in slots; the stub tenons fix the front)
SLOT_HALF = 3 / 16                # slot allowance each way at the rear lag
CASE_H = 18.5                     # plywood case, sits on the stretchers
CASE_D = 22.0
CASE_SETBACK = 1 / 16             # case front sits this far behind the legs' front faces
CASE_CLR = 1 / 8                  # total side clearance between the case and the legs
PLY, BACK = 0.75, 0.5
REVEAL = 1 / 16                   # around every drawer front
LEFT_FRONTS = [2.5, 3.0, 3.5, 3.625, 4.0]     # top to bottom
RIGHT_FRONTS = [4.5, 5.5, 6.75]
DR_SIDE, DR_LEN = 0.625, 20.0     # drawer sides 5/8 thick, 20 long
RUN_W, RUN_T, RUN_DADO = 0.75, 9 / 16, 1 / 4    # runner: 3/4 tall, 9/16 thick, 1/4 in a dado
RUN_LEN = DR_LEN - 0.75           # runners stop behind the drawer front
RIGHT_RUN_UP = [0.0, 1.0, 0.0]    # right-bank runners raised off the drawer's mid-height (clears the left bank's dados)
DOG_D, DOG_PITCH, DOG_X0 = 0.75, 4.0, 4.0
ROW_Y = 2.5                       # dog row, from the front face
HOLE_CLEAR = 0.5                  # wood between a hole and a leg
HOLD_Y, HOLD_X = 7.0, [18.0, 30.0, 42.0]      # rear holdfast holes: y from the rear, x
CHOP_T, CHOP_TOP_W, CHOP_BOT_W = 2.5, 8.0, 5.0
CHOP_Z0 = 0.5                     # chop foot off the floor
CHOP_FULL = 6.0                   # the chop stays full width this far down from the top

# ---- Benchcrafted Classic Leg Vise + Crisscross instructions, Feb 2025 (stated) -----------------
CRISS_LEN, CRISS_W, CRISS_DEPTH = 18.0, 1.75, 1 + 7 / 16    # mortise in leg and chop
RETRO_STEP_H, RETRO_STEP = 4.0, 3 / 8      # Retro only: top 4 of the mortise is 3/8 wider each side
CRISS_BELOW = 1.0                 # wood under the mortise in the leg
SCREW_TO_CRISS = 1.75             # screw centre to the top of the mortise, minimum
LEG_MIN_W, PART_MIN_T = 4.0, 2.5  # Retro leg width (Solo 3); leg and chop thickness
CHOP_MIN_W, CHOP_MAX_TOP = 5.0, 8.0
SCREW_HOLE = 1.25
BUSH_W, BUSH_D = 2.75, 9 / 16     # bushing counterbore in the leg's front face
FLANGE_D = 3.5                    # front flange
CRISS_TOP = TOP_H - CRISS_BELOW - CRISS_LEN          # mortise starts this far below the top (derived)
SCREW_DROP = CRISS_TOP - SCREW_TO_CRISS              # screw centre below the top (derived maximum)

# ---- Benchcrafted Barrel Nut Hardware, one per stretcher joint -----------------------------------
BOLT_L, BOLT_D = 8.0, 0.5         # 1/2-13 x 8, from a dealer's listing of the set: measure before drilling
BOLT_HOLE = 9 / 16                # Benchcrafted: drill 1/2, then open to 9/16 or 5/8 (stated)
BOLT_PAST = 0.25                  # bolt end past the nut (stated)
NUT_HOLE = 1.0                    # nut hole diameter (stated)
NUT_L = 2.125                     # "over 2" (stated); exact length est.
NUT_HOLE_DEPTH = 1.5              # blind, from the stretcher's inside face
WASHER_T = 0.125                  # est.

# ---- Veritas Inset Vise 05G31.01 instructions (stated); not fitted, the top is laid out for it ---
INSET_L, INSET_W, INSET_DEPTH = 10.75, 3.0, 29 / 32
INSET_TRAVEL, INSET_DOG_MAX = 4.0, 7.75
INSET_EDGE_MIN = 1.5              # dog line at least this far from the bench edge
INSET_END = 0.0                   # the pocket runs out through the end of the top (its handle projects there)

# ---- estimates -----------------------------------------------------------------------------------
HOLDFAST_BELOW = 5.5              # holdfast shank below a 3 top holding 3/4 stock (est.)
DENSITY = {"maple": 38.0, "cherry": 35.0, "secondary": 38.0}    # lb/ft3: soft maple, black cherry (est.)
PLY_DENSITY = 34.0                # birch plywood (est.)

# ---- derived -----------------------------------------------------------------------------------
LEG_LEN = TOP_H - TOP_T
VX0, VX1 = OVH_L, OVH_L + VLEG_W                 # vise leg
RX0, RX1 = VX1 + BETWEEN, VX1 + BETWEEN + LEG_W  # right-hand legs
CX = (VX0 + VX1) / 2                             # screw / Crisscross centreline
END_RAIL_L = W - 2 * LEG_T                       # between the legs of an end frame
CASE_W = BETWEEN - CASE_CLR
CASE_X0 = VX1 + CASE_CLR / 2
CASE_Z0 = STR_Z + RAIL_H
CASE_Y0 = W - CASE_SETBACK - CASE_D
CHOP_NECK_Z = CASE_Z0 + CASE_H    # the chop is down to its foot width by the top of the case
GAP_OVER = LEG_LEN - CASE_Z0 - CASE_H            # open space between the case and the top
BAY = (CASE_W - 3 * PLY) / 2                     # each drawer bay
OPEN_H = CASE_H - 2 * PLY
DR_W = BAY - 2 * REVEAL                          # drawer box and front width
STR_Y = (LEG_T - RAIL_T, LEG_T)                  # rear stretcher, y range
STF_Y = (W - LEG_T, W - LEG_T + RAIL_T)          # front stretcher: against the legs' inside face
BOLT_Z = STR_Z + RAIL_H / 2                      # bolts run down the middle of each stretcher
BOLT_Y = (STF_Y[0] + STF_Y[1]) / 2               # front pair; the rear pair mirrors it
NUT_V = BOLT_L - WASHER_T - VLEG_W - BOLT_PAST - NUT_HOLE / 2    # shoulder to nut centre, vise leg
NUT_P = BOLT_L - WASHER_T - LEG_W - BOLT_PAST - NUT_HOLE / 2     # same, the three plain legs
RAIL_X = [(VX1 - RAIL_T, VX1), (RX0, RX0 + RAIL_T)]   # end rails, flush with the legs' inner faces
INSET_X0 = L - INSET_END - INSET_L
LAG_IN_TOP = LAG_L - (RAIL_H - LAG_CBORE)

EXTRA = """
<style>
  .chop{fill:#cfa972;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .ply{fill:#f1e3c4;stroke:#4a3320;stroke-width:1.2}
  .dr{fill:#f6ecd6;stroke:#4a3320;stroke-width:1.1}
  .ghost{fill:#eef1f4;fill-opacity:.7;stroke:#6b7885;stroke-width:1.2;stroke-dasharray:6 4}
  .metal{fill:#d9dde1;stroke:#4a525a;stroke-width:1.2}
  .scr{stroke:#4a525a;stroke-width:3}
  .hole{fill:#fff;stroke:#4a3320;stroke-width:1}
  .outl{fill:none;stroke:#7a6a5a;stroke-width:1.2;stroke-dasharray:5 3}
  .slot{fill:#fff4d6;stroke:#b0452b;stroke-width:1.2;stroke-dasharray:5 3}
  .ten{fill:#fff;stroke:#4a3320;stroke-width:1.1;stroke-dasharray:3 2}
  .mort{fill:#e9eef5;stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:5 3}
</style>
"""


def hole_positions():
    """Dog-hole centres along the front row, skipping the front legs and the inset-vise pocket."""
    zones = [(VX0, VX1), (RX0, RX1)]
    out, x = [], DOG_X0
    r = DOG_D / 2 + HOLE_CLEAR
    while x + r <= INSET_X0:
        if all(x + r <= a or x - r >= b for a, b in zones):
            out.append(x)
        x += DOG_PITCH
    return out


HOLES = hole_positions()


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r*d.s:.1f}"/>')


def checks():
    assert BETWEEN >= 24, "case bay too narrow"
    assert abs(sum(LEFT_FRONTS) + (len(LEFT_FRONTS) + 1) * REVEAL - OPEN_H) < 1e-9, "left drawer fronts don't fill the opening"
    assert abs(sum(RIGHT_FRONTS) + (len(RIGHT_FRONTS) + 1) * REVEAL - OPEN_H) < 1e-9, "right drawer fronts don't fill the opening"
    # Crisscross and Classic screw
    assert VLEG_W >= LEG_MIN_W and LEG_T >= PART_MIN_T and CHOP_T >= PART_MIN_T, "Crisscross minimums"
    assert CHOP_BOT_W >= CHOP_MIN_W and CHOP_TOP_W <= CHOP_MAX_TOP, "chop width outside the manual's 5 to 8"
    assert (VLEG_W - CRISS_W - 2 * RETRO_STEP) / 2 >= 1.0, "under 1 of leg beside the Retro's stepped mortise"
    assert LEG_T - CRISS_DEPTH >= 1.5, "too little leg behind the Crisscross mortise"
    zs = TOP_H - SCREW_DROP
    assert zs - FLANGE_D / 2 > END_Z + RAIL_H and zs + FLANGE_D / 2 < LEG_LEN - RAIL_H, "screw and nut hit an end rail"
    assert SCREW_DROP - BUSH_W / 2 > TOP_T, "bushing counterbore runs into the top"
    assert CHOP_Z0 + 0.5 <= TOP_H - CRISS_TOP - CRISS_LEN + 1e-9, "under 1/2 of chop below its mortise"
    # joints in the vise leg stay out of the Crisscross mortise
    criss_back = W - CRISS_DEPTH                      # y of the mortise floor
    st_ten_front = BOLT_Y + STR_TEN_T / 2
    assert criss_back - st_ten_front >= 0.5, "front stretcher tenon too close to the Crisscross mortise"
    end_ten_x0 = (RAIL_X[0][0] + RAIL_X[0][1]) / 2 - TEN_T / 2
    assert end_ten_x0 - (CX + CRISS_W / 2) >= 0.375, "end-rail tenon too close to the Crisscross mortise"
    assert END_Z - (STR_Z + RAIL_H) >= 0.75, "stretcher and end-rail mortises too close in height"
    assert STR_TEN <= LEG_W - 0.5 and END_TEN <= LEG_T - 0.75, "tenon too long for the leg"
    # stretcher bolts and barrel nuts
    assert (STR_TEN_T - BOLT_HOLE) / 2 >= 3 / 16, "bolt hole leaves too little stretcher tenon"
    assert (RAIL_T - STR_TEN_T) / 2 >= 0.375, "stretcher tenon shoulders"
    assert criss_back - (BOLT_Y + BOLT_HOLE / 2) >= 0.75, "bolt hole too close to the Crisscross mortise"
    assert END_Z - (BOLT_Z + BOLT_HOLE / 2) >= 1.0, "bolt hole too close to the end-rail mortise"
    assert min(NUT_V, NUT_P) - NUT_HOLE / 2 >= 1.5, "barrel nut too close to the stretcher's shoulder"
    assert RAIL_T - NUT_HOLE_DEPTH >= 0.25 and NUT_HOLE_DEPTH > RAIL_T / 2 + BOLT_D / 2, "barrel-nut hole depth"
    assert CASE_Z0 - (BOLT_Z + NUT_HOLE / 2) >= 1.0, "barrel nut too close to the case"
    # chop clears the drawers; stub tenons; peg holes
    assert CHOP_NECK_Z >= CASE_Z0 + CASE_H and TOP_H - CHOP_FULL > CHOP_NECK_Z, "chop neck must end above the case"
    assert CASE_X0 + PLY + REVEAL - (CX + CHOP_BOT_W / 2) >= 0.5, "chop covers the left drawer bank"
    assert TOP_T - STUB_L >= 1.25 and STUB_Y + STUB_T / 2 <= LEG_T - 0.75, "stub tenon"
    assert STUB_W_V <= VLEG_W - 1 and STUB_W_P <= LEG_W - 1, "stub tenon shoulders"
    for pz in PEG_Z:
        assert STR_Z + RAIL_H + 1 <= pz and (pz + 1 <= END_Z or pz - 1 >= END_Z + RAIL_H) and pz + 1 <= LEG_LEN - RAIL_H, "peg hole in a mortise"
    # runner dados on the two sides of the divider must not meet
    for a in runner_z(0):
        for b in runner_z(1):
            assert abs(a - b) >= RUN_W + 0.25, "runner dados meet in the divider"
    for bank, fronts in ((0, LEFT_FRONTS), (1, RIGHT_FRONTS)):
        z = CASE_H - PLY
        for h, rz in zip(fronts, runner_z(bank)):
            z -= REVEAL
            assert z - h + 0.75 <= rz - RUN_W / 2 and rz + RUN_W / 2 <= z - 0.5, "runner groove too near a drawer side's edge"
            z -= h
    assert INSET_X0 - RX1 >= 0.5, "inset-vise pocket (and its through debris slot) over the leg"
    # case
    assert GAP_OVER >= HOLDFAST_BELOW, "a holdfast shank would hit the case"
    assert CASE_Y0 >= 0 and CASE_Y0 < STR_Y[1], "case misses the rear stretcher"
    assert CASE_D <= 36 and CASE_W <= 48, "case panels don't come out of a sheet"
    assert DR_LEN <= CASE_D - BACK - 1.0, "drawers too long for the case (room for stops)"
    assert DR_SIDE - (RUN_T - RUN_DADO) >= 0.25, "runner groove leaves under 1/4 of drawer side"
    assert min(LEFT_FRONTS) >= RUN_W + 1.5, "shallowest drawer too shallow for its runner"
    # top fixing
    assert TOP_T - LAG_IN_TOP >= 0.75 and LAG_IN_TOP >= 1.75, "lag depth in the top"
    assert LEG_T < LAG_REAR < LAG_FRONT < W - LEG_T, "lags must sit between the legs"
    assert END_RAIL_L >= 12
    # holes
    assert ROW_Y >= INSET_EDGE_MIN and ROW_Y - DOG_D / 2 >= 1.0, "dog row too close to the front"
    assert DOG_PITCH <= INSET_DOG_MAX, "dog pitch over the inset vise's reach"
    assert INSET_X0 - HOLES[-1] <= INSET_DOG_MAX + INSET_TRAVEL, "last dog hole out of the inset vise's reach"
    assert INSET_DEPTH <= TOP_T / 2, "inset-vise pocket deeper than half the top"
    for hx in HOLD_X:
        assert all(hx + 1 <= a or hx - 1 >= b for a, b in RAIL_X), "holdfast hole over an end rail"
    assert LEG_T + 1 < HOLD_Y < W - LEG_T - 1


def chop_pts(c, zy):
    """Chop outline about centreline c: full width at the top, necked to the foot width above the case."""
    a, b = CHOP_TOP_W / 2, CHOP_BOT_W / 2
    return [(c - a, zy(TOP_H)), (c + a, zy(TOP_H)), (c + a, zy(TOP_H - CHOP_FULL)), (c + b, zy(CHOP_NECK_Z)),
            (c + b, zy(CHOP_Z0)), (c - b, zy(CHOP_Z0)), (c - b, zy(CHOP_NECK_Z)), (c - a, zy(TOP_H - CHOP_FULL))]


def bolt_front(d, zy, face, leg_w, nut, sgn, stop=None):
    """One stretcher bolt seen from the front, hidden. face = the leg's outer face; sgn = +1 runs right."""
    end_x = face + sgn * (BOLT_L - WASHER_T)
    nx = face + sgn * (leg_w + nut)
    if stop is not None:
        end_x = min(end_x, stop)
    a, b = sorted((face, end_x))
    d.rect(a, zy(BOLT_Z + BOLT_D / 2), b, zy(BOLT_Z - BOLT_D / 2), "outl")
    if stop is None:
        circle(d, nx, zy(BOLT_Z), NUT_HOLE / 2, "outl")
    a, b = sorted((face, face - sgn * (WASHER_T + 5 / 16)))
    d.rect(a, zy(BOLT_Z + 0.4), b, zy(BOLT_Z - 0.4), "metal")


def runner_z(bank):
    """Runner centre heights above the case underside, top drawer first."""
    out, z = [], CASE_H - PLY
    for i, h in enumerate(LEFT_FRONTS if bank == 0 else RIGHT_FRONTS):
        z -= REVEAL
        out.append(z - h / 2 + (RIGHT_RUN_UP[i] if bank else 0.0))
        z -= h
    return out


def drawer_rects():
    """(bank, x0, z_top, z_bot, height) for each drawer front, z above the floor."""
    out = []
    for bank, fronts in enumerate((LEFT_FRONTS, RIGHT_FRONTS)):
        x0 = CASE_X0 + PLY + bank * (BAY + PLY) + REVEAL
        z = CASE_Z0 + CASE_H - PLY
        for h in fronts:
            z -= REVEAL
            out.append((bank, x0, z, z - h, h))
            z -= h
    return out


# ===========================================================================
# 1. Front elevation
# ===========================================================================
def front(path):
    S = 14
    ZT = 39.0
    zy = lambda z: ZT - z
    d = Drawing(1220, 690, 170, 60, s=S)
    d.text(20, 26, f"Front elevation (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-6):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(L+8):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    d.rect(VX0, zy(LEG_LEN), VX1, zy(0), "leg")
    d.rect(RX0, zy(LEG_LEN), RX1, zy(0), "leg")
    d.rect(VX1, zy(STR_Z + RAIL_H), RX0, zy(STR_Z), "wood")
    bolt_front(d, zy, VX0, VLEG_W, NUT_V, 1)
    bolt_front(d, zy, RX1, LEG_W, NUT_P, -1)
    # case and drawers
    d.rect(CASE_X0, zy(CASE_Z0 + CASE_H), CASE_X0 + CASE_W, zy(CASE_Z0), "ply")
    for bank, x0, z1, z0, h in drawer_rects():
        d.rect(x0, zy(z1), x0 + DR_W, zy(z0), "dr")
        circle(d, x0 + DR_W / 2, zy((z1 + z0) / 2), 0.35, "metal")
    # top, dog holes, reserved pocket
    d.rect(0, zy(TOP_H), L, zy(LEG_LEN), "wood")
    for x in HOLES:
        d.rect(x - DOG_D / 2, zy(TOP_H), x + DOG_D / 2, zy(LEG_LEN), "hid")
    d.rect(INSET_X0, zy(TOP_H), INSET_X0 + INSET_L, zy(TOP_H - INSET_DEPTH), "slot")
    # chop, screw, handle
    for pz in PEG_Z:
        circle(d, (RX0 + RX1) / 2, zy(pz), DOG_D / 2, "hole")
    d.poly(chop_pts(CX, zy), "chop")
    zc = TOP_H - SCREW_DROP
    d.rect(CX - CRISS_W / 2, zy(TOP_H - CRISS_TOP), CX + CRISS_W / 2, zy(TOP_H - CRISS_TOP - CRISS_LEN), "outl")
    circle(d, CX, zy(zc), FLANGE_D / 2, "metal")
    d.rect(CX - 0.4, zy(zc) - 6, CX + 0.4, zy(zc) + 6, "metal")
    circle(d, CX, zy(zc), 0.9, "metal")
    # labels
    yt = d.y(zy(TOP_H))
    d.leader(d.x(CX - 1.7), d.y(zy(zc)), d.x(VX0 - 3), d.y(zy(zc)) - 30, "Classic screw; park the handle upright", "end")
    d.leader(d.x(CX - CRISS_W / 2), d.y(zy(9)), d.x(VX0 - 3), d.y(zy(9)), f"Crisscross mortise {frac(CRISS_LEN)}", "end")
    d.leader(d.x(CX - 3.6), d.y(zy(TOP_H - 4.5)), d.x(VX0 - 3), d.y(zy(TOP_H - 6)), f"chop {frac(CHOP_T)} thick,", "end")
    d.text(d.x(VX0 - 3) - 3, d.y(zy(TOP_H - 6)) + 18, "necked above the drawers", "n", "end")
    d.text(d.x((HOLES[1] + HOLES[-1]) / 2), yt - 8, f"{len(HOLES)} × ¾″ dog holes, {frac(DOG_PITCH)} pitch (hidden)", "n")
    d.leader(d.x(INSET_X0 + INSET_L - 1), yt + 4, d.x(L + 1.5), yt - 22, "inset-vise pocket (later)", "start")
    d.leader(d.x((RX0 + RX1) / 2 + 0.4), d.y(zy(PEG_Z[1])), d.x(RX1 + 2), d.y(zy(PEG_Z[1])), "¾″ peg holes", "start")
    d.leader(d.x(RX0 - 1), d.y(zy(STR_Z + 0.6)), d.x(RX1 + 2), d.y(zy(STR_Z + 0.6)) + 4,
             f"stretcher {frac(RAIL_T)} × {frac(RAIL_H)}, set back {frac(LEG_T - RAIL_T)}", "start")
    d.leader(d.x(RX0 - 1), d.y(zy(CASE_Z0 + CASE_H + GAP_OVER / 2)), d.x(RX1 + 2), d.y(zy(CASE_Z0 + CASE_H + GAP_OVER / 2)),
             f"{frac(GAP_OVER)} open shelf", "start")
    d.leader(d.x(CASE_X0 + CASE_W - 0.4), d.y(zy(CASE_Z0 + 6)), d.x(RX1 + 2), d.y(zy(CASE_Z0 + 6)),
             f"plywood case {frac(CASE_W)} × {frac(CASE_H)}", "start")
    d.leader(d.x(VX0 - 0.4), d.y(zy(BOLT_Z)), d.x(VX0 - 3), d.y(zy(BOLT_Z)), f"½″ × {frac(BOLT_L)} bolt, barrel nut", "end")
    d.text(d.x(VX0 - 3) - 3, d.y(zy(BOLT_Z)) + 16, "behind the stretcher", "n", "end")
    # dimensions
    base = d.y(zy(0)) + 24
    for a, b in ((0, VX0), (VX0, VX1), (VX1, RX0), (RX0, RX1), (RX1, L)):
        d.dim_h(a, b, base, frac(b - a), d.y(zy(0)))
    d.dim_h(0, L, base + 30, frac(L) + " overall", d.y(zy(0)))
    d.dim_v(zy(TOP_H), zy(0), d.x(-5), frac(TOP_H) + " top height", d.x(0))
    d.dim_v(zy(TOP_H), zy(LEG_LEN), d.x(L) + 22, frac(TOP_T), d.x(L), left=False)
    d.dim_v(zy(STR_Z), zy(0), d.x(VX1 + 4), frac(STR_Z), d.x(VX1))
    d.save(path, "Cabinet-base workbench, front elevation", EXTRA)


# ===========================================================================
# 2. Plan
# ===========================================================================
def plan(path):
    S = 14
    d = Drawing(1080, 640, 110, 90, s=S)
    fy = lambda yf: W - yf
    d.text(20, 26, f"Plan: leg vise at the front left (1 in = {S} px)", "h", "start")
    d.rect(0, 0, L, W, "wood")
    for i in range(1, N_STRIPS):
        d.line(0, i * W / N_STRIPS, L, i * W / N_STRIPS, "hid")
    # hidden base
    for x0, x1 in ((VX1 - LEG_W, VX1), (RX0, RX1)):
        d.rect(x0, 0, x1, LEG_T, "outl")
    d.rect(VX0, W - LEG_T, VX1, W, "outl")
    d.rect(RX0, W - LEG_T, RX1, W, "outl")
    for a, b in RAIL_X:
        d.rect(a, LEG_T, b, W - LEG_T, "outl")
        cx = (a + b) / 2
        d.rect(cx - 0.3, LAG_FRONT - 0.4, cx + 0.3, LAG_FRONT + 0.4, "metal")
        d.rect(cx - 0.3, LAG_REAR - 0.55, cx + 0.3, LAG_REAR + 0.55, "metal")
    d.rect(CASE_X0, CASE_Y0, CASE_X0 + CASE_W, CASE_Y0 + CASE_D, "outl")
    for c, wd in ((CX, STUB_W_V), ((RX0 + RX1) / 2, STUB_W_P)):
        d.rect(c - wd / 2, fy(STUB_Y + STUB_T / 2), c + wd / 2, fy(STUB_Y - STUB_T / 2), "ten")
    # holes
    for x in HOLES:
        circle(d, x, fy(ROW_Y), DOG_D / 2, "hole")
    for x in HOLD_X:
        circle(d, x, HOLD_Y, DOG_D / 2, "hole")
    d.rect(INSET_X0, fy(ROW_Y) - INSET_W / 2, INSET_X0 + INSET_L, fy(ROW_Y) + INSET_W / 2, "slot")
    # leg vise
    d.rect(CX - CHOP_TOP_W / 2, W, CX + CHOP_TOP_W / 2, W + CHOP_T, "chop")
    d.add(f'<line class="scr" x1="{d.x(CX):.1f}" y1="{d.y(W+CHOP_T):.1f}" x2="{d.x(CX):.1f}" y2="{d.y(W+CHOP_T+4):.1f}"/>')
    d.rect(CX - 6, W + CHOP_T + 4, CX + 6, W + CHOP_T + 4.8, "metal")
    # labels
    yb = d.y(W)
    d.leader(d.x(HOLES[3]), d.y(fy(ROW_Y)) + 6, d.x(HOLES[3]) + 10, yb + 40, f"¾″ dog holes, {frac(ROW_Y)} from the front, {frac(DOG_PITCH)} pitch; none over a leg", "start")
    d.leader(d.x(INSET_X0 + 5), d.y(fy(ROW_Y) + INSET_W / 2), d.x(L), yb + 66, f"reserved: inset-vise pocket {frac(INSET_L)} × {frac(INSET_W)} × 29/32″ deep, open at the end", "end")
    d.leader(d.x(HOLD_X[1]), d.y(HOLD_Y) - 6, d.x(HOLD_X[1]) + 14, d.y(0) - 16, f"3 holdfast holes, {frac(HOLD_Y)} from the rear", "start")
    d.text(d.x(CASE_X0 + CASE_W / 2), d.y((N_STRIPS // 2 + 0.5) * W / N_STRIPS) + 4, f"case under (dashed), {frac(CASE_W)} × {frac(CASE_D)}", "n")
    cxr = (RAIL_X[1][0] + RAIL_X[1][1]) / 2
    d.leader(d.x(cxr) + 5, d.y(LAG_FRONT), d.x(RX1 + 1.5), d.y(LAG_FRONT) - 6, "lag in a short slot", "start")
    d.leader(d.x(cxr) + 5, d.y(LAG_REAR), d.x(RX1 + 1.5), d.y(LAG_REAR) + 2, "lag in a long slot", "start")
    d.leader(d.x(CX + STUB_W_V / 2), d.y(fy(STUB_Y)), d.x(CX + 9), yb + 118, "stub tenon up from each front leg (dashed)", "start")
    d.leader(d.x(CX + 6), d.y(W + CHOP_T + 4.4), d.x(CX + 9), d.y(W + CHOP_T + 4.4), "Classic leg vise (closed)", "start")
    d.dim_h(0, L, d.y(0) - 44, frac(L) + " overall", d.y(0))
    d.dim_v(0, W, d.x(-4), frac(W), d.x(0))
    d.save(path, "Cabinet-base workbench, plan", EXTRA)


# ===========================================================================
# 3. End elevation, from the leg-vise end
# ===========================================================================
def end(path):
    S = 16
    ZT = 37.5
    zy = lambda z: ZT - z
    d = Drawing(860, 720, 150, 50, s=S)
    d.text(20, 26, f"End elevation, from the leg-vise end (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-6):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(W+16):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    d.rect(CASE_Y0, zy(CASE_Z0 + CASE_H), CASE_Y0 + CASE_D, zy(CASE_Z0), "ghost")
    d.rect(0, zy(TOP_H), W, zy(LEG_LEN), "wood")
    for y0 in (0, W - LEG_T):
        d.rect(y0, zy(LEG_LEN), y0 + LEG_T, zy(0), "leg")
    for z0 in (LEG_LEN - RAIL_H, END_Z):
        d.rect(LEG_T, zy(z0 + RAIL_H), W - LEG_T, zy(z0), "wood")
    for y0, y1 in (STR_Y, STF_Y):
        d.rect(y0, zy(STR_Z + RAIL_H), y1, zy(STR_Z), "wood")
        circle(d, (y0 + y1) / 2, zy(BOLT_Z), BOLT_D / 2, "metal")
    d.rect(W - STUB_Y - STUB_T / 2, zy(LEG_LEN + STUB_L), W - STUB_Y + STUB_T / 2, zy(LEG_LEN), "ten")
    # lags
    for yl in (LAG_REAR, LAG_FRONT):
        d.add(f'<line class="scr" x1="{d.x(yl):.1f}" y1="{d.y(zy(LEG_LEN - RAIL_H + LAG_CBORE)):.1f}" x2="{d.x(yl):.1f}" y2="{d.y(zy(LEG_LEN + LAG_IN_TOP)):.1f}"/>')
    # dog hole
    d.rect(W - ROW_Y - DOG_D / 2, zy(TOP_H), W - ROW_Y + DOG_D / 2, zy(LEG_LEN), "hid")
    # chop, screw, handle, mortise
    d.rect(W, zy(TOP_H), W + CHOP_T, zy(CHOP_Z0), "chop")
    zc = TOP_H - SCREW_DROP
    d.add(f'<line class="scr" x1="{d.x(W - LEG_T - 1.5):.1f}" y1="{d.y(zy(zc)):.1f}" x2="{d.x(W + CHOP_T + 4):.1f}" y2="{d.y(zy(zc)):.1f}"/>')
    d.rect(W + CHOP_T + 4, zy(zc + 6), W + CHOP_T + 4.8, zy(zc - 6), "metal")
    d.rect(W - LEG_T - 0.6, zy(zc + 1.6), W - LEG_T, zy(zc - 1.6), "metal")
    d.rect(W - CRISS_DEPTH, zy(TOP_H - CRISS_TOP), W + CRISS_DEPTH, zy(TOP_H - CRISS_TOP - CRISS_LEN), "mort")
    # labels
    d.leader(d.x(W + CRISS_DEPTH), d.y(zy(8)), d.x(W + 5), d.y(zy(8)), "Crisscross", "start")
    d.text(d.x(W + 5) + 3, d.y(zy(8)) + 17, f"{frac(CRISS_DEPTH)} into leg and chop", "n", "start")
    d.leader(d.x(W - LEG_T - 0.6), d.y(zy(zc + 1)), d.x(W - LEG_T - 3), d.y(zy(zc)) - 28, "nut on the back of the leg", "end")
    d.leader(d.x(LAG_REAR), d.y(zy(LEG_LEN - 1.5)), d.x(LAG_REAR) + 14, d.y(zy(LEG_LEN - RAIL_H)) + 22, f"⅜″ × {frac(LAG_L)} lags in slots", "start")
    d.leader(d.x(W - STUB_Y), d.y(zy(LEG_LEN + STUB_L / 2)), d.x(W - 7), d.y(zy(TOP_H)) - 16, f"stub tenon {frac(STUB_T)} × {frac(STUB_L)} into the top", "end")
    d.text(d.x((CASE_Y0 + W) / 2), d.y(zy(CASE_Z0 + CASE_H / 2 - 1.5)), "case (ghost) on the", "n")
    d.text(d.x((CASE_Y0 + W) / 2), d.y(zy(CASE_Z0 + CASE_H / 2 - 1.5)) + 14, "two long stretchers", "n")
    d.text(d.x(W / 2), d.y(zy(STR_Z + RAIL_H / 2)) + 4, "← stretchers, bolted →", "n")
    # dims
    base = d.y(zy(0)) + 26
    d.dim_h(0, W, base + 28, frac(W), d.y(zy(0)))
    d.dim_h(0, LEG_T, base, frac(LEG_T), d.y(zy(0)))
    d.dim_h(LEG_T, W - LEG_T, base, frac(END_RAIL_L), d.y(zy(0)))
    d.dim_h(W - LEG_T, W, base, frac(LEG_T), d.y(zy(0)))
    d.dim_v(zy(TOP_H), zy(0), d.x(-6.5), frac(TOP_H), d.x(0))
    d.dim_v(zy(LEG_LEN), zy(0), d.x(-3.2), frac(LEG_LEN) + " leg", d.x(0))
    d.dim_v(zy(END_Z), zy(0), d.x(LEG_T + 2.2), frac(END_Z), d.x(LEG_T))
    d.dim_v(zy(TOP_H), zy(zc), d.x(W + CHOP_T + 9), frac(SCREW_DROP) + " to the screw", d.x(W + CHOP_T + 4.8), left=False)
    d.save(path, "Cabinet-base workbench, end elevation", EXTRA)


# ===========================================================================
# 4. Case: front view and side section
# ===========================================================================
def case(path):
    S = 20
    d = Drawing(1370, 560, 80, 80, s=S)
    d.text(20, 26, f"Drawer case: front view and section through the left bank (1 in = {S} px)", "h", "start")
    zy = lambda z: CASE_H - z                     # z measured from the case's underside
    # front view
    d.rect(0, 0, CASE_W, CASE_H, "ply")
    d.rect(PLY, PLY, PLY + BAY, CASE_H - PLY, "hole")
    d.rect(2 * PLY + BAY, PLY, CASE_W - PLY, CASE_H - PLY, "hole")
    for bank, x0, z1, z0, h in drawer_rects():
        xa = x0 - CASE_X0
        d.rect(xa, zy(z1 - CASE_Z0), xa + DR_W, zy(z0 - CASE_Z0), "dr")
        circle(d, xa + DR_W / 2, zy((z1 + z0) / 2 - CASE_Z0), 0.3, "metal")
        d.text(d.x(xa + DR_W / 2 + 3), d.y(zy((z1 + z0) / 2 - CASE_Z0)) + 4, frac(h), "t")
    yb = d.y(CASE_H) + 24
    d.dim_h(0, PLY, yb, "", d.y(CASE_H))
    d.dim_h(PLY, PLY + BAY, yb, frac(BAY) + " bay", d.y(CASE_H))
    d.dim_h(2 * PLY + BAY, CASE_W - PLY, yb, frac(BAY) + " bay", d.y(CASE_H))
    d.dim_h(0, CASE_W, yb + 28, frac(CASE_W), d.y(CASE_H))
    d.dim_v(0, CASE_H, d.x(-1.6), frac(CASE_H), d.x(0))
    d.text(d.x(CASE_W / 2), d.y(0) - 10, f"¾″ plywood; {frac(REVEAL)} reveal round every front; fronts {frac(DR_W)} wide", "n")
    # side section
    X = CASE_W + 6.5
    d.rect(X, 0, X + CASE_D, PLY, "ply")
    d.rect(X, CASE_H - PLY, X + CASE_D, CASE_H, "ply")
    d.rect(X, PLY, X + BACK, CASE_H - PLY, "ply")                 # back (rear is at the left)
    z = CASE_H - PLY
    for h in LEFT_FRONTS:
        z -= REVEAL
        zt, zb = z, z - h
        d.rect(X + CASE_D - DR_LEN, zy(zt), X + CASE_D, zy(zb), "dr")
        z -= h
    for zm in runner_z(0):
        d.rect(X + CASE_D - 0.75 - RUN_LEN, zy(zm + RUN_W / 2), X + CASE_D - 0.75, zy(zm - RUN_W / 2), "leg")
    d.text(d.x(X + CASE_D / 2), d.y(0) - 10, "section: rear at the left, drawer fronts flush at the right", "n")
    d.leader(d.x(X + 6), d.y(zy(PLY + REVEAL + LEFT_FRONTS[-1] / 2)), d.x(X + 3), d.y(CASE_H) + 60,
             f"runner {frac(RUN_W)} × {frac(RUN_T)}, {frac(RUN_DADO)} in a dado, in a groove in the drawer side", "start")
    d.leader(d.x(X + BACK / 2), d.y(CASE_H / 2), d.x(X - 1), d.y(CASE_H / 2) - 30, f"{frac(BACK)} back", "end")
    d.dim_h(X, X + CASE_D, yb, frac(CASE_D), d.y(CASE_H))
    d.dim_h(X + CASE_D - DR_LEN, X + CASE_D, yb + 28, f"drawer {frac(DR_LEN)}", d.y(CASE_H))
    d.save(path, "Cabinet-base workbench, drawer case", EXTRA)


# ===========================================================================
# 5. Vise leg and chop
# ===========================================================================
def legvise(path):
    S = 16
    ZT = 36.0
    zy = lambda z: ZT - z
    d = Drawing(1400, 720, 170, 50, s=S)
    d.text(20, 26, f"Vise leg and chop from the front, and a section through the leg (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-8):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(36):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    x0 = 2.0
    lc = x0 + VLEG_W / 2
    d.rect(x0, zy(LEG_LEN), x0 + VLEG_W, zy(0), "leg")
    d.rect(x0 - 3, zy(TOP_H), x0 + VLEG_W + 3, zy(LEG_LEN), "ghost")
    d.text(d.x(x0 + VLEG_W + 3) + 6, d.y(zy(LEG_LEN + TOP_T / 2)) + 4, "benchtop", "n", "start")
    zm0, zm1 = TOP_H - CRISS_TOP, TOP_H - CRISS_TOP - CRISS_LEN
    zc = TOP_H - SCREW_DROP

    def cutouts(c):
        d.rect(c - CRISS_W / 2, zy(zm0), c + CRISS_W / 2, zy(zm1), "mort")
        d.rect(c - CRISS_W / 2 - RETRO_STEP, zy(zm0), c + CRISS_W / 2 + RETRO_STEP, zy(zm0 - RETRO_STEP_H), "outl")
        circle(d, c, zy(zc), SCREW_HOLE / 2, "hole")

    cutouts(lc)
    circle(d, lc, zy(zc), BUSH_W / 2, "outl")
    # rail mortises in the leg's inner (right) face and rear face, hidden
    d.rect(x0 + VLEG_W - STR_TEN, zy(STR_Z + RAIL_H), x0 + VLEG_W, zy(STR_Z), "ten")
    bolt_front(d, zy, x0, VLEG_W, NUT_V, 1, stop=x0 + VLEG_W)
    rc = x0 + VLEG_W - RAIL_T / 2
    d.rect(rc - TEN_T / 2, zy(END_Z + RAIL_H), rc + TEN_T / 2, zy(END_Z), "ten")
    d.rect(rc - TEN_T / 2, zy(LEG_LEN - 0.75), rc + TEN_T / 2, zy(LEG_LEN - RAIL_H), "ten")
    d.rect(lc - STUB_W_V / 2, zy(LEG_LEN + STUB_L), lc + STUB_W_V / 2, zy(LEG_LEN), "leg")
    cc = 29.0
    d.poly(chop_pts(cc, zy), "chop")
    cutouts(cc)
    d.text(d.x(cc), d.y(zy(TOP_H)) - 12, "chop: cut long, trim flush with the top last", "n")
    lx = d.x(x0 + VLEG_W + 3.4)
    d.leader(d.x(lc + CRISS_W / 2), d.y(zy(10)), lx, d.y(zy(10)), f"mortise {frac(CRISS_LEN)} × {frac(CRISS_W)} × {frac(CRISS_DEPTH)} deep", "start")
    d.leader(d.x(lc + CRISS_W / 2 + RETRO_STEP), d.y(zy(zm0 - 2)), lx, d.y(zy(zm0 - 2)), f"Retro only: top {frac(RETRO_STEP_H)} is {frac(RETRO_STEP)} wider each side", "start")
    d.leader(d.x(lc + BUSH_W / 2), d.y(zy(zc + 0.6)), lx, d.y(zy(zc + 2.2)), f"{frac(SCREW_HOLE)} hole; {frac(BUSH_W)} × {frac(BUSH_D)} counterbore", "start")
    d.leader(d.x(rc + TEN_T / 2), d.y(zy(END_Z + 1.5)), lx, d.y(zy(END_Z + 5)), "end-rail mortises (from the rear face)", "start")
    d.leader(d.x(x0 + VLEG_W), d.y(zy(STR_Z + 1)), lx, d.y(zy(STR_Z + 2.4)), f"stretcher mortise {frac(STR_TEN)} deep; {frac(BOLT_HOLE)} bolt hole through", "start")
    d.dim_v(zy(TOP_H), zy(zm0), d.x(x0 - 3) - 8, frac(CRISS_TOP) + " to the mortise", d.x(x0))
    d.dim_v(zy(TOP_H), zy(zc), d.x(x0 - 3) - 44, frac(SCREW_DROP) + " to the screw (max)", d.x(x0))
    d.dim_v_text(zy(zm1), zy(0), d.x(x0) - 10, frac(CRISS_BELOW), d.x(x0), side="left")
    d.dim_h(x0, x0 + VLEG_W, d.y(zy(0)) + 24, f"leg {frac(VLEG_W)}", d.y(zy(0)))
    d.dim_h(cc - CHOP_TOP_W / 2, cc + CHOP_TOP_W / 2, d.y(zy(0)) + 24, f"chop {frac(CHOP_TOP_W)} at the top, {frac(CHOP_BOT_W)} below the neck", d.y(zy(0)))
    # ---- horizontal section through the vise leg (looking down), drawn 2.5x ----
    K = 2.5
    sx, sy = 42.0, 14.0                            # origin in drawing inches
    px = lambda x: sx + (x - VX0) * K
    py = lambda y: sy + (y - (W - LEG_T)) * K     # rear face at the top, front at the bottom
    d.text(d.x(px(CX)), d.y(sy - 2.2 * K) - 34, "Section through the vise leg, looking down", "h")
    d.text(d.x(px(CX)), d.y(sy - 2.2 * K) - 16, "(rear at the top; the two rails are at different heights)", "n")
    d.rect(px(VX0), py(W - LEG_T), px(VX1), py(W), "leg")
    d.rect(px(CX - CRISS_W / 2), py(W - CRISS_DEPTH), px(CX + CRISS_W / 2), py(W), "mort")
    ty = (STF_Y[0] + STF_Y[1]) / 2
    d.rect(px(VX1), py(STF_Y[0]), px(VX1 + 4.4), py(STF_Y[1]), "wood")
    d.rect(px(VX1 - STR_TEN), py(ty - STR_TEN_T / 2), px(VX1), py(ty + STR_TEN_T / 2), "ten")
    nx, nut_front = VX1 + NUT_V, STF_Y[0] + NUT_HOLE_DEPTH - 0.125
    d.rect(px(nx - NUT_HOLE / 2), py(nut_front - NUT_L), px(nx + NUT_HOLE / 2), py(nut_front), "metal")
    d.rect(px(VX0), py(ty - BOLT_D / 2), px(VX0 + BOLT_L - WASHER_T), py(ty + BOLT_D / 2), "metal")
    d.rect(px(VX0 - WASHER_T), py(ty - 0.6), px(VX0), py(ty + 0.6), "metal")
    d.rect(px(VX0 - WASHER_T - 5 / 16), py(ty - 0.375), px(VX0 - WASHER_T), py(ty + 0.375), "metal")
    d.leader(d.x(px(nx)), d.y(py(nut_front - NUT_L + 0.2)), d.x(px(nx + 0.9)), d.y(py(W - LEG_T - 1.2)), "barrel nut", "start")
    d.dim_h(px(VX1), px(nx), d.y(py(STF_Y[1])) + 26, frac(NUT_V), d.y(py(STF_Y[1])))
    rx = (RAIL_X[0][0] + RAIL_X[0][1]) / 2
    d.rect(px(RAIL_X[0][0]), py(W - LEG_T - 2.2), px(RAIL_X[0][1]), py(W - LEG_T), "wood")
    d.rect(px(rx - TEN_T / 2), py(W - LEG_T), px(rx + TEN_T / 2), py(W - LEG_T + END_TEN), "ten")
    d.text(d.x(px(CX)), d.y(py(W)) + 16, "front face (flush with the top)", "n")
    d.leader(d.x(px(CX)), d.y(py(W - 0.6)), d.x(px(VX0)) - 8, d.y(py(W)) + 44, "Crisscross mortise", "start")
    d.leader(d.x(px(VX1 + 0.5)), d.y(py(STF_Y[1] - 0.3)), d.x(px(VX1 + 0.4)), d.y(py(W)) + 44, f"front stretcher, dry tenon {frac(STR_TEN)}", "start")
    d.leader(d.x(px(RAIL_X[0][0] + 0.3)), d.y(py(W - LEG_T - 1.2)), d.x(px(RAIL_X[0][0])) - 16, d.y(py(W - LEG_T - 1.2)), f"lower end rail, tenon {frac(END_TEN)}", "end")
    d.save(path, "Cabinet-base workbench, vise leg and chop", EXTRA)


# ===========================================================================
# numbers for the page
# ===========================================================================
ROUGH = {"8/4": 2.0, "12/4": 3.0, "4/4": 1.0}


def species(name):
    """Maple top and chop; cherry base and drawer fronts (two owned 8/4 boards); anything stable for the hidden drawer parts."""
    if name.startswith(("Top strips", "Chop")):
        return "maple"
    if name.startswith(("Drawer sides", "Drawer back", "Drawer runners")):
        return "secondary"
    return "cherry"


def cutlist():
    # (name, qty, T, W, L, stock)
    solid = [
        ("Top strips (on edge)", N_STRIPS, W / N_STRIPS, TOP_T, L, "8/4"),
        ("Vise-leg plies (incl. stub tenon)", 2, LEG_T / 2, VLEG_W, LEG_LEN + STUB_L, "8/4"),
        ("Front plain-leg plies (incl. stub tenon)", 2, LEG_T / 2, LEG_W, LEG_LEN + STUB_L, "8/4"),
        ("Rear-leg plies", 4, LEG_T / 2, LEG_W, LEG_LEN, "8/4"),
        ("End rails, upper and lower (incl. tenons)", 4, RAIL_T, RAIL_H, END_RAIL_L + 2 * END_TEN, "8/4"),
        ("Long stretchers (incl. tenons)", 2, RAIL_T, RAIL_H, BETWEEN + 2 * STR_TEN, "8/4"),
        ("Chop (cut long)", 1, CHOP_T, CHOP_TOP_W, TOP_H - CHOP_Z0 + 3, "12/4"),
        ("Drawer runners", 2 * (len(LEFT_FRONTS) + len(RIGHT_FRONTS)), RUN_T, RUN_W, RUN_LEN, "4/4"),
    ]
    for h in LEFT_FRONTS + RIGHT_FRONTS:
        solid.append((f"Drawer front {frac(h)}", 1, 0.75, h, DR_W, "4/4"))
        solid.append((f"Drawer sides {frac(h)}", 2, DR_SIDE, h, DR_LEN, "4/4"))
        solid.append((f"Drawer back {frac(h)}", 1, DR_SIDE, h - 0.75, DR_W - DR_SIDE, "4/4"))
    ply = [
        ("Case top and bottom", 2, PLY, CASE_D, CASE_W, "¾ ply"),
        ("Case sides and divider", 3, PLY, CASE_D - BACK, OPEN_H, "¾ ply"),
        ("Case back (between top and bottom)", 1, BACK, OPEN_H, CASE_W, "½ ply"),
        ("Drawer bottoms", len(LEFT_FRONTS) + len(RIGHT_FRONTS), 0.25, DR_LEN - 0.5, DR_W - DR_SIDE, "¼ ply"),
    ]
    return solid, ply


def numbers():
    solid, ply = cutlist()
    print("---- solid cut list (finished sizes) ----")
    net, rough = {}, {}
    for name, q, t, w, l, st in solid:
        b = q * t * w * l / 144.0
        r = q * ROUGH[st] * (w + 0.5) * (l + 1.0) / 144.0
        k = f"{species(name)} {st}"
        net[k] = net.get(k, 0) + b
        rough[k] = rough.get(k, 0) + r
        print(f"{q} x {name}: {frac(t)} x {frac(w)} x {frac(l)}  ({b:.1f} bf net, {species(name)} {st})")
    for st in net:
        print(f"{st}: net {net[st]:.1f} bf; as rough blanks {rough[st]:.1f} bf; x1.3 to order, rounded up = {math.ceil(rough[st]*1.3)} bf")
    dr = [x for x in solid if x[0].startswith("Drawer ") and "runner" not in x[0]]
    print(f"  of the 4/4: drawer parts net {sum(q*t*w*l for _n, q, t, w, l, _s in dr)/144:.1f} bf")
    print("---- plywood ----")
    area = {}
    for name, q, t, w, l, st in ply:
        area[st] = area.get(st, 0) + q * w * l
        print(f"{q} x {name}: {frac(t)} x {frac(w)} x {frac(l)}  ({st})")
    for st, a in area.items():
        print(f"{st}: {a/144:.1f} sq ft = {a/(48*96)*100:.0f}% of a 4x8 sheet")
    solid_lb = sum(q * t * w * l * DENSITY[species(n)] for n, q, t, w, l, _s in solid) / 1728.0
    vol_p = sum(q * t * w * l for _n, q, t, w, l, _s in ply) / 1728.0
    top_lb = L * W * TOP_T / 1728.0 * DENSITY["maple"]
    print("---- weight (est.) ----")
    print(f"top {top_lb:.0f} lb; all solid wood {solid_lb:.0f} lb; plywood {vol_p*PLY_DENSITY:.0f} lb; "
          f"empty bench about {solid_lb + vol_p*PLY_DENSITY:.0f} lb before hardware and tools")
    print(f"leg section: plain {LEG_T*LEG_W:.1f} sq in, vise {LEG_T*VLEG_W:.1f} sq in")
    print("---- layout ----")
    print("between legs", frac(BETWEEN), " case", frac(CASE_W), "x", frac(CASE_D), "x", frac(CASE_H),
          " bay", frac(BAY), " opening", frac(OPEN_H), " drawer width", frac(DR_W))
    print("case z", frac(CASE_Z0), "to", frac(CASE_Z0 + CASE_H), " gap over the case", frac(GAP_OVER))
    print("vise leg x", frac(VX0), "-", frac(VX1), " right legs x", frac(RX0), "-", frac(RX1), " rear-left leg x", frac(VX1 - LEG_W), "-", frac(VX1))
    print("Crisscross mortise starts", frac(CRISS_TOP), "below the top; screw", frac(SCREW_DROP), "below the top (max),",
          frac(TOP_H - SCREW_DROP), "above the floor")
    print("front stretcher set back", frac(LEG_T - RAIL_T), "; wood between its tenon and the Crisscross mortise",
          frac(W - CRISS_DEPTH - (BOLT_Y + STR_TEN_T / 2)), "; bolt hole to that mortise",
          frac(W - CRISS_DEPTH - BOLT_Y - BOLT_HOLE / 2))
    print("barrel nuts:", frac(BOLT_L), "bolt puts the nut centre", frac(NUT_V), "past the shoulder at the vise leg,",
          frac(NUT_P), "at the plain legs; bolt centre", frac(BOLT_Z), "above the floor")
    print("end rails", frac(END_RAIL_L), "between legs,", frac(END_RAIL_L + 2 * END_TEN), "with tenons; stretchers",
          frac(BETWEEN + 2 * STR_TEN), "with tenons")
    print("lag", frac(LAG_L), ":", frac(LAG_IN_TOP), "into the top, leaving", frac(TOP_T - LAG_IN_TOP))
    print(f"{len(HOLES)} dog holes at x =", ", ".join(frac(h) for h in HOLES))
    print("inset-vise pocket x", frac(INSET_X0), "-", frac(INSET_X0 + INSET_L), "; clear of the right leg by", frac(INSET_X0 - RX1),
          "; last hole to pocket", frac(INSET_X0 - HOLES[-1]))
    print("strip thickness", f"{W / N_STRIPS:.3f}")
    print("chop: full width to", frac(TOP_H - CHOP_FULL), "above the floor, necked by", frac(CHOP_NECK_Z), "; clear of the left drawers by",
          frac(CASE_X0 + PLY + REVEAL - (CX + CHOP_BOT_W / 2)))
    print("runner centres above the case underside: left", [frac(z) for z in runner_z(0)], " right", [frac(z) for z in runner_z(1)])
    tops = sorted({round(z1, 4) for _b, _x, z1, _z0, _h in drawer_rects()})
    print("drawer-top heights above the floor:", [frac(z) for z in tops], " -> board widths supported:", [frac(TOP_H - z) for z in tops])
    print("peg holes in the right front leg at z =", [frac(z) for z in PEG_Z], " -> board widths:", [frac(TOP_H - z - DOG_D / 2) for z in PEG_Z])
    print("front legs", frac(LEG_LEN + STUB_L), "long with the stub tenon; rear legs", frac(LEG_LEN))


if __name__ == "__main__":
    checks()
    os.makedirs(OUT, exist_ok=True)
    front(os.path.join(OUT, "cabinet-bench-front-bolted.svg"))
    plan(os.path.join(OUT, "cabinet-bench-plan.svg"))
    end(os.path.join(OUT, "cabinet-bench-end-bolted.svg"))
    case(os.path.join(OUT, "cabinet-bench-case.svg"))
    legvise(os.path.join(OUT, "cabinet-bench-leg-vise-bolted.svg"))
    numbers()
