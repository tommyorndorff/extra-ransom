#!/usr/bin/env python3
"""SVG drawings for the Danish Dough Whisk plan.

Usage: python3 tools/woodworking/danish_whisk_drawings.py
Writes public/static/woodworking/danish-whisk-{overview,details,template}.svg and prints the
numbers the page quotes (wire lengths, loop sizes, bend radii). Inches throughout.

1:1 paper template (one whisk, handle outline + loop forms):
  python3 tools/woodworking/print_tiles.py public/static/woodworking/danish-whisk-template.svg --ppi 40 --grid

Every proportion is read off one retail photo, so it is (est.) until the first test whisk is
held in a hand. Reuses the Drawing helper from modern_craftsman_drawings.py.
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


# ---- wire (chosen; stock is unverified until bought) ---------------------------------
WIRE_D = 1 / 16          # 304 stainless, soft temper
TAIL = 1.25              # wire buried in the handle, straight, then a kink at the end
HOLE_D = 5 / 16          # the four tails lie in a row: 4 x 1/16 = 1/4 across
HOLE_DEEP = 1.375
KINK = 0.25              # last bit of each tail bent 90 degrees to resist pull-out

# ---- loops: centreline, (length from the ferrule face, max width, where the max is, tail offset)
#      Each loop is flat. The inner one is twisted TILT degrees about the handle axis at the neck.
OUTER = dict(L=4.375, W=2.75, SM=1.9, N0=1.5 * WIRE_D)     # N0: half the gap between the outer tails
INNER = dict(L=3.0, W=1.7, SM=1.35, N0=0.5 * WIRE_D)
TILT = 35                # degrees the inner loop is twisted about the handle axis (est., from photos)
CURL_D = 0.6             # small ring formed in the inner loop's tip, inside it (est., from photos)

# ---- ferrule and handle (chosen) -------------------------------------------------------
FERRULE_OD, FERRULE_WALL, FERRULE_L = 3 / 4, 0.014, 0.75    # brass tube
TENON_D = FERRULE_OD - 2 * FERRULE_WALL - 0.004             # light press/epoxy fit inside the tube
TENON_L = FERRULE_L
HANDLE_L = 8.0           # butt to the shoulder
SHOULDER_D = FERRULE_OD   # turned to match the tube, then faired
# (distance from the butt, diameter) stations, cosine-blended between: a long taper, thickest at the ferrule
STATIONS = [(0.0, 0.44), (0.3, 0.52), (2.0, 0.58), (4.0, 0.64), (6.0, 0.70), (8.0, SHOULDER_D)]
OVERALL = HANDLE_L + FERRULE_L + OUTER["L"]


def half_width(p, s):
    """Half-width of a loop's centreline at distance s from the ferrule face."""
    L, W, SM, N0 = p["L"], p["W"], p["SM"], p["N0"]
    if s <= SM:
        return N0 + (W / 2 - N0) * math.sin(math.pi / 2 * s / SM) ** 2
    u = (s - SM) / (L - SM)
    return (W / 2) * math.sqrt(max(0.0, 1 - u * u))


def loop_points(p, n=400):
    """One side of the loop, (s, h) from the ferrule face to the tip. The tip is a half-ellipse."""
    return [(p["L"] * i / n, half_width(p, p["L"] * i / n)) for i in range(n + 1)]


def perimeter(p, n=4000):
    pts = loop_points(p, n)
    return 2 * sum(math.dist(pts[i], pts[i + 1]) for i in range(n))


def min_radius(p, n=800):
    """Smallest radius of curvature along the half loop (the tip's end is excluded: it is a
    vertical tangent, where curvature is that of the ellipse and is found analytically)."""
    pts = loop_points(p, n)
    best = 1e9
    for i in range(2, n - 2):
        (x1, y1), (x2, y2), (x3, y3) = pts[i - 2], pts[i], pts[i + 2]
        a, b, c = math.dist((x1, y1), (x2, y2)), math.dist((x2, y2), (x3, y3)), math.dist((x1, y1), (x3, y3))
        area2 = abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
        if area2 > 1e-9:
            best = min(best, a * b * c / (2 * area2))
    ell = (p["W"] / 2) ** 2 / (p["L"] - p["SM"])        # radius at the tip apex
    return min(best, ell)


def handle_dia(x):
    for (x0, d0), (x1, d1) in zip(STATIONS, STATIONS[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return d0 + (d1 - d0) * (1 - math.cos(math.pi * t)) / 2
    raise ValueError(x)


# ---- checks (real geometry, not exact numbers) ------------------------------------------
def sep3d(n=240):
    """Closest approach between the two wires' centrelines, tilt included (crude point sampling)."""
    c, sn = math.cos(math.radians(TILT)), math.sin(math.radians(TILT))
    po = [(s_, h, 0.0) for s_, h in loop_points(OUTER, n)] + [(s_, -h, 0.0) for s_, h in loop_points(OUTER, n)]
    pi = [(s_, sg * h * c, sg * h * sn) for sg in (1, -1) for s_, h in loop_points(INNER, n)]
    return min(math.dist(a_, b_) for a_ in po for b_ in pi)


def checks():
    gap = sep3d()
    assert gap >= WIRE_D - 0.004, f"loops collide: closest approach {gap:.3f} < {WIRE_D}"
    for p in (OUTER, INNER):
        r = min_radius(p)
        assert r >= 3 * WIRE_D, f"bend radius {r:.3f} too tight for the wire"
    # the tails: outer two at +-(3/2 wire), inner two turned by TILT, all inside the hole
    reach = 1.5 * WIRE_D + WIRE_D / 2
    assert reach <= HOLE_D / 2 - 1 / 64, "tails need a little room round them"
    assert (TENON_D - HOLE_D) / 2 >= 0.1, "tenon wall round the hole is too thin"
    assert TENON_D <= FERRULE_OD - 2 * FERRULE_WALL
    assert HOLE_DEEP > TAIL and HOLE_DEEP <= TENON_L + 1.0
    assert CURL_D < INNER["W"] / 2
    assert min(handle_dia(i * HANDLE_L / 200) for i in range(201)) >= 0.40 - 1e-9
    return gap


STYLE_EXTRA = """
<style>
  .wire{fill:none;stroke:#4d5560;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
  .wire2{fill:none;stroke:#7b8591;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
  .brass{fill:#e0bd5a;stroke:#6b5420;stroke-width:1.3}
  .cut{fill:none;stroke:#c0392b;stroke-width:1.4}
  .thin{fill:none;stroke:#555;stroke-width:.9}
  .cl{stroke:#999;stroke-width:.8;stroke-dasharray:8 3 2 3}
  .epoxy{fill:#f0e6a8;stroke:#a89a40;stroke-width:.8}
</style>
"""


def path_for(d, p, cy, x0, k=1.0):
    """SVG path for a whole loop from its two tails at the ferrule face (x0) going right.
    Returns the d-string; `k` scales the width, for a loop seen at an angle."""
    pts = loop_points(p, 160)
    top = [(d.x(x0 + s), d.y(cy - h * k)) for s, h in pts]
    bot = [(d.x(x0 + s), d.y(cy + h * k)) for s, h in reversed(pts)]
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in top + bot)


def overview(path):
    s = 40
    pad = 50
    d = Drawing(int(OVERALL * s + 2 * pad), 330, pad, 0, s=s)
    cy = 3.6                                   # row of the axis, in inches from the top
    # handle outline
    xs = [i * HANDLE_L / 160 for i in range(161)]
    top = [(x, cy - handle_dia(x) / 2) for x in xs]
    bot = [(x, cy + handle_dia(x) / 2) for x in reversed(xs)]
    d.poly(top + bot, "wood")
    # tenon + ferrule
    xf = HANDLE_L
    d.rect(xf, cy - FERRULE_OD / 2, xf + FERRULE_L, cy + FERRULE_OD / 2, "brass")
    x0 = xf + FERRULE_L
    d.add(f'<path class="wire" d="{path_for(d, OUTER, cy, x0)}"/>')
    ck = math.cos(math.radians(TILT))
    d.add(f'<path class="wire2" d="{path_for(d, INNER, cy, x0, ck)}"/>')
    # the small curl, in the inner loop's plane at its tip (seen foreshortened)
    d.add(f'<ellipse class="wire2" cx="{d.x(x0 + INNER["L"] - CURL_D / 2):.1f}" cy="{d.y(cy):.1f}" '
          f'rx="{CURL_D / 2 * s:.1f}" ry="{CURL_D / 2 * ck * s:.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(cy):.1f}" x2="{d.x(OVERALL + 0.3):.1f}" y2="{d.y(cy):.1f}"/>')
    # dimensions along the top
    ytop = d.y(cy - OUTER["W"] / 2) - 34
    d.dim_h(0, HANDLE_L, ytop + 4, f"handle {frac(HANDLE_L)}", pyo=d.y(cy - 0.55))
    d.dim_h(HANDLE_L, x0, ytop + 4, "", pyo=d.y(cy - 0.45))
    d.dim_h(x0, x0 + OUTER["L"], ytop + 4, f"outer loop {frac(OUTER['L'])}", pyo=d.y(cy - 0.8))
    d.text(d.x(HANDLE_L + FERRULE_L / 2), ytop - 8, f"ferrule {frac(FERRULE_L)}", "t")
    d.dim_h(0, OVERALL, d.y(cy + OUTER["W"] / 2) + 36, f"overall {frac(OVERALL)}", pyo=d.y(cy + OUTER["W"] / 2) + 6, below=True)
    # widths
    xw = x0 + OUTER["SM"]
    d.dim_v(cy - OUTER["W"] / 2, cy + OUTER["W"] / 2, d.x(xw + 0.0) + 0, f"{frac(OUTER['W'])}")
    # diameter stations along the handle (below)
    for x, dia in STATIONS[1:-1]:
        px = d.x(x)
        d.add(f'<line class="ext" x1="{px:.1f}" y1="{d.y(cy + dia / 2):.1f}" x2="{px:.1f}" y2="{d.y(cy + 0.75):.1f}"/>')
        d.text(px, d.y(cy + 0.75) + 12, f"ø{frac(dia)}", "n")
        d.text(px, d.y(cy + 0.75) + 25, f"{frac(x)}", "n")
    d.text(d.x(0) - 10, d.y(cy + 0.75) + 12, "dia.", "n", "end")
    d.text(d.x(0) - 10, d.y(cy + 0.75) + 25, "from butt", "n", "end")
    d.text(d.x(0) - 10, 22, "Danish dough whisk, outer loop seen face-on (1 in = 40 px)", "h", "start")
    d.text(pad, 300, f"Inner loop: {frac(INNER['W'])} wide, twisted {TILT}° about the handle axis, so it looks narrower here.", "n", "start")
    d.text(pad, 316, f"The curl is a {frac(CURL_D)} ring at the inner loop's tip.", "n", "start")
    d.save(path, "Danish dough whisk in plan: a tapered handle, a brass ferrule and two nested stainless wire loops", STYLE_EXTRA)


def details(path):
    s = 100
    d = Drawing(1000, 500, 60, 0, s=s)
    cy = 2.4
    xs = 1.8                                   # shoulder
    xface = xs + FERRULE_L                     # the tenon's end face, where the wires leave
    # handle body (cut short at the left), shoulder, tenon
    d.poly([(0.0, cy - 0.40), (xs, cy - SHOULDER_D / 2), (xs, cy + SHOULDER_D / 2), (0.0, cy + 0.40)], "wood")
    d.rect(xs, cy - TENON_D / 2, xface, cy + TENON_D / 2, "wood")
    # hole, drilled from the tenon's end back into the handle, filled with epoxy
    d.rect(xface - HOLE_DEEP, cy - HOLE_D / 2, xface, cy + HOLE_D / 2, "epoxy")
    # ferrule walls (drawn a little thicker than 0.014 so they show)
    for sg in (-1, 1):
        yy = cy + sg * (FERRULE_OD / 2 - 0.02)
        d.rect(xs, yy - 0.02, xface, yy + 0.02, "brass")
    # four tails in a row: outer loop outside, inner loop inside; each kinked at its buried end
    offs = [-3 * WIRE_D / 2, -WIRE_D / 2, WIRE_D / 2, 3 * WIRE_D / 2]
    xe = xface - TAIL
    for o in offs:
        k = KINK if o > 0 else -KINK
        d.add(f'<path class="wire" d="M{d.x(xface + 0.7):.1f},{d.y(cy + o):.1f} L{d.x(xe):.1f},{d.y(cy + o):.1f} '
              f'L{d.x(xe):.1f},{d.y(cy + o + k):.1f}"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.1):.1f}" y1="{d.y(cy):.1f}" x2="{d.x(xface + 0.8):.1f}" y2="{d.y(cy):.1f}"/>')
    # dimensions
    d.dim_h(xs, xface, d.y(cy - 0.95), f"ferrule {frac(FERRULE_L)}", pyo=d.y(cy - 0.4))
    d.dim_h(xface - HOLE_DEEP, xface, d.y(cy + 0.95), f"hole {frac(HOLE_DEEP)} deep", pyo=d.y(cy + 0.2), below=True)
    d.dim_v(cy - FERRULE_OD / 2, cy + FERRULE_OD / 2, d.x(xface + 0.95), f"ø{frac(FERRULE_OD)} OD tube", left=False)
    d.dim_v(cy - HOLE_D / 2, cy + HOLE_D / 2, d.x(xface + 0.3), "", pxo=d.x(xface))
    d.text(d.x(xface + 0.3) + 8, d.y(cy) + 30, f"ø{frac(HOLE_D)}", "t", "start")
    # callouts
    d.leader(d.x(xs - 0.4), d.y(cy - 0.35), d.x(0.1), d.y(cy - 1.3), f"shoulder ø{frac(SHOULDER_D)}", anchor="start")
    d.leader(d.x(xe), d.y(cy + 3 * WIRE_D / 2 + KINK), d.x(xe) - 20, d.y(cy + 1.5),
             f"four tails, {frac(TAIL)} in, last {frac(KINK)} kinked", anchor="start")
    d.leader(d.x(xs + 0.25), d.y(cy + TENON_D / 2 - 0.05), d.x(xs + 0.25) - 20, d.y(cy + 1.85),
             f"tenon ø{TENON_D:.3f}″, turned to fit the tube", anchor="start")
    d.text(60, 24, "Ferrule joint, section along the axis (1 in = 100 px)", "h", "start")
    d.text(60, 470, f"Wire: {frac(WIRE_D)} stainless. Outer loop's two tails go outside; inner loop's two sit between them, turned {TILT}° about the axis.", "n", "start")
    d.save(path, "Ferrule joint in section: tenon, brass tube, epoxy-filled hole and four kinked wire tails", STYLE_EXTRA)


def template(path):
    s = 40
    d = Drawing(int(OVERALL * s + 80), 6 * s, 40, 0, s=s)
    cy = 3.0
    # handle outline, solid = cut/turn to this
    xs = [i * HANDLE_L / 160 for i in range(161)]
    pts = [(x, cy - handle_dia(x) / 2) for x in xs] + [(x, cy + handle_dia(x) / 2) for x in reversed(xs)]
    d.poly(pts, "cutpoly")
    # station lines
    for x, dia in STATIONS:
        d.add(f'<line class="thin" x1="{d.x(x):.1f}" y1="{d.y(cy - 0.7):.1f}" x2="{d.x(x):.1f}" y2="{d.y(cy + 0.7):.1f}"/>')
        anc = "end" if x in (0.0, 7.25) else "start" if x in (0.35, 8.0) else "middle"
        d.text(d.x(x) + (-3 if anc == "end" else 3 if anc == "start" else 0), d.y(cy - 0.78), f"{frac(x)}", "n", anc)
        d.text(d.x(x) + (-3 if anc == "end" else 3 if anc == "start" else 0), d.y(cy + 0.9), f"ø{frac(dia)}", "n", anc)
    d.rect(HANDLE_L, cy - TENON_D / 2, HANDLE_L + TENON_L, cy + TENON_D / 2, "thinrect")
    x0 = HANDLE_L + FERRULE_L
    # forms: the wire centreline inset by half a wire diameter, solid; centreline thin
    for p, nm in ((OUTER, "outer form"), (INNER, "inner form")):
        pts = loop_points(p, 160)
        d.add('<path class="thin" d="M' + " L".join(
            f"{d.x(x0 + a):.1f},{d.y(cy - h):.1f}" for a, h in pts + [(a, -h) for a, h in reversed(pts)]) + 'Z"/>')
        # inset edge of the form (approximate: shrink h and L by the wire radius)
        r = WIRE_D / 2
        q = dict(p, L=p["L"] - r, W=p["W"] - WIRE_D, SM=p["SM"], N0=max(p["N0"] - r, 0.0))
        pts2 = loop_points(q, 160)
        d.add('<path class="cut" d="M' + " L".join(
            f"{d.x(x0 + a):.1f},{d.y(cy - h):.1f}" for a, h in pts2 + [(a, -h) for a, h in reversed(pts2)]) + 'Z"/>')
    d.add(f'<line class="cl" x1="{d.x(-0.3):.1f}" y1="{d.y(cy):.1f}" x2="{d.x(OVERALL + 0.3):.1f}" y2="{d.y(cy):.1f}"/>')
    d.text(40, 22, "Danish whisk, full size", "h", "start")
    d.text(40, 40, "Black: turn the handle to this. Grey: wire centreline. Red: bending-form edge, one form per loop. Print at 100 %.", "n", "start")
    d.save(path, "Full-size template: handle profile with stations, and the outlines of the two bending forms",
           STYLE_EXTRA + "<style>.cutpoly{fill:none;stroke:#1c1c1c;stroke-width:1.6}.thinrect{fill:none;stroke:#555;stroke-width:.9;stroke-dasharray:4 3}</style>")


def main():
    gap = checks()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    overview(os.path.join(out, "danish-whisk-overview.svg"))
    details(os.path.join(out, "danish-whisk-details.svg"))
    template(os.path.join(out, "danish-whisk-template.svg"))
    print(f"overall length {OVERALL:.3f} in  (handle {HANDLE_L}, ferrule {FERRULE_L}, head {OUTER['L']})")
    print(f"tenon dia {TENON_D:.3f}  hole {HOLE_D:.4f}  closest approach of the loops (centreline, 3D) {gap:.3f}")
    tot = 0
    for nm, p in (("outer", OUTER), ("inner", INNER)):
        per = perimeter(p)
        cut = per + 2 * TAIL + 2 * KINK + (math.pi * CURL_D if nm == 'inner' else 0.0)
        tot += cut
        print(f"{nm}: perimeter {per:.2f} in, cut length {cut:.2f} in, min bend radius {min_radius(p):.2f} in "
              f"({min_radius(p) / WIRE_D:.0f} x wire dia)")
    print(f"wire per whisk {tot:.1f} in = {tot / 12:.2f} ft; four whiskers + 1 test + spares (x6) {6 * tot / 12:.1f} ft")


if __name__ == "__main__":
    main()
