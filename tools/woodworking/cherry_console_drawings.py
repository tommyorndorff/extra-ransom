#!/usr/bin/env python3
"""True-scale SVGs for the Cherry Hallway Console plan (+ drawbore and leg-layout details).

Usage: python3 tools/woodworking/cherry_console_drawings.py
Writes public/static/woodworking/cherry-console-{front,side,plan,drawbore,legs}.svg
and prints the cut list, board feet, movement and tip figures.
Geometry in inches. Reuses the Drawing helper from modern_craftsman_drawings.py.
Every label is built from the constants below with frac(), so edit them and re-run;
the asserts refuse a frame that does not close or a joint that runs out of wood.
The page tables are written by hand, so update them afterwards.
"""
import math
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, S, frac as _frac


def frac(v):
    """The shared frac(), with a space before a sixteenths fraction (34 1/16″, not 341/16″)."""
    s = _frac(v)
    whole = int(round(v * 16)) // 16
    return s.replace(str(whole), f"{whole} ", 1) if "/" in s and whole else s


W, D, H = 42, 14, 34          # overall
OV_E, OV_F = 3, 1             # top overhang: ends / front and back
TOP_T = 0.75
EDGE_T, BEV_W = 0.375, 0.875  # underbevel: visible edge, width of the bevel on the underside
LEG, FOOT = 1.75, 1.125       # leg square at the top / at the floor (two inside faces tapered)
AP_H = 4.0                    # apron depth (4, not 3 1/2: there are no long lower rails)
STOCK_T = 0.75                # aprons
SETBACK = 3 / 16              # aprons set back from the leg faces
TAPER_START = AP_H + 0.5      # taper begins this far below the leg top
FR_W, FR_D = W - 2 * OV_E, D - 2 * OV_F       # 36 x 12 leg frame, outside
L0, L1 = OV_E, OV_E + LEG
R0, R1 = W - OV_E - LEG, W - OV_E
F0, F1 = OV_F, OV_F + LEG
B0, B1 = D - OV_F - LEG, D - OV_F
LEG_L = H - TOP_T                              # 33 1/4
SH_L, SH_S = FR_W - 2 * LEG, FR_D - 2 * LEG    # 32 1/2 / 8 1/2 shoulder to shoulder
TEN = 1.25                                     # apron tenon, long point (tip mitred 45)
MORT_D = TEN + 1 / 16                          # mortise depth, 1/16 relief
TEN_T = 5 / 16                                 # tenon / mortise thickness
TEN_TOP, TEN_BOT = 0.5, 0.25                   # shoulders above / below the apron tenon
TEN_W = AP_H - TEN_TOP - TEN_BOT               # 3 1/4
CUT_L, CUT_S = SH_L + 2 * TEN, SH_S + 2 * TEN  # 35 / 11
NEAR = SETBACK + (STOCK_T - TEN_T) / 2         # 13/32 leg face to mortise
PIN_D, PIN_IN, OFF, BLIND = 1 / 4, 3 / 8, 3 / 64, 3 / 8
PINS = (1.25, 3.0)                             # peg heights below the leg top, all four aprons
HOLE = NEAR + TEN_T + BLIND                    # peg hole depth from the outer face
# side stretchers (one per end, front leg to back leg) and the shelf housed between them
STR_T, STR_H, STR_TOP = 1.0, 2.5, 10.5         # thickness, height, top edge above the floor
STR_SET = 3 / 16                               # set back from the leg end face
STEN_T, STEN_H, PROUD = 0.5, 2.0, 1 / 8        # through tenon, standing proud of the leg
STR_PIN_BLIND = 1 / 8
SHELF_T, SHELF_TOP = 0.75, 10.0
DADO_D, DADO_PLAY = 0.25, 1 / 32               # housing depth; end play per end
SHELF_SET = 3 / 16                             # shelf edge inside the leg outer faces
SHELF_W = FR_D - 2 * SHELF_SET                 # 11 5/8
TONGUE_W, DADO_L = 8.75, 9.0                   # shelf end between the legs / stopped housing
NOTCH_L = 0.5
NOTCH_D = (SHELF_W - TONGUE_W) / 2
X_SI = OV_E + STR_SET + STR_T                  # stretcher inner face, from the top's end
SHELF_L = (W - 2 * X_SI) + 2 * (DADO_D - DADO_PLAY)
X_SE = X_SI - DADO_D + DADO_PLAY               # shelf end
X_SN = X_SE + NOTCH_L                          # where the shelf widens past the leg
# movement (est.): flatsawn cherry, tangential 0.00248 per inch per 1% MC, 4% seasonal swing
COEF, MC = 0.00248, 4
TOP_MOVE, SHELF_MOVE = D * COEF * MC, SHELF_W * COEF * MC
BUTTON_GAP = 1 / 8
DENS = 35 / 1728                               # cherry, lb per cubic inch (est.)


def leg_w(v):
    """Leg width at v inches below the leg top (both tapered directions are the same)."""
    if v <= TAPER_START:
        return LEG
    return LEG - (LEG - FOOT) * (v - TAPER_START) / (LEG_L - TAPER_START)


TAPER_DEG = math.degrees(math.atan((LEG - FOOT) / (LEG_L - TAPER_START)))
STR_V0, STR_V1 = LEG_L - STR_TOP, LEG_L - STR_TOP + STR_H          # stretcher zone below the leg top
STEN_V0 = STR_V0 + (STR_H - STEN_H) / 2
STEN_V1 = STEN_V0 + STEN_H
STEN_U0 = STR_SET + (STR_T - STEN_T) / 2                           # through mortise, from the end face
STR_SH_TOP = FR_D - 2 * leg_w(STR_V0)                              # shoulder to shoulder, top edge
STR_SH_BOT = FR_D - 2 * leg_w(STR_V1)
STR_CUT = FR_D + 2 * PROUD
SHELF_V0 = LEG_L - SHELF_TOP                                       # shelf top, below the leg top

# ---- checks --------------------------------------------------------------
assert abs(SH_L + 2 * LEG + 2 * OV_E - W) < 1e-9 and abs(SH_S + 2 * LEG + 2 * OV_F - D) < 1e-9
assert abs(LEG_L + TOP_T - H) < 1e-9
assert NEAR >= 0.25, "mortise outer wall under 1/4"
assert LEG - MORT_D >= 0.375, "apron mortise too close to the far face"
assert TEN + NEAR <= LEG, "mitred tenon tips would cross the leg diagonal"
assert (LEG - HOLE) - (PIN_IN + PIN_D / 2) >= 1 / 8, "the two pegs at a corner meet"
assert (LEG - NEAR - TEN_T) - (PIN_IN + PIN_D / 2) >= 1 / 4, "peg hits the neighbouring tenon"
assert (TEN - TEN_T) - (PIN_IN + PIN_D / 2) >= 3 / 8, "too little tenon beyond the peg"
assert LEG - HOLE >= 1 / 2, "peg hole nearly through the leg"
assert all(TEN_TOP + 0.75 <= v <= TEN_TOP + TEN_W - 0.75 for v in PINS)
assert BEV_W <= OV_F, "underbevel runs onto the leg tops"
assert BUTTON_GAP >= TOP_MOVE / 2, "button gap smaller than the top's movement each side"
assert leg_w(STR_V1) - (STEN_U0 + STEN_T) >= 5 / 16 and STEN_U0 >= 5 / 16, "stretcher mortise wall thin"
assert STEN_U0 + STEN_T / 2 >= 0, "geometry"
assert DADO_D <= (STR_T - STEN_T) / 2, "housing cuts into the stretcher tenon"
assert DADO_L <= STR_SH_TOP - 1 / 4, "housing is not stopped"
assert (DADO_L - TONGUE_W) / 2 >= TONGUE_W * COEF * MC / 2 + 1 / 32, "housing too short for movement"
LEG_CLEAR = (D / 2 - TONGUE_W / 2) - (OV_F + leg_w(SHELF_V0))      # shelf tongue to leg, across the grain
assert LEG_CLEAR >= SHELF_MOVE / 2 + 1 / 32, "shelf binds on the legs"
assert X_SN - (OV_E + leg_w(SHELF_V0)) >= 1 / 16, "shelf notch touches the leg"
assert SHELF_V0 - STR_V0 >= 0.375 and STR_V1 - (SHELF_V0 + SHELF_T) >= 1.0, "housing too near a stretcher edge"


def fracn(v, n=64):
    """frac() to the nearest 1/n (frac() itself stops at 1/16)."""
    k = round(v * n)
    while n > 16 and k % 2 == 0:
        k //= 2; n //= 2
    if n <= 16:
        return frac(k / n)
    whole, rem = divmod(k, n)
    return (f"{whole} " if whole else "") + f"{rem}/{n}″"


frac32 = fracn

EXTRA = """
<style>
  .mort{fill:#6b4a2e;fill-opacity:.28;stroke:#4a3320;stroke-width:1;stroke-dasharray:4 2}
  .slot{fill:#6b4a2e;stroke:none}
  .pinh{fill:#fff;stroke:#1f5fa8;stroke-width:1.4}
  .pinl{stroke:#1f5fa8;stroke-width:2}
  .pin2{fill:#fff;fill-opacity:.9;stroke:#1f5fa8;stroke-width:1.2;stroke-dasharray:5 3}
  .tap{stroke:#b5651d;stroke-width:1;stroke-dasharray:6 3;fill:none}
  .brk{fill:none;stroke:#4a3320;stroke-width:1.2}
  .ts{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#1f3a5f}
</style>
"""


class CDrawing(Drawing):
    """Local additions (the shared helper is frozen)."""

    def rtext(self, px, py, s, cls="n"):
        """Text rotated to read bottom-to-top, centred on (px, py) in pixels."""
        self.add(f'<text class="{cls}" transform="translate({px + 4:.1f},{py:.1f}) rotate(-90)" '
                 f'text-anchor="middle">{s}</text>')

    def overhang_row(self, total, ov, row, frame_label, pyo_edge, pyo_frame):
        """overhang | frame | overhang chain with the small labels set outside the ends."""
        self.dim_h(0, ov, row, "", pyo=pyo_edge)
        self.dim_h(ov, total - ov, row, frame_label, pyo=pyo_frame)
        self.dim_h(total - ov, total, row, "", pyo=pyo_edge)
        self.text(self.x(0) - 5, row + 4, frac(ov), "t", "end")
        self.text(self.x(total) + 5, row + 4, frac(ov), "t", "start")

    def circ(self, cx, cy, r, cls="pinh"):
        self.add(f'<circle class="{cls}" cx="{self.x(cx):.1f}" cy="{self.y(cy):.1f}" r="{r * self.s:.1f}"/>')

    def dim_v_small(self, y1, y2, px, label, pxo=None, lx=None, ly=None, anchor="middle"):
        """Vertical dim for a span too short for inside arrows: arrows outside, pointing in."""
        a, b = self.y(y1), self.y(y2)
        if pxo is not None:
            for yy in (a, b):
                self.add(f'<line class="ext" x1="{px:.1f}" y1="{yy:.1f}" x2="{pxo:.1f}" y2="{yy:.1f}"/>')
        self.add(f'<line class="dim" x1="{px:.1f}" y1="{a-14:.1f}" x2="{px:.1f}" y2="{a:.1f}" marker-end="url(#a)"/>')
        self.add(f'<line class="dim" x1="{px:.1f}" y1="{b+14:.1f}" x2="{px:.1f}" y2="{b:.1f}" marker-end="url(#a)"/>')
        self.text(px if lx is None else lx, a - 18 if ly is None else ly, label, "t", anchor)

    def floor(self, x1, x2):
        self.add(f'<line class="floor" x1="{self.x(x1):.1f}" y1="{self.y(H):.1f}" '
                 f'x2="{self.x(x2):.1f}" y2="{self.y(H):.1f}"/>')


def top_poly(total):
    """Top in elevation: square upper arris, underbevel leaving an EDGE_T edge."""
    return [(0, 0), (total, 0), (total, EDGE_T), (total - BEV_W, TOP_T), (BEV_W, TOP_T), (0, EDGE_T)]


def leg_poly(outer, sgn):
    """Leg in elevation: outer face plumb at `outer`, inside face tapered toward sgn."""
    return [(outer, TOP_T), (outer + sgn * LEG, TOP_T), (outer + sgn * LEG, TOP_T + TAPER_START),
            (outer + sgn * FOOT, H), (outer, H)]


def front(path):
    d = CDrawing(780, 590, 95, 100)
    d.text(20, 24, "Front elevation — 1 in = 12 px", "h", "start")
    sy = H - SHELF_TOP
    d.rect(X_SN, sy, W - X_SN, sy + SHELF_T, "shelf")
    d.poly(top_poly(W), "wood")
    d.poly(leg_poly(L0, 1), "leg")
    d.poly(leg_poly(R1, -1), "leg")
    d.rect(L1, TOP_T, R0, TOP_T + AP_H, "face")
    # stretcher through-tenon ends and apron pegs on the front faces of the legs
    ty = TOP_T + STEN_V0
    for x0 in (L0 + STEN_U0, R1 - STEN_U0 - STEN_T):
        d.rect(x0, ty, x0 + STEN_T, ty + STEN_H, "shelf")
    for px in (L1 - PIN_IN, R0 + PIN_IN):
        for v in PINS:
            d.circ(px, TOP_T + v, PIN_D / 2)
    d.floor(-3, W + 3)
    d.text(d.x(W / 2), d.y(TOP_T + AP_H / 2) + 4,
           f"front apron {frac(STOCK_T)} × {frac(AP_H)}, set back {frac(SETBACK)} from the leg faces", "n")
    d.text(d.x(W / 2), d.y(sy) - 6, f"shelf {frac(SHELF_T)}, housed in the side stretchers", "n")
    d.leader(d.x(L0 + STEN_U0 + STEN_T), d.y(ty + STEN_H / 2), d.x(L1) + 34, d.y(ty + STEN_H) + 22,
             f"stretcher through tenon {frac(STEN_T)} × {frac(STEN_H)}, {frac(PROUD)} proud of the leg", "start")
    d.leader(d.x(L1 - PIN_IN), d.y(TOP_T + PINS[1]), d.x(L1) + 34, d.y(TOP_T + AP_H) + 30,
             f"{frac(PIN_D)} pegs, {frac(PINS[0])} and {frac(PINS[1])} below the leg top", "start")
    d.text(d.x(W / 2), d.y(15) + 4,
           f"legs {frac(LEG)} square, two inside faces tapered to {frac(FOOT)} from {frac(TAPER_START)} below the top", "n")
    # top
    d.dim_h(0, W, 42, f"{frac(W)} overall", pyo=d.y(0))
    d.overhang_row(W, OV_E, 68, f"{frac(FR_W)} leg frame", d.y(0), d.y(TOP_T))
    # left
    d.dim_v(0, H, 52, f"{frac(H)} overall", pxo=d.x(0))
    d.dim_v(TOP_T, H, 78, f"{frac(LEG_L)} leg", pxo=d.x(L0))
    # right
    c1 = d.x(W) + 18
    d.dim_v_small(0, TOP_T, c1, f"{frac(TOP_T)} top, {frac(EDGE_T)} edge", pxo=d.x(W), lx=c1 + 6, ly=d.y(0) - 4, anchor="start")
    d.dim_v_text(TOP_T, TOP_T + AP_H, c1, f"{frac(AP_H)} apron", pxo=d.x(R0))
    d.dim_v(sy, H, c1 + 72, f"{frac(SHELF_TOP)} floor to shelf top", pxo=d.x(W - X_SN), left=False)
    # under the apron: shoulders; at the floor: feet
    row = d.y(TOP_T + AP_H) + 62
    d.dim_h(L1, R0, row, f"{frac(SH_L)} shoulder to shoulder (+ {frac(TEN)} tenon each end = {frac(CUT_L)} cut)",
            pyo=d.y(TOP_T + AP_H))
    yb = d.y(H) + 28
    d.dim_h_small(L0, L0 + FOOT, yb, f"{frac(FOOT)} foot", pyo=d.y(H), side="right")
    d.dim_h_small(R1 - FOOT, R1, yb, f"{frac(FOOT)} foot", pyo=d.y(H), side="left")
    d.save(path, "Cherry hallway console, front elevation")


def side(path):
    d = CDrawing(470, 590, 110, 100)
    d.text(20, 24, "Side elevation — 1 in = 12 px", "h", "start")
    sy = H - SHELF_TOP
    yt, yb_ = TOP_T + STR_V0, TOP_T + STR_V1
    d.poly(top_poly(D), "wood")
    d.poly(leg_poly(F0, 1), "leg")
    d.poly(leg_poly(B1, -1), "leg")
    d.rect(F1, TOP_T, B0, TOP_T + AP_H, "face")
    # stretcher between the tapered faces, its tenons through the legs and proud
    d.poly([(F0 + leg_w(STR_V0), yt), (B1 - leg_w(STR_V0), yt), (B1 - leg_w(STR_V1), yb_), (F0 + leg_w(STR_V1), yb_)], "face")
    ty = TOP_T + STEN_V0
    d.rect(F0 - PROUD, ty, F0, ty + STEN_H, "shelf")
    d.rect(B1, ty, B1 + PROUD, ty + STEN_H, "shelf")
    for a, b in ((F0, F0 + leg_w(STEN_V0)), (B1 - leg_w(STEN_V0), B1)):
        d.line(a, ty, b, ty); d.line(a, ty + STEN_H, b, ty + STEN_H)
    # shelf end in its stopped housing (hidden)
    d.rect(D / 2 - TONGUE_W / 2, sy, D / 2 + TONGUE_W / 2, sy + SHELF_T, "hid")
    # pegs on the end faces
    for py_ in (F1 - PIN_IN, B0 + PIN_IN):
        for v in PINS:
            d.circ(py_, TOP_T + v, PIN_D / 2)
    vm = (STR_V0 + STR_V1) / 2
    for py_ in (F0 + leg_w(vm) / 2, B1 - leg_w(vm) / 2):
        d.circ(py_, TOP_T + vm, PIN_D / 2)
    d.floor(-3, D + 3)
    d.text(d.x(D / 2), d.y(TOP_T + AP_H / 2) - 2, "side apron", "n")
    d.text(d.x(D / 2), d.y(TOP_T + AP_H / 2) + 12, f"{frac(STOCK_T)} × {frac(AP_H)}", "n")
    d.text(d.x(D / 2), d.y(yt) - 6, f"side stretcher {frac(STR_T)} × {frac(STR_H)}", "n")
    d.text(d.x(F0) - 8, d.y(H) - 8, "front", "n", "end")
    d.text(d.x(B1) + 8, d.y(H) - 8, "back", "n", "start")
    d.dim_h(0, D, 42, f"{frac(D)} overall", pyo=d.y(0))
    d.overhang_row(D, OV_F, 68, f"{frac(FR_D)} leg frame", d.y(0), d.y(TOP_T))
    d.dim_v(0, H, 52, f"{frac(H)} overall", pxo=d.x(0))
    c = d.x(D) + 34
    d.dim_v(sy, H, c, f"{frac(SHELF_TOP)} floor to shelf top", pxo=d.x(D / 2 + TONGUE_W / 2), left=False)
    d.dim_v(yt, H, c + 34, f"{frac(STR_TOP)} floor to stretcher top", pxo=d.x(B1 - leg_w(STR_V0)), left=False)
    row = d.y(TOP_T + AP_H) + 30
    d.dim_h(F1, B0, row, frac(SH_S), pyo=d.y(TOP_T + AP_H))
    d.text(d.x(D / 2), row + 16, "shoulders", "n")
    d.text(d.x(D / 2), row + 30, f"({frac(CUT_S)} cut)", "n")
    notes = [f"Stretcher shoulders {frac(STR_SH_TOP)} at the top edge, {frac(STR_SH_BOT)} at the bottom,",
             f"{TAPER_DEG:.1f}° off square: scribe them from the dry-fitted legs. Cut {frac(STR_CUT)}.",
             f"Dashed: the tenons in the legs, and the shelf end ({frac(TONGUE_W)})",
             f"in its {frac(DADO_L)} stopped housing. Blue = {frac(PIN_D)} pegs."]
    for i, t in enumerate(notes):
        d.text(20, d.y(H) + 30 + 15 * i, t, "n", "start")
    d.save(path, "Cherry hallway console, side elevation", extra=EXTRA)


def plan(path):
    oy = 100
    d = CDrawing(780, 430, 95, oy)
    Y = lambda dep: oy + (D - dep) * S
    X = d.x
    def prect(x1, a, x2, b, cls):
        d.add(f'<rect class="{cls}" x="{X(x1):.2f}" y="{Y(b):.2f}" width="{(x2-x1)*S:.2f}" height="{(b-a)*S:.2f}"/>')
    d.text(20, 24, "Plan view, top removed — 1 in = 12 px", "h", "start")
    d.add(f'<rect class="hid" x="{X(0):.1f}" y="{Y(D):.1f}" width="{W*S}" height="{D*S}"/>')
    # shelf: full width between the legs' outer faces less SHELF_SET, narrowed to a tongue at each end
    ys0, yt0 = OV_F + SHELF_SET, D / 2 - TONGUE_W / 2
    pts = [(X_SN, ys0), (W - X_SN, ys0), (W - X_SN, yt0), (W - X_SE, yt0), (W - X_SE, D - yt0),
           (W - X_SN, D - yt0), (W - X_SN, D - ys0), (X_SN, D - ys0), (X_SN, D - yt0), (X_SE, D - yt0),
           (X_SE, yt0), (X_SN, yt0)]
    d.add('<polygon class="shelf" points="' + ' '.join(f'{X(x):.1f},{Y(dep):.1f}' for x, dep in pts) + '"/>')
    d.text(X(W / 2), Y(D / 2) + 4,
           f"shelf {frac(SHELF_T)} × {frac(SHELF_W)} × {frac(SHELF_L)}; ends narrowed to {frac(TONGUE_W)} between the legs", "n")
    d.text(X(W / 2), Y(D / 2) + 20,
           f"({frac(NOTCH_L)} × {frac(NOTCH_D)} notches), housed {frac(DADO_D)} in the stretchers", "n")
    # stretchers (below), then the aprons over them
    wm = leg_w((STR_V0 + STR_V1) / 2)
    for x in (L0 + STR_SET, R1 - STR_SET - STR_T):
        prect(x, F0 + wm, x + STR_T, B1 - wm, "face")
    prect(L1, F0 + SETBACK, R0, F0 + SETBACK + STOCK_T, "wood")
    prect(L1, B1 - SETBACK - STOCK_T, R0, B1 - SETBACK, "wood")
    prect(L0 + SETBACK, F1, L0 + SETBACK + STOCK_T, B0, "wood")
    prect(R1 - SETBACK - STOCK_T, F1, R1 - SETBACK, B0, "wood")
    for x in (L0, R0):
        prect(x, F0, x + LEG, F1, "leg"); prect(x, B0, x + LEG, B1, "leg")
    # eight buttons
    bw, bl = 1.25, 1.0
    for cx in (L1 + SH_L / 6, W / 2, R0 - SH_L / 6):
        prect(cx - bw / 2, F0 + SETBACK + STOCK_T, cx + bw / 2, F0 + SETBACK + STOCK_T + bl, "spacer")
        prect(cx - bw / 2, B1 - SETBACK - STOCK_T - bl, cx + bw / 2, B1 - SETBACK - STOCK_T, "spacer")
    prect(L0 + SETBACK + STOCK_T, D / 2 - bw / 2, L0 + SETBACK + STOCK_T + bl, D / 2 + bw / 2, "spacer")
    prect(R1 - SETBACK - STOCK_T - bl, D / 2 - bw / 2, R1 - SETBACK - STOCK_T, D / 2 + bw / 2, "spacer")
    d.text(X(W / 2), Y(0) + 16, "FRONT", "n")
    d.dim_h(0, W, 42, f"{frac(W)} overall", pyo=Y(D))
    d.overhang_row(W, OV_E, 68, f"{frac(FR_W)} leg frame", Y(D), Y(B1))
    yb = Y(0) + 34
    d.dim_h(L1, R0, yb, f"{frac(SH_L)} shoulder to shoulder", pyo=Y(F0), below=True)
    def dim_depth(a, b, px, label, pxo, right=True):
        ya, yb2 = Y(a), Y(b)
        for yy in (ya, yb2):
            d.add(f'<line class="ext" x1="{px:.1f}" y1="{yy:.1f}" x2="{pxo:.1f}" y2="{yy:.1f}"/>')
        d.add(f'<line class="dim" x1="{px}" y1="{ya:.1f}" x2="{px}" y2="{yb2:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        tx = px + 14 if right else px - 6
        d.add(f'<text class="t" transform="translate({tx},{(ya+yb2)/2:.1f}) rotate(-90)" text-anchor="middle">{label}</text>')
    dim_depth(OV_F, D - OV_F, X(W) + 24, f"{frac(FR_D)} leg frame", X(R1))
    dim_depth(0, D, X(W) + 54, f"{frac(D)} overall", X(W))
    dim_depth(F1, B0, X(0) - 24, f"{frac(SH_S)} shoulders", X(L0))
    notes = [f"Dashed outline = top, {frac(W)} × {frac(D)} × {frac(TOP_T)}, underbevelled to a {frac(EDGE_T)} edge; grey = the eight buttons",
             f"(centre button on each end apron snug, the six on the long aprons with a {frac(BUTTON_GAP)} gap). Aprons {frac(STOCK_T)} thick, set back",
             f"{frac(SETBACK)}. Legs drawn at the top ({frac(LEG)}); at shelf height they are {frac(leg_w(SHELF_V0))} wide, so the shelf clears them by",
             f"{frac(LEG_CLEAR)} across the grain against {fracn(SHELF_MOVE / 2)} of movement each side. Tenons are not shown: see the leg layout."]
    for i, s in enumerate(notes):
        d.text(X(0), Y(0) + 72 + 16 * i, s, "n", "start")
    d.save(path, "Cherry hallway console, plan view")


def drawbore(path):
    P = 200
    d = CDrawing(960, 800, 310, 175, s=P)
    d.text(20, 24, f"Drawbore detail — section looking down through a front leg at one peg height, 1 in = {P} px (true scale)", "h", "start")
    x, y = d.x, d.y
    my1, my2 = NEAR, NEAR + TEN_T            # tenon cheeks, in from the outer (front) face
    sx1, sx2 = LEG - my2, LEG - my1          # side-apron tenon, in from the shoulder face
    AL, SL = 1.25, 0.8
    zl = 6 / P
    a0, a1 = SETBACK, SETBACK + STOCK_T
    d.poly([(-AL, a0), (0, a0), (0, a1), (-AL, a1), (-AL + zl, a0 + 0.56), (-AL - zl, a0 + 0.375), (-AL + zl, a0 + 0.19)], "face")
    b0, b1 = LEG - a1, LEG - a0
    d.poly([(b0, LEG), (b1, LEG), (b1, LEG + SL), (b1 - 0.19, LEG + SL + zl),
            (b1 - 0.375, LEG + SL - zl), (b1 - 0.56, LEG + SL + zl), (b0, LEG + SL)], "face")
    d.rect(0, 0, LEG, LEG, "leg")
    # mortises (1/16 deeper than the tenons) and the two tenons, tips mitred 45
    d.rect(0, my1, MORT_D, my2, "mort")
    d.rect(sx1, LEG - MORT_D, sx2, LEG, "mort")
    d.poly([(0, my1), (TEN, my1), (TEN - TEN_T, my2), (0, my2)], "face")
    d.poly([(sx1, LEG), (sx2, LEG), (sx2, LEG - TEN), (sx1, LEG - TEN + TEN_T)], "face")
    pin_x, r = PIN_IN, PIN_D / 2
    # side-apron peg, same height, drilled from the end face (dashed)
    d.rect(LEG - HOLE, LEG - PIN_IN - r, LEG, LEG - PIN_IN + r, "pin2")
    # front peg: leg hole (blue), tenon hole (red) OFF nearer the shoulder
    d.add(f'<rect x="{x(pin_x-r):.1f}" y="{y(0):.1f}" width="{PIN_D*P:.1f}" height="{HOLE*P:.1f}" fill="#fff" stroke="#1f5fa8" stroke-width="1.4" fill-opacity=".92"/>')
    d.add(f'<rect x="{x(pin_x-OFF-r):.1f}" y="{y(my1):.1f}" width="{PIN_D*P:.1f}" height="{TEN_T*P:.1f}" fill="#fff" stroke="#c0392b" stroke-width="1.6" fill-opacity=".92"/>')
    top = 78
    d.add(f'<line x1="{x(pin_x):.1f}" y1="{top}" x2="{x(pin_x):.1f}" y2="{y(0):.1f}" stroke="#1f5fa8" stroke-width="1.4"/>')
    d.add(f'<line x1="{x(pin_x-OFF):.1f}" y1="{top}" x2="{x(pin_x-OFF):.1f}" y2="{y(my1):.1f}" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3"/>')
    d.text(x(pin_x), 66, f"peg Ø {frac(PIN_D)}, {frac(PIN_IN)} from the shoulder", "n")
    d.text(x(pin_x) + 8, 94, "hole in leg (drill first)", "t", "start")
    d.text(x(pin_x - OFF) - 8, 94, f"hole in tenon, {fracn(OFF)} nearer the shoulder", "t", "end")
    d.dim_h(0, TEN, y(0) - 52, "", pyo=y(0))
    d.text(x(TEN) + 6, y(0) - 48, f"tenon {frac(TEN)} at the long point, mortise {frac(MORT_D)} deep", "t", "start")
    d.add(f'<line class="ext" x1="{x(TEN):.1f}" y1="{y(0):.1f}" x2="{x(TEN):.1f}" y2="{y(my1):.1f}"/>')
    d.dim_h(0, pin_x, y(0) - 26, frac(PIN_IN), pyo=y(0))
    d.text(x(0) - 6, y(0) - 8, "shoulder (leg face)", "n", "end")
    c = x(LEG) + 30
    d.dim_v_text(0, my1, c, f"{fracn(NEAR)} outer wall ({frac(SETBACK)} setback + {fracn((STOCK_T - TEN_T) / 2)})")
    d.add(f'<line class="ext" x1="{c:.1f}" y1="{y(0):.1f}" x2="{x(LEG):.1f}" y2="{y(0):.1f}"/>')
    d.dim_v_text(my1, my2, c, f"{frac(TEN_T)} mortise (= tenon)", pxo=x(MORT_D))
    d.dim_v_text(my2, HOLE, c, f"{frac(BLIND)} into the far wall (blind)", pxo=x(pin_x + r))
    d.text(x(0.86), y(0) + 18, "outer (front) face: peg enters", "n")
    d.text(x(-AL / 2), y((a0 + a1) / 2) - 2, f"front apron {frac(STOCK_T)}", "n")
    d.text(x(-AL / 2), y((a0 + a1) / 2) + 12, f"set back {frac(SETBACK)}", "n")
    d.text(x(0.16), y((my1 + my2) / 2) + 4, "tenon", "n")
    d.rtext(x((sx1 + sx2) / 2), y(LEG - 0.45), "side-apron tenon")
    d.text(x((b0 + b1) / 2), y(LEG + SL / 2) - 2, "side apron", "n")
    d.text(x((b0 + b1) / 2), y(LEG + SL / 2) + 12, frac(STOCK_T), "n")
    d.leader(x(LEG - HOLE), y(LEG - PIN_IN), x(0.42), y(LEG - PIN_IN), "side-apron peg, from the end face", "end")
    d.leader(x(TEN - TEN_T / 2), y((my1 + my2) / 2 + 0.1), x(0.75), y(0.92), "tips mitred 45°", "end")
    gap = (LEG - HOLE) - (pin_x + r)
    notes = [f"Tenons are centred on the {frac(STOCK_T)} aprons, which sit {frac(SETBACK)} back from the leg faces, so the outer wall is {fracn(NEAR)}.",
             f"The mortises meet inside the leg; the mitred tips stop {fracn((LEG - TEN - NEAR) / 2 ** 0.5 * 2)} apart. Both pegs are at the same heights",
             f"({frac(PINS[0])} and {frac(PINS[1])} below the leg top): the holes stop {frac(HOLE)} in and miss each other by {fracn(gap)}, and each",
             f"misses the neighbouring tenon by {fracn(sx1 - (pin_x + r))}, so no staggering is needed. See the leg layout for all peg positions."]
    for i, s in enumerate(notes):
        d.text(20, 728 + 16 * i, s, "n", "start")
    d.save(path, "Drawbore detail", extra=EXTRA)


def legs(path):
    """Leg layout for the front-left leg: full-length mortised faces + the top unfolded."""
    d = CDrawing(940, 690, 130, 96)               # left panel, 1 in = 12 px
    d.text(20, 24, "Leg layout — front-left leg (2 as drawn, 2 mirrored)", "h", "start")
    d.text(20, 54, f"Mortised (tapered) faces, full length — 1 in = {S} px", "ts", "start")
    x, y = d.x, d.y
    NL = NEAR + TEN_T
    G = LEG + 0.75                                  # back face drawn beside the inner face, C edges facing
    d.poly([(0, 0), (LEG, 0), (LEG, TAPER_START), (FOOT, LEG_L), (0, LEG_L)], "leg")
    d.poly([(G, 0), (G + LEG, 0), (G + LEG, LEG_L), (G + LEG - FOOT, LEG_L), (G, TAPER_START)], "leg")
    d.rect(NEAR, TEN_TOP, NL, TEN_TOP + TEN_W, "slot")                      # inner face: front-apron mortise near B
    d.rect(G + LEG - NL, TEN_TOP, G + LEG - NEAR, TEN_TOP + TEN_W, "slot")  # back face: side-apron mortise near D
    d.rect(G + LEG - STEN_U0 - STEN_T, STEN_V0, G + LEG - STEN_U0, STEN_V1, "slot")   # stretcher through mortise
    d.line(0, TAPER_START, LEG, TAPER_START, "tap"); d.line(G, TAPER_START, G + LEG, TAPER_START, "tap")
    d.rtext(x(LEG / 2) + 1, y(14), "inner face")
    d.rtext(x(G + LEG - 0.45) + 1, y(14), "back face")
    for u, s in ((0, "B"), (FOOT, "C"), (G + LEG - FOOT, "C"), (G + LEG, "D")):
        d.text(x(u), y(LEG_L) + 16, s, "ts")
    d.text(x((LEG + G) / 2), y(0) - 8, "top", "n")
    for a, b in ((0, TAPER_START), (TAPER_START, STEN_V0), (STEN_V0, STEN_V1), (STEN_V1, LEG_L)):
        d.dim_v(a, b, x(0) - 24, frac(b - a), pxo=x(0))
    d.dim_v(0, STEN_V0, x(0) - 50, f"{frac(STEN_V0)} top to stretcher mortise", pxo=x(0))
    d.dim_v(0, LEG_L, x(0) - 76, f"{frac(LEG_L)} leg", pxo=x(0))
    lx = x(G + LEG)
    d.leader(lx, y(TEN_TOP + TEN_W / 2), lx + 22, y(TEN_TOP + TEN_W / 2), "apron mortises,", "start")
    d.text(lx + 25, y(TEN_TOP + TEN_W / 2) + 18, f"{frac(TEN_TOP)}–{frac(TEN_TOP + TEN_W)} below the top", "n", "start")
    d.leader(lx, y(TAPER_START), lx + 22, y(TAPER_START) + 22, f"taper starts {frac(TAPER_START)} down", "start")
    d.leader(lx, y((STEN_V0 + STEN_V1) / 2), lx + 22, y((STEN_V0 + STEN_V1) / 2), "stretcher mortise,", "start")
    d.text(lx + 25, y((STEN_V0 + STEN_V1) / 2) + 18, f"through, {frac(STEN_T)} × {frac(STEN_H)}", "n", "start")
    d.text(lx + 25, y((STEN_V0 + STEN_V1) / 2) + 32, f"{frac(STEN_U0)} from the end face", "n", "start")
    d.text(x((LEG + G) / 2), y(LEG_L) + 34, f"{frac(FOOT)} square at the floor", "n")

    # right panel: top of all four faces, unfolded, 1 in = 48 px
    K = 48
    r = CDrawing(1, 1, 500, 130, s=K)
    X, Yr = r.x, r.y
    VIS = 5.0
    r.text(450, 54, f"Top {frac(VIS)} of the leg, all four faces unfolded (seen from outside) — 1 in = {K} px", "ts", "start")
    faces = [("front", "outer"), ("inner", "mortised"), ("back", "mortised"), ("end", "outer")]
    for i, (t1, t2) in enumerate(faces):
        u0 = i * LEG
        pts = [(u0, 0), (u0 + LEG, 0)] + [(u0 + LEG - LEG * k / 4, VIS + (0.06 if k % 2 else -0.06)) for k in range(5)]
        r.poly(pts, "leg")
        r.text(X(u0 + LEG / 2), Yr(0) - 30, t1, "ts")
        r.text(X(u0 + LEG / 2), Yr(0) - 16, t2, "n")
    for i, s in enumerate("ABCDA"):
        r.text(X(i * LEG), Yr(0) - 4, s, "ts")
    r.rect(LEG + NEAR, TEN_TOP, LEG + NL, TEN_TOP + TEN_W, "mort")
    r.rect(3 * LEG - NL, TEN_TOP, 3 * LEG - NEAR, TEN_TOP + TEN_W, "mort")
    r.line(LEG, TAPER_START, 3 * LEG, TAPER_START, "tap")
    r.text(X(2 * LEG), Yr(TAPER_START) + 14, "taper starts here on these two faces", "n")
    r.rtext(X(LEG + 1.1), Yr(TEN_TOP + TEN_W / 2), "front-apron mortise")
    r.rtext(X(2 * LEG + 0.55), Yr(TEN_TOP + TEN_W / 2), "side-apron mortise")
    pf_u, pe_u = LEG - PIN_IN, 3 * LEG + PIN_IN
    for v in PINS:
        r.circ(pf_u, v, PIN_D / 2); r.circ(pe_u, v, PIN_D / 2)
    r.rtext(X(0.6), Yr(2.1), "front-apron pegs")
    r.rtext(X(3 * LEG + 1.15), Yr(2.1), "side-apron pegs")
    for v, c in zip(PINS, (X(0) - 24, X(0) - 50)):
        r.dim_v(0, v, c, frac(v))
        r.add(f'<line class="ext" x1="{c:.1f}" y1="{Yr(0):.1f}" x2="{X(0):.1f}" y2="{Yr(0):.1f}"/>')
        r.add(f'<line class="ext" x1="{c:.1f}" y1="{Yr(v):.1f}" x2="{X(pf_u):.1f}" y2="{Yr(v):.1f}"/>')
    ce, cz = X(4 * LEG) + 24, X(4 * LEG) + 50
    r.dim_v(0, TEN_TOP, ce, "", left=False)
    r.text(ce + 6, Yr(TEN_TOP / 2) + 4, frac(TEN_TOP), "t", "start")
    r.dim_v(TEN_TOP, TEN_TOP + TEN_W, ce, f"{frac(TEN_W)} mortise", left=False)
    r.dim_v(0, AP_H, cz + 14, f"{frac(AP_H)} apron", left=False)
    for c, v in ((ce, 0), (ce, TEN_TOP), (ce, TEN_TOP + TEN_W), (cz + 14, 0), (cz + 14, AP_H)):
        r.add(f'<line class="ext" x1="{c:.1f}" y1="{Yr(v):.1f}" x2="{X(3 * LEG - NEAR):.1f}" y2="{Yr(v):.1f}"/>')
    rowb = Yr(VIS) + 28
    r.dim_h_small(pf_u, LEG, rowb, frac(PIN_IN), pyo=Yr(PINS[1]), side="left")
    r.dim_h_small(3 * LEG, pe_u, rowb, frac(PIN_IN), pyo=Yr(PINS[1]), side="right")

    # key: the leg top in plan, looking down, front at the bottom
    kx0, ky0 = 640, 468
    k = CDrawing(1, 1, kx0, ky0, s=K)
    k.text(kx0 - 170, ky0 - 26, "key: plan of the leg top, front at the bottom", "n", "start")
    k.rect(0, 0, LEG, LEG, "leg")
    k.rect(LEG - MORT_D, LEG - NL, LEG, LEG - NEAR, "mort")          # front-apron mortise, from the inner face
    k.rect(NEAR, 0, NL, MORT_D, "mort")                              # side-apron mortise, from the back face
    k.rect(LEG - PIN_IN - PIN_D / 2, LEG - HOLE, LEG - PIN_IN + PIN_D / 2, LEG, "pinh")   # front peg
    k.rect(0, PIN_IN - PIN_D / 2, HOLE, PIN_IN + PIN_D / 2, "pinh")                       # end peg
    k.text(k.x(LEG / 2), k.y(LEG) + 16, "front", "n")
    k.text(k.x(LEG / 2), k.y(0) - 6, "back", "n")
    k.text(k.x(0) - 6, k.y(LEG / 2) + 4, "end", "n", "end")
    k.text(k.x(LEG) + 6, k.y(LEG / 2) + 4, "inner", "n", "start")
    for (u, v, dx, dy, s) in ((0, LEG, -8, 14, "A"), (LEG, LEG, 8, 14, "B"), (LEG, 0, 8, -4, "C"), (0, 0, -8, -4, "D")):
        k.text(k.x(u) + dx, k.y(v) + dy, s, "ts")

    d.p += r.p + k.p
    notes = ["Front-left leg shown. The back-right leg is the same part turned end for end; the front-right and back-left legs are mirror images.",
             f"Apron mortises {frac(TEN_T)} wide × {frac(MORT_D)} deep × {frac(TEN_W)} long, {fracn(NEAR)} in from the outer face, starting {frac(TEN_TOP)} below the leg top.",
             f"Pegs Ø{frac(PIN_D)}, {frac(PIN_IN)} from the shoulder face, drilled {frac(HOLE)} deep from the outer faces at the same two heights on both faces.",
             f"Chop every mortise while the leg is square, then taper the two mortised faces from {frac(TAPER_START)} below the top to {frac(FOOT)} at the floor.",
             f"The stretcher's through mortise is in the back face only and comes out the front face. Blue = peg, A–D = leg corners."]
    for i, s in enumerate(notes):
        d.text(20, 604 + 16 * i, s, "n", "start")
    d.save(path, "Cherry hallway console, leg layout", extra=EXTRA)


def report():
    bf = lambda t, w, l, q=1: q * t * w * l / 144
    rows = [("Legs", 4, "8/4", LEG, LEG, LEG_L, 2.0),
            ("Long aprons", 2, "4/4", STOCK_T, AP_H, CUT_L, 1.0),
            ("Short aprons", 2, "4/4", STOCK_T, AP_H, CUT_S, 1.0),
            ("Side stretchers", 2, "8/4 offcut or 5/4", STR_T, STR_H, STR_CUT, 1.25),
            ("Top", 1, "4/4", TOP_T, D, W, 1.0),
            ("Shelf", 1, "4/4", SHELF_T, SHELF_W, SHELF_L, 1.0)]
    print("Cut list")
    tot, vol = {}, 0
    for name, q, stock, t, w, l, rough in rows:
        print(f"  {name:16} {q} × {frac(t)} × {frac(w)} × {frac(l)}  ({stock})")
        key = "8/4" if stock.startswith("8/4") else "4/4"
        tot[key] = tot.get(key, 0) + bf(2.0 if key == "8/4" and name == "Legs" else rough, max(w, 2.0) if name == "Legs" else w, l, q)
        vol += q * t * w * l
    vol -= 4 * (LEG ** 2 - (LEG ** 2 + FOOT ** 2 + LEG * FOOT) / 3) * (LEG_L - TAPER_START)   # taper waste
    for k_, v in tot.items():
        print(f"  net {k_}: {v:.1f} bd ft")
    wt = vol * DENS
    tip = wt * (FR_D / 2) / H
    print(f"Shoulders: long {frac(SH_L)}, short {frac(SH_S)}; stretcher {frac(STR_SH_TOP)} top / {frac(STR_SH_BOT)} bottom, taper {TAPER_DEG:.2f}°")
    print(f"Leg at stretcher: {leg_w(STR_V0):.3f}–{leg_w(STR_V1):.3f}; at shelf top {leg_w(SHELF_V0):.3f}")
    print(f"Movement (est.): top {TOP_MOVE:.3f}, shelf {SHELF_MOVE:.3f}; shelf-to-leg clearance {LEG_CLEAR:.3f}")
    print(f"Peg hole {HOLE:.4f} deep; pegs clear each other by {(LEG - HOLE) - (PIN_IN + PIN_D / 2):.4f}")
    I = SHELF_W * SHELF_T ** 3 / 12
    span = W - 2 * X_SI
    print(f"Shelf span {span:.3f}; sag at 50 lb spread (est.) {5 * 50 * span ** 3 / (384 * 1.49e6 * I):.3f}")
    print(f"Weight (est.) {wt:.0f} lb; pull at the top edge to tip it forward (est.) {tip:.1f} lbf")


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    front(os.path.join(out, "cherry-console-front.svg"))
    side(os.path.join(out, "cherry-console-side.svg"))
    plan(os.path.join(out, "cherry-console-plan.svg"))
    drawbore(os.path.join(out, "cherry-console-drawbore.svg"))
    legs(os.path.join(out, "cherry-console-legs.svg"))
    print("wrote 5 SVGs to", os.path.normpath(out))
    report()
