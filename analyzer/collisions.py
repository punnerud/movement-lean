#!/usr/bin/env python3
"""Two kinds of balls on a line that only collide: does the energy end up equally shared?

Lean proves that in a collision between balls with uncorrelated velocities the energy flows
from the kind with more energy to the kind with less, at the rate 4 m1 m2 / (m1 + m2)^2 times
the difference (`mean_energy_flow`, `energy_flows_hot_to_cold`). Here that is tried on numbers:
random pairs, one ball of each kind, collide elastically, again and again.

  1. the energy gained per collision at the start, against the formula;
  2. the mean energies at the end: equal (one temperature), whatever the masses;
  3. the approach to equality: the difference is multiplied by 1 - 2k per round (Lean:
     `energy_gap_factor`), so equal masses (k = 1) swap their energies for ever and never share;
  4. the shape of the velocity distributions at the end (a Gaussian has kurtosis 3).

    python3 analyzer/collisions.py
    python3 analyzer/collisions.py walk     # the ±1 walk: kurtosis and Fourier modes against Lean
    python3 analyzer/collisions.py heavy    # one heavy ball among light ones: from collisions to diffusion
"""
import sys
import numpy as np


def run(m1, m2, e1, e2, balls=200000, rounds=40, seed=1):
    rng = np.random.default_rng(seed)
    # start far from a Gaussian: every ball has the same speed, with a random sign
    u1 = np.sqrt(2 * e1 / m1) * rng.choice([-1.0, 1.0], balls)
    u2 = np.sqrt(2 * e2 / m2) * rng.choice([-1.0, 1.0], balls)
    k = 4 * m1 * m2 / (m1 + m2) ** 2
    history = []
    for _ in range(rounds):
        partner = rng.permutation(balls)                         # each ball of kind 1 meets one of kind 2
        a, b = u1, u2[partner]
        before = 0.5 * m1 * (a ** 2).mean()
        cross = (a * b).mean()
        new_a = ((m1 - m2) * a + 2 * m2 * b) / (m1 + m2)
        new_b = ((m2 - m1) * b + 2 * m1 * a) / (m1 + m2)
        history.append((before, 0.5 * m2 * (b ** 2).mean(), 0.5 * m1 * (new_a ** 2).mean() - before, cross))
        u1 = new_a
        u2 = np.empty(balls)
        u2[partner] = new_b
    kurtosis = lambda u: float((u ** 4).mean() / (u ** 2).mean() ** 2)
    return k, history, 0.5 * m1 * (u1 ** 2).mean(), 0.5 * m2 * (u2 ** 2).mean(), kurtosis(u1), kurtosis(u2)


def walk(paths=400000, seed=2):
    """The ±1 walk against `sum_fourth_positions` (kurtosis 3 - 2/n) and `walk_mode` (the mean of
    cos(k x) is cos(k)^n): exactly from the binomial counts, and from simulated paths. With k / sqrt(n)
    the mode tends to exp(-k^2 / 2), the heat equation's damping of the same mode."""
    from math import comb
    rng = np.random.default_rng(seed)
    k = 1.0
    print("   n   kurtosis: exact, 3 - 2/n, simulated     mean of cos(k x / sqrt n): exact, cos(k/sqrt n)^n, simulated   exp(-k^2/2)")
    for n in (1, 2, 10, 100, 1000):
        x = 2 * np.arange(n + 1) - n                             # end points; comb(n, i) paths to each
        w = np.array([comb(n, i) for i in range(n + 1)], float) / 2.0 ** n
        exact_k = (w * x ** 4.0).sum() / (w * x ** 2.0).sum() ** 2
        exact_c = (w * np.cos(k * x / np.sqrt(n))).sum()
        walk_x = 2.0 * rng.binomial(n, 0.5, paths) - n
        sim_k = (walk_x ** 4).mean() / (walk_x ** 2).mean() ** 2
        sim_c = np.cos(k * walk_x / np.sqrt(n)).mean()
        print(f"{n:5d}   {exact_k:.4f}  {3 - 2 / n:.4f}  {sim_k:.4f}                  {exact_c:.6f}  {np.cos(k / np.sqrt(n)) ** n:.6f}  "
              f"{sim_c:.6f}                {np.exp(-k * k / 2):.6f}")


def heavy(M=20.0, m=1.0, temperature=1.0, walkers=20000, collisions=4000, seed=4):
    """One heavy ball (mass M) on a line, hit at equal intervals by light balls (mass m) drawn fresh
    from a gas at the given temperature. Lean says: the velocity keeps the fraction
    rho = (M - m)/(M + m) per collision (`velocity_memory`); the heavy ball's energy settles at the
    gas's (`energy_flows_hot_to_cold`), so <V^2> = T / M; the steps between collisions then form a
    persistent walk whose mean squared distance is <V^2> times the closed form of
    `persistent_walk_msd`, growing like n (1 + rho)/(1 - rho) = n M / m."""
    rng = np.random.default_rng(seed)
    rho = (M - m) / (M + m)
    V = np.zeros(walkers)                                        # start at rest: far from equilibrium
    for _ in range(2000):                                        # settle
        u = rng.normal(0, np.sqrt(temperature / m), walkers)
        V = ((M - m) * V + 2 * m * u) / (M + m)
    x, start, memory = np.zeros(walkers), V.copy(), []
    marks = (10, 100, 1000, collisions)
    print(f"masses {M:g} and {m:g}: <V^2> after settling {np.mean(V ** 2):.4f}, equal energy gives T/M = {temperature / M:.4f}")
    for n in range(1, collisions + 1):
        x += V
        u = rng.normal(0, np.sqrt(temperature / m), walkers)
        new = ((M - m) * V + 2 * m * u) / (M + m)
        if n == 1:
            memory = np.mean(new * V) / np.mean(V * V)
        V = new
        if n in marks:
            closed = n * (1 + rho) / (1 - rho) - 2 * rho * (1 - rho ** n) / (1 - rho) ** 2
            print(f"  after {n:5d} collisions: mean squared distance {np.mean(x ** 2):10.2f}   formula <V^2> x closed form {temperature / M * closed:10.2f}"
                  f"   ratio to n <V^2> {np.mean(x ** 2) / (n * temperature / M):7.2f} (tends to M/m = {M / m:g})")
    print(f"  velocity kept per collision: {memory:.4f}   (M - m)/(M + m) = {rho:.4f};   correlation with the start after {collisions}: "
          f"{np.mean(V * start) / np.mean(start ** 2):+.4f}")


def main():
    if "walk" in sys.argv:
        return walk()
    if "heavy" in sys.argv:
        return heavy()
    for m1, m2, e1, e2 in ((1.0, 1.0, 3.0, 1.0), (1.0, 4.0, 3.0, 1.0), (1.0, 40.0, 3.0, 1.0), (4.0, 131.0, 1.0, 5.0)):
        k, history, f1, f2, k1, k2 = run(m1, m2, e1, e2)
        first = history[0]
        print(f"masses {m1:g} and {m2:g}, mean energies {e1:g} and {e2:g} at the start (transfer fraction k = {k:.4f})")
        print(f"  energy gained by kind 1 in the first round: {first[2]:+.4f}   formula k (E2 - E1): {k * (first[1] - first[0]):+.4f}"
              f"   (mean of u1 u2: {first[3]:+.4f})")
        gaps = [h[1] - h[0] for h in history[:6]]
        print("  difference E2 - E1, round by round: " + ", ".join(f"{g:+.4f}" for g in gaps) +
              f"   ratio per round {gaps[1] / gaps[0]:.4f}, formula 1 - 2k = {1 - 2 * k:.4f}")
        print(f"  at the end: {f1:.4f} and {f2:.4f}   (equal sharing would be {(e1 + e2) / 2:.4f})   "
              f"kurtosis {k1:.3f} and {k2:.3f} (Gaussian: 3; at the start: 1)")


if __name__ == "__main__":
    main()
