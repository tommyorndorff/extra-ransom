#!/usr/bin/env python3
"""Cork grip templates and the gluing-jig / Sherline turning drawings.

Usage: python3 tools/woodworking/cork_grip_drawings.py
Writes public/static/rod-tools/cork-grips/*.svg and prints the station tables
used on the cork-grips pages. All geometry is in inches, stations measured from
the FRONT (winding-check) end. 1:1 templates are 96 px per inch.

Tags: diameters come from the source named in each shape; station POSITIONS are
estimates (no seller publishes them); the curve between points is interpolation.
"""
import os
from modern_craftsman_drawings import Drawing, STYLE, frac

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "static", "rod-tools", "cork-grips")

S = 96  # px per inch for 1:1 templates
RING_OD, RING_T, BORE = 1.25, 0.5, 0.25

# (position fraction of length, diameter)
SHAPES = {
    "ritz": {
        "name": "Ritz", "length": 6.5,
        "points": [(0, 1.090), (1, 0.900)],
        "source": "straight taper; diameters (est.) from a photo, taking the length as 6.5 in",
    },
    "full-wells": {
        "name": "Full wells", "length": 7.0,
        "points": [(0, 1.040), (0.19, 0.890), (0.46, 0.990), (0.77, 0.900), (1, 1.100)],
        "source": "diameters: Custom Fly Rod Crafters drawing; positions (est.)",
    },
    "snub-nose-half-wells": {
        "name": "Snub-nose half wells (Sage style)", "length": 6.5,
        "points": [(0, 0.930), (0.12, 0.820), (0.49, 0.940), (0.85, 0.900), (1, 1.060)],
        "source": "diameters: Custom Fly Rod Crafters drawing; positions (est.)",
    },
    "western": {
        "name": "Western (reverse half wells)", "length": 7.0,
        "points": [(0, 0.675), (0.40, 0.935), (0.70, 0.875), (1, 1.100)],
        "source": "diameters: Custom Fly Rod Crafters drawing; positions (est.)",
    },
}

# Trout spey grips (Rod 006) and a single-hand fighting butt (Rod 004). Kept out
# of SHAPES: the sanding blocks and caliper iterate SHAPES, and an 11 in grip
# fits neither a 9 in paper strip nor a 220 mm bed.
SPEY_SHAPES = {
    "spey-fore": {
        "name": "Trout spey fore grip", "length": 11.0,
        "points": [(0, 0.720), (0.15, 1.000), (0.55, 1.050), (1, 1.130)],
        "source": "diameters: Pacific Bay 11.5 in switch drawing; positions and 11 in length (est.)",
        "ends": ("FRONT (winding check)", "REAR (reel seat)"),
    },
    "spey-rear": {
        "name": "Trout spey rear grip with knob", "length": 4.75,
        "points": [(0, 1.000), (0.55, 1.030), (0.90, 1.350), (1, 1.200)],
        "source": "1.00 front, 1.35 knob: Pacific Bay; positions, waist and end (est.)",
        "ends": ("FRONT (reel seat)", "REAR (knob)"),
    },
    "fighting-butt": {
        "name": "Fighting butt", "length": 1.5,
        "points": [(0, 0.900), (0.65, 1.200), (1, 1.050)],
        "source": "all diameters and positions (est.); no published drawing used",
        "ends": ("FRONT (reel seat)", "REAR (butt)"),
    },
}
KNOB_RING_OD = 1.5               # the rear grip's knob is fatter than a 1-1/4 in ring
SPEY_ROD_L = 15.0                # shortest 1/4-20 rod (whole inches) for the fore grip

# gluing / turning hardware (chosen)
ROD_D, ROD_L, ROD_THREAD = 0.25, 12.0, 12.0   # 1/4-20 threaded rod, threaded its whole length
PLATEN_D, PLATEN_T = 1.75, 0.5
SPRING_L = 1.5
NUT_T, WASHER_T = 0.22, 0.065
SHERLINE_CENTERS = 17.0          # Sherline 4400, sherline.com
SHERLINE_CARRIAGE_SWING = 1.75   # sherline.com
CHUCK_PROJ, TAIL_PROJ = 2.5, 2.5  # est.: measure yours
CHUCK_GRIP = 0.75


def _slopes(xs, ys):
    """Flat tangents at every high/low point, mean secant elsewhere (no overshoot)."""
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    m = [d[0]]
    for i in range(1, len(d)):
        m.append(0 if d[i - 1] * d[i] <= 0 else 2 / (1 / d[i - 1] + 1 / d[i]))
    m.append(d[-1])
    return m


def diameter(shape, x):
    L = shape["length"]
    xs = [p * L for p, _ in shape["points"]]
    ys = [d for _, d in shape["points"]]
    m = _slopes(xs, ys)
    i = next((k for k in range(len(xs) - 1) if x <= xs[k + 1]), len(xs) - 2)
    h = xs[i + 1] - xs[i]
    t = (x - xs[i]) / h
    return ((2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * h * m[i]
            + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * h * m[i + 1])


def profile(shape, n=200):
    L = shape["length"]
    return [(L * i / n, diameter(shape, L * i / n)) for i in range(n + 1)]


def stations(shape):
    L = shape["length"]
    xs = [i * 0.5 for i in range(int(L / 0.5) + 1)]
    if xs[-1] < L:
        xs.append(L)
    return [(x, diameter(shape, x)) for x in xs]


def svg(d, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{d.w}" height="{d.h}" '
            f'viewBox="0 0 {d.w} {d.h}" role="img" aria-label="{title}">{STYLE}'
            f'<rect class="bg" width="{d.w}" height="{d.h}"/>' + "".join(d.p) + "</svg>\n")


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def template(key):
    """Full outline with diameters, then a cut-out gauge."""
    spey = key in SPEY_SHAPES
    sh = SPEY_SHAPES[key] if spey else SHAPES[key]
    L, prof = sh["length"], profile(sh)
    W = max(7.8, L + 0.9) if spey else 7.8
    ox = (W - L) / 2 * S
    # fatter grips push the labels and the gauge down; zero for SHAPES
    bump = max(0, max(v for _, v in prof) / 2 - 0.55) if spey else 0
    deeper = 0.1 if spey else 0
    d = Drawing(int(W * S), int((5.0 + bump + deeper) * S), ox, (1.55 + bump) * S, s=S)
    d.text(d.w / 2, 24, f'{sh["name"]}: {frac(L)} long, 1:1 (print at 100%)', "h")
    d.text(d.w / 2, 42, sh["source"], "n")
    d.poly([(x, -v / 2) for x, v in prof] + [(x, v / 2) for x, v in reversed(prof)], "wood")
    d.line(-0.15, 0, L + 0.15, 0, "hid")
    for i, (p, v) in enumerate(sh["points"]):
        x = p * L
        d.line(x, -v / 2 - 0.12, x, v / 2 + 0.12, "dim")
        d.text(d.x(x), d.y(-0.78 - bump), f"⌀{v:.3f}", "t")
        d.text(d.x(x), d.y(0.82 + bump), f"{x:.2f}″", "n")
    front, rear = sh.get("ends", ("FRONT (winding check)", "REAR (reel seat)"))
    short = L < 3     # end labels would collide, so they read outward
    d.text(ox, d.y(1.02 + bump), front, "n", "end" if short else "start")
    d.text(d.x(L), d.y(1.02 + bump), rear, "n", "start" if short else "end")
    # female half-profile gauge: flat datum edge at the top, cut along the curve
    top, depth = 1.55 + bump, 0.95 + deeper   # gauge: centre line sits `depth` below its top edge
    d.poly([(-0.25, top), (L + 0.25, top), (L + 0.25, top + depth), (L, top + depth)]
           + [(x, top + depth - v / 2) for x, v in reversed(prof)]
           + [(0, top + depth), (-0.25, top + depth)], "spacer")
    for x, v in stations(sh):
        d.line(x, top, x, top + 0.1, "dim")
        d.text(d.x(x), d.y(top + 0.24), f"{x:g}", "n")
    d.text(d.w / 2, d.y(top + depth) + 18,
           "Gauge: glue to card or 1/16″ ply, cut on the curve. Ticks are inches from the front end.", "n")
    bar = 3.0 + bump + deeper
    d.line(0, bar, 1, bar, "floor")
    d.text(d.x(0.5), d.y(bar) - 6, "1″ check", "n")
    write(f"{key}-template.svg", svg(d, f'{sh["name"]} cork grip template'))


def comparison():
    s = 72
    d = Drawing(int(9 * s), int(7.6 * s), 1.0 * s, 0, s=s)
    d.text(d.w / 2, 24, "The four shapes, same scale (front at left)", "h")
    for i, key in enumerate(SHAPES):
        sh, cy = SHAPES[key], 1.3 + i * 1.7
        prof = profile(sh)
        d.poly([(x, cy - v / 2) for x, v in prof] + [(x, cy + v / 2) for x, v in reversed(prof)], "wood")
        d.line(-0.15, cy, sh["length"] + 0.15, cy, "hid")
        d.text(d.x(0), d.y(cy - 0.7), f'{sh["name"]}, {frac(sh["length"])}', "t", "start")
    write("grip-shapes.svg", svg(d, "Ritz, full wells, snub-nose half wells and Western grips compared"))


def glue_jig():
    s = 72
    L = 7.0
    d = Drawing(int(13 * s), int(4.6 * s), 0.5 * s, 2.0 * s, s=s)
    d.text(d.w / 2, 24, "Gluing jig: ¼-20 threaded rod, two platens, spring take-up", "h")
    d.rect(0, -ROD_D / 2, ROD_L, ROD_D / 2, "spacer")
    x0 = 1.0
    d.rect(x0 - NUT_T, -0.22, x0, 0.22, "pull")
    d.rect(x0, -PLATEN_D / 2, x0 + PLATEN_T, PLATEN_D / 2, "leg")
    c0 = x0 + PLATEN_T
    for i in range(int(L / RING_T)):
        d.rect(c0 + i * RING_T, -RING_OD / 2, c0 + (i + 1) * RING_T, RING_OD / 2, "wood")
    c1 = c0 + L
    d.rect(c1, -PLATEN_D / 2, c1 + PLATEN_T, PLATEN_D / 2, "leg")
    sp0, sp1 = c1 + PLATEN_T + WASHER_T, c1 + PLATEN_T + WASHER_T + SPRING_L
    for i in range(10):
        a, b = sp0 + SPRING_L * i / 10, sp0 + SPRING_L * (i + 1) / 10
        d.line(a, -0.3 if i % 2 == 0 else 0.3, b, 0.3 if i % 2 == 0 else -0.3, "dim")
    d.rect(sp1 + WASHER_T, -0.22, sp1 + WASHER_T + NUT_T, 0.22, "pull")
    assert sp1 + WASHER_T + NUT_T <= ROD_L, "stack does not fit on the rod"
    assert sp1 + WASHER_T >= ROD_L - ROD_THREAD, "nut is not fully on the thread"
    d.dim_h(0, ROD_L, d.y(1.7), f"rod {frac(ROD_L)}, ¼-20 threaded rod", d.y(0.2), below=True)
    d.dim_h(c0, c1, d.y(-1.25), f"cork {frac(L)} = 14 rings", d.y(-0.65))
    d.text(d.x(x0 + PLATEN_T / 2), d.y(1.15), "platen", "n")
    d.text(d.x((sp0 + sp1) / 2), d.y(1.15), "spring", "n")
    write("glue-jig.svg", svg(d, "Cork ring gluing jig"))


def sherline():
    s = 48
    d = Drawing(int(22 * s), int(6.6 * s), 2.5 * s, 2.6 * s, s=s)
    d.text(d.w / 2, 24, "Turning set-up on a Sherline 4400 (17″ between centres)", "h")
    d.rect(-1.8, 1.5, SHERLINE_CENTERS + 1.8, 2.3, "spacer")                 # bed
    d.rect(-1.8, -1.2, 0, 1.5, "leg")                                         # headstock
    d.rect(0, -0.9, CHUCK_PROJ, 0.9, "shelf")                                 # chuck
    mx0 = CHUCK_PROJ - CHUCK_GRIP
    mx1 = mx0 + ROD_L
    tail = mx1 + TAIL_PROJ
    assert tail <= SHERLINE_CENTERS, "mandrel does not fit the 4400"
    assert RING_OD < SHERLINE_CARRIAGE_SWING and PLATEN_D <= SHERLINE_CARRIAGE_SWING
    d.rect(mx0, -ROD_D / 2, mx1, ROD_D / 2, "spacer")
    g0 = CHUCK_PROJ + 1.75
    sh = SHAPES["full-wells"]
    assert g0 + sh["length"] + 0.75 <= mx1, "grip does not fit on the mandrel"
    prof = profile(sh)
    # front of the grip at the tailstock end
    d.poly([(g0 + sh["length"] - x, -v / 2) for x, v in prof]
           + [(g0 + sh["length"] - x, v / 2) for x, v in reversed(prof)], "wood")
    for x in (g0 - NUT_T, g0 + sh["length"]):
        d.rect(x, -0.22, x + NUT_T, 0.22, "pull")
    d.poly([(mx1, 0), (mx1 + 0.45, -0.3), (mx1 + 0.45, 0.3)], "pull")         # live centre
    d.rect(mx1 + 0.45, -0.4, tail, 0.4, "shelf")
    d.rect(tail, -1.0, tail + 2.0, 1.5, "leg")                                # tailstock
    d.dim_h(0, CHUCK_PROJ, d.y(-1.6), "chuck (est.)", d.y(-0.9))
    d.dim_h(g0, g0 + sh["length"], d.y(-1.6), f'grip {frac(sh["length"])}', d.y(-0.6))
    d.dim_h(mx1, tail, d.y(-1.6), "centre (est.)", d.y(-0.4))
    d.dim_h(0, tail, d.y(3.0), f"{tail:.2f}″ used of {SHERLINE_CENTERS:g}″", d.y(2.3), below=True)
    write("sherline-setup.svg", svg(d, "Cork grip on a mandrel between a Sherline chuck and live centre"))
    return tail


def rod_needed(length):
    """Threaded rod used in the glue-up, as drawn in glue_jig()."""
    return 1.0 + 2 * PLATEN_T + length + 2 * WASHER_T + SPRING_L + NUT_T

def spey():
    """Templates and hardware checks for the spey grips and fighting butt."""
    for key, sh in SPEY_SHAPES.items():
        xs = [p for p, _ in sh["points"]]
        od = KNOB_RING_OD if key == "spey-rear" else RING_OD
        assert xs == sorted(xs) and xs[0] == 0 and xs[-1] == 1
        assert all(BORE + 0.25 < v < od for _, v in profile(sh)), key
        assert od <= PLATEN_D and od < SHERLINE_CARRIAGE_SWING
        for p, v in sh["points"]:
            assert abs(diameter(sh, p * sh["length"]) - v) < 1e-9
        template(key)
        print(f'\n{sh["name"]} ({sh["length"]}″), glue-up rod {rod_needed(sh["length"]):.2f}″')
        print("  " + " | ".join(f"{x:g}: {v:.2f}" for x, v in stations(sh)))
    fore = SPEY_SHAPES["spey-fore"]["length"]
    assert rod_needed(fore) > ROD_L, "the page says the 12 in rod is too short"
    assert rod_needed(fore) <= SPEY_ROD_L
    assert all(rod_needed(SPEY_SHAPES[k]["length"]) <= ROD_L for k in ("spey-rear", "fighting-butt"))
    # turning: washer and nut each end, between the chuck face and the live centre
    stack = fore + 2 * (NUT_T + WASHER_T)
    room = SHERLINE_CENTERS - CHUCK_PROJ - TAIL_PROJ
    assert stack <= room, "fore grip does not fit the 4400"
    print(f"\nFore grip on the 4400: {stack:.2f}″ of {room:g}″ past the chuck; "
          f"at least {SPEY_ROD_L - room:g}″ of a {SPEY_ROD_L:g}″ rod goes into the spindle")

def main():
    for key, sh in SHAPES.items():
        xs = [p for p, _ in sh["points"]]
        assert xs == sorted(xs) and xs[0] == 0 and xs[-1] == 1
        assert all(BORE + 0.25 < v < RING_OD for _, v in profile(sh)), key
        for p, v in sh["points"]:
            assert abs(diameter(sh, p * sh["length"]) - v) < 1e-9
        template(key)
        print(f'\n{sh["name"]} ({sh["length"]}″)')
        print("  " + " | ".join(f"{x:g}: {v:.2f}" for x, v in stations(sh)))
    spey()
    comparison()
    glue_jig()
    print(f"\nSherline 4400 length used: {sherline():.2f} of {SHERLINE_CENTERS}")


if __name__ == "__main__":
    main()
