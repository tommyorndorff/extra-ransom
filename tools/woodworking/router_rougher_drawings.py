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
BIT_Y0 = -0.05                                  # flutes start just inside the plate hole (chosen)
BIT_Y1 = BIT_Y0 + BIT_CUT_L
ROUTER_CW_FROM_COLLET = True                   # routers turn clockwise seen from the top (collet end) looking at the tip
ROUTER_RPM = 16000                             # Colt PR20EVS minimum; read your label
FLUTES, FEED_IPS = 2, 1.5                      # hand feed (est.)

# ── bed ──────────────────────────────────────────────────────────────────
BED_L, BED_W, BED_T = 16.0, 1.5, 1.5           # 1½ × 1½ (Medved); 16″ long (chosen, Medved 12″)
GROOVE_Y = 0.5                                 # groove centre out from the plate (chosen): keeps the plain shank off the bed
GROOVE_D = 0.375                               # ⅜″ deep, 60° (Medved)
SQ_W = 0.4375                                  # squaring groove width, 7/16″ (chosen)
PIVOT_X, SCREW_X = 5.25, -5.25
PIVOT_END = BED_L / 2 - PIVOT_X                # pivot hole from the infeed end
SPRING_X, LOCK_X = -5.8, -3.9                  # return spring; lock stud (holds the bed to the plate)
STUD_D, LOCK_SLOT_W = 0.25, 0.375              # ¼-20 stud fixed in the plate; slot through the bed
SPRING_LB = 5.0                                # spring pull at the working length (est.)
SCREW_PITCH = 1 / 20                           # ¼″-20 threaded rod
GUARD_SCREWS_X, GUARD_SCREW_Z = (-2.5, 0.0, 2.5), -0.6

# ── settings and strips ──────────────────────────────────────────────────
H_MIN, H_MAX, H_OPEN = 0.08, 0.25, 0.45
W_MAX, T_MAX = 0.375, 0.30                     # widest, thickest sawn strip
SKEW_DEG = 5.0                                 # a sawn strip's side faces may lean this far
SIZES = [("tip", 0.11, 0.20, 0.16), ("mid", 0.17, 0.24, 0.21), ("butt", 0.23, 0.33, 0.27)]  # h, w, t; butts sawn about 0.03″ wide
ROUGH_TRIP, LAST_TRIP = 0.05, 0.025            # height removed per trip: two turns of the screw roughing, one for the last (chosen)

# ── plate, guard, hold-downs ─────────────────────────────────────────────
PLATE_W, PLATE_Z0, PLATE_Z1, PLATE_T, HOLE_D = 12.0, -3.0, 7.0, 0.25, 0.75
BOX_DEPTH = 9.0
GUARD_W, GUARD_Z0, GUARD_Z1, GUARD_T = 6.5, -1.0, 3.3, 0.25
WHEEL_D, WHEEL_T, WHEEL_FLAT, WHEEL_HALF = 1.0, 0.35, 0.06, 25.0
WHEEL_X = 1.0                                  # wheel centre either side of the bit
ARM_DX, ARM_DZ = 1.2, 0.8                      # pivot relative to the wheel centre (upstream)
TAIL_DX, TAIL_DZ = 0.9, 0.6                    # spring post relative to the pivot (longer tail: less spring force)
WHEEL_LB = 2.0                                 # hold-down force at each wheel (est.)
ARM_W = 0.30                                   # arm width (printed width too); eye radius is half
ARM_Y0, ARM_Y1 = 1.05, 1.30
WHEEL_BOSS_L = ARM_Y0 - (GROOVE_Y + WHEEL_T / 2)  # axle boss from the arm to the wheel hub
PIVOT_SPACER = BED_W - ARM_Y1                  # spacer between the arm and the guard sheet
PORT_Y1 = 1.0                                  # dust nozzle stays behind the arms
HOOD_TOP_Z, HOOD_T = 3.3, 0.25                 # top strip (polycarbonate), rides on the guard
BAFFLE_SLOT_W, BAFFLE_SLOT_Z0, BAFFLE_SLOT_Z1 = 0.6, 0.45, 1.3   # strip slot in each end baffle
LOW_PORT_X = 2.2                               # second nozzle, infeed side, past the wheel
NOZZLE_MX, NOZZLE_H = 0.7, 75.0 / 25.4         # nozzle mouth width and height (mm in the STL script)
EYE_R = ARM_W / 2                              # printed eye round the wheel axle
REST_LIFT = -0.05                              # wheel rests this far below an empty-groove strip
SHOULDER_D = 5.1 / 25.4                        # 5 mm shoulder bolts (M4 thread)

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


def seat_sawn(w, t, skew=0.0):
    """A sawn w × t rectangle, enamel flat on the left wall, one pith corner on
    the right wall. `skew` (degrees) leans the two side faces, as a sloppy saw
    cut does. Returns (polygon in (y, z) from the groove bottom, s0)."""
    a, n = (-0.5, COS30), (COS30, 0.5)          # up the left wall; into the groove
    s0 = t * TAN30
    sh = t * math.tan(math.radians(skew))
    pt = lambda s, d: (a[0] * s + n[0] * d, a[1] * s + n[1] * d)
    return [pt(s0, 0), pt(s0 + w, 0), pt(s0 + w + sh, t), pt(s0 + sh, t)], s0


def roll_120(poly, h1):
    """After pass 1: put the new face on the left wall, enamel on the right."""
    cy, cz = -0.5 * h1 / COS30, h1              # enamel / new-face corner
    c, s = math.cos(math.radians(120)), math.sin(math.radians(120))
    return [(c * (y - cy) - s * (z - cz), s * (y - cy) + c * (z - cz)) for y, z in poly]


def stop1(h, w, t):
    """Pass-1 stop: the middle of the window that leaves a full triangle."""
    return h + t / 2 + 0.43 * (w - side_of(h))

def two_passes(h, w, t, skew=0.0, h1=None):
    raw, s0 = seat_sawn(w, t, skew)
    if h1 is None:
        h1 = stop1(h, w, t)
    one = clip_below(raw, h1)
    rolled = roll_120(one, h1)
    final = clip_below(rolled, h)
    return raw, h1, one, rolled, final, s0


def full(h, w, t, skew=0.0, h1=None):
    r = two_passes(h, w, t, skew, h1)
    return abs(area(r[4]) - h * h * TAN30) < 1e-9

def window(h, w, t, skew=0.0):
    """(lowest, highest) pass-1 stop that still gives a full triangle."""
    hs = [x / 2000 for x in range(int(h * 2000), int((h + 0.45) * 2000))]
    ok = [x for x in hs if full(h, w, t, skew, x)]
    return (min(ok), max(ok)) if ok else None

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
    for _w, _t in ((max(W_MAX, side_of(_h)), T_MAX), (side_of(_h) + 0.04, _h + 0.005), (W_MAX, max(_h, 0.2))):
        _raw, _h1, _one, _rolled, _final, _s0 = two_passes(_h, _w, _t)
        assert abs(area(_final) - _h * _h * TAN30) < 1e-9, ("not a full triangle", _h, _w, _t)
        for _p in _final:                       # inside the 60° groove
            assert abs(_p[0]) <= _p[1] * TAN30 + 1e-9
        assert _h1 <= H_OPEN, "bed cannot open far enough for the first pass"
        assert _s0 * COS30 + _t / 2 <= GROOVE_D, "sawn corner does not reach the right wall"
        for _p in _raw:                         # the strip is under the bit's cutting length
            assert BIT_Y0 + 0.05 < GROOVE_Y + _p[0] < BIT_Y1 - 0.05, "strip outside the cut"
for _n, _h, _w, _t in SIZES:                    # the example strips, with 5° of lean either way
    for _k in (-SKEW_DEG, 0.0, SKEW_DEG):
        assert full(_h, _w, _t, _k), ("example strip loses a corner", _n, _k)
    _lo, _hi = window(_h, _w, _t, SKEW_DEG)
    _lo0, _hi0 = window(_h, _w, _t, -SKEW_DEG)
    assert max(_lo, _lo0) + 0.01 < stop1(_h, _w, _t) < min(_hi, _hi0) - 0.01, ("stop too near the window edge", _n)
assert W_MAX <= 2 * GROOVE_D * TAN30, "widest strip does not fit the groove"
assert W_MAX + 0.04 <= SQ_W and WHEEL_T < SQ_W, "squaring groove too narrow"
assert H_MIN > 0.05, "stop must keep the bit off the groove bottom"

assert BIT_Y1 < BED_W - 0.2, "bit tip would reach the guard"
assert BIT_Y0 <= 0 or H_MIN + BIT_R - 0.125 >= GROOVE_D, "the plain shank would hit the bed"
assert BIT_Y0 > -PLATE_T, "flutes would run behind the plate"
assert BIT_Y0 < GROOVE_Y - GROOVE_D * TAN30 - 0.2 and BIT_Y1 > GROOVE_Y + GROOVE_D * TAN30 + 0.2, "bit does not span the groove"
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
assert H_MIN + WHEEL_D / 2 + REST_LIFT - EYE_R >= GROOVE_D, "arm eye would sit on the bed top"
for _lift in (0.0, 0.1, 0.2):                   # the infeed wheel swings toward the bit as it lifts
    _wx, _wz = wheel_centre(WHEEL_X, H_MIN, _lift)
    assert _wx - WHEEL_D / 2 >= NOZZLE_MX / 2 + 0.03, "infeed wheel would touch the nozzle"
# the downstream arm passes over the bit
_a = (-WHEEL_X, WHEEL_D / 2); _d = (ARM_DX, ARM_DZ)
_k = ((0 - _a[0]) * _d[0] + (BIT_R - _a[1]) * _d[1]) / (ARM_DX ** 2 + ARM_DZ ** 2)
assert math.hypot(_a[0] + _k * _d[0], _a[1] + _k * _d[1] - BIT_R) >= BIT_R + ARM_W / 2 + 0.1

# Feed direction from the router's rotation. A router turns clockwise seen from its
# top (collet end); the bit's tip faces the operator, so from the front it turns the
# other way round. x is to the right and z is up as seen from the front; for a
# counter-clockwise turn the bit's underside, which does the cutting, moves toward +x.
CCW_FROM_FRONT = ROUTER_CW_FROM_COLLET
BIT_UNDERSIDE_X = +1 if CCW_FROM_FRONT else -1
FEED_X = -1                                     # the strip moves right to left
assert BIT_UNDERSIDE_X * FEED_X < 0, "climb cut: the underside would move with the strip"

RATIO = (PIVOT_X - 0) / (PIVOT_X - SCREW_X)     # bed movement at the bit per inch at the screw
PER_TURN = SCREW_PITCH * RATIO
SCREW_TRAVEL = (H_OPEN - H_MIN) / RATIO
assert max(abs(SCREW_X), abs(SPRING_X), PIVOT_X) < PLATE_W / 2, "hardware off the plate"
assert LOCK_X + LOCK_SLOT_W / 2 < -GUARD_W / 2 and LOCK_X - LOCK_SLOT_W / 2 > SCREW_X + 0.4, "lock stud clashes"
# The lock stud sits LOCK_RATIO times as far from the pivot as the bit, so the bed
# slides that much further past it. The slot must hold the stud over the whole travel.
LOCK_RATIO = (PIVOT_X - LOCK_X) / PIVOT_X
LOCK_TRAVEL = (H_OPEN - H_MIN) * LOCK_RATIO
LOCK_SLOT_L = LOCK_TRAVEL + STUD_D + 0.06
LOCK_ARC_SAG = (PIVOT_X - LOCK_X) * (1 - math.cos((H_OPEN - H_MIN) / PIVOT_X))
assert LOCK_SLOT_L + 0.5 < BED_T, "slot leaves too little wood above and below"
assert STUD_D + 2 * LOCK_ARC_SAG < LOCK_SLOT_W, "the arc of the bed walks off the stud"
BED_LB = BED_L * BED_W * BED_T * 0.0255          # maple, 0.0255 lb/in³ (est.)
SPRING_MIN_LB = (BED_LB * PIVOT_X * 1.0 + 0.4 * PIVOT_X) / (PIVOT_X - SPRING_X)   # float the bed and guard
assert SPRING_LB > 4 * SPRING_MIN_LB, "spring too weak to keep the bed on the screws"
ARM_L = math.hypot(ARM_DX, ARM_DZ)
TAIL_L = math.hypot(TAIL_DX, TAIL_DZ)
SPRING_AT_TAIL_LB = WHEEL_LB * ARM_L / TAIL_L    # spring pull for WHEEL_LB at the wheel
assert SPRING_AT_TAIL_LB < 4.0, "tail pull too big for a printed eye"
assert TAIL_DX < ARM_DX + WHEEL_X, "spring post would overlap the other arm"
assert WHEEL_BOSS_L > 0.2 and PIVOT_SPACER > 0.1
# trips: each pass is many trips with the screw backed off between them
def trips(depth):
    return 1 + max(0, math.ceil((depth - LAST_TRIP) / ROUGH_TRIP - 1e-9))
TIP_FPM = math.pi * BIT_D * ROUTER_RPM / 12
CHIP_MM = FEED_IPS * 60 / (ROUTER_RPM * FLUTES) * 25.4
BIT_STICKOUT = PLATE_T + BIT_Y1                 # bit tip past the router's base face
SHANK_L = BIT_OAL - BIT_CUT_L
SHANK_PAST_BASE = SHANK_L - (PLATE_T + BIT_Y0)   # shank behind the base face
MIN_GRIP = 0.75
MAX_RECESS = SHANK_PAST_BASE - MIN_GRIP         # collet nose may sit this far behind the base face
assert MAX_RECESS > 0.2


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
    d.text(600, 46, "bed cross-section, looking along the strip, plate side on the left; green = enamel; pale = what the bit removes", "n")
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


def stud_z(h):
    """Height of the lock stud in the bed's frame at setting h (bed fixed, plate moves)."""
    return GROOVE_D - BED_T / 2 - LOCK_TRAVEL / 2 + (h - H_MIN) * LOCK_RATIO

def draw_front():
    h = 0.17
    d = Up(1200, 800, 600, 545, s=62)
    d.text(600, 26, "Front view (guard, top strip and end baffles are clear polycarbonate on the bed)", "h")
    d.text(600, 46, "strip feeds RIGHT TO LEFT; the underside of the bit moves left to right", "n")
    d.rect(-PLATE_W / 2, PLATE_Z0, PLATE_W / 2, PLATE_Z1, "spacer")
    d.circle(0, h + BIT_R, HOLE_D / 2, "bg")
    d.rect(-BED_L / 2, GROOVE_D - BED_T, BED_L / 2, GROOVE_D, "wood")
    d.line(-BED_L / 2, 0, BED_L / 2, 0, "hid")
    d.rect(-GUARD_W / 2, GUARD_Z0, GUARD_W / 2, GUARD_Z1, "guard")
    d.rect(-GUARD_W / 2, GUARD_Z1, GUARD_W / 2, HOOD_TOP_Z + HOOD_T, "guard")      # top strip, edge on
    for a, b in ((-GUARD_W / 2, -GUARD_W / 2 + HOOD_T), (GUARD_W / 2 - HOOD_T, GUARD_W / 2)):
        d.rect(a, GROOVE_D + 0.05, b, HOOD_TOP_Z, "guard")                           # end baffles, edge on
    for x in GUARD_SCREWS_X:
        d.circle(x, GUARD_SCREW_Z, 0.14, "steel")
    d.circle(0, h + BIT_R, BIT_R, "steel")
    d.rect(-BED_L / 2, h - 0.004, BED_L / 2, h + 0.004, "strip")
    # dust nozzles (printed): over the bit and the low one on the infeed side
    zn = h + BIT_D + 0.2
    d.rect(-NOZZLE_MX / 2, zn, NOZZLE_MX / 2, zn + NOZZLE_H, "hid")
    zl = h + BIT_R + 0.04
    d.rect(LOW_PORT_X - NOZZLE_MX / 2, zl, LOW_PORT_X + NOZZLE_MX / 2, zl + NOZZLE_H, "hid")
    for x0 in (-WHEEL_X, WHEEL_X):
        wx, wz = x0, h + WHEEL_D / 2
        px, pz = x0 + ARM_DX, wz + ARM_DZ
        tx, tz = px + TAIL_DX, pz + TAIL_DZ
        ux, uz = -ARM_DZ, ARM_DX
        k = (ARM_W / 2) / math.hypot(ux, uz)
        d.circle(wx, wz, WHEEL_D / 2, "wheel")
        d.poly([(wx + ux * k, wz + uz * k), (tx + ux * k, tz + uz * k),
                (tx - ux * k, tz - uz * k), (wx - ux * k, wz - uz * k)], "leg")
        d.circle(wx, wz, EYE_R, "leg")
        d.circle(wx, wz, SHOULDER_D / 2, "steel")
        d.circle(px, pz, 0.12, "steel")
        sx, sz = tx - 0.6, tz + 0.9
        d.line(tx, tz, sx, sz, "dim")
        d.circle(sx, sz, 0.09, "steel")
        d.circle(tx, tz, 0.09, "steel")
        d.circle(tx - 0.15, tz + 0.4, 0.09, "pull")            # rest stop
    # pivot, adjuster, stop, return spring
    d.circle(PIVOT_X, GROOVE_D - BED_T / 2, 0.3, "pull")
    for x, lab in ((SCREW_X, "height screw"), (SCREW_X + 0.9, "stop screw")):
        d.rect(x - 0.4, 2.6, x + 0.4, 3.0, "leg")
        d.rect(x - 0.125, GROOVE_D if x == SCREW_X else GROOVE_D + 0.25, x + 0.125, 3.6, "steel")
        d.circle(x, 3.85, 0.3, "pull")
    d.line(SPRING_X, GROOVE_D, SPRING_X, 4.6, "dim")
    d.circle(SPRING_X, 4.6, 0.1, "steel")
    # lock: slot through the bed, stud fixed in the plate, wing knob in front
    zs = stud_z(h)
    zc = GROOVE_D - BED_T / 2
    d.rect(LOCK_X - LOCK_SLOT_W / 2, zc - LOCK_SLOT_L / 2, LOCK_X + LOCK_SLOT_W / 2, zc + LOCK_SLOT_L / 2, "hid")
    d.circle(LOCK_X, zs, 0.32, "pull")
    d.circle(LOCK_X, zs, STUD_D / 2, "steel")
    d.leader(d.x(LOCK_X), d.y(zs - 0.3), d.x(-7.3), d.y(-2.0), "lock: ¼″ stud in the plate, wing knob", "middle")
    d.leader(d.x(LOCK_X + 0.19), d.y(zc + LOCK_SLOT_L / 2), d.x(-6.3), d.y(1.1), "⅜″ slot through the bed", "end")
    d.leader(d.x(SCREW_X), d.y(4.2), d.x(-6.3), d.y(5.6), "height screw, ¼″-20", "middle")
    d.leader(d.x(SCREW_X + 0.9), d.y(3.4), d.x(-3.2), d.y(5.1), "stop screw: sets the final size", "start")
    d.leader(d.x(SPRING_X), d.y(2.0), d.x(-8.4), d.y(2.6), "spring pulls bed up", "start")
    d.leader(d.x(PIVOT_X), d.y(-0.4), d.x(PIVOT_X + 1), d.y(-2.0), "pivot bolt", "start")
    d.leader(d.x(WHEEL_X + 0.3), d.y(h + 0.8), d.x(4.6), d.y(3.9), "spring hold-down, V-rimmed wheel", "start")
    d.leader(d.x(WHEEL_X + TAIL_DX + ARM_DX - 0.15), d.y(h + WHEEL_D / 2 + ARM_DZ + TAIL_DZ + 0.4), d.x(4.6), d.y(4.4), "rest stop: M4 screw and nut in the guard", "start")
    d.leader(d.x(0), d.y(h + BIT_R), d.x(-1.6), d.y(4.3), "⅝″ straight bit", "end")
    d.leader(d.x(0.2), d.y(h + 3.0), d.x(1.2), d.y(5.0), "dust nozzle over the bit", "start")
    d.leader(d.x(LOW_PORT_X), d.y(h + 2.2), d.x(3.1), d.y(5.6), "low port, infeed side", "start")
    d.leader(d.x(GUARD_W / 2), d.y(HOOD_TOP_Z + 0.1), d.x(5.0), d.y(6.4), "top strip and end baffles", "start")
    d.dim_h(-BED_L / 2, BED_L / 2, d.y(-3.8), f"{frac(BED_L)} bed", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(-PLATE_W / 2, PLATE_W / 2, d.y(7.45), f"{frac(PLATE_W)} plate", d.y(PLATE_Z1))
    d.dim_h(SCREW_X, 0, d.y(-2.5), frac(-SCREW_X), d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(0, PIVOT_X, d.y(-2.5), frac(PIVOT_X), d.y(GROOVE_D - BED_T), below=True)
    save(d, "router-front.svg", "Front view of the trim router rougher")

def draw_side():
    h = 0.17
    d = Up(1000, 700, 640, 420, s=62)   # horizontal axis is y
    d.text(500, 26, "Side section through the bit", "h")
    d.text(500, 46, "router lies on its side behind the plate; the side of the bit does the cutting; plate on the left", "n")
    y_back = -PLATE_T - BOX_DEPTH
    d.rect(y_back, PLATE_Z0 - 0.5, 2.2, PLATE_Z0, "wood")                     # base
    d.rect(y_back, PLATE_Z0, y_back + 0.5, 4.0, "wood")  # box back
    d.rect(-PLATE_T, PLATE_Z0, 0, 5.0, "steel")                               # plate, cut short
    za = h + BIT_R
    d.rect(-PLATE_T - 7.0, za - 1.4, -PLATE_T, za + 1.4, "shelf")              # router body
    d.rect(-PLATE_T - 0.15, za - 0.3, 0.15, za + 0.3, "spacer")                # collet / shank
    # bed with its V groove, the notch the bit cuts, and the finished strip
    d.rect(0, GROOVE_D - BED_T, BED_W, GROOVE_D, "wood")
    g = GROOVE_D * TAN30
    d.poly([(GROOVE_Y - g, GROOVE_D), (GROOVE_Y, 0), (GROOVE_Y + g, GROOVE_D)], "bg")
    d.rect(max(0, BIT_Y0), h, BIT_Y1, GROOVE_D, "bg")                          # notch
    d.poly([(GROOVE_Y, 0), (GROOVE_Y - h * TAN30, h), (GROOVE_Y + h * TAN30, h)], "strip")
    # the bit: shank back through the plate hole to the collet, flutes over the bed
    d.rect(BIT_Y0 - SHANK_L, za - 0.125, BIT_Y0, za + 0.125, "steel")
    d.rect(BIT_Y0, za - BIT_R, BIT_Y1, za + BIT_R, "steel")
    d.rect(BED_W, GUARD_Z0, BED_W + GUARD_T, GUARD_Z1, "guard")
    d.rect(0.05, HOOD_TOP_Z, BED_W + GUARD_T, HOOD_TOP_Z + HOOD_T, "guard")   # top strip
    d.rect(0.05, GROOVE_D + 0.05, BED_W, HOOD_TOP_Z, "hid")                    # end baffle outline
    d.rect(ARM_Y0, h + 0.45, ARM_Y1, h + 1.6, "leg")
    d.rect(GROOVE_Y - WHEEL_T / 2, h, GROOVE_Y + WHEEL_T / 2, h + WHEEL_D, "hid")
    d.rect(GROOVE_Y + WHEEL_T / 2, h + WHEEL_D / 2 - 0.1, ARM_Y0, h + WHEEL_D / 2 + 0.1, "steel")   # axle boss
    d.poly([(0, za + BIT_R + 0.2), (NOZZLE_MX / 2 + 0.15, za + BIT_R + 0.2), (PORT_Y1, HOOD_TOP_Z + 0.2), (0, HOOD_TOP_Z + 0.2)], "spacer")
    d.leader(d.x(-4), d.y(za + 1.0), d.x(-5), d.y(3.3), "trim router in its own base, screwed to the plate", "middle")
    d.leader(d.x(-0.2), d.y(4.5), d.x(-1.8), d.y(4.8), "¼″ aluminum plate", "end")
    d.leader(d.x(0.5), d.y(3.0), d.x(1.9), d.y(4.6), "dust nozzle", "start")
    d.leader(d.x(BED_W + 0.12), d.y(2.6), d.x(2.6), d.y(3.2), "polycarbonate", "start")
    d.leader(d.x(ARM_Y1), d.y(1.4), d.x(2.6), d.y(2.2), "hold-down arm", "start")
    d.leader(d.x(0.5), d.y(za), d.x(2.6), d.y(0.6), f"bit: ⅝″ dia, 1″ cut, flutes start just inside the plate hole", "start")
    d.leader(d.x(-0.5), d.y(za), d.x(-4.0), d.y(za + 2.2), "plain ¼″ shank stays behind the bed", "end")
    d.leader(d.x(0.25), d.y(-0.8), d.x(2.6), d.y(-0.9), "bed, against the plate", "start")
    d.dim_h(0, BED_W, d.y(-2.0), f"{frac(BED_W)}", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(0, GROOVE_Y, d.y(-3.0), f"groove {frac(GROOVE_Y)} from the plate", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(y_back, -PLATE_T, d.y(-3.9), f"box about {frac(BOX_DEPTH)} deep: check your router", d.y(-3.5), below=True)
    save(d, "router-side.svg", "Side section of the trim router rougher")

def draw_bed():
    d = Up(1100, 580, 90, 190, s=56)
    d.text(550, 26, "Bed blanks: make two, one with a 60° groove, one square", "h")
    # front face
    d.rect(0, -BED_T, BED_L, 0, "wood")
    d.line(0, -GROOVE_D, BED_L, -GROOVE_D, "hid")
    xc = BED_L / 2
    for x in GUARD_SCREWS_X:
        d.circle(xc + x, -GROOVE_D + GUARD_SCREW_Z, 0.09, "steel")
    d.circle(xc + PIVOT_X, -BED_T / 2, 0.125, "steel")
    d.rect(xc + LOCK_X - LOCK_SLOT_W / 2, -BED_T / 2 - LOCK_SLOT_L / 2, xc + LOCK_X + LOCK_SLOT_W / 2, -BED_T / 2 + LOCK_SLOT_L / 2, "hid")
    d.text(d.x(xc + LOCK_X), d.y(-BED_T / 2 + LOCK_SLOT_L / 2) - 16, f"{frac(LOCK_SLOT_W)} × {frac(LOCK_SLOT_L)} slot", "n")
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
            c = -0.75 + GROOVE_Y                  # the plate side is on the left
            pts = [(-0.75, 0), (c - SQ_W / 2, 0), (c - SQ_W / 2, -GROOVE_D), (c + SQ_W / 2, -GROOVE_D), (c + SQ_W / 2, 0), (0.75, 0)]
        else:
            g = GROOVE_D * TAN30
            c = -0.75 + GROOVE_Y
            pts = [(-0.75, 0), (c - g, 0), (c, -GROOVE_D), (c + g, 0), (0.75, 0)]
        e.poly(pts + [(0.75, -BED_T), (-0.75, -BED_T)], "wood")
        e.dim_v(0, -GROOVE_D, e.x(1.0), f"{frac(GROOVE_D)}", pxo=e.x(0.75), left=False)
        e.text(e.x(-0.75), e.y(0.55), "plate side", "n", "start")
        e.dim_h(-0.75, -0.75 + GROOVE_Y, e.y(-2.4), f"{frac(GROOVE_Y)}", e.y(-BED_T), below=True)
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
    print(f"bit tip {BIT_STICKOUT:.2f}″ past the router base face; shank behind the base face {SHANK_PAST_BASE:.2f}″, so the collet nose may sit up to {MAX_RECESS:.2f}″ behind it for a {MIN_GRIP}″ grip")
    print(f"lock: stud travels {LOCK_TRAVEL:.2f}″ in the bed, slot {LOCK_SLOT_L:.2f}″ × {LOCK_SLOT_W}″, arc sag {LOCK_ARC_SAG:.3f}″; bed weighs about {BED_LB:.2f} lb; spring must exceed {SPRING_MIN_LB:.2f} lb, use about {SPRING_LB:g} lb")
    print(f"hold-down: arm {ARM_L:.2f}″ + tail {TAIL_L:.2f}″; {WHEEL_LB:g} lb at the wheel is {SPRING_AT_TAIL_LB:.1f} lb at the spring post; axle boss {WHEEL_BOSS_L:.3f}″, pivot spacer {PIVOT_SPACER:.2f}″")
    for name, h, w, t in SIZES:
        raw, h1, one, rolled, final, _s0 = two_passes(h, w, t)
        lo, hi = window(h, w, t, SKEW_DEG)
        lo2, hi2 = window(h, w, t, -SKEW_DEG)
        d1, d2 = max(z for _, z in raw) - h1, max(z for _, z in rolled) - h
        print(f"{name}: h {h:g} face {side_of(h):.3f} sawn {w:g}x{t:g} pass-1 stop {h1:.3f} (window {max(lo, lo2):.3f}-{min(hi, hi2):.3f} with ±{SKEW_DEG:g}° lean); "
              f"pass 1 removes {d1:.3f} in {trips(d1)} trips, pass 2 removes {d2:.3f} in {trips(d2)} trips")
    drills = {"#49": 0.0730, "#33": 0.1130, "#26": 0.1470, "#23": 0.1540, "#9": 0.1960, "G": 0.2610, "17/64": 0.2656}
    for name, h, w, t in SIZES:                  # a round pin in a 60° groove has its top at 1.5 × its diameter
        for lab, target in (("pass 1", stop1(h, w, t)), ("pass 2", h)):
            k, dia = min(drills.items(), key=lambda kv: abs(1.5 * kv[1] - target))
            print(f"gauge {name} {lab}: stop {target:.3f}″ -> {k} drill ({dia:.4f}″) tops out at {1.5 * dia:.3f}″")

if __name__ == "__main__":
    main()
