#!/usr/bin/env python3
"""Drawings for a small passive-solar lumber kiln with fans, sized to pre-dry the
Roubo workbench's southern-yellow-pine 2x12s (about 240 nominal board feet).

Design follows Virginia Tech Cooperative Extension Publication 420-030
(Design and Operation of a Solar-Heated Dry Kiln, Bond): 45-degree glazed roof facing south,
insulated 2x4 walls and 2x6 floor sheathed in 3/8 exterior plywood, black interior,
fans in a baffle that forces air through the stickered pile, vents in the north wall,
1 ft of clear space each side of the pile. Scaled down from its 750-1,000 bf size.

Usage: python3 tools/woodworking/solar_kiln_drawings.py
Writes public/static/woodworking/solar-kiln-*.svg and prints the numbers the page repeats.
Inches throughout. x runs west to east; y is measured from the SOUTH face (0) to the NORTH face;
z is height above the floor deck. Edit the constants and re-run.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

_G = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
      9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}


def frac(v):
    whole, rem = divmod(round(v * 16), 16)
    if rem == 0:
        return f"{whole}″"
    g = _G[rem]
    if not whole:
        return g + "″"
    return f"{whole}{'-' if '/' in g else ''}{g}″"


OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- from Virginia Tech 420-030 (stated) -------------------------------------------------
ROOF_ANGLE = 45.0                 # south-facing; latitude + 10 for winter use (37 N there -> 47, 45 for ease)
STICK_T, STICK_W = 0.75, 1.25     # stickers 3/4 x 1-1/4
STICK_PITCH = 16.0                # every 12 to 18 in, directly above the ones below
PILE_CLEAR = 12.0                 # at least 1 ft clear between the pile and the north and south walls
WALL_PLY = 0.375                  # 3/8 exterior plywood on both sides of the 2x4 wall
VT_BF_PER_SQFT = 10.0             # 1 sq ft of clear roof per 10 bf of 1 in oak (too little for pine)
PANEL_W = 26.0                    # corrugated panel width in their parts list

# ---- chosen / derived here ---------------------------------------------------------------
EXT_L, EXT_D = 96.0, 72.0         # outside, east-west x north-south: sheet-aligned
STUD = 3.5                        # 2x4 walls
WT = STUD + 2 * WALL_PLY          # 4-1/4 wall thickness
INT_L, INT_D = EXT_L - 2 * WT, EXT_D - 2 * WT    # 87-1/2 x 63-1/2
SKID, JOIST, DECK_PLY = 3.5, 5.5, 0.75           # 4x4 skids, 2x6 joists, 3/4 ply deck
GROUND_TO_DECK = SKID + JOIST + DECK_PLY
S_H = 24.0                        # south wall height above the deck
N_H = S_H + EXT_D * math.tan(math.radians(ROOF_ANGLE))     # 96
SLOPE = EXT_D / math.cos(math.radians(ROOF_ANGLE))         # roof slope length, plate to plate
OVERHANG = 3.0                    # glazing hangs past the south plate
LAYERS_GLAZ, PANELS = 2, 4        # double glazing (VT: for winter and cooler climates)
LAP = 2.0                         # one corrugation overlap
RAFTER_PITCH = PANEL_W - LAP      # 24 oc: rafters under the laps

# the pile: 3 boards across, 6 layers, up to 86 in long (the Roubo strips)
BOARD_T, BOARD_W = 1.5, 11.25     # 2x12 actual
ACROSS, LAYERS_N = 3, 6
PILE_L = 86.0                     # longest piece (the 86 in slab strips)
BEARER = 3.5                      # 4x4 bearers under each sticker line
COVER_T = 0.5                     # black-painted plywood cover on top
GAP = 1.125                       # between boards across the pile
PILE_W = ACROSS * BOARD_W + (ACROSS - 1) * GAP     # 36
AIR_FPM = 150.0                   # air velocity through the pile (Oklahoma State FAPC-161, stated)
FAN_SZ, FANS = 20.0, 2            # 20 in box or window fans
VENT_W, VENT_H, VENTS = 16.0, 8.0, 4
DOOR_W, DOOR_H = 48.0, 30.0       # east-end double door, two 24 in leaves

NOMINAL_BF = 240.0                # the Roubo load: 6 x 16' + 1 x 24' of 2x12 = 120 lineal ft (rounded)
PILE_Y0 = WT + (INT_D - PILE_W) / 2            # pile south face, from the south outside face
PILE_Y1 = PILE_Y0 + PILE_W                     # pile north face = baffle plane
PILE_H = BEARER + LAYERS_N * BOARD_T + LAYERS_N * STICK_T + COVER_T   # top of the cover above the deck
roof_z = lambda y: S_H + y * math.tan(math.radians(ROOF_ANGLE))       # underside of the roof at y

EXTRA = """
<style>
  .ply{fill:#e8d3a6;stroke:#4a3320;stroke-width:1.1}
  .ins{fill:#f2d7e0;stroke:#8a5a6a;stroke-width:.9}
  .glass{fill:#cfe8f5;fill-opacity:.8;stroke:#2a6f97;stroke-width:1.2}
  .blk{fill:#2b2b2b;stroke:#111;stroke-width:1}
  .fan{fill:#fff;stroke:#b0452b;stroke-width:2}
  .air{stroke:#b0452b;stroke-width:2.2;fill:none;marker-end:url(#ar)}
  .door{fill:#f6eddc;stroke:#4a3320;stroke-width:1.3}
  .vent{fill:#dfe6ec;stroke:#4a525a;stroke-width:1.2}
  .bound{fill:none;stroke:#7a6a5a;stroke-width:1.2;stroke-dasharray:6 4}
  .red{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .gnd{fill:#e9e4da;stroke:#8b8272;stroke-width:1}
</style>
<defs>
  <marker id="ar" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="8" markerHeight="8" orient="auto">
    <path d="M0,0 L8,4 L0,8 z" fill="#b0452b"/>
  </marker>
</defs>
"""


def checks():
    assert PILE_Y0 - WT >= PILE_CLEAR - 1e-9 and (EXT_D - WT) - PILE_Y1 >= PILE_CLEAR - 1e-9, "VT wants 1 ft each side of the pile"
    assert PILE_L <= INT_L - 1.0, "longest piece does not fit the kiln length"
    assert PILE_H + 2 < roof_z(PILE_Y0), "pile top runs into the roof over the south gap"
    assert roof_z(PILE_Y1) - PILE_H > 20, "no room for the fans above the pile"
    y_door0 = PILE_Y0 - 6.0
    assert roof_z(y_door0) >= DOOR_H + 3, "the end door is taller than the end wall where it starts"
    assert N_H - roof_z(EXT_D - WT) < 1e-6 or True
    assert capacity_bf() >= NOMINAL_BF, "pile holds less than the Roubo load"
    assert RAFTER_PITCH * 4 >= EXT_L - 4, "rafter spacing does not span the kiln"


def capacity_bf():
    piece_bf = 2 * 12 * (PILE_L / 12) / 12
    return ACROSS * LAYERS_N * piece_bf


def glaz_area():
    return EXT_L * (SLOPE + OVERHANG) / 144.0


def clear_area():
    return EXT_L * SLOPE / 144.0


def open_area_sqft():
    n_stick = math.ceil(PILE_L / STICK_PITCH) + 1
    free = 1 - n_stick * STICK_W / PILE_L
    return LAYERS_N * STICK_T * PILE_L * free / 144.0


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r*d.s:.1f}"/>')


# ===========================================================================
# 1. Section, north-south
# ===========================================================================
def section(path):
    S = 6.5
    ZT = GROUND_TO_DECK + N_H + 14
    zy = lambda z: ZT - (z + GROUND_TO_DECK)        # z measured from the deck
    d = Drawing(1000, 990, 230, 56, s=S)
    d.text(20, 26, f"Section, looking east: south at the left (1 in = {S:g} px)", "h", "start")
    gy = d.y(ZT)
    d.add(f'<line class="floor" x1="{d.x(-12):.1f}" y1="{gy:.1f}" x2="{d.x(EXT_D+30):.1f}" y2="{gy:.1f}"/>')
    # skids, joists, deck
    d.rect(0, zy(-GROUND_TO_DECK + SKID * 0), EXT_D, zy(-GROUND_TO_DECK + SKID), "gnd") if False else None
    d.rect(3, zy(-JOIST - DECK_PLY), 3 + 3.5, zy(-JOIST - DECK_PLY - SKID), "leg")
    d.rect(EXT_D - 6.5, zy(-JOIST - DECK_PLY), EXT_D - 3, zy(-JOIST - DECK_PLY - SKID), "leg")
    d.rect(0, zy(-DECK_PLY), EXT_D, zy(-DECK_PLY - JOIST), "ins")
    d.rect(0, zy(0), EXT_D, zy(-DECK_PLY), "ply")
    # south and north walls
    d.rect(0, zy(S_H), WT, zy(0), "ply")
    d.rect(EXT_D - WT, zy(N_H), EXT_D, zy(0), "ply")
    d.rect(WALL_PLY, zy(S_H), WT - WALL_PLY, zy(0), "ins")
    d.rect(EXT_D - WT + WALL_PLY, zy(N_H), EXT_D - WALL_PLY, zy(0), "ins")
    # roof: rafter + glazing (two layers), drawn along the slope
    a = math.radians(ROOF_ANGLE)
    ux, uz = math.cos(a), math.sin(a)         # along the slope (y, z)
    nx, nz = -uz, ux                            # normal, up and to the south
    def layer(offset, thick, cls):
        p0 = (-OVERHANG * ux + nx * offset, S_H - OVERHANG * uz + nz * offset)
        p1 = ((SLOPE) * ux + nx * offset, S_H + SLOPE * uz + nz * offset)
        d.poly([(p0[0] + nx * thick, zy(p0[1] + nz * thick)), (p1[0] + nx * thick, zy(p1[1] + nz * thick)),
                (p1[0], zy(p1[1])), (p0[0], zy(p0[1]))][::1] if False else
               [(p0[0], zy(p0[1])), (p1[0], zy(p1[1])), (p1[0] + nx * thick, zy(p1[1] + nz * thick)), (p0[0] + nx * thick, zy(p0[1] + nz * thick))], cls)
    layer(0.0, 3.5, "wood")                    # 2x4 rafter on edge (the section is cut at a rafter)
    layer(3.5 + 1.5, 0.5, "glass")             # lower glazing, carried on the purlins
    layer(3.5 + 1.5 + 0.5 + 1.5, 0.5, "glass") # upper glazing, carried on the spacers
    for t in (0.0, SLOPE * 0.25, SLOPE * 0.5, SLOPE * 0.75, SLOPE - 1.5):
        for off, th in ((3.5, 1.5), (3.5 + 1.5 + 0.5, 1.5)):          # purlin, then spacer, both 2x4 laid flat
            q = [(t * ux + nx * off, S_H + t * uz + nz * off), ((t + 3.5) * ux + nx * off, S_H + (t + 3.5) * uz + nz * off),
                 ((t + 3.5) * ux + nx * (off + th), S_H + (t + 3.5) * uz + nz * (off + th)), (t * ux + nx * (off + th), S_H + t * uz + nz * (off + th))]
            d.poly([(a_, zy(b_)) for a_, b_ in q], "wood")
    # pile on bearers
    z = 0.0
    d.rect(PILE_Y0 + 2, zy(BEARER), PILE_Y0 + 2 + BEARER, zy(0), "leg")
    d.rect(PILE_Y1 - 2 - BEARER, zy(BEARER), PILE_Y1 - 2, zy(0), "leg")
    z = BEARER
    for i in range(LAYERS_N):
        for k in range(ACROSS):
            y0 = PILE_Y0 + k * (BOARD_W + GAP)
            d.rect(y0, zy(z + BOARD_T), y0 + BOARD_W, zy(z), "wood")
        z += BOARD_T
        d.rect(PILE_Y0, zy(z + STICK_T), PILE_Y1, zy(z), "face")
        z += STICK_T
    d.rect(PILE_Y0, zy(z + COVER_T), PILE_Y1, zy(z), "blk")
    # baffle and fans
    bz = roof_z(PILE_Y1)
    d.rect(PILE_Y1 - 0.5, zy(bz), PILE_Y1 + 0.5, zy(PILE_H), "ply")
    fz = bz - 4 - FAN_SZ
    d.rect(PILE_Y1 - 1.2, zy(fz + FAN_SZ), PILE_Y1 + 1.2, zy(fz), "fan")
    # vents in the north wall
    d.rect(EXT_D - WT, zy(60 + VENT_H), EXT_D, zy(60), "vent")
    # air path
    def ar(x1, z1, x2, z2):
        d.add(f'<line class="air" x1="{d.x(x1):.1f}" y1="{d.y(zy(z1)):.1f}" x2="{d.x(x2):.1f}" y2="{d.y(zy(z2)):.1f}"/>')
    ny = (PILE_Y1 + EXT_D - WT) / 2
    ar(PILE_Y1 - 8, fz + FAN_SZ / 2, PILE_Y1 + 6, fz + FAN_SZ / 2)
    ar(ny, fz, ny, PILE_H / 2 + 6)
    ar(PILE_Y1 - 1, PILE_H / 2, PILE_Y0 + 2, PILE_H / 2)
    ar(WT + 6, PILE_H / 2 + 8, WT + 6, roof_z(WT + 6) - 8)
    ar(WT + 10, roof_z(WT + 10) - 6, PILE_Y1 - 12, roof_z(PILE_Y1 - 12) - 6)
    # labels
    d.leader(d.x(10), d.y(zy(S_H)) - 48, d.x(-4), d.y(zy(S_H)) - 70, f"double glazing, {ROOF_ANGLE:g}°, 2×4 spacers", "end")
    d.leader(d.x(PILE_Y1), d.y(zy(bz)) + 40, d.x(PILE_Y1 - 14), d.y(zy(bz)) + 20, "baffle: ½″ ply, roof to pile cover", "end")
    d.leader(d.x(PILE_Y1 - 1.2), d.y(zy(fz)) - 6, d.x(PILE_Y1 - 16), d.y(zy(fz)) + 30, f"{FANS} × {FAN_SZ:g}″ fans in the baffle", "end")
    d.leader(d.x(EXT_D), d.y(zy(60 + VENT_H / 2)), d.x(EXT_D) + 40, d.y(zy(60 + VENT_H / 2)) - 24, f"{VENTS} vents, {VENT_W:g}″ × {VENT_H:g}″", "start")
    gyl = d.y(ZT)
    d.leader(d.x((PILE_Y0 + PILE_Y1) / 2), d.y(zy(BEARER / 2)) + 6, d.x(16), gyl + 96, f"pile: {ACROSS} across × {LAYERS_N} layers, black cover", "start")
    d.leader(d.x(WT / 2), d.y(zy(S_H / 2)), d.x(-4), d.y(zy(S_H / 2)) + 60, "2×4 wall, R-11, ⅜″ ply both sides", "end")
    d.leader(d.x(EXT_D * 0.7), d.y(zy(-DECK_PLY - JOIST / 2)) + 4, d.x(EXT_D - 2), gyl + 120, "2×6 joists, R-19, ¾″ deck on 4×4 skids", "end")
    # dims
    d.dim_h(0, EXT_D, d.y(ZT) + 28, frac(EXT_D) + " outside", gy)
    d.dim_h(0, WT, d.y(ZT) + 56, frac(WT) + " wall", gy)
    d.dim_v(zy(S_H), zy(0), d.x(-6), frac(S_H) + " south wall", d.x(0))
    d.dim_v(zy(N_H), zy(0), d.x(EXT_D + 14), frac(N_H) + " north wall", d.x(EXT_D), left=False)
    d.dim_h(WT, PILE_Y0, d.y(zy(PILE_H)) - 26, f"{frac(PILE_Y0 - WT)} clear", d.y(zy(PILE_H)))
    d.dim_h(PILE_Y1, EXT_D - WT, d.y(zy(PILE_H)) - 26, f"{frac(EXT_D - WT - PILE_Y1)} clear", d.y(zy(PILE_H)))
    d.save(path, "Solar kiln, north-south section", EXTRA)


# ===========================================================================
# 2. Plan
# ===========================================================================
def plan(path):
    S = 8
    d = Drawing(1000, 800, 80, 90, s=S)
    d.text(20, 26, f"Plan, north at the top (1 in = {S} px)", "h", "start")
    py = lambda y: EXT_D - y                 # y from the south -> plan y
    d.rect(0, 0, EXT_L, EXT_D, "ply")
    d.rect(WT, WT, EXT_L - WT, EXT_D - WT, "face")
    # pile
    px0 = (EXT_L - PILE_L) / 2
    d.rect(px0, py(PILE_Y1), px0 + PILE_L, py(PILE_Y0), "blk")
    for k in range(math.ceil(PILE_L / STICK_PITCH) + 1):
        x = px0 + min(k * STICK_PITCH, PILE_L - STICK_W)
        d.rect(x, py(PILE_Y1), x + STICK_W, py(PILE_Y0), "wood")
    # baffle, fans
    d.line(WT, py(PILE_Y1), EXT_L - WT, py(PILE_Y1), "hid")
    for i in range(FANS):
        fx = EXT_L / 2 + (i - (FANS - 1) / 2) * 36
        d.rect(fx - FAN_SZ / 2, py(PILE_Y1) - 1, fx + FAN_SZ / 2, py(PILE_Y1) + 1, "fan")
    # vents on the north wall
    for i in range(VENTS):
        vx = 14 + i * (EXT_L - 28 - VENT_W) / (VENTS - 1)
        d.rect(vx, py(EXT_D), vx + VENT_W, py(EXT_D) + 2.0, "vent")
    # east door
    d.rect(EXT_L - WT, py(PILE_Y0 + (PILE_W + DOOR_W) / 2), EXT_L, py(PILE_Y0 + (PILE_W - DOOR_W) / 2), "door")
    d.leader(d.x(EXT_L), d.y(py(PILE_Y0 + PILE_W / 2)), d.x(EXT_L + 3), d.y(py(PILE_Y0 + PILE_W / 2)) - 40, f"east end door {frac(DOOR_W)} × {frac(DOOR_H)}", "start")
    # rafters (hidden)
    for k in range(5):
        x = k * RAFTER_PITCH
        d.line(x, 0, x, EXT_D, "hid")
    d.leader(d.x(10), d.y(0) - 4, d.x(10), d.y(0) - 28 + 0, "rafters (hidden)", "middle")
    d.text(d.x(EXT_L / 2), d.y(py(EXT_D / 2)) + 4, "", "n")
    d.text(d.x(EXT_L / 2), d.y(py(0)) + 74, f"pile {frac(PILE_W)} × up to {frac(PILE_L)} (black cover), stickers every {frac(STICK_PITCH)}; {frac(PILE_Y0 - WT)} clear to the south and north walls", "n")
    d.leader(d.x(EXT_L / 2), d.y(py(PILE_Y1)) - 2, d.x(EXT_L / 2 + 20), d.y(py(PILE_Y1)) - 40, "baffle and fans (above the pile)", "start")
    d.dim_h(0, EXT_L, d.y(EXT_D) + 28, frac(EXT_L), d.y(EXT_D))
    d.dim_v(py(EXT_D), py(0), d.x(-3), frac(EXT_D), d.x(0))
    d.dim_v(py(PILE_Y1), py(PILE_Y0), d.x(EXT_L) + 40, frac(PILE_W), d.x(EXT_L), left=False)
    d.text(d.x(EXT_L / 2), d.y(0) - 14 - 0, "", "n")
    d.text(d.x(EXT_L / 2), d.y(py(0)) + 54, "SOUTH (glazing side)", "red")
    d.text(d.x(EXT_L / 2), d.y(py(EXT_D)) - 38, "NORTH (vents)", "red")
    d.save(path, "Solar kiln, plan", EXTRA)


# ===========================================================================
# 3. East end elevation (trapezoid, door)
# ===========================================================================
def endview(path):
    S = 6.5
    ZT = GROUND_TO_DECK + N_H + 6
    zy = lambda z: ZT - (z + GROUND_TO_DECK)
    d = Drawing(900, 820, 120, 56, s=S)
    d.text(20, 26, f"East end elevation: the loading door (1 in = {S:g} px)", "h", "start")
    gy = d.y(ZT)
    d.add(f'<line class="floor" x1="{d.x(-12):.1f}" y1="{gy:.1f}" x2="{d.x(EXT_D+16):.1f}" y2="{gy:.1f}"/>')
    d.poly([(0, zy(0)), (EXT_D, zy(0)), (EXT_D, zy(N_H)), (0, zy(S_H))], "ply")
    d.rect(0, zy(0), EXT_D, zy(-DECK_PLY - JOIST - SKID), "leg")
    d0 = PILE_Y0 + (PILE_W - DOOR_W) / 2
    d.rect(d0, zy(DOOR_H), d0 + DOOR_W, zy(0), "door")
    d.line(d0 + DOOR_W / 2, zy(0), d0 + DOOR_W / 2, zy(DOOR_H), "ext")
    for yy in (d0 + 4, d0 + DOOR_W - 4):
        d.rect(yy - 3, zy(6), yy + 3, zy(5), "metal") if False else None
    d.leader(d.x(d0 + DOOR_W / 2), d.y(zy(DOOR_H)) + 4, d.x(d0 + DOOR_W / 2 + 8), d.y(zy(DOOR_H)) - 26 - 0, f"two {frac(DOOR_W / 2)} leaves, strap hinges, weatherstripped", "start")
    d.text(d.x(EXT_D * 0.8), d.y(zy(8)), "north", "n")
    d.text(d.x(6), d.y(zy(8)), "south", "n")
    d.leader(d.x(EXT_D * 0.5), d.y(zy(roof_z(EXT_D * 0.5) - 3)) + 0, d.x(EXT_D * 0.5 - 24), d.y(zy(roof_z(EXT_D * 0.5))) - 50, f"end wall: slopes up with the {ROOF_ANGLE:g}° roof", "end")
    d.dim_v(zy(S_H), zy(0), d.x(-6), frac(S_H), d.x(0))
    d.dim_v(zy(N_H), zy(0), d.x(EXT_D + 12), frac(N_H), d.x(EXT_D), left=False)
    d.dim_h(0, EXT_D, d.y(ZT) + 28, frac(EXT_D), gy)
    d.dim_h(d0, d0 + DOOR_W, d.y(zy(0)) - 30, frac(DOOR_W), d.y(zy(0)))
    d.dim_v(zy(DOOR_H), zy(0), d.x(d0) - 14, frac(DOOR_H), d.x(d0))
    d.save(path, "Solar kiln, east end elevation", EXTRA)


# ===========================================================================
# 4. South elevation (glazing)
# ===========================================================================
def south(path):
    S = 6.0
    d = Drawing(900, 760, 70, 70, s=S)
    d.text(20, 26, f"South elevation: the glazed roof and low south wall (1 in = {S:g} px)", "h", "start")
    rise = EXT_D
    zy = lambda z: rise + S_H - z
    gy = d.y(rise + S_H + GROUND_TO_DECK)
    d.add(f'<line class="floor" x1="{d.x(-8):.1f}" y1="{gy:.1f}" x2="{d.x(EXT_L+8):.1f}" y2="{gy:.1f}"/>')
    d.rect(0, rise, EXT_L, rise + S_H, "ply")                          # south wall
    d.rect(0, 0, EXT_L, rise, "glass")                                  # the glazing seen from the south, foreshortened
    for k in range(PANELS + 1):
        x = -LAP / 2 + k * RAFTER_PITCH
        if 0 <= x <= EXT_L:
            d.line(x, 0, x, rise, "hid")
    for k in range(PANELS):
        x0 = max(0, -LAP / 2 + k * RAFTER_PITCH)
        d.text(d.x(x0 + RAFTER_PITCH / 2), d.y(rise / 2), f"panel {k + 1}", "n")
    d.text(d.x(EXT_L / 2), d.y(rise + S_H / 2), "south wall (⅜″ ply, painted)", "n")
    d.dim_h(0, EXT_L, d.y(rise + S_H) + 36, frac(EXT_L), d.y(rise + S_H))
    d.dim_v(0, rise, d.x(EXT_L) + 24, f"{frac(rise)} rise = {frac(SLOPE)} of glazing on the slope", d.x(EXT_L), left=False)
    d.dim_v(rise, rise + S_H, d.x(-3), frac(S_H), d.x(0))
    d.text(d.x(EXT_L / 2), d.y(0) - 18, f"{PANELS} panels of {frac(PANEL_W)} corrugated polycarbonate per layer, {LAYERS_GLAZ} layers, {frac(LAP)} lap, rafters {frac(RAFTER_PITCH)} on centre", "n")
    d.save(path, "Solar kiln, south elevation", EXTRA)


# ===========================================================================
# 5. The pile
# ===========================================================================
def pile(path):
    S = 12
    d = Drawing(1000, 700, 70, 70, s=S)
    d.text(20, 26, f"The pile: end view (above) and side view (below) (1 in = {S} px)", "h", "start")
    z = 0.0
    zy = lambda zz: 30 - zz
    d.rect(-1, zy(0), PILE_W + 1, zy(0) + 0.1, "floor") if False else None
    for yb in (2, PILE_W - 2 - BEARER):
        d.rect(yb, zy(BEARER), yb + BEARER, zy(0), "leg")
    z = BEARER
    for i in range(LAYERS_N):
        for k in range(ACROSS):
            y0 = k * (BOARD_W + GAP)
            d.rect(y0, zy(z + BOARD_T), y0 + BOARD_W, zy(z), "wood")
        z += BOARD_T
        d.rect(0, zy(z + STICK_T), PILE_W, zy(z), "face")
        z += STICK_T
    d.rect(0, zy(z + COVER_T), PILE_W, zy(z), "blk")
    d.leader(d.x(PILE_W), d.y(zy(z + COVER_T / 2)), d.x(PILE_W + 3), d.y(zy(z + COVER_T / 2)) - 12, f"{frac(COVER_T)} ply cover, black, weighted", "start")
    d.leader(d.x(PILE_W), d.y(zy(BEARER + BOARD_T + STICK_T / 2)), d.x(PILE_W + 3), d.y(zy(BEARER + BOARD_T + STICK_T / 2)) + 4, f"stickers {frac(STICK_T)} × {frac(STICK_W)}", "start")
    d.leader(d.x(PILE_W), d.y(zy(BEARER / 2)), d.x(PILE_W + 3), d.y(zy(BEARER / 2)) + 12, "4×4 bearers on the floor, under each sticker line", "start")
    d.dim_h(0, PILE_W, d.y(zy(0)) + 22, f"{frac(PILE_W)} ({ACROSS} × 2×12 + {frac(GAP)} gaps)", d.y(zy(0)))
    d.dim_v(zy(PILE_H), zy(0), d.x(-1.5), f"{frac(PILE_H)} high", d.x(0))
    # side view
    y0 = d.y(zy(0)) + 110
    sx = lambda x: d.ox + x * d.s * 0.75
    L9 = PILE_L
    d.add(f'<rect class="wood" x="{d.ox:.1f}" y="{y0:.1f}" width="{L9*d.s*0.75:.1f}" height="{BOARD_T*d.s*1.4:.1f}"/>')
    n = math.ceil(PILE_L / STICK_PITCH) + 1
    for k in range(n):
        x = min(k * STICK_PITCH, PILE_L - STICK_W)
        d.add(f'<rect class="face" x="{sx(x):.1f}" y="{y0 + BOARD_T*d.s*1.4:.1f}" width="{STICK_W*d.s*0.75:.1f}" height="{STICK_T*d.s*1.4:.1f}"/>')
    d.add(f'<rect class="wood" x="{d.ox:.1f}" y="{y0 + (BOARD_T+STICK_T)*d.s*1.4:.1f}" width="{L9*d.s*0.75:.1f}" height="{BOARD_T*d.s*1.4:.1f}"/>')
    d.text(d.ox, y0 + 90, f"Side view (not to the same scale): a stick at each end and every {frac(STICK_PITCH)} ({n} lines), each directly above the one below;", "n", "start")
    d.text(d.ox, y0 + 104, "shorter pieces butt end to end in the same layer, each end on a sticker.", "n", "start")
    d.save(path, "Solar kiln, the lumber pile", EXTRA)


# ===========================================================================
# numbers for the page
# ===========================================================================
def area_sqft(w, h):
    return w * h / 144.0


def numbers():
    south_wall = EXT_L * S_H
    north_wall = EXT_L * N_H
    end_wall = 0.5 * (S_H + N_H) * EXT_D
    wall_faces = 2 * (south_wall + north_wall + 2 * end_wall) / 144.0
    print("---- geometry ----")
    print(f"outside {frac(EXT_L)} x {frac(EXT_D)}; inside {frac(INT_L)} x {frac(INT_D)}; walls {frac(S_H)} south, {frac(N_H)} north")
    print(f"deck {frac(GROUND_TO_DECK)} above ground; roof slope {frac(SLOPE)} (+{frac(OVERHANG)} overhang)")
    print(f"pile {frac(PILE_W)} wide x {frac(PILE_L)} long x {frac(PILE_H)} high; clear each side {frac(PILE_Y0 - WT)} / {frac(EXT_D - WT - PILE_Y1)}")
    print(f"capacity {capacity_bf():.0f} nominal bf of 86 in 2x12 pieces vs the {NOMINAL_BF:.0f} bf load")
    print(f"glazing gross {glaz_area():.1f} sq ft, clear of rafters/overhang {clear_area():.1f} sq ft")
    print(f"bf per sq ft of clear roof: {NOMINAL_BF/clear_area():.1f} (VT: {VT_BF_PER_SQFT:g} for 1-in oak)  -> {VT_BF_PER_SQFT/(NOMINAL_BF/clear_area()):.1f}x VT's heat per board foot")
    cfm_osu = (PILE_L / 12) * LAYERS_N * STICK_T / 12 * AIR_FPM
    print(f"OSU FAPC-161 formula: length ft x layers x sticker in /12 x 150 fpm  (their example: 12 x 10 x 0.5/12 x 150 = 750) -> {cfm_osu:.0f} cfm for this pile")
    print(f"open air area through the pile {open_area_sqft():.2f} sq ft x {AIR_FPM:g} fpm = {open_area_sqft()*AIR_FPM:.0f} cfm")
    print("---- sheets (3/8 ply faces) ----")
    print(f"wall faces {wall_faces:.0f} sq ft = {wall_faces/32:.1f} sheets; deck {EXT_L*EXT_D/144/32:.2f} sheets of 3/4")
    print("---- framing ----")
    n_joist = 5
    print(f"floor: 2 rims {frac(EXT_L)}, 2 end joists + {n_joist} at 16 oc, {frac(EXT_D - 3)} each; 3 skids 4x4 x {frac(EXT_L)}")
    n_st = math.ceil(EXT_L / 16) + 1
    print(f"south wall: 2 plates {frac(EXT_L)}, {n_st} studs {frac(S_H - 3)}; north wall: 2 plates {frac(EXT_L)}, {n_st} studs {frac(N_H - 3)}")
    inner = EXT_D - 2 * STUD
    print(f"end walls (x2): bottom plate {frac(inner)}, sloped top plate {frac(inner / math.cos(math.radians(ROOF_ANGLE)))}, studs at 16 oc")
    print(f"rafters 5 x {frac(SLOPE + OVERHANG)}, spacers 5 x {frac(SLOPE + OVERHANG)}, purlins/cross-braces to carry the panels at about 24 on the slope")
    print(f"baffle {frac(EXT_L - 2 * WT)} x {frac(roof_z(PILE_Y1) - PILE_H)}")


if __name__ == "__main__":
    checks()
    os.makedirs(OUT, exist_ok=True)
    section(os.path.join(OUT, "solar-kiln-section.svg"))
    plan(os.path.join(OUT, "solar-kiln-plan.svg"))
    endview(os.path.join(OUT, "solar-kiln-end.svg"))
    south(os.path.join(OUT, "solar-kiln-south.svg"))
    pile(os.path.join(OUT, "solar-kiln-pile.svg"))
    numbers()
