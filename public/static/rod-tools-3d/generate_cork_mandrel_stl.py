#!/usr/bin/env python3
"""
Tapered lathe mandrel for sanding a cork grip whose bore is already reamed.

Generates cork_mandrel.stl (one piece, lying on its flat as it prints) and
previews/cork_mandrel.png. The grip slides on from the small end until it
wedges; a 3-jaw chuck holds the hex and a live centre sits in the divot.

The flat along the underside is the print bed face. It leaves the cork most of
the circumference to sit on, and the chuck needn't touch it: one jaw goes on
the hex face opposite, which puts the other two clear of it.

Usage:
  pip install manifold3d numpy matplotlib
  python3 generate_cork_mandrel_stl.py [output_dir]   # default: beside this script

All dimensions in mm. Edit the PARAMETERS block and re-run.
"""
import math
import struct
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold

# ----------------------------- PARAMETERS ---------------------------------
GRIP_L = 177.8      # cork grip, 7"
BUTT_D = 12.0       # bore at the grip's butt end
TIP_D = 8.0         # bore at the grip's tip end
EXTRA = 20.0        # taper carried on past the butt, for a bore reamed larger
NOSE_L = 10.0       # straight nose beyond the tip, so the paper clears the centre
HEX_L = 20.0        # hex for the chuck
HEX_AF = 10.0       # hex across flats
DIVOT_D = 4.0       # mouth of the live-centre divot
DIVOT_ANGLE = 60.0  # included angle, a standard centre
FLAT = 0.8          # flat's distance from the axis, as a fraction of the radius
# checks only
BED = 220.0         # square print bed
E = 2000.0          # printed PETG, N/mm2 (est.)
PUSH = 5.0          # sanding push at mid-grip, N (est.)
NA = 360            # angular resolution
# --------------------------------------------------------------------------

SLOPE = (BUTT_D - TIP_D) / GRIP_L           # on diameter
BIG_D = BUTT_D + SLOPE * EXTRA
X0 = HEX_L                                  # shoulder, against the jaws
X_BUTT = X0 + EXTRA
X_TIP = X_BUTT + GRIP_L
LENGTH = X_TIP + NOSE_L
DIVOT_DEEP = DIVOT_D / 2 / math.tan(math.radians(DIVOT_ANGLE / 2))
TILT = math.atan(FLAT * SLOPE / 2)          # the flat follows the taper


def flat_at(x):
    """Distance from the axis to the flat."""
    return FLAT * (BUTT_D - SLOPE * (x - X_BUTT)) / 2


def build():
    """Axis along +x, hex at the origin, flat underneath (-z)."""
    hexa = [(HEX_AF / math.sqrt(3) * math.cos(math.radians(60 * k)),
             HEX_AF / math.sqrt(3) * math.sin(math.radians(60 * k))) for k in range(6)]
    m = Manifold.extrude(CrossSection([hexa]), HEX_L + 1)
    m += Manifold.revolve(CrossSection([[
        (0, X0), (BIG_D / 2, X0), (TIP_D / 2, X_TIP), (TIP_D / 2, LENGTH), (0, LENGTH)]]), NA)
    m -= Manifold.revolve(CrossSection([[
        (0, LENGTH - DIVOT_DEEP), (DIVOT_D / 2, LENGTH), (DIVOT_D / 2, LENGTH + 1),
        (0, LENGTH + 1)]]), NA)
    # z -> x, hex flat (+y / -y) -> +z / -z
    m = m.rotate([90, 0, 0]).rotate([0, 0, 90])
    a, b = -5.0, LENGTH + 5
    under = CrossSection([[(a, -40), (b, -40), (b, -flat_at(b)), (a, -flat_at(a))]])
    return m - Manifold.extrude(under, 80).rotate([90, 0, 0]).translate([0, 40, 0])


def to_bed(m):
    m = m.translate([0, 0, flat_at(0)]).rotate([0, math.degrees(TILT), 0])
    lo = m.bounding_box()
    return m.translate([-lo[0], 0, -lo[2]])


def sag():
    """Mid-grip deflection: fixed in the chuck, pinned at the centre, cork ignored."""
    x = np.linspace(X0, LENGTH, 4001)
    dx = x[1] - x[0]
    d = np.where(x < X_TIP, BUTT_D - SLOPE * (x - X_BUTT), TIP_D)
    ei = E * math.pi * d ** 4 / 64 * 0.8    # 0.8 for the missing flat (est.)
    load = X_BUTT + GRIP_L / 2
    mp, mr = np.clip(load - x, 0, None), LENGTH - x      # unit load, unit reaction
    f = lambda a, b: float((a * b / ei).sum() * dx)
    return PUSH * (f(mp, mp) - f(mp, mr) ** 2 / f(mr, mr))


def self_check(m, bed):
    """Stop with an error, before the STL is written, if the design fails."""
    def need(ok, msg):
        if not ok:
            raise SystemExit(f"CHECK FAILED: {msg}")

    need(m.volume() > 0 and len(m.decompose()) == 1, "not one solid")

    def top(x):
        """Height of the solid above the axis at station x, opposite the flat."""
        ray = Manifold.cube([0.02, 0.02, 30], True).translate([x, 0, 15])
        return (m ^ ray).bounding_box()[5]

    need(abs(2 * top(X_BUTT) - BUTT_D) < 0.02, "wrong diameter at the grip's butt")
    need(abs(2 * top(X_TIP) - TIP_D) < 0.02, "wrong diameter at the grip's tip")
    need(abs(2 * top(LENGTH - 0.1) - TIP_D) < 0.02, "a grip can't pass the nose")
    arc = 360 - 2 * math.degrees(math.acos(FLAT))
    need(arc > 240, "flat leaves the cork too little to sit on")
    need(flat_at(LENGTH) - DIVOT_D / 2 >= 1.0, "divot breaks out near the flat")
    # the three jaws: one opposite the flat, two at 120 deg, all on whole hex faces
    for x in (1.0, HEX_L - 1):
        need(abs(top(x) - HEX_AF / 2) < 0.02, "top hex face is off")
        need(flat_at(x) > HEX_AF / 4 + 1, "the flat cuts away where the lower jaws bear")
    need(HEX_AF / math.sqrt(3) < BIG_D / 2, "no shoulder to sit against the jaws")
    b = bed.bounding_box()
    need((b[3] + b[4] - b[1]) / math.sqrt(2) < BED - 5, "too long for the bed's diagonal")
    foot = bed.slice(0.05).bounds()
    need(foot[2] - foot[0] > LENGTH - HEX_L - 1, "flat doesn't lie on the bed")
    print(f"  length {LENGTH:.1f} ({LENGTH / 25.4:.2f} in), {BIG_D:.2f} at the shoulder, "
          f"taper {SLOPE:.4f} per mm on diameter ({math.degrees(math.atan(SLOPE / 2)):.2f} deg a side)")
    print(f"  cork sits on {arc:.0f} deg of the circle; divot {DIVOT_D:.1f} x {DIVOT_DEEP:.1f} deep, "
          f"wall {flat_at(LENGTH) - DIVOT_D / 2:.2f} at the flat")
    print(f"  bed footprint {b[3] - b[0]:.1f} x {b[4] - b[1]:.1f} x {b[5]:.1f} high; "
          f"{m.volume() / 1000:.1f} cm3")
    print(f"  bends about {sag():.2f} at mid-grip under {PUSH:.0f} N (est.)")


def save_stl(m, path):
    mesh = m.to_mesh()
    V = np.array(mesh.vert_properties)[:, :3]
    F = np.array(mesh.tri_verts)
    with open(path, "wb") as f:
        f.write(path.name.encode().ljust(80, b"\0"))
        f.write(struct.pack("<I", len(F)))
        for a, b, c in F:
            p, q, r = V[a], V[b], V[c]
            n = np.cross(q - p, r - p)
            n = n / (np.linalg.norm(n) or 1)
            f.write(struct.pack("<12fH", *n, *p, *q, *r, 0))
    print(f"wrote {path}  ({len(F)} triangles)")


def preview(m, path):
    """Side view in the lathe with the grip on, and the two ends."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    green, tan, grey, ink = "#719e87", "#d1ad73", "#d5d5d5", "#24402f"
    fig = plt.figure(figsize=(12, 6.4), facecolor="white")
    ax = fig.add_axes([0.01, 0.42, 0.98, 0.56])
    for s in (1, -1):
        ax.fill([-14, X0, X0, -14], [s * HEX_AF / 2, s * HEX_AF / 2, s * 24, s * 24],
                fc=grey, ec="#777")
        ax.fill([X_BUTT, X_TIP, X_TIP, X_BUTT],
                [s * BUTT_D / 2, s * TIP_D / 2, s * 14, s * 14], fc=tan, ec="#7a5a26")
    c = LENGTH - DIVOT_DEEP
    ax.fill([c, c + 20, c + 36, c + 36, c + 20], [0, 11.5, 11.5, -11.5, -11.5], fc=grey, ec="#777")
    ax.fill([0, X0, X0, X_TIP, LENGTH, LENGTH, c, LENGTH, LENGTH, X0, X0, 0],
            [HEX_AF / 2, HEX_AF / 2, BIG_D / 2, TIP_D / 2, TIP_D / 2, DIVOT_D / 2, 0, -DIVOT_D / 2,
             -flat_at(LENGTH), -flat_at(X0), -HEX_AF / 2, -HEX_AF / 2], fc=green, ec=ink, lw=1)
    t = dict(ha="center", va="center", fontsize=10)
    ax.text(3, 15, "chuck jaws", **t)
    ax.text((X_BUTT + X_TIP) / 2, 10, 'cork grip, 7″ (cut away)', **t)
    ax.text((X_BUTT + X_TIP) / 2, 0, "mandrel", **t)
    ax.text(c + 27, 0, "live\ncentre", **t)
    for x, d, word in ((X_BUTT, BUTT_D, "butt"), (X_TIP, TIP_D, "tip")):
        ax.plot([x, x], [-15, -21], color="#555", lw=0.8)
        ax.text(x, -24, f"{d:g} mm at the {word}", **t)
    ax.text(3, 28, f"hex {HEX_AF:g} mm", **t)
    ax.set_xlim(-18, c + 42)
    ax.set_ylim(-28, 31)

    def end(box, xcut, title, jaws):
        a = fig.add_axes(box)
        for p in m.rotate([0, -90, 0]).slice(xcut).to_polygons():
            # rotate maps x -> z and z -> -x
            a.fill(p[:, 1], -p[:, 0], fc=green, ec=ink, lw=1)
        if jaws:
            for k in range(3):
                th = math.radians(90 + 120 * k)
                u, v = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)])
                q = [u * r + v * w for r, w in
                     ((HEX_AF / 2, -1.6), (HEX_AF / 2, 1.6), (10, 3), (10, -3))]
                a.fill(*zip(*q), fc=grey, ec="#777")
            a.text(0, -7.2, "flat", **t)
        else:
            a.add_patch(Circle((0, 0), DIVOT_D / 2, fc="white", ec=ink))
            a.text(0, -5.2, "flat", **t)
        a.set_title(title, fontsize=11)
        a.set_xlim(-11, 11)
        a.set_ylim(-8, 11)
        a.set_aspect("equal")
        a.axis("off")
    end([0.12, 0.0, 0.34, 0.37], HEX_L / 2, "Hex: one jaw opposite the flat", True)
    end([0.54, 0.0, 0.34, 0.37], LENGTH - DIVOT_DEEP - 1, "Small end: divot for the centre", False)
    ax.set_aspect("equal")
    ax.axis("off")
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=110)
    print(f"wrote {path}")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out.mkdir(parents=True, exist_ok=True)
    m = build()
    bed = to_bed(m)
    self_check(m, bed)
    save_stl(bed, out / "cork_mandrel.stl")
    preview(m, out / "previews" / "cork_mandrel.png")


if __name__ == "__main__":
    main()
