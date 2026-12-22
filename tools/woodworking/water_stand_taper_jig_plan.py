#!/usr/bin/env python3
"""Top-down (plan) and end-on views of the taper jig for the mid-century water-filter stand's legs.

Usage: python3 tools/woodworking/water_stand_taper_jig_plan.py
Writes public/static/woodworking/water-stand-mcm-taper-jig-plan.svg

Inches. Every number is imported from water_stand_taper_jig_drawing.py (the isometric view), so the two drawings
cannot disagree. Plan: X along the feed (the trailing end, where the foot sits, at the left), edge A (against the
fence) at the top, edge B (the blade side) at the bottom. Distances up the page from B are called "from B".
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_craftsman_drawings import Drawing, frac
from puzzle_easel_drawings import EXTRA as _E
import water_stand_taper_jig_drawing as J

OUT = J.OUT
S = 28.0                       # px per inch in the plan
OX, OY = 150, 150               # pixel origin: x = 0 on the carrier's trailing end, y = the top edge (A)
A_ = J.ANGLE
CA, SA = math.cos(A_), math.sin(A_)
CW = J.CARRIER_W


def to_xy(u, v):
    """A point in the rail's frame (u along the rail line from the foot, v across it, + toward the fence) →
    (x along the carrier, distance from B)."""
    return (J.X_FOOT + u * CA - v * SA, J.line_y(J.X_FOOT) + u * SA + v * CA)


def P(x, yb):
    """(x along the carrier, distance up from B) → pixels."""
    return OX + x * S, OY + (CW - yb) * S


def pts(poly):
    return " ".join(f"{P(x, y)[0]:.1f},{P(x, y)[1]:.1f}" for x, y in poly)


def frac32(v):
    n = round(v * 32)
    whole, rem = divmod(n, 32)
    if rem == 0:
        return f"{whole}″"
    num, den = rem, 32
    while num % 2 == 0:
        num //= 2
        den //= 2
    return f"{whole} {num}/{den}″" if whole else f"{num}/{den}″"


def main():
    W, H = 1260, 1240
    d = Drawing(W, H, OX, 0, s=S)
    add = d.add
    d.text(20, 30, "TAPER JIG, TOP-DOWN", "h", "start")
    d.text(20, 50, "Looking down on the jig on the saw table. The feed runs left to right; the fence is at the top, the blade at the bottom.", "n", "start")
    d.text(20, 68, f"Every distance is measured from edge B, the carrier's blade-side edge, up the page. Rail line: {frac(J.RAIL_AT_FOOT)} at the {frac(J.X_FOOT)} mark, {frac(J.RAIL_AT_P1)} at the {frac(J.X_P1)} mark.", "n", "start")

    # fence and blade
    fx0, fy0 = P(-1.2, CW + 0.9)
    fx1, fy1 = P(J.CARRIER_L + 1.2, CW)
    add(f'<rect x="{fx0:.1f}" y="{fy0:.1f}" width="{fx1 - fx0:.1f}" height="{fy1 - fy0:.1f}" fill="#d9dde1" stroke="#6b7278" stroke-width="1.2"/>')
    d.text((fx0 + fx1) / 2, fy0 + 17, "RIP FENCE", "n")
    bx0, by0 = P(-1.2, 0)
    bx1, by1 = P(J.CARRIER_L + 1.2, -1.6)
    add(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1 - bx0:.1f}" height="{by1 - by0:.1f}" fill="#fbeeea" stroke="none"/>')

    # carrier
    cx0, cy0 = P(0, CW)
    cx1, cy1 = P(J.CARRIER_L, 0)
    add(f'<rect class="wood" x="{cx0:.1f}" y="{cy0:.1f}" width="{cx1 - cx0:.1f}" height="{cy1 - cy0:.1f}" fill="{J.CARRIER_C}"/>')

    # foot stop
    sx0, sy0 = P(J.X_FOOT - 1.0, J.line_y(J.X_FOOT) + J.RAIL_T)
    sx1, sy1 = P(J.X_FOOT, 0)
    add(f'<rect class="wood" x="{sx0:.1f}" y="{sy0:.1f}" width="{sx1 - sx0:.1f}" height="{sy1 - sy0:.1f}" fill="{J.STOP_C}"/>')

    # risers
    for cx in J.CLAMP_X:
        rx0, ry0 = P(cx - J.RISER_L / 2, 3.55 + J.RISER_W / 2)
        rx1, ry1 = P(cx + J.RISER_L / 2, 3.55 - J.RISER_W / 2)
        add(f'<rect class="wood" x="{rx0:.1f}" y="{ry0:.1f}" width="{rx1 - rx0:.1f}" height="{ry1 - ry0:.1f}" fill="{J.RISER_C}"/>')

    # rail (beyond the line, toward the fence) and stick (between the line and B, hanging over B at the foot)
    rail = [to_xy(0, 0), to_xy(32.5, 0), to_xy(32.5, J.RAIL_T), to_xy(0, J.RAIL_T)]
    add(f'<polygon class="wood" points="{pts(rail)}" fill="{J.RAIL_C}"/>')
    stick = [to_xy(0, -J.LEG), to_xy(J.STICK_L, -J.LEG), to_xy(J.STICK_L, 0), to_xy(0, 0)]
    add(f'<polygon class="wood" points="{pts(stick)}" fill="{J.STICK_C}" fill-opacity="0.9"/>')
    foot_in = to_xy(0, -J.LEG)
    p1 = to_xy(J.RUN, -J.LEG)
    waste = [foot_in, (foot_in[0], 0.0), (p1[0], 0.0)]
    add(f'<polygon points="{pts(waste)}" fill="{J.WASTE}" stroke="#b0452b" stroke-width="1" stroke-dasharray="4 3"/>')

    # blade plane
    ax0, ay0 = P(-1.2, 0)
    ax1, ay1 = P(J.CARRIER_L + 1.2, 0)
    add(f'<line x1="{ax0:.1f}" y1="{ay0:.1f}" x2="{ax1:.1f}" y2="{ay1:.1f}" stroke="{J.RED}" stroke-width="2"/>')
    d.text(ax1 - 4, ay0 + 22, "BLADE PLANE = EDGE B (the blade runs along this line; the waste falls away below it)", "angt", "end")

    # hold-down pads, on the rail-side half of the stick's top
    for cx in J.CLAMP_X:
        px, py = P(cx, J.line_y(cx) - 0.4)
        add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.3 * S:.1f}" fill="#3a3a3a"/>')
        d.text(OX + cx * S, P(0, 3.55 + J.RISER_W / 2)[1] - 6, f"clamp at {frac(cx)}", "n")

    # feed arrow and end labels
    fa_y = fy0 - 14
    add(f'<line class="dim" x1="{P(0, 0)[0]:.1f}" y1="{fa_y:.1f}" x2="{P(10, 0)[0]:.1f}" y2="{fa_y:.1f}" marker-end="url(#a)"/>')
    d.text(P(10, 0)[0] + 8, fa_y + 4, "FEED", "t", "start")
    d.text(P(0, 0)[0], fy0 - 30, "trailing end (foot)", "n", "start")
    d.text(P(J.CARRIER_L, 0)[0], fy0 - 30, f"leading end (head): the stick overhangs it by {frac(J.X_FOOT + J.STICK_L - J.CARRIER_L)}", "n", "end")
    d.text(cx0 - 8, P(0, CW)[1] + 4, "A", "t", "end")
    d.text(cx0 - 8, P(0, 0)[1] + 4, "B", "t", "end")

    # dimensions from B at the two ends of the rail line
    def from_b(x, tx, label, lx_anchor):
        yb = J.line_y(x)
        px_t, py_t = P(x, yb)
        px_b, py_b = P(x, 0)
        add(f'<line class="ext" x1="{px_t:.1f}" y1="{py_t:.1f}" x2="{tx:.1f}" y2="{py_t:.1f}"/>')
        add(f'<line class="ext" x1="{px_b:.1f}" y1="{py_b:.1f}" x2="{tx:.1f}" y2="{py_b:.1f}"/>')
        add(f'<line class="dim" x1="{tx:.1f}" y1="{py_t:.1f}" x2="{tx:.1f}" y2="{py_b:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        d.text(tx + (-6 if lx_anchor == "end" else 6), (py_t + py_b) / 2 + 4, label, "t", lx_anchor)
    from_b(J.X_FOOT, P(1.0, 0)[0], frac(J.RAIL_AT_FOOT), "end")
    from_b(J.X_P1, P(J.CARRIER_L - 0.3, 0)[0], frac(J.RAIL_AT_P1), "start")
    for i, t in enumerate(["Measure to the face of the rail that touches the stick",
                           "(its blade-side face), not to the rail's far face."]):
        d.text(P(0.4, 0)[0], P(0, 5.6)[1] + 15 * i, t, "n", "start")

    # callouts
    px, py = P(7.0, CW - 0.4)
    d.text(px, py, f"carrier {frac(J.CARRIER_T)} ply or MDF, {frac(CW)} × {frac(J.CARRIER_L)}", "n", "start")
    sxm, sym = to_xy(19, -0.95)
    sp = P(sxm, sym)
    d.text(sp[0], sp[1] + 4, f"LEG STICK {frac(J.LEG)} square, 35″ blank, foot at {frac(J.X_FOOT)}", "n", "middle")
    rx, ry = to_xy(20, J.RAIL_T / 2)
    rp = P(rx, ry)
    d.text(rp[0], rp[1] + 4, f"RAIL {frac(J.RAIL_T)} × {frac(J.RAIL_H)}", "n", "middle")
    wp = P(foot_in[0] + 1.6, 0.0)
    d.leader(P(foot_in[0] + 0.6, -0.15)[0], P(foot_in[0] + 0.6, -0.15)[1], wp[0] + 40, wp[1] + 46,
             f"waste: {frac(J.TAKE)} wide at the foot, zero at P1", "start", "angt")
    sp2 = P(J.X_FOOT - 0.5, J.line_y(J.X_FOOT) + J.RAIL_T)
    d.leader(sp2[0], sp2[1], sp2[0] - 18, sp2[1] - 40, "foot stop", "end")
    pp = P(J.X_P1, 0)
    d.leader(pp[0], pp[1], pp[0] + 4, pp[1] + 46, f"P1: stick's blade-side face meets B here ({frac(J.RUN)} from the foot)", "end", "angt")

    # chain of stations along the bottom
    row = P(0, 0)[1] + 130
    ext_y = P(0, -1.6)[1]
    def tick(x):
        px = P(x, 0)[0]
        add(f'<line class="ext" x1="{px:.1f}" y1="{ext_y:.1f}" x2="{px:.1f}" y2="{row:.1f}"/>')
    for x in (0, J.X_FOOT, J.X_P1, J.CARRIER_L):
        tick(x)
    d.dim_h(0, J.X_FOOT, row, frac(J.X_FOOT), below=True)
    d.dim_h(J.X_FOOT, J.X_P1, row, f"{frac(J.RUN)}  (foot mark to P1 mark)")
    d.dim_h(J.X_P1, J.CARRIER_L, row, frac(J.CARRIER_L - J.X_P1), below=True)
    d.dim_h(0, J.CARRIER_L, row + 30, f"{frac(J.CARRIER_L)} carrier", below=True)
    d.text(P(0, 0)[0], row + 62,
           "All distances from the carrier's trailing end (the left end). The stop's face is the 3″ mark; the P1 mark is 31″ further on.",
           "n", "start")

    # layout table: where the rail face sits at each station
    ty = row + 96
    d.text(P(0, 0)[0], ty, "LAYOUT: distance from B to the rail face that touches the stick", "h", "start")
    st = [J.X_FOOT, 10.0, 18.5, 26.0, J.X_P1]
    for i, x in enumerate(st):
        px = P(x, 0)[0]
        d.text(px, ty + 24, f"at {x:g}″", "n")
        d.text(px, ty + 42, frac32(J.line_y(x)), "t")
        d.text(px, ty + 58, f"{J.line_y(x):.3f}″", "n")
    d.text(P(0, 0)[0], ty + 84, f"Check: the line is {frac(J.TAKE)} over {frac(J.RUN)} ({math.degrees(A_):.2f}°), so the 18½″ mark must read exactly {frac32(J.line_y(18.5))}. "
           "Mark the two ends, snap or pencil the line, then confirm the middle before gluing the rail.", "n", "start")

    # end-on section at the foot
    s2 = 60.0
    x0, zb = 150, 1090                      # fence side (A) at x0, table top at zb
    def E(yb, z):
        return x0 + (CW - yb) * s2, zb - z * s2
    ez = J.CARRIER_T
    d.text(20, 800, "END-ON AT THE FOOT (looking down the feed: fence on the left, blade on the right)", "h", "start")
    ax_, ay_ = E(CW, 0)
    bx_, by_ = E(0, ez)
    add(f'<rect class="wood" x="{ax_:.1f}" y="{by_:.1f}" width="{bx_ - ax_:.1f}" height="{ay_ - by_:.1f}" fill="{J.CARRIER_C}"/>')
    r0 = E(J.RAIL_AT_FOOT + J.RAIL_T, ez + J.RAIL_H)
    r1 = E(J.RAIL_AT_FOOT, ez)
    add(f'<rect class="wood" x="{r0[0]:.1f}" y="{r0[1]:.1f}" width="{r1[0] - r0[0]:.1f}" height="{r1[1] - r0[1]:.1f}" fill="{J.RAIL_C}"/>')
    k0 = E(J.RAIL_AT_FOOT, ez + J.LEG)
    k1 = E(J.RAIL_AT_FOOT - J.LEG, ez)
    add(f'<rect class="wood" x="{k0[0]:.1f}" y="{k0[1]:.1f}" width="{k1[0] - k0[0]:.1f}" height="{k1[1] - k0[1]:.1f}" fill="{J.STICK_C}" fill-opacity="0.9"/>')
    wq0 = E(0, ez + J.LEG)
    wq1 = E(J.RAIL_AT_FOOT - J.LEG, ez)
    add(f'<rect x="{wq0[0]:.1f}" y="{wq0[1]:.1f}" width="{wq1[0] - wq0[0]:.1f}" height="{wq1[1] - wq0[1]:.1f}" fill="{J.WASTE}" stroke="#b0452b" stroke-width="1" stroke-dasharray="4 3"/>')
    bl = E(0, 0)
    add(f'<rect x="{bl[0]:.1f}" y="{zb - 2.4 * s2:.1f}" width="5" height="{2.4 * s2:.1f}" fill="{J.RED}"/>')
    add(f'<line x1="{x0 - 40:.1f}" y1="{zb:.1f}" x2="{bx_ + 120:.1f}" y2="{zb:.1f}" stroke="#333" stroke-width="1.6"/>')
    d.text(bl[0] + 12, zb - 2.4 * s2 - 6, "blade (about 2⅜″ up) runs along B", "angt", "start")
    d.text(ax_, ay_ + 18, "A (against the fence)", "n", "start")
    d.text(bx_, ay_ + 18, "B", "t", "middle")
    # dimension: ⅞ from B to the rail's stick-side face, ⅝ overhang
    dy = zb + 36
    for xx in (bl[0], r1[0], k1[0]):
        add(f'<line class="ext" x1="{xx:.1f}" y1="{zb:.1f}" x2="{xx:.1f}" y2="{dy + 6:.1f}"/>')
    add(f'<line class="dim" x1="{r1[0]:.1f}" y1="{dy:.1f}" x2="{bl[0]:.1f}" y2="{dy:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text((r1[0] + bl[0]) / 2, dy + 16, f"{frac(J.RAIL_AT_FOOT)} (rail face to B)", "t")
    add(f'<line class="dim" x1="{k1[0]:.1f}" y1="{dy + 30:.1f}" x2="{bl[0]:.1f}" y2="{dy + 30:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    add(f'<line class="ext" x1="{k1[0]:.1f}" y1="{dy + 6:.1f}" x2="{k1[0]:.1f}" y2="{dy + 36:.1f}"/>')
    add(f'<line class="ext" x1="{bl[0]:.1f}" y1="{dy + 6:.1f}" x2="{bl[0]:.1f}" y2="{dy + 36:.1f}"/>')
    d.text((k1[0] + bl[0]) / 2, dy + 46, f"{frac(J.TAKE)} overhang = waste", "t")
    d.text(r0[0] - 8, r0[1] + 14, "rail", "n", "end")
    # callouts at the right
    lx = bx_ + 150
    mid = (k0[1] + k1[1]) / 2
    rows = [
        (k0[0] + (k1[0] - k0[0]) / 2, k0[1], k0[1] - 70, "TOP: the second INSIDE face, clamp pad presses here"),
        (k1[0] - 2, mid - 12, mid - 30, "BLADE SIDE: the INSIDE face being cut hangs over B"),
        (k1[0] - (k1[0] - k0[0]) / 2, k1[1], k1[1] + 90, "BOTTOM: an OUTSIDE face lies on the carrier"),
    ]
    for px, py, ty_, t in rows:
        d.leader(px, py, lx - 8, ty_, t, "start")
    d.leader(k0[0], mid + 10, lx - 8, mid + 44, "RAIL SIDE: the other OUTSIDE face touches the rail", "start")
    d.text(20, 1200,
           "After the first inside face is cut, turn the stick 90° so an untouched outside face lies on the carrier and the other outside face touches the rail.", "n", "start")
    d.text(20, 1218, "Never lay a tapered face down; it rocks.", "n", "start")

    d.save(os.path.join(OUT, "water-stand-mcm-taper-jig-plan.svg"),
           "Top-down plan of the taper jig with dimensions: carrier, angled rail line, foot stop, risers and pads, the leg stick overhanging the blade edge, and an end-on section", _E)
    print(f"plan: rail line {frac32(J.RAIL_AT_FOOT)} at {J.X_FOOT:g}, {frac32(J.line_y(18.5))} at 18.5, {frac32(J.RAIL_AT_P1)} at {J.X_P1:g}; {math.degrees(A_):.2f} deg")


if __name__ == "__main__":
    main()
