#!/usr/bin/env python3
"""SVG drawings for the creepie / five-boarded stool (Shetland, all from flat boards).

Usage: python3 tools/woodworking/creepie_drawings.py
Writes public/static/woodworking/creepie-{plan,side,end,parts,aprons}.svg.
Geometry is in inches; edit the constants and re-run. Reuses the Drawing helper
(via modern_craftsman_drawings.py) and `frac`/EXTRA from stick_stool_drawings.py.

Five boards: a top, two side aprons flush with the top's long edges (their lower
ends scooped), and two leg boards fitted between the aprons, leaning outward
along the stool's length and pegged through the aprons. Overall size follows the
Paparwark creepie on Bard (32 x 18 x 25 cm); everything else is estimated from
photographs and chosen by me.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from stick_stool_drawings import frac, EXTRA

# ---- stated overall size (Bard / Paparwark: 32 x 18 x 25 cm) ----------------------------
L_CM, W_CM, H_CM = 32.0, 18.0, 25.0
TOP_L, TOP_W, HEIGHT = L_CM / 2.54, W_CM / 2.54, H_CM / 2.54     # 12.6, 7.09, 9.84
# ---- chosen / estimated ---------------------------------------------------------------
TOP_T = 0.75                  # top board thickness (est.)
APRON_T, APRON_H = 0.75, 2.5  # side apron (est.)
SCOOP_R = 1.5                 # concave scoop at each lower end of an apron (est.)
LEG_T = 0.75                  # leg board thickness (est.)
SPLAY = 8.0                   # lean of the legs along the length, degrees (est.)
INSET = 1.75                  # end of the top to the outside face of a leg, at the top (est.)
PEG_D = 0.375                 # peg (dowel) through each apron into each leg (chosen)
SLOT_L, SLOT_W = 1.75, 0.5    # finger slot (est.)
OG_RISE, OG_RUN = 0.375, 2.5  # ogee variant: lower edge lifts this much over this run (chosen)

# ---- derived -------------------------------------------------------------------------
TH = math.radians(SPLAY)
LEG_RISE = HEIGHT - TOP_T                  # floor to the underside of the top
LEG_AXIS = LEG_RISE / math.cos(TH)         # length of a leg board along its lean
LEG_WIDTH = TOP_W - 2 * APRON_T            # leg board width, between the aprons
LEG_RUN = LEG_RISE * math.tan(TH)          # how far the leg's face moves out, top to floor
APRON_BOT = LEG_RISE - APRON_H             # height of the apron's lower edge
PEG_Z = LEG_RISE - APRON_H / 2             # peg centre height
LEG_TH_H = LEG_T / math.cos(TH)            # a leg's horizontal thickness
FOOT_OUT = TOP_L / 2 - INSET + LEG_RUN     # outside face of a leg at the floor
FOOT_IN = FOOT_OUT - LEG_TH_H
FOOTPRINT = 2 * FOOT_OUT

def leg_outer(z):
    """x of the outside face of the right-hand leg at height z."""
    return TOP_L / 2 - INSET + (LEG_RISE - z) * math.tan(TH)

assert FOOT_OUT <= TOP_L / 2, f"feet stick out past the top: {FOOT_OUT:.2f}"
assert FOOT_IN - 0 > 1.5, "legs too close together"
assert APRON_BOT > 1.5 and APRON_H > SCOOP_R
assert SLOT_L < TOP_L - 2 * INSET - 0.5
assert PEG_D < APRON_H - 1.0

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

def apron_outline(x_mid=0.0, z0=0.0, n=14):
    xl, xr = x_mid - TOP_L / 2, x_mid + TOP_L / 2
    pts = []
    for i in range(n + 1):    # left scoop: (xl + R, z0) -> (xl, z0 + R), a quarter circle centred on the corner (concave)
        a = (math.pi / 2) * i / n
        pts.append((xl + SCOOP_R * math.cos(a), z0 + SCOOP_R * math.sin(a)))
    pts += [(xl, z0 + APRON_H), (xr, z0 + APRON_H)]
    for i in range(n + 1):    # right scoop: (xr, z0 + R) -> (xr - R, z0)
        a = (math.pi / 2) * i / n
        pts.append((xr - SCOOP_R * math.sin(a), z0 + SCOOP_R * math.cos(a)))
    return pts

def ogee_outline(x_mid=0.0, z0=0.0, n=14, m=40):
    """Apron with the same end scoops, and the lower edge lifted toward the middle in an S curve."""
    xl, xr = x_mid - TOP_L / 2, x_mid + TOP_L / 2
    ls = [(xl + SCOOP_R * math.cos(a), z0 + SCOOP_R * math.sin(a)) for a in [(math.pi / 2) * i / n for i in range(n + 1)]]
    rs = [(xr - SCOOP_R * math.sin(a), z0 + SCOOP_R * math.cos(a)) for a in [(math.pi / 2) * i / n for i in range(n + 1)]]
    a0, a1 = xl + SCOOP_R, xr - SCOOP_R
    low = []
    for i in range(m + 1):
        x = a0 + (a1 - a0) * i / m
        t = min(x - a0, a1 - x, OG_RUN) / OG_RUN
        low.append((x, z0 + OG_RISE * t * t * (3 - 2 * t)))
    return low + rs[::-1] + [(xr, z0 + APRON_H), (xl, z0 + APRON_H)] + ls[::-1]

def aprons(path):
    s = 34
    d = Drawing(900, 520, 60, 50, s=s)
    d.text(20, 26, f"Side panels (aprons) — 1 in = {s} px", "h", "start")
    for k, (label, fn) in enumerate((("A. Plain scoop (as drawn in the other views)", apron_outline),
                                      ("B. Ogee lower edge (option, after the antique example)", ogee_outline))):
        y0 = 1.0 + k * 5.2
        d.text(d.x(0), d.y(y0) - 8, label, "n", "start")
        d.poly([(x + TOP_L / 2, y0 + APRON_H - z) for x, z in fn(0, 0)], "face")
        for sx in (-1, 1):
            px = TOP_L / 2 + sx * (leg_outer(PEG_Z) - LEG_TH_H / 2)
            d.add(f'<circle fill="#4a3320" cx="{d.x(px):.1f}" cy="{d.y(y0 + APRON_H / 2):.1f}" r="{PEG_D * s / 2:.1f}"/>')
        d.dim_h(0, TOP_L, d.y(y0 + APRON_H) + 22, f"{frac(TOP_L)}", pyo=d.y(y0 + APRON_H))
    d.dim_v(1.0, 1.0 + APRON_H, d.x(0) - 28, f"{frac(APRON_H)}", pxo=d.x(0))
    d.dim_h_small(TOP_L / 2 - 0.0, TOP_L / 2, d.y(0.3), "") if False else None
    px = TOP_L / 2 + (leg_outer(PEG_Z) - LEG_TH_H / 2)
    d.text(d.x(px), d.y(1.0) - 20 + 0, f"pegs {frac(PEG_D)}", "t")
    d.text(d.x(0), d.y(10.9), f"Scoop radius {frac(SCOOP_R)} at each lower end. Ogee: the lower edge lifts {frac(OG_RISE)} over {frac(OG_RUN)} from each scoop, then runs flat.", "n", "start")
    d.text(d.x(0), d.y(11.5), f"Pegs {frac(TOP_L / 2 - (leg_outer(PEG_Z) - LEG_TH_H / 2))} in from each end, {frac(APRON_H / 2)} below the top edge.", "n", "start")
    d.save(path, "The two side aprons of the five-boarded creepie: a plain scooped version and an ogee lower-edge version, with peg positions", EXTRA)

def plan(path):
    s = 40
    d = Drawing(760, 420, 380, 210, s=s)
    d.text(20, 26, f"Plan view (from above) — 1 in = {s} px", "h", "start")
    d.rect(-TOP_L / 2, -TOP_W / 2, TOP_L / 2, TOP_W / 2, "seat")
    d.rect(-SLOT_L / 2, -SLOT_W / 2, SLOT_L / 2, SLOT_W / 2, "bg")
    d.text(d.x(0), d.y(SLOT_W / 2) + 16, "finger slot", "t")
    for sx in (-1, 1):                      # leg boards on the underside, at the top of the leg
        x0 = sx * (TOP_L / 2 - INSET)
        d.rect(min(x0, x0 - sx * LEG_TH_H), -LEG_WIDTH / 2, max(x0, x0 - sx * LEG_TH_H), LEG_WIDTH / 2, "hid")
    for sy in (-1, 1):                      # aprons, flush with the long edges
        d.line(-TOP_L / 2, sy * (TOP_W / 2 - APRON_T), TOP_L / 2, sy * (TOP_W / 2 - APRON_T), "hid")
    d.dim_h(-TOP_L / 2, TOP_L / 2, d.y(TOP_W / 2) + 40, f"{frac(TOP_L)}  (32 cm)", pyo=d.y(TOP_W / 2))
    d.dim_v(-TOP_W / 2, TOP_W / 2, d.x(-TOP_L / 2) - 30, f"{frac(TOP_W)}", pxo=d.x(-TOP_L / 2))
    d.dim_h(-TOP_L / 2, -TOP_L / 2 + INSET, d.y(-TOP_W / 2) - 24, f"{frac(INSET)}", pyo=d.y(-TOP_W / 2))
    d.text(d.x(0), d.y(TOP_W / 2) + 80, "Dashed: the aprons and the tops of the two leg boards, on the underside.", "n")
    d.save(path, "Plan view of the five-boarded creepie: a rectangular top with a finger slot; the side aprons and the two leg boards shown dashed underneath", EXTRA)

def side(path):
    s = 36
    d = Drawing(760, 470, 380, 400, s=s)
    d.text(20, 26, f"Side elevation (long side) — 1 in = {s} px", "h", "start")
    d.line(-8, 0, 8, 0, "floor")
    for sx in (-1, 1):                      # leg boards behind the apron
        d.poly([(sx * leg_outer(LEG_RISE), -LEG_RISE), (sx * (leg_outer(LEG_RISE) - LEG_TH_H), -LEG_RISE),
                (sx * FOOT_IN, 0), (sx * FOOT_OUT, 0)], "leg")
    d.poly([(x, -z) for x, z in apron_outline(0, APRON_BOT)], "face")
    d.rect(-TOP_L / 2, -HEIGHT, TOP_L / 2, -LEG_RISE, "seat")
    for sx in (-1, 1):
        px = sx * (leg_outer(PEG_Z) - LEG_TH_H / 2)
        d.add(f'<circle class="hid" fill="#4a3320" cx="{d.x(px):.1f}" cy="{d.y(-PEG_Z):.1f}" r="{PEG_D * s / 2:.1f}"/>')
    d.dim_v(-HEIGHT, 0, d.x(-TOP_L / 2) - 36, f"{frac(HEIGHT)}  (25 cm)", pxo=d.x(-TOP_L / 2))
    d.dim_h(-TOP_L / 2, TOP_L / 2, d.y(-HEIGHT) - 22, f"{frac(TOP_L)}", pyo=d.y(-HEIGHT))
    d.dim_h(-FOOT_OUT, FOOT_OUT, d.y(0) + 28, f"feet {frac(FOOTPRINT)} outside", pyo=d.y(0))
    d.dim_v_text(-LEG_RISE, -APRON_BOT, d.x(TOP_L / 2) + 24, f"apron {frac(APRON_H)}", pxo=d.x(TOP_L / 2))
    d.add(f'<text class="ang" x="{d.x(TOP_L / 2) + 12:.1f}" y="{d.y(-1.5):.1f}">legs lean {SPLAY:g}°</text>')
    d.text(d.x(0), d.y(-APRON_BOT) + 22, "peg through each apron into each leg", "t")
    d.save(path, "Side elevation of the five-boarded creepie: the top, a deep apron with scooped lower ends, and two leaning leg boards pegged through the apron", EXTRA)

def end(path):
    s = 40
    d = Drawing(760, 470, 380, 410, s=s)
    d.text(20, 26, f"End elevation — 1 in = {s} px", "h", "start")
    d.line(-6, 0, 6, 0, "floor")
    d.rect(-LEG_WIDTH / 2, -LEG_RISE, LEG_WIDTH / 2, 0, "leg")
    for sx in (-1, 1):
        a, b = sx * (TOP_W / 2 - APRON_T), sx * TOP_W / 2
        d.rect(min(a, b), -LEG_RISE, max(a, b), -APRON_BOT, "face")
    d.rect(-TOP_W / 2, -HEIGHT, TOP_W / 2, -LEG_RISE, "seat")
    d.dim_v(-HEIGHT, 0, d.x(-TOP_W / 2) - 36, f"{frac(HEIGHT)}", pxo=d.x(-TOP_W / 2))
    d.dim_h(-TOP_W / 2, TOP_W / 2, d.y(-HEIGHT) - 22, f"{frac(TOP_W)}  (18 cm)", pyo=d.y(-HEIGHT))
    d.dim_h(-LEG_WIDTH / 2, LEG_WIDTH / 2, d.y(0) + 28, f"leg board {frac(LEG_WIDTH)}", pyo=d.y(0))
    d.text(d.x(0), d.y(-LEG_RISE / 2) + 4, "leg board, face on", "n")
    d.save(path, "End elevation of the five-boarded creepie: the top, the two apron edges either side, and the leg board between them", EXTRA)

def parts(path):
    s = 34
    d = Drawing(900, 640, 60, 50, s=s)
    d.text(20, 26, f"The five boards — 1 in = {s} px", "h", "start")
    # apron, face on
    d.text(d.x(0), d.y(0.2), f"Apron × 2:  {frac(TOP_L)} × {frac(APRON_H)} × {frac(APRON_T)}", "n", "start")
    d.poly([(x + TOP_L / 2, 1.0 + APRON_H - z) for x, z in apron_outline(0, 0)], "face")
    for sx in (-1, 1):
        px = TOP_L / 2 + sx * (leg_outer(PEG_Z) - LEG_TH_H / 2)
        d.add(f'<circle class="hid" fill="#4a3320" cx="{d.x(px):.1f}" cy="{d.y(1.0 + APRON_H / 2):.1f}" r="{PEG_D * s / 2:.1f}"/>')
    d.dim_h(0, TOP_L, d.y(1.0 + APRON_H) + 24, f"{frac(TOP_L)}", pyo=d.y(1.0 + APRON_H))
    d.text(d.x(TOP_L / 2), d.y(1.0 + APRON_H / 2) + 4, f"scoop radius {frac(SCOOP_R)} at each lower end", "t")
    # leg board, face on and edge on
    y0 = 5.6
    d.text(d.x(0), d.y(y0) - 8, f"Leg board × 2:  {frac(LEG_WIDTH)} × {frac(LEG_AXIS)} × {frac(LEG_T)}", "n", "start")
    d.rect(0, y0, LEG_WIDTH, y0 + LEG_AXIS * 0.5, "leg")
    d.text(d.x(LEG_WIDTH / 2), d.y(y0 + LEG_AXIS * 0.25) + 4, "face (shown half length)", "t")
    d.dim_h(0, LEG_WIDTH, d.y(y0 + LEG_AXIS * 0.5) + 24, f"{frac(LEG_WIDTH)}", pyo=d.y(y0 + LEG_AXIS * 0.5))
    ex = 7.5
    d.poly([(ex + LEG_TH_H, y0), (ex, y0), (ex - LEG_RUN, y0 + LEG_RISE), (ex - LEG_RUN + LEG_TH_H, y0 + LEG_RISE)], "leg")
    d.text(d.x(ex - LEG_RUN) - 6, d.y(y0 + LEG_RISE) + 22, f"edge: both ends cut level, {frac(LEG_RISE)} high", "t", "start")
    d.add(f'<text class="ang" x="{d.x(ex + LEG_TH_H) + 16:.1f}" y="{d.y(y0 + LEG_RISE / 2):.1f}">{SPLAY:g}° lean</text>')
    d.save(path, "The five boards of the creepie: a scooped apron with peg holes, and a leg board seen face on and edge on", EXTRA)

def main():
    os.makedirs(OUT, exist_ok=True)
    plan(os.path.join(OUT, "creepie-plan.svg"))
    side(os.path.join(OUT, "creepie-side.svg"))
    end(os.path.join(OUT, "creepie-end.svg"))
    parts(os.path.join(OUT, "creepie-parts.svg"))
    aprons(os.path.join(OUT, "creepie-aprons.svg"))
    print(f"stated 32 x 18 x 25 cm = {frac(TOP_L)} x {frac(TOP_W)} x {frac(HEIGHT)}")
    print(f"top {frac(TOP_L)} x {frac(TOP_W)} x {frac(TOP_T)}; aprons {frac(TOP_L)} x {frac(APRON_H)} x {frac(APRON_T)}; legs {frac(LEG_WIDTH)} x {frac(LEG_AXIS)} x {frac(LEG_T)}")
    print(f"leg rise {frac(LEG_RISE)}; lean {SPLAY:g} deg; run {frac(LEG_RUN)}; apron bottom {frac(APRON_BOT)} above floor; pegs {frac(PEG_D)} at {frac(PEG_Z)}")
    print(f"feet outside {frac(FOOTPRINT)} (inside faces {frac(2 * FOOT_IN)}); leg tops {frac(TOP_L - 2 * INSET)} apart outside")

if __name__ == "__main__":
    main()
