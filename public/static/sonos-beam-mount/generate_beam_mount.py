#!/usr/bin/env python3
"""
Parametric generator for the Sonos Beam (Gen 2) under-TV hanger: two flat brackets (left and
right), the STLs in print orientation, preview PNGs, a dimensioned elevation SVG (mm) and a 1:1
print template PDF (one letter sheet per strap; needs rsvg-convert).

Each bracket is a flat 5 mm strap that hangs from one of the TV's two bottom VESA screws (300 mm
apart, through a fixed hole), runs straight down, slants inward and ends in a foot flat against the
Beam's back. A #10-32 screw goes through the foot, from the wall side, into one of the Beam's two
threaded inserts in the centre of its back (6 5/8 in apart), 8 in below the VESA hole.

Bought parts / things to MEASURE (all marked "measure" below were not found in a spec sheet):
  * LG B6E 55 in (OLED55B6): VESA 300 x 200, M6.  Bottom row = the two 300 mm-apart holes.
  * Sonos Beam Gen 2: 651 x 100 x 68 mm; two threaded inserts in the back, centred, 6 5/8 in apart.
Hardware: 2x #10-32 x 1/2 in pan-head screws (Beam side), 2x M6 screws long enough for the
original length + 5 mm (TV side; reuse the wall-mount screws if they are long enough).

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_beam_mount.py
"""
import os
import shutil
import subprocess
import tempfile
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)
SEG = 96

# -- TV (LG B6E 55 in) ------------------------------------------------------------------------
VESA_W = 300.0          # bottom VESA holes, centre to centre (stated: 300 x 200)
VESA_ABOVE_EDGE = 152.4  # bottom VESA row to the TV's bottom edge (stated: 6 in, measured)
M6_CLEAR = 6.6          # M6 clearance

# -- Beam (Gen 2) -----------------------------------------------------------------------------
BEAM_W, BEAM_D, BEAM_H = 651.0, 100.0, 68.0   # stated
BEAM_HOLE_DX = 6.625 * 25.4  # back inserts, centre to centre (stated: 6 5/8 in)
BEAM_HOLE_UP = BEAM_H / 2   # inserts are in the BACK, centred: height above the Beam's bottom (est.: mid-height)
SCREW_CLEAR = 6.0       # Beam-side hole (stated: 6 mm; loose on a #10-32, 4.8, so there is room to line up the insert)
SCREW_HEAD_D = 9.5      # #10 pan head (0.373 in); it sits in the channel between the ribs
SCREW_DROP = 8 * 25.4   # VESA hole down to the Beam-side screw (stated: 8 in)

# -- bracket ----------------------------------------------------------------------------------
T = 5.0                 # strap thickness; a #10-32 x 1/2 in screw engages 12.7 - 5 = 7.7 mm
W = 28.0                # strap width
SLANT_START = 60.0      # strap stays vertical this far below the VESA hole (clears the wall-mount rail)
RIB_START = 50.8        # ribs start this far below the VESA hole (2 in): flat above, where the strap is clamped
RIB_W = 5.0             # two edge ribs on the back (wall-side) face, printed with the strap: a channel section
RIB_H = 12.0            # rib height above the strap (17 deep overall: ~21x the flat strap's stiffness)
RIB_RAMP = 24.0         # the ribs grow from nothing to RIB_H over this length at the top (no stress step)

# -- derived ----------------------------------------------------------------------------------
X_TV = VESA_W / 2
X_BEAM = BEAM_HOLE_DX / 2
Z_BEAM_BOTTOM = SCREW_DROP + BEAM_HOLE_UP   # below the VESA hole
Z_BEAM_TOP = Z_BEAM_BOTTOM - BEAM_H
GAP_BELOW_TV = Z_BEAM_TOP - VESA_ABOVE_EDGE   # TV bottom edge to the Beam's top (negative = overlap)
SLANT_END = Z_BEAM_TOP   # the strap is vertical over the Beam's back, from its top down


def capsule(p, q, r):
    return CrossSection.batch_hull([CrossSection.circle(r, SEG).translate(p),
                                    CrossSection.circle(r, SEG).translate(q)])


def right_bracket():
    """Right bracket, print orientation: x across, y = distance below the VESA hole, z up.

    Front (TV/Beam-side) face on the bed: a flat plate, z 0..T, M6 hole at the top, #10-32 hole in
    the foot, which ends flush with the Beam's bottom.  From RIB_START down, a rim RIB_W wide and
    RIB_H high stands up from the back face along both edges and round the foot's end, so the section
    is a channel; the Beam screw's head sits inside it."""
    r = W / 2
    hole = (CrossSection.circle(M6_CLEAR / 2, SEG).translate((X_TV, 0))
            + CrossSection.circle(SCREW_CLEAR / 2, SEG).translate((X_BEAM, SCREW_DROP)))
    plate = Manifold.extrude(strap_outline(r) - hole, T)
    keep = CrossSection.square((4 * W + 2 * X_TV, Z_BEAM_BOTTOM - RIB_START + W), center=False).translate((-2 * W - X_TV, RIB_START))
    rim = ((strap_outline(r) - strap_outline(r - RIB_W)) ^ keep).simplify(0.01)
    ribs = Manifold.extrude(rim, RIB_H + 1).translate((0, 0, T - 1))   # sunk 1 mm so the union is solid
    # ramp the ribs' top ends: keep the side of the plane  RIB_H*(y-START)/RAMP - (z-T) >= 0
    n = np.array([0.0, RIB_H / RIB_RAMP, -1.0]); L = np.linalg.norm(n)
    ribs = ribs.trim_by_plane(tuple(n / L), (RIB_H * RIB_START / RIB_RAMP - T) / L)
    return plate + ribs


def strap_outline(rad):
    """Strap centreline as a chain of capsules of radius rad: VESA hole, vertical, slant, foot."""
    r = W / 2
    return (capsule((X_TV, 0), (X_TV, SLANT_START), rad)
            + capsule((X_TV, SLANT_START), (X_BEAM, SLANT_END), rad)
            + capsule((X_BEAM, SLANT_END), (X_BEAM, Z_BEAM_BOTTOM - r), rad))


def to_trimesh(man):
    m = man.to_mesh()
    return trimesh.Trimesh(np.asarray(m.vert_properties, float)[:, :3], np.asarray(m.tri_verts, int), process=True)


def render_preview(parts, name, elev=35, azim=-60, size=(5, 7)):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=size)
    ax = fig.add_subplot(projection="3d")
    light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
    los, his = [], []
    for tm, rgb in parts:
        pc = Poly3DCollection(tm.vertices[tm.faces], edgecolor="none")
        lum = np.clip(tm.face_normals @ light, 0, 1) * 0.7 + 0.3
        pc.set_facecolor(np.column_stack([lum * rgb[0], lum * rgb[1], lum * rgb[2], np.ones_like(lum)]))
        ax.add_collection3d(pc); los.append(tm.bounds[0]); his.append(tm.bounds[1])
    lo, hi = np.min(los, axis=0), np.max(his, axis=0)
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(tuple(hi - lo)); ax.set_axis_off(); ax.view_init(elev=elev, azim=azim)
    fig.tight_layout(pad=0)
    fig.savefig(os.path.join(PREVIEW_DIR, f"{name}.png"), dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def elevation_svg(path):
    """Front elevation (as seen from behind the Beam), true scale 1 mm = 1 unit."""
    pad = 40
    xs0, xs1 = -BEAM_W / 2 - pad, BEAM_W / 2 + pad
    top = -(VESA_ABOVE_EDGE + 70)          # a bit of the TV above the VESA row
    bot = Z_BEAM_BOTTOM + 50
    Wd, Ht = xs1 - xs0, bot - top
    right = right_bracket()
    # outline of the strap from a slice through the plate
    sl = right.slice(T / 2)
    def pts(poly):
        return " ".join(f"{x:.2f},{y:.2f}" for x, y in poly)
    def bracket(mirror):
        out = []
        for poly in sl.to_polygons():
            P = [(-x if mirror else x, y) for x, y in poly]
            out.append(f'<polygon class="pr" points="{pts(P)}" fill-rule="evenodd"/>')
        return "\n".join(out)
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{xs0:.0f} {top:.0f} {Wd:.0f} {Ht:.0f}" '
             f'width="{Wd:.0f}" height="{Ht:.0f}" font-family="sans-serif" font-size="9">')
    s.append("<style>.bg{fill:#fff}.tv{fill:#e7e7ea;stroke:#555;stroke-width:1}.beam{fill:#cfd3d8;stroke:#333;stroke-width:1}"
             ".pr{fill:#d9d2c3;stroke:#3a342a;stroke-width:1.2;stroke-linejoin:round}.dim{stroke:#a33;stroke-width:.7;fill:none}"
             ".t{fill:#222}.hole{fill:#fff;stroke:#333;stroke-width:.8}</style>")
    s.append(f'<rect class="bg" x="{xs0:.0f}" y="{top:.0f}" width="{Wd:.0f}" height="{Ht:.0f}"/>')
    s.append(f'<rect class="tv" x="{xs0:.0f}" y="{top:.0f}" width="{Wd:.0f}" height="{-top + VESA_ABOVE_EDGE:.0f}"/>')
    s.append(f'<text class="t" x="{xs0 + 6:.0f}" y="{top + 14:.0f}">LG B6E 55 in, seen from behind (TV bottom edge at y = {VESA_ABOVE_EDGE:.0f})</text>')
    s.append(f'<rect class="beam" x="{-BEAM_W / 2:.1f}" y="{Z_BEAM_BOTTOM - BEAM_H:.1f}" width="{BEAM_W}" height="{BEAM_H}" rx="12"/>')
    s.append(f'<text class="t" x="{-BEAM_W / 2 + 14:.0f}" y="{Z_BEAM_BOTTOM - BEAM_H / 2 + 3:.0f}">Sonos Beam (Gen 2) {BEAM_W:.0f} x {BEAM_H:.0f}</text>')
    s.append(bracket(False)); s.append(bracket(True))
    for sx in (-1, 1):
        s.append(f'<circle class="hole" cx="{sx * X_TV:.1f}" cy="0" r="{M6_CLEAR / 2}"/>')
    s.append(f'<line class="dim" x1="{-X_TV}" y1="-30" x2="{X_TV}" y2="-30"/><text class="t" x="0" y="-34" text-anchor="middle">VESA {VESA_W:.0f}</text>')
    yb = Z_BEAM_BOTTOM + 25
    s.append(f'<line class="dim" x1="{-X_BEAM:.1f}" y1="{yb:.0f}" x2="{X_BEAM:.1f}" y2="{yb:.0f}"/><text class="t" x="0" y="{yb + 12:.0f}" text-anchor="middle">Beam back inserts {BEAM_HOLE_DX:.1f} (6 5/8 in), centred in its height</text>')
    s.append(f'<line class="dim" x1="{X_TV + 45:.0f}" y1="0" x2="{X_TV + 45:.0f}" y2="{SCREW_DROP:.1f}"/><text class="t" x="{X_TV + 50:.0f}" y="{SCREW_DROP / 2:.0f}">VESA hole to Beam screw {SCREW_DROP:.1f} (8 in)</text>')
    s.append(f'<line class="dim" x1="{-X_TV - 45:.0f}" y1="{VESA_ABOVE_EDGE:.1f}" x2="{-X_TV - 45:.0f}" y2="{Z_BEAM_TOP:.1f}"/><text class="t" x="{-X_TV - 50:.0f}" y="{(VESA_ABOVE_EDGE + Z_BEAM_TOP) / 2 + 3:.0f}" text-anchor="end">gap {GAP_BELOW_TV:.1f}</text>')
    s.append("</svg>")
    open(path, "w").write("\n".join(s))


def template_svg(mirror):
    """One landscape letter sheet, 1 mm = 1 unit, with the strap at true size, lying along the page.

    The strap's length (y, down from the VESA hole) runs left to right; the page is a rotation of the
    print coordinates, not a reflection, so the right strap reads as it lies on the bed."""
    PW, PH = 279.4, 215.9
    r = W / 2
    br = right_bracket()
    sl = br.slice(T / 2)
    rim = br.slice(T + 0.5)          # the ribs, just above the strap's back face
    xs = [p[0] for poly in sl.to_polygons() for p in poly]
    x_min, x_max = min(xs), max(xs)
    if mirror:
        x_min, x_max = -x_max, -x_min
    ox, oy = (PW - (Z_BEAM_BOTTOM + r)) / 2 + r, 38.0     # page position of y = 0 and of x = x_max

    def P(x, y):
        x = -x if mirror else x
        return ox + y, oy + (x_max - x)
    def pts(poly):
        return " ".join("%.2f,%.2f" % P(x, y) for x, y in poly)
    xt, xb = X_TV, X_BEAM            # P() applies the mirror
    lo, hi = oy, oy + (x_max - x_min)
    side = "left" if mirror else "right"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="11in" height="8.5in" viewBox="0 0 {PW} {PH}" '
         f'font-family="sans-serif" font-size="3.4">',
         "<style>.o{fill:#f3efe6;stroke:#000;stroke-width:.35}.c{stroke:#000;stroke-width:.2}"
         ".d{stroke:#a33;stroke-width:.25;fill:none}.st{stroke:#246;stroke-width:.3;stroke-dasharray:2 1.2}"
         ".rb{fill:#c9d6e3;stroke:#246;stroke-width:.25}"
         ".ref{stroke:#777;stroke-width:.25;stroke-dasharray:.8 .8}.t{fill:#222}.s{fill:#555;font-size:2.8}</style>",
         f'<rect width="{PW}" height="{PH}" fill="#fff"/>',
         f'<text class="t" x="12.7" y="14" font-size="5">Sonos Beam hanger, {side} strap, 1:1</text>',
         f'<text class="s" x="12.7" y="20">Print at 100% / "Actual size" on US letter, landscape. Check both scale bars with a ruler '
         f'before trusting the sheet. Seen from the rib (wall) side. {"Mirror of the right strap." if mirror else "The left strap is its mirror."}</text>']
    def path(cs, cls):
        return (f'<path class="{cls}" fill-rule="evenodd" d="' + " ".join(
            "M" + " L".join("%.2f,%.2f" % P(x, y) for x, y in poly) + " Z" for poly in cs.to_polygons()) + '"/>')
    s.append(path(sl, "o"))
    s.append(path(rim, "rb"))
    # hole crosshairs
    for (x, y), lab in (((xt, 0), f"VESA screw, M6, hole {M6_CLEAR}"),
                        ((xb, SCREW_DROP), f"Beam insert, #10-32, hole {SCREW_CLEAR}")):
        cx, cy = P(x, y)
        s.append(f'<line class="c" x1="{cx - 6:.2f}" y1="{cy:.2f}" x2="{cx + 6:.2f}" y2="{cy:.2f}"/>'
                 f'<line class="c" x1="{cx:.2f}" y1="{cy - 6:.2f}" x2="{cx:.2f}" y2="{cy + 6:.2f}"/>')
    # rib start, full height, and the TV / Beam lines, across the strap
    for y, cls, lab in ((RIB_START, "st", "ribs start"), (RIB_START + RIB_RAMP, "st", f"ribs {RIB_H:.0f} high"),
                        (VESA_ABOVE_EDGE, "ref", "TV bottom edge"), (Z_BEAM_TOP, "ref", "Beam top"),
                        (Z_BEAM_BOTTOM, "ref", "Beam bottom")):
        x0, ty = P(0, y)[0], lo - 5.5 - 4 * (lab == "Beam top")   # stagger the two close labels
        s.append(f'<line class="{cls}" x1="{x0:.2f}" y1="{ty + 1.5:.2f}" x2="{x0:.2f}" y2="{hi + 4:.2f}"/>'
                 f'<text class="s" x="{x0:.2f}" y="{ty:.2f}" text-anchor="middle">{lab} {y:.1f}</text>')
    # dimensions: drop between the holes (along), and each hole's offset from the TV / Beam centre line
    yd = hi + 16
    a, b = P(xt, 0)[0], P(xb, SCREW_DROP)[0]
    s.append(f'<line class="d" x1="{a:.2f}" y1="{yd:.2f}" x2="{b:.2f}" y2="{yd:.2f}"/>'
             f'<line class="d" x1="{a:.2f}" y1="{yd - 3:.2f}" x2="{a:.2f}" y2="{yd + 3:.2f}"/>'
             f'<line class="d" x1="{b:.2f}" y1="{yd - 3:.2f}" x2="{b:.2f}" y2="{yd + 3:.2f}"/>'
             f'<text class="t" x="{(a + b) / 2:.2f}" y="{yd - 1.5:.2f}" text-anchor="middle">'
             f'hole to hole, straight down: {SCREW_DROP:.1f} (8 in)</text>')
    s.append(f'<text class="t" x="{a:.2f}" y="{yd + 8:.2f}">VESA hole: {X_TV:.1f} from the TV\'s centre line '
             f'(holes {VESA_W:.0f} apart). Beam hole: {X_BEAM:.1f} from it (inserts {BEAM_HOLE_DX:.1f} = 6 5/8 in apart). '
             f'Sideways offset {X_TV - X_BEAM:.1f}.</text>')
    s.append(f'<text class="s" x="{a:.2f}" y="{yd + 13:.2f}">Blue: the two {RIB_W:.0f} mm edge ribs, {RIB_H:.0f} high, ramping up from {RIB_START:.1f} (2 in) below the VESA hole; flat above that. '
             f'Dotted grey: where the TV\'s bottom edge and the Beam fall. Millimetres.</text>')
    # scale bars, bottom left: 1 in and 100 mm
    y0 = PH - 18
    s.append(f'<rect x="12.7" y="{y0}" width="25.4" height="3" fill="#000"/>'
             f'<text class="t" x="12.7" y="{y0 - 1.5}">1 in</text>'
             f'<rect x="50" y="{y0}" width="100" height="3" fill="none" stroke="#000" stroke-width=".3"/>'
             + "".join(f'<rect x="{50 + 20 * i}" y="{y0}" width="10" height="3" fill="#000"/>' for i in range(5))
             + f'<text class="t" x="50" y="{y0 - 1.5}">100 mm (10 mm blocks)</text>')
    s.append("</svg>")
    return "\n".join(s)


def template_pdf(path):
    exe = shutil.which("rsvg-convert")
    if not exe:
        print("rsvg-convert not found (brew install librsvg): skipped the print template")
        return
    with tempfile.TemporaryDirectory() as tmp:
        files = []
        for mirror in (False, True):
            f = os.path.join(tmp, f"template_{int(mirror)}.svg")
            open(f, "w").write(template_svg(mirror))
            files.append(f)
        subprocess.run([exe, "-f", "pdf", "-o", path] + files, check=True)
    print(f"print template -> {os.path.basename(path)}")


def main():
    right = right_bracket()
    left = right.mirror((1, 0, 0))
    for name, man in (("beam_mount_right", right), ("beam_mount_left", left)):
        tm = to_trimesh(man)
        assert tm.is_watertight and tm.is_winding_consistent and tm.volume > 0, name
        tm.export(os.path.join(HERE, f"{name}.stl"))
        print(f"{name}: {tm.extents.round(1)} mm  {tm.volume / 1000:.1f} cm3  watertight={tm.is_watertight}")
        render_preview([(tm, (0.85, 0.8, 0.7))], name, elev=40, azim=115)
    # fit checks
    tm = to_trimesh(right)
    v = tm.vertices
    assert abs(v[:, 2].min()) < 1e-6 and abs(v[:, 2].max() - (T + RIB_H)) < 1e-4   # flat front on the bed, ribs up
    assert v[v[:, 2] > T + 1e-4, 1].min() >= RIB_START - 1e-3   # flat back face above RIB_START (2 in below the VESA hole)
    assert abs(2 * X_BEAM - 168.275) < 1e-6
    assert abs(tm.bounds[1][1] - Z_BEAM_BOTTOM) < 0.05          # foot ends flush with the Beam's bottom
    assert GAP_BELOW_TV > 0                                     # the Beam clears the TV's bottom edge
    assert Z_BEAM_TOP <= SCREW_DROP - SCREW_HEAD_D / 2          # screw head is on the Beam's back, not above it
    assert W - 2 * RIB_W >= SCREW_HEAD_D + 6                    # the screw head and a driver fit between the ribs
    assert X_BEAM + W / 2 < BEAM_W / 2                          # foot is within the Beam's length
    assert X_TV - W / 2 > X_BEAM + W / 2 - 1                    # slant does not fold back across the pad
    elevation_svg(os.path.join(HERE, "beam-mount-elevation.svg"))
    assert Z_BEAM_BOTTOM + W / 2 < 279.4 - 2 * 6.35             # strap fits along a landscape letter sheet
    template_pdf(os.path.join(HERE, "beam-mount-template-print.pdf"))
    print(f"VESA hole -> Beam screw = {SCREW_DROP:.1f} mm; Beam top below the TV edge = {GAP_BELOW_TV:.1f} mm")
    if GAP_BELOW_TV < 25:
        print(f"NOTE: {GAP_BELOW_TV:.1f} mm above the Beam is less than the 25 mm Sonos asks for")


if __name__ == "__main__":
    main()
