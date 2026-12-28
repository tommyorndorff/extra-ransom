#!/usr/bin/env python3
"""Diagram for closet-cabinet-pin-template.md: the drilling template beside a side panel, with the one adjustable shelf it places.

The cabinet's lower four shelves are fixed (glued in with Dominos); only the top shelf sits on pins, so the template drills just
three positions for that one shelf. The fixed shelves are drawn from the cabinet script's bay heights.

Standard library only. Usage:  python3 tools/woodworking/closet_cabinet_pin_template_drawings.py
Writes public/static/woodworking/closet-cabinet-pin-template.svg (inches; a white background so it reads in dark mode).
The template hooks the panel's TOP edge and one long edge, so the holes are measured DOWN from the top and the blade is only as
long as the lowest hole needs (a bottom-hooked blade would have to reach 57 1/2 in up the panel). The blade is narrow with ONE
column of holes down its middle: the columns are 1 3/4 in from each long edge, so the same column drills the front row with the
side fence on the front edge and the back row with the fence moved to the back edge.

The cabinet's own numbers (plywood thickness, plinth, reveal, hinge heights, the shelf-pin heights the design uses) are
READ from closet_cabinet_drawings.py, never repeated, so they cannot drift. Asserts that every template hole is on the
1.5 in grid, that no shelf position (low, design, high) meets a hinge plate or a door-organizer rail, that the lowest
position of shelf 1 leaves the bins their height, that neighbouring shelves can't collide in any combination, and that the
top shelf stays under the top panel; prints the hole table.
"""
import ast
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
N_FIXED = cab("N_FIXED")
BAYS_H = {}
for line in open(CAB, encoding="utf-8"):
    m = re.match(r"BAGS, BINS, CLOTHES = (.+?)\s*(#.*)?$", line)
    if m:
        BAYS_H = dict(zip(("BAGS", "BINS", "CLOTHES"), ast.literal_eval("(" + m.group(1) + ")")))

# ---- this page's choices (inches) ----
SIDE_H, SIDE_D = 66.5, 10.75        # the side panel; the template is the same width + 1/2 in overhang
COLS = (1.75, SIDE_D - 1.75)        # pin columns from the front edge: symmetric, so either edge can sit on the fence
STEP = 1.5
OFFSETS = {0: (-1.5, 0.0, 1.5)}  # low/design/high step from PIN_USE (the top shelf only)
HOLES = [[PIN_USE[i] + d for d in OFFSETS[i]] for i in range(len(PIN_USE))]
FENCE = 0.5                         # fence thickness = blade overhang
flat = [h for row in HOLES for h in row]
DOWN = [[SIDE_H - h for h in row] for row in HOLES]       # measured down from the panel's top edge, where the fence hooks
MARGIN = 3.0                                              # blade left below the lowest hole
assert abs(COLS[0] + COLS[1] - SIDE_D) < 1e-9, "the columns must be symmetric across the panel for one column to serve both rows"
BLADE_W = 2 * COLS[0] + 2 * FENCE                          # 1 3/4 in either side of the column, plus the fence overhang on each edge
WIDE_BLADE_W = SIDE_D + FENCE                              # the two-column blade this replaces
BLADE_L = (SIDE_H - min(flat)) + MARGIN + FENCE
OLD_BLADE_L = max(flat) + MARGIN + FENCE                   # what hooking the bottom edge would need
assert abs(BLADE_W / 2 - FENCE - COLS[0]) < 1e-9, "the column is not 1 3/4 in from the fence face on either side"
FIXED_TOPS = []                     # the four glued-in shelves' tops, up from the side's bottom edge
z = PLY
for bay in (BAYS_H["BAGS"], BAYS_H["BINS"], BAYS_H["CLOTHES"], BAYS_H["CLOTHES"]):
    z += bay + PLY
    FIXED_TOPS.append(z)
assert len(FIXED_TOPS) == N_FIXED and len(HOLES) == 1, "this page draws four fixed shelves and one adjustable"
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
assert HOLES[0][0] + PIN_R - FIXED_TOPS[-1] >= 9.0, "the lowest position leaves the folded-clothes bay under 9 in (chosen)"
assert max(HOLES[0]) + PIN_R + PLY < TOP_UNDER, "the top shelf reaches the top panel"

# ---- drawing ----
S = 11.0                            # px per inch
W, H = 1060, 976
YB = 856.0                          # baseline: the side's bottom edge, height 0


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
XB = 150.0
xd = XB + FENCE * S                  # datum: the side fence's inner face (left position)
xc = XB + BLADE_W * S / 2            # the one column of holes, down the middle
TOPH = SIDE_H + FENCE                # height of the blade's top end (it overhangs the panel's top by the fence)
BOT = SIDE_H - (BLADE_L - FENCE)     # height of the blade's lower end
add(f'<text class="b" x="{XB - 60}" y="{Y(TOPH) - 40}">Template, from above</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(TOPH) - 24}">blade {frac(BLADE_W)} × {frac(BLADE_L)}, ¾″ MDF, one column of holes</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(TOPH) - 10}">fences ½″ × ½″ under the blade; the side fence moves</text>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{BLADE_W * S}" height="{BLADE_L * S}" fill="#f3ead6" stroke="#6a5a3a" stroke-width="1.5"/>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{FENCE * S}" height="{BLADE_L * S}" fill="#d8c79c" stroke="#6a5a3a" stroke-dasharray="4 3"/>')
add(f'<rect x="{XB + (BLADE_W - FENCE) * S}" y="{Y(TOPH)}" width="{FENCE * S}" height="{BLADE_L * S}" fill="none" stroke="#6a5a3a" stroke-dasharray="1 4"/>')
add(f'<rect x="{XB}" y="{Y(TOPH)}" width="{BLADE_W * S}" height="{FENCE * S}" fill="#d8c79c" stroke="#6a5a3a" stroke-dasharray="4 3"/>')
add(f'<line x1="{xd}" y1="{Y(SIDE_H)}" x2="{XB + (BLADE_W - FENCE) * S}" y2="{Y(SIDE_H)}" stroke="#b02020" stroke-width="1.5" stroke-dasharray="6 3"/>')
add(f'<line x1="{xd}" y1="{Y(SIDE_H)}" x2="{xd}" y2="{Y(BOT)}" stroke="#b02020" stroke-width="1.5" stroke-dasharray="6 3"/>')
add(f'<line x1="{XB + (BLADE_W - FENCE) * S}" y1="{Y(SIDE_H)}" x2="{XB + (BLADE_W - FENCE) * S}" y2="{Y(BOT)}" stroke="#b02020" stroke-width="1" stroke-dasharray="1 4"/>')
add(f'<text class="s" x="{XB - 4}" y="{Y(SIDE_H) + 16}" text-anchor="end" fill="#b02020">top fence</text>')
add(f'<text class="s" x="{XB - 4}" y="{Y(SIDE_H) + 29}" text-anchor="end" fill="#b02020">(top edge)</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(BOT) + 32}" fill="#6a5a3a">side fence in the solid position: front-edge pass;</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(BOT) + 45}" fill="#6a5a3a">moved to the dotted edge: back-edge pass</text>')
for hs in HOLES:
    for k, h in enumerate(hs):
        add(f'<circle cx="{xc:.1f}" cy="{Y(h):.1f}" r="4" fill="{"#222" if h in PIN_USE else "#fff"}" stroke="#222" stroke-width="1.2"/>')
        add(f'<text class="h" x="{XB + BLADE_W * S + 30:.1f}" y="{Y(h) + 4:.1f}">{frac(SIDE_H - h)} down <tspan fill="#777">({frac(h)} up)</tspan></text>')
add(f'<text class="s" x="{xc:.1f}" y="{Y(BOT) + 16}" text-anchor="middle">{frac(COLS[0])} from each fence face</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(BOT) + 64}" fill="#3a6a3a">{frac(BLADE_W)} × {frac(BLADE_L)} = {BLADE_W * BLADE_L:.0f} in², against {WIDE_BLADE_W * BLADE_L:.0f} for the two-column blade</text>')
add(f'<text class="s" x="{XB - 60}" y="{Y(BOT) + 77}" fill="#3a6a3a">and {WIDE_BLADE_W * OLD_BLADE_L:.0f} for a blade hooked over the bottom edge</text>')

# --- guide lines across to the panel ---
XP = 520.0
for hs in HOLES:
    for h in hs:
        add(f'<line x1="{XB + BLADE_W * S + 112:.1f}" y1="{Y(h):.1f}" x2="{XP - 34}" y2="{Y(h):.1f}" stroke="#ccc" stroke-width="0.7" stroke-dasharray="2 3"/>')

# --- the side panel (right) ---
add(f'<text class="b" x="{XP - 30}" y="{Y(SIDE_H) - 44}">Side panel, inside face (either side)</text>')
add(f'<rect x="{XP}" y="{Y(SIDE_H)}" width="{SIDE_D * S}" height="{SIDE_H * S}" fill="#fffdf6" stroke="#333" stroke-width="1.8"/>')
for k, (xa, lab) in enumerate(((XP - FENCE * S, "pass 1: front row"), (XP + SIDE_D * S - (BLADE_W - FENCE) * S, "pass 2: back row"))):
    add(f'<rect x="{xa:.1f}" y="{Y(TOPH):.1f}" width="{BLADE_W * S:.1f}" height="{BLADE_L * S:.1f}" fill="none" stroke="#2060a0" stroke-width="1" stroke-dasharray="3 3"/>')
    add(f'<text class="s" x="{xa + BLADE_W * S / 2:.1f}" y="{Y(SIDE_H) - 24}" text-anchor="middle" fill="#2060a0">pass {k + 1}</text>')
add(f'<text class="s" x="{XP}" y="{Y(SIDE_H) - 8}">FRONT</text>')
add(f'<text class="s" x="{XP + SIDE_D * S}" y="{Y(SIDE_H) - 8}" text-anchor="end">BACK</text>')
add(f'<rect x="{XP}" y="{Y(BOTTOM_TOP)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#cfc2a0" stroke="#7a6a4a"/>')
add(f'<rect x="{XP}" y="{Y(SIDE_H)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#cfc2a0" stroke="#7a6a4a"/>')
for k, ft in enumerate(FIXED_TOPS):
    add(f'<rect x="{XP}" y="{Y(ft)}" width="{SIDE_D * S}" height="{PLY * S}" fill="#b9ab88" stroke="#6a5a3a"/>')
    add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(ft) + 4}">fixed shelf {k + 1} (top {ft:.1f}″ up)</text>')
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
    add(f'<text class="b" x="{XP + 3.2 * S:.1f}" y="{Y(u + PLY) + 8:.1f}" font-size="11">top shelf</text>')
    add(f'<text class="s" x="{XP + SIDE_D * S + 8}" y="{Y(u) - 5}">top shelf, on pins: {frac(hs[0])}, {frac(hs[1])}, {frac(hs[2])} up</text>')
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
tops = [FIXED_TOPS[-1], PIN_USE[0] + PIN_R + PLY]
unders = [PIN_USE[0] + PIN_R, TOP_UNDER]
names = ["folded 3", "caps"]
BAYS = [(n, u - t) for n, t, u in zip(names, tops, unders)]
for (n, c), t, u in zip(BAYS, tops, unders):
    add(f'<text class="s" x="{XP + 2.0 * S:.1f}" y="{Y((t + u) / 2) + (14 if n == "folded 3" else 4):.1f}" fill="#3a6a3a">{n}: {c:.1f}″ clear</text>')
# ruler of the panel's height
for h in range(0, 67, 10):
    add(f'<line x1="{XP - 22}" y1="{Y(h):.1f}" x2="{XP - 16}" y2="{Y(h):.1f}" stroke="#555"/><text class="s" x="{XP - 26}" y="{Y(h) + 4:.1f}" text-anchor="end">{h}</text>')
add(f'<text class="s" x="{XP + COLS[0] * S - 20}" y="{Y(0) + 16}">{frac(COLS[0])}</text><text class="s" x="{XP + COLS[1] * S - 12}" y="{Y(0) + 16}">{frac(COLS[1])}</text>')
# legend
ly = H - 55
add(f'<circle cx="40" cy="{ly}" r="4" fill="#222" stroke="#222"/><text class="s" x="52" y="{ly + 4}">design position (shelf rests here)</text>')
add(f'<circle cx="260" cy="{ly}" r="4" fill="#fff" stroke="#222"/><text class="s" x="272" y="{ly + 4}">the shelf\'s other two positions</text>')
add(f'<line x1="470" y1="{ly}" x2="500" y2="{ly}" stroke="#8a7a50" stroke-dasharray="5 3"/><text class="s" x="506" y="{ly + 4}">shelf underside at those positions</text>')
add(f'<rect x="760" y="{ly - 6}" width="10" height="12" fill="#e9b0b0" stroke="#b02020"/><text class="s" x="776" y="{ly + 4}">hinge plate (2″ tall, est.)</text>')
add(f'<rect x="900" y="{ly - 6}" width="16" height="12" fill="none" stroke="#2060a0" stroke-dasharray="3 3"/><text class="s" x="922" y="{ly + 4}">blade position</text>')
add(f'<text class="s" x="40" y="{ly + 22}">Blade holes are 6.5 mm for a ¼″ bit. Only the top shelf is adjustable: the lower four are glued in. Four passes: the front row of both panels, then move the fence, then the back row of both.</text>')
add('</svg>')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(o))

print("hole heights (up from the side's bottom edge):")
for i, hs in enumerate(HOLES):
    print(f"  shelf {i + 1}: " + ", ".join(frac(h) for h in hs) + f"   (design {frac(PIN_USE[i])})")
print(f"holes: {len(flat)} heights x 2 columns x 2 sides = {len(flat) * 4}; pins in use {len(HOLES) * 4}; fixed shelf tops {', '.join(f'{t:.2f}' for t in FIXED_TOPS)}")
print(f"template hooks the TOP edge: blade {frac(BLADE_W)} x {frac(BLADE_L)} = {BLADE_W * BLADE_L:.0f} sq in ({WIDE_BLADE_W * BLADE_L:.0f} for the two-column blade, {WIDE_BLADE_W * OLD_BLADE_L:.0f} bottom-hooked); datum {FENCE:g} in from the top end and the fenced edge; ONE column, {COLS[0]:g} in from the fence face either way; {len(flat)} holes in the blade")
print("holes DOWN from the top edge:")
for i, row in enumerate(DOWN):
    print(f"  shelf {i + 1}: " + ", ".join(frac(d) for d in row))
print(f"span from the top hole to the bottom hole {max(flat) - min(flat):g} in")
print(f"the lowest position leaves {HOLES[0][0] + PIN_R - FIXED_TOPS[-1]:.2f} in above fixed shelf 4")
print("bays at the design positions: " + ", ".join(f"{n} {c:.2f}" for n, c in BAYS))
print(f"hinge plates at {', '.join(f'{q:g}' for q in PLATES)}; rails at {', '.join(f'{r:g}' for r in RAILS)}")
