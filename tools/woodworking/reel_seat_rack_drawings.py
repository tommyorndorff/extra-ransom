#!/usr/bin/env python3
"""Wall rack for assembled aluminum fly-rod reel seats: a shallow open-fronted case, three bays, upright
1/4 in dowel pegs, printed label strips.

Usage: python3 tools/woodworking/reel_seat_rack_drawings.py
Writes public/static/woodworking/reel-seat-rack-{front,section,strip}.svg and prints the numbers the page
repeats. Inches throughout (the STL is in mm because slicers read mm; nothing the builder buys is metric).
Edit the constants and re-run. Tags: (stated) from the owner; (est.) assumed or read from a catalog;
(chosen) a design decision; (derived) worked out from those.

How it works. A seat stands on its BORE: a 1/4 in hardwood peg goes up the bore from the bottom, the seat sits on
a thin foam pad, and nothing touches the finish. The design maximum is a 5.15 in long, 1.00 in hood seat
(the biggest REC saltwater/Spey seat, and a 1.00 in CRB hood). A printed strip lies on each shelf, carries
three pegs' worth of holes, a dish for a loose nut or ring, and a label recess in front of each seat.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "static", "woodworking")


def frac(v):
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if rem == 0:
        return f"{whole}″"
    g = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
         9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}[rem]
    return (f"{whole} " if whole else "") + g + "″"


# ---- the seats (REC catalog and CRB listing, via the Opus survey; (est.): measure your own) ----
SEAT_L_MAX = 5.15       # longest seat the rack must take (REC saltwater/Spey 4.70-5.15) (est.)
HOOD_D_MAX = 1.00       # widest hood (CRB AFS8 1.00; REC up to 0.87) (est.)
BORE_MIN = 0.312        # smallest bore: REC spacers 0.312 / 0.375, CRB 0.550 / 0.615, Fuji VSS 16 about 0.51 (est.)
SEAT_LB = 0.15          # an assembled aluminum seat, about 2.4 oz (est.)
# ---- chosen ------------------------------------------------------------------------------------
PEG_D = 0.25            # 1/4 in hardwood dowel (needs a bore of 0.312 or more; use 3/16 in if yours are smaller)
FINGER_GAP = 0.75       # air between neighbouring 1.00 in hoods, for fingers
PITCH = HOOD_D_MAX + FINGER_GAP           # 1.75
PER_SHELF = 6
BAYS = 3
BAYS_NOW = 2            # populated at the start; the third is built and left empty
PLY = 0.47              # "1/2 in" maple-veneer plywood, usually 15/32 in (est.: measure yours)
SIDE_D = 3.5            # depth of the sides, front to back, including the back panel
STRIP_T = 0.25
PAD_T = 0.125           # closed-cell foam or felt under each seat
PEG_EMBED = 0.35        # the peg's glued length in the shelf
PEG_LEN = 1.75          # cut length of a peg
PEG_X = 0.75            # peg centre from the back panel's front face
SLACK_TOP = 0.25        # air over the longest seat when it is lifted clear
BAY = 6.875             # clear height of a bay, shelf top to the next shelf's underside
DISH_D, DISH_X, DISH_DEEP = 1.10, 1.85, 0.20      # loose-bit dish
LAB_X0, LAB_X1, LAB_W, LAB_DEEP = 2.45, 2.95, 1.45, 0.06   # label recess (depth range, width, depth)
STRIP_D = 3.0
SC_HEAD_D, SC_HEAD_H, SC_SHANK_CLR = 0.262, 0.105, 0.150   # #6 pan head; clearance hole for its shank
SC_CBORE_D, SC_CBORE_DEEP = 0.3125, 0.12
SC_LEN = 0.5            # #6 x 1/2 pan head
SC_PILOT = 3 / 32
PEG_HOLE_CLR = 0.28     # printed hole for the 1/4 in peg
# wall hang
CLEAT_T, CLEAT_W = 0.75, 1.75
WALL_CLEAT_L = 20.0     # long enough to cross two studs at 16 in
CASE_CLEAT_TOP_GAP = 0.25
LB_PER_SCREW_CAP = 100.0   # a #10 x 3 in structural screw in a stud, shear, with margin (est.; as on the tube rack)

# ---- derived -----------------------------------------------------------------------------------
INNER_W = PER_SHELF * PITCH
CASE_W = INNER_W + 2 * PLY
SHELF_D = SIDE_D - PLY
STRIP_L = 3 * PITCH - 0.02
PEG_ABOVE_STRIP = PEG_LEN - PEG_EMBED - STRIP_T
ENGAGE = PEG_ABOVE_STRIP - PAD_T                   # how far the peg stands up inside the bore
BAY_NEEDED = STRIP_T + PAD_T + SEAT_L_MAX + ENGAGE + SLACK_TOP
CASE_H = (BAYS + 1) * PLY + BAYS * BAY
SHELF_PITCH = BAY + PLY
SEAT_BOT = STRIP_T + PAD_T                        # seat's bottom above the shelf top
CAPACITY_NOW, CAPACITY_MAX = BAYS_NOW * PER_SHELF, BAYS * PER_SHELF
N_STRIPS_NOW, N_STRIPS_MAX = 2 * BAYS_NOW, 2 * BAYS


def floor_top(b):
    """Height of the top of the shelf that carries bay b (0-based), up from the case's bottom edge."""
    return (b + 1) * PLY + b * BAY


def tube_free(b):
    return floor_top(b) + BAY


# ---- checks ------------------------------------------------------------------------------------
assert BAY >= BAY_NEEDED - 1e-9, f"bay {BAY} too short for a {SEAT_L_MAX} in seat ({BAY_NEEDED:.3f} needed)"
assert BAY - BAY_NEEDED < 0.25, "bay taller than it needs to be by more than 1/4 in"
assert BORE_MIN >= PEG_D + 0.06, "peg too fat for the smallest bore: use a 3/16 in peg"
assert 0.5 <= ENGAGE <= 1.5, "peg should stand 1/2 to 1 1/2 in up the bore"
assert PITCH - HOOD_D_MAX >= 0.6, "fingers need 3/5 in between hoods"
assert PEG_X - HOOD_D_MAX / 2 >= 0.2, "the widest hood must stand clear of the back panel"
assert DISH_X - DISH_D / 2 >= PEG_X + HOOD_D_MAX / 2 + 0.05, "dish runs under the widest seat"
assert LAB_X0 >= DISH_X + DISH_D / 2 + 0.05, "label recess runs into the dish"
assert LAB_X1 <= STRIP_D - 0.03 and STRIP_D <= SHELF_D + 1e-9, "strip does not sit on the shelf"
assert LAB_W <= PITCH - 0.2 and DISH_D <= PITCH - 0.4
assert 2 * STRIP_L <= INNER_W, "two strips do not fit across the shelf"
assert PEG_EMBED + 0.1 <= PLY, "peg hole leaves under 0.1 in under the shelf"
# the #6 screw: through the strip floor, into the shelf, stopping short of the shelf's underside
under_head = STRIP_T - SC_CBORE_DEEP
engaged = SC_LEN - under_head
assert SC_CBORE_DEEP >= SC_HEAD_H + 0.01, "pan head stands proud of the counterbore"
assert engaged + 0.1 <= PLY, f"#6 x 1/2 screw would come through the shelf ({engaged:.2f} in into {PLY})"
assert engaged >= 0.3, "too little thread in the shelf"
assert SC_CBORE_D >= SC_HEAD_D + 0.03
# the screws sit on the seams between neighbouring dishes and label recesses, not under a seat
assert PITCH / 2 - DISH_D / 2 >= SC_CBORE_D / 2 + 0.1, "screw counterbore runs into a dish"

# the case-cleat screw (#6 x 1) goes through the back and into the cleat's full-thickness top part
CLEAT_SCREW_LEN = 1.0
assert PLY + 0.2 <= CLEAT_SCREW_LEN <= PLY + CLEAT_T - 0.1, 'case-cleat screw would come through the cleat'
assert CLEAT_W - CLEAT_T - 0.5 >= 0.4, 'no full-thickness area at the cleat top for the screws'

# ---- loads (est.) ------------------------------------------------------------------------------
HW = 0.0208           # lb per cubic inch of hardwood (est.)
PLYW = 0.0224         # lb per cubic inch of maple plywood (est.; as on the tube rack)
case_vol = (2 * SIDE_D * CASE_H * PLY + (BAYS + 1) * SHELF_D * INNER_W * PLY + CASE_W * CASE_H * PLY)
CASE_LB = case_vol * PLYW
CLEAT_LB = (CLEAT_T * (CLEAT_W - CLEAT_T / 2) * (CASE_W + WALL_CLEAT_L)) * HW
STRIP_G = 36.0        # g per strip at 3 walls and 20% infill (est.; see the STL generator's volume)
STRIPS_LB = N_STRIPS_MAX * STRIP_G / 453.6
PEGS_LB = CAPACITY_MAX * math.pi * (PEG_D / 2) ** 2 * PEG_LEN * HW
SEATS_LB = CAPACITY_MAX * SEAT_LB
TOTAL_LB = CASE_LB + CLEAT_LB + STRIPS_LB + PEGS_LB + SEATS_LB
WALL_SCREWS = 4
PER_SCREW_LB = TOTAL_LB / WALL_SCREWS
LEVER_X = CLEAT_T + SIDE_D / 2          # centre of gravity out from the wall
PULL_LB = TOTAL_LB * LEVER_X / CLEAT_W          # overturning: the load acts LEVER_X out, the cleat's bottom bears on the wall CLEAT_W below the top screws
assert PER_SCREW_LB * 4 < LB_PER_SCREW_CAP, "wall screws overloaded"
assert PULL_LB / 2 < LB_PER_SCREW_CAP / 4, "the two top screws would pull out"

# ---- cut list and BOM --------------------------------------------------------------------------
CUTS = [
    ("Side", 2, f"{PLY} × {SIDE_D:g} × {CASE_H:.2f}", "½″ plywood"),
    ("Shelf", BAYS + 1, f"{PLY} × {SHELF_D:.2f} × {INNER_W:g}", "½″ plywood; bottom, two middle, top"),
    ("Back", 1, f"{PLY} × {CASE_W:.2f} × {CASE_H:.2f}", "½″ plywood"),
    ("Case cleat", 1, f"{CLEAT_T} × {CLEAT_W} (45° bevel on one edge) × {CASE_W:.2f}", "hardwood"),
    ("Wall cleat", 1, f"{CLEAT_T} × {CLEAT_W} (45° bevel on one edge) × {WALL_CLEAT_L:g}", "hardwood"),
    ("Peg", CAPACITY_MAX, f"¼ dowel × {PEG_LEN:g}", "hardwood dowel, tip chamfered"),
    ("Strip (printed)", N_STRIPS_MAX, f"{STRIP_L:.2f} × {STRIP_D:g} × {STRIP_T}", "ASA or PETG; print 4 now, 2 later"),
]
BOM = [
    ("½″ maple-veneer plywood, one 24″ × 48″ panel (any ½″ hardwood plywood)", 1, 24.00),
    ("1 × 4 × 36″ hardwood for the cleats, maple or oak (or from your stock)", 1, 12.00),
    ("¼″ hardwood dowel, 36″ (cuts 18 pegs)", 1, 2.50),
    ("#6 × 1¼″ flat-head wood screws (shelves to sides)", 16, 0.10),
    ("#6 × 1″ flat-head wood screws (back to sides and shelves 20, case cleat 3)", 23, 0.08),
    ("#6 × ½″ pan-head wood screws (strips to shelves)", 12, 0.12),
    ("#10 × 3″ structural wood screws (wall cleat into studs)", 4, 0.80),
    ("⅛″ closed-cell foam or felt sheet, for the pads under the seats", 1, 5.00),
    ("PETG or ASA filament, about 0.3 kg (6 strips)", 1, 7.00),
    ("Wood glue and a finish", 1, 8.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)

EXTRA = """<style>
  .alu{fill:#d7dde2;stroke:#4f5b66;stroke-width:1.2}
  .peg{fill:#b98a54;stroke:#5a3b26;stroke-width:1}
  .strp{fill:#bfe3d2;stroke:#1f6b4f;stroke-width:1.2}
  .foam{fill:#555;stroke:#222;stroke-width:.8}
  .tag{fill:#fff;stroke:#1f6b4f;stroke-width:1}
  .ghost{fill:none;stroke:#8a8a8a;stroke-width:1.1;stroke-dasharray:5 3}
  .wall{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .hole{fill:#fff;stroke:#1f6b4f;stroke-width:1.1}
</style>"""

SEAT_SAMPLES = [(3.65, 0.87), (3.90, 0.72), (4.72, 0.80), (5.15, 1.00), (3.25, 0.65), (4.70, 0.85)]


def front():
    s = 26
    ox, oy = 150, 90
    d = Drawing(int((CASE_W + 12) * s), int((CASE_H + 8) * s), ox, oy, s=s)
    V = lambda z: CASE_H - z
    d.text(d.w / 2, 26, f"Front view: {CAPACITY_NOW} seats now, room for {CAPACITY_MAX}", "h")
    d.rect(0, V(CASE_H), PLY, V(0), "wood")                                   # sides
    d.rect(CASE_W - PLY, V(CASE_H), CASE_W, V(0), "wood")
    for b in range(BAYS + 1):                                                  # shelves
        z0 = b * SHELF_PITCH
        d.rect(PLY, V(z0 + PLY), CASE_W - PLY, V(z0), "wood")
    for b in range(BAYS):
        f = floor_top(b)
        if b < BAYS_NOW:
            for k in range(2):                                                 # strips
                x0 = PLY + k * STRIP_L + 0.01
                d.rect(x0, V(f + STRIP_T), x0 + STRIP_L - 0.02, V(f), "strp")
            for i in range(PER_SHELF):
                cx = PLY + PITCH * (i + 0.5)
                L, w = SEAT_SAMPLES[(i + 2 * b) % len(SEAT_SAMPLES)]
                d.rect(cx - PEG_D / 2, V(f + STRIP_T + PAD_T + ENGAGE), cx + PEG_D / 2, V(f + STRIP_T), "peg")
                d.rect(cx - 0.45, V(f + STRIP_T + PAD_T), cx + 0.45, V(f + STRIP_T), "foam")
                d.rect(cx - w / 2, V(f + SEAT_BOT + L), cx + w / 2, V(f + SEAT_BOT), "alu")
        else:
            d.rect(PLY, V(f + BAY), CASE_W - PLY, V(f), "ghost")
            d.text(d.x(CASE_W / 2), d.y(V(f + BAY / 2)), "bay 3: built, left empty;", "n")
            d.text(d.x(CASE_W / 2), d.y(V(f + BAY / 2)) + 16, "add pegs and strips as you need them", "n")
    # dimensions
    d.dim_h(0, CASE_W, d.y(V(0)) + 38, f"{frac(CASE_W)} wide", d.y(V(0)), below=True)
    d.dim_v(V(CASE_H), V(0), d.x(0) - 62, f"{CASE_H:.2f}″ tall", d.x(0) - 2)
    d.dim_v_text(V(floor_top(0) + BAY), V(floor_top(0)), d.x(CASE_W) + 56, f"bay {frac(BAY)} clear", d.x(CASE_W) + 4)
    d.dim_h(PLY, PLY + PITCH, d.y(V(CASE_H)) - 14, f"pitch {frac(PITCH)}", d.y(V(CASE_H)) + 0, below=False)
    d.text(d.x(CASE_W / 2), d.y(V(0)) + 82, "Each seat stands on its bore, over a foam pad, on a ¼″ peg. Seats drawn are samples.", "n")
    d.save(os.path.join(OUT, "reel-seat-rack-front.svg"), "Reel-seat rack, front view", EXTRA)


def section():
    s = 30
    ox, oy = 90, 90
    zmax = CASE_H
    d = Drawing(int(16.5 * s), int((zmax + 10) * s), ox, oy, s=s)
    V = lambda z: zmax - z
    X0 = CLEAT_T                                    # the wall is at x = 0; the back panel's rear face is here
    xb = X0 + PLY                                   # front face of the back panel: shelf depth is measured from here
    BORE_DRAW = 0.55                                # a mid-size bore, for the picture
    d.text(d.w / 2, 26, "Side section, all three bays (wall at the left)", "h")
    d.rect(-0.5, V(zmax + 1.0), 0, V(-1.0), "wall")
    d.rect(X0, V(zmax), X0 + PLY, V(0), "wood")      # back panel
    for b in range(BAYS + 1):
        z0 = b * SHELF_PITCH
        d.rect(xb, V(z0 + PLY), xb + SHELF_D, V(z0), "wood")
    for b in range(BAYS_NOW):
        f = floor_top(b)
        d.rect(xb, V(f + STRIP_T), xb + STRIP_D, V(f), "strp")
        d.rect(xb + DISH_X - DISH_D / 2, V(f + STRIP_T), xb + DISH_X + DISH_D / 2, V(f + STRIP_T - DISH_DEEP), "hole")
        d.rect(xb + LAB_X0, V(f + STRIP_T), xb + LAB_X1, V(f + STRIP_T - LAB_DEEP), "hole")
        px = xb + PEG_X
        d.rect(px - 0.45, V(f + SEAT_BOT), px + 0.45, V(f + STRIP_T), "foam")
        if b == 0:                                    # the longest, widest seat, in section: walls, bore, peg inside
            d.rect(px - HOOD_D_MAX / 2, V(f + SEAT_BOT + SEAT_L_MAX), px + HOOD_D_MAX / 2, V(f + SEAT_BOT), "alu")
            d.rect(px - BORE_DRAW / 2, V(f + SEAT_BOT + SEAT_L_MAX), px + BORE_DRAW / 2, V(f + SEAT_BOT), "hole")
        d.rect(px - PEG_D / 2, V(f + STRIP_T + PEG_ABOVE_STRIP), px + PEG_D / 2, V(f - PEG_EMBED), "peg")
    f0 = floor_top(0)
    xr = xb + SHELF_D
    d.dim_v(V(f0 + BAY), V(f0), d.x(xr) + 38, f"{frac(BAY)} clear", d.x(xr) + 2)
    d.dim_v(V(f0 + SEAT_BOT + SEAT_L_MAX), V(f0 + SEAT_BOT), d.x(xr) + 78, "5.15″ seat", d.x(xr) + 2)
    d.dim_h(xb, xr, d.y(V(zmax)) - 22, f"shelf {SHELF_D:.2f}″ deep", d.y(V(zmax)))
    # the third bay is empty
    f2 = floor_top(2)
    d.text(d.x(xb + 0.2), d.y(V(f2 + BAY / 2 - 2.0)), "bay 3: built, empty at first", "n", "start")
    # French cleat at the top: case cleat on the back panel, wall cleat on the wall
    c_top = zmax - CASE_CLEAT_TOP_GAP
    bev = CLEAT_T
    d.poly([(X0, V(c_top)), (X0, V(c_top - CLEAT_W)), (0, V(c_top - CLEAT_W + bev)), (0, V(c_top))], "face")
    d.poly([(0, V(c_top - CLEAT_W + bev)), (X0, V(c_top - CLEAT_W)), (X0, V(c_top - CLEAT_W - CLEAT_W + bev)), (0, V(c_top - CLEAT_W - CLEAT_W + bev))], "pull")
    d.leader(d.x(0.45), d.y(V(c_top - 0.5)), d.x(xr) + 16, d.y(V(zmax - 1.0)), "case cleat, glued to the back panel", "start")
    d.leader(d.x(0.3), d.y(V(c_top - CLEAT_W - 0.3)), d.x(xr) + 16, d.y(V(zmax - 2.2)), "wall cleat, screwed into the studs", "start")
    y0 = d.y(V(-1.0)) + 34
    notes = [f"peg: ¼″ dowel cut {PEG_LEN:g}″, {PEG_EMBED}″ glued in the shelf,",
             f"{ENGAGE:.2f}″ standing up the bore over the foam pad.",
             f"clear height {frac(BAY)} = strip {STRIP_T} + pad {PAD_T} + seat {SEAT_L_MAX}",
             f"+ peg engagement {ENGAGE:.2f} + {SLACK_TOP} to spare (needs {BAY_NEEDED:.2f})."]
    for i, t in enumerate(notes):
        d.text(d.x(-0.3), y0 + 18 * i, t, "n", "start")
    d.save(os.path.join(OUT, "reel-seat-rack-section.svg"), "Reel-seat rack, side section", EXTRA)


def strip_plan():
    s = 70
    ox, oy = 60, 80
    d = Drawing(int((STRIP_L + 4.0) * s), int((STRIP_D + 3.4) * s), ox, oy, s=s)
    d.text(d.w / 2, 28, f"One printed strip, {STRIP_L:.2f}″ × {STRIP_D:g}″ × {STRIP_T}″ (three seats), seen from above", "h")
    d.rect(0, 0, STRIP_L, STRIP_D, "strp")
    for i in range(3):
        u = PITCH * (i + 0.5)
        d.add(f'<circle class="hole" cx="{d.x(u):.1f}" cy="{d.y(PEG_X):.1f}" r="{PEG_HOLE_CLR / 2 * s:.1f}"/>')
        d.add(f'<circle class="ghost" cx="{d.x(u):.1f}" cy="{d.y(PEG_X):.1f}" r="{HOOD_D_MAX / 2 * s:.1f}"/>')
        d.add(f'<circle class="hole" cx="{d.x(u):.1f}" cy="{d.y(DISH_X):.1f}" r="{DISH_D / 2 * s:.1f}"/>')
        d.rect(u - LAB_W / 2, LAB_X0, u + LAB_W / 2, LAB_X1, "tag")
    for k in (1, 2):
        u = k * PITCH
        d.add(f'<circle class="hole" cx="{d.x(u):.1f}" cy="{d.y(DISH_X):.1f}" r="{SC_CBORE_D / 2 * s:.1f}"/>')
        d.add(f'<circle class="hole" cx="{d.x(u):.1f}" cy="{d.y(DISH_X):.1f}" r="{SC_SHANK_CLR / 2 * s:.1f}"/>')
    d.text(d.x(0), d.y(0) - 12, "back (against the back panel)", "n", "start")
    d.text(d.x(STRIP_L), d.y(STRIP_D) + 22, "front", "n", "end")
    d.dim_h(0, PITCH, d.y(STRIP_D) + 44, f"pitch {frac(PITCH)}", d.y(STRIP_D) + 4)
    xr = d.x(STRIP_L)
    d.dim_v_text(0, PEG_X, xr + 40, f"peg {frac(PEG_X)} from the back", xr + 2)
    d.dim_v_text(PEG_X, DISH_X, xr + 40, f"dish centre {frac(DISH_X)}", xr + 2)
    d.dim_v_text(DISH_X, (LAB_X0 + LAB_X1) / 2, xr + 40, f"label {frac(LAB_X0)} to {frac(LAB_X1)}", xr + 2)
    d.text(d.x(0), d.y(STRIP_D) + 88, "dashed circle: the widest hood (1.00″). Small circles between the dishes: #6 pan-head screws into the shelf.", "n", "start")
    d.text(d.x(0), d.y(STRIP_D) + 106, "The peg holes are also the drill guide for the ¼″ peg holes in the shelf.", "n", "start")
    d.save(os.path.join(OUT, "reel-seat-rack-strip.svg"), "Reel-seat rack, printed strip", EXTRA)


def report():
    print(f"Case {CASE_W:.2f} wide x {CASE_H:.2f} tall x {SIDE_D:g} deep (+{CLEAT_T} cleat = {SIDE_D + CLEAT_T:g} from the wall)")
    print(f"Inner width {INNER_W:g} = {PER_SHELF} x pitch {PITCH:g}; shelf depth {SHELF_D:.2f}; strip {STRIP_L:.2f} x {STRIP_D:g}")
    print(f"Bay {BAY} clear; needed {BAY_NEEDED:.3f} = strip {STRIP_T} + pad {PAD_T} + seat {SEAT_L_MAX} + engage {ENGAGE:.3f} + slack {SLACK_TOP}")
    print(f"Peg {PEG_LEN} cut: {PEG_EMBED} in shelf, {PEG_ABOVE_STRIP:.3f} above the strip, {ENGAGE:.3f} up the bore over the pad")
    print(f"Shelf pitch {SHELF_PITCH:.3f}; shelf tops at " + ", ".join(f"{floor_top(b):.3f}" for b in range(BAYS)))
    print(f"Screw #6 x 1/2: under head {under_head:.3f}, {engaged:.3f} into the shelf, {PLY - engaged:.3f} short of the underside")
    print(f"Capacity now {CAPACITY_NOW}, max {CAPACITY_MAX}; strips now {N_STRIPS_NOW}, max {N_STRIPS_MAX}")
    print(f"Weights (est.): case {CASE_LB:.1f}, cleats {CLEAT_LB:.1f}, strips {STRIPS_LB:.1f}, pegs {PEGS_LB:.2f}, seats {SEATS_LB:.1f}; total {TOTAL_LB:.1f} lb; {PER_SCREW_LB:.1f} lb per wall screw; pull on the two top screws {PULL_LB:.1f} lb ({PULL_LB / 2:.1f} each)")
    print("Cut list:")
    for c in CUTS:
        print("  ", c)
    print("BOM:")
    for item, q, c in BOM:
        print(f"   {q:>3} x ${c:5.2f}  {item}")
    print(f"   total ${BOM_TOTAL:.2f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    front()
    section()
    strip_plan()
    report()


if __name__ == "__main__":
    main()
