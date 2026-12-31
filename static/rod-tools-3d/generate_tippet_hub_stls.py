#!/usr/bin/env python3
"""
Trout Hunter (large-arbor) tippet spool hub + bayonet cap.

Generates binary STL files:
  tippet_hub.stl       sleeve for three spools kept apart by spacers
  tippet_hub_2_spools.stl  the same for two spools
  tippet_spacer.stl    ring between spools, print one fewer than the spools; snapped spools turn as one
  tippet_cap.stl       bayonet retaining cap
  tippet_test_hub.stl  one-spool-tall hub: checks spin and lock before the full print

Each spool turns on its own on the smooth sleeve.

Usage:
  pip install manifold3d numpy matplotlib
  python3 generate_tippet_hub_stls.py [output_dir]   # default: beside this script

All dimensions in mm. Edit the PARAMETERS block and re-run.
"""
import math
import struct
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold

# ----------------------------- PARAMETERS ---------------------------------
# Post / bore
BORE = 10.0         # center hole; Headgate post is 9.5 -> 0.5 clearance

# Sleeve (spools turn freely on it)
SPOOL_ID = 24.5     # Trout Hunter spool hole
SPOOL_H = 8.5       # one spool, snap ring included (measured)
RING_H = 2.5        # snap ring height: 2 x 8.5 less 14.5 for two snapped
RING_D = 27.5       # snap ring OD (measured)
RECESS_D = 27.0     # recess it snaps into, ID (measured)
SPACER_T = 0.8      # spacer thickness
SPACER_ID = 24.6    # spacer bore, loose on the sleeve
N_SPOOLS = 3
END_PLAY = 0.5      # sleeve length beyond the stack, so the cap can't clamp it
SLEEVE_D = 24.1     # running fit: 0.4 under the spool ID
TAPER = 0.8         # lead-in length, sleeve down to tip
FL_D = 29.0         # flange / cap diameter
FL_T = 1.2          # flange thickness

# Tip (smooth, carries the bayonet slots)
TIP = 4.5
TIP_D = 23.9

# Cap
REC_D = 24.2        # recess ID over the 23.9 tip (printed holes run small)
CAP_TOP = 1.2       # solid top plate thickness
MOUTH_CH = 0.5      # recess lead-in chamfer
GAP = 0.1           # cap floor to tip top when seated

# Bayonet
N_TABS = 3
TAB_HALF = 7.0      # tab half-width (deg)
SLOT_HALF = 9.0     # slot half-width (deg), > TAB_HALF for clearance
TRAVEL = 30.0       # turn angle (deg), clockwise viewed from top
TAB_R_IN = 11.3     # tab inner radius
GROOVE_R = 11.05    # groove floor radius (0.25 under tab inner)
GR_BOT = 2.4        # groove floor below tip top
LIFT = 0.25         # locked cap's upward play before the tabs bear
S0, S1 = 0.7, 2.2   # tab span above cap floor; 45 deg face between
DETENT = 0.30       # bump height on groove floor; over the tab gap = snap
DETENT_HALF = 3.0   # bump half-width (deg)

NA = 720            # angular resolution
# --------------------------------------------------------------------------

rb, rtipd, rs, rf, rr = BORE / 2, TIP_D / 2, SLEEVE_D / 2, FL_D / 2, REC_D / 2
# groove ceiling is a 45 deg cone parallel to the tab face, LIFT above it
GR_TOP = (S0 - GAP) + (rr - rtipd) - LIFT
STOP = TRAVEL + SLOT_HALF - TAB_HALF    # angle where the tab meets the groove end
ANG = [2 * math.pi * k / NA for k in range(NA)]


def circ(r):
    return [(r * math.cos(t), r * math.sin(t)) for t in ANG]


def ring_xs(outer_pts, r_in):
    return CrossSection([outer_pts, list(reversed(circ(r_in)))])


def rev(pts):
    """Revolve (r, z) profile (counter-clockwise winding) about Z."""
    return Manifold.revolve(CrossSection([pts]), NA)


def ext(xs, z0, z1):
    return Manifold.extrude(xs, z1 - z0).translate([0, 0, z0])


def sector(r0, r1, a0, a1, z0, z1):
    n = max(8, int(abs(a1 - a0)))
    A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    pts = [(r1 * math.cos(a), r1 * math.sin(a)) for a in A]
    pts += [(r0 * math.cos(a), r0 * math.sin(a)) for a in reversed(A)]
    return ext(CrossSection([pts]), z0, z1)


def stack_h(n):
    """Height of n spools with a spacer between each pair."""
    return n * SPOOL_H + (n - 1) * SPACER_T


def build_hub(stack):
    zr = FL_T + stack + END_PLAY
    zt = zr + TIP
    hub = rev([(rb, 0), (rf, 0), (rf, FL_T), (rs, FL_T), (rs, zr - TAPER),
               (rtipd, zr), (rtipd, zt - 0.9), (rtipd - 0.4, zt), (rb, zt)])
    z_in = zt - GR_TOP - (rtipd - GROOVE_R)     # ceiling height at groove floor
    groove_ring = rev([(GROOVE_R, zt - GR_BOT), (rf, zt - GR_BOT),
                       (rf, zt - GR_TOP), (rtipd, zt - GR_TOP), (GROOVE_R, z_in)])
    # bump sits just behind the tab's trailing edge when the tab is at the stop
    gap = TAB_R_IN - GROOVE_R
    bite = DETENT_HALF * max(0.0, 1 - gap / DETENT) if DETENT > 0 else 0
    for k in range(N_TABS):
        t0 = 360.0 * k / N_TABS
        # clockwise travel = decreasing angle
        hub -= groove_ring ^ sector(rb, rf + 1, t0 - TRAVEL - SLOT_HALF,
                                    t0 + SLOT_HALF, 0, zt)
        hub -= sector(GROOVE_R, rf, t0 - SLOT_HALF, t0 + SLOT_HALF,
                      zt - GR_BOT, zt + 1)
        if DETENT > 0:
            c = t0 - STOP + TAB_HALF + bite + 0.3
            pts = [(GROOVE_R - 0.3, c - DETENT_HALF), (GROOVE_R, c - DETENT_HALF),
                   (GROOVE_R + DETENT, c), (GROOVE_R, c + DETENT_HALF),
                   (GROOVE_R - 0.3, c + DETENT_HALF)]
            xy = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
                  for r, a in pts]
            hub += ext(CrossSection([xy]), zt - GR_BOT - 0.1, z_in + DETENT)
    return hub, zr, zt


def build_cap():
    h = CAP_TOP + GAP + TIP
    # printed top-face-down: z=0 is the top face, recess opens toward +z
    cap = rev([(rb, 0), (rf, 0), (rf, h), (rr + MOUTH_CH, h),
               (rr, h - MOUTH_CH), (rr, CAP_TOP), (rb, CAP_TOP)])
    zf = CAP_TOP
    ro = rr + 0.3       # root buried in the cap wall whatever REC_D is
    tab_ring = rev([(ro, zf + S1), (TAB_R_IN, zf + S1),
                    (TAB_R_IN, zf + S0 + rr - TAB_R_IN), (rr, zf + S0),
                    (ro, zf + S0)])
    for k in range(N_TABS):
        t0 = 360.0 * k / N_TABS
        cap += tab_ring ^ sector(10, rf, t0 - TAB_HALF, t0 + TAB_HALF, 0, h)
    return cap, h


def build_spacer():
    return ext(ring_xs(circ(rf), SPACER_ID / 2), 0, SPACER_T)


def self_check(hub, cap, zr, h, stack):
    """Stop with an error, before any STL is written, if the design fails."""
    def hit(rot, dz=0.0):
        c = (cap.rotate([180, 0, 0]).translate([0, 0, zr + h + dz])
             .rotate([0, 0, rot]))
        return (c ^ hub).volume()

    def need(ok, msg):
        if not ok:
            raise SystemExit(f"CHECK FAILED: {msg}")

    eps = 1e-3
    for name, m in (("hub", hub), ("cap", cap)):
        need(m.volume() > 0 and len(m.decompose()) == 1, f"{name} is not one solid")
    need(max(hit(0, i * 0.1) for i in range(60)) < eps, "cap can't drop on")
    turn = [hit(-i * 0.5) for i in range(int(STOP * 2) + 1)]
    need(turn[0] < eps and hit(-STOP + 0.05) < eps, "cap binds unlocked or locked")
    snap = max(turn)
    need(snap < 0.5, "detent or slots block the turn")
    need(DETENT <= TAB_R_IN - GROOVE_R or snap > 0, "detent does nothing")
    need(hit(-STOP - 2) > eps, "no end stop")
    lift = next((i / 100 for i in range(100) if hit(-STOP + 0.05, i / 100) > eps), None)
    need(lift is not None and lift < 0.4, "locked cap is not retained")
    # stack: free on the sleeve, never clamped with the cap pushed right down
    play = zr - GAP - FL_T - stack
    need(play > 0.2, "cap clamps the spool stack")
    spool = ext(ring_xs(circ(SPOOL_ID / 2), SPOOL_ID / 2 - 0.05), FL_T, FL_T + stack)
    need((spool ^ hub).volume() < eps, "sleeve rubs the spool")
    need(SPACER_ID > SLEEVE_D + 0.2, "spacer binds on the sleeve")
    need(FL_D > max(RING_D, RECESS_D) + 1, "flange, cap or spacer can enter a recess")
    print(f"  checks passed: lift before tabs bear {lift:.2f}, detent overlap "
          f"{DETENT - (TAB_R_IN - GROOVE_R):.2f} radial, spool end play "
          f"{play:.2f}-{play + GAP + lift:.2f}, "
          f"spool clearance {SPOOL_ID - SLEEVE_D:.2f} on diameter")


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


def preview(hub, cap, zr, zt, h, path):
    """Exploded view, and a cut through the locked cap and three spools."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    green, tan = np.array([0.44, 0.62, 0.53]), np.array([0.82, 0.68, 0.45])
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 6.2), facecolor="white")

    flipped = cap.rotate([180, 0, 0])
    el = math.radians(28)
    rot = np.array([[1, 0, 0], [0, math.sin(el), math.cos(el)],
                    [0, -math.cos(el), math.sin(el)]])
    light = np.array([-0.4, 0.6, 0.7])
    tri, col = [], []
    for m, rgb in ((hub.rotate([0, 0, -80]), green),
                   (flipped.rotate([0, 0, -80]).translate([0, 0, zt + 16]), tan)):
        mesh = m.to_mesh()
        p = (np.array(mesh.vert_properties)[:, :3] @ rot.T)[np.array(mesh.tri_verts)]
        n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
        f = n[:, 2] > 1e-6
        tri.append(p[f])
        col.append((np.clip(n[f] @ light, 0, 1) * 0.6 + 0.4)[:, None] * rgb)
    tri, col = np.concatenate(tri), np.concatenate(col)
    o = np.argsort(tri[:, :, 2].mean(axis=1))
    ax.add_collection(PolyCollection(tri[o][:, :, :2], facecolors=col[o],
                                     edgecolors=col[o], linewidths=0.4))
    ax.set_title("Hub and cap: drop on, turn clockwise")

    def cut(m, fc):
        # section at the locked tab: spin it to +x, then look along y
        for p in m.rotate([0, 0, STOP]).rotate([90, 0, 0]).slice(0).to_polygons():
            if p[:, 0].mean() > 0:
                bx.fill(p[:, 0], -p[:, 1] if p[:, 1].mean() < 0 else p[:, 1],
                        fc=fc, ec="#24402f", lw=0.9)
    cut(hub, green)
    cut(flipped.translate([0, 0, zr + h]).rotate([0, 0, -STOP]), tan)
    for i in range(N_SPOOLS):
        # snap ring down, recess up; the recess depth is drawn, not measured
        z, ri, ring = FL_T + i * (SPOOL_H + SPACER_T), SPOOL_ID / 2, RING_H
        top, deep = z + SPOOL_H, z + SPOOL_H - ring - 0.25
        bx.fill([ri, RING_D / 2, RING_D / 2, 19, 19, RECESS_D / 2, RECESS_D / 2, ri],
                [z, z, z + ring, z + ring, top, top, deep, deep],
                fc="#e4e4e4", ec="#777", lw=0.8)
        if i < N_SPOOLS - 1:
            bx.fill([SPACER_ID / 2, rf, rf, SPACER_ID / 2],
                    [top, top, top + SPACER_T, top + SPACER_T], fc=tan, ec="#24402f", lw=0.9)
        bx.text(16.6, z + (ring + SPOOL_H) / 2, f"spool {i + 1}", ha="center", va="center")
    bx.text((rb + rs) / 2, zr / 2, "hub", ha="center", va="center")
    bx.text((rb + rs) / 2, zr + h - CAP_TOP / 2, "cap", ha="center", va="center", fontsize=8)
    bx.set_title("Cut through a locked tab, with spacers (axis at left)")
    for a in (ax, bx):
        a.autoscale_view()
        a.set_aspect("equal")
        a.axis("off")
    path.parent.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    print(f"wrote {path}")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out.mkdir(parents=True, exist_ok=True)
    cap, h = build_cap()
    hub, zr, zt = build_hub(stack_h(N_SPOOLS))
    two, zr2, zt2 = build_hub(stack_h(2))
    test, tzr, tzt = build_hub(SPOOL_H)
    for name, z, stack in (("hub", zt, stack_h(N_SPOOLS)),
                           ("two-spool hub", zt2, stack_h(2)),
                           ("test hub", tzt, SPOOL_H)):
        print(f"{name}: stack {stack:.1f}, {z:.1f} mm tall, "
              f"{z + GAP + CAP_TOP:.1f} with cap")
    self_check(hub, cap, zr, h, stack_h(N_SPOOLS))
    self_check(two, cap, zr2, h, stack_h(2))
    self_check(test, cap, tzr, h, SPOOL_H)
    save_stl(hub, out / "tippet_hub.stl")
    save_stl(two, out / "tippet_hub_2_spools.stl")
    save_stl(build_spacer(), out / "tippet_spacer.stl")
    save_stl(cap, out / "tippet_cap.stl")
    save_stl(test, out / "tippet_test_hub.stl")
    preview(hub, cap, zr, zt, h, out / "previews" / "tippet_hub.png")


if __name__ == "__main__":
    main()
