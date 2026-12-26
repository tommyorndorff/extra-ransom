#!/usr/bin/env python3
"""Drawings for the trim-router power rougher (designed, not built).

Usage: python3 tools/woodworking/router_rougher_drawings.py
Writes public/static/rod-tools/power-rougher/router-{passes,front,side,bed}.svg
and prints the numbers the page quotes. Inches.

Frame: x along the bed (the strip feeds from +x to -x), y out from the face of
the router plate, z up from the bottom of the V groove under the bit. A setting
h is the height of the bit's lowest point above that groove bottom.

(Medved) marks a figure from Al Medved's beveler plans.
"""
import math
import os

from modern_craftsman_drawings import Drawing, STYLE, frac

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                   "public", "static", "rod-tools", "power-rougher")

# ── cutter ───────────────────────────────────────────────────────────────
BIT_D, BIT_CUT_L, BIT_OAL = 0.625, 1.0, 2.25   # ⅝″ (Medved); lengths chosen
BIT_R = BIT_D / 2
ROUTER_RPM = 16000                             # Colt PR20EVS minimum; read your label
FLUTES, FEED_IPS = 2, 1.5                      # hand feed (est.)

# ── bed ──────────────────────────────────────────────────────────────────
BED_L, BED_W, BED_T = 16.0, 1.5, 1.5           # 1½ × 1½ (Medved); 16″ long (chosen, Medved 12″)
GROOVE_D = 0.375                               # ⅜″ deep, 60° (Medved)
SQ_W = 0.375                                   # squaring groove width (chosen)
PIVOT_X, SCREW_X = 5.25, -5.25
PIVOT_END = BED_L / 2 - PIVOT_X                # pivot hole from the infeed end
SPRING_X, KEEPER_X, KEEPER_W = -5.8, -3.9, 0.5 # return spring; keeper that stops the bed twisting
SCREW_PITCH = 1 / 20                           # ¼″-20 threaded rod
GUARD_SCREWS_X, GUARD_SCREW_Z = (-2.5, 0.0, 2.5), -0.6

# ── settings and strips ──────────────────────────────────────────────────
H_MIN, H_MAX, H_OPEN = 0.08, 0.25, 0.50
W_MAX, T_MAX = 0.375, 0.30                     # widest, thickest sawn strip
MARGIN = 0.01
SIZES = [("tip", 0.11, 0.20, 0.16), ("mid", 0.17, 0.24, 0.21), ("butt", 0.23, 0.30, 0.27)]  # h, w, t

# ── plate, guard, hold-downs ─────────────────────────────────────────────
PLATE_W, PLATE_Z0, PLATE_Z1, PLATE_T, HOLE_D = 12.0, -3.0, 7.0, 0.25, 0.75
BOX_DEPTH = 9.0
GUARD_W, GUARD_Z0, GUARD_Z1, GUARD_T = 6.5, -1.0, 3.3, 0.25
WHEEL_D, WHEEL_T, WHEEL_FLAT, WHEEL_HALF = 1.0, 0.35, 0.06, 25.0
WHEEL_X = 1.0                                  # wheel centre either side of the bit
ARM_DX, ARM_DZ = 1.2, 0.8                      # pivot relative to the wheel centre (upstream)
ARM_W = 0.25
ARM_Y0, ARM_Y1 = 1.05, 1.30
PORT_Y1 = 1.0                                  # dust nozzle stays behind the arms

TAN30 = math.tan(math.radians(30))
COS30 = math.cos(math.radians(30))


def side_of(h):
    """Side (and face width) of the finished triangle of height h."""
    return h / COS30


def clip_below(poly, zmax):
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        if p[1] <= zmax:
            out.append(p)
        if (p[1] - zmax) * (q[1] - zmax) < 0:
            k = (zmax - p[1]) / (q[1] - p[1])
            out.append((p[0] + k * (q[0] - p[0]), zmax))
    return out


def seat_sawn(w, t):
    """A sawn w × t rectangle, enamel flat on the left wall, one pith corner on
    the right wall. Returns (polygon in (y, z) from the groove bottom, s0)."""
    a, n = (-0.5, COS30), (COS30, 0.5)          # up the left wall; into the groove
    s0 = t * TAN30
    pt = lambda s, d: (a[0] * s + n[0] * d, a[1] * s + n[1] * d)
    return [pt(s0, 0), pt(s0 + w, 0), pt(s0 + w, t), pt(s0, t)], s0


def roll_120(poly, h1):
    """After pass 1: put the new face on the left wall, enamel on the right."""
    cy, cz = -0.5 * h1 / COS30, h1              # enamel / new-face corner
    c, s = math.cos(math.radians(120)), math.sin(math.radians(120))
    return [(c * (y - cy) - s * (z - cz), s * (y - cy) + c * (z - cz)) for y, z in poly]


def two_passes(h, w, t):
    raw, s0 = seat_sawn(w, t)
    h1 = h + t / 2 + MARGIN
    one = clip_below(raw, h1)
    rolled = roll_120(one, h1)
    final = clip_below(rolled, h)
    return raw, h1, one, rolled, final, s0


def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def wheel_half_width(u):
    return min(WHEEL_FLAT / 2 + u * math.tan(math.radians(WHEEL_HALF)), WHEEL_T / 2)


def wheel_centre(x0, h, lift):
    """Wheel centre after its arm swings so the wheel rises by `lift`."""
    px, pz = x0 + ARM_DX, h + WHEEL_D / 2 + ARM_DZ
    r = math.hypot(ARM_DX, ARM_DZ)
    z = h + WHEEL_D / 2 + lift
    return px - math.sqrt(r * r - (pz - z) ** 2), z


# ── checks ───────────────────────────────────────────────────────────────
for _h in [x / 1000 for x in range(int(H_MIN * 1000), int(H_MAX * 1000) + 1, 5)]:
    for _w, _t in ((max(W_MAX, side_of(_h)), T_MAX), (side_of(_h + MARGIN) + 0.002, _h + 0.005), (W_MAX, max(_h, 0.2))):
        _raw, _h1, _one, _rolled, _final, _s0 = two_passes(_h, _w, _t)
        assert abs(area(_final) - _h * _h * TAN30) < 1e-9, ("not a full triangle", _h, _w, _t)
        for _p in _final:                       # inside the 60° groove
            assert abs(_p[0]) <= _p[1] * TAN30 + 1e-9
        assert _h1 <= H_OPEN, "bed cannot open far enough for the first pass"
        assert _s0 * COS30 + _t / 2 <= GROOVE_D, "sawn corner does not reach the right wall"
        for _p in _raw:                         # the strip is under the bit's cutting length
            assert 0.75 - BIT_CUT_L / 2 - 0.1 < BED_W / 2 + _p[0] < 0.75 + BIT_CUT_L / 2 - 0.1
assert W_MAX <= 2 * GROOVE_D * TAN30, "widest strip does not fit the groove"
assert W_MAX <= SQ_W and WHEEL_T < SQ_W, "squaring groove too narrow"
assert H_MIN > 0.05, "stop must keep the bit off the groove bottom"

BIT_Y0, BIT_Y1 = BED_W / 2 - BIT_CUT_L / 2, BED_W / 2 + BIT_CUT_L / 2
assert BIT_Y1 < BED_W - 0.2, "bit tip would reach the guard"
assert BIT_Y0 > 0.1, "bit flutes would run in the plate hole"
assert BIT_D < HOLE_D
# the bit notches only wood above the cut; it must miss the guard screws
assert H_MIN - GUARD_SCREW_Z > 0.3
NOTCH = 2 * math.sqrt(BIT_R ** 2 - (BIT_R - min(BIT_D / 2, GROOVE_D - H_MIN)) ** 2)

for _u in [i / 200 for i in range(int((GROOVE_D - H_MIN) * 200) + 1)]:
    assert wheel_half_width(_u) <= (H_MIN + _u) * TAN30, "hold-down wheel binds in the groove"
assert 0.5 <= WHEEL_X <= 1.0, "hold-down should be ½–1″ from the bit"
assert WHEEL_X - WHEEL_D / 2 > 0.4, "wheel overlaps the dust nozzle"
assert ARM_Y0 > PORT_Y1 and ARM_Y1 < BED_W, "arm plane"
for _h in (H_MIN, H_MAX):
    for _lift in (-0.05, 0.0, 0.15, 0.30):
        for _x0 in (-WHEEL_X, WHEEL_X):
            _wx, _wz = wheel_centre(_x0, _h, _lift)
            assert math.hypot(_wx, _wz - (_h + BIT_R)) >= BIT_R + WHEEL_D / 2 + 0.05, "wheel hits the bit"
# the downstream arm passes over the bit
_a = (-WHEEL_X, WHEEL_D / 2); _d = (ARM_DX, ARM_DZ)
_k = ((0 - _a[0]) * _d[0] + (BIT_R - _a[1]) * _d[1]) / (ARM_DX ** 2 + ARM_DZ ** 2)
assert math.hypot(_a[0] + _k * _d[0], _a[1] + _k * _d[1] - BIT_R) >= BIT_R + ARM_W / 2 + 0.1

# Seen from the front, the bit turns counter-clockwise, so its underside moves +x.
BIT_UNDERSIDE_X, FEED_X = +1, -1
assert BIT_UNDERSIDE_X * FEED_X < 0, "climb cut"

RATIO = (PIVOT_X - 0) / (PIVOT_X - SCREW_X)     # bed movement at the bit per inch at the screw
PER_TURN = SCREW_PITCH * RATIO
SCREW_TRAVEL = (H_OPEN - H_MIN) / RATIO
assert max(abs(SCREW_X), abs(SPRING_X), PIVOT_X) < PLATE_W / 2, "hardware off the plate"
assert KEEPER_X + KEEPER_W / 2 < -GUARD_W / 2 and KEEPER_X - KEEPER_W / 2 > SCREW_X, "keeper clashes"
TIP_FPM = math.pi * BIT_D * ROUTER_RPM / 12
CHIP_MM = FEED_IPS * 60 / (ROUTER_RPM * FLUTES) * 25.4
BIT_STICKOUT = PLATE_T + BIT_Y1                 # bit tip past the router's base face


# ── drawings ─────────────────────────────────────────────────────────────
EXTRA = """<style>
  .strip{fill:#e9d48a;stroke:#6d5410;stroke-width:1.3;stroke-linejoin:round}
  .gone{fill:#fbf3d0;stroke:#b3541e;stroke-width:1;stroke-dasharray:4 3}
  .enamel{stroke:#2f7d4f;stroke-width:4;fill:none}
  .steel{fill:#c9ced6;stroke:#2f3742;stroke-width:1.2}
  .guard{fill:#9fd0e8;fill-opacity:.18;stroke:#2a6f94;stroke-width:1.2}
  .wheel{fill:#bfe0cd;stroke:#245b41;stroke-width:1.2}
  .cut{stroke:#c0392b;stroke-width:1.6;fill:none;stroke-dasharray:7 4}
</style>"""


def save(d, name, title):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{d.w}" height="{d.h}" viewBox="0 0 {d.w} {d.h}" '
                f'role="img" aria-label="{title}">{STYLE}{EXTRA}<rect class="bg" width="{d.w}" height="{d.h}"/>'
                + "".join(d.p) + "</svg>\n")


class Up(Drawing):
    """Drawing with z upward: pass z values, they are flipped about oy."""
    def y(self, v): return self.oy - v * self.s

    def rect(self, x1, z1, x2, z2, cls):
        self.add(f'<rect class="{cls}" x="{self.x(x1):.2f}" y="{self.y(max(z1, z2)):.2f}" '
                 f'width="{(x2 - x1) * self.s:.2f}" height="{abs(z2 - z1) * self.s:.2f}"/>')

    def circle(self, x, z, r, cls):
        self.add(f'<circle class="{cls}" cx="{self.x(x):.1f}" cy="{self.y(z):.1f}" r="{r * self.s:.1f}"/>')


def groove_block(d, half_w, square=False):
    top, bot = GROOVE_D, GROOVE_D - 0.75
    if square:
        pts = [(-half_w, bot), (-half_w, top), (-SQ_W / 2, top), (-SQ_W / 2, 0), (SQ_W / 2, 0),
               (SQ_W / 2, top), (half_w, top), (half_w, bot)]
    else:
        g = GROOVE_D * TAN30
        pts = [(-half_w, bot), (-half_w, top), (-g, top), (0, 0), (g, top), (half_w, top), (half_w, bot)]
    d.poly(pts, "wood")


def draw_passes():
    name, h, w, t = SIZES[2]
    raw, h1, one, rolled, final, s0 = two_passes(h, w, t)
    d = Up(1200, 540, 0, 330, s=420)
    d.text(600, 26, f"Two passes: a sawn {w:g}″ × {t:g}″ strip to a {h:g}″ triangle", "h")
    d.text(600, 46, "bed cross-section, looking along the strip; green = enamel; pale = what the bit removes", "n")
    titles = [f"Pass 1: enamel on the left wall, stop at {h1:.3f}″",
              f"Pass 2: roll the strip, enamel on the right, stop at {h:g}″",
              "Squaring bed (drop-in)"]
    for i in range(3):
        d.ox = 200 + i * 400
        groove_block(d, 0.42, square=(i == 2))
        if i == 0:
            d.poly(raw, "gone"); d.poly(one, "strip")
            (y1, z1), (y2, z2) = raw[0], raw[1]
            k = (h1 - z1) / (z2 - z1)
            d.line(y1, z1, y1 + k * (y2 - y1), h1, "enamel")
            cut = h1
        elif i == 1:
            d.poly(rolled, "gone"); d.poly(final, "strip")
            d.line(0, 0, h * TAN30, h, "enamel")
            cut = h
        else:
            z = 0.22
            d.rect(-SQ_W / 2 + 0.035, 0, SQ_W / 2 - 0.035, t + 0.06, "gone")
            d.rect(-SQ_W / 2 + 0.035, 0, SQ_W / 2 - 0.035, z, "strip")
            d.line(-SQ_W / 2 + 0.035, 0, SQ_W / 2 - 0.035, 0, "enamel")
            cut = z
        d.line(-0.4, cut, 0.4, cut, "cut")
        d.text(d.ox, d.y(GROOVE_D - 0.75) + 24, titles[i], "t")
    d.text(600, 525, "Red line: the underside of the bit. The bit notches the bed walls above this line; below it the walls still carry the strip.", "n")
    save(d, "router-passes.svg", "Two-pass beveling in a 60 degree groove")


def draw_front():
    h = 0.17
    d = Up(1200, 800, 600, 545, s=62)
    d.text(600, 26, "Front view (guard is clear polycarbonate, screwed to the bed)", "h")
    d.text(600, 46, "strip feeds RIGHT TO LEFT; the underside of the bit moves left to right", "n")
    d.rect(-PLATE_W / 2, PLATE_Z0, PLATE_W / 2, PLATE_Z1, "spacer")
    d.circle(0, h + BIT_R, HOLE_D / 2, "bg")
    d.rect(-BED_L / 2, GROOVE_D - BED_T, BED_L / 2, GROOVE_D, "wood")
    d.line(-BED_L / 2, 0, BED_L / 2, 0, "hid")
    d.rect(-GUARD_W / 2, GUARD_Z0, GUARD_W / 2, GUARD_Z1, "guard")
    for x in GUARD_SCREWS_X:
        d.circle(x, GUARD_SCREW_Z, 0.14, "steel")
    d.circle(0, h + BIT_R, BIT_R, "steel")
    d.rect(-BED_L / 2, h - 0.004, BED_L / 2, h + 0.004, "strip")
    d.rect(-0.4, h + BIT_D + 0.2, 0.4, h + 3.6, "hid")
    for x0 in (-WHEEL_X, WHEEL_X):
        wx, wz = x0, h + WHEEL_D / 2
        px, pz = x0 + ARM_DX, wz + ARM_DZ
        tx, tz = px + 0.3, pz + 0.2
        ux, uz = -ARM_DZ, ARM_DX
        k = (ARM_W / 2) / math.hypot(ux, uz)
        d.circle(wx, wz, WHEEL_D / 2, "wheel")
        d.poly([(wx + ux * k, wz + uz * k), (tx + ux * k, tz + uz * k),
                (tx - ux * k, tz - uz * k), (wx - ux * k, wz - uz * k)], "leg")
        d.circle(wx, wz, 0.08, "steel")
        d.circle(px, pz, 0.12, "steel")
        sx, sz = tx - 0.8, tz + 0.7
        d.line(tx, tz, sx, sz, "dim")
        d.circle(sx, sz, 0.09, "steel")
    # pivot, adjuster, stop, return spring
    d.circle(PIVOT_X, GROOVE_D - BED_T / 2, 0.3, "pull")
    for x, lab in ((SCREW_X, "height screw"), (SCREW_X + 0.9, "stop screw")):
        d.rect(x - 0.4, 2.6, x + 0.4, 3.0, "leg")
        d.rect(x - 0.125, GROOVE_D if x == SCREW_X else GROOVE_D + 0.25, x + 0.125, 3.6, "steel")
        d.circle(x, 3.85, 0.3, "pull")
    d.line(SPRING_X, GROOVE_D, SPRING_X, 4.6, "dim")
    d.circle(SPRING_X, 4.6, 0.1, "steel")
    d.rect(KEEPER_X - KEEPER_W / 2, -1.7, KEEPER_X + KEEPER_W / 2, -0.4, "leg")
    d.circle(KEEPER_X, -1.45, 0.08, "steel")
    d.leader(d.x(KEEPER_X), d.y(-1.55), d.x(-6.9), d.y(-2.0), "keeper: holds the bed to the plate", "middle")
    d.leader(d.x(SCREW_X), d.y(4.2), d.x(-6.3), d.y(5.6), "height screw, ¼″-20", "middle")
    d.leader(d.x(SCREW_X + 0.9), d.y(3.4), d.x(-3.2), d.y(5.1), "stop screw: sets the final size", "start")
    d.leader(d.x(SPRING_X), d.y(2.0), d.x(-8.4), d.y(2.6), "spring pulls bed up", "start")
    d.leader(d.x(PIVOT_X), d.y(-0.4), d.x(PIVOT_X + 1), d.y(-2.0), "pivot bolt", "start")
    d.leader(d.x(WHEEL_X + 0.3), d.y(h + 0.8), d.x(4.2), d.y(3.9), "spring hold-down, V-rimmed wheel", "start")
    d.leader(d.x(0), d.y(h + BIT_R), d.x(-1.6), d.y(4.3), "⅝″ straight bit", "end")
    d.leader(d.x(0.4), d.y(h + 3.0), d.x(1.6), d.y(5.0), "dust nozzle, behind the arms", "start")
    d.dim_h(-BED_L / 2, BED_L / 2, d.y(-3.8), f"{frac(BED_L)} bed", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(-PLATE_W / 2, PLATE_W / 2, d.y(7.45), f"{frac(PLATE_W)} plate", d.y(PLATE_Z1))
    d.dim_h(SCREW_X, 0, d.y(-2.5), frac(-SCREW_X), d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(0, PIVOT_X, d.y(-2.5), frac(PIVOT_X), d.y(GROOVE_D - BED_T), below=True)
    save(d, "router-front.svg", "Front view of the trim router rougher")


def draw_side():
    h = 0.17
    d = Up(1000, 700, 640, 420, s=62)   # horizontal axis is y
    d.text(500, 26, "Side section through the bit", "h")
    d.text(500, 46, "router lies on its side behind the plate; the side of the bit does the cutting", "n")
    y_back = -PLATE_T - BOX_DEPTH
    d.rect(y_back, PLATE_Z0 - 0.5, 2.2, PLATE_Z0, "wood")                     # base
    d.rect(y_back, PLATE_Z0, y_back + 0.5, 4.0, "wood")  # box back
    d.rect(-PLATE_T, PLATE_Z0, 0, 5.0, "steel")                               # plate, cut short
    za = h + BIT_R
    d.rect(-PLATE_T - 7.0, za - 1.4, -PLATE_T, za + 1.4, "shelf")              # router body
    d.rect(-PLATE_T - 0.15, za - 0.3, 0.15, za + 0.3, "spacer")                # collet / shank
    d.rect(0, za - 0.125, BIT_Y0, za + 0.125, "steel")
    d.rect(BIT_Y0, za - BIT_R, BIT_Y1, za + BIT_R, "steel")
    d.rect(0, GROOVE_D - BED_T, BED_W, GROOVE_D, "wood")
    d.rect(BIT_Y0, h, BIT_Y1, GROOVE_D, "bg")                                   # notch
    d.rect(BIT_Y0, h, BIT_Y1, za + BIT_R, "steel")
    d.rect(BED_W / 2 - side_of(h) / 2, 0, BED_W / 2 + side_of(h) / 2, h, "strip")
    d.rect(BED_W, GUARD_Z0, BED_W + GUARD_T, GUARD_Z1, "guard")
    d.rect(ARM_Y0, h + 0.45, ARM_Y1, h + 1.6, "leg")
    d.rect(BED_W / 2 - WHEEL_T / 2, h, BED_W / 2 + WHEEL_T / 2, h + WHEEL_D, "hid")
    d.poly([(0, za + BIT_R + 0.2), (0.85, za + BIT_R + 0.2), (PORT_Y1, 3.6), (0, 3.6)], "spacer")
    d.leader(d.x(-4), d.y(za + 1.0), d.x(-5), d.y(3.3), "trim router in its own base, screwed to the plate", "middle")
    d.leader(d.x(-0.2), d.y(4.5), d.x(-1.8), d.y(4.8), "¼″ aluminum plate", "end")
    d.leader(d.x(0.5), d.y(3.4), d.x(1.9), d.y(4.6), "dust nozzle", "start")
    d.leader(d.x(BED_W + 0.12), d.y(2.6), d.x(2.6), d.y(3.2), "polycarbonate", "start")
    d.leader(d.x(ARM_Y1), d.y(1.4), d.x(2.6), d.y(2.2), "hold-down arm", "start")
    d.leader(d.x(1.0), d.y(za), d.x(2.6), d.y(1.0), "bit: ⅝″ dia, 1″ cut", "start")
    d.leader(d.x(0.3), d.y(-0.8), d.x(2.6), d.y(-0.9), "bed, against the plate", "start")
    d.dim_h(0, BED_W, d.y(-2.0), f"{frac(BED_W)}", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(y_back, -PLATE_T, d.y(-3.9), f"box about {frac(BOX_DEPTH)} deep: check your router", d.y(-3.5), below=True)
    save(d, "router-side.svg", "Side section of the trim router rougher")


def draw_bed():
    d = Up(1100, 520, 90, 190, s=56)
    d.text(550, 26, "Bed blanks: make two, one with a 60° groove, one square", "h")
    # front face
    d.rect(0, -BED_T, BED_L, 0, "wood")
    d.line(0, -GROOVE_D, BED_L, -GROOVE_D, "hid")
    xc = BED_L / 2
    for x in GUARD_SCREWS_X:
        d.circle(xc + x, -GROOVE_D + GUARD_SCREW_Z, 0.09, "steel")
    d.circle(xc + PIVOT_X, -BED_T / 2, 0.125, "steel")
    d.text(d.x(xc), d.y(0.25), "front face (outfeed at left, infeed at right)", "n")
    d.dim_h(0, BED_L, d.y(0.9), frac(BED_L), d.y(0))
    d.dim_h(xc + PIVOT_X, BED_L, d.y(-2.0), f"{frac(PIVOT_END)} to ¼″ pivot hole", d.y(-BED_T), below=True)
    d.dim_h(xc + GUARD_SCREWS_X[0], xc, d.y(-2.0), frac(-GUARD_SCREWS_X[0]), d.y(-BED_T), below=True)
    d.dim_h(xc, xc + GUARD_SCREWS_X[2], d.y(-2.0), frac(GUARD_SCREWS_X[2]), d.y(-BED_T), below=True)
    # end views
    e = Up(1100, 520, 0, 340, s=80)
    for i, square in enumerate((False, True)):
        e.ox = 320 + i * 420
        if square:
            pts = [(-0.75, 0), (-SQ_W / 2, 0), (-SQ_W / 2, -GROOVE_D), (SQ_W / 2, -GROOVE_D), (SQ_W / 2, 0), (0.75, 0)]
        else:
            g = GROOVE_D * TAN30
            pts = [(-0.75, 0), (-g, 0), (0, -GROOVE_D), (g, 0), (0.75, 0)]
        e.poly(pts + [(0.75, -BED_T), (-0.75, -BED_T)], "wood")
        e.dim_v(0, -GROOVE_D, e.x(1.0), f"{frac(GROOVE_D)}", pxo=e.x(0.75), left=False)
        e.dim_h(-0.75, 0.75, e.y(-1.8), frac(BED_W), e.y(-BED_T), below=True)
        w = SQ_W if square else 2 * GROOVE_D * TAN30
        e.text(e.ox, e.y(0.25), f"square, {frac(SQ_W)} wide" if square else f"60°, {w:.3f}″ at the top", "t")
    d.p += e.p
    save(d, "router-bed.svg", "Bed blank dimensions")


def main():
    draw_passes()
    draw_front()
    draw_side()
    draw_bed()
    print(f"bit notches the walls {NOTCH:.2f}″ long at the smallest setting")
    print(f"per turn of the screw {PER_TURN:.3f}″; screw travel {SCREW_TRAVEL:.2f}″")
    print(f"tip speed {TIP_FPM:.0f} ft/min; chip {CHIP_MM:.3f} mm at {FEED_IPS}″/s")
    print(f"bit tip {BIT_STICKOUT:.2f}″ past the router base face")
    for name, h, w, t in SIZES:
        raw, h1, *_ = two_passes(h, w, t)
        print(f"{name}: h {h:g} face {side_of(h):.3f} sawn {w:g}x{t:g} pass-1 stop {h1:.3f}")


if __name__ == "__main__":
    main()
