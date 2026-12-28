#!/usr/bin/env python3
"""Diagram for closet-cabinet-pin-template.md: the drilling template beside a side panel, with the shelves it places.

Standard library only. Usage:  python3 tools/woodworking/closet_cabinet_pin_template_drawings.py
Writes public/static/woodworking/closet-cabinet-pin-template.svg (inches; a white background so it reads in dark mode).
The template hooks the panel's TOP edge and one long edge, so the holes are measured DOWN from the top and the blade is only as
long as the lowest hole needs (a bottom-hooked blade would have to reach 57 1/2 in up the panel).

The cabinet's own numbers (plywood thickness, plinth, reveal, hinge heights, the shelf-pin heights the design uses) are
READ from closet_cabinet_drawings.py, never repeated, so they cannot drift. Asserts that every template hole is on the
1.5 in grid, that no shelf position (low, design, high) meets a hinge plate or a door-organizer rail, that the lowest
position of shelf 1 leaves the bins their height, that neighbouring shelves can't collide in any combination, and that the
top shelf stays under the top panel; prints the hole table and the diagonals.
"""
import ast
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CAB = os.path.join(HERE, "closet_cabinet_drawings.py")
OUT = os.path.join(HERE, "..", "..", "public", "static", "woodworking", "closet-cabinet-pin-template.svg")


def cab(name):
    """The value of a top-level constant in the cabinet script (literal only)."""
    for line in open(CAB, encoding="utf-8"):
        m = re.match(rf"{name}\s*=\s*(.+?)\s*(#.*)?$", line)
        if m:
            return ast.literal_eval(m.group(1))
    raise KeyError(name)


PLY = cab("PLY")
PLINTH_H = cab("PLINTH_H")
REVEAL = cab("REVEAL")
HINGE_Z = cab("HINGE_Z")
PLATE_CLEAR = cab("PLATE_CLEAR")
PIN_USE = cab("PIN_USE")
PLATE_SETBACK = cab("PLATE_SETBACK_MM") / 25.4
SHELF_SETBACK = cab("SHELF_SETBACK")
ORG_RAIL_UP = cab("ORG_RAIL_UP")

# ---- this page's choices (inches) ----
SIDE_H, SIDE_D = 66.5, 10.75        # the side panel; the template is the same width + 1/2 in overhang
COLS = (1.75, SIDE_D - 1.75)        # pin columns from the front edge: symmetric, so either edge can sit on the fence
STEP = 1.5
OFFSETS = {0: (-1.5, 0.0, 4.5), 1: (-1.5, 0.0, 1.5), 2: (0.0, 1.5, 3.0), 3: (-1.5, 0.0, 1.5)}  # low/design/high step from PIN_USE
HOLES = [[PIN_USE[i] + d for d in OFFSETS[i]] for i in range(4)]
FENCE = 0.5                         # fence thickness = blade overhang
flat = [h for row in HOLES for h in row]
DOWN = [[SIDE_H - h for h in row] for row in HOLES]       # measured down from the panel's top edge, where the fence hooks
MARGIN = 3.0                                              # blade left below the lowest hole
BLADE_W = SIDE_D + FENCE
BLADE_L = (SIDE_H - min(flat)) + MARGIN + FENCE
OLD_BLADE_L = 60.0 + FENCE                                # what hooking the bottom edge needed
BIN_H = 5.75                        # a bin's height (cabinet page)
FIXED_TOP = PLY + 14.0 + PLY        # fixed shelf: its underside is 14 in above the bottom panel's top (cabinet page)
BOTTOM_TOP, TOP_UNDER = PLY, SIDE_H - PLY
PIN_R = 0.125                       # 1/4 in pin: the shelf's underside is 1/8 in above the hole's centre
PLATES = [z + REVEAL for z in HINGE_Z]
RAILS = [z + REVEAL for z in ORG_RAIL_UP]   # up from the side's bottom edge (the door's bottom edge is the case's bottom plus REVEAL)

# ---- checks ----
assert all(abs(d / STEP - round(d / STEP)) < 1e-9 for row in DOWN for d in row), "a down-from-top distance is off the 1.5 in grid"
assert all(abs((h - 15.5) / STEP - round((h - 15.5) / STEP)) < 1e-9 for h in flat), "a hole is off the 1.5 in grid"
for i, row in enumerate(HOLES):
    assert PIN_USE[i] in row
    for h in row:
        u = h + PIN_R
        assert all(q <= u - PLATE_CLEAR or q >= u + PLY + PLATE_CLEAR for q in PLATES), f"shelf {i + 1} at {h} meets a hinge plate"
        assert all(not (u - 0.5 < r < u + PLY + 0.5) for r in RAILS), f"shelf {i + 1} at {h} meets an organizer rail"
assert HOLES[0][0] + PIN_R - FIXED_TOP >= BIN_H, "shelf 1's lowest position leaves the bins no room"
for a, b in zip(HOLES, HOLES[1:]):
    assert max(a) + PIN_R + PLY < min(b) + PIN_R - 1.0, "two shelves can collide"
assert max(HOLES[3]) + PIN_R + PLY < TOP_UNDER, "top shelf reaches the top panel"
diag = math.hypot(max(flat) - min(flat), COLS[1] - COLS[0])

# ---- drawing ----
S = 11.0                            # px per inch
W, H = 1060, 960
YB = 840.0                          # baseline: the side's bottom edge, height 0


def Y(h):
    return YB - h * S


def frac(v):
    w = int(v)
    f = v - w
    s = {0.0: "", 0.25: "¼", 0.5: "½", 0.75: "¾"}.get(round(f, 2))
    if s is None:
        return f"{v:g}″"
    return f"{w}{s}″" if w or not s else f"{s}″"


o = []
add = o.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif">')
add(f'<rect width="{W}" height="{H}" fill="#fff"/>')
add('<style>.t{font-size:12px;fill:#222}.s{font-size:11px;fill:#555}.b{font-size:14px;font-weight:bold;fill:#111}.h{font-size:11px;fill:#222}</style>')
add(f'<text class="b" x="30" y="30" font-size="18">Closet cabinet: shelf-pin template and where the shelves go</text>')
add(f'<text class="s" x="30" y="48">Inches. Heights are up from the side panel\'s bottom edge. Hinge-plate heights are estimates. Drawn to scale, holes enlarged.</text>')

# --- the template (left), hooked over the panel's top edge ---
XB = 90.0
xd = XB + FENCE * S                  # datum: the side fence's inner face
TOPH = SIDE_H + FENCE                # height of the blade's top end (it overhangs the panel's top by the fence)
BOT = SIDE_H - (BLADE_L - FENCE)     # height of the blade's lower end
add(f'<text class="b" x="{XB}" y="{Y(TOPH) - 26}">Template, from above</text>')
add(f'<text class="s" x="{XB}" y="{Y(TOPH) - 10}">blade {frac(BLADE_W)} × {frac(BLADE_L)}, ¾″ MDF, fences ½″ × ½″ underneath</text>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{BLADE_W * S}" height="{BLADE_L * S}" fill="#f3ead6" stroke="#6a5a3a" stroke-width="1.5"/>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{FENCE * S}" height="{BLADE_L * S}" fill="#d8c79c" stroke="#6a5a3a" stroke-dasharray="4 3"/>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{BLADE_W * S}" height="{FENCE * S}" fill="#d8c79c" stroke="#6a5a3a" stroke-dasharray="4 3"/>')
add(f'<line x1="{xd}" y1="{Y(SIDE_H)}" x2="{xd + SIDE_D * S}" y2="{Y(SIDE_H)}" stroke="#b02020" stroke-width="1.5" stroke-dasharray="6 3"/>')
add(f'<line x1="{xd}" y1="{Y(SIDE_H)}" x2="{xd}" y2="{Y(BOT)}" stroke="#b02020" stroke-width="1.5" stroke-dasharray="6 3"/>')
add(f'<text class="s" x="{xd + 6}" y="{Y(SIDE_H) + 14}" fill="#b02020">top fence: hooks the panel\'s top edge</text>')
add(f'<text class="s" x="{XB - 6}" y="{Y(SIDE_H - 20)}" transform="rotate(-90 {XB - 6} {Y(SIDE_H - 20)})" text-anchor="middle">side fence: hooks a long edge</text>')
for hs in HOLES:
    for k, h in enumerate(hs):
        for c in COLS:
            cx = xd + c * S
            add(f'<circle cx="{cx:.1f}" cy="{Y(h):.1f}" r="4" fill="{"#222" if h in PIN_USE else "#fff"}" stroke="#222" stroke-width="1.2"/>')
        add(f'<text class="h" x="{xd + SIDE_D * S + 8:.1f}" y="{Y(h) + 4:.1f}">{frac(SIDE_H - h)} down <tspan fill="#777">({frac(h)} up)</tspan></text>')
# diagonals
lo_h, hi_h = min(flat), max(flat)
for (c0, c1) in ((COLS[0], COLS[1]), (COLS[1], COLS[0])):
    add(f'<line x1="{xd + c0 * S:.1f}" y1="{Y(lo_h):.1f}" x2="{xd + c1 * S:.1f}" y2="{Y(hi_h):.1f}" stroke="#b02020" stroke-width="0.8" stroke-dasharray="2 3"/>')
add(f'<text class="s" x="{xd + 18}" y="{Y(39.5)}" fill="#b02020">both diagonals {diag:.2f}″</text>')
add(f'<text class="s" x="{xd + 18}" y="{Y(39.5) + 13}" fill="#b02020">(corner to corner)</text>')
add(f'<text class="s" x="{xd + COLS[0] * S - 12}" y="{Y(BOT) + 16}">{frac(COLS[0])}</text>')
add(f'<text class="s" x="{xd + COLS[1] * S - 6}" y="{Y(BOT) + 16}">{frac(COLS[1])}</text>')
add(f'<text class="s" x="{XB}" y="{Y(BOT) + 32}" fill="#3a6a3a">{frac(BLADE_L)} long, not {frac(OLD_BLADE_L)}: hooking the top edge saves {frac(OLD_BLADE_L - BLADE_L)}</text>')

# --- guide lines across to the panel ---
XP = 520.0
for hs in HOLES:
    for h in hs:
        add(f'<line x1="{xd + SIDE_D * S + 118:.1f}" y1="{Y(h):.1f}" x2="{XP - 34}" y2="{Y(h):.1f}" stroke="#ccc" stroke-width="0.7" stroke-dasharray="2 3"/>')

# --- the side panel (right) ---
add(f'<text class="b" x="{XP - 30}" y="{Y(SIDE_H) - 34}">Side panel, inside face (either side)</text>')
add(f'<rect x="{XP}" y="{Y(SIDE_H)}" width="{SIDE_D * S}" height="{SIDE_H * S}" fill="#fffdf6" stroke="#333" stroke-width="1.8"/>')
add(f'<text class="s" x="{XP}" y="{Y(SIDE_H) - 8}">FRONT</text>')
add(f'<text class="s" x="{XP + SIDE_D * S}" y="{Y(SIDE_H) - 8}" text-anchor="end">BACK</text>')
add(f'<rect x="{XP}" y="{Y(BOTTOM_TOP)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#cfc2a0" stroke="#7a6a4a"/>')
add(f'<rect x="{XP}" y="{Y(SIDE_H)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#cfc2a0" stroke="#7a6a4a"/>')
fx = 14.0 + PLY
add(f'<rect x="{XP}" y="{Y(FIXED_TOP)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#b9ab88" stroke="#6a5a3a"/>')
add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(FIXED_TOP) + 4}">fixed shelf (top {FIXED_TOP:.1f}″)</text>')
add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(BOTTOM_TOP) - 2}">bottom panel</text>')
add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(SIDE_H) + 12}">top panel</text>')
sx0 = XP + SHELF_SETBACK * S
sw = (SIDE_D - SHELF_SETBACK) * S
for i, hs in enumerate(HOLES):
    for h in hs:
        if h in PIN_USE:
            continue
        add(f'<line x1="{sx0:.1f}" y1="{Y(h + PIN_R):.1f}" x2="{sx0 + sw:.1f}" y2="{Y(h + PIN_R):.1f}" stroke="#8a7a50" stroke-width="1" stroke-dasharray="5 3"/>')
    d = PIN_USE[i]
    u = d + PIN_R
    add(f'<rect x="{sx0:.1f}" y="{Y(u + PLY):.1f}" width="{sw:.1f}" height="{PLY * S:.1f}" fill="#e6d3a3" stroke="#6a5a3a" stroke-width="1.2"/>')
    add(f'<text class="b" x="{sx0 + 6:.1f}" y="{Y(u + PLY) + 8:.1f}" font-size="11">shelf {i + 1}</text>')
    bay_lo = FIXED_TOP if i == 0 else PIN_USE[i - 1] + PIN_R + PLY
    add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(u) - 5}">shelf {i + 1}: {frac(hs[0])}, {frac(hs[1])}, {frac(hs[2])} up</text>')
for hs in HOLES:
    for h in hs:
        for c in COLS:
            add(f'<circle cx="{XP + c * S:.1f}" cy="{Y(h):.1f}" r="3.3" fill="{"#222" if h in PIN_USE else "#fff"}" stroke="#222" stroke-width="1.1"/>')
for q in PLATES:
    px = XP + PLATE_SETBACK * S
    add(f'<rect x="{px - 5:.1f}" y="{Y(q + 1.0):.1f}" width="10" height="{2.0 * S:.1f}" fill="#e9b0b0" fill-opacity="0.7" stroke="#b02020" stroke-width="1"/>')
add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(PLATES[3]) + 4}" fill="#b02020">hinge plates (est.), right side only</text>')
for r in RAILS:
    add(f'<line x1="{XP + SIDE_D * S}" y1="{Y(r):.1f}" x2="{XP + SIDE_D * S + 6}" y2="{Y(r):.1f}" stroke="#2060a0" stroke-width="2"/>')
    add(f'<text class="s" x="{XP + SIDE_D * S + 10}" y="{Y(r) + 4:.1f}" fill="#2060a0">door organizer rail ({r:g}″)</text>')
# clear height of each bay at the design positions
tops = [FIXED_TOP] + [PIN_USE[i] + PIN_R + PLY for i in range(4)]
unders = [PIN_USE[i] + PIN_R for i in range(4)] + [TOP_UNDER]
names = ["bin bay", "folded 1", "folded 2", "folded 3", "caps"]
BAYS = [(n, u - t) for n, t, u in zip(names, tops, unders)]
for (n, c), t, u in zip(BAYS, tops, unders):
    add(f'<text class="s" x="{XP + 2.7 * S:.1f}" y="{Y((t + u) / 2) + 4:.1f}" fill="#3a6a3a">{n} · {c:.1f}″</text>')
# ruler of the panel's height
for h in range(0, 67, 10):
    add(f'<line x1="{XP - 22}" y1="{Y(h):.1f}" x2="{XP - 16}" y2="{Y(h):.1f}" stroke="#555"/><text class="s" x="{XP - 26}" y="{Y(h) + 4:.1f}" text-anchor="end">{h}</text>')
add(f'<text class="s" x="{XP + COLS[0] * S - 20}" y="{Y(0) + 16}">{frac(COLS[0])}</text><text class="s" x="{XP + COLS[1] * S - 12}" y="{Y(0) + 16}">{frac(COLS[1])}</text>')
add(f'<text class="s" x="{XP + 2.7 * S:.1f}" y="{Y(SIDE_H) + 26}" fill="#3a6a3a">clear height of each bay</text>')
# legend
ly = H - 55
add(f'<circle cx="40" cy="{ly}" r="4" fill="#222" stroke="#222"/><text class="s" x="52" y="{ly + 4}">design position (shelf rests here)</text>')
add(f'<circle cx="260" cy="{ly}" r="4" fill="#fff" stroke="#222"/><text class="s" x="272" y="{ly + 4}">the shelf\'s other two positions</text>')
add(f'<line x1="470" y1="{ly}" x2="500" y2="{ly}" stroke="#8a7a50" stroke-dasharray="5 3"/><text class="s" x="506" y="{ly + 4}">shelf underside at those positions</text>')
add(f'<rect x="760" y="{ly - 6}" width="10" height="12" fill="#e9b0b0" stroke="#b02020"/><text class="s" x="776" y="{ly + 4}">hinge plate (2″ tall, est.)</text>')
add(f'<text class="s" x="40" y="{ly + 22}">Blade ½″ longer and wider than the panel because the fences hook over its top edge and one long edge. Holes are 6.5 mm in the blade for a ¼″ bit. Shelf 3 only moves up: 44″ would meet a hinge plate.</text>')
add('</svg>')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(o))

print("hole heights (up from the side's bottom edge):")
for i, hs in enumerate(HOLES):
    print(f"  shelf {i + 1}: " + ", ".join(frac(h) for h in hs) + f"   (design {frac(PIN_USE[i])})")
print(f"holes: {len(flat)} heights x 2 columns x 2 sides = {len(flat) * 4}; pins in use {len(HOLES) * 4}")
print(f"template hooks the TOP edge: blade {frac(BLADE_W)} x {frac(BLADE_L)} (bottom-hooked it was {frac(OLD_BLADE_L)}, saving {OLD_BLADE_L - BLADE_L:g} in); datum {FENCE:g} in from the top end and the fenced edge; columns {COLS[0]:g} and {COLS[1]:g}")
print("holes DOWN from the top edge:")
for i, row in enumerate(DOWN):
    print(f"  shelf {i + 1}: " + ", ".join(frac(d) for d in row))
print(f"diagonals {diag:.4f} in")
print(f"shelf 1 low leaves {HOLES[0][0] + PIN_R - FIXED_TOP:.2f} in above the fixed shelf (bins {BIN_H})")
print("bays at the design positions: " + ", ".join(f"{n} {c:.2f}" for n, c in BAYS))
print(f"hinge plates at {', '.join(f'{q:g}' for q in PLATES)}; rails at {', '.join(f'{r:g}' for r in RAILS)}")
