#!/usr/bin/env python3
"""
Parametric STL generator for a "rag in a can" tool oiler (Paul Sellers style):
a weighted, flared-foot cup that holds an oil-soaked rag standing proud of the rim,
and a coarse-thread screw lid that covers the standing rag. All dimensions in mm.

Both parts are exported in print orientation and need no supports:
  oiler_body.stl  -- print body-up (open top up)
  oiler_lid.stl   -- print top-down (closed end on the bed, open end up)

Printability rules the geometry follows (checked in main() on the actual meshes):
  * no face leans out more than 45 deg from vertical (flanks are ~42 deg for margin);
  * the only horizontal faces over air are none by default (see PAD_RECESS_D);
  * edges that would overhang are chamfered, never rounded.

Thread: single-start, 3 mm pitch buttress (shallow ~42 deg flank below the crest, steep ~7 deg seating flank above),
right-handed. The lid's thread is the body's thread offset outward by LID_TOL, so the
clearance is LID_TOL (~0.3 mm) on every surface, flanks included.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_oiler_stls.py
"""
import math
import os
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIEW_DIR = os.path.join(HERE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

# =============================== PARAMETERS ===================================
# -- body --------------------------------------------------------------------
BODY_OD = 65.0            # outer diameter of the cup (the foot and flange are wider)
BODY_H = 50.0             # overall body height, floor to rim
WALL = 2.4                # side wall: 6 perimeters at a 0.4 mm nozzle
FLOOR = 3.0               # solid floor under everything (under the weight pocket too)
RAG_STANDOFF = 25.0       # how far the packed rag stands above the rim
RAG_SQUASH = 3.0          # how much of that the lid squashes the rag when closed (0 = full clearance)
LID_TOL = 0.3             # clearance per side, lid to body (radial and along the thread flanks)

# -- stability / base ----------------------------------------------------------
FOOT_FLARE = 5.0          # foot is this much wider per side than the body at the bed
FOOT_BAND = 2.0           # straight vertical band at the bottom of the foot
BOTTOM_CHAMFER = 0.8      # first-layer (elephant-foot) chamfer on the bed edge
WEIGHT_POCKET_D = 34.0    # pocket in the cavity floor for a coin / 1-1/4" fender washer, +2 mm slack (0 = none)
WEIGHT_POCKET_DEPTH = 2.0 # raises the floor by this much around the pocket; 3 mm stays under it
PAD_RECESS_D = 0.0        # felt/rubber pad recess in the bottom (0 = none). It is a bridge over
PAD_RECESS_DEPTH = 0.8    # air (not a 45 deg overhang), so it is OFF by default; set e.g. 50

# -- rag retention -------------------------------------------------------------
RIBS = 8                  # vertical ribs round the inside wall
RIB_W = 2.0               # rib width
RIB_H = 1.2               # rib radial height
RIB_TOP_GAP = 6.0         # ribs stop this far below the rim so the rim stays clear
RIM_CHAMFER = 0.8         # lead-in chamfer on the inside edge of the rim

# -- thread / lid --------------------------------------------------------------
THREAD_PITCH = 3.0
THREAD_DEPTH = 1.2        # radial tooth height on the body
THREAD_CREST = 0.4        # flat at the tooth tip
THREAD_FLANK_RUN = 1.1    # axial run per radial mm on the shallow printing flank (>1 = under 45 deg)
THREAD_STEEP_DEG = 7.0    # angle of the steep (seating) flank from the radial plane, i.e. 83 deg from the axis
THREAD_LEN = 12.0         # threaded length at the top of the body (4 turns)
LID_WALL = 2.4
LID_TOP = 3.0             # closed-end thickness
LID_LEAD = 3.0            # extra thread length in the lid beyond the body's, to catch the start
FLUTES = 12               # grip flutes round the lid
FLUTE_D = 5.0
FLUTE_DEPTH = 0.9
# ==============================================================================

SEG = 128                 # facets round a circle
NTH = 120                 # uniform polygon points round one thread cross-section (3 deg)
DIV_PER_REV = 60          # extrusion slices per thread turn (6 deg = 2 polygon steps)

# -- derived -------------------------------------------------------------------
R0 = BODY_OD / 2                      # body root radius (also the cup's outer radius)
R_ID = R0 - WALL                      # cavity radius
R_LID = R0 + THREAD_DEPTH + LID_TOL + LID_WALL   # lid outer radius, flange matches it
R_FOOT = R0 + FOOT_FLARE
Z_THREAD0 = BODY_H - THREAD_LEN       # thread starts here (flange top)
TOOTH_PHASE = 0.0                     # axial phase of the body thread (any value mates)
CORE_INSET = 0.05                     # keeps plain cylinders strictly inside the thread roots
FLANGE_RUN = 1.1                      # axial per radial mm on the flange underside (~42 deg)
LID_HEADROOM = RAG_STANDOFF - RAG_SQUASH
LID_DEPTH = THREAD_LEN + LID_HEADROOM           # skirt depth from open end to underside of top
FLANGE_H = (R_LID - R0) * FLANGE_RUN            # flange underside cone height
Z_FLANGE = Z_THREAD0 - FLANGE_H                 # where the flange cone starts on the body
R_FL_TOP = R_LID

assert BODY_OD - 2 * WALL >= 55, "opening too narrow to stand a rag in"
_u = THREAD_DEPTH * math.tan(math.radians(THREAD_STEEP_DEG))
assert THREAD_DEPTH * THREAD_FLANK_RUN + THREAD_CREST + _u < THREAD_PITCH - 0.8, "tooth too wide for the pitch"
assert THREAD_FLANK_RUN >= 1.0, "thread flank would overhang past 45 deg"
assert PAD_RECESS_D == 0 or FLOOR - PAD_RECESS_DEPTH >= 2.0, "pad recess leaves too thin a floor"
assert Z_FLANGE > FOOT_BAND + FOOT_FLARE * 1.1, "body too short for foot + flange"


# -------------------------------- thread profile --------------------------------
def tooth_profile(s):
    """Body tooth radius above the root at axial phase s (0..pitch)."""
    a = THREAD_DEPTH * THREAD_FLANK_RUN
    u = THREAD_DEPTH * math.tan(math.radians(THREAD_STEEP_DEG))
    s = np.mod(s, THREAD_PITCH)
    h = np.zeros_like(s)
    up = s < a
    h[up] = s[up] / a * THREAD_DEPTH
    crest = (s >= a) & (s < a + THREAD_CREST)
    h[crest] = THREAD_DEPTH
    dn = (s >= a + THREAD_CREST) & (s < a + THREAD_CREST + u)
    h[dn] = THREAD_DEPTH * (1 - (s[dn] - a - THREAD_CREST) / u)
    return h


def profile_tables(n=3000):
    s = np.arange(n) * THREAD_PITCH / n
    body = R0 + tooth_profile(s)
    # lid cavity = body surface dilated by LID_TOL (a disc of radius LID_TOL swept along it)
    ds = THREAD_PITCH / n
    k = int(math.ceil(LID_TOL / ds))
    lid = np.full(n, -1e9)
    for j in range(-k, k + 1):
        d = j * ds
        if abs(d) <= LID_TOL:
            lid = np.maximum(lid, np.roll(body, -j) + math.sqrt(LID_TOL ** 2 - d * d))
    return s, body, lid


def _rdp(x, y, eps):
    """Douglas-Peucker: indices of the points that keep the polyline within eps."""
    keep = {0, len(x) - 1}
    stack = [(0, len(x) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        xs, ys = x[i:j + 1], y[i:j + 1]
        t_ = (xs - x[i]) / (x[j] - x[i])
        d = np.abs(ys - (y[i] + t_ * (y[j] - y[i])))
        k = int(np.argmax(d))
        if d[k] > eps:
            keep.add(i + k)
            stack += [(i, i + k), (i + k, j)]
    return sorted(keep)


def polar_section(s_tab, r_tab, z0):
    """One cross-section: vertices at every corner of the profile (so flanks are exact, since
    s is linear in angle) plus a uniform angular grid so the flats are round."""
    s_ext = np.append(s_tab, THREAD_PITCH)
    r_ext = np.append(r_tab, r_tab[0])
    corners = s_ext[_rdp(s_ext, r_ext, 0.004)]
    th_corner = np.mod((z0 - corners) * 2 * math.pi / THREAD_PITCH, 2 * math.pi)
    grid = np.arange(NTH) * 2 * math.pi / NTH
    # drop grid points that land within 0.2 deg of a profile corner (they would make slivers)
    dist = np.abs((grid[:, None] - th_corner[None, :] + math.pi) % (2 * math.pi) - math.pi).min(axis=1)
    th = np.sort(np.concatenate([grid[dist > math.radians(0.2)], th_corner]))
    s = np.mod(z0 - THREAD_PITCH * th / (2 * math.pi), THREAD_PITCH)
    r = np.interp(s, s_tab, r_tab, period=THREAD_PITCH)
    return CrossSection([np.column_stack([r * np.cos(th), r * np.sin(th)])])


def thread_solid(s_tab, r_tab, length, z0=0.0, phase=0.0):
    """Right-hand helical solid whose radius at height z and angle t is r(z - pitch*t/2pi)."""
    cs = polar_section(s_tab, r_tab, z0 + phase)
    turns = length / THREAD_PITCH
    return Manifold.extrude(cs, length, int(round(turns * DIV_PER_REV)),
                            TWIST_SIGN * 360.0 * turns).translate((0, 0, z0))


def revolve(pts, seg=SEG):
    return Manifold.revolve(CrossSection([np.array(pts, dtype=float)]), seg)


def cyl(r, z0, z1, seg=SEG):
    return Manifold.cylinder(z1 - z0, r, r, seg).translate((0, 0, z0))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def _detect_twist_sign():
    """Manifold's twist direction is checked once so the thread comes out right-handed."""
    global TWIST_SIGN
    TWIST_SIGN = 1
    s_tab, body, _ = profile_tables(600)
    m = thread_solid(s_tab, body, THREAD_PITCH, 0.0)
    ang = []
    for z in (0.3 * THREAD_PITCH, 0.4 * THREAD_PITCH):
        pts = np.vstack(m.slice(z).to_polygons())
        hi = pts[np.hypot(pts[:, 0], pts[:, 1]) > R0 + 0.9 * THREAD_DEPTH]   # the crest
        ang.append(math.degrees(math.atan2(hi[:, 1].mean(), hi[:, 0].mean())))
    d = (ang[1] - ang[0] + 180) % 360 - 180
    TWIST_SIGN = 1 if d > 0 else -1     # right-hand: tooth advances counter-clockwise going up
    return d


TWIST_SIGN = 1


# ------------------------------------ parts -------------------------------------
def part_body():
    s_tab, body_r, _ = profile_tables()
    # outer shell (r, z): foot flare, straight body, 45-ish flange, root cylinder to the rim
    zf = FOOT_BAND + FOOT_FLARE * 1.1
    outer = [
        (0, 0), (R_FOOT - BOTTOM_CHAMFER, 0), (R_FOOT, BOTTOM_CHAMFER), (R_FOOT, FOOT_BAND),
        (R0, zf), (R0, Z_FLANGE), (R_FL_TOP, Z_THREAD0), (R0 - CORE_INSET, Z_THREAD0),
        (R0 - CORE_INSET, BODY_H), (0, BODY_H),
    ]
    solid = revolve(outer)

    # thread teeth, trimmed by a 42 deg runout at the flange and a chamfer flush with the rim
    teeth = thread_solid(s_tab, body_r, THREAD_LEN + 0.5, Z_THREAD0 - 0.5, TOOTH_PHASE)
    rmax = R0 + THREAD_DEPTH
    # (the envelope's corners sit 0.2 mm inside the root so nothing is exactly tangent)
    ri = R0 - 0.2
    env = revolve([(0, Z_THREAD0 - 0.5), (ri, Z_THREAD0 - 0.5), (ri, Z_THREAD0),
                   (rmax + 0.3, Z_THREAD0 + (rmax + 0.3 - ri) * THREAD_FLANK_RUN),
                   (rmax + 0.3, BODY_H - (rmax + 0.3 - ri)), (ri, BODY_H), (0, BODY_H)])
    solid += teeth ^ env

    # cavity, with the ribs left standing
    floor_top = FLOOR + (WEIGHT_POCKET_DEPTH if WEIGHT_POCKET_D > 0 else 0.0)
    cav = revolve([(0, floor_top), (R_ID, floor_top), (R_ID, BODY_H - RIM_CHAMFER),
                   (R_ID + RIM_CHAMFER, BODY_H), (R_ID + RIM_CHAMFER, BODY_H + 1), (0, BODY_H + 1)])
    if WEIGHT_POCKET_D > 0:
        cav += cyl(WEIGHT_POCKET_D / 2, FLOOR, floor_top + 1)
    ribs = None
    for i in range(RIBS):
        r = box(R_ID - RIB_H, R_ID + 0.6, -RIB_W / 2, RIB_W / 2, floor_top - 0.01,
                BODY_H - RIB_TOP_GAP).rotate((0, 0, 360.0 * i / RIBS))
        ribs = r if ribs is None else ribs + r
    solid -= (cav - ribs)

    if PAD_RECESS_D > 0:
        solid -= cyl(PAD_RECESS_D / 2, -1, PAD_RECESS_DEPTH)
    return solid


def lid_use_frame():
    """Lid as it sits on the cup: open end at z=0, closed top at z=LID_DEPTH+LID_TOP."""
    s_tab, _, lid_r = profile_tables()
    ztot = LID_DEPTH + LID_TOP
    outer = revolve([(0, 0), (R_LID, 0), (R_LID, ztot - 1.0), (R_LID - 1.0, ztot), (0, ztot)])
    thread_len = THREAD_LEN + LID_LEAD
    cav = thread_solid(s_tab, lid_r, thread_len + 0.5, -0.5)         # thread zone (open end)
    cav += cyl(R0 + LID_TOL - CORE_INSET, -1, LID_DEPTH)                         # plain bore: rag headroom
    rc = R0 + LID_TOL
    cav += revolve([(0, -0.01), (rc + 1.3, -0.01), (rc, 1.3), (0, 1.3)])  # lead-in chamfer
    lid = outer - cav
    flutes = None
    for i in range(FLUTES):
        a = 2 * math.pi * i / FLUTES
        rr = R_LID + FLUTE_D / 2 - FLUTE_DEPTH
        f = cyl(FLUTE_D / 2, -1, ztot - 2.0, 24).translate((rr * math.cos(a), rr * math.sin(a), 0))
        flutes = f if flutes is None else flutes + f
    return lid - flutes


def part_lid():
    lid = lid_use_frame()
    ztot = LID_DEPTH + LID_TOP
    return lid.rotate((180, 0, 0)).translate((0, 0, ztot))     # print orientation: top on the bed


PARTS = {"oiler_body": part_body, "oiler_lid": part_lid}


# -------------------------------- validation -----------------------------------
def to_trimesh(man):
    import trimesh
    mesh = man.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties, dtype=np.float64),
                           faces=np.asarray(mesh.tri_verts, dtype=np.int64), process=False)


LAYER = 0.2


def overhang_report(man, limit_deg=45.0, step=LAYER):
    """Layer-by-layer printability: slice at every layer and measure how far each layer sticks
    out past the one below it. Facet normals on the twisted thread are tessellation noise, so
    this is the check a slicer would actually care about.  Returns (worst equivalent angle from
    vertical in degrees, total overhanging area in mm2 beyond the limit)."""
    zmax = man.bounding_box()[5]
    allow = step * math.tan(math.radians(limit_deg))
    worst, bad_area = 0.0, 0.0
    prev = man.slice(step / 2)
    for z in np.arange(step * 1.5, zmax, step):
        cur = man.slice(z)
        over = cur - prev.offset(allow + 0.01, join_type=JoinType.Round, circular_segments=64)
        if over.area() > 0.5:                      # real overhang, not slicing noise
            bad_area += over.area()
            for d in np.arange(allow + 0.01, 5 * allow, 0.02):
                if (cur - prev.offset(d, join_type=JoinType.Round, circular_segments=64)).area() <= 0.5:
                    break
            worst = max(worst, math.degrees(math.atan(d / step)))
        prev = cur
    return worst, bad_area


def fit_check(body, lid_use):
    """Interference volume between body and lid, lid lowered onto the flange, scanning the
    lid's rotation (= axial position along the thread) until it seats."""
    ztot = LID_DEPTH + LID_TOP
    res = []
    for k in range(0, 60):
        phi = k * 6.0
        lid = lid_use.rotate((0, 0, phi)).translate((0, 0, Z_THREAD0))
        v = (body ^ lid).volume()
        res.append((phi, v))
    free = [p for p, v in res if v < 0.5]
    return res, free


def render_preview(tm, name):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(projection="3d")
    pc = Poly3DCollection(tm.vertices[tm.faces], edgecolor="none")
    n = tm.face_normals
    light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
    lum = np.clip(n @ light, 0, 1) * 0.7 + 0.3
    pc.set_facecolor(np.column_stack([lum * 0.55, lum * 0.42, lum * 0.28, np.ones_like(lum)]))
    ax.add_collection3d(pc)
    lo, hi = tm.bounds
    c, r = (lo + hi) / 2, (hi - lo).max() / 2 * 1.1
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_axis_off(); ax.view_init(elev=28, azim=-55)
    fig.tight_layout(pad=0)
    fig.savefig(os.path.join(PREVIEW_DIR, f"{name}.png"), dpi=110, bbox_inches="tight",
                transparent=True)
    plt.close(fig)


def main():
    _detect_twist_sign()
    print(f"thread: pitch {THREAD_PITCH}, depth {THREAD_DEPTH}, right-hand (twist sign {TWIST_SIGN:+d})")
    print(f"{'part':<12} {'tris':>7} {'vol cm3':>8} {'genus':>5}  {'bbox (mm)':<22} "
          f"{'watertight':<11} overhang (layer test)")
    ok = True
    body_m = part_body()
    lid_m = part_lid()
    for name, man in (("oiler_body", body_m), ("oiler_lid", lid_m)):
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0] * np.array([0, 0, 1]))
        path = os.path.join(HERE, f"{name}.stl")
        tm.export(path)
        # validate the file itself, as a slicer will read it (float32 vertices, merged by position)
        import trimesh
        ld = trimesh.load(path, process=False)
        ld.merge_vertices()
        edges = np.sort(ld.edges, axis=1)
        _, cnt = np.unique(edges, axis=0, return_counts=True)
        wt = bool((cnt == 2).all()) and ld.is_winding_consistent and ld.volume > 0
        bb = ld.bounds
        dims = " x ".join(f"{d:.2f}" for d in (bb[1] - bb[0]))
        worst, area = overhang_report(man)
        ok &= wt and area < 1.0
        print(f"{name:<12} {len(ld.faces):>7} {ld.volume/1000:>8.1f} {man.genus():>5}  {dims:<22} "
              f"{'yes' if wt else 'NO <-- BAD':<11} worst {worst:.1f} deg, {area:.1f} mm2 beyond 45")
        render_preview(tm, name)

    res, free = fit_check(body_m, lid_use_frame())
    print(f"\nfit check (lid seated on flange, rotation scan): "
          f"{len(free)}/{len(res)} rotation steps of 6 deg interference-free "
          f"({'window ' + str(min(free)) + '-' + str(max(free)) + ' deg' if free else 'NONE'})")
    ok &= len(free) > 0 and (max(free) - min(free)) >= 30   # at least a 30 deg seating window
    print(f"closed height {Z_THREAD0 + LID_DEPTH + LID_TOP:.1f} mm, lid OD {2*R_LID:.1f}, "
          f"foot OD {2*R_FOOT:.1f}, cavity ID {2*R_ID:.1f}, rag headroom {LID_HEADROOM:.1f}")
    print("\nAll parts watertight and support-free." if ok else "\nSOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
