#!/usr/bin/env python3
"""Drawings for the curly maple pickleball paddle
(src/content/docs/docs/woodworking/projects/pickleball-paddle.md).

Usage: python3 tools/woodworking/pickleball_paddle_drawings.py
Writes public/static/woodworking/pickleball-paddle-{face,plan,section,handle,template}.svg
and prints the numbers the page quotes.

Geometry is in inches: u runs along the paddle from the butt (0) to the tip, v across it
from the centreline. The printed core's numbers (cell, wall, rim) are in mm because the
printer is. public/static/woodworking-3d/generate_paddle_stls.py repeats these constants in
mm and checks them against this script, so change both and run both.

For the 1:1 paper template:
  python3 tools/woodworking/print_tiles.py public/static/woodworking/pickleball-paddle-template.svg --ppi 40 --grid
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
MM = 1 / 25.4

# -- outline (chosen; the rule is length + width <= 24 in and length <= 17 in) -------------
L = 16.0                  # overall length
W = 7.75                  # overall width
HANDLE_L = 5.25           # butt to the head's bottom edge
HANDLE_W = 1.25           # bare wood handle, across
R_TIP = 2.5               # head corner radius at the tip
R_SHOULDER = 1.75         # head corner radius at the handle end
R_NECK = 0.75             # concave fillet from the handle into the head's bottom edge

# -- printed core (mm) -------------------------------------------------------------------
CORE_T_MM = 12.7          # 1/2 in
CELL_MM = 10.0            # hex cell, flat to flat, wall centre to wall centre
WALL_MM = 0.45            # one extrusion line
RIM_MM = 1.6              # solid wall round the head and round the tongue pocket
SEAM_IN = 2.75            # nominal splice line above the head's bottom edge

# -- tongue (the wooden spine of the handle, as thick as the core) --------------------------
TONGUE_D = 2.25           # how far it runs into the head
TONGUE_TIP_W = 1.0        # width at its rounded tip
TONGUE_W0 = HANDLE_W + 2 * R_NECK    # 2 3/4: its width at the head's bottom edge (derived)
WINDOW = (0.5, 4.0, 0.75)            # lightening slot in the handle: from, to, width

# -- skins and handle build-up -------------------------------------------------------------
SKIN_T_MM = 1.0           # veneer 0.8 (1/32 in) + glass and epoxy (est.)
SCALE_T = 0.25            # each hardwood scale
SCALE_L = HANDLE_L - R_NECK          # 4 1/2: scales stop where the neck fillet starts
SCALE_RAMP = 0.5          # the scale's last half inch ramps down to the face
CHAMFER = 5 / 16          # octagon chamfer, measured along each face
WRAP = (0.5, 4.0)         # leather wrap from, to
WRAP_T_MM = 1.5           # leather replacement grip (est.)
GRIP_TARGET = 4.25        # wrapped circumference aimed for

HANDLE_T = CORE_T_MM * MM + 2 * SKIN_T_MM * MM + 2 * SCALE_T
U0 = HANDLE_L
HW = HANDLE_W / 2


def arc(cx, cy, r, a0, a1, n=18):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mirror(pts):
    return pts + [(u, -v) for u, v in reversed(pts)]


def head_half():
    """Head edge from the handle-end shoulder round to the tip, on the v < 0 side."""
    return (arc(U0 + R_SHOULDER, -(W / 2 - R_SHOULDER), R_SHOULDER, 180, 270)
            + arc(L - R_TIP, -(W / 2 - R_TIP), R_TIP, 270, 360))


def outline():
    """Whole paddle: handle, neck fillets and head."""
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + head_half())


def head():
    """The head alone: what the printed core fills."""
    return mirror(head_half())


def tongue_in_head():
    return mirror([(U0, -TONGUE_W0 / 2), (U0 + TONGUE_D - TONGUE_TIP_W / 2, -TONGUE_TIP_W / 2)]
                  + arc(U0 + TONGUE_D - TONGUE_TIP_W / 2, 0, TONGUE_TIP_W / 2, -90, 0, 9))


def tongue():
    """The whole wooden tongue: handle, neck fillets and the part inside the head."""
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0)
                  + [(U0 + TONGUE_D - TONGUE_TIP_W / 2, -TONGUE_TIP_W / 2)]
                  + arc(U0 + TONGUE_D - TONGUE_TIP_W / 2, 0, TONGUE_TIP_W / 2, -90, 0, 9))


def area(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


# hex grid: pointy ends along u, rows across v. The splice follows the zigzag between two rows.
S_IN = CELL_MM * MM
RC = S_IN / math.sqrt(3)                 # hex corner radius
ROW = 1.5 * RC                           # row pitch along u
U_SEAM = U0 + SEAM_IN                    # mean line of the zigzag


def seam_zigzag():
    """Splice line across the head: corners alternate RC/4 either side of U_SEAM."""
    n = int(W / S_IN) + 2
    return [(U_SEAM + (RC / 4 if i % 2 == 0 else -RC / 4), i * S_IN / 2) for i in range(-n, n + 1)]


def hex_centres():
    out = []
    k0 = -int((U_SEAM - U0) / ROW) - 2
    k1 = int((L - U_SEAM) / ROW) + 2
    for k in range(k0, k1 + 1):
        u = U_SEAM - 0.75 * RC + k * ROW          # k = 0 is the row just below the splice
        off = 0 if k % 2 == 0 else S_IN / 2
        for j in range(-int(W / S_IN) - 1, int(W / S_IN) + 2):
            out.append((u, j * S_IN + off))
    return out


def hexagon(u, v, r):
    return [(u + r * math.cos(math.radians(60 * i)), v + r * math.sin(math.radians(60 * i))) for i in range(6)]


def octagon(w=HANDLE_W, t=HANDLE_T, c=CHAMFER):
    return [(-w / 2 + c, -t / 2), (w / 2 - c, -t / 2), (w / 2, -t / 2 + c), (w / 2, t / 2 - c),
            (w / 2 - c, t / 2), (-w / 2 + c, t / 2), (-w / 2, t / 2 - c), (-w / 2, -t / 2 + c)]


def perimeter(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))


BARE_GIRTH = perimeter(octagon())
WRAPPED_GIRTH = BARE_GIRTH + 2 * math.pi * WRAP_T_MM * MM

EXTRA = """
<style>
  .maple{fill:url(#curl);stroke:#4a3320;stroke-width:1.4;stroke-linejoin:round}
  .scale{fill:#8a5a3a;stroke:#3a2414;stroke-width:1.3;stroke-linejoin:round}
  .wrap{fill:url(#wrap);stroke:#2b1a0f;stroke-width:1.2}
  .tongue{fill:#c99a6a;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .core{fill:#eef1f4;stroke:#55606b;stroke-width:1.6;stroke-linejoin:round}
  .cell{fill:none;stroke:#8e99a5;stroke-width:.7}
  .seam{fill:none;stroke:#c0392b;stroke-width:1.6}
  .void{fill:#fff;stroke:#4a3320;stroke-width:1;stroke-dasharray:4 3}
  .cl{stroke:#888;stroke-width:.8;stroke-dasharray:14 4 3 4;fill:none}
  .glass{fill:#bcd9ea;stroke:#4f7f9a;stroke-width:1}
  .glue{fill:#e9c46a;stroke:#9a7b1c;stroke-width:1}
  .varn{fill:#f6e7a8;stroke:#a58a2a;stroke-width:1}
  .ven{fill:#f0dcae;stroke:#4a3320;stroke-width:1}
  .cut{fill:none;stroke:#111;stroke-width:1.2}
  .ol{fill:none;stroke:#111;stroke-width:1.2}
  .nb{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#333;stroke:#fff;stroke-width:4px;paint-order:stroke}
</style>
<defs>
  <pattern id="curl" width="46" height="400" patternUnits="userSpaceOnUse">
    <rect width="46" height="400" fill="#f0dcae"/>
    <rect x="3" width="9" height="400" fill="#e2c78f" opacity=".75"/>
    <rect x="17" width="5" height="400" fill="#f8ebc8" opacity=".9"/>
    <rect x="27" width="11" height="400" fill="#e6cc97" opacity=".7"/>
    <rect x="41" width="3" height="400" fill="#dcbf85" opacity=".6"/>
  </pattern>
  <pattern id="wrap" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(62)">
    <rect width="16" height="16" fill="#3b2a20"/>
    <rect width="2" height="16" fill="#22160f"/>
  </pattern>
</defs>
"""


def view(s, pad_l=70, pad_t=70, pad_r=70, pad_b=90):
    d = Drawing(int(pad_l + L * s + pad_r), int(pad_t + W * s + pad_b), pad_l, pad_t + W * s / 2, s=s)
    return d


def scale_plan():
    """A scale seen from above: full width, its neck end rounded."""
    return mirror([(0, -HW), (SCALE_L - 0.3, -HW)] + arc(SCALE_L - 0.3, 0, HW, -90, 0, 9))


def face(path):
    s = 40
    d = view(s, pad_t=60, pad_b=110, pad_r=90)
    d.text(d.x(0), 30, "Finished paddle, face view: curly maple veneer, grain along the length", "h", "start")
    d.poly(outline(), "maple")
    d.poly(scale_plan(), "scale")
    d.rect(WRAP[0], -HW, WRAP[1], HW, "wrap")
    d.leader(d.x(2.2), d.y(HW), d.x(1.6), d.y(HW) + 46, "leather wrap over the wood scales", "start")
    d.leader(d.x(0.25), d.y(-HW), d.x(0.1), d.y(-HW) - 40, "wood shows at the butt", "start")
    d.leader(d.x(SCALE_L - 0.15), d.y(-0.3), d.x(SCALE_L - 1.4), d.y(-HW) - 62, "and at the neck", "start")
    d.leader(d.x(L - 0.03), d.y(1.2), d.x(L - 0.4), d.y(W / 2) + 30,
             "edge band: two plies of the same veneer, clear edge tape over it", "end")
    d.dim_h(0, L, d.y(W / 2) + 64, frac(L), d.y(0.2), below=True)
    d.dim_v(-W / 2, W / 2, d.x(L) + 34, frac(W), d.x(L - 0.7), left=False)
    d.save(path, "Face view of the finished paddle: curly maple faces, wooden handle with a leather wrap", EXTRA)


def core_plan(d, cells=True, labels=True):
    d.poly(head(), "core")
    if cells:
        clip = " ".join(f"{d.x(u):.1f},{d.y(v):.1f}" for u, v in head())
        d.add(f'<clipPath id="hc"><polygon points="{clip}"/></clipPath><g clip-path="url(#hc)">')
        for u, v in hex_centres():
            if U0 - S_IN < u < L + S_IN and abs(v) < W / 2 + S_IN:
                d.poly([(a, b) for a, b in [(u + RC * math.cos(math.radians(60 * i)),
                                             v + RC * math.sin(math.radians(60 * i))) for i in range(6)]], "cell")
        d.add("</g>")
    d.poly(tongue(), "tongue")
    w0, w1, ww = WINDOW
    d.rect(w0, -ww / 2, w1, ww / 2, "void")
    z = [(u, v) for u, v in seam_zigzag() if abs(v) <= W / 2]
    d.add('<polyline class="seam" points="' + " ".join(f"{d.x(u):.1f},{d.y(v):.1f}" for u, v in z) + '"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(0):.1f}" x2="{d.x(L + 0.3):.1f}" y2="{d.y(0):.1f}"/>')


def plan(path):
    s = 40
    d = view(s, pad_l=120, pad_t=110, pad_b=120, pad_r=90)
    d.text(d.x(0), 30, "Core and tongue, skins removed", "h", "start")
    d.text(d.x(0), 48, f"printed ASA honeycomb: {CELL_MM:g} mm cells, {WALL_MM:g} mm walls, {RIM_MM:g} mm rim, "
                       f"{frac(CORE_T_MM * MM)} thick, in two pieces", "n", "start")
    core_plan(d)
    top = d.y(-W / 2)
    d.dim_h(0, U0, top - 16, f"handle {frac(HANDLE_L)}", d.y(-HW))
    d.dim_h(U0, L, top - 16, f"head {frac(L - U0)}", top + R_TIP * s * 0.3)
    d.dim_h(0, L, top - 44, f"{frac(L)} overall", top - 16)
    d.dim_v(-W / 2, W / 2, d.x(L) + 36, frac(W), d.x(L - 0.7), left=False)
    bot = d.y(W / 2)
    d.dim_h(U0, U0 + TONGUE_D, bot + 24, f"tongue {frac(TONGUE_D)}", d.y(0.6), below=True)
    d.dim_h(U0, U_SEAM, bot + 58, f"splice {frac(SEAM_IN)}", d.y(W / 2 - 0.4), below=True)
    d.dim_h(U_SEAM, L, bot + 58, f"upper piece {frac(L - U_SEAM)}", bot, below=True)
    d.dim_v(-TONGUE_W0 / 2, TONGUE_W0 / 2, d.x(U0) - 26, frac(TONGUE_W0), d.x(U0))
    d.dim_v(-HW, HW, d.x(0) - 22, frac(HANDLE_W), d.x(0))
    d.leader(d.x(2.3), d.y(0.2), d.x(-1.2), d.y(HW) + 70,
             f"lightening slot {frac(WINDOW[2])} × {frac(WINDOW[1] - WINDOW[0])}, under the scales", "start")
    d.leader(d.x(U_SEAM), d.y(-2.4), d.x(U_SEAM + 0.5), top + 26, "splice follows the cell walls", "start", "nb")
    d.leader(d.x(L - 0.75), d.y(-W / 2 + 0.75), d.x(L - 2.2), top - 70, f"R {frac(R_TIP)}", "start")
    d.leader(d.x(U0 + 0.5), d.y(W / 2 - 0.5), d.x(U0 - 1.2), d.y(W / 2) - 10, f"R {frac(R_SHOULDER)}", "end")
    d.leader(d.x(U0 - 0.22), d.y(HW + 0.22), d.x(U0 - 1.2), d.y(HW) + 40, f"neck fillet R {frac(R_NECK)}", "end")
    d.save(path, "Plan of the printed core and the wooden tongue with the splice line and main dimensions", EXTRA)


def section(path):
    """Layup through one face and the core: thicknesses exaggerated, not to scale."""
    w, h = 1040, 470
    d = Drawing(w, h, 0, 0, s=1)
    d.text(30, 30, "Section through the head (thicknesses exaggerated; not to scale)", "h", "start")
    x0, x1 = 60, 520
    layers = [("varn", 8, "wiping urethane varnish, 4 thin coats"),
              ("ven", 26, "curly maple veneer, 1/32 in (0.8 mm), grain along the paddle"),
              ("glass", 12, "4 oz glass cloth in epoxy"),
              ("glue", 7, "thickened epoxy bond film, fillets at the cell walls")]
    y = 70
    rows = []
    for cls, t, label in layers:
        d.add(f'<rect class="{cls}" x="{x0}" y="{y}" width="{x1 - x0}" height="{t}"/>')
        rows.append((y + t / 2, label))
        y += t
    core_top, core_h = y, 190
    rows.append((core_top + core_h / 2, f"printed ASA honeycomb, {frac(CORE_T_MM * MM)} ({CORE_T_MM:g} mm): "
                                        f"{WALL_MM:g} mm walls, flared to 0.9 mm at both faces"))
    n = 7
    for i in range(n + 1):
        x = x0 + 20 + i * (x1 - x0 - 40) / n
        fl, wl = 9, 4
        pts = [(x - fl, core_top), (x + fl, core_top), (x + wl, core_top + 16), (x + wl, core_top + core_h - 16),
               (x + fl, core_top + core_h), (x - fl, core_top + core_h), (x - wl, core_top + core_h - 16),
               (x - wl, core_top + 16)]
        d.add('<polygon class="core" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')
        for yy, sgn in ((core_top, 1), (core_top + core_h, -1)):   # glue fillets
            for sx in (-1, 1):
                d.add(f'<polygon class="glue" points="{x + sx * fl:.1f},{yy} {x + sx * (fl + 9):.1f},{yy} '
                      f'{x + sx * fl * 0.6:.1f},{yy + sgn * 11}"/>')
    y = core_top + core_h
    for cls, t, label in reversed(layers):
        d.add(f'<rect class="{cls}" x="{x0}" y="{y}" width="{x1 - x0}" height="{t}"/>')
        y += t
    rows[4] = (rows[4][0], rows[4][1].split(": ")[0])
    for i, (yy, label) in enumerate(rows):
        d.leader(x1 + 4, yy, x1 + 40, yy + (0, 0, 6, 26, 0)[i], label, "start")
    d.text(x1 + 43, core_top + core_h / 2 + 22, f"{WALL_MM:g} mm walls, flared to 0.9 mm at both faces", "n", "start")
    d.text(x1 + 43, y - 24, "the far face is the same stack, mirrored", "n", "start")
    tot = CORE_T_MM + 2 * SKIN_T_MM
    d.add(f'<line class="dim" x1="{x0 - 22}" y1="70" x2="{x0 - 22}" y2="{y}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="t" transform="translate({x0 - 28},{(70 + y) / 2}) rotate(-90)" text-anchor="middle">'
          f'about {frac(tot * MM)} ({tot:.1f} mm) finished</text>')
    d.text(x0, y + 40, "Each skin is laid up flat on a plate, show face down on release film, and cured. "
                       "Only then is it bonded to the core,", "n", "start")
    d.text(x0, y + 56, "so no resin runs into the open cells and the cell pattern does not print through "
                       "the veneer.", "n", "start")
    d.save(path, "Section through the head showing varnish, veneer, glass cloth, bond film and the honeycomb core", EXTRA)


def handle(path):
    s = 60
    d = Drawing(1000, 640, 60, 150, s=s)
    d.text(30, 30, "Handle: side section along the centreline, and cross-section at 3:1", "h", "start")
    ct, sk, sc = CORE_T_MM * MM, SKIN_T_MM * MM, SCALE_T
    ulen = U0 + TONGUE_D + 1.0
    # tongue and core
    d.rect(0, -ct / 2, U0 + TONGUE_D, ct / 2, "tongue")
    d.rect(WINDOW[0], -ct / 2, WINDOW[1], ct / 2, "void")
    d.rect(U0 + TONGUE_D, -ct / 2, ulen, ct / 2, "core")
    for sgn in (-1, 1):
        a, b = sorted((sgn * ct / 2, sgn * (ct / 2 + sk)))
        d.rect(0, a, ulen, b, "ven")
        y0, y1 = sgn * (ct / 2 + sk), sgn * (ct / 2 + sk + sc)
        d.poly([(0, y0), (SCALE_L, y0), (SCALE_L - SCALE_RAMP, y1), (0, y1)], "scale")
        a, b = sorted((y1, y1 + sgn * 0.07))
        d.rect(WRAP[0], a, WRAP[1], b, "wrap")
    top = d.y(-HANDLE_T / 2)
    d.dim_h(0, SCALE_L, top - 40, f"scales {frac(SCALE_L)}", top - 6)
    d.dim_h(0, U0, top - 68, f"handle {frac(HANDLE_L)}", top - 40)
    d.dim_h(U0, U0 + TONGUE_D, top - 68, f"tongue in the head {frac(TONGUE_D)}", d.y(-ct / 2))
    bot = d.y(HANDLE_T / 2)
    d.dim_h(WINDOW[0], WINDOW[1], bot + 34, f"slot {frac(WINDOW[1] - WINDOW[0])}", d.y(ct / 2), below=True)
    d.dim_h(WRAP[0], WRAP[1], bot + 66, f"leather wrap {frac(WRAP[1] - WRAP[0])}", bot + 6, below=True)
    d.dim_v(-HANDLE_T / 2, HANDLE_T / 2, d.x(0) - 22, f"{HANDLE_T:.2f}″", d.x(0))
    d.leader(d.x(U0 + 0.3), d.y(-ct / 2 - sk / 2), d.x(U0 + 0.5), top - 12, "skin runs unbroken from head to butt", "start")
    d.leader(d.x(ulen - 0.4), d.y(0.05), d.x(ulen - 1.6), bot + 40, "honeycomb", "start")
    d.leader(d.x(SCALE_L - 0.25), d.y(ct / 2 + sk + sc / 2), d.x(SCALE_L + 0.1), bot + 20,
             f"scale ramps out over {frac(SCALE_RAMP)}", "start")
    # cross-section, 3:1
    k = 180
    c = Drawing(0, 0, 250, 480, s=k)
    c.p = d.p
    oc = octagon()
    c.poly(oc, "scale")
    c.rect(-HW, -ct / 2 - sk, HW, ct / 2 + sk, "ven")
    c.rect(-HW, -ct / 2, HW, ct / 2, "tongue")
    c.rect(-WINDOW[2] / 2, -ct / 2, WINDOW[2] / 2, ct / 2, "void")
    c.poly(oc, "ol")
    c.dim_h(-HW, HW, c.y(-HANDLE_T / 2) - 22, frac(HANDLE_W), c.y(-HANDLE_T / 2 + CHAMFER))
    c.dim_v(-HANDLE_T / 2, HANDLE_T / 2, c.x(-HW) - 24, f"{HANDLE_T:.2f}″", c.x(-HW + CHAMFER))
    c.dim_h(HW - CHAMFER, HW, c.y(HANDLE_T / 2) + 24, f"chamfer {frac(CHAMFER)}", c.y(HANDLE_T / 2 - CHAMFER), below=True)
    x = c.x(HW) + 40
    for i, line in enumerate([
            "Cross-section through the wrapped part, 3:1",
            f"scale {frac(SCALE_T)} / skin / tongue {frac(ct)} / skin / scale {frac(SCALE_T)}",
            f"tongue is hollow here: the {frac(WINDOW[2])} slot leaves two {frac((HANDLE_W - WINDOW[2]) / 2)} rails",
            f"bare wood measures {BARE_GIRTH:.2f}″ round",
            f"with a {WRAP_T_MM:g} mm leather wrap: about {WRAPPED_GIRTH:.2f}″ (aim {GRIP_TARGET}″)"]):
        d.text(x, 425 + i * 20, line, "h" if i == 0 else "n", "start")
    d.save(path, "Handle side section and cross-section: tongue, skins, scales and leather wrap", EXTRA)


def template(path):
    """1:1 outline for tracing and for checking the prints. Tile it with print_tiles.py --ppi 40."""
    s = 40
    d = view(s, pad_l=40, pad_t=50, pad_r=40, pad_b=50)
    d.poly(outline(), "cut")
    d.poly(tongue(), "cut")
    d.poly([(u, v) for u, v in head()], "cut")
    w0, w1, ww = WINDOW
    d.rect(w0, -ww / 2, w1, ww / 2, "void")
    z = [(u, v) for u, v in seam_zigzag() if abs(v) <= W / 2]
    d.add('<polyline class="seam" points="' + " ".join(f"{d.x(u):.1f},{d.y(v):.1f}" for u, v in z) + '"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(0):.1f}" x2="{d.x(L + 0.3):.1f}" y2="{d.y(0):.1f}"/>')
    for u in (U0, SCALE_L):
        d.add(f'<line class="cl" x1="{d.x(u):.1f}" y1="{d.y(-1.9):.1f}" x2="{d.x(u):.1f}" y2="{d.y(1.9):.1f}"/>')
    d.text(d.x(11.8), d.y(-1.2), "Pickleball paddle, full size", "h")
    d.text(d.x(11.8), d.y(-0.75), f"{frac(L)} × {frac(W)}: outline, tongue, splice (red)", "n")
    d.text(d.x(11.8), d.y(-0.4), "print at 100 % and check the scale bar", "n")
    d.text(d.x(2.2), d.y(-HW) - 8, "tongue", "n")
    d.save(path, "Full-size outline of the paddle with the tongue and the core splice", EXTRA)


def report():
    print(f"outline {frac(L)} x {frac(W)}; length + width {L + W:g} in (rule: 24 or less)")
    print(f"head {frac(L - U0)} long, {area(head()):.1f} sq in; whole face {area(outline()):.1f} sq in")
    print(f"tongue {area(tongue()):.2f} sq in less a {WINDOW[2]} x {WINDOW[1] - WINDOW[0]} slot; "
          f"{frac(TONGUE_W0)} wide at the head, {frac(TONGUE_D)} into it")
    print(f"splice mean line {SEAM_IN:.2f} in above the head's bottom edge; upper piece {(L - U_SEAM) / MM:.0f} mm long")
    print(f"handle {frac(HANDLE_W)} x {HANDLE_T:.3f} in, chamfer {frac(CHAMFER)}: bare {BARE_GIRTH:.2f} in, "
          f"wrapped {WRAPPED_GIRTH:.2f} in")
    print(f"finished thickness {CORE_T_MM + 2 * SKIN_T_MM:.1f} mm")


def main():
    os.makedirs(OUT, exist_ok=True)
    assert L <= 17 and L + W <= 24, "outside the paddle size rule"
    assert U_SEAM > U0 + TONGUE_D + 0.3, "splice must clear the tongue's tip"
    assert (L - U_SEAM) / MM < 238, "upper core piece too long for the P1S plate"
    assert abs(WRAPPED_GIRTH - GRIP_TARGET) < 0.08, "handle section does not give the grip size: change CHAMFER"
    assert WINDOW[1] < SCALE_L - 0.4 and WINDOW[0] >= 0.4, "keep the slot away from the neck and the butt"
    w = lambda n: os.path.join(OUT, n)
    face(w("pickleball-paddle-face.svg"))
    plan(w("pickleball-paddle-plan.svg"))
    section(w("pickleball-paddle-section.svg"))
    handle(w("pickleball-paddle-handle.svg"))
    template(w("pickleball-paddle-template.svg"))
    report()


if __name__ == "__main__":
    main()
