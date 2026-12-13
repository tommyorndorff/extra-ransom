#!/usr/bin/env python3
"""SVG drawings for the Corsi-Rosenthal air-cleaner box (four furnace filters, box fan on top).

Usage: python3 tools/woodworking/cr_box_drawings.py
Writes public/static/woodworking/cr-box-{plan,ring-panel,elevation,cap}.svg. Inches throughout.
public/static/woodworking-3d/generate_cr_box_stls.py imports this module's constants, so a change
here changes the printed cups: re-run both.

Layout: the four filters stand on edge in a pinwheel (each one's end butts the face of the next),
so the outside is (filter width + filter thickness) square. A printed cup at each of the four
corners, top and bottom, holds the filter ends; a square socket in each cup takes a plywood post
at the inside corner. A plywood panel closes the bottom, a ring of four plywood strips carries the fan.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac

# ---- stated -------------------------------------------------------------------------------
FILT_W, FILT_T = 19.5, 0.875          # filter, actual (stated)
FAN = 20.5                            # box fan outside, square (stated)
# ---- chosen -------------------------------------------------------------------------------
PLY = 0.71                            # "3/4 in" plywood, measured 0.71 +/- 0.01 in (stated); change it if you buy different stock
CLR = 1 / 32                          # slot clearance each side of a filter (chosen)
WALL = 1 / 8                          # cup wall (chosen)
FLOOR = 1 / 8                         # cup floor (chosen)
CUP_D = 1.0                           # how far a filter goes into a cup (chosen)
ARM = 2.5                             # cup arm length along each filter (chosen)
SOCK_CLR = 0.04                       # socket clearance round the post (chosen)
RING_W = 2.0                          # fan-ring strip width (chosen)
TAPE = 3 / 16                         # closed-cell foam tape, uncompressed (chosen)
FAN_H = 5.0                           # box fan depth (est.)
# ---- derived ------------------------------------------------------------------------------
OUT_F = FILT_W + FILT_T               # outside of the pinwheel
CAP_OFF = CLR + WALL                  # cup outer wall beyond the filter's corner
BOX = OUT_F + 2 * CAP_OFF             # outside of cups, ring and panel
SOCKET = PLY + SOCK_CLR
SOCK_X0 = FILT_T + CLR + WALL         # socket start, filter-corner coordinates
POST_C = SOCK_X0 + SOCKET / 2         # post centre from the filter's outer face
POST_LEN = FILT_W + 2 * FLOOR         # post: panel top to ring underside
RING_L = BOX - RING_W                 # ring strip length (pinwheel)
CAP_W = ARM + CAP_OFF                 # cup footprint, each way
H_TOT = PLY + POST_LEN + PLY          # panel + posts + ring

def frac(v):
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    if whole and "/" in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return s

# ---- checks -------------------------------------------------------------------------------
assert FAN <= BOX, "fan must sit inside the ring's outline"
assert RING_W > POST_C + CAP_OFF + 0.25, "post screw would miss the ring strip"
assert 2 * ARM < FILT_W / 2, "cups would nearly meet along a filter"
assert SOCK_X0 + SOCKET + WALL < ARM, "socket block must fit inside the arm length"
assert RING_W > 1.5 and RING_W < (BOX - FILT_W + FILT_T) / 2 + 1.5, "ring opening smaller than the filters' inside"
assert BOX - 2 * RING_W > 16, "fan opening choked"

def in_box(p, k):
    """Rotate a point about the pinwheel's centre, k quarter turns anticlockwise (filter coords)."""
    c = OUT_F / 2
    x, y = p[0] - c, p[1] - c
    for _ in range(k % 4):
        x, y = -y, x
    return (c + x, c + y)

def rrect(r, k):
    a, b = in_box((r[0], r[1]), k), in_box((r[2], r[3]), k)
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))

FILTERS = {"A": (0, 0, FILT_W, FILT_T), "B": (FILT_W, 0, OUT_F, FILT_W),
           "C": (FILT_T, FILT_W, OUT_F, OUT_F), "D": (0, FILT_T, FILT_T, OUT_F)}
CAP_RECTS = [(-CAP_OFF, -CAP_OFF, ARM, FILT_T + CLR + WALL), (-CAP_OFF, -CAP_OFF, FILT_T + CLR + WALL, ARM),
             (FILT_T + CLR, FILT_T + CLR, SOCK_X0 + SOCKET + WALL, SOCK_X0 + SOCKET + WALL)]
POST_R = (POST_C - PLY / 2, POST_C - PLY / 2, POST_C + PLY / 2, POST_C + PLY / 2)
RING = {"S": (0, 0, RING_L, RING_W), "E": (RING_L, 0, BOX, RING_L), "N": (RING_W, RING_L, BOX, BOX), "W": (0, RING_W, RING_W, BOX)}
SCREWS = [in_box((POST_C, POST_C), k) for k in range(4)]            # filter coords
for sxy in SCREWS:                                                   # box coords = filter coords + CAP_OFF
    bx, by = sxy[0] + CAP_OFF, sxy[1] + CAP_OFF
    assert any(r[0] + .25 <= bx <= r[2] - .25 and r[1] + .25 <= by <= r[3] - .25 for r in RING.values()), (bx, by)

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
EXTRA = """
<style>
  .filt{fill:#cfe3ef;stroke:#3a5a70;stroke-width:1.2;fill-opacity:.85}
  .cap{fill:#e7a15a;stroke:#7a3d10;stroke-width:1.2;fill-opacity:.8}
  .capd{fill:#e7a15a;stroke:#7a3d10;stroke-width:1.3}
  .post{fill:#e8d3a8;stroke:#4a3320;stroke-width:1.2}
  .ply{fill:#e8d3a8;stroke:#4a3320;stroke-width:1.3}
  .ringo{fill:none;stroke:#4a3320;stroke-width:1.2;stroke-dasharray:8 4}
  .fan{fill:#e6e6e6;stroke:#555;stroke-width:1.2}
  .fano{fill:none;stroke:#555;stroke-width:1.2;stroke-dasharray:3 3}
  .wrap{fill:#9ec6e8;stroke:#2d5f8a;stroke-width:1;fill-opacity:.35}
  .slot{fill:#fff;stroke:#7a3d10;stroke-width:1}
  .scr{fill:#b0452b;stroke:none}
  .dom{fill:#b0452b;stroke:none;fill-opacity:.8}
</style>
"""

def R(d, r, cls, yflip=True, off=0.0):
    """Rectangle given in plan coordinates (y up) -> svg, with an optional shift."""
    x1, y1, x2, y2 = r[0] + off, r[1] + off, r[2] + off, r[3] + off
    d.rect(x1, -y2, x2, -y1, cls)

def plan(path):
    s = 28
    d = Drawing(780, 830, 100, 100 + BOX * s, s=s)
    d.text(20, 26, f"Plan, ring and fan removed: filters, cups, posts — 1 in = {s} px", "h", "start")
    for k in range(4):
        for r in CAP_RECTS:
            R(d, rrect(r, k), "cap")
    for k, r in FILTERS.items():
        R(d, r, "filt")
    for k in range(4):
        R(d, rrect(POST_R, k), "post")
    # filter labels
    d.text(d.x(FILT_W / 2), d.y(-FILT_T / 2) + 4, "filter 1", "n")
    d.text(d.x(FILT_W + FILT_T / 2), d.y(-FILT_W / 2) + 4, "filter 2", "n")
    d.text(d.x(OUT_F / 2 + FILT_T / 2), d.y(-FILT_W - FILT_T / 2) + 4, "filter 3", "n")
    d.text(d.x(FILT_T / 2), d.y(-FILT_W / 2) + 4, "4", "n")
    d.text(d.x(OUT_F / 2), d.y(-OUT_F / 2) + 4, "air path (inside 18⅝″ square)", "n")
    # dashed ring and fan outlines
    d.add(f'<rect class="ringo" x="{d.x(-CAP_OFF):.1f}" y="{d.y(-(OUT_F + CAP_OFF)):.1f}" width="{BOX * s:.1f}" height="{BOX * s:.1f}"/>')
    f0 = (BOX - FAN) / 2 - CAP_OFF
    d.add(f'<rect class="fano" x="{d.x(f0):.1f}" y="{d.y(-(f0 + FAN)):.1f}" width="{FAN * s:.1f}" height="{FAN * s:.1f}"/>')
    d.dim_h(-CAP_OFF, OUT_F + CAP_OFF, d.y(0) + 40, f"{frac(BOX)} over the cups (ring and panel match)", pyo=d.y(0) + 6)
    d.dim_h(0, OUT_F, d.y(0) + 70, f"{frac(OUT_F)} over the filters", pyo=d.y(0) + 6)
    d.dim_v(0, FILT_T, d.x(-CAP_OFF) - 30, f"{frac(FILT_T)}", pxo=d.x(-CAP_OFF))
    d.dim_h(0, ARM, d.y(-OUT_F) - 38, f"cup arm {frac(ARM)}", pyo=d.y(-OUT_F) - 6)
    d.text(20, 790, "Orange: printed cups (also at the top, upside down). Tan: plywood posts. Dashed: ring edge and the fan's 20½″ outline.", "n", "start")
    d.text(20, 812, f"Pinwheel: each filter's end butts the face of the next; the four corners are identical, so one cup design serves all eight.", "n", "start")
    d.save(path, "Plan of the Corsi-Rosenthal box: four filters in a pinwheel, a printed cup and a plywood post at every corner", EXTRA)

def ring_panel(path):
    s = 18
    d = Drawing(860, 580, 40, 70 + BOX * s, s=s)
    d.text(20, 26, f"Fan ring (left) and bottom panel (right) — 1 in = {s} px", "h", "start")
    gap = BOX + 1.5
    def Rb(r, cls, ox=0.0):
        d.rect(r[0] + ox, -r[3], r[2] + ox, -r[1], cls)
    for n, r in RING.items():
        Rb(r, "ply")
    d.text(d.x(RING_L / 2), d.y(-RING_W / 2) + 4, f"S: {frac(RING_L)} × {frac(RING_W)}", "n")
    d.text(d.x(BOX - RING_W / 2), d.y(-RING_L / 2) + 4, "E", "n")
    d.text(d.x(BOX / 2 + RING_W / 2), d.y(-(BOX - RING_W / 2)) + 4, "N", "n")
    d.text(d.x(RING_W / 2), d.y(-BOX / 2) + 4, "W", "n")
    # dominoes: S east end into E, E north end into N, N west end into W, W south end into S
    for (cx, cy, hz) in [(RING_L, RING_W / 2, True), (BOX - RING_W / 2, RING_L, False), (RING_W, BOX - RING_W / 2, True), (RING_W / 2, RING_W, False)]:
        w, h = (0.9, 0.22) if hz else (0.22, 0.9)
        d.rect(cx - w / 2, -(cy + h / 2), cx + w / 2, -(cy - h / 2), "dom")
    for sxy in SCREWS:
        bx, by = sxy[0] + CAP_OFF, sxy[1] + CAP_OFF
        d.add(f'<circle class="scr" cx="{d.x(bx):.1f}" cy="{d.y(-by):.1f}" r="4"/>')
    Rb((0, 0, BOX, BOX), "ply", gap)
    for sxy in SCREWS:
        bx, by = sxy[0] + CAP_OFF, sxy[1] + CAP_OFF
        d.add(f'<circle class="scr" cx="{d.x(bx + gap):.1f}" cy="{d.y(-by):.1f}" r="4"/>')
    d.text(d.x(gap + BOX / 2), d.y(-BOX / 2) + 4, f"panel {frac(BOX)} square", "n")
    f0 = (BOX - FAN) / 2
    d.add(f'<rect class="fano" x="{d.x(f0):.1f}" y="{d.y(-(f0 + FAN)):.1f}" width="{FAN * s:.1f}" height="{FAN * s:.1f}"/>')
    d.dim_h(0, BOX, d.y(0) + 34, f"{frac(BOX)}", pyo=d.y(0))
    d.dim_h(RING_W, BOX - RING_W, d.y(-BOX) - 26, f"opening {frac(BOX - 2 * RING_W)}", pyo=d.y(-BOX + RING_W))
    d.text(20, 520, "Red dots: #8 screw centres, one per post (drill and countersink from the ring's top and the panel's underside).", "n", "start")
    d.text(20, 542, f"Red bars on the ring: one 5×30 Domino per joint. Dashed square on the ring: the fan's {frac(FAN)} outline.", "n", "start")
    d.save(path, "Fan ring of four plywood strips in a pinwheel, and the square bottom panel, with screw positions", EXTRA)

def elevation(path):
    s = 24
    d = Drawing(840, 820, 150, 720, s=s)
    d.text(20, 26, f"South elevation (outside) — 1 in = {s} px", "h", "start")
    z_f = PLY + FLOOR                      # filter bottom
    z_t = PLY + POST_LEN                   # ring underside
    def Z(z): return -z
    def Rz(x1, z1, x2, z2, cls): d.rect(x1, -z2, x2, -z1, cls)
    Rz(0, 0, BOX, PLY, "ply")                                   # panel
    Rz(0, PLY, BOX, z_t, "wrap")                                # prefilter wrap
    Rz(CAP_OFF, z_f, CAP_OFF + FILT_W, z_f + FILT_W, "filt")    # filter 1 face-on
    for xs in (0, BOX - CAP_W):                                 # cups, top and bottom
        Rz(xs, PLY, xs + CAP_W, PLY + FLOOR + CUP_D, "capd")
        Rz(xs, z_t - FLOOR - CUP_D, xs + CAP_W, z_t, "capd")
    Rz(CAP_OFF + FILT_W, z_f, CAP_OFF + OUT_F, z_f + FILT_W, "filt")   # filter 2, end-on
    Rz(0, z_t, BOX, z_t + PLY, "ply")                           # ring
    f0 = (BOX - FAN) / 2
    Rz(f0, z_t + PLY, f0 + FAN, z_t + PLY + FAN_H, "fan")
    d.text(d.x(BOX / 2), d.y(-(z_t + PLY + FAN_H / 2)) + 4, f"box fan, {frac(FAN)} × {frac(FAN)} × about {frac(FAN_H)} (est.), blowing up", "n")
    d.text(d.x(BOX / 2), d.y(-(PLY + 9)) + 4, "filter, 19½″ square, seen through the wrap", "n")
    d.text(d.x(BOX / 2), d.y(-PLY / 2) + 4, "bottom panel", "n")
    d.text(d.x(BOX / 2), d.y(-(z_t + PLY / 2)) + 4, "fan ring", "n")
    d.dim_v(-(z_t + PLY), 0, d.x(0) - 50, f"{frac(H_TOT)} box", pxo=d.x(0))
    d.dim_v(-z_t, -PLY, d.x(BOX) + 40, f"posts {frac(POST_LEN)}", pxo=d.x(BOX))
    d.dim_h(0, BOX, d.y(0) + 34, f"{frac(BOX)}", pyo=d.y(0))
    d.dim_h(0, CAP_W, d.y(-(z_t + PLY + FAN_H)) - 14, f"cup {frac(CAP_W)}", pyo=d.y(-(z_t + PLY + FAN_H)))
    d.text(20, 800, "Orange: printed cups. Blue wash: MERV 8 prefilter wrapped round all four sides under the cam straps (not drawn).", "n", "start")
    d.save(path, "Elevation of the Corsi-Rosenthal box: panel, cups, filter, ring and fan", EXTRA)

def cap(path):
    s = 70
    d = Drawing(780, 640, 90, 90 + CAP_W * s, s=s)
    d.text(20, 26, f"Printed cup, one of eight — 1 in = {s} px; plan above, side section below", "h", "start")
    ox = CAP_OFF
    def Rp(r, cls): d.rect(r[0] + ox, -(r[3] + ox), r[2] + ox, -(r[1] + ox), cls)
    for r in CAP_RECTS:
        Rp(r, "capd")
    Rp((-CLR, -CLR, ARM, FILT_T + CLR), "slot")
    Rp((-CLR, -CLR, FILT_T + CLR, ARM), "slot")
    Rp((SOCK_X0, SOCK_X0, SOCK_X0 + SOCKET, SOCK_X0 + SOCKET), "post")
    d.text(d.x(ox + SOCK_X0 + SOCKET / 2), d.y(-(ox + SOCK_X0 + SOCKET / 2)) + 4, "post", "n")
    d.text(d.x(ox + 1.5), d.y(-(ox + FILT_T / 2)) + 4, "filter slot", "n")
    d.dim_h(0, CAP_W, d.y(0) + 30, f"{frac(CAP_W)}", pyo=d.y(0))
    d.dim_v(-CAP_W, 0, d.x(0) - 30, f"{frac(CAP_W)}", pxo=d.x(0))
    d.dim_h(ox - CLR, ox + FILT_T + CLR, d.y(-CAP_W) - 14, f"slot {frac(FILT_T + 2 * CLR)}", pyo=d.y(-ox))
    d.dim_h(ox + SOCK_X0, ox + SOCK_X0 + SOCKET, d.y(0) + 64, f"socket {frac(SOCKET)}", pyo=d.y(-(ox + SOCK_X0)))
    # side section along the slot (open at the arm's end), floor at the bottom
    zb = (470 - d.oy) / s                    # y of the floor underside, inches
    d.rect(0, zb - FLOOR - CUP_D, CAP_W, zb, "capd")
    d.rect(WALL, zb - FLOOR - CUP_D, CAP_W, zb - FLOOR, "slot")
    d.dim_v(zb - FLOOR - CUP_D, zb, d.x(CAP_W) + 30, f"{frac(FLOOR + CUP_D)}", pxo=d.x(CAP_W))
    d.text(d.x(CAP_W / 2), d.y(zb - FLOOR - CUP_D / 2) + 4, f"slot depth {frac(CUP_D)}", "n")
    d.text(20, 560, f"Floor {frac(FLOOR)}, walls {frac(WALL)}. Print floor-down, slot up. The slot is open at the end of each arm.", "n", "start")
    d.text(20, 582, "Turn it over for the top: the plan is symmetric about the diagonal, so the same cup fits all eight places.", "n", "start")
    d.save(path, "One printed corner cup: an L-shaped filter slot and a square post socket", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "cr-box-plan.svg"))
    ring_panel(os.path.join(OUT, "cr-box-ring-panel.svg"))
    elevation(os.path.join(OUT, "cr-box-elevation.svg"))
    cap(os.path.join(OUT, "cr-box-cap.svg"))
    print(f"filters {frac(FILT_W)} x {frac(FILT_T)}; outside of pinwheel {frac(OUT_F)}; inside air path {frac(FILT_W - FILT_T)}")
    print(f"cups: footprint {frac(CAP_W)}, height {frac(FLOOR + CUP_D)}, slot {frac(FILT_T + 2 * CLR)}, socket {frac(SOCKET)}")
    print(f"box (cups, ring, panel) {frac(BOX)} square; fan {frac(FAN)} leaves {(BOX - FAN) / 2:.3f} in each side")
    print(f"posts: 4 x {frac(PLY)} x {frac(PLY)} x {frac(POST_LEN)}; post centre {frac(POST_C)} in from the filter's outer face")
    print(f"ring: 4 strips {frac(PLY)} x {frac(RING_W)} x {frac(RING_L)}; opening {frac(BOX - 2 * RING_W)} square")
    print(f"panel: {frac(PLY)} x {frac(BOX)} x {frac(BOX)}; box height {frac(H_TOT)} before the fan; total {frac(H_TOT + FAN_H)} (fan est.)")
    print(f"foam tape slot: filter ends sit {frac(FLOOR)} off panel/ring; {frac(TAPE)} tape compresses to it")
    print(f"prefilter wrap: {frac(4 * BOX + 2)} x {frac(POST_LEN)} (4 sides + 2 in overlap)")
    area = FILT_W * FILT_W * 4
    print(f"filter face area {area:.0f} sq in = {area / 144:.1f} sq ft")

if __name__ == "__main__":
    main()
