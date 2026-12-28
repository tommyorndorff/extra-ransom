#!/usr/bin/env python3
"""Hexagonal bodkin body printed around a sewing needle and three disc magnets.

The body prints lying on one hex flat, with two pauses. At MAG_PAUSE two magnets
go in flat, just above the bed-side face. At Z_PAUSE the needle is laid in its open
pocket, eye end first, and a third magnet goes in on edge behind the butt face; the
next layer roofs both over. A cup around the needle at the nose takes a drop of CA
glue. A small cradle in front of the nose carries the needle until the pocket is
closed; only a one-layer tab joins it to the body, so it snaps off. The top
face, opposite the two flat magnets, is covered in side-by-side gouge cuts.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_bodkin_stl.py
Units: mm.

Frame: x from the nose face (0) to the butt, y across, z up from the bed.
"""
import math
import os

import numpy as np
from manifold3d import CrossSection, JoinType, Manifold, OpType

import generate_rod_tools_stls as R

# ── needle ───────────────────────────────────────────────────────────────
SHANK_D = 1.25
EYE_T, EYE_W, EYE_L = 0.88, 1.91, 15.0   # flattened eye end
BURIED = 30.0                            # nose face to the end of the eye

# ── body ─────────────────────────────────────────────────────────────────
L = 75.0
AF = 16.0                 # across flats
ROUND = 1.6               # radius on every outside edge and corner
SINK = 0.2                # cut off the bottom, where that radius is too flat to print
CUP_R, CUP_D = 2.5, 2.0   # glue cup: mouth radius, depth
LIP = 0.8                 # radius on the cup's rim

# ── printing ─────────────────────────────────────────────────────────────
LAYER = 0.2               # first layer too
CLR = 0.30                # total side clearance, needle to pocket
END_GAP = 0.5             # behind the eye
SHOULDER_GAP = 0.3        # between the eye and the shoulder that stops it pulling out
Z_FLOOR = 7.2             # floor under the shank
EYE_STEP = 0.2            # the floor under the eye is higher, as the eye is thinner
STEP_BACK = 3.0           # step starts this far behind the shoulder, clear of the needle's taper
Z_PAUSE = 8.6             # pocket is open up to here

# ── magnets ──────────────────────────────────────────────────────────────
MAG_D, MAG_T, MAG_TOL = 6.0, 2.0, 0.1    # disc; tolerance is typical (est.)
MAG_CLR = 0.3             # on the diameter, and on the thickness of the one on edge
MAG_X = (48.0, 62.0)      # centres of the two flat ones
MAG_FLOOR = 0.8           # four layers between them and the face
MAG_PAUSE = 3.0
BUTT_WALL = 0.9           # two 0.42 mm lines and a little
BUTT_FLOOR = 2.4          # bottom of the butt magnet; it is ready at the needle's pause
MAG_BR = 1.3              # tesla, about N42 (est.)

# ── carving ──────────────────────────────────────────────────────────────
CV_W, CV_LAND = 0.62, 0.46   # gouge cut at the surface, and the land left between two
CV_DEPTH = 0.4               # two layers
CV_BEVEL = 0.12              # the cut is this much narrower each side at its floor
CV_X, CV_Y = (3.2, L - 3.2), 3.42   # the carving stays inside this, with round ends
CV_CORNER = 3.4
CV_TIP = 0.28                # every cut ends in a round tip of at least this radius
CV_SEED = 1                  # places the fans; the scrolls and bands are set out in carving()
CV_GRID = 0.03

# ── break-off cradle ─────────────────────────────────────────────────────
CRADLE_X = -20.0          # middle of the post, in front of the nose
POST_T, POST_W = 3.0, 6.0 # along and across the needle
POST_TOP = 8.2            # done before the pause, and lower than the needle's top
BASE_T, BASE_W = 8.0, 11.0  # the post spreads to this at the foot, so it can't be knocked over
FOOT = 14.0               # square, one layer, to hold the bed
TAB_W, NECK_W = 4.0, 1.2  # the tab narrows to the neck where it meets the body
NECK_X = 1.5              # neck ends here, under the rounded nose edge

AXIS_Z = Z_FLOOR + SHANK_D / 2
MID_Z, TOP_Z = AF / 2 - SINK, AF - SINK
X_SHOULDER = BURIED - EYE_L - SHOULDER_GAP
X_END = BURIED + END_GAP
SLOT_W, EYE_SLOT_W = SHANK_D + CLR, EYE_W + CLR
NEEDLE_MAX = 80.0         # longest needle to balance, overall (assumed; the real one is unknown)
STICKOUT = NEEDLE_MAX - BURIED


def section(inset):
    """Rounded hexagon, a flat at the bottom, moved in by `inset`."""
    r = ROUND - inset
    corner = (AF / 2 - ROUND) / math.cos(math.radians(30))
    return [(corner * math.cos(math.radians(60 * i)) + r * math.cos(math.radians(60 * i + a)),
             corner * math.sin(math.radians(60 * i)) + r * math.sin(math.radians(60 * i + a)))
            for i in range(6) for a in np.linspace(-30, 30, 13)]


def blank():
    """The hull of a ball at each corner of a smaller hexagon, cut flat for the bed."""
    pts = []
    for t in np.radians(np.linspace(0, 90, 19)):
        x, inset = ROUND * (1 - math.sin(t)), ROUND * (1 - math.cos(t))
        for y, z in section(inset):
            pts += [(x, y, z + MID_Z), (L - x, y, z + MID_Z)]
    return Manifold.hull_points(np.array(pts)).trim_by_plane((0, 0, 1), 0)


def cup():
    """Bowl with a rolled rim, turned about the needle's axis and opening at x = 0."""
    a = np.radians(np.linspace(0, 90, 25))
    d = CUP_D - LIP
    bowl = [(CUP_R * math.sin(t), LIP + d * math.cos(t)) for t in a]
    rim = [(CUP_R + LIP * (1 - math.cos(t)), LIP * (1 - math.sin(t))) for t in a[1:]]
    prof = [(0, -1)] + [(CUP_R + LIP, -1)] + rim[::-1] + bowl[::-1]
    return CrossSection([prof]).revolve(96).rotate((0, 90, 0)).translate((0, 0, AXIS_Z))


def pocket():
    return (R.box(-1, X_SHOULDER + 0.01, -SLOT_W / 2, SLOT_W / 2, Z_FLOOR, Z_PAUSE)
            + R.box(X_SHOULDER, X_SHOULDER + STEP_BACK, -EYE_SLOT_W / 2, EYE_SLOT_W / 2,
                    Z_FLOOR, Z_PAUSE)
            + R.box(X_SHOULDER + STEP_BACK - 0.01, X_END, -EYE_SLOT_W / 2, EYE_SLOT_W / 2,
                    Z_FLOOR + EYE_STEP, Z_PAUSE))


def cradle():
    """Post with an open slot at the pocket's floor height, on a one-layer foot and tab."""
    x, w = CRADLE_X, SLOT_W / 2
    m = R.box(x - POST_T / 2, x + POST_T / 2, -POST_W / 2, POST_W / 2, 0, POST_TOP)
    m += Manifold.batch_hull([
        R.box(x - BASE_T / 2, x + BASE_T / 2, -BASE_W / 2, BASE_W / 2, 0, LAYER),
        R.box(x - POST_T / 2, x + POST_T / 2, -POST_W / 2, POST_W / 2, 0, Z_FLOOR - 0.6)])
    m -= R.box(x - POST_T, x + POST_T, -w, w, Z_FLOOR, AF)
    m += R.box(x - FOOT / 2, x + FOOT / 2, -FOOT / 2, FOOT / 2, 0, LAYER)
    x0 = x + FOOT / 2 - 0.01
    tab = CrossSection([[(x0, -TAB_W / 2), (-3, -TAB_W / 2), (0, -NECK_W / 2), (NECK_X, -NECK_W / 2),
                         (NECK_X, NECK_W / 2), (0, NECK_W / 2), (-3, TAB_W / 2), (x0, TAB_W / 2)]])
    return m + tab.extrude(LAYER)


def magnet_pockets():
    m = Manifold()
    for x in MAG_X:
        m += R.cyl_z(MAG_PAUSE - MAG_FLOOR, MAG_D + MAG_CLR, 128).translate((x, 0, MAG_FLOOR))
    return m + butt_pocket()


def butt_pocket():
    """Slot with a round bottom, open upward until the needle's pause."""
    d, t = MAG_D + MAG_CLR, MAG_T + MAG_CLR
    x, z = L - BUTT_WALL - t, BUTT_FLOOR + d / 2
    return (R.cyl_x(t, d, 128).translate((x, 0, z)) + R.box(x, x + t, -d / 2, d / 2, z, Z_PAUSE)) \
        .trim_by_plane((0, 0, -1), -Z_PAUSE)


def flat_magnets(dz=0.0, tol=0.0):
    m = Manifold()
    for x in MAG_X:
        m += R.cyl_z(MAG_T + tol, MAG_D + tol, 128).translate((x, 0, MAG_FLOOR + dz))
    return m


def butt_magnet(dz=0.0, tol=0.0):
    """Resting on the bottom of its slot, in the middle of the slot's thickness."""
    d, t = MAG_D + tol, MAG_T + tol
    return R.cyl_x(t, d, 128).translate((L - BUTT_WALL - (MAG_T + MAG_CLR + t) / 2, 0,
                                         BUTT_FLOOR + d / 2 + dz))


class Carving:
    """Overlapping shapes filled with parallel gouge cuts, drawn front to back.

    Works on a grid. `depth` is the distance in from the edge of the nearest cut
    (negative on the lands); `free` is the distance to anything already drawn.
    """
    pitch = CV_W + CV_LAND

    def __init__(self):
        (x0, x1), pad = CV_X, 0.8
        self.x, self.y = np.meshgrid(np.arange(x0 - pad, x1 + pad, CV_GRID),
                                     np.arange(-CV_Y - pad, CV_Y + pad, CV_GRID))
        qx = np.abs(self.x - (x0 + x1) / 2) - (x1 - x0) / 2 + CV_CORNER
        qy = np.abs(self.y) - CV_Y + CV_CORNER
        self.free = CV_CORNER - np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) - np.minimum(np.maximum(qx, qy), 0)
        self.depth = np.full(self.x.shape, -1.0)
        self.bends, self.cuts = [], None

    def lane(self, t):
        return CV_W / 2 - np.abs(np.mod(t, self.pitch) - CV_W / 2)

    def put(self, cut, dist):
        self.depth = np.maximum(self.depth, np.minimum(cut, self.free))
        self.free = np.minimum(self.free, dist - CV_LAND)

    def fan(self, cx, cy, n):
        """n cuts round one centre."""
        r, edge = np.hypot(self.x - cx, self.y - cy), n * self.pitch - CV_LAND
        self.put(np.minimum(self.lane(edge - r), edge - r), r - edge)

    def scroll(self, cx, cy, turns, start, way, trim=0.46):
        """One spiral cut. It ends at `start` degrees and widens anticlockwise if way is 1.
        `trim` makes the whole spiral that much smaller in radius; 0.46 gives a clean eye."""
        p, a = self.pitch, math.radians(start)
        dx, dy = self.x - cx, self.y - cy
        r = np.hypot(dx, dy)
        th = np.mod(way * (np.arctan2(dy, dx) - a), 2 * math.pi) / (2 * math.pi)
        q = r + trim - p * th
        edge, last = p * (turns - 1 + th) + CV_W - trim, p * (turns - 1) + CV_W - trim
        cut = np.where(q < 0, -0.2, np.minimum(self.lane(q), edge - r))
        cut = np.where((r > last) & (th > 0.5), np.minimum(cut, (1 - th) * 2 * math.pi * r), cut)
        cut = np.maximum(cut, 0.17 - r)                      # the eye
        ex, ey = math.cos(a), math.sin(a)
        u = np.clip(dx * ex + dy * ey, last, last + p)       # the step where the cut ends
        step = np.hypot(dx - u * ex, dy - u * ey)
        self.put(cut, np.where((r > edge) & (th < 0.5), np.minimum(r - edge, step), r - edge))

    def band(self, points, n):
        """n cuts side by side along a smooth curve through the points."""
        line = smooth_curve(points)
        radius = 1 / max(np.abs(curvature(line)))
        self.bends.append(radius - (n * self.pitch - CV_LAND) / 2)   # on the innermost edge
        near, side = np.full(self.x.shape, 1e9), np.zeros(self.x.shape)
        for a, b in zip(line, line[1:]):
            v = b - a
            u = np.clip(((self.x - a[0]) * v[0] + (self.y - a[1]) * v[1]) / (v @ v), 0, 1)
            ex, ey = self.x - a[0] - u * v[0], self.y - a[1] - u * v[1]
            d = np.hypot(ex, ey)
            side = np.where(d < near, np.sign(v[0] * ey - v[1] * ex), side)
            near = np.minimum(near, d)
        half = (n * self.pitch - CV_LAND) / 2
        self.put(np.minimum(self.lane(near * side + half), half - near), near - half)

    def fill(self):
        """Tuck fans into the gaps, each time taking the one that adds the most long, clean arcs."""
        rng = np.random.default_rng(CV_SEED)
        ny, nx = self.x.shape
        turn = np.linspace(0, 2 * math.pi, 180, endpoint=False)

        def look(x, y):
            i = np.clip(np.round((y - self.y[0, 0]) / CV_GRID).astype(int), 0, ny - 1)
            j = np.clip(np.round((x - self.x[0, 0]) / CV_GRID).astype(int), 0, nx - 1)
            return self.free[i, j]

        def worth(cx, cy, n):
            total = 0.0
            for k in range(n):
                r = n * self.pitch - CV_LAND - k * self.pitch - CV_W / 2
                open_ = look(cx + r * np.cos(turn), cy + r * np.sin(turn)) > CV_W / 2 - 0.05
                if open_.all():
                    return -1.0                            # a whole ring; fans only
                runs = np.split(np.roll(open_, -int(np.argmin(open_))), np.nonzero(np.diff(
                    np.roll(open_, -int(np.argmin(open_)))))[0] + 1)
                for run in runs:
                    size = run.sum() * r * turn[1]
                    total += size if size > 2.6 else -1.5 * size
            return total

        while True:
            best = (2.6, None)
            for _ in range(900):
                fan = (rng.uniform(CV_X[0] - 2, CV_X[1] + 2), rng.uniform(-CV_Y - 2.5, CV_Y + 2.5),
                       int(rng.integers(1, 6)))
                if look(np.array(fan[0]), np.array(fan[1])) < -0.1:     # its middle must be hidden
                    best = max(best, (worth(*fan), fan), key=lambda b: b[0])
            if best[1] is None:
                return
            self.fan(*best[1])

    def outline(self, inset=0.0):
        """The cuts as polygons, moved in by `inset`, every tip and corner round."""
        from contourpy import contour_generator
        if self.cuts is None:
            loops = contour_generator(self.x, self.y, self.depth).lines(1e-4)
            g = CrossSection([p[:-1].tolist() for p in loops if len(p) > 4])   # holes run the other way
            g = CrossSection.batch_boolean([c for c in g.decompose() if c.area() > 1.4], OpType.Add)
            for r in (-CV_TIP, 0.21, -CV_TIP):    # round the cuts' corners, then the lands', then the cuts' again
                g = g.offset(r, JoinType.Round, 2, 40).offset(-r, JoinType.Round, 2, 40)
            self.cuts = CrossSection.batch_boolean([c for c in g.decompose() if c.area() > 1.4], OpType.Add)
        return self.cuts.offset(-inset, JoinType.Round, 2, 40).simplify(0.006)


def smooth_curve(points):
    """Evenly sampled cubic spline through the points; its curvature has no jumps."""
    p = np.array(points, float)
    t = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    h, n = np.diff(t), len(p)
    a, b = np.eye(n), np.zeros((n, 2))
    for i in range(1, n - 1):
        a[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        b[i] = 6 * ((p[i + 1] - p[i]) / h[i] - (p[i] - p[i - 1]) / h[i - 1])
    m = np.linalg.solve(a, b)
    u = np.linspace(0, t[-1], int(t[-1] / 0.15))
    k = np.clip(np.searchsorted(t, u, side="right") - 1, 0, n - 2)
    e, f, d = (t[k + 1] - u)[:, None], (u - t[k])[:, None], h[k][:, None]
    return (m[k] * e ** 3 + m[k + 1] * f ** 3) / (6 * d) + (p[k] / d - m[k] * d / 6) * e \
        + (p[k + 1] / d - m[k + 1] * d / 6) * f


def curvature(line):
    v = np.gradient(line, axis=0)
    w = np.gradient(v, axis=0)
    return ((v[:, 0] * w[:, 1] - v[:, 1] * w[:, 0]) / np.hypot(*v.T) ** 3)[3:-3]


def thin_lands(g, least=0.4):
    """What is left between the cuts that is narrower than `least`."""
    land = CrossSection.square((L, 2 * CV_Y + 2)).translate((0, -CV_Y - 1)) - g
    return (land - land.offset(-least / 2, JoinType.Round, 2, 32).offset(least / 2 + 0.01, JoinType.Round, 2, 32)) \
        ^ CrossSection.square((L - 2, 2 * CV_Y + 1), True).translate((L / 2, 0))


def carving():
    """Front to back: scrolls, the bands that sweep between them, then fans in the gaps."""
    c = Carving()
    c.scroll(6.3, -0.95, 2, 60, -1)
    c.scroll(17.3, 0.0, 3, -40, 1)
    c.band([(-1, 1.6), (5, 1.95), (9.5, 0.9), (13.3, -1.2), (17.3, -2.0)], 3)
    c.scroll(27.2, 0.95, 2, -160, 1)
    c.scroll(53.2, 0.0, 3, -120, -1)
    c.scroll(39.4, -0.95, 2, 100, -1)
    c.band([(17.3, 0.2), (21.5, -0.6), (26.5, -1.9), (31.2, -1.3), (35.2, 0.8), (39.5, 1.95), (44, 0.9),
            (48.3, -1.3), (53.2, -2.0)], 3)
    c.scroll(64.6, 0.95, 2, -60, 1)
    c.band([(53.2, 1.6), (56.5, 1.5), (60.2, -0.4), (64.5, -1.95), (69.2, -1.2), (75, 1.6)], 3)
    c.fill()
    return c


def carving_cut(c):
    """Sloping sides, in half-layer steps."""
    n = 4
    h, m = CV_DEPTH / n, Manifold()
    for i in range(n):
        m += c.outline(CV_BEVEL * (1 - (i + 0.5) / n)).extrude(h + (1 if i == n - 1 else 0.001)) \
            .translate((0, 0, TOP_Z - CV_DEPTH + i * h))
    return m


def pull(gap):
    """Grams of pull on thick flat steel `gap` mm away: the poles as charged discs, steel as a mirror.
    Good for gaps of 1 mm or more; closer than that the grid is too coarse."""
    a = MAG_D / 2e3
    rr, ph = (np.arange(40) + 0.5) / 40 * a, (np.arange(72) + 0.5) / 72 * 2 * math.pi
    r2, p2 = np.meshgrid(rr, ph)
    dq = MAG_BR / (4 * math.pi) * r2 * (a / 40) * (2 * math.pi / 72)
    rho = (np.arange(160) + 0.5) / 160 * 5 * a
    def bz(z):
        d2 = (rho[:, None, None] - r2 * np.cos(p2)) ** 2 + (r2 * np.sin(p2)) ** 2 + z * z
        return (dq * z / d2 ** 1.5).sum(axis=(1, 2))
    b = 2 * (bz(gap / 1e3) - bz((gap + MAG_T) / 1e3))
    return float((b * b * 2 * math.pi * rho).sum() * (5 * a / 160) / (2 * 4e-7 * math.pi) / 9.81 * 1e3)


def needle(dz=0.0):
    """As measured, resting on the floor; the point is only drawn."""
    x_eye = BURIED - EYE_L
    z = AXIS_Z + dz
    m = R.cyl_x(x_eye + STICKOUT - 8, SHANK_D).translate((8 - STICKOUT, 0, z))
    m += Manifold.cylinder(8, 0.05, SHANK_D / 2, 64).rotate((0, 90, 0)).translate((-STICKOUT, 0, z))
    m += R.box(x_eye, BURIED, -EYE_W / 2, EYE_W / 2, z - EYE_T / 2, z + EYE_T / 2)
    return m


def checks(body):
    out = {}
    for name, z in (("pause", Z_PAUSE), ("floor", Z_FLOOR), ("eye floor", Z_FLOOR + EYE_STEP),
                    ("height", TOP_Z)):
        assert abs(z / LAYER - round(z / LAYER)) < 1e-6, f"{name} is not on a layer"
    out["layers below pause"] = round(Z_PAUSE / LAYER)
    # the needle lies below the last printed surface and touches nothing but the floor
    n = needle(0.02)                          # the raised eye floor lifts the needle 0.015
    assert (n ^ body).volume() < 1e-6, "needle does not fit"
    out["needle below pause"] = Z_PAUSE - (Z_FLOOR + SHANK_D)
    assert 0.1 <= out["needle below pause"] <= 0.25, "nozzle strike, or a roof too far off"
    assert n.bounding_box()[5] < Z_PAUSE - 0.1
    # drop-in: nothing over the needle at the pause, across the whole print
    lower = body.trim_by_plane((0, 0, -1), -Z_PAUSE)
    assert abs(lower.bounding_box()[5] - Z_PAUSE) < 1e-6
    for dz in np.arange(0.02, 2.0, 0.1):
        assert (needle(dz) ^ lower).volume() < 1e-6, "needle cannot be lowered in at the pause"
    # and roofed by the next layer
    roof = body.slice(Z_PAUSE + LAYER / 2)
    out["cover above pocket"] = TOP_Z - Z_PAUSE
    assert (R.box(CUP_D + 0.5, X_END, -EYE_SLOT_W / 2, EYE_SLOT_W / 2, 0, 1)
            .project() - roof).area() < 1e-6, "roof has a hole"
    out["floor below pocket"] = Z_FLOOR
    out["bridge span"] = EYE_SLOT_W
    assert EYE_SLOT_W < 5
    # side walls at the level of the pocket, on the narrowest slice
    out["side wall"] = min(-CrossSection.bounds(body.slice(z))[1] - EYE_SLOT_W / 2
                           for z in (Z_FLOOR + 0.01, Z_PAUSE - 0.01))
    assert min(out["side wall"], out["cover above pocket"], out["floor below pocket"]) >= 2.4
    # shoulder and rotation
    out["shoulder each side"] = (EYE_W - SLOT_W) / 2
    assert out["shoulder each side"] >= 0.15, "the eye could pull through the shank slot"
    h = Z_PAUSE - Z_FLOOR - EYE_STEP
    diag = math.hypot(EYE_W, EYE_T)
    assert diag > h, "the eye can turn over in its pocket"
    out["turn before glue deg"] = math.degrees(math.asin(h / diag) - math.atan2(EYE_T, EYE_W))
    # cup
    flat = AF / 2 - ROUND
    out["rim to rounded edge"] = flat - (CUP_R + LIP) - abs(AXIS_Z - MID_Z)
    assert out["rim to rounded edge"] > 0.3
    full = R.box(0, CUP_D, -4, 4, 0, AF)
    out["cup volume uL"] = ((cup() - needle()) ^ full).volume()
    # outside: flats where they should be, and a flat on the bed
    x0, y0, z0, x1, y1, z1 = body.bounding_box()
    assert max(abs(x0), abs(z0), abs(x1 - L), abs(z1 - TOP_Z)) < 1e-6
    out["across corners"] = y1 - y0
    out["bed flat"] = 2 * body.slice(1e-3).bounds()[3]
    # overhang of layer 2 over layer 1 at the rounded bottom edges
    b1, b2 = body.slice(LAYER / 2).bounds(), body.slice(1.5 * LAYER).bounds()
    out["layer 2 overhang"] = max(b2[2] - b1[2], b2[3] - b1[3])
    assert out["layer 2 overhang"] < 0.35
    return out


def cradle_checks(body, part):
    out = {}
    lower = part.trim_by_plane((0, 0, -1), -Z_PAUSE)
    for dz in np.arange(0.02, 2.0, 0.1):
        assert (needle(dz) ^ lower).volume() < 1e-6, "needle cannot be laid into pocket and cradle"
    c = cradle()
    for z in (Z_FLOOR, POST_TOP):
        assert abs(z / LAYER - round(z / LAYER)) < 1e-6, "cradle is not on a layer"
    assert (needle(-0.02) ^ c).volume() > 1e-6, "cradle does not carry the needle"
    out["cradle below pause"] = Z_PAUSE - POST_TOP
    assert LAYER <= POST_TOP - (AXIS_Z - 0.2) and POST_TOP <= Z_FLOOR + SHANK_D - LAYER, \
        "cradle stands above the needle, or is too shallow to hold it"
    # a uniform needle's balance point must fall between the cradle and the pocket
    out["balance point"] = BURIED - NEEDLE_MAX / 2
    out["longest balanced"] = 2 * (BURIED - (CRADLE_X + POST_T / 2))
    assert out["longest balanced"] >= NEEDLE_MAX + 10
    out["longest without cradle"] = 2 * (BURIED - CUP_D)
    out["shortest that reaches"] = BURIED - (CRADLE_X - POST_T / 2)
    # any needle too long to stay put on its own must reach the cradle
    assert out["shortest that reaches"] < out["longest without cradle"], "some needles still tip"
    # joined by the first layer only
    assert len(part.slice(LAYER / 2).decompose()) == 1, "tab does not reach the body"
    assert len(part.trim_by_plane((0, 0, 1), LAYER + 0.001).decompose()) == 2, "tab is too thick"
    assert (c ^ body.trim_by_plane((0, 0, 1), LAYER)).volume() < 1e-6
    assert (c ^ cup()).volume() < 1e-6, "cradle blocks the glue cup"
    lean = (BASE_T - POST_T) / 2 / (Z_FLOOR - 0.6)
    assert lean < 1 and POST_TOP / min(BASE_T, BASE_W) < 1.5, "post too slender"
    assert CRADLE_X + FOOT / 2 < -5, "foot crowds the nose"
    out["neck area mm2"] = NECK_W * LAYER
    out["post wall"] = (POST_W - SLOT_W) / 2
    assert out["post wall"] >= 1.6
    return out


def magnet_checks(body, part):
    out = {}
    for z in (MAG_FLOOR, MAG_PAUSE, BUTT_FLOOR):
        assert abs(z / LAYER - round(z / LAYER)) < 1e-6, "a magnet pocket is not on a layer"
    assert MAG_PAUSE <= Z_FLOOR - 1.0, "the two pauses run into each other"
    for m, z in ((flat_magnets, MAG_PAUSE), (butt_magnet, Z_PAUSE)):
        lower = part.trim_by_plane((0, 0, -1), -z)
        for dz in np.arange(0.02 if m is butt_magnet else 0.001, 7.0, 0.2):
            assert (m(dz, MAG_TOL) ^ lower).volume() < 1e-6, "a magnet cannot be dropped in"
        room = z - m().bounding_box()[5]
        assert room - MAG_TOL >= 0.099, "a thick magnet would meet the nozzle"
        assert room <= 0.3
        out["flat magnets below pause" if m is flat_magnets else "butt magnet below pause"] = room
    # closed on every side
    disc = magnet_pockets().slice(MAG_FLOOR + 0.1)
    for z in (0.3, 0.5, 0.7, MAG_PAUSE + LAYER / 2):
        assert (disc - body.slice(z)).area() < 1e-6, "flat magnet pocket is not closed"
    top = butt_pocket().project()
    assert (top - body.slice(Z_PAUSE + LAYER / 2)).area() < 1e-6, "butt pocket is not roofed"
    assert (top - body.slice(BUTT_FLOOR - LAYER / 2)).area() < 1e-6, "butt pocket has no floor"
    wide = body.slice(MAG_FLOOR + LAYER / 2) ^ CrossSection.square((4, 40), True).translate((MAG_X[0], 0))
    out["flat magnet side wall"] = wide.bounds()[3] - (MAG_D + MAG_CLR) / 2
    assert out["flat magnet side wall"] >= 1.2
    shell = body.slice(BUTT_FLOOR + LAYER / 2) ^ CrossSection.square((3, 0.1), True).translate((L, 0))
    out["butt wall at pocket floor"] = shell.bounds()[2] - (L - BUTT_WALL)
    assert out["butt wall at pocket floor"] >= 0.84, "less than two 0.42 mm lines behind the butt magnet"
    r = (MAG_D + MAG_CLR) / 2
    out["magnets apart"] = MAG_X[1] - MAG_X[0]
    out["needle to magnet"] = MAG_X[0] - r - X_END
    out["flat to butt pocket"] = L - BUTT_WALL - MAG_T - MAG_CLR - MAG_X[1] - r
    assert out["needle to magnet"] > 5 and out["flat to butt pocket"] > 3 and out["magnets apart"] > 2 * r + 3
    out["butt magnet off centre"] = MID_Z - (BUTT_FLOOR + MAG_D / 2)
    out["pull each flat g"], out["pull butt g"] = pull(MAG_FLOOR), pull(BUTT_WALL + MAG_CLR / 2)
    out["solid body g"] = body.volume() / 1000 * 1.27          # PETG
    assert min(2 * out["pull each flat g"], out["pull butt g"]) > 5 * out["solid body g"], "too weak"
    return out


def carving_checks(c):
    out = {}
    g = c.outline()
    x0, y0, x1, y1 = g.bounds()
    flat = AF / 2 / math.sqrt(3) - ROUND * math.tan(math.radians(30))
    out["carving to flat's edge"] = flat - max(-y0, y1)
    assert out["carving to flat's edge"] >= 0.25, "carving runs into the rounded edge"
    assert x0 > ROUND + 0.5 and x1 < L - ROUND - 0.5
    out["largest thin land mm2"] = max([p.area() for p in thin_lands(g).decompose()] + [0])
    assert out["largest thin land mm2"] < 0.05, "a land is under 0.4 mm"
    out["tightest bend in a band"] = float(min(c.bends))
    assert out["tightest bend in a band"] >= 1.5, "a band has a kink"
    out["shortest cut's area mm2"] = min(p.area() for p in g.decompose())
    out["share of face cut"] = g.area() / ((CV_X[1] - CV_X[0]) * 2 * CV_Y)
    out["cover over needle"] = TOP_Z - CV_DEPTH - Z_PAUSE
    assert out["cover over needle"] > 2
    return out


def preview(body, part, carved):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    from matplotlib.collections import PolyCollection
    BODY, STEEL, EDGE = "#6f9f86", "#b9bec4", "#24402f"

    def add(ax, cs, fc, ec=EDGE, lw=0.8, **kw):
        v, c = [], []
        for p in cs.to_polygons():
            v += p.tolist() + [p[0].tolist()]
            c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
        if v:
            ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, **kw))

    def note(ax, s, xy, at, **kw):
        ax.annotate(s, xy, at, fontsize=9, ha="center", va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.7, color="#333"), **kw)

    def shade(ax, items, yaw, pitch):
        """Shaded orthographic view: face the camera, sort by depth, paint."""
        cy, sy, cp, sp = (f(math.radians(v)) for v in (yaw, pitch) for f in (math.cos, math.sin))
        rot = np.array([[cy, -sy, 0], [sp * sy, sp * cy, cp], [-cp * sy, -cp * cy, sp]])
        light = np.array([-0.35, 0.65, 0.68])
        tri, col = [], []
        for m, rgb in items:
            tm = R.to_trimesh(m)
            nrm = tm.face_normals @ rot.T
            front = nrm[:, 2] > 0
            lum = np.clip(nrm[front] @ light, 0, 1) * 0.6 + 0.4
            tri.append((tm.vertices @ rot.T)[tm.faces[front]]); col.append(lum[:, None] * np.array(rgb))
        tri, col = np.concatenate(tri), np.concatenate(col)
        order = np.argsort(tri[:, :, 2].mean(axis=1))
        ax.add_collection(PolyCollection(tri[order][:, :, :2], facecolors=col[order],
                                         edgecolors=col[order], linewidths=0.4))
        ax.autoscale_view()

    n, mag = needle(), flat_magnets() + butt_magnet()
    MAGNET = "#5b6470"
    fig = plt.figure(figsize=(11, 14.3), facecolor="white")
    gs = fig.add_gridspec(5, 6, height_ratios=[1.5, 1.45, 1.1, 0.9, 1.5], hspace=0.2, wspace=0.05)

    lower = part.trim_by_plane((0, 0, -1), -Z_PAUSE)
    ax = fig.add_subplot(gs[0, :3])
    shade(ax, [(lower.refine_to_length(0.8), (0.52, 0.76, 0.63)),
               (n.refine_to_length(0.8), (0.80, 0.82, 0.85))], 32, 38)
    ax.set_title("Second pause: needle in the pocket and cradle", fontsize=11)
    ax = fig.add_subplot(gs[0, 3:])
    # cut up small so sorting by depth holds
    shade(ax, [(body.refine_to_length(1.5), (0.52, 0.76, 0.63)),
               (n.trim_by_plane((-1, 0, 0), -CUP_D).refine_to_length(1.0), (0.80, 0.82, 0.85))],
          32, 28)
    ax.set_title(f"Finished, cradle snapped off ({NEEDLE_MAX:.0f} mm needle drawn)", fontsize=11)

    face = fig.add_subplot(gs[1, :])
    add(face, body.project(), BODY)
    add(face, CrossSection.square((L, AF / math.sqrt(3))).translate((0, -AF / 2 / math.sqrt(3)))
        ^ body.slice(TOP_Z - CV_DEPTH - 0.05), "#8cbda3", "none")
    add(face, carved.outline(), "#4d7a64", "none")
    add(face, carved.outline(CV_BEVEL), "#2c4d3c", "none")
    face.set_xlim(-1, L + 1); face.set_ylim(-9.2, 9.2)
    face.set_title("Top face: gouge-cut carving, opposite the flat magnets", fontsize=11)

    top = fig.add_subplot(gs[2, :])
    add(top, cradle().project(), "#cfe0d6")
    add(top, body.project() - body.slice(Z_PAUSE - 0.01), "#ffffff", "none")
    add(top, cradle().slice(POST_TOP - 0.01), BODY)
    add(top, body.slice(Z_PAUSE - 0.01), BODY)
    add(top, n.project(), STEEL, "#444")
    note(top, "glue cup", (1.0, -2.4), (-5, -10))
    note(top, "one-layer tab: snaps here", (0, 0.5), (-6, 10))
    note(top, "cradle", (CRADLE_X, -2), (CRADLE_X - 11, -10))
    note(top, f"shoulder: slot goes from {SLOT_W:.2f} to {EYE_SLOT_W:.2f} wide",
         (X_SHOULDER, -0.95), (X_SHOULDER + 11, -10))
    for x in MAG_X:
        top.add_patch(plt.Circle((x, 0), MAG_D / 2, fc="none", ec="#24402f", lw=1, ls="--"))
        top.text(x, 0, "magnet\nbelow", fontsize=6, ha="center", va="center")
    add(top, butt_magnet().project(), MAGNET, "#222")
    note(top, "third magnet, on edge", (L - 2, -2), (L - 3, -10))
    note(top, "eye, lying flat", (24, 0), (24, 10))
    note(top, f"{BURIED:.0f} mm in the body", (BURIED, 0.3), (46, 10))
    top.set_title(f"Second pause, seen from above: {Z_PAUSE} mm printed, needle laid in", fontsize=11)

    mid = fig.add_subplot(gs[3, :])
    cut = lambda m: m.rotate((-90, 0, 0)).slice(0)      # plane y = 0, as (x, z)
    add(mid, cut(part), BODY)
    add(mid, cut(n), STEEL, "#444")
    add(mid, cut(mag), MAGNET, "#222")
    for i, z in enumerate((MAG_PAUSE, Z_PAUSE)):
        mid.plot([-STICKOUT - 1, L + 1], [z] * 2, "--", color="#b03020", lw=1.1)
        mid.text(L + 1.5, z - 0.6 + 1.2 * i, f"pause {i + 1}: {z}", color="#b03020", fontsize=9, va="center")
    mid.plot([-STICKOUT - 1, L + 1], [-0.06] * 2, color="#333", lw=1.5)
    mid.text(-STICKOUT, 0.4, "bed", fontsize=9)
    mid.set_title("Cut lengthwise down the middle, as it lies on the bed", fontsize=11)
    for ax in (top, mid):
        ax.set_xlim(-STICKOUT - 2, L + 14)
    top.set_ylim(-11, 11); mid.set_ylim(-1, AF + 1)

    for i, (x, name) in enumerate(((8.0, "Through the round shank"), (24.0, "Through the flat eye"),
                                 (MAG_X[0], "Through a flat magnet"))):
        ax = fig.add_subplot(gs[4, 2 * i:2 * i + 2])
        s = lambda m: m.translate((-x, 0, 0)).rotate((0, -90, 0)).slice(0).rotate(-90) \
            .mirror((1, 0))
        add(ax, s(body), BODY)
        add(ax, s(n), STEEL, "#444")
        add(ax, s(mag), MAGNET, "#222")
        ax.plot([-10, 10], [MAG_PAUSE if x == MAG_X[0] else Z_PAUSE] * 2, "--", color="#b03020", lw=1.1)
        ax.plot([-10, 10], [-0.03] * 2, color="#333", lw=1.5)
        ax.set_xlim(-11, 11); ax.set_ylim(-0.6, AF + 0.4)
        ax.set_title(name, fontsize=11)
    for ax in fig.axes:
        ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(R.PREVIEW_DIR, "bodkin_body.png"), dpi=110, bbox_inches="tight")
    plt.close(fig)


def main():
    carved = carving()
    body = blank() - pocket() - cup() - magnet_pockets() - carving_cut(carved)
    part = body + cradle()
    out = checks(body) | cradle_checks(body, part) | magnet_checks(body, part) | carving_checks(carved)
    tm = R.to_trimesh(part)
    assert tm.is_watertight and tm.is_winding_consistent and tm.volume > 0, "not watertight"
    assert len(part.decompose()) == 1 and part.genus() == -3     # three closed voids
    path = os.path.join(R.HERE, "bodkin_body.stl")
    tm.export(path)
    import trimesh
    assert trimesh.load(path).is_watertight, "STL not watertight after export"
    size = tm.bounds[1] - tm.bounds[0]
    print(f"bodkin_body  {size[0]:.1f} x {size[1]:.2f} x {size[2]:.1f} mm  "
          f"{tm.volume / 1000:.2f} cm3  watertight")
    for what, z in (("flat magnets", MAG_PAUSE), ("needle and butt magnet", Z_PAUSE)):
        k = round(z / LAYER)
        print(f"{what} pause at z = {z} mm: after layer {k}, before layer {k + 1} "
              f"(its top is z = {z + LAYER:.1f})")
    for k, v in out.items():
        print(f"  {k:22s} {v:.3f}")
    preview(body, part, carved)


if __name__ == "__main__":
    main()
