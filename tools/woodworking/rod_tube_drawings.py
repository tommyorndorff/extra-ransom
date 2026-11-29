#!/usr/bin/env python3
"""SVG drawings for the Coopered Fly-Rod Tube plan.

Usage: python3 tools/woodworking/rod_tube_drawings.py
Writes public/static/woodworking/rod-tube-{end,stave,side,lid}-id22.svg. Geometry is in
inches; the constants match tools/woodworking/rod_tube_calc.py (which prints the
numbers the page quotes). Edit them together and re-run both. Reuses the Drawing
helper from modern_craftsman_drawings.py.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    s = _frac(abs(v))
    whole = round(abs(v) * 16) // 16
    if whole and '/' in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return ('−' if v < 0 else '') + s


# ---- the tube (chosen) ------------------------------------------------------------
ID = 2.200            # inscribed (flat to flat) inside diameter
N = 8                 # staves
T = 5 / 16            # finished wall
T_CUT = 0.350         # leaf thickness as resawn (outside planed to T after glue-up)
CLEAR = 31.0          # clear inside length
FELT = 1 / 16
PLUG = 0.75           # base plug depth
SPIGOT = 0.75         # lid spigot depth
SPIGOT_FLATS = ID - 0.030
WELT_T = 5 / 16
WELT_L = 0.75
LID_T = 0.75
MAG_D, MAG_DEPTH = 0.375, 0.135     # pocket
TETHER_D = 0.125

# ---- derived ------------------------------------------------------------------------
TAN = math.tan(math.pi / N)                    # tan(22.5 deg) for N = 8
assert N == 8, "the octagon drawings are written for 8 staves"
A_IN = ID / 2                                  # inscribed radius of the bore
A_OUT = A_IN + T                               # body, across flats / 2
A_WELT = A_OUT + WELT_T                        # welt, across flats / 2
W_IN = 2 * A_IN * TAN                          # inside face width
W_OUT = 2 * A_OUT * TAN                        # outside face width
BODY_L = CLEAR + 2 * FELT + PLUG + SPIGOT
CLOSED_L = BODY_L + LID_T
MAG_R = A_OUT                                  # pockets sit on the body / welt glue line, at a face centre

EXTRA = """
<style>
  .bore{fill:#fff;stroke:#4a3320;stroke-width:1.3}
  .welt{fill:#e1c28f;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .joint{stroke:#4a3320;stroke-width:1;fill:none}
  .circ{stroke:#b0452b;stroke-width:1.2;stroke-dasharray:6 3;fill:none}
  .mag{fill:#b9bcc4;stroke:#444;stroke-width:1.1}
  .felt{fill:#9a8a6a;stroke:#4a3320;stroke-width:.8}
  .plug{fill:#d9b97f;stroke:#4a3320;stroke-width:1.3}
</style>
"""


def octagon(a, rot=0.0):
    """Vertices of a regular octagon with apothem a, one flat face at the bottom (y down)."""
    t = a * TAN
    pts = [(t, a), (a, t), (a, -t), (t, -a), (-t, -a), (-a, -t), (-a, t), (-t, a)]
    return pts


def dec(v):
    """Thousandths label: the 2.2 inch bore is not a sixteenth."""
    return f"{v:.3f}″"


def check():
    assert abs(W_IN - ID * TAN) < 1e-9 and abs(W_OUT - (ID + 2 * T) * TAN) < 1e-9
    assert abs(2 * A_OUT - (ID + 2 * T)) < 1e-9
    assert A_OUT - MAG_D / 2 >= 0.0 and MAG_DEPTH < WELT_L, "magnet pocket does not fit"
    # pocket (0.375 wide) sits on the glue line with 1/8 in of wood either side
    assert abs((WELT_T - MAG_D) / 2 - 0) >= 0 and (MAG_D / 2 + 0.125) <= A_OUT - A_IN + (A_WELT - A_OUT) / 1, "pocket wall"
    assert SPIGOT_FLATS < ID


def end(path):
    s = 140
    d = Drawing(1160, 720, 470, 330, s=s)
    d.text(20, 26, f"End view — 1 in = {s} px", "h", "start")
    d.poly(octagon(A_WELT), "welt")
    d.poly(octagon(A_OUT), "wood")
    d.poly(octagon(A_IN), "bore")
    # joints: radial lines through each inner vertex to the matching outer vertex
    for (xi, yi), (xo, yo) in zip(octagon(A_IN), octagon(A_OUT)):
        d.line(xi, yi, xo, yo, "joint")
    d.add(f'<circle class="circ" cx="{d.x(0):.1f}" cy="{d.y(0):.1f}" r="{A_IN * s:.1f}"/>')
    for sy in (-1, 1):
        d.add(f'<circle class="mag" cx="{d.x(0):.1f}" cy="{d.y(sy * MAG_R):.1f}" r="{MAG_D / 2 * s:.1f}"/>')
    # dimensions
    d.dim_v(-A_IN, A_IN, d.x(A_IN) + 70 + 0.0, f"{dec(ID)} clear (flat to flat)", pxo=d.x(A_IN) + 0.0)
    d.dim_v(-A_OUT, A_OUT, d.x(A_WELT) + 110, f"{dec(2 * A_OUT)} body", pxo=d.x(A_OUT))
    d.dim_h(-A_WELT, A_WELT, d.y(A_WELT) + 50, f"{dec(2 * A_WELT)} welt and lid (flats)", pyo=d.y(A_WELT))
    d.dim_h(-A_OUT, A_OUT, d.y(A_WELT) + 90, f"{dec(2 * A_OUT)} body (flats)", pyo=d.y(A_OUT))
    d.leader(d.x(0), d.y(-MAG_R), d.x(A_WELT) + 40, d.y(-A_WELT) - 4, f"⅜″ × ⅛″ magnet, on the glue line, {dec(MAG_R)} out", "start")
    d.leader(d.x(0.6), d.y(0.2), d.x(-A_WELT) - 40, d.y(0.2) - 90, f"{ID:.3f}″ clear circle (dashed)", "end")
    d.leader(d.x(A_IN * TAN + 0.0), d.y(A_IN), d.x(-A_WELT) - 40, d.y(A_WELT) - 30, f"stave: {dec(W_IN)} inside, {dec(W_OUT)} outside", "end")
    d.save(path, "End view of the fly-rod tube: eight staves around a 2.2 inch clear round, the welt around the end, and two magnet pockets", EXTRA)


def stave(path):
    s = 380
    d = Drawing(1000, 560, 500, 420, s=s)
    d.text(20, 26, f"Stave section — 1 in = {s} px (finished, and as cut)", "h", "start")
    # finished stave: inside face on y = 0 (bottom of the drawing), outside face at y = -T (up)
    fin = [(-W_IN / 2, 0), (W_IN / 2, 0), (W_OUT / 2, -T), (-W_OUT / 2, -T)]
    cut_w = 2 * (W_IN / 2 + T_CUT * math.tan(math.radians(22.5)))
    cut = [(-W_IN / 2, 0), (W_IN / 2, 0), (cut_w / 2, -T_CUT), (-cut_w / 2, -T_CUT)]
    d.poly(cut, "welt")
    d.poly(fin, "wood")
    d.dim_h(-W_IN / 2, W_IN / 2, d.y(0) + 40, f"{dec(W_IN)} inside face (sets the bore)", pyo=d.y(0))
    d.dim_h(-W_OUT / 2, W_OUT / 2, d.y(-T_CUT) - 36, f"{dec(W_OUT)} outside, finished  ({cut_w:.3f}″ as cut)", pyo=d.y(-T))
    d.dim_v(-T, 0, d.x(W_OUT / 2) + 90, f"{frac(T)} finished", pxo=d.x(W_OUT / 2))
    d.dim_v(-T_CUT, 0, d.x(cut_w / 2) + 150, f"{T_CUT:.2f}″ leaf", pxo=d.x(cut_w / 2))
    d.add(f'<text class="h" x="{d.x(-W_OUT / 2) - 30:.1f}" y="{d.y(-T / 2) + 4:.1f}" text-anchor="end" fill="#b0452b">22.5°</text>')
    d.text(d.x(0), d.y(0) + 110, "inside (factory) face down on the saw table", "n")
    d.text(d.x(0), d.y(0) + 130, "both long edges cut with the blade tilted 22.5° from vertical", "n")
    d.text(d.x(0), d.y(0) + 150, "the tight ring joints depend on this angle: make the test ring (see Ripping)", "n")
    d.save(path, "Stave section: an 8-sided tube stave with a 5/16 inch wall and 22.5 degree edges", EXTRA)


def side(path):
    s = 26
    d = Drawing(1000, 330, 60, 170, s=s)
    d.text(20, 26, f"Side elevation, lid closed — 1 in = {s} px", "h", "start")
    z = lambda v: v      # inches from the base end
    def tube(z0, z1, a, cls):
        d.rect(z0, -a, z1, a, cls)
    tube(0, BODY_L, A_OUT, "wood")
    tube(0, WELT_L, A_WELT, "welt")
    tube(BODY_L - WELT_L, BODY_L, A_WELT, "welt")
    # inside: bore (white) from the plug to the spigot, base plug, felt, spigot
    d.rect(PLUG + FELT, -A_IN, BODY_L - SPIGOT, A_IN, "bore")
    d.rect(0, -A_IN, PLUG, A_IN, "plug")
    d.rect(PLUG, -A_IN, PLUG + FELT, A_IN, "felt")
    d.rect(BODY_L - SPIGOT, -SPIGOT_FLATS / 2, BODY_L, SPIGOT_FLATS / 2, "plug")
    d.rect(BODY_L - SPIGOT - FELT, -SPIGOT_FLATS / 2, BODY_L - SPIGOT, SPIGOT_FLATS / 2, "felt")
    d.rect(BODY_L, -A_WELT, CLOSED_L, A_WELT, "welt")
    for sy in (-1, 1):
        for z0 in (BODY_L - MAG_DEPTH, BODY_L):
            pass
        d.rect(BODY_L - MAG_DEPTH, sy * MAG_R - MAG_D / 2, BODY_L, sy * MAG_R + MAG_D / 2, "mag")
        d.rect(BODY_L, sy * MAG_R - MAG_D / 2, BODY_L + MAG_DEPTH, sy * MAG_R + MAG_D / 2, "mag")
    d.dim_h(0, CLOSED_L, d.y(-A_WELT) - 36, f"{frac(CLOSED_L)} closed", pyo=d.y(-A_WELT))
    d.dim_h(0, BODY_L, d.y(A_WELT) + 34, f"{frac(BODY_L)} body (staves {frac(BODY_L + 1.5)} before trimming)", pyo=d.y(A_WELT))
    d.dim_h(PLUG + FELT, BODY_L - SPIGOT, d.y(A_WELT) + 72, f"{frac(CLEAR)} clear, felt to felt", pyo=d.y(A_IN))
    d.text(d.x(PLUG / 2), d.y(0) + 4, "plug", "n")
    d.text(d.x(BODY_L + LID_T / 2), d.y(0) + 4, "lid", "n")
    d.text(d.x(CLEAR / 2 + PLUG), d.y(0) + 4, "clear space for the rod in its sock", "n")
    d.save(path, "Side elevation of the fly-rod tube: base plug, 31 inch clear space, lid spigot, welts and lid", EXTRA)


def lid(path):
    s = 130
    d = Drawing(1200, 520, 480, 250, s=s)
    d.text(20, 26, f"Lid section — 1 in = {s} px", "h", "start")
    a = A_WELT
    # section through the lid: disc on top (y negative), spigot below
    d.rect(-a, -LID_T, a, 0, "welt")
    d.rect(-SPIGOT_FLATS / 2, 0, SPIGOT_FLATS / 2, SPIGOT, "plug")
    cm = 1 / 16
    d.poly([(-SPIGOT_FLATS / 2, SPIGOT - cm), (-SPIGOT_FLATS / 2 + cm, SPIGOT), (-SPIGOT_FLATS / 2, SPIGOT)], "wood")
    for sx in (-1, 1):
        d.rect(sx * MAG_R - MAG_D / 2, -MAG_DEPTH, sx * MAG_R + MAG_D / 2, 0, "mag")
    d.dim_h(-a, a, d.y(-LID_T) - 30, f"{dec(2 * a)} across the flats", pyo=d.y(-LID_T))
    d.dim_h(-SPIGOT_FLATS / 2, SPIGOT_FLATS / 2, d.y(SPIGOT) + 40, f"{SPIGOT_FLATS:.3f}″ spigot (flats)", pyo=d.y(SPIGOT))
    d.dim_v(-LID_T, 0, d.x(a) + 40, f"{frac(LID_T)}", pxo=d.x(a))
    d.dim_v(0, SPIGOT, d.x(SPIGOT_FLATS / 2) + 40, f"{frac(SPIGOT)}", pxo=d.x(SPIGOT_FLATS / 2))
    d.leader(d.x(MAG_R), d.y(-MAG_DEPTH / 2), d.x(a) + 60, d.y(-LID_T) - 5, f"⅜″ magnet pockets, {MAG_DEPTH:.3f}″ deep, {dec(MAG_R)} from the axis", "start")
    d.text(d.x(0), d.y(SPIGOT) + 70, "1/16″ lead-in chamfer and 1/16″ felt on the spigot face; 1/8″ tether hole through one corner of the disc", "n")
    d.save(path, "Lid section: an octagonal disc with a spigot 0.03 inch smaller than the bore, and two magnet pockets", EXTRA)


def main():
    check()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    end(os.path.join(out, "rod-tube-end-id22.svg"))
    stave(os.path.join(out, "rod-tube-stave-id22.svg"))
    side(os.path.join(out, "rod-tube-side-id22.svg"))
    lid(os.path.join(out, "rod-tube-lid-id22.svg"))
    print(f"inside face {W_IN:.3f}, outside face {W_OUT:.3f}, body flats {2 * A_OUT:.3f}, welt flats {2 * A_WELT:.3f}")
    print(f"body length {frac(BODY_L)}, closed {frac(CLOSED_L)}, clear {frac(CLEAR)}")
    print("wrote 4 SVGs to", os.path.normpath(out))


if __name__ == "__main__":
    main()
