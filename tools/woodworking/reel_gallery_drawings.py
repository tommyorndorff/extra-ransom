#!/usr/bin/env python3
"""Wall gallery for fly reels: a shallow open-front plywood case; each reel hangs by its FOOT from a printed two-arm
fork screwed to the back panel; spare spools stand on edge in a bay below.

Usage: python3 tools/woodworking/reel_gallery_drawings.py
Writes public/static/woodworking/reel-gallery-{front,section,fork}.svg and prints the numbers the page repeats.
Inches throughout (the STL is in mm because slicers read mm; nothing the builder buys is metric).
Edit the constants and re-run. Tags: (stated) from the owner or a maker's page; (est.) assumed or read from a
search extract; (chosen) a design decision; (derived) worked out from those.

How it works. A fly reel's FOOT is a flat bar (AFFTA standard 2.50 in long, 0.525 in wide) joined to the frame by a
short stem. Hung face-on, the foot lies horizontal on the top of two printed arms, its two ends resting on them and
its stem passing down between them; only the foot touches the fork. To take a reel off, lift it a quarter inch and
pull it forward over the lip. Coordinates: x across the case, y up, z depth out from the back panel's front face.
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


# ---- the reels the gallery must take (size every cell for the biggest) ----------------------------------
REEL_D = 4.375        # largest diameter: Sage Spectrum 9/10, 4 3/8 in (stated, a retailer extract)
REEL_F = 1.5          # frame width of that reel, 1 1/2 in (stated, same extract)
REEL_DEPTH = 2.75     # overall depth, drag knob to handle tip (est.: no maker publishes it; measure yours)
KNOB_BACK = 0.5       # how far the drag knob stands behind the frame (est.)
HANDLE_FRONT = REEL_DEPTH - REEL_F - KNOB_BACK   # 0.75 (derived)
KNOB_R = 0.7          # radius of the knob's housing about the hub (est.)
FOOT_MIN, FOOT_MAX = 2.26, 2.56   # 17 measured feet (stated: Global FlyFisher, node 51538)
FOOT_AFFTA = 2.50     # AFFTA standard foot length (stated, same page)
FOOT_W_MAX = 0.60     # widest measured foot (stated, same page; AFFTA 0.525)
FOOT_T = 0.15         # foot thickness (est.)
STEM_H = 0.5          # rim to the foot's underside (est.: measure yours)
STEM_L_MAX = 1.15     # longest the stem is, along the foot, where it meets the foot (est.: measure yours)
REEL_LB = 0.4         # a typical trout reel with line, about 6.4 oz (est.)
SPOOL_LB = 0.2        # a spare spool with line (est.)
SPOOL_W = 1.5         # a spare spool is no wider than its reel (est.)

# ---- chosen: the fork ---------------------------------------------------------------------------------
ARM_W = 0.75          # each arm, across the case
GAP = 1.25            # between the arms; the stem passes here
ARM_T = 0.25          # arm thickness
RIDGE = 0.1875        # the lip and the rear step stand this far above the arm's top
PLATE_T = 0.25        # the plate that lies on the back panel
PLATE_DROP = 1.25     # the plate runs this far below the arm's top
POCKET_L = 1.0        # the foot's pocket, front to back
Z_FOOT = 1.6          # centre of the foot, out from the back panel (chosen; the frame then spans 0.85 to 2.35)
LIFT = 0.25           # lift to clear the lip: lip 3/16 in plus 1/16 in
ARM_ENDS = Z_FOOT + POCKET_L / 2 + 0.2   # the lip's front face
SCREW_X, SCREW_DROP = 1.0, 0.8        # the plate's two screws: across from the centre line, down from the arm's top

# ---- chosen: the case ----------------------------------------------------------------------------------
PLY = 0.47            # "1/2 in" maple-veneer plywood, usually 15/32 in (est.: measure yours)
COLS = 6
ROWS = 3
ROWS_NOW = 2
PITCH = REEL_D + 0.625                  # 5 in: diameter plus 5/8 in between reels
ROW_PITCH = 6.0
LIFT_ZONE = FOOT_T + LIFT + 0.05       # air above the arm top: foot, lift and a hair
LABEL_H, LABEL_W = 0.5, 3.0            # the printed label holder
BAY_H = 5.25                           # spare-spool bay clear height
SPOOL_PITCH = 2.0                      # dividers 2 in apart: a 1 1/2 in spool, 1/4 in divider and slack
DIV_T, DIV_H = 0.25, 3.0               # 1/4 in plywood dividers, 3 in tall
DADO_D = 0.1875                        # divider grooves in the bay floor and the shelf's underside
INNER_D = REEL_DEPTH + 0.75            # clear depth: overall depth plus 3/4 in
BACK_T = PLY
CLEAT_T, CLEAT_W = 0.75, 1.75          # French cleat halves, from a 45 degree rip of a 3/4 x 3 1/2 board
WALL_CLEAT_L = 30.0
CASE_CLEAT_L = 28.0
CASE_CLEAT_DROP = 1.0                  # the case cleat's top edge below the case's outer top
STUD_OC = 16.0
LB_PER_SCREW_CAP = 100.0               # a #10 x 3 in structural screw in a stud, shear, with margin (est.; as on the tube rack)
SCREW6_HEAD_D, SCREW6_HEAD_H, SCREW6_LEN = 0.262, 0.105, 0.5   # #6 x 1/2 pan head
CBORE_D, CBORE_DEEP, SHANK_CLR = 0.3125, 0.12, 0.150           # counterbore and shank hole in the fork plate
LABEL_PLATE_T = 0.25                    # same thickness as the fork's plate, so the same #6 x 1/2 screw is right for both
LABEL_RECESS = (2.75, 0.33, 0.0625)    # the paper label's recess: width, height, depth
ACRYLIC_T = 0.118                      # "1/8 in" acrylic (3 mm); the optional clear front, two sheets on turn-buttons

# ---- derived -------------------------------------------------------------------------------------------
HW = 0.0208
PLYW = 0.0224
D_IN = COLS * PITCH                                  # inner width
OUT_W = D_IN + 2 * PLY
SHELF_T = PLY
H_IN = ROWS * ROW_PITCH + SHELF_T + BAY_H
OUT_H = H_IN + 2 * PLY
OFF_WALL = CLEAT_T + BACK_T + INNER_D
# acrylic (optional, add-on): two sheets laid over the case's front edges and held by turn-buttons: they overlap the
# front edges by 1/4 in each side, so a sheet is half the outer width less a 1/16 in joint
W_PANEL = (OUT_W - 0.0625) / 2
H_PANEL = OUT_H
ARM_OUT = GAP / 2 + ARM_W                            # half the fork's width
POCKET_Z0, POCKET_Z1 = Z_FOOT - POCKET_L / 2, Z_FOOT + POCKET_L / 2
LABEL_ZONE = ROW_PITCH - LIFT_ZONE - STEM_H - REEL_D
CAPACITY_NOW, CAPACITY_MAX = ROWS_NOW * COLS, ROWS * COLS
SPOOL_SLOTS = int(D_IN // SPOOL_PITCH)
N_FORKS_NOW, N_FORKS_MAX = CAPACITY_NOW, CAPACITY_MAX


def row_top(r):
    """Inner height (up from the case's outer bottom) of the top of row r (0 = top row)."""
    return OUT_H - PLY - r * ROW_PITCH


def arm_top(r):
    return row_top(r) - LIFT_ZONE


def reel_bottom(r):
    return arm_top(r) - STEM_H - REEL_D


def bay_top():
    return PLY + BAY_H


def col_x(c):
    """Centre of column c, across the case from its outer left edge."""
    return PLY + (c + 0.5) * PITCH


# ---- checks: the fork carries the foot -----------------------------------------------------------------
assert GAP >= STEM_L_MAX, "the stem will not pass between the arms"
assert GAP <= FOOT_MIN - 0.75 + 1e-9, "the shortest foot would not span the gap with 3/8 in of arm at each end"
assert (FOOT_MIN - GAP) / 2 >= 0.375 - 1e-9, "the shortest foot overlaps each arm by under 3/8 in"
assert FOOT_MAX / 2 <= ARM_OUT, "the longest foot overhangs the arms"
assert POCKET_L >= FOOT_W_MAX + 0.3, "the pocket is too short for the widest foot"
assert abs((POCKET_Z0 + POCKET_Z1) / 2 - Z_FOOT) < 1e-9
assert RIDGE + 0.0625 <= LIFT + 1e-9, "the lift does not clear the lip"
assert FOOT_T + LIFT + 0.04 <= LIFT_ZONE + 1e-9, "a lifted foot would hit whatever is above the row"
assert ARM_T + 0.08 <= STEM_H, "the arms would touch the rim"
assert PLATE_DROP >= ARM_T + 0.75, "no room for the plate's two screws below the arms"
assert POCKET_Z0 > PLATE_T + 0.4, "pocket too close to the plate"
# the reel clears the back panel, the plate and the knob; and the front
frame_back = Z_FOOT - REEL_F / 2
assert frame_back - PLATE_T >= 0.4, "the frame would touch the fork's plate"
knob_back = frame_back - KNOB_BACK
assert knob_back >= 0.15, "the drag knob would touch the back panel"
hub_below_arm = STEM_H + REEL_D / 2
assert PLATE_DROP < hub_below_arm - KNOB_R, "the plate hangs down to the drag knob"
handle_front = Z_FOOT + REEL_F / 2 + HANDLE_FRONT
assert abs(handle_front - knob_back - REEL_DEPTH) < 1e-9
assert handle_front <= INNER_D - 0.3, "the handle gets within 0.3 in of the front"
# rows and columns
assert PITCH - REEL_D >= 0.5, "reels crowd each other"
assert LABEL_ZONE >= LABEL_H + 0.1, "no room for the label holder under the reel"
assert abs(ROW_PITCH - (LIFT_ZONE + STEM_H + REEL_D + LABEL_ZONE)) < 1e-9
# the lifted foot clears the label holder of the row above and the reel above it (same column)
lifted_foot_top = arm_top(1) + FOOT_T + LIFT
assert reel_bottom(0) - lifted_foot_top >= 0.5, "reel above is too close to a lifted foot"
# label holder sits between the reel above it and the arm's ridge below; the plate's top is the ridge
label_top = reel_bottom(0) - 0.09
label_bot = label_top - LABEL_H
assert label_bot - (arm_top(1) + RIDGE) >= 0.2, "label holder runs into the fork below"
# the fork's screw: #6 x 1/2 pan head, through the plate, into the back panel, stopping short of its rear face
plate_left = PLATE_T - CBORE_DEEP
engaged = SCREW6_LEN - plate_left
assert CBORE_DEEP >= SCREW6_HEAD_H + 0.01, "pan head stands proud of the counterbore"
assert engaged + 0.05 <= BACK_T, f"#6 x 1/2 screw would come through the back ({engaged:.2f} into {BACK_T})"
assert engaged >= 0.3, "too little thread in the back panel"
assert LABEL_PLATE_T - CBORE_DEEP >= 0.1 and LABEL_PLATE_T == PLATE_T, "label holder needs the same screw geometry as the fork"
assert LABEL_PLATE_T + 0.05 <= frame_back - 0.0, "the label holder would touch a reel's frame"
assert knob_back - LABEL_PLATE_T >= 0.05, "the label holder would touch the drag knob"
assert SCREW_DROP - CBORE_D / 2 >= ARM_T + 0.05, "the screw's counterbore runs into the arm's root"
assert SCREW_DROP + CBORE_D / 2 <= PLATE_DROP - 0.1, "the screw is too near the plate's lower edge"
assert SCREW_X + CBORE_D / 2 <= ARM_OUT - 0.1, "the screw is too near the plate's side edge"
# inner dimensions
assert COLS * PITCH <= D_IN + 1e-9
assert SPOOL_SLOTS >= 12, "fewer than a dozen spare-spool slots"
assert BAY_H - REEL_D >= 0.5, "a big spool cannot be lifted out of its bay"
assert DIV_H < REEL_D
assert DADO_D + 0.1 <= PLY, "divider groove leaves under 0.1 in"

# ---- loads (est.) --------------------------------------------------------------------------------------
case_vol = (2 * INNER_D * OUT_H * PLY                     # sides
            + 3 * INNER_D * D_IN * PLY                    # top, bottom, shelf
            + OUT_W * OUT_H * BACK_T)                     # back
CASE_LB = case_vol * PLYW
CLEAT_LB = CLEAT_T * (CLEAT_W - CLEAT_T / 2) * (WALL_CLEAT_L + CASE_CLEAT_L) * HW + 2 * 0.75 * 1.75 * 3.5 * HW
FORK_G, LABEL_G = 23.0, 3.0                          # fork and label holder at 3 walls, 20% infill (est.; the STL generator prints the volumes)
FORKS_LB = N_FORKS_MAX * (FORK_G + LABEL_G) / 453.6
REELS_LB = CAPACITY_MAX * REEL_LB
SPOOLS_LB = SPOOL_SLOTS * SPOOL_LB * 0.7                # most slots full, not all
ACRYLIC_LB = 2 * H_PANEL * W_PANEL * ACRYLIC_T * 0.043
DIVIDERS_LB = (SPOOL_SLOTS - 1) * DIV_T * DIV_H * INNER_D * PLYW
TOTAL_LB = CASE_LB + CLEAT_LB + FORKS_LB + REELS_LB + SPOOLS_LB + ACRYLIC_LB + DIVIDERS_LB
WALL_SCREWS = 4
PER_SCREW_LB = TOTAL_LB / WALL_SCREWS
COG = CLEAT_T + BACK_T + INNER_D / 2
PULL_LB = TOTAL_LB * COG / (OUT_H - 2 * CASE_CLEAT_DROP)   # overturning couple: top screws pull, the case's bottom bears on its spacer
assert TOTAL_LB < 45, TOTAL_LB
assert PER_SCREW_LB < LB_PER_SCREW_CAP / 4, "wall screws overloaded"
assert PULL_LB / 2 < LB_PER_SCREW_CAP / 4, "the two top screws would pull out"
assert WALL_CLEAT_L >= STUD_OC + 1.5 + 1.0, "the cleat is too short to cross two studs at 16 in"
assert WALL_CLEAT_L <= OUT_W, "the wall cleat is wider than the case"

# ---- the case cleat's screws (#6 x 1): through the back and into the cleat's full-thickness top part ----
CLEAT_SCREW_LEN = 1.0
assert BACK_T + 0.2 <= CLEAT_SCREW_LEN <= BACK_T + CLEAT_T - 0.1
# the cleat's screws go between the forks' plates (5 in apart, 2.75 in wide)
GAP_BETWEEN_PLATES = PITCH - 2 * ARM_OUT
assert GAP_BETWEEN_PLATES >= 1.0, "no room for the cleat screws between the plates"

# ---- the fork's cut list (one STL, printed N_FORKS_MAX times) ------------------------------------------
CUTS = [
    ("Back", 1, f"{BACK_T} × {OUT_W:.2f} × {OUT_H:.2f}", "½″ plywood; sits behind the sides, top, bottom and shelf"),
    ("Side", 2, f"{PLY} × {INNER_D:g} × {OUT_H:.2f}", "½″ plywood"),
    ("Top, bottom, fixed shelf", 3, f"{PLY} × {INNER_D:g} × {D_IN:g}", "½″ plywood; the shelf's top is "
                                                                  f"{PLY + BAY_H:.2f} up"),
    ("Spool divider", SPOOL_SLOTS - 1, f"0.25 × {DIV_H:g} × {INNER_D - 0.25:.2f}", "¼″ plywood; stands in a ³⁄₁₆″ groove in the floor"),
    ("Wall cleat", 1, f"¾ × 1¾ (after the 45° rip) × {WALL_CLEAT_L:g}", "hardwood; the slope faces up and out"),
    ("Case cleat", 1, f"¾ × 1¾ (after the 45° rip) × {CASE_CLEAT_L:g}", "hardwood; the slope faces down and in"),
    ("Bottom spacer", 2, "¾ × 1¾ × 3½", "hardwood or ply scrap; keeps the case plumb"),
]

# ---- the bill of materials (est.; not checked against a price list) -----------------------------------
BOM = [
    ("½″ maple-veneer plywood, one 4′ × 4′ half sheet (or two 24″ × 48″ panels)", 1, 45.00),
    ("¼″ plywood, a 12″ × 24″ piece (spool dividers)", 1, 6.00),
    ("1 × 4 hardwood, 4′, maple or oak (cleats, spacers)", 1, 10.00),
    ("#10 × 3″ structural wood screws (wall cleat into the studs)", 4, 0.80),
    ("#8 × 1¼″ flat-head wood screws (spacers to the case)", 4, 0.12),
    ("#6 × 1¼″ flat-head wood screws (sides to the top, bottom and shelf)", 12, 0.10),
    ("#6 × 1″ flat-head wood screws (back to the case: 30; case cleat to the back: 5)", 35, 0.08),
    ("#6 × ½″ pan-head wood screws (forks and label holders to the back)", 72, 0.04),
    ("Self-adhesive felt, a 12″ × 36″ roll (spool bay floor)", 1, 6.00),
    ("PETG or ASA filament, one 1 kg spool (18 forks, 18 label holders)", 1, 22.00),
    ("Glue and finish", 1, 8.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)
BOM_ACRYLIC = ("Optional later: two ⅛″ acrylic sheets, 15⁷⁄₁₆″ × 24⅝″, and eight hardwood turn-buttons on #6 × 1″ screws", 2, 14.00)


# ---- drawings ---------------------------------------------------------------------------------------
EXTRA = """<style>
  .fk{fill:#2e9e6b;stroke:#14543a;stroke-width:1.2}
  .fk2{fill:#9ad6b9;stroke:#14543a;stroke-width:1.1}
  .reel{fill:#dfe3e8;stroke:#5a6470;stroke-width:1.3}
  .frame{fill:#cfd4da;stroke:#5a6470;stroke-width:1.3}
  .knob{fill:#aab2bb;stroke:#4b5560;stroke-width:1.2}
  .spool{fill:#e3e7ec;stroke:#5a6470;stroke-width:1.1}
  .felt{fill:#c9a9a0;stroke:#8a6a60;stroke-width:1}
  .lab{fill:#f4f0e6;stroke:#6a5a4a;stroke-width:1}
  .ghost{fill:none;stroke:#8a8a8a;stroke-width:1.1;stroke-dasharray:5 3}
  .wall{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .cl1{fill:#8a5a36;stroke:#4a3320;stroke-width:1.1}
  .cl2{fill:#c9a066;stroke:#4a3320;stroke-width:1.1}
  .warn{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
</style>"""

SAMPLE_D = [3.25, 3.5, 3.0, 4.0, 3.88, 4.375]     # drawn reels: a spread of sizes, the largest last
SAMPLE_SPOOL = [True, True, True, False, True, True, False, True, True, False, True, False, True, True, False]


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def front():
    s = 14
    d = Drawing(int((OUT_W + 12) * s), int((OUT_H + 11) * s), 6 * s, 5.0 * s, s=s)
    V = lambda y: OUT_H - y          # height up from the case's outer bottom -> drawing y (down)
    d.text(d.w / 2, 24, f"Front: {CAPACITY_NOW} reels now, a third row for {CAPACITY_MAX}; spare spools below", "h")
    d.rect(0, V(OUT_H), OUT_W, V(0), "wood")
    d.rect(PLY, V(OUT_H - PLY), PLY + D_IN, V(PLY), "bg")
    d.rect(PLY, V(PLY + BAY_H + SHELF_T), PLY + D_IN, V(PLY + BAY_H), "wood")          # the fixed shelf
    for r in range(ROWS):
        t0 = arm_top(r)
        for c in range(COLS):
            x = col_x(c)
            d.rect(x - ARM_OUT, V(t0 + RIDGE), x + ARM_OUT, V(t0 - PLATE_DROP), "fk2" if r < ROWS_NOW else "ghost")
            if r < ROWS_NOW:
                dia = SAMPLE_D[(c + r * 2) % len(SAMPLE_D)]
                cy = t0 - STEM_H - dia / 2
                d.rect(x - ARM_OUT, V(t0), x - GAP / 2, V(t0 - ARM_T), "fk")
                d.rect(x + GAP / 2, V(t0), x + ARM_OUT, V(t0 - ARM_T), "fk")
                d.rect(x - 1.18, V(t0 + FOOT_T), x + 1.18, V(t0), "knob")           # the foot
                d.rect(x - 0.45, V(t0), x + 0.45, V(t0 - STEM_H), "frame")          # the stem
                circle(d, x, V(cy), dia / 2, "reel")
                circle(d, x, V(cy), dia / 2 * 0.55, "frame")
                circle(d, x, V(cy), 0.35, "knob")
            lab_top = t0 - STEM_H - REEL_D - 0.09
            d.rect(x - LABEL_W / 2, V(lab_top), x + LABEL_W / 2, V(lab_top - LABEL_H), "lab" if r < ROWS_NOW else "ghost")
    for k in range(SPOOL_SLOTS - 1):                              # dividers and a few spools, edge-on
        x = PLY + (k + 1) * SPOOL_PITCH
        d.rect(x - DIV_T / 2, V(PLY + DIV_H), x + DIV_T / 2, V(PLY), "face")
    for k in range(SPOOL_SLOTS):
        if SAMPLE_SPOOL[k % len(SAMPLE_SPOOL)]:
            xc = PLY + (k + 0.5) * SPOOL_PITCH
            d.rect(xc - SPOOL_W / 2 + 0.1, V(PLY + 4.2), xc + SPOOL_W / 2 - 0.1, V(PLY), "spool")
    d.rect(PLY, V(PLY + 0.05), PLY + D_IN, V(PLY), "felt")
    top_y, bot_y = d.y(0), d.y(OUT_H)
    d.dim_h(0, OUT_W, bot_y + 24, f"{OUT_W:.2f}″ wide: {COLS} columns at {frac(PITCH)}", bot_y + 2, below=True)
    d.dim_v(0, OUT_H, d.x(0) - 24, f"{OUT_H:.2f}″ tall", d.x(0) - 2, left=True)
    d.dim_h(col_x(0), col_x(1), top_y - 20, f"pitch {frac(PITCH)}", top_y - 2)
    d.dim_v(V(row_top(0)), V(row_top(1)), d.x(OUT_W) + 24, f"row pitch {frac(ROW_PITCH)}", d.x(OUT_W) + 2, left=False)
    d.dim_v(V(PLY + BAY_H), V(PLY), d.x(OUT_W) + 24, f"spool bay {frac(BAY_H)}", d.x(OUT_W) + 2, left=False)
    d.text(d.x(OUT_W / 2), d.y(V(row_top(2) - 3.0)), "row 3: built empty; add forks when you need them", "n")
    d.text(d.x(OUT_W / 2), d.y(V(PLY + 4.55)), f"{SPOOL_SLOTS} spool slots at {frac(SPOOL_PITCH)}. Reels are drawn at assorted sizes.", "n")
    d.save(os.path.join(OUT, "reel-gallery-front.svg"), "Front of the fly reel gallery", EXTRA)


def arm_poly(z0, t0):
    """The arm in side view, y UP: the pocket between a rear step and the lip."""
    y0, ridge = t0 - ARM_T, t0 + RIDGE
    return [(z0 + PLATE_T, y0), (z0 + ARM_ENDS, y0), (z0 + ARM_ENDS, ridge), (z0 + POCKET_Z1, ridge), (z0 + POCKET_Z1, t0),
            (z0 + POCKET_Z0, t0), (z0 + POCKET_Z0, ridge), (z0 + PLATE_T, ridge)]


def section():
    s = 12
    zoff = CLEAT_T + BACK_T
    d = Drawing(int((OFF_WALL + 9.5) * s + 4.6 * 56 + 150), int((OUT_H + 11) * s), 4.0 * s, 5.8 * s, s=s)
    V = lambda y: OUT_H - y
    d.text(d.w / 2, 24, "Side section (wall at the left) and the fork's pocket enlarged", "h")
    d.rect(-1.0, V(OUT_H + 1), 0, V(-1), "wall")
    d.rect(CLEAT_T, V(OUT_H), zoff, V(0), "wood")                          # back panel
    d.rect(zoff, V(OUT_H), zoff + INNER_D, V(OUT_H - PLY), "wood")        # top
    d.rect(zoff, V(PLY), zoff + INNER_D, V(0), "wood")                    # bottom
    d.rect(zoff, V(PLY + BAY_H + SHELF_T), zoff + INNER_D, V(PLY + BAY_H), "wood")
    yt = CASE_CLEAT_DROP + CLEAT_T                                         # y (down) where the nested slope starts at the wall
    d.poly([(0, yt), (CLEAT_T, yt + CLEAT_T), (CLEAT_T, yt + CLEAT_W), (0, yt + CLEAT_W)], "cl1")    # wall cleat
    d.poly([(0, yt), (CLEAT_T, yt + CLEAT_T), (CLEAT_T, yt - CLEAT_W + CLEAT_T), (0, yt - CLEAT_W + CLEAT_T)], "cl2")  # case cleat
    d.rect(0, V(1.75), CLEAT_T, V(0), "cl2")                               # bottom spacer
    for r in range(ROWS):
        t0 = arm_top(r)
        d.poly([(z, V(y)) for z, y in arm_poly(zoff, t0)], "fk" if r < ROWS_NOW else "ghost")
        d.rect(zoff, V(t0 + RIDGE), zoff + PLATE_T, V(t0 - PLATE_DROP), "fk" if r < ROWS_NOW else "ghost")
        if r < ROWS_NOW:
            zf = zoff + Z_FOOT
            d.rect(zf - FOOT_W_MAX / 2, V(t0 + FOOT_T), zf + FOOT_W_MAX / 2, V(t0), "knob")
            d.rect(zf - 0.2, V(t0), zf + 0.2, V(t0 - STEM_H), "frame")
            cy = t0 - STEM_H - REEL_D / 2
            d.rect(zf - REEL_F / 2, V(cy + REEL_D / 2), zf + REEL_F / 2, V(cy - REEL_D / 2), "reel")
            d.rect(zf - REEL_F / 2 - KNOB_BACK, V(cy + KNOB_R * 0.55), zf - REEL_F / 2, V(cy - KNOB_R * 0.55), "knob")
            d.rect(zf + REEL_F / 2, V(cy + 0.3), zf + REEL_F / 2 + HANDLE_FRONT, V(cy - 0.3), "knob")
            lt = t0 - STEM_H - REEL_D - 0.09
            d.rect(zoff, V(lt), zoff + LABEL_PLATE_T, V(lt - LABEL_H), "lab")
    bot_y, top_y = d.y(V(0)), d.y(V(OUT_H))
    d.dim_h(0, OFF_WALL, bot_y + 24, f"{OFF_WALL:.2f}″ off the wall", bot_y + 2, below=True)
    d.dim_h(zoff, zoff + INNER_D, top_y - 22, f"clear depth {frac(INNER_D)}", top_y - 2)
    d.dim_v(V(row_top(0)), V(row_top(1)), d.x(OFF_WALL) + 28, f"row pitch {frac(ROW_PITCH)}", d.x(OFF_WALL) + 2, left=False)
    d.text(d.x(0.0), bot_y + 48, "wall cleat dark, case cleat light; the pair sets the case 3/4″ off the wall", "n", "start")
    # the pocket enlarged to the right of the case: y measured DOWN from the arm's top
    s2 = 56
    ox, oy = (OFF_WALL + 9.5) * s, 9.0 * s
    e = Drawing(d.w, d.h, ox, oy, s=s2)
    e.p = d.p
    e.rect(Z_FOOT - 0.2, 0, Z_FOOT + 0.2, STEM_H, "frame")                 # the stem, between the arms
    e.poly([(PLATE_T, ARM_T), (ARM_ENDS, ARM_T), (ARM_ENDS, -RIDGE), (POCKET_Z1, -RIDGE), (POCKET_Z1, 0),
            (POCKET_Z0, 0), (POCKET_Z0, -RIDGE), (PLATE_T, -RIDGE)], "fk")
    e.rect(0, -RIDGE, PLATE_T, PLATE_DROP, "fk")
    e.rect(Z_FOOT - FOOT_W_MAX / 2, -FOOT_T, Z_FOOT + FOOT_W_MAX / 2, 0, "knob")
    e.rect(Z_FOOT - REEL_F / 2, STEM_H, Z_FOOT + REEL_F / 2, STEM_H + 1.0, "reel")
    e.dim_h(POCKET_Z0, POCKET_Z1, e.y(STEM_H + 1.0) + 22, f"pocket {frac(POCKET_L)}", e.y(STEM_H + 1.0) + 2, below=True)
    e.dim_h(0, PLATE_T, e.y(PLATE_DROP) + 22, f"plate {frac(PLATE_T)}", e.y(PLATE_DROP) + 2, below=True)
    e.dim_v(0, ARM_T, e.x(ARM_ENDS) + 28, f"arm {frac(ARM_T)}", e.x(ARM_ENDS) + 2, left=False)
    e.dim_v(-RIDGE, 0, e.x(ARM_ENDS) + 66, f"lip {frac(RIDGE)}", e.x(ARM_ENDS) + 2, left=False)
    e.text(e.x(0), e.y(-RIDGE) - 56, "Enlarged: the foot (0.15″) rests in the pocket, the stem hangs between the arms.", "n", "start")
    e.text(e.x(0), e.y(-RIDGE) - 40, "To remove a reel, lift the foot ¼″ over the lip and pull it forward.", "n", "start")
    d.save(os.path.join(OUT, "reel-gallery-section.svg"), "Section through the fly reel gallery", EXTRA)


def fork_sheet():
    s = 60
    w = int((2 * ARM_OUT + ARM_ENDS + 5.2) * s) + 40
    h = int(8.3 * s)
    d = Drawing(w, h, (ARM_OUT + 0.9) * s, 1.6 * s, s=s)       # y here is measured DOWN from the arm's top
    d.text(d.w / 2, 24, "The printed fork (one STL, print 18): front, side and top views, to scale", "h")
    # front view
    d.rect(-ARM_OUT, -RIDGE, ARM_OUT, PLATE_DROP, "fk2")
    d.rect(-ARM_OUT, 0, -GAP / 2, ARM_T, "fk")
    d.rect(GAP / 2, 0, ARM_OUT, ARM_T, "fk")
    for sx in (-SCREW_X, SCREW_X):
        circle(d, sx, SCREW_DROP, CBORE_D / 2, "bg")
        circle(d, sx, SCREW_DROP, SHANK_CLR / 2, "pull")
    d.dim_h(-ARM_OUT, ARM_OUT, d.y(PLATE_DROP) + 24, f"{2 * ARM_OUT:g}″ across", d.y(PLATE_DROP) + 2, below=True)
    d.dim_h(-GAP / 2, GAP / 2, d.y(-RIDGE) - 24, f"gap {frac(GAP)}", d.y(-RIDGE) - 2)
    d.dim_v(-RIDGE, PLATE_DROP, d.x(-ARM_OUT) - 26, f"{RIDGE + PLATE_DROP:.4g}″ tall", d.x(-ARM_OUT) - 2, left=True)
    d.text(d.x(-ARM_OUT), d.y(PLATE_DROP) + 62, "front: plate, two arms, two #6 counterbores", "n", "start")
    # side view, to the right
    zs = ARM_OUT + 1.7
    d.poly([(zs + PLATE_T, ARM_T), (zs + ARM_ENDS, ARM_T), (zs + ARM_ENDS, -RIDGE), (zs + POCKET_Z1, -RIDGE), (zs + POCKET_Z1, 0),
            (zs + POCKET_Z0, 0), (zs + POCKET_Z0, -RIDGE), (zs + PLATE_T, -RIDGE)], "fk")
    d.rect(zs, -RIDGE, zs + PLATE_T, PLATE_DROP, "fk")
    d.dim_h(zs, zs + ARM_ENDS, d.y(PLATE_DROP) + 24, f"{ARM_ENDS:.2f}″ deep", d.y(PLATE_DROP) + 2, below=True)
    d.dim_h(zs + POCKET_Z0, zs + POCKET_Z1, d.y(-RIDGE) - 24, f"pocket {frac(POCKET_L)}", d.y(-RIDGE) - 2)
    d.text(d.x(zs), d.y(PLATE_DROP) + 62, "side: the plate, a rear step, the pocket, the lip", "n", "start")
    # top view, under the front view
    ty = PLATE_DROP + 2.4
    d.rect(-ARM_OUT, ty, ARM_OUT, ty + PLATE_T, "fk")
    d.rect(-ARM_OUT, ty + PLATE_T, -GAP / 2, ty + ARM_ENDS, "fk")
    d.rect(GAP / 2, ty + PLATE_T, ARM_OUT, ty + ARM_ENDS, "fk")
    d.rect(-FOOT_MIN / 2, ty + Z_FOOT - FOOT_W_MAX / 2, FOOT_MIN / 2, ty + Z_FOOT + FOOT_W_MAX / 2, "ghost")
    d.text(d.x(-ARM_OUT), d.y(ty + ARM_ENDS) + 24, f"top: a foot (dashed: the shortest, {FOOT_MIN}″) rests on both arms", "n", "start")
    d.save(os.path.join(OUT, "reel-gallery-fork.svg"), "The printed fork for the fly reel gallery", EXTRA)


def report():
    print(f"Case {OUT_W:.2f} wide x {OUT_H:.2f} tall x {OFF_WALL:.2f} off the wall; inner {D_IN:g} x {H_IN:.2f} x {INNER_D:g}; "
          f"{COLS} columns at {PITCH:g}, {ROWS} rows at {ROW_PITCH:g} -> {CAPACITY_NOW} now, {CAPACITY_MAX} max; {SPOOL_SLOTS} spool slots")
    print(f"Row = lift zone {LIFT_ZONE:.2f} + stem {STEM_H} + reel {REEL_D} + label zone {LABEL_ZONE:.3f} = {ROW_PITCH}")
    print(f"Fork: arms {ARM_W} x {ARM_T}, gap {GAP}, plate {PLATE_T} x {2 * ARM_OUT:g} x {PLATE_DROP + RIDGE:.4g}, "
          f"pocket z {POCKET_Z0:.2f}..{POCKET_Z1:.2f}, lip to {ARM_ENDS:.2f}; foot overlap each arm {(FOOT_MIN - GAP) / 2:.3f} (shortest)")
    print(f"Reel at the foot: frame z {frame_back:.2f}..{Z_FOOT + REEL_F / 2:.2f}, knob back {knob_back:.2f}, handle front {handle_front:.2f}; "
          f"inner depth {INNER_D}")
    print(f"Row top heights (up from the case bottom, outer): " + ", ".join(f"{row_top(r):.2f}" for r in range(ROWS)) + f"; shelf top {bay_top() + SHELF_T:.2f}")
    print(f"Arm tops: " + ", ".join(f"{arm_top(r):.2f}" for r in range(ROWS)) + f"; reel bottoms (rows 1,2): {reel_bottom(0):.2f}, {reel_bottom(1):.2f}")
    print(f"Label holder: {LABEL_W} x {LABEL_H} x {LABEL_PLATE_T}; top {label_top:.2f} (row 1); gap to fork below {label_bot - (arm_top(1) + RIDGE):.2f}")
    print(f"Fork screw: #6 x 1/2 pan head, {plate_left:.3f} of plate left under the head, {engaged:.2f} in the back ({BACK_T}), "
          f"{BACK_T - engaged:.2f} short of the rear face")
    print(f"Weights (est.): case {CASE_LB:.1f}, cleats {CLEAT_LB:.1f}, forks {FORKS_LB:.1f}, reels {REELS_LB:.1f}, spools {SPOOLS_LB:.1f}, "
          f"dividers {DIVIDERS_LB:.1f}, acrylic {ACRYLIC_LB:.1f} = {TOTAL_LB:.1f} lb; {PER_SCREW_LB:.1f} lb per wall screw ({WALL_SCREWS}); "
          f"pull at the two top screws {PULL_LB / 2:.1f} lb each")
    print(f"Acrylic add-on: two sheets {W_PANEL:.2f} x {H_PANEL:.2f} x {ACRYLIC_T}")
    print("Cut list:")
    for c in CUTS:
        print("  ", c)
    print("Bill of materials:")
    for item, q, c in BOM:
        print(f"   {q:>3} x ${c:5.2f}  = ${q * c:6.2f}  {item}")
    print(f"   total ${BOM_TOTAL:.2f}   (+ ${BOM_ACRYLIC[1] * BOM_ACRYLIC[2]:.2f} for the acrylic)")


def main():
    os.makedirs(OUT, exist_ok=True)
    front()
    section()
    fork_sheet()
    report()


if __name__ == "__main__":
    main()
