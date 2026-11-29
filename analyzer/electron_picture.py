#!/usr/bin/env python3
"""The picture of an electron as a charge circulating at the speed of light, tested on hydrogen.

The hypothesis (section 7): the electron's motion always adds up to c. Part of it is a circulation
(the spin) at radius hbar / 2mc, part is the motion through space; parts of a wave may run faster
than c (the phase velocity) but nothing measurable does. Around a nucleus it would hold an exact orbit.

What the walkers (cikernel/src/walk.rs) can say, for hydrogen with its exact guess:

  1. exact orbit or cloud: where the walkers are (a fixed Bohr orbit puts every one at r = 1);
  2. the speed: the mean kinetic energy, from <1/r> over the walkers, gives v_rms; the hypothesis then
     puts the circulation at u = c sqrt(1 - v^2/c^2) (Lean: helix_speed);
  3. the circulation smears the charge over a circle of radius R = hbar/2mc = alpha/2 bohr. That
     changes the energy only through the electron's density at the nucleus, which the walkers give.
     A circle in a random plane gives <dr^2> = R^2; the Dirac equation, whose energies agree with the
     measured fine structure, needs 3 R^2 (the Darwin term). Lean: darwin_needs_slower_circulation.
     The difference would shift 2S1/2 against 2P1/2 by (2/3) of the Darwin term of 2s.

    python3 analyzer/electron_picture.py [quick]
"""
import sys

import numpy as np

import diffusion_mc

ALPHA = 7.2973525693e-3          # CODATA 2018, as in tools/spin_numbers.py
HARTREE_HZ = 6.579683920502e15   # CODATA 2018
MEASURED_2S_2P_MHZ = 909.8717    # 2S1/2(f=0) - 2P1/2(f=1), Bezginov et al., Science 365, 1007 (2019), as given in the York thesis


def main():
    quick = "quick" in sys.argv
    guess = diffusion_mc.Guess(diffusion_mc.CASES["H"][0], 1.0)
    draws = 10 if quick else 60
    r = np.concatenate([np.linalg.norm(diffusion_mc.sample(guess, 1, walkers=4000, steps=400, seed=s)[0], axis=1) for s in range(1, draws + 1)])
    n = len(r)
    print(f"hydrogen, {n} walker positions sampled from the exact ground state (lengths in bohr)")
    print(f"  1. mean distance {r.mean():.4f} (cloud: 1.5; Bohr orbit: 1)   spread {r.std():.4f} (cloud: {np.sqrt(0.75):.4f}; orbit: 0)   "
          f"share between 0.9 and 1.1: {np.mean((r > 0.9) & (r < 1.1)):.3f} (orbit: 1)")
    inv = np.mean(1 / r)
    kinetic = -0.5 + inv                                         # exact guess: E_L = -1/2 everywhere, so <T> = E - <V>
    v = np.sqrt(2 * kinetic)
    print(f"  2. <1/r> = {inv:.4f} ± {np.std(1 / r) / np.sqrt(n):.4f}, so <T> = {kinetic:.4f} hartree and v_rms = {v:.4f} alpha c;   "
          f"circulation by helix_speed: u = {np.sqrt(1 - (v * ALPHA) ** 2):.6f} c")
    s = 0.15
    inside = np.mean(r < s)
    exact = 1 - np.exp(-2 * s) * (1 + 2 * s + 2 * s * s)
    density = inside / exact / np.pi                             # the walkers' share inside s, scaled by the exact shape near 0
    err = np.sqrt(inside * (1 - inside) / n) / exact / np.pi
    print(f"  3. share of walkers within {s} bohr: {inside:.5f} (exact {exact:.5f}); density at the nucleus {density:.4f} ± {err:.4f} "
          f"(exact 1/pi = {1 / np.pi:.4f})")
    R = ALPHA / 2
    for label, spread in (("circle at c, random plane: <dr^2> = R^2", R ** 2), ("Dirac (Darwin term): <dr^2> = 3 R^2", 3 * R ** 2)):
        shift_1s = (1 / 6) * spread * 4 * np.pi * density            # (1/6) <dr^2> times the Laplacian of V, which is 4 pi delta
        print(f"     {label}: 1s raised by {shift_1s * HARTREE_HZ / 1e9:.1f} GHz, 2s by {shift_1s / 8 * HARTREE_HZ / 1e9:.2f} GHz")
    gap = (2 / 3) * (1 / 6) * 3 * R ** 2 * 4 * np.pi * density / 8 * HARTREE_HZ / 1e6
    print(f"     the circle leaves 2/3 of the Darwin term of 2s missing: 2S1/2 would lie {gap:.0f} MHz below 2P1/2, "
          f"where the measured interval is {MEASURED_2S_2P_MHZ} MHz with 2S1/2 above, and is accounted for by QED")


if __name__ == "__main__":
    main()
