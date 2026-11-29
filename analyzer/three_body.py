#!/usr/bin/env python3
"""Two nuclei and one light particle, with nothing held fixed: H2+, and the muonic ions ppμ, ddμ, ttμ.

In a molecule the nuclei vibrate slowly and the electron goes round quickly, so the electron
is solved with the nuclei at rest and the nuclei then move on the resulting curve (Born and
Oppenheimer). Replace the electron by a muon, 207 times heavier, and the two motions come
close: the nuclei are only 9 to 27 times heavier than the light particle instead of 1836.
Here the same systems are computed three ways, in units of the light particle (its mass, its
Bohr radius, its hartree):

  1. the threshold: one nucleus with the light particle, the other far away (exact: -μ/2);
  2. nuclei at rest, then vibration on the curve (our own curve from Gaussian functions, our
     own radial equation); the same curve serves all four, only the nuclear mass differs;
  3. walkers with all three particles free to move (cikernel/src/walk.rs): no separation of
     the motions is assumed. The guess is built from step 2 (where the nuclei sit and how far
     they swing), not from any reference value.

    python3 analyzer/three_body.py [quick] [limit] [plain | following] [name ...]   # simpler shapes of the guess, for comparison
    python3 analyzer/three_body.py study [quick]      # why H2+ came out too high: one thing changed at a time
    python3 analyzer/three_body.py spread             # the spread of the local energy for those guesses, by quadrature
    python3 analyzer/three_body.py population         # positronium with too narrow and too wide guesses, 3000 and 300 walkers
"""
import sys
import time

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.special import erf

import diffusion_mc

HARTREE_EV = 27.211386245988
# masses in electron masses as used in the references, so that the comparison is like for like
M_MU, M_P, M_D, M_T = 206.768262, 1836.152701, 3670.483014, 5496.92158
# name: (light mass in electron masses, nuclear mass in light masses, published energy in light units, source)
SYSTEMS = {
    "H2+": (1.0, M_P, -0.5971390631239, "Taylor, Yan, Dalgarno and Babb 1998 (arXiv:physics/9811043), table 2"),
    "ttμ": (M_MU, M_T / M_MU, -0.54637422561382, "Frolov and Wardlaw (arXiv:1008.3010), table 3"),
    "ddμ": (M_MU, M_D / M_MU, -0.53111113540239, "Frolov and Wardlaw (arXiv:1008.3010), table 3"),
    "ppμ": (M_MU, M_P / M_MU, -0.49438682024893, "Frolov and Wardlaw (arXiv:1008.3010), table 3"),
}


def light_energy(R, n_exp=10, n_cen=9):
    """Lowest energy of one particle (mass 1, charge -1) around two fixed unit charges a distance
    R apart: s Gaussians on a row of centres between the charges. An upper bound."""
    exps = 0.03 * 3.0 ** np.arange(n_exp)
    a, z = np.repeat(exps, n_cen), np.tile(np.linspace(-R / 2, R / 2, n_cen), n_exp)
    A, B = a[:, None], a[None, :]
    p, mu, d2 = A + B, A * B / (A + B), (z[:, None] - z[None, :]) ** 2
    S = (np.pi / p) ** 1.5 * np.exp(-mu * d2)
    T = mu * (3 - 2 * mu * d2) * S
    P = (A * z[:, None] + B * z[None, :]) / p

    def boys(t):
        t = np.maximum(t, 1e-14)
        return np.where(t < 1e-10, 1.0, 0.5 * np.sqrt(np.pi / t) * erf(np.sqrt(t)))

    V = sum(-2 * np.pi / p * np.exp(-mu * d2) * boys(p * (P - c) ** 2) for c in (-R / 2, R / 2))
    w, U = np.linalg.eigh(S)
    X = U[:, w > 1e-9 * w.max()] / np.sqrt(w[w > 1e-9 * w.max()])
    return float(eigh(X.T @ (T + V) @ X, eigvals_only=True)[0])


def curve():
    """U(R) = light energy + repulsion of the nuclei, as a function for any R."""
    grid = np.concatenate([np.arange(0.2, 4.0, 0.1), np.arange(4.0, 12.01, 0.5)])
    spline = CubicSpline(grid, [light_energy(R) + 1 / R for R in grid])
    tail = (spline(12.0) + 0.5) * 12.0 ** 4                      # beyond the grid: -1/2 plus a 1/R^4 pull
    return lambda r: np.where(r < 0.2, 1 / r - 2.0, np.where(r > 12.0, -0.5 + tail / r ** 4, spline(np.clip(r, 0.2, 12.0)))), spline


def vibration(U, M, r_max=14.0, points=14000):
    """Lowest state of two nuclei of mass M on the curve U: energy, mean distance, spread."""
    mu = M / 2
    h = r_max / (points + 1)
    r = h * np.arange(1, points + 1)
    e, v = eigh_tridiagonal(1 / (mu * h * h) + U(r), np.full(points - 1, -0.5 / (mu * h * h)), select="i", select_range=(0, 0))
    w = v[:, 0] ** 2
    mean = float((w * r).sum())
    return float(e[0]), mean, float(np.sqrt((w * (r - mean) ** 2).sum()))


def guess(M, r0, sigma, kappa, extra=0.0, reach=1.0, toward=0.0):
    """Pair functions (a, b, c) of exp((a r + c r^2) / (1 + b r)): the nuclei repel with the right
    slope at contact, and peak at r0 with the spread sigma. The light particle belongs to both
    nuclei, exp(-kappa r_1) + exp(-kappa r_2) (the `shared` factor of the engine); its pair
    functions only correct the slope at each nucleus and die out at a distance. With `extra` the
    decay constant follows the distance R between the nuclei, kappa + extra exp(-R / reach). With
    `toward` the pair functions also fall off with that slope far away, so each term becomes
    exp(-(kappa + toward) r_1 - toward r_2): the cloud is drawn in between the nuclei."""
    a, g = M / 2, 1 / (4 * sigma ** 2)
    k = a / (g * r0)
    y = (-3 + np.sqrt(1 + 4 * k)) / 2 if k > 2 else 0.0          # (1 + y)(2 + y) = k, y = b r0
    nuclei = (a, y / r0, -g * (1 + y)) if y > 0 else (2 * g * r0, 0.0, -g)
    m = M / (1 + M)
    kap = kappa + extra * np.exp(-r0 / reach)
    light = (-m + toward + kap / (1 + np.exp(-kap * r0)), 1.0, -toward)
    return {(0, 1): nuclei, (0, 2): light, (1, 2): light}


def study():
    """Why did H2+ come out 0.58 milli-units too high with the drawn-in guess? One step (0.02; the
    three steps agreed), 20000 walkers, one thing changed at a time: the width of the nuclear part
    of the guess, the old limit on the rate, a longer warm-up, the bare form of the guess."""
    import mesh_ci
    lib = mesh_ci.kernel()
    quick = "quick" in sys.argv
    U, spline = curve()
    light, M, published, _ = SYSTEMS["H2+"]
    _, r0, sigma = vibration(U, M)
    unit = 0.3 / np.sqrt(float(spline(float(spline.derivative().roots()[0]), 2)) / (M / 2))
    drawn = lambda width: (guess(M, r0, sigma * width, 1.05, toward=0.15), (0, 1, 2, 1.05))
    bare = (guess(M, r0, sigma, 1.2), (0, 1, 2, 1.2))
    for label, (pairs, shared), limit, warm in (("drawn in, width 0.4", drawn(0.4), 0.0, 1), ("drawn in, width 0.7 (as in the long run)", drawn(0.7), 0.0, 1), ("drawn in, width 1.0", drawn(1.0), 0.0, 1),
                                                ("drawn in, width 1.4", drawn(1.4), 0.0, 1), ("drawn in, width 2.0", drawn(2.0), 0.0, 1),
                                                ("drawn in, width 0.7, the old limit on the rate", drawn(0.7), 0.2, 1),
                                                ("drawn in, width 0.7, three times the warm-up", drawn(0.7), 0.0, 3), ("bare exponentials, width 1.0", bare, 0.0, 1)):
        t0 = time.time()
        lib.walk_options(limit, 0)
        kw = dict(walkers=3000, duration=40.0 / warm) if quick else dict(walkers=20000, duration=250.0 / warm)
        e, err, alone = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), pairs, 0.02, 1.5, unit * warm, seed=5, shared=shared, **kw)
        lib.walk_options(0.0, 0)
        print(f"{label}: {e:.5f} ± {err:.5f}   difference from published {1e3 * (e - published):+.3f} ± {1e3 * err:.3f} milli-units   "
              f"(the guess alone {alone:.5f})   ({time.time() - t0:.0f} s)", flush=True)


def population():
    """Does the shape of the guess shift the walkers' energy? Positronium, exact -1/4, with the
    right slope at contact and a slope far away that is too steep (guess too narrow), exact (-0.5)
    or too gentle (too wide), with 3000 walkers and with 300 for ten times as long."""
    for far in (-1.5, -1.0, -0.7, -0.5, -0.35, -0.25):
        for walkers in (3000, 300):
            e, err, alone = diffusion_mc.particles_energy((1, 1), (-1, 1), {(0, 1): (-0.5, 1.0, far)}, 0.02, 2.0, 4.0, walkers=walkers,
                                                          duration=400.0 if walkers == 3000 else 4000.0, seed=3)
            print(f"slope far away {far:+.2f}, {walkers} walkers: {e:.5f} ± {err:.5f}   difference {1e3 * (e + 0.25):+.2f} ± {1e3 * err:.2f} milli   "
                  f"(the guess alone {alone:.4f})", flush=True)


def spread():
    """The spread of the local energy for the same positronium guesses, computed by quadrature
    (no walkers): Lean's `local_energy_exact` says it is zero for the exact guess. Also the energy
    of the guess alone, which checks the engine's own number, and the walkers' bias from
    `population` beside it."""
    from scipy.integrate import quad
    import json
    from pathlib import Path
    stored = json.loads((Path(__file__).resolve().parent / "precomputed.json").read_text())
    bias = stored["diffusion_with_reaction"]["guess_shape_and_population"]
    print("slope far away   guess alone   spread of E_L   walkers' bias (3000 / 300 walkers, milli)")
    for far in (-1.5, -1.0, -0.7, -0.5, -0.35, -0.25):
        a, b, c = -0.5, 1.0, far

        def parts(r):
            q = 1 + b * r
            top = a + 2 * c * r + b * c * r * r
            u, u1, u2 = (a * r + c * r * r) / q, top / q ** 2, 2 * c / q - 2 * b * top / q ** 3
            return u, -(u2 + 2 * u1 / r + u1 * u1) - 1 / r       # reduced mass 1/2: E_L = -(u'' + 2u'/r + u'^2) - 1/r

        weight = lambda r: np.exp(2 * parts(r)[0]) * r * r
        norm = quad(weight, 0, np.inf, limit=400)[0]
        mean = quad(lambda r: weight(r) * parts(r)[1], 0, np.inf, limit=400)[0] / norm
        square = quad(lambda r: weight(r) * parts(r)[1] ** 2, 0, np.inf, limit=400)[0] / norm
        b3, b03 = bias[str(far)]
        print(f"{far:+.2f}            {mean:+.4f}       {np.sqrt(max(square - mean * mean, 0)):.4f}          "
              f"{b3[0]:+.1f} ± {b3[1]:.1f} / {b03[0]:+.1f} ± {b03[1]:.1f}", flush=True)


def main():
    args = sys.argv[1:]
    if "spread" in args:
        return spread()
    if "study" in args:
        return study()
    if "population" in args:
        return population()
    quick = "quick" in args
    if "limit" in args:                                          # the old limit on the reaction rate (see diffusion_mc.py steps)
        import mesh_ci
        mesh_ci.kernel().walk_options(0.2, 0)
    names = [a for a in args if a in SYSTEMS] or list(SYSTEMS)
    U, spline = curve()
    r_min = float(spline.derivative().roots()[0])
    k = float(spline(r_min, 2))
    print(f"our curve: lowest at R = {r_min:.4f} with U = {float(spline(r_min)):.6f} (known for H2+: 1.9972 and -0.602635), stiffness {k:.4f}", flush=True)
    for name in names:
        light, M, published, source = SYSTEMS[name]
        t0 = time.time()
        threshold = -0.5 * M / (1 + M)
        e_bo, r0, sigma = vibration(U, M)
        quantum = np.sqrt(k / (M / 2))
        print(f"{name}: nuclei {M:.4f} times the light particle; vibration quantum {quantum:.4f} against the orbit's 0.5: ratio {0.5 / quantum:.1f}", flush=True)
        print(f"  nuclei at rest, then vibration: {e_bo:.6f}   (mean distance {r0:.3f}, spread {sigma:.3f})   published {published:.6f}   "
              f"difference {1e3 * (e_bo - published):+.3f} milli-units = {100 * (e_bo - published) / (threshold - published):+.1f} % of the binding energy", flush=True)
        # the nuclei settle in about 1 / (vibration quantum): the warm-up of 20 time units is six of those, at least 100
        unit = max(0.3 / quantum, 5.0)
        kw = dict(walkers=3000, duration=40.0) if quick else dict(walkers=20000, duration=250.0)
        # the shape of the guess, chosen by the energy of the guess alone (lower is better): decay constant, its extra
        # part and reach, the pull toward the other nucleus, and the width of the nuclear part relative to step 2
        if "plain" in args:                                      # two bare exponentials, one decay constant
            shapes = [(f, 0.0, 1.0, 0.0, 1.0) for f in (0.8, 0.9, 1.0, 1.1, 1.2)]
        elif "following" in args:                                # the constant follows the distance between the nuclei
            shapes = [(M / (1 + M), c, d, 0.0, 1.0) for c in (0.5, 1.0, 1.5) for d in (1.0, 1.5, 2.5)]
        else:                                                    # drawn in between the nuclei
            # the width of the nuclear part stays as step 2 gave it: a narrower one looked better by the energy of the guess
            # alone, but that number is not settled for heavy nuclei, and a too narrow guess raises the walkers' energy
            shapes = [(f, 0.0, 1.0, q, 1.0) for f in (0.7, 0.85, 1.05) for q in (0.15, 0.3)]
        build = lambda f: guess(M, r0, sigma * f[4], f[0], f[1], f[2], f[3])
        alone = [diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), build(f), 0.02, 1.5, unit, walkers=3000, duration=10.0, seed=7,
                                               shared=(0, 1, 2) + f[:3])[2] for f in shapes]
        far = shapes[int(np.argmin(alone))]
        pairs = build(far)
        kw["shared"] = (0, 1, 2) + far[:3]
        taus = (0.02, 0.01, 0.005)
        runs = [diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), pairs, tau, 1.5, unit, seed=k + 1, **kw) for k, tau in enumerate(taus)]
        e0, s0 = diffusion_mc.straight_line(taus, runs)
        to_ev = HARTREE_EV * light
        print(f"  the guess alone: {min(alone):.5f} (decay constant, extra, reach, toward, width: {far[0]:.3f}, {far[1]}, {far[2]}, {far[3]}, {far[4]}); walkers, all three free: " +
              ", ".join(f"step {tau:g}: {e:.5f} ± {s:.5f}" for tau, (e, s, _) in zip(taus, runs)) + f"; step -> 0: {e0:.5f} ± {s0:.5f}", flush=True)
        print(f"  walkers - published: {1e3 * (e0 - published):+.3f} milli-units = {(e0 - published) / s0:+.1f} errors.   "
              f"Binding energy (threshold {threshold:.6f}): walkers {(threshold - e0) * to_ev:.4g} ± {s0 * to_ev:.2g} eV, "
              f"nuclei-at-rest picture {(-0.5 - e_bo) * to_ev:.4g} eV against its own threshold -1/2, {(threshold - e_bo) * to_ev:.4g} eV against the true one, "
              f"published {(threshold - published) * to_ev:.4g} eV   ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
