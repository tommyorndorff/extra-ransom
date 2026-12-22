#!/usr/bin/env python3
"""Underside plan of the puzzle easel's board: where the prop's pivot pins go, with every distance from the
board's outside edges.

Usage: python3 tools/woodworking/puzzle_easel_pin_plan.py
Writes public/static/woodworking/puzzle-easel-pin-plan.svg

Inches. All numbers come from puzzle_easel_drawings.py, so the drawing cannot drift from the page.
View: the board lying face down on the bench, so you look at its underside. x runs across from the board's
left outside edge, u runs up the slope from the low (hinged) edge's outside face; the high edge is at the top.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_craftsman_drawings import Drawing
from puzzle_easel_drawings import (EXTRA, OUT, frac, BOARD_W, BOARD_L, RAIL_W, RAB_W, SP, LP, ARM_W, ARM_T, ARM_X,
                                   CHEEK_T, TONGUE_T, TONGUE_FIT, BLOCK_W, CHEEK_R, CHEEK_BACK, SCREW_AT, PIN_L, ROD)


def frac32(v):
    n = round(v * 32)
    whole, rem = divmod(n, 32)
    if rem == 0:
        return f"{whole}″"
    num, den = rem, 32
    while num % 2 == 0:
        num //= 2
        den //= 2
    return (f"{whole} " if whole else "") + f"{num}/{den}″"


PIN_X = ARM_X + ARM_W / 2                      # pin centre from the board's outside edge = the arm's centre line
assert abs(PIN_X - 1.9375) < 1e-9
TONGUE_H = TONGUE_T / 2
CH_IN = TONGUE_H + TONGUE_FIT                  # tongue centre line to a cheek's inner face
CH_OUT = CH_IN + CHEEK_T                       # ... to its outer face
assert abs(2 * CH_OUT - BLOCK_W) < 1e-9
assert ARM_X < PIN_X - CH_OUT, "the cheeks must sit inside the arm's width"
U_LOW_END = SP - CHEEK_BACK                    # the cheek's tail end, toward the low edge
U_HIGH_END = SP + CHEEK_R                      # the cheek's round end, toward the high edge


def main():
    W, H = 1200, 1420
    d = Drawing(W, H, 0, 0)
    add = d.add
    d.text(20, 30, "PUZZLE EASEL: WHERE THE PIVOT PINS GO (UNDERSIDE OF THE BOARD)", "h", "start")
    d.text(20, 50, "The board lies face down on the bench, low (hinged) edge at the bottom, high edge at the top. Measure from the board's OUTSIDE faces.", "n", "start")
    d.text(20, 66, f"Pin centre: {frac32(PIN_X)} in from the side edge, {frac(SP)} up from the low edge's outside face ({frac(BOARD_L - SP)} down from the high edge). Same on the other side, mirrored.", "n", "start")

    # ---------------------------------------------------------------- whole board
    s, ox, oy = 24.0, 90.0, 140.0
    X = lambda x: ox + x * s
    Y = lambda u: oy + (BOARD_L - u) * s
    def rect(x0, u0, x1, u1, cls, extra=""):
        add(f'<rect class="{cls}" x="{X(x0):.1f}" y="{Y(u1):.1f}" width="{(x1 - x0) * s:.1f}" height="{(u1 - u0) * s:.1f}" {extra}/>')
    def vline(x, u0, u1, cls, extra=""):
        add(f'<line class="{cls}" x1="{X(x):.1f}" y1="{Y(u0):.1f}" x2="{X(x):.1f}" y2="{Y(u1):.1f}" {extra}/>')
    def hline(u, x0, x1, cls, extra=""):
        add(f'<line class="{cls}" x1="{X(x0):.1f}" y1="{Y(u):.1f}" x2="{X(x1):.1f}" y2="{Y(u):.1f}" {extra}/>')

    rect(0, 0, BOARD_W, BOARD_L, "wood")
    add(f'<rect class="hid" x="{X(RAIL_W - RAB_W):.1f}" y="{Y(BOARD_L - RAIL_W + RAB_W):.1f}" width="{(BOARD_W - 2 * (RAIL_W - RAB_W)) * s:.1f}" height="{(BOARD_L - 2 * (RAIL_W - RAB_W)) * s:.1f}"/>')
    hline(SP, 0, BOARD_W, "ang", 'stroke-dasharray="8 4"')
    d.text(X(BOARD_W / 2), Y(SP) + 18, f"pivot axis: one line across the board, {frac(SP)} up from the low edge", "angt")
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        x0 = 0 if side == 0 else BOARD_W
        cx = x0 + sg * PIN_X
        xa, xb = sorted((x0 + sg * ARM_X, x0 + sg * (ARM_X + ARM_W)))
        rect(xa, SP - 12.5, xb, SP + CHEEK_R, "ghost", 'fill="none"')            # the folded arm, not glued
        for cs in (-1, 1):                                                       # the two cheeks
            xs = sorted((cx + cs * CH_IN, cx + cs * CH_OUT))
            rect(xs[0], U_LOW_END, xs[1], U_HIGH_END, "brass", 'fill="#cfa86a" stroke="#6b5420"')
        add(f'<line x1="{X(cx - PIN_L / 2):.1f}" y1="{Y(SP):.1f}" x2="{X(cx + PIN_L / 2):.1f}" y2="{Y(SP):.1f}" stroke="#6b5420" stroke-width="3"/>')
        add(f'<circle cx="{X(cx):.1f}" cy="{Y(SP):.1f}" r="3" fill="#1f5fa8"/>')
    d.text(X(BOARD_W / 2), Y(11) - 6, f"folded arm and rod (dashed): the arm hangs {frac(SP - 12.5)} from the low edge to its foot; rod at {frac(SP - LP)}", "n")
    d.text(X(BOARD_W / 2), Y(0) + 22, "LOW EDGE: the hinge line (outside face of the board's low rail)", "t")
    d.text(X(BOARD_W / 2), Y(BOARD_L) - 56, "HIGH EDGE (far edge): the prop pivots near here", "t")

    # dimensions: from each side edge, along the top
    dy = Y(BOARD_L) - 26
    for x0, x1 in ((0, PIN_X), (BOARD_W - PIN_X, BOARD_W)):
        for xx in (x0, x1):
            add(f'<line class="ext" x1="{X(xx):.1f}" y1="{dy:.1f}" x2="{X(xx):.1f}" y2="{Y(SP):.1f}"/>')
        add(f'<line class="dim" x1="{X(x0):.1f}" y1="{dy:.1f}" x2="{X(x1):.1f}" y2="{dy:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        d.text(X((x0 + x1) / 2), dy - 6, f"{frac32(PIN_X)} to the pin", "t")
    # dimension: from the low edge, on the left
    lx = X(0) - 40
    add(f'<line class="ext" x1="{lx:.1f}" y1="{Y(0):.1f}" x2="{X(0):.1f}" y2="{Y(0):.1f}"/>')
    add(f'<line class="ext" x1="{lx:.1f}" y1="{Y(SP):.1f}" x2="{X(0):.1f}" y2="{Y(SP):.1f}"/>')
    add(f'<line class="dim" x1="{lx:.1f}" y1="{Y(0):.1f}" x2="{lx:.1f}" y2="{Y(SP):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    add(f'<text class="t" transform="translate({lx - 8:.1f},{(Y(0) + Y(SP)) / 2:.1f}) rotate(-90)" text-anchor="middle">{frac(SP)} from the low edge</text>')
    # and from the high edge, on the right
    rx = X(BOARD_W) + 40
    add(f'<line class="ext" x1="{X(BOARD_W):.1f}" y1="{Y(BOARD_L):.1f}" x2="{rx:.1f}" y2="{Y(BOARD_L):.1f}"/>')
    add(f'<line class="ext" x1="{X(BOARD_W):.1f}" y1="{Y(SP):.1f}" x2="{rx:.1f}" y2="{Y(SP):.1f}"/>')
    add(f'<line class="dim" x1="{rx:.1f}" y1="{Y(BOARD_L):.1f}" x2="{rx:.1f}" y2="{Y(SP):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(rx + 8, Y(SP) - 10, f"{frac(BOARD_L - SP)}", "t", "start")
    d.text(rx + 8, Y(SP) + 6, "to the high edge", "n", "start")
    # whole-board widths along the bottom
    by = Y(0) + 46
    for xx in (0, BOARD_W):
        add(f'<line class="ext" x1="{X(xx):.1f}" y1="{Y(0):.1f}" x2="{X(xx):.1f}" y2="{by:.1f}"/>')
    add(f'<line class="dim" x1="{X(0):.1f}" y1="{by:.1f}" x2="{X(BOARD_W):.1f}" y2="{by:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(X(BOARD_W / 2), by + 16, f"{frac(BOARD_W)} board, outside to outside; the two pins are {frac(BOARD_W - 2 * PIN_X)} apart", "t")

    # ---------------------------------------------------------------- corner detail
    s2, ox2, oy2 = 100.0, 90.0, 1000.0              # px per inch; the high edge is at the top of the detail
    X2 = lambda x: ox2 + x * s2
    Y2 = lambda dh: oy2 + dh * s2                   # dh = distance down from the high edge's outside face
    DH = lambda u: BOARD_L - u
    add(f'<text class="h" x="20" y="{oy2 - 150:.0f}">CORNER DETAIL, TO SCALE (a high-edge corner; the other side is the mirror image)</text>')
    x_far, dh_far = 4.3, 3.6
    add(f'<rect class="wood" x="{X2(0):.1f}" y="{Y2(0):.1f}" width="{x_far * s2:.1f}" height="{dh_far * s2:.1f}"/>')
    add(f'<rect class="hid" x="{X2(RAIL_W - RAB_W):.1f}" y="{Y2(RAIL_W - RAB_W):.1f}" width="{(x_far - (RAIL_W - RAB_W)) * s2:.1f}" height="{(dh_far - (RAIL_W - RAB_W)) * s2:.1f}"/>')
    add(f'<line class="ext" x1="{X2(RAIL_W):.1f}" y1="{Y2(RAIL_W):.1f}" x2="{X2(x_far):.1f}" y2="{Y2(RAIL_W):.1f}"/>')
    add(f'<line class="ext" x1="{X2(RAIL_W):.1f}" y1="{Y2(RAIL_W):.1f}" x2="{X2(RAIL_W):.1f}" y2="{Y2(dh_far):.1f}"/>')
    # arm (folded, dashed)
    add(f'<rect class="ghost" x="{X2(ARM_X):.1f}" y="{Y2(DH(SP + CHEEK_R)):.1f}" width="{ARM_W * s2:.1f}" height="{(dh_far - DH(SP + CHEEK_R)) * s2:.1f}" fill="none"/>')
    for cs in (-1, 1):
        xs = sorted((PIN_X + cs * CH_IN, PIN_X + cs * CH_OUT))
        add(f'<rect x="{X2(xs[0]):.1f}" y="{Y2(DH(U_HIGH_END)):.1f}" width="{CHEEK_T * s2:.1f}" height="{(U_HIGH_END - U_LOW_END) * s2:.1f}" fill="#cfa86a" stroke="#6b5420" stroke-width="1.3"/>')
        xc = PIN_X + cs * (CH_IN + CH_OUT) / 2
        for back in SCREW_AT:
            add(f'<circle cx="{X2(xc):.1f}" cy="{Y2(DH(SP - back)):.1f}" r="{0.075 * s2:.1f}" fill="#fff" stroke="#6b5420" stroke-width="1.2"/>')
    # tongue (hidden between the cheeks) and pin
    add(f'<rect x="{X2(PIN_X - TONGUE_H):.1f}" y="{Y2(DH(U_HIGH_END)):.1f}" width="{TONGUE_T * s2:.1f}" height="{(U_HIGH_END - U_LOW_END) * s2 * 0.85:.1f}" fill="none" stroke="#7a6a5a" stroke-dasharray="5 3"/>')
    add(f'<line x1="{X2(PIN_X - PIN_L / 2):.1f}" y1="{Y2(DH(SP)):.1f}" x2="{X2(PIN_X + PIN_L / 2):.1f}" y2="{Y2(DH(SP)):.1f}" stroke="#6b5420" stroke-width="5"/>')
    add(f'<circle cx="{X2(PIN_X):.1f}" cy="{Y2(DH(SP)):.1f}" r="4" fill="#1f5fa8"/>')
    add(f'<line class="ang" x1="{X2(PIN_X):.1f}" y1="{Y2(0):.1f}" x2="{X2(PIN_X):.1f}" y2="{Y2(dh_far):.1f}" stroke-dasharray="8 4"/>')
    # three dimension rows from the side edge, stacked above the detail
    rows = [(ARM_X, f"{frac32(ARM_X)} to the arm's outer face"), (PIN_X - CH_OUT, f"{frac32(PIN_X - CH_OUT)} to the outer cheek's outer face"),
            (PIN_X, f"{frac32(PIN_X)} to the PIN centre")]
    for i, (xx, nm) in enumerate(rows):
        ty = Y2(0) - 28 - 30 * (2 - i)
        add(f'<line class="ext" x1="{X2(0):.1f}" y1="{ty:.1f}" x2="{X2(0):.1f}" y2="{Y2(0):.1f}"/>')
        add(f'<line class="ext" x1="{X2(xx):.1f}" y1="{ty:.1f}" x2="{X2(xx):.1f}" y2="{Y2(DH(SP)) if i == 2 else Y2(1.0):.1f}"/>')
        add(f'<line class="dim" x1="{X2(0):.1f}" y1="{ty:.1f}" x2="{X2(xx):.1f}" y2="{ty:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        d.text(X2(xx) + 10, ty + 4, nm, "t", "start")
    d.text(X2(0) - 10, Y2(0) - 30, "outside edge", "n", "end")
    # distances from the high edge, left
    vx = X2(0) - 48
    for dh, nm in ((DH(U_HIGH_END), frac32(DH(U_HIGH_END))), (DH(SP), frac32(DH(SP)))):
        add(f'<line class="ext" x1="{vx:.1f}" y1="{Y2(dh):.1f}" x2="{X2(0):.1f}" y2="{Y2(dh):.1f}"/>')
    add(f'<line class="dim" x1="{vx:.1f}" y1="{Y2(0):.1f}" x2="{vx:.1f}" y2="{Y2(DH(SP)):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    add(f'<line class="ext" x1="{vx:.1f}" y1="{Y2(0):.1f}" x2="{X2(0):.1f}" y2="{Y2(0):.1f}"/>')
    add(f'<text class="t" transform="translate({vx - 8:.1f},{(Y2(0) + Y2(DH(SP))) / 2:.1f}) rotate(-90)" text-anchor="middle">{frac(BOARD_L - SP)} to the pin</text>')

    # callouts
    lx2 = X2(x_far) + 40
    def call(y, lines, tgt):
        add(f'<line class="ext" x1="{tgt[0]:.1f}" y1="{tgt[1]:.1f}" x2="{lx2 - 6:.1f}" y2="{y - 4:.1f}"/>')
        for i, t in enumerate(lines):
            d.text(lx2, y + 15 * i, t, "n" if i else "t", "start")
    call(Y2(0.35), [f"Pin: 3/16″ brass rod, {frac32(PIN_L)} long, centred {frac32(PIN_X)} from the outside edge",
                    f"and {frac(BOARD_L - SP)} down from the high edge. Epoxy it into the two cheeks; leave it free in the tongue."],
         (X2(PIN_X + 0.6), Y2(DH(SP))))
    call(Y2(1.55), [f"Cheeks: two {frac(CHEEK_T)} thick, {frac32(CHEEK_R + CHEEK_BACK)} long, {frac32(CH_IN * 2)} apart",
                    f"(the arm's {frac(TONGUE_T)} tongue plus {frac32(TONGUE_FIT)} clear each side). Outer faces {frac32(PIN_X - CH_OUT)} and {frac32(PIN_X + CH_OUT)} from the edge.",
                    f"The cheek's far end is {frac32(DH(U_HIGH_END))} from the high edge; its tail runs toward the hinge."],
         (X2(PIN_X + CH_OUT), Y2(DH(SP - 0.3))))
    call(Y2(2.65), [f"Screws: two #6 per cheek, {frac32(SCREW_AT[0])} and {frac32(SCREW_AT[1])} behind the pin (3/32″ pilots in the panel).",
                    f"Arm (dashed): {frac(ARM_W)} wide, outer face {frac32(ARM_X)} from the board's outside edge, so its centre line is the pin's."],
         (X2(PIN_X + CH_OUT - 0.1), Y2(DH(SP - SCREW_AT[1]))))
    d.text(20, H - 40, f"Mark the pin from the board's outside edge and the high edge's outside face, not from the frame's inner edge or the panel.", "n", "start")
    d.text(20, H - 22, "Set both cheeks of a pair with the arm's tongue between them (paper shims or the printed spacer) before the epoxy sets, so the pin turns freely.", "n", "start")

    d.save(os.path.join(OUT, "puzzle-easel-pin-plan.svg"),
           "Underside plan of the puzzle easel board: the pivot pins 1 15/16 inches in from each outside edge and 1 1/4 inches from the high edge, with the cheeks, screws and folded arm", EXTRA)
    print(f"pin at {frac32(PIN_X)} from the side, {frac(SP)} up ({frac(BOARD_L - SP)} from the high edge); cheek faces {frac32(PIN_X - CH_OUT)}..{frac32(PIN_X - CH_IN)} and {frac32(PIN_X + CH_IN)}..{frac32(PIN_X + CH_OUT)}")


if __name__ == "__main__":
    main()
