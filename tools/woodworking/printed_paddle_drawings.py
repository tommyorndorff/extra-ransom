#!/usr/bin/env python3
"""Drawings for the all-printed pickleball paddle
(src/content/docs/docs/woodworking/projects/printed-pickleball-paddle.md).

Usage: python3 tools/woodworking/printed_paddle_drawings.py
Writes public/static/woodworking/printed-paddle-{face,plan,section,handle}.svg
and prints the numbers the page quotes.

Geometry is in inches: u runs along the paddle from the butt (0) to the tip, v across it
from the centreline. The printed layup (skin, cell, wall, rim) is in mm because the printer
is. public/static/woodworking-3d/generate_printed_paddle_stls.py repeats these constants in
mm and checks them against this script, so change both and run both.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
MM = 1 / 25.4

# -- outline (chosen; the rule is length + width <= 24 in and length <= 17 in) -------------
L = 15.0                  # butt to tip, before the cap and guard
W = 8.0                   # across the head, before the guard
HANDLE_L = 5.5            # butt to the head's bottom edge
HANDLE_W = 1.25           # bare handle, across
R_TIP = 2.5
R_SHOULDER = 1.75
R_NECK = 0.75             # concave fillet from the handle into the head's bottom edge
HEAD_MAX_MM = 250 - 8     # a shell and a 4 mm brim must fit the P1S plate

# -- head shells (mm) ----------------------------------------------------------------------
SKIN_MM = 1.2             # solid face, printed on the textured plate
HALF_CORE_MM = 6.0        # honeycomb in each shell; two shells make a 12 mm core
CELL_MM = 10.0
WALL_MM = 0.45
RIM_MM = 1.8
EDGE_CH_MM = 1.2          # 45 degree chamfer on each face edge
VENT_Z_MM = (2.2, 3.4)    # window band in every cell wall, above the plate

# -- handle --------------------------------------------------------------------------------
TONGUE_D = 2.25           # how far the tongue runs into the head
TONGUE_TIP_W = 1.0
TONGUE_W0 = HANDLE_W + 2 * R_NECK
GRIP_T = 1.05             # bare handle thickness
CHAMFER = 5 / 16
RAMP = (4.75, 5.5)        # thins from GRIP_T to the head's thickness as the neck fillets widen it
SLEEVE = (0.0, 4.25)      # TPU sleeve
SLEEVE_T_MM = 1.6
GRIP_TARGET = 4.25
CAP_T_MM = 3.0
GUARD_MM = 1.2            # guard thickness at the edge
DOWELS_HEAD = [(HANDLE_L + TONGUE_D + 1.25, 0.0), (L - 1.5, 0.0), (HANDLE_L + 5.25, 2.6), (HANDLE_L + 5.25, -2.6)]
DOWELS_HANDLE = [(1.0, 0.0), (3.0, 0.0), (HANDLE_L + 1.0, 0.0)]

U0 = HANDLE_L
HW = HANDLE_W / 2
SHELL_T_MM = SKIN_MM + HALF_CORE_MM
HEAD_T = 2 * SHELL_T_MM * MM


def arc(cx, cy, r, a0, a1, n=18):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mirror(pts):
    return pts + [(u, -v) for u, v in reversed(pts)]


def head_half():
    return (arc(U0 + R_SHOULDER, -(W / 2 - R_SHOULDER), R_SHOULDER, 180, 270)
            + arc(L - R_TIP, -(W / 2 - R_TIP), R_TIP, 270, 360))


def outline():
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + head_half())


def head():
    return mirror(head_half())


def tongue():
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0)
                  + [(U0 + TONGUE_D - TONGUE_TIP_W / 2, -TONGUE_TIP_W / 2)]
                  + arc(U0 + TONGUE_D - TONGUE_TIP_W / 2, 0, TONGUE_TIP_W / 2, -90, 0, 9))


def area(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def octagon(w=HANDLE_W, t=GRIP_T, c=CHAMFER):
    return [(-w / 2 + c, -t / 2), (w / 2 - c, -t / 2), (w / 2, -t / 2 + c), (w / 2, t / 2 - c),
            (w / 2 - c, t / 2), (-w / 2 + c, t / 2), (-w / 2, t / 2 - c), (-w / 2, -t / 2 + c)]


def perimeter(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))


BARE_GIRTH = perimeter(octagon())
WRAPPED_GIRTH = BARE_GIRTH + 2 * math.pi * SLEEVE_T_MM * MM

S_IN = CELL_MM * MM
RC = S_IN / math.sqrt(3)
ROW = 1.5 * RC
U_REF = U0 + TONGUE_D + 20 * MM          # matches the STL script's grid origin


def hex_centres():
    out = []
    for k in range(-int((U_REF - U0) / ROW) - 2, int((L - U_REF) / ROW) + 3):
        u = U_REF + k * ROW
        for j in range(-int(W / S_IN) - 1, int(W / S_IN) + 2):
            out.append((u, j * S_IN + (S_IN / 2 if k % 2 else 0)))
    return out


EXTRA = """
<style>
  .asa{fill:#3f5a6b;stroke:#1c2a33;stroke-width:1.4;stroke-linejoin:round}
  .asa2{fill:#6f8a9b;stroke:#1c2a33;stroke-width:1.2;stroke-linejoin:round}
  .tpu{fill:#d9822b;stroke:#7a3f0c;stroke-width:1.2;stroke-linejoin:round}
  .tpug{fill:url(#fuzz);stroke:#7a3f0c;stroke-width:1.2}
  .core{fill:#eef1f4;stroke:#55606b;stroke-width:1.6;stroke-linejoin:round}
  .cell{fill:none;stroke:#8e99a5;stroke-width:.7}
  .pocket{fill:#fff;stroke:#55606b;stroke-width:1.2}
  .tongue{fill:#a9bccb;stroke:#1c2a33;stroke-width:1.3;stroke-linejoin:round}
  .weld{fill:none;stroke:#c0392b;stroke-width:1.6;stroke-dasharray:6 3}
  .dowel{fill:#fff;stroke:#c0392b;stroke-width:1.2}
  .cl{stroke:#888;stroke-width:.8;stroke-dasharray:14 4 3 4;fill:none}
  .cut{fill:none;stroke:#111;stroke-width:1.2}
  .ol{fill:none;stroke:#111;stroke-width:1.2}
  .wall{fill:#6f8a9b;stroke:none}
  .void{fill:#fff;stroke:#1c2a33;stroke-width:1;stroke-dasharray:4 3}
  .nb{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#333;stroke:#fff;stroke-width:4px;paint-order:stroke}
</style>
<defs>
  <pattern id="fuzz" width="8" height="8" patternUnits="userSpaceOnUse">
    <rect width="8" height="8" fill="#d9822b"/>
    <circle cx="2" cy="2" r="1.2" fill="#b8661a"/><circle cx="6" cy="6" r="1.2" fill="#b8661a"/>
  </pattern>
</defs>
"""


def view(s, pad_l=70, pad_t=70, pad_r=70, pad_b=90):
    return Drawing(int(pad_l + L * s + pad_r), int(pad_t + W * s + pad_b), pad_l, pad_t + W * s / 2, s=s)


def offset_poly(pts, d):
    """Crude outward offset of a convex-ish closed outline, for drawing the guard."""
    n = len(pts)
    out = []
    for i in range(n):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[(i + 1) % n]
        nx, ny = (y2 - y0), -(x2 - x0)
        m = math.hypot(nx, ny) or 1
        out.append((x1 + d * nx / m, y1 + d * ny / m))
    return out


def face(path):
    s = 40
    d = view(s, pad_t=60, pad_b=110, pad_r=90)
    d.text(d.x(0), 30, "Finished paddle, face view: ASA head and handle, TPU sleeve and edge guard", "h", "start")
    g = GUARD_MM * MM
    hp = head()
    sign = 1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(hp, hp[1:] + hp[:1])) > 0 else -1
    guard = [p for p in offset_poly(hp, sign * g * 1.0)]
    d.poly([p for p in guard if not (p[0] < U0 + 0.05 and abs(p[1]) < TONGUE_W0 / 2 + 0.05)], "tpu")
    d.poly(outline(), "asa")
    cap = CAP_T_MM * MM
    d.rect(-cap, -HW - SLEEVE_T_MM * MM, 0, HW + SLEEVE_T_MM * MM, "asa2")
    d.rect(SLEEVE[0], -HW - SLEEVE_T_MM * MM, SLEEVE[1], HW + SLEEVE_T_MM * MM, "tpug")
    d.leader(d.x(2.2), d.y(HW + 0.06), d.x(1.6), d.y(HW) + 46, "TPU sleeve, fuzzy-skin outside", "start")
    d.leader(d.x(-cap / 2), d.y(-HW - 0.05), d.x(-0.1), d.y(-HW) - 40, "ASA butt cap", "start")
    d.leader(d.x(SLEEVE[1] + 0.3), d.y(-0.3), d.x(SLEEVE[1] - 0.6), d.y(-HW) - 100, "bare ASA at the neck", "start")
    d.leader(d.x(L + 0.01), d.y(1.2), d.x(L - 0.4), d.y(W / 2) + 30,
             "TPU edge guard, optional: neck to neck round the tip", "end")
    d.leader(d.x(10.5), d.y(-1.0), d.x(10.5), d.y(-W / 2) - 14, "face printed on the textured plate", "middle", "nb")
    d.dim_h(0, L, d.y(W / 2) + 64, frac(L) + " before cap and guard", d.y(0.2), below=True)
    d.dim_v(-W / 2, W / 2, d.x(L) + 34, frac(W), d.x(L - 0.7), left=False)
    d.save(path, "Face view of the finished all-printed paddle: ASA head and handle, TPU grip sleeve and edge guard", EXTRA)


def plan(path):
    s = 40
    d = view(s, pad_l=120, pad_t=110, pad_b=120, pad_r=90)
    d.text(d.x(0), 30, "Head shell from the welded side, and the handle half in its pocket", "h", "start")
    d.text(d.x(0), 48, f"ASA honeycomb: {CELL_MM:g} mm cells, {WALL_MM:g} mm walls, {RIM_MM:g} mm rim, "
                       f"{HALF_CORE_MM:g} mm tall on a {SKIN_MM:g} mm skin", "n", "start")
    d.poly(head(), "core")
    clip = " ".join(f"{d.x(u):.1f},{d.y(v):.1f}" for u, v in head())
    d.add(f'<clipPath id="hc"><polygon points="{clip}"/></clipPath><g clip-path="url(#hc)">')
    for u, v in hex_centres():
        if U0 - S_IN < u < L + S_IN:
            d.poly([(u + RC * math.cos(math.radians(60 * i)), v + RC * math.sin(math.radians(60 * i))) for i in range(6)], "cell")
    d.add("</g>")
    d.poly(tongue(), "tongue")
    for u, v in DOWELS_HEAD + DOWELS_HANDLE:
        d.add(f'<circle class="dowel" cx="{d.x(u):.1f}" cy="{d.y(v):.1f}" r="5"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(0):.1f}" x2="{d.x(L + 0.3):.1f}" y2="{d.y(0):.1f}"/>')
    top = d.y(-W / 2)
    d.dim_h(0, U0, top - 16, f"handle {frac(HANDLE_L)}", d.y(-HW))
    d.dim_h(U0, L, top - 16, f"head {frac(L - U0)} ({(L - U0) / MM:.0f} mm)", top + R_TIP * s * 0.3)
    d.dim_h(0, L, top - 44, f"{frac(L)} overall", top - 16)
    d.dim_v(-W / 2, W / 2, d.x(L) + 36, f"{frac(W)} ({W / MM:.0f} mm)", d.x(L - 0.7), left=False)
    bot = d.y(W / 2)
    d.dim_h(U0, U0 + TONGUE_D, bot + 24, f"tongue {frac(TONGUE_D)}", d.y(0.6), below=True)
    d.dim_h(SLEEVE[0], SLEEVE[1], bot + 24, f"sleeve {frac(SLEEVE[1] - SLEEVE[0])}", d.y(HW), below=True)
    d.dim_v(-TONGUE_W0 / 2, TONGUE_W0 / 2, d.x(U0) - 26, frac(TONGUE_W0), d.x(U0))
    d.dim_v(-HW, HW, d.x(0) - 22, frac(HANDLE_W), d.x(0))
    d.leader(d.x(DOWELS_HEAD[2][0]), d.y(DOWELS_HEAD[2][1]) + 5, d.x(DOWELS_HEAD[2][0] + 0.6), bot + 58,
             "holes for 1.75 mm filament dowels (red)", "start")
    d.leader(d.x(L - 0.03), d.y(0), d.x(L + 0.15), d.y(0) - 40, "vent", "start")
    d.leader(d.x(U0 + 1.4), d.y(-0.9), d.x(U0 + 1.0), top + 26, "pocket: skin only, ringed by the rim", "start", "nb")
    d.leader(d.x(L - 0.75), d.y(-W / 2 + 0.75), d.x(L - 2.2), top - 70, f"R {frac(R_TIP)}", "start")
    d.leader(d.x(U0 + 0.5), d.y(W / 2 - 0.5), d.x(U0 - 1.2), d.y(W / 2) - 10, f"R {frac(R_SHOULDER)}", "end")
    d.leader(d.x(U0 - 0.22), d.y(HW + 0.22), d.x(U0 - 1.2), d.y(HW) + 40, f"neck fillet R {frac(R_NECK)}", "end")
    d.save(path, "Plan of a head shell from the welded side with the handle half in its pocket and the main dimensions", EXTRA)


def section(path):
    """Through the head near the edge, true scale at 20 px per mm."""
    k = 20
    w, h = 1340, 560
    d = Drawing(w, h, 60, 130, s=k)               # units: mm
    d.text(30, 30, "Section through the head at the edge, 20:1 (true proportions)", "h", "start")
    d.text(30, 50, "Two identical shells, the upper one turned over; their cell walls meet on the weld line", "n", "start")
    T = SHELL_T_MM
    x_edge = 38.0
    def shell_poly(flip):
        z = (lambda zz: 2 * T - zz) if flip else (lambda zz: zz)
        c = EDGE_CH_MM
        return [(0, z(0)), (x_edge - c, z(0)), (x_edge, z(c)), (x_edge, z(T)), (0, z(T))]
    for flip in (False, True):
        sk = SKIN_MM
        zs = (0, sk) if not flip else (2 * T - sk, 2 * T)
        c = EDGE_CH_MM
        if not flip:
            d.poly([(0, 0), (x_edge - c, 0), (x_edge, c), (x_edge, sk), (0, sk)], "asa")
        else:
            d.poly([(0, 2 * T), (x_edge - c, 2 * T), (x_edge, 2 * T - c), (x_edge, 2 * T - sk), (0, 2 * T - sk)], "asa")
        d.rect(x_edge - RIM_MM, min(zs[0], 2 * T - T) if flip else sk, x_edge, (2 * T - sk) if flip else T, "asa")
        for wx in (2.5, 12.5, 22.5, 32.0):
            wl, base, mate = WALL_MM / 2, 0.45, 0.6
            z0, z1 = (sk, T) if not flip else (T, 2 * T - sk)
            if not flip:
                pts = [(wx - 0.45, z0), (wx + 0.45, z0), (wx + 0.34, z0 + 0.4), (wx + wl, z0 + 0.8), (wx + wl, T - 0.8),
                       (wx + 0.35, T - 0.6), (wx + 0.475, T - 0.4), (wx + 0.6, T - 0.4), (wx + 0.6, T),
                       (wx - 0.6, T), (wx - 0.6, T - 0.4), (wx - 0.475, T - 0.4), (wx - 0.35, T - 0.6),
                       (wx - wl, T - 0.8), (wx - wl, z0 + 0.8), (wx - 0.34, z0 + 0.4)]
            else:
                pts = [(a, 2 * T - b) for a, b in [(wx - 0.45, sk), (wx + 0.45, sk), (wx + 0.34, sk + 0.4), (wx + wl, sk + 0.8),
                       (wx + wl, T - 0.8), (wx + 0.35, T - 0.6), (wx + 0.475, T - 0.4), (wx + 0.6, T - 0.4), (wx + 0.6, T),
                       (wx - 0.6, T), (wx - 0.6, T - 0.4), (wx - 0.475, T - 0.4), (wx - 0.35, T - 0.6),
                       (wx - wl, T - 0.8), (wx - wl, sk + 0.8), (wx - 0.34, sk + 0.4)]]
            d.poly(pts, "asa2")
            vz = VENT_Z_MM if not flip else (2 * T - VENT_Z_MM[1], 2 * T - VENT_Z_MM[0])
            if wx < 30:
                d.rect(wx - 0.8, vz[0], wx + 0.8, vz[1], "void")
    d.add(f'<line class="weld" x1="{d.x(0):.1f}" y1="{d.y(T):.1f}" x2="{d.x(x_edge):.1f}" y2="{d.y(T):.1f}"/>')
    # guard
    g, c, reach, lip = GUARD_MM, EDGE_CH_MM, 1.0, 0.8
    gp = [(x_edge - c - reach, -lip), (x_edge - c + 0.3, -lip), (x_edge + g, -lip + (g + c - 0.3)),
          (x_edge + g, 2 * T + lip - (g + c - 0.3)), (x_edge - c + 0.3, 2 * T + lip), (x_edge - c - reach, 2 * T + lip),
          (x_edge - c - reach, 2 * T), (x_edge - c, 2 * T), (x_edge, 2 * T - c), (x_edge, c), (x_edge - c, 0),
          (x_edge - c - reach, 0)]
    d.poly(gp, "tpu")
    lx = d.x(x_edge) + 70
    notes = [((20, 0.6), f"face skin {SKIN_MM:g} mm (6 layers), printed on the textured plate"),
             ((32.3, SKIN_MM + 0.3), "walls flare to 0.9 mm where they rise from the skin"),
             ((23.3, (VENT_Z_MM[0] + VENT_Z_MM[1]) / 2), f"vent window in every wall, {VENT_Z_MM[0]:g} to {VENT_Z_MM[1]:g} mm up"),
             ((23.1, T), "weld line: walls flare to 1.2 mm, joined with ASA slurry"),
             ((20, 2 * T - 0.6), "the other shell: the same part, turned over"),
             ((x_edge + 1.2, 2 * T - 2), "TPU edge guard grips the 45° chamfers")]
    for i, ((xx, zz), t) in enumerate(notes):
        d.leader(d.x(xx), d.y(zz), lx, 140 + i * 44, t, "start")
    tot = 2 * T
    d.add(f'<line class="dim" x1="{d.x(0) - 26}" y1="{d.y(0)}" x2="{d.x(0) - 26}" y2="{d.y(tot)}" '
          f'marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="t" transform="translate({d.x(0) - 32},{d.y(tot / 2)}) rotate(-90)" text-anchor="middle">'
          f'{tot:.1f} mm ({frac(tot * MM)})</text>')
    d.text(d.x(0), d.y(tot) + 60, f"Cell walls on a {CELL_MM:g} mm pitch; this cut runs across the cells, so wall spacing varies.",
           "n", "start")
    d.text(d.x(0), d.y(tot) + 78, "Nothing but ASA in the head: the weld is ASA dissolved in acetone, and the acetone "
                                  "leaves through the vents.", "n", "start")
    d.save(path, "Section through the head showing the two shells, skins, flared walls, vents, weld line and TPU edge guard", EXTRA)


def handle(path):
    s = 60
    d = Drawing(1040, 660, 60, 170, s=s)
    d.text(30, 30, "Handle: side section along the centreline, and cross-section at 3:1", "h", "start")
    T = HEAD_T
    sk = SKIN_MM * MM
    gt = GRIP_T / 2
    r0, r1 = RAMP
    tw = (HALF_CORE_MM - 0.1) * MM
    ulen = U0 + TONGUE_D + 1.0
    # head shells
    d.rect(U0, -T / 2, ulen, -T / 2 + sk, "asa")
    d.rect(U0, T / 2 - sk, ulen, T / 2, "asa")
    d.rect(U0 + TONGUE_D + 0.03, -T / 2 + sk, ulen, T / 2 - sk, "core")
    # handle (two halves)
    for sg in (-1, 1):
        pts = [(0, 0), (0, sg * gt), (r0, sg * gt), (r1, sg * T / 2), (U0, sg * T / 2), (U0, sg * tw),
               (U0 + TONGUE_D, sg * tw), (U0 + TONGUE_D, 0)]
        d.poly(pts, "tongue")
    d.add(f'<line class="weld" x1="{d.x(0):.1f}" y1="{d.y(0):.1f}" x2="{d.x(ulen):.1f}" y2="{d.y(0):.1f}"/>')
    st = SLEEVE_T_MM * MM
    for sg in (-1, 1):
        a, b = sorted((sg * gt, sg * (gt + st)))
        d.rect(SLEEVE[0], a, SLEEVE[1], b, "tpug")
    cap = CAP_T_MM * MM
    d.rect(-cap, -gt - st, 0, gt + st, "asa2")
    for u, _ in DOWELS_HANDLE:
        d.rect(u - 0.035, -0.16, u + 0.035, 0.16, "dowel")
    top = d.y(-gt - st)
    d.dim_h(SLEEVE[0], SLEEVE[1], top - 30, f"TPU sleeve {frac(SLEEVE[1] - SLEEVE[0])}", top - 4)
    d.dim_h(0, U0, top - 60, f"handle {frac(HANDLE_L)}", top - 30)
    d.dim_h(U0, U0 + TONGUE_D, top - 60, f"tongue in the head {frac(TONGUE_D)}", d.y(-T / 2))
    bot = d.y(gt + st)
    d.dim_h(r0, r1, bot + 40, f"ramp {frac(r1 - r0)}", d.y(gt), below=True)
    d.dim_v(-gt, gt, d.x(0) - 36, f"{GRIP_T:.2f}″", d.x(0))
    d.dim_v(-T / 2, T / 2, d.x(ulen) + 24, f"head {2 * SHELL_T_MM:.1f} mm", d.x(ulen), left=False)
    d.leader(d.x(1.9), d.y(0), d.x(1.4), bot + 70, "weld line: two identical halves, filament dowels, slurry", "start")
    d.leader(d.x(U0 + 1.2), d.y(-T / 2 + sk / 2), d.x(U0 + 1.4), top - 14, "shell skins cover the tongue", "start")
    d.leader(d.x(ulen - 0.4), d.y(0.05), d.x(ulen - 0.9), bot + 40, "honeycomb", "start")
    d.leader(d.x(-cap / 2), d.y(gt + st), d.x(-0.2), bot + 100, "ASA butt cap holds the sleeve", "start")
    # cross-section 3:1
    k = 180
    c = Drawing(0, 0, 250, 500, s=k)
    c.p = d.p
    oc = octagon()
    c.poly([(x * (1 + 2 * st / HANDLE_W), y * (1 + 2 * st / GRIP_T)) for x, y in oc], "tpug")
    c.poly(oc, "tongue")
    c.add(f'<line class="weld" x1="{c.x(-HW):.1f}" y1="{c.y(0):.1f}" x2="{c.x(HW):.1f}" y2="{c.y(0):.1f}"/>')
    c.dim_h(-HW, HW, c.y(-GRIP_T / 2 - st) - 22, frac(HANDLE_W) + " bare", c.y(-GRIP_T / 2 + CHAMFER))
    c.dim_v(-GRIP_T / 2, GRIP_T / 2, c.x(-HW - st) - 24, f"{GRIP_T:.2f}″", c.x(-HW + CHAMFER))
    c.dim_h(HW - CHAMFER, HW, c.y(GRIP_T / 2 + st) + 24, f"chamfer {frac(CHAMFER)}", c.y(GRIP_T / 2 - CHAMFER), below=True)
    x = c.x(HW) + 50
    for i, line in enumerate([
            "Cross-section through the sleeve, 3:1",
            "two ASA halves (15 % gyroid inside), TPU sleeve over them",
            f"bare ASA measures {BARE_GIRTH:.2f}″ round",
            f"with the {SLEEVE_T_MM:g} mm sleeve: about {WRAPPED_GIRTH:.2f}″ (aim {GRIP_TARGET}″)",
            "an overgrip adds about ⅛″"]):
        d.text(x, 440 + i * 20, line, "h" if i == 0 else "n", "start")
    d.save(path, "Handle side section and cross-section: two ASA halves, tongue in the head, TPU sleeve and butt cap", EXTRA)


def report():
    print(f"outline {frac(L)} x {frac(W)}; length + width {L + W:g} in before cap and guard (rule: 24 or less)")
    cap, g = CAP_T_MM * MM, GUARD_MM * MM
    print(f"  with cap and guard {L + cap + g:.2f} x {W + 2 * g:.2f}: sum {L + cap + g + W + 2 * g:.2f} in")
    print(f"head {frac(L - U0)} long ({(L - U0) / MM:.1f} mm), {area(head()):.1f} sq in; whole face {area(outline()):.1f} sq in")
    print(f"tongue {area(tongue()):.2f} sq in; {frac(TONGUE_W0)} wide at the head, {frac(TONGUE_D)} into it")
    print(f"handle {frac(HANDLE_W)} x {GRIP_T:.2f} in, chamfer {frac(CHAMFER)}: bare {BARE_GIRTH:.2f} in, "
          f"with sleeve {WRAPPED_GIRTH:.2f} in")
    print(f"finished head thickness {2 * SHELL_T_MM:.1f} mm")


def main():
    os.makedirs(OUT, exist_ok=True)
    cap, g = CAP_T_MM * MM, GUARD_MM * MM
    assert L + cap + g <= 17 and L + cap + g + W + 2 * g <= 24, "outside the paddle size rule"
    assert (L - U0) / MM <= HEAD_MAX_MM and W / MM <= HEAD_MAX_MM, "head shell too big for the P1S plate"
    assert abs(WRAPPED_GIRTH - GRIP_TARGET) < 0.08, "handle section does not give the grip size: change CHAMFER"
    assert U0 + TONGUE_D + 0.5 < DOWELS_HEAD[0][0], "first head dowel must clear the tongue"
    w = lambda n: os.path.join(OUT, n)
    face(w("printed-paddle-face.svg"))
    plan(w("printed-paddle-plan.svg"))
    section(w("printed-paddle-section.svg"))
    handle(w("printed-paddle-handle.svg"))
    report()


if __name__ == "__main__":
    main()
