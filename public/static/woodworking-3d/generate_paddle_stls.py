#!/usr/bin/env python3
"""
Parametric STL generator for the curly maple pickleball paddle
(src/content/docs/docs/woodworking/projects/pickleball-paddle.md).
All dimensions in mm; parts export in print orientation as paddle_*.stl with previews in
previews/. x runs along the paddle from the butt, y across it.

  core_lower      -- the head's first 2 3/4": honeycomb with the pocket for the wooden tongue
  core_upper      -- the rest of the head; its lower edge is the zigzag splice
  test_coupon     -- a 100 mm square of the same honeycomb, for the practice lamination
  tongue_template -- router/bandsaw pattern for the wooden tongue (handle + neck + tongue)
  handle_gauge    -- plate with the handle's bare octagon cut out: slides on when the shape is right
  butt_cap        -- optional end cap, a little larger than the handle, to stop the wrap

The honeycomb has cells open on both faces. Its walls are one extrusion line wide and flare
to two lines in the top and bottom 0.8 mm, which doubles the glue area for the skins. The
two core pieces meet on a zigzag that follows the cell walls; each piece has its own full
wall there, so the upper piece's cells sit WALL + SEAM_CLEAR further up than a continuous
grid would put them.

The design numbers mirror tools/woodworking/pickleball_paddle_drawings.py; main() imports
that script (when the repo layout is present) and checks they agree. It also prints the
weight budget the page quotes.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_paddle_stls.py

Print the core and coupons in ASA, 0.2 mm layers, 0.4 mm nozzle, walls only: the model is
the walls, so set top and bottom layers to 0 and infill to 0 %, and use the Arachne wall
generator so the 0.45 mm walls print as one line. Flat on the textured plate, 5 mm brim,
chamber closed and warm. The jigs print in anything.
"""
import math
import os
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType

from generate_woodworking_stls import to_trimesh, render_preview, HERE, IN

# -- outline (inches; must match tools/woodworking/pickleball_paddle_drawings.py) -----------
L_IN, W_IN = 16.0, 7.75
HANDLE_L_IN, HANDLE_W_IN = 5.25, 1.25
R_TIP_IN, R_SHOULDER_IN, R_NECK_IN = 2.5, 1.75, 0.75
SEAM_IN = 2.75                 # splice mean line above the head's bottom edge
TONGUE_D_IN, TONGUE_TIP_W_IN = 2.25, 1.0
WINDOW_IN = (0.5, 4.0, 0.75)   # lightening slot in the handle: from, to, width
SCALE_T_IN, SCALE_L_IN, SCALE_RAMP_IN = 0.25, 4.5, 0.5
CHAMFER_IN = 5 / 16

# -- printed core (mm) ------------------------------------------------------------------
CORE_T = 12.7                  # 1/2 in
CELL = 10.0                    # hex cell flat to flat (wall centre to wall centre)
WALL = 0.45                    # one extrusion line
FLARE = ((0.4, 0.90), (0.4, 0.675))   # (height, wall width) steps at each face, outermost first
RIM = 1.6                      # solid wall round the head and the tongue pocket
POCKET_CLEAR = 0.25            # glue gap round the tongue, each side
SEAM_CLEAR = 0.15              # gap between the two pieces' splice walls
MIN_CELL_AREA = 6.0            # mm2: slivers of cell smaller than this at the rim print solid
BED = 250.0                    # P1S plate is 256 x 256 less the front-left cutter corner

# -- jigs ---------------------------------------------------------------------------------
TEMPLATE_T = 6.0
GAUGE_T, GAUGE_CLEAR, GAUGE_MARGIN = 3.0, 0.3, 12.0
CAP_T, CAP_LIP = 4.0, 1.5

# -- weights (g/cm3, g/m2; all est.) --------------------------------------------------------
ASA = 1.05                     # Bambu ASA data sheet
WOOD = 0.60                    # cherry or walnut; hard maple is about 0.70
SKIN_T = 1.0                   # veneer 0.8 (1/32 in) + glass and epoxy
SKIN_GSM = {"bond film and fillets": 100, "4 oz glass": 135, "epoxy in glass and veneer": 150,
            "0.8 mm maple veneer": 516, "varnish": 40}
EDGE_BAND_T = 1.6              # two plies of veneer
WRAP_G, GLUE_G = 10.0, 4.0     # leather wrap as cut; epoxy round the tongue and under the scales

# -- derived ----------------------------------------------------------------------------
L, W = L_IN * IN, W_IN * IN
U0, HW = HANDLE_L_IN * IN, HANDLE_W_IN * IN / 2
R_TIP, R_SH, R_NECK = R_TIP_IN * IN, R_SHOULDER_IN * IN, R_NECK_IN * IN
TONGUE_D, TIP_R = TONGUE_D_IN * IN, TONGUE_TIP_W_IN * IN / 2
TONGUE_W0 = 2 * (HW + R_NECK)
RC = CELL / math.sqrt(3)       # hex corner radius
ROW = 1.5 * RC                 # row pitch along x
U_SEAM = U0 + SEAM_IN * IN
SHIFT = WALL + SEAM_CLEAR      # the upper piece's grid sits this much further up
HANDLE_T = CORE_T + 2 * SKIN_T + 2 * SCALE_T_IN * IN
SEG = 96


def arc(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mirror(pts):
    return pts + [(x, -y) for x, y in reversed(pts)]


def cs(pts):
    """CrossSection from one contour, wound counter-clockwise whatever order it came in."""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def head_half():
    return (arc(U0 + R_SH, -(W / 2 - R_SH), R_SH, 180, 270)
            + arc(L - R_TIP, -(W / 2 - R_TIP), R_TIP, 270, 360))


def head_pts():
    return mirror(head_half())


def tongue_pts(below=0.0):
    """The wooden tongue. With `below`, only the part inside the head, run on below its
    bottom edge by that much (for cutting the pocket)."""
    tip = [(U0 + TONGUE_D - TIP_R, -TIP_R)] + arc(U0 + TONGUE_D - TIP_R, 0, TIP_R, -90, 0, 12)
    if below:
        return mirror([(U0 - below, -TONGUE_W0 / 2), (U0, -TONGUE_W0 / 2)] + tip)
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + tip)


def octagon_pts(w, t, c):
    return [(-w / 2 + c, -t / 2), (w / 2 - c, -t / 2), (w / 2, -t / 2 + c), (w / 2, t / 2 - c),
            (w / 2 - c, t / 2), (-w / 2 + c, t / 2), (-w / 2, t / 2 - c), (-w / 2, -t / 2 + c)]


def hex_holes(wall, x0, x1, y0, y1, shift=0.0):
    """Every cell opening in the box, as one CrossSection. Pointy ends along x; the row
    just below the splice has its centres 0.75 RC under U_SEAM."""
    r = (CELL - wall) / math.sqrt(3)
    ks = range(int((x0 - U_SEAM) / ROW) - 2, int((x1 - U_SEAM) / ROW) + 3)
    js = range(int(y0 / CELL) - 2, int(y1 / CELL) + 3)
    cont = []
    for k in ks:
        cx = U_SEAM - 0.75 * RC + k * ROW + shift
        for j in js:
            cy = j * CELL + (CELL / 2 if k % 2 else 0.0)
            cont.append([(cx + r * math.cos(math.radians(60 * i)), cy + r * math.sin(math.radians(60 * i)))
                         for i in range(6)])
    return CrossSection(cont)


def seam_side(upper):
    """Half-plane bounded by the splice zigzag, grown WALL/2 so each piece owns a full wall."""
    n = int(W / CELL) + 3
    shift = SHIFT if upper else 0.0
    zig = [(U_SEAM + shift + (RC / 4 if i % 2 == 0 else -RC / 4), i * CELL / 2) for i in range(-n, n + 1)]
    far = L + 60 if upper else U0 - 60
    side = cs(zig + [(far, zig[-1][1]), (far, zig[0][1])])
    return side.offset(WALL / 2, JoinType.Miter, 4.0)


def honeycomb(region, piece, shift=0.0):
    """Extrude `region` as a rimmed honeycomb, CORE_T thick, keeping only what lies in `piece`."""
    (x0, y0, x1, y1) = region.bounds()
    inner = region.offset(-RIM, JoinType.Round)

    def slab(wall, z0, z1):
        holes = hex_holes(wall, x0, x1, y0, y1, shift) ^ inner
        keep = [h for h in holes.decompose() if h.area() >= MIN_CELL_AREA]
        s2 = (region - CrossSection.batch_boolean(keep, manifold3d_union())) ^ piece
        return Manifold.extrude(s2, z1 - z0).translate((0, 0, z0))

    z, parts = 0.0, []
    for h, w in FLARE:                                   # bottom flare, widest on the bed
        parts.append(slab(w, z, z + h)); z += h
    top = CORE_T - sum(h for h, _ in FLARE)
    parts.append(slab(WALL, z, top)); z = top
    for h, w in reversed(FLARE):                         # top flare
        parts.append(slab(w, z, z + h)); z += h
    return Manifold.batch_boolean(parts, manifold3d_union())


def manifold3d_union():
    from manifold3d import OpType
    return OpType.Add


def core_region():
    pocket = cs(tongue_pts(below=5.0)).offset(POCKET_CLEAR, JoinType.Round)
    return cs(head_pts()) - pocket


def part_core_lower():
    """Print flat. The pocket opens on the head's bottom edge; the splice is the far edge."""
    return honeycomb(core_region(), seam_side(False))


def part_core_upper():
    """Print flat."""
    return honeycomb(core_region(), seam_side(True), SHIFT)


def part_test_coupon():
    """100 mm square of the same honeycomb. Print one for each lamination trial."""
    sq = cs([(U_SEAM + 20, -50), (U_SEAM + 120, -50), (U_SEAM + 120, 50), (U_SEAM + 20, 50)])
    return honeycomb(sq, sq)


def part_tongue_template():
    """Pattern for the wooden tongue, slot included. Stick it to the blank and flush-trim."""
    w0, w1, ww = (v * IN for v in WINDOW_IN)
    slot = cs([(w0, -ww / 2), (w1, -ww / 2), (w1, ww / 2), (w0, ww / 2)])
    return Manifold.extrude(cs(tongue_pts()) - slot, TEMPLATE_T)


def part_handle_gauge():
    """Slides over the butt and along the handle when the octagon is down to size."""
    w, t = HANDLE_W_IN * IN + GAUGE_CLEAR, HANDLE_T + GAUGE_CLEAR
    hw, ht = w / 2 + GAUGE_MARGIN, t / 2 + GAUGE_MARGIN
    plate = cs([(-hw, -ht), (hw, -ht), (hw, ht), (-hw, ht)])
    return Manifold.extrude(plate - cs(octagon_pts(w, t, CHAMFER_IN * IN)), GAUGE_T)


def part_butt_cap():
    """Optional. Glue it to the butt after shaping; print wide face down."""
    w, t = HANDLE_W_IN * IN + 2 * CAP_LIP, HANDLE_T + 2 * CAP_LIP
    return Manifold.extrude(cs(octagon_pts(w, t, CHAMFER_IN * IN + 0.6 * CAP_LIP)), CAP_T, 0, 0, (0.93, 0.93))


PARTS = {
    "paddle_core_lower":      (part_core_lower, 1),
    "paddle_core_upper":      (part_core_upper, 1),
    "paddle_test_coupon":     (part_test_coupon, 4),
    "paddle_tongue_template": (part_tongue_template, 1),
    "paddle_handle_gauge":    (part_handle_gauge, 1),
    "paddle_butt_cap":        (part_butt_cap, 1),
}


def poly_area(pts):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2


def poly_len(pts):
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:] + pts[:1]))


def outline_pts():
    return mirror([(0, -HW)] + arc(U0 - R_NECK, -HW - R_NECK, R_NECK, 90, 0) + head_half())


def centroid_x(pts):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])) / 2
    return sum((p[0] + q[0]) * (p[0] * q[1] - q[0] * p[1]) for p, q in zip(pts, pts[1:] + pts[:1])) / (6 * a)


def check_against_drawings():
    tools = os.path.join(HERE, "..", "..", "..", "tools", "woodworking")
    if not os.path.isdir(tools):
        return
    sys.path.insert(0, tools)
    import pickleball_paddle_drawings as d
    for name, mine, theirs in [
            ("length", L_IN, d.L), ("width", W_IN, d.W), ("handle length", HANDLE_L_IN, d.HANDLE_L),
            ("handle width", HANDLE_W_IN, d.HANDLE_W), ("core thickness", CORE_T, d.CORE_T_MM),
            ("cell", CELL, d.CELL_MM), ("wall", WALL, d.WALL_MM), ("rim", RIM, d.RIM_MM),
            ("skin", SKIN_T, d.SKIN_T_MM), ("splice", U_SEAM / IN, d.U_SEAM),
            ("handle thickness", HANDLE_T / IN, d.HANDLE_T), ("chamfer", CHAMFER_IN, d.CHAMFER),
            ("scale length", SCALE_L_IN, d.SCALE_L), ("slot", sum(WINDOW_IN), sum(d.WINDOW)),
            ("head area", poly_area(head_pts()) / IN ** 2, d.area(d.head())),
            ("tongue area", poly_area(tongue_pts()) / IN ** 2, d.area(d.tongue())),
            ("outline area", poly_area(outline_pts()) / IN ** 2, d.area(d.outline()))]:
        tol = 0.05 if name.endswith("area") else 1e-6     # areas differ by the arcs' segment counts
        assert abs(mine - theirs) < tol, f"{name}: STL script {mine} vs drawings {theirs} -- re-sync the numbers"
    print("outline, tongue, splice and handle section agree with the drawings")


def fit_check(meshes):
    problems = []
    for name in ("paddle_core_lower", "paddle_core_upper", "paddle_test_coupon", "paddle_tongue_template"):
        dx, dy, _ = meshes[name].bounds[1] - meshes[name].bounds[0]
        if max(dx, dy) > BED:
            problems.append(f"{name} is {dx:.0f} x {dy:.0f} mm: too big for the plate")
    lo, up = PARTS["paddle_core_lower"][0](), PARTS["paddle_core_upper"][0]()
    if (lo ^ up).volume() > 1.0:
        problems.append("the two core pieces overlap at the splice")
    tongue = Manifold.extrude(cs(tongue_pts()), CORE_T)
    if ((lo + up) ^ tongue).volume() > 1.0:
        problems.append("the tongue does not clear its pocket")
    if U_SEAM - (U0 + TONGUE_D) < RIM + 6:
        problems.append("the splice is too close to the tongue's tip")
    return problems


def budget(meshes):
    """Weight and balance, every figure an estimate until a paddle is on the scale."""
    gsm = sum(SKIN_GSM.values())
    face_a = poly_area(outline_pts())
    rows = []                                           # (name, grams, x of its centre)
    for n in ("paddle_core_lower", "paddle_core_upper"):
        m = to_trimesh(PARTS[n][0]())
        rows.append((n.replace("paddle_", "printed ").replace("_", " "), m.volume / 1000 * ASA, m.center_mass[0]))
    rows.append(("two skins (glass, veneer, epoxy, varnish)", 2 * face_a / 1e6 * gsm, centroid_x(outline_pts())))
    w0, w1, ww = (v * IN for v in WINDOW_IN)
    t_a = poly_area(tongue_pts()) - (w1 - w0) * ww
    t_cx = (poly_area(tongue_pts()) * centroid_x(tongue_pts()) - (w1 - w0) * ww * (w0 + w1) / 2) / t_a
    rows.append(("wooden tongue", t_a * CORE_T / 1000 * WOOD, t_cx))
    c, st, sl = CHAMFER_IN * IN, SCALE_T_IN * IN, (SCALE_L_IN - SCALE_RAMP_IN / 2) * IN
    rows.append(("two scales", 2 * (2 * HW * st - c * c) * sl / 1000 * WOOD, sl / 2))
    band = poly_len(head_pts()) - 2 * (W / 2 - R_SH)      # round the rim, shoulder to shoulder
    rows.append(("veneer edge band", band * (CORE_T + 2 * SKIN_T) * EDGE_BAND_T / 1000 * 0.65 * 1.25,
                 centroid_x(head_pts())))
    rows.append(("leather wrap", WRAP_G, (WINDOW_IN[0] + WINDOW_IN[1]) / 2 * IN))
    rows.append(("glue at tongue and scales", GLUE_G, U0 / 2))
    total = sum(g for _, g, _ in rows)
    bal = sum(g * x for _, g, x in rows) / total
    print(f"\nweight budget (est.; ASA {ASA}, handle wood {WOOD} g/cm3, skins {gsm} g/m2 over {face_a / 645.16:.1f} sq in):")
    for n, g, _ in rows:
        print(f"  {n:<44} {g:6.1f} g")
    print(f"  {'total':<44} {total:6.1f} g  = {total / 28.35:.1f} oz")
    print(f"  balance point {bal / IN:.1f} in from the butt ({bal:.0f} mm)")
    rel = 2 * WALL / CELL
    print(f"  honeycomb relative density 2t/s = {rel:.3f}; by hand the open cells weigh about "
          f"{poly_area(head_pts()) * CORE_T / 1000 * rel * ASA:.0f} g before the rim and flares")


def render_plan(man, name):
    """Plan-view preview of a honeycomb part, cut at mid-height: clearer than a 3D view."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    verts, codes = [], []
    for poly in man.slice(CORE_T / 2).to_polygons():
        pts = [tuple(p) for p in poly]
        verts += pts + [pts[0]]
        codes += [Path.MOVETO] + [Path.LINETO] * (len(pts) - 1) + [Path.CLOSEPOLY]
    v = np.array(verts)
    v = np.column_stack([v[:, 1], v[:, 0]])                # tip up
    span = (v.max(0) - v.min(0)).max()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.add_patch(PathPatch(Path(v, codes), facecolor="#8c6b47", edgecolor="none"))
    c = (v.max(0) + v.min(0)) / 2
    ax.set_xlim(c[0] - span * 0.55, c[0] + span * 0.55); ax.set_ylim(c[1] - span * 0.55, c[1] + span * 0.55)
    ax.set_aspect("equal"); ax.set_axis_off()
    fig.savefig(os.path.join(HERE, "previews", f"{name}.png"), dpi=110, bbox_inches="tight", transparent=True)
    plt.close(fig)


def main():
    check_against_drawings()
    print(f"{'part':<24} {'qty':>3} {'tris':>7} {'vol cm3':>8} {'ASA g':>6}  {'bbox (mm)':<24} watertight")
    ok, meshes = True, {}
    for name, (fn, qty) in PARTS.items():
        man = fn()
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        meshes[name] = tm
        dims = " x ".join(f"{v:.1f}" for v in (tm.bounds[1] - tm.bounds[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<24} {qty:>3} {len(tm.faces):>7} {tm.volume / 1000:>8.1f} {tm.volume / 1000 * ASA:>6.1f}  "
              f"{dims:<24} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        if "core" in name or "coupon" in name:
            render_plan(man, name)
        else:
            render_preview(tm, name)
    problems = fit_check(meshes)
    for p in problems:
        print("FIT:", p)
    budget(meshes)
    good = ok and not problems
    print("\nAll parts watertight, fit check clean." if good else "\nSOME PARTS FAILED VALIDATION")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
