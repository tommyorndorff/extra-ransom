#!/usr/bin/env python3
"""SVG drawings for the Cherry Photo Mantle (shallow wall shelf with a frame groove).

Usage: python3 tools/woodworking/photo_ledge_drawings.py
Writes public/static/woodworking/photo-ledge-{section,groove,front}.svg and
prints the derived numbers the plan page quotes (parts, groove geometry,
frame lean table, board feet, weight). Geometry is in inches. Section
coordinates: x = out from the wall, y = up from the underside of the box.
Edit the constants and re-run; asserts stop a drawing that does not close.
Reuses the Drawing helper from modern_craftsman_drawings.py.
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing, frac as _frac


def frac(v):
    """frac() with a space between whole inches and a typed-out fraction (1 13/16″)."""
    s = _frac(abs(v))
    whole = round(abs(v) * 16) // 16
    if whole and '/' in s:
        s = f"{whole} {s[len(str(whole)):]}"
    return ('−' if v < 0 else '') + s


# ---- the mantle (stated / chosen) ---------------------------------------------
L = 48.0               # overall length, end cap to end cap (chosen; set to your wall)
D = 4.0                # depth, wall to front face (stated: "3-4 in", 4 chosen)
H = 4.5                # height (stated: "at least that tall"; 4 1/2 chosen)
T = 0.75               # every board is 4/4 milled to 3/4
CAP_T = 1.0            # end caps from 5/4 milled to 1 (a 5x30 Domino goes 15 mm into each side)

# ---- groove for the frames (chosen) -------------------------------------------
G0 = 0.75              # wall edge of the top to the back wall of the groove
GW = 1.25              # groove width (takes frames up to about 1 1/8 thick)
GD = 0.25              # groove depth
# the groove runs the full length of the top; the end caps close it

# ---- French cleat (chosen) ------------------------------------------------------
CLEAT_T = 0.75         # both cleats are 3/4 thick
HANG_H = 1.5           # hanging cleat height at its long point (glued under the top)
WALL_H = 2.0           # wall cleat height at its tall (outer) edge
WALL_L = 44.0          # wall cleat length (shorter than the mantle so it hides)
STUD_OC = 16.0         # stud spacing for the example screw layout
STUD_FIRST = 3.0       # first stud centre from the wall cleat's left end (example only)

# ---- load and photos (chosen / est.) --------------------------------------------
DESIGN_LOAD = 25.0     # lb of frames spread along the top (est.)
CHERRY_LB_FT3 = 35.0   # dry cherry, about 0.56 specific gravity (est.)
FRAMES = [("5 × 7", 7.0, 0.875), ("8 × 10", 10.0, 1.0), ("11 × 14", 14.0, 1.0),
          ("16 × 20", 20.0, 1.125)]       # (name, frame height in, frame thickness in) (est.)
FRAME_SLACK = 0.1      # back-bottom corner sits this far off the groove's back wall

DOM_5 = (5 / 25.4, 19 / 25.4)     # 5 x 30 Domino: 5 mm thick, about 19 mm wide

# ---- derived ----------------------------------------------------------------------
BODY_L = L - 2 * CAP_T                 # top, front, bottom run between the end caps
TOP_W = D                          # long point of the miter
FRONT_H = H                        # long point of the miter
BOTTOM_W = D - T                   # bottom butts the inside of the front, flush at the wall
LIP_W = D - (G0 + GW)              # top surface left in front of the groove
HANG_TOP_Y = H - T                 # underside of the top (y up from the underside of the box)
HANG_BOT_Y = HANG_TOP_Y - HANG_H   # hanging cleat's long point, at the wall edge
WALL_TOP_Y = HANG_BOT_Y            # wall cleat's top at the wall = the long point above
WALL_BOT_Y = WALL_TOP_Y - (WALL_H - CLEAT_T)
INNER_H = H - 2 * T

EXTRA = """
<style>
  .wall{fill:url(#wallh);stroke:#555;stroke-width:1}
  .cleat{fill:#d9c29b;stroke:#4a3320;stroke-width:1.3;stroke-linejoin:round}
  .dom{fill:#f6e7a8;stroke:#8a6d1c;stroke-width:1;stroke-dasharray:3 2}
  .frame{fill:#e9eef5;stroke:#53607a;stroke-width:1.4;stroke-linejoin:round}
  .photo{fill:#cdd8e6}
  .stud{fill:#eed9b6;stroke:#8a6d4b;stroke-width:1;stroke-dasharray:4 3}
  .scr{fill:#b9a26a;stroke:#5c4a1e;stroke-width:1}
  .ctr{stroke:#b0452b;stroke-width:1;stroke-dasharray:6 3;fill:none}
  .mit{stroke:#4a3320;stroke-width:1;stroke-dasharray:3 2}
  .grv{fill:#fff;stroke:#4a3320;stroke-width:1.3}
</style>
<defs>
  <pattern id="wallh" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="#999" stroke-width="1"/>
  </pattern>
</defs>
"""


def Y(y):
    """Section y (up) to Drawing y (down)."""
    return -y


def check_geometry():
    assert D >= 3.0 and H >= D, "the brief: 3-4 in deep and at least that tall"
    assert GD < T - 0.25, "groove must leave at least 1/4 in of top under it"
    assert G0 >= T, "keep the groove's back wall at least one board thickness from the wall (the hanging cleat sits there)"
    assert LIP_W >= 1.5, f"front lip {LIP_W} too narrow to look like a lip"
    assert WALL_BOT_Y >= T + 0.125, "wall cleat must clear the bottom board by 1/8 in"
    assert WALL_H > CLEAT_T and HANG_H > CLEAT_T, "cleat must be taller than it is thick"
    assert WALL_L < BODY_L, "wall cleat must hide behind the mantle"
    assert 2 * T + 0.5 <= D, "box must have a cavity"
    # Domino 5x30 mortise in the end of the 3/4 top / front / bottom leaves wood either side
    assert (T - DOM_5[0]) / 2 >= 0.25, "mortise leaves less than 1/4 in each side"
    assert CAP_T - 15 / 25.4 >= 0.3, "end cap too thin for a 5x30 Domino mortise"
    for _, h, t in FRAMES:
        lean, lift = frame_lean(h, t)
        assert lift < GD, f"{h} x {t} frame's front corner lifts {lift:.2f} past the lip, it would ride over"
        assert t <= GW - 0.05, "frame is thicker than the groove, it will sit on the lip (not a failure, a limit)"


def frame_lean(h, t):
    """Frame of height h, thickness t resting on its back-bottom corner at
    x = G0 + FRAME_SLACK with its top-back corner on the wall.
    Returns (lean in degrees, front-bottom corner lift above the groove floor)."""
    xb = G0 + FRAME_SLACK
    s = xb / h                         # sin(lean): back edge runs from x=xb at the groove to x=0 at the wall
    th = math.asin(s)
    return math.degrees(th), t * math.sin(th)


def parts():
    """(name, qty, T, W, L) of every board."""
    return [
        ("Top", 1, T, TOP_W, BODY_L),
        ("Front", 1, T, FRONT_H, BODY_L),
        ("Bottom", 1, T, BOTTOM_W, BODY_L),
        ("End cap", 2, CAP_T, D, H),
        ("Hanging cleat", 1, CLEAT_T, HANG_H, BODY_L - 0.0),
        ("Wall cleat", 1, CLEAT_T, WALL_H, WALL_L),
    ]


def board_feet():
    net = sum(q * 1.0 * w * l / 144 for _, q, t, w, l in parts())      # 4/4 rough
    return net


def weight_lb():
    vol = sum(q * t * w * l for _, q, t, w, l in parts()) - GW * GD * BODY_L
    return vol / 1728 * CHERRY_LB_FT3


# ---------------------------------------------------------------------------
# drawings
# ---------------------------------------------------------------------------

def box_polys():
    """Section polygons (x out from the wall, y up), mitered top/front."""
    top = [(0, H), (D - T, H), (D, H - T), (D, H - T), (D, H - T)]
    # top board: back edge at the wall, miter at the front: long point on the upper face
    top = [(0, H - T), (0, H), (D, H), (D - T, H - T)]
    # front board: long point on the outer face at the top
    front = [(D - T, H - T), (D, H), (D, 0), (D - T, 0)]
    bottom = [(0, 0), (D - T, 0), (D - T, T), (0, T)]
    return top, front, bottom


def hang_cleat():
    """Long point down at the wall side; bevel rises toward the front."""
    return [(0, HANG_TOP_Y), (CLEAT_T, HANG_TOP_Y), (CLEAT_T, HANG_TOP_Y - HANG_H + CLEAT_T),
            (0, HANG_TOP_Y - HANG_H)]


def wall_cleat():
    """Mirror: tall at the outer edge, low at the wall. Its top is the hanging cleat's bottom."""
    return [(0, WALL_BOT_Y), (CLEAT_T, WALL_BOT_Y), (CLEAT_T, WALL_TOP_Y + CLEAT_T),
            (0, WALL_TOP_Y)]


def section(path):
    s = 100
    d = Drawing(1120, int((H + 1.2) * s) + 190, 330, 115 + H * s, s=s)
    d.text(20, 26, f"Cross-section at mid-length — 1 in = {s} px", "h", "start")
    ground = 0
    # wall
    d.rect(-0.9, -H - 0.6, 0, 0.6, "wall")
    top, front, bottom = box_polys()
    # box boards
    for poly, cls in ((top, "wood"), (front, "wood"), (bottom, "wood")):
        d.poly([(x, Y(y)) for x, y in poly], cls)
    # groove (white notch cut into the top face)
    d.poly([(G0, Y(H)), (G0 + GW, Y(H)), (G0 + GW, Y(H - GD)), (G0, Y(H - GD))], "grv")
    # miter line
    d.line(D - T, Y(H - T), D, Y(H), "mit")
    # cleats
    d.poly([(x, Y(y)) for x, y in hang_cleat()], "cleat")
    d.poly([(x, Y(y)) for x, y in wall_cleat()], "cleat")
    # wall screw through the wall cleat
    sy = (WALL_BOT_Y + WALL_TOP_Y + CLEAT_T) / 2 - 0.1
    d.add(f'<rect class="scr" x="{d.x(-0.9):.1f}" y="{d.y(Y(sy)) - 3:.1f}" '
          f'width="{(0.9 + CLEAT_T) * s:.1f}" height="6"/>')
    # dimensions (Drawing y is down, so section heights go in negated)
    ex = d.x(D) + 70
    d.dim_v(Y(H), Y(0), ex, f"{frac(H)} high", pxo=d.x(D))
    d.dim_h(0, D, d.y(Y(0)) + 40, f"{frac(D)} deep", pyo=d.y(Y(0)))
    d.dim_h(0, G0, d.y(Y(H)) - 70, f"{frac(G0)} to the wall", pyo=d.y(Y(H)))
    d.dim_h(G0, G0 + GW, d.y(Y(H)) - 40, f"groove {frac(GW)} wide", pyo=d.y(Y(H)))
    d.dim_h(G0 + GW, D, d.y(Y(H)) - 40, f"{frac(LIP_W)} lip", pyo=d.y(Y(H)))
    d.dim_v_text(Y(H), Y(H - GD), d.x(G0 + GW) + 8, f"{frac(GD)} deep", side="right")
    d.dim_v_text(Y(HANG_TOP_Y), Y(HANG_BOT_Y), d.x(1.7), f"hanging cleat {frac(HANG_H)}",
                 pxo=d.x(CLEAT_T), side="right")
    d.dim_v_text(Y(T), Y(H - T), d.x(D - T) - 14, f"{frac(INNER_H)} cavity", pxo=d.x(D - T), side="left")
    # callouts, right side and left side
    lx = d.x(D) + 110
    d.leader(d.x(D - 0.1), d.y(Y(H - 0.2)), lx, d.y(Y(H)) + 30, "45° miter, top to front")
    d.leader(d.x(D - T / 2), d.y(Y(H / 2 + 0.6)), lx, d.y(Y(H)) + 60, f"front {frac(T)}, grain along the length")
    d.leader(d.x(2.0), d.y(Y(T / 2)), lx, d.y(Y(H)) + 90, f"bottom {frac(T)}, Domino'd to the front")
    d.leader(d.x(-0.5), d.y(Y(sy)), 24, d.y(Y(WALL_BOT_Y)) + 60, "#10 × 3″ screw into a stud", "start")
    d.leader(d.x(0.375), d.y(Y(WALL_BOT_Y + 0.45)), 24, d.y(Y(WALL_BOT_Y)) + 90,
             f"wall cleat {frac(CLEAT_T)} × {frac(WALL_H)}, 45° bevel", "start")
    d.save(path, "Cross-section of the photo mantle: mitered top and front, bottom, French cleat, and the frame groove", EXTRA)


def groove(path):
    s = 150
    # show x from 0..D, y from H-1.2 .. H+1.7 (frame bottom region)
    y_lo, y_hi = HANG_BOT_Y - 0.15, H + 1.9
    d = Drawing(1000, int((y_hi - y_lo) * s) + 260, 90, 80 + y_hi * s, s=s)
    d.text(20, 26, f"Groove detail with a 5 × 7 frame leaning on the wall — 1 in = {s} px", "h", "start")
    # wall
    d.rect(-0.5, -y_hi, 0, -y_lo, "wall")
    # top board with the groove, y measured from the underside of the box
    top_poly = [(0, Y(H - T)), (0, Y(H)), (G0, Y(H)), (G0, Y(H - GD)), (G0 + GW, Y(H - GD)),
                (G0 + GW, Y(H)), (D, Y(H)), (D - T, Y(H - T))]
    d.poly(top_poly, "wood")
    d.poly([(D - T, Y(H - T)), (D, Y(H)), (D, Y(y_lo)), (D - T, Y(y_lo))], "wood")
    d.line(D - T, Y(H - T), D, Y(H), "mit")
    d.poly([(x, Y(y)) for x, y in hang_cleat()], "cleat")
    # frame
    name, h, t = FRAMES[0]
    lean, lift = frame_lean(h, t)
    th = math.radians(lean)
    xb, yb = G0 + FRAME_SLACK, H - GD
    B = (xb, yb)
    F = (xb + t * math.cos(th), yb + t * math.sin(th))
    FT = (F[0] - h * math.sin(th), F[1] + h * math.cos(th))
    BT = (xb - h * math.sin(th), yb + h * math.cos(th))
    # clip the frame to the drawing window (its top is far above): draw to y_hi
    def at(p, q, ycut):
        r = (ycut - p[1]) / (q[1] - p[1])
        return (p[0] + (q[0] - p[0]) * r, ycut)
    ycut = y_hi - 0.1
    F2, B2 = at(F, FT, ycut), at(B, BT, ycut)
    d.poly([(x, Y(y)) for x, y in (B, F, F2, B2)], "frame")
    # glass/photo line suggestion
    d.add(f'<text class="n" x="{d.x(F2[0]) + 14:.1f}" y="{d.y(Y(ycut)) + 28:.1f}" text-anchor="start">'
          f'frame continues up to the wall (lean {lean:.1f}°)</text>')
    # dims below the top board
    yy = d.y(Y(y_lo)) - 5 + 0
    d.dim_h(0, G0, yy, f"{frac(G0)}", pyo=d.y(Y(H - GD)))
    d.dim_h(G0, G0 + GW, yy, f"groove {frac(GW)}", pyo=d.y(Y(H - GD)))
    d.dim_h(G0 + GW, D, yy, f"lip {frac(LIP_W)}", pyo=d.y(Y(H - GD)))
    d.dim_v_text(Y(H), Y(H - GD), d.x(D) + 20, f"{frac(GD)} lip height", pxo=d.x(D), side="right")
    # letters on the drawing, meaning below
    for lab, (px, py) in {"A": (B[0] + 0.17, B[1] + 0.22), "B": (F[0] - 0.17, F[1] + 0.22),
                          "C": (G0 + GW + 0.08, H - GD / 2), "D": (BT[0] + 0.25, ycut - 0.2)}.items():
        d.add(f'<text class="h" x="{d.x(px):.1f}" y="{d.y(Y(py)):.1f}" text-anchor="middle" fill="#b0452b">{lab}</text>')
    ly = d.y(Y(y_lo)) + 50
    notes = [
        f"A  the frame rests on its back-bottom corner (here {FRAME_SLACK:g}″ off the groove's back wall).",
        f"B  the front-bottom corner is lifted {frac(lift)} by the lean, less than the {frac(GD)} lip.",
        f"C  so a frame that slides forward stops against the lip. The lean itself is set by where A sits: {lean:.1f}° for a {name} frame.",
        "D  the frame's top edge touches the wall. Taller frames stand more upright: the lean is asin(distance of A from the wall ÷ frame height).",
    ]
    for k, t in enumerate(notes):
        d.text(24, ly + 20 * k, t, "n", "start")
    d.save(path, "Groove detail: a 5 by 7 photo frame leaning on the wall with its bottom corner in the groove", EXTRA)


def front(path):
    s = 18
    d = Drawing(1000, 400, 70, 90, s=s)
    d.text(20, 26, f"Front elevation, plan and wall cleat — 1 in = {s} px", "h", "start")
    # --- front elevation
    d.rect(0, 0, L, H, "wood")
    d.rect(0, 0, CAP_T, H, "face")
    d.rect(L - CAP_T, 0, L, H, "face")
    d.text(d.x(L / 2), d.y(H / 2) + 4, "front board (mitered to the top)", "n")
    d.text(d.x(CAP_T / 2), d.y(H) + 14, "cap", "n")
    d.text(d.x(L - CAP_T / 2), d.y(H) + 14, "cap", "n")
    # dominos at the caps (hidden), 5x30: two in the top, two in the front, one in the bottom
    for x0 in (T - 0.0,):
        pass
    d.dim_h(0, L, d.y(0) - 28, f"{frac(L)} overall", pyo=d.y(0))
    d.dim_h(CAP_T, L - CAP_T, d.y(H) + 28, f"{frac(BODY_L)} between the caps", pyo=d.y(H))
    d.dim_v(0, H, d.x(0) - 28, f"{frac(H)}", pxo=d.x(0))
    # --- plan (top view)
    py = d.y(H) + 100
    d.text(20, py - 6, "Plan (from above)", "h", "start")
    d.rect(0, 0, 0, 0, "wood")
    base = py + 10
    pd = Drawing(1000, 0, 70, base, s=s)
    pd.rect(0, 0, L, D, "wood")
    pd.rect(0, 0, CAP_T, D, "face")
    pd.rect(L - CAP_T, 0, L, D, "face")
    pd.rect(CAP_T, G0, L - CAP_T, G0 + GW, "grv")
    pd.text(pd.x(L / 2), pd.y(G0 + GW / 2) + 4, f"groove {frac(GW)} × {frac(GD)}, runs end to end, closed by the caps", "n")
    pd.dim_v(0, D, pd.x(0) - 28, f"{frac(D)}", pxo=pd.x(0))
    pd.text(pd.x(L / 2), pd.y(0) - 6, "wall", "n")
    d.p.extend(pd.p)
    # --- wall cleat with studs
    wy = base + D * s + 70
    d.text(20, wy - 18, "Wall cleat on the wall (example stud layout, 16″ on centre: find yours)", "h", "start")
    wc = Drawing(1000, 0, 70, wy, s=s)
    wc.rect(0, 0, L, 3.0, "wall")
    off = CAP_T + (BODY_L - WALL_L) / 2
    wc.rect(off, 0.5, off + WALL_L, 0.5 + WALL_H, "cleat")
    k = 0
    x = off + STUD_FIRST
    while x < off + WALL_L - 0.5:
        wc.rect(x - 0.75, -0.4, x + 0.75, 3.4, "stud")
        for dy in (-0.35, 0.35):
            wc.add(f'<circle class="scr" cx="{wc.x(x):.1f}" cy="{wc.y(0.5 + WALL_H / 2 + dy) :.1f}" r="3.5"/>')
        x += STUD_OC
        k += 1
    wc.dim_h(off, off + WALL_L, wc.y(3.4) + 22, f"{frac(WALL_L)} wall cleat", pyo=wc.y(3.0))
    d.p.extend(wc.p)
    d.h = int(wc.y(3.4) + 70)
    d.save(path, "Front elevation, plan and wall-cleat layout of the photo mantle", EXTRA)


def main():
    check_geometry()
    out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    section(os.path.join(out, "photo-ledge-section.svg"))
    groove(os.path.join(out, "photo-ledge-groove.svg"))
    front(os.path.join(out, "photo-ledge-front.svg"))
    print(f"overall {frac(L)} x {frac(D)} deep x {frac(H)} high; body (between caps) {frac(BODY_L)}")
    print(f"groove: {frac(G0)} from the wall, {frac(GW)} wide, {frac(GD)} deep; front lip {frac(LIP_W)} wide")
    print("parts:")
    for n, q, t, w, l in parts():
        print(f"  {n}: {q} x {frac(t)} x {frac(w)} x {frac(l)}")
    print(f"inside cavity {frac(INNER_H)} high; hanging cleat long point {frac(HANG_BOT_Y)} up from the underside; "
          f"wall cleat spans {frac(WALL_BOT_Y)} .. {frac(WALL_TOP_Y + CLEAT_T)}")
    for n, h, t in FRAMES:
        lean, lift = frame_lean(h, t)
        print(f"  frame {n} (h {h:g}, t {t:g}): lean {lean:.1f} deg, front corner lift {lift:.2f} in")
    bf = board_feet()
    print(f"net {bf:.1f} bd ft of 4/4 (rough); buy {bf * 1.2:.1f} with 20% waste (cherry, 6 in+ wide boards)")
    print(f"weight about {weight_lb():.1f} lb (est.); design load {DESIGN_LOAD:g} lb of frames")
    print("wrote 3 SVGs to", os.path.normpath(out))


if __name__ == "__main__":
    main()
