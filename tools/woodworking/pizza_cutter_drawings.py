#!/usr/bin/env python3
"""SVG drawings for the Pizza Wheel Cutter plan.

Usage: python3 tools/woodworking/pizza_cutter_drawings.py
Writes public/static/woodworking/pizza-cutter-{overview,details,template}.svg and prints the
numbers the page quotes. Inches throughout.

1:1 paper template (handle outline and the two arms):
  python3 tools/woodworking/print_tiles.py public/static/woodworking/pizza-cutter-template.svg --ppi 40 --grid

The wheel is a bought 4 in replacement. Its bore and thickness are not published on any listing
I found, so BORE and WHEEL_T are (est.) until the wheel is measured; edit and re-run.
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
    return s


# ---- the bought wheel (est. until measured) ---------------------------------------------
WHEEL_D = 4.0
WHEEL_T = 0.040          # plain stainless wheel, flat
BORE = 0.250             # measure it; the axle follows

# ---- yoke: two flat arms with a spacer between them, buried in the handle -----------------
ARM_T = 1 / 8
ARM_W = 1 / 2
SIDE_CLR = 0.010         # per side, between wheel and arm
GAP = WHEEL_T + 2 * SIDE_CLR
TANG_T = 2 * ARM_T + GAP           # the stack that goes into the handle: arm, spacer, arm
MORT_DEEP = 1.0
RIM_CLR = 0.10           # wheel rim to handle end face, along the axis, beyond its corner
AXLE_D = BORE - 0.005    # a snug barrel the wheel spins on
PIN_D = 1 / 8            # cross pin through the handle and the tang
PIN_AT = 0.5             # from the handle's end face

# ---- handle (chosen) ---------------------------------------------------------------------
HANDLE_L = 5.5
END_D = 7 / 8
STATIONS = [(0.0, 0.60), (0.30, 0.86), (1.5, 1.00), (3.0, 1.00), (4.5, 0.93), (5.5, END_D)]

# ---- derived -----------------------------------------------------------------------------
R = WHEEL_D / 2
AX = math.sqrt((R + RIM_CLR) ** 2 - (END_D / 2) ** 2)    # handle end face to the axle centre
ARM_L = MORT_DEEP + AX + ARM_W / 2
OVERALL = HANDLE_L + AX + R
BARREL = TANG_T                                           # axle length across the two arms and the gap


def handle_dia(x):
    for (x0, d0), (x1, d1) in zip(STATIONS, STATIONS[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return d0 + (d1 - d0) * (1 - math.cos(math.pi * t)) / 2
    raise ValueError(x)


def checks():
    # the wheel's rim stays clear of the handle's end corner
    corner = math.hypot(AX, END_D / 2)
    assert corner >= R + RIM_CLR - 1e-9, "wheel would hit the handle"
    # the mortise leaves wood: the tang's corner against the handle's skin at the end face
    diag = math.hypot(ARM_W / 2, TANG_T / 2)
    wall = END_D / 2 - diag
    assert wall >= 0.12, f"only {wall:.3f} in of wood round the tang"
    # axle: wall of arm round the hole, and the barrel is shorter than the arms' spread allows
    assert (ARM_W - AXLE_D) / 2 >= 0.1, "arm too narrow for the axle"
    assert BORE < WHEEL_D / 4, "bore is suspiciously large"
    # the cross pin sits inside the buried part, clear of the mortise end
    assert PIN_AT + PIN_D / 2 < MORT_DEEP - 0.2
    return wall


STYLE_EXTRA = """
<style>
  .steel{fill:#cfd5db;stroke:#4d5560;stroke-width:1.3}
  .wheel{fill:#eef1f4;stroke:#4d5560;stroke-width:1.5}
  .cut{fill:none;stroke:#c0392b;stroke-width:1.4}
  .cutpoly{fill:none;stroke:#1c1c1c;stroke-width:1.6}
  .thin{fill:none;stroke:#555;stroke-width:.9}
  .cl{stroke:#999;stroke-width:.8;stroke-dasharray:8 3 2 3}
  .epoxy{fill:#f0e6a8;stroke:#a89a40;stroke-width:.8}
  .pin{fill:#8a6a2a;stroke:#4a3320;stroke-width:1}
</style>
"""


def handle_poly(cy):
    xs = [i * HANDLE_L / 160 for i in range(161)]
    return ([(x, cy - handle_dia(x) / 2) for x in xs] + [(x, cy + handle_dia(x) / 2) for x in reversed(xs)])


def overview(path):
    s = 40
    pad = 75
    d = Drawing(int(OVERALL * s + 2 * pad), 330, pad, 0, s=s)
    cy = 4.0
    xa = HANDLE_L + AX                    # axle
    d.add(f'<circle class="wheel" cx="{d.x(xa):.1f}" cy="{d.y(cy):.1f}" r="{R * s:.1f}"/>')
    d.poly(handle_poly(cy), "wood")
    # near arm, rounded at the axle end
    x0 = HANDLE_L
    d.add(f'<path class="steel" d="M{d.x(x0):.1f},{d.y(cy - ARM_W / 2):.1f} L{d.x(xa):.1f},{d.y(cy - ARM_W / 2):.1f} '
          f'A{ARM_W / 2 * s:.1f},{ARM_W / 2 * s:.1f} 0 0 1 {d.x(xa):.1f},{d.y(cy + ARM_W / 2):.1f} '
          f'L{d.x(x0):.1f},{d.y(cy + ARM_W / 2):.1f} Z"/>')
    d.add(f'<circle class="pin" cx="{d.x(xa):.1f}" cy="{d.y(cy):.1f}" r="{AXLE_D / 2 * s + 1.5:.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(cy):.1f}" x2="{d.x(OVERALL + 0.3):.1f}" y2="{d.y(cy):.1f}"/>')
    top = d.y(cy - R) - 14
    d.dim_h(0, HANDLE_L, top, f"handle {frac(HANDLE_L)}", pyo=d.y(cy - 0.5))
    d.dim_h(HANDLE_L, xa, top, f"{AX:.2f}″", pyo=d.y(cy - 0.5))
    d.dim_h(xa, xa + R, top, f"{frac(R)}", pyo=d.y(cy - R + 0.1))
    bot = d.y(cy + R) + 26
    d.dim_h(0, OVERALL, bot, f"overall {OVERALL:.1f}″", pyo=d.y(cy + R) + 4, below=True)
    d.dim_v(cy - R, cy + R, d.x(xa + R) + 18, f"wheel ø{frac(WHEEL_D)}", left=False)
    for x, dia in STATIONS[1:-1]:
        px = d.x(x)
        d.add(f'<line class="ext" x1="{px:.1f}" y1="{d.y(cy + dia / 2):.1f}" x2="{px:.1f}" y2="{d.y(cy + 0.85):.1f}"/>')
        d.text(px, d.y(cy + 0.85) + 12, f"ø{frac(dia)}", "n")
        d.text(px, d.y(cy + 0.85) + 25, f"{frac(x)}", "n")
    d.text(d.x(0) - 8, d.y(cy + 0.85) + 12, "dia.", "n", "end")
    d.text(d.x(0) - 8, d.y(cy + 0.85) + 25, "from butt", "n", "end")
    d.text(pad, 22, "Pizza wheel cutter, side view (1 in = 40 px)", "h", "start")
    d.save(path, "Pizza wheel cutter in side view: a turned wood handle, two flat steel arms and a 4 inch wheel on a screw axle", STYLE_EXTRA)


def details(path):
    s = 100
    d = Drawing(1060, 520, 50, 0, s=s)
    cy = 2.4                                # plan view: wheel plane runs along the axis
    x_end = 2.4                             # handle end face
    # handle, cut short at the left
    d.poly([(0.0, cy - handle_dia(HANDLE_L - x_end) / 2), (x_end, cy - END_D / 2),
            (x_end, cy + END_D / 2), (0.0, cy + handle_dia(HANDLE_L - x_end) / 2)], "wood")
    # mortise, filled with epoxy, tang inside
    d.rect(x_end - MORT_DEEP, cy - TANG_T / 2 - 0.01, x_end, cy + TANG_T / 2 + 0.01, "epoxy")
    xa = x_end + AX if AX < 1.3 else x_end + 1.3     # the view is cut short: the arms run on to the axle
    cut = AX > 1.3
    arm_end = xa + ARM_W / 2 if not cut else xa
    for sg in (-1, 1):
        y0 = cy + sg * (GAP / 2 + ARM_T / 2)
        d.rect(x_end - MORT_DEEP, y0 - ARM_T / 2, arm_end, y0 + ARM_T / 2, "steel")
    d.rect(x_end - MORT_DEEP, cy - GAP / 2, x_end, cy + GAP / 2, "steel")          # the spacer
    # cross pin
    d.add(f'<rect class="pin" x="{d.x(x_end - PIN_AT - PIN_D / 2):.1f}" y="{d.y(cy - 0.62):.1f}" width="{PIN_D * s:.1f}" height="{1.24 * s:.1f}"/>')
    # wheel edge between the arms, then a break line
    d.rect(x_end, cy - WHEEL_T / 2, arm_end, cy + WHEEL_T / 2, "wheel")
    d.add(f'<line class="cl" x1="{d.x(-0.1):.1f}" y1="{d.y(cy):.1f}" x2="{d.x(arm_end + 0.1):.1f}" y2="{d.y(cy):.1f}"/>')
    d.dim_h(x_end - MORT_DEEP, x_end, d.y(cy + 0.9), f"mortise {frac(MORT_DEEP)} deep", pyo=d.y(cy + 0.4), below=True)
    d.dim_v(cy - TANG_T / 2, cy + TANG_T / 2, d.x(x_end + 0.55), "", pxo=d.x(x_end))
    d.text(d.x(x_end + 0.55) + 8, d.y(cy) - 40, f"tang {TANG_T:.3f}″ thick", "t", "start")
    d.text(d.x(x_end + 0.55) + 8, d.y(cy) - 24, f"{frac(ARM_T)} arm + {GAP:.3f}″ spacer + {frac(ARM_T)} arm", "n", "start")
    d.leader(d.x(x_end - PIN_AT), d.y(cy - 0.62), d.x(x_end - PIN_AT) - 30, d.y(cy) - 150, f"ø{frac(PIN_D)} cross pin, {frac(PIN_AT)} from the end face", anchor="start")
    d.leader(d.x(x_end + 0.3), d.y(cy + WHEEL_T / 2), d.x(x_end + 0.3), d.y(cy) + 150, f"wheel edge, {WHEEL_T:.3f}″ plate, {SIDE_CLR:.3f}″ clear each side", anchor="start")
    d.text(50, 24, "Handle end and yoke, seen from above, looking down on the wheel's edge (1 in = 100 px)", "h", "start")
    note = "Axle is a stainless Chicago screw, barrel " + f"{BARREL:.3f}″" + f" long, ø{AXLE_D:.3f}″: through both arms and the wheel's bore."
    d.text(50, 490, note, "n", "start")
    d.text(50, 506, "The arms run on to the axle, " + f"{AX:.2f}″" + " from the end face; the drawing stops short.", "n", "start")
    d.save(path, "Handle end in plan: a mortise holding a tang made of two steel arms and a spacer, a cross pin, and the wheel edge between the arms", STYLE_EXTRA)


def template(path):
    s = 40
    d = Drawing(int(max(HANDLE_L, ARM_L) * s + 100), int(5.2 * s + 40), 40, 0, s=s)
    cy = 2.0
    d.poly(handle_poly(cy + 0.5), "cutpoly")
    for x, dia in STATIONS:
        anc = "end" if x == 0.0 else "start" if x == 0.30 else "middle"
        off = -3 if anc == "end" else 3 if anc == "start" else 0
        d.add(f'<line class="thin" x1="{d.x(x):.1f}" y1="{d.y(cy + 0.5 - 0.62):.1f}" x2="{d.x(x):.1f}" y2="{d.y(cy + 0.5 + 0.62):.1f}"/>')
        d.text(d.x(x) + off, d.y(cy + 0.5 - 0.7), f"{frac(x)}", "n", anc)
        d.text(d.x(x) + off, d.y(cy + 0.5 + 0.85), f"ø{frac(dia)}", "n", anc)
    # mortise outline on the end face
    d.rect(HANDLE_L - MORT_DEEP, cy + 0.5 - TANG_T / 2, HANDLE_L, cy + 0.5 + TANG_T / 2, "thin")
    # arm, rounded at the axle end, holes for the pin and axle
    ya = cy + 2.7
    xa = ARM_L - ARM_W / 2
    d.add(f'<path class="cutpoly" d="M{d.x(0):.1f},{d.y(ya - ARM_W / 2):.1f} L{d.x(xa):.1f},{d.y(ya - ARM_W / 2):.1f} '
          f'A{ARM_W / 2 * s:.1f},{ARM_W / 2 * s:.1f} 0 0 1 {d.x(xa):.1f},{d.y(ya + ARM_W / 2):.1f} '
          f'L{d.x(0):.1f},{d.y(ya + ARM_W / 2):.1f} Z"/>')
    for hx, hd in ((MORT_DEEP - PIN_AT, PIN_D), (xa, AXLE_D)):
        d.add(f'<circle class="cut" cx="{d.x(hx):.1f}" cy="{d.y(ya):.1f}" r="{hd / 2 * s:.1f}"/>')
    d.text(d.x(0), d.y(ya - 0.45), f"arm, cut two: {frac(ARM_T)} × {frac(ARM_W)} × {ARM_L:.2f}″", "n", "start")
    d.text(d.x(0), d.y(ya + 0.62), f"pin hole ø{frac(PIN_D)} at {frac(MORT_DEEP - PIN_AT)} from the buried end", "n", "start")
    d.text(d.x(0), d.y(ya + 0.62) + 14, f"axle hole ø{AXLE_D:.3f}″ at {ARM_L - ARM_W / 2:.2f}″", "n", "start")
    d.text(40, 24, "Pizza cutter, full size", "h", "start")
    d.text(40, 42, "Black: turn and cut to this. Print at 100 %.", "n", "start")
    d.save(path, "Full-size template: handle profile with stations, and the steel arm with its holes", STYLE_EXTRA)


def main():
    wall = checks()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    overview(os.path.join(out, "pizza-cutter-overview.svg"))
    details(os.path.join(out, "pizza-cutter-details.svg"))
    template(os.path.join(out, "pizza-cutter-template.svg"))
    print(f"overall {OVERALL:.2f} in; handle {HANDLE_L}; end face to axle {AX:.3f}; wheel dia {WHEEL_D}")
    print(f"gap between arms {GAP:.3f}; tang {TANG_T:.3f} x {ARM_W}; mortise {TANG_T + 0.02:.3f} wide, {MORT_DEEP} deep")
    print(f"arm length {ARM_L:.3f}; axle dia {AXLE_D:.3f}; barrel {BARREL:.3f}; wood left round tang at the end face {wall:.3f}")


if __name__ == "__main__":
    main()
