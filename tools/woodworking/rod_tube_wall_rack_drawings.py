#!/usr/bin/env python3
"""Horizontal wall rack for fly-rod tubes: two slotted plywood rails on a French cleat, two tubes deep.

Usage: python3 tools/woodworking/rod_tube_wall_rack_drawings.py
Writes public/static/woodworking/rod-tube-wall-rack-{layout,rail,plan}.svg and prints the numbers the
page repeats. Inches throughout. Edit the constants and re-run.

Geometry. Each rail is a plywood plate standing out from the wall, glued to a 3½″ backer that hangs on a
French cleat. Slots are cut into the plate's front edge; their floors FALL toward the wall (the mouth is the
high end) so a tube settles back against the end of the slot and cannot roll out. A slot is a channel of
width W_S and length L_S, long enough for two tubes end to end (front to back).
Tags: (stated) from the owner; (est.) measured off the owner's photo or assumed; (chosen); (derived).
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


# ---- the wall (stated, or est. from the owner's photo scaled by an 80″ door) ---------------
ZONE_W = 48.0           # tool wall to door trim (stated)
ZONE_Z0 = 53.0          # bottom of the usable zone, above the floor (est.)
TRACK_Z = 96.0          # underside of the garage-door track at the rack's depth (est.: measure)
TRACK_PROJ = None       # how far the track sticks out from the wall (unknown: measure)
TRIM_TOP = 83.0         # top of the door trim, right side (est.)
STUD_OC = 16.0          # studs on centre (assumed: find them)
# ---- tubes (stated by the fiberglass-tube page: closed length, cap diameter) -----------------
T4 = {"name": "9′ 4-piece", "L": 31.98, "D": 3.00}
T2 = {"name": "7′ 2-piece", "L": 45.48, "D": 2.75}
TUBE_LB = 3.0           # a loaded tube with its rod (est.)
# ---- chosen ------------------------------------------------------------------------------
PLY = 0.71              # "3/4 in" plywood (measure yours)
CLEAT_T = 0.75          # French cleat thickness = standoff from the wall
BACKER_W = 3.5
ALPHA = 12.0            # slot slope, degrees, falling toward the wall (10 to 15 asked for)
SLOT_CLR = 0.25         # slot width over the largest tube
WEB = 0.6               # wood between slots, measured square to the floor
WOOD_BEHIND = 1.0       # wood left behind the slot's innermost point
EDGE = 1.0              # wood above the top slot and below the bottom one
BOT_CLR = 1.0           # rail bottom above the bottom of the zone
TRACK_CLR = 3.0         # rail top below the track
RAIL_SPACING = 24.0     # rail centre to rail centre
CLEAT_L = 44.0          # wall cleat length (rails slide along it)
GAP_TUBE = 0.4          # least gap between tubes in neighbouring slots
EDGE_X = 0.5            # a tube end stays this far from the tool wall and the trim
DOMINO = (4, 20)        # mm thick, mm long: 10 mm deep into each part

# ---- derived -------------------------------------------------------------------------------
AL = math.radians(ALPHA)
COS, SIN, TAN = math.cos(AL), math.sin(AL), math.tan(AL)
D_MAX = max(T4["D"], T2["D"])
W_S = D_MAX + SLOT_CLR                      # slot width
L_S = 2 * D_MAX + 0.5                       # slot length: two tubes end to end, plus slack
XA = WOOD_BEHIND + (W_S / 2) * SIN          # slot axis, inner end, distance from the rail's back edge
D_R = math.ceil((XA + L_S * COS) * 4) / 4   # rail plate depth
PITCH_V = (W_S + WEB) / COS                 # vertical pitch of slots
Z_BOT = ZONE_Z0 + BOT_CLR
DEPTH = CLEAT_T + PLY + D_R                 # rack depth from the wall
LOW = (W_S / 2) * COS                       # lowest point of a slot below its inner-end axis point
HIGH = (D_R - XA) * TAN + (W_S / 2) / COS   # highest point above it (at the mouth)
ZA0 = Z_BOT + EDGE + LOW                    # axis height, inner end, of the lowest slot
RAIL_LIMIT = TRACK_Z - TRACK_CLR


def n_levels():
    n = 1
    while ZA0 + n * PITCH_V + HIGH + EDGE <= RAIL_LIMIT:
        n += 1
    return n


N = n_levels()
H_RAIL = math.ceil((ZA0 + (N - 1) * PITCH_V + HIGH + EDGE - Z_BOT) * 4) / 4
Z_TOP = Z_BOT + H_RAIL


def za(k):
    return ZA0 + k * PITCH_V


def slot_poly(k):
    """Slot outline in rail coordinates (x from the rail's back edge, z from the floor), open at x = D_R."""
    a = (XA, za(k))
    p1 = (a[0] + (W_S / 2) * SIN, a[1] - (W_S / 2) * COS)
    p2 = (a[0] - (W_S / 2) * SIN, a[1] + (W_S / 2) * COS)
    q1 = (D_R, p1[1] + (D_R - p1[0]) * TAN)
    q2 = (D_R, p2[1] + (D_R - p2[0]) * TAN)
    return [p1, q1, q2, p2]


def tube_centre(k, D, rear=True):
    r = D / 2
    s = r if rear else 3 * r
    off = -W_S / 2 + r
    return (XA + s * COS - off * SIN, za(k) + s * SIN + off * COS)


def rail_x_to_wall(x):
    return CLEAT_T + PLY + x


# ---- weights and loads (est.) -----------------------------------------------------------------
HW = 0.0208
SLOT_VOL = W_S * L_S * PLY
RAIL_LB = 2 * ((PLY * D_R * H_RAIL - N * SLOT_VOL) + PLY * BACKER_W * H_RAIL) * 0.0224
CLEAT_LB = 0.75 * 3.5 * CLEAT_L * HW
TUBES_LB = 2 * N * TUBE_LB
TOTAL_LB = RAIL_LB + CLEAT_LB + TUBES_LB
LEVER = sum(rail_x_to_wall(tube_centre(k, 3.0, r)[0]) for k in range(N) for r in (True, False)) / (2 * N)
CLEAT_TO_SPACER = H_RAIL - 3.0
PULL_LB = (TUBES_LB + RAIL_LB) * LEVER / CLEAT_TO_SPACER
SCREWS_MIN = 4
PER_SCREW_LB = TOTAL_LB / SCREWS_MIN
SCREW_CAP_LB = 100.0    # a #10 x 3 in structural screw in a stud, shear, with margin (est.)

# ---- checks -------------------------------------------------------------------------------
assert 10 <= ALPHA <= 15
assert W_S >= D_MAX + 0.2, "slot too narrow for the largest tube"
assert L_S >= 2 * D_MAX + 0.4, "two tubes end to end must fit the slot"
assert WEB >= 0.5 and WOOD_BEHIND >= 0.9
assert N >= 6, N
assert Z_TOP <= RAIL_LIMIT + 1e-9, "rail runs into the track clearance"
assert ZA0 - LOW >= Z_BOT + EDGE - 1e-9
assert za(N - 1) + HIGH <= Z_TOP - EDGE + 1e-9
assert (D_R - XA) / COS >= L_S - 1e-9, "slot does not run out of the front edge"
assert XA - (W_S / 2) * SIN >= WOOD_BEHIND - 1e-9, "wood behind the slot too thin"
# both tube types sit properly: inside the channel, and both tubes inside its length
for t in (T4, T2):
    r = t["D"] / 2
    assert t["D"] <= W_S - 0.2
    s_far = 3 * r + r
    assert s_far <= L_S + 1e-9, "two tubes overrun the slot"
# no tube touches a neighbouring slot's tubes, and each stays under the slot's own ceiling
pair_gap = min(math.hypot(a[0] - b[0], a[1] - b[1]) - 3.0
               for k in range(N - 1) for a in (tube_centre(k, 3.0, True), tube_centre(k, 3.0, False))
               for b in (tube_centre(k + 1, 3.0, True), tube_centre(k + 1, 3.0, False)))
assert pair_gap >= GAP_TUBE, pair_gap
# the rear tube's back stays clear of the wall and the cleat, the front stays inside the rail
rear_back = rail_x_to_wall(tube_centre(0, 3.0, True)[0]) - 1.5
assert rear_back > CLEAT_T + 0.5, rear_back
front_tube_front = rail_x_to_wall(tube_centre(0, 3.0, False)[0]) + 1.5
assert front_tube_front <= DEPTH + 1e-9
# the rack stays under the track at its own depth, whatever the track's projection
top_tube = max(tube_centre(N - 1, 3.0, False)[1], tube_centre(N - 1, 3.0, True)[1]) + 1.5
assert top_tube <= TRACK_Z - 2.0, top_tube
# the long tube fits the zone, and between the rails with room to slide
assert T2["L"] + 2 * EDGE_X <= ZONE_W
X1_MIN = max(BACKER_W / 2 + EDGE_X, (ZONE_W - EDGE_X - T2["L"] / 2) - RAIL_SPACING + 4.0)
X1_MAX = min(ZONE_W - EDGE_X - BACKER_W / 2 - RAIL_SPACING, (EDGE_X + T2["L"] / 2) - 4.0)
assert X1_MIN < X1_MAX
X1_CENTRE = (ZONE_W - RAIL_SPACING) / 2
assert X1_MIN <= X1_CENTRE <= X1_MAX
OVERHANG_4 = (T4["L"] - RAIL_SPACING) / 2
OVERHANG_2 = (T2["L"] - RAIL_SPACING) / 2
assert OVERHANG_4 >= 3.5 and OVERHANG_2 <= 12
assert PER_SCREW_LB * 4 <= SCREW_CAP_LB, "cleat screws overloaded"
assert PLY - 10 / 25.4 >= 0.25, "Domino mortise leaves under 1/4 in"

BOM = [
    ("3/4″ plywood, 24″ × 48″ piece (rails and backers; Baltic birch or maple veneer)", 1, 35.00),
    ("Hardwood board for the cleats: 1 × 4 × 48″, maple or oak (or from your stock)", 1, 10.00),
    ("#10 × 3″ structural wood screws (cleat to studs)", 8, 0.80),
    ("#8 × 1¼″ wood screws (cleat pieces to backers)", 12, 0.10),
    ("4 × 20 Domino tenons (from your stock)", 14, 0.00),
    ("1/4″ MDF scrap for the slot template (from your stock)", 1, 0.00),
    ("Self-adhesive felt or cork sheet to line the slots", 1, 6.00),
    ("Glue and finish", 1, 8.00),
]
BOM_TOTAL = sum(q * c for _, q, c in BOM)

CUTS = [
    ("Rail plate", 2, f"{PLY} × {D_R:g} × {H_RAIL:g}", f"plywood; {N} slots each cut in the front edge"),
    ("Backer", 2, f"{PLY} × {BACKER_W:g} × {H_RAIL:g}", "plywood"),
    ("Wall cleat", 1, f"{CLEAT_T} × 1¾ (after the 45° rip) × {CLEAT_L:g}", "hardwood; bevel facing up and out"),
    ("Backer cleat", 2, f"{CLEAT_T} × 1¾ × {BACKER_W:g}", "hardwood; bevel facing down and in"),
    ("Bottom spacer", 2, f"{CLEAT_T} × 1¾ × {BACKER_W:g}", "hardwood or ply scrap"),
    ("Slot template", 1, f"¼ × 6 × {L_S + 2:.1f}", "MDF; one slot, with a stop block for the pitch"),
]

EXTRA = """<style>
  .gray{fill:#d6d6d6;stroke:#666;stroke-width:1.2}
  .trim{fill:#e9dfc9;stroke:#7a6a4a;stroke-width:1.2}
  .t4{fill:#d3e6f6;stroke:#1f5fa8;stroke-width:1.2}
  .t2{fill:#f6dfcb;stroke:#a85f1f;stroke-width:1.2}
  .slot{fill:#fff;stroke:#4a3320;stroke-width:1.2}
  .ghost{fill:none;stroke:#8a8a8a;stroke-width:1.1;stroke-dasharray:5 3}
  .stud{stroke:#b0a080;stroke-width:1;stroke-dasharray:2 4}
  .warn{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
</style>"""


def circle(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def layout():
    s = 10
    zt = 100.0
    V = lambda z: zt - z
    d = Drawing(int(90 * s), int((zt - 48) * s + 150), 70, 70, s=s)
    d.text(d.w / 2, 24, "The wall zone, seen from the garage: two rails, nine levels, two tubes deep", "h")
    d.rect(-6, V(zt), 0, V(48), "gray")
    d.text(d.x(-3), d.y(V(zt - 24)), "tool wall", "n")
    d.rect(ZONE_W, V(TRIM_TOP), ZONE_W + 3.5, V(48), "trim")
    d.text(d.x(ZONE_W + 1.75), d.y(V(70)), "door trim", "n")
    d.rect(ZONE_W + 3.5, V(TRACK_Z), ZONE_W + 3.5 + 17, V(TRIM_TOP), "ghost")
    d.text(d.x(ZONE_W + 4.5), d.y(V(85.5)), "wall above the trim runs on ~17″", "n", "start")
    d.rect(-6, V(zt), ZONE_W + 20.5, V(TRACK_Z), "gray")
    d.text(d.x(24), d.y(V(TRACK_Z + 2)), f"garage-door track, underside about {TRACK_Z:g}″ (est.); projection unknown: measure", "n")
    d.line(-6, V(ZONE_Z0), ZONE_W, V(ZONE_Z0), "hid")
    d.text(d.x(ZONE_W + 4.5), d.y(V(ZONE_Z0)) + 4, f"zone bottom {ZONE_Z0:g}″ (est.)", "n", "start")
    xs = (X1_CENTRE, X1_CENTRE + RAIL_SPACING)
    # tubes first (behind the rail edges): front tubes alternate 2-piece and 4-piece
    mid = ZONE_W / 2
    for k in range(N):
        for rear in (True, False):
            if rear:
                continue
            t = T2 if (k % 2 == 0) else T4
            cx, cz = tube_centre(k, t["D"], rear)
            r = t["D"] / 2
            d.rect(mid - t["L"] / 2, V(cz + r), mid + t["L"] / 2, V(cz - r), "t2" if t is T2 else "t4")
    # rails: backer, then the plate's front edge with slot mouths showing
    for x in xs:
        d.rect(x - BACKER_W / 2, V(Z_TOP), x + BACKER_W / 2, V(Z_BOT), "face")
        d.rect(x - PLY / 2, V(Z_TOP), x + PLY / 2, V(Z_BOT), "wood")
        for k in range(N):
            q = slot_poly(k)
            d.rect(x - PLY / 2, V(q[2][1]), x + PLY / 2, V(q[1][1]), "slot")
    d.rect(X1_MIN - BACKER_W / 2, V(Z_TOP), X1_MIN + BACKER_W / 2, V(Z_BOT), "ghost")
    d.rect(X1_MAX + RAIL_SPACING - BACKER_W / 2, V(Z_TOP), X1_MAX + RAIL_SPACING + BACKER_W / 2, V(Z_BOT), "ghost")
    cz0 = Z_TOP - 3.4
    d.rect((ZONE_W - CLEAT_L) / 2, V(cz0), (ZONE_W + CLEAT_L) / 2, V(cz0 - 1.75), "ghost")
    d.text(d.x(ZONE_W + 4.5), d.y(V(cz0 - 0.6)), "wall cleat (dashed), behind the rails", "n", "start")
    d.dim_h(xs[0], xs[1], d.y(V(Z_BOT)) + 28, f"rails {frac(RAIL_SPACING)} apart", d.y(V(Z_BOT)))
    d.dim_h(0, ZONE_W, d.y(V(Z_BOT)) + 58, f"{frac(ZONE_W)} between the tool wall and the door trim (stated)", d.y(V(Z_BOT)))
    d.dim_h(mid - T2["L"] / 2, mid + T2["L"] / 2, d.y(V(Z_TOP)) - 22,
            f"7′ 2-piece tube {frac(T2['L'])}: {frac((ZONE_W - T2['L']) / 2)} to spare each end", d.y(V(Z_TOP)))
    d.dim_v(V(Z_TOP), V(Z_BOT), d.x(-8.5), f"{frac(H_RAIL)} of rail", d.x(0))
    d.text(d.x(xs[0]), d.y(V(Z_BOT)) + 84, f"dashed rails: the cleat lets the pair slide from {X1_MIN - BACKER_W / 2:.1f}″ to {X1_MAX - BACKER_W / 2:.1f}″ off the tool wall", "n", "start")
    d.text(d.x(0), d.y(V(Z_BOT)) + 104, "blue = 4-piece, orange = 2-piece; the front tube is drawn, a second tube sits behind it at every level", "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-layout.svg"), "Wall zone with the rod-tube rack", EXTRA)


def rail():
    s = 11
    d = Drawing(int(48 * s), int((H_RAIL + 14) * s), 40, 60, s=s)
    d.text(d.w / 2, 24, f"One rail, side view: {N} slots falling {ALPHA:g}° toward the wall", "h")
    off = CLEAT_T + PLY
    Vv = lambda z: Z_TOP - z + 2.0
    d.rect(-1.5, Vv(Z_TOP + 2), 0, Vv(Z_BOT - 1), "gray")
    d.text(d.x(-0.75), d.y(Vv(Z_TOP + 2)) - 6, "wall", "n")
    d.rect(0, Vv(Z_TOP - 3.4), CLEAT_T, Vv(Z_TOP - 5.2), "shelf")
    d.rect(CLEAT_T, Vv(Z_TOP), off, Vv(Z_BOT), "face")
    d.rect(off, Vv(Z_TOP), off + D_R, Vv(Z_BOT), "wood")
    d.rect(CLEAT_T, Vv(Z_BOT), off, Vv(Z_BOT - 0.0), "pull")
    d.rect(0, Vv(Z_BOT + 1.75), CLEAT_T, Vv(Z_BOT), "shelf")
    for k in range(N):
        q = [(off + x, Vv(z)) for x, z in slot_poly(k)]
        d.poly(q, "slot")
    for k in range(N):
        for rear in (True, False):
            t = T4 if (k % 2 == 0) else T2
            cx, cz = tube_centre(k, t["D"], rear)
            circle(d, off + cx, Vv(cz), t["D"] / 2, "t4" if t is T4 else "t2")
    d.dim_v(Vv(Z_TOP), Vv(Z_BOT), d.x(off + D_R) + 40, f"{frac(H_RAIL)}", d.x(off + D_R))
    d.dim_h(off, off + D_R, d.y(Vv(Z_BOT)) + 22, f"plate {frac(D_R)}", d.y(Vv(Z_BOT)))
    d.dim_h(0, off + D_R, d.y(Vv(Z_BOT)) + 44, f"{frac(DEPTH)} from the wall", d.y(Vv(Z_BOT)))
    # detail of the top two slots, scaled up, to the right
    S2 = 30
    det = Drawing(1, 1, 0, 0, s=S2)
    ox2, oy2 = d.x(off + D_R) + 110, d.y(Vv(za(N - 1) + HIGH + 1.2))
    def X(x): return ox2 + x * S2
    def Y(z): return oy2 + (za(N - 1) + HIGH + 1.2 - z) * S2
    d.add(f'<rect class="wood" x="{X(0):.1f}" y="{Y(za(N - 1) + HIGH + 1.2):.1f}" width="{D_R * S2:.1f}" '
          f'height="{(za(N - 1) + HIGH + 1.2 - (za(N - 2) - LOW - 1.2)) * S2:.1f}"/>')
    for k in (N - 1, N - 2):
        pts = " ".join(f"{X(x):.1f},{Y(z):.1f}" for x, z in slot_poly(k))
        d.add(f'<polygon class="slot" points="{pts}"/>')
        for rear in (True, False):
            t = T4
            cx, cz = tube_centre(k, t["D"], rear)
            d.add(f'<circle class="t4" cx="{X(cx):.1f}" cy="{Y(cz):.1f}" r="{t["D"] / 2 * S2:.1f}"/>')
    base = Y(za(N - 2) - LOW - 1.2) + 26
    for i, line in enumerate((f"slot {frac(W_S)} wide × {frac(L_S)} long, {ALPHA:g}° down toward the wall",
                              f"web {frac(WEB)} between slots; pitch {frac(PITCH_V)} up the rail",
                              "the rear tube rests on the slot's end",
                              "the front tube must come out first")):
        d.text(ox2, base + i * 18, line, "warn" if i == 3 else "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-rail.svg"), "Slotted rail, side view", EXTRA)


def plan():
    s = 11
    d = Drawing(int((ZONE_W + 24) * s), int(44 * s), 40, 80, s=s)
    d.text(d.w / 2, 24, "Plan: rails, cleat and the top-level tubes (looking down)", "h")
    d.rect(-4, -2, ZONE_W + 20, 0, "gray")
    for xs in range(0, int(ZONE_W) + 1, int(STUD_OC)):
        d.line(xs + 0.8, 0, xs + 0.8, DEPTH + 3, "stud")
    d.text(d.x(0.8), d.y(DEPTH + 4.5), f"studs probably {STUD_OC:g}″ on centre (find yours)", "n", "start")
    cl0 = (ZONE_W - CLEAT_L) / 2
    d.rect(cl0, 0, cl0 + CLEAT_L, CLEAT_T, "shelf")
    d.text(d.x(ZONE_W / 2), d.y(-0.8), f"wall (the {frac(CLEAT_L)} cleat, screwed to the studs, is the strip just below)", "n")
    xs2 = (X1_CENTRE, X1_CENTRE + RAIL_SPACING)
    for x in xs2:
        d.rect(x - BACKER_W / 2, CLEAT_T, x + BACKER_W / 2, CLEAT_T + PLY, "face")
        d.rect(x - PLY / 2, CLEAT_T + PLY, x + PLY / 2, DEPTH, "wood")
    k = N - 1
    for rear, label in ((True, "rear"), (False, "front")):
        cz_x = rail_x_to_wall(tube_centre(k, 3.0, rear)[0])
        t = T2 if (k % 2 == 0) else T4
        if rear:
            t = T4 if (k % 2 == 0) else T2
        r = t["D"] / 2
        d.rect(ZONE_W / 2 - t["L"] / 2, cz_x - r, ZONE_W / 2 + t["L"] / 2, cz_x + r, "t2" if t is T2 else "t4")
        d.text(d.x(ZONE_W / 2) , d.y(cz_x) + 4, f"{label} tube, {frac(t['L'])}", "n")
    d.rect(ZONE_W, 0, ZONE_W + 3.5, DEPTH + 2, "trim")
    d.rect(-4, 0, 0, DEPTH + 2, "gray")
    d.dim_v(0, DEPTH, d.x(-6), f"{frac(DEPTH)}", d.x(0))
    d.dim_h(0, ZONE_W, d.y(DEPTH + 7), f"{frac(ZONE_W)}", d.y(DEPTH + 2))
    # section through the cleat, enlarged
    S2 = 36
    ox, oy = d.x(0) + 60, d.y(DEPTH + 11.5)
    def P(x, y): return f"{ox + x * S2:.1f},{oy + y * S2:.1f}"
    d.add(f'<rect class="gray" x="{ox - 0.6 * S2:.1f}" y="{oy:.1f}" width="{0.6 * S2:.1f}" height="{4.4 * S2:.1f}"/>')
    d.add(f'<polygon class="shelf" points="{P(0, 0.95)} {P(CLEAT_T, 0.2)} {P(CLEAT_T, 1.95)} {P(0, 1.95)}"/>')
    d.add(f'<polygon class="pull" points="{P(CLEAT_T, 0.2)} {P(0, 0.95)} {P(0, -0.8)} {P(CLEAT_T, -0.8)}"/>')
    d.add(f'<rect class="face" x="{ox + CLEAT_T * S2:.1f}" y="{oy - 1.6 * S2:.1f}" width="{PLY * S2:.1f}" height="{5.4 * S2:.1f}"/>')
    d.text(ox + 3.0 * S2, oy + 0.1 * S2, "section through the French cleat", "t", "start")
    d.text(ox + 3.0 * S2, oy + 0.7 * S2, "light: wall cleat, screwed to the studs (its slope rises away from the wall)", "n", "start")
    d.text(ox + 3.0 * S2, oy + 1.2 * S2, "dark: backer cleat on the backer; gravity pulls it down the slope into the wall", "n", "start")
    d.text(ox + 3.0 * S2, oy + 1.7 * S2, "a bottom spacer of the same thickness keeps the backer plumb", "n", "start")
    d.save(os.path.join(OUT, "rod-tube-wall-rack-plan.svg"), "Plan of the rod-tube wall rack", EXTRA)


def report():
    print(f"Zone {ZONE_W:g} wide, {ZONE_Z0:g} to {TRACK_Z:g} up (est.); rail {Z_BOT:g} to {Z_TOP:g} = {H_RAIL:g} tall; top {TRACK_Z - Z_TOP:.2f} under the track")
    print(f"Slot {W_S:g} wide x {L_S:g} long at {ALPHA:g} deg; plate depth {D_R:g}; rack depth {DEPTH:.2f} from the wall")
    print(f"Pitch up the rail {PITCH_V:.3f} ({W_S + WEB:.2f} square to the floor); levels {N}; tubes {2 * N}")
    print(f"Slot mouth z range (level 1): {slot_poly(0)[1][1]:.2f} to {slot_poly(0)[2][1]:.2f}")
    print(f"Axis inner end z, level 1: {za(0):.2f}; top level highest point {za(N - 1) + HIGH:.2f}")
    print(f"Gap between tubes of neighbouring slots (3.00 dia): {pair_gap:.2f}")
    print(f"Top tube top {top_tube:.2f}; rear tube back {rear_back:.2f} from the wall; front tube front {front_tube_front:.2f}")
    print(f"Overhang beyond a rail: 4-piece {OVERHANG_4:.2f}, 2-piece {OVERHANG_2:.2f}; tube spare in zone {(ZONE_W - T2['L']) / 2:.2f} each end")
    print(f"Rail centre x1 range {X1_MIN:.2f} to {X1_MAX:.2f}; centred {X1_CENTRE:.2f}; left backer edge {X1_CENTRE - BACKER_W / 2:.2f}")
    print(f"Weights (est.): tubes {TUBES_LB:.0f} lb, rails {RAIL_LB:.1f}, cleat {CLEAT_LB:.1f}, total {TOTAL_LB:.0f}; lever {LEVER:.2f}\"; pull at the cleat {PULL_LB:.1f} lb;"
          f" {PER_SCREW_LB:.0f} lb per screw with {SCREWS_MIN} screws")
    print("Levels and tubes, rail height needed:")
    for n in range(3, N + 1):
        h = math.ceil((EDGE + LOW + (n - 1) * PITCH_V + HIGH + EDGE) * 4) / 4
        print(f"   {n} levels = {2 * n} tubes, rail {h:g}\" tall")
    print("Cut list:")
    for c in CUTS:
        print("  ", c)
    print("Bill of materials:")
    for item, q, c in BOM:
        print(f"   {q:>3} x ${c:5.2f}  {item}")
    print(f"   total ${BOM_TOTAL:.2f}")
    print(f"Domino {DOMINO[0]}x{DOMINO[1]} leaves {PLY - 10 / 25.4:.2f}\" of ply; 5x30 would leave {PLY - 15 / 25.4:.2f}\"")


def main():
    os.makedirs(OUT, exist_ok=True)
    layout()
    rail()
    plan()
    report()


if __name__ == "__main__":
    main()
