#!/usr/bin/env python3
"""Drawings for the split-top Roubo workbench with 3/4" round dog holes
(Benchcrafted-style: Crisscross Retro leg vise on the left, Classic Tail Vise on the right).

Usage: python3 tools/woodworking/roubo_workbench_drawings.py
Writes public/static/woodworking/roubo-bench-*.svg
Inches throughout. x runs along the bench: 0 = the leg-vise end, L = the tail-vise end.
y runs from the rear face (0) to the front face (W). z is height above the floor.
Edit the constants and re-run; the cut-list numbers printed at the end come from the same constants.

Sibling of split_top_roubo_drawings.py (the outfeed version, square dog notches). That script's
front-slab build-up is an estimate; this one uses the numbers in Benchcrafted's Classic Tail Vise
template (front laminate 1-1/2, dog strip / slot 1-3/4, screw 2-3/4 below the top).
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

# ---- Benchcrafted Split-Top Roubo envelope (stated, read from their preview drawings) ----
L, W = 87.0, 24.0                 # overall
TOP_T = 4.0                       # top thickness (the tail vise template is drawn for 4)
TOP_H = 35.0                      # finished top height
SLAB = 11 + 3 / 16                # each top slab's width
GAP = W - 2 * SLAB                # 1-5/8 between the slabs
LEG_W, LEG_T = 5 + 3 / 8, 3.5     # leg: 5-3/8 along the bench, 3-1/2 deep
LEG_OVH_L = 14.75                 # to the leg-vise leg's outer face
BETWEEN = 41 + 5 / 8              # between the front legs
LEG_OVH_R = 19 + 7 / 8            # tail-end overhang
SHELF_LOW = 5.0                   # underside of the lower rails above the floor

# ---- Benchcrafted Classic Tail Vise manual (Oct 2018) and Crisscross manual (Oct 2025) (stated) ----
CAP_T, CAP_H = 3.0, 4.0           # end cap: ~3 along the bench (+/- 1/4), MUST be at least 4 tall
CAVITY_MIN = 13.5                 # from the inside of the end cap, so the screw can't hit the end
SLOT_LEN = 16.25                  # dog-block slot, for full capacity
OVH_MIN = 18.25                   # top overhang past the leg, cap included
LAM = 1.5                         # front laminate
SLOT = 1.75                       # dog hole strip / slot width
SCREW_BELOW_TOP = 2.75            # top of bench to the centre of the main screw
TRAVEL = 12.25                    # reseller figure (Lee Valley); verify
CRISS_LEN = 18.0                  # the Crisscross takes 18 of vertical space in the leg and chop
CRISS_DEPTH = 1 + 7 / 16          # mortise depth in leg and chop
CRISS_BELOW = 1.0                 # keep about 1 of wood under the mortise
LEG_MIN_W, PART_MIN_T = 4.0, 2.5  # Retro: leg at least 4 wide; leg and chop at least 2-1/2 thick
BUSH_W, BUSH_H, BUSH_D = 2.75, 2.75, 9 / 16   # acetal bushing mortise 2-3/4 x 9/16 deep
SCREW_HOLE = 1.25                 # Glide main screw through-hole diameter

# ---- chosen / estimated here ----------------------------------------------------------------
DOG_D = 0.75                      # round dog hole (chosen: also takes 3/4 holdfasts)
DOG_PITCH = 4.0                   # chosen; must stay well under the tail vise's travel
DOG_X0 = 5.5                      # first hole, from the leg-vise end (chosen)
HOLE_CLEAR = 0.5                  # wood left between a dog hole and a leg tenon mortise
SLAB_L = L - CAP_T                # slabs run 84
SLOT_X0 = SLAB_L - SLOT_LEN       # 67-3/4: where the slot starts
MAIN = SLAB - LAM - SLOT          # front slab, main body
ROW_Y = LAM + SLOT / 2            # dog row centre, from the front face
TEN_T, TEN_W, TEN_L = 2.0, 4.0, 3.0   # leg-to-top tenon: across the leg, along the bench, into the slab
LEG_LEN = TOP_H - TOP_T           # 31 (to the underside of the top)
LEG_BLANK = LEG_LEN + TEN_L       # 34
RAIL_T, RAIL_H = 1.5, 3.5         # rails: 1-1/2 thick so they come out of 2x stock (chosen)
RAIL_TEN = 3.0                    # long-rail tenon length into the leg
SCREW_DROP = 14.5                 # leg-vise screw axis below the top (est.)
CRISS_TOP = 16.0                  # Crisscross mortise starts this far below the top (est.)
CHOP_T, CHOP_TOP_W, CHOP_BOT_W = 2.5, 8.0, 5.0   # chop: 2-1/2 thick, about 8 wide at the top, 5 at the foot
CHOP_H, CHOP_Z0 = 34.5, 0.5
WHEEL_R = 5.0
DENSITY = 35.0                    # lb per cubic foot, SYP / soft maple / cherry all within a few lb (est.)

EXTRA = """
<style>
  .chop{fill:#cfa972;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .cap{fill:#c99a63;stroke:#4a3320;stroke-width:1.3}
  .ghost{fill:#eef1f4;fill-opacity:.7;stroke:#6b7885;stroke-width:1.2;stroke-dasharray:6 4}
  .metal{fill:#d9dde1;stroke:#4a525a;stroke-width:1.2}
  .scr{stroke:#4a525a;stroke-width:3}
  .hole{fill:#fff;stroke:#4a3320;stroke-width:1}
  .outl{fill:none;stroke:#7a6a5a;stroke-width:1.2;stroke-dasharray:5 3}
  .slot{fill:#fff4d6;stroke:#b0452b;stroke-width:1.2;stroke-dasharray:5 3}
  .cav{fill:#e9eef5;stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:5 3}
  .ten{fill:#fff;stroke:#4a3320;stroke-width:1.1;stroke-dasharray:3 2}
  .arrow{stroke:#b0452b;stroke-width:2;fill:none}
  .red{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""

LEGS_X = [LEG_OVH_L, LEG_OVH_L + LEG_W + BETWEEN]       # outer-left faces of the two leg pairs
CX = LEGS_X[0] + LEG_W / 2                              # leg-vise screw / Crisscross centreline


def hole_positions():
    """Dog-hole centres (x from the leg-vise end), skipping any that would hit a leg's tenon mortise."""
    zones = [(lx + (LEG_W - TEN_W) / 2, lx + (LEG_W + TEN_W) / 2) for lx in LEGS_X]
    out, x = [], DOG_X0
    while x + DOG_D / 2 + HOLE_CLEAR <= SLOT_X0:
        if all(x + DOG_D / 2 + HOLE_CLEAR <= z0 or x - DOG_D / 2 - HOLE_CLEAR >= z1 for z0, z1 in zones):
            out.append(x)
        x += DOG_PITCH
    return out, zones


HOLES, ZONES = hole_positions()


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r*d.s:.1f}"/>')


def checks():
    assert abs(LEG_OVH_L + 2 * LEG_W + BETWEEN + LEG_OVH_R - L) < 1e-9, "legs don't sum to the length"
    assert abs(2 * SLAB + GAP - W) < 1e-9
    assert MAIN > 4, "front slab main body too narrow"
    assert LEG_OVH_R >= OVH_MIN, "tail-end overhang is under the manual's 18-1/4"
    assert CAP_H >= 4.0 and TOP_T >= 4.0, "tail vise needs a 4-high cap and a 4-thick top"
    assert SLOT_X0 >= LEGS_X[1] + (LEG_W + TEN_W) / 2 + HOLE_CLEAR, "slot starts on the second leg's tenon"
    assert SLAB_L - CAVITY_MIN > LEGS_X[1] + LEG_W, "cavity runs into the second leg"
    assert LEG_W >= LEG_MIN_W and LEG_T >= PART_MIN_T and CHOP_T >= PART_MIN_T, "Retro minimums"
    assert CRISS_DEPTH <= LEG_T - 1.0, "Crisscross mortise leaves too little of the leg"
    assert TOP_H - CRISS_TOP - CRISS_LEN >= CRISS_BELOW, "Crisscross mortise too close to the floor"
    assert CRISS_TOP > SCREW_DROP + BUSH_H / 2, "bushing mortise runs into the Crisscross mortise"
    assert DOG_PITCH < TRAVEL, "dog pitch must be under the tail vise's travel"
    assert (LAM + SLOT) - ROW_Y > DOG_D / 2 + 0.25 and ROW_Y - LAM > DOG_D / 2 + 0.25, "hole too wide for the strip"
    gaps = [b - a for a, b in zip(HOLES, HOLES[1:])]
    assert max(gaps) < TRAVEL, "a gap in the dog row is wider than the tail vise's travel"
    assert LEG_T - TEN_T >= 1.0, "tenon shoulders too thin"
    assert TOP_T - TEN_L >= 1.0, "less than 1 of top left over the tenon (you will flatten the top)"
    assert LEG_W - TEN_W >= 1.0
    assert (SLAB - TEN_T) / 2 > 0


# ===========================================================================
# 1. Front elevation
# ===========================================================================
def front(path):
    S = 11
    ZT = 40.0
    zy = lambda z: ZT - z
    d = Drawing(1220, 590, 150, 60, s=S)
    d.text(20, 26, f"Front elevation (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-4):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(L+8):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    # legs (the leg-vise leg is hidden behind the chop but drawn dashed)
    for lx in LEGS_X:
        d.rect(lx, zy(LEG_LEN), lx + LEG_W, zy(0), "leg")
    # long rail, short rails are behind
    d.rect(LEGS_X[0] + LEG_W, zy(SHELF_LOW + RAIL_H), LEGS_X[1], zy(SHELF_LOW), "wood")
    # top
    d.rect(0, zy(TOP_H), SLAB_L, zy(TOP_H - TOP_T), "wood")
    d.rect(SLAB_L, zy(TOP_H), L, zy(TOP_H - TOP_T), "cap")
    # dog holes (hidden, drawn through the thickness)
    for x in HOLES:
        d.rect(x - DOG_D / 2, zy(TOP_H), x + DOG_D / 2, zy(TOP_H - TOP_T), "hid")
    # tail-vise: slot/cavity outline and handwheel
    d.rect(SLOT_X0, zy(TOP_H), SLAB_L, zy(TOP_H - TOP_T + 0.8), "slot")
    zs = TOP_H - SCREW_BELOW_TOP
    d.rect(L, zy(zs + 0.7), L + 1.8, zy(zs - 0.7), "metal")
    d.rect(L + 1.8, zy(zs + 3.0), L + 3.2, zy(zs - 3.0), "metal")
    d.leader(d.x(L + 3), d.y(zy(zs)) - 18, d.x(L - 3), d.y(zy(TOP_H)) - 34, "tail-vise handwheel", "end")
    d.leader(d.x(SLAB_L + CAP_T / 2), d.y(zy(TOP_H)) - 2, d.x(SLAB_L - 8), d.y(zy(TOP_H)) - 24, f"end cap {frac(CAP_T)} × {frac(CAP_H)}", "end")
    # chop, Retro, Glide wheel
    cx = CX
    d.poly([(cx - CHOP_TOP_W / 2, zy(TOP_H)), (cx + CHOP_TOP_W / 2, zy(TOP_H)),
            (cx + CHOP_BOT_W / 2, zy(CHOP_Z0)), (cx - CHOP_BOT_W / 2, zy(CHOP_Z0))], "chop")
    zc = TOP_H - SCREW_DROP
    d.rect(cx - 1.5, zy(TOP_H - CRISS_TOP - CRISS_LEN), cx + 1.5, zy(TOP_H - CRISS_TOP), "outl")
    circle(d, cx, zy(zc), WHEEL_R, "hole")
    circle(d, cx, zy(zc), 1.3, "metal")
    for a in (-35, 85, 205):
        circle(d, cx + WHEEL_R * math.cos(math.radians(a)), zy(zc) - WHEEL_R * math.sin(math.radians(a)), 0.55, "metal")
    d.leader(d.x(cx - 1.6), d.y(zy(8)), d.x(cx - 12), d.y(zy(8)) + 20, f"Crisscross Retro ({frac(CRISS_LEN)} mortise)", "end")
    d.leader(d.x(cx - 4.5), d.y(zy(zc)) - 28, d.x(cx - 12), d.y(zy(zc)) - 48, "Glide handwheel", "end")
    d.leader(d.x(cx + 2), d.y(zy(TOP_H)) + 2, d.x(cx + 6), d.y(zy(TOP_H)) - 34, f"chop {frac(CHOP_T)} thick, trimmed flush with the top", "start")
    d.text(d.x(HOLES[len(HOLES) // 2]), d.y(zy(TOP_H)) - 10, f"{len(HOLES)} × ¾″ round dog holes, {frac(DOG_PITCH)} pitch (hidden)", "n")
    # dimensions
    base = d.y(zy(0)) + 24
    d.dim_h(0, LEGS_X[0], base, frac(LEGS_X[0]), d.y(zy(0)))
    d.dim_h(LEGS_X[0], LEGS_X[0] + LEG_W, base, frac(LEG_W), d.y(zy(0)))
    d.dim_h(LEGS_X[0] + LEG_W, LEGS_X[1], base, frac(BETWEEN), d.y(zy(0)))
    d.dim_h(LEGS_X[1], LEGS_X[1] + LEG_W, base, frac(LEG_W), d.y(zy(0)))
    d.dim_h(LEGS_X[1] + LEG_W, L, base, frac(LEG_OVH_R), d.y(zy(0)))
    d.dim_h(0, L, base + 30, frac(L) + " overall", d.y(zy(0)))
    d.dim_v(zy(TOP_H), zy(0), d.x(L + 8), frac(TOP_H) + " top height", d.x(L + 3.5), left=False)
    d.dim_v(zy(SHELF_LOW + RAIL_H), zy(SHELF_LOW), d.x(LEGS_X[0] + LEG_W + 3), frac(RAIL_H), d.x(LEGS_X[0] + LEG_W))
    d.dim_v(zy(SHELF_LOW), zy(0), d.x(LEGS_X[0] + LEG_W + 7), frac(SHELF_LOW), d.x(LEGS_X[0] + LEG_W))
    d.save(path, "Roubo workbench with round dog holes, front elevation", EXTRA)


# ===========================================================================
# 2. Plan
# ===========================================================================
def plan(path):
    S = 11
    d = Drawing(1130, 580, 70, 100, s=S)
    d.text(20, 26, f"Plan: leg vise at the left, tail vise at the right (1 in = {S} px)", "h", "start")
    # slabs, gap
    d.rect(0, 0, SLAB_L, SLAB, "wood")
    d.rect(0, SLAB + GAP, SLAB_L, W, "wood")
    # front-slab layers: main | slot / strip | laminate
    fy = lambda yf: W - yf                       # front-measured -> plan y
    d.line(0, fy(LAM), SLAB_L, fy(LAM), "hid")
    d.line(0, fy(LAM + SLOT), SLAB_L, fy(LAM + SLOT), "hid")
    # slot + cavity of the tail vise
    d.rect(SLOT_X0, fy(LAM + SLOT), SLAB_L, fy(LAM), "slot")
    d.rect(SLAB_L - CAVITY_MIN, fy(LAM + SLOT + 4.5), SLAB_L, fy(LAM + SLOT), "cav")
    # end cap
    d.rect(SLAB_L, 0, L, W, "cap")
    d.text(d.x(SLAB_L + CAP_T / 2), d.y(5), "end cap", "n")
    # tenon mortises (hidden)
    for lx in LEGS_X:
        tx0 = lx + (LEG_W - TEN_W) / 2
        d.rect(tx0, (LEG_T - TEN_T) / 2, tx0 + TEN_W, (LEG_T + TEN_T) / 2, "ten")
        d.rect(tx0, W - (LEG_T + TEN_T) / 2, tx0 + TEN_W, W - (LEG_T - TEN_T) / 2, "ten")
    # dog holes
    for x in HOLES:
        circle(d, x, fy(ROW_Y), DOG_D / 2, "hole")
    # leg vise
    cx = CX
    d.poly([(cx - CHOP_TOP_W / 2, W), (cx + CHOP_TOP_W / 2, W), (cx + CHOP_TOP_W / 2, W + CHOP_T), (cx - CHOP_TOP_W / 2, W + CHOP_T)], "chop")
    d.add(f'<line class="scr" x1="{d.x(cx):.1f}" y1="{d.y(W+CHOP_T):.1f}" x2="{d.x(cx):.1f}" y2="{d.y(W+CHOP_T+5):.1f}"/>')
    d.rect(cx - WHEEL_R, W + CHOP_T + 5, cx + WHEEL_R, W + CHOP_T + 5.8, "metal")
    d.leader(d.x(cx + WHEEL_R), d.y(W + CHOP_T + 5.4), d.x(cx + 9), d.y(W + CHOP_T + 7.5), "Glide leg vise (closed)", "start")
    # tail handwheel
    d.rect(L, fy(LAM + SLOT + 1.5) - 0.7, L + 1.8, fy(LAM + SLOT + 1.5) + 0.7, "metal")
    # hidden legs
    for lx in LEGS_X:
        d.rect(lx, 0, lx + LEG_W, LEG_T, "outl")
        d.rect(lx, W - LEG_T, lx + LEG_W, W, "outl")
    # labels
    d.leader(d.x(SLOT_X0 + 8), d.y(fy(LAM + SLOT / 2)) + 2, d.x(SLAB_L - 1), d.y(W) + 44, f"dog-block slot {frac(SLOT)} × {frac(SLOT_LEN)}", "end")
    d.leader(d.x(SLAB_L - 7), d.y(fy(LAM + SLOT + 3)), d.x(SLAB_L - 1), d.y(W) + 66, f"cavity (screw, sliding plate), ≥ {frac(CAVITY_MIN)} from the cap", "end")
    d.leader(d.x(HOLES[5]), d.y(fy(ROW_Y)) + 6, d.x(HOLES[5]) - 6, d.y(W) + 40, f"¾″ round dog holes, {frac(ROW_Y)} from the front, {frac(DOG_PITCH)} pitch", "middle")
    sx = LEGS_X[0] + LEG_W / 2
    d.leader(d.x(sx), d.y(fy(ROW_Y)) + 6, d.x(sx) + 40, d.y(W) + 66, "no hole over a leg tenon (dashed)", "start")
    # dimensions
    d.dim_h(0, L, d.y(-6), frac(L) + " overall", d.y(0))
    d.dim_v(0, SLAB, d.x(-4), frac(SLAB), d.x(0))
    d.dim_v(SLAB + GAP, W, d.x(-4), frac(SLAB), d.x(0))
    d.text(d.x(42), d.y(SLAB + GAP / 2) + 4, f"{frac(GAP)} gap", "n")
    d.dim_h(SLAB_L, L, d.y(W) + 14, f"cap {frac(CAP_T)}", d.y(W))
    d.save(path, "Roubo workbench with round dog holes, plan", EXTRA)


# ===========================================================================
# 3. End elevation
# ===========================================================================
def end(path):
    S = 14
    ZT = 37.0
    zy = lambda z: ZT - z
    d = Drawing(800, 650, 150, 60, s=S)
    d.text(20, 26, f"End elevation, from the leg-vise end (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-8):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(W+18):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    d.rect(0, zy(TOP_H), SLAB, zy(TOP_H - TOP_T), "wood")
    d.rect(SLAB + GAP, zy(TOP_H), W, zy(TOP_H - TOP_T), "wood")
    for y0 in (0, W - LEG_T):
        d.rect(y0, zy(LEG_LEN), y0 + LEG_T, zy(0), "leg")
        # tenon into the slab (hidden)
        d.rect(y0 + (LEG_T - TEN_T) / 2, zy(TOP_H - TOP_T + TEN_L), y0 + (LEG_T + TEN_T) / 2, zy(LEG_LEN), "ten")
    # short rails: upper (just under the top) and lower
    for z0 in (LEG_LEN - RAIL_H, SHELF_LOW):
        d.rect(LEG_T, zy(z0 + RAIL_H), W - LEG_T, zy(z0), "wood")
    # chop, screw, wheel
    d.rect(W, zy(CHOP_Z0 + CHOP_H), W + CHOP_T, zy(CHOP_Z0), "chop")
    zc = TOP_H - SCREW_DROP
    d.add(f'<line class="scr" x1="{d.x(W - 1):.1f}" y1="{d.y(zy(zc)):.1f}" x2="{d.x(W + CHOP_T + 5.5):.1f}" y2="{d.y(zy(zc)):.1f}"/>')
    d.rect(W + CHOP_T + 5.5, zy(zc + WHEEL_R), W + CHOP_T + 6.7, zy(zc - WHEEL_R), "metal")
    d.rect(W - CRISS_DEPTH, zy(TOP_H - CRISS_TOP - CRISS_LEN), W, zy(TOP_H - CRISS_TOP), "outl")
    d.text(d.x(W + CHOP_T + 5), d.y(zy(8)), "Crisscross arms", "n")
    d.text(d.x(W + CHOP_T + 5), d.y(zy(8)) + 13, "in the chop and leg", "n")
    d.leader(d.x(W + CHOP_T / 2), d.y(zy(TOP_H)) + 4, d.x(W + 6), d.y(zy(TOP_H)) - 22, f"chop {frac(CHOP_T)}", "start")
    d.leader(d.x(LEG_T / 2), d.y(zy(LEG_LEN)) - 12, d.x(-1), d.y(zy(TOP_H)) - 34, f"leg tenon {frac(TEN_T)} × {frac(TEN_W)} × {frac(TEN_L)}, glued", "start")
    # dimensions
    d.dim_h(0, W, d.y(zy(0)) + 26, frac(W), d.y(zy(0)))
    d.dim_h(0, LEG_T, d.y(zy(0)) + 52, frac(LEG_T), d.y(zy(0)))
    d.dim_h(LEG_T, W - LEG_T, d.y(zy(0)) + 52, frac(W - 2 * LEG_T), d.y(zy(0)))
    d.dim_h(W - LEG_T, W, d.y(zy(0)) + 52, frac(LEG_T), d.y(zy(0)))
    d.dim_v(zy(TOP_H), zy(0), d.x(-3), frac(TOP_H), d.x(0))
    d.dim_v(zy(LEG_LEN), zy(0), d.x(LEG_T) + 26, frac(LEG_LEN) + " leg", d.x(LEG_T), left=False)
    d.save(path, "Roubo workbench with round dog holes, end elevation", EXTRA)


# ===========================================================================
# 4. Top cross-section through a dog hole
# ===========================================================================
def section(path):
    S = 30
    d = Drawing(1150, 400, 90, 100, s=S)
    d.text(20, 26, f"Top cross-section through a dog hole (1 in = {S} px)", "h", "start")
    d.rect(0, 0, SLAB, TOP_T, "wood")
    # lamination glue lines (edge-laminated strips, shown at about 1-1/2 to 1-5/8)
    n = round(SLAB / 1.5)
    for i in range(1, n):
        d.line(i * SLAB / n, 0, i * SLAB / n, TOP_T, "hid")
    y = SLAB + GAP
    d.rect(y, 0, y + MAIN, TOP_T, "wood")
    for i in range(1, round(MAIN / 1.5)):
        d.line(y + i * MAIN / round(MAIN / 1.5), 0, y + i * MAIN / round(MAIN / 1.5), TOP_T, "hid")
    d.rect(y + MAIN, 0, y + MAIN + SLOT, TOP_T, "leg")           # dog strip (hardwood)
    d.rect(y + MAIN + SLOT, 0, W, TOP_T, "wood")                 # front laminate
    # the 3/4 round hole, through
    hy = W - ROW_Y
    d.rect(hy - DOG_D / 2, 0, hy + DOG_D / 2, TOP_T, "hole")
    d.text(d.x(SLAB / 2), d.y(TOP_T / 2 - 0.4), f"rear slab {frac(SLAB)}", "n")
    d.text(d.x(SLAB / 2), d.y(TOP_T / 2 + 0.1), "edge-laminated strips", "n")
    d.text(d.x(SLAB + GAP + MAIN / 2), d.y(TOP_T / 2 - 0.4), f"front slab main {frac(MAIN)}", "n")
    d.leader(d.x(hy), d.y(0) + 2, d.x(hy) - 10, d.y(0) - 50, f"¾″ hole, {frac(ROW_Y)} from the front, through the {frac(SLOT)} strip", "end")
    d.leader(d.x(y + MAIN + SLOT / 2), d.y(TOP_T) - 6, d.x(y + MAIN + 0.2), d.y(TOP_T) + 36, f"dog strip {frac(SLOT)} (hardwood)", "end")
    d.leader(d.x(W - LAM / 2), d.y(TOP_T) - 6, d.x(W - 0.2), d.y(TOP_T) + 36, f"laminate {frac(LAM)}", "end")
    d.leader(d.x(SLAB + GAP / 2), d.y(0) - 2, d.x(SLAB + GAP / 2) - 10, d.y(0) - 24, f"{frac(GAP)} gap (clamps, tools)", "end")
    yb = d.y(TOP_T) + 66
    d.dim_h(0, SLAB, yb, frac(SLAB), d.y(TOP_T))
    d.dim_h(SLAB, SLAB + GAP, yb, frac(GAP), d.y(TOP_T))
    d.dim_h(SLAB + GAP, SLAB + GAP + MAIN, yb, frac(MAIN), d.y(TOP_T))
    d.dim_h(W - LAM - SLOT, W - LAM, yb, frac(SLOT), d.y(TOP_T))
    d.dim_h(W - LAM, W, yb, frac(LAM), d.y(TOP_T))
    d.dim_h(0, W, yb + 28, frac(W), d.y(TOP_T))
    d.dim_v(0, TOP_T, d.x(-1.2), frac(TOP_T), d.x(0))
    d.text(d.x(0), d.y(TOP_T) + 120, "rear (section is taken at a dog hole, not at a leg)", "n", "start")
    d.text(d.x(W), d.y(TOP_T) + 120, "front", "n", "end")
    d.save(path, "Roubo workbench with round dog holes, top cross-section", EXTRA)


# ===========================================================================
# 5. Tail end in plan
# ===========================================================================
def tail(path):
    S = 20
    X0 = 56.0
    d = Drawing(1000, 780, 100, 80, s=S)
    px = lambda x: x - X0
    fy = lambda yf: W - yf
    d.text(20, 26, f"Tail-vise end in plan (1 in = {S} px)", "h", "start")
    d.rect(px(X0), 0, px(SLAB_L), SLAB, "wood")
    d.rect(px(X0), SLAB + GAP, px(SLAB_L), W, "wood")
    d.line(px(X0), fy(LAM), px(SLAB_L), fy(LAM), "hid")
    d.line(px(X0), fy(LAM + SLOT), px(SLAB_L), fy(LAM + SLOT), "hid")
    d.rect(px(SLOT_X0), fy(LAM + SLOT), px(SLAB_L), fy(LAM), "slot")
    d.rect(px(SLAB_L - CAVITY_MIN), fy(LAM + SLOT + 4.5), px(SLAB_L), fy(LAM + SLOT), "cav")
    d.rect(px(SLAB_L), 0, px(L), W, "cap")
    lx = LEGS_X[1]
    d.rect(px(lx), W - LEG_T, px(lx + LEG_W), W, "outl")
    d.rect(px(lx), 0, px(lx + LEG_W), LEG_T, "outl")
    tx0 = lx + (LEG_W - TEN_W) / 2
    d.rect(px(tx0), W - (LEG_T + TEN_T) / 2, px(tx0 + TEN_W), W - (LEG_T - TEN_T) / 2, "ten")
    for x in HOLES:
        if x > X0:
            circle(d, px(x), fy(ROW_Y), DOG_D / 2, "hole")
    sy = fy(LAM + SLOT + 1.5)
    d.add(f'<line class="scr" x1="{d.x(px(SLAB_L - 18)):.1f}" y1="{d.y(sy):.1f}" x2="{d.x(px(L + 1.2)):.1f}" y2="{d.y(sy):.1f}"/>')
    d.rect(px(L + 1.2), sy - 2.6, px(L + 2.6), sy + 2.6, "metal")
    d.text(d.x(px(SLAB_L + CAP_T / 2)), d.y(7), "end cap", "n")
    d.leader(d.x(px(SLOT_X0 + 5)), d.y(fy(LAM + SLOT / 2)) - 2, d.x(px(SLOT_X0 + 5)) - 4, d.y(0) - 26, f"slot {frac(SLOT)} × {frac(SLOT_LEN)}", "end")
    d.leader(d.x(px(SLAB_L - 8)), d.y(sy) + 4, d.x(px(SLAB_L - 8)) - 30, d.y(W) + 66, "screw and sliding plate run in the cavity (screw axis 2¾″ below the top)", "end")
    d.leader(d.x(px(HOLES[-1])), d.y(fy(ROW_Y)) + 8, d.x(px(HOLES[-1])) - 20, d.y(W) + 30, "last dog hole", "end")
    base = d.y(W) + 90
    d.dim_h(SLAB_L - CAVITY_MIN - X0, SLAB_L - X0, base, f"cavity ≥ {frac(CAVITY_MIN)}", d.y(W))
    d.dim_h(SLOT_X0 - X0, SLAB_L - X0, base + 28, f"slot ≥ {frac(SLOT_LEN)}", d.y(W))
    d.dim_h(lx + LEG_W - X0, L - X0, base + 56, f"overhang {frac(LEG_OVH_R)} (manual: ≥ {frac(OVH_MIN)} with the cap)", d.y(W))
    d.dim_h(SLAB_L - X0, L - X0, d.y(0) - 24, frac(CAP_T), d.y(0))
    d.dim_v(fy(LAM), W, d.x(px(X0)) - 6, frac(LAM), d.x(px(X0)))
    d.dim_v(fy(LAM + SLOT), fy(LAM), d.x(px(X0)) - 36, frac(SLOT), d.x(px(X0)))
    d.save(path, "Roubo workbench with round dog holes, tail-vise end in plan", EXTRA)


# ===========================================================================
# 6. Leg-vise leg and chop
# ===========================================================================
def legvise(path):
    S = 16
    ZT = 36.0
    zy = lambda z: ZT - z
    d = Drawing(1000, 720, 170, 50, s=S)
    d.text(20, 26, f"Leg-vise leg (left) and chop (right), seen from the front (1 in = {S} px)", "h", "start")
    d.add(f'<line class="floor" x1="{d.x(-8):.1f}" y1="{d.y(zy(0)):.1f}" x2="{d.x(34):.1f}" y2="{d.y(zy(0)):.1f}"/>')
    # leg, centred at x=LEG_W/2
    lc = LEG_W / 2 + 2
    d.rect(2, zy(LEG_LEN), 2 + LEG_W, zy(0), "leg")
    d.rect(-1, zy(TOP_H), 2 + LEG_W + 3, zy(LEG_LEN), "ghost")
    d.text(d.x(2 + LEG_W / 2), d.y(zy(LEG_LEN + TOP_T / 2)) + 4, "benchtop", "n")
    zm0, zm1 = TOP_H - CRISS_TOP, TOP_H - CRISS_TOP - CRISS_LEN
    zc = TOP_H - SCREW_DROP
    # Retro mortise (width est.), bushing mortise, screw hole
    d.rect(lc - 1.5, zy(zm0), lc + 1.5, zy(zm1), "outl")
    d.rect(lc - BUSH_W / 2, zy(zc + BUSH_H / 2), lc + BUSH_W / 2, zy(zc - BUSH_H / 2), "outl")
    circle(d, lc, zy(zc), SCREW_HOLE / 2, "hole")
    # chop, centred at x = 20
    cc = 22
    d.poly([(cc - CHOP_TOP_W / 2, zy(TOP_H)), (cc + CHOP_TOP_W / 2, zy(TOP_H)),
            (cc + CHOP_BOT_W / 2, zy(CHOP_Z0)), (cc - CHOP_BOT_W / 2, zy(CHOP_Z0))], "chop")
    d.text(d.x(cc), d.y(zy(TOP_H)) - 14, "chop: cut long, trim flush with the benchtop last", "n")
    d.rect(cc - 1.5, zy(zm0), cc + 1.5, zy(zm1), "outl")
    d.rect(cc - BUSH_W / 2, zy(zc + BUSH_H / 2), cc + BUSH_W / 2, zy(zc - BUSH_H / 2), "outl")
    circle(d, cc, zy(zc), SCREW_HOLE / 2, "hole")
    # labels
    d.leader(d.x(lc + 1.5), d.y(zy((zm0 + zm1) / 2)), d.x(lc + 4.2), d.y(zy((zm0 + zm1) / 2)) + 0, f"Retro mortise {frac(CRISS_LEN)} tall × {frac(CRISS_DEPTH)} deep", "start")
    d.leader(d.x(lc + BUSH_W / 2), d.y(zy(zc + 1.5)), d.x(lc + 4.2), d.y(zy(zc + 1.5)) - 24, f"bushing mortise {frac(BUSH_W)} × {frac(BUSH_D)} deep", "start")
    d.leader(d.x(lc + 0.6), d.y(zy(zc)) + 4, d.x(lc + 4.2), d.y(zy(zc)) + 10, f"{frac(SCREW_HOLE)} screw hole", "start")
    # dims
    d.dim_v(zy(TOP_H), zy(zm0), d.x(-1.2), frac(CRISS_TOP) + " to mortise (est.)", d.x(2))
    d.dim_v(zy(TOP_H), zy(zc), d.x(-4.8), frac(SCREW_DROP) + " to screw (est.)", d.x(2))
    d.dim_v(zy(zm1), zy(0), d.x(2 + LEG_W) + 10, "", d.x(2 + LEG_W), left=False)
    d.text(d.x(2 + LEG_W) + 16, d.y(zy(0)) - 22, f"{frac(CRISS_BELOW)} min below", "n", "start")
    d.dim_h(2, 2 + LEG_W, d.y(zy(0)) + 24, f"leg {frac(LEG_W)}", d.y(zy(0)))
    d.dim_h(cc - CHOP_TOP_W / 2, cc + CHOP_TOP_W / 2, d.y(zy(0)) + 24, f"chop {frac(CHOP_TOP_W)} at the top, {frac(CHOP_BOT_W)} at the foot", d.y(zy(0)))
    d.save(path, "Roubo workbench with round dog holes, leg-vise leg and chop", EXTRA)


# ===========================================================================
# numbers for the page
# ===========================================================================
def bf(t, w, l, n=1):
    return t * w * l * n / 144.0


def cutlist():
    # (name, qty, T, W, L, species group)
    return [
        ("Rear slab", 1, TOP_T, SLAB, SLAB_L, "main"),
        ("Front slab, main body", 1, TOP_T, MAIN, SLAB_L, "main"),
        ("Front laminate", 1, TOP_T, LAM, SLAB_L + 2, "main"),
        ("Dog strip", 1, SLOT, TOP_T, SLOT_X0, "hard"),
        ("Dog block (with the slot's 1/16 clearance)", 1, SLOT - 1 / 16, TOP_T, 9.0, "hard"),
        ("End cap", 1, CAP_T, CAP_H, W, "hard"),
        ("Legs (incl. tenon)", 4, LEG_T, LEG_W, LEG_BLANK, "main"),
        ("Short rails (incl. through tenons)", 4, RAIL_T, RAIL_H, W - 2 * LEG_T + 2 * LEG_T, "main"),
        ("Long rails (incl. tenons)", 2, RAIL_T, RAIL_H, BETWEEN + 2 * RAIL_TEN, "main"),
        ("Chop", 1, CHOP_T, CHOP_TOP_W, CHOP_H + 3, "main"),
    ]


def numbers():
    parts = cutlist()
    net = {"main": 0.0, "hard": 0.0}
    for name, q, t, w, l, g in parts:
        net[g] += bf(t, w, l, q)
    print("---- cut list (finished sizes) ----")
    for name, q, t, w, l, g in parts:
        print(f"{q} x {name}: {frac(t)} x {frac(w)} x {frac(l)}  ({bf(t, w, l, q):.1f} bf net, {g})")
    print(f"net main species {net['main']:.1f} bf, hardwood parts {net['hard']:.1f} bf")
    print(f"main x1.4 = {net['main']*1.4:.0f} bf (hardwood species), x1.6 = {net['main']*1.6:.0f} bf (SYP)")
    vol = sum(q * t * w * l for _, q, t, w, l, _g in parts) / 1728.0
    print(f"volume {vol:.1f} ft3 -> about {vol*DENSITY:.0f} lb at {DENSITY:.0f} lb/ft3 (est.)")
    print("---- layout ----")
    print("slab length", frac(SLAB_L), " slot from x =", frac(SLOT_X0), " MAIN", frac(MAIN), " row from front", frac(ROW_Y))
    print("leg faces x:", [frac(x) for x in LEGS_X], " tenon mortise zones:", [(frac(a), frac(b)) for a, b in ZONES])
    print(f"{len(HOLES)} holes at x =", ", ".join(frac(h) for h in HOLES))
    gaps = sorted({round(b - a, 3) for a, b in zip(HOLES, HOLES[1:])})
    print("gaps in the row:", [frac(g) for g in gaps])
    print("long rail length", frac(BETWEEN + 2 * RAIL_TEN), " leg blank", frac(LEG_BLANK))


if __name__ == "__main__":
    checks()
    os.makedirs(OUT, exist_ok=True)
    front(os.path.join(OUT, "roubo-bench-front.svg"))
    plan(os.path.join(OUT, "roubo-bench-plan.svg"))
    end(os.path.join(OUT, "roubo-bench-end.svg"))
    section(os.path.join(OUT, "roubo-bench-top-section.svg"))
    tail(os.path.join(OUT, "roubo-bench-tail-vise.svg"))
    legvise(os.path.join(OUT, "roubo-bench-leg-vise.svg"))
    numbers()
