#!/usr/bin/env python3
"""
Parametric STL generator for the printed ends of the Fiberglass Rod Tube
(src/content/docs/docs/rods-and-fishing/making/accessories/fiberglass-rod-tube.md). Millimetres;
parts export in print orientation as fgtube_*.stl with previews in previews/.

All dimensions come from tools/woodworking/fiberglass_tube_drawings.py, which this script imports
(so it needs the repo layout). Per tube it makes:
  collar   threaded collar, bonded over the open end of the glass tube (flange down to print)
  cap      screw cap with the matching internal thread (closed top down to print)
  cup      permanent plug: a cup bonded over the other end (floor down to print)
plus one short test coupon pair that has the same thread profile on a small diameter.

It checks that the cap's thread clears the collar's when seated (and would not if the cap were a
half pitch out), that the rod bundle passes the mouth, and that every part is watertight.

Requirements:  pip install manifold3d trimesh numpy matplotlib
Usage:         python3 generate_fiberglass_tube_stls.py

Print in ASA or PETG (not PLA: it softens in a hot car), 0.2 mm layers, 4+ perimeters, 40% infill,
no supports. PRINT THE TEST COUPON FIRST and tune T_CLR in the drawing script.
"""
import math
import os
import sys
import numpy as np
from manifold3d import Manifold, CrossSection

from generate_woodworking_stls import to_trimesh, render_preview, HERE

sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "woodworking"))
import fiberglass_tube_drawings as fg   # noqa: E402

SEG = 128
NPTS = 240            # points round the thread cross-section (a crest is ~22 degrees of it)
DIV_PER_TURN = 48


def cyl(h, r, z0=0.0):
    return Manifold.cylinder(h, r, r, SEG).translate((0, 0, z0))


def thread_solid(r_root, z0, z1, extra=0.0):
    """Solid disc whose outline is the helical thread: root radius r_root, thread height fg.T_H,
    plus `extra` all round. Built by twisting one cross-section; the phase is anchored to the
    absolute z so the collar and the cap's cavity (and any z0 that is a multiple of PITCH) line up."""
    pts = []
    for i in range(NPTS):
        phi = 2 * math.pi * i / NPTS
        u = (z0 - fg.LEAD * phi / (2 * math.pi)) % fg.PITCH
        r = r_root + fg.thread_profile(u) + extra
        pts.append((r * math.cos(phi), r * math.sin(phi)))
    h = z1 - z0
    div = max(1, int(math.ceil(DIV_PER_TURN * h / fg.LEAD)))
    sol = Manifold.extrude(CrossSection([pts]), h, div, 360.0 * h / fg.LEAD)
    return sol.translate((0, 0, z0))


def lead_chamfer(m, r_crest, z_top):
    """Take the first thread crest off: intersect with a cylinder that has a 45 degree cone on top."""
    c = fg.T_H + 0.4
    body = cyl(z_top - c, r_crest + 5)
    cone = Manifold.cylinder(c, r_crest + 0.4, r_crest + 0.4 - c, SEG).translate((0, 0, z_top - c))
    return m ^ (body + cone)


# ---------------------------------------------------------------------------
def collar(g, short=False):
    """Collar in print orientation: flange (z = 0) down, thread up. `short` makes the test coupon."""
    if short:
        rb, rr, rf = 15.0, 15.0 + fg.ROOT_WALL, 15.0 + fg.ROOT_WALL + fg.T_H + fg.T_CLR + fg.CAP_WALL
        z_top, bore_r, mouth_r = fg.THREAD_Z0 + 15.0, rb, rb - 2
    else:
        rr, rf = g["r_root"], g["r_out"]
        z_top, bore_r, mouth_r = fg.COLLAR_H, g["db"] / 2, g["mouth"] / 2
    rc = rr + fg.T_H
    m = cyl(z_top, rr) + cyl(fg.FLANGE, rf) + thread_solid(rr, fg.THREAD_Z0, z_top)
    m = lead_chamfer(m, rc, z_top)
    m -= cyl(z_top + 2, mouth_r, -1)
    bore_h = (fg.BOND if not short else z_top - fg.LEDGE)
    m -= cyl(bore_h + 1, bore_r, -1)
    return m


def cap(g, short=False):
    """Cap in ASSEMBLED coordinates (rim on the flange at z = FLANGE), not yet flipped for printing."""
    if short:
        rb = 15.0
        rr = rb + fg.ROOT_WALL
        rf = rr + fg.T_H + fg.T_CLR + fg.CAP_WALL
        z_top = fg.THREAD_Z0 + 15.0
        mouth_r = rb - 2
    else:
        rr, rf = g["r_root"], g["r_out"]
        z_top, mouth_r = fg.COLLAR_H, g["mouth"] / 2
    top = z_top + fg.HEAD
    m = cyl(top + fg.CAP_TOP - fg.FLANGE, rf, fg.FLANGE)
    m -= thread_solid(rr, fg.THREAD_Z0 - fg.PITCH, top, extra=fg.T_CLR)
    m -= cyl(fg.FELT_RECESS + 0.01, mouth_r, top - 0.01)                 # felt recess in the top face
    for k in range(16):                                                   # grip flutes
        a = 2 * math.pi * k / 16
        m -= Manifold.cylinder(top + fg.CAP_TOP, 3.0, 3.0, 24).translate(
            ((rf + 1.2) * math.cos(a), (rf + 1.2) * math.sin(a), fg.FLANGE - 1))
    return m


def cap_for_print(g, short=False):
    return cap(g, short).rotate((180, 0, 0))


def cup(g):
    """Permanent plug cup, floor down. Same outside diameter as the cap."""
    rf, rd = g["r_out"], g["db"] / 2
    m = cyl(fg.CUP_FLOOR + fg.BOND, rf)
    m -= cyl(fg.BOND + 1, rd, fg.CUP_FLOOR)
    m -= cyl(fg.CUP_FLOOR + 2, fg.VENT_D / 2, -1)
    return m


# ---------------------------------------------------------------------------
def vol(m):
    return m.volume()


def check(key, g):
    """Thread clearance and fit assertions; returns a short report string."""
    col, cp = collar(g), cap(g)
    seated = vol(col ^ cp)
    pitch_up = vol(col ^ cp.translate((0, 0, fg.PITCH)))        # one pitch up, same rotation: a valid screw position
    half_out = vol(col ^ cp.translate((0, 0, fg.PITCH / 2)))     # half a pitch out of phase: must clash
    assert seated < 1.0, f"{key}: cap thread clashes with the collar when seated ({seated:.1f} mm3)"
    assert pitch_up < 1.0, f"{key}: cap thread clashes one pitch up ({pitch_up:.1f} mm3)"
    assert half_out > 100.0, f"{key}: interference check is blind (half-pitch out gave {half_out:.1f} mm3)"
    assert g["mouth"] >= (g["bundle_in"] + 0.1) * fg.IN
    return f"clash seated {seated:.2f} mm3, one pitch up {pitch_up:.2f}, half pitch out {half_out:.0f} (must be large)"


def parts():
    out = {}
    for key in fg.TUBES:
        g = fg.geom(key)
        out[f"fgtube_{key}_collar"] = (collar(g), 1, key, g)
        out[f"fgtube_{key}_cap"] = (cap_for_print(g), 1, key, g)
        out[f"fgtube_{key}_cup"] = (cup(g), 1, key, g)
    g9 = fg.geom("9ft")
    out["fgtube_test_collar"] = (collar(g9, True), 1, None, g9)
    out["fgtube_test_cap"] = (cap_for_print(g9, True), 1, None, g9)
    return out


def main():
    for key in fg.TUBES:
        print(f"{key}: {check(key, fg.geom(key))}")
    # the short coupon pair should mate too
    cc, cp = collar(None, True), cap(None, True)
    assert vol(cc ^ cp) < 1.0, "test coupon pair clashes"
    print(f"\n{'part':<20} {'tris':>7} {'vol cm3':>8}  {'bbox (mm)':<26} watertight")
    ok = True
    for name, (man, qty, key, g) in parts().items():
        tm = to_trimesh(man)
        tm.apply_translation(-tm.bounds[0])
        bb = tm.bounds
        dims = " x ".join(f"{d:.1f}" for d in (bb[1] - bb[0]))
        wt = tm.is_watertight and tm.is_winding_consistent and tm.volume > 0
        ok &= wt
        print(f"{name:<20} {len(tm.faces):>7} {tm.volume / 1000:>8.1f}  {dims:<26} {'yes' if wt else 'NO <-- BAD'}")
        tm.export(os.path.join(HERE, f"{name}.stl"))
        render_preview(tm, name)
    print("\nAll parts watertight." if ok else "\nSOME PARTS FAILED VALIDATION")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
