#!/usr/bin/env python3
"""SVG drawings for the rolling drawer pedestal that goes under the mid-century desk.

Usage: python3 tools/woodworking/mcm_desk_pedestal_drawings.py
Writes public/static/woodworking/mcm-desk-pedestal-{front,side,plan}.svg and prints
the numbers, the cut list and the tip checks. Geometry is in inches (Domino sizes in
mm); edit the constants and re-run. The page tables are written by hand.

It imports mcm_desk_drawings.py for the desk's knee height, knee width, cable tray
and leg positions, and refuses a pedestal that does not roll under the front apron,
reaches the tray, or leaves too little knee width. Change the desk's height and
re-run this script too.

A plywood case on four casters with three drawers on full-extension slides: two
shallow ones over a file drawer. A fifth caster under the file drawer's front
keeps the pedestal from tipping when that drawer is open.

Coordinates: x across the pedestal's width, y from its front face to its back,
z up from the floor.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
import mcm_desk_drawings as desk

frac = desk.frac
MM = 1 / 25.4

# ---- chosen design values ------------------------------------------------------------
W = 16.0                         # case width (chosen)
DEPTH = 16.0                     # case depth, front face to back (chosen)
CASTER_H = 2.0                   # floor to the mounting plate of a low 1 1/2 in twin-wheel caster (est.)
CASTER_PLATE = 1.5               # caster plate, square (est.)
CASTER_IN = 0.25                 # plate's edge in from the case's edge (chosen)
CASTER_TRAIL = 0.75              # swivel offset: the wheel's contact trails the stem by this much (est.)
CLEAR_UNDER = 0.5                # least gap between the pedestal's top and the desk's front apron (chosen)
PLY = 0.75                       # case plywood (nominal; real sheets run 1/32 under)
EDGE = 0.25                      # solid cherry edging, included in the sizes below (chosen)
BACK_T = 0.25                    # plywood back, in a rabbet (chosen)
BACK_RAB = 0.375                 # rabbet depth for the back (chosen)
REVEAL = 1 / 8                   # gap round each inset drawer front (chosen)
FRONT_T = 0.75                   # solid cherry drawer fronts (chosen)
N_SHALLOW = 2
FILE_FRONT_H = 10.75             # file drawer front (chosen); the shallow fronts share what is left
SLIDE_L = 14.0                   # full-extension ball-bearing slide length (est.: sold in 2 in steps)
SLIDE_GAP = 0.5                  # side clearance each slide needs (est.: the usual figure, check the maker's sheet)
BOX_T = 0.5                      # drawer box stock: Baltic birch plywood (chosen)
BOX_BOT = 0.25                   # box bottom, in a groove 1/4 in up (chosen)
SHALLOW_BOX_H = 4.0              # shallow drawer box height (chosen)
FILE_BOX_H = 9.75                # file drawer box height (chosen)
BOX_UP = 0.375                   # a box's lower edge above its front's lower edge (chosen)
SCOOP = (4.0, 0.625)             # finger scoop in the top edge of each front: length, depth (chosen)
RAIL = (0.125, 0.75, 0.25)       # hanging-file rails: aluminium bar thickness, height, how far it stands above the box (chosen)
FILE_HOOK = 12.75                # letter hanging folder, over the hooks (est.)
FILE_BODY = 9.375                # folder body below the rails (est.)
FILE_TAB = 0.5                   # tabs above the rails (est.)
NOTCH = (5.0, 4.0)               # cut-out in the case bottom's front edge for the fifth caster: width, depth (chosen)
FIFTH_BACK = 2.25                # fifth caster's stem behind the file drawer's front face (chosen)
FIFTH_LIFT = 0.125               # fifth caster rides this far off the floor until the pedestal starts to tip (chosen)
DOM = (5, 30)                    # case Dominos, mm (maker's nominal size)
DOM_FACE, DOM_END = 12, 20       # plunge into the top/bottom face and into the side's end, mm (chosen)
DOM_N = 4                        # per joint (chosen)
GAP_LEG = 1.0                    # pedestal's side off the desk leg when parked (chosen)
FRONT_BACK = 0.25                # pedestal's front behind the desk legs' front faces when parked (chosen)
# loads and weights (all est.)
PLY_DENSITY = 34.0               # lb per cubic foot, hardwood plywood
SLIDE_WT, CASTER_WT = 1.5, 0.25  # lb per pair of slides, per caster
LOAD_SHALLOW, LOAD_FILE = 15.0, 30.0   # what a shallow drawer and the file drawer hold, lb
C_TAN, MC_SWING = desk.C_TAN, desk.MC_SWING

# ---- derived ---------------------------------------------------------------------------
CASE_H = desk.KNEE_H - CLEAR_UNDER - CASTER_H            # as tall as the desk allows...
CASE_H = int(CASE_H * 2) / 2                             # ...rounded down to a half inch
H = CASE_H + CASTER_H
CLEAR = desk.KNEE_H - H                                  # under the desk's front apron
SIDE_H = CASE_H - 2 * PLY                                # sides stand between the top and the bottom
IN_W = W - 2 * PLY                                       # inside width
OPEN_H = SIDE_H                                          # the one front opening
SHALLOW_FRONT_H = (OPEN_H - (N_SHALLOW + 2) * REVEAL - FILE_FRONT_H) / N_SHALLOW
FRONT_W = IN_W - 2 * REVEAL
BOX_W = IN_W - 2 * SLIDE_GAP
BOX_L = SLIDE_L
BOX_IN_W = BOX_W - 2 * BOX_T
BOX_IN_L = BOX_L - 2 * BOX_T
IN_D = DEPTH - BACK_T                                    # front face to the back panel
BEHIND = IN_D - FRONT_T - BOX_L                          # space behind a closed drawer box
SHALLOW_IN_H = SHALLOW_BOX_H - 2 * BOX_BOT
FILE_IN_H = FILE_BOX_H - 2 * BOX_BOT
RAIL_SPAN = BOX_IN_W                                     # outside to outside of the two rails
FILE_HANG = FILE_BOX_H + RAIL[2] - 2 * BOX_BOT           # rail top down to the box bottom's upper face
# heights of the fronts' lower edges above the floor, bottom drawer first
Z0 = CASTER_H + PLY
FRONTS = []                                              # (name, z of lower edge, front height, box height, load)
z = Z0 + REVEAL
FRONTS.append(("file", z, FILE_FRONT_H, FILE_BOX_H, LOAD_FILE)); z += FILE_FRONT_H + REVEAL
for i in range(N_SHALLOW):
    FRONTS.append((f"shallow {N_SHALLOW - i}", z, SHALLOW_FRONT_H, SHALLOW_BOX_H, LOAD_SHALLOW)); z += SHALLOW_FRONT_H + REVEAL
TAB_CLEAR = (FRONTS[1][1] + BOX_UP) - (FRONTS[0][1] + BOX_UP + FILE_BOX_H + RAIL[2] + FILE_TAB)
FIFTH_BLOCK = (FRONTS[0][1] + BOX_UP) - (CASTER_H + FIFTH_LIFT)   # block between the file box and its caster
MOVE_FILE = FILE_FRONT_H * C_TAN * MC_SWING              # the file front's seasonal movement in height
# where it parks under the desk (desk coordinates: x from the desk's centre, y from its front edge)
PARK_X1 = desk.D.LONG_SH / 2 - GAP_LEG                   # right side
PARK_X0 = PARK_X1 - W
PARK_Y0 = desk.Y_FL + FRONT_BACK                         # pedestal's front
PARK_Y1 = PARK_Y0 + DEPTH
KNEE_LEFT = desk.D.LONG_SH - W - GAP_LEG                 # knee width left beside it
TRAY_GAP = desk.TRAY_FRONT - PARK_Y1                     # back of the pedestal to the cable tray's lip


def vol(t, w, l, n=1):
    return n * t * w * l


# ---- weights and tipping (est.) -----------------------------------------------------------
W_CASE = (vol(PLY, W, DEPTH, 2) + vol(PLY, DEPTH, SIDE_H, 2) + vol(BACK_T, W - 2 * (PLY - BACK_RAB), CASE_H - 2 * (PLY - BACK_RAB))) / 1728 * PLY_DENSITY


def drawer_wt(front_h, box_h):
    box = vol(BOX_T, box_h, BOX_L, 2) + vol(BOX_T, box_h, BOX_IN_W, 2) + vol(BOX_BOT, BOX_IN_W + 0.5, BOX_IN_L + 0.5)
    return box / 1728 * PLY_DENSITY + vol(FRONT_T, FRONT_W, front_h) / 1728 * desk.DENSITY + SLIDE_WT / 2


W_DRAWERS = {name: drawer_wt(fh, bh) for name, _, fh, bh, _ in FRONTS}
W_EMPTY = W_CASE + sum(W_DRAWERS.values()) + 5 * CASTER_WT + 3 * SLIDE_WT / 2
CASTER_Y = CASTER_IN + CASTER_PLATE / 2                  # front casters' stems behind the front face
PIVOT = CASTER_Y + CASTER_TRAIL                          # worst case: both front wheels trailing backward
OPEN_CG = -(SLIDE_L - (FRONT_T + BOX_L) / 2)             # centre of a fully open drawer, ahead of the front face (negative y)


def tip_ratio(name, load, others=0.0):
    """Restoring moment over overturning moment about the front casters with one drawer fully open.
    `others` is what the closed drawers hold."""
    wd = W_DRAWERS[name] + load
    over = wd * (PIVOT - OPEN_CG)
    rest = (W_EMPTY - W_DRAWERS[name] + others) * (DEPTH / 2 - PIVOT)
    return rest / over


TIP_SHALLOW_EMPTY = tip_ratio("shallow 1", LOAD_SHALLOW)                    # everything else empty
TIP_SHALLOW_FULL = tip_ratio("shallow 1", LOAD_SHALLOW, LOAD_FILE + LOAD_SHALLOW)
TIP_FILE_NO_FIFTH = tip_ratio("file", LOAD_FILE)                            # what the fifth caster is for
FILE_MAX_NO_FIFTH = (W_EMPTY - W_DRAWERS["file"]) * (DEPTH / 2 - PIVOT) / (PIVOT - OPEN_CG) - W_DRAWERS["file"]
FIFTH_Y = -(SLIDE_L - FIFTH_BACK)                        # fifth caster's stem with the file drawer open

# ---- cut list ----------------------------------------------------------------------------
PLY_PARTS = [                                            # 3/4 cherry plywood; sizes include the 1/4 edging where noted
    ("top", 1, PLY, W, DEPTH, "edged on all four edges"),
    ("bottom", 1, PLY, W, DEPTH, "edged on the front; notch for the fifth caster"),
    ("sides", 2, PLY, DEPTH, SIDE_H, "edged on the front; rabbeted for the back"),
]
BACK = ("back", 1, BACK_T, W - 2 * (PLY - BACK_RAB), CASE_H - 2 * (PLY - BACK_RAB), "1/4 cherry plywood")
SOLID = [("file drawer front", 1, FRONT_T, FILE_FRONT_H, FRONT_W),
         ("shallow drawer fronts", N_SHALLOW, FRONT_T, SHALLOW_FRONT_H, FRONT_W),
         ("edging", 1, EDGE, PLY + 0.0625, 2 * (W + DEPTH) + W + 2 * SIDE_H + 6),
         ("fifth-caster block", 1, FIFTH_BLOCK, 2.5, 2.5)]
BOX_PARTS = [("file box sides", 2, BOX_T, FILE_BOX_H, BOX_L), ("file box front, back", 2, BOX_T, FILE_BOX_H, BOX_IN_W + 0.5),
             ("shallow box sides", 2 * N_SHALLOW, BOX_T, SHALLOW_BOX_H, BOX_L),
             ("shallow box fronts, backs", 2 * N_SHALLOW, BOX_T, SHALLOW_BOX_H, BOX_IN_W + 0.5)]
BOX_BOTS = ("box bottoms", 1 + N_SHALLOW, BOX_BOT, BOX_IN_W + 0.5, BOX_IN_L + 0.5)
SOLID_BF = sum(n * 1.0 * (w + 0.25) * (l + 1) / 144 for _, n, t, w, l in SOLID[:2]) + 1.0 * 3 * 40 / 144
PLY34_SQFT = sum(n * w * l for _, n, t, w, l, _ in PLY_PARTS) / 144
BOX_SQFT = sum(n * w * l for _, n, t, w, l in BOX_PARTS) / 144
BOT_SQFT = (BOX_BOTS[1] * BOX_BOTS[3] * BOX_BOTS[4] + BACK[3] * BACK[4]) / 144

# ---- checks --------------------------------------------------------------------------------
assert CLEAR >= CLEAR_UNDER, f"pedestal does not roll under the desk's front apron: {CLEAR:.3f} clear"
assert TRAY_GAP >= 0.25, f"pedestal reaches the desk's cable tray: {TRAY_GAP:.3f}"
assert H > desk.TRAY_LOW, "the tray check above is not needed any more: remove it and deepen the pedestal"
assert KNEE_LEFT >= desk.KNEE_MIN_W, f"knee width left beside the pedestal: {KNEE_LEFT:.2f}"
assert PARK_X1 <= desk.D.LONG_SH / 2 - 0.5 and PARK_Y0 >= desk.Y_FL
assert SHALLOW_FRONT_H >= SHALLOW_BOX_H + BOX_UP + 0.25, "shallow box taller than its front allows"
assert FILE_FRONT_H >= FILE_BOX_H + BOX_UP + 0.25
assert BEHIND >= 0.125, f"drawer box and front too long for the case: {BEHIND:.3f}"
assert BOX_L <= SLIDE_L
assert RAIL_SPAN - 2 * RAIL[0] <= FILE_HOOK - 0.25 <= RAIL_SPAN + 0.5, "file rails do not suit a letter folder's hooks"
assert FILE_HANG >= FILE_BODY + 0.125, f"hanging folders touch the file drawer's bottom: {FILE_HANG:.3f}"
assert TAB_CLEAR >= 0.125, f"folder tabs foul the drawer above: {TAB_CLEAR:.3f}"
assert REVEAL >= MOVE_FILE / 2 + 1 / 32, f"reveal too small for the file front's movement ({MOVE_FILE:.3f})"
assert DOM_FACE * MM <= PLY - 0.25, "case Domino nearly through the top or bottom"
assert DOM_FACE + DOM_END >= DOM[1]
assert (PLY - DOM[0] * MM) / 2 >= 0.25, "Domino wall in the side's edge too thin"
assert (W - NOTCH[0]) / 2 >= CASTER_IN + CASTER_PLATE + 0.5, "front casters have no room beside the notch"
assert NOTCH[1] >= FIFTH_BACK + CASTER_PLATE / 2 + CASTER_TRAIL + 0.25, "fifth caster does not nest in the notch"
assert 0.5 <= FIFTH_BLOCK <= 2.0, f"fifth-caster block {FIFTH_BLOCK:.3f}"
assert TIP_SHALLOW_EMPTY >= 1.0, f"an open, loaded top drawer tips the empty pedestal ({TIP_SHALLOW_EMPTY:.2f})"
assert TIP_FILE_NO_FIFTH < 1.0, "the file drawer no longer needs the fifth caster: say so on the page"
assert FIFTH_Y < OPEN_CG - 1.0, "fifth caster is not ahead of the open file drawer's centre"

EXTRA = desk.EXTRA + """
<style>
  .ply{fill:#e8cfa6;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .box{fill:#f1e6cc;stroke:#6b5b4b;stroke-width:1}
  .wheel{fill:#55595f;stroke:#22252a;stroke-width:1}
  .desk{fill:#ecd2ac;fill-opacity:.35;stroke:#7a6a5a;stroke-width:1;stroke-dasharray:6 3}
</style>
"""
OUT = desk.OUT
R = desk.R


def caster(d, x, z=0.0, h=CASTER_H):
    """Caster seen from the side or front: plate at the top, wheel on the floor. z = the floor's drawing y."""
    R(d, x - CASTER_PLATE / 2, z - h, x + CASTER_PLATE / 2, z - h + 0.12, "steel")
    d.add(f'<circle class="wheel" cx="{d.x(x):.1f}" cy="{d.y(z - 0.75):.1f}" r="{0.75 * d.s:.1f}"/>')
    R(d, x - 0.12, z - h + 0.12, x + 0.12, z - 0.9, "steel")


def scoop_front(d, x0, x1, ztop, zbot, cls="orgin"):
    """Drawer front between x0 and x1 with the finger scoop in its top edge (drawing y: ztop above zbot)."""
    cx, (sl, sd) = (x0 + x1) / 2, SCOOP
    pts = [(x0, ztop), (cx - sl / 2, ztop)]
    for i in range(1, 12):                                   # a shallow arc
        t = i / 12
        pts.append((cx - sl / 2 + sl * t, ztop + sd * 4 * t * (1 - t)))
    pts += [(cx + sl / 2, ztop), (x1, ztop), (x1, zbot), (x0, zbot)]
    d.poly(pts, cls)


def front(out):
    s = 22
    d = Drawing(820, 760, 250, 690, s=s)
    d.text(20, 26, f"Front elevation — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Dashed above: the desk's front apron. Inset solid cherry fronts in a cherry plywood case; the scoops are the pulls.", "n", "start")
    d.line(-5, 0, W + 9, 0, "floor")
    R(d, 0, -H, W, -CASTER_H, "ply")
    R(d, PLY, -H + PLY, W - PLY, -CASTER_H - PLY, "void")
    for name, z, fh, bh, load in FRONTS:
        scoop_front(d, PLY + REVEAL, W - PLY - REVEAL, -(z + fh), -z)
    for x in (CASTER_IN + CASTER_PLATE / 2, W - CASTER_IN - CASTER_PLATE / 2):
        caster(d, x)
    caster(d, W / 2, -FIFTH_LIFT, CASTER_H)                  # fifth caster, in the notch, just off the floor
    R(d, -4, -desk.KNEE_H - desk.FA_H, W + 6, -desk.KNEE_H, "desk")
    d.text(d.x(W + 6) - 4, d.y(-desk.KNEE_H - desk.FA_H / 2) + 4, "desk front apron", "n", "end")
    d.dim_h(0, W, d.y(-desk.KNEE_H - desk.FA_H) - 12, f"{frac(W)}", pyo=d.y(-H))
    d.dim_v(-H, 0, d.x(0) - 26, f"{frac(H)} overall", pxo=d.x(0))
    d.dim_v(-H, -CASTER_H, d.x(0) - 58, f"{frac(CASE_H)} case", pxo=d.x(0))
    d.dim_v_text(-desk.KNEE_H, -H, d.x(W) + 14, f"{frac(CLEAR)} under the apron", pxo=d.x(W))
    for name, z, fh, bh, load in FRONTS:
        d.dim_v_text(-(z + fh), -z, d.x(W) + 14, f"{frac(fh)} front", pxo=d.x(W - PLY))
    d.dim_v_text(-CASTER_H, 0, d.x(W) + 14, f"{frac(CASTER_H)} casters (est.)", pxo=d.x(W))
    d.dim_h(PLY + REVEAL, W - PLY - REVEAL, d.y(0) + 26, f"{frac(FRONT_W)} fronts, {frac(REVEAL)} reveals", pyo=d.y(-CASTER_H), below=True)
    d.leader(d.x(W / 2), d.y(-FIFTH_LIFT - 0.7), d.x(W / 2) - 20, d.y(0) + 60, "fifth caster, under the file drawer", "middle")
    d.save(out, "Front elevation of the rolling pedestal: three inset drawer fronts with scooped finger pulls in a plywood case on casters, under the desk's front apron", EXTRA)


def side(out):
    s = 22
    d = Drawing(1000, 840, 400, 770, s=s)          # x = y from the pedestal's front face
    d.text(20, 26, f"Side section — 1 in = {s} px", "h", "start")
    d.text(20, 44, "Front at the left. The file drawer is drawn fully open on its slides, with the fifth caster under its front. Dashed: the desk.", "n", "start")
    d.line(-16, 0, DEPTH + 8, 0, "floor")
    # the desk: top, front apron, tray
    yo = -PARK_Y0                                   # desk's front edge in pedestal coordinates
    R(d, yo, -desk.H, yo + desk.TOP_W, -desk.H + desk.TOP_T, "desk")
    R(d, yo + desk.Y_FL + desk.SETBACK, -desk.KNEE_H - desk.FA_H, yo + desk.FA_IN, -desk.KNEE_H, "desk")
    R(d, yo + desk.TRAY_FRONT, -desk.BA_BOTTOM - desk.TRAY_LIP, yo + desk.BA_IN + desk.BA_T, -desk.TRAY_LOW, "desk")
    d.text(d.x(yo + desk.TRAY_FRONT) + 4, d.y(-desk.TRAY_LOW) + 14, "desk's cable tray", "n", "start")
    # case
    R(d, 0, -H, DEPTH, -H + PLY, "ply")
    R(d, 0, -CASTER_H - PLY, DEPTH, -CASTER_H, "ply")
    R(d, NOTCH[1], -CASTER_H - PLY, DEPTH, -CASTER_H, "ply")
    R(d, 0, -CASTER_H - PLY, NOTCH[1], -CASTER_H, "hid")
    R(d, DEPTH - BACK_T, -H + PLY - BACK_RAB, DEPTH, -CASTER_H - PLY + BACK_RAB, "face")
    for y in (CASTER_Y, DEPTH - CASTER_Y):
        caster(d, y)
    # closed shallow drawers
    for name, z, fh, bh, load in FRONTS[1:]:
        R(d, 0, -(z + fh), FRONT_T, -z, "orgin")
        R(d, FRONT_T, -(z + BOX_UP + bh), FRONT_T + BOX_L, -(z + BOX_UP), "box")
        R(d, FRONT_T + BOX_T, -(z + BOX_UP + 2 * BOX_BOT), FRONT_T + BOX_L - BOX_T, -(z + BOX_UP + BOX_BOT), "face")
    # the file drawer, open
    name, z, fh, bh, load = FRONTS[0]
    o = -SLIDE_L
    R(d, o, -(z + fh), o + FRONT_T, -z, "orgin")
    R(d, o + FRONT_T, -(z + BOX_UP + bh), o + FRONT_T + BOX_L, -(z + BOX_UP), "box")
    R(d, o + FRONT_T + BOX_T, -(z + BOX_UP + 2 * BOX_BOT), o + FRONT_T + BOX_L - BOX_T, -(z + BOX_UP + BOX_BOT), "face")
    R(d, o + FRONT_T + BOX_T, -(z + BOX_UP + bh + RAIL[2]), o + FRONT_T + BOX_L - BOX_T, -(z + BOX_UP + bh + RAIL[2]) + RAIL[1], "steel")
    for i in range(5):                               # a few folders
        fx = o + FRONT_T + BOX_T + 1.2 + i * 2.4
        R(d, fx, -(z + BOX_UP + bh + RAIL[2]) , fx + 0.15, -(z + BOX_UP + bh + RAIL[2]) + FILE_BODY, "kit")
    fy = o + FIFTH_BACK
    R(d, fy - 1.25, -(z + BOX_UP), fy + 1.25, -(z + BOX_UP) + FIFTH_BLOCK, "orgin")
    caster(d, fy, -FIFTH_LIFT, CASTER_H)
    R(d, o + FRONT_T + BOX_L - 1.0, -(z + BOX_UP + bh / 2) - 0.9, DEPTH - BACK_T - BEHIND, -(z + BOX_UP + bh / 2) + 0.9, "hid")   # slide
    d.text(d.x(DEPTH / 2), d.y(-(z + BOX_UP + bh / 2)) + 4, "slide, fully out", "n")
    d.dim_h(0, DEPTH, d.y(-desk.H) - 22, f"{frac(DEPTH)} case", pyo=d.y(-H))
    d.dim_h(o, 0, d.y(-desk.H) - 22, f"{frac(SLIDE_L)} travel")
    d.dim_v(-H, 0, d.x(DEPTH) + 44, f"{frac(H)}", pxo=d.x(DEPTH), left=False)
    d.dim_h_small(DEPTH, yo + desk.TRAY_FRONT, d.y(-desk.TRAY_LOW) + 36, f"{frac(TRAY_GAP)} to the tray", pyo=d.y(-desk.TRAY_LOW))
    d.leader(d.x(fy), d.y(-FIFTH_LIFT - 0.4), d.x(fy) - 10, d.y(0) + 28, f"fifth caster on a {frac(FIFTH_BLOCK)} block, {frac(FIFTH_LIFT)} off the floor", "middle")
    d.leader(d.x(NOTCH[1] / 2), d.y(-CASTER_H - PLY / 2), d.x(4), d.y(0) + 52, f"dashed: {frac(NOTCH[0])} × {frac(NOTCH[1])} notch in the bottom for the fifth caster", "start")
    d.leader(d.x(o + 6), d.y(-(z + BOX_UP + bh + RAIL[2])), d.x(o + 2), d.y(-(z + fh)) - 60, f"file rails; folders hang {frac(FILE_BODY)} (est.)", "start")
    d.text(d.x(yo + 2), d.y(-desk.H) + 30, "desk top", "n", "start")
    d.save(out, "Side section of the rolling pedestal under the desk, with the file drawer fully open on its slides and the fifth caster under its front", EXTRA)


def plan(out):
    s = 11
    a = desk.LENGTH / 2
    d = Drawing(980, 560, 490, 100 + desk.TOP_W * s, s=s)     # desk coordinates; y up the page = toward the back
    Y = lambda y: -y
    d.text(20, 26, f"Where it parks — plan, 1 in = {s} px", "h", "start")
    d.text(20, 44, "Desk top and base dashed, front edge at the bottom. The pedestal is drawn parked on the right; it can go on either side.", "n", "start")
    R(d, -a, Y(0), a, Y(desk.TOP_W), "desk")
    for sx in (-1, 1):
        for y0, sy in ((desk.Y_FL, 1), (desk.Y_BL, -1)):
            R(d, sx * desk.D.XF, Y(y0), sx * (desk.D.XF - desk.LEG), Y(y0 + sy * desk.LEG), "hid")
    R(d, -desk.D.TRAY_L / 2, Y(desk.TRAY_FRONT), desk.D.TRAY_L / 2, Y(desk.BA_IN), "zone")
    d.text(d.x(0), d.y(Y(desk.BA_IN - 2.5)) + 4, "cable tray", "ang")
    R(d, PARK_X0, Y(PARK_Y0), PARK_X1, Y(PARK_Y1), "ply")
    d.text(d.x((PARK_X0 + PARK_X1) / 2), d.y(Y((PARK_Y0 + PARK_Y1) / 2)) + 4, "pedestal", "t")
    R(d, PARK_X0 + PLY, Y(PARK_Y0 - SLIDE_L), PARK_X1 - PLY, Y(PARK_Y0), "hid")
    d.text(d.x((PARK_X0 + PARK_X1) / 2), d.y(Y(PARK_Y0 - SLIDE_L / 2)) + 4, "drawer open", "n")
    d.dim_h(-desk.D.LONG_SH / 2, PARK_X0, d.y(Y(8)), f"{frac(KNEE_LEFT)} knee width left")
    d.dim_h(PARK_X0, PARK_X1, d.y(Y(desk.TOP_W)) - 14, f"{frac(W)}", pyo=d.y(Y(PARK_Y1)))
    d.dim_v(Y(PARK_Y1), Y(PARK_Y0), d.x(a) + 20, f"{frac(DEPTH)}", pxo=d.x(PARK_X1), left=False)
    d.dim_h_small(PARK_X1, desk.D.LONG_SH / 2, d.y(Y(13)), f"{frac(GAP_LEG)} off the leg")
    d.save(out, "Plan of the desk with the rolling pedestal parked under its right side, a drawer drawn open, and the knee width left beside it", EXTRA)


def main():
    os.makedirs(OUT, exist_ok=True)
    front(os.path.join(OUT, "mcm-desk-pedestal-front.svg"))
    side(os.path.join(OUT, "mcm-desk-pedestal-side.svg"))
    plan(os.path.join(OUT, "mcm-desk-pedestal-plan.svg"))
    print(f"desk: knee height {frac(desk.KNEE_H)}, between the legs {frac(desk.D.LONG_SH)}, tray lip {frac(desk.TRAY_FRONT)} from the front edge, low point {frac(desk.TRAY_LOW)}")
    print(f"pedestal {frac(W)} wide x {frac(DEPTH)} deep x {frac(H)} high (case {frac(CASE_H)} + casters {frac(CASTER_H)} est.); {frac(CLEAR)} under the front apron")
    print(f"parked: front {frac(PARK_Y0)} from the desk's front edge, back {frac(PARK_Y1)}; {frac(TRAY_GAP)} short of the tray; knee width left {frac(KNEE_LEFT)}")
    print(f"case: sides {frac(SIDE_H)} between top and bottom; inside {frac(IN_W)} wide; opening {frac(OPEN_H)}")
    print(f"fronts {frac(FRONT_W)} wide: file {frac(FILE_FRONT_H)}, shallow {frac(SHALLOW_FRONT_H)} x {N_SHALLOW}; reveals {frac(REVEAL)}; file front moves {MOVE_FILE:.3f} in height")
    print(f"boxes {frac(BOX_W)} wide x {frac(BOX_L)} long; inside {frac(BOX_IN_W)} x {frac(BOX_IN_L)}; heights shallow {frac(SHALLOW_BOX_H)} (inside {frac(SHALLOW_IN_H)}), file {frac(FILE_BOX_H)} (inside {frac(FILE_IN_H)}); {frac(BEHIND)} behind a closed box")
    print(f"file rails {frac(RAIL_SPAN)} outside to outside ({frac(RAIL_SPAN - 2 * RAIL[0])} inside); hooks {FILE_HOOK:g} (est.); hang {frac(FILE_HANG)} for a {FILE_BODY:g} body; tabs clear the drawer above by {frac(TAB_CLEAR)}")
    print(f"fifth caster: block {frac(FIFTH_BLOCK)}, stem {frac(FIFTH_BACK)} behind the front face, notch {frac(NOTCH[0])} x {frac(NOTCH[1])}")
    print(f"weights (est.): case {W_CASE:.1f}, drawers " + ", ".join(f"{k} {v:.1f}" for k, v in W_DRAWERS.items()) + f"; empty {W_EMPTY:.0f} lb; full about {W_EMPTY + LOAD_FILE + N_SHALLOW * LOAD_SHALLOW:.0f} lb")
    print(f"tipping about the front casters (pivot {frac(PIVOT)} behind the front face), restoring / overturning:")
    print(f"  top drawer open with {LOAD_SHALLOW:g} lb, the rest empty: {TIP_SHALLOW_EMPTY:.2f}; with the other drawers loaded: {TIP_SHALLOW_FULL:.2f}")
    print(f"  file drawer open with {LOAD_FILE:g} lb and no fifth caster: {TIP_FILE_NO_FIFTH:.2f} (it would tip with more than {FILE_MAX_NO_FIFTH:.0f} lb in it)")
    print(f"Dominos: {4 * DOM_N} x {DOM[0]}x{DOM[1]}, {DOM_FACE} mm into the top and bottom, {DOM_END} mm into the sides' ends")
    print("cut list:")
    for name, n, t, w, l, note in PLY_PARTS:
        print(f"  {name:26s} {n} x {frac(t)} ply x {frac(w)} x {frac(l)}  ({note})")
    print(f"  {BACK[0]:26s} {BACK[1]} x {frac(BACK[2])} ply x {frac(BACK[3])} x {frac(BACK[4])}")
    for name, n, t, w, l in SOLID:
        print(f"  {name:26s} {n} x {frac(t)} x {frac(w)} x {frac(l)}  (solid cherry)")
    for name, n, t, w, l in BOX_PARTS:
        print(f"  {name:26s} {n} x {frac(t)} ply x {frac(w)} x {frac(l)}")
    print(f"  {BOX_BOTS[0]:26s} {BOX_BOTS[1]} x {frac(BOX_BOTS[2])} ply x {frac(BOX_BOTS[3])} x {frac(BOX_BOTS[4])}")
    print(f"sheet goods: 3/4 cherry ply {PLY34_SQFT:.1f} sq ft; 1/2 Baltic birch {BOX_SQFT:.1f} sq ft; 1/4 ply {BOT_SQFT:.1f} sq ft; solid 4/4 cherry {SOLID_BF:.1f} bd ft rough (buy {SOLID_BF * 1.3:.1f})")


if __name__ == "__main__":
    main()
