#!/usr/bin/env python3
"""
Parametric STL generator for the brass-rod bending jig of the Palo Santo, Tea Light and
Incense Stand (src/content/docs/docs/woodworking/household/palo-santo-incense-stand.md).
All dimensions in mm; parts export in print orientation as incense_jig_*.stl with
previews in previews/.

The cradle is one 1/8" brass rod: a 180-degree loop at its middle (the upturned end), two
90-degree bends where the loop meets the rails, and two 90-degree bends where the rails
meet the legs. Every bend wraps a 1/4" steel dowel pin, so every bend has a 1/8" inside
radius, and both rails are bent together, so the cradle comes out square and symmetrical:

  body    -- a grooved deck that keeps the two rods 3/8" apart on centre, with:
             * a VERTICAL pin hole (1/4" x 1" dowel pin): the rod is wrapped round it for the
               loop, and the loop hooks over it as the stop for the loop-to-rail bends;
             * two cheeks that carry the HORIZONTAL nose pin (1/4" x 1-1/2" dowel pin) the rods
               slide under; lifting the rods bends them round its front;
             * a back edge that is the stop for the rail-to-leg bends (the finished upturn
               hangs down and butts against it), chamfered so the bend's inside curve fits;
             * a bar between the cheeks that stops the rods OVERBEND degrees past square,
               so they spring back to about 90.
  sleeve  -- slips over both rods as a handle so they bend together and stay parallel.

The steel pins take the bending load; the print only locates them.

The design numbers mirror tools/woodworking/incense_stand_drawings.py; main() imports that
script (when the repo layout is present) and checks the stop distances agree.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_incense_jig_stls.py

Print in PETG (or PLA+), 0.2 mm layers, 5 perimeters, 40% infill, no supports. Print the
body deck-down and the sleeve standing on end. Check the pins first: a 1/4" dowel pin
should press into the holes with thumb pressure; adjust PIN_FIT if it doesn't.
"""
import math
import os
import sys
from manifold3d import Manifold, CrossSection

from generate_woodworking_stls import box, to_trimesh, render_preview, HERE, IN

# -- design numbers (inches; must match tools/woodworking/incense_stand_drawings.py) -----
ROD_D_IN = 0.125              # 1/8" C260 brass rod
PIN_D_IN = 0.25               # 1/4" steel dowel pins: the bend formers
U_IN = 1.25                   # loop top above the rails, centreline to centreline
RAIL_IN = 5.75                # leg centreline to upturn centreline

# -- jig (mm) ------------------------------------------------------------------------
ROD_D = ROD_D_IN * IN
PIN_D = PIN_D_IN * IN
RC = (PIN_D + ROD_D) / 2      # bend centreline radius = rod spacing / 2
SPACING = 2 * RC              # 9.525: rods 3/8" apart on centre (the loop sets it)
PIN_FIT = 0.20                # added to pin holes (press fit; printers vary)
GROOVE_W = ROD_D + 0.35       # rod slides freely
GROOVE_DEPTH = 1.9            # rod sits this deep; its top is ~1.3 mm proud of the deck
PIN_CLEAR = 0.25              # nose pin's underside above the rod's top
DECK_T = 16.0
DECK_HALF_W = 0.75 * IN       # deck 1-1/2" wide = the nose pin's length, so the pin ends flush
CHEEK_T = 7.0
CHEEK_FRONT, CHEEK_BACK = 10.0, 12.0
FRONT = 3.0                   # deck runs this far in front of the nose pin's centre
OVERBEND = 3.0                # degrees past square at the stop bar (half-hard rod; each layer of tape on the bar's face takes ~0.4 deg off)
BAR_Z0, BAR_Z1 = 12.0, 22.0   # stop bar band, above the nose pin's centre
BAR_T = 6.0
BACK_CHAMFER = ROD_D_IN * IN + 0.6   # >= the bend's inside radius (1/8"), so its curve fits
SCREW_D, CSK_D = 4.5, 9.0     # #8 flat-head screws to fix it to a scrap board
SCREWS = [(-50.0, 13.0), (-50.0, -13.0), (-115.0, 13.0), (-115.0, -13.0)]
VPIN_LEDGE_D = 4.0            # vertical pin hole narrows to this in the bottom 2 mm (a ledge, push-out hole)
SLEEVE_L, SLEEVE_W, SLEEVE_H = 50.0, 20.0, 14.0
SLEEVE_BORE = ROD_D + 0.45
SEG = 64

# derived stop positions, measured from the nose pin's centre (x forward = toward the free end)
X_VPIN = -(U_IN * IN - 2 * RC)                 # loop arc centre: the straight between the bends
X_BACK = -(RAIL_IN * IN - RC - ROD_D / 2)      # back face = inside face of the hanging upturn
Z_GROOVE = -GROOVE_DEPTH
Z_ROD = Z_GROOVE + ROD_D / 2
Z_PIN = Z_ROD + ROD_D / 2 + PIN_CLEAR + PIN_D / 2


def cyl_y(d, y0, y1, x, z, seg=SEG):
    return Manifold.cylinder(y1 - y0, d / 2, d / 2, seg).rotate((-90, 0, 0)).translate((x, y0, z))


def teardrop_y(d, y0, y1, x, z):
    """Horizontal hole along y with a 45-degree peak on top, so it prints without support."""
    r = d / 2
    pts = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(135, 406, 5)]
    pts.append((0.0, r * math.sqrt(2)))                      # arc round the bottom, peak on top
    cs = CrossSection([pts])
    # extrude along +z; rotating +90 about x sends profile +y to world +z and the extrusion to -y
    return Manifold.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((x, y1, z))


def body():
    x0 = X_BACK
    deck = box(x0, FRONT, -DECK_HALF_W, DECK_HALF_W, -DECK_T, 0.0)
    cheeks = Manifold()
    ch_top = Z_PIN + BAR_Z1
    for s in (1, -1):
        y_in, y_out = sorted((s * (DECK_HALF_W - CHEEK_T), s * DECK_HALF_W))
        cheeks += box(-CHEEK_BACK, CHEEK_FRONT, y_in, y_out, -1.0, ch_top)
    # overbend stop bar between the cheeks: its front face leans back OVERBEND degrees from
    # the vertical line the rods' near faces follow when they are square (x = RC - ROD_D/2)
    t = math.tan(math.radians(OVERBEND))
    xf0 = RC - ROD_D / 2 - BAR_Z0 * t
    xf1 = RC - ROD_D / 2 - BAR_Z1 * t
    prof = CrossSection([[(xf0, Z_PIN + BAR_Z0), (xf1, Z_PIN + BAR_Z1),
                          (xf1 - BAR_T, Z_PIN + BAR_Z1), (xf0 - BAR_T, Z_PIN + BAR_Z0)]])
    yi = DECK_HALF_W - CHEEK_T + 0.5
    bar = Manifold.extrude(prof, 2 * yi).rotate((90, 0, 0)).translate((0, yi, 0))
    m = deck + cheeks + bar
    # grooves, full length
    for s in (1, -1):
        yc = s * SPACING / 2
        m -= box(x0 - 1, FRONT + 1, yc - GROOVE_W / 2, yc + GROOVE_W / 2, Z_GROOVE, 1.0)
    # nose pin hole through both cheeks
    m -= teardrop_y(PIN_D + PIN_FIT, -DECK_HALF_W - 1, DECK_HALF_W + 1, 0.0, Z_PIN)
    # pocket round the vertical pin down to the groove floor, so the loop lies in the grooves' plane
    m -= box(X_VPIN - 9.0, X_VPIN + 9.0, -(SPACING / 2 + GROOVE_W / 2), SPACING / 2 + GROOVE_W / 2, Z_GROOVE, 1.0)
    # vertical pin hole with a push-out ledge
    m -= Manifold.cylinder(DECK_T, (PIN_D + PIN_FIT) / 2, (PIN_D + PIN_FIT) / 2, SEG).translate((X_VPIN, 0, -DECK_T + 2.0))
    m -= Manifold.cylinder(DECK_T + 2, VPIN_LEDGE_D / 2, VPIN_LEDGE_D / 2, SEG).translate((X_VPIN, 0, -DECK_T - 1))
    # 45-degree chamfer on the back top edge, starting at the groove floor
    c = BACK_CHAMFER
    wedge = CrossSection([[(x0 - 1, Z_GROOVE - c - 1), (x0 + c + 1, Z_GROOVE + 1), (x0 + c + 1, 2.0), (x0 - 1, 2.0)]])
    m -= Manifold.extrude(wedge, 2 * DECK_HALF_W + 2).rotate((90, 0, 0)).translate((0, DECK_HALF_W + 1, 0))
    # countersunk screw holes
    for sx, sy in SCREWS:
        m -= Manifold.cylinder(DECK_T + 2, SCREW_D / 2, SCREW_D / 2, SEG).translate((sx, sy, -DECK_T - 1))
        m -= Manifold.cylinder((CSK_D - SCREW_D) / 2 + 0.01, SCREW_D / 2, CSK_D / 2, SEG).translate(
            (sx, sy, -(CSK_D - SCREW_D) / 2))
        m -= Manifold.cylinder(2, CSK_D / 2, CSK_D / 2, SEG).translate((sx, sy, 0))
    return m


def sleeve():
    m = box(0, SLEEVE_W, -SLEEVE_H / 2, SLEEVE_H / 2, 0, SLEEVE_L).translate((-SLEEVE_W / 2, 0, 0))
    for s in (1, -1):
        b = Manifold.cylinder(SLEEVE_L + 2, SLEEVE_BORE / 2, SLEEVE_BORE / 2, SEG).translate((s * SPACING / 2, 0, -1))
        lead = Manifold.cylinder(1.2, SLEEVE_BORE / 2 + 1.0, SLEEVE_BORE / 2, SEG).translate((s * SPACING / 2, 0, -0.01))
        m -= b + lead + lead.mirror((0, 0, 1)).translate((0, 0, SLEEVE_L))
    return m


def parts():
    return {"incense_jig_body": (body(), 1), "incense_jig_sleeve": (sleeve(), 1)}


def check_against_drawings():
    tools = os.path.join(HERE, "..", "..", "..", "tools", "woodworking")
    if not os.path.isdir(tools):
        return
    sys.path.insert(0, tools)
    import incense_stand_drawings as d
    for name, mine, theirs in [("rod", ROD_D_IN, d.ROD_D), ("pin", PIN_D_IN, d.PIN_D),
                               ("vertical-pin stop", -X_VPIN / IN, d.JIG_VPIN),
                               ("back-edge stop", -X_BACK / IN, d.JIG_BACK)]:
        assert abs(mine - theirs) < 1e-9, f"{name}: jig {mine} vs drawings {theirs} -- re-sync the numbers"
    print(f"stops agree with the drawings: vertical pin {-X_VPIN:.2f} mm, back edge {-X_BACK:.2f} mm behind the nose pin")


def main():
    check_against_drawings()
    print(f"rod spacing {SPACING:.3f} mm, nose pin centre {Z_PIN:.2f} mm above the deck, overbend {OVERBEND} deg")
    print(f"{'part':<22} {'qty':>3} {'tris':>6} {'vol cm3':>8}  {'bbox (mm)':<26} watertight")
    ok = True
    for name, (man, qty) in parts().items():
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        bb = tm.bounds
        dims = " x ".join(f"{v:.1f}" for v in (bb[1] - bb[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<22} {qty:>3} {len(tm.faces):>6} {tm.volume / 1000:>8.1f}  {dims:<26} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    print("\nAll parts watertight." if ok else "\nSOME PARTS FAILED VALIDATION")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
