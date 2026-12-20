#!/usr/bin/env python3
"""SVG drawings for the shop-built fold-down outfeed table for a SawStop PCS (36" rail).

Usage: python3 tools/woodworking/outfeed_table_drawings.py
Writes public/static/woodworking/outfeed-table-*.svg and prints the numbers the page repeats.
Inches throughout. Edit the constants, re-run, then update the page's tables by hand.

Coordinates. X runs left to right as the operator sees the saw, Y runs from the operator's side
of the saw toward the outfeed (0 = front edge of the cast-iron table, 27 = its rear edge), Z is
up from the floor. The deck is built in its own frame: x across, u away from the hinge, v up from
the deck's underside plane (v = 0 is the underside, which is also the hinge-pin plane).

Idea. A plywood deck on a frame hangs from a hardwood ledger by a continuous hinge on the
undersides. The ledger is clamped to the saw's rear rail. Two telescoping legs fold into open
bays in the frame. Folded, the deck swings 90 degrees out and down and hangs behind the saw,
its top face outward and its underside (with the legs stowed) toward the cabinet.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- the saw (published where marked, otherwise estimated; measure yours) -----------------------
TABLE_Z = 34.0          # table-top height (SawStop lists 34 in overall height) (maker)
TABLE_D = 27.0          # cast-iron table depth, front to back (maker)
TABLE_T = 1.6           # table thickness at the edge (est.)
CAB = 19.375            # cabinet footprint, square (maker: 19 3/8 in)
WING_L, MAIN_W, WING_R = 12.5, 20.0, 24.0   # left wing (derived: 44 1/4 - 31 3/4), cast table, right wing (est.)
TABLE_W = WING_L + MAIN_W + WING_R
BLADE_X = WING_L + 10.5  # blade centerline from the table's left end (est.)
MITER_OFF = 5.5         # each miter slot's centerline from the blade (est.)
RAIL_BACK = TABLE_D + 0.125   # rear rail's back face, y (est.)
RAIL_H = 2.0            # rear rail height (est.)
RAIL_DROP = 1 / 16      # rail top below the table top (est.)
PORT_Y, PORT_Z, PORT_D = 26.5, 10.0, 4.0   # dust-port stub: how far back it reaches, its centre height, its OD (est.)
BASE_BAR_Y, BASE_BAR_TOP = 30.7, 2.0       # mobile base's rear bar: how far back it reaches, how tall (est.; forum report of 7.5 in past the cabinet)
CAB_Y0 = (TABLE_D - CAB) / 2               # cabinet centred front to back (est.)

# ---- the deck (chosen unless marked) -------------------------------------------------------------
DECK_W = 32.0           # across; SawStop's own is 31 3/4 (maker)
DECK_D = 29.0           # hinge pin to outer edge (chosen; limited by the folded drop, see asserts)
TOP_T = 0.75            # Baltic-birch top
FR_T, FR_H = 0.75, 1.5  # frame members, on edge: thickness x height
T = TOP_T + FR_H        # deck thickness, 2 1/4
FRONT_W = 1.5           # front rail (hinge side) 1 1/2 x 1 1/2
LEDGER_T = 1.5          # ledger, y direction
GAP = 3 / 16            # ledger to deck, the hinge knuckle sits in it
DECK_X0 = BLADE_X - 11  # deck's left edge from the table's left end (chosen: 11 in left of the blade, 21 in right)
BAY_W = 3.0             # open bay for each leg
LEG_W, LEG_T = 2.5, 0.75   # leg bars (A and B), width across x, thickness
LEG_LEN = 24.0          # each bar below the pivot (bar A also carries the 3/8 in pivot end above it)
PIVOT_U_FROM_END = 2.0  # leg pivot bolt, from the deck's outer edge
PIVOT_V = 1.125         # pivot height in the frame: centre of bar A when stowed
FOOT_NOM = 1.5          # bar B's bottom to the floor: foot block, insert nut and leveler (est.)
OV_MIN, OV_MAX = 12.0, 24.0   # bars' overlap range: 12 in for the tallest, 24 in = fully nested for storage
BOLT_GAP = 6.0          # spacing of the two bolts joining A and B
GROOVE_W, GROOVE_D = 1.25, 0.5   # miter-bar relief routed in the top face: 1 1/4 wide (as Popular Woodworking), 1/2 deep (bar is 3/8)

# ---- derived -------------------------------------------------------------------------------------
Z_TOP = TABLE_Z - 1 / 16
Z_UNDER = Z_TOP - T                      # underside plane = hinge-pin plane
YP = RAIL_BACK + LEDGER_T + GAP / 2      # hinge pin, y
LEDGER_Y1 = RAIL_BACK + LEDGER_T
DECK_Y0 = YP + GAP / 2                   # deck's front edge
DECK_Y1 = YP + DECK_D
PIV_U = DECK_D - PIVOT_U_FROM_END
Z_PIV = Z_UNDER + PIVOT_V
LEG_BAR_TOTAL = Z_PIV - FOOT_NOM         # A + B - overlap
OV_NOM = 2 * LEG_LEN - LEG_BAR_TOTAL
SLOT_LEN = BOLT_GAP + (OV_MAX - OV_MIN) + 0.375
A_HOLES = (14.0, 14.0 + BOLT_GAP)        # bolt holes in A, from the pivot (checked: inside the overlap at OV_MIN)
FOLD_BOTTOM = Z_UNDER - DECK_D           # lowest point of the folded deck
FOLD_FACE_IN = YP                        # folded deck's inner face (legs flush with it), y
FOLD_FACE_OUT = YP + T
LEFT_X = DECK_X0 + BAY_W / 2 + FR_T / 2  # left leg centre, world x
RIGHT_X = DECK_X0 + DECK_W - (BAY_W / 2 + FR_T / 2)
MITER_X = (DECK_X0 - 0, BLADE_X - MITER_OFF, BLADE_X + MITER_OFF)


def frac(v):
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s


# ---- frame layout, deck-local (x across, u away from hinge) ---------------------------------------
U_IN0, U_IN1 = FRONT_W, DECK_D - FR_T          # the span the long members run between
RIB_LEN = U_IN1 - U_IN0
bay_l = (FR_T, FR_T + BAY_W)                   # left leg bay, x
bay_r = (DECK_W - FR_T - BAY_W, DECK_W - FR_T)
wall_l = (bay_l[1], bay_l[1] + FR_T)           # rib on the bay's inner side
wall_r = (bay_r[0] - FR_T, bay_r[0])
span0, span1 = wall_l[1], wall_r[0]
n_cen = 2
cen_gap = (span1 - span0 - n_cen * FR_T) / (n_cen + 1)
cen_ribs = [(span0 + cen_gap * (i + 1) + FR_T * i, span0 + cen_gap * (i + 1) + FR_T * (i + 1)) for i in range(n_cen)]
CROSS_U = (U_IN0 + U_IN1) / 2 - FR_T / 2
longs = [(0, FR_T), wall_l, *cen_ribs, wall_r, (DECK_W - FR_T, DECK_W)]   # side rails, bay walls, centre ribs
miter_local = [BLADE_X - MITER_OFF - DECK_X0, BLADE_X + MITER_OFF - DECK_X0]
STOP_U = (PIV_U + LEG_T / 2, DECK_D - FR_T)    # stop block, behind the leg

# ---- checks --------------------------------------------------------------------------------------
assert abs(sum(b - a for a, b in [(0, FR_T), bay_l, wall_l, *cen_ribs, wall_r, bay_r, (DECK_W - FR_T, DECK_W)]) +
           cen_gap * (n_cen + 1) - DECK_W) < 1e-9, "frame members and gaps must add to the width"
assert LEG_W < BAY_W - 0.2, "leg must fit its bay with a little slack"
assert BLADE_X - DECK_X0 == 11 and DECK_X0 + DECK_W <= TABLE_W, "deck must stay inside the saw's rear rail length"
assert GROOVE_D < TOP_T and GROOVE_D < FRONT_W and GROOVE_D < FR_H, "relief must leave wood in the top, front rail and ledger"
assert LEG_LEN - 2.0 > 0 and A_HOLES[1] + 0.19 <= LEG_LEN and A_HOLES[0] - 0.19 >= LEG_LEN - OV_MIN, \
    "bolt holes must lie inside the overlap at the shortest setting"
assert OV_MIN <= OV_NOM <= OV_MAX - 4, "nominal leg length must sit in the middle of the adjustment"
assert 2 * LEG_LEN - OV_MAX <= PIV_U - U_IN0 + 0.1 or LEG_LEN <= PIV_U - U_IN0 + 0.1, "stowed leg must clear the front rail"
assert PIV_U - LEG_LEN >= U_IN0 + 1.0, "stowed leg end must clear the front rail by an inch"
assert STOP_U[1] > STOP_U[0], "no room for the stop block"
assert FOLD_BOTTOM - BASE_BAR_TOP >= 0.5, "folded deck would hit the mobile base's rear bar"
assert PORT_Y + 0.5 <= FOLD_FACE_IN, "folded deck would hit the dust port"
assert FOLD_FACE_IN > CAB_Y0 + CAB + 1.0, "folded deck too close to the cabinet back"
# the swing: every corner of the deck, over 0-90 degrees, must stay clear of the table edge, rail and ledger
for k in range(0, 91):
    th = math.radians(k)
    for (u, v) in [(GAP / 2, 0), (GAP / 2, T), (DECK_D, 0), (DECK_D, T)]:
        y = YP + u * math.cos(th) + v * math.sin(th)
        z = Z_UNDER - u * math.sin(th) + v * math.cos(th)
        assert not (y < LEDGER_Y1 + GAP / 2 - 1e-9 and z > Z_UNDER - 1e-9) or k == 0, f"deck corner hits the ledger at {k} degrees"
assert (Z_TOP - TABLE_Z) < 0 and Z_TOP - RAIL_DROP > 0


# ---- numbers for the page ---------------------------------------------------------------------------
def numbers():
    vol_ply = DECK_W * DECK_D * TOP_T
    n_long_mem = len(longs)
    vol_fr = (FRONT_W * FRONT_W * DECK_W + FR_T * FR_H * DECK_W +
              n_long_mem * FR_T * FR_H * RIB_LEN + 3 * FR_T * FR_H * ((span1 - span0 - n_cen * FR_T) / 3) +
              2 * (STOP_U[1] - STOP_U[0]) * FR_H * BAY_W)
    vol_legs = 4 * LEG_LEN * LEG_W * LEG_T
    vol_led = LEDGER_T * T * DECK_W
    w = lambda cu, d: cu * d / 1728     # in^3 and lb/ft^3
    wt = {"top": w(vol_ply, 41), "frame": w(vol_fr, 47), "legs": w(vol_legs, 47), "ledger": w(vol_led, 47)}
    # midspan stiffness: top plane + ribs as a T-section, simply supported hinge to legs
    L = PIV_U
    E_ply, E_oak = 1.0e6, 1.5e6
    b_ply = DECK_W
    ribs_w = len(longs) * FR_T
    A1, A2 = b_ply * TOP_T * E_ply, ribs_w * FR_H * E_oak
    y1, y2 = FR_H + TOP_T / 2, FR_H / 2
    yn = (A1 * y1 + A2 * y2) / (A1 + A2)
    EI = (E_ply * (b_ply * TOP_T ** 3 / 12) + A1 * (y1 - yn) ** 2 + E_oak * (ribs_w * FR_H ** 3 / 12) + A2 * (y2 - yn) ** 2)
    P = 100.0
    defl = P * L ** 3 / (48 * EI)
    return wt, defl, EI


def report():
    wt, defl, EI = numbers()
    print(f"deck top z {Z_TOP:.4f}  underside/hinge plane z {Z_UNDER:.4f}  hinge pin y {YP:.4f}  deck y {DECK_Y0:.4f}..{DECK_Y1:.4f}")
    print(f"table edge y {TABLE_D}  ledger y {RAIL_BACK}..{LEDGER_Y1}  gap table edge to deck front {DECK_Y0 - TABLE_D:.3f}")
    print(f"deck x {DECK_X0:.2f}..{DECK_X0 + DECK_W:.2f} on a {TABLE_W:.1f} in table; blade x {BLADE_X}; support behind blade "
          f"{DECK_Y1 - 12.0:.1f} in (blade about 12 in from front)")
    print(f"leg: pivot z {Z_PIV:.4f}, bars A+B - overlap = {LEG_BAR_TOTAL:.3f}; nominal overlap {OV_NOM:.2f} (range {OV_MIN}-{OV_MAX}); "
          f"slot {SLOT_LEN:.3f}; holes at {A_HOLES}")
    print(f"folded: bottom z {FOLD_BOTTOM:.3f} (base bar top {BASE_BAR_TOP}) -> {FOLD_BOTTOM - BASE_BAR_TOP:.2f} clear; "
          f"inner face y {FOLD_FACE_IN:.3f}, outer {FOLD_FACE_OUT:.3f}; port stub to {PORT_Y} -> {FOLD_FACE_IN - PORT_Y:.2f} clear; "
          f"cabinet back {CAB_Y0 + CAB:.2f}")
    print(f"frame: cen gap {cen_gap:.4f}  ribs {[(round(a,3), round(b,3)) for a,b in cen_ribs]}  cross rib u {CROSS_U:.3f}  RIB_LEN {RIB_LEN}")
    print(f"miter relief centres (deck x): {[round(m, 3) for m in miter_local]}")
    print(f"weights lb: {{k: round(v,1) for k,v in wt.items()}} -> " + str({k: round(v, 1) for k, v in wt.items()}) +
          f"  total about {sum(wt.values()):.0f} lb before hardware")
    print(f"midspan deflection at 100 lb point load: {defl:.4f} in  (EI {EI:.3e})")


# =====================================================================================================
# drawings
# =====================================================================================================
EXTRA = """
<style>
  .iron{fill:#cfd3d8;stroke:#4b5560;stroke-width:1.2}
  .cabn{fill:#3a3f46;stroke:#1b1e22;stroke-width:1.2}
  .steel{fill:#9aa4ad;stroke:#4b5560;stroke-width:1.1}
  .ply{fill:#f1dcb3;stroke:#4a3320;stroke-width:1.2}
  .oak{fill:#e0b87c;stroke:#4a3320;stroke-width:1.2}
  .oak2{fill:#c99a5d;stroke:#4a3320;stroke-width:1.2}
  .leg2{fill:#d9a96a;stroke:#4a3320;stroke-width:1.2}
  .ghost{fill:none;stroke:#8a9099;stroke-width:1;stroke-dasharray:6 4}
  .arc{fill:none;stroke:#b3402a;stroke-width:1.3;stroke-dasharray:7 4}
  .base{fill:#555b63;stroke:#222;stroke-width:1.1}
  .port{fill:#8d9298;stroke:#333;stroke-width:1}
  .warn{font:600 11px 'Helvetica Neue',Arial,sans-serif;fill:#b3402a}
  .hinge{fill:#6e757d;stroke:#222;stroke-width:1}
  .cut{fill:#2b1a0f;stroke:none}
  .bay{fill:#f6ead0;stroke:#4a3320;stroke-width:.8;stroke-dasharray:3 2}
  .clamp{fill:#444b53;stroke:#111;stroke-width:1}
</style>
"""


def R(d, x0, x1, r0, r1, cls):
    """Rectangle from x range and row range (Drawing.rect wants x1, y1, x2, y2)."""
    d.rect(x0, r0, x1, r1, cls)


def save(d, name, title):
    d.save(os.path.join(OUT, name), title, EXTRA)


# ---------------------------------------------------------------- perspective ---------------------
class Persp:
    """Pinhole camera, boxes, painter's algorithm. Boxes are axis-aligned (a deck rotated 90 degrees stays one)."""
    LIGHT = (-0.35, 0.45, 0.82)

    def __init__(self, w, h, eye, target, focal):
        self.w, self.h = w, h
        self.E = eye
        f = [t - e for t, e in zip(target, eye)]
        n = math.sqrt(sum(c * c for c in f))
        self.f = [c / n for c in f]
        up = (0, 0, 1)
        r = (self.f[1] * up[2] - self.f[2] * up[1], self.f[2] * up[0] - self.f[0] * up[2], self.f[0] * up[1] - self.f[1] * up[0])
        n = math.sqrt(sum(c * c for c in r))
        self.r = [c / n for c in r]
        self.u = (self.r[1] * self.f[2] - self.r[2] * self.f[1], self.r[2] * self.f[0] - self.r[0] * self.f[2],
                  self.r[0] * self.f[1] - self.r[1] * self.f[0])
        self.k = focal
        self.items = []
        self.notes = []

    def P(self, p):
        v = [a - b for a, b in zip(p, self.E)]
        z = sum(a * b for a, b in zip(v, self.f))
        x = sum(a * b for a, b in zip(v, self.r))
        y = sum(a * b for a, b in zip(v, self.u))
        return (self.w / 2 + self.k * x / z, self.h * 0.52 - self.k * y / z)

    @staticmethod
    def shade(hexc, f):
        c = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
        return "#%02x%02x%02x" % tuple(max(0, min(255, int(v * f))) for v in c)

    def box(self, x0, x1, y0, y1, z0, z1, color, bias=0.0, stroke="#2a2018", sw=0.9, tiles=(1, 1, 1), decals=(), skip=()):
        """Axis-aligned box. Big ones are cut into tiles so the painter's order holds; `decals` are
        (x0, x1, y0, y1, color) rectangles laid on the top face and sorted with the tile that carries them."""
        nx, ny, nz = (tuple(tiles) + (1,))[:3]
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    a0, a1 = x0 + (x1 - x0) * i / nx, x0 + (x1 - x0) * (i + 1) / nx
                    b0, b1 = y0 + (y1 - y0) * j / ny, y0 + (y1 - y0) * (j + 1) / ny
                    c0, c1 = z0 + (z1 - z0) * k / nz, z0 + (z1 - z0) * (k + 1) / nz
                    tiled = nx * ny * nz > 1
                    self._box(a0, a1, b0, b1, c0, c1, color, bias, "#8a7f72" if tiled else stroke, 0.35 if tiled else sw, decals, skip)

    def _box(self, x0, x1, y0, y1, z0, z1, color, bias, stroke, sw, decals, skip=()):
        cx, cy, cz = (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2
        dist = math.dist((cx, cy, cz), self.E) + bias
        faces = [((1, 0, 0), [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)]),
                 ((-1, 0, 0), [(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)]),
                 ((0, 1, 0), [(x0, y1, z0), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0)]),
                 ((0, -1, 0), [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)]),
                 ((0, 0, 1), [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]),
                 ((0, 0, -1), [(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)])]
        out = []
        names = {(1, 0, 0): "+x", (-1, 0, 0): "-x", (0, 1, 0): "+y", (0, -1, 0): "-y", (0, 0, 1): "+z", (0, 0, -1): "-z"}
        for nrm, vs in faces:
            if names[nrm] in skip:
                continue
            fc = [sum(v[i] for v in vs) / 4 for i in range(3)]
            if sum(nrm[i] * (self.E[i] - fc[i]) for i in range(3)) <= 0:
                continue
            lam = max(0.0, sum(nrm[i] * self.LIGHT[i] for i in range(3)))
            pts = " ".join("%.1f,%.1f" % self.P(v) for v in vs)
            out.append(f'<polygon points="{pts}" fill="{self.shade(color, 0.62 + 0.5 * lam)}" stroke="{stroke}" '
                       f'stroke-width="{sw}" stroke-linejoin="round"/>')
        if self.E[2] > z1 and "+z" not in skip:
            for (dx0, dx1, dy0, dy1, dc) in decals:
                ax0, ax1, ay0, ay1 = max(dx0, x0), min(dx1, x1), max(dy0, y0), min(dy1, y1)
                if ax1 - ax0 > 1e-9 and ay1 - ay0 > 1e-9:
                    q = [(ax0, ay0), (ax1, ay0), (ax1, ay1), (ax0, ay1)]
                    pts = " ".join("%.1f,%.1f" % self.P((qx, qy, z1 + 0.01)) for qx, qy in q)
                    out.append(f'<polygon points="{pts}" fill="{dc}" stroke="none"/>')
        self.items.append((dist, "".join(out)))

    def ground(self, x0, x1, y0, y1, color="#eef0f2"):
        pts = " ".join("%.1f,%.1f" % self.P((x, y, 0)) for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
        self.items.append((1e9, f'<polygon points="{pts}" fill="{color}" stroke="#c5cad0" stroke-width="1"/>'))

    def label(self, p, text, dx, dy, anchor="start", cls="n"):
        a, b = self.P(p)
        self.notes.append(f'<line class="ext" x1="{a:.1f}" y1="{b:.1f}" x2="{a + dx:.1f}" y2="{b + dy:.1f}"/>'
                          f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.4" fill="#1f5fa8"/>'
                          f'<text class="{cls}" x="{a + dx + (4 if anchor == "start" else -4):.1f}" y="{b + dy + 4:.1f}" '
                          f'text-anchor="{anchor}">{text}</text>')

    def save(self, name, title, extra_notes=()):
        body = "".join(s for _, s in sorted(self.items, key=lambda t: -t[0]))
        d = Drawing(self.w, self.h, 0, 0)
        d.add(body)
        for n in self.notes:
            d.add(n)
        for n in extra_notes:
            d.add(n)
        save(d, name, title)


def saw_parts(pp, show_blade=True):
    """The saw, as plain boxes: base, cabinet, table, rail, blade, miter slots, dust port."""
    cab_x0 = WING_L + (MAIN_W - CAB) / 2
    for (x0, x1, y0, y1) in [(7, 38, -2.0, 2.0), (7, 38, 26.0, BASE_BAR_Y), (7, 11, -2.0, BASE_BAR_Y), (34, 38, -2.0, BASE_BAR_Y)]:
        pp.box(x0, x1, y0, y1, 0.9, BASE_BAR_TOP, "#555b63", tiles=(3, 1))
    for (cx, cy) in [(7, -2), (38, -2), (7, BASE_BAR_Y), (38, BASE_BAR_Y)]:
        pp.box(cx - 1.5, cx + 1.5, cy - 1.5, cy + 1.5, 0, 0.9, "#c0392b")
    pp.box(cab_x0, cab_x0 + CAB, CAB_Y0, CAB_Y0 + CAB, BASE_BAR_TOP, TABLE_Z - TABLE_T, "#3a3f46", tiles=(2, 2, 2), skip=("+z",))
    pp.box(cab_x0 + 2.0, cab_x0 + 2.0 + PORT_D, CAB_Y0 + CAB, PORT_Y, PORT_Z - PORT_D / 2, PORT_Z + PORT_D / 2, "#8d9298")
    decals = [(BLADE_X + m - 0.375, BLADE_X + m + 0.375, 0, TABLE_D, "#30343a") for m in (-MITER_OFF, MITER_OFF)]
    decals.append((BLADE_X - 2.5, BLADE_X + 2.5, 8.5, 17.5, "#30343a"))
    pp.box(0, TABLE_W, 0, TABLE_D, TABLE_Z - TABLE_T, TABLE_Z, "#cfd3d8", tiles=(6, 3), decals=decals)
    pp.box(0, TABLE_W, TABLE_D, RAIL_BACK, TABLE_Z - RAIL_DROP - RAIL_H, TABLE_Z - RAIL_DROP, "#9aa4ad", tiles=(8, 1))
    if show_blade:
        pp.box(BLADE_X - 0.06, BLADE_X + 0.06, 8.5, 17.5, TABLE_Z, TABLE_Z + 3.0, "#b9bec4", sw=0.4)


def _groove_decals(y0, y1):
    return [(DECK_X0 + m - GROOVE_W / 2, DECK_X0 + m + GROOVE_W / 2, y0, y1, "#2b1a0f") for m in miter_local]


def clamps(pp):
    for cx in (3.0, 10.0, DECK_W - 10.0, DECK_W - 3.0):
        pp.box(DECK_X0 + cx - 0.75, DECK_X0 + cx + 0.75, RAIL_BACK - 2.0, LEDGER_Y1, Z_UNDER - 1.1, Z_UNDER, "#444b53")


def deck_open_boxes(pp):
    """Deck, ledger, hinge, clamps and deployed legs in the open position."""
    x0 = DECK_X0
    clamps(pp)
    pp.box(x0, x0 + DECK_W, RAIL_BACK, LEDGER_Y1, Z_UNDER, Z_TOP, "#c99a5d", tiles=(4, 1), decals=_groove_decals(RAIL_BACK, LEDGER_Y1))
    pp.box(x0 + 0.5, x0 + DECK_W - 0.5, YP - 1.5, YP + 1.5, Z_UNDER - 0.08, Z_UNDER, "#6e757d", skip=("+z",))
    for cx in (LEFT_X, RIGHT_X):   # legs, deployed: A toward the saw, B behind it
        yA0, yA1 = YP + PIV_U - LEG_T / 2, YP + PIV_U + LEG_T / 2
        top_b = Z_PIV - (LEG_LEN - OV_NOM)
        foot_top = top_b - LEG_LEN
        pp.box(cx - LEG_W / 2, cx + LEG_W / 2, yA0, yA1, Z_PIV - LEG_LEN, Z_PIV + 0.375, "#d9a96a", tiles=(1, 1, 3))
        pp.box(cx - LEG_W / 2, cx + LEG_W / 2, yA1, yA1 + LEG_T, foot_top, top_b, "#c99a5d", tiles=(1, 1, 3))
        pp.box(cx - LEG_W / 2, cx + LEG_W / 2, yA0, yA1 + LEG_T, foot_top - FOOT_NOM + 0.6, foot_top, "#8a6a42")
        pp.box(cx - 0.4, cx + 0.4, yA0 + 0.3, yA1 + LEG_T - 0.3, 0.0, foot_top - FOOT_NOM + 0.6, "#555b63")
    pp.box(x0, x0 + DECK_W, DECK_Y0, DECK_Y1, Z_UNDER, Z_TOP - TOP_T, "#e0b87c", tiles=(2, 2), skip=("+z", "-z"))
    pp.box(x0, x0 + DECK_W, DECK_Y0, DECK_Y1, Z_TOP - TOP_T, Z_TOP, "#f1dcb3", tiles=(4, 4), decals=_groove_decals(DECK_Y0, DECK_Y1))


def deck_folded_boxes(pp):
    """Same parts after a 90 degree swing: (u, v) -> (y = YP + v, z = Z_UNDER - u). Top ply faces outward."""
    x0 = DECK_X0
    clamps(pp)
    pp.box(x0, x0 + DECK_W, RAIL_BACK, LEDGER_Y1, Z_UNDER, Z_TOP, "#c99a5d", tiles=(4, 1), decals=_groove_decals(RAIL_BACK, LEDGER_Y1))
    pp.box(x0 + 0.5, x0 + DECK_W - 0.5, YP - 0.1, YP + 1.0, Z_UNDER - 0.08, Z_UNDER + 0.0, "#6e757d")
    pp.box(x0, x0 + DECK_W, YP, YP + FR_H, Z_UNDER - DECK_D, Z_UNDER, "#e0b87c", tiles=(2, 1, 4), skip=("+y", "-y"))
    # the outer face of the folded top: grooves are vertical strips here
    pp.box(x0, x0 + DECK_W, YP + FR_H, YP + T, Z_UNDER - DECK_D, Z_UNDER, "#f1dcb3", tiles=(4, 1, 4))
    for m in miter_local:
        pp.box(x0 + m - GROOVE_W / 2, x0 + m + GROOVE_W / 2, YP + T, YP + T + 0.03, Z_UNDER - DECK_D, Z_UNDER, "#2b1a0f", sw=0.2, tiles=(1, 1, 4))


CAM = ((-48, 112, 84), (28, 40, 20), 1080)


def persp_open():
    pp = Persp(1100, 820, *CAM)
    pp.ground(-30, 95, -20, 85)
    saw_parts(pp)
    deck_open_boxes(pp)
    pp.label((DECK_X0 + DECK_W - 4, DECK_Y1 - 6, Z_TOP), f"deck {frac(DECK_W)} × {frac(DECK_D)}, top {frac(TABLE_Z - Z_TOP)} below the saw table", 360, -250, "end", "t")
    pp.label((DECK_X0 + 16, YP + 0.2, Z_TOP), f"continuous hinge, pin {frac(Z_UNDER)} off the floor", -250, -190, "end", "n")
    pp.label((DECK_X0 + 4, (RAIL_BACK + LEDGER_Y1) / 2, Z_TOP), "ledger 1½ × 2¼ on the rear rail", -30, -225, "end", "n")
    pp.label((DECK_X0 + 3.0, RAIL_BACK - 1.2, Z_UNDER - 0.5), "rail clamp, four stations", -170, -60, "end", "n")
    pp.label((LEFT_X, YP + PIV_U + 1.2, 16), "leg: two slotted, bolted bars; leveling foot", 190, 70, "start", "n")
    pp.label((DECK_X0 + miter_local[0], DECK_Y1 - 3, Z_TOP), "miter-bar relief, 1¼″ wide", -170, 40, "end", "n")
    pp.label((BLADE_X, 13, TABLE_Z + 1.5), "blade", 70, -90, "start", "n")
    pp.label((WING_L + 6, CAB_Y0 + CAB + 1.5, PORT_Z), "dust-port stub", -150, 60, "end", "n")
    pp.save("outfeed-table-persp-open.svg", "Perspective view of the outfeed table open, from behind the saw")


def persp_folded():
    pp = Persp(1100, 820, *CAM)
    pp.ground(-30, 95, -20, 85)
    saw_parts(pp)
    deck_folded_boxes(pp)
    pp.label((DECK_X0 + 2, YP + T, Z_UNDER - 10), f"folded: top face out, {frac(DECK_D)} drop", -60, -70, "end", "t")
    pp.label((DECK_X0 + DECK_W / 2, YP + T, FOLD_BOTTOM + 0.1), f"lowest edge {frac(FOLD_BOTTOM)} off the floor", 150, 95, "start", "n")
    pp.label((DECK_X0 + 6, (RAIL_BACK + LEDGER_Y1) / 2, Z_TOP), "ledger and clamps stay on the rail", -100, -150, "end", "n")
    pp.label((WING_L + 6, CAB_Y0 + CAB + 1.5, PORT_Z), "dust-port stub (check your hose)", -140, 80, "end", "n")
    pp.label((8, BASE_BAR_Y - 1, 1.5), "mobile-base rear bar (est.)", -130, 30, "end", "n")
    pp.save("outfeed-table-persp-folded.svg", "Perspective view of the outfeed table folded down behind the saw")


# ---------------------------------------------------------------- side views ----------------------
class Side(Drawing):
    """x = Y of the saw (operator at the left), rows = height from the floor; zr(z) turns a height into a row coordinate."""
    ZMAX = 38.0

    def zr(self, z):
        return self.ZMAX - z

    def P(self, y, z):
        return self.x(y), self.y(self.zr(z))


def note(d, fy, fz, ty, tz, text, anchor="start", cls="n"):
    """Leader from a feature (y, z in inches) to text placed at (ty, tz) in inches."""
    (a, b), (c, e) = d.P(fy, fz), d.P(ty, tz)
    d.add(f'<line class="ext" x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{e:.1f}"/><circle cx="{a:.1f}" cy="{b:.1f}" r="2.2" fill="#1f5fa8"/>')
    d.text(c + (4 if anchor == "start" else -4 if anchor == "end" else 0), e + 4, text, cls, anchor)


def side_common(d):
    z = d.zr
    d.add(f'<line class="floor" x1="{d.x(-6):.1f}" y1="{d.y(z(0)):.1f}" x2="{d.x(66):.1f}" y2="{d.y(z(0)):.1f}"/>')
    R(d, 26.0, BASE_BAR_Y, z(BASE_BAR_TOP), z(0.9), "base")
    R(d, -2.0, 2.0, z(BASE_BAR_TOP), z(0.9), "base")
    R(d, CAB_Y0, CAB_Y0 + CAB, z(TABLE_Z - TABLE_T), z(BASE_BAR_TOP), "cabn")
    R(d, CAB_Y0 + CAB, PORT_Y, z(PORT_Z + PORT_D / 2), z(PORT_Z - PORT_D / 2), "port")
    R(d, 0, TABLE_D, z(TABLE_Z), z(TABLE_Z - TABLE_T), "iron")
    R(d, TABLE_D, RAIL_BACK, z(TABLE_Z - RAIL_DROP), z(TABLE_Z - RAIL_DROP - RAIL_H), "steel")
    R(d, RAIL_BACK, LEDGER_Y1, z(Z_TOP), z(Z_UNDER), "oak2")
    R(d, RAIL_BACK - 2.0, RAIL_BACK + 0.5, z(Z_UNDER), z(Z_UNDER - 1.1), "clamp")
    d.add(f'<text class="n" x="{d.x(CAB_Y0 + CAB / 2):.1f}" y="{d.y(z(18)):.1f}" text-anchor="middle" style="fill:#d6dade">cabinet</text>')


def side_open():
    d = Side(1000, 700, 60, 95, s=14)
    side_common(d)
    z = d.zr
    R(d, DECK_Y0, DECK_Y1, z(Z_TOP), z(Z_TOP - TOP_T), "ply")
    R(d, DECK_Y0, DECK_Y0 + FRONT_W, z(Z_UNDER + FR_H), z(Z_UNDER), "oak")
    R(d, DECK_Y0 + FRONT_W, DECK_Y1 - FR_T, z(Z_UNDER + FR_H), z(Z_UNDER), "oak")
    R(d, DECK_Y1 - FR_T, DECK_Y1, z(Z_UNDER + FR_H), z(Z_UNDER), "oak2")
    R(d, YP - 1.5, YP + 1.5, z(Z_UNDER), z(Z_UNDER - 0.08), "hinge")
    yA0 = YP + PIV_U - LEG_T / 2
    top_b = Z_PIV - (LEG_LEN - OV_NOM)
    R(d, YP + STOP_U[0], YP + STOP_U[1], z(Z_UNDER + FR_H), z(Z_UNDER), "oak2")
    R(d, yA0, yA0 + LEG_T, z(Z_PIV + 0.375), z(Z_PIV - LEG_LEN), "leg2")
    R(d, yA0 + LEG_T, yA0 + 2 * LEG_T, z(top_b), z(top_b - LEG_LEN), "oak")
    R(d, yA0, yA0 + 2 * LEG_T, z(top_b - LEG_LEN), z(top_b - LEG_LEN - 0.75), "oak2")
    R(d, yA0 + 0.6, yA0 + 2 * LEG_T - 0.6, z(top_b - LEG_LEN - 0.75), z(0), "steel")
    d.add(f'<circle cx="{d.x(YP + PIV_U):.1f}" cy="{d.y(z(Z_PIV)):.1f}" r="3" fill="#111"/>')
    # dimensions
    d.dim_v(z(TABLE_Z), z(0), d.x(-3.2), f"{frac(TABLE_Z)} to the saw table", pxo=d.x(0))
    d.dim_v(z(Z_TOP), z(Z_UNDER), d.x(DECK_Y1 + 3), f"{frac(T)}", pxo=d.x(DECK_Y1), left=False)
    d.dim_h(DECK_Y0, DECK_Y1, d.y(z(Z_TOP)) - 62, f"deck {frac(DECK_D)}", pyo=d.y(z(Z_TOP)))
    d.dim_h(0, TABLE_D, d.y(z(TABLE_Z)) - 42, f"saw table {frac(TABLE_D)}", pyo=d.y(z(TABLE_Z)))
    d.dim_h(TABLE_D, DECK_Y0, d.y(z(Z_TOP)) - 22, "", pyo=d.y(z(Z_TOP)))
    d.text(d.x(TABLE_D + 0.4), d.y(z(Z_TOP)) - 28, f"gap {frac(DECK_Y0 - TABLE_D)}", "t", "middle")
    d.dim_v(z(Z_PIV), z(0), d.x(YP + PIV_U + 4.0), f"pivot to floor {frac(Z_PIV)}", pxo=d.x(YP + PIV_U + 1.2), left=False)
    # notes, set in the white space under the deck
    note(d, YP + 4, Z_UNDER - 0.04, 31.0, 26.5, "continuous hinge, pin in the underside plane")
    note(d, YP + 9, Z_UNDER + 0.7, 31.0, 24.0, f"frame ribs {frac(FR_T)} × {frac(FR_H)} on edge")
    note(d, YP + 12, Z_TOP - TOP_T / 2, 31.0, 21.5, f"{frac(TOP_T)} Baltic-birch top, glued and screwed down")
    note(d, YP + PIV_U - 0.2, Z_PIV, YP + PIV_U - 5, 30.0, "leg pivot bolt, ⅜″", "end")
    note(d, YP + PIV_U - 0.2, 17, YP + PIV_U - 3, 17, "leg bar A (pivot) over bar B (foot)", "end")
    note(d, YP + PIV_U + 0.4, 0.6, YP + PIV_U - 3, 3.0, "leveling foot, ±½″", "end")
    note(d, RAIL_BACK - 1, Z_UNDER - 0.7, 24.8, 22.5, "rail clamp", "start")
    note(d, RAIL_BACK + 0.06, Z_TOP - 1.0, 35.0, 36.9, "rear rail (est. profile)", "start")
    d.text(d.w / 2, 24, "Side view, open: a section through a centre rib and the left leg", "h")
    save(d, "outfeed-table-side-open.svg", "Side view of the outfeed table in use")


def side_folded():
    d = Side(1000, 700, 60, 95, s=14)
    side_common(d)
    z = d.zr
    # folded deck: (u, v) -> (YP + v, Z_UNDER - u): the top ply is outermost
    R(d, YP + FR_H, YP + T, z(Z_UNDER), z(Z_UNDER - DECK_D), "ply")
    R(d, YP, YP + FR_H, z(Z_UNDER), z(Z_UNDER - FRONT_W), "oak")
    R(d, YP, YP + FR_H, z(Z_UNDER - FRONT_W), z(Z_UNDER - DECK_D + FR_T), "oak")
    R(d, YP, YP + FR_H, z(Z_UNDER - DECK_D + FR_T), z(Z_UNDER - DECK_D), "oak2")
    for ang in (0, 45):
        th = math.radians(ang)
        pts = [(YP + u * math.cos(th) + v * math.sin(th), Z_UNDER - u * math.sin(th) + v * math.cos(th))
               for (u, v) in [(GAP / 2, 0), (DECK_D, 0), (DECK_D, T), (GAP / 2, T)]]
        d.add('<polygon class="ghost" points="' + " ".join(f"{d.x(a):.1f},{d.y(z(b)):.1f}" for a, b in pts) + '"/>')
    pts = [(YP + DECK_D * math.cos(math.radians(a)), Z_UNDER - DECK_D * math.sin(math.radians(a))) for a in range(0, 91, 5)]
    d.add('<polyline class="arc" points="' + " ".join(f"{d.x(a):.1f},{d.y(z(b)):.1f}" for a, b in pts) + '"/>')
    d.add(f'<circle cx="{d.x(YP):.1f}" cy="{d.y(z(Z_UNDER)):.1f}" r="3.2" fill="#111"/>')
    # dimensions
    d.dim_v(z(FOLD_BOTTOM), z(0), d.x(YP + T + 1.6), "", pxo=d.x(YP + T))
    d.dim_h(PORT_Y, FOLD_FACE_IN, d.y(z(PORT_Z - 3.6)), "", pyo=d.y(z(PORT_Z - PORT_D / 2)))
    d.dim_h(CAB_Y0 + CAB, FOLD_FACE_IN, d.y(z(24)), "", pyo=d.y(z(24)))
    note(d, (PORT_Y + FOLD_FACE_IN) / 2, PORT_Z - 3.6, 34.5, 6.2, f"{frac(FOLD_FACE_IN - PORT_Y)} to the dust-port stub (est.): check your hose")
    note(d, (CAB_Y0 + CAB + FOLD_FACE_IN) / 2, 24, 34.5, 24.0, f"{frac(FOLD_FACE_IN - CAB_Y0 - CAB)} from the cabinet back to the folded deck")
    note(d, YP + FR_H / 2 + 0.2, 14, 34.5, 19.5, "underside, with the legs stowed, faces the saw")
    note(d, YP + T, 11, 34.5, 14.5, "top face outward")
    d.text(d.x(34.5), d.y(z(1.3)), f"{frac(FOLD_BOTTOM)} to the floor, {frac(FOLD_BOTTOM - BASE_BAR_TOP)} over the mobile-base rear bar (est.)", "warn", "start")
    note(d, YP + DECK_D * math.cos(math.radians(50)), Z_UNDER - DECK_D * math.sin(math.radians(50)), 51.5, 9.0, "swing of the outer edge", "start", "warn")
    note(d, YP + 14 * math.cos(math.radians(45)) + 1, Z_UNDER - 14 * math.sin(math.radians(45)) + 0.5, 43.0, 21.8, "45° on the way down (dashed)", "start")
    d.text(d.x(46), d.y(z(35.4)), "open position (dashed)", "n", "middle")
    d.text(d.w / 2, 24, "Side view, folded: the deck hangs behind the saw", "h")
    save(d, "outfeed-table-side-folded.svg", "Side view of the outfeed table folded down")


# ---------------------------------------------------------------- plan -----------------------------
class Plan(Drawing):
    YMAX = 62.0

    def yr(self, y):
        return self.YMAX - y


def plan_view():
    d = Plan(960, 1010, 70, 60, s=13.5)
    r = d.yr
    R(d, 0, TABLE_W, r(TABLE_D), r(0), "iron")
    R(d, WING_L, WING_L + MAIN_W, r(TABLE_D), r(0), "face")
    R(d, 0, TABLE_W, r(RAIL_BACK), r(TABLE_D), "steel")
    for m in (-MITER_OFF, MITER_OFF):
        R(d, BLADE_X + m - 0.375, BLADE_X + m + 0.375, r(TABLE_D), r(0), "cut")
    R(d, BLADE_X - 2.5, BLADE_X + 2.5, r(17.5), r(8.5), "cut")
    d.add(f'<line x1="{d.x(BLADE_X):.1f}" y1="{d.y(r(19)):.1f}" x2="{d.x(BLADE_X):.1f}" y2="{d.y(r(7)):.1f}" stroke="#b3402a" stroke-width="2"/>')
    R(d, DECK_X0, DECK_X0 + DECK_W, r(LEDGER_Y1), r(RAIL_BACK), "oak2")
    for cx in (3.0, 10.0, DECK_W - 10.0, DECK_W - 3.0):
        R(d, DECK_X0 + cx - 0.75, DECK_X0 + cx + 0.75, r(RAIL_BACK + 0.4), r(RAIL_BACK - 2.0), "clamp")
    R(d, DECK_X0, DECK_X0 + DECK_W, r(DECK_Y1), r(DECK_Y0), "ply")
    for m in miter_local:
        R(d, DECK_X0 + m - GROOVE_W / 2, DECK_X0 + m + GROOVE_W / 2, r(DECK_Y1), r(LEDGER_Y1), "cut")
    for cx in (LEFT_X, RIGHT_X):
        R(d, cx - LEG_W / 2, cx + LEG_W / 2, r(YP + PIV_U + LEG_T * 1.5), r(YP + PIV_U - LEG_T / 2), "bay")
    d.add(f'<line class="hid" x1="{d.x(DECK_X0):.1f}" y1="{d.y(r(YP)):.1f}" x2="{d.x(DECK_X0 + DECK_W):.1f}" y2="{d.y(r(YP)):.1f}"/>')
    # dimensions
    d.dim_h(DECK_X0, DECK_X0 + DECK_W, d.y(r(DECK_Y1)) - 20, f"deck {frac(DECK_W)}", pyo=d.y(r(DECK_Y1)))
    d.dim_h(DECK_X0, BLADE_X, d.y(r(DECK_Y1)) - 50, f"{frac(BLADE_X - DECK_X0)} left of the blade", pyo=d.y(r(DECK_Y1)) - 20)
    d.dim_h(BLADE_X, DECK_X0 + DECK_W, d.y(r(DECK_Y1)) - 50, f"{frac(DECK_X0 + DECK_W - BLADE_X)} right of the blade", pyo=d.y(r(DECK_Y1)) - 20)
    d.dim_h(0, TABLE_W, d.y(r(0)) + 30, f"saw table, about {frac(TABLE_W)} wide (est.)", pyo=d.y(r(0)), below=True)
    d.dim_v(r(DECK_Y1), r(DECK_Y0), d.x(DECK_X0 + DECK_W + 3.2), f"{frac(DECK_D)}", pxo=d.x(DECK_X0 + DECK_W), left=False)
    d.dim_v(r(DECK_Y0), r(TABLE_D), d.x(DECK_X0 + DECK_W + 3.2), "", pxo=d.x(DECK_X0 + DECK_W), left=False)
    d.text(d.x(DECK_X0 + DECK_W + 3.2) + 16, d.y(r((DECK_Y0 + TABLE_D) / 2)) + 4, f"{frac(DECK_Y0 - TABLE_D)} gap", "t", "start")
    d.dim_v(r(TABLE_D), r(0), d.x(-3.5), f"{frac(TABLE_D)}", pxo=d.x(0))
    d.leader(d.x(DECK_X0 + miter_local[0]), d.y(r(DECK_Y1 - 4)), d.x(DECK_X0 - 2.0), d.y(r(DECK_Y1 - 4)), f"relief {frac(GROOVE_W)} wide", "end")
    d.text(d.x(DECK_X0 - 2.0) - 4, d.y(r(DECK_Y1 - 4)) + 17, f"× {frac(GROOVE_D)} deep, routed", "n", "end")
    d.leader(d.x(BLADE_X + MITER_OFF), d.y(r(DECK_Y1 - 4)), d.x(BLADE_X + MITER_OFF + 5), d.y(r(DECK_Y1 - 6)), "same at the right slot", "start")
    d.leader(d.x(BLADE_X), d.y(r(19)), d.x(BLADE_X - 9), d.y(r(21)), "blade (est. position)", "end")
    d.leader(d.x(LEFT_X), d.y(r(YP + PIV_U - 0.5)), d.x(LEFT_X + 3.0), d.y(r(YP + PIV_U - 4.0)), "leg bay (legs fold into it)", "start")
    d.leader(d.x(DECK_X0 + 3), d.y(r(RAIL_BACK - 1.0)), d.x(DECK_X0 - 6), d.y(r(RAIL_BACK - 5)), "rail clamp, 4 stations", "end")
    d.leader(d.x(DECK_X0 + 10), d.y(r(LEDGER_Y1 - 0.8)), d.x(DECK_X0 + 14), d.y(r(LEDGER_Y1 + 6)) + 6, "ledger", "start")
    d.leader(d.x(DECK_X0 + DECK_W - 1), d.y(r(YP)), d.x(DECK_X0 + DECK_W + 5.5), d.y(r(YP)) - 26, "hinge pin", "start")
    d.text(d.w / 2, 26, "Plan view: where the deck sits on the saw", "h")
    d.text(d.w / 2, d.h - 14, "Saw table drawn plain; its widths and the blade position are estimates. Measure yours.", "n")
    save(d, "outfeed-table-plan.svg", "Plan view of the outfeed table on the saw")


# ---------------------------------------------------------------- frame layout (top off) ------------
def frame_plan():
    d = Plan(960, 800, 70, 95, s=22)
    r = lambda u: DECK_D - u        # hinge at the bottom
    R(d, 0, DECK_W, r(FRONT_W), r(0), "oak")
    R(d, 0, DECK_W, r(DECK_D), r(DECK_D - FR_T), "oak2")
    for a, b in longs:
        R(d, a, b, r(U_IN1), r(U_IN0), "oak")
    for a, b in [(span0, cen_ribs[0][0]), (cen_ribs[0][1], cen_ribs[1][0]), (cen_ribs[1][1], span1)]:
        R(d, a, b, r(CROSS_U + FR_T), r(CROSS_U), "oak")
    for a, b in (bay_l, bay_r):
        R(d, a, b, r(STOP_U[1]), r(STOP_U[0]), "oak2")
    for a, b in (bay_l, bay_r):
        cx = (a + b) / 2
        R(d, cx - LEG_W / 2, cx + LEG_W / 2, r(PIV_U + 0.375), r(PIV_U - LEG_LEN), "leg2")
        d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(r(PIV_U)):.1f}" r="4" fill="#111"/>')
        d.text(d.x(cx), d.y(r(PIV_U - LEG_LEN / 2)), "leg stowed", "n")
        d.text(d.x(cx), d.y(r(PIV_U - LEG_LEN / 2)) + 14, "(A over B)", "n")
    for m in miter_local:
        R(d, m - GROOVE_W / 2, m + GROOVE_W / 2, r(DECK_D), r(0), "hid")
    d.add(f'<line class="hid" x1="{d.x(0):.1f}" y1="{d.y(r(0)) + 6:.1f}" x2="{d.x(DECK_W):.1f}" y2="{d.y(r(0)) + 6:.1f}"/>')
    d.dim_h(0, DECK_W, d.y(r(DECK_D)) - 34, f"{frac(DECK_W)}", pyo=d.y(r(DECK_D)))
    xs = [bay_l, (wall_l[1], cen_ribs[0][0]), (cen_ribs[0][1], cen_ribs[1][0]), (cen_ribs[1][1], wall_r[0]), bay_r]
    for (a, b) in xs:
        d.text(d.x((a + b) / 2), d.y(r(DECK_D)) - 8, frac(b - a), "n")
    d.dim_v(r(DECK_D), r(0), d.x(DECK_W) + 36, f"{frac(DECK_D)}", pxo=d.x(DECK_W), left=False)
    d.dim_v(r(U_IN1), r(U_IN0), d.x(-1.6), f"{frac(RIB_LEN)} long members", pxo=d.x(0))
    d.text(d.x(DECK_W / 2), d.y(r(FRONT_W / 2)) + 5, f"front rail {frac(FRONT_W)} × {frac(FRONT_W)} (the hinge screws into it)", "n")
    d.text(d.x(DECK_W / 2), d.y(r(DECK_D - FR_T / 2)) + 4, f"outer rail {frac(FR_T)} × {frac(FR_H)}", "n")
    d.leader(d.x(bay_l[0] + 1.5), d.y(r((STOP_U[0] + STOP_U[1]) / 2)), d.x(bay_l[0] + 8), d.y(r(DECK_D - 3.2)), f"stop block {frac(STOP_U[1] - STOP_U[0])} × 1½ × 3, glued", "start")
    d.leader(d.x(cen_ribs[0][0] + .4), d.y(r(CROSS_U + FR_T / 2)), d.x(cen_ribs[0][0] + 6.0), d.y(r(CROSS_U + FR_T / 2)) - 40, f"cross rib (3 pieces) at {frac(CROSS_U)}", "start")
    d.leader(d.x(DECK_W - 3.3), d.y(r(PIV_U)), d.x(DECK_W - 11), d.y(r(PIV_U)) + 56, f"leg pivot, {frac(PIVOT_U_FROM_END)} in from the outer edge", "end")
    d.leader(d.x(miter_local[0]), d.y(r(10)), d.x(miter_local[0] + 5), d.y(r(11.4)), "miter relief (dashed) is routed in the top, not through it", "start")
    d.text(d.w / 2, 30, "Frame, top plywood removed, looking down", "h")
    d.text(d.w / 2, d.h - 20, "Hinge side at the bottom. Members ¾″ thick, 1½″ tall, on edge; the top is glued and screwed to them.", "n")
    save(d, "outfeed-table-frame.svg", "Frame layout of the outfeed table deck")


# ---------------------------------------------------------------- leg detail -------------------------
def leg_detail():
    d = Drawing(1000, 760, 40, 70, s=16)
    L = LEG_LEN
    top = 0.0
    A_LEN = L + 0.375

    def hole(cx, cy, r=3.6):
        d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r}" fill="#fff" stroke="#111" stroke-width="1.3"/>')

    # A, face-on
    xa, xb = 1.0, 7.5
    d.rect(xa, top, xa + LEG_W, top + A_LEN, "leg2")
    hole(xa + LEG_W / 2, top + 0.375, 4.5)
    for h in A_HOLES:
        hole(xa + LEG_W / 2, top + 0.375 + h)
    d.text(d.x(xa + LEG_W / 2), d.y(top) - 24, "A", "h")
    d.text(d.x(xa + LEG_W / 2), d.y(top) - 10, "pivot bar", "n")
    # B, face-on
    d.rect(xb, top, xb + LEG_W, top + L, "oak")
    slot0 = A_HOLES[0] - (L - OV_MIN) - 0.1875
    d.rect(xb + LEG_W / 2 - 0.1875, top + slot0, xb + LEG_W / 2 + 0.1875, top + slot0 + SLOT_LEN, "cut")
    d.text(d.x(xb + LEG_W / 2), d.y(top) - 24, "B", "h")
    d.text(d.x(xb + LEG_W / 2), d.y(top) - 10, "foot bar", "n")
    # side-on, assembled at the nominal overlap, and nested
    xs, xn = 16.0, 22.5
    topB = top + 0.375 + (L - OV_NOM)
    for x0, tb, lab in ((xs, topB, "assembled, side-on"), (xn, top + 0.375, "nested for storage")):
        d.rect(x0, top, x0 + LEG_T, top + A_LEN, "leg2")
        d.rect(x0 + LEG_T, tb, x0 + 2 * LEG_T, tb + L, "oak")
        hole(x0 + LEG_T / 2, top + 0.375, 4.5)
        d.text(d.x(x0 + LEG_T), d.y(top) - 10, lab, "n")
        for h in A_HOLES:
            d.add(f'<rect x="{d.x(x0) - 6:.1f}" y="{d.y(top + 0.375 + h) - 2.5:.1f}" width="{2 * LEG_T * d.s + 22:.1f}" height="5" fill="#555b63"/>')
            d.add(f'<rect x="{d.x(x0 + 2 * LEG_T) + 10:.1f}" y="{d.y(top + 0.375 + h) - 7:.1f}" width="9" height="14" fill="#c0392b"/>')
    d.rect(xs, topB + L, xs + 2 * LEG_T, topB + L + 0.75, "oak2")
    d.rect(xs + 0.45, topB + L + 0.75, xs + 2 * LEG_T - 0.45, topB + L + FOOT_NOM, "steel")
    # dimensions
    d.dim_v(top + 0.375, top + 0.375 + L, d.x(xa) - 18, f"{frac(L)} below the pivot", pxo=d.x(xa))
    d.dim_v(top + 0.375, top + 0.375 + A_HOLES[0], d.x(xa + LEG_W) + 16, "", pxo=d.x(xa + LEG_W))
    d.text(d.x(xa + LEG_W) + 24, d.y(top + 0.375 + A_HOLES[0] / 2) + 4, f"{frac(A_HOLES[0])}", "t", "start")
    d.dim_v(top + 0.375 + A_HOLES[0], top + 0.375 + A_HOLES[1], d.x(xa + LEG_W) + 16, "", pxo=d.x(xa + LEG_W))
    d.text(d.x(xa + LEG_W) + 24, d.y(top + 0.375 + (A_HOLES[0] + A_HOLES[1]) / 2) + 4, f"{frac(BOLT_GAP)}", "t", "start")
    d.dim_h(xa, xa + LEG_W, d.y(top + A_LEN) + 18, f"{frac(LEG_W)}", pyo=d.y(top + A_LEN), below=True)
    d.dim_v(top + slot0, top + slot0 + SLOT_LEN, d.x(xb + LEG_W) + 16, f"slot {frac(SLOT_LEN)}", pxo=d.x(xb + LEG_W), left=False)
    d.dim_v(top + 0.375, top + 0.375 + (L - OV_NOM) + L + FOOT_NOM, d.x(xs) - 20, f"pivot to floor {frac(Z_PIV)}", pxo=d.x(xs))
    d.dim_v(topB, top + 0.375 + L, d.x(xs + 2 * LEG_T) + 40, f"overlap {frac(OV_NOM)}", pxo=d.x(xs + 2 * LEG_T), left=False)
    notes = ["Leg = two ¾ × 2½ bars, A over B.",
             "A: ⅜″ pivot bolt through the bay's ribs",
             f"   at its rounded top end; ⅜″ holes {frac(A_HOLES[0])}",
             f"   and {frac(A_HOLES[1])} below the pivot.",
             "B: one ⅜″ slot; a foot block, insert nut",
             "   and leveler on its end.",
             "Two ⅜-16 carriage bolts with star knobs",
             "   clamp A to B (red: knobs).",
             f"Overlap {frac(OV_MIN)} (tallest) to {frac(OV_MAX)} (nested).",
             "Leveler adds about ½″ either way."]
    y = d.y(top) + 50
    for t in notes:
        d.text(d.x(xn + 2 * LEG_T) + 52, y, t, "n", "start")
        y += 16
    d.text(d.w / 2, 28, "Telescoping leg (one of two)", "h")
    d.text(d.w / 2, d.h - 18, "A and B are drawn face-on at left and side-on at right. The 2½″ width runs across the saw.", "n")
    save(d, "outfeed-table-leg.svg", "Telescoping leg detail")


# ---------------------------------------------------------------- hinge/ledger section ----------------
def hinge_detail():
    d = Side(960, 700, 0, 120, s=40)
    d.ZMAX = Z_TOP + 3.0
    z = d.zr
    Y0 = 25.0
    d.ox = 40 - Y0 * d.s
    R(d, Y0, TABLE_D, z(TABLE_Z), z(TABLE_Z - TABLE_T), "iron")
    R(d, TABLE_D, RAIL_BACK, z(TABLE_Z - RAIL_DROP), z(TABLE_Z - RAIL_DROP - RAIL_H), "steel")
    R(d, RAIL_BACK, LEDGER_Y1, z(Z_TOP), z(Z_UNDER), "oak2")
    R(d, RAIL_BACK - 2.0, RAIL_BACK + 0.35, z(Z_UNDER), z(Z_UNDER - 0.9), "clamp")
    R(d, DECK_Y0, DECK_Y0 + 5.0, z(Z_TOP), z(Z_TOP - TOP_T), "ply")
    R(d, DECK_Y0, DECK_Y0 + FRONT_W, z(Z_UNDER + FR_H), z(Z_UNDER), "oak")
    R(d, DECK_Y0 + FRONT_W, DECK_Y0 + 5.0, z(Z_UNDER + FR_H), z(Z_UNDER), "oak")
    R(d, YP - 1.5, YP + 1.5, z(Z_UNDER), z(Z_UNDER - 0.07), "hinge")
    d.add(f'<circle cx="{d.x(YP):.1f}" cy="{d.y(z(Z_UNDER - 0.07)):.1f}" r="{0.11 * d.s:.1f}" fill="#222"/>')
    pts = [(YP + (GAP / 2) * math.cos(math.radians(a)) + T * math.sin(math.radians(a)),
            Z_UNDER - (GAP / 2) * math.sin(math.radians(a)) + T * math.cos(math.radians(a))) for a in range(0, 66, 5)]
    d.add('<polyline class="arc" points="' + " ".join(f"{d.x(a):.1f},{d.y(z(b)):.1f}" for a, b in pts) + '"/>')
    # dimensions
    d.dim_h(RAIL_BACK, LEDGER_Y1, d.y(z(Z_TOP)) - 22, f"ledger {frac(LEDGER_T)}", pyo=d.y(z(Z_TOP)))
    d.dim_h(LEDGER_Y1, DECK_Y0, d.y(z(Z_TOP)) - 22, "", pyo=d.y(z(Z_TOP)))
    d.text(d.x(LEDGER_Y1 + GAP / 2) + 6, d.y(z(Z_TOP)) - 44, f"gap {frac(GAP)}", "t", "start")
    d.dim_v(z(Z_TOP), z(Z_UNDER), d.x(DECK_Y0 + 5.4), f"{frac(T)}", pxo=d.x(DECK_Y0 + 5.0), left=False)
    d.dim_v(z(Z_TOP), z(Z_TOP - TOP_T), d.x(DECK_Y0 + 6.5), "", pxo=d.x(DECK_Y0 + 5.0))
    d.text(d.x(DECK_Y0 + 6.5) + 8, d.y(z(Z_TOP - TOP_T / 2)) + 4, f"top {frac(TOP_T)}", "t", "start")
    d.dim_v(z(Z_UNDER + FR_H), z(Z_UNDER), d.x(DECK_Y0 + 6.5), "", pxo=d.x(DECK_Y0 + 5.0))
    d.text(d.x(DECK_Y0 + 6.5) + 8, d.y(z(Z_UNDER + FR_H / 2)) + 4, f"frame {frac(FR_H)}", "t", "start")

    def tag(n, fy, fz, ty, tz):
        (a, b), (c, e) = d.P(fy, fz), d.P(ty, tz)
        d.add(f'<line class="ext" x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{e:.1f}"/><circle cx="{a:.1f}" cy="{b:.1f}" r="2.2" fill="#1f5fa8"/>'
              f'<circle cx="{c:.1f}" cy="{e:.1f}" r="9" fill="#fff" stroke="#1f5fa8"/><text class="t" x="{c:.1f}" y="{e + 4:.1f}" text-anchor="middle">{n}</text>')
    for n, (fy, fz) in enumerate([(TABLE_D + 0.06, TABLE_Z - 1.0), (RAIL_BACK - 1.0, Z_UNDER - 0.5), (RAIL_BACK + 0.75, Z_UNDER + 0.5),
                                  (YP, Z_UNDER - 0.07), (YP + 1.0, Z_UNDER + 0.8), (YP + 3.5, Z_TOP - 0.3)], 1):
        tag(n, fy, fz, 25.4 + (n - 1) * 1.45, Z_UNDER - 3.6)
    d.leader(d.x(YP + 2.3), d.y(z(Z_UNDER + 1.9)), d.x(YP + 3.0), d.y(z(Z_TOP)) - 52, "front corner swings out and clear", "start", cls="warn")
    legend = ["1  Rear rail. Profile estimated: measure yours before cutting anything.",
              "2  Rail clamp (four): hooks the rail's lower edge, the ledger is the other jaw, a cup-point set screw bites.",
              f"3  Ledger {frac(LEDGER_T)} × {frac(T)} × {frac(DECK_W)}, hardwood; top {frac(RAIL_DROP)} under the saw table.",
              "4  Continuous steel hinge, leaves on the undersides; the pin sits at the underside plane.",
              f"5  Front rail {frac(FRONT_W)} × {frac(FRONT_W)}: the hinge screws bite into it.",
              f"6  ¾″ Baltic-birch top; the miter relief ({frac(GROOVE_W)} × {frac(GROOVE_D)}) crosses ledger and deck."]
    y = 520
    for t in legend:
        d.text(40, y, t, "n", "start")
        y += 20
    d.text(d.w / 2, 26, "Hinge, ledger and rail in section (scale: 40 px to the inch)", "h")
    save(d, "outfeed-table-hinge.svg", "Section through the hinge, ledger and rear rail")


def main():
    os.makedirs(OUT, exist_ok=True)
    report()
    persp_open()
    persp_folded()
    side_open()
    side_folded()
    plan_view()
    frame_plan()
    leg_detail()
    hinge_detail()
    print("wrote", sorted(f for f in os.listdir(OUT) if f.startswith("outfeed-table")))


if __name__ == "__main__":
    main()
