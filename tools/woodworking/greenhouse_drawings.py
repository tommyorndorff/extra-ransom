#!/usr/bin/env python3
"""Drawings and numbers for the 18 x 12 ft hydroponic greenhouse (designed, not built).

Usage: python3 tools/woodworking/greenhouse_drawings.py
Writes public/static/hydroponics/greenhouse-*.svg and prints the numbers, cut list, heat loss
and budget that src/content/docs/docs/hydroponics/greenhouse.md repeats by hand.

Inches throughout. x runs west to east, y from the SOUTH outside face to the north, z up from the
finished floor. Edit the constants and re-run; the asserts catch a layout that no longer fits.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from solar_kiln_drawings import frac       # writes 10-3/16, not 103/16

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "hydroponics")

# ---- shell ------------------------------------------------------------------------------
L, D = 216.0, 144.0            # outside of framing, east-west x north-south
PITCH = 4 / 12
T2, W6, W8 = 1.5, 5.5, 7.25    # 2x thickness, 2x6 and 2x8 widths
BLOCK = 7.625                  # 8 in block, actual
STEM = 24.0                    # block stem wall above the floor (3 courses)
COURSES, FOOT_W, FOOT_T = 5, 16.0, 8.0
FOOT_BOT = -(COURSES * 8 - STEM) - FOOT_T        # -24
GRADE = -6.0                   # outside ground, below the floor
S_TOP = 84.0                   # south wall top plate
RAFT_OC, POST_OC, N_STUD_OC = 24.0, 24.0, 16.0
RAFTER = 168.0                 # 14 ft stock, uncut length; also the roof sheet
OVER_S = 10.0                  # overhang on the slope past the south face
GLZ = 0.63                     # 16 mm sheet
SHEET_W = 72.0
SPAN_30PSF = 139.0             # 11 ft 7 in: 2x8 No.2 southern pine, 24 oc, 30 psf snow (SFPA)
CLAMP_25PSF = 28.0             # Palram: widest 16 mm triple-wall between supports at 25 psf

ca = math.cos(math.atan(PITCH))
under = lambda y: S_TOP + (y - W6) * PITCH       # underside of the rafters
N_TOP = under(D)                                 # north plate top: the outer corner carries the seat
SLOPE = D / ca
OVER_N = RAFTER - SLOPE - OVER_S

# ---- openings ---------------------------------------------------------------------------
DOOR_W, DOOR_H = 36.0, 80.0
RO_W, RO_H = 38.0, 82.5
BRACE = 48.0                   # sheathed bracing panel in each end wall
FAN, FAN_Y, FAN_Z = 16.0, 108.0, 102.0           # east wall, high, centred in a stud bay
SHUT, SHUT_Y, SHUT_Z = 20.0, (36.0, 60.0), 40.0  # west wall, low; one per stud bay
VENT_W, VENT_H, VENTS, VENT_TOP = 46.5, 16.0, 3, 120.0   # north wall, high

# ---- layout -----------------------------------------------------------------------------
IX0, IX1, IY0, IY1 = BLOCK, L - BLOCK, BLOCK, D - BLOCK  # inside the block
POT_L = 66.0                   # potting and seed bay, east end
PART_X = IX1 - POT_L
BAY_L, BAY_D = PART_X - IX0, IY1 - IY0
GAP_S, CH_N, CH_OC, CH_L, HOLE = 10.0, 5, 8.0, 120.0, 8.0
TABLE_D = CH_N * CH_OC
AISLE, BUCK_D, BUCKETS, BUCK_OC = 36.0, 24.0, 6, 21.0
TABLE_Z, FALL = 36.0, 0.02
TANK_H = 24.0
TRELLIS = 84.0
TOW_N, TOW_OC, TOW_Y1, TOW_DY = 3, 42.0, 24.0, 54.0
TOW_H, TOW_POT, TOW_CAN = 71.0, 14.0, 30.0
BENCH_D, BENCH_Z, SINK_L = 24.0, 36.0, 25.0
AISLE_Y0 = IY0 + GAP_S + TABLE_D
DOOR_Y = AISLE_Y0 + AISLE / 2
WIN_SUN, SUM_SUN = 30.0, 78.0  # noon sun heights, rounded

# ---- thermal (Btu/h-ft2-F) ----------------------------------------------------------------
U = dict(pc16=0.41, pc8=0.58, wall=0.065, stem=0.09, door=0.20)
PERIM, ACH = 0.4, 1.0
HEATER = 17065.0               # 5 kW


def checks():
    clear = D - 2 * W6
    assert clear <= SPAN_30PSF, "rafters over-span at 30 psf"
    assert max(RAFT_OC, POST_OC) <= CLAMP_25PSF, "glazing supports too far apart"
    assert (L / SHEET_W) == int(L / SHEET_W) and SHEET_W % RAFT_OC == 0, "sheet joints miss the rafters"
    assert OVER_N >= 4, "roof sheet too short"
    assert north_stud() <= 120, "north studs pass the 10 ft table limit"
    assert GRADE - FOOT_BOT >= 18, "footing shallower than the 18 in chosen here"
    assert FAN + 2 <= POST_OC - T2 and FAN_Y % POST_OC == POST_OC / 2, "fan does not sit in a stud bay"
    used = GAP_S + TABLE_D + AISLE + BUCK_D
    assert BAY_D - used >= 6, f"row layout does not fit: {BAY_D - used:.2f} left"
    assert CH_L + 10 <= BAY_L and (BUCKETS - 1) * BUCK_OC + 16 <= BAY_L, "rows longer than the bay"
    assert (TOW_N - 1) * TOW_OC + TOW_CAN <= BAY_L, "towers longer than the bay"
    assert TOW_DY - TOW_CAN >= 20, "no working gap between tower rows"
    assert tower_aisle() >= 34, "tower aisle too narrow"
    assert under(IY0 + TOW_Y1 - TOW_CAN / 2) - TOW_H >= 12, "towers hit the roof"
    assert TABLE_Z - CH_L * FALL > TANK_H + 4, "channel outlets too low for the tank"
    assert abs(DOOR_Y - (AISLE_Y0 + AISLE / 2)) < .01
    assert BRACE <= DOOR_Y - RO_W / 2 - 2 * T2, "door framing runs into the brace panel"
    assert under(FAN_Y - FAN / 2 - 1) - 3 > FAN_Z + FAN / 2 + 1, "fan opening hits the top plate"
    assert under(DOOR_Y - RO_W / 2) - 3 > RO_H + W6, "door header hits the top plate"
    assert SHUT + 1 <= POST_OC - T2, "shutter wider than a stud bay"
    assert max(SHUT_Y) + 12 <= D - BRACE, "shutter in the brace panel"
    assert SHUT_Z - SHUT / 2 > STEM + T2, "shutter below the sill"
    assert VENT_TOP + W6 <= N_TOP - 3, "north vents hit the plate"
    assert POT_L - 2 >= SINK_L + 36, "no room for bench and sink"


def tower_aisle(): return BAY_D - TOW_Y1 - TOW_DY - TOW_CAN / 2
def south_stud(): return S_TOP - STEM - 3 * T2
def north_stud(): return N_TOP - STEM - 3 * T2


def trap(y0, y1, z0):
    """Area (ft2) of an end wall between y0 and y1 from z0 to the rafter underside."""
    return (y1 - y0) * ((under(y0) + under(y1)) / 2 - z0) / 144


def areas():
    a = {}
    a["roof"] = L * SLOPE / 144
    a["south"] = L * (S_TOP - STEM) / 144
    door_up = RO_W * (RO_H - STEM) / 144
    a["west"] = trap(0, D - BRACE, STEM)
    a["east"] = trap(BRACE, D, STEM) - door_up
    a["solid"] = L * (N_TOP - STEM) / 144 + trap(D - BRACE, D, STEM) + trap(0, BRACE, STEM)
    a["door"] = DOOR_W * DOOR_H / 144
    a["stem"] = (2 * (L + D) - RO_W) * STEM / 144
    return a


def volume(): return L * D * ((S_TOP + N_TOP) / 2) / 1728


def ua(glz="pc16"):
    a = areas()
    parts = {
        "glazing": (a["roof"] + a["south"] + a["west"] + a["east"]) * U[glz],
        "north wall and brace panels": a["solid"] * U["wall"],
        "stem wall": a["stem"] * U["stem"], "door": a["door"] * U["door"],
        "ground edge": 2 * (L + D) / 12 * PERIM, "air leakage": 0.02 * volume() * ACH}
    return parts, sum(parts.values())


# ---- styles -------------------------------------------------------------------------------
EXTRA = """
<style>
  .glass{fill:#cfe8f5;fill-opacity:.7;stroke:#2a6f97;stroke-width:1.2}
  .blk{fill:#d9d6cf;stroke:#6b665c;stroke-width:1.1}
  .conc{fill:#c9c9c4;stroke:#777;stroke-width:1}
  .grav{fill:#ece7dc;stroke:#b5ab97;stroke-width:.8}
  .ins{fill:#f2d7e0;stroke:#8a5a6a;stroke-width:.9}
  .ply{fill:#e8d3a6;stroke:#4a3320;stroke-width:1.1}
  .crop{fill:#a9d08e;fill-opacity:.75;stroke:#48752c;stroke-width:1.1}
  .chan{fill:#fff;stroke:#555;stroke-width:1.1}
  .tank{fill:#8fa9b8;stroke:#33505f;stroke-width:1.1}
  .fan{fill:#fff;stroke:#b0452b;stroke-width:2}
  .air{stroke:#b0452b;stroke-width:2;fill:none;marker-end:url(#ar)}
  .sunw{stroke:#d08a00;stroke-width:1.5;stroke-dasharray:9 5;fill:none}
  .suns{stroke:#c2410c;stroke-width:1.5;stroke-dasharray:3 4;fill:none}
  .brace{stroke:#4a525a;stroke-width:1.6;fill:none}
  .foam{fill:#bcd7f0;stroke:#3f6d99;stroke-width:.9}
  .earth{fill:#e4d9c5;stroke:none}
  .n,.b,.t{paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}
  .red{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
  .b{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#222}
</style>
<defs><marker id="ar" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="8" markerHeight="8" orient="auto">
<path d="M0,0 L8,4 L0,8 z" fill="#b0452b"/></marker></defs>
"""


def ft(v):
    f, i = divmod(round(v * 16) / 16, 12)
    return f"{int(f)}′" + (f"-{frac(i)}" if i else "")


def circ(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def arrow(d, x1, y1, x2, y2, cls="air"):
    d.add(f'<line class="{cls}" x1="{d.x(x1):.1f}" y1="{d.y(y1):.1f}" x2="{d.x(x2):.1f}" y2="{d.y(y2):.1f}"/>')


def roof_poly(d, X, Z, z0, z1, cls, y0=None, y1=None):
    """Band parallel to the rafters, from z0 to z1 measured square to the slope."""
    y0 = -OVER_S * ca if y0 is None else y0
    y1 = D + OVER_N * ca if y1 is None else y1
    d.poly([(X(y0), Z(under(y0) + z0 / ca)), (X(y1), Z(under(y1) + z0 / ca)),
            (X(y1), Z(under(y1) + z1 / ca)), (X(y0), Z(under(y0) + z1 / ca))], cls)


# ---- 1. section -----------------------------------------------------------------------------
def section(path):
    S, TOP = 5.0, 166.0
    d = Drawing(1240, 1120, 190, 60, s=S)
    Z = lambda z: TOP - z
    X = lambda y: y
    d.text(20, 26, "Section through the growing bay, looking west (south at the left), row layout", "h", "start")
    d.rect(-26, Z(GRADE), D + 26, Z(FOOT_BOT - 8), "earth")
    d.text(d.x(D + 11), d.y(Z(GRADE)) + 16, "outside ground, 6″ below the floor", "n", "start")
    for y0 in (BLOCK / 2, D - BLOCK / 2):
        d.rect(y0 - FOOT_W / 2, Z(FOOT_BOT + FOOT_T), y0 + FOOT_W / 2, Z(FOOT_BOT), "conc")
    for a, b in ((0, BLOCK), (D - BLOCK, D)):
        for c in range(COURSES):
            zt = STEM - c * 8
            d.rect(a, Z(zt), b, Z(zt - 8), "blk")
    d.rect(-2, Z(STEM), 0, Z(FOOT_BOT + FOOT_T), "foam")
    d.rect(D, Z(STEM), D + 2, Z(FOOT_BOT + FOOT_T), "foam")
    d.rect(BLOCK, Z(0), D - BLOCK, Z(-6), "grav")
    d.rect(AISLE_Y0, Z(0), AISLE_Y0 + AISLE, Z(-4), "conc")
    # walls
    d.rect(0, Z(S_TOP), W6, Z(STEM), "wood")
    d.rect(-GLZ - .3, Z(S_TOP), 0, Z(STEM), "glass")
    d.rect(D - W6, Z(N_TOP), D, Z(STEM), "ins")
    d.rect(D, Z(N_TOP), D + .8, Z(STEM), "ply")
    d.rect(D - W6 - .8, Z(under(D - W6)), D - W6, Z(STEM), "chan")
    d.rect(D - W6, Z(VENT_TOP), D + .8, Z(VENT_TOP - VENT_H), "fan")
    roof_poly(d, X, Z, 0, W8, "wood")
    roof_poly(d, X, Z, W8, W8 + GLZ + .3, "glass")
    # shutters beyond
    for y in SHUT_Y:
        d.rect(y - SHUT / 2, Z(SHUT_Z + SHUT / 2), y + SHUT / 2, Z(SHUT_Z - SHUT / 2), "hid")
    # NFT table
    t0 = IY0 + GAP_S
    d.rect(t0, Z(TABLE_Z - 2), t0 + TABLE_D, Z(TABLE_Z - 5.5), "wood")
    for y in (t0 + 1, t0 + TABLE_D - 4.5):
        d.rect(y, Z(TABLE_Z - 5.5), y + 3.5, Z(0), "leg")
    d.rect(t0 + 7, Z(TANK_H), t0 + 33, Z(0), "tank")
    for i in range(CH_N):
        c = t0 + CH_OC * (i + .5)
        circ(d, c, Z(TABLE_Z + 4.5), 3.7, "crop")
        d.rect(c - 2.1, Z(TABLE_Z), c + 2.1, Z(TABLE_Z - 2), "chan")
    # buckets
    b0 = AISLE_Y0 + AISLE
    d.rect(b0, Z(14), b0 + BUCK_D, Z(10.5), "wood")
    for y in (b0 + 1, b0 + BUCK_D - 4.5):
        d.rect(y, Z(10.5), y + 3.5, Z(0), "leg")
    d.rect(b0 + 6, Z(24), b0 + 18, Z(14), "chan")
    d.rect(b0 + 4, Z(TRELLIS - 2), b0 + 20, Z(26), "crop")
    d.line(b0 + 12, Z(TRELLIS), b0 + 12, Z(24), "ext")
    # sun
    tw, ts = math.tan(math.radians(WIN_SUN)), math.tan(math.radians(SUM_SUN))
    for z in (STEM + 2, S_TOP - 2):
        yhit = min(z / tw, D - W6 - .8)
        d.line(-30, Z(z + 30 * tw), yhit, Z(z - yhit * tw), "sunw")
    for y in (36, 100):
        top = under(y) + W8 + 1
        d.line(y - 22 / ts, Z(top + 22), y + top / ts, Z(0), "suns")
    d.text(d.x(-20), d.y(Z(S_TOP + 30 * tw)) - 8, f"winter noon sun, about {WIN_SUN:g}°", "n", "middle")
    d.text(d.x(24), d.y(Z(under(36) + 36)), "summer noon sun, nearly 80°", "n", "middle")
    # labels
    d.leader(d.x(D + 2), d.y(Z(75)), d.x(D + 10), d.y(Z(75)), "")
    for i, s in enumerate(["insulated north wall:", "white panel, vapor barrier,", "2×6 with R-23, sheathing,", "siding"]):
        d.text(d.x(D + 11), d.y(Z(75)) + 4 + 14 * i, s, "n", "start")
    d.leader(d.x(D), d.y(Z(VENT_TOP - 8)), d.x(D + 10), d.y(Z(VENT_TOP - 8)), f"{VENTS} high vents")
    d.leader(d.x(100), d.y(Z(under(100) + W8 + 1)), d.x(86), d.y(Z(under(100) + 40)), "16 mm triple-wall polycarbonate on 2×8 rafters, 24″ on centre", "middle")
    d.text(d.x(t0 + 20), d.y(Z(TANK_H / 2)) + 4, "nutrient tank", "n")
    d.text(d.x(t0 + 20), d.y(Z(TABLE_Z + 17)), "lettuce channels", "b")
    d.text(d.x(66), d.y(Z(SHUT_Z + 12)), "intake shutters (dashed)", "n", "start")
    d.text(d.x(b0 + 12), d.y(Z(TRELLIS + 4)), "tomato trellis", "b")
    d.text(d.x(AISLE_Y0 + AISLE / 2), d.y(Z(6)), "aisle", "b")
    d.leader(d.x(-2), d.y(Z(6)), d.x(-12), d.y(Z(-2)), "2″ foam", "end")
    d.leader(d.x(-4), d.y(Z(FOOT_BOT + 4)), d.x(-14), d.y(Z(FOOT_BOT + 4)), f"footing {frac(FOOT_W)} × {frac(FOOT_T)}", "end")
    d.dim_v(Z(STEM), Z(0), d.x(-12), "", d.x(-2))
    d.text(d.x(-13), d.y(Z(14)), f"{frac(STEM)} block", "t", "end")
    d.dim_v(Z(S_TOP), Z(0), d.x(-28), ft(S_TOP) + " to the plate", d.x(0))
    d.dim_v(Z(N_TOP), Z(0), d.x(D + 40), ft(N_TOP) + " to the plate", d.x(D), left=False)
    py = d.y(Z(FOOT_BOT)) + 34
    edges = [IY0, t0, AISLE_Y0, b0, b0 + BUCK_D, IY1]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        d.dim_h(a, b, py, frac(b - a), d.y(Z(0)))
    d.dim_h(IY0, IY1, py + 32, frac(BAY_D) + " inside the block", py)
    d.dim_h(0, D, py + 64, ft(D) + " outside", py)
    d.save(path, "Greenhouse section, row layout", EXTRA)


# ---- 2/3. plans ------------------------------------------------------------------------------
def plan(path, layout):
    S = 4.3
    d = Drawing(1380, 880, 130, 100, s=S)
    Y = lambda y: D - y
    title = {"rows": "Plan, row layout (year one)", "towers": "Plan, tower layout"}[layout]
    d.text(20, 26, title + ", north at the top", "h", "start")
    d.rect(0, 0, L, D, "blk")
    d.rect(IX0, Y(IY1), IX1, Y(IY0), "grav")
    d.rect(PART_X, Y(IY1), IX1, Y(IY0), "conc")
    # glazing and solid lines on the outer face
    d.rect(0, Y(0), L, Y(-1.6), "glass")
    d.rect(-1.6, Y(D - BRACE), 0, Y(0), "glass")
    d.rect(L, Y(D), L + 1.6, Y(BRACE), "glass")
    d.rect(0, Y(D + 1.6), L, Y(D), "ply")
    d.rect(-1.6, Y(D), 0, Y(D - BRACE), "ply")
    d.rect(L, Y(BRACE), L + 1.6, Y(0), "ply")
    # door, swings out
    y0, y1 = DOOR_Y - DOOR_W / 2, DOOR_Y + DOOR_W / 2
    d.rect(IX1, Y(y1), L + 1.6, Y(y0), "chan")
    d.line(L + 1.6, Y(y1), L + 1.6 + DOOR_W, Y(y1), "brace")
    d.add(f'<path class="hid" d="M{d.x(L + 1.6 + DOOR_W):.1f},{d.y(Y(y1)):.1f} A{DOOR_W * S:.1f},{DOOR_W * S:.1f} 0 0 1 {d.x(L + 1.6):.1f},{d.y(Y(y0)):.1f}"/>')
    # fan, shutters, north vents
    d.rect(IX1, Y(FAN_Y + FAN / 2), L + 4, Y(FAN_Y - FAN / 2), "fan")
    for y in SHUT_Y:
        d.rect(-4, Y(y + SHUT / 2), IX0, Y(y - SHUT / 2), "fan")
    for i in range(VENTS):
        c = L * (i + .5) / VENTS
        d.rect(c - VENT_W / 2, Y(D + 3), c + VENT_W / 2, Y(D), "fan")
    # potting bay
    d.line(PART_X, Y(IY1), PART_X, Y(AISLE_Y0 + AISLE), "brace")
    d.line(PART_X, Y(AISLE_Y0), PART_X, Y(IY0), "brace")
    d.line(PART_X, Y(AISLE_Y0 + AISLE), PART_X, Y(AISLE_Y0), "hid")
    bx0, bx1 = PART_X + 1, IX1 - 1
    d.rect(bx0, Y(IY1), bx1 - SINK_L, Y(IY1 - BENCH_D), "face")
    d.rect(bx1 - SINK_L, Y(IY1), bx1, Y(IY1 - BENCH_D), "tank")
    d.rect(bx0, Y(IY0 + BENCH_D), bx1, Y(IY0), "face")
    n = int((bx1 - bx0) // 11)
    for i in range(n):
        tx = bx0 + 1 + i * 12.2
        d.rect(tx, Y(IY0 + 23), tx + 11, Y(IY0 + 1), "crop")
    mid = (bx0 + bx1 - SINK_L) / 2
    d.text(d.x(mid), d.y(Y(IY1 - 10)), "potting bench", "b")
    d.text(d.x(mid), d.y(Y(IY1 - 10)) + 15, f"{frac(bx1 - SINK_L - bx0)} × {frac(BENCH_D)}", "n")
    d.text(d.x(bx1 - SINK_L / 2), d.y(Y(IY1 - 12)) + 4, "sink", "b")
    d.text(d.x((bx0 + bx1) / 2), d.y(Y(IY0 + 34)), "seed bench: 5 trays in the sun,", "b")
    d.text(d.x((bx0 + bx1) / 2), d.y(Y(IY0 + 34)) + 15, "4 on the lit shelf below", "b")
    d.text(d.x((PART_X + IX1) / 2), d.y(Y(DOOR_Y)) + 4, "concrete floor", "n")
    if layout == "rows":
        d.rect(IX0, Y(AISLE_Y0 + AISLE), PART_X, Y(AISLE_Y0), "conc")
        x0 = PART_X - 6 - CH_L
        for i in range(CH_N):
            c = IY0 + GAP_S + CH_OC * (i + .5)
            d.rect(x0, Y(c + 2.1), x0 + CH_L, Y(c - 2.1), "chan")
            for k in range(int(CH_L // HOLE)):
                circ(d, x0 + HOLE * (k + .5), Y(c), 3.4, "crop")
        b0 = AISLE_Y0 + AISLE
        bx = (IX0 + PART_X) / 2 - (BUCKETS - 1) * BUCK_OC / 2
        for i in range(BUCKETS):
            d.rect(bx + i * BUCK_OC - 5, Y(b0 + 18), bx + i * BUCK_OC + 5, Y(b0 + 6), "chan")
            for s in (-5, 5):
                circ(d, bx + i * BUCK_OC + s, Y(b0 + 12), 5.6, "crop")
        d.line(bx - 10, Y(b0 + 12), bx + (BUCKETS - 1) * BUCK_OC + 10, Y(b0 + 12), "brace")
        d.text(d.x((IX0 + PART_X) / 2), d.y(Y(AISLE_Y0 + 9)), f"{CH_N} channels × {int(CH_L // HOLE)} = {CH_N * int(CH_L // HOLE)} lettuce; 10′ channels fall {frac(CH_L * FALL)} to the tank under the table", "n")
        d.text(d.x((IX0 + PART_X) / 2), d.y(Y(b0 - 7)), f"{BUCKETS} Dutch buckets, 2 plants each, {frac(BUCK_OC)} apart", "n")
        d.text(d.x((IX0 + PART_X) / 2), d.y(Y(DOOR_Y)) + 4, f"{frac(AISLE)} concrete aisle", "b")
    else:
        cx = (IX0 + PART_X) / 2
        for r in range(2):
            y = IY0 + TOW_Y1 + r * TOW_DY
            for i in range(TOW_N):
                x = cx + (i - 1) * TOW_OC + (7 if r else -7)
                circ(d, x, Y(y), TOW_CAN / 2, "crop")
                d.rect(x - TOW_POT / 2, Y(y + TOW_POT / 2), x + TOW_POT / 2, Y(y - TOW_POT / 2), "tank")
        ya = IY0 + TOW_Y1
        d.dim_h(cx - TOW_OC - 7, cx - 7, d.y(Y(ya + 20)), frac(TOW_OC), d.y(Y(ya)))
        d.dim_v(Y(ya + TOW_DY), Y(ya), d.x(IX0 + 5), frac(TOW_DY), d.x(IX0 + 5), left=False)
        d.text(d.x(cx), d.y(Y(IY1 - 18)) + 4, f"{frac(tower_aisle())} aisle along the white north wall", "b")
        d.text(d.x(cx), d.y(Y(ya + TOW_DY / 2)) + 4, f"{frac(TOW_DY - TOW_CAN)} working gap", "b")
        d.text(d.x(cx), d.y(Y(IY0 + 3)), "6 towers, 30″ leaf spread, each on a turntable or casters", "n")
    # air
    arrow(d, -26, Y(48), -6, Y(48))
    arrow(d, L + 6, Y(FAN_Y), L + 26, Y(FAN_Y))
    d.text(d.x(-16), d.y(Y(75)), "air in", "red")
    d.text(d.x(-16), d.y(Y(75)) + 15, f"2 × {SHUT:g}″", "red")
    d.text(d.x(-16), d.y(Y(75)) + 30, "shutters", "red")
    d.text(d.x(L + 27), d.y(Y(FAN_Y)) + 4, f"{FAN:g}″ fan, high", "red", "start")
    d.text(d.x(L / 2), d.y(Y(D + 3)) - 10, f"SOLID INSULATED NORTH WALL, {VENTS} high vents", "red")
    py = d.y(Y(0)) + 40
    d.text(d.x(L / 2), py - 16, "GLAZED SOUTH WALL", "red")
    d.dim_h(IX0, PART_X, py + 16, frac(BAY_L) + " growing bay", d.y(Y(IY0)))
    d.dim_h(PART_X, IX1, py + 16, frac(POT_L), d.y(Y(IY0)))
    d.dim_h(0, L, py + 48, ft(L) + " outside", d.y(Y(0)))
    d.dim_v(Y(D), Y(0), d.x(L + 1.6 + DOOR_W) + 40, ft(D) + " outside", d.x(L) + 12, left=False)
    d.save(path, title, EXTRA)


# ---- 4. south elevation ---------------------------------------------------------------------
def south(path):
    S = 4.3
    TOP = under(D) + W8 + 6
    d = Drawing(1130, 830, 110, 60, s=S)
    Z = lambda z: TOP - z
    d.text(20, 26, "South elevation: three 6′ sheets on the wall and three on the roof", "h", "start")
    ze, zr = under(-OVER_S * ca) + W8, under(D + OVER_N * ca) + W8
    d.rect(-2, Z(zr), L + 2, Z(ze), "glass")
    d.rect(0, Z(S_TOP), L, Z(STEM), "glass")
    d.rect(0, Z(STEM), L, Z(GRADE), "blk")
    for i in range(10):
        x = min(max(i * RAFT_OC, .75), L - .75)
        d.line(x, Z(zr), x, Z(STEM), "hid")
    for x in (72, 144):
        d.line(x, Z(zr), x, Z(STEM), "brace")
    d.rect(-2, Z(ze + .5), L + 2, Z(ze - W8 * .9), "wood")
    for a in (0, 144):
        d.line(a + 1, Z(STEM + 2), a + 71, Z(S_TOP - 8), "brace")
        d.line(a + 1, Z(S_TOP - 8), a + 71, Z(STEM + 2), "brace")
    d.add(f'<line class="floor" x1="{d.x(-16):.1f}" y1="{d.y(Z(GRADE)):.1f}" x2="{d.x(L + 16):.1f}" y2="{d.y(Z(GRADE)):.1f}"/>')
    d.text(d.x(108), d.y(Z(105)), "roof, seen foreshortened: rafters (dashed) every 24″, H-profile joints at 6′ and 12′", "n")
    d.text(d.x(108), d.y(Z(56)), "wall sheet 2 of 3", "n")
    d.text(d.x(36), d.y(Z(35)) + 10, "steel X-brace behind the glazing", "n")
    d.text(d.x(180), d.y(Z(35)) + 10, "steel X-brace", "n")
    d.text(d.x(108), d.y(Z(10)), "block stem wall, foam and stucco or cement board outside", "n")
    d.dim_h(0, L, d.y(Z(0)) + 86, ft(L), d.y(Z(0)))
    for i in range(3):
        d.dim_h(i * 72, i * 72 + 72, d.y(Z(0)) + 54, "72″", d.y(Z(0)))
    d.dim_v(Z(STEM), Z(0), d.x(-8), frac(STEM), d.x(0))
    d.dim_v(Z(S_TOP), Z(STEM), d.x(-8), frac(S_TOP - STEM), d.x(0))
    d.dim_v(Z(zr), Z(0), d.x(L + 10), ft(zr) + " to the high edge of the roof", d.x(L + 2), left=False)
    d.save(path, "Greenhouse south elevation", EXTRA)


# ---- 5/6. end elevations ----------------------------------------------------------------------
def end(path, side):
    """East seen from outside has south at the left; west has south at the right."""
    S = 5.0
    TOP = under(D) + W8 + 10
    d = Drawing(1000, 940, 160, 60, s=S)
    Z = lambda z: TOP - z
    X = (lambda y: y) if side == "east" else (lambda y: D - y)

    def R(y0, z0, y1, z1, cls):
        a, b = sorted((X(y0), X(y1)))
        d.rect(a, Z(z1), b, Z(z0), cls)
    d.text(20, 26, {"east": "East end from outside: door, exhaust fan, brace panel (south at the left)",
                    "west": "West end from outside: intake shutters, brace panel (south at the right)"}[side], "h", "start")
    b0, b1 = (0, BRACE) if side == "east" else (D - BRACE, D)
    g0, g1 = (BRACE, D) if side == "east" else (0, D - BRACE)
    for a, b, cls in ((b0, b1, "ply"), (g0, g1, "glass")):
        d.poly([(X(a), Z(STEM)), (X(b), Z(STEM)), (X(b), Z(under(b))), (X(a), Z(under(a)))], cls)
    R(0, GRADE, D, STEM, "blk")
    roof_poly(d, X, Z, 0, W8, "wood")
    roof_poly(d, X, Z, W8, W8 + 1, "glass")
    for y in (24, 48, 72, 96, 120):
        if side == "east" and DOOR_Y - RO_W / 2 < y < DOOR_Y + RO_W / 2:
            d.line(X(y), Z(RO_H + W6), X(y), Z(under(y)), "hid")
        else:
            d.line(X(y), Z(STEM), X(y), Z(under(y)), "hid")
    if side == "east":
        R(DOOR_Y - RO_W / 2, 0, DOOR_Y + RO_W / 2, RO_H, "wood")
        R(DOOR_Y - DOOR_W / 2, 0, DOOR_Y + DOOR_W / 2, DOOR_H, "chan")
        R(DOOR_Y - 12, 42, DOOR_Y + 12, 74, "glass")
        R(FAN_Y - FAN / 2 - 1, FAN_Z - FAN / 2 - 1, FAN_Y + FAN / 2 + 1, FAN_Z + FAN / 2 + 1, "fan")
        circ(d, X(FAN_Y), Z(FAN_Z), FAN / 2, "fan")
        d.text(d.x(X(FAN_Y)), d.y(Z(FAN_Z - 16)), f"{FAN:g}″ exhaust fan", "n")
        d.text(d.x(X(DOOR_Y)), d.y(Z(20)), "36″ door", "b")
        d.dim_h(X(DOOR_Y - RO_W / 2), X(DOOR_Y + RO_W / 2), d.y(Z(0)) + 56, frac(RO_W) + " opening", d.y(Z(0)))
        d.dim_h(0, X(DOOR_Y - RO_W / 2), d.y(Z(0)) + 56, frac(DOOR_Y - RO_W / 2), d.y(Z(0)))
    else:
        for y in SHUT_Y:
            R(y - SHUT / 2, SHUT_Z - SHUT / 2, y + SHUT / 2, SHUT_Z + SHUT / 2, "fan")
            for k in range(1, 5):
                zz = SHUT_Z - SHUT / 2 + k * 4
                d.line(X(y - SHUT / 2), Z(zz), X(y + SHUT / 2), Z(zz), "ext")
        d.text(d.x(X(48)), d.y(Z(56)), "2 motorized 20″ shutters, screen box inside", "n")
    bm = (b0 + b1) / 2
    d.text(d.x(X(bm)), d.y(Z(68)), "sheathed", "b")
    d.text(d.x(X(bm)), d.y(Z(68)) + 15, "brace panel", "b")
    d.add(f'<line class="floor" x1="{d.x(-16):.1f}" y1="{d.y(Z(GRADE)):.1f}" x2="{d.x(D + 16):.1f}" y2="{d.y(Z(GRADE)):.1f}"/>')
    d.dim_h(0, D, d.y(Z(0)) + 88, ft(D), d.y(Z(0)))
    sl, nl = (True, False) if side == "east" else (False, True)
    d.dim_v(Z(S_TOP), Z(0), d.x(-14 if sl else D + 14), ft(S_TOP), d.x(0 if sl else D), left=sl)
    d.dim_v(Z(N_TOP), Z(0), d.x(-14 if nl else D + 14), ft(N_TOP), d.x(0 if nl else D), left=nl)
    d.text(d.x(D / 2), d.y(Z(S_TOP + 58)), "4 in 12 roof", "n")
    d.save(path, f"Greenhouse {side} elevation", EXTRA)


# ---- 7. framing ---------------------------------------------------------------------------------
def north_studs():
    xs = [min(i * N_STUD_OC, L - T2) for i in range(math.ceil(L / N_STUD_OC) + 1)]
    return xs


def framing(path):
    S = 4.2
    d = Drawing(1080, 1180, 110, 60, s=S)
    d.text(20, 26, "Long-wall framing, seen from inside the greenhouse", "h", "start")
    Z = lambda z: 134 - z
    d.text(d.x(0), d.y(Z(N_TOP)) - 10, "North wall: 2×6 studs 16″ on centre on the block", "b", "start")
    vents = [(L * (i + .5) / VENTS - VENT_W / 2, L * (i + .5) / VENTS + VENT_W / 2) for i in range(VENTS)]
    for x in north_studs():
        hit = [v for v in vents if v[0] - T2 < x + T2 and x < v[1] + T2]
        if hit:
            d.rect(x, Z(VENT_TOP - VENT_H - T2), x + T2, Z(STEM + T2), "wood")
        else:
            d.rect(x, Z(N_TOP - 3), x + T2, Z(STEM + T2), "wood")
    for a, b in vents:
        for x in (a - 2 * T2, a - T2, b, b + T2):
            d.rect(x, Z(N_TOP - 3), x + T2, Z(STEM + T2), "leg")
        d.rect(a - T2, Z(VENT_TOP + W6), b + T2, Z(VENT_TOP), "shelf")
        d.rect(a, Z(VENT_TOP - VENT_H), b, Z(VENT_TOP - VENT_H - T2), "shelf")
        d.rect(a, Z(VENT_TOP), b, Z(VENT_TOP - VENT_H), "chan")
        d.text(d.x((a + b) / 2), d.y(Z(VENT_TOP - VENT_H / 2)) + 4, f"vent {frac(VENT_W)} × {frac(VENT_H)}", "n")
    for z in (N_TOP, N_TOP - T2, STEM + T2):
        d.rect(0, Z(z), L, Z(z - T2), "leg")
    d.rect(0, Z(STEM), L, Z(0), "blk")
    d.dim_v(Z(N_TOP), Z(0), d.x(-8), ft(N_TOP), d.x(0))
    d.dim_v(Z(N_TOP - 3), Z(STEM + T2), d.x(L + 8), f"studs {frac(north_stud())}", d.x(L), left=False)
    off = 134 + 24
    Z = lambda z: off + S_TOP - z
    d.text(d.x(0), d.y(Z(S_TOP)) - 10, "South wall: 2×6 posts 24″ on centre, each under a rafter", "b", "start")
    for i in range(10):
        x = min(max(i * POST_OC - T2 / 2, 0), L - T2)
        d.rect(x, Z(S_TOP - 3), x + T2, Z(STEM + T2), "wood")
    for z in (S_TOP, S_TOP - T2, STEM + T2):
        d.rect(0, Z(z), L, Z(z - T2), "leg")
    d.rect(0, Z(STEM), L, Z(0), "blk")
    for a in (0, 144):
        d.line(a + 1, Z(STEM + 1), a + 71, Z(S_TOP - 1), "brace")
        d.line(a + 1, Z(S_TOP - 1), a + 71, Z(STEM + 1), "brace")
    d.dim_v(Z(S_TOP), Z(0), d.x(-8), ft(S_TOP), d.x(0))
    d.dim_v(Z(S_TOP - 3), Z(STEM + T2), d.x(L + 8), f"posts {frac(south_stud())}", d.x(L), left=False)
    d.dim_h(0, L, d.y(Z(0)) + 34, ft(L), d.y(Z(0)))
    d.save(path, "Greenhouse long-wall framing", EXTRA)


# ---- 8. south eave and sill detail ---------------------------------------------------------------
def detail(path):
    S = 17
    d = Drawing(960, 940, 0, 0, s=S)
    d.text(20, 26, "Details at the south wall (outside at the left)", "h", "start")
    # eave
    d.ox, d.oy = 250, 330
    Z = lambda z: S_TOP - z
    d.text(250, 60, "Eave", "b")
    d.rect(0, Z(S_TOP), W6, Z(S_TOP - T2), "leg")
    d.rect(0, Z(S_TOP - T2), W6, Z(S_TOP - 3), "leg")
    d.rect(0, Z(S_TOP - 3), W6, Z(S_TOP - 9), "wood")
    y0, y1 = -OVER_S * ca, 14
    f = under
    d.poly([(y0, Z(f(y0))), (0, Z(f(0))), (0, Z(S_TOP)), (W6, Z(S_TOP)), (y1, Z(f(y1))),
            (y1, Z(f(y1) + W8 / ca)), (y0, Z(f(y0) + W8 / ca))], "wood")
    t = lambda y, a: Z(f(y) + a / ca)
    ys = y0 - 1.2
    d.poly([(y0, t(y0, W8)), (y1, t(y1, W8)), (y1, t(y1, W8 + .15)), (y0, t(y0, W8 + .15))], "pull")
    d.poly([(ys, t(ys, W8 + .15)), (y1, t(y1, W8 + .15)), (y1, t(y1, W8 + .15 + GLZ)), (ys, t(ys, W8 + .15 + GLZ))], "glass")
    d.rect(-GLZ - .15, Z(S_TOP - .8), -.15, Z(S_TOP - 9), "glass")
    d.leader(d.x(2), d.y(t(2, W8 + .5)), d.x(-2), d.y(t(2, W8 + .5)) - 50, "16 mm sheet, flutes down the slope, UV side out", "middle")
    d.leader(d.x(9), d.y(t(9, W8 + .07)), d.x(16), d.y(t(9, W8)) + 4, "EPDM glazing tape on every rafter")
    d.leader(d.x(ys + .2), d.y(t(ys, W8 + .4)), 90, d.y(t(ys, W8)) + 60, "")
    for i, s in enumerate(["U-profile with weep", "holes over vented tape"]):
        d.text(20, d.y(t(ys, W8)) + 72 + 14 * i, s, "n", "start")
    d.leader(d.x(W6 - .5), d.y(Z(S_TOP - .3)), d.x(16), d.y(Z(S_TOP - .5)), f"seat {frac(W6)} level, heel cut {frac(W6 * PITCH)}; metal tie each end")
    d.leader(d.x(W6), d.y(Z(S_TOP - 7)), d.x(16), d.y(Z(S_TOP - 5)), "2×6 post under every rafter")
    # sill
    d.oy = 680
    Z = lambda z: STEM - z
    d.text(250, 545, "Sill and stem wall", "b")
    d.rect(0, Z(STEM + T2 + 5), W6, Z(STEM + T2), "wood")
    d.rect(0, Z(STEM + T2), W6, Z(STEM), "leg")
    d.rect(0, Z(STEM), BLOCK, Z(STEM - 14), "blk")
    d.line(0, Z(STEM - 7.6), BLOCK, Z(STEM - 7.6), "brace")
    d.rect(-2, Z(STEM - .4), 0, Z(STEM - 14), "foam")
    d.rect(-GLZ - .15, Z(STEM + T2 + 5), -.15, Z(STEM + .5), "glass")
    d.poly([(0, Z(STEM + .35)), (-3, Z(STEM - .5)), (-3, Z(STEM - 2)), (-2.8, Z(STEM - 2)), (-2.8, Z(STEM - .35)), (0, Z(STEM + .5))], "pull")
    d.rect(W6 / 2 - .25, Z(STEM + T2 + .8), W6 / 2 + .25, Z(STEM - 7), "pull")
    d.leader(d.x(W6 / 2 + .2), d.y(Z(STEM - 5)), d.x(16), d.y(Z(STEM - 6)), "½″ anchor bolt grouted into the core")
    d.leader(d.x(W6), d.y(Z(STEM + .7)), d.x(16), d.y(Z(STEM + .7)), "treated 2×6 sill on foam sill seal")
    d.leader(d.x(BLOCK), d.y(Z(STEM - 2)), d.x(16), d.y(Z(STEM - 2)), f"8″ block, {frac(BLOCK - W6)} ledge inside")
    d.leader(d.x(-2), d.y(Z(STEM - 10)), d.x(-4), d.y(Z(STEM - 10)), "2″ foam, covered", "end")
    d.leader(d.x(-3), d.y(Z(STEM - 1)), d.x(-5), d.y(Z(STEM - 1)), "sloped flashing", "end")
    d.save(path, "Greenhouse south wall details", EXTRA)


# ---- numbers -------------------------------------------------------------------------------------
# (group, item, qty, unit price, evidence): p = seller page 2026-12-23, s = snippet or cost guide, e = guess
def budget():
    a = areas()
    glass = 3 * SHEET_W * RAFTER / 144 + 3 * SHEET_W * 60 / 144 + 2 * 72 * 1.0
    foot = 2 * (L + D - 2 * BLOCK) / 12 * FOOT_W * FOOT_T / 144 / 27
    slab = (POT_L * BAY_D + AISLE * BAY_L) / 144 * (4 / 12) / 27
    blocks = math.ceil(((2 * (L + D - 2 * BLOCK) / 16) * COURSES - 3 * RO_W / 16) * 1.05)
    yd = math.ceil((foot + slab) * 1.08 * 4) / 4
    print(f"glass bought {glass:.0f} ft2; footing {foot:.2f} yd3, slab {slab:.2f} yd3, order {yd}; block {blocks}")
    return [
        ("Foundation and floor", "Ready-mix, footing and slab, two short loads", yd, 180, "s"),
        ("Foundation and floor", "Short-load fees", 2, 150, "s"),
        ("Foundation and floor", "8 in block", blocks, 3, "e"),
        ("Foundation and floor", "Mortar, core grout, #4 rebar, mesh", 1, 350, "e"),
        ("Foundation and floor", "2 in XPS, 4x8, outside the block", 7, 52.06, "p"),
        ("Foundation and floor", "Foam cover: cement board or stucco, flashing", 1, 250, "e"),
        ("Foundation and floor", "#57 gravel, tons delivered", 5, 65, "s"),
        ("Foundation and floor", "Weed mat, floor drain, pipe", 1, 180, "e"),
        ("Frame", "2x8x14 treated rafters", 10, 20.29, "p"),
        ("Frame", "2x6x12 treated: sills, south and end wall plates", 14, 14.29, "p"),
        ("Frame", "2x6x10 treated: south posts and end studs", 15, 12.29, "p"),
        ("Frame", "2x6x12 untreated: north studs, plates, headers, blocking", 34, 14.29, "p"),
        ("Frame", "1/2 in CDX, 4x8", 9, 27.49, "p"),
        ("Frame", "White wall panel, 4x8", 8, 52.99, "p"),
        ("Frame", "R-23 mineral wool, bags of 39.8 ft2", 6, 90.99, "p"),
        ("Frame", "Housewrap, poly, sill seal, tape", 1, 220, "e"),
        ("Frame", "Siding panel, 4x8", 9, 45.99, "p"),
        ("Frame", "Ties, anchor bolts, steel X-braces, stainless screws", 1, 400, "e"),
        ("Frame", "Paint and trim", 1, 200, "e"),
        ("Glazing and door", "16 mm triple-wall in 6 ft widths, ft2", round(glass), 3.75, "p"),
        ("Glazing and door", "Crating and freight (get a quote)", 1, 500, "e"),
        ("Glazing and door", "H and U profiles, tapes, EPDM, screws", 1, 550, "e"),
        ("Glazing and door", "36 in half-lite steel door", 1, 407.99, "p"),
        ("Glazing and door", "North vents: 3 homemade sashes with wax openers", 3, 90, "e"),
        ("Climate", "16 in fan, 20 in motorized shutter, thermostat", 1, 525, "p"),
        ("Climate", "Second 20 in motorized shutter", 1, 225, "p"),
        ("Climate", "5 kW 240 V unit heater", 1, 620, "p"),
        ("Climate", "14 in circulation fan", 1, 129, "p"),
        ("Climate", "Shade cloth, 14x20 ft", 1, 102.35, "s"),
        ("Climate", "Insect screen box, sensors, power and temperature alarm", 1, 300, "e"),
        ("Power and water", "12-space outdoor panel with breakers", 1, 158.46, "p"),
        ("Power and water", "Feeder, conduit, GFCI devices, boxes (100 ft run)", 1, 1100, "e"),
        ("Power and water", "Electrician", 1, 1500, "e"),
        ("Power and water", "Frost-free hydrant, trench, pipe", 1, 500, "e"),
        ("Power and water", "Permits", 1, 400, "e"),
        ("Growing: rows", "5 NFT channels, 75 sites", 75, 16, "s"),
        ("Growing: rows", "Dutch buckets", 6, 13.20, "s"),
        ("Growing: rows", "Table, bucket stand, trellis frame", 1, 250, "e"),
        ("Growing: rows", "2 tanks, 2 pumps, a spare pump, tubing, emitters", 1, 650, "e"),
        ("Growing: rows", "LED bars over the channels, about 200 W", 1, 300, "e"),
        ("Potting and seed bay", "Utility sink", 1, 54.99, "p"),
        ("Potting and seed bay", "Benches, faucet, partition curtain", 1, 350, "e"),
        ("Potting and seed bay", "4 ft shelf light", 1, 199.90, "s"),
        ("Potting and seed bay", "Heat mat and thermostat", 1, 56.99, "s"),
    ]


def numbers():
    a = areas()
    print("---- geometry ----")
    print(f"south plate {ft(S_TOP)}, north plate {ft(N_TOP)}; rafter on slope {frac(SLOPE)}, overhang {frac(OVER_S)} S / {frac(OVER_N)} N; clear span {ft(D - 2 * W6)}")
    print(f"posts {frac(south_stud())}, north studs {frac(north_stud())} x {len(north_studs())} positions; footing bottom {FOOT_BOT}")
    print(f"end studs: " + ", ".join(f"y{y}: {frac(under(y) - STEM - 3 * T2)}" for y in (24, 48, 72, 96, 120)))
    print(f"inside {frac(IX1 - IX0)} x {frac(BAY_D)}; growing bay {frac(BAY_L)} x {frac(BAY_D)} = {BAY_L * BAY_D / 144:.0f} ft2; north gap {frac(BAY_D - GAP_S - TABLE_D - AISLE - BUCK_D)}; tower aisle {frac(tower_aisle())}")
    print(f"volume {volume():.0f} ft3; areas " + ", ".join(f"{k} {v:.0f}" for k, v in a.items()))
    tw = math.tan(math.radians(WIN_SUN))
    print(f"winter sun through the south wall lands from {STEM / tw:.0f} to {min(S_TOP / tw, D):.0f} in north of the glass")
    print("---- heat ----")
    for g in ("pc16", "pc8"):
        p, t = ua(g)
        print(g, {k: round(v, 1) for k, v in p.items()}, f"total {t:.0f} Btu/h-F")
        for tin, tout in ((50, 17), (50, 10), (50, 0), (60, 10)):
            q = t * (tin - tout)
            print(f"   {tin} in / {tout} out: {q:.0f} Btu/h = {q / 3412:.1f} kW")
        print(f"   5 kW holds {HEATER / t:.0f} F above outside")
        for base, hdd in ((50, 1310), (55, 2040), (60, 2940)):
            m = t * 24 * hdd / 1e6
            print(f"   HDD{base}: {m:.1f} MMBtu = {m * 293.07:.0f} kWh, resistance ${m * 45:.0f}, mini-split ${m * 11:.0f}-{m * 20:.0f}")
    fl = L * D / 144
    print(f"floor {fl:.0f} ft2; fan {fl * 8 * 1.08:.0f}-{fl * 10 * 1.10:.0f} cfm; vents {VENTS * VENT_W * VENT_H / 144:.1f} ft2 = {VENTS * VENT_W * VENT_H / 144 / fl * 100:.0f}% of floor; shutters {2 * SHUT ** 2 / 144:.1f} ft2 gross")
    m2 = TABLE_D * CH_L / 144 * .0929
    print(f"channel table {m2:.2f} m2: 105 umol needs {105 * m2 / 2.5:.0f} W if every photon lands, {105 * m2 / 2.5 / .7:.0f} W at 70%")
    print("---- budget ----")
    tot, grp, ev = 0, {}, {}
    for g, item, q, pr, e in budget():
        c = q * pr
        tot += c; grp[g] = grp.get(g, 0) + c; ev[e] = ev.get(e, 0) + c
        print(f"{g:22} | {item:62} | {q:>6} | {pr:>7} | {c:8.0f} | {e}")
    for g, c in grp.items(): print(f"  {g}: ${c:,.0f}")
    print(f"  TOTAL ${tot:,.0f}; by evidence {({k: round(v) for k, v in ev.items()})}; +15% ${tot * 1.15:,.0f}")


if __name__ == "__main__":
    checks()
    os.makedirs(OUT, exist_ok=True)
    p = lambda n: os.path.join(OUT, f"greenhouse-{n}.svg")
    section(p("section"))
    plan(p("plan-rows"), "rows")
    plan(p("plan-towers"), "towers")
    south(p("south"))
    end(p("east"), "east")
    end(p("west"), "west")
    framing(p("framing"))
    detail(p("details"))
    numbers()
