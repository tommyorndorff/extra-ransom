#!/usr/bin/env python3
"""True-scale SVGs for the Ryobi drill-press fence table plan.

Usage: python3 tools/woodworking/drill_press_fence_drawings.py
Writes public/static/woodworking/drill-press-fence-{plan,side,front}.svg
Geometry in inches. Plan: x across the table (right = operator's right), y toward the
operator (spindle at 0, rear negative). Side/front: z up from the auxiliary table's top.
d = distance from the fence face to the spindle centre line (the edge distance of a hole).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing


def frac(v):
    """13 3/8″ style: whole number, a space, an ASCII fraction (sixteenths)."""
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if rem == 0:
        return f"{whole}″"
    from fractions import Fraction
    f = Fraction(rem, 16)
    return (f"{whole} " if whole else "") + f"{f.numerator}/{f.denominator}″"


# ---- the aux table ---------------------------------------------------------
TABLE_W = 20.0                       # (chosen)
FRONT, REAR = 7.5, 5.5               # spindle to front / rear edge (chosen)
TABLE_D = FRONT + REAR               # 13
TABLE_T = 0.75                       # Baltic birch
NOTCH_W, NOTCH_D = 6.0, 2.0          # rear-centre notch round the column collar (chosen)
HOLE = 1.25                          # bit-clearance hole at the spindle
# ---- Ryobi cast table ------------------------------------------------------
CAST_W, CAST_D = 7.625, 6.5          # (maker) 7-5/8 x 6-1/2; centred on the spindle (est.)
CAST_T = 0.5                         # (est.)
SLOT_X, SLOT_L, SLOT_W = 2.1, 4.5, 5 / 16     # the two cast slots, photo (est.)
COLUMN = 5.0                         # swing 10 -> column surface 5 from the spindle (maker, derived)
# ---- T-track ---------------------------------------------------------------
TRK_X = 7.0                          # table tracks at +-7
TRK_Y0, TRK_Y1 = -(REAR - 0.5), FRONT - 0.5     # 12 long, 1/2 short of each edge
TRK_W, TRK_D = 0.75, 0.375           # standard universal track (est.)
# ---- fence -----------------------------------------------------------------
FENCE_L, FENCE_T, FENCE_H = 20.0, 1.5, 3.0      # two 3/4 layers
FOOT_W, FOOT_L, FOOT_T = 2.5, 1.5, 0.75         # foot: across, behind the fence, thick
FACE_TRK_Z = 1.0                     # centre of the face track above the table
FACE_TRK_L = 18.0
STOP_H, STOP_L, STOP_T = 2.0, 2.0, 0.75         # stop block
TAPE_Z = (2.25, 2.75)                # optional tape on the fence face above the stop
D_MAX = REAR - (FENCE_T + FOOT_L)    # 2.5: foot must not run off the rear edge
D_EX = 1.5                           # example fence setting
E_EX = 1.5                           # example: hole 1-1/2 from the work's end
W_EX, L_EX = 4.0, 8.0                # example workpiece (depth across the fence, length)
BIT = 0.25
BACKER = 0.25
WORK_T = 0.75

EXTRA = """<style>
  .dpc{fill:#e9e9e9;stroke:#777;stroke-width:1.2}
  .dpk{fill:#bdbdbd;stroke:#555;stroke-width:1}
  .dpb{fill:#8a8a8a;stroke:#333;stroke-width:1}
  .dpw{fill:#fff;stroke:#333;stroke-width:1.2}
  .dpt{fill:#fff7c9;stroke:#8a7a20;stroke-width:1}
</style>
"""


def checks():
    assert abs(D_MAX - 2.5) < 1e-9
    assert D_EX <= D_MAX
    assert REAR - NOTCH_D > COLUMN - 2.0, "notch must stay clear of the column collar"
    assert NOTCH_W / 2 < TRK_X - TRK_W / 2 - 1.5, "notch clear of the table track"
    assert SLOT_X + 0.5 < TRK_X - 1.0, "mount bolts clear of the track"
    assert TRK_X + FOOT_W / 2 < TABLE_W / 2, "foot stays on the table"
    assert FACE_TRK_Z - TRK_W / 2 > 0.4 and FACE_TRK_Z + TRK_W / 2 < STOP_H
    assert STOP_H < TAPE_Z[0], "stop block must sit below the tape"
    assert TRK_D < FENCE_T / 2, "face groove stays in the front layer"
    assert TRK_D < TABLE_T / 2 + 1e-9, "table groove leaves at least half the ply"
    assert E_EX - STOP_T >= 0 and CAST_W < TABLE_W


def circ(d, cx, cy, r, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(cx):.1f}" cy="{d.y(cy):.1f}" r="{r * d.s:.1f}"/>')


def plan(path):
    K = 30
    d = Drawing(1080, 650, 490, 275, s=K)
    d.text(20, 24, "Plan view, operator at the bottom — 1 in = 30 px", "h", "start")
    # aux table with the rear notch
    d.poly([(-TABLE_W / 2, -REAR), (-NOTCH_W / 2, -REAR), (-NOTCH_W / 2, -REAR + NOTCH_D),
            (NOTCH_W / 2, -REAR + NOTCH_D), (NOTCH_W / 2, -REAR), (TABLE_W / 2, -REAR),
            (TABLE_W / 2, FRONT), (-TABLE_W / 2, FRONT)], "face")
    # cast table and its slots, dashed (under the aux table)
    d.rect(-CAST_W / 2, -CAST_D / 2, CAST_W / 2, CAST_D / 2, "hid")
    for sx in (-SLOT_X, SLOT_X):
        d.add(f'<rect class="hid" x="{d.x(sx - SLOT_W / 2):.1f}" y="{d.y(-SLOT_L / 2):.1f}" '
              f'width="{SLOT_W * K:.1f}" height="{SLOT_L * K:.1f}" rx="{SLOT_W / 2 * K:.1f}"/>')
    # table T-tracks
    for sx in (-TRK_X, TRK_X):
        d.rect(sx - TRK_W / 2, TRK_Y0, sx + TRK_W / 2, TRK_Y1, "dpk")
        d.line(sx, TRK_Y0 + 0.2, sx, TRK_Y1 - 0.2, "hid")
    # mounting bolts (counterbored from the top), bit hole
    for sx in (-SLOT_X, SLOT_X):
        circ(d, sx, 0, 0.375, "hid")
        circ(d, sx, 0, 0.14, "dpw")
    circ(d, 0, 0, HOLE / 2, "dpw")
    d.line(-0.5, 0, 0.5, 0, "ext"); d.line(0, -0.5, 0, 0.5, "ext")
    # fence, feet, T-bolt knobs
    fy0, fy1 = -D_EX - FENCE_T, -D_EX
    d.rect(-FENCE_L / 2, fy0, FENCE_L / 2, fy1, "wood")
    d.line(-FENCE_L / 2, fy0 + 0.75, FENCE_L / 2, fy0 + 0.75, "hid")      # layer joint
    for sx in (-TRK_X, TRK_X):
        d.rect(sx - FOOT_W / 2, fy0 - FOOT_L, sx + FOOT_W / 2, fy0, "leg")
        circ(d, sx, fy0 - FOOT_L / 2, 0.45, "dpb")
    # example work and stop block
    wy0 = -D_EX
    d.rect(-E_EX, wy0, -E_EX + L_EX, wy0 + W_EX, "hid")
    d.rect(-E_EX - STOP_L, wy0, -E_EX, wy0 + STOP_T, "dpt")
    circ(d, 0, 0, BIT / 2 + 0.03, "pull")
    # labels: right column for right-hand features, left column for left-hand ones
    xl = d.x(TABLE_W / 2) + 14
    xr = d.x(-TABLE_W / 2) - 14
    d.leader(d.x(TRK_X + FOOT_W / 2), d.y(fy0 - FOOT_L / 2), xl, d.y(-4.3), "foot + T-bolt knob")
    d.leader(d.x(FENCE_L / 2), d.y(fy0 + 0.6), xl, d.y(-2.6), "fence, 2 layers")
    d.leader(d.x(TRK_X + 0.375), d.y(2.5), xl, d.y(2.0), "T-track in the table")
    d.leader(d.x(5.5), d.y(wy0 + W_EX - 0.3), xl, d.y(4.4), "workpiece (example)")
    d.leader(d.x(-NOTCH_W / 2), d.y(-REAR + 1.0), xr, d.y(-4.5), "column notch", "end")
    d.leader(d.x(-E_EX - STOP_L), d.y(wy0 + 0.4), xr, d.y(-1.1), "stop block", "end")
    d.leader(d.x(-SLOT_X - 0.4), d.y(0), xr, d.y(0.4), "mount bolt in cast slot", "end")
    d.text(d.x(0), d.y(3.9), f"{frac(HOLE)} bit hole at the spindle", "n")
    d.text(d.x(-CAST_W / 2 + 0.1), d.y(3.0), "cast table, dashed", "n", "start")
    # dims
    d.dim_h(-TABLE_W / 2, TABLE_W / 2, d.y(FRONT) + 30, f"{frac(TABLE_W)} wide", pyo=d.y(FRONT))
    px = d.x(-TABLE_W / 2) - 150
    d.dim_v(-REAR, 0, px, f"{frac(REAR)} rear", pxo=d.x(-TABLE_W / 2))
    d.dim_v(0, FRONT, px, f"{frac(FRONT)} front", pxo=d.x(-TABLE_W / 2))
    d.dim_v(-D_EX, 0, d.x(8.8), f"d = {frac(D_EX)}", pxo=d.x(8.8) - 30)
    d.add(f'<line class="ext" x1="{d.x(7):.1f}" y1="{d.y(0):.1f}" x2="{d.x(9.1):.1f}" y2="{d.y(0):.1f}"/>')
    d.add(f'<line class="ext" x1="{d.x(7):.1f}" y1="{d.y(-D_EX):.1f}" x2="{d.x(9.1):.1f}" y2="{d.y(-D_EX):.1f}"/>')
    d.dim_h(-NOTCH_W / 2, NOTCH_W / 2, d.y(-REAR) - 14, f"{frac(NOTCH_W)} × {frac(NOTCH_D)} notch", pyo=d.y(-REAR))
    d.dim_h(0, TRK_X, d.y(FRONT) - 22, f"{frac(TRK_X)}", pyo=d.y(FRONT) - 8)
    d.dim_h(0, SLOT_X, d.y(FRONT) - 22, "", pyo=d.y(0) + 60)
    d.text(d.x(SLOT_X / 2), d.y(FRONT) - 28, f"{SLOT_X:g}", "n")
    yb = d.y(FRONT) + 62
    d.text(20, yb, f"d (fence face to the bit's centre line) runs 0 to {frac(D_MAX)} (the limit is the feet reaching the rear edge). "
           f"Example: d = {frac(D_EX)}, hole {frac(E_EX)} from the end.", "n", "start")
    d.text(20, yb + 16, "Cast table: 7 5/8 × 6 1/2 (maker); slot positions are read off a photo (est.). Dashed = hidden under the "
           "jig table. Tracks are 12 long, the fence track is 18.", "n", "start")
    d.save(path, "Drill press fence table, plan view", EXTRA)


def side(path):
    K = 40
    d = Drawing(1000, 540, 340, 60, s=K)
    zt = 5.4                                        # y-inch of the aux table's top surface
    Z = lambda h: zt - h
    d.text(20, 24, "Section through the spindle, looking from the right (operator at right) — 1 in = 40 px", "h", "start")
    # column (left = rear)
    d.rect(-COLUMN - 2.4, Z(5.2), -COLUMN, Z(-3.2), "dpc")
    d.text(d.x(-COLUMN - 1.2), d.y(Z(2.0)), "column", "n")
    # cast table, aux table (x = 0 section: the notch removes the rear 2")
    d.rect(-CAST_D / 2, Z(-TABLE_T), CAST_D / 2, Z(-TABLE_T - CAST_T), "dpc")
    d.rect(-REAR + NOTCH_D, Z(0), FRONT, Z(-TABLE_T), "face")
    d.rect(-HOLE / 2, Z(0), HOLE / 2, Z(-TABLE_T), "bg")
    d.rect(-HOLE / 2, Z(-TABLE_T), HOLE / 2, Z(-TABLE_T - CAST_T), "bg")
    # fence at section x = 0: the front layer carries the groove
    fy0, fy1 = -D_EX - FENCE_T, -D_EX
    d.rect(fy0, Z(FENCE_H), fy1, Z(0), "wood")
    d.line(fy0 + 0.75, Z(FENCE_H), fy0 + 0.75, Z(0), "hid")
    z0, z1 = FACE_TRK_Z - TRK_W / 2, FACE_TRK_Z + TRK_W / 2
    d.rect(fy1 - TRK_D, Z(z1), fy1, Z(z0), "dpk")
    # hidden foot and T-bolt behind the section plane
    d.rect(fy0 - FOOT_L, Z(FOOT_T), fy0, Z(0), "hid")
    d.line(fy0 - FOOT_L / 2, Z(FOOT_T + 0.55), fy0 - FOOT_L / 2, Z(-TRK_D), "hid")
    # backer, work, bit, chuck
    d.rect(-D_EX, Z(BACKER), -D_EX + W_EX, Z(0), "spacer")
    d.rect(-D_EX, Z(BACKER + WORK_T), -D_EX + W_EX, Z(BACKER), "shelf")
    d.rect(-BIT / 2, Z(3.2), BIT / 2, Z(-0.45), "dpb")
    d.rect(-0.6, Z(5.0), 0.6, Z(3.2), "dpc")
    d.text(d.x(0.8), d.y(Z(4.1)) + 4, "chuck, bit", "n", "start")
    # labels, right column in order of height
    xl = d.x(FRONT) + 14
    d.leader(d.x(-D_EX + W_EX), d.y(Z(BACKER + WORK_T / 2)), xl, d.y(Z(2.4)), f"workpiece on a {frac(BACKER)} backer")
    d.leader(d.x(fy1 - TRK_D / 2), d.y(Z(FACE_TRK_Z)), xl, d.y(Z(3.4)), "T-track let into the fence face")
    d.leader(d.x(fy0 + 0.375), d.y(Z(FENCE_H)), xl, d.y(Z(4.4)), "fence, 2 layers (dashed = glue line)")
    d.leader(d.x(FRONT - 0.5), d.y(Z(-TABLE_T / 2)), xl, d.y(Z(-0.4)), f"{frac(TABLE_T)} Baltic birch table")
    d.leader(d.x(CAST_D / 2 - 0.3), d.y(Z(-TABLE_T - CAST_T / 2)), xl, d.y(Z(-1.4)), f"cast table (about {frac(CAST_T)}, est.)")
    d.leader(d.x(fy0 - FOOT_L / 2), d.y(Z(0.4)), d.x(-4.0), d.y(Z(-2.6)), "foot + T-bolt (behind the section, hidden)", "start")
    d.text(d.x(-REAR + NOTCH_D - 0.15), d.y(Z(-TABLE_T / 2)) + 4, "notch edge", "n", "end")
    # dims
    py = d.y(Z(FENCE_H)) - 26
    d.dim_h(-D_EX, 0, py, f"d = {frac(D_EX)}", pyo=d.y(Z(FENCE_H)) - 4)
    d.add(f'<line class="ext" x1="{d.x(0):.1f}" y1="{py:.1f}" x2="{d.x(0):.1f}" y2="{d.y(Z(3.2)):.1f}"/>')
    d.dim_h(fy0, fy1, d.y(Z(-3.1)), f"fence {frac(FENCE_T)} thick", pyo=d.y(Z(-TABLE_T - CAST_T)))
    d.dim_v(Z(FENCE_H), Z(0), d.x(fy0) - 30, f"{frac(FENCE_H)}", pxo=d.x(fy0))
    d.text(20, d.y(Z(-3.1)) + 60, "Section is at the bit's centre line, so the notch has removed the table's rear 2 here. The foot sits beside it at "
           "x = ±7.", "n", "start")
    d.save(path, "Drill press fence table, side section", EXTRA)


def front(path):
    K = 34
    d = Drawing(840, 420, 420, 0, s=K)
    zt = 5.2
    Z = lambda h: zt - h
    d.text(20, 24, "Fence face, from the operator — 1 in = 34 px", "h", "start")
    d.rect(-TABLE_W / 2, Z(0), TABLE_W / 2, Z(-TABLE_T), "face")
    d.rect(-FENCE_L / 2, Z(FENCE_H), FENCE_L / 2, Z(0), "wood")
    # face track
    z0, z1 = FACE_TRK_Z - TRK_W / 2, FACE_TRK_Z + TRK_W / 2
    d.rect(-FACE_TRK_L / 2, Z(z1), FACE_TRK_L / 2, Z(z0), "dpk")
    d.line(-FACE_TRK_L / 2 + 0.2, Z(FACE_TRK_Z), FACE_TRK_L / 2 - 0.2, Z(FACE_TRK_Z), "hid")
    # stop block (example) with its knob
    sx0, sx1 = -E_EX - STOP_L, -E_EX
    d.rect(sx0, Z(STOP_H), sx1, Z(0), "dpt")
    circ_x, circ_y = d.x((sx0 + sx1) / 2), d.y(Z(FACE_TRK_Z))
    d.add(f'<circle class="dpb" cx="{circ_x:.1f}" cy="{circ_y:.1f}" r="{0.45 * K:.1f}"/>')
    # tape
    d.rect(-9.5, Z(TAPE_Z[1]), 9.5, Z(TAPE_Z[0]), "dpt")
    for i in range(-18, 19):
        xx = i / 2
        h = 0.3 if i % 2 == 0 else 0.15
        d.line(xx, Z(TAPE_Z[1]), xx, Z(TAPE_Z[1] - h), "n")
        if i % 2 == 0 and i % 4 == 0:
            d.text(d.x(xx), d.y(Z(TAPE_Z[0])) - 3, f"{abs(i) // 2}", "n")
    # bit centre line, hidden feet, work
    d.add(f'<line class="dim" x1="{d.x(0):.1f}" y1="{d.y(Z(3.7)):.1f}" x2="{d.x(0):.1f}" y2="{d.y(Z(-1.3)):.1f}" stroke-dasharray="6 3"/>')
    d.text(d.x(0) + 6, d.y(Z(3.55)), "bit centre line = tape 0", "n", "start")
    for sx in (-TRK_X, TRK_X):
        d.rect(sx - FOOT_W / 2, Z(FOOT_T), sx + FOOT_W / 2, Z(0), "hid")
    d.rect(-E_EX, Z(WORK_T), -E_EX + L_EX, Z(0), "hid")
    # labels
    d.leader(d.x(-TRK_X), d.y(Z(0.4)), d.x(-TRK_X), d.y(Z(-0.75)) + 56, "foot behind (hidden)")
    d.leader(d.x(sx0 + 0.3), d.y(Z(STOP_H)) , d.x(-9.5), d.y(Z(3.7)), "stop block + knob", "start")
    d.leader(d.x(7), d.y(Z(FACE_TRK_Z)), d.x(7) + 30, d.y(Z(3.7)), f"{frac(FACE_TRK_L)} track, centred {frac(FACE_TRK_Z)} up", "start")
    d.leader(d.x(6.5), d.y(Z(TAPE_Z[1] - 0.25)), d.x(9.7), d.y(Z(4.4)), "tape, optional", "start")
    d.leader(d.x(3), d.y(Z(WORK_T / 2)), d.x(3), d.y(Z(-0.75)) + 56, "workpiece (dashed)")
    # dims
    d.dim_h(-FENCE_L / 2, FENCE_L / 2, d.y(Z(-0.75)) + 26, f"{frac(FENCE_L)} long", pyo=d.y(Z(-0.75)), below=True)
    d.dim_v(Z(FENCE_H), Z(0), d.x(FENCE_L / 2) + 40, f"{frac(FENCE_H)}", pxo=d.x(FENCE_L / 2))
    yb = d.y(Z(-0.75)) + 90
    d.text(20, yb, f"Stop block {frac(STOP_L)} wide × {frac(STOP_H)} tall × {frac(STOP_T)} (bolt through the {frac(STOP_T)}), "
           f"example set to put the hole {frac(E_EX)} from the end of the work.", "n", "start")
    d.text(20, yb + 16, "The tape sits above the stop so its edge can be read; stick it on after the fence is sanded and finished.", "n", "start")
    d.save(path, "Drill press fence, face view", EXTRA)


if __name__ == "__main__":
    checks()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    plan(os.path.join(out, "drill-press-fence-plan.svg"))
    side(os.path.join(out, "drill-press-fence-side.svg"))
    front(os.path.join(out, "drill-press-fence-front.svg"))
    print("wrote 3 SVGs to", os.path.normpath(out))
    print(f"table {TABLE_W} x {TABLE_D}; d range 0..{D_MAX}")
