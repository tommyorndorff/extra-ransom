#!/usr/bin/env python3
"""Drawings and numbers for the 24:1 splice jig for hex rod sections (block plane in a V-groove).

Usage: python3 tools/woodworking/splice_jig_drawings.py
Writes public/static/woodworking/splice-jig-{side,top,end}.svg and prints the numbers the page uses.
Standard library plus the Drawing helper from modern_craftsman_drawings.py.

Axes (inches): x runs along the jig from the back end (x = 0) to the nose (x = L); y runs across it; z is height
above the V's apex. The V-groove has a constant apex line (z = 0) the full length; the jaw tops fall at 1:24
along the ramp, so the groove gets shallower toward the nose.

How it works: a hex section lies flat-down in the 60-degree V, resting on its two lower slanted flats, so its
bottom flat is 0.5 x F2F above the apex and its top flat is 1.5 x F2F above it. A block plane rides both jaw
tops and cuts the section down to the ramp. Where the ramp is 1.5 x F2F high the bevel starts (the shoulder);
where it is 0.5 x F2F + FEATHER high the section ends, with a blunt tip of FEATHER. The section's end is set
at that point by a scribed scale on the jaw tops, one line per F2F. Bevel length = 24 x (F2F - FEATHER).

Prototype -> this design (the prototype's geometry does not close: see the page's checks): the prototype
had split jaws clamping the side flats, a 0.433 deep groove (seats about 0.289 F2F with a level ramp) and a
fixed end-stop pin; this has one block, a groove 1.5 x the largest F2F deep, a 12 in ramp and a scribed
stop scale (the stop's position depends on F2F), and a hold-down bridge with a thumb screw. All of that is
(chosen); the 24:1 ratio, the 0.025-0.035 in blunt tip, the 60 degree V and the block-plane method are the
prototype's.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- constants (inches) ----------------------------------------------------------------------
SLOPE = 24                      # 24:1 (prototype)
FEATHER = 0.030                 # blunt tip left at the end of the bevel (prototype: 0.025-0.035)
L_TAIL, L_RAMP, L_NOSE = 5.0, 12.0, 1.0      # flat tail behind the ramp, the ramp, flat nose lip (chosen)
L = L_TAIL + L_RAMP + L_NOSE    # 18
WIDTH = 3.5                     # block width (prototype: 3-4)
BELOW = 0.90                    # wood under the V apex (chosen)
F_MAX = 0.40                    # largest section the groove seats flush (chosen)
R_TOP = 1.5 * F_MAX             # jaw-top height above the apex at the tail = depth of the V there
DROP = L_RAMP / SLOPE           # 0.500
R_NOSE = R_TOP - DROP           # 0.100, jaw-top height at the nose
F_MIN = (R_NOSE - FEATHER) / 0.5   # smallest section the ramp reaches the blunt tip on
TAN30 = math.tan(math.radians(30))   # a 60 degree V has 30 degree walls from vertical
SOLE_W, SOLE_L = 2.5, 6.0       # block plane sole (low-angle 60-1/2 size, schematic)
BR_X0, BR_L, BR_T = 1.5, 1.0, 0.75   # hold-down bridge: x start, length along the jig, thickness
BLOCK_H_TAIL = BELOW + R_TOP    # 1.50

# splices the rods need (swelled F2F at the splice centre; see the rod pages)
RODS = [("Rod 004 upper", 0.155), ("Rod 004 lower", 0.265), ("Rod 005 upper", 0.233), ("Rod 005 lower", 0.375),
        ("Rod 006 upper", 0.206), ("Rod 006 lower", 0.320),
        ("Rod 005 form table, end of lower", 0.388)]


# ---- geometry ----------------------------------------------------------------------------------
def rz(x):
    """Jaw-top height above the V apex at x."""
    if x <= L_TAIL:
        return R_TOP
    if x >= L_TAIL + L_RAMP:
        return R_NOSE
    return R_TOP - (x - L_TAIL) / SLOPE


def groove_w(r):
    """Width of the 60 degree V at height r above its apex."""
    return 2 * r * TAN30


def u_end(F):
    """Distance along the ramp from its start to the section's end (where the bevel ends in the blunt tip)."""
    return SLOPE * (R_TOP - 0.5 * F - FEATHER)


def u_sh(F):
    """Distance along the ramp from its start to the shoulder (where the bevel begins)."""
    return SLOPE * (R_TOP - 1.5 * F)


def bevel_len(F):
    return SLOPE * (F - FEATHER)


def hexagon(F, cz):
    """Flat-down hex, F2F = F, centre (0, cz): list of (y, z) corners."""
    R = F / math.sqrt(3)
    return [(R * math.cos(math.radians(a)), cz + R * math.sin(math.radians(a))) for a in range(0, 360, 60)]


def checks():
    assert abs(DROP - 0.5) < 1e-9 and abs(R_TOP - 0.6) < 1e-9 and abs(R_NOSE - 0.1) < 1e-9
    assert F_MAX >= 0.388, "must seat the spey's 0.388 form-table end"
    assert F_MIN <= 0.155 + 1e-9, "must reach the tightline's smallest splice"
    for F in (F_MIN, 0.155, 0.265, 0.233, 0.375, 0.206, 0.320, 0.388, F_MAX):
        assert 0 <= u_sh(F) + 1e-9 and u_end(F) <= L_RAMP + 1e-9, F
        assert abs(u_end(F) - u_sh(F) - bevel_len(F)) < 1e-9
    # the bottom flat of a flat-down hex sits where the V is exactly one side wide; walls touch the section
    # for the feather's thickness at the end
    F = 0.375
    side = F / math.sqrt(3)
    assert abs(groove_w(0.5 * F) - side) < 1e-9
    assert abs(groove_w(0.5 * F + FEATHER) / 2 - (side / 2 + FEATHER / math.tan(math.radians(60)))) < 1e-9
    # plane sole bears on both jaws at the tail and the nose lip
    for r in (R_TOP, R_NOSE):
        assert (SOLE_W - groove_w(r)) / 2 >= 0.75
    assert BR_X0 + BR_L < L_TAIL            # the plane never reaches the bridge
    assert abs(BLOCK_H_TAIL - 1.5) < 1e-9


def numbers():
    print(f"block {L:g} x {WIDTH:g} x {BLOCK_H_TAIL:g} in at the tail, {BELOW + R_NOSE:.3f} at the nose; "
          f"V apex {BELOW:g} above the base")
    print(f"V: 60 deg, {R_TOP:.3f} deep x {groove_w(R_TOP):.3f} wide at the tail; {R_NOSE:.3f} deep x "
          f"{groove_w(R_NOSE):.3f} wide at the nose")
    print(f"ramp {L_RAMP:g} in at 1:{SLOPE} = {DROP:.3f} drop, {math.degrees(math.atan(1 / SLOPE)):.3f} deg; "
          f"seats F2F {F_MIN:.2f} to {F_MAX:.2f} in with a {FEATHER:.3f} in blunt tip")
    print(f"stop line from the ramp start u(F) = {SLOPE} x ({R_TOP:g} - F/2 - {FEATHER:g}); bevel = {SLOPE} x (F - {FEATHER:g})")
    print("   F2F   shoulder u_sh  stop u   bevel   (24 x F2F)")
    for F in (0.15, 0.20, 0.25, 0.30, 0.35, 0.40):
        print(f"  {F:.2f}   {u_sh(F):6.2f}      {u_end(F):6.2f}   {bevel_len(F):5.2f}   {SLOPE * F:5.2f}")
    print("the splices:")
    for name, F in RODS:
        print(f"  {name:34s} F2F {F:.3f}  stop u {u_end(F):6.2f}  from the back end {L_TAIL + u_end(F):6.2f}  "
              f"bevel {bevel_len(F):5.2f}  (24 x F2F = {SLOPE * F:5.2f}, {SLOPE * FEATHER:.2f} longer)")
    print(f"walls touch the section for {FEATHER:g} in at the feather end, whatever its F2F")


# ---- drawing helpers ---------------------------------------------------------------------------
EXTRA = """
<style>
  .cutw{fill:url(#hatch);stroke:#4a3320;stroke-width:1.3}
  .jaw{fill:#f3dfbf;stroke:#4a3320;stroke-width:1.2}
  .stock{fill:#e9c9a0;stroke:#4a3320;stroke-width:1.3}
  .wedge{fill:#f5e3c8;stroke:#8a6a4a;stroke-width:1;stroke-dasharray:4 3}
  .plane{fill:#9fb0c4;fill-opacity:.55;stroke:#3a4a5e;stroke-width:1.2}
  .brg{fill:#cfc3b4;stroke:#6b5b4b;stroke-width:1.2}
  .scr{fill:#8a8f96;stroke:#3a4a5e;stroke-width:1}
  .pad{fill:#d9b06a;stroke:#6b5b4b;stroke-width:1}
  .grv{fill:#d9cdbd;stroke:#4a3320;stroke-width:1.2}
  .tick{stroke:#c0392b;stroke-width:1.1}
  .red{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#c0392b}
  .ax{stroke:#7a6a5a;stroke-width:.9;stroke-dasharray:10 3 2 3;fill:none}
</style>
<defs>
  <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="#4a3320" stroke-width="0.9"/>
  </pattern>
</defs>
"""


class View:
    """Maps (x, z) or (x, y) inches to pixels on a Drawing; z is up, y is down the page."""

    def __init__(self, d, ox, oy, sc, up=True):
        self.d, self.ox, self.oy, self.sc, self.up = d, ox, oy, sc, up

    def X(self, x):
        return self.ox + x * self.sc

    def Z(self, z):
        return self.oy - z * self.sc if self.up else self.oy + z * self.sc

    def poly(self, pts, cls):
        self.d.add(f'<polygon class="{cls}" points="' + " ".join(f"{self.X(a):.1f},{self.Z(b):.1f}" for a, b in pts) + '"/>')

    def line(self, x1, z1, x2, z2, cls="hid"):
        self.d.add(f'<line class="{cls}" x1="{self.X(x1):.1f}" y1="{self.Z(z1):.1f}" x2="{self.X(x2):.1f}" y2="{self.Z(z2):.1f}"/>')

    def text(self, x, z, s, cls="n", anchor="middle", dx=0, dy=0):
        self.d.add(f'<text class="{cls}" x="{self.X(x) + dx:.1f}" y="{self.Z(z) + dy:.1f}" text-anchor="{anchor}">{s}</text>')

    def hdim(self, x1, x2, ypx, label, ext_to=None):
        a, b = self.X(x1), self.X(x2)
        if ext_to is not None:
            for xx in (a, b):
                self.d.add(f'<line class="ext" x1="{xx:.1f}" y1="{ypx:.1f}" x2="{xx:.1f}" y2="{ext_to:.1f}"/>')
        self.d.add(f'<line class="dim" x1="{a:.1f}" y1="{ypx:.1f}" x2="{b:.1f}" y2="{ypx:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        self.d.text((a + b) / 2, ypx - 5, label, "t")

    def vdim(self, z1, z2, xpx, label, ext_from=None, left=False):
        a, b = self.Z(z1), self.Z(z2)
        if ext_from is not None:
            for yy in (a, b):
                self.d.add(f'<line class="ext" x1="{xpx:.1f}" y1="{yy:.1f}" x2="{ext_from:.1f}" y2="{yy:.1f}"/>')
        self.d.add(f'<line class="dim" x1="{xpx:.1f}" y1="{a:.1f}" x2="{xpx:.1f}" y2="{b:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        self.d.text(xpx + (-6 if left else 12), (a + b) / 2 + 4, label, "t", "end" if left else "start")


def T(d, x, y, s, cls="n", anchor="start"):
    d.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>')


# ---- side view -----------------------------------------------------------------------------------
def side_panel(d, oy, F, plane_x0, title, sub):
    sc = 40.0
    v = View(d, 100, oy, sc)
    xe, xs = L_TAIL + u_end(F), L_TAIL + u_sh(F)
    T(d, 30, oy - 128, title, "h")
    T(d, 30, oy - 110, sub, "n")
    # block: cut at the V axis (material only below the apex) and the jaws beyond
    v.poly([(0, -BELOW), (L, -BELOW), (L, 0), (0, 0)], "cutw")
    v.poly([(0, 0), (0, R_TOP), (L_TAIL, R_TOP), (L_TAIL + L_RAMP, R_NOSE), (L, R_NOSE), (L, 0)], "jaw")
    v.line(0, 0, L, 0, "ax")
    # section: planed, and the wedge the plane removes
    x0 = -1.5
    v.poly([(xs, 1.5 * F), (xe, 0.5 * F + FEATHER), (xe, 1.5 * F)], "wedge")
    v.poly([(x0, 0.5 * F), (xe, 0.5 * F), (xe, 0.5 * F + FEATHER), (xs, 1.5 * F), (x0, 1.5 * F)], "stock")
    for dz in (0.5 * F + 0.06, 1.5 * F - 0.06):
        v.line(x0 - 0.1, dz + 0.04, x0 + 0.1, dz - 0.04, "dim")
    v.text(x0 - 0.2, R_TOP + 0.3, "to the outboard support", "n", "start")
    # bridge and thumb screw (over the tail, behind the plane's travel)
    bx = BR_X0 + BR_L / 2
    v.poly([(BR_X0, R_TOP), (BR_X0 + BR_L, R_TOP), (BR_X0 + BR_L, R_TOP + BR_T), (BR_X0, R_TOP + BR_T)], "brg")
    v.poly([(bx - 0.12, 1.5 * F + 0.1), (bx + 0.12, 1.5 * F + 0.1), (bx + 0.12, R_TOP + BR_T + 0.05), (bx - 0.12, R_TOP + BR_T + 0.05)], "scr")
    v.poly([(bx - 0.35, R_TOP + BR_T + 0.05), (bx + 0.35, R_TOP + BR_T + 0.05), (bx + 0.35, R_TOP + BR_T + 0.3), (bx - 0.35, R_TOP + BR_T + 0.3)], "scr")
    v.poly([(bx - 0.3, 1.5 * F), (bx + 0.3, 1.5 * F), (bx + 0.3, 1.5 * F + 0.1), (bx - 0.3, 1.5 * F + 0.1)], "pad")
    v.text(0.2, R_TOP + BR_T + 0.9, "hold-down bridge, ¼-20 thumb screw, cork pad", "n", "start")
    # plane, sole on the ramp
    xa, xb = plane_x0, plane_x0 + SOLE_L
    th = math.atan(1 / SLOPE)
    n = (math.sin(th), math.cos(th))
    p1, p2 = (xa, rz(xa)), (xb, rz(xb))
    h = 1.0
    v.poly([p1, p2, (p2[0] + h * n[0], p2[1] + h * n[1]), (p1[0] + h * n[0], p1[1] + h * n[1])], "plane")
    v.text((xa + xb) / 2 + 0.3, rz((xa + xb) / 2) + 0.55, "block plane, sole on both jaw tops", "n", dy=4)
    d.add(f'<line class="dim" x1="{v.X(xa + 2.8):.1f}" y1="{v.Z(rz(xa + 2.8) + 1.25):.1f}" x2="{v.X(xa + 4.8):.1f}" '
          f'y2="{v.Z(rz(xa + 4.8) + 1.25):.1f}" marker-end="url(#a)"/>')
    v.text(xa + 5.2, rz(xa + 5) + 1.25, "stroke", "n", "start", dy=4)
    # the stop line and shoulder
    v.line(xe, -BELOW - 0.05, xe, 1.5 * F + 0.55, "tick")
    T(d, v.X(xe) + 4, v.Z(1.5 * F + 0.55) - 3, f"stop line, u = {u_end(F):.2f}″", "red")
    v.line(xs, 1.5 * F + 0.02, xs, 1.5 * F + 0.42, "tick")
    T(d, v.X(xs) - 4, v.Z(1.5 * F + 0.42) - 3, "shoulder", "red", "end")
    # level callouts
    T(d, v.X(2.9), v.Z(R_TOP) - 6, f"jaw top {R_TOP:.3f}″", "n")
    T(d, v.X(L) + 8, v.Z(R_NOSE) - 8, f"jaw top {R_NOSE:.3f}″", "n")
    T(d, v.X(L) + 8, v.Z(0) + 14, "V apex (z = 0)", "n")
    # dimensions under the block
    yb = v.Z(-BELOW) + 26
    v.hdim(0, L_TAIL, yb, f"tail {L_TAIL:g}″", v.Z(-BELOW) + 4)
    v.hdim(L_TAIL, L_TAIL + L_RAMP, yb, f"ramp {L_RAMP:g}″ at 1:{SLOPE}, drops {DROP:.3f}″", v.Z(-BELOW) + 4)
    v.hdim(L_TAIL + L_RAMP, L, yb, f"{L_NOSE:g}″", v.Z(-BELOW) + 4)
    v.hdim(0, L, yb + 24, f"{L:g}″ overall", v.Z(-BELOW) + 4)
    v.vdim(-BELOW, 0, v.X(L) + 110, f"{BELOW:.2f}″ below the apex", v.X(L) + 4)


def side(path):
    W_, H_ = 1090, 700
    d = Drawing(W_, H_, 0, 0)
    T(d, 30, 26, "Splice jig, side: section along the V's axis, the plane stroke runs toward the nose (right), vertical scale 1:1", "h")
    T(d, 30, 44, "40 px = 1 in. The cut is at the V's apex line, so the groove is empty above it; the jaws beyond are shown pale. Hatched = block, cut.", "n")
    F_a, F_b = 0.375, 0.155
    side_panel(d, 235, F_a, L_TAIL + 1.5, f"A. F2F {F_a:.3f}″ (Rod 005 lower splice, swelled)",
               f"bevel {bevel_len(F_a):.2f}″ long: shoulder {u_sh(F_a):.2f}″ and stop line {u_end(F_a):.2f}″ from the ramp start; "
               f"blunt tip {FEATHER:.3f}″")
    side_panel(d, 545, F_b, L_TAIL + 0.8, f"B. F2F {F_b:.3f}″ (Rod 004 upper splice, swelled)",
               f"bevel {bevel_len(F_b):.2f}″ long: shoulder {u_sh(F_b):.2f}″ and stop line {u_end(F_b):.2f}″ from the ramp start; "
               "it sits low, the screw reaches down to it")
    d.save(path, "Splice jig, side section along the V-groove axis, for two section sizes", extra=EXTRA)


# ---- top view -------------------------------------------------------------------------------------
def top(path):
    W_, H_ = 940, 400
    d = Drawing(W_, H_, 0, 0)
    sc = 40.0
    v = View(d, 100, 140, sc, up=False)
    T(d, 30, 26, "Splice jig, top: looking down, the plane stroke runs toward the nose (right)", "h")
    T(d, 30, 44, "40 px = 1 in. The groove narrows because the jaw tops fall toward the nose; the V's apex line stays at one height.", "n")
    # block and groove
    v.poly([(0, 0), (L, 0), (L, WIDTH), (0, WIDTH)], "jaw")
    gt, gn = groove_w(R_TOP), groove_w(R_NOSE)
    cy = WIDTH / 2
    v.poly([(0, cy - gt / 2), (L_TAIL, cy - gt / 2), (L_TAIL + L_RAMP, cy - gn / 2), (L, cy - gn / 2),
            (L, cy + gn / 2), (L_TAIL + L_RAMP, cy + gn / 2), (L_TAIL, cy + gt / 2), (0, cy + gt / 2)], "grv")
    v.line(0, cy, L + 1.0, cy, "ax")
    for x in (L_TAIL, L_TAIL + L_RAMP):
        v.line(x, -0.2, x, WIDTH + 0.2, "hid")
    T(d, v.X(L_TAIL), v.Z(WIDTH) + 36, "ramp starts", "n")
    T(d, v.X(L_TAIL + L_RAMP), v.Z(WIDTH) + 36, "ramp ends", "n")
    # hold-down bridge
    v.poly([(BR_X0, 0), (BR_X0 + BR_L, 0), (BR_X0 + BR_L, WIDTH), (BR_X0, WIDTH)], "brg")
    d.add(f'<circle class="scr" cx="{v.X(BR_X0 + BR_L / 2):.1f}" cy="{v.Z(cy):.1f}" r="{0.35 * sc:.1f}"/>')
    for yy in (0.5, WIDTH - 0.5):
        d.add(f'<circle class="scr" cx="{v.X(BR_X0 + BR_L / 2):.1f}" cy="{v.Z(yy):.1f}" r="{0.14 * sc:.1f}"/>')
    T(d, v.X(BR_X0 + BR_L / 2), v.Z(0) - 8, "hold-down bridge: thumb screw + two knobs into ¼-20 inserts", "n", "start")
    # plane sole outline, mid-stroke
    px0 = L_TAIL + 3.0
    v.poly([(px0, cy - SOLE_W / 2), (px0 + SOLE_L, cy - SOLE_W / 2), (px0 + SOLE_L, cy + SOLE_W / 2), (px0, cy + SOLE_W / 2)], "hid")
    T(d, v.X(px0 + SOLE_L / 2), v.Z(cy - SOLE_W / 2) + 14, f"plane sole {SOLE_W:g} × {SOLE_L:g}″ (schematic)", "n")
    d.add(f'<line class="dim" x1="{v.X(px0 + 1.0):.1f}" y1="{v.Z(cy) + 22:.1f}" x2="{v.X(px0 + 4.5):.1f}" y2="{v.Z(cy) + 22:.1f}" marker-end="url(#a)"/>')
    # stop scale on both jaws
    for F in (0.15, 0.20, 0.25, 0.30, 0.35, 0.40):
        x = L_TAIL + u_end(F)
        v.line(x, 0, x, 0.45, "tick")
        v.line(x, WIDTH - 0.45, x, WIDTH, "tick")
        T(d, v.X(x), v.Z(0) - 7, f"{F:.2f}", "red", "middle")
    T(d, v.X(L_TAIL + u_end(0.40)) - 34, v.Z(0) - 22, "stop scale: line the section's end up with the line for its F2F (in)", "red", "end")
    # dimensions
    yb = v.Z(WIDTH) + 62
    v.hdim(0, L_TAIL, yb, f"{L_TAIL:g}″", v.Z(WIDTH) + 4)
    v.hdim(L_TAIL, L_TAIL + L_RAMP, yb, f"{L_RAMP:g}″", v.Z(WIDTH) + 4)
    v.hdim(L_TAIL + L_RAMP, L, yb, f"{L_NOSE:g}″", v.Z(WIDTH) + 4)
    v.hdim(0, L, yb + 24, f"{L:g}″", v.Z(WIDTH) + 4)
    xr = v.X(L) + 70
    d.add(f'<line class="dim" x1="{xr:.1f}" y1="{v.Z(0):.1f}" x2="{xr:.1f}" y2="{v.Z(WIDTH):.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    T(d, xr + 8, v.Z(cy) + 4, f"{WIDTH:g}″", "t")
    T(d, v.X(0) - 8, v.Z(cy - gt / 2) - 4, f"V {groove_w(R_TOP):.3f}″ wide", "n", "end")
    T(d, v.X(L) + 6, v.Z(cy) - 14, f"{groove_w(R_NOSE):.3f}″", "n")
    d.save(path, "Splice jig, top view", extra=EXTRA)


# ---- end views --------------------------------------------------------------------------------------
def block_section(v, r, half=WIDTH / 2, below=BELOW):
    """Block cross-section, jaw tops at height r above the apex, V notch to the apex."""
    g = groove_w(r) / 2
    v.poly([(-half, -below), (half, -below), (half, r), (g, r), (0, 0), (-g, r), (-half, r)], "jaw")


def end(path):
    W_, H_ = 1260, 470
    d = Drawing(W_, H_, 0, 0)
    sc = 90.0
    T(d, 30, 26, "Splice jig, end views: how a hex section sits in the V", "h")
    T(d, 30, 44, "Panels A and B at 90 px = 1 in; C is panel B's V at 450 px = 1 in. Dark tan = the section, pale = the block.", "n")
    # A: tail
    a = View(d, 190, 270, sc)
    T(d, 30, 74, "A. Section at the tail: the largest section", "t")
    T(d, 30, 90, f"(F2F {F_MAX:.2f}″) lies flush with the jaw tops", "t")
    block_section(a, R_TOP)
    hx = hexagon(F_MAX, F_MAX)
    a.poly(hx, "stock")
    hs = hexagon(F_MIN, F_MIN)
    a.poly(hs, "hid")
    T(d, 30, 106, f"Dashed: a {F_MIN:.2f}″ section would rest lower in the V", "n")
    a.hdim(-WIDTH / 2, WIDTH / 2, a.Z(-BELOW) + 24, f"{WIDTH:g}″", a.Z(-BELOW) + 4)
    a.vdim(0, R_TOP, a.X(WIDTH / 2) + 30, f"{R_TOP:.3f}″", a.X(WIDTH / 2) + 4)
    T(d, a.X(0), a.Z(R_TOP) - 36, f"V {groove_w(R_TOP):.3f}″ wide, 60°", "n", "middle")
    # B: at the feather end of the large section
    F = 0.375
    r_end = 0.5 * F + FEATHER
    b = View(d, 600, 270, sc)
    T(d, 440, 74, "B. Section at the feather end:", "t")
    T(d, 440, 90, f"F2F {F:.3f}″ planed down to the blunt tip", "t")
    block_section(b, r_end, below=BELOW)
    side_ = F / math.sqrt(3)
    hw = side_ / 2 + FEATHER / math.tan(math.radians(60))
    b.poly([(-side_ / 2, 0.5 * F), (side_ / 2, 0.5 * F), (hw, r_end), (-hw, r_end)], "stock")
    b.hdim(-WIDTH / 2, WIDTH / 2, b.Z(-BELOW) + 24, f"{WIDTH:g}″", b.Z(-BELOW) + 4)
    b.vdim(-BELOW, r_end, b.X(WIDTH / 2) + 30, f"{BELOW + r_end:.2f}″", b.X(WIDTH / 2) + 4)
    T(d, b.X(0), b.Z(r_end) - 28, "the V is only", "n", "middle")
    T(d, b.X(0), b.Z(r_end) - 15, f"{r_end:.3f}″ deep here", "n", "middle")
    # C: detail of B's V
    sc2 = 450.0
    c = View(d, 1040, 330, sc2)
    T(d, 860, 74, "C. Panel B's V, 5× larger", "t")
    wh = 0.42
    c.poly([(-wh, -0.04), (wh, -0.04), (wh, r_end), (groove_w(r_end) / 2, r_end), (0, 0), (-groove_w(r_end) / 2, r_end), (-wh, r_end)], "jaw")
    c.poly([(-side_ / 2, 0.5 * F), (side_ / 2, 0.5 * F), (hw, r_end), (-hw, r_end)], "stock")
    c.line(-wh, 0.5 * F, wh, 0.5 * F, "ext")
    c.vdim(0.5 * F, r_end, c.X(wh) - 40, f"{FEATHER:.3f}″", c.X(hw) + 4, left=True)
    T(d, c.X(0), c.Z(-0.04) + 22, "White triangle: the V's empty space under the", "n", "middle")
    T(d, c.X(0), c.Z(-0.04) + 36, f"section's bottom flat ({0.5 * F:.4f}″ of V below it)", "n", "middle")
    T(d, c.X(hw) + 6, c.Z(r_end) - 18, "the walls touch the", "n", "start")
    T(d, c.X(hw) + 6, c.Z(r_end) - 5, f"section for {FEATHER:.3f}″ only", "n", "start")
    d.add(f'<line class="ext" x1="{c.X(hw):.1f}" y1="{c.Z(0.5 * F + FEATHER / 2):.1f}" x2="{c.X(hw) + 4:.1f}" y2="{c.Z(r_end) - 24:.1f}"/>')
    T(d, 30, 440, "At the feather end the V holds the section by the walls over its last 0.030″ whatever its size, so the tape and the hold-down bridge do the real holding.", "n")
    d.save(path, "Splice jig, end views of the V-groove with a hex rod section", extra=EXTRA)


def main():
    checks()
    numbers()
    os.makedirs(OUT, exist_ok=True)
    side(os.path.join(OUT, "splice-jig-side.svg"))
    top(os.path.join(OUT, "splice-jig-top.svg"))
    end(os.path.join(OUT, "splice-jig-end.svg"))
    print("wrote splice-jig-{side,top,end}.svg")


if __name__ == "__main__":
    main()
