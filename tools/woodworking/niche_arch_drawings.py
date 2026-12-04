#!/usr/bin/env python3
"""SVG drawings for the Staved White Oak Niche Arch plan.

Usage: python3 tools/woodworking/niche_arch_drawings.py
Writes public/static/woodworking/niche-arch-{elevation-v2,form-v2,casing-mitred,casing-bent,layout}.svg and prints the
derived numbers the plan page quotes (radius, angles, stave widths, rib sizes).
Geometry is in inches. Edit the constants and re-run.
Reuses the Drawing helper from modern_craftsman_drawings.py.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    """frac() with a space between whole inches and a typed-out fraction (1 13/16″)."""
    s = _frac(abs(v))
    whole = round(abs(v) * 16) // 16
    if whole and '/' in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return ('−' if v < 0 else '') + s


# ---- niche (stated: owner's measurements, 530 mm clear between the leg casings, 8-1/2 in rise) ----
CLEAR = 20.875         # clear opening between the leg casings = between the lining's inside faces (stated)
CLEAR_RISE = 8.5       # spring line up to the inside crown of the arch (stated)
THK_LINING = 0.75      # lining stock thickness (assumed)
SPAN = CLEAR + 2 * THK_LINING     # outside width of the lining (derived)
RISE = CLEAR_RISE + THK_LINING    # outside rise of the lining (derived)
LEG_H = 35.0           # straight sides below the spring line
DEPTH = 6.0            # niche depth = stave length direction (grain runs this way)
# ---- stave design (design) -------------------------------------------------
THK = THK_LINING        # stock thickness
N_STAVES = 9
N_CUT = 12             # cut spares
STAVE_LEN = DEPTH + 0.25
# ---- glue-up form (design) ---------------------------------------------------
RIB_ARC_CY = 1.5       # arc centre above the rib's bottom edge
BASE_W, BASE_D = 24.0, 7.0
RIB_C_C = 3.25         # centre to centre; 1-1/2 in from each stave end

# ---- casing: flat mitred segments over the front edge (design) ---------------
# One flat segment per stave, mitred at the stave joints, glued end to end (no bending).
CASE_W = 1.75          # casing width (stated)
CASE_T = 0.875         # casing thickness off the wall (stated)
CASE_OVERLAP = CASE_W - THK     # casing laps this far onto the wall past the lining's outside face (derived)
N_CASE_CUT = 11        # cut 2 spare segments

# ---- archived alternative: steam-bent laminated casing (design; first attempt failed, see the plan page) ----
BENT_LAYERS = [0.5, 0.5, 0.5, 0.25]     # radial thickness of each bent strip, inside to outside (band = CASE_W)
BENT_WIDE = CASE_T                       # wall-normal width of each strip (7/8 in, no planing needed)
COLD_LAYERS = [0.1875] * 8 + [0.25]      # cold-bent alternative: 8 resawn strips (3/16) + one full 1/4 outer strip
SPRING_FORM = 9.5                        # bending-form radius; oak springs back toward ~R_IN (est., test a strip)

# ---- derived ---------------------------------------------------------------
R_OUT = SPAN ** 2 / (8 * RISE) + RISE / 2
R_IN = R_OUT - THK
HALF = math.asin(SPAN / 2 / R_OUT)                  # half the arc angle
ARC = 2 * HALF
PER = ARC / N_STAVES                                # angle per stave
BEVEL = PER / 2                                     # table-saw tilt
CY = R_OUT - RISE                                   # arc centre below the spring line
CURVED_LEN = R_OUT * ARC


def stave_w(r):
    return 2 * r * math.sin(PER / 2)


W_OUT, W_IN = stave_w(R_OUT), stave_w(R_IN)
END_TURN = math.degrees(math.pi / 2 - (HALF - PER / 2))   # end stave tilt off vertical
LEG_BEVEL = END_TURN / 2
LEG_CASE_BEVEL = 90 - math.degrees(HALF)            # leg-casing top cut; the bent end stays square
A_IN = R_IN * math.cos(PER / 2)                     # apothem of the lining's inside facets
R_CASE_C = (A_IN + CASE_W) / math.cos(PER / 2)      # radius of the band's outer corners
SEG_SHORT = 2 * A_IN * math.tan(PER / 2)            # inner (short) edge = the stave's inside face
SEG_LONG = 2 * (A_IN + CASE_W) * math.tan(PER / 2)  # outer (long) edge
LEG_CASE_LONG = LEG_H - (CY - R_CASE_C * math.cos(HALF))    # outer-edge (long point) length of the leg casing
LEG_CASE_SHORT = LEG_H - (CY - R_IN * math.cos(HALF))       # inner-edge (short point) length
SEG_MITRE = math.degrees(PER / 2)
_cum = [sum(BENT_LAYERS[:k]) for k in range(len(BENT_LAYERS))]
COLD_FORM = R_IN                         # cold form radius = lining inside radius (test one lamination for springback)
BENT_LEN = [(R_IN + c + t / 2) * ARC for c, t in zip(_cum, BENT_LAYERS)]   # centreline length of each strip                   # each end, off square, in the plane of the board
RIB_W = 2 * R_IN * math.sin(HALF)
RIB_H = RIB_ARC_CY + R_IN
RIB_SIDE = RIB_ARC_CY + R_IN * math.cos(HALF)

EXTRA = """
<style>
  .oak{fill:#e8d0a4;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .oak2{fill:#dcb988;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .ply{fill:#d9d2c3;stroke:#4a4538;stroke-width:1.4}
  .wall{fill:url(#wallh);stroke:#555;stroke-width:1}
  .strap{fill:none;stroke:#1f5fa8;stroke-width:3;stroke-linejoin:round}
  .ctr{stroke:#b0452b;stroke-width:1;stroke-dasharray:6 3;fill:none}
  .rad{stroke:#9a8a7a;stroke-width:.8;fill:none}
</style>
<defs>
  <pattern id="wallh" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="#999" stroke-width="1"/>
  </pattern>
</defs>
"""


def pol(cx, cy, r, phi):
    """Point at angle phi from vertical (up), on a circle centred (cx, cy), y down."""
    return (cx + r * math.sin(phi), cy - r * math.cos(phi))


def check():
    assert abs(R_OUT - 11.39) < 0.01 and abs(R_IN - 10.64) < 0.01
    assert abs(math.degrees(ARC) - 158.3) < 0.2
    assert abs(math.degrees(PER) - 17.6) < 0.1
    assert abs(math.degrees(BEVEL) - 8.8) < 0.05
    assert abs(W_OUT - 3.48) < 0.01 and abs(W_IN - 3.25) < 0.01
    assert abs(LEG_BEVEL - 9.8) < 0.1
    assert abs(RIB_W - 20.9) < 0.1 and abs(RIB_H - 12.14) < 0.1
    assert abs(SEG_SHORT - W_IN) < 0.01
    assert abs(SEG_MITRE - 8.8) < 0.05
    assert abs(CASE_W - 1.75) < 1e-9 and abs(CASE_OVERLAP - 1.0) < 1e-9
    assert abs(LEG_CASE_BEVEL - 10.8) < 0.1
    assert abs(sum(BENT_LAYERS) - CASE_W) < 1e-9
    assert abs(sum(COLD_LAYERS) - CASE_W) < 1e-9
    # the clear opening and inside rise must come back out of the arc
    assert abs(2 * R_IN * math.sin(HALF) - CLEAR) < 0.05
    assert abs(R_IN - CY - CLEAR_RISE) < 1e-6
    assert RIB_ARC_CY < RIB_H and RIB_C_C / 2 + 1.5 + 0.0 <= STAVE_LEN / 2 + 0.01

def elevation(path):
    s = 12
    cx = SPAN / 2
    d = Drawing(1000, int((RISE + LEG_H) * s) + 190, 130, 90 + RISE * s, s=s)
    d.text(20, 26, f"Front elevation of the niche lining, {N_STAVES} flat staves + 2 legs — 1 in = {s} px", "h", "start")
    # wall behind: hatch either side of the niche
    d.rect(-0.9, -RISE - 0.8, 0, LEG_H, "wall")
    d.rect(SPAN, -RISE - 0.8, SPAN + 0.9, LEG_H, "wall")
    # legs: top mitered at LEG_BEVEL so it closes against the end stave
    drop = THK * math.tan(math.radians(LEG_BEVEL))
    for x0, x1, a, b in ((0, THK, 0, drop), (SPAN - THK, SPAN, drop, 0)):
        d.poly([(x0, a), (x1, b), (x1, LEG_H), (x0, LEG_H)], "oak2")
    # staves: flat trapezoids, chord corners on the outside and inside circles
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        o0, o1 = pol(cx, CY, R_OUT, p0), pol(cx, CY, R_OUT, p1)
        i0, i1 = pol(cx, CY, R_IN, p0), pol(cx, CY, R_IN, p1)
        d.poly([o0, o1, i1, i0], "oak")
        # radial centreline of each stave, for the angle callout
        pm = (p0 + p1) / 2
        a, b = pol(cx, CY, R_OUT, pm), pol(cx, CY, R_IN, pm)
        d.add(f'<text class="n" x="{d.x((a[0]+b[0])/2):.1f}" y="{d.y((a[1]+b[1])/2)+4:.1f}" text-anchor="middle">{i+1}</text>')
    # arc centre and spring line
    d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(CY):.1f}" r="3" fill="#b0452b"/>')
    d.line(0, 0, SPAN, 0, "ctr")
    d.line(cx, -RISE - 0.3, cx, CY, "ctr")
    d.text(d.x(cx) + 8, d.y(CY) + 4, f"arc centre, {frac(CY)} below", "n", "start")
    d.text(d.x(cx) - 6, d.y(0) - 6, "spring line", "n", "end")
    # dims
    d.dim_h(0, SPAN, d.y(LEG_H) + 28, f"{frac(SPAN)} span (chord)", pyo=d.y(LEG_H))
    d.dim_v(-RISE, 0, d.x(0) - 30, f"rise {frac(RISE)}", pxo=d.x(0))
    d.dim_v(0, LEG_H, d.x(0) - 30, f"straight sides {frac(LEG_H)}", pxo=d.x(0))
    d.dim_v(-RISE, LEG_H, d.x(SPAN) + 50, f"{frac(RISE + LEG_H)} overall", pxo=d.x(SPAN))
    # callouts
    lx = d.x(SPAN) + 80
    d.leader(d.x(cx), d.y(-RISE + THK / 2), lx, d.y(-RISE) + 4,
             f"outside radius {frac(R_OUT)}, inside {frac(R_IN)}")
    d.text(lx + 3, d.y(-RISE) + 22,
           f"{N_STAVES} staves × {math.degrees(PER):.1f}° = {math.degrees(ARC):.0f}°, curved length ≈ {frac(CURVED_LEN)}", "n", "start")
    d.leader(d.x(SPAN) - 3, d.y(drop / 2), lx, d.y(2),
             f"leg top and end-stave edge: {LEG_BEVEL:.1f}° bevel")
    d.text(lx + 3, d.y(2) + 18, f"(end stave sits {END_TURN:.1f}° off vertical)", "n", "start")
    d.text(lx, d.y(10), f"Niche {frac(DEPTH)} deep. Grain runs along the depth on every part,", "n", "start")
    d.text(lx, d.y(10) + 16, "so each stave-to-stave joint is long grain to long grain.", "n", "start")
    # stave section inset, drawn at a larger scale
    s2 = 44
    sx, sy = 640, d.y(22)
    sd = Drawing(1000, 10, sx, sy, s=s2)
    wo, wi = W_OUT, W_IN
    ox0 = (wo - wi) / 2
    d.add(f'<text class="h" x="{sx-8}" y="{sy-34}" text-anchor="start">One stave, cross-section (1 in = {s2} px)</text>')
    sd.poly([(0, 0), (wo, 0), (wo - ox0, THK), (ox0, THK)], "oak")
    d.p.extend(sd.p)
    d.add(f'<text class="t" x="{sd.x(wo/2):.1f}" y="{sd.y(0)-8:.1f}" text-anchor="middle">outside (wide) face {W_OUT:.2f}″</text>')
    d.add(f'<text class="t" x="{sd.x(wo/2):.1f}" y="{sd.y(THK)+18:.1f}" text-anchor="middle">inside (narrow) face {W_IN:.2f}″</text>')
    d.add(f'<text class="t" x="{sd.x(wo)+10:.1f}" y="{sd.y(THK/2)+4:.1f}" text-anchor="start">{frac(THK)} stock</text>')
    d.add(f'<text class="n" x="{sd.x(0):.1f}" y="{sd.y(THK)+42:.1f}" text-anchor="start">Each edge is bevelled {math.degrees(BEVEL):.1f}° off square (blade tilt).</text>')
    d.add(f'<text class="n" x="{sd.x(0):.1f}" y="{sd.y(THK)+58:.1f}" text-anchor="start">Blank {frac(STAVE_LEN)} long, trimmed flush after glue-up. Cut {N_CUT}.</text>')
    d.add(f'<text class="n" x="{sd.x(0):.1f}" y="{sd.y(THK)+78:.1f}" text-anchor="start">1″ stock instead: wide face {stave_w(R_OUT):.2f}″, narrow face {stave_w(R_OUT - 1.0):.2f}″.</text>')
    d.text(20, d.y(LEG_H) + 80, "Staves are drawn flat-faced (true to what the saw cuts); the circle is only where the corners sit. Leg tops and end-stave edges carry the leg bevel shown.", "n", "start")
    d.save(path, "Staved white oak niche arch, front elevation", EXTRA)


def form(path):
    s = 28
    ox, oy = 90, 100
    d = Drawing(1200, 700, ox, oy, s=s)
    d.text(20, 26, f"Glue-up form: two plywood ribs on a base — 1 in = {s} px (end view; the ribs run into the page)", "h", "start")
    cx = RIB_W / 2 + (BASE_W - RIB_W) / 2          # centre on the base
    x0 = (BASE_W - RIB_W) / 2
    base_y = RIB_H                                  # rib top at y=0, bottom at RIB_H
    # base
    d.rect(0, base_y, BASE_W, base_y + 0.75, "ply")
    # rib: arc from one side to the other, vertical sides down to the base
    arc_cy = base_y - RIB_ARC_CY
    pts = []
    n = 60
    for k in range(n + 1):
        phi = -HALF + ARC * k / n
        pts.append(pol(cx, arc_cy, R_IN, phi))
    left, right = pts[0], pts[-1]
    rib = pts + [(right[0], base_y), (left[0], base_y)]
    d.poly(rib, "ply")
    # staves lying on the rib (narrow inside faces on the plywood)
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        o0, o1 = pol(cx, arc_cy, R_OUT, p0), pol(cx, arc_cy, R_OUT, p1)
        i0, i1 = pol(cx, arc_cy, R_IN, p0), pol(cx, arc_cy, R_IN, p1)
        d.poly([o0, o1, i1, i0], "oak")
    # strap over the staves, down both sides, under the base
    off = R_OUT + 0.12
    sp = [pol(cx, arc_cy, off, -HALF + ARC * k / n) for k in range(n + 1)]
    lo, ro = sp[0], sp[-1]
    ys = base_y + 0.75 + 0.35
    sp += [(ro[0] + 0.25, ro[1] + 0.2), (BASE_W + 0.35, base_y - 0.3), (BASE_W + 0.35, ys), (-0.35, ys),
           (-0.35, base_y - 0.3), (lo[0] - 0.25, lo[1] + 0.2)]
    d.add('<polyline class="strap" points="' + ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in sp) + f' {d.x(lo[0]):.1f},{d.y(lo[1]):.1f}"/>')
    # arc centre
    d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(arc_cy):.1f}" r="3" fill="#b0452b"/>')
    d.line(cx, 0, cx, base_y, "ctr")
    d.dim_v(0, base_y, d.x(0) - 40, f"{frac(RIB_H)} to the crown", pxo=d.x(x0))
    d.dim_v(base_y - RIB_ARC_CY, base_y, d.x(BASE_W) + 60, f"centre {frac(RIB_ARC_CY)} up", pxo=d.x(cx))
    d.dim_v(left[1], base_y, d.x(x0) - 8, f"{frac(RIB_SIDE)}", pxo=d.x(x0))
    d.dim_h(x0, x0 + RIB_W, d.y(base_y) + 62, f"rib {frac(RIB_W)} wide", pyo=d.y(base_y + 0.75))
    d.dim_h(0, BASE_W, d.y(base_y) + 100, f"base {frac(BASE_W)} × {frac(BASE_D)}", pyo=d.y(base_y + 0.75))
    d.leader(d.x(cx) + 100, d.y(0.35), d.x(BASE_W) + 70, d.y(1.2), "strap over the staves, under the base (one per rib)")
    d.leader(d.x(cx) + 7.5 * math.sin(math.radians(50)) * s * 1.5, d.y(arc_cy - 11.45 * math.cos(math.radians(50))), d.x(BASE_W) + 70, d.y(4.5) + 6, "staves: narrow inside face on the plywood")
    d.leader(d.x(cx) + 4, d.y(arc_cy) + 4, d.x(BASE_W) + 70, d.y(arc_cy) + 20,
             f"rib arc radius {frac(R_IN)} = {frac(R_OUT)} − {frac(THK)}")
    d.text(d.x(BASE_W) + 70, d.y(arc_cy) + 38, f"spans {math.degrees(ARC):.0f}°, centre on the rib centreline", "n", "start")
    # text block
    ty = d.y(base_y) + 150
    notes = [
        f"Two ribs, {frac(THK)} plywood. Put packing tape or wax paper on the arc edges so squeeze-out does not bond.",
        f"Ribs stand {frac(RIB_C_C)} apart centre to centre, each {frac((STAVE_LEN - RIB_C_C) / 2)} in from a stave end ({frac(STAVE_LEN)} blanks). Screw up through the base.",
        "Staves lie wide (outside) face up, taped across the joints on that face; the tape is the hinge.",
        f"Lay out one rib with a trammel: nail at the arc centre ({frac(RIB_ARC_CY)} above the bottom edge), swing {frac(R_IN)}, drop the sides {frac(RIB_SIDE)}.",
        f"A {frac(RIB_W)} rib will not swing past a 14″ bandsaw's column. Jigsaw one, sand it fair, then trace or flush-trim the second from it.",
    ]
    for k, t in enumerate(notes):
        d.text(20, ty + 18 * k, t, "n", "start")
    d.save(path, "Staved white oak niche arch, glue-up form", EXTRA)


def casing(path):
    s = 12
    cx = SPAN / 2
    d = Drawing(1000, int((RISE + LEG_H) * s) + 200, 170, 100 + (RISE + CASE_OVERLAP) * s, s=s)
    d.text(20, 26, f"Casing: {N_STAVES} flat mitred segments + 2 legs, a {frac(CASE_W)} band — 1 in = {s} px", "h", "start")
    # lining ring and legs underneath
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        d.poly([pol(cx, CY, R_OUT, p0), pol(cx, CY, R_OUT, p1), pol(cx, CY, R_IN, p1), pol(cx, CY, R_IN, p0)], "oak")
    d.rect(0, 0, THK, LEG_H, "oak2")
    d.rect(SPAN - THK, 0, SPAN, LEG_H, "oak2")
    # casing: one flat segment per stave; inner edge sits on the stave's inside face, mitres on the stave joints
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        pts = [pol(cx, CY, R_IN, p0), pol(cx, CY, R_IN, p1), pol(cx, CY, R_CASE_C, p1), pol(cx, CY, R_CASE_C, p0)]
        d.add(f'<polygon fill="{"#f1dcb4" if i % 2 == 0 else "#e2c58f"}" fill-opacity=".95" stroke="#4a3320" stroke-width="1.2" points="' +
              ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts) + '"/>')
        pm = (p0 + p1) / 2
        a_, b_ = pol(cx, CY, (R_IN + R_CASE_C) / 2, pm), (0, 0)
        d.add(f'<text class="n" x="{d.x(a_[0]):.1f}" y="{d.y(a_[1])+4:.1f}" text-anchor="middle">{chr(65 + i)}</text>')
    # leg casing: straight, top cut along the end segment's mitre line
    for sign in (1, -1):
        o = pol(cx, CY, R_CASE_C, sign * HALF)
        i_ = pol(cx, CY, R_IN, sign * HALF)
        if sign == 1:
            x_out, x_in = SPAN + CASE_OVERLAP, SPAN - THK
        else:
            x_out, x_in = -CASE_OVERLAP, THK
        d.add(f'<polygon fill="#f1dcb4" stroke="#4a3320" stroke-width="1.2" points="' +
              f'{d.x(o[0]):.1f},{d.y(o[1]):.1f} {d.x(i_[0]):.1f},{d.y(i_[1]):.1f} {d.x(x_in):.1f},{d.y(LEG_H):.1f} {d.x(x_out):.1f},{d.y(LEG_H):.1f}"/>')
    d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(CY):.1f}" r="3" fill="#b0452b"/>')
    d.line(0, 0, SPAN, 0, "ctr")
    d.dim_h(-CASE_OVERLAP, SPAN + CASE_OVERLAP, d.y(LEG_H) + 28, f"{frac(SPAN + 2 * CASE_OVERLAP)} outside the casing", pyo=d.y(LEG_H))
    lx = d.x(SPAN + CASE_OVERLAP) + 60
    d.leader(d.x(cx + 6), d.y(CY - (R_IN + 1.0) * math.cos(0.5)), lx, d.y(-RISE) + 40,
             f"{N_STAVES} segments A–{chr(64 + N_STAVES)}, one per stave, mitred {SEG_MITRE:.2f}° at each end")
    d.text(lx + 3, d.y(-RISE) + 58, f"inner edge flat on each stave's inside face; joints fall on the stave joints", "n", "start")
    d.text(lx + 3, d.y(-RISE) + 74, f"laps {frac(CASE_OVERLAP)} onto the wall; band {frac(CASE_W)} wide", "n", "start")
    d.leader(d.x(0.2), d.y(0), lx, d.y(2),
             f"leg casing top cut {LEG_CASE_BEVEL:.1f}° to meet the end segment")
    d.text(d.x(cx) + 8, d.y(CY) + 4, "same arc centre as the lining", "n", "start")
    # one segment, large scale
    s2 = 44
    sx, sy = 640, d.y(6.5)
    d.add(f'<text class="h" x="{sx-40}" y="{sy-30}" text-anchor="start">One segment, cut from {frac(CASE_W)}-wide stock (1 in = {s2} px)</text>')
    sd = Drawing(1000, 10, sx + 80, sy, s=s2)
    sd.poly([(-SEG_LONG / 2, 0), (SEG_LONG / 2, 0), (SEG_SHORT / 2, CASE_W), (-SEG_SHORT / 2, CASE_W)], "oak")
    d.p.extend(sd.p)
    d.add(f'<text class="t" x="{sd.x(0):.1f}" y="{sd.y(0)-8:.1f}" text-anchor="middle">outer edge, long point {SEG_LONG:.2f}″</text>')
    d.add(f'<text class="t" x="{sd.x(0):.1f}" y="{sd.y(CASE_W)+18:.1f}" text-anchor="middle">inner edge, short point {SEG_SHORT:.2f}″</text>')
    d.add(f'<text class="t" x="{sd.x(SEG_LONG/2)+12:.1f}" y="{sd.y(CASE_W/2)+4:.1f}" text-anchor="start">{frac(CASE_W)} wide</text>')
    d.add(f'<text class="n" x="{sx-40}" y="{sd.y(CASE_W)+40:.1f}" text-anchor="start">Both ends mitred {SEG_MITRE:.2f}° off square (in the plane of the board), cut in opposite</text>')
    d.add(f'<text class="n" x="{sx-40}" y="{sd.y(CASE_W)+56:.1f}" text-anchor="start">directions. Cut {N_CASE_CUT} (9 + 2 spares); flip the strip between cuts.</text>')
    # section through the crown
    sy2 = d.y(29)
    sd2 = Drawing(1000, 10, sx, sy2, s=s2)
    d.add(f'<text class="h" x="{sx-40}" y="{sy2-82}" text-anchor="start">Section through the crown (1 in = {s2} px)</text>')
    sd2.rect(-3, -CASE_OVERLAP - 0.5, 0, 0, "wall")
    sd2.rect(-3, 0, 0, THK, "oak")
    sd2.rect(0, -CASE_OVERLAP, CASE_T, THK, "oak2")
    d.p.extend(sd2.p)
    d.add(f'<text class="n" x="{sd2.x(-2.95):.1f}" y="{sd2.y(-0.6):.1f}" text-anchor="start">wall</text>')
    d.add(f'<text class="n" x="{sd2.x(-2.95):.1f}" y="{sd2.y(0.45):.1f}" text-anchor="start">stave</text>')
    d.add(f'<text class="n" x="{sd2.x(CASE_T)+8:.1f}" y="{sd2.y(-0.25)+4:.1f}" text-anchor="start">casing {frac(CASE_T)} thick × {frac(CASE_W)} wide</text>')
    d.add(f'<text class="n" x="{sd2.x(-3):.1f}" y="{sd2.y(THK)+30:.1f}" text-anchor="start">Adhesive on the wall side, brads through the casing into the stave edge.</text>')
    d.text(20, d.y(LEG_H) + 80, f"Glue the {N_STAVES} segments end to end on a flat 1:1 layout of the arc, one 5×30 Domino per joint, strap round the outside to close the mitres. Leg casing is straight stock.", "n", "start")
    d.save(path, "Staved white oak niche arch, flat mitred casing", EXTRA)

def casing_bent(path):
    """Archived alternative: four steam-bent strips (3 x 1/2 in + 1 x 1/4 in) laminated into the same band."""
    s = 12
    cx = SPAN / 2
    d = Drawing(1000, int((RISE + LEG_H) * s) + 200, 170, 100 + (RISE + CASE_OVERLAP) * s, s=s)
    d.text(20, 26, f"Archived alternative: {len(BENT_LAYERS)} steam-bent strips glued into a {frac(CASE_W)} band — 1 in = {s} px", "h", "start")
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        d.poly([pol(cx, CY, R_OUT, p0), pol(cx, CY, R_OUT, p1), pol(cx, CY, R_IN, p1), pol(cx, CY, R_IN, p0)], "oak")
    d.rect(0, 0, THK, LEG_H, "oak2")
    d.rect(SPAN - THK, 0, SPAN, LEG_H, "oak2")
    n = 40
    r0 = R_IN
    for k, t in enumerate(BENT_LAYERS):
        ri, ro = r0, r0 + t
        pts = [pol(cx, CY, ro, -HALF + ARC * j / n) for j in range(n + 1)]
        pts += [pol(cx, CY, ri, -HALF + ARC * j / n) for j in range(n, -1, -1)]
        d.add(f'<polygon fill="{"#f1dcb4" if k % 2 == 0 else "#e2c58f"}" fill-opacity=".92" stroke="#4a3320" stroke-width="1" points="' +
              ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts) + '"/>')
        r0 = ro
    r_out_c = R_IN + CASE_W
    for sign in (1, -1):
        o = pol(cx, CY, r_out_c, sign * HALF)
        i_ = pol(cx, CY, R_IN, sign * HALF)
        x_out, x_in = (SPAN + CASE_OVERLAP, SPAN - THK) if sign == 1 else (-CASE_OVERLAP, THK)
        d.add(f'<polygon fill="#f1dcb4" stroke="#4a3320" stroke-width="1.2" points="' +
              f'{d.x(o[0]):.1f},{d.y(o[1]):.1f} {d.x(i_[0]):.1f},{d.y(i_[1]):.1f} {d.x(x_in):.1f},{d.y(LEG_H):.1f} {d.x(x_out):.1f},{d.y(LEG_H):.1f}"/>')
    d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(CY):.1f}" r="3" fill="#b0452b"/>')
    d.line(0, 0, SPAN, 0, "ctr")
    d.text(d.x(cx) + 8, d.y(CY) + 4, "same arc centre as the lining", "n", "start")
    d.dim_h(-CASE_OVERLAP, SPAN + CASE_OVERLAP, d.y(LEG_H) + 28, f"{frac(SPAN + 2 * CASE_OVERLAP)} outside the casing", pyo=d.y(LEG_H))
    lx = d.x(SPAN + CASE_OVERLAP) + 60
    d.leader(d.x(cx + 6), d.y(CY - (R_IN + 1.0) * math.cos(0.5)), lx, d.y(-RISE) + 40,
             f"{len(BENT_LAYERS)} strips: " + " + ".join(frac(t) for t in BENT_LAYERS) + f" thick × {frac(BENT_WIDE)} wide")
    d.text(lx + 3, d.y(-RISE) + 58, f"inner edge flush with the lining's inside face (R {frac(R_IN)})", "n", "start")
    d.text(lx + 3, d.y(-RISE) + 74, f"outer edge R {frac(r_out_c)}; laps {frac(CASE_OVERLAP)} onto the wall", "n", "start")
    d.leader(d.x(0.2), d.y(0), lx, d.y(2), f"leg casing top cut {LEG_CASE_BEVEL:.1f}° to meet the square-cut bent end")
    s2 = 44
    sx, sy = 660, d.y(17)
    sd = Drawing(1000, 10, sx, sy, s=s2)
    d.add(f'<text class="h" x="{sx-40}" y="{sy-82}" text-anchor="start">Section through the crown (1 in = {s2} px)</text>')
    sd.rect(-3, -CASE_OVERLAP - 0.5, 0, 0, "wall")
    sd.rect(-3, 0, 0, THK, "oak")
    y0 = -CASE_OVERLAP
    for k, t in enumerate(reversed(BENT_LAYERS)):
        sd.rect(0, y0, BENT_WIDE, y0 + t, "oak" if k % 2 == 0 else "oak2")
        lab = len(BENT_LAYERS) - k
        d.add(f'<text class="n" x="{sd.x(BENT_WIDE)+8:.1f}" y="{sd.y(y0 + t/2)+4:.1f}" text-anchor="start">layer {lab} ({frac(t)})' + (" outside" if k == 0 else " inside" if k == len(BENT_LAYERS) - 1 else "") + '</text>')
        y0 += t
    d.p.extend(sd.p)
    d.add(f'<text class="n" x="{sd.x(-2.95):.1f}" y="{sd.y(-0.6):.1f}" text-anchor="start">wall</text>')
    d.add(f'<text class="n" x="{sd.x(-2.95):.1f}" y="{sd.y(0.45):.1f}" text-anchor="start">stave</text>')
    d.add(f'<text class="n" x="{sd.x(-3):.1f}" y="{sd.y(THK)+34:.1f}" text-anchor="start">Strip lengths along the centreline, layer 1 to {len(BENT_LAYERS)}: ' + ', '.join(frac(L) for L in BENT_LEN) + '</text>')
    d.add(f'<text class="n" x="{sd.x(-3):.1f}" y="{sd.y(THK)+50:.1f}" text-anchor="start">Cut blanks about 6″ longer for clamping and trim.</text>')
    d.text(20, d.y(LEG_H) + 80, f"Bend each strip on a ~{frac(SPRING_FORM)}-radius form (allowing for springback) with a compression strap, dry it clamped, then laminate on a {frac(R_IN)}-radius form.", "n", "start")
    d.save(path, "Staved white oak niche arch, archived steam-bent casing", EXTRA)

def _win(cx, cy, r_in, r_out, phi, w):
    """Radial rectangle (clamp window) from r_in to r_out, tangential width w, at angle phi."""
    u = (math.sin(phi), -math.cos(phi))
    t = (math.cos(phi), math.sin(phi))
    out = []
    for r, sg in ((r_in, -1), (r_in, 1), (r_out, 1), (r_out, -1)):
        out.append((cx + u[0] * r + t[0] * sg * w / 2, cy + u[1] * r + t[1] * sg * w / 2))
    return out


def bend_form(path, mode):
    """Plan view of a bending form lying flat on the bench: plywood plate, clamp windows, strips, clamps."""
    steam = mode == "steam"
    R_F = SPRING_FORM if steam else COLD_FORM
    layers = [0.5] if steam else COLD_LAYERS
    s = 20
    d = Drawing(1000, 620, 500, 80 + (R_F + 4.6) * s, s=s)
    ttl = ("Steam-bending form (one ½″ strip + compression strap)" if steam else
           "Cold-bend lamination form (8 × 3/16″ + 1 × ¼″, glued in one session)")
    d.text(20, 26, f"{ttl} — plan view, 1 in = {s} px", "h", "start")
    ext = math.radians(8)
    n = 70
    arc = [pol(0, 0, R_F, -HALF - ext + (ARC + 2 * ext) * k / n) for k in range(n + 1)]
    plate = arc + [(arc[-1][0], 1.6), (arc[0][0], 1.6)]
    d.poly(plate, "ply")
    # clamp windows
    r_win_out, r_win_in = R_F - 1.0, R_F - 2.5
    phis = [math.radians(a) for a in (-72, -48, -24, 0, 24, 48, 72)]
    for ph in phis:
        d.poly(_win(0, 0, r_win_in, r_win_out, ph, 2.5), "wall")
    # strips
    if steam:
        gap_r = R_F
        ro = R_F + 0.5
        pts = [pol(0, 0, ro, -HALF + ARC * k / n) for k in range(n + 1)] + [pol(0, 0, R_F, -HALF + ARC * k / n) for k in range(n, -1, -1)]
        d.poly(pts, "oak")
        ro2 = ro + 0.0625
        pts = [pol(0, 0, ro2, -HALF + ARC * k / n) for k in range(n + 1)] + [pol(0, 0, ro, -HALF + ARC * k / n) for k in range(n, -1, -1)]
        d.poly(pts, "strap")
        top = ro2
    else:
        r0 = R_F
        for i, t in enumerate(layers):
            ri, ro = r0, r0 + t
            pts = [pol(0, 0, ro, -HALF + ARC * k / n) for k in range(n + 1)] + [pol(0, 0, ri, -HALF + ARC * k / n) for k in range(n, -1, -1)]
            d.poly(pts, "oak" if i % 2 == 0 else "oak2")
            r0 = ro
        top = r0
        # caul (1/4 in hardboard) over the stack
        pts = [pol(0, 0, top + 0.25, -HALF + ARC * k / n) for k in range(n + 1)] + [pol(0, 0, top, -HALF + ARC * k / n) for k in range(n, -1, -1)]
        d.poly(pts, "ply")
        top += 0.25
    # clamps: pad on the outside, bar through the window to the window back wall
    for ph in phis:
        if abs(ph) > HALF - 0.05:
            continue
        a = pol(0, 0, top + 0.35, ph)
        b = pol(0, 0, r_win_in + 0.1, ph)
        d.add(f'<line x1="{d.x(a[0]):.1f}" y1="{d.y(a[1]):.1f}" x2="{d.x(b[0]):.1f}" y2="{d.y(b[1]):.1f}" stroke="#1f4e79" stroke-width="5" stroke-linecap="round"/>')
        pad = pol(0, 0, top + 0.1, ph)
        d.add(f'<circle cx="{d.x(pad[0]):.1f}" cy="{d.y(pad[1]):.1f}" r="6" fill="#1f4e79"/>')
    d.add(f'<circle cx="{d.x(0):.1f}" cy="{d.y(0):.1f}" r="3" fill="#b0452b"/>')
    d.text(d.x(0) + 8, d.y(0) + 16, f"arc centre", "n", "start")
    pw = pol(0, 0, (r_win_in + r_win_out) / 2, math.radians(48))
    lx = d.x(R_F + 1.0)
    ly = d.y(-R_F * 0.45)
    d.leader(d.x(pw[0]), d.y(pw[1]), lx, ly, "clamp window 2½″ × 1½″, through both plies")
    d.text(lx + 3, ly + 16, "the clamp's fixed jaw bears on the window's back wall", "n", "start")
    pe = pol(0, 0, R_F - 0.4, math.radians(-85))
    lx2 = d.x(-R_F - 1.0)
    ly2 = d.y(-R_F * 0.2)
    d.leader(d.x(pe[0]), d.y(pe[1]), lx2, ly2, f"plate: two ¾″ ply layers glued = 1½″ thick", anchor="end")
    d.text(lx2 - 3, ly2 + 16, f"edge cut to R {frac(R_F)}", "n", "end")
    d.dim_h(-R_F, R_F, d.y(1.6) + 30, f"{frac(2 * R_F)} across the form at the spring line", pyo=d.y(1.6))
    ty = d.y(1.6) + 70
    if steam:
        lines = [
            f"Form radius {frac(R_F)} (springback allowance; the casing arc is R {frac(R_IN)} — test one strip).",
            "Strip ½″ thick × ⅞″ wide; steel strap ~1/16″ × 1″ on the OUTSIDE with end blocks screwed to the strap and the strip's ends against them.",
            "Bend from the centre window outward, tightening the clamps at every window in turn.",
            "Keep 1″ of web between the window and the curve; seal the plywood edge with wax or tape.",
            "Leave the strip clamped 24–48 h. Windows every 24° (about 4″ of arc at the edge).",
        ]
    else:
        lines = [
            f"Form radius {frac(R_F)} = lining inside radius. Cover the edge with packing tape or wax so epoxy can't bond to it.",
            "Stack: 8 strips 3/16″ (resawn) + 1 strip ¼″ on the outside = 1¾″; each ⅞″ wide.",
            "Spread slow-cure epoxy on every face, stack all 9, lay a ¼″ hardboard caul on the outside and clamp from the centre window outward.",
            "Windows every 24° (about 4″ of arc at the edge): 6″ F-clamps or deep-throat C-clamps reach through them.",
            "Cure 24 h. Trim the ends square after releasing.",
        ]
    for i, t in enumerate(lines):
        d.text(20, ty + 18 * i, t, "n", "start")
    d.save(path, "Archived niche arch bending form (" + ("steam" if steam else "cold") + ")", EXTRA)


def layout(path):
    """One-sheet dimensioned guide: elevation with every size, plus the parts drawn full-detail."""
    s = 15
    cx = SPAN / 2
    oy = 80 + (RISE + 0.5) * s
    d = Drawing(1240, int((RISE + LEG_H) * s) + 260, 170, oy, s=s)
    d.text(20, 26, f"Niche layout and measurements — front elevation, 1 in = {s} px (inches; mm in brackets)", "h", "start")
    mm = lambda v: f"{v * 25.4:.0f} mm"
    # wall either side
    d.rect(-CASE_OVERLAP - 1.2, -RISE - 1.6, -CASE_OVERLAP, LEG_H, "wall")
    d.rect(SPAN + CASE_OVERLAP, -RISE - 1.6, SPAN + CASE_OVERLAP + 1.2, LEG_H, "wall")
    # lining legs and staves (outline), then casing on top
    d.rect(0, 0, THK, LEG_H, "oak2")
    d.rect(SPAN - THK, 0, SPAN, LEG_H, "oak2")
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        d.poly([pol(cx, CY, R_OUT, p0), pol(cx, CY, R_OUT, p1), pol(cx, CY, R_IN, p1), pol(cx, CY, R_IN, p0)], "oak")
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        pts = [pol(cx, CY, R_IN, p0), pol(cx, CY, R_IN, p1), pol(cx, CY, R_CASE_C, p1), pol(cx, CY, R_CASE_C, p0)]
        d.add(f'<polygon fill="{"#f1dcb4" if i % 2 == 0 else "#e2c58f"}" fill-opacity=".75" stroke="#4a3320" stroke-width="1.2" points="' +
              ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts) + '"/>')
        a_ = pol(cx, CY, (R_IN + R_CASE_C) / 2, (p0 + p1) / 2)
        d.add(f'<text class="n" x="{d.x(a_[0]):.1f}" y="{d.y(a_[1])+4:.1f}" text-anchor="middle">{chr(65 + i)}</text>')
    for sign in (1, -1):
        o = pol(cx, CY, R_CASE_C, sign * HALF)
        i_ = pol(cx, CY, R_IN, sign * HALF)
        x_out, x_in = (SPAN + CASE_OVERLAP, SPAN - THK) if sign == 1 else (-CASE_OVERLAP, THK)
        d.add(f'<polygon fill="#f1dcb4" fill-opacity=".75" stroke="#4a3320" stroke-width="1.2" points="' +
              f'{d.x(o[0]):.1f},{d.y(o[1]):.1f} {d.x(i_[0]):.1f},{d.y(i_[1]):.1f} {d.x(x_in):.1f},{d.y(LEG_H):.1f} {d.x(x_out):.1f},{d.y(LEG_H):.1f}"/>')
    d.line(-CASE_OVERLAP - 0.8, 0, SPAN + CASE_OVERLAP + 0.8, 0, "ctr")
    d.text(d.x(-CASE_OVERLAP) - 4, d.y(0) - 5, "spring line", "n", "end")
    d.add(f'<circle cx="{d.x(cx):.1f}" cy="{d.y(CY):.1f}" r="3" fill="#b0452b"/>')
    d.text(d.x(cx) + 8, d.y(CY) + 4, f"arc centre, {frac(CY)} below the spring line", "n", "start")
    d.text(d.x(THK) + 14, d.y(11), f"inside R {frac(R_IN)}, outside R {frac(R_OUT)}", "n", "start")
    d.text(d.x(THK) + 14, d.y(12.2), f"casing outer corners R {R_CASE_C:.2f}″ (all about the arc centre)", "n", "start")
    # dimensions inside the niche
    d.dim_h(THK, SPAN - THK, d.y(6), f"{frac(CLEAR)} clear between the casings ({mm(CLEAR)})")
    d.dim_v(-CLEAR_RISE, 0, d.x(cx), f"inside rise {frac(CLEAR_RISE)} ({mm(CLEAR_RISE)})")
    # outside dims, bottom
    yb = d.y(LEG_H)
    d.dim_h(0, SPAN, yb + 26, f"{frac(SPAN)} lining, outside", pyo=yb)
    d.dim_h(-CASE_OVERLAP, SPAN + CASE_OVERLAP, yb + 56, f"{frac(SPAN + 2 * CASE_OVERLAP)} casing, outside", pyo=yb)
    # left side verticals
    xl = d.x(-CASE_OVERLAP) - 54
    d.dim_v(0, LEG_H, xl, f"straight sides {frac(LEG_H)}", pxo=d.x(-CASE_OVERLAP) - 6)
    d.dim_v(-RISE, LEG_H, xl - 40, f"{frac(RISE + LEG_H)} overall (to the outside crown)", pxo=d.x(-CASE_OVERLAP) - 6)
    # right side: outside rise
    d.dim_v(-RISE, 0, d.x(SPAN + CASE_OVERLAP) + 40, f"outside rise {frac(RISE)}", pxo=d.x(SPAN + CASE_OVERLAP) + 6)
    # casing width call-out on the left leg
    yw = d.y(26)
    d.dim_h(-CASE_OVERLAP, THK, yw, "", pyo=None)
    d.text(d.x(THK) + 14, yw + 4, f"leg casing {frac(CASE_W)} wide × {frac(CASE_T)} thick", "n", "start")
    d.dim_h(-CASE_OVERLAP, 0, d.y(31), "", pyo=None)
    d.text(d.x(THK) + 14, d.y(31) + 4, f"{frac(CASE_OVERLAP)} of the casing laps onto the wall", "n", "start")
    d.text(d.x(cx), d.y(LEG_H) + 90, f"Casing inner edge is flush with the lining's inside face. Casing joints fall on the stave joints. Niche {frac(DEPTH)} deep.", "n", "middle")
    # ---- parts, right-hand column ----
    px0 = 760
    # 1: stave
    s2 = 40
    y1 = 80
    d.add(f'<text class="h" x="{px0}" y="{y1-12}" text-anchor="start">1 · Stave, ×{N_CUT} (use {N_STAVES}) — {frac(THK)} stock, {frac(STAVE_LEN)} long</text>')
    sd = Drawing(1, 1, px0 + 40, y1 + 24, s=s2)
    ox0 = (W_OUT - W_IN) / 2
    sd.poly([(0, 0), (W_OUT, 0), (W_OUT - ox0, THK), (ox0, THK)], "oak")
    d.p.extend(sd.p)
    d.add(f'<text class="t" x="{sd.x(W_OUT/2):.1f}" y="{sd.y(0)-4:.1f}" text-anchor="middle">{W_OUT:.2f}″ outside face (wide, up on the saw)</text>')
    d.add(f'<text class="t" x="{sd.x(W_OUT/2):.1f}" y="{sd.y(THK)+16:.1f}" text-anchor="middle">{W_IN:.2f}″ inside face</text>')
    d.add(f'<text class="n" x="{sd.x(0):.1f}" y="{sd.y(THK)+34:.1f}" text-anchor="start">each edge bevelled {math.degrees(BEVEL):.1f}° (blade tilt); {frac(THK)} thick</text>')
    # 2: lining leg
    y2 = 200
    d.add(f'<text class="h" x="{px0}" y="{y2-12}" text-anchor="start">2 · Lining leg, ×2 — {frac(THK)} × 6″ × {frac(LEG_H)} (long point)</text>')
    drop = THK * math.tan(math.radians(LEG_BEVEL))
    ld = Drawing(1, 1, px0 + 60, y2 + 4, s=s2)
    ld.poly([(0, 0), (THK, drop), (THK, 1.8), (0, 1.8)], "oak2")
    d.p.extend(ld.p)
    d.add(f'<text class="n" x="{ld.x(THK)+14:.1f}" y="{ld.y(drop)+4:.1f}" text-anchor="start">top cut {LEG_BEVEL:.1f}° (blade tilted), matching the end stave</text>')
    d.add(f'<text class="n" x="{ld.x(THK)+14:.1f}" y="{ld.y(drop)+20:.1f}" text-anchor="start">end stave sits {END_TURN:.1f}° off vertical; its leg-side edge is bevelled {LEG_BEVEL:.1f}° too</text>')
    d.add(f'<text class="n" x="{ld.x(THK)+14:.1f}" y="{ld.y(drop)+36:.1f}" text-anchor="start">Domino fence {90 - LEG_BEVEL:.1f}°; three 5×30 per joint at 1″, 3″, 5″ across the depth</text>')
    # 3: casing segment
    y3 = 340
    d.add(f'<text class="h" x="{px0}" y="{y3-12}" text-anchor="start">3 · Casing segment, ×{N_CASE_CUT} (use {N_STAVES}) — {frac(CASE_T)} × {frac(CASE_W)}</text>')
    cd = Drawing(1, 1, px0 + 120, y3 + 28, s=s2)
    cd.poly([(-SEG_LONG / 2, 0), (SEG_LONG / 2, 0), (SEG_SHORT / 2, CASE_W), (-SEG_SHORT / 2, CASE_W)], "oak")
    d.p.extend(cd.p)
    d.add(f'<text class="t" x="{cd.x(0):.1f}" y="{cd.y(0)-4:.1f}" text-anchor="middle">outer edge {SEG_LONG:.2f}″ (long point)</text>')
    d.add(f'<text class="t" x="{cd.x(0):.1f}" y="{cd.y(CASE_W)+16:.1f}" text-anchor="middle">inner edge {SEG_SHORT:.2f}″ (short point)</text>')
    d.add(f'<text class="t" x="{cd.x(SEG_LONG/2)+10:.1f}" y="{cd.y(CASE_W/2)+4:.1f}" text-anchor="start">{frac(CASE_W)}</text>')
    d.add(f'<text class="n" x="{px0}" y="{cd.y(CASE_W)+36:.1f}" text-anchor="start">both ends mitred {SEG_MITRE:.2f}° off square, opposite ways; one 5×30 Domino per joint</text>')
    # 4: leg casing
    y4 = 520
    d.add(f'<text class="h" x="{px0}" y="{y4-12}" text-anchor="start">4 · Leg casing, ×2 — {frac(CASE_T)} × {frac(CASE_W)} × {LEG_CASE_LONG:.2f}″ (long point)</text>')
    lcd = Drawing(1, 1, px0 + 80, y4 + 6, s=s2)
    lcd_drop = CASE_W * math.tan(math.radians(LEG_CASE_BEVEL))
    lcd.poly([(0, 0), (CASE_W, lcd_drop), (CASE_W, 2.0), (0, 2.0)], "oak")
    d.p.extend(lcd.p)
    d.add(f'<text class="n" x="{lcd.x(CASE_W)+14:.1f}" y="{lcd.y(lcd_drop)+4:.1f}" text-anchor="start">top cut {LEG_CASE_BEVEL:.1f}° off square, across the {frac(CASE_W)} face</text>')
    d.add(f'<text class="n" x="{lcd.x(CASE_W)+14:.1f}" y="{lcd.y(lcd_drop)+20:.1f}" text-anchor="start">short point {LEG_CASE_SHORT:.2f}″; meets segments A and I</text>')
    d.add(f'<text class="n" x="{lcd.x(CASE_W)+14:.1f}" y="{lcd.y(lcd_drop)+36:.1f}" text-anchor="start">one 5×30 Domino across the joint</text>')
    # 5: key numbers
    y5 = 665
    d.add(f'<text class="h" x="{px0}" y="{y5}" text-anchor="start">5 · Key numbers</text>')
    keys = [f"arc {math.degrees(ARC):.1f}° = {N_STAVES} × {math.degrees(PER):.1f}°; curved length {frac(CURVED_LEN)}",
            f"inside R {frac(R_IN)} ({R_IN:.2f}″), outside R {frac(R_OUT)} ({R_OUT:.2f}″), casing corners R {R_CASE_C:.2f}″",
            f"glue-up rib {frac(RIB_W)} wide × {frac(RIB_H)} tall at the centre, sides {frac(RIB_SIDE)}",
            f"rib arc centre {frac(RIB_ARC_CY)} above the rib's bottom edge",
            f"blade tilt {math.degrees(BEVEL):.1f}° (gauge reads {90 - math.degrees(BEVEL):.1f}° off the table)",
            f"niche {frac(DEPTH)} deep; grain runs along the depth on every lining part"]
    for k, t in enumerate(keys):
        d.add(f'<text class="n" x="{px0}" y="{y5 + 20 + 16 * k}" text-anchor="start">{t}</text>')
    d.save(path, "Niche arch, dimensioned layout", EXTRA)

if __name__ == "__main__":
    check()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    elevation(os.path.join(out, "niche-arch-elevation-v2.svg"))
    form(os.path.join(out, "niche-arch-form-v2.svg"))
    casing(os.path.join(out, "niche-arch-casing-mitred.svg"))
    layout(os.path.join(out, "niche-arch-layout.svg"))
    casing_bent(os.path.join(out, "niche-arch-casing-bent.svg"))
    bend_form(os.path.join(out, "niche-arch-bend-form-steam.svg"), "steam")
    bend_form(os.path.join(out, "niche-arch-bend-form-cold.svg"), "cold")
    print(f"R_out={R_OUT:.3f} R_in={R_IN:.3f} arc={math.degrees(ARC):.1f}° per stave={math.degrees(PER):.2f}° "
          f"bevel={math.degrees(BEVEL):.2f}° curved length={CURVED_LEN:.2f} centre {CY:.2f} below spring")
    print(f"3/4 stock: outside {W_OUT:.3f} inside {W_IN:.3f}; 1 in stock: outside {stave_w(R_OUT):.3f} inside {stave_w(R_OUT-1):.3f}")
    print(f"7 staves: per {math.degrees(ARC/7):.1f}° bevel {math.degrees(ARC/14):.1f}° outside face {2*R_OUT*math.sin(ARC/14):.2f}")
    print(f"end stave off vertical {END_TURN:.1f}°, leg bevel {LEG_BEVEL:.1f}°")
    print(f"rib {RIB_W:.2f} wide, {RIB_H:.2f} tall at centre, sides {RIB_SIDE:.2f}")
    print("cold strips", [round((R_IN + sum(COLD_LAYERS[:k]) + t / 2) * ARC, 2) for k, t in enumerate(COLD_LAYERS)])
    print(f"bent strips {[round(L, 1) for L in BENT_LEN]} (layers {BENT_LAYERS})")
    print(f"casing segment: long {SEG_LONG:.2f} short {SEG_SHORT:.2f} wide {CASE_W:.2f} mitre {SEG_MITRE:.2f}° each end; outer corner radius {R_CASE_C:.2f}; leg-casing bevel {LEG_CASE_BEVEL:.1f}°")
    print("wrote 7 SVGs to", os.path.normpath(out))
