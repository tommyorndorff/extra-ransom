#!/usr/bin/env python3
"""Drawings for the trim-router power rougher (designed, not built).

Usage: python3 tools/woodworking/router_rougher_drawings.py
Writes public/static/rod-tools/power-rougher/router-{passes,front,side,end,plan,bed}.svg
and prints the numbers the page quotes. Inches.

Frame: x along the bed (the strip feeds from +x to -x), y out from the face of
the router plate, z up from the bottom of the V groove under the bit (the BED's
frame: the guard, hood and arm pivots are fixed to the bed, so their z never
changes; the bit and plate move relative to it). A setting h is the height of
the bit's lowest point above the groove bottom: the spring raises the bed, so a
LOWER h is a DEEPER cut, and the height screw pushes the bed down to a larger h.

(Medved) marks a figure from Al Medved's beveler plans.
"""
import math
import os

from modern_craftsman_drawings import Drawing, STYLE, frac

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                   "public", "static", "rod-tools", "power-rougher")

# ── cutter ───────────────────────────────────────────────────────────────
BIT_D, BIT_CUT_L, BIT_OAL = 0.625, 1.0, 2.5    # ⅝″ (Medved); lengths chosen (a 2½″ bit: the sub-plate costs ¼″ of reach)
BIT_R = BIT_D / 2
BIT_Y0 = -0.15                                 # flutes start 0.15″ inside the plate hole (chosen)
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
STOP_X = SCREW_X + 0.9
SPRING_X = -5.8
SCREW_Y = 1.1                                  # height screw, stop screw and spring sit this far from the plate
SCREW_PITCH = 1 / 20                           # ¼″-20 threaded rod
PIVOT_END = BED_L / 2 - PIVOT_X                # pivot hole from the infeed end
GUARD_SCREWS_X, GUARD_SCREW_Z = (-2.5, 0.0, 2.5, 3.4), -0.6

# ── lock: a ¼-20 bolt through a plain hole low in the bed and an arc slot in the plate
LOCK_X, LOCK_Z = -3.9, -0.7                    # bolt in the bed's frame; 1.075″ below the bed top
LOCK_BOLT_D, LOCK_HOLE_D, LOCK_SLOT_W = 0.25, 0.3125, 0.375
SPRING_LB = 5.0                                # spring pull at the working length (est.)

# ── settings and strips ──────────────────────────────────────────────────
H_MIN, H_MAX = 0.08, 0.25
W_MAX, T_MAX = 0.375, 0.30                     # widest, thickest sawn strip
SKEW_DEG = 5.0                                 # a sawn strip's side faces may lean this far
LEANS = ((-SKEW_DEG, -SKEW_DEG), (SKEW_DEG, SKEW_DEG), (-SKEW_DEG, SKEW_DEG), (SKEW_DEG, -SKEW_DEG), (0.0, 0.0))
EXTRA_W = 0.08                                 # saw at least this much wider than the finished face
SIZES = [("tip", 0.11, 0.22, 0.16), ("mid", 0.17, 0.28, 0.21), ("butt", 0.23, 0.36, 0.27)]  # h, w, t
ROUGH_TRIP, LAST_TRIP = 0.05, 0.025            # height removed per trip: two turns of the screw roughing, one for the last (chosen)
H_DRAW = 0.17                                  # the setting the front and side drawings show
H_LEVEL = 0.30                                 # the setting at which the bed lies parallel to the bit's axis (square the router there)

# ── plate, guard, hood ───────────────────────────────────────────────────
PLATE_W, PLATE_Z0, PLATE_Z1, PLATE_T, HOLE_D = 12.0, -3.0, 7.0, 0.25, 0.75
SUBPLATE_T = 0.25                              # router sub-plate behind the plate: squared with shims from the box side
BOX_DEPTH = 9.0
GUARD_X0, GUARD_X1, GUARD_Z0, GUARD_T = -3.25, 3.75, -1.0, 0.25
HOOD_TOP_Z, HOOD_T = 3.3, 0.25                 # top strip rides on the guard
BAFFLE_X_OUT = (-3.25, -3.0)                   # outfeed baffle clears the lock knob
BAFFLE_X_IN = (3.5, 3.75)                      # infeed baffle clears the infeed arm's tail and the low nozzle flange
BAFFLE_Y0, BAFFLE_Z0 = 0.05, GROOVE_D + 0.05   # 0.05″ clear of the plate; a small air gap above the bed top
BAFFLE_SLOT_W, BAFFLE_SLOT_Z1 = 0.6, 0.75      # strip slot: open at the bottom, centred on the groove
NOZZLE_MX, NOZZLE_OD = 0.7, 25.0 / 25.4        # nozzle mouth width, outlet diameter
NOZZLE_H, NOZZLE_H_LOW = 75.0 / 25.4, 100.0 / 25.4   # printed heights (mm in the STL script)
NOZZLE_FLANGE_HALF = 24.0 / 25.4
NOZZLE_NOTCH_W = NOZZLE_OD + 0.4               # notch in the top strip for each outlet: room for the bed's tilt
LOW_PORT_X = 2.2                               # second nozzle, infeed side, past the wheel

# ── hold-downs ───────────────────────────────────────────────────────────
WHEEL_D, WHEEL_T, WHEEL_FLAT, WHEEL_HALF = 1.0, 0.35, 0.04, 25.0
ARM_W = 0.30                                   # arm width (printed width too); eye radius is half
EYE_R = ARM_W / 2
ARM_R = math.hypot(1.2, 0.8)                   # pivot to wheel centre
TAIL_L = 0.90                                  # pivot to spring post
PIVOT_Z = 1.47                                 # arm pivots are screwed to the guard: fixed in the bed's frame
PIVOT_X_OUT, PIVOT_X_IN = 0.2, 2.4
ARM_Y0, ARM_Y1 = 1.05, 1.30
WHEEL_BOSS_L = ARM_Y0 - (GROOVE_Y + WHEEL_T / 2)   # axle boss from the arm to the wheel hub
PIVOT_SPACER = BED_W - ARM_Y1                  # spacer between the arm and the guard sheet
PORT_Y1 = 1.0                                  # dust nozzle stays behind the arms
SHOULDER_D = 0.195                             # hole for a 3/16″ shoulder bolt (#8-32 thread) or a #10 screw's plain shank (0.190″)
WHEEL_LB = 2.0                                 # hold-down force at each wheel (est.)
REST_LIFT = -0.04                              # an empty wheel rests this far below the strip's top
STOP_R, STOP_OFF = 0.082, 0.30                 # vertical #8-32 rest-stop screw, this far toward the pivot from the spring post
STOP_PITCH = 1 / 32                            # #8-32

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

def seat_sawn(w, t, a=0.0, b=None):
    """A sawn w × t strip, enamel flat on the left wall, slid down it until the
    nearest pith-side corner touches the right wall. a and b lean the two side
    faces (degrees), as a sloppy saw cut does. Returns (polygon in (y, z) from
    the groove bottom, s0)."""
    b = a if b is None else b
    ta, tb = t * math.tan(math.radians(a)), t * math.tan(math.radians(b))
    s0 = max(0.0, t * TAN30 - ta)
    up, into = (-0.5, COS30), (COS30, 0.5)
    pt = lambda s, d: (up[0] * s + into[0] * d, up[1] * s + into[1] * d)
    return [pt(s0, 0), pt(s0 + w, 0), pt(s0 + w + tb, t), pt(s0 + ta, t)], s0

def roll_120(poly, h1):
    """After pass 1: put the new face on the left wall, enamel on the right."""
    cy, cz = -0.5 * h1 / COS30, h1              # enamel / new-face corner
    c, s = math.cos(math.radians(120)), math.sin(math.radians(120))
    return [(c * (y - cy) - s * (z - cz), s * (y - cy) + c * (z - cz)) for y, z in poly]

def stop1(h, w, t):
    """Pass-1 stop: the middle of the window that leaves a full triangle."""
    return h + t / 2 + 0.43 * (w - side_of(h))

def two_passes(h, w, t, a=0.0, b=None, h1=None):
    raw, s0 = seat_sawn(w, t, a, b)
    if h1 is None:
        h1 = stop1(h, w, t)
    one = clip_below(raw, h1)
    rolled = roll_120(one, h1)
    final = clip_below(rolled, h)
    return raw, h1, one, rolled, final, s0

def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2 if poly else 0.0

def full(h, w, t, a=0.0, b=None, h1=None):
    return abs(area(two_passes(h, w, t, a, b, h1)[4]) - h * h * TAN30) < 1e-7

def window(h, w, t, a=0.0, b=None):
    """(lowest, highest) pass-1 stop that still gives a full triangle."""
    hs = [x / 4000 for x in range(int(h * 4000), int((h + 0.55) * 4000))]
    ok = [x for x in hs if full(h, w, t, a, b, x)]
    return (min(ok), max(ok)) if ok else None

def worst_window(h, w, t):
    lo, hi = 0.0, 9.0
    for a, b in LEANS:
        r = window(h, w, t, a, b)
        if not r:
            return None
        lo, hi = max(lo, r[0]), min(hi, r[1])
    return lo, hi

def raw_top(w, t, a=0.0, b=None):
    return max(z for _, z in seat_sawn(w, t, a, b)[0])

def wheel_half_width(u):
    return min(WHEEL_FLAT / 2 + u * math.tan(math.radians(WHEEL_HALF)), WHEEL_T / 2)

def arm_pose(pivot_x, bottom):
    """Pivot is fixed to the guard. With the wheel's bottom at `bottom`, returns
    the wheel centre, the pivot and the spring post (the arm's far end)."""
    wz = bottom + WHEEL_D / 2
    dz = PIVOT_Z - wz
    dx = math.sqrt(ARM_R ** 2 - dz ** 2)
    ux, uz = dx / ARM_R, dz / ARM_R
    return (pivot_x - dx, wz), (pivot_x, PIVOT_Z), (pivot_x + ux * TAIL_L, PIVOT_Z + uz * TAIL_L)

def nozzle_half(zr):
    """Half width of the nozzle (x) at height zr above its mouth: widens to the round outlet."""
    return NOZZLE_MX / 2 + (NOZZLE_OD / 2 - NOZZLE_MX / 2) * min(1.0, zr / (0.65 * NOZZLE_H))

def tilt_deg(h):
    """The bed rotates about its pivot, so away from H_LEVEL the plate, bit and nozzles tilt this much to it."""
    return math.degrees((h - H_LEVEL) / PIVOT_X)

def nozzle_z(h, x):
    """Mouth height (bed's frame) of a nozzle whose mouth sits `x` from the bit, with its x-wise lever about the pivot."""
    return nozzle_mouth_z(H_LEVEL) + (h - H_LEVEL) * (PIVOT_X - x) / PIVOT_X

def bit_axis(h):
    return h + BIT_R

def nozzle_mouth_z(h):
    return h + BIT_D + 0.2                      # over the bit

def low_mouth_z(h):
    return bit_axis(h) + 0.04

# ── checks ───────────────────────────────────────────────────────────────
RAW_MAX_TOP = raw_top(W_MAX, T_MAX)
H_OPEN = 0.64                                   # bed pushed fully down: the biggest sawn strip slides under the bit
assert H_OPEN >= RAW_MAX_TOP + 0.015, "bed does not open far enough for the biggest raw strip"

for _h in [x / 1000 for x in range(int(H_MIN * 1000), int(H_MAX * 1000) + 1, 5)]:
    for _w, _t in ((max(W_MAX, side_of(_h)), T_MAX), (side_of(_h) + EXTRA_W, _h + 0.005), (W_MAX, max(_h, 0.2))):
        _raw, _h1, _one, _rolled, _final, _s0 = two_passes(_h, _w, _t)
        assert abs(area(_final) - _h * _h * TAN30) < 1e-9, ("not a full triangle", _h, _w, _t)
        for _p in _final:                       # inside the 60° groove
            assert abs(_p[0]) <= _p[1] * TAN30 + 1e-9
        assert _h1 <= H_OPEN, "bed cannot open far enough for the first pass"
        assert _s0 * COS30 + _t / 2 <= GROOVE_D + 0.3, "sawn corner does not reach the right wall"
        for _p in _raw:                         # the strip is under the bit's cutting length
            assert BIT_Y0 + 0.05 < GROOVE_Y + _p[0] < BIT_Y1 - 0.05, "strip outside the cut"
# a strip sawn EXTRA_W wider than the finished face survives 5° of lean either way
for _hh in range(8, 26, 2):
    for _tt in range(_hh, 31, 3):
        _h, _t = _hh / 100, _tt / 100
        _w = min(W_MAX, side_of(_h) + EXTRA_W)
        for _a, _b in LEANS:
            assert full(_h, _w, _t, _a, _b, stop1(_h, _w, _t)), ("lean loses a corner", _h, _w, _t, _a, _b)
SIZE_WINDOWS = {}
for _n, _h, _w, _t in SIZES:
    _win = worst_window(_h, _w, _t)
    assert _win and _win[0] + 0.01 < stop1(_h, _w, _t) < _win[1] - 0.01, ("stop too near the window edge", _n, _win)
    assert _w >= side_of(_h) + EXTRA_W - 1e-9 and _w <= W_MAX and _t >= _h
    SIZE_WINDOWS[_n] = _win
assert W_MAX <= 2 * GROOVE_D * TAN30, "widest strip does not fit the groove"
assert W_MAX + 0.04 <= SQ_W and WHEEL_T < SQ_W, "squaring groove too narrow"
assert H_MIN > 0.05, "stop must keep the bit off the groove bottom"

# the bit: flutes over the bed, plain shank behind the plate
assert BIT_Y1 < BED_W - 0.2, "bit tip would reach the guard"
assert BIT_Y0 <= 0 or H_MIN + BIT_R - 0.125 >= GROOVE_D, "the plain shank would hit the bed"
assert BIT_Y0 > -PLATE_T, "flutes would run behind the plate"
assert BIT_OAL >= 2.5, "the sub-plate needs a 2½″ bit for the collet grip"
assert BIT_D < HOLE_D
_ys = [y for y, _ in seat_sawn(W_MAX, T_MAX)[0]]
assert BIT_Y0 < GROOVE_Y - GROOVE_D * TAN30 - 0.2 and BIT_Y1 > GROOVE_Y + GROOVE_D * TAN30 + 0.1, "bit does not span the groove"
NOTCH = 2 * math.sqrt(BIT_R ** 2 - (BIT_R - min(BIT_D / 2, GROOVE_D - H_MIN)) ** 2)
SHANK_L = BIT_OAL - BIT_CUT_L
SHANK_PAST_BASE = SHANK_L - (PLATE_T + SUBPLATE_T + BIT_Y0)   # shank behind the router's base face
MIN_GRIP = 0.75
MAX_RECESS = SHANK_PAST_BASE - MIN_GRIP         # collet nose may sit this far behind the base face
BIT_STICKOUT = PLATE_T + SUBPLATE_T + BIT_Y1   # bit tip past the router's base face
assert MAX_RECESS > 0.3

# the strip's slot in the end baffles: open at the bottom, over the raw strip
_ylo, _yhi = GROOVE_Y + min(_ys), GROOVE_Y + max(_ys)
assert GROOVE_Y - BAFFLE_SLOT_W / 2 <= _ylo - 0.02 and _yhi + 0.02 <= GROOVE_Y + BAFFLE_SLOT_W / 2, "strip slot too narrow"
assert BAFFLE_SLOT_Z1 >= RAW_MAX_TOP + 0.1, "strip slot too low for the biggest raw strip"
assert BAFFLE_Z0 > GROOVE_D and BAFFLE_SLOT_Z1 < HOOD_TOP_Z

# the height screw, stop screw and spring stand clear of the strip's path across the groove mouth
assert SCREW_Y - 0.2 > GROOVE_Y + GROOVE_D * TAN30 and SCREW_Y + 0.2 < BED_W, "screws in the strip's path"

# lock: bolt through a plain hole in the bed, arc slot in the plate
RATIO = (PIVOT_X - 0) / (PIVOT_X - SCREW_X)     # bed movement at the bit per inch at the screw
PER_TURN = SCREW_PITCH * RATIO
SCREW_TRAVEL = (H_OPEN - H_MIN) / RATIO
LOCK_RATIO = (PIVOT_X - LOCK_X) / PIVOT_X
LOCK_TRAVEL = (H_OPEN - H_MIN) * LOCK_RATIO
LOCK_SLOT_L = LOCK_TRAVEL + LOCK_BOLT_D + 0.06
LOCK_ARC_SAG = (PIVOT_X - LOCK_X) * (1 - math.cos((H_OPEN - H_MIN) / PIVOT_X))
assert LOCK_BOLT_D + 2 * LOCK_ARC_SAG < LOCK_SLOT_W, "the arc of the bed walks off the bolt"
assert LOCK_Z + LOCK_HOLE_D / 2 < -0.3, "lock hole too near the groove floor"
assert LOCK_Z - LOCK_HOLE_D / 2 - (GROOVE_D - BED_T) >= 0.25, "lock hole too near the bed's bottom"
LOCK_KNOB_R = 0.32
assert LOCK_X + LOCK_KNOB_R < GUARD_X0 - 0.2 and LOCK_X - LOCK_KNOB_R > -PLATE_W / 2 + 0.3, "lock knob clashes with the guard or the plate edge"
def lock_slot_zp(h):
    """Bolt height in the plate's frame (equal to the bed's at H_DRAW) when the setting is h."""
    return LOCK_Z - (h - H_DRAW) * LOCK_RATIO
LOCK_SLOT_ZTOP = lock_slot_zp(H_MIN) + (LOCK_BOLT_D + 0.06) / 2
LOCK_SLOT_ZBOT = lock_slot_zp(H_OPEN) - (LOCK_BOLT_D + 0.06) / 2
LOCK_MID_H = (H_MIN + H_OPEN) / 2
BED_LB = BED_L * BED_W * BED_T * 0.0255          # maple, 0.0255 lb/in³ (est.)
SPRING_MIN_LB = (BED_LB * PIVOT_X + 0.4 * PIVOT_X) / (PIVOT_X - SPRING_X)   # float the bed and guard
assert SPRING_LB > 4 * SPRING_MIN_LB, "spring too weak to keep the bed on the screws"

# hold-down wheels, arms, nozzle, baffles, spring and stops over every setting
for _i in range(int(H_MIN * 100), int(H_OPEN * 100) + 1):
    _h = _i / 100
    ax, az = 0.0, bit_axis(_h)
    for _bot in [_h + REST_LIFT + k * 0.01 for k in range(0, 11)]:               # outfeed: on the cut face
        _bot = max(_bot, H_MIN + REST_LIFT)
        (wx, wz), _, _ = arm_pose(PIVOT_X_OUT, _bot)
        assert math.hypot(wx - ax, wz - az) >= BIT_R + WHEEL_D / 2 + 0.05, ("outfeed wheel hits the bit", _h, _bot)
    for _bot in [max(H_MIN + REST_LIFT, _h + REST_LIFT) + k * 0.01 for k in range(0, 11)]:   # infeed: on the strip's top
        (wx, wz), (px, pz), (tx, tz) = arm_pose(PIVOT_X_IN, _bot)
        assert math.hypot(wx - ax, wz - az) >= BIT_R + WHEEL_D / 2 + 0.05, ("infeed wheel hits the bit", _h, _bot)
        _g = 9.0                                                                   # gap to the nozzle over the bit
        for _k in range(0, 120):
            _zz = nozzle_mouth_z(_h) + _k * 0.02
            if abs(_zz - wz) < WHEEL_D / 2:
                _g = min(_g, wx - math.sqrt(WHEEL_D ** 2 / 4 - (_zz - wz) ** 2) - nozzle_half(_zz - nozzle_mouth_z(_h)))
        assert _g >= 0.03, ("infeed wheel touches the nozzle", _h, _bot, _g)
        assert tx + ARM_W / 2 <= BAFFLE_X_IN[0] - 0.05, ("infeed arm's tail reaches the baffle", _bot, tx)
for _bot in (0.04, 0.2, 0.4, 0.62):                                                # infeed wheel vs the low nozzle's flange
    (wx, wz), _, (tx, tz) = arm_pose(PIVOT_X_IN, _bot)
    assert LOW_PORT_X + NOZZLE_FLANGE_HALF < BAFFLE_X_IN[0] - 0.2
assert -WHEEL_D / 2 > -1.5 and BAFFLE_X_OUT[0] - 0.1 > -(PIVOT_X_IN - 0.2) - 1.5
assert H_MIN + REST_LIFT + WHEEL_D / 2 - EYE_R - GROOVE_D >= 0.0
_tipbot = SIZES[0][1] + REST_LIFT                # smallest finished example: arm eye clears the bed top
assert _tipbot + WHEEL_D / 2 - EYE_R - GROOVE_D >= 0.03, "arm eye would sit on the bed top"
for _u in [i / 200 for i in range(int((GROOVE_D - (H_MIN + REST_LIFT)) * 200) + 1)]:   # wheel at rest drop sits in the groove
    assert wheel_half_width(_u) <= (H_MIN + REST_LIFT + _u) * TAN30 + 1e-9, "hold-down wheel binds in the groove"
assert ARM_Y0 > PORT_Y1 and ARM_Y1 < BED_W, "arm plane"
assert WHEEL_BOSS_L > 0.2 and PIVOT_SPACER > 0.1
ARM_L = ARM_R
SPRING_AT_TAIL_LB = WHEEL_LB * ARM_L / TAIL_L    # spring pull for WHEEL_LB at the wheel
assert SPRING_AT_TAIL_LB < 4.0, "tail pull too big for a printed eye"
# The spring pulls straight up from the post to an anchor on the guard. The rest stop is a vertical
# #8-32 screw above the tail, toward the pivot, so it stays off the spring line; the post screw's head
# sticks out through a slot in the guard and doubles as the lift handle.
SPRING_DX, SPRING_DZ = 0.0, 1.0
def stop_pos(pivot_x, bottom):
    """(x of the stop screw, z of its tip where it meets the arm's top edge)."""
    _, (px, pz), (tx, tz) = arm_pose(pivot_x, bottom)
    ux = (tx - px) / TAIL_L; uz = (tz - pz) / TAIL_L
    xs = tx - STOP_OFF
    zc = pz + uz * (xs - px) / ux + (ARM_W / 2) / ux
    return xs, zc
for _px in (PIVOT_X_OUT, PIVOT_X_IN):
    for _bot in (0.04, 0.13, 0.2, 0.4, 0.58):
        _, _, (tx, tz) = arm_pose(_px, _bot)
        xs, zc = stop_pos(_px, _bot)
        assert abs(xs - tx) >= 0.2, ("rest stop on the spring line", _px, _bot)
        assert tz + SPRING_DZ <= HOOD_TOP_Z - 0.2 and zc + 0.7 < HOOD_TOP_Z, "spring anchor or stop screw reaches the top strip"
# lift-handle slot in the guard: the post screw swings through this box
_tails = {px_: [arm_pose(px_, b / 100)[2] for b in range(4, 63, 2)] for px_ in (PIVOT_X_OUT, PIVOT_X_IN)}
LIFT_SLOT = {px_: (min(t[0] for t in v) - 0.12, max(t[0] for t in v) + 0.12, min(t[1] for t in v) - 0.12, max(t[1] for t in v) + 0.12)
             for px_, v in _tails.items()}
assert LIFT_SLOT[PIVOT_X_IN][1] <= BAFFLE_X_IN[0] - 0.05, "lift slot runs into the infeed baffle"

# Feed direction from the router's rotation. A router turns clockwise seen from its
# top (collet end); the bit's tip faces the operator, so from the front it turns the
# other way round. x is to the right and z is up as seen from the front; for a
# counter-clockwise turn the bit's underside, which does the cutting, moves toward +x.
CCW_FROM_FRONT = ROUTER_CW_FROM_COLLET
BIT_UNDERSIDE_X = +1 if CCW_FROM_FRONT else -1
FEED_X = -1                                     # the strip moves right to left
assert BIT_UNDERSIDE_X * FEED_X < 0, "climb cut: the underside would move with the strip"

# trips: each pass is many trips with the screw backed off between them
def trips(depth):
    """Trips of at most ROUGH_TRIP each; the last takes whatever is left up to the stop."""
    return max(1, math.ceil(depth / ROUGH_TRIP - 1e-9))
TIP_FPM = math.pi * BIT_D * ROUTER_RPM / 12
CHIP_MM = FEED_IPS * 60 / (ROUTER_RPM * FLUTES) * 25.4
def stop_turn_at_wheel(pivot_x=PIVOT_X_IN, bottom=0.2):
    """Wheel drop per turn of the vertical #8-32 rest-stop screw: the screw pushes the arm's top edge
    down by one pitch, the wheel moves ARM_R / (stop's lever arm) times as far."""
    _, (px, pz), (tx, tz) = arm_pose(pivot_x, bottom)
    xs, _ = stop_pos(pivot_x, bottom)
    return STOP_PITCH * ARM_R / (xs - px)
STOP_TURN_AT_WHEEL = stop_turn_at_wheel()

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
    d = Up(1200, 560, 0, 330, s=420)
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
    d.text(600, 535, "Red line: the underside of the bit. The bit notches the bed walls above this line; below it the walls still carry the strip.", "n")
    save(d, "router-passes.svg", "Two-pass beveling in a 60 degree groove")

def stud_label(d):
    pass

def draw_front():
    h = H_DRAW
    d = Up(1300, 820, 650, 560, s=60)
    d.text(650, 26, "Front view (guard, top strip and end baffles are clear polycarbonate on the bed)", "h")
    d.text(650, 46, "strip feeds RIGHT TO LEFT; the underside of the bit moves left to right; the spring raises the bed (deeper cut)", "n")
    d.rect(-PLATE_W / 2, PLATE_Z0, PLATE_W / 2, PLATE_Z1, "spacer")
    # plate arc slot for the lock bolt, behind the bed
    d.rect(LOCK_X - LOCK_SLOT_W / 2, LOCK_SLOT_ZBOT, LOCK_X + LOCK_SLOT_W / 2, LOCK_SLOT_ZTOP, "hid")
    d.circle(0, h + BIT_R, HOLE_D / 2, "bg")
    d.rect(-BED_L / 2, GROOVE_D - BED_T, BED_L / 2, GROOVE_D, "wood")
    d.line(-BED_L / 2, 0, BED_L / 2, 0, "hid")
    d.rect(GUARD_X0, GUARD_Z0, GUARD_X1, HOOD_TOP_Z, "guard")
    d.rect(GUARD_X0, HOOD_TOP_Z, GUARD_X1, HOOD_TOP_Z + HOOD_T, "guard")        # top strip, edge on
    for a, b in (BAFFLE_X_OUT, BAFFLE_X_IN):
        d.rect(a, BAFFLE_Z0, b, HOOD_TOP_Z, "guard")                              # end baffles, edge on
    for x in GUARD_SCREWS_X:
        d.circle(x, GUARD_SCREW_Z, 0.14, "steel")
    d.circle(0, h + BIT_R, BIT_R, "steel")
    d.rect(-BED_L / 2, h - 0.004, BED_L / 2, h + 0.004, "strip")
    zn, zl = nozzle_mouth_z(h), low_mouth_z(h)
    d.rect(-NOZZLE_MX / 2, zn, NOZZLE_MX / 2, zn + NOZZLE_H, "hid")
    d.rect(LOW_PORT_X - NOZZLE_MX / 2, zl, LOW_PORT_X + NOZZLE_MX / 2, zl + NOZZLE_H_LOW, "hid")
    anchors = []
    for px_, name in ((PIVOT_X_OUT, "out"), (PIVOT_X_IN, "in")):
        (wx, wz), (px, pz), (tx, tz) = arm_pose(px_, h)
        ux, uz = px - wx, pz - wz
        n = math.hypot(ux, uz); ux, uz = -uz / n, ux / n
        k = ARM_W / 2
        d.circle(wx, wz, WHEEL_D / 2, "wheel")
        d.poly([(wx + ux * k, wz + uz * k), (tx + ux * k, tz + uz * k),
                (tx - ux * k, tz - uz * k), (wx - ux * k, wz - uz * k)], "leg")
        d.circle(wx, wz, EYE_R, "leg")
        d.circle(wx, wz, SHOULDER_D / 2, "steel")
        d.circle(px, pz, 0.12, "steel")
        sx, sz = tx + SPRING_DX, tz + SPRING_DZ
        d.line(tx, tz, sx, sz, "dim")
        d.circle(sx, sz, 0.09, "steel")
        d.circle(tx, tz, 0.09, "steel")
        stx, stz = stop_pos(px_, h)
        d.rect(stx - STOP_R, stz, stx + STOP_R, stz + 0.7, "steel")
        d.rect(stx - 0.3, stz + 0.7, stx + 0.3, stz + 0.95, "pull")
        lx0, lx1, lz0, lz1 = LIFT_SLOT[px_]
        d.rect(lx0, lz0, lx1, lz1, "hid")
        anchors.append((name, px, pz, sx, sz, stx, stz))
    # pivot, adjuster, stop, return spring
    d.circle(PIVOT_X, GROOVE_D - BED_T / 2, 0.3, "pull")
    for x in (SCREW_X, STOP_X):
        d.rect(x - 0.4, 2.6, x + 0.4, 3.0, "leg")
        d.rect(x - 0.125, GROOVE_D if x == SCREW_X else GROOVE_D + 0.25, x + 0.125, 3.6, "steel")
        d.circle(x, 3.85, 0.3, "pull")
    d.line(SPRING_X, GROOVE_D, SPRING_X, 4.6, "dim")
    d.circle(SPRING_X, 4.6, 0.1, "steel")
    # lock: wing knob and bolt in the bed, plate slot behind
    d.circle(LOCK_X, LOCK_Z, 0.32, "pull")
    d.circle(LOCK_X, LOCK_Z, LOCK_BOLT_D / 2, "steel")
    d.leader(d.x(LOCK_X), d.y(LOCK_Z - 0.3), d.x(-8.2), d.y(-2.0), "lock: ¼-20 bolt, wing knob in front", "start")
    d.leader(d.x(LOCK_X), d.y(LOCK_SLOT_ZBOT + 0.1), d.x(-8.2), d.y(-3.0), "⅜″ arc slot in the plate", "start")
    d.leader(d.x(SCREW_X), d.y(4.2), d.x(-8.4), d.y(5.6), "height screw, ¼″-20", "start")
    d.leader(d.x(STOP_X), d.y(3.4), d.x(-3.2), d.y(5.1), "stop screw: sets the final size", "start")
    d.leader(d.x(SPRING_X), d.y(2.0), d.x(-8.6), d.y(2.6), "spring pulls bed up", "start")
    d.leader(d.x(PIVOT_X), d.y(-0.4), d.x(PIVOT_X + 1), d.y(-2.0), "pivot bolt", "start")
    name, px, pz, sx, sz, stx, stz = anchors[1]
    d.leader(d.x(stx), d.y(stz + 0.9), d.x(5.0), d.y(4.2), "rest stop: vertical #8-32 screw in a bracket on the guard", "start")
    d.leader(d.x(sx), d.y(sz), d.x(5.0), d.y(4.8), "spring pulls straight up; post screw = lift handle", "start")
    d.leader(d.x(2.0), d.y(h + 0.2), d.x(5.0), d.y(3.6), "spring hold-down, V-rimmed wheel", "start")
    d.leader(d.x(px), d.y(pz), d.x(5.0), d.y(2.9), "arm pivot: shoulder bolt through the guard", "start")
    d.leader(d.x(0), d.y(h + BIT_R + 0.3), d.x(-0.5), d.y(4.7), "⅝″ straight bit", "start")
    d.leader(d.x(0.2), d.y(zn + 2.4), d.x(-0.8), d.y(6.2), "dust nozzle over the bit", "end")
    d.leader(d.x(LOW_PORT_X), d.y(zl + 2.6), d.x(1.2), d.y(6.6), "low port, infeed side", "start")
    d.leader(d.x(GUARD_X1 - 0.1), d.y(HOOD_TOP_Z + 0.1), d.x(4.6), d.y(6.0), "top strip and end baffles", "start")
    d.dim_h(-BED_L / 2, BED_L / 2, d.y(-3.8), f"{frac(BED_L)} bed", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(-PLATE_W / 2, PLATE_W / 2, d.y(7.45), f"{frac(PLATE_W)} plate", d.y(PLATE_Z1))
    d.dim_h(SCREW_X, 0, d.y(-2.5), frac(-SCREW_X), d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(0, PIVOT_X, d.y(-2.5), frac(PIVOT_X), d.y(GROOVE_D - BED_T), below=True)
    save(d, "router-front.svg", "Front view of the trim router rougher")
    return anchors

def draw_side():
    h = H_DRAW
    d = Up(1000, 700, 640, 420, s=62)   # horizontal axis is y
    d.text(500, 26, "Side section through the bit", "h")
    d.text(500, 46, "router lies on its side behind the plate; the side of the bit does the cutting; plate on the left", "n")
    y_back = -PLATE_T - BOX_DEPTH
    d.rect(y_back, PLATE_Z0 - 0.5, 2.2, PLATE_Z0, "wood")                     # base
    d.rect(y_back, PLATE_Z0, y_back + 0.5, 4.0, "wood")  # box back
    d.rect(-PLATE_T, PLATE_Z0, 0, 5.0, "steel")                               # plate, cut short
    za = h + BIT_R
    d.rect(-PLATE_T - SUBPLATE_T, za - 1.5, -PLATE_T, za + 1.5, "steel")        # router sub-plate
    d.rect(-PLATE_T - SUBPLATE_T - 7.0, za - 1.4, -PLATE_T - SUBPLATE_T, za + 1.4, "shelf")   # router body
    d.rect(-PLATE_T - SUBPLATE_T - 0.15, za - 0.3, -PLATE_T, za + 0.3, "spacer")             # collet
    d.rect(0, GROOVE_D - BED_T, BED_W, GROOVE_D, "wood")
    g = GROOVE_D * TAN30
    d.poly([(GROOVE_Y - g, GROOVE_D), (GROOVE_Y, 0), (GROOVE_Y + g, GROOVE_D)], "bg")
    d.rect(max(0, BIT_Y0), h, BIT_Y1, GROOVE_D, "bg")                          # notch
    d.poly([(GROOVE_Y, 0), (GROOVE_Y - h * TAN30, h), (GROOVE_Y + h * TAN30, h)], "strip")
    d.rect(BIT_Y0 - SHANK_L, za - 0.125, BIT_Y0, za + 0.125, "steel")          # shank back to the collet
    d.rect(BIT_Y0, za - BIT_R, BIT_Y1, za + BIT_R, "steel")                    # flutes
    d.rect(BED_W, GUARD_Z0, BED_W + GUARD_T, HOOD_TOP_Z, "guard")
    d.rect(BAFFLE_Y0, HOOD_TOP_Z, BED_W + GUARD_T, HOOD_TOP_Z + HOOD_T, "guard")   # top strip
    d.rect(BAFFLE_Y0, BAFFLE_Z0, BED_W, HOOD_TOP_Z, "hid")                     # end baffle outline
    d.rect(ARM_Y0, h + 0.45, ARM_Y1, h + 1.6, "leg")
    d.rect(GROOVE_Y - WHEEL_T / 2, h, GROOVE_Y + WHEEL_T / 2, h + WHEEL_D, "hid")
    d.rect(GROOVE_Y + WHEEL_T / 2, h + WHEEL_D / 2 - 0.1, ARM_Y0, h + WHEEL_D / 2 + 0.1, "steel")   # axle boss
    d.poly([(0, nozzle_mouth_z(h)), (NOZZLE_MX / 2 + 0.15, nozzle_mouth_z(h)), (PORT_Y1, HOOD_TOP_Z + 0.5), (0, HOOD_TOP_Z + 0.5)], "spacer")
    d.leader(d.x(-4), d.y(za + 1.0), d.x(-5.2), d.y(3.3), "trim router in its own base", "middle")
    d.leader(d.x(-PLATE_T - SUBPLATE_T / 2), d.y(za + 1.5), d.x(-2.6), d.y(5.6), "¼″ sub-plate: shimmed from the box side", "middle")
    d.leader(d.x(y_back + 0.25), d.y(2.0), d.x(y_back + 0.6), d.y(4.8), "removable back panel", "start")
    d.leader(d.x(-0.2), d.y(4.5), d.x(-1.8), d.y(4.8), "¼″ aluminum plate", "end")
    d.leader(d.x(0.5), d.y(3.0), d.x(1.9), d.y(4.9), "dust nozzle", "start")
    d.leader(d.x(BED_W + 0.12), d.y(2.6), d.x(2.0), d.y(3.2), "polycarbonate", "start")
    d.leader(d.x(ARM_Y1), d.y(1.4), d.x(2.0), d.y(2.2), "hold-down arm", "start")
    d.leader(d.x(0.85), d.y(za), d.x(2.0), d.y(0.4), "bit: ⅝″ dia, 1″ cut", "start")
    d.leader(d.x(-0.6), d.y(za), d.x(-3.6), d.y(za + 2.2), "plain ¼″ shank stays behind the bed", "end")
    d.leader(d.x(0.25), d.y(-0.8), d.x(2.0), d.y(-0.9), "bed, against the plate", "start")
    d.dim_h(0, BED_W, d.y(-2.2), f"{frac(BED_W)}", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(0, GROOVE_Y, d.y(-1.5), f"groove {frac(GROOVE_Y)} from the plate", d.y(GROOVE_D - BED_T), below=True)
    d.dim_h(y_back, -PLATE_T, d.y(-3.9), f"box about {frac(BOX_DEPTH)} deep: check your router", d.y(-3.5), below=True)
    save(d, "router-side.svg", "Side section of the trim router rougher")

def draw_end():
    """End view from the infeed: the infeed baffle face-on with its strip slot."""
    d = Up(900, 740, 150, 540, s=100)
    d.text(450, 26, "End view from the infeed: the baffle and its strip slot", "h")
    d.text(450, 46, "plate on the left; the slot is open at the bottom so a raw strip, or a gauge, slides in along the groove", "n")
    d.rect(-PLATE_T, -1.4, 0, HOOD_TOP_Z + 0.9, "spacer")
    d.rect(0, GROOVE_D - BED_T, BED_W, GROOVE_D, "wood")
    g = GROOVE_D * TAN30
    d.poly([(GROOVE_Y - g, GROOVE_D), (GROOVE_Y, 0), (GROOVE_Y + g, GROOVE_D)], "bg")
    d.rect(BED_W, GUARD_Z0, BED_W + GUARD_T, HOOD_TOP_Z, "guard")
    d.rect(BAFFLE_Y0, HOOD_TOP_Z, BED_W + GUARD_T, HOOD_TOP_Z + HOOD_T, "guard")
    sw = BAFFLE_SLOT_W / 2
    d.poly([(BAFFLE_Y0, BAFFLE_Z0), (GROOVE_Y - sw, BAFFLE_Z0), (GROOVE_Y - sw, BAFFLE_SLOT_Z1), (GROOVE_Y + sw, BAFFLE_SLOT_Z1),
            (GROOVE_Y + sw, BAFFLE_Z0), (BED_W, BAFFLE_Z0), (BED_W, HOOD_TOP_Z), (BAFFLE_Y0, HOOD_TOP_Z)], "guard")
    raw, _ = seat_sawn(W_MAX, T_MAX)
    d.poly([(GROOVE_Y + y, z) for y, z in raw], "gone")
    # height screw, stop screw and spring, 1.1″ from the plate (dashed: they stand further along the bed)
    d.rect(SCREW_Y - 0.125, GROOVE_D, SCREW_Y + 0.125, 3.6, "hid")
    d.circle(SCREW_Y, 3.85, 0.3, "hid")
    d.leader(d.x(SCREW_Y), d.y(3.9), d.x(1.9), d.y(4.3), "height screw, stop screw and spring", "start")
    d.dim_h(0, SCREW_Y, d.y(4.6), f"{SCREW_Y:g}″ from the plate", d.y(4.1))
    d.dim_h(GROOVE_Y - sw, GROOVE_Y + sw, d.y(1.15), f"slot {frac(BAFFLE_SLOT_W)}", d.y(BAFFLE_SLOT_Z1))
    d.dim_v_text(GROOVE_D, BAFFLE_SLOT_Z1, d.x(BED_W + 0.45), f"slot top {BAFFLE_SLOT_Z1:g}″; biggest raw strip {RAW_MAX_TOP:.3f}″", pxo=d.x(BED_W))
    d.dim_h(0, GROOVE_Y, d.y(-1.55), frac(GROOVE_Y), d.y(GROOVE_D - BED_T), below=True)
    save(d, "router-end.svg", "End view with the baffle slot")

def draw_plan():
    d = Drawing(1300, 420, 650, 90, s=70)
    d.text(650, 26, "Plan view: hood, nozzles and the lock bolt", "h")
    d.text(650, 46, "plate along the top; strip feeds right to left in the groove", "n")
    d.rect(-PLATE_W / 2, -PLATE_T, PLATE_W / 2, 0, "spacer")
    d.rect(-BED_L / 2, 0, BED_L / 2, BED_W, "wood")
    d.line(-BED_L / 2, GROOVE_Y, BED_L / 2, GROOVE_Y, "hid")
    d.rect(GUARD_X0, BED_W, GUARD_X1, BED_W + GUARD_T, "guard")
    # top strip with a notch for each nozzle outlet
    for cx in (0.0, LOW_PORT_X):
        pass
    pts = [(GUARD_X0, BAFFLE_Y0), (-NOZZLE_NOTCH_W / 2, BAFFLE_Y0), (-NOZZLE_NOTCH_W / 2, NOZZLE_OD / 2 + NOZZLE_NOTCH_W / 2),
           (NOZZLE_NOTCH_W / 2, NOZZLE_OD / 2 + NOZZLE_NOTCH_W / 2), (NOZZLE_NOTCH_W / 2, BAFFLE_Y0),
           (LOW_PORT_X - NOZZLE_NOTCH_W / 2, BAFFLE_Y0), (LOW_PORT_X - NOZZLE_NOTCH_W / 2, NOZZLE_OD / 2 + NOZZLE_NOTCH_W / 2),
           (LOW_PORT_X + NOZZLE_NOTCH_W / 2, NOZZLE_OD / 2 + NOZZLE_NOTCH_W / 2), (LOW_PORT_X + NOZZLE_NOTCH_W / 2, BAFFLE_Y0),
           (GUARD_X1, BAFFLE_Y0), (GUARD_X1, BED_W + GUARD_T), (GUARD_X0, BED_W + GUARD_T)]
    d.poly(pts, "guard")
    for cx in (0.0, LOW_PORT_X):
        d.add(f'<circle class="steel" cx="{d.x(cx):.1f}" cy="{d.y(NOZZLE_OD / 2):.1f}" r="{NOZZLE_OD / 2 * d.s:.1f}" style="fill-opacity:.35"/>')
    for a, b in (BAFFLE_X_OUT, BAFFLE_X_IN):
        d.rect(a, BAFFLE_Y0, b, BED_W, "leg")
    for x in GUARD_SCREWS_X:
        d.add(f'<circle class="steel" cx="{d.x(x):.1f}" cy="{d.y(BED_W + 0.12):.1f}" r="{0.08 * d.s:.1f}"/>')
    for x, y, r in ((SCREW_X, SCREW_Y, 0.3), (STOP_X, SCREW_Y, 0.3), (SPRING_X, SCREW_Y, 0.1), (LOCK_X, BED_W + 0.2, 0.32)):
        d.add(f'<circle class="pull" cx="{d.x(x):.1f}" cy="{d.y(y):.1f}" r="{r * d.s:.1f}"/>')
    d.line(LOCK_X, -PLATE_T - 0.4, LOCK_X, BED_W + 0.2, "dim")
    d.add(f'<circle class="pull" cx="{d.x(PIVOT_X):.1f}" cy="{d.y(BED_W / 2):.1f}" r="{0.3 * d.s:.1f}"/>')
    d.text(d.x(LOCK_X), d.y(BED_W + 0.9), "lock bolt through a plain hole,", "n")
    d.text(d.x(LOCK_X), d.y(BED_W + 1.15), "head behind the plate, knob in front", "n")
    d.text(d.x(0.0), d.y(BED_W + 0.9), "nozzle over the bit", "n")
    d.text(d.x(LOW_PORT_X + 0.2), d.y(BED_W + 1.15), "low port", "n")
    d.text(d.x(0.25), d.y(BED_W + 1.6), f"top strip {frac(GUARD_X1 - GUARD_X0)} × {frac(BED_W + GUARD_T - BAFFLE_Y0)}, a notch for each outlet", "n")
    d.text(d.x(-8.0), d.y(BED_W + 1.9), "height screw, stop screw and spring: 1.1″ from the plate", "n", "start")
    d.dim_h(GUARD_X0, GUARD_X1, d.y(BED_W + 2.0), f"guard {frac(GUARD_X1 - GUARD_X0)}", d.y(BED_W + 0.25), below=True)
    d.dim_h(BAFFLE_X_IN[0], BAFFLE_X_IN[1], d.y(-0.7), "infeed baffle", d.y(0))
    save(d, "router-plan.svg", "Plan view of the hood and nozzles")

def draw_bed():
    d = Up(1100, 580, 90, 190, s=56)
    d.text(550, 26, "Bed blanks: make two, one with a 60° groove, one square", "h")
    d.rect(0, -BED_T, BED_L, 0, "wood")
    d.line(0, -GROOVE_D, BED_L, -GROOVE_D, "hid")
    xc = BED_L / 2
    for x in GUARD_SCREWS_X:
        d.circle(xc + x, -GROOVE_D + GUARD_SCREW_Z, 0.09, "steel")
    d.circle(xc + PIVOT_X, -BED_T / 2, 0.125, "steel")
    d.circle(xc + LOCK_X, LOCK_Z - GROOVE_D, LOCK_HOLE_D / 2, "steel")
    d.text(d.x(xc), d.y(0.25), "front face (outfeed at left, infeed at right)", "n")
    d.text(d.x(xc + LOCK_X) - 16, d.y(LOCK_Z - GROOVE_D) + 4, f"{frac(LOCK_HOLE_D)} hole for the lock bolt", "n", "end")
    d.dim_h(0, BED_L, d.y(0.9), frac(BED_L), d.y(0))
    d.dim_h(xc + PIVOT_X, BED_L, d.y(-2.0), f"{frac(PIVOT_END)} to ¼″ pivot hole", d.y(-BED_T), below=True)
    d.dim_h(xc + GUARD_SCREWS_X[0], xc, d.y(-2.0), frac(-GUARD_SCREWS_X[0]), d.y(-BED_T), below=True)
    d.dim_h(xc, xc + GUARD_SCREWS_X[2], d.y(-2.0), frac(GUARD_SCREWS_X[2]), d.y(-BED_T), below=True)
    e = Up(1100, 580, 0, 340, s=80)
    for i, square in enumerate((False, True)):
        e.ox = 320 + i * 420
        c = -0.75 + GROOVE_Y                      # the plate side is on the left
        if square:
            pts = [(-0.75, 0), (c - SQ_W / 2, 0), (c - SQ_W / 2, -GROOVE_D), (c + SQ_W / 2, -GROOVE_D), (c + SQ_W / 2, 0), (0.75, 0)]
        else:
            g = GROOVE_D * TAN30
            pts = [(-0.75, 0), (c - g, 0), (c, -GROOVE_D), (c + g, 0), (0.75, 0)]
        e.poly(pts + [(0.75, -BED_T), (-0.75, -BED_T)], "wood")
        e.dim_v(0, -GROOVE_D, e.x(1.0), f"{frac(GROOVE_D)}", pxo=e.x(0.75), left=False)
        e.text(e.x(-0.75), e.y(0.55), "plate side", "n", "start")
        e.dim_h(-0.75, -0.75 + GROOVE_Y, e.y(-2.4), f"{frac(GROOVE_Y)}", e.y(-BED_T), below=True)
        w = SQ_W if square else 2 * GROOVE_D * TAN30
        e.text(e.ox, e.y(0.25), f"square, {frac(SQ_W)} wide" if square else f"60°, {w:.3f}″ at the top", "t")
    d.p += e.p
    save(d, "router-bed.svg", "Bed blank dimensions")

def main():
    draw_passes()
    anchors = draw_front()
    draw_side()
    draw_end()
    draw_plan()
    draw_bed()
    print(f"bit notches the walls {NOTCH:.2f}″ long at the smallest setting")
    print(f"per turn of the screw {PER_TURN:.3f}″; screw travel {SCREW_TRAVEL:.2f}″ for settings {H_MIN}–{H_OPEN}″")
    print(f"tip speed {TIP_FPM:.0f} ft/min; chip {CHIP_MM:.3f} mm at {FEED_IPS}″/s")
    print(f"bit tip {BIT_STICKOUT:.2f}″ past the router base face; shank behind the base face {SHANK_PAST_BASE:.2f}″, so the collet nose may sit up to {MAX_RECESS:.2f}″ behind it for a {MIN_GRIP}″ grip")
    print(f"lock: bed travels {LOCK_TRAVEL:.2f}″ past the bolt, plate slot {LOCK_SLOT_L:.2f}″ × {LOCK_SLOT_W}″, arc sag {LOCK_ARC_SAG:.3f}″; slot spans plate-frame z {LOCK_SLOT_ZBOT:.2f}…{LOCK_SLOT_ZTOP:.2f} (bed frame at h={H_DRAW}); bolt centre z {lock_slot_zp(LOCK_MID_H):.2f} at h={LOCK_MID_H:.2f}")
    print(f"bed weighs about {BED_LB:.2f} lb; spring must exceed {SPRING_MIN_LB:.2f} lb, use about {SPRING_LB:g} lb")
    print(f"hold-down: arm {ARM_L:.2f}″ + tail {TAIL_L:.2f}″; {WHEEL_LB:g} lb at the wheel is {SPRING_AT_TAIL_LB:.1f} lb at the spring post; axle boss {WHEEL_BOSS_L:.3f}″, pivot spacer {PIVOT_SPACER:.2f}″")
    print(f"rest stop: one turn of a vertical #8-32 stop screw moves the wheel about {STOP_TURN_AT_WHEEL:.3f}″, so {ROUGH_TRIP / STOP_TURN_AT_WHEEL:.2f} turns per {ROUGH_TRIP}″ trip")
    for px_, nm in ((PIVOT_X_OUT, "outfeed"), (PIVOT_X_IN, "infeed")):
        x0, x1, z0, z1 = LIFT_SLOT[px_]
        print(f"lift-handle slot, {nm}: x {x0 - GUARD_X0:.2f}…{x1 - GUARD_X0:.2f}, z {z0 - GUARD_Z0:.2f}…{z1 - GUARD_Z0:.2f} from the guard's lower outfeed corner (box {x1 - x0:.2f} × {z1 - z0:.2f})")
    for nm, px, pz, sx, sz, stx, stz in anchors:
        print(f"guard holes ({nm}feed arm, from the guard's lower outfeed corner x {GUARD_X0}, z {GUARD_Z0}): pivot ({px - GUARD_X0:.2f}, {pz - GUARD_Z0:.2f}), spring anchor ({sx - GUARD_X0:.2f}, {sz - GUARD_Z0:.2f}), rest-stop screw at x {stx - GUARD_X0:.2f}, tip z {stz - GUARD_Z0:.2f} (at the drawn setting)")
    print("guard screws from the outfeed edge: " + ", ".join(f"{x - GUARD_X0:.2f}" for x in GUARD_SCREWS_X) + f" at z {GUARD_SCREW_Z - GUARD_Z0:.2f} from its bottom")
    print(f"wheel x at the tallest strip (infeed) {arm_pose(PIVOT_X_IN, RAW_MAX_TOP)[0][0]:.2f}; at a tip finish {arm_pose(PIVOT_X_IN, 0.11)[0][0]:.2f}; outfeed {arm_pose(PIVOT_X_OUT, 0.11)[0][0]:.2f}")
    for name, h, w, t in SIZES:
        raw, h1, one, rolled, final, _s0 = two_passes(h, w, t)
        lo, hi = SIZE_WINDOWS[name]
        d1, d2 = max(z for _, z in raw) - h1, max(z for _, z in rolled) - h
        print(f"{name}: h {h:g} face {side_of(h):.3f} sawn {w:g}x{t:g} (+{w - side_of(h):.3f}) raw top {max(z for _, z in raw):.3f} pass-1 stop {h1:.3f} (window {lo:.3f}-{hi:.3f} over ±{SKEW_DEG:g}° lean, re-seated); "
              f"pass 1 removes {d1:.3f} in {trips(d1)} trips, pass 2 removes {d2:.3f} in {trips(d2)} trips")
    drills = {"#49": 0.0730, "#33": 0.1130, "#26": 0.1470, "#23": 0.1540, "#9": 0.1960, "#4": 0.2090, "G": 0.2610, "I": 0.2720}
    for name, h, w, t in SIZES:                  # a round pin in a 60° groove has its top at 1.5 × its diameter
        for lab, target in (("pass 1", stop1(h, w, t)), ("pass 2", h)):
            k, dia = min(drills.items(), key=lambda kv: abs(1.5 * kv[1] - target))
            print(f"gauge {name} {lab}: stop {target:.3f}″ -> {k} drill ({dia:.4f}″) tops out at {1.5 * dia:.3f}″")
    name, h, w, t = SIZES[2]                       # butt, pass 1: the stops for each trip
    top = max(z for _, z in two_passes(h, w, t)[0]); h1 = stop1(h, w, t)
    cur, k = top, 0
    while cur > h1 + 1e-9:
        nxt = max(h1, cur - ROUGH_TRIP); k += 1
        print(f"butt pass 1 trip {k}: strip top {cur:.3f} -> {nxt:.3f}; infeed wheel rest {cur + REST_LIFT:.3f}, outfeed wheel rest {nxt + REST_LIFT:.3f}")
        cur = nxt

if __name__ == "__main__":
    main()
