#!/usr/bin/env python3
"""Couch fly-tying table: a lift-off tray on folding X legs.

Usage: python3 tools/woodworking/fly_tying_table_drawings.py
Writes public/static/woodworking/fly-tying-table-{seated,plan,stand,fold,side}.svg and prints
the page's numbers. Inches. x = left to right, y = tyer to far side (0 = the tray's near
edge), z = up from the floor for the stand, from the tray's underside for the tray.
public/static/woodworking-3d/generate_fly_tying_table.py imports these constants.
"""
import math
import os
from modern_craftsman_drawings import Drawing, frac as _frac

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                   "public", "static", "woodworking")
MM = 1 / 25.4

# ---- tray (chosen) ----
W, D = 26.0, 16.0
T = 0.75                        # sides, front, back
PLY = 0.35                      # "3/8 in" Baltic birch (est.: measure yours)
GROOVE, FLOOR_Z, PLAY = 0.25, 0.25, 1 / 32
FRONT_H, BACK_H, SIDE_H = 1.125, 3.25, 4.25
SLOT = (5.75, 10.0, 2.5, 3.625)     # hand slot in each side: y0, y1, z0, z1
DECK_W, DECK_Z = 4.5, 2.5           # tool deck, underside height
CUP_HOLE, CUP_IN, CUP_Y = 3.25, 2.5, 13.0
HOLES_S = (0.5, 12.0, [W / 2 + 1.75 * (i - 3) for i in range(7)])
HOLES_L = (0.875, 14.0, [W / 2 + 3.0 * (i - 1.5) for i in range(4)])
MAG_D, MAG_T = 0.5, 0.125
MAG_FLOOR = [(20.0 + i, 3.0 + j) for j in (0, 1) for i in range(4)]
DOM_F = dict(t=4 * MM, w=17.5 * MM, side=12 * MM, other=12 * MM)    # 4x20
DOM_OFF = 5 / 16

# ---- X stand (chosen) ----
# Frame "near" has its top at the tyer's side and its feet at the far side; "far" is the
# other way round and sits inside it. Centrelines are (y at the floor, y at the top).
TRAY_Z = 26.0                   # tray underside above the floor
LEG_T, LEG_W = 0.75, 1.75
LEG_X, WASHER = 0.78, 1 / 16    # near frame's legs in from the tray's outside; gap at the pivot
LINE = {"near": (19.0, 2.0), "far": (1.0, 13.0)}
GLIDE = 0.125
RAIL_Y, RAIL_H = 1.25, 1.0      # top rails, level when open
PACK = 1.25                     # packer under the tray: lowers the far frame so it folds past the near rail
STR_T, STR_W, STR_Z = 0.75, 2.5, 6.5    # stretcher on the far face of the near frame; height of its middle
CLEAT_T, CLEAT_H, CLEAT_GAP, CLEAT_L = 0.5, 0.75, 1 / 32, 18.0
BOLT = 5 / 16
DOM_R = dict(t=5 * MM, w=19 * MM, side=12 * MM, other=20 * MM)      # 5x30, top rails into legs
# ---- the vise: a rotary on a base plate, from the owner's photo ----
BASE = (6.0, 6.0, 0.5)          # est.: the photo has no scale
BASE_AT = (10.0, 2.0)           # left and near corner on the tray
JAW_UP = 8.5                    # jaws above the base's underside, est. from the photo
# ---- couch and tyer (est., about 5 ft 10; measure yours) ----
COUCH_GAP, COUCH_EDGE, SEAT_Z = 2.0, -1.5, 18.0     # sitting forward on the edge (stated)
SIT_Z = 17.0                    # cushion squashed
HIP, KNEE, THIGH_R = (-6.5, 21.2), (10.5, 20.8), 2.8
# ---- weights and loads (est.) ----
CHERRY, BIRCH = 35 / 1728, 42 / 1728
VISE_LB, LEAN_LB = 5.0, 25.0

IN_W = W - 2 * T
FLOOR_W, FLOOR_D = IN_W + 2 * (GROOVE - PLAY), D - 2 * T + 2 * (GROOVE - PLAY)
FLOOR_TOP = FLOOR_Z + PLY
DECK_Y, DECK_TOP, DECK_L = D - T - DECK_W, DECK_Z + PLY, IN_W + 2 * (GROOVE - PLAY)
CUP_X = [T + CUP_IN, W - T - CUP_IN]
TOP = {"near": TRAY_Z + FLOOR_Z, "far": TRAY_Z + FLOOR_Z - PACK}   # leg tops, under the tray floor


def slope(n):
    """dy/dz of a frame's centreline."""
    return (LINE[n][1] - LINE[n][0]) / (TOP[n] - GLIDE)


def line_y(n, z): return LINE[n][0] + slope(n) * (z - GLIDE)
def tilt(n): return math.degrees(math.atan(abs(slope(n))))
def half_y(n): return LEG_W / 2 * math.hypot(1, slope(n))      # half a leg's width, measured level


def pivot():
    a, b = slope("near"), slope("far")
    z = GLIDE + (LINE["far"][0] - LINE["near"][0]) / (a - b)
    return line_y("near", z), z


def leg(n):
    """(y, z) outline of a leg, both ends cut level."""
    h, (y0, y1) = half_y(n), LINE[n]
    return [(y0 - h, GLIDE), (y0 + h, GLIDE), (y1 + h, TOP[n]), (y1 - h, TOP[n])]


def leg_len(n):
    """Blank length, long point to long point."""
    c = math.cos(math.radians(tilt(n)))
    return (TOP[n] - GLIDE) / c + LEG_W * math.tan(math.radians(tilt(n)))


def rail(n):
    """(y0, z0, y1, z1) of a top rail: level, its top flush with the legs."""
    y = line_y(n, TOP[n] - RAIL_H / 2)
    return y - RAIL_Y / 2, TOP[n] - RAIL_H, y + RAIL_Y / 2, TOP[n]


def stretcher():
    """(y, z) outline, lying on the far face of the near frame's legs."""
    m = slope("near")
    u = (m / math.hypot(1, m), 1 / math.hypot(1, m))        # up the leg
    v = (u[1], -u[0])                                       # square to it, away from the tyer
    c = (line_y("near", STR_Z), STR_Z)
    return [(c[0] + u[0] * a + v[0] * b, c[1] + u[1] * a + v[1] * b)
            for a, b in ((-STR_W / 2, LEG_W / 2), (STR_W / 2, LEG_W / 2),
                         (STR_W / 2, LEG_W / 2 + STR_T), (-STR_W / 2, LEG_W / 2 + STR_T))]


X_IN = LEG_X + LEG_T + WASHER                   # far frame's outside face
NEAR_L, FAR_L = W - 2 * (LEG_X + LEG_T), W - 2 * (X_IN + LEG_T)     # top rails
STR_L = W - 2 * LEG_X
LEG_GAP = FAR_L


def cleats():
    """(y0, y1, z0, z1) under the tray: a pair holds each rail, the far pair below the packer."""
    out = []
    for n in LINE:
        y0, _, y1, z1 = rail(n)
        out += [(y0 - CLEAT_GAP - CLEAT_T, y0 - CLEAT_GAP, z1 - CLEAT_H, z1),
                (y1 + CLEAT_GAP, y1 + CLEAT_GAP + CLEAT_T, z1 - CLEAT_H, z1)]
    return out


def packer():
    """Covers the far legs' tops and both of the far rail's cleats."""
    h, c = half_y("far"), cleats()[2:]
    return (min(LINE["far"][1] - h, c[0][0]) - .05, max(LINE["far"][1] + h, c[1][1]) + .05,
            TOP["far"], TRAY_Z + FLOOR_Z)


def frac(v):
    s = _frac(v)
    w = int(math.floor(round(v * 16) / 16))
    return f"{w} {s[len(str(w)):]}" if w and "/" in s else s


def side_profile(n=14):
    """(y, z) outline of a tray side: low for the wrists, up to the hand slot, down to the back."""
    def ease(y0, z0, y1, z1):
        return [(y0 + (y1 - y0) * i / n,
                 z0 + (z1 - z0) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(n + 1)]
    return ([(0, 0), (0, FRONT_H)] + ease(2.5, FRONT_H, 5.0, SIDE_H)
            + ease(10.75, SIDE_H, 12.75, BACK_H) + [(D, BACK_H), (D, 0)])


def side_height(y):
    p = side_profile()[1:-1]
    for (a, za), (b, zb) in zip(p, p[1:]):
        if a <= y <= b and b > a:
            return za + (zb - za) * (y - a) / (b - a)
    return 0


def weights():
    pr = side_profile()
    area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pr, pr[1:] + pr[:1]))) / 2
    area -= (SLOT[1] - SLOT[0]) * (SLOT[3] - SLOT[2])
    cherry = 2 * area * T + IN_W * T * (FRONT_H + BACK_H)
    holes = (2 * CUP_HOLE ** 2 + sum(d * d * len(x) for d, _, x in (HOLES_S, HOLES_L))) * math.pi / 4
    tray = cherry * CHERRY + PLY * (FLOOR_W * FLOOR_D + DECK_L * DECK_W - holes) * BIRCH
    (_, _), (a0, a1, b0, b1) = pivot(), packer()
    tray += CHERRY * ((a1 - a0) * (b1 - b0) * (FAR_L + 2 * LEG_T) + 4 * CLEAT_T * CLEAT_H * CLEAT_L)
    v = sum(2 * LEG_T * LEG_W * (leg_len(n) - .5) for n in LINE)
    v += RAIL_Y * RAIL_H * (NEAR_L + FAR_L) + STR_T * STR_W * STR_L
    stand = CHERRY * v + .3         # bolts and straps
    return tray, stand


def check():
    def need(ok, msg):
        if not ok:
            raise SystemExit("CHECK FAILED: " + msg)
    # tray
    need(DECK_Y - BASE_AT[1] - BASE[1] >= 1, "vise base runs into the tool deck")
    need(BASE_AT[1] >= T, "vise base sits on the front")
    need(side_height(DECK_Y) > DECK_TOP + .25 and BACK_H > DECK_TOP + .25, "deck has no lip")
    need(SLOT[2] > FLOOR_TOP + 1.25, "no room for fingers over the floor")
    need(SLOT[1] - SLOT[0] >= 4 and SLOT[3] - SLOT[2] >= 1, "hand slot too small")
    for y in SLOT[:2]:
        need(side_height(y) - SLOT[3] >= .6, "thin wood over the hand slot")
    need(CUP_IN - CUP_HOLE / 2 >= .5 and DECK_W / 2 - CUP_HOLE / 2 >= .5, "thin ply at a cup hole")
    hs = [(x, CUP_Y, CUP_HOLE) for x in CUP_X] + [(x, y, d) for d, y, xs in (HOLES_S, HOLES_L) for x in xs]
    for i, a in enumerate(hs):
        need(a[1] - a[2] / 2 - DECK_Y > .5 and D - T - a[1] - a[2] / 2 > .5, "hole too near a deck edge")
        for b in hs[i + 1:]:
            need(math.dist(a[:2], b[:2]) - (a[2] + b[2]) / 2 > .45, "deck holes too close")
    need(PLY - MAG_T >= .18, "magnet breaks through the floor")
    need(min(x for x, _ in MAG_FLOOR) - BASE_AT[0] - BASE[0] > 1.5, "magnets too near the steel base")
    need(T - GROOVE - (DOM_OFF + DOM_F["t"] / 2) >= .08, "front mortise meets the floor groove")
    need((FRONT_H - DOM_F["w"]) / 2 >= .15 and T - DOM_F["side"] >= .25, "front Domino too big")
    # the tyer, sitting forward on the couch's edge
    py, pz = pivot()
    need(min(y for n in LINE for y, _ in leg(n)) >= COUCH_EDGE + .5, "near feet hit the couch")
    gap = rail("near")[1] - (HIP[1] + THIGH_R)
    need(gap >= 1.0, "near rail sits on the thighs")
    y0, z0, y1, _ = rail("far")
    knee = min(math.hypot(y - KNEE[0], z - KNEE[1]) for y, z in
               ((y0, z0), (y0 - CLEAT_GAP - CLEAT_T, TOP["far"] - CLEAT_H))) - THIGH_R
    need(knee >= .6, "knees hit the far rail")
    st = stretcher()
    shin = 11.5 + 2.1               # front of the shin, low down
    need(min(y for y, _ in st) - shin >= 1, "shins hit the stretcher")
    need(min(z for _, z in st) >= 5, "no room for feet under the stretcher")
    need(LEG_GAP >= 20.5, "too narrow between the legs")
    # the tray on the legs
    need(LINE["near"][1] - half_y("near") >= T, "near legs hit the tray's front")
    need(packer()[1] <= D - T, "packer runs into the tray's back")
    need(min(c[0] for c in cleats()) >= T, "cleat hits the tray's front")
    need(CLEAT_L <= LEG_GAP - 2 * 1.25, "no room for the straps beside the cleats")
    need(LEG_X >= T, "legs hit the tray's sides")
    need(RAIL_H / 2 - DOM_R["t"] / 2 >= .3 and T - DOM_R["side"] >= .25, "rail Domino too big")
    # strength: 25 lb on one near corner, all of it on one leg
    m = LEAN_LB * max(abs(LINE[n][1] - py) for n in LINE)
    sec = LEG_T * (LEG_W ** 3 - BOLT ** 3) / (6 * LEG_W)
    psi = m / sec
    spread = m / (min(TOP.values()) - pz)
    need(psi < 1200, "leg too thin at the bolt")
    need(spread / (CLEAT_H * 1) < 300, "cleat overloaded")
    tray, stand = weights()
    all_lb = tray + stand + VISE_LB
    cg = (tray * 8.5 + VISE_LB * 5 + stand * 9.5) / all_lb
    near = LINE["far"][0] - half_y("far")       # near edge of the near feet
    jaw = TRAY_Z + FLOOR_TOP + JAW_UP
    side_tug = all_lb * (W / 2 - LEG_X) / jaw
    need(near <= 0.25, "leaning on the near edge tips it")
    edge = LINE["near"][1] - half_y("near")     # the loose tray rocks here
    hold = (tray * 8.5 + VISE_LB * 5 - (tray + VISE_LB) * edge) / edge
    need(hold > 1.5 * LEAN_LB, "the tray tips off the legs")
    need(side_tug > 5, "tips sideways too easily")
    b44 = (2 * 4.5 * (D + 1) + (IN_W + 1) * (FRONT_H + BACK_H + .5)
           + sum(2 * 2.0 * (leg_len(n) + 1) for n in LINE) + 2.75 * (STR_L + 1)) / 144
    b64 = 1.5 * (1.5 * (NEAR_L + FAR_L + 2) + (packer()[1] - packer()[0] + .25) * (FAR_L + 2 * LEG_T + 1)) / 144
    print(f"tray floor {FLOOR_W:.2f} x {FLOOR_D:.2f}; deck {DECK_L:.2f} x {DECK_W}; inside {IN_W}; work floor {DECK_Y - T:.2f} deep")
    for n in LINE:
        c = math.cos(math.radians(tilt(n)))
        print(f"{n}: leg {leg_len(n):.2f} long point to long point, ends cut {tilt(n):.1f} deg, bolt {(pz - GLIDE) / c:.2f} up the centreline from the foot, feet y {leg(n)[0][0]:.2f} to {leg(n)[1][0]:.2f}, top z {TOP[n]}")
    print(f"rails {NEAR_L:.2f} near, {FAR_L:.2f} far; stretcher {STR_L:.2f}; pivot at y {py:.2f}, z {pz:.2f}; packer {packer()[1] - packer()[0]:.2f} x {FAR_L + 2 * LEG_T:.2f} x {PACK}")
    print(f"between the legs {LEG_GAP:.2f}; rail over the thighs {gap:.2f}; knee to far rail {knee:.2f}; feet under the stretcher {min(z for _, z in st):.2f}; stands {leg('near')[1][0] - leg('far')[0][0]:.1f} deep")
    print(f"work surface {TRAY_Z + FLOOR_TOP:.2f}, jaws about {jaw:.1f} off the floor")
    print(f"tray {tray:.1f} lb, stand {stand:.1f} lb; with the vise {all_lb:.0f}")
    print(f"{LEAN_LB:.0f} lb on one near corner: {psi:.0f} psi in a leg, {spread:.0f} lb on a cleat; press on the near edge to rock the tray off {hold:.0f} lb; side tug to tip at the jaws {side_tug:.0f} lb")
    print(f"rough cherry before waste: 4/4 {b44:.1f} bf, 6/4 {b64:.1f} bf")
    print("folded {:.2f} thick x {:.2f} long".format(*fold_size()))
    print("checks passed")


CSS = """<style>.steel{fill:#cfd6dc;stroke:#4c5963;stroke-width:1.2}.ghost{fill:#e3e9ee;fill-opacity:.8;stroke:#5a6671;stroke-width:1.1}
.ply{fill:#f4e7cb;stroke:#4a3320;stroke-width:1.2}.hole{fill:#fff;stroke:#4a3320;stroke-width:1.2}.couch{fill:#dfe4dc;stroke:#8a9585;stroke-width:1.2}
.body{stroke:#c3cedb;stroke-linecap:round;stroke-linejoin:round;fill:none}</style>"""


def circ(d, x, y, dia, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(x):.1f}" cy="{d.y(y):.1f}" r="{dia / 2 * d.s:.1f}"/>')


def save(d, name, title):
    d.save(os.path.join(OUT, f"fly-tying-table-{name}.svg"), title, CSS)


def frames(d, tx=lambda p: p):
    """Both frames from the left; tx moves points (used for the folded view)."""
    P = lambda pts, c: d.poly([(y, -z) for y, z in map(tx, pts)], c)
    box = lambda b: [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]
    return P, box


def draw_stand(d, Z):
    P, box = frames(d)
    P(box(rail("far")), "face"); P(leg("far"), "leg"); P(stretcher(), "face"); P(box(rail("near")), "face"); P(leg("near"), "wood")
    y, z = pivot()
    circ(d, y, Z(z), .6, "steel")
    a, b, c, e = packer()
    d.rect(a, Z(e), b, Z(c), "face")
    for y0, y1, z0, z1 in cleats():
        d.rect(y0, Z(z1), y1, Z(z0), "pull")


def seated():
    s = 13
    d = Drawing(900, 830, 430, 760, s=s)
    Z = lambda z: -z
    R = lambda y0, z0, y1, z1, c: d.rect(y0, Z(z1), y1, Z(z0), c)
    d.text(450, 28, "Side view: sitting forward on the edge of the couch", "h")
    R(-29, COUCH_GAP, COUCH_EDGE, SEAT_Z - 5, "couch"); R(-29, SEAT_Z - 5, COUCH_EDGE, SIT_Z + .4, "couch")
    d.poly([(-31, Z(COUCH_GAP)), (-32.5, Z(34)), (-27, Z(34)), (-24, Z(SIT_Z)), (-24, Z(COUCH_GAP))], "couch")
    for y in (-28, COUCH_EDGE - 3):
        R(y, 0, y + 1.5, COUCH_GAP, "couch")

    def limb(pts, r, color="#c3cedb"):
        d.add(f'<polyline class="body" style="stroke:{color}" stroke-width="{2 * r * s:.0f}" points="'
              + " ".join(f"{d.x(a):.1f},{d.y(Z(b)):.1f}" for a, b in pts) + '"/>')
    limb([HIP, (-6.5, 38.5)], 4.3); limb([HIP, KNEE], THIGH_R); limb([KNEE, (11.5, 4)], 2.1)
    limb([(11, 2.3), (17, 1.9)], 1.5)
    d.add(f'<ellipse cx="{d.x(-5.3):.1f}" cy="{d.y(Z(48)):.1f}" rx="{3.7 * s:.0f}" ry="{4.5 * s:.0f}" fill="#c3cedb"/>')
    draw_stand(d, Z)
    d.poly([(y, Z(TRAY_Z + z)) for y, z in side_profile()], "face")
    f = TRAY_Z + FLOOR_TOP
    by, jaw = BASE_AT[1], f + JAW_UP
    R(by, f, by + BASE[1], f + BASE[2], "ghost"); R(by + 2.8, f + .5, by + 3.2, jaw + .6, "ghost")
    circ(d, by + 3, Z(jaw + .4), 1.1, "ghost")
    limb([(-6.6, 38), (-4.6, 28.4), (by + 1.6, jaw - .2)], 1.5, "#aebccc")
    d.line(-2, Z(47.8), by + 2.6, Z(jaw + .4), "hid")
    d.line(-30, 0, 34, 0, "floor")
    d.leader(d.x(by + 3.5), d.y(Z(jaw + .4)), d.x(14), d.y(Z(39)), f"hook about {jaw:.0f}″ up: at your chest, not your lap")
    d.leader(d.x(14), d.y(Z(TRAY_Z + 2)), d.x(19.5), d.y(Z(31)), "tray lifts off")
    d.leader(d.x(rail("far")[2] + .5), d.y(Z(TOP["far"] - .5)), d.x(19.5), d.y(Z(24)), "cleats stop the legs spreading")
    d.leader(d.x(pivot()[0]), d.y(Z(pivot()[1])), d.x(19.5), d.y(Z(17)), "pivot bolt, each side")
    d.leader(d.x(stretcher()[2][0]), d.y(Z(STR_Z)), d.x(19.5), d.y(Z(9)), "stretcher, over your toes")
    d.text(d.x(-15), d.y(Z(8)), "couch", "n")
    d.dim_v(Z(TRAY_Z), 0, d.x(33), f"{frac(TRAY_Z)} to the tray", d.x(D), left=False)
    d.dim_h(leg("far")[0][0], leg("near")[1][0], d.y(0) + 26, frac(leg("near")[1][0] - leg("far")[0][0]), d.y(0), below=True)
    save(d, "seated", "Side view of the fly-tying table over a seated person's lap")


def plan():
    s = 28
    d = Drawing(960, 610, 110, 100, s=s)
    Y = lambda y: D - y
    R = lambda x0, y0, x1, y1, c: d.rect(x0, Y(y1), x1, Y(y0), c)
    d.text(480, 26, "Tray from above: you sit at the bottom edge", "h")
    R(T, T, W - T, D - T, "ply")
    for x in (0, W - T):
        R(x, 0, x + T, D, "wood")
    R(T, 0, W - T, T, "wood"); R(T, D - T, W - T, D, "wood"); R(T, DECK_Y, W - T, D - T, "face")
    for x in CUP_X:
        circ(d, x, Y(CUP_Y), CUP_HOLE, "hole"); d.text(d.x(x), d.y(Y(CUP_Y)) + 4, "cup", "n")
    for dia, y, xs in (HOLES_S, HOLES_L):
        for x in xs:
            circ(d, x, Y(y), dia, "hole")
    for x, y in MAG_FLOOR:
        circ(d, x, Y(y), MAG_D, "steel")
    bx, by = BASE_AT
    R(bx, by, bx + BASE[0], by + BASE[1], "ghost")
    circ(d, bx + 1, Y(by + 3), .9, "steel")
    d.poly([(bx + 1, Y(by + 3.2)), (bx + 3.4, Y(by + 3.1)), (bx + 3.4, Y(by + 2.9)), (bx + 1, Y(by + 2.8))], "steel")
    d.text(d.x(bx + 3.2), d.y(Y(by + 1.2)), "your vise, on liner", "n")
    R(-.2, 8, 1.1, 9.8, "ghost")
    d.text(d.x(3.1), d.y(Y(8.8)), "light clip", "n")
    d.text(d.x(5.2), d.y(Y(4.2)), "materials", "n")
    d.text(d.x(21.5), d.y(Y(1.9)), "hook patch: 8 magnets", "n")
    d.text(d.x(W / 2), d.y(Y(12.85)), "tools ½″", "n"); d.text(d.x(W / 2), d.y(Y(14.7)), "bobbins ⅞″", "n")
    d.dim_h(0, W, 58, frac(W), 95)
    d.dim_h(0, CUP_X[0], 84, frac(CUP_X[0]), 95)
    d.dim_v(0, D, 60, frac(D), 105)
    for a, b in ((T, DECK_Y), (DECK_Y, D - T)):
        d.dim_v(Y(b), Y(a), d.x(W) + 28, frac(b - a), d.x(W) + 3, left=False)
    d.text(480, 585, f"Inches. Floor {frac(FLOOR_W)} × {frac(FLOOR_D)}; deck {frac(DECK_L)} × {frac(DECK_W)}. Vise base drawn 6″ × 6″ (est.).", "n")
    save(d, "plan", "Plan of the fly-tying tray")


def stand():
    s = 15
    d = Drawing(980, 590, 110, 480, s=s)
    Z = lambda z: -z
    d.text(490, 28, "The X stand, open: side, and from where you sit", "h")
    draw_stand(d, Z)
    d.line(-2, 0, 22, 0, "floor")
    y, z = pivot()
    d.dim_v(Z(TOP["near"]), 0, d.x(-2.2), frac(TOP["near"]), d.x(LINE["near"][1] - 1))
    d.dim_v(Z(z), 0, d.x(22), f"{frac(z)} to the bolt", d.x(y + .4), left=False)
    d.dim_h(LINE["near"][1], LINE["far"][1], d.y(Z(TOP["near"])) - 16, f"{frac(LINE['far'][1] - LINE['near'][1])} leg centers", d.y(Z(TOP["near"])))
    d.dim_h(LINE["far"][0], LINE["near"][0], d.y(0) + 24, f"{frac(LINE['near'][0] - LINE['far'][0])} leg centers", d.y(0), below=True)
    d.text(d.x(1.2), d.y(Z(12)), f"{tilt('far'):.0f}° off plumb", "n"); d.text(d.x(18.6), d.y(Z(11.3)), f"{tilt('near'):.0f}° off plumb", "n")
    o = 29
    R = lambda x0, z0, x1, z1, c: d.rect(o + x0, Z(z1), o + x1, Z(z0), c)
    a, b, c = LEG_X, LEG_X + LEG_T, X_IN
    _, z0, _, z1 = rail("far"); R(c + LEG_T, z0, W - c - LEG_T, z1, "face")
    st = [q for _, q in stretcher()]
    R(a, min(st), W - a, max(st), "face")
    for x in (c, W - c - LEG_T):
        R(x, GLIDE, x + LEG_T, TOP["far"], "leg")
    for x in (a, W - b):
        R(x, GLIDE, x + LEG_T, TOP["near"], "wood")
    _, z0, _, z1 = rail("near"); R(b, z0, W - b, z1, "face")
    for x in (b, W - b):
        m = 1 if x == b else -1
        R(min(x - m * DOM_R["side"], x + m * DOM_R["other"]), (z0 + z1) / 2 - DOM_R["t"] / 2,
          max(x - m * DOM_R["side"], x + m * DOM_R["other"]), (z0 + z1) / 2 + DOM_R["t"] / 2, "hid")
    for x0, x1 in ((a - .2, c + LEG_T + .3), (W - c - LEG_T - .3, W - a + .2)):
        R(x0, z - BOLT / 2, x1, z + BOLT / 2, "steel")
    d.line(o - 1, 0, o + W + 1, 0, "floor")
    d.dim_h(o + a, o + W - a, d.y(0) + 24, frac(STR_L), d.y(0), below=True)
    d.dim_h(o + c + LEG_T, o + W - c - LEG_T, d.y(Z(13)), f"{frac(LEG_GAP)} clear for your legs", None)
    d.text(d.x(o + W / 2), d.y(Z((min(st) + max(st)) / 2)) + 4, f"stretcher, {frac(STR_W)} wide", "n")
    d.text(d.x(o + W / 2), d.y(Z(TOP["far"] - 2)), "two top rails", "n")
    save(d, "stand", "Open X stand of the fly-tying table, side and front")


def fold_deg(): return tilt("near") + tilt("far")


def turn(p, c, deg):
    a = math.radians(deg)
    y, z = p[0] - c[0], p[1] - c[1]
    return c[0] + y * math.cos(a) - z * math.sin(a), c[1] + y * math.sin(a) + z * math.cos(a)


def folded(n, lean=0):
    """Map an open frame's (y, z) to the folded stand, stood upright and then leaned."""
    c = pivot()
    up = -tilt("near") - lean
    return lambda p: turn(p, c, up + (fold_deg() if n == "far" else 0))


def legs_sheet():
    """Each leg flat on the bench with its cuts and holes, and the folded stand."""
    s = 22
    d = Drawing(980, 560, 60, 110, s=s)
    d.text(490, 28, "Leg layout (make two of each), and the stand folded", "h")
    yp, zp = pivot()
    for row, n in enumerate(("near", "far")):
        t = math.radians(tilt(n)); L = leg_len(n); k = LEG_W * math.tan(t)
        top = row * 6.2
        d.poly([(0, top), (L - k, top), (L, top + LEG_W), (k, top + LEG_W)], "wood" if n == "near" else "leg")
        mid = top + LEG_W / 2
        b = k / 2 + (zp - GLIDE) / math.cos(t)
        circ(d, b, mid, BOLT, "hole")
        d.line(k / 2, mid, L - k / 2, mid, "hid")
        d.dim_h(0, L - 0, d.y(top) - 16, f"{n} leg: {frac(L)} long point to long point", d.y(top))
        d.dim_h(k / 2, b, d.y(top + LEG_W) + 26, f"{frac(b - k / 2)} to the 5/16″ bolt", d.y(mid), below=True)
        d.text(d.x(L) + 12, d.y(mid) + 4, f"both ends {90 - tilt(n):.1f}° to the edge, parallel", "n", "start")
        d.text(d.x(0) - 4, d.y(top + LEG_W) + 16, "foot", "n", "start")
        d.text(d.x(L), d.y(top + LEG_W) + 16, "top", "n", "end")
    # folded, lying down
    z_lo = min(folded("near")(p)[1] for p in leg("near"))
    g = lambda p: (p[1] - z_lo, 14.6 - (p[0] - yp))
    f = {n: folded(n) for n in LINE}
    def Q(n, pts, c): d.poly([g(f[n](p)) for p in pts], c)
    bx = lambda b: [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]
    Q("far", leg("far"), "leg"); Q("far", bx(rail("far")), "face"); Q("near", stretcher(), "face"); Q("near", leg("near"), "wood"); Q("near", bx(rail("near")), "face")
    cy = g(f["near"](pivot())); circ(d, *cy, .6, "steel")
    w, h = fold_size()
    d.text(d.x(15), d.y(18.2), f"folded, from the side: {frac(h)} long, {frac(w)} thick, {frac(STR_L)} wide", "n")
    save(d, "fold", "Leg layout and the folded X stand")


def fold_size():
    pts = [folded(n)(p) for n in LINE for p in leg(n) + [(rail(n)[i], rail(n)[j]) for i in (0, 2) for j in (1, 3)]]
    pts += [folded("near")(p) for p in stretcher()]
    ys, zs = zip(*pts)
    return max(ys) - min(ys), max(zs) - min(zs)


def side():
    s = 40
    d = Drawing(860, 440, 100, 290, s=s)
    Z = lambda z: -z
    R = lambda y0, z0, y1, z1, c: d.rect(y0, Z(z1), y1, Z(z0), c)
    d.text(430, 28, "Tray side, inside face, on a 1″ grid (make a mirrored pair)", "h")
    d.poly([(y, Z(z)) for y, z in side_profile()], "wood")
    y0, y1, z0, z1 = SLOT
    d.add(f'<rect class="hole" x="{d.x(y0):.1f}" y="{d.y(Z(z1)):.1f}" width="{(y1 - y0) * s:.1f}" height="{(z1 - z0) * s:.1f}" rx="{(z1 - z0) / 2 * s:.1f}"/>')
    for i in range(int(D) + 1):
        d.line(i, 0, i, Z(5), "ext")
    for j in range(6):
        d.line(0, Z(j), D, Z(j), "ext")
    R(T - GROOVE, FLOOR_Z, D - T + GROOVE, FLOOR_TOP, "ply"); R(DECK_Y, DECK_Z, D - T, DECK_TOP, "ply")
    w, t = DOM_F["w"], DOM_F["t"]
    for y, zs in ((DOM_OFF, [FRONT_H / 2]), (D - DOM_OFF, [.85, BACK_H - .75])):
        for z in zs:
            R(y - t / 2, z - w / 2, y + t / 2, z + w / 2, "pull")
    d.text(d.x((y0 + y1) / 2), d.y(Z((z0 + z1) / 2)) + 4, "hand slot 4¼″ × 1⅛″", "n")
    d.leader(d.x(DECK_Y + 1), d.y(Z(2.67)), d.x(8.0), d.y(Z(1.9)), "deck dado, ¼″ deep", "end")
    d.leader(d.x(6), d.y(Z(.42)), d.x(6.6), d.y(Z(1.2)), "floor groove, ¼″ deep, stopped")
    d.leader(d.x(DOM_OFF), d.y(Z(.56)), d.x(.6), d.y(Z(2.4)), "4 × 20 Domino")
    d.dim_h(0, D, d.y(0) + 30, frac(D), d.y(0), below=True)
    d.dim_h(DECK_Y, D - T, d.y(0) + 60, f"{frac(DECK_W)} deck", d.y(0), below=True)
    d.dim_v(Z(SIDE_H), 0, d.x(-.5), frac(SIDE_H), d.x(0))
    d.dim_v(Z(BACK_H), 0, d.x(D + .4), frac(BACK_H), d.x(D), left=False)
    d.text(430, 420, f"Front height {frac(FRONT_H)}. Curves: 2½″ to 5″ and 10¾″ to 12¾″ from the near edge.", "n")
    save(d, "side", "Side of the fly-tying tray with its joints")


if __name__ == "__main__":
    check()
    seated(); plan(); stand(); legs_sheet(); side()
