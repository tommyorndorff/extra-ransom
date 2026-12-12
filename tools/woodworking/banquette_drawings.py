#!/usr/bin/env python3
"""True-scale SVG drawings for the plywood kitchen banquette plan.

Usage: python3 tools/woodworking/banquette_drawings.py
Writes public/static/woodworking/banquette-{side,section,perspective}.svg
Inches; x from the wall, y up from the floor (flipped when drawn). Edit constants, re-run.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_craftsman_drawings import Drawing, frac  # noqa: E402

S = 18
T = 0.719                      # ply thickness (est.; caliper the sheet)
LEAN = math.radians(10)        # backrest lean from vertical (chosen)
TAN = math.tan(LEAN)
DEPTH, HEIGHT = 22.0, 35.0
ARM_Y, ARM_R = 18.0, 2.5       # (est.)
FRONT_LOW_Y = 4.5              # (est.)
DIAG = math.radians(30)        # bottom diagonal (est.)
BAND_W = 4.5                   # band width at the top (est.)
FILLET = 2.0
TOP_R = 1.0
BACK_FOOT = 3.628              # lower back edge stands off the wall
K_Y = 14.423                   # kink in the back edge
DADO_IN = 0.625                # dado back wall, horizontal from J-K
DADO_TOP = 33.5

# --- derived vertices (match the plan's table) ---
A = (BACK_FOOT, 0.0)
K = (BACK_FOOT, K_Y)
J = (0.0, HEIGHT)
assert abs((K[0] - J[0]) / (J[1] - K[1]) - TAN) < 2e-4          # J-K leans 10 deg
C = (DEPTH, FRONT_LOW_Y)
B = (C[0] - FRONT_LOW_Y / math.tan(DIAG), 0.0)                  # 14.206
D = (DEPTH, ARM_Y - ARM_R)
E = (DEPTH - ARM_R, ARM_Y)
# band front edge: leans 10 deg, 4.5 in from J-K measured horizontally at the top
band_x_top = BAND_W + 0.0                                       # at y = 35, J-K is x=0
def band_x(y): return band_x_top + (HEIGHT - y) * TAN
# R2 inside fillet between arm top (y=18) and band front edge, centre above arm
# centre: y = 18 + R ; distance R from the band line
# line: x - band_x(y) = 0 -> x + y*TAN - (band_x_top + HEIGHT*TAN) = 0
c0 = band_x_top + HEIGHT * TAN
cy = ARM_Y + FILLET
cx = c0 - cy * TAN + FILLET * math.sqrt(1 + TAN * TAN)
F = (cx, ARM_Y)
G = (cx - FILLET * math.cos(LEAN), cy - FILLET * math.sin(LEAN) * -1 * -1)
# tangent point on the band line = centre moved perpendicular to it (toward the wall, i.e. -x, -y*)
G = (cx - FILLET * math.cos(LEAN), cy - FILLET * math.sin(LEAN))
# top-front R1 corner
tcx = (c0 - (HEIGHT - TOP_R) * TAN) - TOP_R * math.sqrt(1 + TAN * TAN)
tc = (tcx, HEIGHT - TOP_R)
H = (tc[0] + TOP_R * math.cos(LEAN), tc[1] + TOP_R * math.sin(LEAN))
I = (tc[0], HEIGHT)
assert abs(F[0] - 9.176) < 0.01 and abs(G[0] - 7.206) < 0.01 and abs(G[1] - 19.653) < 0.01, (F, G)
assert abs(H[0] - 4.646) < 0.01 and abs(H[1] - 34.174) < 0.01, H
assert abs(B[0] - 14.206) < 0.01


def arc(cx_, cy_, r, a0, a1, n=14):
    return [(cx_ + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy_ + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def outline():
    pts = [A, B, C, D]
    pts += arc(DEPTH - ARM_R, ARM_Y - ARM_R, ARM_R, 0, 90)[1:]       # D -> E
    pts += [F]
    pts += arc(F[0], ARM_Y + FILLET, FILLET, 270, 180 + 10)[1:]      # F -> G
    pts += [H]
    pts += arc(tc[0], tc[1], TOP_R, 10, 90)[1:]                      # H -> I
    pts += [J, K]
    return pts


M = 95  # margin px


def Y(v): return HEIGHT - v      # flip: drawing y grows down


def flip(pts): return [(x, Y(y)) for x, y in pts]


def side(path):
    w, h = int(DEPTH * S + 2 * M + 60), int(HEIGHT * S + 2 * M)
    d = Drawing(w, h, M, M, s=S)
    d.text(w / 2, 30, "Side panel (make two, mirrored) — 22″ × 35″ blank, all edges square", "h")
    d.poly(flip(outline()), "wood")
    # floor + wall
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(HEIGHT):.1f}" x2="{d.x(DEPTH+1):.1f}" y2="{d.y(HEIGHT):.1f}"/>')
    d.add(f'<line class="floor" x1="{d.x(0):.1f}" y1="{d.y(0):.1f}" x2="{d.x(0):.1f}" y2="{d.y(HEIGHT):.1f}"/>')
    d.text(d.x(0) + 6, d.y(HEIGHT) - 60, "wall", "n", "start")
    # dado (stopped, inside face): back wall parallel to J-K, 0.625 in; width = ply
    def dx(y, off): return off + (HEIGHT - y) * TAN
    d.poly(flip([(dx(K_Y, DADO_IN), K_Y), (dx(DADO_TOP, DADO_IN), DADO_TOP),
                 (dx(DADO_TOP, DADO_IN + T / math.cos(LEAN)), DADO_TOP),
                 (dx(K_Y, DADO_IN + T / math.cos(LEAN)), K_Y)]), "hid")
    d.text(d.x(dx(24, 0.6)) + 74, d.y(Y(24)) , "stopped dado ¼″ deep, inside face", "n", "start")
    d.add(f'<line class="ext" x1="{d.x(dx(24,1.3)):.1f}" y1="{d.y(Y(24)):.1f}" x2="{d.x(dx(24,0.6))+70:.1f}" y2="{d.y(Y(24)):.1f}"/>')
    # dimensions
    d.dim_h(A[0], B[0], d.y(HEIGHT) + 26, f"floor contact {B[0]-A[0]:.2f}″", d.y(HEIGHT))
    d.dim_h(0, DEPTH, d.y(HEIGHT) + 56, "22″ overall depth", d.y(HEIGHT))
    d.dim_v(0, HEIGHT, d.x(DEPTH) + 40, "35″", d.x(DEPTH) + 6, left=False)
    d.dim_v(HEIGHT - ARM_Y, HEIGHT, d.x(0) - 30, "arm top 18″ (est.)", d.x(0))
    d.dim_v(HEIGHT - K_Y, HEIGHT, d.x(0) - 64, "kink at 14⅜″", d.x(0))
    d.text(d.x(C[0]) - 14, d.y(Y(C[1])) + 22, "C: 30° diagonal (est.)", "n", "end")
    d.text(d.x(J[0]) + 4, d.y(0) - 6, "J (scribe to wall)", "n", "start")
    d.text(d.x(I[0]) + 70, d.y(0) - 6, "lean 10° from vertical (J–K, band front)", "n", "start")
    # vertex labels
    for name, p in zip("ABCDEFGHIJK", [A, B, C, D, E, F, G, H, I, J, K]):
        d.text(d.x(p[0]) + (-7 if name in "AJK" else 7), d.y(Y(p[1])) + (14 if name in "AB" else -5), name, "t",
               "end" if name in "AJK" else "start")
    d.save(path, "Banquette side panel profile, true scale")


def section(path):
    w, h = int(DEPTH * S + 2 * M + 60), int(HEIGHT * S + 2 * M)
    d = Drawing(w, h, M, M, s=S)
    d.text(w / 2, 30, "Section through the centre divider (side panel ghosted)", "h")
    d.poly(flip(outline()), "face")
    d.add(f'<line class="floor" x1="{d.x(-1):.1f}" y1="{d.y(HEIGHT):.1f}" x2="{d.x(DEPTH+1):.1f}" y2="{d.y(HEIGHT):.1f}"/>')
    d.add(f'<line class="floor" x1="{d.x(0):.1f}" y1="{d.y(0):.1f}" x2="{d.x(0):.1f}" y2="{d.y(HEIGHT):.1f}"/>')
    hz = T / math.cos(LEAN)                       # horizontal thickness of a leaning panel
    bx = lambda y, off: off + (HEIGHT - y) * TAN
    # ledger (2x6 flat) behind the rail
    d.rect(0, Y(12), 4.19, Y(10.5), "spacer")
    d.text(d.x(0.2), d.y(Y(10.5)) + 16, "ledger", "n", "start")
    # backrest (level top and bottom), back face 0.625 from J-K
    d.poly(flip([(bx(K_Y, DADO_IN), K_Y), (bx(DADO_TOP, DADO_IN), DADO_TOP),
                 (bx(DADO_TOP, DADO_IN + hz), DADO_TOP), (bx(K_Y, DADO_IN + hz), K_Y)]), "wood")
    # rear rail 5 in vertical
    d.rect(4.253, Y(14.42), 4.972, Y(9.42), "wood")
    # deck: 2 deg pitch, front top 15.0, 16.52 deep
    fx, bxd = 21.5, 21.5 - 16.52
    drop = 16.52 * math.tan(math.radians(2))
    d.poly(flip([(bxd, 15.0 - drop), (fx, 15.0), (fx, 15.0 - T), (bxd, 15.0 - drop - T)]), "wood")
    # apron: outer top (21.5, 14.28) -> bottom (20.55, 8.86), leans 10 deg
    d.poly(flip([(21.5, 14.28), (20.55, 8.86), (20.55 - hz, 8.86), (21.5 - hz, 14.28)]), "wood")
    # divider (side view of its edge is the section cut): corners from the plan
    d.poly(flip([(4.97, 0), (19.82, 0), (19.82, 8.86), (20.77, 14.26), (4.97, 13.70)]), "face")
    # cushion 4 in, compressed seat 18
    d.poly(flip([(4.35, 15.0 - drop + 0.0), (21.35, 15.0), (21.35, 19.0), (4.35, 19.0 - 0.0)]), "spacer")
    d.text(d.x(12.8), d.y(Y(17.2)) + 4, "cushion 4″ (≈3″ compressed)", "n")
    d.text(d.x(12.8), d.y(Y(11.4)) + 4, "deck 16½″, pitched 2°", "n")
    d.text(d.x(13), d.y(Y(5)), "divider (32¼″ from each end)", "n")
    d.text(d.x(3.0) + 50, d.y(Y(26)), "backrest 10° lean", "n", "start")
    d.add(f'<line class="ext" x1="{d.x(bx(26, 1.0)):.1f}" y1="{d.y(Y(26)):.1f}" x2="{d.x(3.0)+46:.1f}" y2="{d.y(Y(26)):.1f}"/>')
    d.text(d.x(20.0) + 4, d.y(Y(7.4)) + 22, "apron 5½″", "n", "end")
    d.text(d.x(2.5), d.y(Y(8.6)) + 18, "rail 5″", "n", "start")
    # dims
    d.dim_v(Y(15.0), HEIGHT, d.x(DEPTH) + 36, "deck 15″ at front", d.x(DEPTH) + 6, left=False)
    d.dim_v(Y(18.0), HEIGHT, d.x(DEPTH) + 66, "seat 18″ compressed", d.x(DEPTH) + 6, left=False)
    d.dim_h(bx(19, DADO_IN + hz), 21.35, d.y(HEIGHT) + 30, "seat depth at seat height 17.65″", d.y(HEIGHT))
    d.dim_h(0, DEPTH, d.y(HEIGHT) + 60, "22″ overall", d.y(HEIGHT))
    d.save(path, "Banquette section through the centre divider")


# ---------------------------------------------------------------------------
# Perspective view: every part is a 2D outline in (x depth, y up) extruded along
# z (the 66 in length). Back-face culling + per-piece draw order (far to near).
# ---------------------------------------------------------------------------
LENGTH = 66.0


def _sub(a, b): return tuple(i - j for i, j in zip(a, b))
def _dot(a, b): return sum(i * j for i, j in zip(a, b))
def _cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def _norm(a):
    n = math.sqrt(_dot(a, a))
    return tuple(i / n for i in a)


def perspective(path):
    target = (11.0, 14.0, LENGTH / 2)
    cam = tuple(t + 210 * k for t, k in zip(target, _norm((0.80, 0.50, -0.85))))
    fwd = _norm(_sub(target, cam))
    right = _norm(_cross((0, 1, 0), fwd))
    up = _cross(fwd, right)
    F = 1.0

    def proj(p):
        v = _sub(p, cam)
        z = _dot(v, fwd)
        return (F * _dot(v, right) / z, -F * _dot(v, up) / z, z)

    light = _norm((0.5, 0.8, -0.6))
    faces = []   # (piece_index, depth, pts3d, colour)

    def extrude(poly, z0, z1, base, order, thin=False):
        # outline orientation
        area = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                   for i in range(len(poly)))
        ccw = area > 0
        out = []
        n = len(poly)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]
            ex, ey = b[0] - a[0], b[1] - a[1]
            nx, ny = (ey, -ex) if ccw else (-ey, ex)
            ln = math.hypot(nx, ny)
            if ln < 1e-9:
                continue
            out.append(((nx / ln, ny / ln, 0.0), [(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)]))
        out.append(((0, 0, -1.0), [(x, y, z0) for x, y in poly]))
        out.append(((0, 0, 1.0), [(x, y, z1) for x, y in poly]))
        walls, caps = out[:-2], out[-2:]
        for group in (walls, caps):
            vis = []
            for nrm, pts in group:
                c = tuple(sum(q[k] for q in pts) / len(pts) for k in range(3))
                if _dot(nrm, _sub(cam, c)) <= 0:
                    continue
                shade = 0.62 + 0.38 * max(0.0, _dot(nrm, light))
                col = tuple(min(255, int(ch * shade)) for ch in base)
                depth = _dot(_sub(c, cam), fwd)
                vis.append((depth, pts, col))
            vis.sort(key=lambda t: -t[0])
            for depth, pts, col in vis:
                faces.append((order, pts, col))

    WOOD = (236, 210, 172)
    CUSH = (92, 128, 176)
    hz = T / math.cos(LEAN)
    bx = lambda y, off: off + (HEIGHT - y) * TAN
    drop = 16.52 * math.tan(math.radians(2))
    L0, L1 = 0.0, LENGTH
    inner0, inner1 = T, LENGTH - T
    side = outline()
    # far side, then interior, then cushion, then near side
    extrude(side, L1 - T, L1, WOOD, 0)
    extrude([(4.97, 0), (19.82, 0), (19.82, 8.86), (20.77, 14.26), (4.97, 13.70)],
            LENGTH / 2 - T / 2, LENGTH / 2 + T / 2, WOOD, 1)
    extrude([(bx(K_Y, DADO_IN), K_Y), (bx(DADO_TOP, DADO_IN), DADO_TOP),
             (bx(DADO_TOP, DADO_IN + hz), DADO_TOP), (bx(K_Y, DADO_IN + hz), K_Y)],
            inner0 - 0.25, inner1 + 0.25, WOOD, 2)
    extrude([(4.253, 9.42), (4.972, 9.42), (4.972, 14.42), (4.253, 14.42)], inner0, inner1, WOOD, 3)
    extrude([(21.5 - hz, 14.28), (21.5, 14.28), (20.55, 8.86), (20.55 - hz, 8.86)], inner0, inner1, WOOD, 4)
    fx, bxd = 21.5, 21.5 - 16.52
    extrude([(bxd, 15.0 - drop - T), (fx, 15.0 - T), (fx, 15.0), (bxd, 15.0 - drop)], inner0, inner1, WOOD, 5)
    extrude([(4.35, 15.0 - drop), (21.35, 15.0), (21.35, 19.0), (4.35, 19.0)], inner0 + 0.1, inner1 - 0.1, CUSH, 6)
    extrude(side, L0, L0 + T, WOOD, 7)

    faces.sort(key=lambda f: f[0])   # stable: keeps far->near order inside a piece
    pj = [[proj(p) for p in f[1]] for f in faces]
    xs = [q[0] for poly in pj for q in poly]
    ys = [q[1] for poly in pj for q in poly]
    W, Hh, pad = 900, 640, 50
    sc = min((W - 2 * pad) / (max(xs) - min(xs)), (Hh - 2 * pad - 30) / (max(ys) - min(ys)))
    d = Drawing(W, Hh, 0, 0)
    d.text(W / 2, 30, "Perspective view from the front left (cushion shown in blue)", "h")
    ox = (W - sc * (max(xs) - min(xs))) / 2 - sc * min(xs)
    oy = 50 + (Hh - 80 - sc * (max(ys) - min(ys))) / 2 - sc * min(ys)
    # floor line hint and wall plane
    for (order, pts, col), poly in zip(faces, pj):
        pts2 = ' '.join(f'{ox + sc * q[0]:.1f},{oy + sc * q[1]:.1f}' for q in poly)
        d.add(f'<polygon points="{pts2}" fill="rgb{col}" stroke="#4a3320" stroke-width="0.9" stroke-linejoin="round"/>')
    d.save(path, "Banquette in perspective")


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "static", "woodworking")
    os.makedirs(out, exist_ok=True)
    side(os.path.join(out, "banquette-side.svg"))
    section(os.path.join(out, "banquette-section.svg"))
    perspective(os.path.join(out, "banquette-perspective.svg"))
    print("ok", [tuple(round(v, 3) for v in p) for p in (A, B, C, D, E, F, G, H, I, J, K)])
