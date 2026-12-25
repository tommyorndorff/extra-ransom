#!/usr/bin/env python3
"""Engineering drawings and numbers for the leather stitching pony (seat-board clam, walnut jaws).

Usage: python3 tools/woodworking/leather_pony_drawings.py
Writes public/static/woodworking/leather-pony-{assembly,parts}.svg (two 17 x 11 in sheets) and prints the
numbers the page uses. Standard library plus the `frac` helper from modern_craftsman_drawings.py.

Axes (inches): x runs along the seat board from the frame end (x = 0) to the tail (x = 16); y runs across
it (y = 0 is the clamp side, where the slot is); z is height above the floor. The seat board's top is z = BASE_T.

Layout read from Lee Valley's product photos (an inference, not a copy of its drawings): a closed frame whose
head spans the top (gabled, ridge across the width) over an arched window that runs through the frame along x;
a toggle clamp inside the window on a block, its handle out through a slot in the near leg, its spindle
pushing a shoe against the far leg; the work passes through the window, is pinned there, and is folded up the
frame's end face so its seam edge sits at the head. Overall 14.5 x 16 x 3.5 in is the BuckleGuy pony's
"dimensions when assembled" (stated); every other number here is chosen.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from modern_craftsman_drawings import frac

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- envelope (stated: BuckleGuy) ------------------------------------------------------------
OA_H, OA_L, OA_W = 14.5, 16.0, 3.5

# ---- chosen ----------------------------------------------------------------------------------
BASE_T = 0.75
FR_D = 2.0                                   # frame depth along the board (x)
NEAR_T, WIN, FAR_T = 1.0, 1.75, 0.75         # across y: near leg, window, far leg
SILL_TOP = 2.0                               # sill top above the floor (sill is 1-1/4 high on the board)
SPRING = 10.75                               # arch springline = leg top = head underside
GABLE_RISE = 1.0                             # ridge above the eaves, 45 deg over FR_D / 2
BLK_Y, BLK_X, BLK_H = 0.75, 1.25, 1.0        # clamp block on the sill, against the near leg
FOOT_Z = SILL_TOP + BLK_H                    # block top = clamp foot
SPINDLE_Z = FOOT_Z + 9 / 16                  # spindle height (chosen to suit a mini clamp)
BODY_H = 1.0625                              # clamp body height above the foot (est.)
SLOT_X0, SLOT_X1 = 11 / 16, 21 / 16          # 5/8 wide slot for the handle
SLOT_Z0, SLOT_Z1 = 2.9375, 5.4375            # 2-1/2 tall, bottom 1/16 under the foot
PAD_T, PAD_W, PAD_H = 0.25, 1.5, 2.5         # walnut pad on the far leg's inner face
SHOE_T, SHOE_W, SHOE_H = 0.25, 1.0, 1.0      # walnut shoe on the spindle
LEATHER = 0.15                               # two plies of 5 oz
STROKE_MIN = 0.5                             # push-pull clamp stroke to look for
SCREWS = [(0.5, 0.5), (1.5, 0.5), (0.5, 1.875), (1.5, 1.875), (1.0, 3.125)]   # (x, y), up through the board

# ---- derived ---------------------------------------------------------------------------------
FAR_Y0 = NEAR_T + WIN                        # far leg inner face (2.75)
ARCH_R = WIN / 2
CROWN = SPRING + ARCH_R
EAVE = OA_H - GABLE_RISE
LEG_H = SPRING - BASE_T
HEAD_H = OA_H - SPRING                       # head height at the ridge
TAIL = OA_L - FR_D
BODY_FRONT = NEAR_T + BLK_Y                  # clamp body front = shoe back when released
PAD_FACE = FAR_Y0 - PAD_T
SHOE_OPEN_FACE = BODY_FRONT + SHOE_T
OPEN_GAP = PAD_FACE - SHOE_OPEN_FACE
SHOE_CLOSED_FACE = PAD_FACE - LEATHER
TRAVEL = SHOE_CLOSED_FACE - SHOE_OPEN_FACE
PAD_Z0, PAD_Z1 = SPINDLE_Z - PAD_H / 2, SPINDLE_Z + PAD_H / 2
HEAD_FRONT_WALL = EAVE - CROWN               # head material over the arch at the eaves

# ---- checks ----------------------------------------------------------------------------------
assert abs(NEAR_T + WIN + FAR_T - OA_W) < 1e-9, "near leg + window + far leg must make 3-1/2"
assert abs(GABLE_RISE - FR_D / 2) < 1e-9, "45 degree gable"
assert HEAD_FRONT_WALL >= 1.5, "head over the arch too thin"
assert SLOT_Z0 < FOOT_Z < SLOT_Z1 and SPINDLE_Z + BODY_H - 0.5 < SLOT_Z1, "handle and body clear the slot"
assert (FR_D - (SLOT_X1 - SLOT_X0)) / 2 >= 0.5, "leg wall beside the slot"
assert SPINDLE_Z - SHOE_H / 2 >= FOOT_Z, "shoe clears the block"
assert PAD_Z0 > SILL_TOP and PAD_Z1 < SPRING, "pad between sill and arch"
assert PAD_W <= FR_D - 0.5 and SHOE_W <= PAD_W
assert OPEN_GAP >= 0.5, "jaws must open to 1/2 in"
assert 0 < TRAVEL <= STROKE_MIN, "closing on the work must fit the clamp's stroke"
assert BLK_X <= FR_D - 0.5
# Domino 8 x 40 into the 1 in near leg's end, 5 x 30 into the 3/4 in far leg's end (mortise 15 mm deep):
# the 40 and 30 run along x (2 in = 50.8 mm), the 8 and 5 across the leg, which leaves at least 3x stock
assert NEAR_T * 25.4 >= 3 * 8 and FAR_T * 25.4 >= 3 * 5 and FR_D * 25.4 >= 40 + 8
for sx, sy in SCREWS:                                                 # screws land in the near leg, sill or far leg
    assert (sy < NEAR_T) or (NEAR_T < sy < FAR_Y0) or (sy > FAR_Y0)
assert BASE_T + 0.75 < SILL_TOP, "screw tips stay inside the sill (1-1/4 high)"

# ---- a small engineering-drawing kit (pixels, y down; 100 px = 1 sheet inch) ------------------
CSS = """
<style>
  .bg{fill:#fff}
  .vis{stroke:#000;stroke-width:1.6;fill:none;stroke-linejoin:round;stroke-linecap:round}
  .thin{stroke:#000;stroke-width:.8;fill:none}
  .hid{stroke:#000;stroke-width:.9;stroke-dasharray:6 3;fill:none}
  .ctr{stroke:#000;stroke-width:.6;stroke-dasharray:20 4 3 4;fill:none}
  .pha{stroke:#000;stroke-width:.8;stroke-dasharray:14 3 3 3 3 3;fill:none}
  .cut{stroke:#000;stroke-width:2.2;stroke-dasharray:22 5 4 5;fill:none}
  .dim{stroke:#000;stroke-width:.7;fill:none}
  .ext{stroke:#000;stroke-width:.5;fill:none}
  .t{font:11px 'Helvetica Neue',Arial,sans-serif;fill:#000}
  .tb{font:600 11px 'Helvetica Neue',Arial,sans-serif;fill:#000}
  .tl{font:600 14px 'Helvetica Neue',Arial,sans-serif;fill:#000}
  .th{font:600 20px 'Helvetica Neue',Arial,sans-serif;fill:#000}
  .ts{font:9.5px 'Helvetica Neue',Arial,sans-serif;fill:#000}
</style>
<defs>
  <marker id="ar" viewBox="0 0 10 6" refX="10" refY="3" markerWidth="9" markerHeight="5.4" orient="auto-start-reverse"><path d="M0,0 L10,3 L0,6z" fill="#000"/></marker>
  <pattern id="mp" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#000" stroke-width=".6"/></pattern>
  <pattern id="wp" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#000" stroke-width=".6"/><line x1="0" y1="0" x2="6" y2="0" stroke="#000" stroke-width=".6"/></pattern>
</defs>
"""


class Sheet:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, []

    def add(self, s):
        self.p.append(s)

    def line(self, x1, y1, x2, y2, cls="vis"):
        self.add(f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')

    def rect(self, x1, y1, x2, y2, cls="vis", fill=None, rx=0):
        x, y = min(x1, x2), min(y1, y2)
        f = f' style="fill:{fill}"' if fill else ""
        r = f' rx="{rx:.1f}"' if rx else ""
        self.add(f'<rect class="{cls}"{f}{r} x="{x:.1f}" y="{y:.1f}" width="{abs(x2 - x1):.1f}" height="{abs(y2 - y1):.1f}"/>')

    def poly(self, pts, cls="vis", fill=None, close=True):
        f = f' style="fill:{fill}"' if fill else ""
        tag = "polygon" if close else "polyline"
        self.add(f'<{tag} class="{cls}"{f} points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')

    def circle(self, x, y, r, cls="vis", fill=None):
        f = f' style="fill:{fill}"' if fill else ""
        self.add(f'<circle class="{cls}"{f} cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')

    def text(self, x, y, s, cls="t", anchor="middle", rot=None):
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        self.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{tr}>{s}</text>')

    def dimh(self, xa, xb, y, label, ya=None, yb=None):
        for xx, yy in ((xa, ya), (xb, yb)):
            if yy is not None:
                sg = 1 if y > yy else -1
                self.line(xx, yy + sg * 3, xx, y + sg * 5, "ext")
        self.add(f'<line class="dim" x1="{xa:.1f}" y1="{y:.1f}" x2="{xb:.1f}" y2="{y:.1f}" marker-start="url(#ar)" marker-end="url(#ar)"/>')
        self.text((xa + xb) / 2, y - 4, label, "t")

    def dimv(self, ya, yb, x, label, xa=None, xb=None, left=True):
        for yy, xx in ((ya, xa), (yb, xb)):
            if xx is not None:
                sg = 1 if x > xx else -1
                self.line(xx + sg * 3, yy, x + sg * 5, yy, "ext")
        self.add(f'<line class="dim" x1="{x:.1f}" y1="{ya:.1f}" x2="{x:.1f}" y2="{yb:.1f}" marker-start="url(#ar)" marker-end="url(#ar)"/>')
        self.text(x - 4 if left else x + 13, (ya + yb) / 2, label, "t", "middle", -90)

    def balloon(self, tx, ty, bx, by, n):
        self.line(bx, by, tx, ty, "thin")
        self.circle(bx, by, 10, "thin", "#fff")
        self.text(bx, by + 4, str(n), "tb")
        self.circle(tx, ty, 1.8, "thin", "#000")

    def frame(self, title, sheet_no, scale_note, drawing_no):
        w, h = self.w, self.h
        self.rect(20, 20, w - 20, h - 20, "vis")
        self.rect(28, 28, w - 28, h - 28, "thin")
        x0, y0, x1, y1 = w - 560, h - 200, w - 28, h - 28
        self.rect(x0, y0, x1, y1, "vis", "#fff")
        for yy in (y0 + 48, y0 + 92, y0 + 121):
            self.line(x0, yy, x1, yy, "thin")
        self.line(x0 + 300, y0 + 92, x0 + 300, y1, "thin")
        self.text(x0 + 10, y0 + 18, "TITLE", "ts", "start")
        self.text(x0 + 10, y0 + 40, title, "th", "start")
        self.text(x0 + 10, y0 + 62, "LEATHER STITCHING PONY, cherry or white oak with walnut jaws", "t", "start")
        self.text(x0 + 10, y0 + 80, "Designed, not built. Every size except the overall envelope is chosen.", "ts", "start")
        self.text(x0 + 10, y0 + 106, f"DWG NO  {drawing_no}", "tb", "start")
        self.text(x0 + 310, y0 + 106, f"SHEET  {sheet_no} OF 2", "tb", "start")
        self.text(x0 + 10, y0 + 138, "UNITS  inches (fractions to 1/16)", "t", "start")
        self.text(x0 + 310, y0 + 138, f"SCALE  {scale_note}", "t", "start")
        self.text(x0 + 10, y0 + 160, "TOL  +/-1/32 unless noted", "ts", "start")
        self.text(x0 + 310, y0 + 160, "BREAK SHARP EDGES 1/32; THIRD ANGLE", "ts", "start")

    def save(self, path, title):
        body = "\n".join(self.p)
        svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
               f'viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{title}">\n'
               f'<title>{title}</title>{CSS}<rect class="bg" width="{self.w}" height="{self.h}"/>\n{body}\n</svg>\n')
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)


class View:
    """Projects (x, y, z) in inches to pixels. kind: front, side, top."""

    def __init__(self, sh, kind, ox, oy, S):
        self.sh, self.kind, self.ox, self.oy, self.S = sh, kind, ox, oy, S

    def P(self, x, y, z):
        if self.kind == "front":      # looking +x from the frame end: y runs right-to-left
            u, v = OA_W - y, z
        elif self.kind == "side":     # looking +y from the clamp side: x runs left-to-right
            u, v = x, z
        else:                         # top: y right-to-left, x up the sheet
            u, v = OA_W - y, x
        return self.ox + u * self.S, self.oy - v * self.S

    def line(self, p, q, cls="vis"):
        a, b = self.P(*p), self.P(*q)
        self.sh.line(a[0], a[1], b[0], b[1], cls)

    def rect(self, p, q, cls="vis", fill=None, rx=0):
        a, b = self.P(*p), self.P(*q)
        self.sh.rect(a[0], a[1], b[0], b[1], cls, fill, rx)

    def poly(self, pts, cls="vis", fill=None, close=True):
        self.sh.poly([self.P(*p) for p in pts], cls, fill, close)

    def circle(self, p, r, cls="vis", fill=None):
        a = self.P(*p)
        self.sh.circle(a[0], a[1], r * self.S, cls, fill)


def arch_pts(n=24):
    """Arch outline (y, z) from the left springpoint over the crown, y running 1.0 .. 2.75."""
    return [(NEAR_T + ARCH_R - ARCH_R * math.cos(math.pi * i / n), SPRING + ARCH_R * math.sin(math.pi * i / n)) for i in range(n + 1)]


# ---- sheet 1: assembly -----------------------------------------------------------------------
def assembly(path):
    sh = Sheet(1700, 1100)
    sh.frame("ASSEMBLY", 1, "views 1:4, section 1:1, iso NTS", "LSP-01")
    S = 25
    top = View(sh, "top", 120, 470, S)
    front = View(sh, "front", 120, 902, S)
    side = View(sh, "side", 470, 902, S)

    # ---------------- front view (from the frame end) ----------------
    sh.text(120 + OA_W * S / 2, 1015, "FRONT (frame end, arch face)", "tl")
    front.rect((0, 0, 0), (0, OA_W, BASE_T))
    front.line((0, 0, BASE_T), (0, 0, OA_H)); front.line((0, OA_W, BASE_T), (0, OA_W, OA_H))
    front.line((0, 0, OA_H), (0, OA_W, OA_H))
    front.line((0, 0, EAVE), (0, OA_W, EAVE))                                    # eave edge
    front.line((0, 0, SPRING), (0, NEAR_T, SPRING), "thin"); front.line((0, FAR_Y0, SPRING), (0, OA_W, SPRING), "thin")
    front.line((0, NEAR_T, BASE_T), (0, NEAR_T, SPRING)); front.line((0, FAR_Y0, BASE_T), (0, FAR_Y0, SPRING))
    front.line((0, NEAR_T, SILL_TOP), (0, FAR_Y0, SILL_TOP))
    front.poly([(0, y, z) for y, z in arch_pts()], "vis", close=False)
    front.rect((0, NEAR_T, SILL_TOP), (0, NEAR_T + BLK_Y, FOOT_Z))                # block
    front.rect((0, NEAR_T, FOOT_Z), (0, BODY_FRONT, FOOT_Z + BODY_H), "pha")      # clamp body
    front.rect((0, BODY_FRONT, SPINDLE_Z - SHOE_H / 2), (0, BODY_FRONT + SHOE_T, SPINDLE_Z + SHOE_H / 2), "vis", "#b8b8b8")
    front.rect((0, PAD_FACE, PAD_Z0), (0, FAR_Y0, PAD_Z1), "vis", "#b8b8b8")
    front.line((0, 0, SLOT_Z0), (0, NEAR_T, SLOT_Z0), "hid"); front.line((0, 0, SLOT_Z1), (0, NEAR_T, SLOT_Z1), "hid")
    cxp = front.P(0, NEAR_T + WIN / 2, 0)[0]
    sh.line(cxp, front.P(0, 0, 0.2)[1], cxp, front.P(0, 0, CROWN + 1.2)[1], "ctr")
    xl_, xr_ = front.P(0, OA_W, 0)[0], front.P(0, 0, 0)[0]          # left and right pixel edges
    ybase = front.P(0, 0, 0)[1]
    sh.dimh(xl_, xr_, ybase + 38, frac(OA_W), ybase, ybase)
    sh.dimh(front.P(0, FAR_Y0, 0)[0], front.P(0, NEAR_T, 0)[0], ybase + 18, frac(WIN), ybase, ybase)
    sh.dimv(front.P(0, 0, 0)[1], front.P(0, 0, OA_H)[1], xr_ + 34, frac(OA_H), xr_, xr_, left=False)
    sh.dimv(front.P(0, 0, SPRING)[1], front.P(0, 0, OA_H)[1], xl_ - 22, frac(HEAD_H) + " head", xl_, xl_)
    sh.balloon(*front.P(0, 0.5, 6.0), xr_ + 74, front.P(0, 0, 6.0)[1], 2)
    sh.balloon(*front.P(0, 3.1, 7.5), xl_ - 62, front.P(0, 0, 8.0)[1], 3)
    sh.balloon(*front.P(0, 1.75, 12.4), xr_ + 74, front.P(0, 0, 12.4)[1], 4)
    sh.balloon(*front.P(0, 1.9, 2.5), xr_ + 74, front.P(0, 0, 2.4)[1], 5)
    sh.balloon(*front.P(0, 1.4, 2.5), xl_ - 62, front.P(0, 0, 2.4)[1], 6)
    sh.balloon(*front.P(0, 2.7, 4.3), xl_ - 62, front.P(0, 0, 4.4)[1], 7)
    sh.balloon(*front.P(0, 1.88, 3.7), xr_ + 74, front.P(0, 0, 3.8)[1], 8)
    sh.balloon(*front.P(0, 0.9, 0.35), xr_ + 74, front.P(0, 0, 0.35)[1], 1)

    # ---------------- side view (from the clamp side) ----------------
    sh.text(470 + 8 * S, 1015, "SIDE (clamp side)", "tl")
    side.rect((0, 0, 0), (OA_L, 0, BASE_T))
    side.poly([(0, 0, BASE_T), (0, 0, EAVE), (FR_D / 2, 0, OA_H), (FR_D, 0, EAVE), (FR_D, 0, BASE_T)], "vis", close=False)
    side.line((0, 0, SPRING), (FR_D, 0, SPRING), "thin")
    a, b = side.P(SLOT_X0, 0, SLOT_Z1), side.P(SLOT_X1, 0, SLOT_Z0)
    sh.rect(a[0], a[1], b[0], b[1], "vis", "#fff", rx=(SLOT_X1 - SLOT_X0) * S / 2)
    side.rect((0.5, 0, FOOT_Z), (1.5, 0, FOOT_Z + BODY_H), "pha")                 # clamp seen through the slot
    side.rect((0.85, 0, FOOT_Z + 0.5), (1.15, 0, FOOT_Z + 1.9), "pha")            # handle, raised
    for sx, sy in SCREWS[:2]:
        side.line((sx - 0.09, 0, 0), (sx - 0.09, 0, BASE_T + 0.75), "hid"); side.line((sx + 0.09, 0, 0), (sx + 0.09, 0, BASE_T + 0.75), "hid")
    cz = side.P(0, 0, SPINDLE_Z)[1]
    sh.line(side.P(-0.6, 0, 0)[0], cz, side.P(2.6, 0, 0)[0], cz, "ctr")
    # cutting plane A-A at the spindle height
    xa, xb = side.P(-1.3, 0, 0)[0], side.P(3.4, 0, 0)[0]
    sh.line(xa, cz, xb, cz, "cut")
    for xx in (xa, xb):
        sh.line(xx, cz, xx, cz - 24, "vis"); sh.poly([(xx, cz - 30), (xx - 4, cz - 20), (xx + 4, cz - 20)], "thin", "#000")
        sh.text(xx, cz - 36, "A", "tl")
    yb = side.P(0, 0, 0)[1]
    sh.dimh(side.P(0, 0, 0)[0], side.P(OA_L, 0, 0)[0], yb + 38, frac(OA_L), yb, yb)
    sh.dimh(side.P(FR_D, 0, 0)[0], side.P(OA_L, 0, 0)[0], yb + 18, frac(TAIL) + " seat", yb, yb)
    sh.dimh(side.P(0, 0, 0)[0], side.P(FR_D, 0, 0)[0], yb + 18, frac(FR_D), yb, yb)
    xl = side.P(0, 0, 0)[0]
    sh.dimv(side.P(0, 0, 0)[1], side.P(0, 0, OA_H)[1], xl - 24, frac(OA_H), xl, xl)
    sh.dimv(side.P(0, 0, 0)[1], side.P(0, 0, EAVE)[1], xl - 50, frac(EAVE) + " eave", xl, xl)
    xr = side.P(FR_D, 0, 0)[0]
    sh.dimv(side.P(0, 0, 0)[1], cz, xr + 34, frac(SPINDLE_Z) + " spindle", xr, xr, left=False)
    sh.dimv(side.P(0, 0, SLOT_Z1)[1], side.P(0, 0, SLOT_Z0)[1], xr + 64, frac(SLOT_Z1 - SLOT_Z0) + " slot", xr, xr, left=False)
    sh.text(side.P(10, 0, 0)[0], side.P(10, 0, 0)[1] - 8, "SEAT BOARD: sit on the tail", "t")
    sh.balloon(*side.P(13, 0, BASE_T / 2), side.P(13, 0, 0)[0], side.P(13, 0, 2.5)[1], 1)
    sh.balloon(*side.P(0.3, 0, 8.0), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 8)[1], 2)
    sh.balloon(*side.P(1.0, 0, 12.7), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 12.7)[1], 4)
    sh.balloon(*side.P(1.0, 0, 4.5), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 5.2)[1], 9)
    sh.balloon(*side.P(0.5, 0, 0.9), side.P(11.5, 0, 0)[0], side.P(11.5, 0, 3.0)[1], 10)
    sh.text(side.P(12.0, 0, 0)[0], side.P(12.0, 0, 3.0)[1] + 4, "#8 x 1-1/2 screws, glued", "ts", "start")

    # ---------------- top view ----------------
    sh.text(120 + OA_W * S / 2, 470 + 38, "TOP", "tl")
    top.rect((0, 0, 0), (OA_L, OA_W, 0))
    top.rect((0, 0, 0), (FR_D, OA_W, 0))
    top.line((FR_D / 2, 0, 0), (FR_D / 2, OA_W, 0))                                # ridge
    for yy in (NEAR_T, FAR_Y0):
        top.line((0, yy, 0), (FR_D, yy, 0), "hid")
    top.rect((SLOT_X0, 0, 0), (SLOT_X1, NEAR_T, 0), "hid")
    top.rect((0.375, NEAR_T, 0), (0.375 + BLK_X, NEAR_T + BLK_Y, 0), "hid")
    top.rect((0.5, -0.9, 0), (1.5, BODY_FRONT, 0), "pha")
    for sx, sy in SCREWS:
        top.circle((sx, sy, 0), 0.09, "hid")
    xr, xl = top.P(0, 0, 0)[0], top.P(0, OA_W, 0)[0]
    sh.dimh(xl, xr, top.P(OA_L, 0, 0)[1] - 22, frac(OA_W), top.P(OA_L, 0, 0)[1], top.P(OA_L, 0, 0)[1])
    sh.dimv(top.P(OA_L, 0, 0)[1], top.P(0, 0, 0)[1], xl - 24, frac(OA_L), xl, xl)
    sh.dimv(top.P(FR_D, 0, 0)[1], top.P(0, 0, 0)[1], xr + 24, frac(FR_D), xr, xr, left=False)

    # ---------------- isometric (pictorial, not to scale) ----------------
    iso(sh, 860, 450, 22)
    sh.text(760, 76, "ISOMETRIC (not to scale)", "tl")

    # ---------------- section A-A (1:1) ----------------
    SS = 100
    sec = View(sh, "top", 1160, 360, SS)
    sh.text(1160 + OA_W * SS / 2, 70, "SECTION A-A at the spindle height (1:1)", "tl")
    for (x0_, x1_) in ((0, SLOT_X0), (SLOT_X1, FR_D)):                           # near leg either side of the slot
        sec.rect((x0_, 0, 0), (x1_, NEAR_T, 0), "vis", "url(#mp)")
    sec.rect((0, FAR_Y0, 0), (FR_D, OA_W, 0), "vis", "url(#mp)")
    sec.rect(((FR_D - PAD_W) / 2, PAD_FACE, 0), ((FR_D + PAD_W) / 2, FAR_Y0, 0), "vis", "url(#wp)")
    sec.rect(((FR_D - SHOE_W) / 2, BODY_FRONT, 0), ((FR_D + SHOE_W) / 2, SHOE_OPEN_FACE, 0), "vis", "url(#wp)")
    sec.rect(((FR_D - SHOE_W) / 2, SHOE_CLOSED_FACE - SHOE_T, 0), ((FR_D + SHOE_W) / 2, SHOE_CLOSED_FACE, 0), "hid")
    sec.rect((0, SHOE_CLOSED_FACE, 0), (FR_D, PAD_FACE, 0), "vis", "#8a8a8a")        # the work, two plies
    sec.rect((0.5, 0.2, 0), (1.5, BODY_FRONT, 0), "pha")                             # clamp body
    sec.line((FR_D / 2, 0.2, 0), (FR_D / 2, SHOE_OPEN_FACE, 0), "ctr")
    sec.line((FR_D / 2, 0.0, 0), (FR_D / 2, -0.5, 0), "ctr")
    bx = lambda y_: sec.P(0, y_, 0)[0]
    by = lambda x_: sec.P(x_, 0, 0)[1]
    sh.dimh(bx(OA_W), bx(0), by(0) + 28, frac(OA_W), by(0), by(0))
    sh.dimh(bx(FAR_Y0), bx(NEAR_T), by(0) + 14, frac(WIN) + " window", by(0), by(0))
    sh.dimh(bx(PAD_FACE), bx(SHOE_OPEN_FACE), by(FR_D) - 14, frac(OPEN_GAP) + " open", by(FR_D), by(FR_D))
    sh.text(bx(1.75), by(FR_D) - 62, "JAWS RELEASED. DASHED SHOE = CLOSED ON THE WORK", "ts")
    for (tx, ty, bx_, by_, txt) in (
            (bx(PAD_FACE + 0.12), by(0.4), bx(PAD_FACE + 0.12) - 70, by(0) + 80, "WALNUT PAD (7)"),
            (bx(SHOE_OPEN_FACE - 0.12), by(0.6), bx(1.5) + 10, by(0) + 80, "WALNUT SHOE (8)"),
            (bx(0.5), by(1.6), bx(0) - 30, by(0) + 80, "NEAR LEG, SLOT (2)")):
        sh.line(tx, ty, bx_, by_ - 12, "thin"); sh.text(bx_, by_, txt, "ts")
    sh.text(bx(0.0) + 4, by(1.9) - 6, "WORK (two plies, 0.15)", "ts", "start")

    # ---------------- parts list ----------------
    px0, py0 = 1160, 470
    rows = [("NO", "PART", "QTY", "MATERIAL", "SIZE (T x W x L)"),
            ("1", "Seat board", "1", "Cherry / W. oak", f"{frac(BASE_T)} x {frac(OA_W)} x {frac(OA_L)}"),
            ("2", "Near leg (slot)", "1", "Cherry / W. oak", f"{frac(NEAR_T)} x {frac(FR_D)} x {frac(LEG_H)}"),
            ("3", "Far leg", "1", "Cherry / W. oak", f"{frac(FAR_T)} x {frac(FR_D)} x {frac(LEG_H)}"),
            ("4", "Head (arch, gable)", "1", "Cherry / W. oak", f"{frac(OA_W)} x {frac(FR_D)} x {frac(HEAD_H)}"),
            ("5", "Sill (grain along x)", "1", "Cherry / W. oak", f"{frac(WIN)} x {frac(FR_D)} x {frac(SILL_TOP - BASE_T)}"),
            ("6", "Clamp block", "1", "Cherry / W. oak", f"{frac(BLK_Y)} x {frac(BLK_X)} x {frac(BLK_H)}"),
            ("7", "Jaw pad", "1", "Walnut", f"{frac(PAD_T)} x {frac(PAD_W)} x {frac(PAD_H)}"),
            ("8", "Shoe", "1", "Walnut", f"{frac(SHOE_T)} x {frac(SHOE_W)} x {frac(SHOE_H)}"),
            ("9", "Push-pull toggle clamp", "1", "Purchased", f"stroke {frac(STROKE_MIN)} or more"),
            ("10", "Wood screw, flat head", "5", "Steel", "#8 x 1-1/2")]
    colx = [0, 36, 206, 246, 346, 500]
    for i, r in enumerate(rows):
        yy = py0 + i * 26
        sh.line(px0, yy, px0 + colx[-1], yy, "thin")
        for cx_, txt in zip(colx[:-1], r):
            sh.text(px0 + cx_ + 6, yy + 18, txt, "tb" if i == 0 else "t", "start")
    sh.line(px0, py0 + len(rows) * 26, px0 + colx[-1], py0 + len(rows) * 26, "thin")
    for cx_ in colx:
        sh.line(px0 + cx_, py0, px0 + cx_, py0 + len(rows) * 26, "thin")
    ny = py0 + len(rows) * 26 + 24
    for i, n in enumerate(("NOTES",
                           "1. Glue with Titebond III. Sill glued between the legs, side grain to side grain.",
                           "2. Domino 8 x 40 (near leg) and 5 x 30 (far leg) join the legs to the head.",
                           "3. Clamp-dependent sizes (block, slot, shoe hole) are set once the clamp is bought.",
                           "4. Overall 14-1/2 x 16 x 3-1/2 is stated (BuckleGuy); the rest is chosen.")):
        sh.text(px0, ny + i * 17, n, "tb" if i == 0 else "ts", "start")
    sh.save(path, "Leather stitching pony, assembly sheet")


# ---- isometric (pictorial) ----------------------------------------------------------------------
def iso(sh, ox, oy, S):
    c30, s30 = math.cos(math.radians(30)), 0.5

    def P(x, y, z):
        return ox + (y - x) * c30 * S, oy - z * S - (x + y) * s30 * S

    def face(pts, fill):
        sh.poly([P(*p) for p in pts], "vis", fill)

    def box(x0, x1, y0, y1, z0, z1, tone="m"):
        t = {"m": ("#ffffff", "#ececec", "#d4d4d4"), "w": ("#c8c8c8", "#a9a9a9", "#8f8f8f")}[tone]
        face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], t[0])          # top
        face([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], t[1])          # x = x0 face
        face([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], t[2])          # y = y0 face

    boxes = [  # farthest first: (x0, x1, y0, y1, z0, z1, tone)
        (0, OA_L, 0, OA_W, 0, BASE_T, "m"),
        (0, FR_D, NEAR_T, FAR_Y0, BASE_T, SILL_TOP, "m"),
        (0, FR_D, FAR_Y0, OA_W, BASE_T, SPRING, "m"),
        ((FR_D - PAD_W) / 2, (FR_D + PAD_W) / 2, PAD_FACE, FAR_Y0, PAD_Z0, PAD_Z1, "w"),
        ((FR_D - BLK_X) / 2, (FR_D + BLK_X) / 2, NEAR_T, NEAR_T + BLK_Y, SILL_TOP, FOOT_Z, "m"),
        (0.5, 1.5, 0.4, BODY_FRONT, FOOT_Z, FOOT_Z + BODY_H, "m"),                    # clamp body stand-in
        ((FR_D - SHOE_W) / 2, (FR_D + SHOE_W) / 2, BODY_FRONT, SHOE_OPEN_FACE, SPINDLE_Z - SHOE_H / 2, SPINDLE_Z + SHOE_H / 2, "w"),
    ]
    for b in boxes:
        box(*b)
    box(0, FR_D, 0, NEAR_T, BASE_T, SPRING, "m")                                         # near leg
    face([(SLOT_X0, 0, SLOT_Z0), (SLOT_X1, 0, SLOT_Z0), (SLOT_X1, 0, SLOT_Z1), (SLOT_X0, 0, SLOT_Z1)], "#333")
    box(0.85, 1.15, -0.9, 0.0, FOOT_Z + 0.5, FOOT_Z + 0.9, "m")                          # handle
    # head: the y = 0 pentagon, the x = 0 face with the arch cut out, and the front slope
    face([(0, 0, SPRING), (FR_D, 0, SPRING), (FR_D, 0, EAVE), (FR_D / 2, 0, OA_H), (0, 0, EAVE)], "#d4d4d4")
    pts = [(0, 0, SPRING), (0, NEAR_T, SPRING)] + [(0, y, z) for y, z in arch_pts()] + \
          [(0, OA_W, SPRING), (0, OA_W, EAVE), (0, 0, EAVE)]
    face(pts, "#ececec")
    face([(0, 0, EAVE), (0, OA_W, EAVE), (FR_D / 2, OA_W, OA_H), (FR_D / 2, 0, OA_H)], "#ffffff")
    sh.text(*P(15.0, 1.75, 1.4), "TAIL", "ts")


# ---- sheet 2: parts ----------------------------------------------------------------------------
def parts(path):
    sh = Sheet(1700, 1100)
    sh.frame("PARTS", 2, "1:2.5 (parts)", "LSP-02")
    S = 40

    def pv(ox, oy):
        return lambda u, v: (ox + u * S, oy - v * S)

    # ---- 1 seat board, plan (u = x, v = y; y = 0 at the bottom, the clamp side)
    P = pv(80, 270)
    sh.text(80, 66, "1  SEAT BOARD  cherry or white oak, 3/4 thick, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(OA_L, OA_W), "vis")
    sh.rect(*P(0, 0), *P(FR_D, OA_W), "thin")
    sh.text(*P(FR_D + 0.15, 3.1), "frame footprint", "ts", "start")
    for sx, sy in SCREWS:
        a = P(sx, sy)
        sh.circle(a[0], a[1], 0.09 * S, "vis"); sh.circle(a[0], a[1], 0.17 * S, "thin")
        sh.line(a[0] - 8, a[1], a[0] + 8, a[1], "ctr"); sh.line(a[0], a[1] - 8, a[0], a[1] + 8, "ctr")
    y0 = P(0, 0)[1]
    sh.dimh(P(0, 0)[0], P(OA_L, 0)[0], y0 + 38, frac(OA_L), y0, y0)
    ytop = P(0, OA_W)[1]
    sh.dimh(P(0, 0)[0], P(0.5, 0)[0], ytop - 30, frac(0.5), ytop, ytop)
    sh.dimh(P(0.5, 0)[0], P(1.5, 0)[0], ytop - 16, "1", ytop, ytop)
    sh.dimv(P(0, 0)[1], P(0, OA_W)[1], P(0, 0)[0] - 30, frac(OA_W), P(0, 0)[0], P(0, 0)[0])
    xr = P(FR_D, 0)[0]
    for k, yy in enumerate((0.5, 1.875, 3.125)):
        sh.dimv(P(0, 0)[1], P(0, yy)[1], xr + 36 + 30 * k, frac(yy), xr, xr, left=False)
    sh.text(P(6.0, 2.4)[0], P(6.0, 2.4)[1], "5 x #8 flat-head screws up through the board: pilot 9/64, countersink 3/8, from the bottom.", "ts", "start")
    sh.text(P(6.0, 1.9)[0], P(6.0, 1.9)[1], "Glue the frame to the board first. Round the tail's corners 1/2 R; ease the top edges 1/8.", "ts", "start")

    # ---- 4 head
    hx, hy = 900, 280
    sh.text(hx, 70, "4  HEAD  cherry / white oak, qty 1", "tl", "start")
    P = pv(hx, hy)
    sh.text(hx, 92, "front (arch face)", "ts", "start")
    arc = [P(y, z - SPRING) for y, z in arch_pts()]
    sh.poly([P(0, 0), P(0, EAVE - SPRING), P(OA_W, EAVE - SPRING), P(OA_W, 0)] [::-1] + arc[::-1], "vis")
    sh.line(*P(0, EAVE - SPRING), *P(OA_W, EAVE - SPRING), "thin")
    y0 = P(0, 0)[1]
    sh.dimh(P(0, 0)[0], P(OA_W, 0)[0], y0 + 38, frac(OA_W), y0, y0)
    sh.dimh(P(NEAR_T, 0)[0], P(FAR_Y0, 0)[0], y0 + 18, frac(WIN) + " arch, R " + frac(ARCH_R), y0, y0)
    sh.dimv(P(0, 0)[1], P(0, HEAD_H)[1], P(0, 0)[0] - 28, frac(HEAD_H) + " ridge", P(0, 0)[0], P(0, 0)[0])
    sh.dimv(P(0, 0)[1], P(0, EAVE - SPRING)[1], P(0, 0)[0] - 58, frac(EAVE - SPRING) + " eave", P(0, 0)[0], P(0, 0)[0])
    sh.dimv(P(0, 0)[1], P(0, CROWN - SPRING)[1], P(OA_W, 0)[0] + 30, frac(CROWN - SPRING) + " crown", P(OA_W, 0)[0], P(OA_W, 0)[0], left=False)
    sx0 = hx + 240
    P2 = pv(sx0, hy)
    sh.text(sx0, 92, "side", "ts", "start")
    sh.poly([P2(0, 0), P2(0, EAVE - SPRING), P2(FR_D / 2, HEAD_H), P2(FR_D, EAVE - SPRING), P2(FR_D, 0)], "vis")
    sh.dimh(P2(0, 0)[0], P2(FR_D, 0)[0], P2(0, 0)[1] + 38, frac(FR_D), P2(0, 0)[1], P2(0, 0)[1])
    for i, t in enumerate(("Underside: mortise 8 x 40 on the near leg's line (y = 1/2),",
                           "5 x 30 on the far leg's (y = 3-1/8), centered on x = 1, 5/8 deep.",
                           "Cut the mortises first, then the arch: R 7/8, 1-3/4 wide, 7/8 high.")):
        sh.text(hx, P(0, 0)[1] + 72 + i * 13, t, "ts", "start")

    # ---- 5 sill, 6 block
    P = pv(1340, 280)
    sh.text(1340, 70, "5  SILL  cherry / oak, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(WIN, SILL_TOP - BASE_T), "vis")
    sh.text(P(0, 0)[0], P(0, SILL_TOP - BASE_T)[1] - 10, "grain along the 2 in length", "ts", "start")
    sh.dimh(P(0, 0)[0], P(WIN, 0)[0], P(0, 0)[1] + 28, frac(WIN), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, SILL_TOP - BASE_T)[1], P(0, 0)[0] - 24, frac(SILL_TOP - BASE_T), P(0, 0)[0], P(0, 0)[0])
    P = pv(1340, 560)
    sh.text(1340, 440, "6  CLAMP BLOCK  cherry / oak, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(BLK_Y, BLK_H), "vis")
    sh.dimh(P(0, 0)[0], P(BLK_Y, 0)[0], P(0, 0)[1] + 28, frac(BLK_Y), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, BLK_H)[1], P(0, 0)[0] - 24, frac(BLK_H), P(0, 0)[0], P(0, 0)[0])
    sh.text(1340, P(0, 0)[1] + 52, f"{frac(BLK_X)} long; glue to the near leg and the sill.", "ts", "start")
    sh.text(1340, P(0, 0)[1] + 64, "Drill and tap its top to the clamp's foot.", "ts", "start")

    # ---- 2 near leg, 3 far leg
    for (ox, num, name, t, near) in ((110, 2, "NEAR LEG", NEAR_T, True), (470, 3, "FAR LEG", FAR_T, False)):
        P = pv(ox, 830)
        sh.text(ox - 30, 372, f"{num}  {name}  cherry / oak, {frac(t)} thick, qty 1", "tl", "start")
        sh.rect(*P(0, 0), *P(FR_D, LEG_H), "vis")
        zl = lambda z: z - BASE_T
        xl0 = P(0, 0)[0]
        if near:
            a, b = P(SLOT_X0, zl(SLOT_Z1)), P(SLOT_X1, zl(SLOT_Z0))
            sh.rect(a[0], a[1], b[0], b[1], "vis", "#fff", rx=(SLOT_X1 - SLOT_X0) * S / 2)
            sh.dimv(P(0, 0)[1], P(0, zl(SLOT_Z0))[1], xl0 - 28, frac(zl(SLOT_Z0)), xl0, xl0)
            sh.dimv(P(0, zl(SLOT_Z0))[1], P(0, zl(SLOT_Z1))[1], xl0 - 28, frac(SLOT_Z1 - SLOT_Z0), xl0, xl0)
            yt = P(0, LEG_H)[1]
            sh.dimh(P(0, 0)[0], P(SLOT_X0, 0)[0], yt - 20, frac(SLOT_X0), yt, yt)
            sh.dimh(P(SLOT_X0, 0)[0], P(SLOT_X1, 0)[0], yt - 20, frac(SLOT_X1 - SLOT_X0), yt, yt)
            sh.text(P(FR_D, 4.0)[0] + 40, P(FR_D, 4.0)[1], "Slot 5/8 wide, full R ends,", "ts", "start")
            sh.text(P(FR_D, 4.0)[0] + 40, P(FR_D, 4.0)[1] + 12, "through the 1 in thickness.", "ts", "start")
            mort = (8, 40)
        else:
            pz0, pz1 = PAD_Z0 - BASE_T, PAD_Z1 - BASE_T
            sh.rect(*P((FR_D - PAD_W) / 2, pz0), *P((FR_D + PAD_W) / 2, pz1), "hid")
            sh.dimv(P(0, 0)[1], P(0, pz0)[1], xl0 - 28, frac(pz0), xl0, xl0)
            sh.dimv(P(0, pz0)[1], P(0, pz1)[1], xl0 - 28, frac(PAD_H) + " pad", xl0, xl0)
            sh.text(P(FR_D, 6.0)[0] + 40, P(FR_D, 6.0)[1], "Glue the pad on the inner face", "ts", "start")
            sh.text(P(FR_D, 6.0)[0] + 40, P(FR_D, 6.0)[1] + 12, "before the legs are assembled.", "ts", "start")
            mort = (5, 30)
        mw = mort[1] / 25.4
        sh.rect(*P((FR_D - mw) / 2, LEG_H - 0.59), *P((FR_D + mw) / 2, LEG_H), "hid")
        sh.text(xl0, P(0, LEG_H)[1] - 42, f"top end: Domino {mort[0]} x {mort[1]}, 5/8 deep, centered", "ts", "start")
        sh.dimh(P(0, 0)[0], P(FR_D, 0)[0], P(0, 0)[1] + 28, frac(FR_D), P(0, 0)[1], P(0, 0)[1])
        xr2 = P(FR_D, 0)[0]
        sh.dimv(P(0, 0)[1], P(0, LEG_H)[1], xr2 + 28, frac(LEG_H), xr2, xr2, left=False)

    # ---- 7 pad, 8 shoe
    P = pv(760, 830)
    sh.text(720, 690, "7  JAW PAD  walnut, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(PAD_W, PAD_H), "vis", "#c8c8c8")
    sh.dimh(P(0, 0)[0], P(PAD_W, 0)[0], P(0, 0)[1] + 28, frac(PAD_W), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, PAD_H)[1], P(0, 0)[0] - 24, frac(PAD_H), P(0, 0)[0], P(0, 0)[0])
    sh.text(P(PAD_W, 0)[0] + 24, P(0, PAD_H / 2)[1], f"{frac(PAD_T)} thick; glue to the far leg's face,", "ts", "start")
    sh.text(P(PAD_W, 0)[0] + 24, P(0, PAD_H / 2)[1] + 12, "centered on the spindle height.", "ts", "start")
    P = pv(760, 560)
    sh.text(720, 460, "8  SHOE  walnut, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(SHOE_W, SHOE_H), "vis", "#c8c8c8")
    a = P(SHOE_W / 2, SHOE_H / 2)
    sh.circle(a[0], a[1], 0.0625 * S, "vis")
    sh.line(a[0] - 10, a[1], a[0] + 10, a[1], "ctr"); sh.line(a[0], a[1] - 10, a[0], a[1] + 10, "ctr")
    sh.dimh(P(0, 0)[0], P(SHOE_W, 0)[0], P(0, 0)[1] + 28, frac(SHOE_W), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, SHOE_H)[1], P(0, 0)[0] - 24, frac(SHOE_H), P(0, 0)[0], P(0, 0)[0])
    sh.text(P(SHOE_W, 0)[0] + 24, P(0, SHOE_H / 2)[1], f"{frac(SHOE_T)} thick; centered 1/8 hole", "ts", "start")
    sh.text(P(SHOE_W, 0)[0] + 24, P(0, SHOE_H / 2)[1] + 12, "for the spindle tip; size to the clamp.", "ts", "start")

    ny = 700
    for i, n in enumerate(("NOTES",
                           "Frame: cherry (Janka about 950 lbf) or white oak (about 1360). Walnut jaws: about 1010 lbf, open-pored,",
                           "so the faces may take spindle marks; whether they mark leather is untested. Use one frame species.",
                           "The photos also show four small holes below the slot and a toe wedge at the foot;",
                           "neither is modeled here. Slot, block and shoe sizes follow the clamp once it is bought.")):
        sh.text(1160, ny + i * 17, n, "tb" if i == 0 else "ts", "start")
    sh.save(path, "Leather stitching pony, parts sheet")


def cut_list():
    rows = [("Seat board", 1, "frame", BASE_T, OA_W, OA_L), ("Near leg", 1, "frame", NEAR_T, FR_D, LEG_H),
            ("Far leg", 1, "frame", FAR_T, FR_D, LEG_H), ("Head", 1, "frame", OA_W, FR_D, HEAD_H),
            ("Sill", 1, "frame", WIN, FR_D, SILL_TOP - BASE_T), ("Clamp block", 1, "frame", BLK_Y, BLK_X, BLK_H),
            ("Jaw pad", 1, "walnut", PAD_T, PAD_W, PAD_H), ("Shoe", 1, "walnut", SHOE_T, SHOE_W, SHOE_H)]
    tot = {}
    for name, q, sp, t, w, l in rows:
        bf = q * t * w * l / 144
        tot[sp] = tot.get(sp, 0) + bf
        print(f"{name:12s} {q} {sp:7s} {frac(t):>6s} x {frac(w):>6s} x {frac(l):>7s}   {bf:.3f} bf")
    for sp, v in tot.items():
        print(f"finished {sp}: {v:.2f} bf")


def main():
    os.makedirs(OUT, exist_ok=True)
    assembly(os.path.join(OUT, "leather-pony-assembly.svg"))
    parts(os.path.join(OUT, "leather-pony-parts.svg"))
    p = lambda k, v: print(f"{k:28s} {v}")
    p("envelope H x L x W", f"{OA_H} x {OA_L} x {OA_W}")
    p("legs / head / eave", f"legs {LEG_H} tall; head {HEAD_H} at the ridge; eave z {EAVE}; crown z {CROWN}")
    p("head wall over the arch", f"{HEAD_FRONT_WALL} at the eaves")
    p("jaws open / travel / stroke", f"{OPEN_GAP:.4f} / {TRAVEL:.4f} on {LEATHER} / need {STROKE_MIN}+")
    p("pad face y / shoe face y", f"{PAD_FACE:.4f} / {SHOE_OPEN_FACE:.4f} released, {SHOE_CLOSED_FACE:.4f} closed")
    p("spindle z / pad z", f"{SPINDLE_Z:.4f} / {PAD_Z0:.4f}..{PAD_Z1:.4f}")
    p("tail", TAIL)
    cut_list()


if __name__ == "__main__":
    main()
