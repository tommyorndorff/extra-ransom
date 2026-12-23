#!/usr/bin/env python3
"""SVG drawings and numbers for the motorized grow-light shutter (one louvered box, one servo).

Usage: python3 tools/woodworking/light_shutter_drawings.py
Writes public/static/hydroponics/shutter-{front,section,lap,drive,wiring}.svg and prints the cut
list, torque estimate and angles. Inches, except the servo-drive constants, which are millimetres.
public/static/woodworking-3d/generate_light_shutter_stls.py imports this module: re-run both.

Set OPEN_W and OPEN_H to the measured window opening first; everything else follows.

Section coordinates: x = depth, room side positive; heights are measured up from the sill board.
Closed, each slat's room edge is DOWN, so the tilt bar's weight pulls the shutter shut.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing   # noqa: E402
from cr_box_drawings import frac   # noqa: E402  (puts a space in 7 13/16)

# ---- measure these ------------------------------------------------------------------------
OPEN_W, OPEN_H = 30.0, 36.0           # window opening (placeholder)
# ---- chosen -------------------------------------------------------------------------------
LAP_WALL = 0.25                       # inside of the box stands this far outside the opening, each side
BOARD = 0.75                          # box boards
BOX_D = 4.5                           # box depth
SLAT_W, SLAT_T = 3.5, 0.375
END_GAP = 3 / 16                      # slat end to stile
PILE_H = 0.25                         # brush pile strip on the stiles
PITCH_MAX = 3.0
PIVOT_END = 1.875                     # end pivots to head and sill
PIN_D, PIN_L = 3 / 16, 1.5
STRIP_D, STRIP_H = 0.5, 0.75          # light-stop strips at head and sill
BAR_D, BAR_W = 0.5, 0.75              # tilt bar
EYE_GAP = 0.25                        # slat edge to bar
BAR_TOP, BAR_BOT = 0.5, 0.1           # bar beyond the end eyes
# ---- servo drive, mm (chosen; the horn figures are est. until measured) ---------------------
SERVO_L, SERVO_W, SERVO_H = 40.0, 20.0, 40.5   # body (stated, DS3218 listings)
SERVO_HOLES = (49.5, 10.0)            # mounting-hole pattern (est.)
SERVO_SHAFT_OFF = 10.0                # output shaft from the body's near end (est.)
FLANGE_TO_HORN = 18.0                 # underside of mounting ears to outer face of a round horn (est.)
EARS_ABOVE = 28.0                     # body behind the ears (est.)
HORN_BC, HORN_OD = 14.0, 20.0         # round 25T aluminium horn: bolt circle, diameter (est.)
SHAFT_D, SHAFT_FLAT = 12.0, 4.5       # shoe shaft; flat this far from centre
STILE_HOLE = 12.7                     # 1/2 in hole for it
SHOE_W, SHOE_IN, SHOE_WALL, SHOE_END = 50.0, 25.0, 2.0, 3.0
SHOE_CLR = 0.2
SOCKET_D, DISC_T, COUP_GAP = 8.0, 4.0, 1.0
COUP_OD = 26.0                        # leaves a full ring outside the screw-access holes
BRKT_END = 14.0                       # bracket plate beyond the servo body, room for M4 nuts
# ---- load estimate ------------------------------------------------------------------------
RHO = 29 / 1728                       # poplar, lb/in^3 (est.)
MU, PILE_F, MARGIN = 0.3, 0.05, 3.0   # friction, pile drag per slat end (lb), allowance for warp (all est.)
SERVO_STALL = 19.0                    # kg.cm at 5 V (stated, DS3218 listings)

# ---- derived ------------------------------------------------------------------------------
IW, IH = OPEN_W + 2 * LAP_WALL, OPEN_H + 2 * LAP_WALL
OW, OH = IW + 2 * BOARD, IH + 2 * BOARD
N = math.ceil((IH - 2 * PIVOT_END) / PITCH_MAX) + 1
PITCH = (IH - 2 * PIVOT_END) / (N - 1)
SLAT_L = IW - 2 * END_GAP
TH = math.asin(SLAT_T / PITCH)        # closed lean from vertical: neighbours touch
LAP = SLAT_W - PITCH * math.cos(TH)
TRAVEL = 90 - math.degrees(TH)
PIVOTS = [PIVOT_END + i * PITCH for i in range(N)]
DRIVE = N // 2                        # driven slat, counted from the bottom, 0-based
BAR_L = (N - 1) * PITCH + BAR_TOP + BAR_BOT
SWEEP = math.hypot(SLAT_W / 2, SLAT_T / 2)
R = SLAT_W / 2
# face of a closed slat where a stop strip's corner touches it
STRIP_X = (SLAT_T / 2 - (PIVOT_END - STRIP_H) * math.sin(TH)) / math.cos(TH)
SHAFT_L = END_GAP * 25.4 - SHOE_END + BOARD * 25.4 + COUP_GAP + SOCKET_D - 0.5
STANDOFF = COUP_GAP + SOCKET_D + DISC_T + FLANGE_TO_HORN    # stile to the servo's mounting ears

slat_lb = SLAT_W * SLAT_T * SLAT_L * RHO
bar_lb = BAR_D * BAR_W * BAR_L * RHO
T_bar = bar_lb * R
T_pins = N * slat_lb * MU * PIN_D / 2
T_pile = 2 * N * PILE_F * R / 2
T_EST = (T_bar + T_pins + T_pile) * 1.152          # lb.in -> kg.cm
T_NEED = T_EST * MARGIN

# ---- checks -------------------------------------------------------------------------------
assert SWEEP < PIVOT_END - 1 / 16, "end slats hit the head or sill"
assert SWEEP < BOX_D / 2 - 1 / 4, "slats would reach the window"
assert LAP > 3 / 8, "not enough lap"
assert PILE_H > END_GAP, "pile strip doesn't reach the slat ends"
assert PIN_D <= SLAT_T / 2, "pivot hole too big for the slat"
assert BAR_TOP < PIVOT_END - STRIP_H, "tilt bar hits the head strip"
assert PIVOT_END - R * math.cos(TH) - BAR_BOT > 1 / 32, "tilt bar hits the sill"
assert SHOE_W / 2 / 25.4 < R - LAP, "drive shoe reaches into the lap"
assert SHAFT_D < STILE_HOLE - 0.4
assert T_NEED < SERVO_STALL / 2, "servo too small"
assert SLAT_L <= 36, "slats over 36 in: split the window into two boxes"


def closed(s, off):
    """Point on a closed slat: s along it (up), off across it (room side positive)."""
    return (-s * math.sin(TH) + off * math.cos(TH), s * math.cos(TH) + off * math.sin(TH))


def slat_poly(h, shut=True):
    a, b = SLAT_W / 2, SLAT_T / 2
    if not shut:
        return [(-a, h - b), (a, h - b), (a, h + b), (-a, h + b)]
    return [(x, h + y) for x, y in (closed(-a, -b), closed(-a, b), closed(a, b), closed(a, -b))]


HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "static", "hydroponics")
EXTRA = """
<style>
  .slat{fill:#f3dfbf;stroke:#4a3320;stroke-width:1.2}
  .bar{fill:#c98f52;stroke:#4a3320;stroke-width:1.2}
  .strip{fill:#a9835a;stroke:#4a3320;stroke-width:1.2}
  .wall{fill:#ddd;stroke:#777;stroke-width:1}
  .open{fill:none;stroke:#2d5f8a;stroke-width:1.3;stroke-dasharray:7 4}
  .glass{fill:#9ec6e8;stroke:#2d5f8a;stroke-width:1}
  .pr{fill:#e7a15a;stroke:#7a3d10;stroke-width:1.2}
  .sv{fill:#555;stroke:#222;stroke-width:1.2}
  .al{fill:#c9ced4;stroke:#555;stroke-width:1.2}
  .pin{fill:#888;stroke:#333;stroke-width:1}
  .pile{fill:#333;stroke:none}
  .pcb{fill:#dcebdc;stroke:#2f6b3a;stroke-width:1.5}
  .psu{fill:#eee;stroke:#444;stroke-width:1.5}
  .w5{stroke:#c0392b;stroke-width:2.4;fill:none}
  .w0{stroke:#222;stroke-width:2.4;fill:none}
  .ws{stroke:#d68910;stroke-width:2.4;fill:none}
</style>
"""


def P(d, pts, cls):
    d.poly([(x, -y) for x, y in pts], cls)


def Q(d, x1, h1, x2, h2, cls):
    d.rect(min(x1, x2), -max(h1, h2), max(x1, x2), -min(h1, h2), cls)


def dot(d, x, h, r, cls="pin"):
    d.add(f'<circle class="{cls}" cx="{d.x(x):.1f}" cy="{d.y(-h):.1f}" r="{r * d.s:.1f}"/>')


def front():
    s = 14
    d = Drawing(700, 700, 100, 70 + (IH + BOARD) * s, s=s)
    d.text(20, 26, "From the room, closed", "h", "start")
    Q(d, -BOARD, 0, 0, IH, "wood"); Q(d, IW, 0, IW + BOARD, IH, "wood")
    Q(d, -BOARD, IH, IW + BOARD, IH + BOARD, "leg"); Q(d, -BOARD, -BOARD, IW + BOARD, 0, "leg")
    for h in PIVOTS:                                   # lower slats' tops hide behind the slat above
        Q(d, END_GAP, h - R * math.cos(TH), IW - END_GAP, h + PITCH / 2, "slat")
    for h in PIVOTS:
        Q(d, END_GAP, h - R * math.cos(TH), IW - END_GAP, h - R * math.cos(TH) + PITCH, "slat") if h < PIVOTS[-1] else \
            Q(d, END_GAP, h - R * math.cos(TH), IW - END_GAP, IH - STRIP_H, "slat")
    Q(d, 0, IH - STRIP_H, IW, IH, "strip")
    b0 = PIVOTS[0] - R * math.cos(TH) - BAR_BOT
    Q(d, IW / 2 - BAR_W / 2, b0, IW / 2 + BAR_W / 2, b0 + BAR_L, "bar")
    Q(d, LAP_WALL, LAP_WALL, IW - LAP_WALL, IH - LAP_WALL, "open")
    sx, hs = IW + BOARD, PIVOTS[DRIVE]
    Q(d, sx, hs - 1.4, sx + (STANDOFF + EARS_ABOVE) / 25.4, hs + 1.4, "sv")
    d.leader(d.x(sx + 1.6), d.y(-hs - 1.4), d.x(sx) + 14, d.y(-hs - 5), "servo on slat " + str(DRIVE + 1))
    d.leader(d.x(IW / 2), d.y(-6), d.x(IW) + 40, d.y(-3.4), "tilt bar")
    d.leader(d.x(IW - LAP_WALL), d.y(-9), d.x(IW) + 40, d.y(-8), "window opening")
    d.leader(d.x(IW - 2), d.y(-IH + STRIP_H / 2), d.x(IW) + 40, d.y(-IH + 2), "head stop strip")
    by = d.y(BOARD)
    d.dim_h(0, IW, by + 34, f"{frac(IW)} inside", pyo=by)
    d.dim_h(-BOARD, IW + BOARD, by + 64, f"{frac(OW)} outside", pyo=by)
    d.dim_v(-IH, 0, d.x(-BOARD) - 22, f"{frac(IH)} inside", pxo=d.x(-BOARD))
    d.dim_v(-IH - BOARD, BOARD, d.x(-BOARD) - 52, f"{frac(OH)} outside", pxo=d.x(-BOARD))
    d.save(os.path.join(OUT, "shutter-front.svg"), "Grow-light shutter from the room", EXTRA)


def section_at(d, shut):
    hb = BOX_D / 2
    Q(d, -hb - 1.2, -4, -hb, LAP_WALL, "wall"); Q(d, -hb - 1.2, IH - LAP_WALL, -hb, IH + 3.2, "wall")
    Q(d, -hb - .85, LAP_WALL, -hb - .65, IH - LAP_WALL, "glass")
    Q(d, -hb, -BOARD, hb, 0, "leg"); Q(d, -hb, IH, hb, IH + BOARD, "leg")
    Q(d, -hb, -2.25, -hb + .75, -BOARD, "strip")
    Q(d, STRIP_X, IH - STRIP_H, STRIP_X + STRIP_D, IH, "strip")
    Q(d, -STRIP_X - STRIP_D, 0, -STRIP_X, STRIP_H, "strip")
    for h in PIVOTS:
        P(d, slat_poly(h, shut), "slat"); dot(d, 0, h, PIN_D / 2)
    ex, eh = (R * math.sin(TH), -R * math.cos(TH)) if shut else (R, 0)
    bx, b0 = ex + EYE_GAP, PIVOTS[0] + eh - BAR_BOT
    Q(d, bx, b0, bx + BAR_D, b0 + BAR_L, "bar")


def section():
    s = 14
    d = Drawing(640, 690, 170, 70 + (IH + BOARD) * s, s=s)
    d.text(20, 26, "Side section: closed and open (window left, room right)", "h", "start")
    section_at(d, True)
    d.dim_h(-BOX_D / 2, BOX_D / 2, d.y(4) + 6, f"{frac(BOX_D)} deep", pyo=d.y(BOARD), below=True)
    d.dim_v(-PIVOTS[4], -PIVOTS[3], d.x(-BOX_D / 2) - 42, f"{PITCH:.2f}″", pxo=d.x(0))
    d.text(d.x(0), d.y(-IH - BOARD) - 10, "closed", "t")
    d.leader(d.x(.9), d.y(-20), d.x(3), d.y(-21.5), "tilt bar down")
    d.leader(d.x(-1.8), d.y(1.6), d.x(-3.7), d.y(3), "cleat", "end")
    d.leader(d.x(-3), d.y(-28), d.x(-5), d.y(-29), "window", "end")
    d.ox += 19 * s
    section_at(d, False)
    d.text(d.x(0), d.y(-IH - BOARD) - 10, "open", "t")
    d.leader(d.x(2.3), d.y(-20), d.x(4), d.y(-21.5), "tilt bar up")
    d.leader(d.x(STRIP_X + STRIP_D), d.y(-IH + .4), d.x(4), d.y(-IH + 2), "stop strip")
    d.save(os.path.join(OUT, "shutter-section.svg"), "Grow-light shutter section, closed and open", EXTRA)


def lap():
    s = 62
    d = Drawing(700, 560, 250, 60 + 6.6 * s, s=s)
    d.text(20, 26, "How the slats close (sill end)", "h", "start")
    Q(d, -BOX_D / 2, -BOARD, BOX_D / 2, 0, "leg")
    Q(d, -STRIP_X - STRIP_D, 0, -STRIP_X, STRIP_H, "strip")
    for h in PIVOTS[:2]:
        P(d, slat_poly(h), "slat"); dot(d, 0, h, PIN_D / 2)
    bx = R * math.sin(TH) + EYE_GAP
    b0 = PIVOTS[0] - R * math.cos(TH) - BAR_BOT
    Q(d, bx, b0, bx + BAR_D, 6.4, "bar")
    lo, hi = PIVOTS[1] - R * math.cos(TH), PIVOTS[0] + R * math.cos(TH)
    d.dim_v_text(-hi, -lo, d.x(-1.1), f"{frac(LAP)} lap", pxo=d.x(0), side="left")
    d.dim_v(-PIVOTS[1], -PIVOTS[0], d.x(2.6), f"{PITCH:.2f}″ pitch", pxo=d.x(0), left=False)
    d.dim_v_text(-PIVOTS[0], 0, d.x(2.6), frac(PIVOT_END), pxo=d.x(0))
    d.leader(d.x(-STRIP_X - .3), d.y(-.4), d.x(-1.9), d.y(-1), "sill stop strip", "end")
    d.leader(d.x(-.05), d.y(-5.7), d.x(-1.5), d.y(-5.9), f"slat {frac(SLAT_W)} × {frac(SLAT_T)}", "end")
    d.leader(d.x(bx + BAR_D), d.y(-6), d.x(1.7), d.y(-6.2), "tilt bar")
    d.text(d.x(-2.6), d.y(-2.2), "window side", "t"); d.text(d.x(1.75), d.y(-2.2), "room side", "t")
    d.text(20, 545, f"Closed, a slat leans {math.degrees(TH):.1f}° from vertical. Servo travel to level: {TRAVEL:.0f}°.", "n", "start")
    d.save(os.path.join(OUT, "shutter-lap.svg"), "Slat lap and sill stop", EXTRA)


def drive():
    """Horizontal section through the driven pivot, millimetres; x along the slat, 0 = stile's inner face."""
    s = 5.2
    d = Drawing(700, 580, 250, 270, s=s)
    d.text(20, 26, "Servo drive, seen from above, cut through the driven slat's pivot (mm)", "h", "start")
    g, st = END_GAP * 25.4, BOARD * 25.4
    d.rect(-40, -R * 25.4 * .72, -g, R * 25.4 * .72, "slat")
    d.rect(-g - SHOE_IN, -SHOE_W / 2, -g + SHOE_END, SHOE_W / 2, "pr")
    d.rect(0, -35, st, -STILE_HOLE / 2, "wood"); d.rect(0, STILE_HOLE / 2, st, 35, "wood")
    d.rect(-g + SHOE_END, -SHAFT_D / 2, -g + SHOE_END + SHAFT_L, SHAFT_D / 2, "pr")
    c0 = st + COUP_GAP
    d.rect(c0, -COUP_OD / 2, c0 + SOCKET_D, -SHAFT_D / 2, "pr"); d.rect(c0, SHAFT_D / 2, c0 + SOCKET_D, COUP_OD / 2, "pr")
    d.rect(c0 + SOCKET_D, -COUP_OD / 2, c0 + SOCKET_D + DISC_T, COUP_OD / 2, "pr")
    h0 = c0 + SOCKET_D + DISC_T
    d.rect(h0, -HORN_OD / 2, h0 + 5, HORN_OD / 2, "al")
    e = st + STANDOFF
    a, b = -SERVO_SHAFT_OFF, SERVO_L - SERVO_SHAFT_OFF
    d.rect(e - 9, a, e + EARS_ABOVE, b, "sv"); d.rect(h0 + 5, -4, e - 9, 4, "al")
    d.rect(e - 4, a - BRKT_END, e, a - .5, "pr"); d.rect(e - 4, b + .5, e, b + BRKT_END, "pr")
    d.rect(st, a - BRKT_END, e - 4, a - BRKT_END + 4, "pr"); d.rect(st, b + BRKT_END - 4, e - 4, b + BRKT_END, "pr")
    d.rect(e, a - 7, e + 2.5, a, "sv"); d.rect(e, b, e + 2.5, b + 7, "sv")
    d.leader(d.x(-20), d.y(-22), d.x(-26), d.y(-34), "shoe on the slat's end", "middle")
    d.leader(d.x(-36), d.y(15), d.x(-36), d.y(36), "slat", "middle")
    d.leader(d.x(10), d.y(30), d.x(10), d.y(38), "stile", "middle")
    d.leader(d.x(c0 + 4), d.y(9), d.x(c0 + 4), d.y(20), "coupler", "middle")
    d.leader(d.x(h0 + 2.5), d.y(-10), d.x(h0 + 2), d.y(-32), "round horn", "middle")
    d.leader(d.x(e - 2), d.y(b + 10), d.x(e + 10), d.y(b + 12), "bracket")
    d.add(f'<style>.wt{{font:12px Arial,sans-serif;fill:#fff}}</style><text class="wt" x="{d.x(e + 14):.1f}" y="{d.y((a + b) / 2) + 4:.1f}" text-anchor="middle">servo</text>')
    d.dim_h(st, e, d.y(48), f"{STANDOFF:.0f} (measure your horn)", pyo=d.y(36), below=True)
    d.dim_h(st, e + EARS_ABOVE, d.y(-37), f"{STANDOFF + EARS_ABOVE:.0f} beside the box", pyo=d.y(-22))
    d.save(os.path.join(OUT, "shutter-drive.svg"), "Servo drive section", EXTRA)


def wiring():
    d = Drawing(820, 430, 0, 0, s=1)
    box = lambda x, y, w, h, c: d.rect(x, y, x + w, y + h, c)
    wire = lambda pts, c: d.add(f'<polyline class="{c}" points="' + " ".join(f"{x},{y}" for x, y in pts) + '"/>')
    d.text(20, 26, "Wiring", "h", "start")
    box(30, 110, 130, 120, "psu"); d.text(95, 160, "5 V supply", "t"); d.text(95, 178, "4 A or more", "n")
    box(190, 96, 60, 28, "psu"); d.text(220, 114, "3 A fuse", "n")
    wire([(160, 110 + 0), (190, 110)], "w5"); wire([(250, 110), (640, 110)], "w5")
    wire([(160, 215), (640, 215)], "w0")
    wire([(330, 110), (330, 150)], "w5"); wire([(330, 175), (330, 215)], "w0")
    box(312, 150, 36, 25, "al"); d.text(356, 160, "1000 µF", "n", "start"); d.text(356, 174, "10 V, + up", "n", "start")
    box(640, 90, 140, 170, "sv")
    d.add('<style>.wt{font:12px Arial,sans-serif;fill:#fff}</style>')
    for y, t in ((114, "V+ (red)"), (219, "GND (brown)"), (249, "signal (orange)")):
        d.add(f'<text class="wt" x="652" y="{y}">{t}</text>')
    d.add('<text class="wt" x="740" y="165" text-anchor="middle">servo</text>')
    box(400, 280, 170, 110, "pcb"); d.text(485, 335, "ESP32 or D1 mini", "t")
    wire([(440, 110), (440, 280)], "w5"); d.text(436, 296, "5V / VIN", "n", "start")
    wire([(520, 215), (520, 280)], "w0"); d.text(520, 296, "GND", "n", "start")
    wire([(570, 320), (610, 320), (610, 245), (640, 245)], "ws"); d.text(578, 338, "GPIO13 (ESP32) or D5 (D1 mini)", "n", "start")
    wire([(400, 350), (250, 350)], "ws"); box(200, 338, 50, 24, "psu"); d.text(225, 354, "button", "n")
    d.text(262, 342, "GPIO27 or D6", "n", "start")
    wire([(200, 350), (175, 350), (175, 215)], "w0")
    for x, y, c in ((330, 110, "#c0392b"), (440, 110, "#c0392b"), (330, 215, "#222"), (520, 215, "#222"), (175, 215, "#222")):
        d.add(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
    d.text(20, 415, "Red 5 V, black ground, orange 3.3 V signal. Wires cross without joining unless there is a dot.", "n", "start")
    d.save(os.path.join(OUT, "shutter-wiring.svg"), "Shutter wiring", EXTRA)


def report():
    print(f"box {frac(OW)} x {frac(OH)} outside, {frac(IW)} x {frac(IH)} inside, {frac(BOX_D)} deep")
    print(f"{N} slats at {PITCH:.3f} pitch, lean {math.degrees(TH):.1f} deg, travel {TRAVEL:.1f} deg, lap {LAP:.3f}, drive slat {DRIVE + 1}")
    print("pivot heights above sill board:", ", ".join(frac(p) for p in PIVOTS))
    print(f"stop strip face {STRIP_X:.3f} from pivot line")
    print("cut list (T x W x L, qty):")
    for n, q, t, w, l in (("stile", 2, BOARD, BOX_D, IH), ("head, sill", 2, BOARD, BOX_D, OW), ("slat", N, SLAT_T, SLAT_W, SLAT_L),
                          ("tilt bar", 1, BAR_D, BAR_W, BAR_L), ("stop strip", 2, STRIP_D, STRIP_H, IW), ("cleat", 2, .75, 1.5, OW - 2)):
        print(f"  {n}: {q} @ {frac(t)} x {frac(w)} x {frac(l)}")
    print(f"slats {N * slat_lb:.1f} lb, bar {bar_lb:.2f} lb; torque est {T_EST:.1f} kg.cm (bar {T_bar*1.152:.2f}, pins {T_pins*1.152:.2f}, pile {T_pile*1.152:.2f}), x{MARGIN:.0f} = {T_NEED:.1f} vs stall {SERVO_STALL}")
    print(f"drive: shaft {SHAFT_L:.1f} mm, standoff {STANDOFF:.0f} mm, {STANDOFF + EARS_ABOVE:.0f} mm beside the box; pile strip {2 * IH / 12:.1f} ft, gasket {2 * (OW + OH) / 12:.1f} ft")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    front(); section(); lap(); drive(); wiring(); report()
