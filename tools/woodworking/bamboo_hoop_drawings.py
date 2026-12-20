#!/usr/bin/env python3
"""Drawings for the laminated Tonkin bamboo hoop
(src/content/docs/docs/rods-and-fishing/making/accessories/bamboo-net-hoop.md).

Usage: python3 tools/woodworking/bamboo_hoop_drawings.py
Writes public/static/woodworking/bamboo-hoop-{section,forms,node-map,tamo-caul-template,teardrop-caul-template}.svg
and prints the numbers the page quotes.

The hoop shapes are the tamo's and the teardrop net's, imported from tamo_net_drawings.py and
teardrop_net_drawings.py, so their bending forms, throat cauls, spacers and paper templates are
used unchanged. What a lamination adds is pressure all the way round: a ring of outer caul
segments, each pushed onto the stack by a wedge against a keeper. This script draws those, the
lamination section and a map of where nodes may and may not go along each strip.

For the 1:1 caul templates (lay them over the form templates of the two net pages):
  python3 tools/woodworking/print_tiles.py public/static/woodworking/bamboo-hoop-tamo-caul-template.svg --ppi 40 --grid
  python3 tools/woodworking/print_tiles.py public/static/woodworking/bamboo-hoop-teardrop-caul-template.svg --ppi 40 --grid
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
import tamo_net_drawings as tamo
import teardrop_net_drawings as tear
from tamo_net_drawings import frac, poly, polyline, EXTRA as _EXTRA

OUT = tamo.OUT
EXTRA = _EXTRA + """<style>
  .cane{fill:#e8d39a;stroke:#6b5a2a;stroke-width:1}
  .canep{fill:#f3e6c0;stroke:#6b5a2a;stroke-width:1}
  .enamel{fill:none;stroke:#7a8a3a;stroke-width:2.4}
  .glueline{fill:none;stroke:#b8860b;stroke-width:1.6}
  .keep{fill:#f2c9c2;stroke:#b03a2e;stroke-width:1}
  .ok{fill:#d9ead3;stroke:#5b8a4e;stroke-width:1}
  .leg{fill:#e2e2e2;stroke:#777;stroke-width:1}
  .node{stroke:#4a3320;stroke-width:2.2}
</style>"""

# -- laminations (chosen) ----------------------------------------------------------------------
N_LAM = 4
LAM_T = 1 / 16            # each lamination, planed flat and parallel
LAM_W = 0.75              # rough width; the glued hoop is planed to the strip depth D
LAM_L = 48.0              # cut length, both hoops
CANE = 0.80               # Tonkin cane density, g/cm3 (est.)
CULM_D = 2.0              # butt-section culm diameter worth choosing for wide strips (est.)
MAX_STRAIN = 0.008        # no lamination stretched more than this at its tightest bend
NODE_GAP = 2.0            # nodes in adjacent laminations at least this far apart along the hoop
NODE_CLEAR = 0.5          # and kept this far clear of each throat curve's ends

# -- outer caul ring (chosen) -------------------------------------------------------------------
RING_W = 1.25             # width of each ply segment, outward from the stack
SEG_GAP = 0.125           # gap between segments so each can close on the stack
N_SEG = 6                 # segments round the head and sides, one hoop
WEDGE_GAP = 0.375
KEEPER = (1.25, 0.75)     # keeper block: along, out
BASE = (17.0, 22.0)       # both forms move onto a larger base to make room for the ring

T, D = tamo.T, tamo.D
SHAPES = (("tamo", tamo), ("teardrop", tear))


def strain(t, r):
    """Outer-fibre strain of a strip t thick bent to a centreline radius r."""
    return t / (2 * r)


def bends(m):
    """(name, centreline radius of the strip, reverse?) for each curve of hoop m."""
    if m is tamo:
        return [("head", tamo.RC, False), ("neck", tamo.R_REV, True)]
    return [("head arc", tear.R1, False), ("side arcs", tear.R2, False), ("throat", tear.R3, True)]


def worst_lamination(r, reverse):
    """The tightest lamination in a curve: nearest the curve's centre."""
    k = -1 if not reverse else 1       # head: innermost lamination; reverse curve: outermost
    return r + k * (T / 2 - LAM_T / 2)


def caul_top(m):
    return max(y for _, y in m.caul(1))


def ring_path(m):
    """The strip's path where the ring presses: above the throat cauls."""
    top = caul_top(m) + 0.2
    r = T / 2 + RING_W
    return [q for q in m.strip_path() if min(q[1], q[1] + q[3] * r) > top]


def segments(m):
    """Ring segments as polygons, and for each the point and outward normal at its middle."""
    p = ring_path(m)
    s0, s1 = p[0][4], p[-1][4]
    span = (s1 - s0 - SEG_GAP * (N_SEG - 1)) / N_SEG
    out = []
    for i in range(N_SEG):
        a = s0 + i * (span + SEG_GAP)
        b = a + span
        pts = [q for q in p if a <= q[4] <= b]
        inner = [(x + nx * T / 2, y + ny * T / 2) for x, y, nx, ny, _ in pts]
        outer = [(x + nx * (T / 2 + RING_W), y + ny * (T / 2 + RING_W)) for x, y, nx, ny, _ in pts]
        mid = min(pts, key=lambda q: abs(q[4] - (a + b) / 2))
        out.append((inner + list(reversed(outer)), mid))
    return out


def keeper_and_wedge(mid):
    x, y, nx, ny, _ = mid
    tx, ty = -ny, nx
    r0 = T / 2 + RING_W + WEDGE_GAP
    w, h = KEEPER
    ox, oy = x + nx * r0, y + ny * r0
    kp = [(ox - tx * w / 2, oy - ty * w / 2), (ox + tx * w / 2, oy + ty * w / 2),
          (ox + tx * w / 2 + nx * h, oy + ty * w / 2 + ny * h), (ox - tx * w / 2 + nx * h, oy - ty * w / 2 + ny * h)]
    ix, iy = x + nx * (T / 2 + RING_W + 0.03), y + ny * (T / 2 + RING_W + 0.03)
    wd = [(ix - tx * 0.5, iy - ty * 0.5), (ox - tx * 0.5, oy - ty * 0.5), (ox + tx * 0.5, oy + ty * 0.5),
          (ix + tx * 0.05, iy + ty * 0.05)]
    return kp, wd


def spacer(m):
    if m is tamo:
        return [(-tamo.W_TONGUE / 2, tamo.YR), (tamo.W_TONGUE / 2, tamo.YR),
                (tamo.W_TONGUE / 2, tamo.Y_END - 0.5), (-tamo.W_TONGUE / 2, tamo.Y_END - 0.5)]
    return tear.wedge_spacer()


def extents(m):
    pts = []
    for seg, mid in segments(m):
        kp, _ = keeper_and_wedge(mid)
        pts += kp
    for sd in (-1, 1):
        pts += m.caul(sd)
    pts += spacer(m)
    xs, ys = [x for x, _ in pts], [y for _, y in pts]
    return min(xs), max(xs), min(ys), max(ys)


def ytop(m):
    return extents(m)[3] + 0.5


def zones(m):
    """Along one strip, from its left end (0) to its right end: (start, end, kind)."""
    p = m.strip_path()
    s_min = p[0][4]
    L = p[-1][4] - s_min
    if m is tamo:
        rev_lo, rev_hi = tamo.L_HALF - tamo.L_REV, tamo.L_HALF
    else:
        rev_lo, rev_hi = tear.L_HALF - tear.R3 * tear.G["arc_rev"], tear.L_HALF
    leg_len = L / 2 - rev_hi
    z = []
    for sgn in (-1, 1):
        a, b = sorted((sgn * rev_lo, sgn * rev_hi))
        z.append((a - NODE_CLEAR - s_min, b + NODE_CLEAR - s_min, "keep"))
    z.append((0, leg_len, "leg"))
    z.append((L - leg_len, L, "leg"))
    return L, z, -s_min


# -- drawings -----------------------------------------------------------------------------------------
def section(path):
    d = Drawing(1060, 520, 0, 0, s=1)
    d.text(30, 30, "Where the laminations come from, and how they stack", "h", "start")
    # culm cross-section, 3:1
    k = 3 * 40
    cx, cy = 210, 250
    ro = CULM_D / 2
    wall = 0.25
    d.add(f'<circle class="canep" cx="{cx}" cy="{cy}" r="{ro * k:.1f}"/>')
    d.add(f'<circle cx="{cx}" cy="{cy}" r="{(ro - 0.07) * k:.1f}" style="fill:#e8d39a;stroke:none"/>')
    d.add(f'<circle cx="{cx}" cy="{cy}" r="{(ro - wall) * k:.1f}" style="fill:#fff;stroke:#6b5a2a"/>')
    d.add(f'<circle class="enamel" cx="{cx}" cy="{cy}" r="{ro * k:.1f}"/>')
    # one strip blank, LAM_W wide, at the top; the flat lamination inside it
    hw = LAM_W / 2
    sag = ro - math.sqrt(ro * ro - hw * hw)
    yt = cy - (ro - sag) * k
    d.add(f'<rect x="{cx - hw * k:.1f}" y="{yt:.1f}" width="{2 * hw * k:.1f}" height="{LAM_T * k:.1f}" '
          'style="fill:none;stroke:#b03a2e;stroke-width:1.6"/>')
    d.add(f'<rect x="{cx - hw * k:.1f}" y="{yt + (LAM_T + 0.03) * k:.1f}" width="{2 * hw * k:.1f}" height="{LAM_T * k:.1f}" '
          'style="fill:none;stroke:#b03a2e;stroke-width:1;stroke-dasharray:4 3"/>')
    d.leader(cx + hw * k, yt + 4, cx + 150, yt - 40, f"first lamination: {frac(LAM_T)} under the flattened enamel", "start")
    d.leader(cx + hw * k, yt + (LAM_T + 0.06) * k, cx + 150, yt - 20, "second (dashed): pith side, a middle lamination", "start")
    d.leader(cx - ro * k * 0.7, cy - ro * k * 0.7, cx - 170, cy - 150, "enamel and the dense power fibres", "start")
    d.text(cx, cy + ro * k + 30, f"Culm about {frac(CULM_D)} across, 3:1. A {frac(LAM_W)}-wide flat strip", "n")
    d.text(cx, cy + ro * k + 46, f"from a round wall loses {sag:.3f}″ of the crown when flattened (est.)", "n")
    # lamination stack, 8:1
    k2 = 8 * 40
    ox, oy = 640, 250
    labels = ["outer: densest strip, enamel side out", "middle: pith-side strip is fine",
              "middle: pith-side strip is fine", "inner: densest strip, enamel side in"]
    for i in range(N_LAM):
        x0 = ox + (T / 2 - (i + 1) * LAM_T) * k2
        cls = "cane" if i in (0, N_LAM - 1) else "canep"
        d.add(f'<rect class="{cls}" x="{x0:.1f}" y="{oy - D / 2 * k2:.1f}" width="{LAM_T * k2:.1f}" height="{D * k2:.1f}"/>')
    for i in range(1, N_LAM):
        x = ox + (T / 2 - i * LAM_T) * k2
        d.add(f'<line class="glueline" x1="{x:.1f}" y1="{oy - D / 2 * k2:.1f}" x2="{x:.1f}" y2="{oy + D / 2 * k2:.1f}"/>')
    # groove and hole
    gx = ox + (T / 2 - tamo.GROOVE_D) * k2
    d.add(f'<rect x="{gx:.1f}" y="{oy - tamo.GROOVE_W / 2 * k2:.1f}" width="{tamo.GROOVE_D * k2 + 1:.1f}" '
          f'height="{tamo.GROOVE_W * k2:.1f}" style="fill:#fff;stroke:none"/>')
    d.add(f'<rect class="void" x="{ox - T / 2 * k2:.1f}" y="{oy - tamo.HOLE_D / 2 * k2:.1f}" '
          f'width="{(T - tamo.GROOVE_D) * k2:.1f}" height="{tamo.HOLE_D * k2:.1f}"/>')
    rows = [(ox + (T / 2 - LAM_T / 2) * k2, oy - D / 2 * k2 - 18, labels[0], "start"),
            (ox + (T / 2 - 1.5 * LAM_T) * k2, oy - D / 2 * k2 - 40, labels[1], "start"),
            (ox + (T / 2 - 3.5 * LAM_T) * k2, oy + D / 2 * k2 + 30, labels[3], "end")]
    for x, y, lab, an in rows:
        d.add(f'<line class="ext" x1="{x:.1f}" y1="{oy + (-D / 2 if y < oy else D / 2) * k2:.1f}" x2="{x:.1f}" y2="{y + 4:.1f}"/>')
        d.text(x + (4 if an == "start" else -4), y, lab, "n", an)
    d.leader(gx + 6, oy, ox + T / 2 * k2 + 60, oy - 40, "groove runs along the fibres, through the outer lamination", "start")
    d.leader(ox, oy + tamo.HOLE_D / 2 * k2, ox + T / 2 * k2 + 60, oy + 40, "hole: brad point, slow, then thin epoxy", "start")
    d.leader(ox + (T / 2 - LAM_T) * k2, oy + D / 4 * k2, ox + T / 2 * k2 + 60, oy + 90, "3 epoxy glue lines, enamel sanded off", "start")
    d.add(f'<line class="dim" x1="{ox - T / 2 * k2:.1f}" y1="{oy + D / 2 * k2 + 60:.1f}" x2="{ox + T / 2 * k2:.1f}" '
          f'y2="{oy + D / 2 * k2 + 60:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(ox, oy + D / 2 * k2 + 76, f"{N_LAM} × {frac(LAM_T)} = {frac(T)}", "t")
    d.text(ox - T / 2 * k2 - 14, oy, f"{frac(D)}", "t", "end")
    d.text(ox - 60, 64, "Hoop section, 8:1 (inside face left)", "h", "start")
    d.save(path, "A Tonkin culm section showing where flat laminations come from, and the four-lamination hoop section", EXTRA)


def forms(path):
    s = 20
    w, h = BASE
    d = Drawing(int(2 * w * s + 140), int(h * s + 150), 0, 0, s=s)
    d.text(30, 30, "Lamination forms: the nets' own forms, throat cauls and spacers, plus a ring of outer cauls", "h", "start")
    d.text(30, 50, f"{N_SEG} ply segments per hoop, {frac(RING_W)} wide, each pushed onto the stack by a wedge against a keeper",
           "n", "start")
    for i, (name, m) in enumerate(SHAPES):
        yt = ytop(m)
        d.ox, d.oy = 40 + (w / 2) * s + i * (w * s + 60), 80 + yt * s
        d.poly(tamo.flip([(-w / 2, yt), (w / 2, yt), (w / 2, yt - h), (-w / 2, yt - h)]), "base")
        p = m.strip_path()
        d.poly(tamo.flip(m.form_outline(p)), "ply")
        d.poly(tamo.flip(spacer(m)), "hard")
        for sd in (-1, 1):
            d.poly(tamo.flip(m.caul(sd)), "hard")
        d.poly(tamo.flip(tamo.strip_outline(p)), "cane")
        for seg, mid in segments(m):
            d.poly(tamo.flip(seg), "ply")
            kp, wd = keeper_and_wedge(mid)
            d.poly(tamo.flip(kp), "hard")
            d.poly(tamo.flip(wd), "oakd")
        d.text(d.x(0), d.y(-(yt - h)) + 22, f"{name}: base {frac(w)} × {frac(h)}", "h")
    d.save(path, "Lamination forms for the tamo and teardrop hoops: ply form, throat cauls, spacer, a ring of outer caul segments with keepers and wedges", EXTRA)


def node_map(path):
    s = 18
    d = Drawing(1060, 330, 0, 0, s=s)
    d.text(30, 30, "Where nodes may go, along each lamination (its left end at the left)", "h", "start")
    d.text(30, 50, f"red: keep nodes out (each throat curve, ± {frac(NODE_CLEAR)}); grey: legs, glued to the handle; "
           f"stagger nodes ≥ {frac(NODE_GAP)} between neighbouring laminations", "n", "start")
    for i, (name, m) in enumerate(SHAPES):
        L, z, tip = zones(m)
        y0 = 100 + i * 110
        d.ox, d.oy = 60, y0
        d.add(f'<rect class="ok" x="{d.x(0):.1f}" y="{y0:.1f}" width="{L * s:.1f}" height="26"/>')
        for a, b, kind in z:
            d.add(f'<rect class="{kind}" x="{d.x(a):.1f}" y="{y0:.1f}" width="{(b - a) * s:.1f}" height="26"/>')
        d.add(f'<line class="tick" x1="{d.x(tip):.1f}" y1="{y0 - 6:.1f}" x2="{d.x(tip):.1f}" y2="{y0 + 32:.1f}"/>')
        d.text(d.x(tip), y0 - 10, "tip (middle mark)", "n")
        d.text(d.x(0), y0 - 10, f"{name}: hoop strip {L:.1f}″ as cut", "h", "start")
        for a, b, kind in z:
            if kind == "keep":
                d.text(d.x((a + b) / 2), y0 + 44, f"{frac(a)}–{frac(b)}", "n")
        for k in range(0, int(L) + 1, 6):
            d.add(f'<line class="ext" x1="{d.x(k):.1f}" y1="{y0 + 26:.1f}" x2="{d.x(k):.1f}" y2="{y0 + 32:.1f}"/>')
    d.text(60, 316, f"Cut every lamination {frac(LAM_L)} and centre it on its middle mark; the map's ends sit inside the extra.",
           "n", "start")
    d.save(path, "Node map: keep-out zones at the throat curves and the glued legs, along each hoop's laminations", EXTRA)


def caul_template(path, m, title):
    s = 40
    w, h = BASE
    yt = ytop(m)
    d = Drawing(int(w * s + 80), int(h * s + 80), 0, 0, s=s)
    d.ox, d.oy = 40 + (w / 2) * s, 40 + yt * s
    p = m.strip_path()
    d.poly(tamo.flip(m.form_outline(p)), "thin")
    d.poly(tamo.flip(tamo.strip_outline(p)), "thin")
    for sd in (-1, 1):
        d.poly(tamo.flip(m.caul(sd)), "thin")
    for i, (seg, mid) in enumerate(segments(m)):
        d.poly(tamo.flip(seg), "cut")
        kp, _ = keeper_and_wedge(mid)
        d.poly(tamo.flip(kp), "thin")
        x, y, nx, ny, _ = mid
        q = (x + nx * (T / 2 + RING_W / 2), y + ny * (T / 2 + RING_W / 2))
        d.text(d.x(q[0]), d.y(-q[1]) + 4, str(i + 1), "big")
    d.add(f'<line class="cl" x1="{d.x(0):.1f}" y1="{d.y(-yt + 0.3):.1f}" x2="{d.x(0):.1f}" y2="{d.y(-(yt - h) - 0.3):.1f}"/>')
    d.text(d.x(0), d.y(0) - 30, title, "h")
    d.text(d.x(0), d.y(0) - 12, "solid: outer caul segments, numbered", "n")
    d.text(d.x(0), d.y(0) + 4, "thin: form, strip, throat cauls, keepers", "n")
    d.text(d.x(0), d.y(0) + 20, f"base {frac(w)} × {frac(h)}", "n")
    d.text(d.x(0), d.y(0) + 36, "print at 100 % and check the scale bar", "n")
    d.save(path, f"{title}: full-size outer caul segments and keeper positions", EXTRA)


def report():
    print(f"laminations: {N_LAM} x {LAM_T} = {N_LAM * LAM_T} (strip {T}); rough {LAM_W} wide, cut {LAM_L}")
    for name, m in SHAPES:
        print(f"{name}:")
        for bn, r, rev in bends(m):
            rl = worst_lamination(r, rev)
            print(f"  {bn:<10} strip R {r:.3f}: one {T} strip {100 * strain(T, r):.2f} %; "
                  f"tightest lamination R {rl:.3f}: {100 * strain(LAM_T, rl):.2f} % (R/t {rl / LAM_T:.0f})")
        L, z, tip = zones(m)
        keeps = [(round(a, 2), round(b, 2)) for a, b, k in z if k == "keep"]
        legs = [(round(a, 2), round(b, 2)) for a, b, k in z if k == "leg"]
        print(f"  strip {L:.2f}; keep-out {keeps}; legs {legs}")
        vol = (L - 2 * (m.END_ALLOW if hasattr(m, 'END_ALLOW') else 0)) * T * D
        g_c, g_o = vol * 16.387 * CANE, vol * 16.387 * tamo.WOOD
        print(f"  hoop as trimmed ~{vol:.2f} cu in: cane {g_c:.0f} g vs oak {g_o:.0f} g (+{(g_c - g_o) / 28.35:.2f} oz)")
        e = extents(m)
        print(f"  form extents x {e[0]:.2f}..{e[1]:.2f}, y {e[2]:.2f}..{e[3]:.2f} -> needs {e[1] - e[0]:.1f} x {e[3] - e[2] + 0.5:.1f}")
    glue_area = (N_LAM - 1) * LAM_L * LAM_W
    print(f"glue area per hoop {glue_area:.0f} sq in (both faces coated)")


def main():
    os.makedirs(OUT, exist_ok=True)
    assert abs(N_LAM * LAM_T - T) < 1e-9, "laminations must add up to the strip's thickness, so the jigs fit"
    assert LAM_W > D + 0.0625, "rough laminations must be wider than the finished depth"
    for name, m in SHAPES:
        assert (m.T, m.D) == (T, D), f"{name}: strip section differs"
        for bn, r, rev in bends(m):
            assert strain(LAM_T, worst_lamination(r, rev)) < MAX_STRAIN, f"{name} {bn}: lamination strain over 0.8 %"
        L = m.strip_path()[-1][4] - m.strip_path()[0][4]
        assert L < LAM_L - 0.5, f"{name}: laminations too short"
        x0, x1, y0, y1 = extents(m)
        assert x1 - x0 < BASE[0] - 0.5 and (y1 + 0.5) - y0 < BASE[1] - 0.25, f"{name}: form does not fit the base"
        segs = segments(m)
        assert all(len(sg) > 6 for sg, _ in segs), f"{name}: a caul segment is too short"
    w = lambda n: os.path.join(OUT, n)
    section(w("bamboo-hoop-section.svg"))
    forms(w("bamboo-hoop-forms.svg"))
    node_map(w("bamboo-hoop-node-map.svg"))
    caul_template(w("bamboo-hoop-tamo-caul-template.svg"), tamo, "Bamboo tamo hoop: outer cauls, full size")
    caul_template(w("bamboo-hoop-teardrop-caul-template.svg"), tear, "Bamboo teardrop hoop: outer cauls, full size")
    report()


if __name__ == "__main__":
    main()
