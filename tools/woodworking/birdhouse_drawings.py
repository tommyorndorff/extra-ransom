#!/usr/bin/env python3
"""SVG drawings and numbers for the Western NC birdhouse plans (two sizes, one design).

Usage: python3 tools/woodworking/birdhouse_drawings.py
Writes public/static/woodworking/birdhouse-<size>-{front,side,section,long,parts}.svg and
birdhouse-details.svg, and prints every number the page quotes. All geometry is in inches,
y up, x across the front, z front to back. Edit the constants (the SIZES table or the shared
constants), re-run, then update the page. The printed-part geometry in
public/static/woodworking-3d/generate_birdhouse_stls.py must match the PRINTED block below.
Reuses the Drawing helper from modern_craftsman_drawings.py.
"""
import math
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    s = _frac(abs(v))
    whole = round(abs(v) * 16) // 16
    if whole and '/' in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return ('−' if v < 0 else '') + s


def dec(v, n=2):
    return f"{v:.{n}f}″"


# ---- shared design constants (chosen) ----------------------------------------------
T = 0.75               # every board is 4/4 surfaced to 3/4
RECESS = 0.25          # walls hang this far below the floor: a shadow line, and the floor stays out of puddles
FLOOR_T = 0.75
PITCH = 8 / 12         # 8:12 roof
VENT = 3 / 8           # open slot between the wall tops and the roof underside, each side
GAP = 1 / 16           # door-to-panel clearance, each end
OVH = 1.75             # roof overhang, front, back and sides
KERF_N, KERF_STEP, KERF_D = 4, 0.5, 1 / 8     # climbing kerfs on the inside of the front panel
CLIP = 5 / 8           # floor corners clipped for drainage
PIVOT_DROP = 3 / 8     # pivot axis below the door top

# ---- printed parts (inches; keep in step with generate_birdhouse_stls.py) --------
PANEL_BIT_EXTRA = 3 / 8        # panel hole = entrance diameter + this (a standard Forstner size)
FIT = 0.2 / 25.4               # print clearance per side, 0.2 mm
FLANGE_T = 0.20
TUNNEL_PROJECT = 1.0           # tunnel version: this far out from the panel face
LATCH_HUB, LATCH_W, LATCH_REACH, LATCH_T = 0.75, 0.5, 1.25, 0.20
CAP_FLANGE, CAP_BORE, CAP_PANEL_HOLE = 0.625, 0.18, 0.375

SIZES = {
    "bluebird": SimpleNamespace(
        key="bluebird", name="Bluebird house", floor=5.0, h_int=8.0, hole_c=6.75,
        holes=[1.5], flange=2.75, label="Eastern bluebird"),
    "small": SimpleNamespace(
        key="small", name="Chickadee and titmouse house", floor=4.0, h_int=7.5, hole_c=6.25,
        holes=[1.125, 1.25], flange=2.375, label="Carolina chickadee, tufted titmouse"),
}


def geom(z):
    """Everything derived from one size's row."""
    g = SimpleNamespace(**vars(z))
    g.W = z.floor + 2 * T                       # outside width and depth (square plan)
    g.theta = math.atan(PITCH)
    g.sin, g.cos, g.tan = math.sin(g.theta), math.cos(g.theta), PITCH
    g.floor_top = RECESS + FLOOR_T
    g.eave = g.floor_top + z.h_int              # top of the panel's vertical edge
    g.rise = g.W / 2 * PITCH
    g.apex = g.eave + g.rise
    g.run = g.W / 2 + OVH
    g.roof_w = (g.run + T * g.sin) / g.cos      # roof board width, ridge miter to eave end
    g.roof_l = g.W + 2 * OVH
    g.ridge_top = g.apex + T / g.cos
    g.tip_under = g.apex - g.run * PITCH        # underside at the eave tip
    g.door_h = g.eave - VENT
    g.door_w = z.floor - 2 * GAP
    g.fl_w = z.floor - 2 * GAP
    g.pivot_x = z.floor / 2 + T / 2
    g.pivot_y = g.door_h - PIVOT_DROP
    g.latch_y = g.floor_top + 1.25
    g.hole_cy = g.floor_top + z.hole_c
    g.panel_h = g.apex
    g.hole_bottom_above_floor = z.hole_c - max(z.holes) / 2
    g.pitch_deg = math.degrees(g.theta)
    g.dom_y = [2.75, g.door_h - 2.0]            # Domino centres (abs), fixed wall
    # door swing: sample the door outline, find the first collision with the roof underside
    g.swing_max = swing_limit(g)
    return g


def under(g, x):
    """Roof underside height at |x| (None past the eave tip)."""
    x = abs(x)
    return g.apex - x * PITCH if x <= g.run else None


def door_pts(g, n=24):
    x0, x1 = g.floor / 2 if hasattr(g, "floor") else 0, 0
    x0, x1 = g.floor / 2, g.floor / 2 + T
    pts = []
    for i in range(n + 1):
        t = i / n
        pts += [(x0 + (x1 - x0) * t, 0), (x0 + (x1 - x0) * t, g.door_h), (x0, g.door_h * t), (x1, g.door_h * t)]
    return pts


def rot(g, p, phi):
    """Rotate a point CCW (bottom swings outward) about the pivot axis."""
    x, y = p[0] - g.pivot_x, p[1] - g.pivot_y
    c, s = math.cos(phi), math.sin(phi)
    return (g.pivot_x + x * c - y * s, g.pivot_y + x * s + y * c)


def swing_limit(g):
    ang = 0.0
    while ang < 90.0:
        phi = math.radians(ang + 0.5)
        for p in door_pts(g):
            x, y = rot(g, p, phi)
            u = under(g, x)
            if u is not None and y > u - 1e-9:
                return ang
        ang += 0.5
    return 90.0


# ---------------------------------------------------------------------------
EXTRA = """
<style>
  .roofc{fill:#d9b27e;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .printed{fill:#d5dbe2;stroke:#44505c;stroke-width:1.2;stroke-linejoin:round}
  .dark{fill:#3a2c20;stroke:#4a3320;stroke-width:1}
  .vent{fill:#2b2118;stroke:none}
  .ghost{fill:none;stroke:#b0452b;stroke-width:1.3;stroke-dasharray:6 4}
  .cut{fill:#c9a574;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .screw{fill:#b9bcc4;stroke:#444;stroke-width:1}
  .axis{stroke:#999;stroke-width:.8;stroke-dasharray:10 3 2 3;fill:none}
  .red{font:600 13px 'Helvetica Neue',Arial,sans-serif;fill:#b0452b}
</style>
"""


class D(Drawing):
    """Drawing with y pointing up."""
    def R(self, x1, y1, x2, y2, cls): self.rect(x1, -y2, x2, -y1, cls)
    def P(self, pts, cls="wood"): self.poly([(a, -b) for a, b in pts], cls)
    def L(self, x1, y1, x2, y2, cls="hid"): self.line(x1, -y1, x2, -y2, cls)
    def C(self, x, y, r, cls):
        self.add(f'<circle class="{cls}" cx="{self.x(x):.1f}" cy="{self.y(-y):.1f}" r="{r * self.s:.1f}"/>')
    def T_(self, x, y, s, cls="n", anchor="middle"): self.text(self.x(x), self.y(-y), s, cls, anchor)
    def px(self, v): return self.x(v)
    def py(self, v): return self.y(-v)
    def DH(self, x1, x2, ypx, label, yref=None, below=False):
        self.dim_h(x1, x2, ypx, label, pyo=None if yref is None else self.py(yref), below=below)
    def DV(self, y1, y2, xpx, label, xref=None, left=True):
        self.dim_v(-y1, -y2, xpx, label, pxo=None if xref is None else self.px(xref), left=left)


def roof_poly(g, side):
    """Roof board end profile, side = +1 right, -1 left (x mirrored)."""
    A = (0, g.apex)
    B = (g.run, g.apex - g.run * PITCH)
    C = (g.run + T * g.sin, B[1] + T * g.cos)
    Dd = (0, g.ridge_top)
    return [(side * a, b) for a, b in (A, B, C, Dd)]


def panel_poly(g):
    return [(-g.W / 2, 0), (g.W / 2, 0), (g.W / 2, g.eave), (0, g.apex), (-g.W / 2, g.eave)]


def portal(d, g, cx, cy, hole, flange, s_cls="printed"):
    d.C(cx, cy, flange / 2, s_cls)
    d.C(cx, cy, flange / 2 - 0.19, s_cls)
    d.C(cx, cy, hole / 2, "dark")
    r = flange / 2 - 0.19 / 2 - 0.0
    for k in range(4):
        a = math.radians(45 + 90 * k)
        rr = (hole + PANEL_BIT_EXTRA) / 2 + (flange / 2 - (hole + PANEL_BIT_EXTRA) / 2) / 2
        d.C(cx + rr * math.cos(a), cy + rr * math.sin(a), 0.065, "screw")


def front(g, path):
    s = 36
    d = D(1000, 640, 440, 530, s=s)
    d.text(20, 26, f"{g.name}: front elevation — 1 in = {s} px", "h", "start")
    d.P(panel_poly(g), "wood")
    for sd in (-1, 1):
        d.P(roof_poly(g, sd), "roofc")
    hole = max(g.holes)
    portal(d, g, 0, g.hole_cy, hole, g.flange)
    # door-side pivot cap and fixed-side cap
    for sx, cls in ((1, "printed"), (-1, "printed")):
        d.C(sx * g.pivot_x, g.pivot_y, CAP_FLANGE / 2, cls)
        d.C(sx * g.pivot_x, g.pivot_y, 0.09, "screw")
    # bungs for the floor screws
    for sx in (-1, 1):
        d.C(sx * g.floor / 4, RECESS + FLOOR_T / 2, 3 / 16, "face")
    d.L(0, -0.4, 0, g.ridge_top + 0.9, "axis")
    d.L(-g.W / 2, 0, g.W / 2, 0, "floor")
    # dimensions
    right = d.px(g.run) + 56
    d.DV(0, g.hole_cy, d.px(-g.run) - 64, f"{frac(g.hole_cy)} to hole centre", xref=-g.W / 2)
    d.DV(0, g.apex, d.px(-g.run) - 24, f"{frac(g.apex)} to the panel apex", xref=-g.W / 2)
    d.DV(0, g.ridge_top, right, f"{frac(g.ridge_top)} overall to the ridge", xref=g.run)
    d.DV(0, g.eave, right - 36, f"{frac(g.eave)} to the eave line", xref=g.W / 2)
    d.DH(-g.W / 2, g.W / 2, d.py(0) + 36, f"{frac(g.W)} outside, square plan", yref=0, below=True)
    d.DH(-g.run, g.run, d.py(0) + 70, f"{frac(2 * g.run)} across the roof", yref=g.tip_under - 0.3, below=True)
    d.leader(d.px(0), d.py(g.hole_cy) - (g.flange / 2) * s, d.px(g.run) + 30, d.py(g.hole_cy) - 120,
             f"{dec(hole, 3)} entrance in a printed portal, {dec(g.flange)} flange", "start")
    d.leader(d.px(g.pivot_x), d.py(g.pivot_y), d.px(g.run) + 30, d.py(g.pivot_y) - 8,
             "printed cap over the pivot screw (left: fixed-wall cap)", "start")
    d.leader(d.px(g.floor / 4), d.py(RECESS + FLOOR_T / 2), d.px(g.run) + 30, d.py(RECESS + FLOOR_T / 2) + 8,
             "bung over a floor screw", "start")
    d.leader(d.px(0.8), d.py(g.apex + 0.3), d.px(g.run) + 30, d.py(g.apex) - 62,
             f"{g.pitch_deg:.1f}° pitch (8:12)", "start")
    d.save(path, f"{g.name}: front elevation, a gable panel with a printed entrance portal under a 8:12 roof", EXTRA)


def side(g, path):
    s = 36
    d = D(900, 660, 130, 560, s=s)
    d.text(20, 26, f"{g.name}: door-side elevation — 1 in = {s} px", "h", "start")
    z0, z1 = T, T + g.floor           # interior, front to back
    d.R(0, 0, T, g.eave, "wood")                  # front panel edge
    d.R(z1, 0, g.W, g.eave, "wood")               # back panel edge
    d.R(z0 + GAP, 0, z1 - GAP, g.door_h, "face")  # the door
    d.R(z0, 0, z0 + GAP, g.door_h, "vent")
    d.R(z1 - GAP, 0, z1, g.door_h, "vent")
    d.R(-OVH, g.tip_under, g.W + OVH, g.ridge_top, "roofc")
    d.L(-OVH, g.tip_under + T * g.cos, g.W + OVH, g.tip_under + T * g.cos, "joint")
    # hidden under the roof: door top, vent slot, pivot axis
    d.L(z0 + GAP, g.door_h, z1 - GAP, g.door_h, "hid")
    d.L(z0, g.eave, z1, g.eave, "hid")
    d.L(0, g.pivot_y, g.W, g.pivot_y, "hid")
    d.L(z0 + GAP, g.tip_under, z0 + GAP, g.door_h, "hid")
    d.L(z1 - GAP, g.tip_under, z1 - GAP, g.door_h, "hid")
    ax = T / 2
    d.add(f'<rect class="printed" x="{d.px(ax - LATCH_W / 2):.1f}" y="{d.py(g.latch_y) - LATCH_W/2*s:.1f}" '
          f'width="{(LATCH_REACH + LATCH_W) * s:.1f}" height="{LATCH_W * s:.1f}" rx="{LATCH_W/2*s:.1f}"/>')
    d.C(ax, g.latch_y, 0.15, "screw")
    d.C(ax + 1.0, g.latch_y, 0.07, "screw")
    d.L(-OVH, 0, g.W + OVH, 0, "floor")
    d.DH(z0 + GAP, z1 - GAP, d.py(0) + 74, f"door {frac(g.door_w)} wide", yref=0, below=True)
    d.DV(0, g.door_h, d.px(g.W + OVH) + 56, f"door {frac(g.door_h)} tall (top hidden under the roof)", xref=g.W + OVH)
    d.DV(g.tip_under, g.ridge_top, d.px(g.W + OVH) + 100, f"roof edge to ridge, seen from the side", xref=g.W + OVH)
    d.DH(-OVH, 0, d.py(0) + 36, f"{frac(OVH)} overhang", yref=g.tip_under, below=True)
    d.DH(0, g.W, d.py(0) + 36, f"{frac(g.W)}", yref=0, below=True)
    d.DH(g.W, g.W + OVH, d.py(0) + 36, f"{frac(OVH)}", yref=g.tip_under, below=True)
    d.leader(d.px(ax + 0.9), d.py(g.latch_y) + 12, d.px(ax + 2.2), d.py(g.latch_y) + 56,
             "printed latch, shown closed (turns 90° to open)", "start")
    d.leader(d.px(z0 + 0.3), d.py(g.pivot_y), d.px(z0 + 0.3), d.py(g.pivot_y) - 80,
             "dashed: pivot axis, door top and the vent slot, all under the eave", "start")
    d.save(path, f"{g.name}: side elevation showing the door, latch, pivot line and vent slot", EXTRA)


def section(g, path):
    s = 40
    d = D(1060, 660, 520, 560, s=s)
    d.text(20, 26, f"{g.name}: cross-section, front to back looking at the back panel — 1 in = {s} px", "h", "start")
    fx = g.floor / 2
    d.P(panel_poly(g), "face")                                  # back panel seen behind the cut
    for sd in (-1, 1):
        d.P(roof_poly(g, sd), "cut")
    d.R(-g.W / 2, 0, -fx, g.door_h, "cut")                       # fixed wall
    d.R(fx, 0, g.W / 2, g.door_h, "cut")                         # door
    d.R(-g.fl_w / 2, RECESS, g.fl_w / 2, g.floor_top, "cut")    # floor
    d.L(-g.W / 2, 0, g.W / 2, 0, "floor")
    # ghost door at the maximum opening angle
    phi = math.radians(g.swing_max)
    corners = [(fx, 0), (g.W / 2, 0), (g.W / 2, g.door_h), (fx, g.door_h)]
    d.P([rot(g, p, phi) for p in corners], "ghost")
    d.C(g.pivot_x, g.pivot_y, 0.09, "screw")
    d.add(f'<text class="red" x="{d.px(g.run) + 20:.1f}" y="{d.py(g.pivot_y) + 80:.1f}">door open to {g.swing_max:.0f}°</text>')
    d.add(f'<text class="n" x="{d.px(g.run) + 20:.1f}" y="{d.py(g.pivot_y) + 98:.1f}">before it meets the roof edge</text>')
    d.L(0, -0.3, 0, g.ridge_top + 0.8, "axis")
    d.DH(-fx, fx, d.py(0) + 38, f"{frac(g.floor)} clear between the walls", yref=0, below=True)
    d.DH(-g.W / 2, g.W / 2, d.py(0) + 74, f"{frac(g.W)} outside", yref=0, below=True)
    d.DH(-g.run, g.run, d.py(0) + 110, f"{frac(2 * g.run)} roof", yref=g.tip_under - 0.2, below=True)
    d.DV(RECESS, g.floor_top, d.px(-g.W / 2) - 60, f"{frac(FLOOR_T)} floor", xref=-g.fl_w / 2, left=False)
    d.DV(0, RECESS, d.px(-g.W / 2) - 28, f"{frac(RECESS)}", xref=-g.W / 2, left=False)
    d.DV(g.floor_top, g.eave, d.px(-g.run) - 40, f"{frac(g.h_int)} floor to eave line", xref=-g.W / 2)
    d.DV(g.door_h, g.eave, d.px(-g.W / 2) - 28, f"{frac(VENT)}", xref=-g.W / 2, left=False)
    d.leader(d.px(-g.W / 2 - 0.01), d.py(g.door_h / 2), d.px(-g.run) - 10, d.py(g.door_h / 2) + 120,
             "fixed wall (glued, Domino'd)", "end")
    d.leader(d.px(g.W / 2 - 0.1), d.py(g.door_h / 2), d.px(g.run) + 20, d.py(g.door_h / 2) + 60,
             "door", "start")
    d.leader(d.px(0), d.py(g.floor_top) - 1, d.px(g.run) + 20, d.py(g.floor_top) + 20,
             f"floor, {frac(g.fl_w)} square, corners clipped {frac(CLIP)}", "start")
    d.leader(d.px(0), d.py(g.ridge_top), d.px(g.run) + 20, d.py(g.ridge_top) - 6, "ridge: both boards mitered", "start")
    d.save(path, f"{g.name}: cross-section showing walls, floor, vent slots, mitered ridge and the door opened", EXTRA)


def long(g, path):
    s = 36
    d = D(1060, 660, 270, 560, s=s)
    d.text(20, 26, f"{g.name}: centre section, looking at the door's inside face — 1 in = {s} px", "h", "start")
    z0, z1 = T, T + g.floor
    hole = max(g.holes)
    bit = hole + PANEL_BIT_EXTRA
    d.R(z0, 0, z1, g.door_h, "face")                              # door seen beyond
    d.R(0, 0, T, g.apex, "cut")                                   # front panel (cut at the centre)
    d.R(z1, 0, g.W, g.apex, "cut")                                # back panel
    d.R(z0 + GAP, RECESS, z1 - GAP, g.floor_top, "cut")           # floor
    # entrance: hole through the front panel with the printed portal
    d.R(0, g.hole_cy - hole / 2, T, g.hole_cy + hole / 2, "vent")
    bw = (bit - hole) / 2 - FIT
    d.R(0, g.hole_cy + hole / 2, T, g.hole_cy + hole / 2 + bw, "printed")
    d.R(0, g.hole_cy - hole / 2 - bw, T, g.hole_cy - hole / 2, "printed")
    d.R(-FLANGE_T, g.hole_cy + hole / 2, 0, g.hole_cy + g.flange / 2, "printed")
    d.R(-FLANGE_T, g.hole_cy - g.flange / 2, 0, g.hole_cy - hole / 2, "printed")
    # kerfs
    y0 = g.floor_top + 0.9
    for k in range(KERF_N):
        yk = y0 + k * KERF_STEP
        d.R(T - KERF_D, yk, T, yk + 1 / 8, "vent")
    # roof at the ridge, cut at the centre
    d.R(-OVH, g.apex, g.W + OVH, g.ridge_top, "cut")
    d.L(-OVH, g.apex, g.W + OVH, g.apex, "joint")
    d.L(-OVH, 0, g.W + OVH, 0, "floor")
    # floor screws through the panels
    for zz, a, b in ((0, 0, T + 0.5), (g.W, g.W, g.W - T - 0.5)):
        d.L(a, RECESS + FLOOR_T / 2, b, RECESS + FLOOR_T / 2, "hid")
    d.L(0, g.pivot_y, g.W, g.pivot_y, "hid")
    d.DH(z0, z1, d.py(g.apex) - 80, f"{frac(g.floor)} front to back", yref=g.apex)
    d.DH(0, g.W, d.py(g.apex) - 40, f"{frac(g.W)} outside", yref=g.apex)
    d.DV(g.floor_top, g.hole_cy, d.px(-OVH) - 40, f"{frac(g.hole_c)} floor to hole centre", xref=-OVH)
    d.DV(g.floor_top, g.hole_cy - hole / 2, d.px(-OVH) - 76, f"{frac(g.hole_bottom_above_floor)} to the hole's lower edge", xref=-OVH)
    d.DV(g.floor_top, g.eave, d.px(g.W + OVH) + 50, f"{frac(g.h_int)} to the eave line", xref=g.W + OVH)
    d.DV(g.floor_top, g.apex, d.px(g.W + OVH) + 90, f"{frac(g.apex - g.floor_top)} to the roof's inside peak", xref=g.W + OVH)
    d.leader(d.px(-FLANGE_T / 2), d.py(g.hole_cy + g.flange / 2), d.px(-FLANGE_T) - 24, d.py(g.hole_cy + g.flange / 2) - 40,
             "printed portal (section)", "end")
    d.leader(d.px(T - KERF_D / 2), d.py(y0 + KERF_N * KERF_STEP / 2), d.px(z0) + 60, d.py(y0 + KERF_N * KERF_STEP / 2) + 60,
             f"{KERF_N} kerfs, {frac(KERF_D)} deep, saw-cut: a ladder for fledglings", "start")
    d.leader(d.px(z0 + 1.2), d.py(g.floor_top) - 2, d.px(z0 + 2.6), d.py(g.floor_top) + 45,
             f"floor {frac(FLOOR_T)}, screwed through the panels", "start")
    d.save(path, f"{g.name}: centre section with the entrance portal, climbing kerfs, floor and ridge", EXTRA)


def parts(g, path):
    s = 24
    d = D(1120, 420, 20, 330, s=s)
    d.text(20, 26, f"{g.name}: flat patterns, every part at {s} px per inch (all {frac(T)} stock, grain vertical on panels and walls)", "h", "start")
    # front/back panel
    ox = 0.8
    pts = [(ox, 0), (ox + g.W, 0), (ox + g.W, g.eave), (ox + g.W / 2, g.apex), (ox, g.eave)]
    d.P(pts, "wood")
    cx = ox + g.W / 2
    d.C(cx, g.hole_cy, (max(g.holes) + PANEL_BIT_EXTRA) / 2, "bore") if False else None
    d.add(f'<circle class="circ2" cx="{d.px(cx):.1f}" cy="{d.py(g.hole_cy):.1f}" r="{(max(g.holes)+PANEL_BIT_EXTRA)/2*s:.1f}" fill="#fff" stroke="#4a3320" stroke-width="1.3"/>')
    d.C(cx, g.hole_cy, 0.05, "screw")
    for sx in (-1, 1):
        d.C(cx + sx * g.pivot_x, g.pivot_y, CAP_PANEL_HOLE / 2, "dark")
        d.C(cx + sx * g.floor / 4, RECESS + FLOOR_T / 2, 3 / 32, "dark")
    for sy in g.dom_y:
        d.R(cx - g.pivot_x - 0.08, sy - 0.4, cx - g.pivot_x + 0.08, sy + 0.4, "hid")
    d.L(ox, g.floor_top, ox + g.W, g.floor_top, "ext")
    d.T_(cx, 4.0, "front / back panel (×2)", "n")
    d.T_(cx, 3.6, "hole on the front only", "n")
    d.DH(ox, ox + g.W, d.py(0) + 34, f"{frac(g.W)}", yref=0, below=True)
    d.DV(0, g.apex, d.px(ox) - 18, f"{frac(g.apex)}", xref=ox)
    d.DV(0, g.eave, d.px(ox + g.W) + 20, f"{frac(g.eave)}", xref=ox + g.W, left=False)
    # side wall and door
    ox2 = ox + g.W + 1.6
    d.R(ox2, 0, ox2 + g.floor, g.door_h, "wood")
    for sy in g.dom_y:
        d.R(ox2, sy - 0.4, ox2 + 0.39, sy + 0.4, "hid")
        d.R(ox2 + g.floor - 0.39, sy - 0.4, ox2 + g.floor, sy + 0.4, "hid")
    d.T_(ox2 + g.floor / 2, g.door_h / 2 + 0.3, "fixed wall (×1)", "n")
    d.T_(ox2 + g.floor / 2, g.door_h / 2 - 0.2, "Domino slots", "n")
    d.DH(ox2, ox2 + g.floor, d.py(0) + 34, f"{frac(g.floor)}", yref=0, below=True)
    ox3 = ox2 + g.floor + 1.2
    d.R(ox3, 0, ox3 + g.door_w, g.door_h, "wood")
    d.T_(ox3 + g.door_w / 2, g.door_h / 2 + 0.3, "door (×1)", "n")
    d.T_(ox3 + g.door_w / 2, g.door_h / 2 - 0.2, f"{frac(g.door_w)} wide", "n")
    d.C(ox3 + 0.0, g.pivot_y, 0.07, "screw")
    d.C(ox3 + g.door_w, g.pivot_y, 0.07, "screw")
    d.T_(ox3 + g.door_w / 2, g.pivot_y + 0.5, "pivot pilots in both end grains", "n")
    d.DH(ox3, ox3 + g.door_w, d.py(0) + 34, f"{frac(g.door_w)}", yref=0, below=True)
    # floor
    ox4 = ox3 + g.door_w + 1.2
    f = g.fl_w
    c = CLIP
    d.P([(ox4 + c, 0), (ox4 + f - c, 0), (ox4 + f, c), (ox4 + f, f - c), (ox4 + f - c, f), (ox4 + c, f), (ox4, f - c), (ox4, c)], "wood")
    d.T_(ox4 + f / 2, f / 2 + 0.2, "floor (×1)", "n")
    d.T_(ox4 + f / 2, f / 2 - 0.3, "grain left to right", "n")
    d.DH(ox4, ox4 + f, d.py(0) + 34, f"{frac(f)}", yref=0, below=True)
    # roof board
    oy = 0
    ox5 = ox4 + f + 1.4
    d.R(ox5, oy, ox5 + g.roof_w, oy + g.roof_l, "roofc")
    d.T_(ox5 + g.roof_w / 2, oy + g.roof_l / 2 + 0.3, "roof board (×2)", "n")
    d.T_(ox5 + g.roof_w / 2, oy + g.roof_l / 2 - 0.2, "ridge edge bevelled", "n")
    d.add(f'<text class="red" x="{d.px(ox5 + g.roof_w / 2):.1f}" y="{d.py(oy + g.roof_l / 2) + 28:.1f}" text-anchor="middle">{g.pitch_deg:.1f}° blade tilt</text>')
    d.DH(ox5, ox5 + g.roof_w, d.py(oy + g.roof_l) - 14, f"{dec(g.roof_w)}", yref=oy + g.roof_l)
    d.DV(oy, oy + g.roof_l, d.px(ox5 + g.roof_w) + 20, f"{frac(g.roof_l)}", xref=ox5 + g.roof_w, left=False)
    d.save(path, f"{g.name}: flat patterns for the panels, wall, door, floor and roof boards", EXTRA)


def details(path):
    """Printed parts at 3x: portal sections, latch face, caps. Uses the bluebird numbers for the portal."""
    s = 70
    d = D(1180, 780, 60, 330, s=s)
    d.text(20, 26, f"Printed parts — 1 in = {s} px, sections through the centre", "h", "start")
    gb = geom(SIZES["bluebird"])
    hole = 1.5
    bit = hole + PANEL_BIT_EXTRA
    bw = (bit - hole) / 2 - FIT
    # flush portal, section: panel at z 0..T (x across), centre line at y = 0
    def portal_sec(ox, project, title, ty):
        d.R(ox, -2.0, ox + T, -hole / 2 - bw - FIT, "cut")
        d.R(ox, hole / 2 + bw + FIT, ox + T, 2.0, "cut")
        # printed: barrel through the panel, flange outside (to the left), optional tunnel
        for sg in (-1, 1):
            d.R(ox, sg * hole / 2 if sg > 0 else -hole / 2 - bw, ox + T, hole / 2 + bw if sg > 0 else -hole / 2, "printed")
            d.R(ox - FLANGE_T, sg * hole / 2 if sg > 0 else -gb.flange / 2, ox,
                gb.flange / 2 if sg > 0 else -hole / 2, "printed")
            if project:
                tw = 0.375
                d.R(ox - FLANGE_T - project, sg * hole / 2 if sg > 0 else -hole / 2 - tw,
                    ox - FLANGE_T, hole / 2 + tw if sg > 0 else -hole / 2, "printed")
        d.R(ox - FLANGE_T - project, -hole / 2, ox + T, hole / 2, "vent")
        d.L(ox - FLANGE_T - project - 0.3, 0, ox + T + 0.3, 0, "axis")
        d.T_(ox + T / 2 - project / 2 - FLANGE_T / 2, 2.35, title, "h")
        d.DV(-hole / 2, hole / 2, d.px(ox + T) + 28, f"{dec(hole, 3)} entrance", xref=ox + T, left=False)
        d.DV(-gb.flange / 2, gb.flange / 2, d.px(ox - FLANGE_T - project) - 24, f"{dec(gb.flange)} flange", xref=ox - FLANGE_T - project)
        d.DV(-bit / 2, bit / 2, d.px(ox + T) + 74, f"{frac(bit)} bit", xref=ox + T, left=False)
        d.DH(ox, ox + T, d.py(-2.0) + 20, f"{frac(T)} panel", yref=-2.0, below=True)
    portal_sec(2.5, 0.0, "Flush portal", 0)
    d.leader(d.px(2.5 - FLANGE_T / 2), d.py(gb.flange / 2) + 4, d.px(2.5) - 80, d.py(gb.flange / 2) - 40, f"{frac(FLANGE_T)} flange with a 45° bead", "end")
    portal_sec(7.4, TUNNEL_PROJECT, "Tunnel portal", 0)
    d.leader(d.px(7.4 - FLANGE_T - TUNNEL_PROJECT / 2), d.py(hole / 2 + 0.375) - 4, d.px(7.4 - FLANGE_T - TUNNEL_PROJECT / 2) - 30, d.py(hole / 2 + 0.375) - 60,
             f"{frac(TUNNEL_PROJECT)} throat", "end")
    # latch face view, at right
    ox, oy = 11.8, 0.0
    d.add(f'<g>')
    arm = [(ox - LATCH_W / 2, oy), (ox - LATCH_W / 2, oy + LATCH_REACH), (ox + LATCH_W / 2, oy + LATCH_REACH), (ox + LATCH_W / 2, oy)]
    d.R(ox - LATCH_W / 2, oy, ox + LATCH_W / 2, oy + LATCH_REACH, "printed")
    d.C(ox, oy, LATCH_HUB / 2, "printed")
    d.C(ox, oy + LATCH_REACH, LATCH_W / 2, "printed")
    d.C(ox, oy, 0.1, "screw")
    d.C(ox, oy + 1.0, 0.075, "screw")
    d.add('</g>')
    d.T_(ox, oy - 0.9, "Latch, face view", "h")
    d.DV(oy, oy + LATCH_REACH + LATCH_W / 2, d.px(ox + LATCH_W / 2) + 34, f"{frac(LATCH_REACH + LATCH_W / 2)} to tip", xref=ox + LATCH_W / 2, left=False)
    d.DH(ox - LATCH_W / 2, ox + LATCH_W / 2, d.py(oy + LATCH_REACH + LATCH_W / 2) - 20, f"{frac(LATCH_W)}", yref=oy + LATCH_REACH + LATCH_W / 2)
    d.leader(d.px(ox), d.py(oy), d.px(ox) - 70, d.py(oy) + 60, "#8 × 1¼ stainless into the panel edge", "end")
    d.leader(d.px(ox), d.py(oy + 1.0), d.px(ox) - 70, d.py(oy + 1.0) + 8, "#6 × ½ lock screw (optional)", "end")
    # caps
    ox, oy = 11.8, -3.4
    d.T_(ox, oy + 0.7, "Pivot cap and fixed cap", "h")
    for k, (lbl, L_) in enumerate((("pivot", T + GAP), ("fixed", T))):
        x0 = ox - 1.5 + k * 1.9
        d.R(x0, oy - L_ + 0.0, x0 + CAP_PANEL_HOLE - 2 * FIT, oy, "printed") if False else None
        d.R(x0 + (CAP_FLANGE - CAP_PANEL_HOLE) / 2, oy - L_, x0 + (CAP_FLANGE + CAP_PANEL_HOLE) / 2, oy, "printed")
        d.R(x0, oy, x0 + CAP_FLANGE, oy + 0.12, "printed")
        d.R(x0 + (CAP_FLANGE - CAP_BORE) / 2, oy - L_, x0 + (CAP_FLANGE + CAP_BORE) / 2, oy + 0.12, "vent")
        d.T_(x0 + CAP_FLANGE / 2, oy - L_ - 0.35, f"{lbl} cap", "n")
        d.T_(x0 + CAP_FLANGE / 2, oy - L_ - 0.65, f"{frac(L_)} long", "n")
    d.save(path, "Printed parts in section: flush and tunnel entrance portals, the turn latch, and the pivot and fixed caps", EXTRA)


def report(g):
    n = SimpleNamespace
    area = lambda w, h: w * h
    parts_ = [
        ("Front/back panels", 2, g.W, g.apex),
        ("Fixed wall", 1, g.floor, g.door_h),
        ("Door", 1, g.door_w, g.door_h),
        ("Floor", 1, g.fl_w, g.fl_w),
        ("Roof boards", 2, g.roof_w, g.roof_l),
    ]
    sq = sum(q * w * h for _, q, w, h in parts_)
    bf = sq * T / 144 * (12 / 12)          # board feet at 3/4 thick: area x 0.75 / 144 gives bf for 1 in nominal basis
    print(f"\n=== {g.name} ===")
    print(f"outside {frac(g.W)} square; floor {frac(g.floor)}; eave {frac(g.eave)}; apex {frac(g.apex)}; ridge top {frac(g.ridge_top)}")
    print(f"panel h/w {g.panel_h / g.W:.2f}; overall (ridge) h/w {g.ridge_top / g.W:.2f}; roof across {frac(2 * g.run)}")
    print(f"hole centre {frac(g.hole_cy)} abs ({frac(g.hole_c)} above floor); lower edge {frac(g.hole_bottom_above_floor)} above floor")
    print(f"door {frac(g.door_w)} x {frac(g.door_h)}; pivot y {frac(g.pivot_y)}; pivot x {frac(g.pivot_x)}; latch y {frac(g.latch_y)}")
    print(f"roof board {dec(g.roof_w, 3)} x {frac(g.roof_l)}; blade tilt {g.pitch_deg:.1f} deg; slope length underside {g.run / g.cos:.3f}")
    print(f"door opens {g.swing_max:.1f} deg before the roof edge")
    print(f"net area {sq:.0f} sq in = {sq * T / 12 / 12 :.2f} bd ft at 3/4 (1 bd ft = 144 sq in x 1 in); 4/4 basis {sq / 144:.2f} bd ft")
    for name, q, w, h in parts_:
        print(f"  {name:<20} x{q}  {dec(w, 3)} x {dec(h, 3)}")


def check(g):
    hole = max(g.holes)
    assert g.hole_cy + g.flange / 2 < g.apex - 0.75, "portal flange too close to the roof"
    assert g.hole_cy - g.flange / 2 > g.floor_top, "flange reaches the floor"
    assert g.hole_cy + hole / 2 < g.eave, "hole above the eave line"
    assert g.hole_bottom_above_floor >= 5.5, "hole too low above the floor"
    assert g.swing_max >= 60, f"door only opens {g.swing_max} degrees"
    assert g.door_h > g.pivot_y > 0 and g.latch_y < g.hole_cy - hole / 2
    assert g.flange < g.W - 2 * 0.6, "flange too wide for the panel"
    assert CAP_FLANGE <= T - 0.1, "cap flange hangs over the panel edge"
    assert LATCH_REACH + T / 2 > T + GAP + 0.5, "latch arm does not overlap the door enough"
    assert g.tip_under > g.eave - OVH * PITCH - 1e-6


def main():
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    for z in SIZES.values():
        g = geom(z)
        check(g)
        for fn, name in ((front, "front"), (side, "side"), (section, "section"), (long, "long"), (parts, "parts")):
            fn(g, os.path.join(out, f"birdhouse-{z.key}-{name}.svg"))
        report(g)
    details(os.path.join(out, "birdhouse-details.svg"))


if __name__ == "__main__":
    main()
