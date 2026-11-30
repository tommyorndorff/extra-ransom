#!/usr/bin/env python3
"""Drawings and numbers for the fence-riding table-saw taper jig (cherry corner table legs).

The jig is a flat carrier that rides against the rip fence. The leg lies on it, pinned against two small
dowels so it sits a hair off parallel to the carrier's cut edge. The blade runs along that edge and takes a
sliver that is nothing at the shoulder and TAPER (5/16 in) at the foot. Four passes, one per face.

Usage: python3 tools/woodworking/taper_jig_drawings.py
Writes public/static/woodworking/taper-jig-{plan,passes}.svg and prints the numbers the page uses.

Coordinates: s runs along the leg from the TENON END (s = 0) toward the foot; x runs across the carrier from
the cut edge (x = 0, the blade's right face) toward the fence. The leg's LEFT face is the one being cut.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- the leg (from corner_table_drawings.py) -------------------------------------
LEG_TOP, LEG_FOOT = 1.5, 0.875
TAPER = (LEG_TOP - LEG_FOOT) / 2          # removed per face at the foot, 5/16
TENON_L = 0.75                            # the taper starts at the shoulder, this far from the tenon end
SHOULDER_TO_FOOT = 33.0 / math.cos(math.radians(5))   # leg A/B axis length; leg C is 33.0 (0.4% shorter, same jig)
BLANK = 35.0                              # blank length, tenon end to foot end

# ---- the jig ---------------------------------------------------------------------
CARRIER_W, CARRIER_L, CARRIER_T = 6.0, 40.0, 0.75
CARRIER_S0 = -1.5                         # carrier rear end, in s
CLEAT_T, CLEAT_GAP = 0.75, 0.125          # rear cleat thickness (along s) and its gap from the cut edge
PIN_D, PIN_H = 0.25, 0.75                 # dowel pins
CLAMP_S = (9.0, 23.0)                     # hold-down clamp pads, along s
PAD_X = 0.6                               # pad centre from the cut edge
RISER = TAPER                             # pass 4 only: shim under the foot end


def frac(v):
    glyph = {1: "1/16", 2: "⅛", 3: "3/16", 4: "¼", 5: "5/16", 6: "⅜", 7: "7/16", 8: "½",
             9: "9/16", 10: "⅝", 11: "11/16", 12: "¾", 13: "13/16", 14: "⅞", 15: "15/16"}
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if rem == 0:
        return f"{whole}″"
    g = glyph[rem]
    return (f"{whole}" + (" " if "/" in g else "") if whole else "") + g + "″"


def frac64(v):
    """To the nearest 1/64 as an ASCII fraction, for layout marks."""
    n = round(v * 64)
    whole, rem = divmod(n, 64)
    if rem == 0:
        return f"{whole}″"
    g = math.gcd(rem, 64)
    return (f"{whole} " if whole else "") + f"{rem // g}/{64 // g}″"


M = TAPER / SHOULDER_TO_FOOT              # slope of the cut, in per in
ANGLE = math.degrees(math.atan(M))
S0 = TENON_L                              # where the taper starts
S_FOOT = S0 + SHOULDER_TO_FOOT            # the foot line
S_A = S_FOOT                              # pin A (passes 1-2): leg's right face is TAPER in from its head position
X_A = LEG_TOP - TAPER                     # contact x of the right face at pin A
S_B = 30.5625                             # pin B (passes 3-4): right face is a tapered face, slope 2M
X_B = LEG_TOP - 2 * M * (S_B - S0)        # contact x there
S_P1, X_P1 = S0, LEG_TOP                  # pin 1, at the shoulder: contact is the leg's full width
# dowel centres: contact + radius
C_P1, C_A, C_B = X_P1 + PIN_D / 2, X_A + PIN_D / 2, X_B + PIN_D / 2


def left_face(s, passno):
    """x of the leg's left (cut) face at s: it crosses the cut line at the shoulder and runs out by M per inch."""
    return -M * (s - S0)


def right_face(s, passno):
    """x of the leg's right (pin) face: the leg is 1.5 wide at the head; a cut face on this side narrows it."""
    k = 1 if passno <= 2 else 2
    return LEG_TOP - k * M * (s - S0)


# ---- the faces of a pass: a, b, c, d go round the leg; each pass rolls it a quarter turn ----------------
PASSES = [
    # left (cut), top, right (pins), bottom; pin hole; riser?
    dict(n=1, left="a", top="b", right="c", bottom="d", pin="A", riser=False),
    dict(n=2, left="d", top="a", right="b", bottom="c", pin="A", riser=False),
    dict(n=3, left="c", top="d", right="a", bottom="b", pin="B", riser=False),
    dict(n=4, left="b", top="c", right="d", bottom="a", pin="B", riser=True),
]
CUT_BEFORE = {1: set(), 2: {"a"}, 3: {"a", "d"}, 4: {"a", "d", "c"}}


def checks():
    # at the shoulder the leg's cut face is on the line; at the foot it overhangs by TAPER
    assert abs(left_face(S_FOOT, 1) + TAPER) < 1e-9
    # the pins touch the leg's right face at the right places
    assert abs(right_face(S_A, 1) - X_A) < 1e-9
    assert abs(right_face(S_B, 3) - X_B) < 1e-9
    # the leg still lies on the carrier at the foot: its right face is inboard of the fence edge
    assert X_A < CARRIER_W
    # the cut lands inside the blank, and the 1 in or so of spare blank beyond the foot line is there
    assert S_FOOT + 0.5 <= BLANK, (S_FOOT, BLANK)
    # a face against a pin or on the carrier that has already been cut: pins 3-4 and the riser in 4 cover those cases
    for p in PASSES:
        cut = CUT_BEFORE[p["n"]]
        assert (p["right"] in cut) == (p["n"] >= 3), p
        assert (p["bottom"] in cut) == p["riser"], p
    # the pins fit the leg: pin B stands clear of the leg in passes 1-2 (the leg is further right there)
    assert right_face(S_B, 1) > X_B + PIN_D / 2 + 0.05
    # the dowels do not overlap
    assert math.hypot(S_A - S_B, C_A - C_B) > PIN_D + 0.5
    # the clamp pads land on the leg in every pass, between the left and right faces
    for s in CLAMP_S:
        for passno in (1, 4):
            assert left_face(s, passno) + 0.2 < PAD_X < right_face(s, passno) - 0.2


# ---- drawing ----------------------------------------------------------------------------
EXTRA = """
<style>
  .car{fill:#e7d8b9;stroke:#4a3320;stroke-width:1.4}
  .legp{fill:#dcb988;stroke:#4a3320;stroke-width:1.4}
  .cut{fill:#c0392b;fill-opacity:.35;stroke:#c0392b;stroke-width:1;stroke-dasharray:3 2}
  .fence{fill:#c9ced4;stroke:#5a6270;stroke-width:1.2}
  .blade{fill:#8a929c;stroke:#3a3f46;stroke-width:1}
  .pin{fill:#5a3b26;stroke:#2b1a0f;stroke-width:1}
  .pinx{fill:none;stroke:#5a3b26;stroke-width:1.2;stroke-dasharray:3 2}
  .clamp{fill:#a9b6c6;stroke:#3a4a5e;stroke-width:1.2}
  .rs{fill:#b98c5b;stroke:#4a3320;stroke-width:1.2}
  .lab{font:12px 'Helvetica Neue',Arial,sans-serif;fill:#1f3a5f}
  .sm{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#555}
  .hd{font:600 14px 'Helvetica Neue',Arial,sans-serif;fill:#222}
  .tag{font:600 13px 'Helvetica Neue',Arial,sans-serif;fill:#222}
</style>
"""


def T(d, x, y, s, cls="sm", anchor="middle"):
    d.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>')


def plan(path):
    sc = 14.0
    ox, oy = 70, 110                          # pixel of (s = 0, x = 0)
    W, H = 860, 400
    d = Drawing(W, H, 0, 0)
    P = lambda s, x: (ox + s * sc, oy + x * sc)
    T(d, 20, 26, "Taper jig, plan: looking down, feed to the right, blade side (the cut edge) at the top", "hd", "start")
    T(d, 20, 44, f"{sc:.0f} px = 1 in. Shown set for pass 1 or 2: pin A in, pin B hole empty. The leg is drawn to scale (the 5/16″ overhang at the foot is about 4 px).", "sm", "start")
    # fence
    fx0, fy0 = P(CARRIER_S0 - 3, CARRIER_W)
    d.add(f'<rect class="fence" x="{fx0:.1f}" y="{fy0:.1f}" width="{(CARRIER_L + 18) * sc:.1f}" height="{1.3 * sc:.1f}"/>')
    T(d, fx0 + 90, fy0 + 1.0 * sc, "rip fence, set the carrier's width from the blade (see Setting up the saw)", "sm", "start")
    # carrier
    cx0, cy0 = P(CARRIER_S0, 0)
    d.add(f'<rect class="car" x="{cx0:.1f}" y="{cy0:.1f}" width="{CARRIER_L * sc:.1f}" height="{CARRIER_W * sc:.1f}"/>')
    # blade, in front of the jig at the start of the cut
    bx0, by0 = P(CARRIER_S0 + CARRIER_L + 2, -0.125)
    d.add(f'<rect class="blade" x="{bx0:.1f}" y="{by0:.1f}" width="{10 * sc:.1f}" height="{0.125 * sc:.1f}"/>')
    T(d, bx0 + 5 * sc, by0 - 6, "blade seen from above: its right face is the cut line", "sm")
    # cut line
    a, b = P(CARRIER_S0 - 2, 0), P(CARRIER_S0 + CARRIER_L + 14, 0)
    d.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#c0392b" stroke-width="1" stroke-dasharray="8 3"/>')
    # rear cleat
    cl = P(-CLEAT_T, CLEAT_GAP)
    d.add(f'<rect class="rs" x="{cl[0]:.1f}" y="{cl[1]:.1f}" width="{CLEAT_T * sc:.1f}" height="{(CARRIER_W - CLEAT_GAP - 0.4) * sc:.1f}"/>')
    # leg
    pts = [(0, left_face(0, 1)), (BLANK, left_face(BLANK, 1)), (BLANK, right_face(BLANK, 1)), (0, right_face(0, 1))]
    d.add('<polygon class="legp" points="' + " ".join(f"{P(s_, x_)[0]:.1f},{P(s_, x_)[1]:.1f}" for s_, x_ in pts) + '"/>')
    # sliver that the blade removes
    cutpts = [(S0, 0), (BLANK, 0), (BLANK, left_face(BLANK, 1))]
    d.add('<polygon class="cut" points="' + " ".join(f"{P(s_, x_)[0]:.1f},{P(s_, x_)[1]:.1f}" for s_, x_ in cutpts) + '"/>')
    # tenon, shoulder and foot lines
    tp = P(0, LEG_TOP / 2)
    d.add(f'<rect x="{tp[0] - TENON_L * sc:.1f}" y="{tp[1] - 0.5 * sc:.1f}" width="{TENON_L * sc:.1f}" height="{1.0 * sc:.1f}" fill="#cfa06b" stroke="#4a3320"/>')
    for s_, lab in ((S0, "shoulder"), (S_FOOT, "foot line")):
        p, q = P(s_, -0.6), P(s_, 1.9)
        d.add(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#7a6a5a" stroke-width="1" stroke-dasharray="4 3"/>')
        T(d, p[0], p[1] - 4, lab, "sm")
    # pins
    for (s_, c_, lab, used) in ((S_P1, C_P1, "P1", True), (S_A, C_A, "A", True), (S_B, C_B, "B", False)):
        p = P(s_, c_)
        d.add(f'<circle class="{"pin" if used else "pinx"}" cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{PIN_D / 2 * sc:.1f}"/>')
        T(d, p[0], p[1] + 20, lab, "tag")
    # clamps
    for s_ in CLAMP_S:
        p, q = P(s_, PAD_X), P(s_ + 0.4, 2.6 + 0.75)       # base front 2 5/8 in from the cut edge, 1 3/8 x 1 1/2 base
        d.add(f'<rect class="clamp" x="{q[0] - 1.375 * sc / 2:.1f}" y="{q[1] - 0.75 * sc:.1f}" width="{1.375 * sc:.1f}" height="{1.5 * sc:.1f}"/>')
        d.add(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#3a4a5e" stroke-width="3"/>')
        d.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="#3a4a5e"/>')
    T(d, P(CLAMP_S[0], 4.6)[0] + 10, P(0, 4.6)[1], "hold-down clamp (base 1⅜ × 1½″)", "sm")
    # riser outline (pass 4)
    r0 = P(S_FOOT - 1.5, 0.05)
    d.add(f'<rect x="{r0[0]:.1f}" y="{r0[1]:.1f}" width="{2.0 * sc:.1f}" height="{1.0 * sc:.1f}" fill="none" stroke="#7a6a5a" stroke-dasharray="3 2"/>')
    T(d, r0[0] + 1.0 * sc, oy + 3.7 * sc, "riser, pass 4 only", "sm")
    # dimensions
    def hdim(s1, s2, ypx, label):
        x1, x2 = P(s1, 0)[0], P(s2, 0)[0]
        d.add(f'<line class="dim" x1="{x1:.1f}" y1="{ypx:.1f}" x2="{x2:.1f}" y2="{ypx:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
        T(d, (x1 + x2) / 2, ypx - 5, label, "lab")
    ydim = oy + CARRIER_W * sc + 66
    hdim(CARRIER_S0, CARRIER_S0 + CARRIER_L, ydim, f"carrier {frac(CARRIER_L)} long")
    hdim(0, BLANK, ydim + 22, f"leg blank {frac(BLANK)} (tenon end to foot end)")
    hdim(S_P1, S_A, ydim + 44, f"P1 to A: {frac(S_A - S_P1)}      B is {frac(S_A - S_B)} short of A")
    d.add(f'<line class="dim" x1="{ox - 40}" y1="{oy:.1f}" x2="{ox - 40}" y2="{oy + CARRIER_W * sc:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.add(f'<text class="lab" transform="translate({ox - 46},{oy + CARRIER_W * sc / 2:.1f}) rotate(-90)" text-anchor="middle">{frac(CARRIER_W)}</text>')
    # pin positions list
    T(d, 20, 354, f"Pin centres, measured from the cut edge:  P1 {frac64(C_P1)} at s = {frac(S_P1)}   ·   A {frac64(C_A)} at s = {frac(S_A)}   ·   B {frac64(C_B)} at s = {frac(S_B)}   (s from the tenon end)", "sm", "start")
    T(d, 20, 372, f"Pass 1-2: P1 + A.  Pass 3-4: P1 + B.  The leg's cut face lies at x = 0 at the shoulder and {frac(TAPER)} outboard at the foot line ({ANGLE:.2f}°).", "sm", "start")
    d.save(path, "Taper jig, plan", extra=EXTRA)


def passes(path):
    sc = 62.0
    d = Drawing(960, 640, 0, 0)
    T(d, 20, 26, "Taper jig, the four passes: end view at the pins, looking along the feed from the infeed side", "hd", "start")
    T(d, 20, 44, f"{sc:.0f} px = 1 in. Red hatch = what the blade removes. Letters a-d name the leg's faces; each pass rolls the leg a quarter turn. The leg is shown at the pin that locates it.", "sm", "start")
    for i, p in enumerate(PASSES):
        col, row = i % 2, i // 2
        ox = 70 + col * 470
        oy0 = 285 + row * 290               # carrier top surface
        s_at = S_A if p["pin"] == "A" else S_B
        k_pin = 1 if p["n"] <= 2 else 2
        lx = left_face(s_at, p["n"])
        rx = right_face(s_at, p["n"])
        X = lambda x: ox + (x + 0.9) * sc    # leave room for the blade on the left
        cut = CUT_BEFORE[p["n"]]
        # leg vertical extent at s_at: top/bottom cut faces are narrower by M*(s-S0) each
        t = M * (s_at - S0)
        h_top = t if p["top"] in cut else 0.0
        h_bot = t if p["bottom"] in cut else 0.0
        z0 = oy0 - (RISER if p["riser"] else 0.0) * sc   # leg bottom resting height (riser lifts it)
        # when the bottom face is cut, the leg's real bottom sits h_bot above its square position, which is what the riser supplies
        top_z = z0 - LEG_TOP * sc + (h_bot * sc if p["riser"] else 0) * 0
        height = LEG_TOP - h_top - h_bot
        z_bot = oy0 - h_bot * sc if p["riser"] else oy0
        z_top = z_bot - height * sc
        # carrier
        d.add(f'<rect class="car" x="{X(0):.1f}" y="{oy0:.1f}" width="{CARRIER_W * 0.62 * sc:.1f}" height="{CARRIER_T * sc * 0.6:.1f}"/>')
        d.add(f'<text class="sm" x="{X(0) + CARRIER_W * 0.62 * sc:.1f}" y="{oy0 + CARRIER_T * sc * 0.6 + 14:.1f}" text-anchor="end">carrier (cut edge at left, fence off to the right)</text>')
        # blade
        d.add(f'<rect class="blade" x="{X(-0.125):.1f}" y="{oy0 - 2.3 * sc:.1f}" width="{0.125 * sc:.1f}" height="{2.3 * sc + 0.4 * sc:.1f}"/>')
        # riser
        if p["riser"]:
            d.add(f'<rect class="rs" x="{X(0.1):.1f}" y="{oy0 - RISER * sc:.1f}" width="{(rx - 0.3) * sc:.1f}" height="{RISER * sc:.1f}"/>')
        # leg
        d.add(f'<rect class="legp" x="{X(lx):.1f}" y="{z_top:.1f}" width="{(rx - lx) * sc:.1f}" height="{height * sc:.1f}"/>')
        # strip the blade will take: from the left face to the cut line
        d.add(f'<rect class="cut" x="{X(lx):.1f}" y="{z_top:.1f}" width="{(0 - lx) * sc:.1f}" height="{height * sc:.1f}"/>')
        # face letters
        cxm, cym = X((lx + rx) / 2), (z_top + z_bot) / 2
        T(d, X(lx) + 12, cym + 4, p["left"], "tag")
        T(d, cxm, z_top + 15, p["top"], "tag")
        T(d, X(rx) - 12, cym + 4, p["right"], "tag")
        if not p["riser"]:
            T(d, cxm, z_bot - 5, p["bottom"], "tag")
        else:
            T(d, cxm, z_bot - 5, p["bottom"] + " (cut)", "tag")
        # the pin
        px = X(rx + PIN_D / 2)
        d.add(f'<circle class="pin" cx="{px:.1f}" cy="{oy0 - PIN_H * sc / 2:.1f}" r="{PIN_D / 2 * sc:.1f}"/>')
        T(d, px + 12, oy0 - PIN_H * sc / 2 + 4, f"pin {p['pin']}", "sm", "start")
        # title
        T(d, ox - 40, oy0 - 3.45 * sc, f"Pass {p['n']}: cut {p['left']}", "hd", "start")
        notes = {1: "Pins P1 + A. Nothing cut yet.", 2: "Pins P1 + A. Face a is up (cut).",
                 3: "Pins P1 + B (move the pin). Face a is on the pin side (cut).", 4: "Pins P1 + B, and the riser under the foot end: face a is on the carrier (cut)."}
        T(d, ox - 40, oy0 - 3.45 * sc + 17, notes[p["n"]], "sm", "start")
    d.save(path, "Taper jig, the four passes", extra=EXTRA)


def main():
    checks()
    plan(os.path.join(OUT, "taper-jig-plan.svg"))
    passes(os.path.join(OUT, "taper-jig-passes.svg"))
    p = lambda k, v: print(f"{k:30s} {v}")
    p("taper per face / slope / angle", f"{TAPER:.4f} in over {SHOULDER_TO_FOOT:.3f} in; {M:.5f}; {ANGLE:.3f} deg")
    p("taper start / foot line (s)", f"{S0:.3f} / {S_FOOT:.3f} (from the tenon end); blank {BLANK}")
    p("pin P1 contact / centre", f"x {X_P1:.4f} / {C_P1:.4f} at s {S_P1:.3f}")
    p("pin A contact / centre", f"x {X_A:.4f} / {C_A:.4f} at s {S_A:.3f}")
    p("pin B contact / centre", f"x {X_B:.4f} / {C_B:.4f} at s {S_B:.4f}")
    p("riser", f"{RISER:.4f} in")
    p("foot width after 4 passes", f"{LEG_TOP - 2 * M * (S_FOOT - S0):.4f} in")


if __name__ == "__main__":
    main()
