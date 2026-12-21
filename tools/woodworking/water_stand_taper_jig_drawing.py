#!/usr/bin/env python3
"""Isometric drawing of the taper jig for the mid-century water-filter stand's legs.

Usage: python3 tools/woodworking/water_stand_taper_jig_drawing.py
Writes public/static/woodworking/water-stand-mcm-taper-jig.svg

Inches. The numbers repeat the page's "Taper jig" section (water-filter-stand-mcm.md); change both together.
Axes: X along the feed (trailing end at 0), Y across the carrier (edge B, the blade side, at 0; edge A, against the
fence, at CARRIER_W), Z up from the saw table. One clamp is drawn lifted off its riser block, as in an assembly sketch.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_craftsman_drawings import Drawing, frac
from puzzle_easel_drawings import Scene3D, Frame, EXTRA as _E, _sub, _dot

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "static", "woodworking")

LEG, FOOT_W, TAKE = 1.5, 0.875, 5 / 8
assert abs(LEG - TAKE - FOOT_W) < 1e-9
CARRIER_W, CARRIER_L, CARRIER_T = 7.0, 36.0, 0.75
X_FOOT, X_P1 = 3.0, 34.0
RAIL_AT_FOOT, RAIL_AT_P1 = 0.875, 1.5
RAIL_T, RAIL_H = 0.75, 1.5
STICK_L = 35.0
RUN = X_P1 - X_FOOT
ANGLE = math.atan((RAIL_AT_P1 - RAIL_AT_FOOT) / RUN)
assert abs(RAIL_AT_P1 - RAIL_AT_FOOT - TAKE) < 1e-9 and abs(RUN - 31) < 1e-9
RISER_W, RISER_L = 2.125, 3.0      # riser block under each clamp: thickness equals the leg stock, so the clamp works at the stick's top
RISER_T = LEG
CLAMP_X = (12.0, 26.0)
LIFT = 4.5                         # the first clamp is drawn this far above its riser
TOP = CARRIER_T + LEG              # top of the stick and of the risers


def line_y(x):
    return RAIL_AT_FOOT + (x - X_FOOT) * (RAIL_AT_P1 - RAIL_AT_FOOT) / RUN


CARRIER_C, RAIL_C, STICK_C, RISER_C, STOP_C = "#e8d3a8", "#c79868", "#8d6a4f", "#e1c08f", "#8fb3c7"
STEEL, RED, WASTE = "#c9ced3", "#c0392b", "#e8a090"


class Jig(Scene3D):
    def render(self, d, x0, y0, w, h):
        def p2(p):
            dv = _sub(p, self.eye)
            zc = _dot(dv, self.f)
            return (_dot(dv, self.r) / zc, -_dot(dv, self.up) / zc)
        proj = [[p2(p) for p in it[0]] for it in self.items]
        xs = [x for pl in proj for x, _ in pl]
        ys = [y for pl in proj for _, y in pl]
        self.sc = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys)))
        self.ox = x0 + (w - (max(xs) - min(xs)) * self.sc) / 2 - min(xs) * self.sc
        self.oy = y0 + (h - (max(ys) - min(ys)) * self.sc) / 2 - min(ys) * self.sc
        super().render(d, x0, y0, w, h)

    def at(self, p):
        dv = _sub(p, self.eye)
        zc = _dot(dv, self.f)
        return (self.ox + _dot(dv, self.r) / zc * self.sc, self.oy - _dot(dv, self.up) / zc * self.sc)


def clamp_low(sc, G, cx, yb, z0):
    sc.box(G, cx - 0.75, cx + 0.75, yb - 0.7, yb + 0.7, z0, z0 + 0.12, STEEL)                    # foot plate
    sc.box(G, cx - 0.5, cx - 0.32, yb - 0.55, yb + 0.55, z0 + 0.12, z0 + 1.15, STEEL)            # cheeks
    sc.box(G, cx + 0.32, cx + 0.5, yb - 0.55, yb + 0.55, z0 + 0.12, z0 + 1.15, STEEL)


def clamp_high(sc, G, cx, yb, z0, ypad):
    """A horizontal hold-down toggle clamp, simplified: arm reaching toward -Y over the rail to a spindle and pad
    on the stick's top, and a red handle toward +Y."""
    sc.box(G, cx - 0.09, cx + 0.09, ypad - 0.09, ypad + 0.09, z0, z0 + 1.15, "#8a8f94")         # spindle (down to the stick)
    sc.box(G, cx - 0.3, cx + 0.3, ypad - 0.3, ypad + 0.3, z0 - 0.12, z0, "#3a3a3a")             # pad
    sc.box(G, cx - 0.25, cx + 0.25, ypad - 0.2, yb + 0.35, z0 + 1.15, z0 + 1.4, STEEL)          # arm
    sc.box(G, cx - 0.18, cx + 0.18, yb + 0.35, yb + 2.4, z0 + 1.0, z0 + 1.35, RED)              # handle


def build(d):
    G = Frame()
    S = Jig((-14, -36, 34), (19, 3.0, 1.0))
    fr = Frame((X_FOOT, line_y(X_FOOT), CARRIER_T), (math.cos(ANGLE), math.sin(ANGLE), 0),
               (-math.sin(ANGLE), math.cos(ANGLE), 0), (0, 0, 1))
    YB = 3.55
    S.box(G, 0, CARRIER_L, 0, CARRIER_W, 0, CARRIER_T, CARRIER_C)                  # carrier, on the saw table
    cx0 = CLAMP_X[0]
    for cx in reversed(CLAMP_X):                                                    # risers and clamp feet, behind the rail
        S.box(G, cx - RISER_L / 2, cx + RISER_L / 2, YB - RISER_W / 2, YB + RISER_W / 2, CARRIER_T, TOP, RISER_C)
    clamp_low(S, G, CLAMP_X[1], YB, TOP)
    S.box(fr, 0, 32.5, 0, RAIL_T, 0, RAIL_H, RAIL_C)                                # rail
    S.box(fr, 0, STICK_L, -LEG, 0, 0, LEG, STICK_C)                                 # leg stick; the overhang is the waste
    wz = LEG + 0.004
    S.poly([fr.pt(0, -LEG, wz), fr.pt(0, 0, wz), fr.pt(RUN, -LEG, wz)], WASTE, stroke="#b0452b", sw=1.0, dash="4 3")
    S.box(G, X_FOOT - 1.0, X_FOOT, 0, line_y(X_FOOT) + RAIL_T, CARRIER_T, CARRIER_T + 1.5, STOP_C)   # foot stop
    clamp_high(S, G, CLAMP_X[1], YB, TOP, line_y(CLAMP_X[1]) - 0.4)
    clamp_low(S, G, cx0, YB, TOP + LIFT)                                            # the first clamp, lifted off its riser
    clamp_high(S, G, cx0, YB, TOP + LIFT, line_y(cx0) - 0.4)
    S.render(d, 20, 70, 1060, 540)
    return S, fr


def main():
    W, H = 1100, 760
    d = Drawing(W, H, 0, 0)
    d.text(20, 32, "TAPER JIG", "h", "start")
    d.text(20, 52, "Carrier board with an angled rail, riding the rip fence. The blade runs along edge B and trims the overhang.", "n", "start")
    S, fr = build(d)
    P = S.at
    YB = 3.55
    cx0 = CLAMP_X[0]

    def lab(pt, tx, ty, text, anchor="start", cls="n"):
        px, py = P(pt)
        d.add(f'<line class="ext" x1="{px:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{ty:.1f}"/>')
        d.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.5" fill="#1f5fa8"/>')
        for i, t in enumerate(text.split("\n")):
            d.text(tx + (6 if anchor == "start" else -6), ty + 4 + 15 * i, t, cls, anchor)

    ax, ay = P((cx0, YB, TOP + LIFT))
    bx, by = P((cx0, YB, TOP))
    d.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#1f5fa8" stroke-width="1" stroke-dasharray="6 4"/>')
    lab((cx0 - 0.4, YB, TOP + LIFT + 1.3), 330, 106, "Toggle clamp (lifted off its riser\nfor clarity): pad on the stick's\nrail-side half, well clear of the blade", "end")
    lab((cx0 - RISER_L / 2, YB, TOP - 0.5), 330, 245, f"Riser block, {frac(RISER_T)} thick (= the leg stock),\n{frac(RISER_W)} wide × {frac(RISER_L)} long. Screw it\nto the carrier from below; the clamp\nbolts to it", "end")
    lab(fr.pt(10, -LEG / 2, LEG * 0.5), 760, 650, f"Leg stick, {frac(LEG)} square, 35″ blank. The foot\nis at the left, the head end leads", "start")
    lab(fr.pt(10, -0.3, LEG), 430, 668, f"Waste: {frac(TAKE)} at the foot, nothing at P1.\nThe blade removes it", "start", "angt")
    lab(fr.pt(26, RAIL_T / 2, RAIL_H), 1090, 560, f"Rail {frac(RAIL_T)} wide × {frac(RAIL_H)} tall. Its blade-side face is on\nthe line {frac(RAIL_AT_FOOT)} → {frac(RAIL_AT_P1)} in from B; glue it and screw\nit from below", "end")
    lab((X_FOOT - 0.5, 0.5, CARRIER_T + 1.5), 30, 668, "Foot stop block, behind the foot, on the\nfence side of B so it is out of the blade's way")
    lab((33.0, 0.0, 0.3), 1090, 420, f"Carrier, {frac(CARRIER_T)} ply or MDF, {frac(CARRIER_W)} × {frac(CARRIER_L)}.\nEdge B (blade side) is the near edge;\nedge A runs along the fence", "end")
    lab(fr.pt(RUN, -0.0, LEG), 1090, 290, f"P1, {frac(RUN)} from the foot:\nthe taper starts here", "end", "angt")
    d.text(20, 726, f"The rail line is {frac(TAKE)} over {frac(RUN)}, about {math.degrees(ANGLE):.1f}°. After the first inside face, turn the stick 90° and cut the second; make two lefts and two rights.", "n", "start")
    d.text(20, 746, "Clamps press down on the rail-side half of the stick's top, well clear of the blade. Never use sideways clamps: they would sit in the blade's path.", "n", "start")
    d.save(os.path.join(OUT, "water-stand-mcm-taper-jig.svg"),
           "Isometric drawing of the taper jig: a carrier board with an angled rail, a foot stop, and two toggle clamps on riser blocks, holding a leg stick that overhangs the blade edge", _E)
    print(f"taper jig: {math.degrees(ANGLE):.2f} deg")


if __name__ == "__main__":
    main()
