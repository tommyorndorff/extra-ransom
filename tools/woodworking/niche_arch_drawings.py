#!/usr/bin/env python3
"""SVG drawings for the Staved White Oak Niche Arch plan.

Usage: python3 tools/woodworking/niche_arch_drawings.py
Writes public/static/woodworking/niche-arch-{elevation,form}.svg and prints the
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


# ---- niche (stated: owner's hand sketch; verify with a cardboard template) ----
SPAN = 23.0            # width between the straight sides
RISE = 9.0             # arch rise over the span
LEG_H = 35.0           # straight sides below the spring line
DEPTH = 6.0            # niche depth = stave length direction (grain runs this way)
# ---- stave design (design) -------------------------------------------------
THK = 0.75             # stock thickness
N_STAVES = 9
N_CUT = 12             # cut spares
STAVE_LEN = DEPTH + 0.25
# ---- glue-up form (design) ---------------------------------------------------
RIB_ARC_CY = 1.5       # arc centre above the rib's bottom edge
BASE_W, BASE_D = 24.0, 7.0
RIB_C_C = 3.25         # centre to centre; 1-1/2 in from each stave end

# ---- casing: steam-bent laminated band over the front edge (design) ------------
CASE_OVERLAP = 1.25    # casing laps this far onto the wall past the lining's outside face
CASE_T = 0.75          # casing thickness off the wall (the strips' width, before planing flush)
LAYER_T = 0.5          # radial thickness of each steam-bent strip
N_LAYERS = 4
SPRING_FORM = 10.0     # bending-form radius; oak springs back toward ~R_IN (est., test a strip)
CASE_W = THK + CASE_OVERLAP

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
LAYER_LEN = [(R_IN + LAYER_T * (k + 0.5)) * ARC for k in range(N_LAYERS)]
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
    assert abs(R_OUT - 11.847) < 0.01
    assert abs(math.degrees(ARC) - 152) < 0.2
    assert abs(math.degrees(PER) - 16.9) < 0.1
    assert abs(math.degrees(BEVEL) - 8.45) < 0.05
    assert abs(W_OUT - 3.48) < 0.01 and abs(W_IN - 3.26) < 0.01
    assert abs(LEG_BEVEL - 11.2) < 0.1
    assert abs(RIB_W - 21.5) < 0.1 and abs(RIB_H - 12.6) < 0.1
    assert abs(CASE_W - N_LAYERS * LAYER_T) < 1e-9
    assert abs(LEG_CASE_BEVEL - 13.9) < 0.1
    assert RIB_ARC_CY + 2 * 0 < RIB_H and RIB_C_C / 2 + 1.5 + 0.0 <= STAVE_LEN / 2 + 0.01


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
    r_out_c = R_IN + CASE_W
    d = Drawing(1000, int((RISE + LEG_H) * s) + 200, 170, 100 + (RISE + CASE_OVERLAP) * s, s=s)
    d.text(20, 26, f"Casing: {N_LAYERS} steam-bent strips glued into a {frac(CASE_W)} band — 1 in = {s} px", "h", "start")
    # lining ring (faint) and legs
    for i in range(N_STAVES):
        p0 = -HALF + PER * i
        p1 = p0 + PER
        d.poly([pol(cx, CY, R_OUT, p0), pol(cx, CY, R_OUT, p1), pol(cx, CY, R_IN, p1), pol(cx, CY, R_IN, p0)], "oak")
    d.rect(0, 0, THK, LEG_H, "oak2")
    d.rect(SPAN - THK, 0, SPAN, LEG_H, "oak2")
    # bent casing: concentric layers, alternating tone
    n = 40
    for k in range(N_LAYERS):
        ri, ro = R_IN + LAYER_T * k, R_IN + LAYER_T * (k + 1)
        pts = [pol(cx, CY, ro, -HALF + ARC * j / n) for j in range(n + 1)]
        pts += [pol(cx, CY, ri, -HALF + ARC * j / n) for j in range(n, -1, -1)]
        d.add(f'<polygon fill="{"#f1dcb4" if k % 2 == 0 else "#e2c58f"}" fill-opacity=".92" stroke="#4a3320" stroke-width="1" points="' +
              ' '.join(f'{d.x(a):.1f},{d.y(b):.1f}' for a, b in pts) + '"/>')
    # leg casing: straight, top cut at LEG_CASE_BEVEL to meet the square end of the bent piece
    for sign in (1, -1):
        o = pol(cx, CY, r_out_c, sign * HALF)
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
    d.leader(d.x(cx + 6), d.y(CY - (R_IN + 1.0) * math.cos(0.5)) , lx, d.y(-RISE) + 40,
             f"{N_LAYERS} strips, {frac(LAYER_T)} thick × {frac(CASE_T + 0.125)} wide, glued face to face")
    d.text(lx + 3, d.y(-RISE) + 58, f"inner edge flush with the lining's inside face (R {frac(R_IN)})", "n", "start")
    d.text(lx + 3, d.y(-RISE) + 74, f"outer edge R {frac(r_out_c)}; laps {frac(CASE_OVERLAP)} onto the wall", "n", "start")
    d.leader(d.x(0.2), d.y(0), lx, d.y(2),
             f"leg casing top cut {LEG_CASE_BEVEL:.1f}° to meet the square-cut bent end")
    d.text(d.x(cx) + 8, d.y(CY) + 4, "same arc centre as the lining", "n", "start")
    # section through the crown, large scale
    s2 = 44
    sx, sy = 660, d.y(17)
    sd = Drawing(1000, 10, sx, sy, s=s2)
    d.add(f'<text class="h" x="{sx-40}" y="{sy-82}" text-anchor="start">Section through the crown (1 in = {s2} px)</text>')
    sd.rect(-3, -CASE_OVERLAP - 0.5, 0, 0, "wall")
    sd.rect(-3, 0, 0, THK, "oak")
    for k in range(N_LAYERS):
        y0 = -CASE_OVERLAP + LAYER_T * k
        sd.rect(0, y0, CASE_T, y0 + LAYER_T, "oak" if k % 2 == 0 else "oak2")
        d.add(f'<text class="n" x="{sd.x(CASE_T)+8:.1f}" y="{sd.y(y0 + LAYER_T/2)+4:.1f}" text-anchor="start">layer {N_LAYERS - k}{" (outside)" if k == 0 else " (inside)" if k == N_LAYERS - 1 else ""}</text>')
    d.p.extend(sd.p)
    d.add(f'<text class="n" x="{sd.x(-2.95):.1f}" y="{sd.y(-0.6):.1f}" text-anchor="start">wall</text>')
    d.add(f'<text class="n" x="{sd.x(-2.95):.1f}" y="{sd.y(0.45):.1f}" text-anchor="start">stave</text>')
    d.add(f'<text class="n" x="{sd.x(0):.1f}" y="{sd.y(THK)+34:.1f}" text-anchor="start">room →  casing {frac(CASE_T)} thick after planing; strips cut {frac(CASE_T + 0.125)} wide</text>')
    d.add(f'<text class="n" x="{sd.x(-3):.1f}" y="{sd.y(THK)+54:.1f}" text-anchor="start">Strip lengths, layer 1 to 4: ' +
          ', '.join(frac(L) for L in LAYER_LEN) + f'</text>')
    d.add(f'<text class="n" x="{sd.x(-3):.1f}" y="{sd.y(THK)+70:.1f}" text-anchor="start">Cut the blanks about 6″ longer than these.</text>')
    d.text(20, d.y(LEG_H) + 80, f"Bend each strip on a {frac(SPRING_FORM)}-radius form (to allow for springback), dry it clamped, then glue the four on a {frac(R_IN)}-radius form. Leg casing is straight stock.", "n", "start")
    d.save(path, "Staved white oak niche arch, steam-bent casing", EXTRA)


if __name__ == "__main__":
    check()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    elevation(os.path.join(out, "niche-arch-elevation.svg"))
    form(os.path.join(out, "niche-arch-form.svg"))
    casing(os.path.join(out, "niche-arch-casing.svg"))
    print(f"R_out={R_OUT:.3f} R_in={R_IN:.3f} arc={math.degrees(ARC):.1f}° per stave={math.degrees(PER):.2f}° "
          f"bevel={math.degrees(BEVEL):.2f}° curved length={CURVED_LEN:.2f} centre {CY:.2f} below spring")
    print(f"3/4 stock: outside {W_OUT:.3f} inside {W_IN:.3f}; 1 in stock: outside {stave_w(R_OUT):.3f} inside {stave_w(R_OUT-1):.3f}")
    print(f"7 staves: per {math.degrees(ARC/7):.1f}° bevel {math.degrees(ARC/14):.1f}° outside face {2*R_OUT*math.sin(ARC/14):.2f}")
    print(f"end stave off vertical {END_TURN:.1f}°, leg bevel {LEG_BEVEL:.1f}°")
    print(f"rib {RIB_W:.2f} wide, {RIB_H:.2f} tall at centre, sides {RIB_SIDE:.2f}")
    print(f"casing strip lengths {[round(L, 1) for L in LAYER_LEN]}, leg-casing bevel {LEG_CASE_BEVEL:.1f}°")
    print("wrote 3 SVGs to", os.path.normpath(out))
