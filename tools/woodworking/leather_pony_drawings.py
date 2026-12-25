#!/usr/bin/env python3
"""Engineering drawings and numbers for the leather stitching pony (seat-board clam with a rocking arm).

Usage: python3 tools/woodworking/leather_pony_drawings.py
Writes public/static/woodworking/leather-pony-{assembly,parts}.svg (two 17 x 11 in sheets) and prints the
numbers the page uses. Standard library plus the `frac` helper from modern_craftsman_drawings.py.

Axes (inches): x runs along the seat board from the frame end (x = 0) to the tail (x = 16); y runs across
it (y = 0 is the clamp side, where the handle slot is); z is height above the floor. The seat board's top is
z = BASE_T.

How it works (read from a maker's video of a similar pony and photos of Lee Valley's; an inference, not a copy
of anyone's drawings): the frame is one stiff piece with two upright rails (arms) joined by a block at the
bottom. The thick rail (y 0..1) carries the toggle clamp's block and the handle slot. The thin rail flexes.
Both rails end in flat-topped head halves; a vertical slit between the halves is the jaws, faced with walnut. The
clamp's stud passes through the thin rail with a nut each side; pulling it bends that rail in, so the jaws
close on the work at the top (push opens them). The work hangs through the slit with its seam edge above the
head. The seat board is a separate plank that the frame stands on; sit on it, or clamp it to a bench.
Overall 14.5 x 16 x 3.5 in is the BuckleGuy pony's "dimensions when assembled" (stated); the rest is chosen.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))


def frac(v):
    """Inches to a label such as 1 13/16" or 3/8", nearest 1/16, with a space after the whole number."""
    glyph = {2: "⅛", 4: "¼", 6: "⅜", 8: "½", 10: "⅝", 12: "¾", 14: "⅞"}
    n = round(v * 16)
    whole, rem = divmod(n, 16)
    if rem == 0:
        return f"{whole}″"
    f = glyph.get(rem, f"{rem}/16")
    return (f"{whole} " if whole and rem not in glyph else (f"{whole}" if whole else "")) + f + "″"

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "static", "woodworking")

# ---- envelope (stated: BuckleGuy) ------------------------------------------------------------
OA_H, OA_L, OA_W = 14.5, 16.0, 3.5

# ---- chosen ----------------------------------------------------------------------------------
BASE_T = 0.75
FR_D = 2.0                                   # frame depth along the board (x)
FIX_T, WIN, MOV_T = 1.0, 1.75, 0.75          # across y: fixed leg, window, moving plank
SPRING = 10.75                               # arch springline = leg tops
GABLE_RISE = 0.0                             # flat, horizontal tops on both arms (video frames); was a 45 deg gable
THETA = 0.0                                  # the slit is vertical (video)
FACE_T = 0.125                               # walnut facing on each jaw face
JAW_OPEN_H = 0.20                            # released gap between the two walnut faces, measured along y
STEP_H = 0.75                                # the block is rebated: its lower step joins the thin rail, below the flex
MOD_E = 1.4e6                                # psi, cherry (est.); white oak is stiffer
LEATHER = 0.15                               # two plies of 5 oz
BLK_Y1, BLK_X0, BLK_X1 = 2.625, 0.25, 1.75   # clamp block: y 1.0 .. 2.625, x 1/4 .. 1-3/4
FOOT_Z = 3.0                                 # block top = clamp foot
SPINDLE_Z = FOOT_Z + 9 / 16                  # stud axis above the floor (est., suits a small clamp)
CLAMP_BACK_Y, CLAMP_FRONT_Y, BODY_H = 0.5, 2.2, 1.0625   # clamp body envelope (est.)
HOLE_D, CBORE_D, CBORE_DEPTH = 5 / 16, 0.75, 0.375       # stud hole and nut counterbore in the plank's outer face
SLOT_X0, SLOT_X1 = 11 / 16, 21 / 16          # 5/8 slot in the fixed leg for the handle
SLOT_Z0, SLOT_Z1 = 2.9375, 5.4375
STROKE_MIN = 0.25                            # clamp stroke to look for (travel at the stud is far smaller)
SCREWS = [(0.5, 0.5), (1.5, 0.5), (0.6, 1.8), (1.4, 1.8)]   # (x, y) up through the board: fixed leg, block

# ---- derived ---------------------------------------------------------------------------------
WIN_Y0, WIN_Y1 = FIX_T, FIX_T + WIN          # window 1.0 .. 2.75
MOV_Y0 = WIN_Y1                              # plank inner face 2.75
ARCH_R, ARCH_CY = WIN / 2, FIX_T + WIN / 2   # arch radius and centre y (1.875)
EAVE = OA_H - GABLE_RISE
LEG_H = SPRING - BASE_T
HEAD_H = OA_H - SPRING
TAIL = OA_L - FR_D
TAN = math.tan(THETA)
FACE_H = FACE_T / math.cos(THETA)            # facing thickness along y
WOOD_GAP_H = JAW_OPEN_H + 2 * FACE_H         # gap between the two wood faces along y
M_FACE_Y0 = ARCH_CY + WOOD_GAP_H / 2         # the slit is centred on the arch: moving half wood face
STEP_Z = BASE_T + STEP_H                     # top of the block's step; the thin rail flexes above it


def zarch(y):
    return SPRING + math.sqrt(max(ARCH_R ** 2 - (y - ARCH_CY) ** 2, 0.0))


ZM_B = zarch(M_FACE_Y0)                      # moving cap's face meets the arch here


def yM(z):                                   # moving cap's wood face
    return M_FACE_Y0 + TAN * (z - ZM_B)


def yF(z):                                   # fixed head's wood face
    return yM(z) - WOOD_GAP_H


def _solve_fixed_bottom():                   # F face meets the arch's left shoulder
    lo, hi = SPRING, SPRING + ARCH_R
    g = lambda z: yF(z) - (ARCH_CY - math.sqrt(max(ARCH_R ** 2 - (z - SPRING) ** 2, 0.0)))
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


ZF_B = _solve_fixed_bottom()
YF_B = yF(ZF_B)
Z_PIVOT = STEP_Z                             # the thin rail flexes as a cantilever from the block step
A_STUD = SPINDLE_Z - Z_PIVOT                 # stud height above the flex
L_ARM = OA_H - Z_PIVOT
TIP_RATIO = 1 + 3 * (L_ARM - A_STUD) / (2 * A_STUD)       # tip travel per unit of stud travel (cantilever)
JAW_CLOSE_H = JAW_OPEN_H - LEATHER / math.cos(THETA)      # each jaw must close this much in total
STUD_TRAVEL = JAW_CLOSE_H / TIP_RATIO
I_RAIL = FR_D * MOV_T ** 3 / 12
STUD_FORCE = 3 * MOD_E * I_RAIL / A_STUD ** 3 * STUD_TRAVEL   # lbf the clamp must pull to close on the work
JAW_OPEN_PERP = JAW_OPEN_H * math.cos(THETA)
BLK_GAP = MOV_Y0 - BLK_Y1
STUD_END_Y = OA_W - CBORE_DEPTH             # stud tip inside the counterbore

# ---- checks ----------------------------------------------------------------------------------
assert abs(FIX_T + WIN + MOV_T - OA_W) < 1e-9, "fixed leg + window + plank must make 3-1/2"
assert GABLE_RISE == 0, "arm tops are flat and horizontal"
assert WIN_Y0 < YF_B < ARCH_CY, "fixed face must land on the arch's left shoulder"
assert ARCH_CY < M_FACE_Y0 < WIN_Y1, "moving face must land on the arch's right shoulder"
assert OA_W - yM(OA_H) >= 1.0, "moving head half too thin"
assert yF(OA_H) >= 1.5, "fixed head half too thin"
assert yF(OA_H) < yM(OA_H) < OA_W
assert OA_H - zarch(ARCH_CY) >= 2.5, "head over the arch too thin"
assert SLOT_Z0 < FOOT_Z < SLOT_Z1 and SPINDLE_Z + BODY_H - 0.5 < SLOT_Z1, "handle and body clear the slot"
assert (FR_D - (SLOT_X1 - SLOT_X0)) / 2 >= 0.5, "leg wall beside the slot"
assert BLK_GAP >= 0.125, "block must stop short of the flexing rail"
assert BLK_X1 - BLK_X0 <= FR_D - 0.25 and CLAMP_FRONT_Y <= BLK_Y1
assert 0 < JAW_CLOSE_H < JAW_OPEN_H, "jaws must close on the work"
assert STUD_TRAVEL <= STROKE_MIN, "stud travel must fit the clamp's stroke"
assert STUD_FORCE <= 250, "thin rail too stiff for a small toggle clamp"
assert STEP_Z + 0.75 <= FOOT_Z and BLK_Y1 < WIN_Y1, "block step under the clamp block"
assert CBORE_D < FR_D - 0.5 and CBORE_DEPTH < MOV_T - 0.25, "counterbore leaves wood"
# Domino 8 x 40 into the 1 in fixed leg's end, 5 x 30 into the 3/4 in plank's end (mortise 15 mm deep);
# the 40 and 30 run along x (2 in = 50.8 mm)
assert FIX_T * 25.4 >= 3 * 8 and MOV_T * 25.4 >= 3 * 5 and FR_D * 25.4 >= 40 + 8
for sx, sy in SCREWS:
    assert (sy < FIX_T) or (FIX_T < sy < BLK_Y1)
    assert BLK_X0 + 0.15 < sx < BLK_X1 - 0.15 or sy < FIX_T
assert BASE_T + 0.75 < FOOT_Z, "screw tips stay inside the block and leg"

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
WAL = "#a8a8a8"      # walnut tone in views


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


def arch_pts(y0, y1, n=20):
    """Arch outline (y, z) between two y values on the arch."""
    a0 = math.acos(max(-1, min(1, (ARCH_CY - y0) / ARCH_R)))
    a1 = math.acos(max(-1, min(1, (ARCH_CY - y1) / ARCH_R)))
    return [(ARCH_CY - ARCH_R * math.cos(a0 + (a1 - a0) * i / n), SPRING + ARCH_R * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def fixed_head():
    """Fixed head in the front view (y, z), x = 0 face, to the ridge height."""
    return [(0, SPRING), (WIN_Y0, SPRING)] + arch_pts(WIN_Y0, YF_B) + [(yF(OA_H), OA_H), (0, OA_H)]


def moving_cap():
    return [(WIN_Y1, SPRING), (OA_W, SPRING), (OA_W, OA_H), (yM(OA_H), OA_H), (M_FACE_Y0, ZM_B)] + arch_pts(M_FACE_Y0, WIN_Y1)[::-1][1:-1][::-1][::-1] + [(WIN_Y1, SPRING)]


def moving_cap_pts():
    arc = arch_pts(WIN_Y1, M_FACE_Y0)                      # from (2.75, 10.75) up to the face's foot
    return [(OA_W, SPRING), (OA_W, OA_H), (yM(OA_H), OA_H)] + arc[::-1][:1] + arc[::-1] + [(OA_W, SPRING)][:0]


# ---- sheet 1: assembly -----------------------------------------------------------------------
def assembly(path):
    sh = Sheet(1700, 1100)
    sh.frame("ASSEMBLY", 1, "1:4 / 1:1 / 1:2", "LSP-01")
    S = 25
    top = View(sh, "top", 120, 470, S)
    front = View(sh, "front", 120, 902, S)
    side = View(sh, "side", 470, 902, S)

    def front_features(v, full=True):
        """Everything on the front (arch) face, shared by the front view and the jaw detail."""
        fh = [(0, SPRING), (WIN_Y0, SPRING)] + arch_pts(WIN_Y0, YF_B) + [(yF(OA_H), OA_H), (0, OA_H)]
        mc = [(OA_W, SPRING), (OA_W, OA_H), (yM(OA_H), OA_H), (M_FACE_Y0, ZM_B)] + arch_pts(M_FACE_Y0, WIN_Y1)[1:]
        v.poly([(0, y, z) for y, z in fh], "vis", "#fff")
        v.poly([(0, y, z) for y, z in mc], "vis", "#fff")
        # walnut facings, glued on the two faces
        v.poly([(0, YF_B, ZF_B), (0, yF(OA_H), OA_H), (0, yF(OA_H) + FACE_H, OA_H), (0, YF_B + FACE_H, ZF_B)], "vis", WAL)
        v.poly([(0, M_FACE_Y0, ZM_B), (0, yM(OA_H), OA_H), (0, yM(OA_H) - FACE_H, OA_H), (0, M_FACE_Y0 - FACE_H, ZM_B)], "vis", WAL)
        v.line((0, 0, EAVE), (0, YF_B if False else yF(EAVE), EAVE), "thin")
        v.line((0, yM(EAVE), EAVE), (0, OA_W, EAVE), "thin")

    # ---------------- front view (from the frame end) ----------------
    sh.text(120 + OA_W * S / 2, 1015, "FRONT (frame end, arch face)", "tl")
    front.rect((0, 0, 0), (0, OA_W, BASE_T))
    front.rect((0, 0, BASE_T), (0, FIX_T, SPRING))                                  # fixed leg
    front.rect((0, MOV_Y0, BASE_T), (0, OA_W, SPRING))                              # moving plank
    front.rect((0, FIX_T, BASE_T), (0, BLK_Y1, FOOT_Z))                             # block
    front.rect((0, BLK_Y1, BASE_T), (0, WIN_Y1, STEP_Z))                            # its step, under the thin rail
    front.rect((0, FIX_T, FOOT_Z), (0, CLAMP_FRONT_Y, FOOT_Z + BODY_H), "pha")      # clamp body
    front.line((0, CLAMP_FRONT_Y, SPINDLE_Z), (0, STUD_END_Y, SPINDLE_Z), "vis")    # stud
    front_features(front)
    front.line((0, 0, SLOT_Z0), (0, FIX_T, SLOT_Z0), "hid"); front.line((0, 0, SLOT_Z1), (0, FIX_T, SLOT_Z1), "hid")
    cxp = front.P(0, ARCH_CY, 0)[0]
    sh.line(cxp, front.P(0, 0, 0.2)[1], cxp, front.P(0, 0, OA_H + 0.8)[1], "ctr")
    xl_, xr_ = front.P(0, OA_W, 0)[0], front.P(0, 0, 0)[0]
    ybase = front.P(0, 0, 0)[1]
    sh.dimh(xl_, xr_, ybase + 38, frac(OA_W), ybase, ybase)
    sh.dimh(front.P(0, WIN_Y1, 0)[0], front.P(0, WIN_Y0, 0)[0], ybase + 18, frac(WIN), ybase, ybase)
    sh.dimv(front.P(0, 0, 0)[1], front.P(0, 0, OA_H)[1], xr_ + 34, frac(OA_H), xr_, xr_, left=False)
    sh.dimv(front.P(0, 0, SPRING)[1], front.P(0, 0, OA_H)[1], xl_ - 22, frac(HEAD_H) + " head", xl_, xl_)
    sh.balloon(*front.P(0, 0.5, 6.0), xr_ + 74, front.P(0, 0, 6.0)[1], 2)
    sh.balloon(*front.P(0, 0.4, 12.4), xr_ + 74, front.P(0, 0, 12.4)[1], 3)
    sh.balloon(*front.P(0, 3.1, 7.5), xl_ - 62, front.P(0, 0, 8.0)[1], 4)
    sh.balloon(*front.P(0, 3.2, 12.6), xl_ - 62, front.P(0, 0, 12.8)[1], 5)
    sh.balloon(*front.P(0, 1.6, 2.2), xr_ + 74, front.P(0, 0, 2.2)[1], 6)
    sh.balloon(*front.P(0, yF(13.5) + 0.1, 13.4), xr_ + 74, front.P(0, 0, 14.4)[1], 7)
    sh.balloon(*front.P(0, 1.6, 3.6), xl_ - 62, front.P(0, 0, 3.6)[1], 8)
    sh.balloon(*front.P(0, 0.9, 0.35), xr_ + 74, front.P(0, 0, 0.35)[1], 1)

    # ---------------- side view (from the clamp side) ----------------
    sh.text(470 + 8 * S, 1015, "SIDE (clamp side)", "tl")
    side.rect((0, 0, 0), (OA_L, 0, BASE_T))
    side.poly([(0, 0, BASE_T), (0, 0, EAVE), (FR_D / 2, 0, OA_H), (FR_D, 0, EAVE), (FR_D, 0, BASE_T)], "vis", close=False)
    side.line((0, 0, SPRING), (FR_D, 0, SPRING), "thin")
    a, b = side.P(SLOT_X0, 0, SLOT_Z1), side.P(SLOT_X1, 0, SLOT_Z0)
    sh.rect(a[0], a[1], b[0], b[1], "vis", "#fff", rx=(SLOT_X1 - SLOT_X0) * S / 2)
    side.rect((0.5, 0, FOOT_Z), (1.5, 0, FOOT_Z + BODY_H), "pha")
    side.rect((0.85, 0, FOOT_Z + 0.5), (1.15, 0, FOOT_Z + 1.9), "pha")
    for sx, sy in SCREWS[:2]:
        side.line((sx - 0.09, 0, 0), (sx - 0.09, 0, BASE_T + 0.75), "hid"); side.line((sx + 0.09, 0, 0), (sx + 0.09, 0, BASE_T + 0.75), "hid")
    cz = side.P(0, 0, SPINDLE_Z)[1]
    sh.line(side.P(-0.6, 0, 0)[0], cz, side.P(2.6, 0, 0)[0], cz, "ctr")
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
    sh.dimv(side.P(0, 0, 0)[1], side.P(0, 0, EAVE)[1], xl - 50, frac(EAVE) + " top", xl, xl)
    xr = side.P(FR_D, 0, 0)[0]
    sh.dimv(side.P(0, 0, 0)[1], cz, xr + 34, frac(SPINDLE_Z) + " stud", xr, xr, left=False)
    sh.dimv(side.P(0, 0, SLOT_Z1)[1], side.P(0, 0, SLOT_Z0)[1], xr + 64, frac(SLOT_Z1 - SLOT_Z0) + " slot", xr, xr, left=False)
    sh.text(side.P(10, 0, 0)[0], side.P(10, 0, 0)[1] - 8, "SEAT BOARD: sit on the tail", "t")
    sh.balloon(*side.P(13, 0, BASE_T / 2), side.P(13, 0, 0)[0], side.P(13, 0, 2.5)[1], 1)
    sh.balloon(*side.P(0.3, 0, 8.0), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 8)[1], 2)
    sh.balloon(*side.P(1.0, 0, 12.7), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 12.7)[1], 3)
    sh.balloon(*side.P(1.0, 0, 4.5), side.P(6.5, 0, 0)[0], side.P(6.5, 0, 5.2)[1], 8)
    sh.balloon(*side.P(0.5, 0, 0.9), side.P(11.5, 0, 0)[0], side.P(11.5, 0, 3.0)[1], 10)
    sh.text(side.P(12.0, 0, 0)[0], side.P(12.0, 0, 3.0)[1] + 4, "#8 x 1-1/2 screws, glued", "ts", "start")

    # ---------------- top view ----------------
    sh.text(120 + OA_W * S / 2, 470 + 38, "TOP", "tl")
    top.rect((0, 0, 0), (OA_L, OA_W, 0))
    top.rect((0, 0, 0), (FR_D, OA_W, 0))
    for yy in (yF(OA_H), yF(OA_H) + FACE_H, yM(OA_H) - FACE_H, yM(OA_H)):
        top.line((0, yy, 0), (FR_D, yy, 0), "vis" if yy in (yF(OA_H), yM(OA_H)) else "thin")
    top.line((FR_D / 2, 0, 0), (FR_D / 2, yF(OA_H), 0)); top.line((FR_D / 2, yM(OA_H), 0), (FR_D / 2, OA_W, 0))
    top.line((0, WIN_Y1, 0), (FR_D, WIN_Y1, 0), "hid"); top.line((0, WIN_Y0, 0), (FR_D, WIN_Y0, 0), "hid")
    top.rect((SLOT_X0, 0, 0), (SLOT_X1, FIX_T, 0), "hid")
    top.rect((BLK_X0, FIX_T, 0), (BLK_X1, BLK_Y1, 0), "hid")
    top.rect((0.5, -0.9, 0), (1.5, CLAMP_FRONT_Y, 0), "pha")
    for sx, sy in SCREWS:
        top.circle((sx, sy, 0), 0.09, "hid")
    xr, xl = top.P(0, 0, 0)[0], top.P(0, OA_W, 0)[0]
    sh.dimh(xl, xr, top.P(OA_L, 0, 0)[1] - 22, frac(OA_W), top.P(OA_L, 0, 0)[1], top.P(OA_L, 0, 0)[1])
    sh.dimv(top.P(OA_L, 0, 0)[1], top.P(0, 0, 0)[1], xl - 24, frac(OA_L), xl, xl)
    sh.dimv(top.P(FR_D, 0, 0)[1], top.P(0, 0, 0)[1], xr + 24, frac(FR_D), xr, xr, left=False)

    # ---------------- isometric (pictorial, not to scale) ----------------
    iso(sh, 800, 450, 22)
    sh.text(720, 76, "ISOMETRIC (not to scale)", "tl")

    # ---------------- jaw detail C (1:2) ----------------
    DS = 50
    det = View(sh, "front", 940, 1265, DS)
    sh.text(940, 472, "DETAIL C  JAWS (1:2)", "tl", "start")
    front_features(det)
    det.rect((0, MOV_Y0, SPRING - 0.9), (0, OA_W, SPRING))                           # top of the plank
    det.rect((0, 0, SPRING - 0.9), (0, FIX_T, SPRING))
    ly0, ly1 = ZM_B - 0.35, OA_H + 0.7                                               # the work, hanging through the slit
    cm = lambda z: (yM(z) - FACE_H) - JAW_OPEN_H / 2                                  # slit centre line at height z
    wk = [(0, cm(ly0) - LEATHER / 2 / math.cos(THETA), ly0), (0, cm(ly1) - LEATHER / 2 / math.cos(THETA), ly1),
          (0, cm(ly1) + LEATHER / 2 / math.cos(THETA), ly1), (0, cm(ly0) + LEATHER / 2 / math.cos(THETA), ly0)]
    det.poly(wk, "vis", "#555")
    px_ = det.P(0, yM(OA_H) - FACE_H + 0.0, 0)[0]
    det.leader = None
    gx0, gx1 = det.P(0, yM(OA_H) - FACE_H, 0)[0], det.P(0, yF(OA_H) + FACE_H, 0)[0]
    gy = det.P(0, 0, OA_H)[1] - 46
    sh.dimh(gx0, gx1, gy, f"{JAW_OPEN_H:.2f} open", None, None)
    for i, t in enumerate(("Wood faces are vertical; a 1/8 walnut facing on each.",
                           "The work hangs through the slit, seam edge above the head.",
                           f"Released: jaws open {JAW_OPEN_H:.2f}. Closed on {LEATHER:.2f} of leather.")):
        sh.text(900, det.P(0, 0, SPRING - 0.9)[1] + 30 + i * 13, t, "ts", "start")
    sh.balloon(*det.P(0, yM(13.5) - FACE_H / 2, 13.2), det.P(0, 3.9, 0)[0], det.P(0, 0, 14.2)[1], 7)
    sh.balloon(*det.P(0, yF(13.5) + FACE_H / 2, 13.2), det.P(0, 0.2, 0)[0], det.P(0, 0, 14.2)[1] - 14, 7)

    # ---------------- section A-A (1:1) ----------------
    SS = 100
    sec = View(sh, "top", 1160, 360, SS)
    sh.text(1160 + OA_W * SS / 2, 70, "SECTION A-A at the stud height (1:1)", "tl")
    for (x0_, x1_) in ((0, SLOT_X0), (SLOT_X1, FR_D)):
        sec.rect((x0_, 0, 0), (x1_, FIX_T, 0), "vis", "url(#mp)")
    cx_ = FR_D / 2
    for (x0_, x1_) in ((0, cx_ - HOLE_D / 2), (cx_ + HOLE_D / 2, FR_D)):                # plank, split by the stud hole
        sec.rect((x0_, MOV_Y0, 0), (x1_, OA_W - CBORE_DEPTH, 0), "vis", "url(#mp)")
    for (x0_, x1_) in ((0, cx_ - CBORE_D / 2), (cx_ + CBORE_D / 2, FR_D)):               # outer ring of the counterbore
        sec.rect((x0_, OA_W - CBORE_DEPTH, 0), (x1_, OA_W, 0), "vis", "url(#mp)")
    sec.rect((cx_ - CBORE_D / 2, OA_W - CBORE_DEPTH, 0), (cx_ + CBORE_D / 2, OA_W, 0), "hid")
    sec.rect((cx_ - 0.17, STUD_END_Y - 0.17, 0), (cx_ + 0.17, STUD_END_Y, 0), "vis", "url(#wp)")  # outer nut
    sec.rect((cx_ - 0.17, MOV_Y0 - 0.17, 0), (cx_ + 0.17, MOV_Y0, 0), "vis", "url(#wp)")       # inner nut
    sec.rect((cx_ - HOLE_D / 2 + 0.03, CLAMP_FRONT_Y, 0), (cx_ + HOLE_D / 2 - 0.03, STUD_END_Y, 0), "vis", "#777")  # stud
    sec.rect((0.5, CLAMP_BACK_Y, 0), (1.5, CLAMP_FRONT_Y, 0), "pha")
    sec.rect((BLK_X0, FIX_T, 0), (BLK_X1, BLK_Y1, 0), "hid")
    sec.line((cx_, 0.0, 0), (cx_, -0.5, 0), "ctr")
    bx = lambda y_: sec.P(0, y_, 0)[0]
    by = lambda x_: sec.P(x_, 0, 0)[1]
    sh.dimh(bx(OA_W), bx(0), by(0) + 28, frac(OA_W), by(0), by(0))
    sh.dimh(bx(MOV_Y0), bx(BLK_Y1), by(FR_D) - 16, frac(BLK_GAP) + " heel gap", by(FR_D), by(FR_D))
    sh.text(bx(1.75), by(FR_D) - 62, "STUD THROUGH THE THIN RAIL, JAM NUT EACH SIDE: PUSHES AND PULLS", "ts")
    for (tx, ty, bx_, by_, txt) in (
            (bx(0.5), by(1.6), bx(0) - 30, by(0) + 80, "THICK RAIL, SLOT (2)"),
            (bx(1.5), by(0.9), bx(1.5), by(0) + 80, "CLAMP BODY (8)"),
            (bx(3.0), by(0.4), bx(3.2) + 20, by(0) + 80, "THIN RAIL (4)")):
        sh.line(tx, ty, bx_, by_ - 12, "thin"); sh.text(bx_, by_, txt, "ts")
    sh.text(bx(OA_W) + 4, by(1.0) + 52, "outer nut sits in the counterbore", "ts", "start")

    # ---------------- parts list ----------------
    px0, py0 = 1160, 470
    rows = [("NO", "PART", "QTY", "MATERIAL", "SIZE (T x W x L)"),
            ("1", "Seat board", "1", "Cherry / W. oak", f"{frac(BASE_T)} x {frac(OA_W)} x {frac(OA_L)}"),
            ("2", "Thick rail (slot)", "1", "Cherry / W. oak", f"{frac(FIX_T)} x {frac(FR_D)} x {frac(LEG_H)}"),
            ("3", "Head half A (jaw)", "1", "Cherry / W. oak", f"blank {frac(1.75)} x {frac(FR_D)} x {frac(HEAD_H)}"),
            ("4", "Thin rail", "1", "Cherry / W. oak", f"{frac(MOV_T)} x {frac(FR_D)} x {frac(LEG_H)}"),
            ("5", "Head half B (jaw)", "1", "Cherry / W. oak", f"blank {frac(1.5)} x {frac(FR_D)} x {frac(HEAD_H)}"),
            ("6", "Rebated clamp block", "1", "Cherry / W. oak", f"{frac(WIN)} x {frac(BLK_X1 - BLK_X0)} x {frac(FOOT_Z - BASE_T)}"),
            ("7", "Jaw facing", "2", "Walnut", f"{frac(FACE_T)} x {frac(FR_D)} x {frac(2.25)}"),
            ("8", "Push-pull toggle clamp", "1", "Purchased", f"stroke {frac(STROKE_MIN)} or more"),
            ("9", "Stud, 2 nuts, 2 washers", "1", "Steel", "to the clamp's thread"),
            ("10", "Wood screw, flat head", "6", "Steel", "#8 x 1-1/2")]
    colx = [0, 36, 206, 246, 366, 500]
    for i, r in enumerate(rows):
        yy = py0 + i * 26
        sh.line(px0, yy, px0 + colx[-1], yy, "thin")
        for cx2, txt in zip(colx[:-1], r):
            sh.text(px0 + cx2 + 6, yy + 18, txt, "tb" if i == 0 else "t", "start")
    sh.line(px0, py0 + len(rows) * 26, px0 + colx[-1], py0 + len(rows) * 26, "thin")
    for cx2 in colx:
        sh.line(px0 + cx2, py0, px0 + cx2, py0 + len(rows) * 26, "thin")
    ny = py0 + len(rows) * 26 + 24
    for i, n in enumerate(("NOTES",
                           "1. The clamp does not hold the work. It bends the thin rail (4) in above the block step; the jaws at the top close on it.",
                           "2. Glue with Titebond III. Domino 8 x 40 (thick rail to head A), 5 x 30 (thin rail to head B). 2 screws: thin rail to step.",
                           "3. Block, slot and stud hole follow the clamp once it is bought; sizes shown are estimates.",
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
        face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], t[0])
        face([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], t[1])
        face([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], t[2])

    box(0, OA_L, 0, OA_W, 0, BASE_T)                                                # board
    box(BLK_X0, BLK_X1, FIX_T, BLK_Y1, BASE_T, FOOT_Z)                              # block
    box(BLK_X0, BLK_X1, BLK_Y1, WIN_Y1, BASE_T, STEP_Z)                             # its step
    box(0.5, 1.5, CLAMP_BACK_Y + 0.3, CLAMP_FRONT_Y, FOOT_Z, FOOT_Z + BODY_H)       # clamp body stand-in
    box(0.85, 1.15, -0.2, CLAMP_BACK_Y + 0.3, FOOT_Z + 0.2, FOOT_Z + 0.55)
    box(0, FR_D, MOV_Y0, OA_W, BASE_T, SPRING)                                      # moving plank
    # moving cap: x = 0 face, its walnut jaw face, and the sloping top
    mc = [(0, y, z) for y, z in [(OA_W, SPRING), (OA_W, OA_H), (yM(OA_H), OA_H), (M_FACE_Y0, ZM_B)] + arch_pts(M_FACE_Y0, WIN_Y1)[1:]]
    face(mc, "#ececec")
    yw = lambda z: yM(z) - FACE_H
    face([(0, yw(ZM_B), ZM_B), (FR_D, yw(ZM_B), ZM_B), (FR_D, yw(EAVE), EAVE), (FR_D / 2, yw(OA_H), OA_H), (0, yw(EAVE), EAVE)], WAL)
    face([(0, yM(EAVE), EAVE), (0, OA_W, EAVE), (FR_D / 2, OA_W, OA_H), (FR_D / 2, yM(OA_H), OA_H)], "#ffffff")
    # fixed leg and fixed head
    box(0, FR_D, 0, FIX_T, BASE_T, SPRING)
    face([(SLOT_X0, 0, SLOT_Z0), (SLOT_X1, 0, SLOT_Z0), (SLOT_X1, 0, SLOT_Z1), (SLOT_X0, 0, SLOT_Z1)], "#333")
    face([(0, 0, SPRING), (FR_D, 0, SPRING), (FR_D, 0, EAVE), (FR_D / 2, 0, OA_H), (0, 0, EAVE)], "#d4d4d4")
    fh = [(0, y, z) for y, z in [(0, SPRING), (WIN_Y0, SPRING)] + arch_pts(WIN_Y0, YF_B) + [(yF(OA_H), OA_H), (0, OA_H)]]
    face([(0, y, z) for _, y, z in fh if z <= EAVE + 1e-9] + [(0, yF(EAVE), EAVE), (0, 0, EAVE)], "#ececec")
    face([(0, 0, EAVE), (0, yF(EAVE), EAVE), (FR_D / 2, yF(OA_H), OA_H), (FR_D / 2, 0, OA_H)], "#ffffff")
    sh.text(*P(15.0, 1.75, 1.4), "TAIL", "ts")


# ---- sheet 2: parts ----------------------------------------------------------------------------
def parts(path):
    sh = Sheet(1700, 1100)
    sh.frame("PARTS", 2, "1:2.5 (parts)", "LSP-02")
    S = 40

    def pv(ox, oy):
        return lambda u, v: (ox + u * S, oy - v * S)

    # ---- 1 seat board
    P = pv(80, 270)
    sh.text(80, 66, "1  SEAT BOARD  cherry or white oak, 3/4 thick, qty 1", "tl", "start")
    sh.rect(*P(0, 0), *P(OA_L, OA_W), "vis")
    sh.rect(*P(0, 0), *P(FR_D, OA_W), "thin")
    sh.text(*P(FR_D + 0.15, 3.3), "frame footprint", "ts", "start")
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
    for k, yy in enumerate((0.5, 1.8)):
        sh.dimv(P(0, 0)[1], P(0, yy)[1], xr + 36 + 30 * k, frac(yy), xr, xr, left=False)
    sh.text(P(6.0, 2.4)[0], P(6.0, 2.4)[1], "4 x #8 flat-head screws up through the board: pilot 9/64, countersink 3/8, from the bottom.", "ts", "start")
    sh.text(P(6.0, 1.9)[0], P(6.0, 1.9)[1], "Two go into the thick rail, two into the block. The thin rail screws to the block.", "ts", "start")
    sh.text(P(6.0, 1.4)[0], P(6.0, 1.4)[1], "Round the tail's corners 1/2 R; ease the top edges 1/8.", "ts", "start")

    # ---- 3 fixed head and 5 moving cap (front faces), shared drawing helper
    def head_view(ox, oy, pts_fn, title, tx, notes):
        Q = pv(ox, oy)
        sh.text(tx, 66, title, "tl", "start")
        pts = pts_fn()
        sh.poly([Q(y, z - SPRING) for y, z in pts], "vis")
        return Q

    Qf = pv(900, 280)
    sh.text(840, 66, "3  HEAD HALF A  cherry / oak, qty 1", "tl", "start")
    fh = fixed_head()
    sh.poly([Qf(y, z - SPRING) for y, z in fh], "vis")
    sh.line(*Qf(0, EAVE - SPRING), *Qf(yF(EAVE), EAVE - SPRING), "thin")
    y0 = Qf(0, 0)[1]
    sh.dimh(Qf(0, 0)[0], Qf(yF(OA_H), 0)[0], y0 + 38, frac(yF(OA_H)) + " at the top", y0, y0)
    sh.dimv(Qf(0, 0)[1], Qf(0, HEAD_H)[1], Qf(0, 0)[0] - 28, frac(HEAD_H) + " top", Qf(0, 0)[0], Qf(0, 0)[0])
    Qm = pv(1120, 280)
    sh.text(1110, 66, "5  HEAD HALF B  cherry / oak, qty 1", "tl", "start")
    mc = [(OA_W, SPRING), (OA_W, OA_H), (yM(OA_H), OA_H), (M_FACE_Y0, ZM_B)] + arch_pts(M_FACE_Y0, WIN_Y1)[1:]
    sh.poly([Qm(y - 2.0, z - SPRING) for y, z in mc], "vis")
    y0 = Qm(0, 0)[1]
    sh.dimh(Qm(M_FACE_Y0 - 2.0, 0)[0], Qm(OA_W - 2.0, 0)[0], y0 + 38, frac(OA_W - M_FACE_Y0) + " (blank 1-1/2)", y0, y0)
    sh.dimh(Qm(yM(OA_H) - 2.0, 0)[0], Qm(OA_W - 2.0, 0)[0], Qm(0, HEAD_H)[1] - 18, f"{OA_W - yM(OA_H):.2f} wood at the top", Qm(0, HEAD_H)[1], Qm(0, HEAD_H)[1])
    sh.dimv(Qm(0, 0)[1], Qm(0, HEAD_H)[1], Qm(OA_W - 2.0, 0)[0] + 30, frac(HEAD_H), Qm(OA_W - 2.0, 0)[0], Qm(OA_W - 2.0, 0)[0], left=False)
    P2 = pv(1380, 280)
    sh.text(1380, 120, "flat top (both arms), side", "ts", "start")
    sh.poly([P2(0, 0), P2(0, EAVE - SPRING), P2(FR_D / 2, HEAD_H), P2(FR_D, EAVE - SPRING), P2(FR_D, 0)], "vis")
    sh.dimh(P2(0, 0)[0], P2(FR_D, 0)[0], P2(0, 0)[1] + 38, frac(FR_D), P2(0, 0)[1], P2(0, 0)[1])
    for i, t in enumerate(("Underside mortises: 8 x 40 in head half A (on the thick rail at y = 1/2),",
                           "5 x 30 in head half B (on the thin rail at y = 3-1/8), centered on x = 1, 5/8 deep.",
                           "Cut the mortises first, then the arch (R 7/8); saw the slit last, after gluing.",
                           "Glue a 1/8 walnut facing on each slit face once the halves are assembled.")):
        sh.text(900, y0 + 74 + i * 13, t, "ts", "start")

    # ---- 2 fixed leg, 4 plank (side faces)
    for (ox, num, name, t, kind) in ((110, 2, "THICK RAIL", FIX_T, "leg"), (470, 4, "THIN RAIL", MOV_T, "plank")):
        P = pv(ox, 830)
        sh.text(ox - 30, 372, f"{num}  {name}  cherry / oak, {frac(t)} thick, qty 1", "tl", "start")
        sh.rect(*P(0, 0), *P(FR_D, LEG_H), "vis")
        zl = lambda z: z - BASE_T
        xl0 = P(0, 0)[0]
        if kind == "leg":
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
            c = P(FR_D / 2, zl(SPINDLE_Z))
            sh.circle(c[0], c[1], HOLE_D / 2 * S, "vis"); sh.circle(c[0], c[1], CBORE_D / 2 * S, "hid")
            sh.line(c[0] - 14, c[1], c[0] + 14, c[1], "ctr"); sh.line(c[0], c[1] - 14, c[0], c[1] + 14, "ctr")
            sh.dimv(P(0, 0)[1], c[1], xl0 - 28, frac(zl(SPINDLE_Z)), xl0, xl0)
            sh.text(P(FR_D, 2.6)[0] + 40, P(FR_D, 2.6)[1], "5/16 stud hole through; on the outer face a", "ts", "start")
            sh.text(P(FR_D, 2.6)[0] + 40, P(FR_D, 2.6)[1] + 12, "3/4 dia x 3/8 deep counterbore (dashed) for the nut.", "ts", "start")
            sh.text(P(FR_D, 1.2)[0] + 40, P(FR_D, 1.2)[1], "Two #8 x 1-1/2 screws through the rail into the", "ts", "start")
            sh.text(P(FR_D, 1.2)[0] + 40, P(FR_D, 1.2)[1] + 12, "block step (dots): pilot 9/64, countersunk.", "ts", "start")
            for sx_ in (0.5, 1.5):
                cc = P(sx_, STEP_H / 2)
                sh.circle(cc[0], cc[1], 0.09 * S, "vis")
            mort = (5, 30)
        mw = mort[1] / 25.4
        sh.rect(*P((FR_D - mw) / 2, LEG_H - 0.59), *P((FR_D + mw) / 2, LEG_H), "hid")
        sh.text(xl0, P(0, LEG_H)[1] - 42, f"top end: Domino {mort[0]} x {mort[1]}, 5/8 deep, centered", "ts", "start")
        sh.dimh(P(0, 0)[0], P(FR_D, 0)[0], P(0, 0)[1] + 28, frac(FR_D), P(0, 0)[1], P(0, 0)[1])
        xr2 = P(FR_D, 0)[0]
        sh.dimv(P(0, 0)[1], P(0, LEG_H)[1], xr2 + 28, frac(LEG_H), xr2, xr2, left=False)

    # ---- 6 block, 7 facing
    P = pv(900, 640)
    sh.text(840, 460, "6  REBATED CLAMP BLOCK  cherry / oak, qty 1", "tl", "start")
    sh.poly([P(0, 0), P(WIN, 0), P(WIN, STEP_H), P(BLK_Y1 - FIX_T, STEP_H), P(BLK_Y1 - FIX_T, FOOT_Z - BASE_T), P(0, FOOT_Z - BASE_T)], "vis")
    sh.dimh(P(0, 0)[0], P(WIN, 0)[0], P(0, 0)[1] + 28, frac(WIN), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, FOOT_Z - BASE_T)[1], P(0, 0)[0] - 24, frac(FOOT_Z - BASE_T), P(0, 0)[0], P(0, 0)[0])
    sh.text(P(2.0, 1.1)[0], P(2.0, 1.1)[1], f"{frac(BLK_X1 - BLK_X0)} long (along x); glue to the thick rail", "ts", "start")
    sh.text(P(2.0, 1.1)[0], P(2.0, 1.1)[1] + 12, "and the board, screw up from below.", "ts", "start")
    sh.text(P(2.0, 1.1)[0], P(2.0, 1.1)[1] + 24, "Drill and tap its top to the clamp's foot.", "ts", "start")
    sh.text(P(2.0, 1.1)[0], P(2.0, 1.1)[1] + 36, f"Step {frac(STEP_H)} high takes the thin rail; above it, {frac(BLK_GAP)} gap.", "ts", "start")
    P = pv(1250, 640)
    sh.text(1200, 460, "7  JAW FACING  walnut, qty 2", "tl", "start")
    sh.rect(*P(0, 0), *P(FACE_T, 2.25), "vis", WAL)
    sh.dimh(P(0, 0)[0], P(FACE_T, 0)[0], P(0, 0)[1] + 28, frac(FACE_T), P(0, 0)[1], P(0, 0)[1])
    sh.dimv(P(0, 0)[1], P(0, 2.25)[1], P(0, 0)[0] - 24, frac(2.25), P(0, 0)[0], P(0, 0)[0])
    sh.text(P(0.8, 1.7)[0], P(0.8, 1.7)[1], f"x {frac(FR_D)} wide. Glue one on each", "ts", "start")
    sh.text(P(0.8, 1.7)[0], P(0.8, 1.7)[1] + 12, "slit face; trim the ends flush.", "ts", "start")

    ny = 720
    for i, n in enumerate(("NOTES",
                           "Frame: cherry (Janka about 950 lbf) or white oak (about 1360); use one species. Walnut",
                           "facings: about 1010 lbf. Whether walnut marks leather is untested.",
                           "The video also shows a toe wedge at the thick rail's foot and a bolt-and-wing-nut",
                           "mount through the block; neither is modeled. Slot, block and stud hole follow the clamp.")):
        sh.text(1160, ny + i * 17, n, "tb" if i == 0 else "ts", "start")
    sh.save(path, "Leather stitching pony, parts sheet")


def cut_list():
    rows = [("Seat board", 1, "frame", BASE_T, OA_W, OA_L), ("Thick rail", 1, "frame", FIX_T, FR_D, LEG_H),
            ("Head half A blank", 1, "frame", 1.75, FR_D, HEAD_H), ("Thin rail", 1, "frame", MOV_T, FR_D, LEG_H),
            ("Head half B blank", 1, "frame", 1.5, FR_D, HEAD_H), ("Rebated block", 1, "frame", WIN, BLK_X1 - BLK_X0, FOOT_Z - BASE_T),
            ("Jaw facing", 2, "walnut", FACE_T, FR_D, 2.25)]
    tot = {}
    for name, q, sp, t, w, l in rows:
        bf = q * t * w * l / 144
        tot[sp] = tot.get(sp, 0) + bf
        print(f"{name:17s} {q} {sp:7s} {frac(t):>6s} x {frac(w):>6s} x {frac(l):>7s}   {bf:.3f} bf")
    for sp, v in tot.items():
        print(f"finished {sp}: {v:.2f} bf")


def main():
    os.makedirs(OUT, exist_ok=True)
    assembly(os.path.join(OUT, "leather-pony-assembly.svg"))
    parts(os.path.join(OUT, "leather-pony-parts.svg"))
    p = lambda k, v: print(f"{k:30s} {v}")
    p("envelope H x L x W", f"{OA_H} x {OA_L} x {OA_W}")
    p("rails / head", f"rails {LEG_H} tall; heads {HEAD_H} to a flat top at {OA_H}")
    p("slit faces (y)", f"F {yF(OA_H):.3f}, M {yM(OA_H):.3f}; head half B wood {OA_W - yM(OA_H):.3f}")
    p("jaw open / wood gap", f"{JAW_OPEN_H} between facings; {WOOD_GAP_H:.3f} wood to wood")
    p("close on leather", f"{JAW_CLOSE_H:.3f} at each tip")
    p("flex", f"stud {A_STUD:.2f} above the step, tip {L_ARM:.1f}; tip/stud {TIP_RATIO:.1f}; stud travel {STUD_TRAVEL:.4f}")
    p("pull needed (est.)", f"{STUD_FORCE:.0f} lbf (cantilever, E {MOD_E:.2g} psi, thin rail {MOV_T} x {FR_D})")
    p("heel gap", BLK_GAP)
    cut_list()


if __name__ == "__main__":
    main()
