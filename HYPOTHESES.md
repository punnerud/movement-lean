# Hypotheses

Ideas raised while working on this repository, each with what it predicts, how it is tested here, and what came out. "Known" means the idea is established physics or mathematics that we test again, not a discovery. Commands are run from the repository root; the numbers are filled in from the runs and recorded in `analyzer/precomputed.json` under `hypotheses`.

| | Hypothesis | Status |
|---|---|---|
| A | An electron is a charge circulating at the speed of light, holding an exact orbit | **refuted** (sections 7 and 10) |
| B | The factor 3 of the Darwin term is the length of the spin, `s(s+1)/s²` | **refuted as a rule** (holds for spin ½ only) |
| C | The 0.3 to 0.7 mEh bias of the walkers comes from the extrapolation in the time step | **refuted**: it came from the limit on the reaction rate |
| D | A narrow guess for the nuclei made H₂⁺ come out too high | **supported** (study of the width) |
| H1 | The error of the nuclei-at-rest picture grows as `m/M` | **holds**: coefficient 0.40 to 0.47 over a factor 400 |
| H2 | The walkers' bias is the spread of the local energy squared, over the number of walkers | running on M3 |
| H3 | The energies of heavy nuclei stay correlated for a time that grows with their mass | running on M3 |
| H4 | The Darwin term is proportional to `g − 1` (no term for spin 0) | **holds** in our own Klein–Gordon and Dirac solutions |
| H5 | Deterministic collisions forget like fresh ones: the velocity memory per collision is `(M − m)/(M + m)` | **refuted**: equal sharing holds, the memory does not |

## Tested earlier

**A. The circulating electron.** Spin as a circulation at `c` (radius `ħ/2mc`), and an exact orbit around the nucleus. *Test:* Lean (`Spin.lean`) and the walkers in hydrogen (`analyzer/electron_picture.py`). *Result:* the electron is a cloud (mean distance 1.496, spread 0.864 bohr; an orbit would give 1 and 0); the magnetic moment comes out half the measured one (`zitter_moment`); the smearing of the charge gives a third of the Darwin term (`circle_at_c_darwin_third`), which would put 2S₁/₂ about 14.7 GHz below 2P₁/₂ where it is measured 0.91 GHz above. What holds is the wave part: phase velocity above `c`, group velocity below, product `c²` (`Waveguide.lean`), and `v² + u² = c²` as time dilation. **Refuted** as a picture of a point.

**B. The factor 3 as spin length.** A circle at `c` carrying the full spin length `√3·ħ/2` gives the Darwin term exactly (`circle_at_c_full_spin_darwin`). *Literature:* Wilson already gives the radius `√3·ħ/2mc` for the exact term; Khriplovich, Milstein and Sen'kov (arXiv:atom-ph/9607005) derive the contact term for any spin `I` as proportional to `(g − 1)·I(1 + ζ)`, which equals `s(s+1)` only for spin ½. **Refuted as a rule**; see H4.

**C. The bias of the walkers.** *Test:* `diffusion_mc.py steps` and `unlimited`. *Result:* without the limit on the rate all six species agree with the published energies within one error bar. **Refuted**; the cause was the limit, now removed.

**D. The narrow guess for H₂⁺.** *Test:* `three_body.py study` (20 000 walkers, one change at a time). *Result:* widths 0.4, 0.7, 1.0, 1.4 of the computed width gave +2.34(83), +0.28(18), −0.07(9), +0.31(20) milli-units; the computed width is best. **Supported**.

## H1. The nuclei-at-rest error grows as m/M

*Statement:* for two nuclei of mass `M` and one light particle of mass `m`, the error of the picture "nuclei at rest, then vibration" is about a constant times `m/M`, the constant tending to ½ (the recoil of a nucleus under the light particle) for heavy nuclei.
*Prediction:* the same constant for H₂⁺, D₂⁺, ttμ, ddμ, ppμ, over a factor 400 in `m/M`; D₂⁺ predicted from H₂⁺ before comparing.
*Test:* `python3 analyzer/hypotheses.py masses` (our own curve and vibration; published energies from arXiv:physics/9811043 table 2 and arXiv:1008.3010 table 3).
*Result:*

| | `M/m` | (published − nuclei at rest) / (`m/M`) |
|---|---|---|
| ppμ | 8.9 | 0.395 |
| ddμ | 17.8 | 0.421 |
| ttμ | 26.6 | 0.432 |
| H₂⁺ | 1836 | 0.425 |
| D₂⁺ | 3670 | 0.379 |

For H₂⁺ and D₂⁺ the correction (125 and 103 micro-units) is as small as the error of our own curve, which is not converged (a larger basis lowers it by 2 micro-units). An offset `d` of the curve shifts every ratio by `d·M`, so the two together give both numbers with nothing taken from outside: coefficient **0.471**, and our curve 24.9 micro-units too high, which puts its lowest point at −0.6026337 (the value we recall from the literature, −0.602635, was not used). The muonic ratios move by less than 0.001. So the coefficient rises from 0.40 to 0.47 as the nuclei get heavier, toward the ½ of a recoiling nucleus, and a single number describes the error of the picture from `m/M` = 1/9 to 1/3670. D₂⁺ predicted from the H₂⁺ ratio of the uncorrected curve misses by 12 micro-units out of 116; that miss is the curve, not the scaling. **Holds**; known physics (the adiabatic correction), tested here.

## H2. The bias goes as spread² / walkers

*Statement:* with a fixed number of walkers `N`, the walkers' energy is too high by about `c·σ²/N`, with `σ` the spread of the local energy of the guess.
*Prediction:* for one guess, the bias times `N` is constant; for different guesses, bias·N/σ² is constant.
*Test:* `python3 analyzer/hypotheses.py population` (positronium, exact −1/4, five sizes of population, two guesses; `σ` by quadrature).
*Status:* the population bias is known in diffusion Monte Carlo to fall as `1/N`; the dependence on `σ²` is what is tested here.

## H3. Heavy nuclei stay correlated longer

*Statement:* in the walker engine a particle diffuses with `D = 1/2M`, so the energy of a molecule stays correlated over a time that grows with the nuclear mass, roughly as `√M` (the time to cross the vibrational width).
*Prediction:* the correlation time in units of the light particle grows from ppμ to ttμ to H₂⁺ about as `√M`; where the blocks used for the error are shorter than that time, the quoted error is too small.
*Test:* `python3 analyzer/hypotheses.py correlation` (on M3).
*Status:* to be tested.

## H4. The Darwin term needs g − 1, not zitterbewegung

*Statement (Khriplovich et al.):* the contact term is proportional to `g − 1` and to a spin factor that vanishes for spin 0.
*Prediction:* solving the relativistic equations ourselves, Klein–Gordon (spin 0) hydrogen has no contact term at order `α²` and Dirac (spin ½) has `α²/2n³`, once the mass-velocity term `−⟨(E − V)²⟩/2` of our own nonrelativistic solution is taken away. With an anomalous moment (a Pauli term `a`), the contact term and the 2p fine-structure splitting change by the same factor and vanish together, at `g = 1`.
*Test:* `python3 analyzer/hypotheses.py darwin` (shooting on the radial equations, nucleus a sphere of 0.001 bohr, `α²` coefficient extrapolated from α = 0.02 and 0.01).
*Result:* coefficients of `α²` hartree:

| state | mass-velocity | Klein–Gordon | Dirac | Dirac − mass-velocity | `1/2n³` |
|---|---|---|---|---|---|
| 1s½ | −0.62397 | −0.62397 | −0.12500 | +0.49897 | 0.5 |
| 2s½ | −0.10143 | −0.10143 | −0.03906 | +0.06237 | 0.0625 |
| 2p½ | −0.01823 | −0.01823 | −0.03906 | −0.02083 (spin-orbit) | 0 |
| 2p3/2 | −0.01823 | −0.01823 | −0.00781 | +0.01042 (spin-orbit) | 0 |

Spin 0 has nothing beyond the mass-velocity term (at this order that is one line of algebra; the numbers confirm the solver). Spin ½ adds the contact term to 0.2 %, the size of the finite nucleus. With the Pauli term the 2s contact term and the splitting 2p3/2 − 2p½ come out at 2.000, 1.500, 1.000, 0.500, 0.000 times their usual values for the same five values of `a`, and both vanish at the same `a`: `g − 1 = 0`. **Holds**. A circulating point charge has `g = 1`, so no radius of the circle can give the Darwin term: the factor 2 of the moment and the missing Darwin term are one defect.

## H5. Deterministic collisions forget like fresh ones

*Statement:* a heavy ball among light ones on a ring, colliding deterministically with the same light balls again and again, loses the memory of its velocity as fast as in the model where every collision partner is drawn fresh (`velocity_memory`, `persistent_walk_msd`).
*Prediction:* equal mean energies (`energy_flows_hot_to_cold`), and a velocity correlation that falls as `((M − m)/(M + m))` per collision.
*Test:* `python3 analyzer/hypotheses.py ring`.
*Result* (`M = 20`, 41 light balls, 2000 rings, 40 000 collisions each, second half used):

| collisions `j` | 1 | 2 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|
| ring, light masses equal | 0.734 | 0.517 | 0.077 | −0.230 | 0.030 | −0.015 |
| ring, light masses 1 and 2 | 0.762 | 0.513 | 0.060 | −0.213 | −0.102 | −0.072 |
| fresh partners, `ρʲ` | 0.905 | 0.819 | 0.606 | 0.368 | 0.135 | 0.018 |
| fresh partners met at the rate `|V − v|` | 0.819 | 0.670 | 0.367 | 0.135 | 0.019 | −0.001 |

Equal sharing holds exactly once the fixed total momentum is counted, `⟨mv²/2⟩ = (1 − m/M_total)·T/2`: the heavy ball has 0.3218 against a predicted 0.3223, and 0.3605 against 0.3603. The memory does not: `ρ = (M − m)/(M + m)` is the memory per collision only if partners are independent of the heavy ball. In a gas a partner coming towards the heavy ball is met more often, which already lowers the memory per collision from 0.905 to 0.819; on the ring the heavy ball also meets the same neighbours again and bounces back between them, so its velocity turns negative after about ten collisions (a cage). Diffusion is then slower than `velocity_memory` and `persistent_walk_msd` with `ρ` would say. **Refuted** as stated; the energy half of the collision picture holds, the memory half needs the rate of meeting and the recollisions.
