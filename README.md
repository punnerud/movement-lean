# Collision course → diffusion, verified in Lean 4

[![Lean build](https://github.com/punnerud/movement-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/punnerud/movement-lean/actions/workflows/lean.yml)
**Interactive explainer:** https://punnerud.github.io/movement-lean/

This repository starts from a sailor's rule of thumb:

> *If another boat stays still in your windscreen while it grows larger, you are on a collision course.*

It then follows the idea down to the molecular scale (billiard-ball collisions, spinning molecules, diffusion), on to the heat equation, and across to quantum mechanics (the Schrödinger equation, Bohr's electron orbits, and a test of whether spin can be a circulation at light speed). Each step is proved formally in [Lean 4](https://lean-lang.org/) with [Mathlib](https://github.com/leanprover-community/mathlib4).

The proofs are in [`Movement/`](Movement): [`Basic.lean`](Movement/Basic.lean) (sections 1–3), [`Heat.lean`](Movement/Heat.lean) (4), [`Quantum.lean`](Movement/Quantum.lean) (5) [`Bohr.lean`](Movement/Bohr.lean) (6), [`Spin.lean`](Movement/Spin.lean) (7), [`Rotation4D.lean`](Movement/Rotation4D.lean) (8), [`Waveguide.lean`](Movement/Waveguide.lean) (9) [`Atoms.lean`](Movement/Atoms.lean) (10), [`Forces.lean`](Movement/Forces.lean) (11), [`Spectrum.lean`](Movement/Spectrum.lean) (12) and [`Thermal.lean`](Movement/Thermal.lean) (2c, and the oscillator, transport and superconductor theorems used in 10) and [`Reversible.lean`](Movement/Reversible.lean) (13). There is no `sorry`, and every theorem depends only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

---


Hypotheses raised along the way, with their tests and outcomes, are listed in [HYPOTHESES.md](HYPOTHESES.md).

## 1. Constant bearing, decreasing range ⇔ collision

![Constant bearing vs drifting bearing](img/cbdr.svg)

Let the other object's position relative to you be `r(t) = r₀ + t·v`. This works in any real normed vector space, so 2D, 3D or more.

| Theorem | Statement |
|---|---|
| `cbdr_collision` | If `v = −c·r₀` with `c > 0`, the object stays in the same direction, the range shrinks, and `r(1/c) = 0`. |
| `collision_implies_cbdr` | Conversely, if `r(t₀) = 0` for some `t₀ > 0`, the bearing was constant and the range strictly decreasing until impact. |
| `no_collision_of_not_parallel` | If `v` is not parallel to `r₀`, so the bearing drifts, then `r(t) ≠ 0` for every `t`. |
| `same_velocity_keeps_distance` | Zero relative velocity means constant range (travelling in formation). |

There is one practical caveat. "Stays still in view" means still *relative to the vehicle* (window frame, bow), while holding a straight course, not relative to where your eyes happen to point.

## 2. Billiard balls: equal masses exchange energy best

![Energy transfer vs mass ratio](img/elastic.svg)

| Theorem | Statement |
|---|---|
| `elastic_formulas` | The 1D elastic collision formulas follow from conservation of momentum and energy alone. |
| `equal_masses_swap` | Equal masses swap velocities (Newton's cradle). |
| `energy_transfer_fraction` | The fraction of energy given to a ball at rest is `4m₁m₂ / (m₁+m₂)²`. |
| `transfer_le_one` | That fraction is ≤ 1, with equality **iff `m₁ = m₂`**. |

## 2b. Molecules that can spin: the *effective* mass is what matters

![Off-centre hit on a rotating body](img/rotation.svg)

A point mass `m₁` hits a body with mass `m₂` and moment of inertia `I` at lever arm `b`. Linear momentum, angular momentum and total kinetic energy (translational plus rotational) are conserved.

| Theorem | Statement |
|---|---|
| `rot_formula` | The outcome is exactly an ordinary 1D collision with `m₂` replaced by the **effective mass** `M = m₂I / (I + m₂b²)`. |
| `effMass_le` | `M ≤ m₂`, with equality iff `b = 0` (a central hit). A body that can spin *feels lighter*. |
| `rot_energy_transfer` | The energy transferred is `4m₁M / (m₁+M)²`, which is maximal when `m₁` matches the **effective** mass, not the real one. |
| `rot_share` | The share of the transferred energy that goes into rotation is `m₂b² / (I + m₂b²)`. |

## 2c. Collisions carry energy from hot to cold

Sections 2 and 2b say how much energy one collision can move. [`Thermal.lean`](Movement/Thermal.lean) adds which way it moves, which is the step from collisions to temperature:

| Theorem | Statement |
|---|---|
| `collision_energy_flow` | In one collision, ball 1 gains `k·(E₂ − E₁)` plus a cross term in `u₁u₂`, with `k = 4m₁m₂/(m₁+m₂)²` the transfer fraction of section 2. |
| `mean_energy_flow`, `energy_flows_hot_to_cold` | Over many collisions with uncorrelated velocities the cross term vanishes: energy flows to the kind with less of it, and nothing flows exactly when the mean energies are equal. |
| `energy_gap_factor` | Each round multiplies the difference of the mean energies by `1 − 2k`, which is smaller than 1 in size unless the masses are equal. |
| `sudden_hit_split`, `vib_share` | A sudden hit on one atom of a molecule A–B puts the share `m_B/(m_A+m_B)` into vibration: the companion of `rot_share`. |

Equal mean energy for every kind of motion is what the heat capacities in section 10 count. [`analyzer/collisions.py`](analyzer/collisions.py) tries it on numbers: 200 000 balls of each of two kinds on a line, all starting with one speed, colliding in random pairs.

| Masses | Energy gained in the first round: simulation, formula | Difference per round: simulation, `1 − 2k` | Mean energies at the end | Kurtosis at the end (Gaussian: 3) |
|---|---|---|---|---|
| 1 and 4 | −1.273, −1.280 | −0.273, −0.280 | 2.001 and 1.999 | 2.99 and 3.00 |
| 1 and 40 | −0.186, −0.190 | 0.814, 0.810 | 1.988 and 2.012 | 3.01 and 3.00 |
| 4 and 131 | +0.466, +0.460 | 0.767, 0.770 | 2.985 and 3.015 | 3.00 and 3.00 |
| 1 and 1 | −2.000, −2.000 | −1.000, −1.000 | 3.000 and 1.000: never shared | 1.00 and 1.00 |

Unequal masses end with equal energies and Gaussian velocities, starting from a distribution that was neither. Equal masses on a line never do: they swap velocities, so the two kinds trade their energies back and forth for ever (`energy_gap_factor` has the factor −1 exactly there). The small differences between simulation and formula are the cross term, which is zero only on average. What is still not proved is that the velocities *stay* uncorrelated, which is the assumption the whole argument rests on.

## 3. Diffusion: collisions turn ballistic motion into √n spreading

![Random walk](img/diffusion.svg)

Each collision randomises the direction. The simplest model of this is a ±1 random walk.

| Theorem | Statement |
|---|---|
| `length_positions` | There are `2ⁿ` paths of length `n`. |
| `sum_positions` | The mean displacement is 0. |
| `sum_sq_positions` | The squared displacement summed over all paths is `n·2ⁿ`. |
| `mean_sq_displacement` | The **mean squared displacement is exactly `n`**, so the RMS spread is `√n`. |
| `sum_fourth_positions`, `kurtosis_positions` | The fourth moment is `(3n² − 2n)·2ⁿ`, so the kurtosis is `3 − 2/n`: it tends to 3, the Gaussian value. |
| `walk_mode` | Summed over all paths, `cos(kx)` gives `2ⁿ cosⁿ k`: each step multiplies a Fourier mode by `cos k`. |

`python3 analyzer/collisions.py walk` checks both against the exact binomial counts and against 400 000 simulated paths (kurtosis 2.9972 against 2.9980 at `n = 1000`).

**Where the random walk comes from.** [`Thermal.lean`](Movement/Thermal.lean) connects section 2c to this section. A heavy ball (mass `M`) hit by light ones (`m`) with uncorrelated velocities keeps the fraction `ρ = (M − m)/(M + m)` of its velocity per collision (`velocity_memory`); its velocity spread settles where `V = ρ²V + σ²` (`stationary_variance`), at the temperature of the gas; and steps correlated as `ρ^|i−j|` give the mean squared distance `n(1+ρ)/(1−ρ) − 2ρ(1−ρⁿ)/(1−ρ)²` (`persistent_walk_msd`). So the motion is still diffusion, growing like `n`, but `(1+ρ)/(1−ρ) = M/m` times faster than independent steps of the same size. `python3 analyzer/collisions.py heavy` tests the chain with one ball of mass 20 among balls of mass 1:

| | Simulation | Formula |
|---|---|---|
| velocity kept per collision | 0.9017 | (M − m)/(M + m) = 0.9048 |
| `⟨V²⟩` after settling | 0.0505 | equal energy: T/M = 0.0500 |
| mean squared distance after 1000 collisions | 996 | 990 |
| the same over `n⟨V²⟩` after 1000 collisions | 19.9 | tends to M/m = 20 |

The step from deterministic collisions to uncorrelated velocities is still assumed (the light balls are drawn fresh each time); everything after it is proved.

Without collisions a particle moves ballistically and its distance grows like `n`. Collisions *slow* spreading down to `√n`, and that is diffusion. The diffusion coefficient scales roughly as `D ≈ ⅓ · speed · mean free path`, so light, fast gas molecules diffuse faster (Graham's law). In liquids, size and viscosity dominate instead (Stokes–Einstein, `D = kT / 6πηr`).

## 4. From the random walk to the heat equation

![Random walk probabilities and the heat kernel](img/heat.svg)

| Theorem | Statement |
|---|---|
| `master_equation` | The number of paths ending at `x` satisfies `N(n+1, x) = N(n, x−1) + N(n, x+1)`. |
| `discrete_heat` | So the probabilities obey a discrete heat equation: `p(n+1,x) − p(n,x) = ½·[p(n,x+1) − 2p(n,x) + p(n,x−1)]`. |
| `diffusive_scaling` | With grid spacing `h` and time step `τ` this is a finite-difference heat equation with **`D = h²/2τ`**. |
| `einstein_relation` | Mean squared displacement `n·h² = 2Dt`. |
| `second_difference_tendsto` | The discrete Laplacian converges: `(f(x+h) − 2f(x) + f(x−h))/h² → f''(x)` as `h → 0`. |
| `heatKernel_dt`, `heatKernel_dxx`, `heatKernel_solves` | The Gaussian `exp(−x²/4Dt)/√t` solves **`∂ₜu = D ∂ₓₓu`**. |
| `cos_scaled_limit`, `walk_mode_tendsto` | With `n` steps of length `1/√n`, every Fourier mode of the walk converges: `cosⁿ(k/√n) → exp(−k²/2)`, which is the damping the heat equation gives the same mode. |

## 5. From diffusion to quantum mechanics

![Heat mode vs Schrödinger mode](img/quantum.svg)

The free Schrödinger equation `iħ ∂ₜψ = −(ħ²/2m) ∂ₓₓψ` is the heat equation with an **imaginary diffusion coefficient** `D = iħ/2m`, or equivalently the heat equation run in imaginary time (a Wick rotation).

| Theorem | Statement |
|---|---|
| `mode_solves` | The Fourier mode `exp(−ck²t)·exp(ikx)` solves `∂ₜu = c ∂ₓₓu` for any **complex** `c`. |
| `schrodinger_mode` | With `c = iħ/2m` that is exactly the Schrödinger equation. |
| `norm_heat_mode` | A heat mode has size `exp(−Dk²t)`: it decays, and information is lost. |
| `norm_schrodinger_mode` | A Schrödinger mode has norm exactly 1 for all time: only its phase rotates. |
| `wick_rotation`, `heat_to_schrodinger` | Any heat-equation solution that extends to complex time `s` gives a Schrödinger solution `ψ(t,x) = φ(it,x)`. |

So the same equation describes both, and the single factor `i` is the difference between irreversible spreading and reversible wave motion.

## 6. Why electron orbits come in fixed sizes (Bohr model)

![Bohr orbits](img/bohr.svg)

| Theorem | Statement |
|---|---|
| `orbit_speed` | Classical force balance alone: `v² = K/(m r)`. Closer orbits are faster, and every radius is allowed. |
| `bohr_orbit` | Add `m v r = nħ` and the orbit is fixed: `v = K/nħ`, `r = (nħ)²/(mK)`, `E = −mK²/(2(nħ)²)`. |
| `bohr_levels` | `Eₙ = E₁/n²`. |
| `bohr_speed_fraction` | `v = c·α/n` with `α = K/ħc ≈ 1/137`, so the ground-state electron moves at about 0.7 % of light speed. |
| `ellipse_energy_and_momentum` | Ellipses instead of circles: from the nearest and farthest points alone, `E = −K/(rp + ra)`. The energy depends only on the length of the ellipse, not on how flat it is. |
| `sommerfeld_orbit` | Sommerfeld's rule: quantise the angular momentum (`L = kħ`) and the in-and-out motion (`nᵣ`). With `n = nᵣ + k` the energy is Bohr's `Eₙ`, and the shape is `1 − ecc² = (k/n)²`. Level `n` holds one circle and `n − 1` ellipses of the same energy. |
| `sommerfeld_axis_ratio` | The short and long half-axes are in the ratio `k/n`. |

`sommerfeld_orbit` takes the radial action integral of a Kepler ellipse, `∮ p_r dr = 2π(√(mKa) − L)`, as given and proves what follows from it.

The Bohr model is a historical stepping stone. It gives the correct hydrogen energies, but real electrons are standing waves described by the Schrödinger equation, not dots on orbits.

## 7. Is spin a circulation at the speed of light? (an interpretation, tested)

![Helix model and the magnetic moment test](img/spin.svg)

> **This section tests an idea. It is not established physics.** Lean checks that the algebra is right, not that electrons behave this way.

The idea: the electron's spin `ħ/2` is the angular momentum of something circulating, and the circulation speed `u` combines with the forward speed `v` so the total is always `c`.

| Theorem | Statement |
|---|---|
| `spinning_sphere_speed`, `spinning_sphere_exceeds_c` | A spinning ball of classical-electron-radius size needs surface speed `(5/4)·c/α ≈ 171c`. Ruled out. |
| `zitter_radius` | Circulation at exactly `c` forces radius `ħ/2mc` and angular frequency `2mc²/ħ`: the *Zitterbewegung* scale of the Dirac equation. |
| `helix_speed` | `v² + u² = c²` gives `u = c·√(1 − v²/c²)`, the relativistic time-dilation factor. |
| `hydrogen_circulation` | In hydrogen (`v = αc`) the circulation would run at `c·√(1 − α²) ≈ 0.99997c`. |
| `classical_g_factor` | Any point charge on a circle has `μ = (e/2m)·L`, whatever its speed and radius (g = 1). |
| `zitter_moment` | So spin `ħ/2` gives exactly **half** a Bohr magneton. |
| `no_radius_gives_both`, `no_orbit_gives_both` | **No-go:** no radius and no speed give both spin `ħ/2` and a moment of one Bohr magneton. |

### Against measurements

Numbers from `python3 tools/spin_numbers.py` (CODATA constants).

| Quantity | Model | Measured / established | Verdict |
|---|---|---|---|
| Spin | `ħ/2` | `ħ/2` | input, not a test |
| Circulation radius | 1.93 × 10⁻¹³ m | Compton scale 3.86 × 10⁻¹³ m, where Dirac theory smears the electron (Darwin term, 7.2 × 10⁻⁴ eV in hydrogen 1s) | right order of magnitude |
| Circulation frequency | 2.47 × 10²⁰ Hz | equals the Zitterbewegung frequency of the Dirac equation | matches theory; never observed directly |
| Slow-down when moving | `√(1 − v²/c²)` | time dilation, measured to high precision | matches |
| **Magnetic moment** | 0.500 μ_B | 1.00116 μ_B | **wrong by a factor 2** |
| **Size in collisions** | ~10⁻¹³ m | point-like below ~10⁻¹⁸ m | **~200 000 × too large**, if the circle is a physical extent |
| **360° rotation** | returns to start | spin-½ needs 720° (neutron interferometry) | **not reproducible** by a classical path |

**Conclusion.** A point particle on a helix cannot be the whole story: the factor 2 is a theorem, not a tuning problem. What does survive is the weaker statement that spin is a circulation at the Compton scale, but of the *wave field*, not of a point on a path. That reading (Ohanian, "What is spin?", 1986) reproduces both the spin and g = 2 within standard Dirac theory.

### Tested on hydrogen with the walkers

`python3 analyzer/electron_picture.py` puts the picture against 240 000 walker positions sampled from hydrogen's ground state:

| Question | Walkers | Exact | What the picture says |
|---|---|---|---|
| Where is the electron? Mean distance, spread (bohr) | 1.4963, 0.8638 | 1.5, 0.866 | an exact orbit: 1 and 0 |
| Share of walkers within ±10 % of the Bohr radius | 0.108 | | an exact orbit: 1 |
| Speed `v_rms`, from `⟨1/r⟩` | 1.0023 αc | αc | circulation `u = c√(1 − v²/c²)` = 0.99997c: consistent, but not a test |
| Density at the nucleus (from the walkers within 0.15 bohr) | 0.321 ± 0.011 | 1/π = 0.318 | input to the next row |

The electron is a cloud, not an orbit. The picture's one sharp prediction is the smearing of the charge. A circulation at `c` with spin `ħ/2` has radius `ħ/2mc` (`zitter_radius`), and a circle in a random plane smears the charge by `⟨δr²⟩ = r²`. The Dirac equation, whose levels agree with the measured spectrum, needs three times that (`circle_at_c_darwin_third`); to give it, the circulation would have to run at `c/√3` (`darwin_needs_slower_circulation`). With the walkers' density at the nucleus, the circle at `c` raises the 2s level by 7.4 GHz where Dirac's smearing gives 22.1 GHz. 2S₁/₂ would then lie about 14 700 MHz below 2P₁/₂, while the measured interval is 909.87 MHz (2S₁/₂ f=0 to 2P₁/₂ f=1, Bezginov et al., Science 365, 1007 (2019); the number is taken from the York thesis of that work), with 2S₁/₂ above, and is accounted for by quantum electrodynamics. So the smearing, like the magnetic moment, comes out wrong by a fixed factor: 3 here, 2 there.

**Where the factor 3 comes from, and what the literature has.** The quantum spin has `S² = s(s+1)ħ² = 3(ħ/2)²`: its length is `√3` times its projection `ħ/2`. A circle at `c` that carries the full length has radius `√3·ħ/2mc` and gives the Darwin term exactly (`circle_at_c_full_spin_darwin`); the factor 3 is `s(s+1)/s²`. The factor 2 of the magnetic moment stays. A literature search found the pieces but not this statement:

- The mean square jitter that the Darwin term corresponds to, `(3/4)(ħ/mc)² = 3(ħ/2mc)²`, is standard: the smearing heuristic with `⟨δr²⟩ = (ħ/mc)²` gives 4/3 of the true term (Wikipedia, *Fine structure*; the fermi.ai page on the Darwin term gives the `(3/4)(ħ/mc)²` from the Foldy–Wouthuysen expansion).
- J. H. Wilson states it directly (*The c-α Non Exclusion Principle and the vastly different internal electron and muon center of charge vacuum fluctuation geometry*, PhilArchive WILTCN-2, read from the Internet Archive copy): Sakurai's classical smearing argument gives 1/6 instead of 1/8, but "if one inserts the Dirac Equation's intrinsic coordinates, where (ΔR_CoC)² = 3ħ²/4m²c²", the correct factor 1/8 is obtained. That is a radius `√3·ħ/2mc`, our `3(ħ/2mc)²`, and he attributes it to the Dirac equation's internal coordinates. He also notes that with classical Bohr orbits there would be no Darwin term.
- Hestenes (arXiv:1910.11085) says only that the nucleus "sits inside the zitter circle", an analog of the Darwin term, without a coefficient.
- The 2025 review of zitter models (Fleury and Rousselle, Symmetry 17, 360, read from the Internet Archive copy) does not mention the Darwin term at all. It judges the models by frequency, spin `ħ/2`, magnetic moment and g-factor, and finds g = −1 instead of −2 in a model of the kind tested here: our factor 2.

So the radius `√3·ħ/2mc` and the exact Darwin term are known (Wilson). What we did not find stated is the reading of the `√3` as the length of the spin, `√(s(s+1))ħ` against its projection `ħ/2`, nor the statement that the usual circle (radius `ħ/2mc`, angular momentum `ħ/2`) gives exactly a third. Both are small steps from what is known, and `√3` is also the familiar size `√3·c` of the Dirac velocity operator, so this is a way of saying something known, not new physics.

**The spin reading does not generalise.** Khriplovich, Milstein and Sen'kov (arXiv:atom-ph/9607005, read in full) derive the contact (Darwin) term for a particle of any spin `I` and gyromagnetic factor `g`: it is proportional to `(g − 1)·I(1 + ζ)`, with `ζ = 1/(4I)` for half-integer spin and 0 for integer spin. They conclude that the Darwin term "is of the same nature as the spin-orbit interaction" and "is not directly related to the so-called Zitterbewegung". For spin ½ and `g = 2` their factor is `3/4 = s(s+1)`, which is why the `√3` reading works there; for spin 3/2 it gives `7/4` against `s(s+1) = 15/4`, and for spin 1 it gives `1` against `2`. So `s(s+1)` is a coincidence of spin ½, not the rule. Their factor `(g − 1)` also links the two failures of the circle: a circulating point charge has `g = 1` (`classical_g_factor`), and with `g = 1` the contact term vanishes altogether. The factor 3 of the smearing picture and the factor 2 of the magnetic moment are then not two separate defects but one.

What survives is the part about waves: a wave can run faster than `c` while nothing measurable does (`phase_gt_c`, `group_lt_c`, `group_times_phase` in section 9), and the split `v² + u² = c²` is the relativistic time dilation (`helix_speed`). These are statements about the wave, and they hold; the picture of a point that circulates and also holds an exact orbit does not.

## 8. Can every part of a spinning thing move at the same speed?

![Ball, ring and 4D rotation](img/rotation4d.svg)

Section 7 asked for everything to move at `c`. A spinning ball cannot do that: its poles stand still. Two geometries can.

| Theorem | Statement |
|---|---|
| `rigid_rotation_has_pole` | Any rigid rotation in 3D leaves a point of the unit sphere at rest (`w × p = 0` for `p = w/|w|`). |
| `rotation_speed_sq` | Speed is `|ω|` times the distance from the axis: fastest at the equator, zero on the axis. |
| `ring_speed` | On a **ring**, every point has the same speed `|ω|ρ`. |
| `isoclinic_velocity`, `isoclinic_speed` | In **four dimensions** (`ℂ² = ℝ⁴`), the rotation `z ↦ e^{iωt}z` moves every point of the unit 3-sphere at the same speed `|ω|`. No poles. |
| `isoclinic_stays_on_sphere` | That rotation keeps every point on the sphere. |
| `spinor_full_turn`, `spinor_double_turn` | A spin-½ state picks up the phase `e^{iθ/2}`: a 360° turn gives `−1`, and only 720° gives `+1`. |

The 3-sphere is exactly where spin-½ states live, which is why the 720° rule from section 7 appears here. The mathematics is standard; reading it as a literal motion of the electron remains an interpretation. The general statement behind `rigid_rotation_has_pole`, that *no* smooth flow on a sphere avoids a standstill (the hairy ball theorem), is not proved here.

## 9. Waveguides and spacetime: slower than `c`, yet always `c`

![Waveguide zigzag and dispersion](img/waveguide.svg)

Sections 7 and 8 explored "the total speed is always `c`" as an interpretation. Here are the two places where that statement is **established physics**.

**Waveguide.** Light between two mirrors zigzags at `c`, so it advances along the guide more slowly. Its dispersion relation is `ω² = ω_c² + c²k²`.

| Theorem | Statement |
|---|---|
| `waveguide_zigzag` | Forward speed `c²k/ω` and sideways speed `c·ω_c/ω` combine to exactly `c`. |
| `group_lt_c`, `phase_gt_c` | A pulse travels slower than `c`; the crests travel faster (and carry no signal). |
| `group_times_phase` | Group velocity × phase velocity = `c²`. |
| `group_velocity_deriv` | The group velocity is the derivative `dω/dk` of `√(ω_c² + c²k²)`. |
| `no_cutoff_speed` | Without a cutoff the pulse travels at exactly `c`. |
| `waveguide_mass` | With `E = ħω`, `p = ħk`, `m = ħω_c/c²` the dispersion relation **is** `E² = (mc²)² + (pc)²`: the cutoff acts as mass. |

**Spacetime.**

| Theorem | Statement |
|---|---|
| `spacetime_speed` | Speed through space `v` and speed through time `c·√(1 − v²/c²)` combine to `c`. |
| `four_velocity_norm` | The four-velocity has length `c`: `(γc)² − (γv)² = c²`. |
| `energy_momentum` | `E = γmc²`, `p = γmv` give `E² = (mc²)² + (pc)²`. |
| `particle_velocity` | A particle's velocity is `pc²/E`, exactly like the waveguide's `c²k/ω`. |
| `zitter_is_twice_compton` | The cutoff frequency matching the electron's mass is `mc²/ħ`; the Zitterbewegung frequency of section 7 is twice that. |

So a massive particle and light trapped in a waveguide obey the same equations. Light slowed in glass is a different effect: there the slowdown comes from interference with waves re-radiated by the material's electrons, which is not formalised here.

## 10. Testing the formulas on real atoms and molecules

Lean proves that a formula follows from a model. It cannot say whether the model matches nature. The **analyzer** does that part: it evaluates the proved formulas, and numerical quantum mechanics for several electrons, and compares the results with reference data.

```bash
pip install numpy scipy                # numpy is required for the numerical part, scipy only speeds it up
python3 analyzer/analyze.py            # print all comparisons
python3 analyzer/analyze.py --check    # exit 1 if any row leaves its expected band (run in CI)
```

Full table: [`analyzer/REPORT.md`](analyzer/REPORT.md), or [on the website](https://punnerud.github.io/movement-lean/analyzer.html).

### Simple models (formulas proved in Lean)

| What | Lean theorem | Typical error | Verdict |
|---|---|---|---|
| Ionization energy of one-electron ions, H to C⁵⁺ | `bohr_orbit`, `hydrogenlike_energy` | 0.001 % to 0.04 % | matches |
| Balmer lines of hydrogen | `rydberg_formula` | 0.001 % | matches |
| Helium ground state, screening `ζ = Z − 5/16` | `helium_variational` | 1.9 % | matches roughly |
| Rotational constant of D₂, HD and DCl from the lighter isotope | `reduced_mass_inertia`, `isotope_rotational_constant` | 0.005 % to 0.02 % | matches |
| CO rotational line (rigid rotor) | `rotor_spacing` | 0.5 % | matches |
| Heat capacity of He, Ar, H₂, N₂, O₂, CO | `heat_capacity_ratio` | below 1 % | matches |
| Speed of sound in air and helium | `gamma_values` | 0.01 % to 0.05 % | matches |
| Helium as two independent Bohr electrons | `hydrogenlike_energy`, `repulsion_raises_energy` | 38 % | **fails**, on the proved side (a lower bound): no electron repulsion. With screening 1.9 %, with Hylleraas 0.002 % |
| Lithium's outer electron outside a fixed inner pair: as a cloud; kept orthogonal to it; with exchange (no fitted number) | `screening_bracket`, `helium_variational` | 12 %, 5.4 %, 0.8 % | matches: each step adds one named piece of physics |
| Lithium's outer electron, with or without screening | `hydrogenlike_energy`, `screening_bracket` | 37 % to 468 % | **fails**: these are the two ends of a proved bracket. Full CI gives 0.09 % |
| Heat capacity of Cl₂ and CO₂ | `heat_capacity_ratio`, `gamma_vibration_bracket` | 14 % to 22 % | **fails**, at the lower end of a proved bracket: vibrations are active. With quantised vibration 0.5 % and 0.05 % |
| Heat capacity of Cl₂ from a sum over its measured vibration–rotation levels; for the natural isotope mixture | `einstein_function_le_one` | 0.11 %, 0.01 % | matches |

**The three failures fail in a proved direction.** The simple models at the bottom of the table cannot give the measured number, but Lean proves on which side of it they must land, and the analyzer checks that the measurement lies inside each bracket:

| Model that fails | What Lean proves | Bracket | Measured |
|---|---|---|---|
| Helium as two independent electrons | `repulsion_raises_energy`: leaving out a repulsion gives a lower bound. `helium_bracket`: it lies below the variational upper bound by `(5/8)Z − 25/256`. | −108.8 to −77.5 eV | −79.0 eV |
| Lithium's outer electron | `screening_bracket`: an effective charge between 1 (full screening) and 3 (none) gives an energy between the two Bohr values. | 3.40 to 30.6 eV | 5.39 eV |
| Heat capacity of Cl₂ and CO₂ | `einstein_function_le_one`, `quantum_vibration_below_equipartition`: a quantised vibration holds between nothing and its classical share. `gamma_vibration_bracket`: so `γ` lies between the values with all vibrations active and with none. | Cl₂: 3.5 R to 4.5 R; CO₂: 3.5 R to 7.5 R | 4.08 R; 4.47 R |

The simple models can be taken further without leaving one-electron equations and sums over levels. For lithium, three steps, each one radial equation with no fitted number: the inner pair as a charge cloud (4.76 eV, −12 %), the outer electron kept orthogonal to the inner orbital because two electrons of the same spin cannot share a state (5.10 eV, −5.4 %), and exchange with the inner electron of the same spin (5.35 eV, −0.8 %; measured 5.39). For Cl₂ the harmonic vibration is replaced by a direct sum over the measured vibration–rotation levels (−0.50 % becomes −0.11 %), and then by the natural mixture of ³⁵Cl and ³⁷Cl (−0.01 %). One caution: the tabulated heat capacity of a gas is itself computed from spectroscopic levels, so the last agreement shows that our sum is done correctly more than it tests nature.

Two limits should be stated. For lithium the theorem takes the effective charge as given: that the inner electrons screen between nothing and everything is physics (the field of a spherical shell), not something proved here. And the collision theorems of sections 2 and 2b cannot close the heat-capacity gap. They are what gives each motion an equal share, which is the model that fails: a classical collision would hand a vibration its full `kT`. The quantum of vibration is what stops it, and that enters as an assumption (the energy levels), not as a consequence of collisions. Where each number actually lands inside its bracket is computed further down (variational helium, full CI for lithium, Einstein's function for the vibrations).

### Numerical quantum mechanics for several electrons

[`analyzer/quantum.py`](analyzer/quantum.py) solves the non-relativistic Schrödinger equation numerically (numpy; about one minute, faster integrals if scipy is installed):

| System | Method | Error against reference |
|---|---|---|
| He, total energy | Hartree–Fock (each electron in the average field of the other) | 1.45 % |
| He, total energy | full configuration interaction, spherical orbitals only | 0.85 % |
| He, total energy | Hylleraas (the distance between the electrons is in the wavefunction) | 0.002 % |
| Li, ionization energy | Hartree–Fock, `E(Li⁺) − E(Li)` | 0.9 % |
| Li, ionization energy | full configuration interaction with s and p orbitals | 0.14 % |
| Li, ionization energy | full configuration interaction with s, p and d orbitals | 0.09 % |
| Be, ionization energy | Hartree–Fock | 14 %, **fails**: strong 2s–2p correlation |
| Be, ionization energy | full configuration interaction with s and p orbitals | 0.43 % |
| Be, ionization energy | + d orbitals for the two outer electrons (composite) | 0.25 % |
| Be, ionization energy | full configuration interaction, all four electrons, s, p and d (549 081 determinants, precomputed) | 0.18 % |
| Be, ionization energy | the same with f orbitals (1 071 225 determinants, precomputed) | 0.15 % |
| H⁻, electron affinity | Hartree–Fock | negative, **fails**: predicts that the ion does not exist |
| H⁻, electron affinity | full configuration interaction, spherical orbitals only | 48 %, **fails**: bound, but only half the binding |
| H⁻, electron affinity | Hylleraas | 0.07 % |
| H₂, bond length | full configuration interaction, minimum of the computed curve | 0.06 % |
| H₂, vibration frequency | curvature of the computed curve | 0.04 % |
| H₂, rotational constant | rigid rotor at the computed bond length | 0.12 % |
| H₂, binding energy | full configuration interaction | 1.1 % |

H⁻ (a proton with two electrons) shows what the force between the electrons does for stability. In the average field of the other electron, the second electron is not bound at all. The ion exists only because the two electrons actively stay away from each other, and `--check` asserts both facts.

The H₂ rows use no measured property of the molecule: only the electron and proton masses and charges go in.

The methods themselves are not formalised. Lean covers the principle behind them, `rayleigh_ritz_bound`: the energy of any trial state is at least the true ground-state energy, so every number above is an upper bound. The analyzer checks the resulting ordering (Hartree–Fock ≥ CI ≥ Hylleraas ≥ exact) on every run, and compares the code against published benchmark energies.

### Two kinds of bond: shared and transferred electrons

![Energy curves of H2 and NaCl](img/bond.svg)

**H₂ (shared electrons).** The computed curve has a minimum at the bond length, rises steeply when the nuclei are pushed together, and levels off when they are pulled apart: beyond about 3 Å the molecule is two free atoms. It follows published benchmark energies to 1.3 % to 4.3 % between 0.5 Å and 2.1 Å. Forcing both electrons to stay in one shared orbital (Hartree–Fock) gives a curve that keeps rising, 6 eV too high at large distance, because half of the time it puts both electrons on the same atom.

**H₂ with equal spins.** The bond exists only when the two spins are opposite. With equal spins the pair function is antisymmetric, so the electrons are never at the same point and cannot gather between the nuclei. The same code then gives a curve that repels at every distance: 5.9 eV above two free atoms at the bond length, which is 10.6 eV above the bonded state. The difference is electrostatic energy selected by the Pauli principle; the direct magnetic force between the two spins is about 10⁵ times smaller. It follows the Kołos–Wolniewicz benchmark to 0.4 % to 2.8 % between 0.74 Å and 1.6 Å. `--check` asserts that this curve stays above two free atoms from 0.64 Å to 3.2 Å; at shorter distances other equal-spin states come close and are not tracked.

**NaCl (transferred electron).** Here the picture of two opposite charges works, as in a capacitor, but with point charges the energy follows `−e²/r` rather than growing linearly:

| NaCl | Model | Error |
|---|---|---|
| Binding energy | two point charges at the bond length | +7.5 %, **fails** |
| Binding energy | + short-range repulsion | −10.0 %, **fails** |
| Binding energy | + polarization of the ions | −3.9 % |
| Dipole moment | two point charges | +26 %, **fails** |
| Dipole moment | + polarization of the ions | −13 % |

The first row is closer than the second only because two omissions cancel. The ionic curve crosses the energy of two neutral atoms at about 9.4 Å: further out it is cheaper for the electron to jump back. The ionic model above is partly empirical: it takes the bond length and vibration frequency from measurement.

**NaCl with nothing borrowed.** `nacl_hf.py` solves Hartree–Fock for all 28 electrons at seven distances; the only inputs are the nuclear charges. Bond length, vibration frequency, dipole moment and binding energy are read off the computed curve:

| Quantity | Hartree–Fock, nothing measured | Error |
|---|---|---|
| Bond length | 2.399 Å | +1.6 % |
| Vibration wavenumber | 353 cm⁻¹ | −3.2 % |
| Dipole moment | 9.63 D (9.47 D at the measured bond length) | +7.4 % (+5.5 %) |
| Energy to separate into ions Na⁺ + Cl⁻ | 5.54 eV | −4.2 % |
| Binding energy to neutral atoms | 3.02 eV | −29 %, **fails** |
| Electron affinity of Cl | 2.44 eV (measured 3.61) | −33 %, **fails** |
| Electron affinity of Cl, outer electrons by full CI | 3.16 eV | −13 %, **fails** |
| Binding energy with that correlation in Cl and Cl⁻ | 3.74 eV | −12 %, **fails** |
| Electron affinity of Cl, 44 orbitals, 2 million selected determinants | 3.48 eV | −3.6 % |
| Binding energy with that correlation | 4.07 eV | −4.4 % |
| Binding energy with measured ionization energy and affinity | 4.01 eV | −5.7 % |

The molecule itself comes out well: geometry, stiffness and charge distribution within a few percent, and the code agrees with published large-basis Hartree–Fock to 0.14 % in bond length. The binding energy to neutral atoms fails for one identifiable reason: Hartree–Fock cannot hold the extra electron on chlorine. `cl_affinity.py` treats the seven or eight outer electrons of Cl and Cl⁻ by full CI with the inner ten frozen (20 orbitals, 23 million determinants), which closes over half the gap. Going from one d shell to two changed the result by only 0.003 eV, so the rest does not come from more d functions. It comes from f functions and more s, p and d functions together: with 44 orbitals full CI is out of reach (about 18 billion determinants), and the determinant mesh described below reaches 3.48 eV with 2 million of them. That brings the binding energy with nothing measured to −4.4 %. Each of the two energies is an upper bound, their difference is not, and the value was still rising slowly with the size of the list (3.47 eV at 0.8 million determinants, 3.48 at 1.6 million). The last row shows what the molecule part alone achieves when the two atomic numbers are taken from measurement.

This is also the one place where measurement uncertainty matters: the binding energy of NaCl is only known to about 2 % (4.23 ± 0.09 eV), so the final 3.9 % is within twice that uncertainty.

### Solving in steps: the route-planner idea

Full CI counts every way of placing the electrons in the orbitals. For chlorine's eight outer electrons that is 23 million arrangements in 20 orbitals and about 18 billion in 44, most of which contribute almost nothing. `quantum.iterative_ci` does not compute them all. It solves the problem in a small set, ranks the arrangements just outside that set by how strongly the current answer couples to them, adds the best ones, and solves again starting from the previous answer. Every step gives an upper bound on the energy, the bounds only go down, and if everything is eventually added the result is exactly full CI (checked in the code against the direct full-CI solver).

The idea is borrowed from route planning. In the [MPEE](https://github.com/punnerud/mpee) routing engine, the [matrix broker](https://github.com/punnerud/mpee/blob/main/crates/brooom/docs/matrix-broker.md) never fills in the whole N × N travel-time table: it obtains the thin skeleton of cells the optimizer actually reads, derives the rest, and reuses what it already knows on the next solve. Its [gateway index](https://github.com/punnerud/mpee/blob/main/docs/matcodec-gateway-index.md) rests on the fact that traffic between two regions passes through a few roads. The same two observations hold for electrons:

| Route planning (MPEE) | Electrons (here) |
|---|---|
| Buy only the cells of the N × N matrix that the solver reads | Keep only the electron arrangements that carry weight |
| Rank candidate cells by a cheap prior before paying for them | Rank candidate arrangements by their coupling to the current answer |
| A warm cache makes the next solve start from what is known | Each solve starts from the previous wavefunction |
| A few gateways connect regions | A few orbitals connect a filled shell to the empty ones |
| Minimize travel time | Minimize energy |

In quantum chemistry this family of methods is known as selected configuration interaction; the code here is a simple member of it that selects whole strings (the arrangement of the electrons of one spin) and not single determinants.

Three more steps follow the same pattern:

- **Refine where it matters.** At full size, the strings that turned out to carry the least weight are exchanged for outside strings estimated to carry more, and an exchange is kept only if the energy went down. This is how a finite-element mesh is refined where the flow is turbulent. On the 20-orbital test it gains little (0.05 millihartree of the 0.41 that separate the selection from full CI), which says the ranking during growth was already good.
- **Store a base and a residual.** The state is saved after every step, so a later run continues where the last one ended, also with a larger selection. Single and double excitations are stored as they are; for higher excitations only the difference from what the singles and doubles predict is stored. That prediction is the coupled-cluster idea: two pairs of electrons that avoid each other independently. It accounts for 98 % of the weight of the quadruple excitations in Cl⁻, but for little of the triples and quintuples. Coefficients are written as a sign and a logarithmic magnitude, and the smallest are dropped. For 1.4 million determinants the file is 0.28 MB against 11.5 MB of raw numbers.
- **Lossy storage is safe here.** The file is only a starting point. The solver re-converges from it and regenerates what was dropped, so the loss costs iterations and never correctness. This is the role the exact base plays in MPEE's matrix codec, with the difference that there the residual restores the data bit for bit and here the solver does.

Measured on chlorine with 20 orbitals, where full CI is available: 1.4 of 23 million determinants give the electron affinity to 0.005 eV, in about one minute against seven for full CI.

**A mesh that is fine only where it needs to be.** The steps above work on a grid: every chosen spin-up arrangement paired with every chosen spin-down arrangement. Most of that grid is empty: of 25 million grid points for chlorine in 44 orbitals, 1.7 million carry a coefficient above the storage threshold. `mesh_ci.py` drops the grid. Any determinant can be in the list on its own, so an important spin-up arrangement can have thousands of partners and an unimportant one a handful. It starts from a single determinant and repeats: solve, rank the determinants outside the list by the energy each would bring, (Σ H c)² / (E − H), add the best, solve again from the previous answer. For Cl⁻ in 20 orbitals, 91 thousand determinants reach about the accuracy of the 1.44 million of the grid, and 1.5 million come within 6 microhartree of full CI (23 million). The sum of the estimated contributions of everything left out is reported next to each energy; it is an estimate from second-order perturbation theory, not a bound. The list can also be improved at fixed size (`refine` in `mesh_ci`): the determinants that carry least, c² (H − E) each, are exchanged for better ones from outside. On Cl⁻ in 20 orbitals this lowers the error by 7 to 8 % (2.87 → 2.66 millihartree at 20 thousand determinants, 0.78 → 0.72 at 80 thousand) and doubles the time, and a second round finds almost nothing: growing by the same ranking already leaves little to exchange. It is off by default. The orbitals themselves can be learned from a small run (`natural_orbitals` in `mesh_ci.py`): a pilot list is solved, the one-particle density matrix of its wavefunction is diagonalised, and the orbitals are rotated to its eigenvectors. With orbitals from a pilot of 5 thousand determinants (0.3 s), the error on Cl⁻ in 20 orbitals falls by a factor of about 3: 0.89 → 0.33 millihartree at 20 thousand determinants and 0.112 → 0.035 at 80 thousand. A larger pilot or a second round adds almost nothing.

The list is a table with a composite key (spin-up string, spin-down string) and two sorted indexes over it, and applying the Hamiltonian is a self-join on "at most two electrons moved". The inner loops are in Rust (`analyzer/cikernel`, called from Python through ctypes). The kernel does not follow a fixed plan: one measuring pass records, for every determinant, the work it took to find its partners and how many were found, and the partner lists are then remembered where that pays most, within a memory budget. On a test problem this made each application of the Hamiltonian 7 times faster with identical results. The same choice between scanning a short list and looking up generated neighbours in a long one is made per row.

**The formula for what is left out.** With the list's solution c and energy E, each outside determinant j contributes about (Σᵢ Hⱼᵢ cᵢ)² / (E − Hⱼⱼ), and the rest is the sum over j. Lean proves the idealised case (`second_order_estimate_brackets`): when the outside states are not coupled to each other, the true lowest energy lies between the list's energy and the list's energy plus this sum. Leaving states out gives too high an energy, and the estimate over-corrects. Real outside determinants are coupled to each other, so for the calculation the sum is an estimate and not a lower bound. The sum also depends on how weak a coupling is still counted: `cl_rest.py` reloads a stored state and repeats the sum for a falling threshold (10⁻⁴ down to 10⁻⁶), in partitions so memory stays bounded, until it stops changing. On a test with 800 of about 11 thousand determinants the error fell from 0.35 to 0.02 millihartree when the estimate was added. For the 44-orbital chlorine lists the sum needed a threshold of 10⁻⁷ to level off: −0.59 millihartree for Cl⁻ (216 million outside determinants) and −0.09 for Cl, which moves the electron affinity from 3.484 to 3.497 eV. The last step, from 3·10⁻⁷ to 10⁻⁷, changed it by 0.0003 eV. An earlier pair of lists of the same size, built on a poorer choice of orbitals (see below), gave 3.464 eV with a rest three times as large, and 3.496 eV with it: two different lists, the same answer once the rest is added. What remains to the measured 3.613 eV is then mostly outside this calculation: the orbital set and the frozen inner electrons.

**Which mixture of equal-energy orbitals.** The three p orbitals of a shell have the same energy, and a diagonalisation returns an arbitrary mixture of them; likewise the five d orbitals. For full CI the mixture does not matter. For a selected list it matters a great deal. `quantum.settle_shells` fixes the mixture by a rule that depends only on the orbitals (pivoted QR of their coefficients), which makes the orbitals of a shell as different from each other as they can be. On Cl⁻ in 20 orbitals the error of the mesh then falls from 2.87 to 0.89 millihartree at 20 thousand determinants and from 0.78 to 0.112 at 80 thousand, a factor of three to seven for no extra work. The 44-orbital figures use this rule; the exchange test above was measured before it and would start from a smaller error with it. The rule also makes orbitals change smoothly when the basis changes, which a stored list needs: with `nearest=True`, a problem not solved before starts from the list of the most similar one in the content store. With the d exponents of chlorine moved by 5, 25 and 50 %, the old list solved in the new integrals lies 0.6, 41 and 140 microhartree above a freshly grown list of the same size (40 thousand), and after one round of exchange 32 microhartree below it. Without the rule the old list was useless (3.9 millihartree above). At this size growing the list is cheap, so the time saved is not yet measured.

**A store addressed by content.** `content_cache.py` keys every stored result by a hash of what it depends on. Two-electron integrals are keyed by the basis itself (exponents, positions, contraction), and a list of determinants by the integrals it was grown in, so the same question finds its answer again whatever the run was called, and a changed basis can never pick up an old list. Lists in this store use a compact form built on the idea of a transform that keeps what it loses (rRETL in [mpedb](https://github.com/punnerud/mpedb)): the coefficients of each block of the list are predicted from the blocks before it, c = (Σ H c) / (E − H), and only what the prediction misses is stored. The prediction correlates 0.996 with the true coefficients, so the remainder is eleven times smaller and three quarters of it falls under the storage threshold. With the strings sorted inside each block and stored as differences, a list of 80 thousand determinants goes from 6.85 to 2.69 bytes per determinant. Reading it back costs four applications of the Hamiltonian, so a restart is slower (7 s against 1.6 s on that list) and gives the same energy.

**Larger runs, and what they cost.** The 44-orbital chlorine run (Cl⁻ −459.791578, Cl −459.663563 with 2 million determinants each, 3.48 eV) is with the orbital rule; before it the same list size gave −459.790452 and −459.663146, 3.46 eV. The whole NaCl molecule (`molecule_ci.py nacl`: the inner electrons frozen, 8 outer electrons in 64 orbitals, 1 million determinants, the atoms computed in the molecule's basis) binds by 3.99 eV against 4.25 measured (−6.2 %). N₂ the same way (10 electrons in 68 orbitals, which needs the 128-bit strings) binds by 8.78 eV; the reference is 9.90 eV (measured dissociation energy 9.754 to 9.759 eV plus the zero-point energy 0.146 eV), but this is not a comparison in the analyzer. Neither list is converged. Releasing the 2s and 2p electrons of chlorine (16 electrons in 60 orbitals) gave 3.28 eV against 3.35 with them frozen, but with half the determinants and about 5 millihartree left outside the list, so it says nothing yet about the core. One more function of each kind (diffuse s and p, tight d and f: 60 orbitals, 2 million determinants) lowers Cl⁻ by 4.2 and Cl by 4.1 millihartree, so the affinity hardly moves: 3.486 eV from the lists and 3.502 with the rest at threshold 10⁻⁶, against 3.484 and 3.495 for 44 orbitals. The remaining 3 % to the measured value is therefore not a matter of a few more s, p, d and f functions of this kind; what the calculation still leaves out is higher angular momentum (g functions and beyond), the frozen inner electrons and relativity. The code now has g functions, built like the others from s-Gaussians: the nine harmonic polynomials of degree four applied as fourth differences on a small grid (`g_functions`; in `cl_affinity.py` the g exponents follow a slash in the f argument). Projected on spherical harmonics they are at least 98 % l = 4, the rest l = 6 and 8. In a small test (one d, one f and one g exponent, 100 thousand determinants) the g shell lowers Cl⁻ by 11.5 and Cl by 8.5 millihartree and raises the affinity from 3.18 to 3.27 eV. Unlike the extra s, p, d and f functions, it favours the ion; how much of that survives in the large set is not measured yet. Against PySCF 2.15 on Cl⁻ in 20 orbitals (23 million determinants, two threads): PySCF 109 s and 4.9 GB; the full CI here 365 s and 3.9 GB, the same energy to eight decimals; the mesh with 1.5 million determinants 469 s and 9.2 GB, 6.5 microhartree above. PySCF is three to four times faster. Most of the mesh's memory in that measurement was a fault: the mesh object held a reference to itself, so the index and plan of every earlier growth step stayed alive until Python's cycle collector happened to run. A log of memory per phase (`CI_MEMORY_LOG=1`) showed a run starting at 6 GB with a single determinant, left over from the species before. With the fault removed, three runs in a row peak at 0.61 GB each instead of 0.64, 0.88 and 1.23 GB. At full size (the 1.5 million determinants above, with the orbital rule) the peak is now 5.4 GB instead of 9.2 and the energy −459.71815031, 0.05 microhartree above full CI instead of 6.5. The second-order estimate for the 44-orbital lists with the new orbitals is a third of what it was (Cl⁻ at threshold 10⁻⁷, where it levels off: 0.59 millihartree against 1.67), and the affinity with it is 3.497 eV against 3.496 before: the better orbitals moved into the list what the estimate used to supply. Optimising two d exponents of chlorine by the analytic gradient (full CI, 20 orbitals, ten evaluations) took them from 0.2 and 0.7 to 0.316 and 1.030 and lowered Cl⁻ by 4.1 and Cl by 6.0 millihartree, so the electron affinity fell from 3.162 to 3.108 eV. Minimising the ion alone does not change this. With one d exponent (15 orbitals, start 0.4, affinity 3.115 eV) the optimum is 0.575 for the ion, 0.598 for the sum and 0.620 for the atom, with affinities 2.973, 2.958 and 2.945 eV: the objective moves the result by 0.03 eV, the optimisation itself by 0.15. Both energies are upper bounds and both fall, the atom's by more, so the higher affinity at the hand-picked exponent came from describing the atom worse, not the ion better. In a set this small an affinity near the measured one is partly an imbalance; closing the gap takes more functions, not better-placed ones.

**Exponents from derivatives instead of by hand.** The exponents of the correlating functions were chosen by hand. `exponent_gradient.py` computes the derivative of the CI energy with respect to them from the functions themselves: forward-mode automatic differentiation (dual numbers, the mechanism of PyTorch's `jvp`) through the Gaussian integrals, orbitals that follow the moving functions, and no derivative of the CI vector, since it sits at a minimum. For Cl⁻ with one d shell the result, −51.801166 mEh per unit of ln(exponent), agrees with central differences of the whole calculation (−51.801123). `optimize_exponents.py` follows these derivatives to the minimum of E(Cl⁻) + E(Cl). With a single d shell it moves the exponent from 0.40 to 0.598 in five evaluations and lowers the two energies by 10 and 16 mEh, but the electron affinity gets worse, 3.12 → 2.96 eV: the neutral atom gains more from a tight d function than the ion does, and one shell cannot serve both. A lower total energy is not a better energy difference; the difference needs a tight and a diffuse shell.

### Scaling with mass and charge

`coulomb_scaling` ([`Atoms.lean`](Movement/Atoms.lean)): if `u` solves hydrogen's radial equation, `u(μZr)` solves it for mass `μ` and charge product `Z`, with `μZ²` times the energy. This is what lets `three_body.py` work in units of the light particle and puts the threshold of a muonic molecule at `−μ/2`. The analyzer checks that our radial solver, run on grids scaled with `1/(μZ)`, gives the same relative error for five masses and charges (to 10⁻⁹).

### Vibrations, solids and transport: more of what collisions share

Lean now has the pieces the vibration rows were using without proof:

| Theorem | Statement |
|---|---|
| `oscillator_ground_dx`, `oscillator_ground_dxx`, `oscillator_ground_state` | `exp(−x²/2)` solves the oscillator's Schrödinger equation with energy one half quantum: the zero-point energy. |
| `isotope_vibration_frequency` | With the same spring, the frequency goes as one over the square root of the reduced mass. |
| `einstein_function_pos` | Einstein's function is positive; with `einstein_function_le_one` a vibration holds strictly between nothing and the classical share. |
| `simple_transport_ratio` | In the mean-free-path picture heat conduction and viscosity have the ratio `c/m`. |

| Quantity | Model | Error |
|---|---|---|
| Vibration of D₂ and HD from H₂ | square root of the reduced mass | −0.07 %, −0.03 % |
| Heat capacity of copper | three classical vibrations per atom, `3R` | +1.9 % |
| Heat capacity of diamond | the same | +308 %, **fails**: stiff bonds, vibrations mostly frozen |
| Heat conduction / (viscosity × c_v) for He, Ne, Ar, Kr, Xe | mean-free-path picture: 1 | −60 %, **fails** |
| the same | kinetic theory of point-like atoms: 5/2 | −0.5 % to +0.3 % |

The transport row is the first test here of what collisions *carry*, and the simple picture fails by a factor 2.5 for all five gases: fast atoms carry more energy and also travel further between collisions, and the picture counts neither. The factor 5/2 is the result of the full kinetic theory, which is not derived here. The reference values are NIST correlations fitted to measurements, and such correlations may themselves lean on kinetic theory, so the agreement to half a percent is weaker evidence than it looks. Diamond is the solid counterpart of Cl₂: it lies inside the proved bracket (between nothing and `3R`), and no Einstein temperature is fitted here.

### Magnetism: the electron cloud as a tiny superconductor

A magnetic field sets the whole electron cloud circulating, and the induced current opposes the field, with no resistance. This is the same response as in a superconductor, where the field dies out exponentially over a depth `λ` (`london_decay`). An atom is 40 to 80 times thinner than that depth: `(a₀/λ)² = 4πα²·n a₀³` for an electron cloud of density `n` (`london_depth_atomic`), so the effect is of order `(v/c)² = α²`:

| Quantity | Model | Error |
|---|---|---|
| H, field shielded at the nucleus (17.7 ppm) | Lamb formula `α²/3` | 0.08 % |
| He, field shielded at the nucleus (60.0 ppm) | two independent Bohr electrons | +18 %, **fails** |
| He, field shielded at the nucleus | screening `ζ = Z − 5/16` | −0.10 % |
| He, field shielded at the nucleus | Hylleraas wavefunction | −0.05 % |
| He, diamagnetic susceptibility | Hylleraas wavefunction, against the best published calculation | below 0.001 % |
| He, diamagnetic susceptibility | Hylleraas wavefunction, against the measured value | −6.4 %, **outside** |

The shielding references are calculations; nobody has measured the shielding of a neutral atom directly. The last row is the one place in this analyzer where the measurement is the likely weak link: the only gas-phase measurement (1960, −2.02 ± 0.07 in units of 10⁻⁶ cm³/mol) lies 7 % from both this code and the best modern calculation (−1.891), which agree with each other. The 2023 paper behind that calculation notes the same gap and asks for a new measurement.

### Forces between neutral atoms: two helium atoms

Two neutral atoms still attract. Each atom's electron cloud fluctuates, the momentary lopsidedness polarises the other atom, and the two induced dipoles attract with an energy `−C₆/r⁶`. Fluctuations of more complicated shape (quadrupole, octupole) add the shorter-ranged terms `−C₈/r⁸` and `−C₁₀/r¹⁰`. The analyzer gets the polarizabilities and all three coefficients from full-CI calculations of the excited states of one helium atom:

| Quantity | Model | Error |
|---|---|---|
| He polarizability | one screening parameter | −20 %, **fails** |
| He polarizability | full CI, sum over all excited states | +0.05 % (against the measured dielectric constant of helium gas) |
| He–He `C₆` | London formula `¾ α² I` | −11 %, **fails** |
| He–He `C₆` | Casimir–Polder sum over all excited states | +0.11 % |
| He–He `C₈`, `C₁₀` | Casimir–Polder sums with quadrupole and octupole | +0.30 %, +0.35 % |

**The whole curve.** Hartree–Fock for the pair of atoms gives the repulsion of the overlapping clouds and nothing else: it has no fluctuations, so in Hartree–Fock two helium atoms repel at every distance. The model adds the three attraction terms to that repulsion, each switched off smoothly where the clouds overlap (Tang–Toennies damping, with its range taken from the computed repulsion). Nothing is fitted to the reference curve.

![The helium–helium curve and the pieces it is made of](img/helium.svg)

| Quantity | Model | Error |
|---|---|---|
| Energy at the minimum (2.97 Å) | Hartree–Fock alone | wrong sign, **fails** |
| Energy at the minimum | `−C₆/r⁶` alone | +35 %, **fails** |
| Well depth (10.996 K) | Hartree–Fock + damped `C₆` | −42 %, **fails** |
| Well depth | Hartree–Fock + damped `C₆`, `C₈`, `C₁₀` | +2.4 % (11.26 K) |
| Well depth | same, plus `C₁₂`–`C₁₆` by extrapolation | +14 %, **fails** |
| Well depth | full-CI repulsion + damped `C₆`–`C₁₆` | −3.3 % (10.64 K) |
| Attraction at the minimum (22.40 K) | damped series / computed directly | −3.2 % / −0.2 % |
| **Best curve**: well depth | full-CI repulsion + directly computed attraction | +1.4 % (11.15 K) |
| Best curve: position of the minimum, zero crossing | same | −0.03 %, −0.07 % |
| Best curve: wall at 2.1 Å and 1.6 Å | same | −0.2 %, +2.2 % |
| Best curve: second virial coefficient (measured) | same, with quantum correction | −0.23 % |
| Best curve: binding energy of He₂ (measured 152 ± 13 neV) | lowest level | 287 neV, **fails** |
| Energy at the minimum | four-electron full CI alone, s and p functions | −58 %, **fails**: bound, but the basis holds under half the attraction |
| Position of the minimum | Hartree–Fock + damped `C₆`, `C₈`, `C₁₀` | −0.6 % |
| Distance where the energy is zero | same | −0.7 % |
| Energy at 3.2, 3.7, 4.8, 6.4 Å | same | +0.4 %, −0.5 %, −0.2 %, +0.06 % |
| Energy on the wall at 1.6 and 2.1 Å | same | −1.4 %, −6.2 % |
| Second virial coefficient of helium gas, 273.16 K | curve, classical atoms | −4.9 %, **fails** |
| Second virial coefficient | curve + first quantum correction | −2.2 % (against a measurement) |
| Binding energy of the He₂ molecule | lowest level in the curve | 450 neV against a measured 152 ± 13 neV, **fails** |

The well is a small difference of large terms: at the minimum 9 K of repulsion against 20 K of attraction. Five things should be said plainly:

- **The 2.4 % is partly a cancellation.** Adding more attraction (the next terms, estimated by extrapolation) makes the well 14 % too deep. What the model lacks is extra repulsion: correlation inside each atom changes how the clouds overlap, and Hartree–Fock does not have that. The same gap shows on the wall at 2.1 Å (−6 %).
- **Putting the missing repulsion in does not, alone, make the well right.** A four-electron full CI for the pair (run on a larger machine and stored) gives the repulsion with correlation included. With that repulsion and the damped series up to `C₁₆` the well is 3.3 % too shallow: the error changes sign. The damped series itself is then the weak part: at the minimum it gives 21.7 K of attraction where the published value is 22.4 K.
- **Computing the attraction directly closes most of the gap.** `he2_dispersion.py` sums over every excited state of both atoms with the full Coulomb coupling, in a basis of 118 functions including functions at the midpoint: no series, no damping function. It gives 22.35 K at the minimum (published: 22.40 K). Together with the repulsion from a larger full CI (with d functions, 741 321 determinants) the curve is within 0.3 % at the wall, the zero crossing, the minimum position and the second virial coefficient. The well is 1.4 % too deep (11.15 K): the repulsion from the full CI is still about 0.3 K short, limited by the basis that fits in 36 GB.
- **Beyond 3 Å the curve is good to half a percent**, because there the well-computed coefficients decide everything.
- **The helium molecule is the hardest test.** It exists, and every version of the curve binds it, but its binding energy is about 1/6000 of the well depth. The first model gave 450 neV, the best curve gives 287 neV, the measurement is 152 ± 13 neV: a 1.4 % error in the well still doubles it. The reference calculations get it right (139 neV) only because their curve is accurate to a few parts in 10⁵.

At its strongest the attraction corresponds to 11 K, about 0.001 eV: five thousand times weaker than the bond in H₂. That is why helium only liquefies at 4 K. The reference curve is itself a calculation (accurate to about 0.002 %), not a measurement; the virial coefficient and the molecule's binding energy are measured.

### The Schrödinger equation as diffusion with reaction

Sections 4 and 5 say that the Schrödinger equation in imaginary time is a heat equation. With a potential it becomes diffusion with reaction: `∂ₜu = D ∂ₓₓu − (V − E_T) u`. Walkers diffuse, and multiply or die at the rate `E_T − V`. [`Heat.lean`](Movement/Heat.lean) proves what the method rests on:

| Theorem | Statement |
|---|---|
| `reactionDiffusion_solves` | A heat-equation solution times `exp(−kt)` solves the equation with a constant reaction rate `k`. |
| `eigenstate_reaction_diffusion` | A state with energy `E` evolves as `exp(−(E − E_T) t)` times itself. |
| `steady_iff_shift_eq_energy` | The population is steady exactly when the shift `E_T` equals the energy. |

So the energy is read off as the shift that keeps the number of walkers constant. [`analyzer/diffusion_mc.py`](analyzer/diffusion_mc.py) does this, with the walker loop in Rust ([`walk.rs`](analyzer/cikernel/src/walk.rs)). There are no basis functions and no determinants to count. A guess `g` for the wavefunction steers the walkers (they drift along `∇ ln g`, and the rate becomes `E_T − (H g)/g`), and the time step is removed by repeating with smaller steps. For two electrons the answer does not depend on the guess. With three or more the wavefunction changes sign, the walkers are kept on one side of the surfaces where the guess is zero, and the result is an upper bound that depends on those surfaces. The engine is written from first principles; established codes of this kind (QMCPACK, CASINO, QWalk and others) exist and are far more developed.

Long runs (20 000 walkers, three time steps, statistical error in brackets):

| System | Walkers | Reference | Difference |
|---|---|---|---|
| H | −0.50006(27) Eh | −0.5 (exact) | −0.06 mEh |
| He | −2.90263(69) | −2.903724 | +1.10 mEh |
| H₂ at 1.4 bohr | −1.17368(44) | −1.174476 | +0.80 mEh |
| H₃⁺, triangle | −1.34422(74) | −1.343836 | −0.38 mEh |
| HeH⁺ | −2.97747(107) | −2.978708 | +1.24 mEh |
| H₃ at the saddle of H + H₂ (three electrons) | −1.65226(114) | −1.659162 | +6.90 mEh |
| Binding energy of H₂ | 173.6(7) mEh | 174.5 | −0.9 mEh |
| Barrier of H + H₂ → H₂ + H | 21.5(1.3) mEh | 15.3 | +6.2 mEh |
| Positronium (e⁻ e⁺, nothing held fixed) | −0.24982(19) | −0.25 (exact) | +0.07 % |
| Hydrogen with a moving proton | −0.49974(23) | −0.499728 (exact) | 0.00 % |
| Muonic hydrogen (μ⁻ p) | −92.886(46) | −92.920 (exact) | +0.04 % |
| Positronium ion (e⁻ e⁻ e⁺) | −0.26031(75) | −0.262005 | +0.65 % |
| Charm quark and antiquark, 1S | 0.2576(1) GeV | 0.2575 (radial grid) | +0.0 MeV |
| Charm quark and antiquark, 1P | 0.6860(2) GeV | 0.6859 (radial grid) | +0.1 MeV |

References, checked against sources: H₃⁺ −1.34383562502 Eh at side 1.65 bohr ([arXiv:1105.5435](https://arxiv.org/abs/1105.5435)); HeH⁺ −2.978708311 at 1.463283 bohr ([Pachucki 2012](https://arxiv.org/abs/1203.3927)); barrier of H + H₂ 9.61 ± 0.01 kcal/mol = 15.31 mEh at 1.757 bohr (Diedrich and Anderson 1992, itself a walker calculation; a basis-set calculation gives 9.60 ± 0.02), from which the saddle energy is E(H) + E(H₂) + barrier; positronium ion −0.262005070233 (Frolov). The charmonium masses are Particle Data Group values taken from a secondary table.

Three things should be said plainly:

- **The two-electron results are right to about one error bar; the three-electron one is not.** H₃ comes out 7 mEh too high because the zero surfaces of its simple guess are not the true ones. The barrier of H + H₂ inherits the whole error: 21.5 mEh against 15.3.
- **The same loop handles other particles.** Each particle has its own mass and charge, so positronium, a moving proton and a muon need no new code. For charmonium the pair also gets a constant pull (the Cornell model, `V = −0.52/r + r/2.34²` in GeV units). The walkers agree with a direct solution of the radial equation to 0.1 MeV. That is a test of the method, not of the model: the model's 1P − 1S splitting is 428 MeV, the measured one is 457 MeV.
- **The noise depends on the guess**, which is what the next step addresses.

**Improving the guess.** For the exact wavefunction `(H g)/g` equals the energy at every point. Its spread over a set of sample points therefore measures how wrong the guess is, and can be minimised without knowing the answer. Two things were built and tested at small scale (4000 sample points, short walker runs):

- *A richer form.* To the simple guess (orbitals of `exp(−ζr)` on the nuclei, one term per electron pair) eight terms are added: powers of the electron–nucleus and electron–electron distances, and products of the two, so that the pull between two electrons can depend on where they are relative to a nucleus. The derivatives in the kernel agree with finite differences to 10⁻⁶.
- *An iterated search*, after the route optimiser in [MPEE](https://github.com/punnerud/mpee): many cheap moves of one parameter at a time, a move kept if it is no worse than now or than twenty moves ago, move sizes that adapt, kicks when the search stalls, several starts, and the best point ever seen returned. It is compared with the simplex method of Nelder and Mead at the same number of evaluations.

| | Spread of `(H g)/g` | Noise of a short walker run |
|---|---|---|
| He, simple form | 0.160 | 1.1 mEh |
| He, richer form, simplex | 0.160 (failed) | 1.4 |
| He, richer form, iterated search | 0.087 | 0.5 |
| He, richer form, search then simplex | 0.087 | 0.4 |
| H₂, simple form | 0.224 | 3.7 |
| H₂, richer form, simplex | 0.082 | 0.8 |
| H₂, richer form, iterated search | 0.090 | 1.0 |
| H₂, richer form, search then simplex | 0.085 | 0.8 |
| H₃, simple form | 0.310 | 6.2 |
| H₃, richer form, simplex | 0.187 | 3.8 |
| H₃, richer form, iterated search | 0.213 | 2.7 |
| H₃, richer form, search then simplex | 0.176 | 3.9 |

The richer form cuts the noise of H₂ by a factor of four, which the simple form could not do with any parameters. The iterated search is the more robust of the two: on helium the simplex let the scale of the new terms run off until they vanished, and gained nothing. Where the simplex works it gets slightly further, and the search followed by a simplex polish is best or close to best in all three. For H₃ the new terms do not move the zero surfaces, so the error from them remains: the short runs with the richer guess lie 4 to 12 mEh above the reference, with error bars of 3 to 4. 
**What Lean says about the walkers.** The engine does not simulate `ψ` but `f = gψ`, with `g` the guess. [`Heat.lean`](Movement/Heat.lean) proves what that changes:

| Theorem | Statement |
|---|---|
| `importance_sampling` (with `product_second_derivative`, `drift_flux_derivative`) | `f = gψ` diffuses, drifts along `2D g'/g`, and reacts at the rate `E_L − E_T` with the local energy `E_L = (−Dg'' + Vg)/g`. This is the equation `walk.rs` simulates; the potential itself has gone. |
| `local_energy_exact` | If the guess is an eigenstate, `E_L = E` everywhere: zero variance. That is why hydrogen with its exact guess gives ±0.00000. |
| `mixed_estimator_exact` | The walkers' average `⟨ψ, Hg⟩/⟨ψ, g⟩` is the exact energy for *any* guess that overlaps `ψ`, because `H` is symmetric. A poor guess costs noise, not accuracy, in the limit of many walkers. |
| `excited_states_die_out` | In a mixture, a higher state shrinks relative to the lowest as `exp(−(E₁ − E₀)t)`. |
| `odd_state_node` | A state odd under reflection vanishes on the mirror plane: an exact zero surface (the P state of two particles). |

The proviso "in the limit of many walkers" is where the observed biases enter: `three_body.py spread` computes, by quadrature and without walkers, the spread of `E_L` for positronium guesses of different widths, and the walkers' bias at fixed population follows it (zero spread at the exact guess, 0.16 at slope −0.7 with a bias of +1.8 mEh, 1.13 at slope −1.5 with +85 mEh for 300 walkers). The same quadrature reproduces the engine's energy of each guess alone within its noise.

**Long runs with the improved guesses, and a second calculation of our own.** The six species were run again with guesses improved from samples (`diffusion_mc.py improved`; no reference value enters anywhere). Beside them stands a calculation by a different method with nothing from the literature: full CI in our own Gaussian functions (`own_reference.py`), which is an upper bound limited by its small basis. A published value is then a third opinion.

| | Walkers, improved guess | Walkers, simple guess | Our full CI (upper bound) | Published | Walkers − published |
|---|---|---|---|---|---|
| H | −0.50000(0) | −0.50006(27) | −0.499849 | −0.5 | 0.00 mEh |
| He | −2.90370(5) | −2.90263(69) | −2.896011 (our Hylleraas: −2.903716) | −2.903724 | +0.03 mEh |
| H₂ | −1.17418(10) | −1.17368(44) | −1.171948 | −1.174476 | +0.29 mEh, 3.1 errors |
| H₃⁺ | −1.34390(10) | −1.34422(74) | −1.341399 | −1.343836 | −0.06 mEh |
| HeH⁺ | −2.97808(21) | −2.97747(107) | −2.973865 | −2.978708 | +0.62 mEh, 3.0 errors |
| H₃ at the saddle | −1.65844(23) | −1.65226(114) | −1.655474 | −1.659162 | +0.72 mEh, 3.1 errors |
| Binding energy of H₂ | 174.18(10) mEh | 173.6(7) | | 174.48 | −0.30 mEh |
| Barrier of H + H₂ | 15.74(25) mEh | 21.5(1.3) | | 15.31 | +0.43 mEh |

The improved guesses cut the statistical error by a factor of five to fourteen, and for hydrogen the search found the exact wavefunction. The walkers lie below our own full CI for every species, as they must. But with the noise gone, three of the six (H₂, HeH⁺, H₃) sit about three error bars above the published values, by 0.3 to 0.7 mEh. For H₃ part of this can be the zero surfaces. For H₂ and HeH⁺ it cannot, since with two electrons the answer should not depend on the guess. In HeH⁺ the energy falls steadily as the step shrinks (−2.97752, −2.97768, −2.97812), so a straight line to step zero probably lands too high; which looked like the cause. It was not the extrapolation as such; the next paragraphs find the cause and remove it.

**Where the bias comes from.** `diffusion_mc.py steps` runs H₂ at five time steps, and at step 0.01 with one thing changed at a time (20 000 walkers; difference from the published energy in mEh):

| H₂, improved guess | Difference |
|---|---|
| step 0.04, 0.02, 0.01, 0.005, 0.0025 | +0.43(3), +0.40(7), +0.27(7), +0.21(10), +0.13(14) |
| step 0.01, no limit on the reaction rate | −0.09(8) |
| step 0.01, reaction also on rejected moves | +0.30(9) |
| step 0.01, a tenth of the walkers | +0.36(21) |

The cause is the limit this engine puts on the reaction rate (0.2 √(particles/step)), which was there to keep walkers near a zero surface from multiplying without bound. Where the guess is poor, the rate is cut off on one side more than the other and the energy comes out too high. Since the limit itself moves with the step, the bias falls only as about the square root of the step, and a straight line through three steps does not remove it. Taking the limit away removes the bias at a single step; rejected moves and the size of the population make no difference. Hydrogen with a deliberately wrong guess shows the same thing more noisily (+0.40(41) with the limit, −0.13(27) without), and a hydrogen guess with the right slope at the nucleus shows no bias at any step (all within 0.07 mEh). 
**Confirmed in long runs, and the limit removed.** All six species again with the same guesses and no limit (`diffusion_mc.py unlimited`):

| | With the limit | No limit | Published | No limit − published |
|---|---|---|---|---|
| H | −0.50000(0) | −0.50000(0) | −0.5 | 0.00 mEh |
| He | −2.90370(5) | −2.90371(5) | −2.903724 | +0.02 mEh, 0.3 errors |
| H₂ | −1.17418(10) | −1.17451(9) | −1.174476 | −0.03 mEh, 0.4 errors |
| H₃⁺ | −1.34390(10) | −1.34381(9) | −1.343836 | +0.03 mEh, 0.3 errors |
| HeH⁺ | −2.97808(21) | −2.97861(22) | −2.978708 | +0.10 mEh, 0.4 errors |
| H₃ at the saddle | −1.65844(23) | −1.65901(28) | −1.659162 | +0.15 mEh, 0.6 errors |

Every species is now within one error bar, the three that were three error bars off included, and H₃ with its zero surfaces ran stably. The limit has been taken out of the engine (it can be put back with `walk_options`). The barrier of H + H₂ becomes 15.50 ± 0.29 mEh against 15.31 and the binding energy of H₂ 174.51 ± 0.09 against 174.48. Results elsewhere in this section that were produced before this (the simple-guess runs, positronium, charmonium) had the limit and have not been rerun.

**Two nuclei and one light particle, nothing held fixed.** In a molecule the electron goes round many times for each swing of the nuclei, so one solves the electron with the nuclei at rest and lets the nuclei vibrate on the resulting curve. Replace the electron by a muon and the two motions come close: the nuclei are 9 to 27 times heavier than the light particle instead of 1836. [`analyzer/three_body.py`](analyzer/three_body.py) computes H₂⁺ and the muonic ions both ways, in units of the light particle: our own curve and vibration, and walkers with all three particles free. The guess gives the light particle to both nuclei, `exp(−κr₁) + exp(−κr₂)`, and takes the place and swing of the nuclei from the first calculation.

| | Nuclear mass / light mass | Orbit energy / vibration quantum | Nuclei at rest, then vibration | Walkers, all free | Published |
|---|---|---|---|---|---|
| H₂⁺ | 1836 | 47 | −0.597368 (−0.23 milli-units) | −0.59656(26) | −0.597139 |
| ttμ | 26.6 | 5.7 | −0.562622 (−16) | −0.54703(108) | −0.546374 |
| ddμ | 17.8 | 4.7 | −0.554829 (−24) | −0.53115(95) | −0.531111 |
| ppμ | 8.9 | 3.3 | −0.538866 (−44) | −0.49466(111) | −0.494387 |

The picture with nuclei at rest is good to 0.2 % of the binding energy in H₂⁺ and wrong by the whole binding energy in ppμ; its error grows as the ratio of the two motions shrinks. Most of that error is the recoil of the nucleus under the light particle, which the picture leaves out. The walkers make no such separation, and for the three muonic ions they agree with the published energies within their errors: binding energies 254.7 ± 6.2, 325.3 ± 5.3 and 366.6 ± 6.1 eV against 253.2, 325.1 and 362.9. That is a 2 % statement, not more. H₂⁺ came out 0.58 milli-units too high in that run, 2.2 errors, with a nuclear part 0.7 times as wide as calculated; with the width as calculated it agrees, −0.07 ± 0.09 milli-units (the study below).

*(Note, added later: the tables in this part were produced with the engine's original resampling, which redrew the whole population with replacement nearly every step and added a bias of its own that grew as the step shrank; with systematic resampling the positronium case below at 300 walkers falls from +22.8 to +4.2 milli. See [HYPOTHESES.md](HYPOTHESES.md), "The ddμ deviation".)*

**A too narrow guess raises the energy, the more so the fewer the walkers.** The cleanest test is positronium, where the answer is exactly −1/4 (`three_body.py population`): the guess keeps the right slope at contact and gets a slope far away that is too steep (too narrow), exact (−0.5) or too gentle (too wide). Difference from −1/4 in milli-hartree:

| Slope far away | 3000 walkers | 300 walkers |
|---|---|---|
| −1.5 (much too narrow) | +28.0(4.1) | +85.2(2.8) |
| −1.0 (too narrow) | +4.5(3.0) | +22.8(1.6) |
| −0.7 | +1.9(1.0) | +1.8(0.8) |
| −0.5 (exact) | 0.00 | 0.00 |
| −0.35 | +1.0(1.1) | +2.4(0.4) |
| −0.25 (too wide) | +1.7(1.1) | +5.9(1.4) |

The shift is always upward and grows as the walkers get fewer: it is the bias of holding the population at a fixed size. Where the guess is too narrow, the few walkers that reach its tails should multiply strongly, and a finite population cuts that short. This is a second source of error beside the limit on the rate, and it is the likely cause for H₂⁺: there the search had picked a nuclear part 0.7 times as wide as our vibration calculation gave, on the strength of the energy of the guess alone, which for heavy nuclei is measured before they have settled (the same guess gave −0.5973, below the exact energy, and −0.5929 with a longer warm-up). The width is now kept as calculated. A small study of H₂⁺ itself (`three_body.py study quick`, 3000 walkers) was too noisy to decide. The full study (`three_body.py study`, 20 000 walkers, step 0.02, 250 time units, one change at a time) gives, in milli-units from the published energy:

| change | difference |
|---|---|
| nuclear width 0.4 of calculated | +2.34(83) |
| width 0.7 (as in the long run) | +0.28(18) |
| **width 1.0 (as calculated)** | **−0.07(9)** |
| width 1.4 | +0.31(20) |
| width 2.0 | +0.27(28) |
| width 0.7, the old limit on the rate | +0.26(25) |
| width 0.7, three times the warm-up | −0.12(32) |
| bare exponentials, width 1.0 | +0.28(25) |

With the width as calculated H₂⁺ agrees with the published energy to 0.07 ± 0.09 milli-units, the best of the variants and the smallest error; a very narrow nuclear part is clearly too high, the others are within one to two errors of zero. The old limit on the rate makes no difference at this step. So the 0.58 milli-units of the long run came from the narrow guess together with a run too short for the nuclei, as suspected, and the H₂⁺ result is now in agreement.

Three shapes of the guess were tried, judged by the energy of the guess alone (ppμ, H₂⁺; published −0.4944, −0.5971):

| Light particle's part | ppμ | H₂⁺ |
|---|---|---|
| two bare exponentials, `exp(−κr₁) + exp(−κr₂)` | −0.4688 | −0.5737 |
| the same with κ following the distance between the nuclei | −0.4697 | −0.5761 |
| each term also falling off toward the other nucleus, `exp(−(κ+q)r₁ − q r₂) + …` | −0.4851 | −0.5970 |

Letting the decay constant follow the nuclei, the first idea, gains almost nothing. What was missing is that the cloud is drawn in between the nuclei, which the third form has. Even so the walkers' errors fell by only a fifth (earlier long runs with the bare form gave 244 ± 8 and 242 ± 8 eV for ppμ): the noise now comes mostly from the nuclear part of the guess. Short runs of these systems are not to be trusted; three of them for ppμ scattered by up to 4.5 of their own error bars, because the nuclei move too slowly for a short run to sample them. The derivatives of all three forms are checked against differences in a test (`cargo test`).

**Following the gradient instead of searching.** The spread on a fixed set of sample points is a smooth function of the parameters, so its gradient can be followed (`diffusion_mc.py gradient`; the gradient is taken by differences, not yet by automatic differentiation). Three uses of the gradient were compared with the search at the same number of evaluations, each also with the positive parameters on a logarithmic scale. Spread on fresh sample points after three rounds:

| | He (13 parameters) | H₂ (11) | H₃, richer orbitals (23) |
|---|---|---|---|
| Search then simplex, no gradient | 0.086 | 0.079 | 0.098 |
| Plain descent | 0.089 | 0.100 | 0.108 |
| Each parameter's step normalised by its own gradient (Adam) | 0.087 | 0.096 | 0.102 |
| Gradient with curvature (BFGS) | 0.086 | 0.083 | 0.094 |

At this size the gradient buys nothing: the best gradient method and the search end at the same place, within the scatter between sample sets (about 0.005). Normalising each parameter helps plain descent but does not beat the method that learns the curvature, and the logarithmic scale changes nothing measurable. That every method stops at the same spread says the form of the guess is the limit now, not the way its parameters are found. The case for gradients is many more parameters than these, which has not been tested.

**Richer orbitals move the zero surfaces.** For H₃ each atom gets a second exponent and a p function along the line of the molecule, mixed into the two orbitals as far as their symmetry allows (`diffusion_mc.py orbitals`). Only this part of the guess decides where it is zero. With 20 000 walkers:

| H₃ at the saddle | Spread of `(H g)/g` | Walkers | Difference from reference |
|---|---|---|---|
| Simple orbitals, eight extra terms | 0.180 | −1.65401(97) Eh | +5.2 mEh |
| Richer orbitals, eight extra terms | 0.098 | −1.65830(54) | +0.9 mEh |

The error from the zero surfaces falls from 5 mEh to under 1, and the noise is halved. With this value and the long runs of H and H₂ above, the barrier of H + H₂ → H₂ + H comes out at 15.4 ± 0.8 mEh against a reference of 15.3 (the simple guess gave 21.5). The parameters were found by minimising the spread, which does not aim at the zero surfaces directly; that they improved is measured, not guaranteed.

### Where do the deviations come from?

For each simple model that misses, the analyzer adds the known physical correction and checks whether the gap closes:

| Quantity | Simple model | With correction | The correction |
|---|---|---|---|
| Ionization energy, H to C⁵⁺ | 0.001 % to 0.04 % | at most 0.00005 % | relativity (Dirac), then the Lamb shift |
| Balmer lines | 0.001 % | 0.00005 % to 0.0006 % | fine structure |
| CO rotational line | 0.46 % | 0.0001 % | bond lengthened by vibration and stretched by rotation (`rotor_spacing_distortion`) |
| Heat capacity of H₂ | 0.92 % | 0.01 % | quantised rotation of ortho and para hydrogen, with stretching |
| Heat capacity of Cl₂, CO₂ | 14 %, 22 % | 0.5 %, 0.05 % | quantised vibration |
| Speed of sound in helium | 0.05 % | 0.0001 % | real-gas (acoustic virial) correction |

**Could the deviations be measurement errors?** With one exception (helium's diamagnetic susceptibility, above), no. Every deviation of a simple model is tens to millions of times larger than the uncertainty of the reference value, and each one closes when the corresponding known physics is added. After correction, the heat capacities, the sound speeds and the Balmer lines agree within the reference uncertainty, except Cl₂ (0.5 % left, because its vibration is treated as perfectly harmonic). The ionization energies and the CO line are known to nine significant figures, and there the corrected models still miss in the seventh or eighth figure because only the leading-order corrections are included.

Two things in the reference data are worth knowing:

- The tabulated ionization energies of one-electron ions are themselves QED calculations, not direct measurements, and the NIST-JANAF heat capacities are computed from measured spectra. Agreement in those rows compares a simple theory with a more complete one.
- The tabulated Balmer wavelengths are blends of fine-structure components about 0.009 nm apart, so they cannot be compared more finely than that.

Every row states in advance whether the model should work, and `--check` fails if a row that should match misses, or one that should fail starts matching.

**What this is and is not.** The numerical part handles two electrons accurately, and three or four electrons by full configuration interaction with s, p, d and f orbitals (built as first, second and third differences of shifted s-Gaussians). For Be the d-orbital step is a composite: its effect is computed with the 1s² core frozen and added to the all-electron result, so that row is an estimate rather than a strict upper bound. The full four-electron calculation with d orbitals needs about 15 GB of memory, so it is run separately (`python3 analyzer/be_full_ci.py`, three minutes on a 36 GB Apple M3) and its result is stored in `analyzer/precomputed.json`. It confirms the composite estimate and improves on it (0.25 % → 0.18 %). Adding one shell of f orbitals (third differences of shifted s-Gaussians) gives 0.15 %, at the cost of 27 minutes and about 20 GB. The returns are diminishing: what is left needs larger orbital sets of every kind, not one more angular type. It is a demonstration that the same variational principle carries from the Lean theorems to real numbers, not a replacement for a quantum chemistry package.

---

## 11. Forces between atoms: what can be proved

The bonds and the helium–helium curve in section 10 are computed numerically. A number from a computer run is not a theorem, but the principles the numbers rest on are, and [`Forces.lean`](Movement/Forces.lean) proves them:

| Theorem | What it says |
|---|---|
| `antisymmetric_vanishes_at_contact` | Two electrons with equal spin are never at the same point (why H₂ with equal spins has no bond) |
| `two_level_lowering` | Mixing in an excited state lowers the energy, by at most `c²/(E₁ − E₀)` |
| `dispersion_nonpos` | The second-order energy `−Σ c²/gap` is never positive: dispersion always attracts |
| `second_order_estimate_brackets` | The energy lies between a truncated calculation's energy and that energy plus the second-order estimate `−Σ c²/(E − E₀)` of what was left out (outside states not coupled to each other) |
| `casimir_polder_partial_fraction`, `casimir_polder_value` | The algebra that turns two response functions into `π/(2ab(a + b))`, the origin of the `1/(wₘ + wₙ)` in `C₆` |
| `london_formula` | With a single excited state the pair sum reduces to `¾ α² w` |
| `tang_toennies_bounds` | The damping factor stays between 0 and 1 |
| `coulomb_crossing` | Ions and neutral atoms have equal energy exactly at `r = K/gap` |
| `born_mayer_well` | At the equilibrium of `−K/r + A e^(−r/ρ)` the depth is `(K/r)(1 − ρ/r)` |
| `rittner_induced_dipoles` | The two mutually induced dipoles of an ion pair, solved in closed form |
| `einstein_function_le_one` | A quantised vibration holds at most the classical share `R` of heat capacity |

What stays outside Lean: the integrals over Gaussian functions, the matrix diagonalisations, the QED formula for the Lamb shift, and every measured or benchmark value. Those are tested by the comparison with reference data, not proved. `casimir_polder_value` takes the integral `∫ dx/(a² + x²) = π/(2a)` as given and proves the algebra around it.

## 12. Real eigenvalues, and the zeros of the zeta function

Every energy in section 10 is an eigenvalue of a self-adjoint operator. [`Spectrum.lean`](Movement/Spectrum.lean) proves the property that makes such numbers real:

| Theorem | Statement |
|---|---|
| `symmetric_eigenvalue_real` | If `⟨Tx, y⟩ = ⟨x, Ty⟩` and `Tv = μv` with `v ≠ 0`, then `μ` equals its complex conjugate. |
| `symmetric_eigenvectors_orthogonal` | Eigenvectors of different eigenvalues are orthogonal. |
| `zero_on_line_of_symmetric` | If `s = 1/2 + iμ` and `μ` is an eigenvalue of a symmetric operator, then `s` has real part `1/2`. |

The last line is the easy half of an old idea of Hilbert and Pólya about the Riemann hypothesis: *if* the zeros of the zeta function are `1/2 + iE` with `E` the eigenvalues of some self-adjoint operator, they all lie on one line. The hard half is the operator, which nobody has found, and nothing here finds it. (A machine-checked proof of the hypothesis itself, 17 million lines of Lean, was announced in November 2026; it is not used or examined here.)

What can be done at small scale is to ask whether the zeros *look* like eigenvalues. [`analyzer/zeta_zeros.py`](analyzer/zeta_zeros.py) computes them from the defining sum of the zeta function, with no table:

| Test | Result |
|---|---|
| Zeros found on the line below height 5000 | 4520 (the first: 14.134725, 21.022040, 25.010858) |
| Zeros in the whole strip below 4998.85, counted separately from the change of the argument of zeta | 4519.0000, against 4519 on the line: none is off the line |
| Mean gap ratio of the zeros | 0.6165 ± 0.0033 |
| The same for complex Hermitian matrices (built here, 600 × 600) | 0.6029 ± 0.0017 |
| for real symmetric matrices | 0.5271 ± 0.0019 |
| for independent points (no operator) | 0.3853 ± 0.0021 |

The gap ratio is the smaller of two neighbouring gaps divided by the larger; it needs no knowledge of how dense the levels are. Three things follow, and one does not:

- **The zeros repel each other like eigenvalues.** Independent points are ruled out by about 60 error bars.
- **They resemble a complex Hermitian operator, not a real symmetric one.** The Hamiltonians of the molecules in section 10 are real symmetric (they are unchanged when time is reversed). An operator behind the zeros would have to lack that symmetry.
- **The match is not exact at this height.** The zeros lie 3.7 error bars above the complex Hermitian matrices. The first and second half of the zeros give the same value, so within this range it is not visibly closing.
- **None of this is evidence of proof.** The count shows that the first 4519 zeros are on the line, numerically and without rigorous error bounds. Statistics that resemble an operator's do not produce the operator.

## 13. A simulator that runs backwards exactly

Section 2 proves the collision formulas over the real numbers. A simulator works with integers (fixed point) and has
to round:

`v₁ = ⌊((m₁ − m₂)u₁ + 2m₂u₂) / M⌋`, `v₂ = ⌊((m₂ − m₁)u₂ + 2m₁u₁) / M⌋`, `M = m₁ + m₂`.

Rounding throws information away, so one would expect that running such a simulation backwards needs every
rounding remainder stored. [`Reversible.lean`](Movement/Reversible.lean) proves that it does not:

| Theorem | Statement |
|---|---|
| `collideInt_rel` | The relative velocity still reverses exactly after rounding: `v₁ − v₂ = u₂ − u₁`. Both velocities therefore have the same remainder `r`. |
| `collideInt_momentum` | Rounding costs momentum `r`, with `0 ≤ r < M`, and nothing else. |
| `uncollide_collide` | `r` can be recomputed from the outgoing velocities alone, `r ≡ M v₁ − 2(m₁v₁ + m₂v₂) (mod M)`, and the explicit inverse `uncollideInt` returns `(u₁, u₂)`. |
| `collideInt_injective` | So the rounded collision is injective on `ℤ²`: two different pasts never give the same present. |
| `collideInt_equal_masses` | Equal masses swap velocities exactly, with no rounding (`equal_masses_swap` on `ℤ`). |
| `unstep_step` | A whole time step (collisions on any list of pairs, then every particle moves `x ↦ x + v`) is undone exactly by moving back and un-colliding the same pairs in reverse order. |

The only thing a time step forgets is *which* pairs collided. The simulator
[`rev_sim.py`](https://github.com/punnerud/rretl-llm/blob/main/rev_sim.py) in the companion repository
[rretl-llm](https://github.com/punnerud/rretl-llm) keeps just that, as one bit per pair that could have collided
either way. It runs 64 particles of masses 1 and 4 on a ring, with integer positions and velocities:

| Test | Result |
|---|---|
| Random collisions checked with exact fractions against `elastic_formulas`, `equal_masses_swap` and `energy_transfer_fraction`, with momentum and energy conserved | 20 000 of 20 000 |
| Exhaustive search for other integer pasts of the same outcome (masses 1:1 to 4:131) | exactly 1 every time |
| 20 000 steps, 9 420 collisions: mean energy of the light and the heavy kind | 0.5 and 0.125 at the start, 0.27 and 0.35 at the end (energy flows to the colder kind, as in section 2c) |
| Bits kept to run backwards | about 1.2 per step (24 kbit in all); a full log of remainders and pairs would be about 19 KiB |
| Rewind from the last state, with those bits | bit for bit, after 1, 100 or 20 000 steps |
| Rewind without them | 2 of 128 numbers wrong after 1 step, 90 after 100 steps, all after 1 000 |

Lean's `/` and `%` on `ℤ` round towards −∞ for a positive divisor, as Python's `//` and `%` do, and
`#eval collideInt 1 4 5 (-3)` gives `(-8, 0)` in both.

## What is *not* proved here

- That deterministic hard-sphere collisions in a gas actually *produce* a random walk, or that colliding molecules keep uncorrelated velocities (the assumption behind section 2c). This is the hard part of statistical mechanics.
- The factor 5/2 between heat conduction and viscosity, the Lamb formula for magnetic shielding, and anything about superconductivity beyond the decay of the field: pairing, the isotope effect and the flux quantum are not here.
- That the random-walk distribution converges to the heat kernel *as a distribution*. Section 4 now proves that every Fourier mode converges (`walk_mode_tendsto`); the step from there to the distributions themselves (Lévy's continuity theorem) is not formalised here.
- That the one-bit-per-ambiguous-pair encoding in section 13 reconstructs the list of collisions. `unstep_step` takes the list as given; the encoding is checked numerically in `rev_sim.py`, not proved.
- The Schrödinger equation with a potential, beyond two special cases: a constant potential (section 10, diffusion with reaction) and the ground state of the oscillator. Nothing about measurement. Section 7 is algebra about a classical model of spin; it does not formalise quantum spin itself.

See [*Where this leads*](https://punnerud.github.io/movement-lean/#further) on the website for the connection to the Boltzmann and Navier–Stokes equations.

## Building

```bash
# requires elan (https://github.com/leanprover/elan)
lake exe cache get     # download prebuilt Mathlib (~5 GB)
lake build
```

Figures are generated with `python3 tools/make_figures.py` (standard library only).
