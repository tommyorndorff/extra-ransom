#!/usr/bin/env python3
"""Drawings for the mid-century modern gravity water-filter floor stand (a BOROUX 3-Gallon, or anything of its size).

Four 1 1/2 in square legs stand at the corners, splayed 6 degrees both ways and tapered on their two inside faces below
the rails. Four short rails (set back 3/16 in from the leg faces) carry the filter's base ring; the leg tops rise 1 in as
four horns that locate it. Two low stretchers carry one plank that runs front to back and ends in a half-round tongue
under the spigot, concentric with the tumbler. All joints are Festool Dominos.

Geometry in inches: x = left/right, y = back(-)/front(+), z = up from the floor. The spigot (and the shelf tongue) face +y.
Legs "sx, sy" stand at (+-x, +-y). Edit the constants and re-run:
    python3 tools/woodworking/water_filter_stand_mcm_drawings.py     # elevations, plan, parts, then the two renders
Writes public/static/woodworking/water-stand-mcm-{elevations,plan,parts,render,render-34}.svg and prints every number
the plan page quotes (the page's tables are written by hand from that printout).
"""
import math
import os

from modern_craftsman_drawings import Drawing
from water_filter_stand_drawings import EXTRA, frac

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "static", "woodworking")
MM = 1 / 25.4

# ---- the filter and tumbler (BOROUX 3-Gallon; same figures as the other stand pages) --------------------------------
FIL_D, FIL_H = 9.5, 23.0       # base ring diameter (the published limit), height with lid
BASE_RING_H = 1.0              # the dark base ring (est.)
SPIGOT_OUT, SPIGOT_UP = 2.6, 0.25
CUP_D, CUP_H = 3.3, 7.5        # a 30 oz tumbler (est.)
CUP_Y = FIL_D / 2 + SPIGOT_OUT - 0.4      # tumbler centre, in front of the axis, under the nozzle

# ---- the stand --------------------------------------------------------------------------------------------------
SEAT = 32.75                   # top of the rails = underside of the filter (chosen: raised 6 in from 26 3/4, back to the first study height)
HORN = 1.0                     # leg tops above the seat (chosen: level with the top of the dark base ring)
SPLAY_DEG = 6.0                # each leg leans out 6 degrees in x and in y (chosen)
T = math.tan(math.radians(SPLAY_DEG))
A = 5.0625                     # half-width of the frame over the legs' outside faces at seat height (10 1/8 in square)
LEG_TOP = 1.5                  # leg section, square, from the top down to the underside of the rails (chosen)
LEG_FOOT = 0.875               # leg section at the floor: the two INSIDE faces are tapered (chosen)
RAIL_H, RAIL_T = 2.25, 0.875   # top rails (chosen)
RAIL_INSET = 0.1875            # rail face behind the leg face: the shadow line (chosen)
ZT = SEAT - RAIL_H             # the taper starts here, at the underside of the rails
SHELF_TOP = SEAT - 8.25        # 8 1/4 in under the seat: 7 1/2 in tumbler + 3/4 in + the nozzle's 1/4 in (chosen)
SHELF_T, SHELF_W = 0.625, 6.0  # plank (chosen)
STR_H, STR_T = 1.25, 0.75      # the two stretchers under the plank (chosen)
STR_TOP = SHELF_TOP - SHELF_T
SLOT_X = 1.625                 # plank-screw slots: centres each side of the stretcher's middle (chosen)
TONGUE_R = SHELF_W / 2         # half-round front end, concentric with the tumbler

# ---- Festool Domino joinery -------------------------------------------------------------------------------------
D_T, D_W, D_LEN = 6 * MM, 20 * MM, 40 * MM      # 6x40: 6 mm thick, 20 mm wide, 40 mm long
D_LEG, D_RAIL = 15 * MM, 25 * MM                # 15 mm into the leg and 25 mm into the rail, so the two mortises at a leg's corner (one from each inside face) miss each other
                                                # one Domino per rail end, centred on the rail's height (chosen)


def outer(z):
    """Axis to a leg's outside face at height z (the leg leans out going down)."""
    return A + (SEAT - z) * T


def leg_w(z):
    """Leg section at height z: square from the top down to the rails, then tapering on the two inside faces."""
    return LEG_TOP if z >= ZT else LEG_FOOT + (LEG_TOP - LEG_FOOT) * z / ZT


def half_gap(z):
    """Axis to a leg's inside face at height z: a rail or stretcher end lands here."""
    return outer(z) - leg_w(z)


def str_inset(z):
    return (leg_w(z) - STR_T) / 2                       # stretchers sit on the legs' centre line


def str_face(z):
    """Axis to a stretcher's outside face."""
    return outer(z) - str_inset(z)


def rail_face(z):
    return outer(z) - RAIL_INSET


def plank_outline():
    """Plan outline of the plank, front (+y) at the bottom, as (x, y) points; a flag per edge: True = the half-round tongue."""
    back = -str_face(STR_TOP)                           # flush with the back stretcher's outside face
    h = SHELF_W / 2
    n = 40
    pts = [(h, back), (h, CUP_Y)]
    pts += [(h * math.cos(math.pi * i / n), CUP_Y + h * math.sin(math.pi * i / n)) for i in range(1, n)]
    pts += [(-h, CUP_Y), (-h, back)]
    return pts, back


def path_along_inside(z):
    """True length along a leg's inside corner edge (where its two inside faces meet) from the foot plane up to height z:
    the taper, then the straight run. The edge climbs T in x and in y per inch above the taper."""
    taper = math.sqrt(ZT ** 2 + 2 * (half_gap(0) - half_gap(ZT)) ** 2)
    if z <= ZT:
        return taper * z / ZT
    return taper + (z - ZT) * math.sqrt(1 + 2 * T ** 2)


def on_blank(z):
    """Length along any edge of the still-square stick from the foot cut up to height z. The mortises are marked before the
    taper is cut, so this (not path_along_inside, which follows the tapered edge) is what the story stick carries."""
    return z * math.sqrt(1 + 2 * T ** 2)


# ---- numbers every page figure depends on ------------------------------------------------------------------------
LEG_VERT = SEAT + HORN
RAIL_TOP_LEN, RAIL_BOT_LEN = 2 * half_gap(SEAT), 2 * half_gap(ZT)
STR_TOP_LEN, STR_BOT_LEN = 2 * half_gap(STR_TOP), 2 * half_gap(STR_TOP - STR_H)
STR_Z = STR_TOP - STR_H / 2                                       # stretcher mortise height
STR_CTR = leg_w(STR_Z) / 2                                        # its centre, from the leg's outside face
STR_LEFT_MM = 20 - (LEG_TOP - leg_w(STR_Z)) * 25.4                # what the taper leaves of its 20 mm depth
STR_BEVEL = math.degrees(math.atan((half_gap(STR_TOP - STR_H) - half_gap(STR_TOP)) / STR_H))
PLANK_BACK = plank_outline()[1]
PLANK_LEN = CUP_Y + TONGUE_R - PLANK_BACK
FOOT_OUT = outer(0)
BLANK_AXIS = LEG_VERT / math.cos(math.atan(T * math.sqrt(2)))      # centre line of the stick between its two level cuts
BLANK_LONG = BLANK_AXIS + 2 * (LEG_TOP * math.sqrt(2) / 2) * T * math.sqrt(2)  # to the long points of the two compound cuts
CG = (35 * (SEAT + FIL_H / 2) + 9 * 17) / 44             # full filter 35 lb + stand about 9 lb (est.)
TIP = math.degrees(math.atan((FOOT_OUT - LEG_FOOT / 2) / CG))


def checks():
    r = FIL_D / 2
    top_in = outer(SEAT + HORN) - LEG_TOP
    clr = math.hypot(top_in, top_in) - r
    assert clr >= 1 / 16, clr                                   # the filter drops between the horns
    f_out = rail_face(SEAT)
    assert f_out - RAIL_T < r - 0.5 and f_out >= r, "the base ring's rim must land on the rail tops"
    assert CUP_Y - CUP_D / 2 > rail_face(SHELF_TOP + CUP_H) - 0.0, "tumbler must clear the front rail"  # the tumbler stands in front of the rail line
    assert SHELF_W / 2 < half_gap(SHELF_TOP) - 0.5, "plank must pass between the front legs"
    assert SEAT + SPIGOT_UP - SHELF_TOP >= CUP_H + 0.5, "the tumbler doesn't fit under the spigot"
    # the two mortises at a leg's corner miss each other: one comes in from each inside face, centred on its rail
    ctr = RAIL_INSET + RAIL_T / 2                               # from the leg's outside face to the rail's mid-thickness
    a = (LEG_TOP - D_LEG, LEG_TOP)                              # span of the mortise that comes in from the x face, along x
    b = (ctr - D_T / 2, ctr + D_T / 2)                          # ... and across y
    a2 = (ctr - D_T / 2, ctr + D_T / 2)                         # the y-face mortise, along x
    assert a[0] > a2[1] + 0.05, "the leg's two Domino mortises collide"
    assert D_W + 2 * D_RAIL * T < RAIL_H - 0.2, "the Domino doesn't fit the rail's end face"   # the bevel tips each one up or down
    assert D_T < RAIL_T / 2 and D_T < STR_T / 2


# ===========================================================================
# helpers
# ===========================================================================
def poly(d, pts, cls):
    d.add(f'<polygon class="{cls}" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')


def mortise(d, p0, up, nrm, width, depth, cls="cut"):
    """A Domino mortise: centred on pixel p0, `width` along `up` (unit pixel vector), `depth` along `nrm`, in inches * d.s."""
    s = d.s
    a = (p0[0] - up[0] * width / 2 * s, p0[1] - up[1] * width / 2 * s)
    b = (p0[0] + up[0] * width / 2 * s, p0[1] + up[1] * width / 2 * s)
    poly(d, [a, b, (b[0] + nrm[0] * depth * s, b[1] + nrm[1] * depth * s), (a[0] + nrm[0] * depth * s, a[1] + nrm[1] * depth * s)], cls)


def leg_profile(sg, z_top):
    """Outline of a leg seen square-on from the front or the side, as (x, z) with x measured from the stand's axis."""
    return [(sg * outer(z_top), z_top), (sg * (outer(z_top) - LEG_TOP), z_top), (sg * half_gap(ZT), ZT),
            (sg * half_gap(0), 0), (sg * outer(0), 0)]


# ===========================================================================
# Elevations
# ===========================================================================
def elevations(path):
    S = 11
    zmax = SEAT + FIL_H + 2.0
    W, HGT = 1000, int(zmax * S + 270)
    d = Drawing(W, HGT, 250, 70, s=S)
    zy = lambda z: zmax - z
    d.text(20, 26, f"Mid-century floor stand — elevations (1 in = {S} px)", "h", "start")
    SX = (730 - 250) / S
    fl = d.y(zy(0))
    d.add(f'<line class="floor" x1="{d.x(-12):.1f}" y1="{fl:.1f}" x2="{d.x(SX + 14):.1f}" y2="{fl:.1f}"/>')
    ztop = SEAT + HORN
    for dx, view in ((0.0, "front"), (SX, "side")):
        d.text(d.x(dx), d.y(zy(zmax - 0.6)) - 4, "FRONT, from the spigot side" if view == "front" else "SIDE (spigot at the right)", "h")
        if view == "side":                                   # the plank runs between the legs, so the near pair covers it
            d.rect(dx + PLANK_BACK, zy(SHELF_TOP), dx + CUP_Y + TONGUE_R, zy(SHELF_TOP - SHELF_T), "shelfp")
        for sg in (-1, 1):                                   # the legs (the far pair hides behind the near pair)
            poly(d, [(d.x(dx + x), d.y(zy(z))) for x, z in leg_profile(sg, ztop)], "post")
        # rail, face-on: the front rail in the front view, the side rail in the side view
        poly(d, [(d.x(dx - half_gap(SEAT)), d.y(zy(SEAT))), (d.x(dx + half_gap(SEAT)), d.y(zy(SEAT))),
                 (d.x(dx + half_gap(ZT)), d.y(zy(ZT))), (d.x(dx - half_gap(ZT)), d.y(zy(ZT)))], "ap")
        if view == "front":
            poly(d, [(d.x(dx - half_gap(STR_TOP)), d.y(zy(STR_TOP))), (d.x(dx + half_gap(STR_TOP)), d.y(zy(STR_TOP))),
                     (d.x(dx + half_gap(STR_TOP - STR_H)), d.y(zy(STR_TOP - STR_H))), (d.x(dx - half_gap(STR_TOP - STR_H)), d.y(zy(STR_TOP - STR_H)))], "ap")
            d.rect(dx - SHELF_W / 2, zy(SHELF_TOP), dx + SHELF_W / 2, zy(SHELF_TOP - SHELF_T), "shelfp")
            cx = dx
        else:
            for sg in (-1, 1):                               # the two stretchers, end-on, hidden behind the near legs
                yo = lambda z: sg * str_face(z)
                zt_, zb_ = STR_TOP, STR_TOP - STR_H
                poly(d, [(d.x(dx + yo(zt_)), d.y(zy(zt_))), (d.x(dx + yo(zt_) - sg * STR_T), d.y(zy(zt_))),
                         (d.x(dx + yo(zb_) - sg * STR_T), d.y(zy(zb_))), (d.x(dx + yo(zb_)), d.y(zy(zb_)))], "hid")
            cx = dx + CUP_Y
            d.rect(dx + FIL_D / 2 - 0.3, zy(SEAT + SPIGOT_UP + 0.3), dx + CUP_Y + 0.4, zy(SEAT + SPIGOT_UP - 0.3), "hid")   # the nozzle
        d.rect(dx - FIL_D / 2, zy(SEAT + FIL_H), dx + FIL_D / 2, zy(SEAT), "ghost")
        d.rect(cx - CUP_D / 2, zy(SHELF_TOP + CUP_H), cx + CUP_D / 2, zy(SHELF_TOP), "cup")
        d.text(d.x(dx), d.y(zy(SEAT + FIL_H / 2)), "BOROUX 3-gal", "n")
        d.text(d.x(dx), d.y(zy(SEAT + FIL_H / 2)) + 14, f"base ⌀{frac(FIL_D)} × {frac(FIL_H)}", "n")
    xr = d.x(FOOT_OUT) + 44
    d.dim_v(zy(ztop), zy(0), xr, f"{frac(ztop)} legs", pxo=d.x(outer(ztop)) + 4, left=False)
    d.dim_v(zy(SEAT), zy(0), xr + 36, f"{frac(SEAT)} seat", pxo=d.x(outer(SEAT)) + 4, left=False)
    zsb = STR_TOP - STR_H                                    # the stretcher: heights at the right, length under it
    d.dim_v(zy(STR_TOP), zy(0), xr + 72, f"{frac(STR_TOP)} stretcher top", pxo=d.x(outer(STR_TOP)) + 4, left=False)
    d.dim_v(zy(zsb), zy(0), xr + 108, f"{frac(zsb)} stretcher underside", pxo=d.x(outer(zsb)) + 4, left=False)
    ys = d.y(zy(zsb)) + 20
    d.dim_h(-half_gap(zsb), half_gap(zsb), ys, f"{frac(STR_BOT_LEN)}", pyo=d.y(zy(zsb)), below=True)
    d.text(d.x(0), ys + 29, "stretcher,", "n")
    d.text(d.x(0), ys + 42, "long edge", "n")
    d.text(d.x(0), ys + 55, f"({frac(STR_TOP_LEN)} on top)", "n")
    xl = d.x(-FOOT_OUT) - 44
    d.dim_v_text(zy(SEAT), zy(ZT), xl, f"{frac(RAIL_H)} rail", pxo=d.x(-half_gap(SEAT)) - 4, side="left")
    d.dim_v_text(zy(ztop), zy(SEAT), xl - 36, f"{frac(HORN)} horn", pxo=d.x(-outer(ztop)) - 4, side="left")
    d.dim_v(zy(SHELF_TOP), zy(0), xl - 72, f"{frac(SHELF_TOP)} shelf top", pxo=d.x(-outer(SHELF_TOP)) - 4)
    yb = fl + 30
    d.dim_h(-FOOT_OUT, FOOT_OUT, yb, f"{frac(2 * FOOT_OUT)} over the feet", pyo=fl, below=True)
    d.dim_h(-outer(SEAT), outer(SEAT), yb + 30, f"{frac(2 * outer(SEAT))} over the legs at the seat", pyo=fl, below=True)
    d.dim_h(-half_gap(0), half_gap(0), yb + 60, f"{frac(2 * half_gap(0))} between the legs at the floor", pyo=fl, below=True)
    # side view: tongue
    d.dim_h(SX + PLANK_BACK, SX + CUP_Y + TONGUE_R, yb + 30, f"{frac(PLANK_LEN)} plank", pyo=fl, below=True)
    d.dim_h(SX + FOOT_OUT, SX + CUP_Y + TONGUE_R, yb, f"{frac(CUP_Y + TONGUE_R - FOOT_OUT)} past the feet", pyo=fl, below=True)
    d.text(20, HGT - 34, f"Dashed grey = a BOROUX 3-Gallon (base ⌀{frac(FIL_D)}, {frac(FIL_H)} tall) on the rail tops; its lid is at {frac(SEAT + FIL_H)}. Dashed red = a 30 oz tumbler on the plank, under the spigot.", "n", "start")
    d.text(20, HGT - 18, f"Legs {frac(LEG_TOP)} square, splayed {SPLAY_DEG:g}° both ways, tapering to {frac(LEG_FOOT)} at the floor on the two inside faces; the taper starts at the underside of the rails ({frac(ZT)}).", "n", "start")
    d.save(path, "Mid-century floor stand, front and side elevations", EXTRA)


# ===========================================================================
# Plan
# ===========================================================================
def plan(path):
    S = 20
    Wd, Hd = 1000, 640
    d = Drawing(Wd, Hd, 260, 290, s=S)
    DX = 22.5
    d.text(20, 26, f"Mid-century floor stand — plans, looking down (1 in = {S} px; front, the spigot side, at the bottom)", "h", "start")
    zt = SEAT + HORN
    for dx, ttl in ((0.0, "AT THE SEAT: leg tops, rails, filter lifted off"), (DX, "AT THE SHELF: legs, stretchers, plank")):
        d.text(d.x(dx), 62, ttl, "h")
        for sx in (-1, 1):                                    # the feet, dashed
            for sy in (-1, 1):
                xa, xb = sorted((sx * FOOT_OUT, sx * (FOOT_OUT - LEG_FOOT)))
                ya, yb_ = sorted((sy * FOOT_OUT, sy * (FOOT_OUT - LEG_FOOT)))
                d.add(f'<rect class="hid" x="{d.x(dx + xa):.1f}" y="{d.y(ya):.1f}" width="{(xb - xa) * S:.1f}" height="{(yb_ - ya) * S:.1f}"/>')
    # plan A: seat
    for sy in (-1, 1):                                        # front/back rails and the side rails
        ya, yb_ = sorted((sy * rail_face(SEAT), sy * (rail_face(SEAT) - RAIL_T)))
        d.rect(-half_gap(SEAT), ya, half_gap(SEAT), yb_, "ap")
        d.rect(ya, -half_gap(SEAT), yb_, half_gap(SEAT), "ap")
    for sx in (-1, 1):
        for sy in (-1, 1):
            xa, xb = sorted((sx * outer(zt), sx * (outer(zt) - LEG_TOP)))
            ya, yb_ = sorted((sy * outer(zt), sy * (outer(zt) - LEG_TOP)))
            d.rect(xa, ya, xb, yb_, "post")
    d.add(f'<circle class="ghost" cx="{d.x(0):.1f}" cy="{d.y(0):.1f}" r="{FIL_D / 2 * S:.1f}"/>')
    d.text(d.x(0), d.y(0) - 4, "filter's base ring", "t")
    d.text(d.x(0), d.y(0) + 12, f"⌀{frac(FIL_D)}", "n")
    d.add(f'<line x1="{d.x(0):.1f}" y1="{d.y(FIL_D / 2):.1f}" x2="{d.x(0):.1f}" y2="{d.y(CUP_Y + 0.4):.1f}" stroke="#6b7885" stroke-width="5" stroke-dasharray="5 3"/>')
    d.add(f'<circle class="cup" cx="{d.x(0):.1f}" cy="{d.y(CUP_Y):.1f}" r="{CUP_D / 2 * S:.1f}"/>')
    d.text(d.x(0) + CUP_D / 2 * S + 6, d.y(CUP_Y) + 4, "cup", "n", "start")
    d.dim_h(-outer(zt), outer(zt), d.y(-FOOT_OUT) - 14, f"{frac(2 * outer(zt))} over the horns", pyo=d.y(-outer(zt)))
    d.dim_h(-FOOT_OUT, FOOT_OUT, d.y(-FOOT_OUT) - 40, f"{frac(2 * FOOT_OUT)} over the feet (dashed)", pyo=d.y(-FOOT_OUT))
    # plan B: shelf
    zs = SHELF_TOP
    for sy in (-1, 1):                                        # the two stretchers
        ya, yb_ = sorted((sy * str_face(STR_TOP), sy * (str_face(STR_TOP) - STR_T)))
        d.rect(DX - half_gap(STR_TOP), ya, DX + half_gap(STR_TOP), yb_, "ap")
    for sx in (-1, 1):
        for sy in (-1, 1):
            xa, xb = sorted((sx * outer(zs), sx * half_gap(zs)))
            ya, yb_ = sorted((sy * outer(zs), sy * half_gap(zs)))
            d.rect(DX + xa, ya, DX + xb, yb_, "post")
    pts, _ = plank_outline()
    poly(d, [(d.x(DX + x), d.y(y)) for x, y in pts], "shelfp")
    for sy in (-1, 1):                                        # the screws: two per stretcher, in slots across the plank
        yc = sy * (str_face(STR_TOP) - STR_T / 2)
        for sx in (-1, 1):
            d.add(f'<ellipse cx="{d.x(DX + sx * SLOT_X):.1f}" cy="{d.y(yc):.1f}" rx="{0.35 * S:.1f}" ry="{0.1 * S:.1f}" fill="#fff" stroke="#4a3320" stroke-width="1"/>')
    d.add(f'<circle class="cup" cx="{d.x(DX):.1f}" cy="{d.y(CUP_Y):.1f}" r="{CUP_D / 2 * S:.1f}"/>')
    d.text(d.x(DX), d.y(CUP_Y) + 4, "cup", "n")
    d.dim_h(DX - SHELF_W / 2, DX + SHELF_W / 2, d.y(PLANK_BACK) - 14, f"{frac(SHELF_W)} plank", pyo=d.y(PLANK_BACK))
    d.dim_v(PLANK_BACK, CUP_Y + TONGUE_R, d.x(DX + SHELF_W / 2) + 70, f"{frac(PLANK_LEN)} long", pxo=d.x(DX + SHELF_W / 2) + 4, left=False)
    d.text(d.x(DX - 3.0), d.y(CUP_Y + 2.7), f"{frac(TONGUE_R)} radius", "n", "end")
    d.text(d.x(DX - 3.0), d.y(CUP_Y + 2.7) + 14, "concentric with the cup", "n", "end")
    d.text(20, Hd - 52, f"Four legs at the corners; the rails are set {frac(RAIL_INSET)} back from the leg faces for a shadow line, and the filter's rim rides on their tops (about {frac(2 * math.sqrt((FIL_D / 2) ** 2 - (rail_face(SEAT) - RAIL_T) ** 2))} of rim on each).", "n", "start")
    d.text(20, Hd - 36, f"The four horns stand {frac(HORN)} above the rails and hold the filter with about {frac(math.hypot(outer(zt) - LEG_TOP, outer(zt) - LEG_TOP) - FIL_D / 2)} to spare.", "n", "start")
    d.text(20, Hd - 20, "The plank lies on the two stretchers and is screwed up through slots across its width (no glue: it moves across the grain); the spigot points down the plank's centre line.", "n", "start")
    d.save(path, "Mid-century floor stand, plan views", EXTRA)


# ===========================================================================
# Parts and joinery
# ===========================================================================
def hdim(d, xa, xb, py, label, pyo=None):
    """Horizontal dimension in pixels (the parts sheet is laid out in pixels, not inches)."""
    if pyo is not None:
        for xx in (xa, xb):
            d.add(f'<line class="ext" x1="{xx:.1f}" y1="{py:.1f}" x2="{xx:.1f}" y2="{pyo:.1f}"/>')
    d.add(f'<line class="dim" x1="{xa:.1f}" y1="{py:.1f}" x2="{xb:.1f}" y2="{py:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text((xa + xb) / 2, py + 15, label, "t")


def parts(path):
    d = Drawing(1180, 880, 0, 0, s=1)
    d.text(20, 26, "Mid-century floor stand — parts and joinery", "h", "start")
    th = math.radians(SPLAY_DEG)
    ux, uz = -math.sin(th), math.cos(th)                   # up the inside edge above the taper (x shrinks going up)
    # ---- leg ---------------------------------------------------------------
    sc = 10.7
    lx0, ly = 60, 90
    xmin = half_gap(LEG_VERT)
    px = lambda x: lx0 + (x - xmin) * sc
    pz = lambda z: ly + (LEG_VERT - z) * sc
    d.text(20, ly - 28, "LEG ×4, face-on (the outside edge is straight; the inside edge tapers)", "h", "start")
    d.s = sc
    poly(d, [(px(x), pz(z)) for x, z in leg_profile(1, LEG_VERT)], "post")
    zc = SEAT - RAIL_H / 2                                 # the rail mortise, centred on the rail, square to the inside face above the taper
    mortise(d, (px(half_gap(zc)), pz(zc)), (ux, -uz), (math.cos(th), -math.sin(th) * -1 * -1), D_W, D_LEG)
    zs_ = STR_TOP - STR_H / 2                                # the stretcher mortise, square to the tapered face
    la = math.atan((half_gap(zs_ - 1) - half_gap(zs_ + 1)) / 2)
    mortise(d, (px(half_gap(zs_)), pz(zs_)), (-math.sin(la), -math.cos(la)), (math.cos(la), -math.sin(la)), D_W, 20 * MM)
    xr = px(FOOT_OUT) + 60
    zr = SEAT - RAIL_H / 2
    def note(y, lines, tgt):
        d.add(f'<line class="ext" x1="{tgt[0]:.1f}" y1="{tgt[1]:.1f}" x2="{xr - 4:.1f}" y2="{y - 4:.1f}"/>')
        for i, t in enumerate(lines):
            d.text(xr, y + 14 * i, t, "n" if i else "t", "start")
    note(pz(zr) - 6, ["1 mortise 6×40, 15 mm deep, on each inside face",
                      f"centred {frac(RAIL_INSET + RAIL_T / 2)} from the outside face,",
                      f"centred {frac(on_blank(zr))} along the square blank from the foot cut ({frac(zr)} up)"],
         (px(half_gap(zr)) + 8, pz(zr)))
    note(pz(zs_) + 6, ["1 mortise 6×40 for the stretcher, 20 mm deep", f"(about {STR_LEFT_MM:.0f} mm left after the taper), only on the face that looks along the stretcher,",
                        f"centred {frac(STR_CTR)} from the outside face, {frac(on_blank(zs_))} along the square blank ({frac(zs_)} up)"], (px(half_gap(zs_)) + 8, pz(zs_)))
    note(pz(ZT) + 44, [f"the taper starts here, {frac(path_along_inside(ZT))} up the edge",
                       f"{frac(LEG_TOP)} → {frac(LEG_FOOT)} on both inside faces; the two outside faces stay flat"], (px(half_gap(ZT)) + 4, pz(ZT)))
    note(pz(0) - 20, [f"foot and top cut level: a compound mitre, {SPLAY_DEG:g}° + {SPLAY_DEG:g}°"], (px(FOOT_OUT), pz(0)))
    yy = pz(0) + 28
    for i, t in enumerate([f"Blank {frac(LEG_TOP)} × {frac(LEG_TOP)} × {frac(math.ceil(BLANK_LONG))}: {frac(BLANK_AXIS)} on its centre line between the cuts, {frac(BLANK_LONG)} to the long points.",
                           "Cut both mortise sets before tapering, on the square stick, from the two faces that will be inside;",
                           f"the stretcher mortise is cut 20 mm deep so about {STR_LEFT_MM:.0f} mm is left after the taper.",
                           "Drawn from the front: the other inside face carries the rail mortise only, so the legs are made as two lefts and two rights."]):
        d.text(20, yy + 15 * i, t, "n", "start")
    # ---- leg sections --------------------------------------------------------
    sx0, sy0, s2 = 800, 90, 55
    d.text(sx0, sy0 - 28, f"LEG SECTION at the rail mortises", "h", "start")
    sec = LEG_TOP
    d.add(f'<rect class="post" x="{sx0}" y="{sy0}" width="{sec * s2:.1f}" height="{sec * s2:.1f}"/>')
    ctr = RAIL_INSET + RAIL_T / 2                              # from the outside faces (right and bottom here)
    d.add(f'<rect class="cut" x="{sx0:.1f}" y="{sy0 + (sec - ctr - D_T / 2) * s2:.1f}" width="{D_LEG * s2:.1f}" height="{D_T * s2:.1f}"/>')
    d.add(f'<rect class="cut" x="{sx0 + (sec - ctr - D_T / 2) * s2:.1f}" y="{sy0:.1f}" width="{D_T * s2:.1f}" height="{D_LEG * s2:.1f}"/>')
    d.text(sx0, sy0 + sec * s2 + 16, f"{frac(LEG_TOP)} square; inside faces", "n", "start")
    d.text(sx0, sy0 + sec * s2 + 30, "left and top (mortised),", "n", "start")
    d.text(sx0, sy0 + sec * s2 + 44, "outside faces right and bottom.", "n", "start")
    d.text(sx0, sy0 + sec * s2 + 58, f"The mortises clear each other by {frac(sec - D_LEG - (ctr + D_T / 2))}.", "n", "start")
    x2 = sx0 + 215
    d.add(f'<rect class="hid" x="{x2}" y="{sy0}" width="{sec * s2:.1f}" height="{sec * s2:.1f}"/>')
    d.add(f'<rect class="post" x="{x2 + (sec - LEG_FOOT) * s2:.1f}" y="{sy0 + (sec - LEG_FOOT) * s2:.1f}" width="{LEG_FOOT * s2:.1f}" height="{LEG_FOOT * s2:.1f}"/>')
    d.text(x2, sy0 - 12, "at the floor", "t", "start")
    d.text(x2, sy0 + sec * s2 + 16, f"{frac(LEG_FOOT)} square", "n", "start")
    # ---- top rail ------------------------------------------------------------
    sB = 22.0
    ax, ay = 800, 300
    d.text(ax, ay - 22, f"TOP RAIL ×4 ({frac(RAIL_T)} thick), long edge down", "h", "start")
    off = (RAIL_BOT_LEN - RAIL_TOP_LEN) / 2
    bp = lambda x, z: (ax + x * sB, ay + (RAIL_H - z) * sB)
    poly(d, [bp(0, 0), bp(RAIL_BOT_LEN, 0), bp(RAIL_BOT_LEN - off, RAIL_H), bp(off, RAIL_H)], "ap")
    d.s = sB
    bu, bn = (math.sin(th), math.cos(th)), (math.cos(th), -math.sin(th))
    for end in (0, 1):
        zc = RAIL_H / 2
        xe = off * zc / RAIL_H if end == 0 else RAIL_BOT_LEN - off * zc / RAIL_H
        sg_ = 1 if end == 0 else -1
        mortise(d, bp(xe, zc), (sg_ * bu[0], -bu[1]), (sg_ * bn[0], -bn[1]), D_W, D_RAIL, "hid")
    hdim(d, ax, ax + RAIL_BOT_LEN * sB, ay + RAIL_H * sB + 26, f"{frac(RAIL_BOT_LEN)} long edge, {frac(RAIL_TOP_LEN)} short edge", ay + RAIL_H * sB)
    d.text(ax, ay + RAIL_H * sB + 58, f"Both ends bevelled {SPLAY_DEG:g}°; one 6×40 mortise centred in each end,", "n", "start")
    d.text(ax, ay + RAIL_H * sB + 72, "25 mm deep, cut square to the bevel (dashed).", "n", "start")
    # ---- stretcher -----------------------------------------------------------
    sy2 = 520
    d.text(ax, sy2 - 22, f"STRETCHER ×2 ({frac(STR_T)} thick), long edge down", "h", "start")
    offs = (STR_BOT_LEN - STR_TOP_LEN) / 2
    sp = lambda x, z: (ax + x * sB, sy2 + (STR_H - z) * sB)
    poly(d, [sp(0, 0), sp(STR_BOT_LEN, 0), sp(STR_BOT_LEN - offs, STR_H), sp(offs, STR_H)], "ap")
    tb = math.atan(offs / STR_H)
    sbu, sbn = (math.sin(tb), math.cos(tb)), (math.cos(tb), -math.sin(tb))
    for end in (0, 1):
        zc = STR_H / 2
        xe = offs * zc / STR_H if end == 0 else STR_BOT_LEN - offs * zc / STR_H
        sg_ = 1 if end == 0 else -1
        mortise(d, sp(xe, zc), (sg_ * sbu[0], -sbu[1]), (sg_ * sbn[0], -sbn[1]), D_W, D_RAIL, "hid")
    hdim(d, ax, ax + STR_BOT_LEN * sB, sy2 + STR_H * sB + 26, f"{frac(STR_BOT_LEN)} long edge, {frac(STR_TOP_LEN)} short edge", sy2 + STR_H * sB)
    for i, t in enumerate([f"Ends bevelled {STR_BEVEL:.1f}° ({SPLAY_DEG:g}° lean + the taper);",
                           "one 6×40 mortise in each end, 25 mm deep, square to the bevel.",
                           f"Two ¼″ × ¾″ slots, top to bottom, for the plank screws: long way",
                           f"along the stretcher, {frac(SLOT_X)} each side of its middle, before glue-up."]):
        d.text(ax, sy2 + STR_H * sB + 58 + 14 * i, t, "n", "start")
    # ---- plank ---------------------------------------------------------------
    pxo, pyo, s3 = 70, 590, 14.0
    d.text(20, pyo - 22, f"PLANK ×1 ({frac(SHELF_T)} thick), grain running front to back", "h", "start")
    pts, back = plank_outline()
    poly(d, [(pxo + (x + SHELF_W / 2) * s3, pyo + (y - back) * s3) for x, y in pts], "shelfp")
    for sy in (-1, 1):
        yc = sy * (str_face(STR_TOP) - STR_T / 2)
        d.add(f'<rect class="hid" x="{pxo:.1f}" y="{pyo + (yc - back - STR_T / 2) * s3:.1f}" width="{SHELF_W * s3:.1f}" height="{STR_T * s3:.1f}"/>')
        for sx in (-1, 1):
            d.add(f'<ellipse cx="{pxo + (SHELF_W / 2 + sx * SLOT_X) * s3:.1f}" cy="{pyo + (yc - back) * s3:.1f}" rx="4" ry="2" fill="#fff" stroke="#4a3320"/>')
    d.add(f'<circle class="cup" cx="{pxo + SHELF_W / 2 * s3:.1f}" cy="{pyo + (CUP_Y - back) * s3:.1f}" r="{CUP_D / 2 * s3:.1f}"/>')
    hdim(d, pxo, pxo + SHELF_W * s3, pyo + PLANK_LEN * s3 + 22, f"{frac(SHELF_W)}", pyo + PLANK_LEN * s3 - 4)
    xr2 = pxo + SHELF_W * s3 + 36
    for i, t in enumerate([f"{frac(PLANK_LEN)} long, flush with the back stretcher's outside face",
                           f"half-round front end, {frac(TONGUE_R)} radius, concentric with the cup ({frac(CUP_Y)} in front of the axis)",
                           "dashed: the two stretchers under it; slots: two #8 × 1¾″ screws up through each stretcher",
                           "no glue: the plank moves across the grain and the stretchers do not",
                           "ease the top edge ⅛″; leave the underside flat; finish all faces"]):
        d.text(xr2, pyo + 14 + 16 * i, t, "n", "start")
    d.save(path, "Mid-century floor stand parts and joinery", EXTRA)


# ===========================================================================
def report():
    print(f"SEAT {frac(SEAT)}  legs {frac(LEG_VERT)} vertical ({frac(BLANK_AXIS)} on the centre line, blank {frac(BLANK_LONG)} long point to long point)")
    print(f"frame over the legs at the seat {frac(2 * A)};  over the horns {frac(2 * outer(LEG_VERT))};  between the legs at the seat {frac(2 * half_gap(SEAT))}")
    print(f"feet: {frac(2 * FOOT_OUT)} outside, {frac(2 * half_gap(0))} between;  taper {math.degrees(math.atan((LEG_TOP - LEG_FOOT) / ZT)):.2f} deg from {frac(ZT)} up;  lean {SPLAY_DEG:g} deg, diagonal {math.degrees(math.atan(T * math.sqrt(2))):.1f} deg")
    top_in = outer(LEG_VERT) - LEG_TOP
    print(f"horn clearance {math.hypot(top_in, top_in) - FIL_D / 2:.3f}; rim on each rail {2 * math.sqrt((FIL_D / 2) ** 2 - (rail_face(SEAT) - RAIL_T) ** 2):.2f}; rail face at {frac(rail_face(SEAT))} on the axis")
    print(f"rail: {frac(RAIL_BOT_LEN)} long edge / {frac(RAIL_TOP_LEN)} short edge, {frac(RAIL_T)} x {frac(RAIL_H)}; one Domino per end centred {frac(SEAT - RAIL_H / 2)} up;  along the square blank {frac(on_blank(SEAT - RAIL_H / 2))}")
    print(f"stretcher: {frac(STR_BOT_LEN)} / {frac(STR_TOP_LEN)}, {frac(STR_T)} x {frac(STR_H)}, bevel {STR_BEVEL:.2f} deg, top at {frac(STR_TOP)}; leg is {frac(leg_w(STR_TOP))} wide there; underside {frac(STR_TOP - STR_H)}; mortise {frac(on_blank(STR_Z))} along the square blank ({frac(STR_Z)} up), {frac(STR_CTR)} from the outside face, {STR_LEFT_MM:.1f} mm deep after the taper")
    print(f"shelf top {frac(SHELF_TOP)}; gap between the front legs at the shelf {frac(2 * half_gap(SHELF_TOP))}; plank {frac(SHELF_T)} x {frac(SHELF_W)} x {frac(PLANK_LEN)}; tongue {frac(CUP_Y + TONGUE_R - FOOT_OUT)} past the feet, {frac(CUP_Y + TONGUE_R - str_face(STR_TOP))} past the front stretcher")
    print(f"under the nozzle: {frac(SEAT + SPIGOT_UP - SHELF_TOP)} (tumbler {frac(CUP_H)}); lid {frac(SEAT + FIL_H)}; cup centre {frac(CUP_Y)} in front of the axis")
    print(f"CG about {CG:.1f} in up; tips at about {TIP:.1f} deg toward any side (est.)")
    vol = 4 * LEG_TOP ** 2 * math.ceil(BLANK_LONG) + 4 * RAIL_T * RAIL_H * 8 + 2 * STR_T * STR_H * 10 + SHELF_T * SHELF_W * 16
    print(f"net wood about {vol / 144:.1f} bd ft")


def main():
    os.makedirs(OUT, exist_ok=True)
    checks()
    w = lambda n: os.path.join(OUT, n)
    elevations(w("water-stand-mcm-elevations.svg"))
    plan(w("water-stand-mcm-plan.svg"))
    parts(w("water-stand-mcm-parts.svg"))
    report()
    import water_filter_stand_mcm_render as R
    R.main()


if __name__ == "__main__":
    main()
