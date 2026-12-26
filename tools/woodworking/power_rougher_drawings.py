#!/usr/bin/env python3
"""Drawings for the bamboo strip power rougher (designed, not built).

Usage: python3 tools/woodworking/power_rougher_drawings.py
Writes public/static/rod-tools/power-rougher/rougher-{section,strips,side,plan}.svg
and prints the numbers the page quotes. Inches. x runs with the feed (infeed
negative), y across the bed, z up from the bed surface under the cutters.
"""
import math
import os

from modern_craftsman_drawings import Drawing, frac

# ── cutters and spindle ──────────────────────────────────────────────────
CUT_D, CUT_W, CUT_BORE = 2.75, 0.5, 1.0        # (stated) Qualtech DWCA910-60 listing
CUT_ANGLE = 60.0                               # included, (stated)
TEETH = 20                                     # (est.) another maker's same size
MOTOR_RPM, SHEAVE_MOTOR, SHEAVE_SPINDLE = 3450, 4.0, 3.0
BEARING_RPM_LIMIT = 5900                       # (est.) search snippet, metric UCFL205
COLLAR_D = 1.625                               # spacers/collars beside the cutters

R = CUT_D / 2
VALLEY = (CUT_W / 2) / math.tan(math.radians(CUT_ANGLE / 2))  # flank radial depth, 0.433
R_V = R - VALLEY                               # radius where the two cutters meet
RPM = MOTOR_RPM * SHEAVE_MOTOR / SHEAVE_SPINDLE

# ── strip range ──────────────────────────────────────────────────────────
H_MIN, H_MAX = 0.08, 0.25                      # flat-to-apex height setting
H_CLEAR = 0.45                                 # bed dropped clear of the cutters
SIZES = [("tip", 0.11), ("mid", 0.17), ("butt", 0.23)]  # one bed insert each
IN_W_MAX = 0.40                                # widest sawn/split strip fed in


def face_w(h):
    """Width of an equilateral triangle of height h (the enamel face)."""
    return 2 * h * math.tan(math.radians(30))


# ── bed ──────────────────────────────────────────────────────────────────
BED_X0, BED_X1, BED_W, BED_T = -12.0, 12.0, 3.0, 1.5
PIVOT_X, PIVOT_Z = -11.0, -0.9
SCREW_X, SCREW_TPI, DIAL_MARKS = 10.5, 28, 18
INSERT_L, INSERT_T = 4.0, 0.5
GUIDE_X, GUIDE_L = -4.2, 30 / 25.4             # self-centering guide pocket

# ── feed rollers ─────────────────────────────────────────────────────────
ROLL_D, ROLL_X, ROLL_W = 1.0, 1.95, 0.4
ARM_X, ARM_Z = 3.1, 1.7
FEED_IPS = 1.0

# ── frame ────────────────────────────────────────────────────────────────
CHEEK_IN, CHEEK_T = 4.0, 0.75
CHEEK_X = 3.5                                  # half length along the feed
CHEEK_Z0, CHEEK_Z1 = -3.0, 3.9
BASE_T = 0.75
BASE_X0, BASE_X1, BASE_Y0, BASE_Y1 = -13.0, 13.0, -5.0, 8.0
FLANGE_L, FLANGE_W, FLANGE_T = 5.125, 2.75, 1.4  # length (stated) reseller; others (est.)
FLANGE_BOLTS = 3.898                           # (stated) reseller, 99 mm
SHAFT_L = 10.0
MOTOR_L, MOTOR_D = 9.0, 6.0                    # hinged under the base (est.)


def axis_z(h):
    return R_V + h


# ── checks ───────────────────────────────────────────────────────────────
assert abs(2 * math.degrees(math.atan((CUT_W / 2) / VALLEY)) - 60) < 1e-6, "valley must be 60 degrees"
for _h in (H_MIN, H_MAX):
    assert abs(face_w(_h) / _h - 2 / math.sqrt(3)) < 1e-9
    assert face_w(_h) < CUT_W, "finished face must sit between the cutter tips"
assert H_MAX < VALLEY, "cutter tips must reach the bed plane at every setting"
assert IN_W_MAX < CUT_W, "widest strip must stay inside the cutter pair"
assert VALLEY - H_MIN < INSERT_T - 0.1, "insert too thin for the cutter tips"
_p = VALLEY - H_MIN
SLOT_L = 2 * math.sqrt(R * R - (R - _p) ** 2)
assert SLOT_L < INSERT_L - 1.0, "insert too short for the slot"
assert COLLAR_D / 2 < axis_z(H_MIN) - 0.1, "spacer collars would rub the bed"
# rollers: clearance to the cutter is independent of the setting
_dist = math.hypot(ROLL_X, R_V - ROLL_D / 2)
ROLL_GAP = _dist - R - ROLL_D / 2
ROLL_TO_CUT = ROLL_X - math.sqrt(R * R - R_V * R_V)
assert ROLL_GAP >= 0.1, "roller too close to the cutter"
assert ROLL_TO_CUT <= 1.0, "hold-down more than 1 in from the cut"
assert ROLL_X + ROLL_D / 2 < CHEEK_X
assert GUIDE_X + GUIDE_L / 2 < -INSERT_L / 2 - 0.25, "guide pocket runs into the insert"
assert GUIDE_X - GUIDE_L / 2 > PIVOT_X + 1
assert (CHEEK_IN - BED_W) / 2 >= 0.25
assert RPM < 0.85 * BEARING_RPM_LIMIT, "too fast for the flange bearings"
RATIO = -PIVOT_X / (SCREW_X - PIVOT_X)
PER_REV = RATIO / SCREW_TPI
PER_MARK = PER_REV / DIAL_MARKS
SCREW_TRAVEL = (H_CLEAR - H_MIN) / RATIO
TILT = math.degrees(math.atan((H_CLEAR - H_MIN) / -PIVOT_X))
assert TILT < 2.5 and R * (1 / math.cos(math.radians(TILT)) - 1) < 0.001, "bed tilt distorts the setting"
assert abs(PER_MARK - 0.001) < 0.0001
SHAFT_NEED = CHEEK_IN + 2 * CHEEK_T + 2 * FLANGE_T + 1.6
assert SHAFT_NEED <= SHAFT_L

TIP_FPM = math.pi * CUT_D * RPM / 12
CHIP_MM = FEED_IPS * 60 / (RPM * TEETH) * 25.4
_area = IN_W_MAX * 0.30 - face_w(H_MAX) * H_MAX / 2          # in², worst case
_watts = _area * FEED_IPS * 16.39 * 50                       # 50 J/cm³ (est.)
CUT_N = _watts / (TIP_FPM * 0.00508)
ROLL_LBF, MU_ROLL, MU_BED = 5.0, 0.6, 0.2                    # (est.)
TRACTION_N = 2 * ROLL_LBF * (MU_ROLL - MU_BED) * 4.448
assert TRACTION_N > 2 * CUT_N, "rollers may not hold the strip against the cut"
ROLL_RPM = FEED_IPS * 60 / (math.pi * ROLL_D)

# ── drawing ──────────────────────────────────────────────────────────────
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "rod-tools", "power-rougher")

EXTRA = """
<style>
  .beyond{fill:#f8f3ea;stroke:#9a8a7a;stroke-width:1}
  .steel{fill:#c9ced6;stroke:#2f3742;stroke-width:1.2;stroke-linejoin:round}
  .hub{fill:#aab1bc;stroke:#2f3742;stroke-width:1.2}
  .strip{fill:#e9d48a;stroke:#6d5410;stroke-width:1.3;stroke-linejoin:round}
  .raw{fill:none;stroke:#b3541e;stroke-width:1.1;stroke-dasharray:4 3}
  .acetal{fill:#f4f1e6;stroke:#4a4433;stroke-width:1.2}
  .rubber{fill:#59616b;stroke:#20242a;stroke-width:1.2}
  .printed{fill:#bfe0cc;stroke:#1f5c3c;stroke-width:1.2}
  .axis{stroke:#888;stroke-width:.8;stroke-dasharray:9 3 2 3;fill:none}
</style>
"""


class Up(Drawing):
    """Elevation: z up."""

    def y(self, v):
        return self.oy - v * self.s

    def rect(self, x1, y1, x2, y2, cls):
        ya, yb = sorted((self.y(y1), self.y(y2)))
        xa, xb = sorted((self.x(x1), self.x(x2)))
        self.add(f'<rect class="{cls}" x="{xa:.2f}" y="{ya:.2f}" width="{xb-xa:.2f}" height="{yb-ya:.2f}"/>')

    def circle(self, cx, cz, r, cls):
        self.add(f'<circle class="{cls}" cx="{self.x(cx):.1f}" cy="{self.y(cz):.1f}" r="{r*self.s:.1f}"/>')


def cutter_pair(d, h, z_top):
    """The two cutter rims as cut through the spindle axis, below z_top."""
    za = axis_z(h)
    for sgn in (-1, 1):
        d.poly([(0, za - R_V), (sgn * CUT_W / 2, za - R), (sgn * CUT_W, za - R_V),
                (sgn * CUT_W, z_top), (0, z_top)], "steel")


def insert_outline(d, h, half, depth):
    """Zero-clearance insert with the two slots the cutters plunge."""
    a = face_w(h) / 2
    tip_z = h - VALLEY
    zero_out = CUT_W - a                        # outer flank crosses z = 0
    d.poly([(-half, 0), (-zero_out, 0), (-CUT_W / 2, tip_z), (-a, 0), (a, 0), (CUT_W / 2, tip_z),
            (zero_out, 0), (half, 0), (half, -depth), (-half, -depth)], "acetal")


def draw_section():
    h = 0.23
    za = axis_z(h)
    d = Up(1120, 850, 560, 575, s=170)
    d.text(560, 26, "Section across the bed, through the spindle axis", "h")
    d.text(560, 46, f"set for h = {h:.2f}″ (butt). The two cutter rims form the 60° valley; the strip lies enamel-down.", "n")
    half_in, outer = CHEEK_IN / 2, CHEEK_IN / 2 + CHEEK_T
    for sgn in (-1, 1):
        d.rect(sgn * half_in, -1.15, sgn * outer, 2.35, "wood")
        d.rect(sgn * outer, za - 0.95, sgn * (outer + 0.5), za + 0.95, "hub")
    # arbor, then collars/spacers beside the cutters
    d.rect(-3.25, za - CUT_BORE / 2, 3.25, za + CUT_BORE / 2, "hub")
    for sgn in (-1, 1):
        d.rect(sgn * CUT_W, za - COLLAR_D / 2, sgn * half_in, za + COLLAR_D / 2, "steel")
    d.line(-3.3, za, 3.3, za, "axis")
    d.rect(-BED_W / 2, -INSERT_T - 0.05, BED_W / 2, -1.0, "face")
    insert_outline(d, h, BED_W / 2, INSERT_T)
    # cutters: rim below the axis
    cutter_pair(d, h, za)
    a = face_w(h) / 2
    d.poly([(-a, 0), (0, h), (a, 0)], "strip")
    d.dim_h(-half_in, half_in, d.y(2.55), f"{frac(CHEEK_IN)} between cheeks", pyo=d.y(2.35))
    d.dim_h(-BED_W / 2, BED_W / 2, d.y(-1.3), f"{frac(BED_W)} bed", pyo=d.y(-1.0), below=True)
    d.dim_h(-CUT_W, CUT_W, d.y(za + 1.0), f"two {frac(CUT_W)} cutters", pyo=d.y(za + COLLAR_D / 2 - 0.3))
    d.leader(d.x(0.04), d.y(h * 0.55), d.x(1.35), d.y(-0.33), "strip, apex up", "start")
    d.leader(d.x(-0.3), d.y(h - VALLEY + 0.1), d.x(-1.35), d.y(-0.33), "tips run in slots in the insert", "end")
    d.leader(d.x(0.38), d.y(za - 0.95), d.x(1.45), d.y(za + 0.9 + 0.55), f"Ø{CUT_D}″ 60° double-angle cutter", "start")
    d.leader(d.x(-1.2), d.y(za + COLLAR_D / 2), d.x(-1.5), d.y(za + 1.45), f"Ø{COLLAR_D}″ spacer", "end")
    d.leader(d.x(-2.9), d.y(za + 0.95), d.x(-2.9), d.y(za + 1.45), "flange bearing", "middle")
    d.text(560, 835, f"Axis height over the bed = {R_V:.3f}″ + h. Cheeks and bed cut short here; see the side view.", "n")
    d.save(os.path.join(OUT, "rougher-section.svg"), "Power rougher cross section", EXTRA)


def draw_strips():
    d_w, s = 1140, 620
    top = 100
    panels = []
    d = Up(d_w, 610, 0, 300, s=s)
    d.text(d_w / 2, 26, "The cut at each insert size", "h")
    d.text(d_w / 2, 46, "dashed: incoming strip (0.30″ × 0.28″, assumed). Everything outside the yellow triangle is chips.", "n")
    for i, (name, h) in enumerate(SIZES):
        d.ox = 200 + i * 370
        a = face_w(h) / 2
        d.p.append(f'<clipPath id="c{i}"><rect x="{d.ox-175}" y="{top}" width="350" height="430"/></clipPath><g clip-path="url(#c{i})">')
        insert_outline(d, h, 0.6, 0.45)
        cutter_pair(d, h, 0.42)
        d.poly([(-a, 0), (0, h), (a, 0)], "strip")
        d.rect(-0.15, 0, 0.15, 0.28, "raw")
        d.add("</g>")
        d.text(d.ox, 82, f"{name}: h = {h:.2f}″", "h")
        d.dim_h(-a, a, d.y(-0.40), f"face {face_w(h):.3f}″", pyo=d.y(0), below=True)
        d.dim_v(0, h, d.x(-0.24), f"{h:.2f}″", pxo=d.x(0))
    d.text(d_w / 2, 595, "The insert carries the whole finished face right up to the cutting edges. Each size needs its own insert, plunged at its own setting.", "n")
    d.save(os.path.join(OUT, "rougher-strips.svg"), "Power rougher cut at three strip sizes", EXTRA)


def draw_side():
    h = 0.17
    za = axis_z(h)
    s = 44
    d = Up(1160, 560, 580, 270, s=s)
    d.text(580, 26, "Side view, near cheek removed", "h")
    d.text(580, 46, "strip feeds left to right; cutter teeth at the bottom run right to left (against the feed)", "n")
    d.rect(BASE_X0, CHEEK_Z0 - BASE_T, BASE_X1, CHEEK_Z0, "wood")
    d.rect(-CHEEK_X, CHEEK_Z0, CHEEK_X, CHEEK_Z1, "beyond")
    d.rect(BED_X0, -BED_T, BED_X1, 0, "face")
    d.rect(-INSERT_L / 2, -INSERT_T, INSERT_L / 2, 0, "acetal")
    d.rect(GUIDE_X - GUIDE_L / 2, -0.375, GUIDE_X + GUIDE_L / 2, 0, "printed")
    d.rect(GUIDE_X - 0.3, 0, GUIDE_X + 0.3, 0.22, "printed")
    # pivot and its post
    d.rect(PIVOT_X - 0.4, CHEEK_Z0, PIVOT_X + 0.4, PIVOT_Z, "leg")
    d.circle(PIVOT_X, PIVOT_Z, 0.19, "steel")
    # adjusting screw and pull-down spring
    d.rect(SCREW_X - 0.125, CHEEK_Z0, SCREW_X + 0.125, 0.45, "steel")
    d.rect(SCREW_X - 0.9, 0.45, SCREW_X + 0.9, 0.8, "printed")
    d.line(8.9, -BED_T, 8.9, CHEEK_Z0, "dim")
    d.add(f'<polyline fill="none" stroke="#2f3742" stroke-width="1.2" points="' + " ".join(
        f"{d.x(8.9 + (0.18 if i % 2 else -0.18)):.1f},{d.y(-BED_T - i * 0.15):.1f}" for i in range(11)) + '"/>')
    # cutter (behind it, the valley radius) and spindle
    d.circle(0, za, R, "steel")
    d.circle(0, za, R_V, "hid")
    d.circle(0, za, CUT_BORE / 2, "hub")
    for sgn in (-1, 1):
        x, z = sgn * ROLL_X, h + ROLL_D / 2
        d.add(f'<line stroke="#4a3320" stroke-width="7" x1="{d.x(x):.1f}" y1="{d.y(z):.1f}" x2="{d.x(sgn*ARM_X):.1f}" y2="{d.y(ARM_Z):.1f}"/>')
        d.circle(x, z, ROLL_D / 2, "rubber")
        d.circle(x, z, 0.125, "steel")
        d.circle(sgn * ARM_X, ARM_Z, 0.125, "steel")
    d.rect(BED_X0 - 1.0, 0, BED_X1 + 1.0, h, "strip")
    d.dim_h(-ROLL_X, ROLL_X, d.y(CHEEK_Z1 + 0.35), f"rollers {2*ROLL_X:.1f}″ apart", pyo=d.y(h + ROLL_D))
    d.dim_h(BED_X0, BED_X1, d.y(CHEEK_Z0 - BASE_T - 0.45), f"{frac(BED_X1-BED_X0)} bed", pyo=d.y(-BED_T), below=True)
    d.dim_h(PIVOT_X, 0, d.y(-2.0), f"{-PIVOT_X:.0f}″ pivot to cutter", pyo=d.y(PIVOT_Z))
    d.dim_h(0, SCREW_X, d.y(-2.0), f"{SCREW_X}″ cutter to screw", pyo=d.y(-BED_T))
    d.leader(d.x(GUIDE_X), d.y(0.22), d.x(GUIDE_X - 2.2), d.y(2.3), "self-centering guide", "end")
    d.leader(d.x(-ROLL_X), d.y(h + ROLL_D), d.x(-5.0), d.y(3.3), "infeed roller (driven)", "end")
    d.leader(d.x(ROLL_X), d.y(h + ROLL_D), d.x(5.0), d.y(3.3), "outfeed roller (driven), 60° groove", "start")
    d.leader(d.x(0.6), d.y(za + 1.2), d.x(4.6), d.y(2.4), "cutter pair", "start")
    d.leader(d.x(1.5), d.y(-0.3), d.x(3.8), d.y(-0.95), f"{frac(INSERT_L)} zero-clearance insert", "start")
    d.leader(d.x(SCREW_X), d.y(0.8), d.x(SCREW_X - 1.4), d.y(2.0), "height screw and dial", "end")
    d.leader(d.x(PIVOT_X), d.y(PIVOT_Z), d.x(PIVOT_X + 0.6), d.y(1.2), "bed pivot", "start")
    d.save(os.path.join(OUT, "rougher-side.svg"), "Power rougher side view", EXTRA)


class Down(Drawing):
    """Plan: y grows up the page (away from the operator)."""

    def y(self, v):
        return self.oy - v * self.s

    rect = Up.rect
    circle = Up.circle


def draw_plan():
    s = 34
    d = Down(1020, 650, 510, 370, s=s)
    d.text(510, 26, "Plan view (guards, hood and roller arms left off)", "h")
    d.rect(BASE_X0, BASE_Y0, BASE_X1, BASE_Y1, "wood")
    d.rect(BED_X0, -BED_W / 2, BED_X1, BED_W / 2, "face")
    d.rect(-INSERT_L / 2, -BED_W / 2, INSERT_L / 2, BED_W / 2, "acetal")
    d.rect(GUIDE_X - GUIDE_L / 2, -BED_W / 2 + 0.3, GUIDE_X + GUIDE_L / 2, BED_W / 2 - 0.3, "printed")
    d.rect(BED_X0 - 0.8, -0.1, BED_X1 + 0.8, 0.1, "strip")
    half_in, outer = CHEEK_IN / 2, CHEEK_IN / 2 + CHEEK_T
    for sgn in (-1, 1):
        d.rect(-CHEEK_X, sgn * half_in, CHEEK_X, sgn * outer, "leg")
        d.rect(-FLANGE_W / 2, sgn * outer, FLANGE_W / 2, sgn * (outer + 0.5), "hub")
    y0 = -outer - 0.7
    d.rect(-0.5, y0, 0.5, y0 + SHAFT_L, "hub")
    for sgn in (-1, 1):
        d.rect(-COLLAR_D / 2, sgn * CUT_W, COLLAR_D / 2, sgn * half_in, "steel")
        d.rect(-R, 0, R, sgn * CUT_W, "steel")
    py = y0 + SHAFT_L - 0.9
    d.rect(-SHEAVE_SPINDLE / 2, py, SHEAVE_SPINDLE / 2, py + 0.7, "rubber")
    d.rect(-MOTOR_D / 2, py + 0.9 - MOTOR_L, MOTOR_D / 2, py - 0.2, "hid")
    d.text(d.x(5.8), d.y(py + 1.4), "¾ hp 3450 rpm motor hinged under the base (dashed),", "n")
    d.text(d.x(5.8), d.y(py + 0.8), f"{SHEAVE_MOTOR:.0f}″ sheave, belt down through a slot", "n")
    d.leader(d.x(-1.5), d.y(py + 0.35), d.x(-5.0), d.y(py + 0.35), f"{SHEAVE_SPINDLE:.0f}″ spindle sheave", "end")
    d.leader(d.x(0.5), d.y(y0 + 0.3), d.x(5), d.y(y0 - 0.6), f"1″ arbor, {frac(SHAFT_L)} long", "start")
    d.leader(d.x(-6), d.y(0), d.x(-7.5), d.y(-3.2), "strip", "end")
    d.circle(SCREW_X, BED_W / 2 + 0.7, 0.9, "printed")
    d.leader(d.x(SCREW_X), d.y(BED_W / 2 + 1.6), d.x(SCREW_X), d.y(BED_W / 2 + 3), "dial on a side ear", "middle")
    d.dim_h(BASE_X0, BASE_X1, d.y(BASE_Y0 - 1.0), f"{frac(BASE_X1-BASE_X0)} base", pyo=d.y(BASE_Y0), below=True)
    d.dim_v(BASE_Y0, BASE_Y1, d.x(BASE_X0 - 0.9), f"{frac(BASE_Y1-BASE_Y0)}", pxo=d.x(BASE_X0))
    d.save(os.path.join(OUT, "rougher-plan.svg"), "Power rougher plan view", EXTRA)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    draw_section()
    draw_strips()
    draw_side()
    draw_plan()
    print(f"valley depth {VALLEY:.3f}  meeting radius {R_V:.3f}  spindle {RPM:.0f} rpm  tip speed {TIP_FPM:.0f} ft/min")
    for name, h in SIZES + [("min", H_MIN), ("max", H_MAX)]:
        print(f"  {name:<5} h={h:.3f}  face={face_w(h):.3f}  hex flat-to-flat={2*h:.3f}  axis over bed={axis_z(h):.3f}  tips below bed={VALLEY-h:.3f}")
    print(f"slot length in insert {SLOT_L:.2f}  roller gap {ROLL_GAP:.3f}  roller-to-cut {ROLL_TO_CUT:.2f}")
    print(f"screw: {PER_REV:.4f}/rev at cutter, {PER_MARK:.5f}/mark, travel {SCREW_TRAVEL:.2f}, bed tilt max {TILT:.2f} deg")
    print(f"feed {FEED_IPS}\"/s: roller {ROLL_RPM:.0f} rpm, chip {CHIP_MM:.3f} mm/tooth, cut force {CUT_N:.1f} N vs traction {TRACTION_N:.0f} N")
    print(f"5 ft strip: {60/FEED_IPS:.0f} s; arbor length needed {SHAFT_NEED:.1f} of {SHAFT_L}")
