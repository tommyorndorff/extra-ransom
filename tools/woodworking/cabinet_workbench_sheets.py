#!/usr/bin/env python3
"""Working drawings (24 x 18 sheets) for the cabinet-base workbench.

Usage: python3 tools/woodworking/cabinet_workbench_sheets.py      (needs rsvg-convert for the PDF)
Writes public/static/woodworking/cabinet-bench-sheet-{1,2,3}.svg and cabinet-bench-working-drawings.pdf.

Every size comes from cabinet_workbench_drawings.py: change constants there, then re-run both.
Sheet units are 1/100 inch of paper, so a view at 1:8 draws one bench inch as 12.5 units.
Bench axes as in that script: x from the leg-vise end, y from the rear face, z up from the floor.
"""
import math
import os
import subprocess

import cabinet_workbench_drawings as b
from cabinet_workbench_drawings import frac

PW, PH = 2400, 1800
VISE_OPEN = 5.0      # the pictorial shows the vise open this far
REV = "2026-12-22"

CSS = """<style>
  text{font-family:'Helvetica Neue',Arial,sans-serif;fill:#111}
  .o{fill:#fff;stroke:#111;stroke-width:1.8;stroke-linejoin:round}
  .l{fill:none;stroke:#111;stroke-width:1.8;stroke-linejoin:round}
  .f{fill:none;stroke:#111;stroke-width:1}
  .h{fill:none;stroke:#444;stroke-width:1.1;stroke-dasharray:7 4}
  .c{fill:none;stroke:#666;stroke-width:.8;stroke-dasharray:16 4 4 4}
  .m{fill:#e4e4e4;stroke:#111;stroke-width:1.3}
  .s{fill:#f1f1f1;stroke:#111;stroke-width:1.8}
  .d{fill:none;stroke:#333;stroke-width:.8}
  .b{fill:none;stroke:#111;stroke-width:3}
  .t{font-size:14px} .n{font-size:14px} .v{font-size:23px;font-style:italic}
  .k{font-size:15px;font-weight:600} .T{font-size:36px;font-weight:700} .S{font-size:22px;font-weight:600}
</style>
<defs><marker id="a" viewBox="0 0 10 6" refX="10" refY="3" markerWidth="11" markerHeight="7"
 markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,3 L0,6 z" fill="#333"/></marker></defs>"""


class Sheet:
    def __init__(self, num, title, scale):
        self.p, self.num, self.title = [], num, title
        self.rect(50, 50, PW - 50, PH - 50, "b")
        y0 = PH - 160
        self.line(1180, y0, PW - 50, y0, "b")
        for x in (1180, 1830, 2210):
            self.line(x, y0, x, PH - 50, "b")
        self.text(1205, y0 + 48, "CABINET-BASE WORKBENCH", "T", "start")
        self.text(1205, y0 + 80, f"{frac(b.L)} × {frac(b.W)} × {frac(b.TOP_H)}. Designed, not built. All sizes in inches.", "n", "start")
        self.text(1850, y0 + 40, title, "S", "start")
        self.text(1850, y0 + 66, scale, "n", "start")
        self.text(1850, y0 + 88, f"at full size, 24″ × 18″. {REV}", "n", "start")
        self.text(2280, y0 + 40, "SHEET", "n")
        self.text(2280, y0 + 82, f"{num} of 3", "T")

    def add(self, s): self.p.append(s)

    def rect(self, x0, y0, x1, y1, cls):
        x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
        self.add(f'<rect class="{cls}" x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}"/>')

    def line(self, x0, y0, x1, y1, cls="l", extra=""):
        self.add(f'<line class="{cls}" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" {extra}/>')

    def poly(self, pts, cls="o"):
        self.add(f'<polygon class="{cls}" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')

    def text(self, x, y, s, cls="n", anchor="middle", rot=False):
        t = f' transform="rotate(-90 {x:.1f} {y:.1f})"' if rot else ""
        self.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{t}>{s}</text>')

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{PW/100}in" '
                    f'height="{PH/100}in" viewBox="0 0 {PW} {PH}" role="img" aria-label="{self.title}">\n<title>{self.title}</title>'
                    f'{CSS}<rect width="{PW}" height="{PH}" fill="#fff"/>\n' + "\n".join(self.p) + "\n</svg>\n")


class View:
    """A scaled view: u to the right, v up, both in bench inches; (ox, oy) is u = v = 0 on the sheet."""
    def __init__(self, sh, ox, oy, s):
        self.sh, self.ox, self.oy, self.s = sh, ox, oy, s

    def X(self, u): return self.ox + u * self.s
    def Y(self, v): return self.oy - v * self.s
    def rect(self, u0, v0, u1, v1, cls="o"): self.sh.rect(self.X(u0), self.Y(v0), self.X(u1), self.Y(v1), cls)
    def line(self, u0, v0, u1, v1, cls="l"): self.sh.line(self.X(u0), self.Y(v0), self.X(u1), self.Y(v1), cls)
    def poly(self, pts, cls="o"): self.sh.poly([(self.X(u), self.Y(v)) for u, v in pts], cls)

    def circ(self, u, v, dia, cls="o"):
        self.sh.add(f'<circle class="{cls}" cx="{self.X(u):.1f}" cy="{self.Y(v):.1f}" r="{dia/2*self.s:.1f}"/>')

    def _dim(self, a, c, horiz, at, edge, label):
        """a, c = ends on the sheet; at = the dimension line; edge = where the extension lines start."""
        a, c = min(a, c), max(a, c)
        sg = 1 if at > edge else -1
        P = (lambda q, r: (q, r)) if horiz else (lambda q, r: (r, q))
        for q in (a, c):
            self.sh.line(*P(q, edge + 5 * sg), *P(q, at + 6 * sg), "d")
        room = len(label) * 7.6 + 6
        if c - a >= 26:
            self.sh.line(*P(a, at), *P(c, at), "d", 'marker-start="url(#a)" marker-end="url(#a)"')
        else:
            self.sh.line(*P(a - 20, at), *P(a, at), "d", 'marker-end="url(#a)"')
            self.sh.line(*P(c + 20, at), *P(c, at), "d", 'marker-end="url(#a)"')
        if horiz:
            if c - a >= room or c - a >= 26 and room - (c - a) < 16:
                self.sh.text((a + c) / 2, at - 5, label, "t")
            else:
                self.sh.text((c if c - a >= 26 else c + 20) + 4, at + 5, label, "t", "start")
        elif c - a >= room:
            self.sh.text(at - 5, (a + c) / 2, label, "t", rot=True)
        else:
            self.sh.text(at + (7 if sg > 0 else -7), (a + c) / 2 + 5, label, "t", "start" if sg > 0 else "end")

    def dh(self, u0, u1, v, off, label=None):
        """Horizontal dimension; off = sheet units below (+) or above (-) the height v."""
        self._dim(self.X(u0), self.X(u1), True, self.Y(v) + off, self.Y(v), label or frac(abs(u1 - u0)))

    def dv(self, v0, v1, u, off, label=None):
        """Vertical dimension; off = sheet units right (+) or left (-) of u."""
        self._dim(self.Y(v0), self.Y(v1), False, self.X(u) + off, self.X(u), label or frac(abs(v1 - v0)))

    def note(self, u, v, du, dv, label, anchor=None):
        """Leader from (u, v), offset in sheet units, to a label (a list makes several lines)."""
        x, y = self.X(u), self.Y(v)
        self.sh.line(x + du, y + dv, x, y, "d", 'marker-end="url(#a)"')
        anchor = anchor or ("start" if du >= 0 else "end")
        for i, t in enumerate([label] if isinstance(label, str) else label):
            self.sh.text(x + du + (5 if anchor == "start" else -5), y + dv + 5 + 17 * i, t, "n", anchor)

    def name(self, u, v, off, label, sub=None):
        self.sh.text(self.X(u), self.Y(v) + off, label, "v")
        if sub:
            self.sh.text(self.X(u), self.Y(v) + off + 20, sub, "n")


# ---------------------------------------------------------------------------------------------
# pictorial: boxes with decals, drawn far to near
# ---------------------------------------------------------------------------------------------
AZ, EL = math.radians(33), math.radians(19)      # viewer: to the left of the front, and above


def proj(x, y, z):
    h = -x * math.sin(AZ) + y * math.cos(AZ)
    return x * math.cos(AZ) + y * math.sin(AZ), z * math.cos(EL) - h * math.sin(EL)


def ring(face, c, dia, n=28):
    """Circle as a polygon on a face: 'z' (top), 'y' (front) or 'x' (left end)."""
    out = []
    for i in range(n):
        p, q = dia / 2 * math.cos(2 * math.pi * i / n), dia / 2 * math.sin(2 * math.pi * i / n)
        out.append({"z": (c[0] + p, c[1] + q, c[2]), "y": (c[0] + p, c[1], c[2] + q), "x": (c[0], c[1] + p, c[2] + q)}[face])
    return out


def hull(pts):
    pts = sorted(set(pts))
    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (out[-1][0]-out[-2][0])*(p[1]-out[-2][1]) - (out[-1][1]-out[-2][1])*(p[0]-out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def box(x0, x1, y0, y1, z0, z1, decals=()):
    faces = [([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], "o"),
             ([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], "o"),
             ([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], "o")]
    return (x0, x1, y0, y1, z0, z1), faces + list(decals)


def rod(x, y0, y1, z, dia, cls="m"):
    """Cylinder along y: silhouette, then its front disc."""
    front = ring("y", (x, y1, z), dia)
    return (x - dia/2, x + dia/2, y0, y1, z - dia/2, z + dia/2), [((ring("y", (x, y0, z), dia) + front), "hull:" + cls), (front, cls)]


def pictorial(sh, cx, cy, s):
    W, H, LL = b.W, b.TOP_H, b.LEG_LEN
    zc = H - b.SCREW_DROP
    items = []
    yd = W - b.ROW_Y
    top = [(ring("z", (x, yd, H), b.DOG_D), "f") for x in b.HOLES] + [(ring("z", (x, b.HOLD_Y, H), b.DOG_D), "f") for x in b.HOLD_X]
    items.append(box(0, b.L, 0, W, LL, H, top))
    bolt = lambda x, y: [(ring("x", (x, y, b.BOLT_Z), 1.2), "m"), (ring("x", (x, y, b.BOLT_Z), 0.75), "m")]
    c = b.CRISS_W / 2
    mz0, mz1 = b.CRISS_BELOW, b.CRISS_BELOW + b.CRISS_LEN
    fy, ry = b.BOLT_Y, W - b.BOLT_Y
    items.append(box(b.VX0, b.VX1, W - b.LEG_T, W, 0, LL,
                     bolt(b.VX0, fy) + [([(b.CX - c, W, mz0), (b.CX + c, W, mz0), (b.CX + c, W, mz1), (b.CX - c, W, mz1)], "s"),
                                        (ring("y", (b.CX, W, zc), b.BUSH_W), "m")]))
    items.append(box(b.RX0, b.RX1, W - b.LEG_T, W, 0, LL, [(ring("y", ((b.RX0 + b.RX1) / 2, W, z), b.DOG_D), "f") for z in b.PEG_Z]))
    items.append(box(b.VX1 - b.LEG_W, b.VX1, 0, b.LEG_T, 0, LL, bolt(b.VX1 - b.LEG_W, ry)))
    items.append(box(b.RX0, b.RX1, 0, b.LEG_T, 0, LL))
    for x0, x1 in b.RAIL_X:
        for z0 in (b.END_Z, LL - b.RAIL_H):
            items.append(box(x0, x1, b.LEG_T, W - b.LEG_T, z0, z0 + b.RAIL_H))
    for y0, y1 in (b.STR_Y, b.STF_Y):
        items.append(box(b.VX1, b.RX0, y0, y1, b.STR_Z, b.STR_Z + b.RAIL_H))
    yf = b.CASE_Y0 + b.CASE_D
    dec = []
    for _bank, x0, z1, z0, _h in b.drawer_rects():
        dec.append(([(x0, yf, z0), (x0 + b.DR_W, yf, z0), (x0 + b.DR_W, yf, z1), (x0, yf, z1)], "f"))
        dec.append((ring("y", (x0 + b.DR_W / 2, yf, (z0 + z1) / 2), 0.9), "m"))
    items.append(box(b.CASE_X0, b.CASE_X0 + b.CASE_W, b.CASE_Y0, yf, b.CASE_Z0, b.CASE_Z0 + b.CASE_H, dec))
    # vise, opened: crisscross arms, screw, chop, hub and handle
    y0, y1 = W, W + VISE_OPEN
    bars = []
    for za, zb in ((mz0 + 1, mz1 - 2), (mz1 - 2, mz0 + 1)):
        bars.append(([(b.CX, y0, za - 0.6), (b.CX, y1, zb - 0.6), (b.CX, y1, zb + 0.6), (b.CX, y0, za + 0.6)], "m"))
    items.append(((b.CX - 0.3, b.CX + 0.3, y0, y1, mz0, mz1), bars))
    items.append(rod(b.CX, y0, y1, zc, 1.0))
    out = b.chop_pts(b.CX, lambda z: z)              # clockwise from the top left
    yb = y1 + b.CHOP_T
    side = [([(out[i][0], y1, out[i][1]), (out[j][0], y1, out[j][1]), (out[j][0], yb, out[j][1]), (out[i][0], yb, out[i][1])], "o")
            for i, j in ((6, 5), (0, 7), (7, 6), (0, 1))]
    items.append(((b.CX - b.CHOP_TOP_W / 2, b.CX + b.CHOP_TOP_W / 2, y1, yb, b.CHOP_Z0, H),
                  side + [([(x, yb, z) for x, z in out], "o")]))
    items.append(rod(b.CX, yb, yb + 0.6, zc, b.FLANGE_D))
    items.append(rod(b.CX, yb + 0.6, yb + 3.0, zc, 1.8))
    items.append(box(b.CX - 0.45, b.CX + 0.45, yb + 3.0, yb + 3.9, zc - 6, zc + 6))

    def nearer(A, B):        # A lies wholly on the viewer's side of a plane between them
        return A[1] <= B[0] + 1e-9 or A[2] >= B[3] - 1e-9 or A[4] >= B[5] - 1e-9
    left = list(range(len(items)))
    behind = {i: {j for j in left if j != i and nearer(items[i][0], items[j][0]) and not nearer(items[j][0], items[i][0])} for i in left}
    while left:
        i = next(k for k in left if not behind[k] & set(left))
        left.remove(i)
        for pts, cls in items[i][1]:
            q = [(round(cx + u * s, 2), round(cy - v * s, 2)) for u, v in (proj(*p) for p in pts)]
            if cls.startswith("hull:"):
                q, cls = hull(q), cls[5:]
            sh.poly(q, cls)


# ---------------------------------------------------------------------------------------------
def sheet1():
    sh = Sheet(1, "GENERAL ARRANGEMENT", "Scale 1½″ = 1′-0″ (1:8), except the pictorial view")
    s = 12.5
    L, W, H, LL = b.L, b.W, b.TOP_H, b.LEG_LEN
    zc = H - b.SCREW_DROP
    pictorial(sh, 170, 745, 14.5)
    sh.text(640, 905, "Pictorial View", "v")
    sh.text(640, 925, f"not to scale; vise shown open {frac(VISE_OPEN)}", "n")
    # ---- top view: v = y - W, so the front edge is at v = -W ----
    v = View(sh, 1430, 250, s)
    f = lambda y: -y                     # rear at the top of the sheet, front at the bottom
    v.rect(0, f(0), L, f(W))
    for x0, x1, y0, y1 in ((b.VX1 - b.LEG_W, b.VX1, 0, b.LEG_T), (b.RX0, b.RX1, 0, b.LEG_T),
                           (b.VX0, b.VX1, W - b.LEG_T, W), (b.RX0, b.RX1, W - b.LEG_T, W)):
        v.rect(x0, f(y0), x1, f(y1), "h")
    for x0, x1 in b.RAIL_X:
        v.rect(x0, f(b.LEG_T), x1, f(W - b.LEG_T), "h")
    for x in b.HOLES:
        v.circ(x, f(W - b.ROW_Y), b.DOG_D)
    for x in b.HOLD_X:
        v.circ(x, f(b.HOLD_Y), b.DOG_D)
    v.rect(b.CX - b.CHOP_TOP_W / 2, f(W), b.CX + b.CHOP_TOP_W / 2, f(W + b.CHOP_T))
    v.rect(b.CX - 0.5, f(W + b.CHOP_T), b.CX + 0.5, f(W + b.CHOP_T + 3), "m")
    v.rect(b.CX - 6, f(W + b.CHOP_T + 3), b.CX + 6, f(W + b.CHOP_T + 3.9), "m")
    v.rect(b.INSET_X0, f(W - b.ROW_Y - b.INSET_W / 2), L, f(W - b.ROW_Y + b.INSET_W / 2), "h")
    v.dh(0, L, 0, -100)
    v.dh(0, b.HOLD_X[0], 0, -62)
    for p, q in zip(b.HOLD_X, b.HOLD_X[1:]):
        v.dh(p, q, 0, -62)
    v.dv(0, -W, 0, -90)
    v.dv(0, -b.HOLD_Y, 0, -45)
    v.dv(-W, -W + b.ROW_Y, L, 40)
    v.dh(0, b.HOLES[0], -W, 28)
    for p, q in zip(b.HOLES[1:], b.HOLES[2:]):
        v.dh(p, q, -W, 28)
    v.dh(0, b.HOLES[1], -W, 118)
    v.note(b.INSET_X0 + 5, f(W - b.ROW_Y + 1.5), -20, 85, ["pocket for a Veritas Inset Vise,", "cut only if it is fitted"], "start")
    v.note(b.HOLD_X[2], f(b.HOLD_Y), -60, 40, "holdfast holes ¾″")
    v.name(L / 2, -W, 165, "Top View", f"{len(b.HOLES)} dog holes ¾″, {frac(b.DOG_PITCH)} apart; none over a leg")
    # ---- front view ----
    v = View(sh, 1430, 1455, s)
    v.rect(b.VX1, b.STR_Z, b.RX0, b.STR_Z + b.RAIL_H)
    v.rect(b.VX0, 0, b.VX1, LL)
    v.rect(b.RX0, 0, b.RX1, LL)
    v.rect(b.CASE_X0, b.CASE_Z0, b.CASE_X0 + b.CASE_W, b.CASE_Z0 + b.CASE_H)
    for _k, x0, z1, z0, _h in b.drawer_rects():
        v.rect(x0, z0, x0 + b.DR_W, z1, "f")
        v.circ(x0 + b.DR_W / 2, (z0 + z1) / 2, 0.9, "m")
    v.rect(0, LL, L, H)
    for c, w in ((b.CX, b.STUB_W_V), ((b.RX0 + b.RX1) / 2, b.STUB_W_P)):
        v.rect(c - w / 2, LL, c + w / 2, LL + b.STUB_L, "h")
    for z in b.PEG_Z:
        v.circ((b.RX0 + b.RX1) / 2, z, b.DOG_D)
    for x0, sg in ((b.VX0, -1), (b.RX1, 1)):
        v.rect(x0, b.BOLT_Z - 0.45, x0 + sg * 0.45, b.BOLT_Z + 0.45, "m")
    v.poly(b.chop_pts(b.CX, lambda z: z))
    v.rect(b.CX - b.CRISS_W / 2, b.CRISS_BELOW, b.CX + b.CRISS_W / 2, b.CRISS_BELOW + b.CRISS_LEN, "h")
    v.circ(b.CX, zc, b.FLANGE_D, "m")
    v.rect(b.CX - 0.45, zc - 6, b.CX + 0.45, zc + 6, "m")
    v.dh(0, L, H, -70)
    v.dh(b.CX - b.CHOP_TOP_W / 2, b.CX + b.CHOP_TOP_W / 2, H, -32)
    for p, q in ((0, b.VX0), (b.VX0, b.VX1), (b.VX1, b.RX0), (b.RX0, b.RX1), (b.RX1, L)):
        v.dh(p, q, 0, 38)
    v.dv(LL, H, 0, -35)
    v.dv(0, b.STR_Z, b.RX1, 60)
    v.dv(b.STR_Z, b.CASE_Z0, b.RX1, 60)
    v.dv(b.CASE_Z0, b.CASE_Z0 + b.CASE_H, b.RX1, 60)
    v.dv(b.CASE_Z0 + b.CASE_H, LL, b.RX1, 60)
    v.name(L / 2, 0, 90, "Front View")
    # ---- left end view: the front of the bench is to the right ----
    v = View(sh, 760, 1455, s)
    v.rect(b.CASE_Y0, b.CASE_Z0, b.CASE_Y0 + b.CASE_D, b.CASE_Z0 + b.CASE_H, "f")
    for z0 in (b.END_Z, LL - b.RAIL_H):
        v.rect(b.LEG_T, z0, W - b.LEG_T, z0 + b.RAIL_H)
    for y0 in (0, W - b.LEG_T):
        v.rect(y0, 0, y0 + b.LEG_T, LL)
    v.rect(0, LL, W, H)
    v.rect(W - b.STUB_Y - b.STUB_T / 2, LL, W - b.STUB_Y + b.STUB_T / 2, LL + b.STUB_L, "h")
    for y0, y1 in (b.STR_Y, b.STF_Y):
        v.rect(y0, b.STR_Z, y1, b.STR_Z + b.RAIL_H, "h")
        v.circ((y0 + y1) / 2, b.BOLT_Z, 1.1, "m")
        v.circ((y0 + y1) / 2, b.BOLT_Z, 0.7, "m")
    for y in (b.LAG_REAR, b.LAG_FRONT):
        v.rect(y - 0.19, LL - b.RAIL_H + b.LAG_CBORE, y + 0.19, LL + b.LAG_IN_TOP, "h")
    v.rect(W, b.CHOP_Z0, W + b.CHOP_T, H)
    v.rect(W - b.CRISS_DEPTH, b.CRISS_BELOW, W + b.CRISS_DEPTH, b.CRISS_BELOW + b.CRISS_LEN, "h")
    v.rect(W + b.CHOP_T, zc - 0.5, W + b.CHOP_T + 3, zc + 0.5, "m")
    v.rect(W + b.CHOP_T + 3, zc - 6, W + b.CHOP_T + 3.9, zc + 6, "m")
    v.dh(0, W, H, -32)
    v.dh(W, W + b.CHOP_T, H, -32)
    v.dh(0, b.LEG_T, 0, 38)
    v.dh(b.LEG_T, W - b.LEG_T, 0, 38)
    v.dh(W - b.LEG_T, W, 0, 38)
    v.dv(0, H, 0, -85)
    v.dv(0, b.END_Z, 0, -40)
    v.dv(b.END_Z, b.END_Z + b.RAIL_H, 0, -40)
    v.dv(LL - b.RAIL_H, LL, 0, -40)
    v.dv(zc, H, W + b.CHOP_T, 90)
    v.name(W / 2, 0, 90, "Left End View")
    # ---- notes ----
    y = 1010
    sh.text(90, y, "NOTES", "k", "start")
    for t in ["1. Read the build page before cutting:", "    extra-ransom.net, Woodworking, Shop.", "",
              "2. End frames are glued and drawbored.", "    Long stretchers are dry and bolted.", "",
              f"3. Measure a barrel-nut bolt first. The nut", f"    holes assume {frac(b.BOLT_L)} bolts (not confirmed).", "",
              "4. Take the Crisscross and screw layout", "    from Benchcrafted's own instructions.", "",
              "5. Screw the case to the stretchers and", "    legs. It stops racking along the bench.", "",
              "6. Dashed lines are hidden edges.", "    Written sizes govern; do not scale."]:
        y += 22 if t else 9
        sh.text(90, y, t, "n", "start")
    return sh


def sheet2():
    sh = Sheet(2, "BASE PARTS", "Scale 3″ = 1′-0″ (1:4)")
    s, LL = 25.0, b.LEG_LEN
    T, base = b.LEG_T, 1010
    zc = b.TOP_H - b.SCREW_DROP
    ten = (b.RAIL_T - b.TEN_T) / 2                          # end-rail mortise, from the leg's inner face
    st0 = T - b.RAIL_T / 2 - b.STR_TEN_T / 2                # stretcher mortise, from the leg's outside (front or rear) face
    ends = ((b.END_Z, b.END_Z + b.RAIL_H), (LL - b.RAIL_H, LL - 0.75))

    def stub(v, c, w):
        v.rect(c - w / 2, LL, c + w / 2, LL + b.STUB_L)

    # vise leg: front, inner (right-hand) side, rear
    v = View(sh, 190, base, s)
    w = b.VLEG_W
    stub(v, w / 2, b.STUB_W_V)
    v.rect(0, 0, w, LL)
    v.rect(w / 2 - b.CRISS_W / 2, b.CRISS_BELOW, w / 2 + b.CRISS_W / 2, b.CRISS_BELOW + b.CRISS_LEN, "s")
    v.circ(w / 2, zc, b.BUSH_W)
    v.circ(w / 2, zc, b.SCREW_HOLE)
    v.rect(0, b.BOLT_Z - b.BOLT_HOLE / 2, w - b.STR_TEN, b.BOLT_Z + b.BOLT_HOLE / 2, "h")
    v.dh(0, w, 0, 30)
    v.dh(w / 2 - b.STUB_W_V / 2, w / 2 + b.STUB_W_V / 2, LL + b.STUB_L, -25)
    v.dv(0, LL + b.STUB_L, 0, -90)
    v.dv(0, b.CRISS_BELOW, 0, -30)
    v.dv(b.CRISS_BELOW, b.CRISS_BELOW + b.CRISS_LEN, 0, -45)
    v.dv(b.CRISS_BELOW + b.CRISS_LEN, zc, 0, -45)
    v.note(w / 2 + 0.44, zc + 0.44, 95, -95, ["1¼″ hole;", f"{frac(b.BUSH_W)} × {frac(b.BUSH_D)}", "counterbore"])
    v.note(w / 2 + b.CRISS_W / 2, 15, 60, 0, ["Crisscross", f"{frac(b.CRISS_W)} wide,", f"{frac(b.CRISS_DEPTH)} deep"])
    v.name(w / 2, 0, 75, "Front")
    v = View(sh, 475, base, s)                             # front face at the left
    v.rect(b.STUB_Y - b.STUB_T / 2, LL, b.STUB_Y + b.STUB_T / 2, LL + b.STUB_L)
    v.rect(0, 0, T, LL)
    v.rect(0, b.CRISS_BELOW, b.CRISS_DEPTH, b.CRISS_BELOW + b.CRISS_LEN, "h")
    v.rect(st0, b.STR_Z, st0 + b.STR_TEN_T, b.STR_Z + b.RAIL_H, "s")
    v.circ(st0 + b.STR_TEN_T / 2, b.BOLT_Z, b.BOLT_HOLE)
    for z0, z1 in ends:
        v.rect(T - b.END_TEN, z0, T, z1, "h")
    v.dh(0, T, 0, 30)
    v.dh(0, st0, b.STR_Z, 40)
    v.dh(b.STUB_Y - b.STUB_T / 2, b.STUB_Y + b.STUB_T / 2, LL + b.STUB_L, -25)
    v.dv(LL, LL + b.STUB_L, T, 30)
    v.dv(0, b.STR_Z, T, 30)
    v.dv(b.STR_Z, b.STR_Z + b.RAIL_H, T, 30)
    v.name(T / 2, 0, 75, "Inner side", "front at the left")
    v = View(sh, 680, base, s)                             # rear: the inner face is at the left
    stub(v, w / 2, b.STUB_W_V)
    v.rect(0, 0, w, LL)
    v.circ(w / 2, zc, b.SCREW_HOLE)
    for z0, z1 in ends:
        v.rect(ten, z0, ten + b.TEN_T, z1, "s")
    v.rect(0, b.STR_Z, b.STR_TEN, b.STR_Z + b.RAIL_H, "h")
    v.dh(0, w, 0, 30)
    v.dh(0, ten, b.END_Z, 22)
    v.dv(0, b.END_Z, w, 30)
    v.dv(b.END_Z, b.END_Z + b.RAIL_H, w, 30)
    v.dv(LL - b.RAIL_H, LL - 0.75, w, 30)
    v.dv(LL - 0.75, LL, w, 30)
    v.name(w / 2, 0, 75, "Rear")
    sh.text(500, base + 135, "VISE LEG (1): 3½″ × 5″, two plies", "k")

    # right front leg: front, inner side, rear
    v = View(sh, 975, base, s)
    w = b.LEG_W
    stub(v, w / 2, b.STUB_W_P)
    v.rect(0, 0, w, LL)
    for z in b.PEG_Z:
        v.circ(w / 2, z, b.DOG_D)
    v.dh(0, w, 0, 30)
    v.dh(w / 2 - b.STUB_W_P / 2, w / 2 + b.STUB_W_P / 2, LL + b.STUB_L, -25)
    v.dv(0, b.PEG_Z[0], 0, -30)
    for p, q in zip(b.PEG_Z, b.PEG_Z[1:]):
        v.dv(p, q, 0, -30)
    v.name(w / 2, 0, 75, "Front")
    v = View(sh, 1130, base, s)                            # inner side seen from the left: front face at the right
    v.rect(T - b.STUB_Y - b.STUB_T / 2, LL, T - b.STUB_Y + b.STUB_T / 2, LL + b.STUB_L)
    v.rect(0, 0, T, LL)
    v.rect(T - st0 - b.STR_TEN_T, b.STR_Z, T - st0, b.STR_Z + b.RAIL_H, "s")
    v.circ(T - st0 - b.STR_TEN_T / 2, b.BOLT_Z, b.BOLT_HOLE)
    for z0, z1 in ends:
        v.rect(0, z0, b.END_TEN, z1, "h")
    v.dh(0, T, 0, 30)
    v.dh(T - st0, T, b.STR_Z, 40)
    v.name(T / 2, 0, 75, "Inner side", "front at the right")
    v = View(sh, 1300, base, s)                            # rear: inner face at the right
    stub(v, w / 2, b.STUB_W_P)
    v.rect(0, 0, w, LL)
    for z0, z1 in ends:
        v.rect(w - ten - b.TEN_T, z0, w - ten, z1, "s")
    for z in b.PEG_Z:
        v.circ(w / 2, z, b.DOG_D)
    v.dh(0, w, 0, 30)
    v.dh(w - ten, w, b.END_Z, 22)
    v.name(w / 2, 0, 75, "Rear")
    sh.text(1180, base + 135, "RIGHT FRONT LEG (1): 3½″ × 3″, two plies", "k")

    # rear legs
    v = View(sh, 1510, base, s)                            # left rear leg from the front: inner face at the right
    v.rect(0, 0, w, LL)
    for z0, z1 in ends:
        v.rect(w - ten - b.TEN_T, z0, w - ten, z1, "s")
    v.dh(0, w, 0, 30)
    v.dh(w - ten, w, b.END_Z, 22)
    v.dv(0, LL, 0, -35)
    v.name(w / 2, 0, 75, "Front")
    v = View(sh, 1660, base, s)                            # its inner side, from the right: front at the left
    v.rect(0, 0, T, LL)
    v.rect(T - st0 - b.STR_TEN_T, b.STR_Z, T - st0, b.STR_Z + b.RAIL_H, "s")
    v.circ(T - st0 - b.STR_TEN_T / 2, b.BOLT_Z, b.BOLT_HOLE)
    for z0, z1 in ends:
        v.rect(0, z0, b.END_TEN, z1, "h")
    v.dh(0, T, 0, 30)
    v.dh(T - st0, T, b.STR_Z, 40)
    v.name(T / 2, 0, 75, "Inner side", "front at the left")
    sh.text(1625, base + 135, "REAR LEG (2): left shown, right mirrors it", "k")

    # chop: the face against the leg, and the side
    v = View(sh, 2020, base, s)
    v.poly(b.chop_pts(0, lambda z: z))
    v.rect(-b.CRISS_W / 2, b.CRISS_BELOW, b.CRISS_W / 2, b.CRISS_BELOW + b.CRISS_LEN, "s")
    v.circ(0, zc, b.SCREW_HOLE)
    v.dh(-b.CHOP_TOP_W / 2, b.CHOP_TOP_W / 2, b.TOP_H, -25)
    v.dh(-b.CHOP_BOT_W / 2, b.CHOP_BOT_W / 2, b.CHOP_Z0, 40)
    v.dv(b.TOP_H - b.CHOP_FULL, b.TOP_H, -b.CHOP_TOP_W / 2, -25)
    v.dv(b.CHOP_NECK_Z, b.TOP_H - b.CHOP_FULL, -b.CHOP_TOP_W / 2, -25)
    v.name(0, 0, 75, "Back face")
    v = View(sh, 2190, base, s)
    v.rect(0, b.CHOP_Z0, b.CHOP_T, b.TOP_H)
    v.rect(0, b.CRISS_BELOW, b.CRISS_DEPTH, b.CRISS_BELOW + b.CRISS_LEN, "h")
    v.rect(0, zc - b.SCREW_HOLE / 2, b.CHOP_T, zc + b.SCREW_HOLE / 2, "h")
    v.dh(0, b.CHOP_T, b.CHOP_Z0, 40)
    v.dv(b.CHOP_Z0, b.TOP_H, b.CHOP_T, 45)
    v.name(b.CHOP_T / 2, 0, 75, "Side")
    sh.text(2110, base + 135, "CHOP (1): cut 3″ long, trim last", "k")

    # end rails (inner side), upper and lower
    x0 = 190
    for z, upper, label in ((1290, True, "UPPER END RAIL (2)"), (1480, False, "LOWER END RAIL (2)")):
        v = View(sh, x0, z + b.RAIL_H * s, s)
        a, c = b.END_TEN, b.END_TEN + b.END_RAIL_L
        t1 = b.RAIL_H - (0.75 if upper else 0)
        v.rect(0, 0, a, t1)
        v.rect(c, 0, c + b.END_TEN, t1)
        v.rect(a, 0, c, b.RAIL_H)
        if upper:
            for y in (b.LAG_REAR, b.LAG_FRONT):
                q = y - b.LEG_T + a
                v.rect(q - 0.22, 0, q + 0.22, b.RAIL_H, "h")
                v.rect(q - 0.5, 0, q + 0.5, b.LAG_CBORE, "h")
            v.dh(a, a + b.LAG_REAR - b.LEG_T, b.RAIL_H, -22)
            v.dh(c - (b.W - b.LEG_T - b.LAG_FRONT), c, b.RAIL_H, -22)
            v.dv(t1, b.RAIL_H, 0, -25)
            v.note(a + b.LAG_REAR - b.LEG_T + 0.5, 0.5, 60, -20, f"⅜″ lag, slotted; counterbore {frac(b.LAG_CBORE)}")
        v.dh(0, a, 0, 25)
        v.dh(a, c, 0, 25)
        v.dh(c, c + b.END_TEN, 0, 25)
        v.dv(0, b.RAIL_H, c + b.END_TEN, 30)
        sh.text(v.X((a + c) / 2), v.Y(0) + 48, f"{label}: {frac(b.RAIL_T)} thick, tenons {frac(b.TEN_T)}, centred", "k")

    # long stretchers, inside face up and one edge view
    Ls = b.BETWEEN + 2 * b.STR_TEN
    for z, front in ((1290, True), (1480, False)):
        v = View(sh, 990, z + b.RAIL_H * s, s)
        # seen from the front; the nut holes are on the far (inside) face of the front one
        a, c = b.STR_TEN, Ls - b.STR_TEN
        v.rect(0, 0, a, b.RAIL_H)
        v.rect(c, 0, Ls, b.RAIL_H)
        v.rect(a, 0, c, b.RAIL_H)
        nl = b.NUT_V if front else b.NUT_P
        for face, sg, n in ((a, 1, nl), (c, -1, b.NUT_P)):
            q = face + sg * n
            v.rect(face - sg * b.STR_TEN, b.RAIL_H / 2 - b.BOLT_HOLE / 2, q + sg * (b.NUT_HOLE / 2 + b.BOLT_PAST), b.RAIL_H / 2 + b.BOLT_HOLE / 2, "h")
            v.circ(q, b.RAIL_H / 2, b.NUT_HOLE, "h" if front else "o")
            v.dh(face, q, b.RAIL_H, -22)
        v.dh(0, a, 0, 25)
        v.dh(a, c, 0, 25)
        v.dh(c, Ls, 0, 25)
        v.dv(0, b.RAIL_H, Ls, 30)
        v.note(c - b.NUT_P - 0.5, b.RAIL_H / 2, -60, 0, f"nut hole {frac(b.NUT_HOLE)} × {frac(b.NUT_HOLE_DEPTH)} deep, inside face")
        sh.text(v.X(Ls / 2), v.Y(0) + 48, f"{'FRONT' if front else 'REAR'} STRETCHER (1), seen from the front: {frac(b.RAIL_T)} thick, tenons {frac(b.STR_TEN_T)}, centred", "k")
    y = 1260
    for t in ["Shaded: mortise in", "the face shown.", "Bolt holes: drill ½″,", f"open to {frac(b.BOLT_HOLE)}.", "End-rail mortises:", f"{frac(b.TEN_T)} wide, {frac(b.END_TEN)} deep.",
              "Stretcher mortises:", f"{frac(b.STR_TEN_T)} wide, {frac(b.STR_TEN)} deep.",
              "Crisscross Retro only:", f"widen the top {frac(b.RETRO_STEP_H)} by", f"{frac(b.RETRO_STEP)} each side."]:
        sh.text(2020, y, t, "n", "start")
        y += 22
    return sh


def sheet3():
    sh = Sheet(3, "CASE, JOINT, CUT LIST", "Case 3″ = 1′-0″ (1:4); joint 6″ = 1′-0″ (1:2)")
    s = 25.0
    CW, CH, P = b.CASE_W, b.CASE_H, b.PLY
    v = View(sh, 190, 690, s)
    v.rect(0, 0, CW, CH)
    v.line(0, P, CW, P)
    v.line(0, CH - P, CW, CH - P)
    for x in (P, P + b.BAY, 2 * P + b.BAY, CW - P):
        v.line(x, P, x, CH - P)
    rows = [[], []]
    for bank, x0, z1, z0, h in b.drawer_rects():
        x0, z1, z0 = x0 - b.CASE_X0, z1 - b.CASE_Z0, z0 - b.CASE_Z0
        v.rect(x0, z0, x0 + b.DR_W, z1, "f")
        v.circ(x0 + b.DR_W / 2, (z0 + z1) / 2, 0.8, "m")
        rows[bank].append((z0, z1))
    for bank, (u, off) in enumerate(((0, -35), (CW, 35))):
        for z0, z1 in rows[bank]:
            v.dv(z0, z1, u, off)
    v.dv(0, CH, 0, -90)
    v.dh(0, P, CH, -25)
    v.dh(P, P + b.BAY, 0, 30)
    v.dh(2 * P + b.BAY, CW - P, 0, 30)
    v.dh(0, CW, 0, 62)
    v.name(CW / 2, 0, 105, "Drawer Case, Front View", f"¾″ plywood; drawer fronts {frac(b.DR_W)} wide; {frac(b.REVEAL)} reveals")
    # side section through the left bank, front at the right
    v = View(sh, 1190, 690, s)
    D = b.CASE_D
    v.rect(0, P, b.BACK, CH - P, "s")
    v.rect(0, 0, D, P, "s")
    v.rect(0, CH - P, D, CH, "s")
    for z0, z1 in rows[0]:
        v.rect(D - b.DR_LEN, z0, D, z1, "f")
        v.line(D - 0.75, z0, D - 0.75, z1, "f")
    for z in b.runner_z(0):
        v.rect(D - 0.75 - b.RUN_LEN, z - b.RUN_W / 2, D - 0.75, z + b.RUN_W / 2, "h")
        v.dv(0, z, D, 35 + 32 * b.runner_z(0)[::-1].index(z), frac(z))
    v.dh(0, D, 0, 62)
    v.dh(D - b.DR_LEN, D, 0, 30)
    v.dh(0, b.BACK, CH, -25)
    v.name(D / 2, 0, 105, "Section, Left Bank", "front at the right; runners dashed, heights to their centres")
    r = b.runner_z(1)
    sh.text(v.X(D / 2), v.Y(0) + 145, "Right-bank runner centres: " + ", ".join(frac(z) for z in r[::-1]), "n")

    # vise-leg joint: horizontal section at bolt height, half size
    s = 50.0
    v = View(sh, 260, 1290, s)
    W, T = b.W, b.LEG_T
    ty = W - b.BOLT_Y                  # v = distance behind the front face
    a = b.VLEG_W
    v.rect(0, 0, a, T, "s")
    v.rect(a / 2 - b.CRISS_W / 2, 0, a / 2 + b.CRISS_W / 2, b.CRISS_DEPTH)
    e = a + 5.2
    v.poly([(a - b.STR_TEN, ty - b.STR_TEN_T / 2), (a, ty - b.STR_TEN_T / 2), (a, T - b.RAIL_T), (e, T - b.RAIL_T), (e, T), (a, T), (a, ty + b.STR_TEN_T / 2), (a - b.STR_TEN, ty + b.STR_TEN_T / 2)])
    n = a + b.NUT_V
    floor = T - b.NUT_HOLE_DEPTH
    v.rect(n - b.NUT_HOLE / 2, floor, n + b.NUT_HOLE / 2, T, "f")
    v.rect(n - 0.48, floor + 0.125, n + 0.48, floor + 0.125 + b.NUT_L, "m")
    v.rect(0, ty - b.BOLT_HOLE / 2, n, ty + b.BOLT_HOLE / 2, "f")
    v.rect(0, ty - b.BOLT_D / 2, b.BOLT_L - b.WASHER_T, ty + b.BOLT_D / 2, "m")
    v.rect(-b.WASHER_T, ty - 0.6, 0, ty + 0.6, "m")
    v.rect(-b.WASHER_T - 5 / 16, ty - 0.375, -b.WASHER_T, ty + 0.375, "m")
    v.dh(0, a, 0, 38)
    v.dh(a, n, T - b.RAIL_T, 40)
    v.dv(0, T - b.RAIL_T, e, 40)
    v.dv(T - b.RAIL_T, T, e, 40)
    v.dv(0, b.CRISS_DEPTH, a / 2 - b.CRISS_W / 2, -20)
    v.dh(a - b.STR_TEN, a, T, -28)
    v.note(n + 0.48, T + 0.4, 50, -20, "barrel nut")
    v.note(0.6, ty + 0.25, 20, -75, f"½″ × {frac(b.BOLT_L)} bolt")
    v.note(a / 2, 0.7, 150, 88, "Crisscross mortise")
    v.name(4.6, 0, 125, "Vise Leg and Front Stretcher", "section at the bolt, looking down; front face at the bottom")

    # cut list
    solid, ply = b.cutlist()
    x = [1010, 1120, 1560, 1700, 1850, 2010]
    y = 930
    sh.text(x[0], y, "CUT LIST (finished sizes; tenons included)", "k", "start")
    y += 28
    for xx, t in zip(x, ("Qty", "Part", "T", "W", "L", "Stock")):
        sh.text(xx, y, t, "k", "start")
    sh.line(x[0], y + 7, 2130, y + 7, "f")
    rows = [r for r in solid if not (r[0].startswith("Drawer ") and "runner" not in r[0])]
    hs = "each height"
    n = len(b.LEFT_FRONTS) + len(b.RIGHT_FRONTS)
    rows += [("Drawer fronts", n, 0.75, hs, b.DR_W, "4/4"), ("Drawer sides", 2 * n, b.DR_SIDE, hs, b.DR_LEN, "4/4"),
             ("Drawer backs", n, b.DR_SIDE, "height less ¾″", b.DR_W - b.DR_SIDE, "4/4")]
    for name, q, t, w, l, st in rows + ply:
        y += 25
        name = name.replace(" (incl. stub tenon)", "").replace(" (incl. tenons)", "").replace(", upper and lower", "")
        for xx, val in zip(x, (str(q), name, frac(t), w if isinstance(w, str) else frac(w), frac(l), st)):
            sh.text(xx, y, val, "n", "start")
    y += 34
    sh.text(x[0], y, "Drawer heights: left " + ", ".join(map(frac, b.LEFT_FRONTS)) + "; right " + ", ".join(map(frac, b.RIGHT_FRONTS)), "n", "start")
    y += 24
    sh.text(x[0], y, f"Top strips are {b.W / b.N_STRIPS:.1f}″ thick exactly, to total {frac(b.W)}.", "n", "start")
    assert y < PH - 175, "cut list runs into the title block"
    return sh


if __name__ == "__main__":
    b.checks()
    paths = []
    for i, f in enumerate((sheet1, sheet2, sheet3), 1):
        paths.append(os.path.join(b.OUT, f"cabinet-bench-sheet-{i}.svg"))
        f().save(paths[-1])
    pdf = os.path.join(b.OUT, "cabinet-bench-working-drawings.pdf")
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", pdf, *paths], check=True)
    print("wrote", *[os.path.basename(p) for p in paths + [pdf]])
