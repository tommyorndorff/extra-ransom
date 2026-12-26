#!/usr/bin/env python3
"""STLs for the walnut jewelry stand's three printed parts: the bow and two ring spires.

Usage: python3 public/static/woodworking-3d/generate_jewelry_stand_stls.py [compact]
Writes jewelry_bow.stl, jewelry_spire_tall.stl, jewelry_spire_short.stl here and
previews/jewelry_stand_parts.png. With `compact` it writes only the half-width
version's shorter bow, jewelry_bow_compact.stl (the spires are the same parts).

Every dimension comes from tools/woodworking/jewelry_stand_drawings.py, which this
script imports (so it needs the repo layout). Change a constant there, then re-run
both. Needs only numpy and matplotlib; the meshes are built directly and checked
watertight here (every edge shared by exactly two triangles, facing opposite ways).
"""
import math
import os
import struct
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import jewelry_stand_drawings as J  # noqa: E402


class Mesh:
    def __init__(self):
        self.v, self.f = [], []

    def vert(self, x, y, z):
        self.v.append((x, y, z))
        return len(self.v) - 1

    def tri(self, a, b, c):
        self.f.append((a, b, c))

    def quad(self, a, b, c, d):
        self.tri(a, b, c)
        self.tri(a, c, d)

    def check(self, name):
        edges = Counter()
        for a, b, c in self.f:
            for e in ((a, b), (b, c), (c, a)):
                edges[e] += 1
        for (a, b), n in edges.items():
            assert n == 1 and edges.get((b, a)) == 1, f"{name}: not watertight at edge {a}-{b}"
        vol = 0.0
        for a, b, c in self.f:
            (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = self.v[a], self.v[b], self.v[c]
            vol += (x1 * (y2 * z3 - y3 * z2) - y1 * (x2 * z3 - x3 * z2) + z1 * (x2 * y3 - x3 * y2)) / 6
        assert vol > 0, f"{name}: faces point inward"
        return vol

    def save(self, path):
        with open(path, "wb") as fh:
            fh.write(b"jewelry stand part".ljust(80, b" "))
            fh.write(struct.pack("<I", len(self.f)))
            for a, b, c in self.f:
                p, q, r = self.v[a], self.v[b], self.v[c]
                u = [q[i] - p[i] for i in range(3)]
                w = [r[i] - p[i] for i in range(3)]
                n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
                m = math.sqrt(sum(t * t for t in n)) or 1.0
                fh.write(struct.pack("<12fH", *(t / m for t in n), *p, *q, *r, 0))


def bow():
    """The bow, lying flat: its outline in x-y, BOW_T thick in z. The outline is a top
    edge and a bottom edge over the same x stations, so it is meshed in strips."""
    n = 280
    xs = sorted(set([-J.BOW_HALF + 2 * J.BOW_HALF * i / n for i in range(n + 1)]
                    + [-J.BOW_BLOCK_HALF, J.BOW_BLOCK_HALF]))
    eps = 1e-4
    cols = []                                    # (x, y_bottom, y_top); the block's sides are a step
    for x in xs:
        if abs(abs(x) - J.BOW_BLOCK_HALF) < 1e-9:
            out = x + math.copysign(eps, x)
            a = (x, -J.BOW_BLOCK_DOWN, J.bow_top(x))
            b = (x, J.bow_center(out) - J.bow_half_depth(out), J.bow_top(x))
            cols += [b, a] if x < 0 else [a, b]
        else:
            cols.append((x, J.bow_bottom(x), J.bow_top(x)))
    m = Mesh()
    ids = []
    for x, yb, yt in cols:
        if yt - yb < 1e-6:                       # the pointed ends: one vertex per face
            lo = m.vert(x, yb, 0.0)
            hi = m.vert(x, yb, J.BOW_T)
            ids.append((lo, lo, hi, hi))
        else:
            ids.append((m.vert(x, yb, 0.0), m.vert(x, yt, 0.0), m.vert(x, yb, J.BOW_T), m.vert(x, yt, J.BOW_T)))

    def tri(a, b, c):
        if len({a, b, c}) == 3:
            m.tri(a, b, c)

    for (b0, t0, B0, T0), (b1, t1, B1, T1) in zip(ids, ids[1:]):
        tri(b0, t0, t1); tri(b0, t1, b1)          # z = 0 face (normal -z)
        tri(B0, B1, T1); tri(B0, T1, T0)          # z = T face (normal +z)
        tri(t0, T0, T1); tri(t0, T1, t1)          # top edge
        tri(b0, b1, B1); tri(b0, B1, B0)          # bottom edge
    return m


def spire(h, r0, r1):
    """A twisted octagonal taper with a blind dowel socket in its foot. Every ring has
    16 points (8 corners, 8 flat mid-points) so the octagon, the round socket and the
    caps share one vertex count."""
    N = 16
    m = Mesh()

    def ring(z, r_corner, twist, round_=False):
        out = []
        for j in range(N):
            a = math.radians(j * 22.5 + twist)
            r = r_corner if (round_ or j % 2 == 0) else r_corner * math.cos(math.radians(22.5))
            out.append(m.vert(r * math.cos(a), r * math.sin(a), z))
        return out

    layers = 60
    outer = [ring(h * i / layers, J.spire_r(h * i / layers, h, r0, r1), J.SPIRE_TWIST * i / layers)
             for i in range(layers + 1)]
    outer.append(ring(h + 0.8, r1 * 0.55, J.SPIRE_TWIST))          # a small chamfer at the tip
    for a, b in zip(outer, outer[1:]):
        for j in range(N):
            k = (j + 1) % N
            m.quad(a[j], a[k], b[k], b[j])
    top = m.vert(0, 0, h + 0.8)
    for j in range(N):
        m.tri(top, outer[-1][j], outer[-1][(j + 1) % N])
    rs = J.SPIRE_SOCKET_D / 2
    s0, s1 = ring(0.0, rs, 0.0, True), ring(J.SPIRE_SOCKET_L, rs, 0.0, True)
    for j in range(N):
        k = (j + 1) % N
        m.quad(outer[0][j], s0[j], s0[k], outer[0][k])              # the foot, an annulus (normal -z)
        m.quad(s0[j], s1[j], s1[k], s0[k])                          # socket wall (normal inward)
    cap = m.vert(0, 0, J.SPIRE_SOCKET_L)
    for j in range(N):
        m.tri(cap, s1[(j + 1) % N], s1[j])                          # socket roof (normal -z)
    return m


def preview(parts, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(11, 4.2))
    for i, (name, mesh, view) in enumerate(parts):
        ax = fig.add_subplot(1, len(parts), i + 1, projection="3d")
        tris = [[mesh.v[a], mesh.v[b], mesh.v[c]] for a, b, c in mesh.f]
        ax.add_collection3d(Poly3DCollection(tris, facecolor="#3a3a40", edgecolor="#1c1c20", linewidths=0.15))
        xs, ys, zs = zip(*mesh.v)
        ax.set_box_aspect((max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)))
        ax.set_xlim(min(xs), max(xs)); ax.set_ylim(min(ys), max(ys)); ax.set_zlim(min(zs), max(zs))
        ax.view_init(*view)
        ax.set_axis_off()
        ax.set_title(name, fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=130, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    PLA = 1.24                                   # g per cubic cm (est.)
    made = [("jewelry_bow_compact.stl" if J.COMPACT else "jewelry_bow.stl", bow(), (62, -90))]
    for name, x, h, r0, r1 in ([] if J.COMPACT else J.SPIRES):
        made.append((f"jewelry_spire_{name}.stl", spire(h, r0, r1), (14, -60)))
    for fname, mesh, _ in made:
        vol = mesh.check(fname)
        mesh.save(os.path.join(HERE, fname))
        xs, ys, zs = zip(*mesh.v)
        print(f"{fname:26s} {max(xs) - min(xs):6.1f} x {max(ys) - min(ys):5.1f} x {max(zs) - min(zs):5.1f} mm, "
              f"{len(mesh.f):5d} triangles, {vol / 1000:5.1f} cm3, about {vol / 1000 * PLA:4.1f} g solid (est.)")
    os.makedirs(os.path.join(HERE, "previews"), exist_ok=True)
    if not J.COMPACT:
        preview([(f.replace(".stl", ""), m, v) for f, m, v in made], os.path.join(HERE, "previews", "jewelry_stand_parts.png"))
