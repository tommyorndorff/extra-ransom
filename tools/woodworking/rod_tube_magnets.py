#!/usr/bin/env python3
"""Axial pull between coaxial N42 disc magnets (surface-charge model).

f(z) = mu0 M^2 pi a^2 * Int_0^inf J1(ka)^2 exp(-kz) / k dk   (two charged discs)
Magnet-to-magnet, faces gap g, both length L, attracting:
F = f(g) - 2 f(g+L) + f(g+2L)
Magnet to an ideal thick steel plate (image method): magnet to its mirror at gap 2g.
J1 via its integral representation, so only numpy is needed.
"""
import math
import numpy as np

MU0 = 4e-7 * math.pi
IN = 0.0254
LBF = 4.448222


def j1(x):
    tau = np.linspace(0, math.pi, 801)
    w = np.full(tau.shape, tau[1] - tau[0]); w[0] = w[-1] = w[0] / 2
    x = np.asarray(x)[..., None]
    return (np.cos(tau - x * np.sin(tau)) * w).sum(-1) / math.pi


def f_disc(z, a, M):
    """Force between two coaxial discs of charge density M, radius a, separation z (N)."""
    zeta = z / a
    umax = 80.0
    u = np.linspace(1e-6, umax, 16001)
    I = np.trapezoid(j1(u) ** 2 * np.exp(-u * zeta) / u, u)
    # tail: J1(u)^2 averages 1/(pi u) for large u
    ut = np.geomspace(umax, umax * 1e5, 4001)
    I += np.trapezoid(np.exp(-ut * zeta) / (math.pi * ut * ut), ut)
    return MU0 * M * M * math.pi * a * a * I


def pull_mm(d_in, t_in, gap_in, br=1.29):
    a, L, g = d_in / 2 * IN, t_in * IN, gap_in * IN
    M = br / MU0
    F = f_disc(g, a, M) - 2 * f_disc(g + L, a, M) + f_disc(g + 2 * L, a, M)
    return F / LBF


def pull_steel(d_in, t_in, gap_in, br=1.29):
    return pull_mm(d_in, t_in, 2 * gap_in, br)


if __name__ == "__main__":
    print("check: magnet to ideal steel at contact (catalog 'case 1' is usually ~70-90% of ideal)")
    for d, t, name in [(0.25, 0.125, "D42"), (0.375, 0.125, "D62"), (0.375, 0.0625, "D61"), (0.5, 0.125, "D82")]:
        print(f"  {name} {d}x{t}: steel contact {pull_steel(d, t, 0.0):.2f} lb ; steel @0.01 {pull_steel(d, t, 0.01):.2f}")
    print("magnet-to-magnet, per pair (lb)")
    for d, t, name in [(0.25, 0.125, "D42"), (0.375, 0.125, "D62"), (0.375, 0.0625, "D61")]:
        row = [f"g={g:.3f}:{pull_mm(d, t, g):.2f}" for g in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1, 0.25)]
        print(f"  {name}: " + "  ".join(row))
