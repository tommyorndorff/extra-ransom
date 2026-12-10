#!/usr/bin/env python3
"""Drawings for a palo santo, tea light and stick-incense stand: a cherry base with an ash
dish, a tea-light pocket and a turned brass incense holder, and a bent 1/8" brass-rod cradle
that holds a palo santo stick above the tea light.

The cradle is ONE rod: legs into the base at the left, two rails 3/8" apart on centre, and
an upturned loop at the right that the stick's end rests against, over the flame. Every
bend wraps a 1/4" steel dowel pin in the printed jig
(public/static/woodworking-3d/generate_incense_jig_stls.py), so every inside radius is 1/8".

Usage: python3 tools/woodworking/incense_stand_drawings.py
Writes public/static/woodworking/incense-stand-*.svg and prints the numbers the page quotes.
Coordinates, inches: x along the base from its left end, y across (+ toward the front),
z up from the base's top face.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import Drawing
from water_filter_stand_drawings import Iso, frac, shade

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- base (chosen) -------------------------------------------------------------------
BASE_L, BASE_W, BASE_T = 11.0, 3.5, 1.0
CORNER_R = 0.5          # plan-view corner radius
ROUNDOVER = 0.25        # top edges
CHERRY = 0.0203         # lb per cubic inch

# ---- the cradle (chosen) -------------------------------------------------------------
ROD_D = 0.125           # 1/8" C260 brass rod
PIN_D = 0.25            # 1/4" steel dowel pins in the jig: the bend formers
LEG_X = 0.75            # leg centreline from the base's left end
LEG_DEPTH = 0.75        # legs sit this deep (to full diameter) in #29 (0.136") holes
RAIL_TOP = 4.0          # top of the rails above the base (trim the legs to lower it)
LOOP_RISE = 1.25        # loop's outside top above the rails' top
LOOP_X = 6.5            # upturn centreline: just past the flame, so the stick's end is over it

# ---- tea light (stated: ~38 mm x 16 mm, heights vary 16-24 mm; measure yours) ---------
TL_X = 6.0
TL_D, TL_H = 1.5, 0.63
POCKET_D, POCKET_DEPTH = 1.625, 0.375   # 1-5/8" Forstner; the cup stands about 1/4" proud
FLAME = 1.0             # flame tip above the wax (est.)

# ---- ash dish (chosen) ---------------------------------------------------------------
DISH_X, DISH_L, DISH_W, DISH_DEPTH = 2.9375, 3.0, 2.25, 0.375

# ---- brass incense holder, turned (chosen) -------------------------------------------
HOLDER_X = 10.25
HOLDER_D, HOLDER_H = 0.625, 0.3125       # dome from 5/8" brass rod
TENON_D, TENON_L = 0.1875, 0.25
HOLE_D, HOLE_DEPTH, TILT = 0.09375, 0.25, 12.0     # 3/32" hole, leaning 12 deg toward the dish end
CORE_MIN = 1.5 / 25.4    # thinnest bamboo core assumed; the stick can lean further by the play in the hole

# ---- what it holds (est.) ------------------------------------------------------------
PS_L, PS_W = 4.0, 0.5   # palo santo stick (sellers list 3-1/2 to 4-1/2" x 1/4 to 1/2")
PS_MIN_W = 0.375         # narrowest stick to use: anything narrower can drop between the rails
INC_L, INC_BARE = 9.0, 2.0   # bamboo-core stick incense: length, bare handle

# ---- derived -------------------------------------------------------------------------
RC = PIN_D / 2 + ROD_D / 2               # bend centreline radius
SPACE = 2 * RC                           # rails on centre (the loop round the pin sets it)
RAIL_Z = RAIL_TOP - ROD_D / 2            # rail centreline
U = LOOP_RISE                            # loop top above the rails, centreline to centreline
RAIL = LOOP_X - LEG_X                    # leg to upturn, centrelines
LEG_LEN = RAIL_Z + LEG_DEPTH             # leg centreline, rail centre to its end
SEGS = [("loop (half)", math.pi * RC / 2, "arc"), ("upturn", U - 2 * RC, "line"),
        ("bend 2", math.pi * RC / 2, "arc"), ("rail", RAIL - 2 * RC, "line"),
        ("bend 3", math.pi * RC / 2, "arc"), ("leg", LEG_LEN - RC, "line")]
HALF = sum(s[1] for s in SEGS)
L_DEV = 2 * HALF                         # developed length, centreline
L_CUT = math.ceil((L_DEV + 0.125) * 4) / 4   # cut a little long; trim the legs after bending
JIG_VPIN = U - 2 * RC                    # vertical pin behind the nose pin, centres
JIG_BACK = RAIL - RC - ROD_D / 2         # deck's back face behind the nose pin's centre
PS_X1 = LOOP_X - ROD_D / 2               # stick's end against the loop
PS_X0 = PS_X1 - PS_L
WAX_Z = -POCKET_DEPTH + TL_H - 0.05
FLAME_TIP = WAX_Z + FLAME
INC_TOP = (HOLDER_X - INC_L * math.sin(math.radians(TILT)), HOLDER_H + INC_L * math.cos(math.radians(TILT)))
ASH = (HOLDER_X - INC_L * math.sin(math.radians(TILT)), HOLDER_X - INC_BARE * math.sin(math.radians(TILT)))
PLAY = math.degrees(math.atan((HOLE_D - CORE_MIN) / HOLE_DEPTH))
ASH_WORST = HOLDER_X - INC_L * math.sin(math.radians(TILT + PLAY))

BRASS, BRASS_DK, WOOD = "#d4a94a", "#6b4e14", "#c98b57"
EXTRA = """
<style>
  .brass{fill:#e0b85a;stroke:#6b4e14;stroke-width:1.1}
  .steel{fill:#d5dadf;stroke:#4b5560;stroke-width:1.1}
  .dish{fill:#d8b48a;stroke:#4a3320;stroke-width:1}
  .pocket{fill:#c9a273;stroke:#4a3320;stroke-width:1}
  .flame{fill:#f6b74a;stroke:#c0532b;stroke-width:.8}
  .stick{fill:#ead1a2;stroke:#7a5a2a;stroke-width:1.1}
  .ghost{fill:none;stroke:#b08d3a;stroke-width:1.3;stroke-dasharray:5 3}
  .print{fill:#d6e6f3;stroke:#2f5d84;stroke-width:1.2}
  .printcut{fill:#ffffff;stroke:#2f5d84;stroke-width:1}
  .pin{fill:#9aa4ad;stroke:#2d3338;stroke-width:1.1}
  .ash{fill:none;stroke:#888;stroke-width:1;stroke-dasharray:2 2}
  .arr{fill:none;stroke:#b03a2e;stroke-width:1.6}
  .red{font:600 12px 'Helvetica Neue',Arial,sans-serif;fill:#b03a2e}
</style>
<defs>
  <marker id="r" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L8,4 L0,8 z" fill="#b03a2e"/>
  </marker>
</defs>
"""


# ======================================================================================
# geometry
def cradle_3d(n=10):
    """Sampled centreline of the cradle, front leg's end to back leg's end."""
    pts = []

    def line(a, b):
        pts.append(a)
        pts.append(b)

    def arc(c, plane, a0, a1):
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            if plane == "xz":
                pts.append((c[0] + RC * math.cos(a), c[1], c[2] + RC * math.sin(a)))
            else:
                pts.append((c[0], c[1] + RC * math.cos(a), c[2] + RC * math.sin(a)))
    y = RC
    pts.append((LEG_X, y, -LEG_DEPTH))
    line((LEG_X, y, 0.0), (LEG_X, y, RAIL_Z - RC))
    arc((LEG_X + RC, y, RAIL_Z - RC), "xz", math.pi, math.pi / 2)
    line((LEG_X + RC, y, RAIL_Z), (LOOP_X - RC, y, RAIL_Z))
    arc((LOOP_X - RC, y, RAIL_Z + RC), "xz", -math.pi / 2, 0)
    line((LOOP_X, y, RAIL_Z + RC), (LOOP_X, y, RAIL_Z + U - RC))
    half = pts[:]
    arc((LOOP_X, 0, RAIL_Z + U - RC), "yz", 0, math.pi)
    pts += [(x, -yy, z) for x, yy, z in reversed(half)]
    return pts


def path_d(pts):
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)


def rod(d, pts_px, w, dashed=False):
    """A rod drawn as a stroked centreline: dark edge, brass core."""
    p = path_d(pts_px)
    dash = ' stroke-dasharray="5 3"' if dashed else ""
    d.add(f'<path d="{p}" fill="none" stroke="{BRASS_DK}" stroke-width="{w + 2:.1f}" stroke-linejoin="round"{dash}/>')
    if not dashed:
        d.add(f'<path d="{p}" fill="none" stroke="#e7c25e" stroke-width="{max(w - 1.2, 1):.1f}" stroke-linejoin="round"/>')


def rounded_rect(d, x0, y0, x1, y1, r, cls):
    d.add(f'<rect class="{cls}" x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" rx="{r:.1f}"/>')


def base_profile(px, pz, s, x0, x1):
    """Side profile of the base (top edges rounded over), pixel polygon."""
    r = ROUNDOVER
    pts = [(px(x0), pz(-BASE_T)), (px(x1), pz(-BASE_T))]
    for i in range(9):
        a = i * math.pi / 2 / 8
        pts.append((px(x1 - r + r * math.cos(a)), pz(-r + r * math.sin(a))))
    for i in range(9):
        a = math.pi / 2 + i * math.pi / 2 / 8
        pts.append((px(x0 + r + r * math.cos(a)), pz(-r + r * math.sin(a))))
    return pts


def poly_px(d, pts, cls):
    d.add(f'<polygon class="{cls}" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')


def flame(d, cx, zb, zt, px, pz):
    w = 0.14
    x, yb, yt = px(cx), pz(zb), pz(zt)
    hw = w * (px(1) - px(0))
    d.add(f'<path class="flame" d="M{x:.1f},{yt:.1f} C{x + hw:.1f},{(yt + yb) / 2:.1f} {x + hw * 1.3:.1f},{yb - hw:.1f} {x:.1f},{yb:.1f} '
          f'C{x - hw * 1.3:.1f},{yb - hw:.1f} {x - hw:.1f},{(yt + yb) / 2:.1f} {x:.1f},{yt:.1f} Z"/>')


# ======================================================================================
def plan(path):
    s = 56
    d = Drawing(800, 500, 70, 125, s=s)
    px = d.x
    py = lambda v: d.y(v + BASE_W / 2)
    d.text(400, 28, "Plan — base and cradle from above (cradle shown dashed)", "h")
    rounded_rect(d, px(0), py(-BASE_W / 2), px(BASE_L), py(BASE_W / 2), CORNER_R * s, "wood")
    d.add(f'<rect fill="none" stroke="#b89670" stroke-width=".8" x="{px(ROUNDOVER):.1f}" y="{py(-BASE_W / 2 + ROUNDOVER):.1f}" '
          f'width="{(BASE_L - 2 * ROUNDOVER) * s:.1f}" height="{(BASE_W - 2 * ROUNDOVER) * s:.1f}" rx="{(CORNER_R - ROUNDOVER) * s:.1f}"/>')
    d.add(f'<ellipse class="dish" cx="{px(DISH_X):.1f}" cy="{py(0):.1f}" rx="{DISH_L / 2 * s:.1f}" ry="{DISH_W / 2 * s:.1f}"/>')
    d.add(f'<ellipse fill="#c79f72" stroke="none" cx="{px(DISH_X):.1f}" cy="{py(0):.1f}" rx="{DISH_L / 2 * s * .55:.1f}" ry="{DISH_W / 2 * s * .55:.1f}"/>')
    d.add(f'<circle class="pocket" cx="{px(TL_X):.1f}" cy="{py(0):.1f}" r="{POCKET_D / 2 * s:.1f}"/>')
    d.add(f'<circle class="steel" cx="{px(TL_X):.1f}" cy="{py(0):.1f}" r="{TL_D / 2 * s:.1f}"/>')
    d.add(f'<circle fill="#fbfaf5" stroke="#aab" stroke-width=".8" cx="{px(TL_X):.1f}" cy="{py(0):.1f}" r="{(TL_D / 2 - .06) * s:.1f}"/>')
    d.add(f'<circle fill="#333" cx="{px(TL_X):.1f}" cy="{py(0):.1f}" r="2.5"/>')
    for yy in (RC, -RC):
        d.add(f'<circle fill="#5a3b26" cx="{px(LEG_X):.1f}" cy="{py(yy):.1f}" r="{0.0643 * s:.1f}"/>')
    d.add(f'<circle class="brass" cx="{px(HOLDER_X):.1f}" cy="{py(0):.1f}" r="{HOLDER_D / 2 * s:.1f}"/>')
    d.add(f'<circle fill="#3a2a10" cx="{px(HOLDER_X):.1f}" cy="{py(0):.1f}" r="{HOLE_D / 2 * s:.1f}"/>')
    d.add(f'<line class="arr" x1="{px(HOLDER_X - 0.3):.1f}" y1="{py(0):.1f}" x2="{px(HOLDER_X - 0.95):.1f}" y2="{py(0):.1f}" marker-end="url(#r)"/>')
    # cradle, dashed (it is above the base)
    pts = [(px(x), py(y)) for x, y, z in cradle_3d() if z > -0.01]
    d.add(f'<path d="{path_d(pts)}" class="ghost"/>')
    # labels
    d.leader(px(DISH_X - 0.6), py(0.3), px(1.0), py(2.35), f"Ash dish {frac(DISH_L)} × {frac(DISH_W)} oval, {frac(DISH_DEPTH)} deep", "start")
    d.leader(px(TL_X + 0.55), py(0.55), px(6.6), py(2.35), f"Tea-light pocket {frac(POCKET_D)} Ø × {frac(POCKET_DEPTH)} deep", "start")
    d.leader(px(LEG_X), py(-RC), px(0.1), py(-2.25), f"Leg holes, #29 drill, {frac(LEG_DEPTH)} deep, {frac(SPACE)} on centre", "start")
    d.leader(px(HOLDER_X), py(-HOLDER_D / 2), px(8.0), py(-2.25), "Brass incense holder", "start")
    d.text(px(HOLDER_X - 0.62), py(0) - 13, f"leans {TILT:.0f}°", "red")
    d.leader(px(5.0), py(-RC), px(5.3), py(-2.25), "Cradle rails above", "start")
    # dimensions
    yb = py(BASE_W / 2)
    d.dim_h(0, BASE_L, py(-BASE_W / 2) - 62, frac(BASE_L), pyo=py(-BASE_W / 2))
    d.dim_v(0, BASE_W, px(0) - 26, frac(BASE_W), pxo=px(0))
    for i, (x, lab) in enumerate([(LEG_X, frac(LEG_X)), (DISH_X, frac(DISH_X)), (TL_X, frac(TL_X)), (HOLDER_X, frac(HOLDER_X))]):
        row = yb + 70 + 22 * i
        d.dim_h(0, x, row, lab, pyo=yb)
        d.add(f'<line class="ext" x1="{px(x):.1f}" y1="{row:.1f}" x2="{px(x):.1f}" y2="{py(0):.1f}"/>')
    d.text(px(0), yb + 70 + 22 * 3 + 26, "Centres measured from the left end.", "n", "start")
    d.save(path, "Plan of the incense stand base: ash dish, tea-light pocket, leg holes and brass holder", EXTRA)


def elevation(path):
    s = 56
    zt = 590.0
    d = Drawing(1020, 700, 60, zt, s=s)     # d.y(v) takes v = -z
    px = d.x
    pz = lambda z: zt - z * s
    d.text(360, 28, "Front elevation", "h")
    poly_px(d, base_profile(px, pz, s, 0, BASE_L), "wood")
    # hidden: dish, pocket, holes
    a, b = DISH_X - DISH_L / 2, DISH_X + DISH_L / 2
    pts = [(px(a + (b - a) * i / 20), pz(-DISH_DEPTH * math.sin(math.pi * i / 20))) for i in range(21)]
    d.add(f'<path d="{path_d(pts)}" class="hid"/>')
    d.add(f'<path d="M{px(TL_X - POCKET_D / 2):.1f},{pz(0):.1f} L{px(TL_X - POCKET_D / 2):.1f},{pz(-POCKET_DEPTH):.1f} '
          f'L{px(TL_X + POCKET_D / 2):.1f},{pz(-POCKET_DEPTH):.1f} L{px(TL_X + POCKET_D / 2):.1f},{pz(0):.1f}" class="hid"/>')
    d.add(f'<path d="M{px(HOLDER_X - TENON_D / 2):.1f},{pz(0):.1f} L{px(HOLDER_X - TENON_D / 2):.1f},{pz(-TENON_L):.1f} '
          f'L{px(HOLDER_X + TENON_D / 2):.1f},{pz(-TENON_L):.1f} L{px(HOLDER_X + TENON_D / 2):.1f},{pz(0):.1f}" class="hid"/>')
    # tea light and flame
    d.rect(TL_X - TL_D / 2, 0, TL_X + TL_D / 2, 0, "steel")
    d.add(f'<rect class="steel" x="{px(TL_X - TL_D / 2):.1f}" y="{pz(WAX_Z + .05):.1f}" width="{TL_D * s:.1f}" height="{(WAX_Z + .05) * s:.1f}"/>')
    d.add(f'<line stroke="#222" stroke-width="1.4" x1="{px(TL_X):.1f}" y1="{pz(WAX_Z):.1f}" x2="{px(TL_X):.1f}" y2="{pz(WAX_Z + .18):.1f}"/>')
    flame(d, TL_X, WAX_Z + 0.12, FLAME_TIP, px, pz)
    # incense holder (dome) and stick
    hx, hr = px(HOLDER_X), HOLDER_D / 2 * s
    d.add(f'<path class="brass" d="M{hx - hr:.1f},{pz(0):.1f} A{hr:.1f},{HOLDER_H * s:.1f} 0 0 1 {hx + hr:.1f},{pz(0):.1f} Z"/>')
    t = math.radians(TILT)
    x0, z0 = HOLDER_X - 0.04, HOLDER_H - 0.05
    xb, zb = x0 - INC_BARE * math.sin(t), z0 + INC_BARE * math.cos(t)
    xe, ze = x0 - INC_L * math.sin(t), z0 + INC_L * math.cos(t)
    d.add(f'<line stroke="#b88a4a" stroke-width="2" x1="{px(x0):.1f}" y1="{pz(z0):.1f}" x2="{px(xb):.1f}" y2="{pz(zb):.1f}"/>')
    d.add(f'<line stroke="#7b3f2a" stroke-width="4" stroke-linecap="round" x1="{px(xb):.1f}" y1="{pz(zb):.1f}" x2="{px(xe):.1f}" y2="{pz(ze):.1f}"/>')
    d.add(f'<path class="ash" d="M{px(ASH[0]):.1f},{pz(0) - 4:.1f} L{px(ASH[0]):.1f},{pz(0) - 12:.1f} L{px(ASH[1]):.1f},{pz(0) - 12:.1f} L{px(ASH[1]):.1f},{pz(0) - 4:.1f}"/>')
    d.text(px((ASH[0] + ASH[1]) / 2), pz(0) - 17, "ash falls here", "n")
    d.leader(px(xe + 0.2), pz(ze - 0.8), px(xe + 1.1), pz(ze - 0.6), f"stick incense, {frac(INC_L)} (est.)", "start")
    d.add(f'<path class="arr" d="M{px(HOLDER_X):.1f},{pz(HOLDER_H + 1.6):.1f} A{1.4 * s:.1f},{1.4 * s:.1f} 0 0 0 {px(HOLDER_X - 0.36):.1f},{pz(HOLDER_H + 1.55):.1f}" marker-end="url(#r)"/>')
    d.add(f'<line class="ext" x1="{px(HOLDER_X):.1f}" y1="{pz(HOLDER_H):.1f}" x2="{px(HOLDER_X):.1f}" y2="{pz(HOLDER_H + 1.9):.1f}"/>')
    d.text(px(HOLDER_X) + 6, pz(HOLDER_H + 1.75), f"{TILT:.0f}°", "red", "start")
    # cradle, front rail (the back one is behind it)
    pts3 = cradle_3d()
    above = [(px(x), pz(z)) for x, y, z in pts3[:len(pts3) // 2] if z >= 0]
    below = [(px(LEG_X), pz(0)), (px(LEG_X), pz(-LEG_DEPTH))]
    rod(d, below, ROD_D * s, dashed=True)
    rod(d, above, ROD_D * s)
    d.add(f'<line stroke="{BRASS_DK}" stroke-width="{ROD_D * s + 2:.1f}" x1="{px(LOOP_X):.1f}" y1="{pz(RAIL_Z + U - RC):.1f}" '
          f'x2="{px(LOOP_X):.1f}" y2="{pz(RAIL_Z + U + ROD_D / 2):.1f}"/>')
    d.add(f'<line stroke="#e7c25e" stroke-width="{ROD_D * s - 1.2:.1f}" x1="{px(LOOP_X):.1f}" y1="{pz(RAIL_Z + U - RC):.1f}" '
          f'x2="{px(LOOP_X):.1f}" y2="{pz(RAIL_Z + U + ROD_D / 2) + 1:.1f}"/>')
    # palo santo on the rails
    d.add(f'<rect class="stick" x="{px(PS_X0):.1f}" y="{pz(RAIL_TOP + PS_W):.1f}" width="{PS_L * s:.1f}" height="{PS_W * s:.1f}" rx="3"/>')
    d.text(px((PS_X0 + PS_X1) / 2), pz(RAIL_TOP + PS_W / 2) + 4, f"palo santo, ~{frac(PS_L)} × {frac(PS_W)}", "n")
    # dims
    xr = px(BASE_L) + 28
    d.dim_v(0, BASE_T, px(0) - 24, frac(BASE_T), pxo=px(0))
    d.dim_v(-RAIL_TOP, 0, px(LEG_X) - 30, f"{frac(RAIL_TOP)} rails' top", pxo=px(LEG_X))
    d.dim_v_text(-RAIL_TOP - LOOP_RISE, -RAIL_TOP, px(LOOP_X) + 34, frac(LOOP_RISE), pxo=px(LOOP_X))
    d.dim_v_text(-RAIL_TOP, -FLAME_TIP, px(TL_X) - 56, f"~{frac(RAIL_TOP - FLAME_TIP)}", pxo=px(TL_X), side="left")
    d.text(px(TL_X) - 62, pz((FLAME_TIP + RAIL_TOP) / 2) + 18, "flame to stick (est.)", "n", "end")
    d.dim_h(LEG_X, LOOP_X, pz(RAIL_TOP + LOOP_RISE) - 26, f"{frac(RAIL)} leg to loop, on centre", pyo=pz(RAIL_TOP + LOOP_RISE))
    d.dim_v_text(0, LEG_DEPTH, px(LEG_X) + 18, f"{frac(LEG_DEPTH)} in the hole", side="right")
    # end view of the cradle
    ox = 820
    pe = lambda y: ox + y * s
    d.text(ox, 28, "End view, from the right", "h")
    r = ROUNDOVER
    pts = [(pe(-BASE_W / 2), pz(-BASE_T)), (pe(BASE_W / 2), pz(-BASE_T))]
    for i in range(9):
        a = i * math.pi / 2 / 8
        pts.append((pe(BASE_W / 2 - r + r * math.cos(a)), pz(-r + r * math.sin(a))))
    for i in range(9):
        a = math.pi / 2 + i * math.pi / 2 / 8
        pts.append((pe(-BASE_W / 2 + r + r * math.cos(a)), pz(-r + r * math.sin(a))))
    poly_px(d, pts, "wood")
    d.add(f'<rect class="stick" x="{pe(-PS_W / 2):.1f}" y="{pz(RAIL_TOP + PS_W):.1f}" width="{PS_W * s:.1f}" height="{PS_W * s:.1f}" rx="2"/>')
    end = [(pe(y), pz(z)) for x, y, z in pts3 if abs(x - LOOP_X) < 1e-6 and z >= RAIL_Z + RC - 1e-6]
    for yy in (RC, -RC):
        rod(d, [(pe(yy), pz(0)), (pe(yy), pz(RAIL_Z + RC))], ROD_D * s)
        rod(d, [(pe(yy), pz(0)), (pe(yy), pz(-LEG_DEPTH))], ROD_D * s, dashed=True)
    rod(d, end, ROD_D * s)
    d.add(f'<path class="brass" d="M{pe(-HOLDER_D / 2):.1f},{pz(0):.1f} A{HOLDER_D / 2 * s:.1f},{HOLDER_H * s:.1f} 0 0 1 {pe(HOLDER_D / 2):.1f},{pz(0):.1f} Z"/>')
    d.add(f'<rect class="steel" x="{pe(-TL_D / 2):.1f}" y="{pz(WAX_Z + .05):.1f}" width="{TL_D * s:.1f}" height="{(WAX_Z + .05) * s:.1f}" opacity=".5"/>')
    yd = pz(RAIL_TOP + LOOP_RISE) - 22
    for yy, sg in ((-RC, -1), (RC, 1)):
        d.add(f'<line class="ext" x1="{pe(yy):.1f}" y1="{yd - 4:.1f}" x2="{pe(yy):.1f}" y2="{pz(RAIL_TOP + LOOP_RISE - .3):.1f}"/>')
        d.add(f'<line class="dim" x1="{pe(yy) + sg * 16:.1f}" y1="{yd:.1f}" x2="{pe(yy):.1f}" y2="{yd:.1f}" marker-end="url(#a)"/>')
    d.text(pe(RC) + 20, yd + 4, f"{frac(SPACE)} on centre", "t", "start")
    d.add(f'<line class="dim" x1="{pe(-BASE_W / 2):.1f}" y1="{pz(-BASE_T) + 26:.1f}" x2="{pe(BASE_W / 2):.1f}" y2="{pz(-BASE_T) + 26:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(ox, pz(-BASE_T) + 22, frac(BASE_W), "t")
    d.text(ox, pz(-BASE_T) + 52, f"{frac(SPACE - ROD_D)} gap between the rails; sticks {frac(PS_MIN_W)}+ wide", "n")
    d.text(ox, pz(-BASE_T) + 66, "(the incense stick is left off this view)", "n")
    d.save(path, "Front elevation and end view: the cradle's rails 4 inches above the base, its loop over the tea light, and the leaning incense stick", EXTRA)


def brass(path):
    """Developed rod with the bend positions, and the turned incense holder."""
    d = Drawing(900, 570, 40, 0, s=34)
    s = 34
    d.text(450, 28, "Cradle rod, laid out straight (one 1/8″ C260 brass rod)", "h")
    y0 = 120
    cx = 450
    px = lambda v: cx + v * s
    d.add(f'<line stroke="{BRASS_DK}" stroke-width="7" x1="{px(-HALF):.1f}" y1="{y0}" x2="{px(HALF):.1f}" y2="{y0}"/>')
    d.add(f'<line stroke="#e7c25e" stroke-width="4.5" x1="{px(-HALF):.1f}" y1="{y0}" x2="{px(HALF):.1f}" y2="{y0}"/>')
    pos = 0.0
    marks = []
    for name, L, kind in SEGS:
        a, b = pos, pos + L
        if kind == "arc":
            for sg in (1, -1):
                x0, x1 = sorted((px(sg * a), px(sg * b)))
                d.add(f'<rect x="{x0:.1f}" y="{y0 - 6}" width="{x1 - x0:.1f}" height="12" fill="#b03a2e" opacity=".55"/>')
        marks.append((name, a, b, kind))
        pos = b
    d.add(f'<line stroke="#b03a2e" stroke-width="1.5" x1="{px(0)}" y1="{y0 - 22}" x2="{px(0)}" y2="{y0 + 22}"/>')
    d.text(px(0), y0 - 30, "① loop 180°", "red")
    d.text(px(0), y0 + 44, "centre mark", "red")
    labels = {"loop (half)": "① loop 180°", "bend 2": "② 90°", "bend 3": "③ 90°"}
    for name, a, b, kind in marks:
        mid = (a + b) / 2
        if kind == "arc" and name != "loop (half)":
            for sg in (1, -1):
                d.text(px(sg * mid), y0 - 14, labels[name], "red")
        if kind == "line":
            lab = frac(b - a) if name == "upturn" else f"{name} {frac(b - a)}"
            d.text(px(mid), y0 + 26, lab, "n")
            d.text(px(-mid), y0 + 26, lab, "n")
    d.ox = cx
    d.dim_h(-HALF, HALF, y0 + 76, f"{frac(L_DEV)} developed (centreline); cut {frac(L_CUT)} and trim the legs after bending", pyo=y0 + 8)
    d.text(450, y0 + 112, "Bend order: ① the loop round the vertical pin, ② both loop-to-rail bends together, ③ both rail-to-leg bends together.", "n")
    d.text(450, y0 + 128, "The jig's stops set ② and ③. Red bands are the bends (inside radius 1/8″): mark them from the centre to anneal.", "n")
    # holder detail at 4:1
    k = 4 * 56
    hx, hz = 260, 450
    d.text(hx, 312, "Brass incense holder, 4:1", "h")
    r = HOLDER_D / 2 * k
    d.add(f'<path class="brass" d="M{hx - r:.1f},{hz:.1f} A{r:.1f},{HOLDER_H * k:.1f} 0 0 1 {hx + r:.1f},{hz:.1f} Z"/>')
    tr = TENON_D / 2 * k
    d.add(f'<rect class="brass" x="{hx - tr:.1f}" y="{hz:.1f}" width="{2 * tr:.1f}" height="{TENON_L * k:.1f}"/>')
    t = math.radians(TILT)
    top = (hx, hz - HOLDER_H * k)
    hw = HOLE_D / 2 * k
    nx, nz = math.cos(t), math.sin(t)
    p1 = (top[0] + nx * hw, top[1] + nz * hw)
    p2 = (top[0] - nx * hw, top[1] - nz * hw)
    L = HOLE_DEPTH * k
    # hole: runs down and to the right from the top (the stick above leans left)
    d1 = (math.sin(t), math.cos(t))
    c1 = (p1[0] + d1[0] * L, p1[1] + d1[1] * L)
    c2 = (p2[0] + d1[0] * L, p2[1] + d1[1] * L)
    d.add(f'<polygon fill="#fff" stroke="#3a2a10" stroke-width="1" stroke-dasharray="4 2" points="{p1[0]:.1f},{p1[1]:.1f} {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"/>')
    d.add(f'<line class="ext" x1="{hx - r - 12:.1f}" y1="{hz:.1f}" x2="{hx + r + 70:.1f}" y2="{hz:.1f}"/>')
    d.text(hx + r + 72, hz + 4, "base top", "n", "start")
    d.add(f'<line class="dim" x1="{hx - r:.1f}" y1="{hz - HOLDER_H * k - 22:.1f}" x2="{hx + r:.1f}" y2="{hz - HOLDER_H * k - 22:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(hx, hz - HOLDER_H * k - 28, f"{frac(HOLDER_D)} Ø dome", "t")
    d.add(f'<line class="dim" x1="{hx + r + 16:.1f}" y1="{hz:.1f}" x2="{hx + r + 16:.1f}" y2="{hz - HOLDER_H * k:.1f}" marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(hx + r + 22, hz - HOLDER_H * k / 2 + 4, frac(HOLDER_H), "t", "start")
    d.leader(hx + tr, hz + TENON_L * k * .6, hx + 95, hz + 52, f"tenon {frac(TENON_D)} Ø × {frac(TENON_L)}, press fit", "start")
    d.leader((p1[0] + c1[0]) / 2, (p1[1] + c1[1]) / 2, hx - 40, hz + 40, f"3/32″ hole, {frac(HOLE_DEPTH)} deep, {TILT:.0f}° off vertical", "end")
    d.text(hx, hz + 96, f"Turn from {frac(HOLDER_D)} brass rod (C360 is fine here: it is machined, not bent).", "n")
    # numbers box
    bx = 520
    lines = [f"Rod: {frac(ROD_D)} C260 brass, {frac(L_CUT)} cut (from a 36″ length)",
             f"Inside radius every bend: {frac(PIN_D / 2)} (round a {frac(PIN_D)} steel pin)",
             f"Rails {frac(SPACE)} apart on centre, {frac(SPACE - ROD_D)} gap",
             f"Upturn straight: {frac(U - 2 * RC)}; rail straight: {frac(RAIL - 2 * RC)}",
             f"Leg straight: {frac(LEG_LEN - RC)} (trim to {frac(RAIL_TOP + LEG_DEPTH)} below the rails' top)",
             f"Jig stops: vertical pin {frac(JIG_VPIN)}, back edge {frac(JIG_BACK)}",
             "behind the nose pin's centre (both derived)"]
    d.text(bx, 312, "Numbers", "h", "start")
    for i, ln in enumerate(lines):
        d.text(bx, 338 + 18 * i, ln, "n", "start")
    d.save(path, "The cradle rod laid out straight with its bends, and the turned brass incense holder", EXTRA)


def bending(path):
    """Jig schematic: the three bends. Units mm here (the jig is printed in mm)."""
    MM = 25.4
    k = 1.55
    d = Drawing(980, 830, 0, 0, s=1)
    d.text(490, 26, "Bending the cradle in the printed jig (schematic, mm)", "h")
    rc = RC * MM
    rod_d = ROD_D * MM
    pin_r = PIN_D / 2 * MM
    xb = -JIG_BACK * MM
    xv = -JIG_VPIN * MM
    zp = 4.70
    w = rod_d * k

    # ---------- panel 1: plan, wrap the loop ----------
    ox, oy = 420, 185
    k1 = 2.3
    P = lambda x, y: (ox + x * k1, oy + y * k1)
    d.text(250, 64, "① Loop: wrap the rod's centre round the vertical pin", "h")
    x0, y0 = P(xb, -19.05)
    x1, y1 = P(3, 19.05)
    d.add(f'<rect class="print" x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}"/>')
    for sg in (1, -1):
        a, b = P(xb, sg * rc - rod_d * .6), P(3, sg * rc + rod_d * .6)
        d.add(f'<rect fill="#fff" stroke="#2f5d84" stroke-width=".7" x="{a[0]:.1f}" y="{min(a[1], b[1]):.1f}" width="{b[0] - a[0]:.1f}" height="{abs(b[1] - a[1]):.1f}"/>')
        a, b = P(-12, sg * 12), P(10, sg * 19.05)
        d.add(f'<rect class="print" x="{a[0]:.1f}" y="{min(a[1], b[1]):.1f}" width="{b[0] - a[0]:.1f}" height="{abs(b[1] - a[1]):.1f}" opacity=".9"/>')
    a, b = P(-pin_r, -19.05), P(pin_r, 19.05)
    d.add(f'<rect class="ghost" x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}"/>')
    d.text(P(0, 0)[0] + 4, P(0, -21)[1], "nose pin out (dashed)", "n", "start")
    # straight rod before wrapping (ghost) and the wrapped hairpin
    ga, gb = P(xv + pin_r + rod_d / 2, -45), P(xv + pin_r + rod_d / 2, 45)
    d.add(f'<line class="ghost" x1="{ga[0]:.1f}" y1="{ga[1]:.1f}" x2="{gb[0]:.1f}" y2="{gb[1]:.1f}"/>')
    arc = [P(xv + rc * math.cos(a), rc * math.sin(a)) for a in [math.pi / 2 - i * math.pi / 16 for i in range(17)]]
    hp = [P(xb - 22, rc)] + arc + [P(xb - 22, -rc)]
    rod(d, hp, rod_d * k1)
    c = P(xv, 0)
    d.add(f'<circle class="pin" cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{pin_r * k1:.1f}"/>')
    for sg in (1, -1):
        s0, q, e = P(xv + 1, sg * 42), P(xv - 30, sg * 40), P(xv - 50, sg * (rc + 7))
        d.add(f'<path class="arr" d="M{s0[0]:.1f},{s0[1]:.1f} Q{q[0]:.1f},{q[1]:.1f} {e[0]:.1f},{e[1]:.1f}" marker-end="url(#r)"/>')
    d.text(P(xb, 0)[0] + 4, P(xb, 19.05)[1] + 16, "← legs run out the back", "n", "start")
    d.leader(c[0] - 2, c[1] - pin_r * k1, c[0] - 60, oy - 66, f"vertical pin ({frac(PIN_D)} × 1″ dowel)", "end")
    d.text(250, oy + 112, "Press both legs into the grooves: they come out parallel, 3/8″ apart.", "n", "start")
    d.text(250, oy + 128, "Lift the hairpin off and turn it end for end for ②.", "n", "start")

    # ---------- side-section helper ----------
    def section(ox, oy, title, loop_down=False, rail_len=None, bent=True):
        S = lambda x, z: (ox + x * k, oy - z * k)
        d.text(ox - 120, oy - 128, title, "h")
        # deck profile with back chamfer
        c = rod_d + 0.6
        zg = -1.9
        deck = [S(xb, -16), S(3, -16), S(3, 0), S(xb + c + 1.9, 0), S(xb, zg - c)]
        poly_px(d, deck, "print")
        # cheek (beyond the rods, dashed) and stop bar
        ch = [S(-12, -1), S(10, -1), S(10, zp + 22), S(-12, zp + 22)]
        d.add('<polygon class="ghost" style="stroke:#2f5d84" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in ch) + '"/>')
        tb = math.tan(math.radians(3))
        bar = [S(rc - rod_d / 2 - 12 * tb, zp + 12), S(rc - rod_d / 2 - 22 * tb, zp + 22),
               S(rc - rod_d / 2 - 22 * tb - 6, zp + 22), S(rc - rod_d / 2 - 12 * tb - 6, zp + 12)]
        poly_px(d, bar, "print")
        # vertical pin
        if not loop_down:
            a, b = S(xv - pin_r, -14), S(xv + pin_r, 9.5)
            d.add(f'<rect class="pin" x="{a[0]:.1f}" y="{b[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{a[1] - b[1]:.1f}"/>')
        zr = zg + rod_d / 2
        R = zp - zr
        # the rod
        arcb = [S(R * math.sin(a), zp - R * math.cos(a)) for a in [i * math.pi / 2 / 10 for i in range(11)]]
        free = 70
        if not loop_down:
            back = [S(xv - rc - 0.0, zr)]
        else:
            # upturn hanging down at the back face, then the C bend
            cx_, cz_ = xb - rod_d / 2 + rc, zr - rc
            hang = [S(cx_ - rc, zr - rc - 22.2)]
            arcc = [S(cx_ - rc * math.cos(a), cz_ + rc * math.sin(a)) for a in [i * math.pi / 2 / 10 for i in range(11)]]
            back = hang + arcc
        if bent:
            pts = back + [S(0, zr)] + arcb + [S(R, zp + free)]
            ghost = [S(0, zr), S(free, zr)]
            d.add(f'<path class="ghost" d="{path_d(ghost)}"/>')
            rod(d, pts, w)
            # sleeve on the legs
            a, b = S(R - 7, zp + 34), S(R + 7, zp + 34 + 50 * .6)
            d.add(f'<rect class="print" x="{a[0]:.1f}" y="{b[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{a[1] - b[1]:.1f}" rx="2"/>')
            d.text(a[0] - 6, (a[1] + b[1]) / 2 + 4, "sleeve", "n", "end")
            d.add(f'<path class="arr" d="M{S(free * .8, zr + 3)[0]:.1f},{S(free * .8, zr + 3)[1]:.1f} A{free * .7 * k:.1f},{free * .7 * k:.1f} 0 0 0 {S(8, zp + free * .72)[0]:.1f},{S(8, zp + free * .72)[1]:.1f}" marker-end="url(#r)"/>')
        c0 = S(0, zp)
        d.add(f'<circle class="pin" cx="{c0[0]:.1f}" cy="{c0[1]:.1f}" r="{pin_r * k:.1f}"/>')
        return S

    S2 = section(560, 500, "② Loop-to-rail bends: legs under the nose pin, loop on the vertical pin")
    d.leader(*S2(0, zp + 3), S2(-60, 40)[0], S2(-60, 40)[1], "nose pin (1/4″ × 1-1/2″ dowel)", "end")
    d.leader(*S2(xv, 9), S2(-75, 25)[0], S2(-75, 25)[1], "loop hooked on the vertical pin", "end")
    d.leader(*S2(1, zp + 17), S2(30, 12)[0], S2(30, 12)[1], "stop bar: 3° overbend", "start")
    d.text(S2(xb, 0)[0], S2(xb, -16)[1] + 22, f"vertical pin {JIG_VPIN * MM:.1f} mm behind the nose pin (centres)", "n", "start")

    S3 = section(560, 735, "③ Rail-to-leg bends: rails in the grooves, upturn hanging off the back", loop_down=True)
    d.leader(*S3(xb - 2, -22), S3(xb - 20, -22)[0], S3(xb - 20, -22)[1], "upturn butts on the back face", "end")
    d.text(S3(xb, 0)[0] + 20, S3(xb, -16)[1] + 22, f"back face {JIG_BACK * MM:.1f} mm behind the nose pin's centre", "n", "start")

    # ---------- panel 4: notes ----------
    tx = 640
    notes = ["Before you start:",
             "• Cut the rod " + frac(L_CUT) + " long; mark its centre.",
             "• Anneal the bend zones (marked from the centre):",
             "  heat to a dull red, let it cool.",
             "• Lift both rods together with the sleeve, its",
             "  lower end 1″ above the nose pin, to the bar.",
             "  Let go: they spring back to about 90°.",
             "  Check with a square; nudge by hand.",
             "After ③:",
             f"• Trim the legs to {frac(RAIL_TOP + LEG_DEPTH)} below the rails' top.",
             "• Push the nose pin out to free the part.",
             "• Lay each side flat: no twist; bends square?"]
    for i, ln in enumerate(notes):
        d.text(tx, 90 + 18 * i, ln, "h" if ln.endswith(":") and not ln.startswith("•") else "n", "start")
    d.save(path, "Bending sequence in the printed jig: the loop round the vertical pin, then both loop-to-rail bends, then both rail-to-leg bends", EXTRA)


def render(path):
    iso = Iso(760, 620, 180, 250, 44)
    # base
    iso.box(0, BASE_L, -BASE_W / 2, BASE_W / 2, -BASE_T, 0, WOOD, -100)

    def top_poly(pts, fill, key):
        def draw():
            s = " ".join(f"{a:.1f},{b:.1f}" for a, b in (iso.P(*q) for q in pts))
            return f'<polygon points="{s}" fill="{fill}" stroke="#3a2815" stroke-width=".9"/>'
        iso.items.append((key, draw))
    oval = lambda cx, a, b, z, f=1.0: [(cx + a * f * math.cos(t), b * f * math.sin(t), z) for t in [i * math.pi / 24 for i in range(48)]]
    top_poly(oval(DISH_X, DISH_L / 2, DISH_W / 2, 0), shade(WOOD, .82), -90)
    top_poly(oval(DISH_X, DISH_L / 2, DISH_W / 2, 0, .6), shade(WOOD, .72), -89)
    top_poly(oval(TL_X, POCKET_D / 2, POCKET_D / 2, 0), shade(WOOD, .6), -88)
    iso.cylinder(TL_X, 0, 0, WAX_Z + .05, TL_D / 2, "url(#steel)", -87)
    top_poly(oval(TL_X, TL_D / 2 - .07, TL_D / 2 - .07, WAX_Z + .04), "#fbf8ef", -86)

    def flame3d():
        x, yb = iso.P(TL_X, 0, WAX_Z + .1)
        _, yt = iso.P(TL_X, 0, FLAME_TIP)
        hw = 0.13 * iso.k
        return (f'<line x1="{x:.1f}" y1="{yb + 4:.1f}" x2="{x:.1f}" y2="{yb - 4:.1f}" stroke="#222" stroke-width="1.4"/>'
                f'<path d="M{x:.1f},{yt:.1f} C{x + hw:.1f},{(yt + yb) / 2:.1f} {x + hw * 1.3:.1f},{yb - hw:.1f} {x:.1f},{yb:.1f} '
                f'C{x - hw * 1.3:.1f},{yb - hw:.1f} {x - hw:.1f},{(yt + yb) / 2:.1f} {x:.1f},{yt:.1f} Z" fill="#f6b74a" stroke="#c0532b" stroke-width=".8"/>')
    iso.items.append((-85, flame3d))
    iso.cylinder(HOLDER_X, 0, 0, HOLDER_H * .5, HOLDER_D / 2, BRASS, -84, r_top=HOLDER_D / 2 * .55, stroke=BRASS_DK)

    def rod3d(pts, key, w=ROD_D * 44):
        def draw():
            p = path_d([iso.P(*q) for q in pts])
            return (f'<path d="{p}" fill="none" stroke="{BRASS_DK}" stroke-width="{w + 2:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'
                    f'<path d="{p}" fill="none" stroke="#e7c25e" stroke-width="{w - 1.5:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
        iso.items.append((key, draw))
    c3 = [q for q in cradle_3d() if q[2] >= 0]
    rod3d(c3, -80)
    iso.box(PS_X0, PS_X1, -PS_W / 2, PS_W / 2, RAIL_TOP, RAIL_TOP + PS_W, "#e3c48f", -70)
    rod3d([q for q in c3 if q[0] > LOOP_X - 1e-6], -60)
    t = math.radians(TILT)
    x0, z0 = HOLDER_X, HOLDER_H * .5
    xb, zb = x0 - INC_BARE * math.sin(t), z0 + INC_BARE * math.cos(t)
    xe, ze = x0 - INC_L * math.sin(t), z0 + INC_L * math.cos(t)

    def stick():
        a, b, c = iso.P(x0, 0, z0), iso.P(xb, 0, zb), iso.P(xe, 0, ze)
        return (f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#b88a4a" stroke-width="2"/>'
                f'<line x1="{b[0]:.1f}" y1="{b[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}" stroke="#7b3f2a" stroke-width="3.5" stroke-linecap="round"/>')
    iso.items.append((-50, stick))
    iso.save(path, "Concept view of the incense stand: cherry base, ash dish, tea light, brass cradle holding a palo santo stick, and a stick of incense",
             ["Concept rendering drawn from the plan dimensions, not a photograph.",
              "Cherry base, 1/8″ brass-rod cradle, turned brass incense holder."])


# ======================================================================================
def report():
    print(f"cradle: rails {frac(SPACE)} on centre (gap {frac(SPACE - ROD_D)}), top {frac(RAIL_TOP)} above the base, loop top {frac(RAIL_TOP + LOOP_RISE)}")
    print(f"   rail {frac(RAIL)} leg-to-loop; straights: upturn {frac(U - 2 * RC)}, rail {frac(RAIL - 2 * RC)}, leg {frac(LEG_LEN - RC)}")
    print(f"   developed {L_DEV:.3f} ({frac(L_DEV)}), cut {frac(L_CUT)}; trim legs to {frac(RAIL_TOP + LEG_DEPTH)} below the rails' top")
    pos = 0
    for name, L, kind in SEGS:
        print(f"      {name:<12} {pos:6.3f} -> {pos + L:6.3f}  ({kind})")
        pos += L
    print(f"   jig: vertical pin {JIG_VPIN:.4f} in ({JIG_VPIN * 25.4:.2f} mm), back face {JIG_BACK:.4f} in ({JIG_BACK * 25.4:.2f} mm)")
    print(f"stick: {PS_X0:.2f}-{PS_X1:.2f}, end {PS_X1 - TL_X:.2f} past the wick; flame tip {FLAME_TIP:.2f}, to the stick {RAIL_TOP - FLAME_TIP:.2f}")
    print(f"tea light: cup stands {TL_H - POCKET_DEPTH:.2f} proud; pocket {TL_X - POCKET_D / 2:.2f}-{TL_X + POCKET_D / 2:.2f}")
    print(f"dish {DISH_X - DISH_L / 2:.2f}-{DISH_X + DISH_L / 2:.2f}; incense ash falls {ASH[0]:.2f}-{ASH[1]:.2f} ({frac(ASH[0])}-{frac(ASH[1])}); stick top at x {INC_TOP[0]:.2f}, z {INC_TOP[1]:.2f}")
    print(f"   hole play {PLAY:.1f} deg for a {CORE_MIN * 25.4:.1f} mm core: worst-case ash from {ASH_WORST:.2f}; pocket ends {TL_X + POCKET_D / 2:.2f}")
    print(f"   hole bottom {HOLDER_H - HOLE_DEPTH * math.cos(math.radians(TILT)):.3f} above the shoulder (drill point ~0.03)")
    pos, zones = 0, []
    for name, L, kind in SEGS:
        if kind == "arc":
            zones.append(f"{name} {pos:.2f}-{pos + L:.2f}")
        pos += L
    print("   anneal zones from the centre mark (each side): " + ", ".join(zones))
    vol = BASE_L * BASE_W * BASE_T - math.pi * POCKET_D ** 2 / 4 * POCKET_DEPTH - math.pi * DISH_L * DISH_W / 4 * DISH_DEPTH * 0.6
    print(f"base weight about {vol * CHERRY:.2f} lb cherry; rod {L_CUT * math.pi * ROD_D ** 2 / 4 * 0.307 * 16:.2f} oz")


def main():
    os.makedirs(OUT, exist_ok=True)
    assert SPACE - ROD_D <= PS_MIN_W - 0.0625 + 1e-9, "rail gap too close to the narrowest stick: it could drop onto the flame"
    assert PS_X1 > TL_X and LOOP_X < TL_X + POCKET_D / 2, "the stick's end should sit over the flame"
    assert RAIL_TOP - FLAME_TIP >= 2.5, "stick too close to the flame"
    assert DISH_X - DISH_L / 2 - LEG_X >= 0.5 and TL_X - POCKET_D / 2 - (DISH_X + DISH_L / 2) >= 0.5, "dish crowds its neighbours"
    assert ASH[0] > TL_X + POCKET_D / 2 + 0.5 and ASH[1] < BASE_L - 0.5, "incense ash would miss the base or hit the tea light"
    assert ASH_WORST > TL_X + POCKET_D / 2 + 0.25, "a thin stick leaning in its hole would drop ash at the tea light"
    assert HOLE_DEPTH * math.cos(math.radians(TILT)) + 0.06 < HOLDER_H, "incense hole (with its drill point) breaks out under the dome"
    assert INC_TOP[0] > LOOP_X + 0.5, "incense stick would lean over the cradle"
    assert BASE_L - HOLDER_X >= 0.75
    assert BASE_T - max(POCKET_DEPTH, DISH_DEPTH, LEG_DEPTH) >= 0.25, "base too thin under a pocket or hole"
    assert U - 2 * RC > 0.5, "upturn too short to hold"
    w = lambda n: os.path.join(OUT, n)
    render(w("incense-stand-render.svg"))
    plan(w("incense-stand-plan.svg"))
    elevation(w("incense-stand-elevation.svg"))
    brass(w("incense-stand-brass.svg"))
    bending(w("incense-stand-bending.svg"))
    report()


if __name__ == "__main__":
    main()
