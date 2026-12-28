#!/usr/bin/env python3
"""Open the bore of the Sherline tommy bar handle to fit the owner's bars.

The handle is a third-party STL (see the page), so this does not model it: it
subtracts a larger bore, with the same rounded bottom and depth, from the STL
in place. Outer shape and length are unchanged. It only enlarges: to go
smaller, restore the STL from git first. Millimetres.

    pip install manifold3d trimesh numpy
    python3 generate_tommy_bar_handle_stl.py
"""
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh

BAR_D = 3.97     # measured tommy bar (5/32")
BORE_D = 4.20    # modeled; printed holes come out small, so this is a snug push fit (est.)

# Read off the mesh: rounded bore bottom at z = 0, mouth at z = 12.38.
BOTTOM_R = 1.0   # fillet radius at the bore bottom
MOUTH_Z = 12.38
SEG = 128

STL = Path(__file__).with_name("sherline_tommy_bar_handle.stl")


def bore_tool(r, top):
    """Solid of revolution: flat bottom, filleted corner, straight wall."""
    a = np.linspace(-np.pi / 2, 0, 13)
    arc = np.column_stack([r - BOTTOM_R + BOTTOM_R * np.cos(a),
                           BOTTOM_R + BOTTOM_R * np.sin(a)])
    profile = np.vstack([[0, 0], arc, [r, top], [0, top]])
    return mf.CrossSection([profile.tolist()]).revolve(SEG)


def radius_at(mesh, z):
    """Smallest distance from the axis to the section at height z."""
    loops = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1]).discrete
    return min(np.hypot(p[:, 0], p[:, 1]).min() for p in loops)


def main():
    old = trimesh.load(STL)
    assert radius_at(old, 6) <= BORE_D / 2 + 0.002, "bore already larger; restore the STL from git"
    body = mf.Manifold(mf.Mesh(vert_properties=np.array(old.vertices, np.float32),
                               tri_verts=np.array(old.faces, np.uint32)))
    assert body.status() == mf.Error.NoError, body.status()
    out = (body - bore_tool(BORE_D / 2, old.bounds[1][2] + 1)).to_mesh()
    new = trimesh.Trimesh(out.vert_properties[:, :3], out.tri_verts)

    assert new.is_watertight and len(new.split()) == 1
    assert np.allclose(new.bounds, old.bounds, atol=1e-3), "outer size changed"
    for z in (2, 6, MOUTH_Z - 0.1):
        assert abs(radius_at(new, z) - BORE_D / 2) < 0.005, f"bore wrong at z={z}"
    wall = min(-new.bounds[0][1], new.bounds[1][1]) - BORE_D / 2
    assert wall >= 0.8, f"wall {wall:.2f} mm is under two 0.4 mm lines"

    new.export(STL)
    print(f"bore {BORE_D} mm for a {BAR_D} mm bar, {MOUTH_Z} mm deep, wall at flats {wall:.2f} mm")


if __name__ == "__main__":
    main()
