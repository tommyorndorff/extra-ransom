#!/usr/bin/env python3
"""SVG drawings for the Cherry Photo Mantle (shallow wall shelf with a brass rail on small wooden brackets).

Usage: python3 tools/woodworking/photo_ledge_drawings.py
Writes public/static/woodworking/photo-ledge-{section-rod,rod,front-rod}.svg and
prints the derived numbers the plan page quotes (parts, rod and bracket geometry,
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

# ---- brass rail on wooden brackets (chosen) ------------------------------------
ROD_D = 0.375          # solid brass rod, 3/8
ROD_X = 3.0            # rod centre, out from the wall (leaves 1 in of flat top in front of it)
ROD_Y = 0.5            # rod centre above the top face
HOLE_D = 25 / 64       # drilled hole: 3/8 rod plus 1/64 slip fit
BR_X0, BR_D = 2.5, 1.0 # bracket back face and front-to-back depth (out from the wall)
BR_L, BR_H = 1.0, 1.0  # bracket length along the rail and height above the top face
BR_N = 4               # brackets, evenly spaced; the end ones sit BR_END in from the end caps
BR_END = 0.5
ROD_E = 15e6           # brass modulus, psi (est.)
ROD_PUSH = 5.0         # lb of sideways push from a leaning frame, at mid-span (est.)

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

DOM_5 = (5 / 25.4, 19 / 25.4)     # 5 x 30 Domino: 5 mm thick, about 19 mm wide

# ---- derived ----------------------------------------------------------------------
BODY_L = L - 2 * CAP_T                 # top, front, bottom run between the end caps
TOP_W = D                          # long point of the miter
FRONT_H = H                        # long point of the miter
BOTTOM_W = D - T                   # bottom butts the inside of the front, flush at the wall
LIP_W = D - (BR_X0 + BR_D)         # flat top in front of the brackets
BR_LEFT = [CAP_T + BR_END + i * (BODY_L - 2 * BR_END - BR_L) / (BR_N - 1) for i in range(BR_N)]   # left face of each bracket
ROD_LEN = BR_LEFT[-1] + BR_L - BR_LEFT[0]       # rod runs flush with the outer faces of the end brackets
BR_SPAN = (BODY_L - 2 * BR_END - BR_L) / (BR_N - 1) - BR_L   # clear rod between brackets
ROD_R = ROD_D / 2
ROD_DEFL = ROD_PUSH * BR_SPAN ** 3 / (48 * ROD_E * math.pi * ROD_D ** 4 / 64)     # point load at mid-span, ends fixed-ish (simply supported: upper bound)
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
  .metal{fill:#d6b25e;stroke:#6b5217;stroke-width:1.2}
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
    assert BR_X0 + BR_D <= D - 0.4, "bracket too close to the front edge"
    assert ROD_X - HOLE_D / 2 - BR_X0 >= 0.25 and BR_X0 + BR_D - ROD_X - HOLE_D / 2 >= 0.25, "bracket wall behind or in front of the hole under 1/4 in"
    assert ROD_Y - HOLE_D / 2 >= 0.25 and BR_H - ROD_Y - HOLE_D / 2 >= 0.25, "bracket wall above or below the hole under 1/4 in"
    assert ROD_DEFL < 0.05, f"rod flexes {ROD_DEFL:.3f} in between brackets"
    assert WALL_BOT_Y >= T + 0.125, "wall cleat must clear the bottom board by 1/8 in"
    assert WALL_H > CLEAT_T and HANG_H > CLEAT_T, "cleat must be taller than it is thick"
    assert WALL_L < BODY_L, "wall cleat must hide behind the mantle"
    assert 2 * T + 0.5 <= D, "box must have a cavity"
    # Domino 5x30 mortise in the end of the 3/4 top / front / bottom leaves wood either side
    assert (T - DOM_5[0]) / 2 >= 0.25, "mortise leaves less than 1/4 in each side"
    assert CAP_T - 15 / 25.4 >= 0.3, "end cap too thin for a 5x30 Domino mortise"
    for n, h, t in FRAMES:
        r = rod_seat(h, t)
        assert 3 <= r["lean"] <= 25, f"{n} frame leans {r['lean']:.1f} degrees"
        assert r["F"][0] <= D - 0.4, f"{n} frame's front-bottom corner at {r['F'][0]:.2f} is too near the front edge"
        assert r["B"][0] >= 0.5, f"{n} frame's back-bottom corner is too close to the wall"
        assert r["F"][1] < ROD_Y - HOLE_D / 2, f"{n} frame's front corner would hit the underside of the rod"


def rod_seat(h, t, stop="rod"):
    """A frame (height h, thickness t, square bottom, top-back corner on the wall) standing on the flat top,
    pushed forward until its front face meets the brass rod (stop='rod': the face is tangent to the rod circle)
    or a bracket's back face (stop='bracket': its front-bottom corner touches x = BR_X0).
    Returns lean (deg), B (back-bottom corner), F (front-bottom corner) as (x, height above the top face), and
    lift = how far the frame must be raised before its front face clears the rod top (or bracket top)."""
    best = None
    for k in range(50, 3000):
        th = math.radians(k / 100)
        bx = h * math.sin(th)                         # back-bottom corner on the flat top, with the top-back corner on the wall
        fx, fy = bx + t * math.cos(th), t * math.sin(th)
        if stop == "rod":
            err = abs((ROD_X - fx) * math.cos(th) + (ROD_Y - fy) * math.sin(th) - ROD_R)   # rod centre distance to the front face
        else:
            err = abs(fx - BR_X0)
        if best is None or err < best[0]:
            best = (err, k / 100, (bx, 0.0), (fx, fy))
    top = ROD_Y + ROD_R if stop == "rod" else BR_H
    return {"lean": best[1], "B": best[2], "F": best[3], "lift": top - best[3][1]}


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


def bracket_parts():
    return [("Bracket", BR_N, BR_D, BR_H, BR_L)]


def board_feet():
    net = sum(q * 1.0 * w * l / 144 for _, q, t, w, l in parts())      # 4/4 rough
    return net


def weight_lb():
    vol = sum(q * t * w * l for _, q, t, w, l in parts()) + BR_N * BR_L * BR_D * BR_H   # brackets; the rod is about 0.4 lb more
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
    d = Drawing(1120, int((H + 1.2 + BR_H) * s) + 190, 330, 115 + (H + BR_H) * s, s=s)
    d.text(20, 26, f"Cross-section at mid-length — 1 in = {s} px", "h", "start")
    ground = 0
    # wall
    d.rect(-0.9, -H - BR_H - 0.6, 0, 0.6, "wall")
    top, front, bottom = box_polys()
    # box boards
    for poly, cls in ((top, "wood"), (front, "wood"), (bottom, "wood")):
        d.poly([(x, Y(y)) for x, y in poly], cls)
    # a bracket (cut through its middle) and the brass rod in it
    d.poly([(x, Y(y)) for x, y in [(BR_X0, H), (BR_X0 + BR_D, H), (BR_X0 + BR_D, H + BR_H), (BR_X0, H + BR_H)]], "cleat")
    d.add(f'<circle class="metal" cx="{d.x(ROD_X):.1f}" cy="{d.y(Y(H + ROD_Y)):.1f}" r="{ROD_R * s:.1f}"/>')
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
    d.dim_h(0, BR_X0, d.y(Y(H + BR_H)) - 30, f"{frac(BR_X0)}", pyo=d.y(Y(H + BR_H)))
    d.dim_h(BR_X0, BR_X0 + BR_D, d.y(Y(H + BR_H)) - 30, f"bracket {frac(BR_D)}", pyo=d.y(Y(H + BR_H)))
    d.dim_h(BR_X0 + BR_D, D, d.y(Y(H + BR_H)) - 30, f"{frac(LIP_W)}", pyo=d.y(Y(H + BR_H)))
    d.dim_v_text(Y(H), Y(H + BR_H), d.x(BR_X0) - 12, f"{frac(BR_H)}", pxo=d.x(BR_X0), side="left")
    d.leader(d.x(ROD_X), d.y(Y(H + ROD_Y)), d.x(D) + 110, d.y(Y(H)) + 120,
             f"{frac(ROD_D)} brass rod, {frac(ROD_Y)} above the top", "start")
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
    d.save(path, "Cross-section of the photo mantle: mitered top and front, bottom, French cleat, and the brass rail on its wooden bracket", EXTRA)


def groove(path):
    s = 150
    y_lo, y_hi = HANG_BOT_Y - 0.15, H + 1.9
    d = Drawing(1000, int((y_hi - y_lo) * s) + 260, 90, 80 + y_hi * s, s=s)
    d.text(20, 26, f"Brass rail detail with a 5 × 7 frame on the wall — 1 in = {s} px", "h", "start")
    d.rect(-0.5, -y_hi, 0, -y_lo, "wall")
    d.poly([(0, Y(H - T)), (0, Y(H)), (D, Y(H)), (D - T, Y(H - T))], "wood")
    d.poly([(D - T, Y(H - T)), (D, Y(H)), (D, Y(y_lo)), (D - T, Y(y_lo))], "wood")
    d.line(D - T, Y(H - T), D, Y(H), "mit")
    d.poly([(x, Y(y)) for x, y in hang_cleat()], "cleat")
    # a bracket, drawn dashed behind the section plane (the section is between brackets)
    d.add(f'<rect class="hid" x="{d.x(BR_X0):.1f}" y="{d.y(Y(H + BR_H)):.1f}" width="{BR_D * s:.1f}" height="{BR_H * s:.1f}" fill="none"/>')
    d.add(f'<circle class="metal" cx="{d.x(ROD_X):.1f}" cy="{d.y(Y(H + ROD_Y)):.1f}" r="{ROD_R * s:.1f}"/>')
    name, h, t = FRAMES[0]
    r = rod_seat(h, t)
    lean = r["lean"]
    th = math.radians(lean)
    B = (r["B"][0], H + r["B"][1])
    F = (r["F"][0], H + r["F"][1])
    FT = (F[0] - h * math.sin(th), F[1] + h * math.cos(th))
    BT = (B[0] - h * math.sin(th), B[1] + h * math.cos(th))
    ycut = y_hi - 0.1
    def at(p, q, yc):
        k = (yc - p[1]) / (q[1] - p[1])
        return (p[0] + (q[0] - p[0]) * k, yc)
    F2, B2 = at(F, FT, ycut), at(B, BT, ycut)
    d.poly([(x, Y(y)) for x, y in (B, F, F2, B2)], "frame")
    d.add(f'<text class="n" x="{d.x(F2[0]) + 14:.1f}" y="{d.y(Y(ycut)) + 28:.1f}" text-anchor="start">'
          f'frame continues up to the wall (lean {lean:.1f}°)</text>')
    yy = d.y(Y(y_lo)) - 5
    d.dim_h(0, BR_X0, yy, f"{frac(BR_X0)}", pyo=d.y(Y(H)))
    d.dim_h(BR_X0, BR_X0 + BR_D, yy, f"bracket {frac(BR_D)}", pyo=d.y(Y(H)))
    d.dim_h(BR_X0 + BR_D, D, yy, f"{frac(LIP_W)}", pyo=d.y(Y(H)))
    rb = rod_seat(h, t, "bracket")
    for lab, (px, py) in {"A": (B[0] + 0.12, B[1] - 0.18), "B": (ROD_X + 0.45, H + ROD_Y + 0.1),
                          "C": (BR_X0 + BR_D / 2, H + BR_H + 0.2), "D": (BT[0] + 0.25, ycut - 0.2)}.items():
        d.add(f'<text class="h" x="{d.x(px):.1f}" y="{d.y(Y(py)):.1f}" text-anchor="middle" fill="#b0452b">{lab}</text>')
    ly = d.y(Y(y_lo)) + 50
    notes = [
        f"A  the frame stands on the flat top on its back-bottom corner, {r['B'][0]:.2f}″ off the wall, leaning {lean:.1f}° (a {name} frame).",
        f"B  its front face leans against the {frac(ROD_D)} brass rod, which stops it. To get out it must be lifted {r['lift']:.2f}″ to clear the rod top.",
        f"C  the bracket (dashed, behind the cut) is 1″ high and 1″ long, with a {frac(HOLE_D)} hole; where a frame meets a bracket instead, it lifts {rb['lift']:.2f}″ to clear it.",
        f"D  the frame's top edge touches the wall. The rest of the top is flat: books, vases and candles go anywhere.",
    ]
    for k, tx in enumerate(notes):
        d.text(24, ly + 20 * k, tx, "n", "start")
    d.save(path, "Brass rail detail: a 5 by 7 photo frame leaning on the wall with its front face against a brass rod", EXTRA)


def front(path):
    s = 18
    d = Drawing(1000, 400, 70, 90 + BR_H * s, s=s)
    d.text(20, 26, f"Front elevation, plan and wall cleat — 1 in = {s} px", "h", "start")
    # --- front elevation
    d.rect(0, 0, L, H, "wood")
    d.rect(0, 0, CAP_T, H, "face")
    d.rect(L - CAP_T, 0, L, H, "face")
    d.text(d.x(L / 2), d.y(H / 2) + 4, "front board (mitered to the top)", "n")
    for bl in BR_LEFT:
        d.rect(bl, -BR_H, bl + BR_L, 0, "cleat")
    d.add(f'<rect class="metal" x="{d.x(BR_LEFT[0]):.1f}" y="{d.y(-ROD_Y) - ROD_R * s:.1f}" width="{ROD_LEN * s:.1f}" height="{ROD_D * s:.1f}"/>')
    d.text(d.x(L / 2), d.y(-BR_H) - 4, f"{frac(ROD_D)} brass rod, {frac(ROD_LEN)} long, on {BR_N} brackets {BR_LEFT[1]-BR_LEFT[0]:.2f}″ apart", "n")
    d.text(d.x(CAP_T / 2), d.y(H) + 14, "cap", "n")
    d.text(d.x(L - CAP_T / 2), d.y(H) + 14, "cap", "n")
    # dominos at the caps (hidden), 5x30: two in the top, two in the front, one in the bottom
    for x0 in (T - 0.0,):
        pass
    d.dim_h(0, L, d.y(-BR_H) - 28, f"{frac(L)} overall", pyo=d.y(0))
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
    for bl in BR_LEFT:
        pd.rect(bl, BR_X0, bl + BR_L, BR_X0 + BR_D, "cleat")
    pd.add(f'<rect class="metal" x="{pd.x(BR_LEFT[0]):.1f}" y="{pd.y(ROD_X) - ROD_R * s:.1f}" width="{ROD_LEN * s:.1f}" height="{ROD_D * s:.1f}"/>')
    pd.text(pd.x(L / 2), pd.y(1.5) + 4, "flat top: nothing cut into it; the rod and brackets are the only features", "n")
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
    section(os.path.join(out, "photo-ledge-section-rod.svg"))
    groove(os.path.join(out, "photo-ledge-rod.svg"))
    front(os.path.join(out, "photo-ledge-front-rod.svg"))
    print(f"overall {frac(L)} x {frac(D)} deep x {frac(H)} high; body (between caps) {frac(BODY_L)}")
    print(f"rod: {frac(ROD_D)} brass, centre {frac(ROD_X)} from the wall and {frac(ROD_Y)} above the top, length {frac(ROD_LEN)}; "
          f"{BR_N} brackets {frac(BR_L)} long x {frac(BR_D)} deep x {frac(BR_H)} high at x={BR_X0:g}, left faces at {', '.join(f'{b:.2f}' for b in BR_LEFT)}; "
          f"clear rod span {BR_SPAN:.2f}; mid-span flex under {ROD_PUSH:g} lb {ROD_DEFL:.3f} in; front flat {frac(LIP_W)}")
    print("parts:")
    for n, q, t, w, l in parts():
        print(f"  {n}: {q} x {frac(t)} x {frac(w)} x {frac(l)}")
    print(f"inside cavity {frac(INNER_H)} high; hanging cleat long point {frac(HANG_BOT_Y)} up from the underside; "
          f"wall cleat spans {frac(WALL_BOT_Y)} .. {frac(WALL_TOP_Y + CLEAT_T)}")
    for n, h, t in FRAMES:
        r = rod_seat(h, t)
        rb = rod_seat(h, t, "bracket")
        print(f"  frame {n} (h {h:g}, t {t:g}): lean {r['lean']:.1f} deg, B x {r['B'][0]:.2f}, F ({r['F'][0]:.2f}, {r['F'][1]:.2f}), lift over rod {r['lift']:.2f}; "
              f"against a bracket: lean {rb['lean']:.1f}, lift {rb['lift']:.2f}")
    bf = board_feet()
    print(f"net {bf:.1f} bd ft of 4/4 (rough); buy {bf * 1.2:.1f} with 20% waste (cherry, 6 in+ wide boards)")
    print(f"weight about {weight_lb():.1f} lb (est.); design load {DESIGN_LOAD:g} lb of frames")
    print("wrote 3 SVGs to", os.path.normpath(out))


if __name__ == "__main__":
    main()
