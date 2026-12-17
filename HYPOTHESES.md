# Hypotheses

Ideas raised while working on this repository, each with what it predicts, how it is tested here, and what came out. "Known" means the idea is established physics or mathematics that we test again, not a discovery. The exact parts are proved in Lean in `Movement/Hypotheses.lean` (H1 `recoil_limit`; H4 and H7 `contact_term_factor`, `spin_orbit_factor`, `lamb_anomalous_part`; H5 `fixed_momentum_share`; H10 `green_kubo_step`, `green_kubo_sum`; H13 `whip_link`, `whip_energy_share`; H15 `squeeze_light_gap`, `squeeze_light_cycle`, `squeeze_ball_cycle`; H16 `sudden_pull_kinetic`, `sudden_pull_potential`, `de_broglie_clock`, `de_broglie_wavelength`; H20 `spin_flip_half_angle`; H21 `zeno_limit`; H22 `echo_phase`; H24 `landau_zener_fast`, `landau_zener_slow`; H26 `rydberg_spacing`; H27 `echo_cube`; H30 `driven_swing`, `index_above_one`, `index_below_one`, `index_stop_band`; H31 `stiffer_smaller_index`; H38 `plasma_mass`, `massive_group_velocity`; H39 `plane_wave_invariants`; H46 `velocity_triangle`, `orbit_share`; H47 `right_minus_left`, `two_photon_mass`; H48 `critical_field_work`; H49 `plasma_energy_split`; H50 `kink_below_wave_speed`; H51 `dirac_crossing_exponent`, `schwinger_exponent`; H52 `wave_virial`; H53 `moving_clock_rate`, `rest_energy_invariant`; H54 `light_bob_slower`; H55/H57 `rotation_draws_in`; H58 `london_depth`; H60 `traveller_younger`; H61 `bound_line_floor`; H62 `gap_threshold_below_turn`; H63 `heavier_diffuses_less`; H64 `kuramoto_order`; H65 `onsager_point`; H66 `in_step_part_le`, `in_step_all`; H67 `exp_below_power`; H68 `shapiro_spacing`; H69 `chsh_instructions`, `chsh_quantum`, `quantum_beats_instructions`; H70 `pair_rates`, `held_share`, `held_in_all`; H71 `jump_between_orbits`, `swing_needs_both`; H72 `pulse_train_bounds`; H73 `sinh_lt_half_exp`; H74 `pair_flux_period`; H75 `grover_step`; H76 `ghz_instructions`; H77 `two_turns`; H79 `casimir_closer_lower`; H80 `spill_falls`; H81 `leave_apart`, `bunching`; H82 `eddy_time_scales`; H83 `half_time_any_start`; H84 `localisation_longest_mid_band`; H85 `hall_step`; H86 `condensate_share`; H87 `transit_bits_scale`, `pattern_survives`; H88 `channels_below_paths`, `facing_edges_ceiling`; H89 `pass_through_shift_pos`; H90 `two_junctions_period`; H91 `coincidence_threshold`, `cells_exceed_lines`; H92 `focus_cells_count`, `out_of_step_share`; H93 `table_exceeds_square`, `cables_for_cells`; H94 `stray_has_a_mean`; H95 `threshold_between`; H96 `isotope_at_most_half`, `isotope_negative`, `repulsion_counts_less`; H97 `schwinger_integrand`, `schwinger_value`; H98 `cube_cells`; H99 `depth_falls`; H101 `earthed_sends_all_back`, `matched_swallows`; H102 `tenth_of_the_drain`; H103 `funnel_takes_its_narrow_end`; H104 `reading_stays_below`; H105 `cells_per_square_wavelength`; H106 `push_at_the_hump`; H107 `short_at_the_target`, `longer_elsewhere`; H108 `gain_from_gamma`; H109 `mixed_ways`; H110 `three_strong_pulses`, `three_ordinary_pulses`; H111 `wake_share`; H113 `passers_only_add`; H114 `swings_shrink`; H116 `mirror_twice`; H118 `levels_in_order`; H119 `half_select`, `two_quarter_turns`; H120 `barrier_lowered`; H121 `threshold_at_share`; H122 `cloud_dragged_all_the_way`; H123 `answers_apart`; H124 `pull_equals_push`; H125 `larger_grain`; H126 `strays_as_root`; H127 `there_and_back`; H128 `floor_under_strays`, `floor_goes_as_cube`; H129 `majority_errs_less`; H130 `stress_needed`; H131 `writes_in_flight`; H132 `knowing_reads_better`; H133 `carries_half_the_cloud`; H134 `atom_limit_shortfall`; H135 `standing_part_far_apart`; H136 `denominators_first_correction`; H137 `foretold_within`, `ladder_within`; H138 `unlike_nuclei_mass`, `unlike_term_nine_times`; H139 `unlike_kinetic_split`; H140 `ladders_on_one_line`; H141 `unlike_denominators_small`; H142 `mended_standing_agrees`, `muonic_remainders_small`; H143 `count_holds_far`; H144 `standing_denominator_share`; H145 `correction_exceeds_the_part`; H146 `two_curves_check`; H147 `kappa_scale`; H148 `two_curves_take_the_drift`, `two_curves_other_settings`; H149 `other_states_moving_small`; H150 `dt_ladder_two_curves`; H151 `far_apart_splitting`, `far_apart_factor`, `whole_at_once_referee`; H152 `ladder_product`; H153 `denominator_series`, `first_term_overshoots`, `like_remainder_account`; H154 `turned_cloud_underestimates`, `first_stage_account`; H155 `coupling_two_ways`, `soft_block_is_slow`, `speed_tolerance_account`; H156 `cells_by_spacing`, `spot_from_the_top`; H157 `burst_at_a_neighbour`, `clump_that_spares_the_neighbour`; H158 `level_and_slope_vanish`, `close_reading_account`; H159 `second_difference_of_a_swing`, `older_reads_account`; H160 `array_gain`, `share_error`, `noise_stood_account`; H161 `strain_of_a_standing_wave`, `heat_noise_account`; H42 `freed_energy_scales`; H56 `dicke_exponent_nonneg`, `dicke_diffusion_width`, `jolt_rate_nonneg`; Koide `koide_range`, `koide_is_45_degrees`, `three_cosines`, `koide_from_angle`; H32 `lightcone`; H33 `group_index`; H35 `bragg_in_step`; H36 `faraday_split`; H37 `cube_harmonics`). Commands are run from the repository root; the numbers are filled in from the runs and recorded in `analyzer/precomputed.json` under `hypotheses`.

| | Hypothesis | Status |
|---|---|---|
| A | An electron is a charge circulating at the speed of light, holding an exact orbit | **refuted** (sections 7 and 10) |
| B | The factor 3 of the Darwin term is the length of the spin, `s(s+1)/s²` | **refuted as a rule** (holds for spin ½ only) |
| C | The 0.3 to 0.7 mEh bias of the walkers comes from the extrapolation in the time step | **refuted**: it came from the limit on the reaction rate |
| D | A narrow guess for the nuclei made H₂⁺ come out too high | **supported** (study of the width) |
| H1 | The error of the nuclei-at-rest picture grows as `m/M` | **holds**: coefficient 0.40 to 0.47 over a factor 400 |
| H2 | The walkers' bias is the spread of the local energy squared, over the number of walkers | **half holds**: `1/N` for a narrow guess, but wide guesses carry 3–4 times more bias than their spread says (3.0 to 4.4 from the section's figures) |
| H3 | The energies of heavy nuclei stay correlated for a time that grows with their mass | **refuted** for the muonic ions (3 to 6 time units for all); H₂⁺ not settled |
| H4 | The Darwin term is proportional to `g − 1` (no term for spin 0) | **holds** in our own Klein–Gordon and Dirac solutions |
| H5 | Deterministic collisions forget like fresh ones: the velocity memory per collision is `(M − m)/(M + m)` | **refuted**: equal sharing holds, the memory does not |
| H6 | The `m/M` coefficient of H1 goes as `c∞ − b·√(m/M)` | **holds as a fit to the three muonic ions; its limit does not** (H122): the line carried to `m/M` = 0 gives 0.484 where the direct calculation gives 0.476, and it put our curve's lowest point 3 micro-units too low |
| H7 | The Pauli term with `g − 2 = α/π` gives the anomalous moment's part of the Lamb shift | **holds**: +67.7 MHz against +68 MHz |
| H8 | Without passing, the heavy ball spreads as `√t` (single file), with passing as `t` | **refuted**: no difference between the two; on a ring the spreading stops |
| H9 | The cage is a spring of gas pressure: the dip of the velocity correlation comes later as `√M` | **refuted as a local cage**: the dip moves with the ring's length; `√M` only on the long ring |
| H10 | Green–Kubo holds on the ring even where the `ρ` model fails | **holds** to 0.2 % (and in Lean) |
| H11 | A strong push travels faster than sound, at `U + √(U² + c_s²)` | **holds** to 1–4 % (7 % for the weakest push) |
| H12 | When the push stops, the front slows toward the speed of sound, not below | **holds** (within the noise of the front) |
| H13 | A whip: a row of ever lighter balls; the tip's speed is `(2/(1+r))^K`, up to `√(m_first/m_tip)` | **holds** exactly; Lean for each link |
| H14 | The whip for waves: a tapered string gains as `ρ^(−1/4)`; light in a narrowing guide gains field as `1/(w v_g)` until half a wavelength, then nothing passes | **holds**: string 5.9 against 5.6; light to 0.7 % (the string's excess resolved in H177: grid error, second order, plus a real excess of about 13 %/taper length from the taper's own phase) |
| H15 | Squeezing light (or a ball) between walls keeps frequency × length (speed × length) if done slowly, and gives more if done fast | **holds, and more strongly**: kept exactly at any speed; Lean |
| H16 | A pendulum whose string is pulled in keeps energy/frequency if pulled slowly, not if fast; de Broglie's clock gives `λ = h/p` | **holds**: 1.000 ± 0.003 slowly, 0.14 to 8.0 fast; Lean |
| H17 | A sudden change of the nucleus sends the electron to other states (bound: a jump; free: shaken off) by the overlaps; a slow change keeps it | **holds**: 0.7032 against 512/729 = 0.7023; slowly 0.997 |
| H18 | The moment of a sudden change matters only when the electron moves (a 1s + 2s mixture), not in a stationary state | **holds**: 0.20 to 0.54 with the 1s–2s period; 0.7032 at every moment from 1s |
| H19 | The direction of a kick to the nucleus matters for an orbital with an axis (2p), not for 1s | **holds**: 0.47 along the axis against 0.79 across at q = 0.2 |
| H20 | A field turned fast flips the spin with `sin²(θ/2)`; turned slowly, the spin follows | **holds**: 0.7500 fast, 0.0000 slowly; Lean |
| H21 | A driven system checked often enough stays put (Zeno) | **holds**: 0 → 0.9975 from 1 to 1000 checks; Lean `zeno_limit` |
| H22 | A flip at `τ` gathers spins with spread-out frequencies again at `2τ` (spin echo) | **holds**: 1.000 for fixed frequencies, 0.90 and 0.02 when they wander; Lean |
| H23 | Checks during a slow change of the nucleus keep the electron in the lowest state | **holds**: 0.87 without checks, 0.996 with 100 |
| H24 | Levels crossing at rate `v`: jump with `exp(−2πg²/v)` (Landau–Zener) | **holds**: to 0.002–0.004 over v = 0.2 to 30; Lean limits |
| H25 | Checks at the right rate speed a decay up (anti-Zeno) | **holds** for a band away from the level: rate 0.112 at τ = 1 against 0.005 and 0.003 at τ = 0.03 and 30 |
| H26 | A Rydberg packet returns every Kepler period `2πn³`, splits in two at `T_rev/4`, is whole but half an orbit late at `T_rev/2`, back at `T_rev` | **holds** at n = 30 (returns 1 % early, from the third-order part of the levels); smeared at n = 15; Lean `rydberg_spacing` |
| H27 | The echo of diffusing spins falls as `exp(−(2/3)Dk²τ³)` | **holds**: D = 0.494 back from the slope (set 0.5); Lean `echo_cube` |
| H28 | Checks stop tunnelling in a double well | **holds for checks of the well state** (0.996 with 1000); **reverses for sharp position checks** (0.87 at 30, 0.44 at 300) |
| H29 | A ball between a fixed and a shaking wall: bounded if the shaking is regular, growing without limit if random | **holds**: largest speed 10.6 after 10⁵ hits; random mean v² 52 015 against 50 004 |
| H30 | The index of refraction comes from electrons shaken sideways by the light: `n² = 1 + ωp²/(ω₀² − ω²)` | **holds** to 3–4 digits, n from 0.80 to 1.52; no wave in the stop band (decay 2.50 against 2.52); Lean |
| H31 | Springs stiffer one way give two indices (birefringence); equal springs one | **holds**: 1.1249 / 1.0801 against 1.1255 / 1.0801; Lean `stiffer_smaller_index` |
| H32 | The first front never outruns light, even where n < 1 | **holds**: front at 23.90 in the medium against 23.87 in vacuum; main signal at 28.8; phase velocity would give 21.9; Lean `lightcone` |
| H33 | A pulse near the spring frequency moves at `c/n_g`, `n_g = n + ω dn/dω` | **holds**: 1.2511 / 1.8393 against 1.2509 / 1.8396; at ω = 1.8 5.11 against 5.21, closing in as the pulse lengthens; Lean `group_index` |
| H34 | The absorption alone gives the refraction (Kramers–Kronig) | **holds** to 0.001–0.005 |
| H35 | Sheets of electrons half a wavelength apart turn light back, with nothing resonating | **holds**: transmission below 0.003 from ω = 2.7 to 3.0, centred where half a wavelength = spacing; transfer matrix to 0.005 outside; Lean `bragg_in_step` |
| H36 | A magnetic field along the beam turns the polarisation (Faraday) | **holds**: 0.5534 against 0.5535 degrees per unit length; Lean `faraday_split` |
| H37 | Stiffening springs give light at 3ω (∝ field³) and an index that falls with the light's strength (Kerr) | **holds**: power 2.93; n to 0.00002; Lean `cube_harmonics` |
| H38 | Light in a sea of free electrons behaves as a particle of mass ωp (`ω² = k² + ωp²`), as a particle that gets its mass from a field filling space | **holds**: mass² 0.999–1.000, pulse speed = k/ω to 3–4 digits (0.5 % at ω = 1.3), no wave below ωp |
| H39 | The vacuum as a medium (Euler–Heisenberg): light meeting a light beam head-on is slowed 4 times as much as by a static field of the same size; light moving the same way is not touched | **holds** (derived): 16 and 28 against 4 and 7, 0 for the same way; a 10²³ W/cm² laser gives `n − 1` = 3·10⁻¹⁰ |
| H40 | Light on light in the vacuum: a probe meeting a pulse head-on is delayed by `8aω∫E²dx`; moving the same way, nothing | **holds**: 0.2829 / 1.1325 against 0.2836 / 1.1344; same way 0.043 → 0.009 as the grid is halved (a grid error going to 0) |
| H41 | Light in a plasma ramp turns like a ball rolling up a hill (a mass that grows with x) | **holds**: echo delay 84.24 / 56.37 against 84.00 / 55.20 |
| H42 | The torn-loose part of H18b is most energetic when the change comes at the nucleus | **refuted**: its mean energy falls steadily through the passage (11.8 → 6.3·10⁻⁴), the classical estimate stays at 11·10⁻⁴; the remaining difference swings with n (H175) |
| H43 | An electron in a crystal pushed by a constant force swings instead of speeding up (Bloch) | **holds**: swing 80.12 against W/F = 80.20, period 126 against 125.7 |
| H44 | Sheets at random spacings damp light exponentially at every frequency (Anderson) | **holds**: damping per sheet constant from 10 to 80 sheets; ordered stacks clear at the same frequencies |
| H45 | The original resampling's bias follows redraws per unit time over walkers, `1/(Nτ)`; systematic resampling is flat | **holds in τ** (doubles as the step halves, at 1000 and 3000 walkers), **not clearly in N** (1000 and 3000 walkers alike); systematic flat to 0.2 milli |
| H46 | A Dirac particle's drift and trembling share c like the sides of a right triangle, `v² + (1/γ)² = 1`; the Dirac 1s energy is `mc²/γ` at the Bohr speed `Zαc` | **holds**: drift to 4 digits, trembling to 0.04–1.8 %, frequency 2E; our solver's 1s energy equals `√(1 − (Zα)²)` to 10⁻⁶ (to 2·10⁻⁵ near Zα = 1 as the nucleus shrinks); Lean |
| H47 | Every spin-½ particle moves at c and its mass is the rate at which it is turned around: speed = right-movers minus left-movers; turned as `sin²(mt)` | **holds**: right minus left = drift = p/E to 4 digits; turned at π/2m to 0.1 %; massless never; Lean |
| H48 | The range of a force is `ħ/mc` of its carrier | **holds**: decay 0.4582, 0.9797, 1.9898 against 0.4583, 0.9798, 1.9900 for masses 0.5, 1, 2 |
| H49 | The speed light lacks in matter is energy parked in the vibrating electrons: for light with mass, half the energy is electric, `v²/2` magnetic and `1/(2γ²)` in the electrons | **holds** to 3–4 digits; in the spring medium flow / energy = the pulse speed of H33 (0.7994, 0.5436, 0.1918 against 0.7994, 0.5436, 0.1920) |
| H50 | A twist in a chain of pendulums (nothing but Newton's mechanics) is a relativistic particle with the chain's wave speed for c | **holds**: speed 0.1926 … 0.9202 against `p/√(p² + M²)` = 0.1927 … 0.9205; contraction within 0.7 % of γ; Newton's p/M would give 2.36 |
| H51 | Three results are one formula: a Dirac particle pushed by a force F is not turned by its mass (and ends with negative energy) with `exp(−πm²/F)`: the Landau–Zener crossing of H24, the turning of H47, and Schwinger's exponent `exp(−πE_c/E)` with the critical field of H39; the same in a crystal (Zener breakdown) | **holds**: 0.0019, 0.0432, 0.2079, 0.5335 on all four digits, the same for equal `m²/F`; chain 0.0037, 0.0606, 0.2446, 0.4942 against 0.0036, 0.0602, 0.2454, 0.4954; Lean |
| H52 | In a travelling wave of light in matter, electric + springs = magnetic + electrons' motion; where no wave travels, motion = all the rest | **holds**: 0.5000–0.5002 against 0.5000–0.4998 in six cases; 0.5000 = 0.5000 in the stop band and below the plasma frequency; Lean `wave_virial` |
| H53 | A clock made of vibration (a pulsating pair in the pendulum chain) runs slow by γ when it moves, and weighs γ times more; also when set moving by a plain Galilean shove | **holds**: period/rest period 1.0485, 1.2501, 1.6661 against γ = 1.0483, 1.2500, 1.6667; shoved: speed = P/E to 4 digits, period 10.593, 11.231, 12.451 against 10.592, 11.233, 12.475; Lean |
| H54 | Which frequencies forget the mass: the pendulum's does (gravity pulls in proportion to mass), but in the quantum pendulum the mass returns as `−(n+1)/(8m)`; in atoms and molecules nothing cancels (`∝ μ`, `∝ 1/√μ`, `∝ 1/μ`) | **holds**: spacings to 10⁻⁵; 1s–2s = (3/8)μ; H₂/HD/D₂ vibration 0.8664, 0.7079 against 0.8661, 0.7074, rotation 0.7503, 0.5003 against 0.7502, 0.5004 (NIST); Lean |
| H55 | The atom's "same arm, same frequency": orbits of one energy take one time whatever their shape; off the `1/r` force they do not | **holds**: period 6.28319 for all four shapes, closed; spring π for every shape and energy; off `1/r` 5.446–5.553, not closed; levels independent of l to 2·10⁻⁷, split by l off `1/r` |
| H56 | Collisions and the line: the Doppler line of a colliding atom has the coherence `exp(−(ks/g)²(gt − 1 + e^(−gt)))`, narrowing to the diffusion width `Dk²` with many collisions; jolts to the swing's own phase broaden and shift it | **holds**: time to 1/e within 0.6 % over collision rates 0.01 to 100 (1.418 → 99.9; 0.5 % at rate 1, the others within 0.2 %); decay 0.0443, 0.460 against 0.0447, 0.460; shift 0.296, 0.835 against 0.296, 0.841; Lean |
| H57 | The distance from the nucleus is set by the shell (n²) and the orbital rotation (`(3n² − l(l+1))/2`); the electron's own spin moves it by a part of order α² | **holds**: ten states to 10⁻⁴; 2p with spin with or against the orbit differ by `1.6875α²` in distance (1.8·10⁻⁵ of it) and `α²/32` in energy |
| H58 | Light with mass in real metals: the alkali metals turn transparent in the ultraviolet at `2πc/ωp`; a magnetic field reaches `c/ωp` into a superconductor (nothing fitted; ωp from density and atomic weight) | **half holds**: alkalis measured/predicted 1.00 (Na), 1.10, 1.12, 1.23, 1.32 (Li); superconductors 1.28 (Al) but 2.5 (Sn, Pb) and 6.3 (Cd): right order, free-electron count too generous for the heavy metals |
| H59 | With a nucleus of real size the Dirac ground state lives on past Z = 137 and reaches `−mc²` at a critical charge | **computed**: Z = 169.7 (167.1 and 172.7 with the nucleus 0.8 and 1.25 times as large); the value "about 170" we had only from memory |
| H60 | The twin paradox in the pendulum chain: a clock sent away and thrown back by the chain's end has made `√(1 − v²)` as many swings as one that stayed | **holds**: 0.9540, 0.8001, 0.6007 against 0.9539, 0.8000, 0.6000; Lean `traveller_younger` |
| H61 | An atom held by a spring keeps the share `exp(−k²σ²)` of its line perfectly sharp, however long one waits and however hard it is knocked; a free atom keeps nothing | **holds**: late coherence 0.778, 0.366, 0.104, 0.018 (and 0.779, 0.369, 0.107, 0.020 with five times the knocks) against 0.779, 0.368, 0.105, 0.018; Lean `bound_line_floor` |
| H62 | A chain shaken below its mass gap lets energy in only above the amplitude `4·arctan(√(1 − ω²)/ω)`, and then as particles | **holds roughly**: a jump of two to three orders of magnitude at 0.985 (ω = 0.9) and 1.065 (ω = 0.6) of the predicted amplitude; but not zero below: a third harmonic leaks in as amplitude⁶ |
| H63 | A twist in a warm pendulum chain wanders as a particle of its own mass: `D = T/(M·g)` with M = 8 | **holds within the errors**: 0.961, 0.925, 0.974, 0.976 of the formula with 400 chains; 1.026, 1.038, 0.978 (± 0.035) with 1600: the first run's four low values were chance |
| H64 | Self-driven pendulums on a movable plate fall into step when the plate is light enough | **refuted as stated, holds in part**: with small swings they settle where their pushes on the plate cancel (order 0.03, a tenth of chance), whatever the plate; with swings above about 0.6 radians they fall into step (order 0.91, 0.998, 1.000 for plate mass 300, 100, 30; 0.52 at 1000 is not in step, and below 0.6 the starting phases decide, H176); without their own drive, neither; what lets them fall into step is that a real pendulum's frequency depends on its swing. The idealised case follows `√(1 − K_c/K)` to 0.003 |
| H65 | Spins on a lattice fall into step below `T_c = 2/ln(1 + √2)`, with Yang's exact magnetisation | **holds**: 0.9993, 0.9866, 0.9120, 0.7891 against 0.9993, 0.9865, 0.9113, 0.7848; above T_c it falls to the size a finite lattice allows |
| H66 | What being in step does: N swinging charges in step lose their energy to light N times faster; out of step they keep all but the part in step, `|Σa|²/(NΣ|a|²)`, for ever | **holds**: rates 1.000, 2.000, 5.000, 9.996 times one charge's; energy kept 0.2453, 0.9557, 0.8948, 0.8902, 0.9817 against 0.2441, 0.9561, 0.8942, 0.8931, 0.9803; Lean |
| H67 | The superconducting qubit is the quantum pendulum of H54: first step `√(8E_J E_C) − E_C`, each next step `E_C` smaller; a stray charge shifts the levels by an amount falling as `exp(−√(8E_J/E_C))` | **holds as a limit**: unevenness −1.61, −1.31, −1.15, −1.10, −1.04 E_C for E_J/E_C = 10 … 400; charge shift within 16 %, 11 %, 7 %, 5 %, 3 % of the formula for level 0 over nine orders of magnitude |
| H68 | A junction driven at a frequency falls into step with it: the mean turning rate sits exactly on n times the drive over whole stretches of current, of width `2·J_n(i₁/Ω)` for a fast drive | **holds**: on the steps the rate is n to 10⁻⁴ … 10⁻¹¹; widths within 2 % of Bessel for the fast drive, 2–26 % off for the slow one, as expected |
| H69 | Bell: answers fixed at the source give \|S\| ≤ 2; the pair of total spin 0 gives 2√2 | **holds**: all 16 sets of instructions give exactly 2 (Lean); from the state −cos(angle) to six digits and S = 2.828427; sampled 2.829 ± 0.006 against 2.001 ± 0.006 for a shared random direction; measured 2.42 ± 0.20 |
| H70 | When the push takes the time d/c to arrive, the distance decides: two swinging charges lose energy at `G(1 ± cos kd)`; half a wavelength apart, in step is the dark state; light is held between two charges; self-driven pairs settle in the state that sends out least | **holds**: rates within 3.5 % (the misfit is the delay itself); passed-over energy 0.106 at t = 158 against 0.104 at 157; share kept 0.479, 0.359, 0.183 against 0.485, 0.364, 0.185; self-driven pairs in opposite step where cos kd > 0 and in step where cos kd < 0, in all nine cases |
| H71 | A quantum jump is a swing of the charge cloud: in a mixture of 1s and 2p the cloud's centre swings at the jump's frequency, and the light of that swing by Larmor's formula takes the upper share down at `A·a²b²` | **holds for a slightly excited atom, fails for a fully excited one**: swing ±0.7450 at 0.37499; A = 6.2648·10⁸ per second against 6.2648·10⁸ measured; Larmor/A = a²b² to five digits; but an atom wholly in 2p does not swing and by this picture never starts, where real atoms decay at A from the first moment |
| H72 | Pulses that hit or miss a turning spin: in step they add up, half a turn late they cancel; pulses of random sign build up the same whatever the timing; a flip brings back what out-of-step spins seemed to have lost, in the opposite order | **holds**: built-up spin 3.03, 1.41, 0.84, 0.62, 0.87, 2.22 as the formula; random signs 1.35 … 1.20 against 1.35 … 1.20 with no trace of the timing; echoes 0.429 and 0.822 at t = 37 and 40 against 0.431 and 0.823 |
| H73 | The gap of a superconductor from one pairing equation: gap and T_c both go as `exp(−1/λ)`, their ratio `2Δ/T_c` goes to `2π/e^γ = 3.528` | **holds**: 3.819, 3.592, 3.532, 3.5279, 3.5278 for λ = 1 … 0.15; the gap near T_c is 3.038·T_c·√(1 − T/T_c) at 0.98 T_c against 3.06 in the limit |
| H74 | The flux quantum is h/2e because the carriers are pairs: two attracting electrons on a ring have an energy that repeats with half the period | **holds**: (E(½) − E(0))/(E(¼) − E(0)) goes 3.99, 2.34, 1.01, 0.094, 0.0006, 0.0000 as the pair shrinks from endless to 0.7 sites on a ring of 16 |
| H75 | Grover's search is a rotation: the marked item is found after `(π/4)√N` steps | **holds**: 3, 12, 50, 201, 804 steps for N = 16 … 1 048 576, chance 0.961 … 1.000 as `sin²((2k+1)θ)`; twice as many steps undo it |
| H76 | Three spins (GHZ): instructions fail in every single run | **holds**: XYY, YXY, YYX are −1 and XXX is +1 with no spread; of 64 sets of instructions 8 give the first three, all with XXX = −1; Lean |
| H77 | A spin turned once round has changed sign; it is back after two turns | **holds**: direction back at one turn (10⁻¹⁶) with brightness 0.000000; brightness 1.000000 at two; spin 1 is back after one |
| H78 | Aharonov–Bohm: a flux through the hole of a ring changes what gets through, with no field on the path | **holds**: 0.942, 0.524, 0.037, 0.004, 0.000 for F = 0 … ½ and back, period 1; the same to 10⁻¹⁵ wherever the phases are put |
| H79 | Casimir: a wall in a chain is pulled towards the nearer end with the force `π/24·(1/d² − 1/(L−d)²)`, from the zero-point energy of the modes alone | **holds**: ratio 1.047, 1.011, 1.003, 1.0004, 1.0001, 1.0000 for d = 5 … 300; the rest of one stretch's energy is −3.272·10⁻⁴ against −π/(24d) = −3.272·10⁻⁴ |
| H80 | What limits the qubit of H67: its phase fades as `\|J₀(εt/2)\|` from a stray charge, with a time that grows exponentially with √(E_J/E_C); the unevenness sets how fast it can be flipped: spill into the third level of the order `(W/a)²/2` | **holds** above E_J/E_C = 20 (contrast 0.7652, 0.0001, 0.3971 as Bessel); time to 1/e from 1.7 ns to 47 microseconds to 5 ms; spill 0.050, 0.0104, 0.0027, 0.0004 for flips of 5, 10, 20, 50 ns against 0.042, 0.0105, 0.0026, 0.0004 |
| H81 | Two alike at a half-silvered mirror: bosons leave apart with the chance `(1 − v)/2`, fermions `(1 + v)/2`; light from N swingers out of step bunches as `2 − 1/N` | **holds**: 0.0000 … 0.5000 and 1.0000 … 0.5000 as the formulas to four digits; 1.000, 1.498, 1.800, 1.956, 1.991 against 1, 1.5, 1.8, 1.95, 1.99 |
| H82 | What a plate can remember: a magnetic plate below T_c keeps a bit written by a pulse above a threshold; above T_c nothing; a copper plate keeps only its currents, for `μ₀σL²/π²` | **holds**: pulses of 0.25 and 0.5 leave −0.98, pulses of 1 and 2 leave +0.99, and an opposite pulse writes it back; at T = 3 all end near 0; copper 0.0076, 0.76, 76 ms for 1, 10, 100 mm |
| H83 | Atom and field as one thing: the upper share falls as `exp(−Gt)` whatever its start, also from 1, while a fully excited atom never swings; the line is G wide; the very start is quadratic | **holds**: 0.972, 0.832, 0.614, 0.371, 0.1353, 0.0180 against 0.951, 0.819, 0.607, 0.368, 0.1353, 0.0183; line 0.102 wide for G = 0.1; start `g²Nt²` to 0.1 % |
| H84 | The localisation length in a disordered chain is `24(4 − E²)/W²`, 9 % longer at the middle of the band | **holds for weak disorder away from the band's edge**: 0.98–0.99 of the rule; 1.093, 1.081, 1.066 at E = 0; fails near the edge (1.08, 1.56 at E = 1.8) |
| H85 | The Hall conductance of a filled band is a whole number, a winding of the band's state, and does not move when the lattice is spoiled | **holds**: −1, +2, −1 (flux ⅓); −1, −1, +4, −1, −1 (⅕); +2, −3, +2, −3, +2 (⅖); −1, −1, −1, +6, −1, −1, −1 (1/7), each to six digits, the same with an uneven potential, and as `r = q·s + p·t` gives up to one overall sign |
| H86 | Bosons in a bowl: below `T_c = (N/ζ(3))^(1/3)` the share `1 − (T/T_c)³` sits in the one lowest state | **holds as a limit**: 0.9916, 0.8724, 0.4814, 0.1334 for N = 10⁷ against 0.9920, 0.8750, 0.4880, 0.1426; with the finite-size term derived here, to 0.0001; a remembered coefficient for that term was wrong |
| H87 | A memory made of a signal on its way: a line holds (transit time)/(time per bit) bits; fed back as it is, the pattern is lost in a few passes; decided against a threshold and written afresh, it is kept; with more noise it is lost at `½·erfc(d/(2√2·s))` per bit and pass | **holds**: wrong bits of 64 after 1, 2, 3, 5, 10, 20, 50, 200 passes: 0, 0, 0, 14, 8, 26, 30, 29 fed back, 0 throughout when written afresh; error rate 6.04·10⁻⁴ against 6.09·10⁻⁴ |
| H88 | N cables round a plate give N signals that can be told apart, not N², and no more than about two per wavelength of the plate's width | **holds**: 5, 10, 19, 39, 40, 40, 40 for N = 5 … 320 (ceiling expected 38); facing edges 25, 17, 7, 34, 14 against 24.7, 16.6, 6.5, 33.1, 13.0; round plate 19–24, 37–45, 76–85 against 21, 41, 81 |
| H89 | A twist and a counter-twist in the pendulum chain pass through each other with shapes and speeds unchanged, each moved ahead by `2√(1 − v²)·ln(1/v)` | **holds**: moved ahead 3.150, 1.675, 0.812, 0.259 against 3.154, 1.680, 0.817, 0.268; speeds 0.2000, 0.4000, 0.5999, 0.7999 after; 10⁻⁸ of the energy left as ripples |
| H90 | Two junctions in a ring carry at most `2\|cos(πF)\|` without a voltage, F the flux in units of h/2e | **holds**: 2.001, 1.849, 1.418, 0.779, 0.081 against 2, 1.848, 1.414, 0.765, 0, repeating at F = 1; the voltage above it follows `½√(I² − 4cos²πF)` to 1 % (a first prediction left out the ½) |
| H91 | Charge stored where two pulses meet, by a threshold between one pulse and two: written by timing, read by echo; N + N lines reach N × N cells | **holds**: charge 0.376–0.377 at the four meeting places and 0.0000 elsewhere; 8 of 8 bits read back; 6 chosen crossings of 16 charged, none when mistimed by two pulse widths |
| H92 | N cables round a plate, timed so their waves meet in step at a chosen point, charge a spot 0.36 wavelengths across there and nothing else; the cells that can be written one at a time number about area/(λ/2)²; with fewer than two cables per wavelength of rim, cells are lost | **holds, except the last part, which is refuted**: spot 0.36, rings 0.162; all 737 cells tried are written alone with 60, 120 and 240 cables, and 733 with only 30 (120 would be two per wavelength); it fails below about 20 cables (293 at 20, 28 at 16, 0 at 12) |
| H93 | Reading the plate of H92: cell by cell with the same timing, stray signals from the other written cells add as the square root of their number; or all at once from the table of N × N paths | **the first is refuted, the second holds**: cell by cell, 0 wrong of 737 with 1 % written but 244–361 wrong with 5 % (the strays all have the same sign and add in proportion to their number); from the table, 96, 12, 0, 0, 0 wrong for 20, 24, 26, 27, 28 cables and none above, with half the cells written |
| H94 | Reading by the peak itself: written cells that answer as the square of the field (at twice the frequency) or only above a threshold are read right cell by cell, where an answer in proportion fails | **holds for the threshold, in part for the square**: threshold, 0 wrong of 737 at every share written from 30 cables on; square, 0 wrong up to 20 % written with 60 cables and up to 50 % with 120, but 8.6 wrong at 50 % with 60; the strays of the square were predicted at 0.06 and are 0.32, with one sign after all |
| H95 | Two or three cables: with one frequency they hit many places at once; with one short pulse each, three pulses meet in one point and write most cells alone | **holds for one frequency; for pulses three are not enough, four are**: one frequency, no cell alone with 2, 3, 4 or 6 cables; pulses, 0, 117, 737, 737 of 737 cells alone with 2, 3, 4, 6 cables (three write all 737 only if the pulses did not weaken with distance); the same with the real wave in the plane and its wake (148, 737, 737); 39 of 40 targets at pulse widths down to 0.025; timing must hold to 0.2–0.3 of a pulse width |
| H96 | The isotope effect: `T_c ∝ M^(−a)` with a = ½, and with the electrons' own repulsion `a = ½(1 − (μ*/(λ − μ*))²)`, `μ* = μ/(1 + μ ln(W/w_D))` | **holds**: a from T_c(M) agrees with the derived formula to four digits (0.5000, 0.4563, 0.3588, 0.2381, −0.019, −0.576); a superconductor although μ > λ; mercury measured a = 0.44 ± 0.03 (read off a figure) |
| H97 | The electron's extra magnetism from one quantum of its own field: the part of the loop that looks like `σq/2m` is `α/2π`, for any mass | **holds**: 1.000000 times α/2π at small momentum transfer, for masses 0.01, 1 and 206.768 (the matrix algebra done numerically); α/2π is 0.152 % above the measured electron value and 0.387 % below the muon's |
| H98 | Timed pulses of sound in a block: four shells meet in a point, five or six senders write every cell alone; cells = volume/width³; echoes from the faces spoil some | **holds in the middle half of the block**: targets written alone 0, 30, 40, 39, 40 of 40 for 3, 4, 5, 6, 8 senders; with each face sending the shells back once 9, 32, 21, 34 of 40; a first run over the inner 0.8 wrote none alone (the nearest sender's pulse alone passes the threshold round it) |
| H99 | Electric pulses inside a conductor do not meet as waves: beyond `gL/c` of a few (g = conductivity/ε₀) the middle is the weakest place and the surface the strongest | **holds**: middle over its neighbour 2.000, 1.903, 1.726, 1.250, 0.997, 0.991 for gL/c = 0, 1, 3, 10, 30, 100; copper has gL/c = 2·10⁹ for 10 cm and lets a gigahertz in by 2 micrometres |
| H100 | One cable and a closed plate's own echoes: the recording of a pulse from the target, played backwards from the cable, piles up at the target; the peak over the rest grows as √(recording time); an irregular plate does better | **holds in the main, two parts wrong**: peak over the field elsewhere at that moment 6.7, 13.0, 20.6, 22.7 for 2, 8, 32, 96 crossings (√ at first, then it levels off, which we had not predicted); all 4 targets written alone with one cable from 32 crossings; the plain rectangle does as well as the irregular plate (25.2) |
| H101 | Earthing the walls does not remove the echoes: a line ending in R sends back `(R − Z)/(R + Z)`; only R = Z swallows; a matched wall met at the angle θ sends back `(1 − cos θ)/(1 + cos θ)`; echoes at a tenth are harmless in the block | **holds**: −1.0000 earthed, 0.0000 matched, +1.0000 open, the rest to four digits; at 0°, 30°, 45°, 60°, 75°: 0.001, 0.072, 0.170, 0.322, 0.509 against 0, 0.072, 0.172, 0.333, 0.589; with echoes at 0.3 or less, 40 of 40 targets written alone |
| H102 | What is left sloshes like waves in a pool: an earthed edge keeps it for ever, matched drains along the length D empty it as `exp(−t/τ)`, `τ = πA/(c·a·D)` | **holds in kind, the formula only roughly**: all earthed, energy 1.0004 of the start after 12 crossings; with drains τ = 38.5, 13.8, 2.41, 1.09, 0.21 against 25.1, 8.4, 2.79, 1.40, 0.69 (small drains swallow less than the rule says, a whole matched edge three times more) |
| H103 | A funnel into a cable: passes a wave that comes straight in if it narrows gently, nothing if the cable is under half a wavelength wide; does not squeeze sloshing waves into a narrow cable | **holds** (one number off): sent back 0.670 for a sudden narrowing to a fifth, 0.637 for a funnel 3 wavelengths long, 0.079 for 10 (predicted below 0.05), 0.000 for 20, and 0.987 into a cable too narrow; the pool empties with τ = 61 through a funnel of mouth 0.5 into a channel of 0.1, against 49 for a plain drain of 0.1 and 8.0 for one of 0.5 |
| H104 | The whole chain with real waves: sixteen cells written by four timed pulses each, read back by the peak, the reading writing nothing | **holds**: charge 0.052–0.076 at the 7 cells aimed at and 0.000 elsewhere in the storing square; 16 of 16 bits read back; charge added by the readings 0.0000 (a first run, with storing material right up to the cables, failed: charge all round the cables) |
| H105 | The plate of H104 pushed: cells closer together, and errors in the timing of every pulse | **holds better than predicted for the spacing, as predicted for the timing**: all 16 cells written and read right down to 0.02 apart (0.27 wavelengths; errors were predicted there), 16 written right at 0.01 after the fix (12 before); timing errors of 0.05 to 0.3 pulse widths: 16 of 16, at 0.5: 15 of 16 |
| H106 | The storing material as an actual two-state element pushed by the arriving pulse: a sharp least size, a usable range up to about twice that, the way back by an upside-down pulse; rattling with light friction; one way only when pushed by the field squared | **holds in the main, with one thing unforeseen**: a pulse much shorter than the element's own time never carries it over (up to 12 times the static push); for pulses as long as that time the range is 1.90 and 2.19 times the least size and the upside-down pulse carries it back; light friction narrows the range to 1.08 only for slow pulses; the squared push has one threshold and no way back |
| H107 | Pulses that spread, sent stretched so that they are short only at the target: width `w√(1 + ((x − X)/L)²)`; on the plate three cables then suffice and the zone by the cables is spared | **holds**: widths to four digits; three cables write 117, 727, 737, 737, 737 cells alone for no spreading and L = 10, 3, 1, 0.3; the zone by the cables is written for 54 targets instead of 737 |
| H108 | The field that ends superconduction, from the gap's entropy alone: `B_c²/(μ₀·γ·T_c²) = 0.473`; metals of weak attraction within 10–15 %, lead and mercury well above | **holds in the model; mostly against measurement**: 0.4729 from the entropy, the same as `(3/2π²)(gap/kT_c)²`; measured over the model's: Al 1.06, Zn 0.88, Cd 0.91, Sn 1.06, In 1.16, Pb 1.29, Hg 1.31; Ga 0.73 with one table's critical field and 0.96 with another's |
| H109 | The writes of H104 can follow each other in a stream, a few pulse lengths apart, without disturbing each other | **refuted**: clean only at a spacing of 1.0 (the crossing time is 1.5); 16 of 16 cells right but stray charge at 0.37; 13 of 16 at 0.3 and 0.13; 7 to 9 of 16 from 0.1 down; two quartets 0.1 apart already spoil 4 cells |
| H110 | What spoils the stream: three pulses stronger than at their own targets; and with 8 or 12 cables (threshold at the same share) the stream is clean at the spacings 0.37 and 0.13 | **half holds / holds in part**: with one cable silent 46 % of the stray charge remains at 0.3 but 1 % at 0.13; with 8 and 12 cables no stray charge at 0.37 and 0.13 (four cables: 4 and 90 cells' worth), but at 0.13 one written cell in seven is cancelled by the other writes' pulses passing through; all fail at 0.05. A fault in our simulation (pulse height depending on direction on the grid) found and fixed on the way |
| H111 | With pulses that swing one way only, passing pulses cannot cancel a write; the price is some stray charge at the spacing 0.13, none at 0.37 | **refuted where it matters**: no cell is left empty, but the wakes of the pulses lift the field over the threshold everywhere: the whole storing square is written at 0.37 and 0.13 alike (stray charge 250 000 cells' worth). A one-signed pulse in a plate leaves 17 % of its top behind it after 0.37 and 12 % after 1.1; a push and pull leaves under 1 % |
| H112 | In a solid block a one-signed pulse leaves no wake (known); in a plate it leaves about √(w/time) of its top | **holds**: block −0.000 and +0.005 of the top at 0.13 and 0.30 after it; plate 0.40 and 0.25 (the rough estimate gives 0.48 and 0.32, a fifth too much) |
| H113 | A stream of twelve writes in a block with eight senders: one-signed pulses never lose a target but pile up; two-signed leave fewer strays but lose targets at short spacings | **mostly holds** (four random sets of targets): one-signed: 12 of 12 always, clean at the spacing 0.37, then 1–3 %, 43–59 %, 64–91 % of the points written by mistake at 0.13, 0.05, 0.02; two-signed: under 2 % strays down to 0.05, but targets lost at 0.13 in three sets of four (7 to 12 written) and at 0.37 in one (not predicted) |
| H114 | With 26 senders in place of 8 both failures of the stream shrink (the passing pulses' sum grows as N, its swings as √N) | **holds for one-signed pulses, half for two-signed** (four random sets): one-signed: clean at 0.37 and 0.13 in all four sets, 2–7 % strays at 0.05 (8 senders: 43–59 %; under 5 % predicted); two-signed: no strays at any spacing, but 12, 11, 10, 11 of 12 targets written at 0.13 where all twelve were predicted (the first set alone had agreed) |
| H115 | Many more senders, as in an array of aerials, can take the place of a quiet block (98 senders) | **holds for two-signed pulses, better than predicted**: a burst of twelve writes one pulse length apart all written and nothing else (two sets); with the threshold lowered from 0.875 to 0.6 of the sum, forty writes at once: 40 of 40 and no strays, eighty: 79 of 80 and 1.4 % strays. Our estimate of the limit from the stray field alone (55 at once at the share 0.875) was wrong: targets are lost first (34 of 40). One-signed pulses: 9–13 % strays at 0.02 (H126: "no strays" was among 86 points; with 2000 places about one in a thousand is written by mistake at forty at once, none at twenty) |
| H116 | Echoes from the block's faces (first order) do not harm the stream of H115 when the faces send back 0.1 or 0.3 of a pulse; faces that send everything back cost a few targets and some strays | **holds, and better than predicted for full echo**: a lasting stream of 160 writes: 160 of 160 with 0.3, 158 of 160 with 1.0, nothing written by mistake in either (largest stray field 44.5 and 55.6 against 58.8). A first trial with a short burst showed no effect at all and was not a fair trial: most echoes arrive after the burst |
| H117 | In the plate's stream a threshold at 0.6 of the sum keeps written cells from being emptied, at the price of stray charge, more with 8 cables than with 12 | **holds**: no written cell emptied in any of three bit patterns; 12 cables: 15, 16, 16 cells right of 16 (at 0.875: 15, 13, 14) and all 48 bits read right; 8 cables: 11, 10, 8 right (at 0.875: 15, 15, 15), stray charge of 2 to 6 cells' worth |
| H118 | Reading in a stream, the array listening the way it sends: 12 cells one pulse length apart all read right; 40 with at most two misread; the reading writes nothing | **holds**: 12 of 12 in three sets; 40, 40, 39 of 40; the field at the cells stays under the writing threshold (at most 54.7 of 58.8). With 80 cells: 80, 77, 74 |
| H119 | A magnetic grain can be the storing element (threshold, coincidence, a lasting state) if the pulse is as long as the grain's own time; a single free spin cannot | **holds**: the threshold follows the known curve within 1 %; a pulse of 0.35 alone does nothing, two together turn the grain and it stays, the two apart do nothing; pulses up to the length 1 (in units of 1/γH_k) never turn it, one-signed ones do from 2, two-signed ones are irregular at 2 to 5 and regular from 10 (0.57 ns at 0.1 tesla). A free spin turns by the pulse's area: no threshold, and two pulses add whenever they come |
| H120 | Sound chooses the place and a weak steady field the direction: strain pulses that lower a magnetic grain's hold on its easy axis turn it only where they meet, with a steady field of 0.3 (below the threshold 0.5) over the whole block | **holds**: the field alone, one strain pulse, two pulses apart, and strain without the field (even 0.9) do nothing; two pulses together turn the grain and it stays; it turns from a strain effect of 0.42 and not at 0.38 (0.4 predicted); the field's direction decides which way; pulses that swing both ways work from 10 time units a half |
| H121 | Magnetic grains that follow their equation of motion, in the stream of H115 (98 senders, forty writes one pulse length apart, strain pulses, a steady field): as the ideal threshold with pulses 30 time units wide; some targets missed with 10 | **holds, and better than predicted at the width 10**: 40 of 40 targets turned and none of 86 other points, at both widths, in two sets |
| H122 | What sets the 0.4842 of H6: the cloud's following of the nuclei at the bond length, `⟨−∇_R²⟩ + ¼⟨−∇_r²⟩`, predicted between 0.479 and 0.489 | **the claim holds, the number does not**: the bracket is 0.4758 at R = 2 (0.4996 far apart); averaged over the vibration it gives the published energies of H₂⁺ and D₂⁺ within 1.5 and 1.1 micro-units with nothing fitted; the 0.4842 was an extrapolation 1.7 % too high. For the muonic ions first order leaves 0.02 to 0.05 (0.02 at most was predicted) |
| H123 | Reading magnetic grains in a stream: a grain against the steady field leans further under a weak strain pulse than one with it and answers with sound; forty reads one pulse length apart, at least 36 of 40 bits right at the strength 0.3 | **the grain's answer holds (5.3 and 7.4 times larger; no grain turned by reading); the stream as first heard is refuted (20 to 29 of 40), and holds when the listener goes by the answer's shape**: 40, 39, 38 of 40 at the strength 0.3 and 40, 40, 38 at 0.2, three sets. The fault was in my listener, which took the lowest level |
| H124 | A sender that ends at rest sends as much pull as push, whatever its size; a sender much larger than the pulse length, pushed out and left out, spreads the pull thin (weaker by about pulse length / radius) | **holds**: the time sum of the far pressure is zero in all eight cases (under 0.0002 of the sum of its size); largest pull / largest push for "out and stay": 0.99, 0.80, 0.34, 0.09 for balls of 0.2, 1, 5, 25 pulse lengths; "out and back": 2.2, 1.9, 1.3, 1.1 |
| H125 | Heat against the grains: the hump of a grain against the steady field is 0.11 to 0.14 (0.5 in no field); crossing rates follow exp(−hump/kT); ten years' keeping needs a grain of about 25 nm, which reading and the strays of writing would turn, and 60 nm cures it | **holds, with one prediction wrong**: hump 0.133 (the grain with the field 0.547, not over 0.7 as predicted); noise checked against Boltzmann (0.7647 against 0.7643); rate slope −0.91, f0 = 0.062 per time unit; 25.1 nm for ten years, at which a read at 0.3 turns 1.3 in a thousand and the worst write stray 19 in a hundred; at 60 nm 2.5 in ten million |
| H126 | Cells of many grains with a spread of holds, in the writing stream of forty at once: the worst target cell and the worst other place stay apart for spreads of 2 % and 5 % | **partly refuted, and it corrects H115 and H121**: on average 0.99 of the grains in target cells turn and 0.005 elsewhere (spread 5 %), but with 400 and 2000 other places instead of 86 the worst stray passes the threshold itself (0.403, 0.410, 0.459): about one place in a thousand is written by mistake with forty writes at once (0.0015 and 0 of 2000). With twenty at once the worst of 2000 reaches 0.32 of 0.4, with ten 0.21 |
| H127 | The whole chain with magnetic grains in one block, all in streams: write a pattern, read it, erase it with the steady field turned, read again | **holds but for one read**: written 17 of 17 and 23 of 23 with no other grain turned; read 40 and 39 of 40; erased completely; the emptied block read as empty in 39 and 37 of 40 cells (38 predicted); no grain changed by any reading |
| H128 | How many writes at once, honestly: twenty at once stands with 20 000 places; the number at once goes as the number of senders (218 senders with forty as 98 with eighteen) | **(a) holds, (b) refuted as a law**: worst of 20 000 places 0.357 and 0.331 of the threshold 0.4, none past; 218 senders with forty writes: none of 2000 past (worst 0.30, 0.33), but the typical field is 0.054, not 0.046. Measured: (typical)² = 0.359/senders + 0.00148; the second part does not fall with the senders. It is the sending surface's own converging shells: with pulses half as long it fell tenfold (eightfold predicted) |
| H129 | A misread belongs to the order of the reads, not to the cell: the majority of three reads in three orders reads 40 of 40; so do reads four pulse lengths apart | **holds for the majority; the spacing helps but not wholly**: single streams 37 to 40 of 40; majority of three 40 of 40 in all four cases, no cell misread in more than one order; two apart 39, 40, 40, 40; four apart 39, 40, 40, 40 (40 predicted in all) |
| H130 | (An estimate, not a test.) How strong the sound must be, with looked-up values for two magnetostrictive alloys; by hand first: Terfenol-D 10 to 30 MPa and 1 to 100 pJ a write, Galfenol 5 to 10 times the stress | **as estimated**: Terfenol-D with an anisotropy field of 0.1 T: 17.7 MPa where the pulses meet (0.18 MPa from each sender), strain 6·10⁻⁴, 12 pJ a write, 2.9·10⁸ writes a second in a block 0.1 mm across; Galfenol 120 MPa. Some constants are from memory |
| H131 | The lasting stream against some 4100 places (5000 asked): a write every 6 pulse lengths is as a burst of twenty (worst place 0.34 to 0.39, none past 0.4); a write every 3 puts 1 to 6 places in a thousand past 0.4 | **safer than predicted for the places, one target lost**: every 6: worst place 0.273 and 0.298, typical field 0.046, weakest target 0.54; every 3: no place of 4042 and 4171 past 0.4 (worst 0.395, 0.355), but in one set a target reached only 0.293 and was not written (1 of 960 with four further sets); every 5 and every 4: no place past 0.4 and no target lost in four sets each |
| H132 | A listener who knows what was sent works out each cell's expected answer (up and down) from the strain's course there, and reads 40 of 40 in at least eleven of twelve single streams | **better, not faultless**: 475 of 480 bits right against 464 for the plain shape listener (misreads 1.0 % against 3.3 %); 40 of 40 in seven of twelve streams, 39 in five; its shares are not within 0.3 of 0 and 1 as predicted (down cells −0.24 to +0.88, up cells +0.30 to +2.06) |
| H133 | The reduced mass first: with the light particle counted from the midpoint, "nuclei at rest" is solved with the reduced mass, which makes each nucleus carry half the cloud (mass M + m/2) and scales the curve; the muonic remainders of H122 shrink from −6015, −1707, −823 micro-units to about −1800, −500, −250 | **holds in the main, two of three just outside the stated ranges**: −2149, −724, −381 micro-units (ranges −1200 to −2400, −300 to −700, −150 to −350), all negative; H₂⁺ and D₂⁺ −1.45 and −1.08. Seen afterwards: what is left goes as (m/M)^1.5 with the coefficient 0.054. **That law was then tested on levels not used:** the first excited vibration of H₂⁺ and D₂⁺ (published), predicted −1.4 and −0.5 micro-units further off than the lowest; found −1.06 and −0.45 (no such term: 0) |
| H134 | The cloud's lag behind the moving nuclei, computed from the light particle's other states with nothing fitted: a(R) about 0.15 at the bond length; within 20 % of the muonic remainders of H133 and within 30 % of the H₂⁺ and D₂⁺ level differences | **the lag is there and of the right size for the heavy pair; it is half of the muonic remainders**: a(2) = 0.087; lag −1035, −430, −249 micro-units against remainders −2149, −724, −381; H₂⁺ and D₂⁺: level differences −0.91 and −0.33 against −1.06 and −0.45, and what is left is the same for both ions and both levels (−0.95, −1.10, −0.91, −1.02: the curve's error). What is left for the muonic ions is 0.09·(m/M)² in all three. H133's coefficient 0.054 was a blend of the two |
| H135 | The whole second order of the nuclei's motion: a standing part c2(R) and a mixed part beside the lag; c2 → 1/8 far apart; together they meet what H134 left for the muonic ions (−1114, −294, −133 micro-units) within 25 % | **c2 holds (0.129 at R = 12, 0.083 at the bond length); the two parts together overshoot by 26 to 28 %; the standing part alone meets the three within 15, 3 and 2 micro-units** (**corrected in H142**: the standing part was 4 to 6 % too large by a fault of ours; mended, the overshoot is 24, 22, 21 % and the standing part alone misses by 26, 18, 10). With the mixed part as we derived it, +0.025·(m/M)² is left in all three; a term of that order and sign (the nuclei's energy in the lag's denominators) was missing; H136 computes it to first order and it takes away half, and shows the standing part's lone fit to be an accident |
| H136 | The nuclei's own energy in the lag's denominators, to first order: +95, +28, +13 micro-units for the muonic ions (each within a factor 1.5), about a third of what H135 left | **the term is there and larger than the rough figure**: +142, +43, +21 (factors 1.5, 1.55, 1.6 over the figure), about half of what H135 left. With all parts counted +169, +36, +14 micro-units remain (0.4, 0.15, 0.09 % of the whole distance from "nuclei at rest, then vibration"), all positive (**corrected in H142: +129, +21, +6**, the standing part having been 4 to 6 % too large by a fault of ours). The fit of the standing part alone in H135 was an accident: with this term it is off by −127, −46, −23 |
| H137 | A level foretold and then looked up: with the whole chain and the curve's error taken from H₂⁺ and D₂⁺, the published lowest level of T₂⁺ is the computed one less 0.91 micro-units (within 0.05), the first excited one less 1.00 (within 0.08) | **holds**: foretold −0.599506929 and −0.593589941; published −0.5995069101 and −0.5935899278: 0.019 and 0.013 micro-units from the foretold values. The source also gives the lowest point of the resting-nuclei curve, −0.602634619, which puts our curve's error at 0.92, as the levels had said. Up the ladder (17 levels, a span of 72 630 micro-units) every level is within 1.42; the forecast of a remainder growing evenly failed from v = 5 (it flattens); hops of 0.2 from v = 11 were our curve's coarse grid past R = 4, foretold to go with a finer one, and went |
| H138 | Unequal nuclei: DT⁺ is the chain with like nuclei of mass 2μ plus one new term, −(1/8)(1/M_d − 1/M_t)²⟨P_R²⟩ in closed form (a sum rule); with it the published DT⁺ ladder lies on the T₂⁺ line within 0.03 micro-units (v = 0 to 6) and 0.06 (v = 7 to 12) | **holds, more closely than stated**: all 13 levels within 0.007 of the line. Without the new term they are off by 0.010 to 0.118, so the term (−0.008 at v = 0 to −0.113 at v = 12) is confirmed to about a twentieth of itself. HD⁺, foretold before lookup within 0.03: the five published levels are 0.021 to 0.031 below the foretold values (four inside, v = 3 just outside), all on one side: a further part of the unlike term, constant up the ladder, is missing |
| H139 | The standing and mixed parts of the unlike term (written in H138 before they were derived): −0.02 to −0.03 micro-units for HD⁺ (v = 0 to 4), −0.002 to −0.004 for DT⁺; the sum rule H138 leaned on holds in our Gaussians within 2 % | **holds** (the sum is 0.5000): −0.027 to −0.034 for HD⁺ and −0.0030 to −0.0057 for DT⁺ (the upper levels a little over the stated ranges). With them the five HD⁺ levels are +0.001 to +0.012 from the T₂⁺ line and the 13 DT⁺ levels within 0.004. A rough figure of ours made in between (−0.007) was wrong by a factor 4 |
| H140 | The ladders against the T₂⁺ line: H₂⁺ lies +0.005 to +0.03 micro-units above it at every level v = 0 to 9 (the reading of H139); D₂⁺ between −0.003 and +0.010 (v = 0 to 12); HD⁺ with all unlike parts between −0.01 and +0.02 (v = 5 to 10) | **the first is refuted, the other two hold.** H₂⁺ is +0.011 to −0.006, mean +0.002, inside the foretold band at 3 of 10 levels: the offset read from its two lowest levels was scatter. D₂⁺: −0.0025 to +0.0026, mean +0.0001. HD⁺: −0.001 to +0.013, mean +0.005, unexplained. In all, 47 published levels of four ions within 0.013 of one line. The scatter level to level, about 0.005, foretold to go with a finer curve, did not; it is the dropping of near-dependent Gaussians (with the limit at 10⁻⁹ it is 0.016, at 10⁻¹² 0.001 to 0.003, and there HD⁺'s +0.005 stands out as real) |
| H141 | The nuclei's energy in the unlike term's denominators: about +0.001 micro-units at every level of HD⁺, at most a third of the +0.0047 by which HD⁺ sits above the line | **holds**: +0.0010 falling to +0.0006; HD⁺ stays +0.0038 above the line on average, unexplained |
| H142 | A fault of ours in the standing part of H135 (a second difference taken across a change in the count of Gaussians kept), mended; then c2(2.5) at the limit 10⁻⁹ is 0.088 within 0.002 and the standing part of ppμ agrees within 1.5 % between the limits 10⁻¹⁰ and 10⁻¹² | **holds**: 0.0882; −1088.9 and −1087.6 (0.12 % apart). **The muonic numbers of H135 and H136 were 4 to 6 % off in the standing part**: mended, it is −1089, −276, −123 (not −1129, −291, −131), and after all parts +129, +21, +6 micro-units remain (not +169, +36, +14). A second mend (the same combinations, not only the same count) removes the last wobble: the standing part is −1087.63, −275.97, −122.85 under all three limits and +127, +21, +6 remain |
| H143 | How far up the HD⁺ ladder the count in powers of (1/M₁ − 1/M₂) holds: within 0.02 micro-units of the line up to the level reaching R = 7; off by more than 0.1 (on the positive side) by the level reaching R = 9 | **the first holds, the second is refuted: the count holds much further.** Within 0.02 up to v = 16 (reaching R = 8.2); +0.025 at v = 17 (R = 9.0), where the standing part is −0.32; +0.11 only at v = 19 (R = 11.7), where the standing part is −1.21 and still carries 91 % of the departure. The T₂⁺ line now rests on 30 published levels, all within 1.35 micro-units |
| H144 | The nuclei's energy in the standing part's denominator (the gap to the odd cloud closes to 10⁻³ far out): first correction under 0.001 micro-units up to v = 8, +0.010 to +0.025 at v = 16, +0.02 to +0.05 at v = 17, too much at v = 18 and 19 | **the term is there but our figure for it was 3 to 5 times too large in the middle:** under 0.0001 up to v = 8 (holds), +0.0035 at v = 16 and +0.0090 at v = 17 (below the stated ranges), +0.031 at v = 18 (takes four fifths of the drift there, no overshoot), +0.189 at v = 19 (overshoots, as foretold). A drift from +0.005 at the bottom to +0.015 at v = 16 to 17 is left unexplained |
| H145 | The muonic ions with unlike nuclei, foretold before lookup from the like chain and the unlike term with its first corrections: pdμ and ptμ within 40 micro-units, dtμ within 5; the unlike parts −300 to −1500 (pdμ, ptμ) and −30 to −150 (dtμ) | **refuted on every count.** The run itself showed the count broken before any lookup: for pdμ and ptμ the first correction to the standing part (+4640, +4024) is larger than the part (−2012, −3357). Foretold values miss by 3773, 2715 and 18 micro-units. The true effect of the nuclei being unlike is −1221, −2200, −144; the second order gives −2089, −3509, −190 (1.7, 1.6, 1.3 times too much). For muonic ions the gap to the odd cloud is smaller than the nuclei's own energy where the standing part lives; the two clouds must be treated together |
| H146 | The even and the odd curve solved together, coupled by the unlike term (written in H145 before it was built): the three effects, −1221, −2200, −144 micro-units for pdμ, ptμ, dtμ, within 10 %; and, as a check, for HD⁺ at v = 0 the −0.077 that the count gave where it worked, within 3 % | **the check holds (−0.0767 against −0.0769); the prediction is refuted:** −1649, −2863, −172, which is 35, 30 and 19 % too much. Better than the second order (71, 60, 32 % too much) but not within 10 %. Left out and named: the odd curve's own first-order term, and the nuclei's energy in the denominators of the other odd states |
| H147 | The odd curve's own first-order term: the odd cloud's ⟨−∇_R²⟩ is larger than the even cloud's by 0.05 to 0.5 at R = 2 to 4; with it the ratios of H146 fall below 1.25, 1.22, 1.15, though not to within 10 % for the two ions with a proton. Second part, a fault of ours found on thinking it over: the unlike coupling κ must be scaled as the like terms are (H133); then the ratios become 1.18, 1.16, 1.10 | **the first holds (larger by 0.40, 0.18, 0.09; at R = 1 the turning part is 2.01 = 2/R², a p state's); the ratios fell only to 1.28, 1.24, 1.16 (just outside); the second part holds exactly: 1.182, 1.157, 1.104.** The muonic effects of H145 and H146 were 5 to 9 % too large by that fault; HD⁺ and DT⁺ are untouched within 0.0006 micro-units. Still 18, 16 and 10 % too much |
| H148 | The two curves together, tried where the answer is known: up the HD⁺ ladder, where the count wore thin (+0.019, +0.024, +0.038, +0.112 micro-units off the line at v = 16 to 19). Foretold: with the two curves together every level from v = 0 to 19 lies between −0.003 and +0.013 from the line | **holds: all twenty levels between −0.0002 and +0.0045** (v = 17, 18, 19: +0.0023, +0.0010, +0.0023; under other settings, second part: within 0.006, v = 19 at +0.0033 with a finer step, and the lowest two levels uncertain by 0.004 to 0.007 from the like part's scatter). The drift is gone, and so is the +0.004 that H141 and H144 left unexplained at the lower levels: it was the nuclei's energy in the denominators after all, about 1 % of the effect and growing up the ladder, which the first correction of H141 had caught only at the lowest level |
| H149 | The other odd states' moving part with the nuclei's energy in its denominators: the other states carry 0.6 to 0.75 of the moving part (the lowest odd state holding about a third of the sum rule at R = 2, from memory), their correction is +8 to +20, +15 to +40, +1 to +3 micro-units, and so closes at most a tenth of what is over in pdμ, ptμ, dtμ; ratios stay above 1.16, 1.14, 1.08 | **the conclusion holds, the two figures leading to it were wrong:** the lowest odd state holds 0.96 of the sum rule at R = 2 (the third remembered was the average over directions), the others carry 0.21, 0.20, 0.18 of the moving part and their correction is +3.3, +5.7, +0.3. Ratios 1.179, 1.154, 1.102. What is over sits, if in the other odd states at all, in their standing part (−194, −347, −22) |
| H150 | The two curves together on the other ion whose published levels we hold, DT⁺ (13 levels; a weak test, the nuclei being less unlike): the two curves differ from the count by less than 0.002 micro-units at every level, and all thirteen lie within 0.004 of the line | **holds: they differ by 0.0002 to 0.0006, and all thirteen lie within 0.0010 of the line** (by the count within 0.0011; within 0.0018 at the other limit for linear dependence). A check of consistency, not a new finding |
| H151 | The terms of order κ²/M (set down in H149), with a reason found for them first: far apart the two atoms' energies differ by κ/((1 + m/M₁)(1 + m/M₂)), our count gives κ/(1 + m/2M)², too large by F ≈ 1 + m/M; so the chain's unlike effect is too large by F² (1.171, 1.150, 1.095 for pdμ, ptμ, dtμ). Tested without leaning on any reading: the whole three-body problem solved at once in the chain's own Gaussians (no series). Foretold: published energies of the six muonic ions met within 4 micro-units; the unlike effect directly −1221, −2200, −144 within 8; the chain over the direct effect equal to F² within 0.015; the electron's ions as a check | **holds throughout.** Published less computed: −3.9, −2.3, −1.8 (ppμ, ddμ, ttμ, where the chain is left with +127, +21, +6) and −2.9, −2.6, −2.0 (pdμ, ptμ, dtμ); the unlike effect directly −1223.3, −2201.2, −144.2 (the reading of H145 was right within 2); the chain over that 1.180, 1.156, 1.102 against F² 1.171, 1.150, 1.095, so (chain/direct − 1)(M + m/2) = 2.23, 2.15, 2.22: what H149 set down (+2.2 within a quarter) holds. HD⁺: −0.07656 directly, the chain's −0.0767. What is over sits in three places: through the other even states +131, +196, +8; through the other odd states +67, +109, +4; the two together +24, +40, +2. One prediction on the settings failed (a grid to R = 12 moves ppμ by 1.0; to R = 20 by 0.004) |
| H152 | Does what is over go as 1/M? Made-up heavier nuclei (proton and deuteron with the muon, both 2, 4, 8 times heavier; p:t and d:t 4 times heavier), the chain against the direct solution. Foretold: (chain/direct − 1)(M + m/2) between 2.0 and 2.4 in all; chain/direct within 0.012/(the factor) of F². Second part: the piece through the other even states is a pure 1/M | **the first holds (2.23, 2.21, 2.27, 2.39; 2.27; 2.38); the second is refuted** (the distance to F² stays at 0.004 to 0.006 instead of shrinking with the mass): a part of what is over falls more slowly than 1/M. In pieces: through the other even states 1.31 → 1.44 over the ladder (foretold constant between 1.2 and 1.4: just fails at the top), through the other odd states 0.67 → 0.76, and the two together 0.25 → 0.62, which is where the slower part sits and which we did not foresee |
| H153 | Which terms make up what the chain is left with for like nuclei (ppμ, ddμ, ttμ: 127.2, 21.8, 7.4 micro-units after the first-order stage)? The direct solution taken apart: second order in the coupling to the other states with whole denominators, by parts (lag, standing, mixed), and the fourth order. Foretold: the gap-only parts agree with the chain's within 0.5 %; the lag's first correction within 15 %; the main piece is the other states' own turning with the axis in the denominators (half to one and a half times the remainder); the vibration's energy in the standing and mixed parts' denominators is less than half of that; all the rest is less than a third of the remainder; the fourth order below 20, 3, 1.5 | **the first three and the last hold, two are refuted.** The chain's lag with its correction is right within 3.6, 1.9, 0.8; what it lacks is the nuclei's energy in the denominators of the standing part (+84.5, +12.1, +3.8) and of the mixed part (+43.5, +9.3, +3.6), less the fourth order (−4.1, −1.4, −0.6). By kind: the other states' turning with the axis, everything else in place, is +110.5, +18.0, +6.1 (87, 83, 83 % of the remainder; 0.48, 0.46, 0.44 of the second order over M + m/2), most of it in the standing part; the vibration's energy does +38 in the mixed part and +5 in the standing. Refuted: the vibration's energy in the standing and mixed parts is not below half the turning for ddμ, ttμ, and the series in the nuclei's energy beyond its first term is not small (−52, −9, −3). A fault of ours in the first run (a second difference across a change in the count of Gaussians kept, H142's fault again) made the standing part 15 % too large until mended |
| H154 | Why do the two programs differ in the first-order stage (the chain 4.2, 1.5, 0.8 micro-units below the direct solution's lowest state alone, ppμ, ddμ, ttμ)? One thing swapped at a time. Foretold: the fault is the chain's spline through points 0.1 apart (−5 to −3, −2 to −1, −1.1 to −0.5), gone with points 0.05 apart; the chain's stage rebuilt here gives its printed values within 0.05; curve and bracket agree point by point. Second part, the electron's ions: the same things move no level by more than 0.03 (turned cloud) and 0.1 (points 0.1 apart) | **the cause is found, and it is not the one foretold.** The spline is only −0.17, −0.20, −0.19. The chain puts 1/R − 2 for the curve below R = 0.3, where the curve is 0.07 to 0.13 higher, and the lightest ions reach in there: −2.73, −0.67, −0.20. And the chain takes the bracket's turning part from the cloud turned by the angle 0.01, which falls short of the closed form by 5·10⁻⁶ at R = 2 and 1·10⁻⁴ at R = 10: −1.12, −0.46, −0.28. With both, the rebuilt stage gives the chain's printed values to 0.000 (without the turned cloud it missed by 1.1, 0.5, 0.3). Curve and bracket themselves agree point by point (0.0000 micro-units; 7·10⁻⁶). Electron's ions: the turned cloud moves no level by more than 0.03 (holds); the points 0.1 apart lower every level of H₂⁺, D₂⁺, T₂⁺ by 0.05 to 0.11 (refuting the 0.05 foretold for v = 0), nearly alike in the three, which is why the chain's remainder for H₂⁺ is −0.82 where the direct solution has −0.92 |
| H155 | The grains' answers act back on the sound: with grains in a share f of the block the compliance is 1 + g·χ(ω) times what it was (g = κ·f, κ = ((3/2)λ)²·C/K), and χ differs between written and unwritten grains. Foretold by hand: χ at rest 0.19 and 0.05, own frequencies 0.74 and 1.20; a tenth of the sum at a target lost at g between 0.1 and 0.4 when the field is turned on after the timing, between 0.2 and 0.8 when half the block is written after it, between 0.3 and 1.5 from the change of shape and the loss alone (pulse width 10) and at 5 times that g or more for the width 30; nothing with one grain to a cell | **holds but for the longer pulse.** χ at rest 0.1944 and 0.0498, own frequencies 0.733 and 1.183. The empty block is slower by 9.7 % of g, the written one by 2.5 %; a tenth of the sum is lost when the speed is off by 0.018 to 0.020 (the paths to a target differ by 17 pulse widths): at g = 0.19 for the field turned on after the timing, 0.60 for half the block written after it, 0.265 for all of it. With the timing following the block only the grains' own frequency is left: a tenth at g = 1.24 (timed at slow swings) or 2.2 (timed for the block as it is), and for the width 30 at 3.35, which is 2.7 times and not 5 (the loss to the grains' friction goes as the first power of the frequency, not the square as we took it). One grain to a cell: under 0.0002. Terfenol-D grains of 0.1 T may fill a sixth of the block before writing it full changes the speed too much; the softest (0.01 T) a sixtieth |
| H156 | How large a spot does one write turn, now that the threshold stands at 0.6 of the sum (H115, H117)? H98 counted a cell to every pulse width cubed, at a threshold near the top, and every other place followed since H121 lay five widths or more from a target. By hand: the sum at 0.5, 1, 1.5, 2 widths from the target is 0.92, 0.73, 0.54, 0.41 of the sum at it; an ideal threshold turns everything within 1.2 to 1.5 widths; grains with short pulses stop 0.25 to 0.5 short; in the stream the spot is larger and uneven | **the spot is 2.5 to 3 pulse widths across, and the count of cells we gave was too high.** The sum falls as foretold (0.927, 0.753, 0.570, 0.435; 0.6 of it at 1.41 widths). One write on a quiet block turns every grain out to 1 width, 92 to 94 % at 1.25, 8 to 10 % at 1.5, about 1 % at 1.75 and none of 336 at 2 with pulses 10 time units wide (a little more with 30); the short pulses stop less than 0.25 short of the ideal threshold, so that part is refuted. In a stream the edge is blurred both ways, round all forty targets: with a write every 6, 3, 1 pulse lengths 22, 30, 47 to 60 % are turned at 1.5 widths, 2 to 3, 4 to 7, 14 to 20 % at 2, and 0, 0.3 to 0.6, 1 to 2 % at 3 (of 320 to 350 places). So cells lie 2 widths apart at the least and 3 to 4 in a stream: a block a hundred pulse lengths across holds 16 000 to 125 000, not the million of H130 |
| H157 | The burst of sound from a clump of grains as it turns (not a small answer, so not in H155), and whether it turns the neighbouring cell 2 to 4 pulse widths away: e = q·W²·s″/(4πρ) with q = κ·V/width³. Foretold: the largest s″ is 0.1 to 0.3 and the ringing after is at the written grain's own frequency; the burst is short, so it turns a neighbour only on top of what the write leaves there, at q between 0.13 and 0.5 for pulses 10 wide; at a fourth to an eighteenth of that for 30 wide; no written neighbour is turned back | **the burst is real and it is harmless for clumps of the size the spot allows; two of four predictions refuted.** s″ tops at 0.137 and 0.101 for 2 to 3 time units. It does not ride on what the write leaves: the neighbour turns when the burst's top there passes about 0.6 (width 10) or 0.3 (width 30), the same at 2, 3 and 4 widths, so q goes as the distance: no neighbour turned up to q = 1.0, 1.33, 1.78 (width 10) and 0.075, 0.10, 0.13 (width 30; a thirteenth). Written neighbours are turned back too, from q 2.4 and 5.6 times higher. Cut in two, it is the turning itself that does it, not the ringing as we read it after the first run. For Terfenol-D grains of 0.1 T that is a clump of solid grain 0.83 widths across (0.35 for the long pulses), for the softest 0.38 (0.16) |
| H158 | Reading cells that lie 2 to 6 pulse widths apart on a lattice (H156's spacings; H123 to H132 read cells some 14 widths apart): a read's pulses reach the neighbours, they lean and are heard with the cell. Four listeners (H123's plain one; H132's, the cell alone; the others counted in at one half; two rounds with the others as read) and the sound heard two ways: summed twice (m_z², as H123 to H132 had it) or as it comes (its second rate of change, H157's law). Foretold: summed twice the others' part is over half the cell's own at 2 widths and the plain listener reads under 80 % at 2 and 3; with the others counted in at least 90 %, and after two rounds everything; as it comes the others' part is smaller; no grain turned, largest lowering under 0.35 | **holds, and the way of listening matters more than foretold.** Summed twice, the neighbours are 2.7 to 2.9 times as loud as the cell at 2 widths, 1.1 at 3, 0.7 at 4, 0.3 at 6, and the plain listener reads every cell with empty neighbours as empty: 87 of 162 right at 2 and at 3 widths on a quiet block, 97 at 4, all at 6. As it comes the others' part is 0.47, 0.26, 0.17, 0.12 and the same plain listener reads 162 of 162 at every spacing (shares over 0.95 and under 0.05) (quiet-block figures as corrected in H163). In a stream with a read every 3 pulse lengths: 155 to 160 plain, 159 to 162 knowing; every pulse length 137 to 148 and 152 to 162, and at 2 widths the gap between written and empty nearly closes. With the others counted in and two rounds every bit is right in all 192 cases. No grain is turned, but in the densest stream at 2 widths the reading lowers a hold by 0.36 and 0.39 of the 0.4 that turns it (refuting 0.35) |
| H159 | The older reading streams (H123, H127, H129, H132: forty cells some 14 pulse widths apart, 22 streams, 880 bits) read again with the sound as it comes (H158). Foretold: summed twice the old counts come back stream by stream; as it comes the plain listener reads at least as many of the random bits and fewer of the empty block; the listener who knows reads every bit, shares over 0.7 and under 0.3; the others' part is 1.5 times smaller; with the others counted in and two rounds every bit both ways | **the listener who knows gains, the plain one loses.** The old counts come back in all 22 streams. The listener who knows, cell alone: 871 of 880 summed twice (13 streams faultless), 880 of 880 as it comes (all 22), the empty cells' shares 0.53 to 1.41 (were 0.12 to 2.06) and the written ones' −0.24 to 0.21 (were up to 0.88). The plain listener: 854 summed twice, 815 as it comes, and at the strength 0.3 only 29, 33, 34 of 40 (refuting 'at least as many'). The cause, foretold after the first run and then tried: the cell's own answer in a stream is not the quiet one (65 misreads with the others' sound taken away, the same count; none with the quiet answer put back). The others' part falls by 1.3, not 1.5. So what H158 found for close cells on a quiet block does not carry to the plain listener in a stream: knowing what was sent is what counts, and then the sound as it comes is the better |
| H160 | Noise in the listening: every listener's record with noise of its own, flat in what the sensor measures (the sound as it comes, summed once, or summed twice), given as σ₁, the noise in one sample at one listener over a cell's answer there (twenty samples a pulse width). The 22 streams of H159 and the lattices of H158 (cells 2 and 3 widths apart, a read every 3 pulse lengths), each listener both ways. Foretold: noise flat as it comes, listening as it comes: 1 % misread at σ₁ of 1 to 6 with the cell alone and 5 to 20 told all the others, two rounds near that; summing twice stands 2 to 6 times less; with noise flat summed twice the order turns, by 1.3 to 3; close cells stand nearly as much | **holds in the main; each way of listening stands the noise that is flat in its own quantity.** After two rounds 1 % of the bits are misread at σ₁ = 7.4 (noise flat as it comes, listening as it comes) and 1.2 (summing twice); 5.4 and 6.3 (noise flat summed once); 1.15 and 8.8 (noise flat summed twice: the order turns by 7.7, not 1.3 to 3). Two rounds are at the floor of a listener told all the other cells in every case. Close cells: 6.7 at 3 widths, 5.8 at 2. The noise at one listener may be several times a cell's answer there: the 98 listeners gain 9.9 and the fit over the window the rest. The plain listener's faults without noise stand |
| H161 | The block's own heat as noise at the listeners (an estimate): each standing sound wave holds kT, so the strain at a listener has noise kT·ω²/(2π²·C·c³) a unit of frequency, the kind H160 called flat summed once; against a clump's answer q·W²·s″/(4πρ) (H157), with what two rounds stand (H160). Foretold by hand: Terfenol-D at 0.1 T needs q between 0.5 and 3 for 1 % misread, as the square root of the grain's field; one grain that stands heat is 200 to 1000 times too faint | **a cell must hold a clump, not a grain.** At 300 K with 98 listeners and one read at the strength 0.2 the heat in the answer's band is 9 times a q = 1 clump's answer at one listener, and reading at 1 % misread needs q = 1.04 (0.1 %: 1.52) for Terfenol-D at 0.1 T, 0.57 at 0.03 T, 0.33 at 0.01 T (as √B_k): clumps 0.85, 0.47, 0.27 pulse widths across, against the q of 1.0 to 1.8 that H157 allows. At 0.1 T that leaves no room with cells 2 widths apart; the softer grains have a factor 2 to 4. One grain is too faint by 3000 to 9600 (refuting 200 to 1000). What is stood goes as the square root of the count of listeners. Later: a clump of separate grains that turns as one gives at most q = 0.024 at this size (H166) |
| H162 | A clump of many unlike grains read against the heat: the spread costs little, the reading's damage is what binds | **holds in the main / refuted in the details**: spread in K alone, one read on a quiet block, H160's listener summed twice, strength 0.2, N ≥ 100: q needed 0.99 and 0.94 of one grain's at holds spread 2 and 5 %, 0.75 at 10 % counting the grains the read wrecks (0.79 to 0.80 with them left out), 1.02 and 1.17 at tilts 5° and 15°; knowing the clump on average is as good as knowing it exactly from N = 100 at spreads up to 5 % and the tilts (at 10 % 0.79 to 0.80 against 0.76; 4 % at N = 10 for 5 %); the independent check's best linear listener needs q 1.5 and 1.9 times less (0.664, 0.205) and for it a spread costs at 0.3 (11 % at 5 %, 27 % at 10 %); a single unlike grain unreadable by a listener who does not know it; as it comes at 0.3 1.2 times; turned per read at 0.2: 0 of 6000 (5 %), 1.7 to 2.0 % (10 %); at 0.3: 1 % (5 %); at 0.39: 5 to 6 % already at 2 % |
| H163 | More listeners (98, 218, 1016, 2402) on the faces, senders 98 | **holds** in the model: two rounds reach the told-all floor at every count, whose σ₁ ∝ √N is an identity of noise independent between listeners (6.72·√(N/98) at 3 widths: 33.26 with 2402), so H161's √N is not tested; the others' part on the quiet block at 2 and 3 widths moves under 5 % (0.26 → 0.25, 0.27 at 3 widths, after mending a fault in the records' start); **refuted**: in streams with a read every pulse length the others' part falls 28–41 %, the plain listener at 2 widths every pulse length gains 10 (137 → 147, summed twice 93), more senders change nothing (lowering 0.363, 0.389) |
| H164 | Is a real sensor quieter than the block's heat? | **split**: displacement sensors no (vibrometer, interferometers 10⁴–7·10⁴ above the heat's 4.9 am/√Hz; q 3300–10⁴ needed against H157's ≤1.78; shot limit at 10 mW still 117×); pressure/strain sensors yes at their frequencies (optical SWED 0.26 of heat at 88 MHz; AE sensor at least 0.47 over its face), so the 0.01 T grain read as it comes with a SWED-like sensor is heat-limited (q 0.34–0.39 against 0.33–0.38); none near heat reaches the 0.1 T grain's 0.5–2 GHz; displacement is the sound summed once (H160 said twice; two sentences reworded, no numbers change) |
| H165 | unaided, the listener who knows needs the answer's moment to about a sixth of a swing (some 2 time units: the speed to about 0.15 % as it comes, 0.3 to 1 % summed twice); one clock shift fitted a stream from the heard answers supplies that (the check: all but 1 of 400 right to 0.3 % as it comes, nothing lost to 1 % summed twice); the grain's hold and steady field to 2 to 5 %, the strength felt to 5 % | **refuted** (as predicted only at the ends): unaided, falls to the plain count at a speed 0.1 to 0.3 % wrong as it comes (0.3 to 1 % foretold), 0.3 to 1 % summed twice, 1 to 3 % with the travel time to the middle measured; a shift lowers only the empty cells' shares, crossing 0.5 at about 2.2 time units; the shift checked (−4.00 against −3.99 time units at 0.3 %); at 1 % the check's fitted clock loses 27 of 160, 23 of 160 and 22 of 80 as it comes, from the senders' spread, not the clock; g = 0.04 not followed costs 74 of 880 as it comes without a fitted clock; a hold 5 to 10 % low reads every cell as written |
| H166 | Grains of one clump acting on each other (magnets and sound) | **refuted** (predictions 3, 4, 6, 8; 2 and 5 in part): a clump of 64 is written as one only for D = (M_s/B_k)·f/(4π) ≤ 0.02 at friction 0.1 to 0.3 (f ≈ 0.025 for Terfenol-D 0.1 T; about 0.01 at friction 0.05), breaks by itself at D = 0.065 to 0.10 (27 grains: 0.11 to 0.125; 8: 0.21 to 0.25), random clumps break at any f through touching pairs; the sound alone never turns or holds a grain (40 of 40 cases, q up to 1.45) once the model's fault (no energy carried away) was mended; consequence: q per clump volume ≤ 0.16π μ0 (1.5λ)² ρc²/M_s², free of B_k (0.043 per width³ Terfenol-D, 0.0019 Galfenol), so H157/H161's clump has q = 0.024 (43 times short), the solid clump of H161/H168 is ruled out (D = 0.8 to 8), and with 98 listeners and one read no cell of separate grains is both written and heard above the heat |
| H167 | writes and reads in one stream: the knowing listener with the writes taken away and two rounds reads every read, a read just after a write sees it; reads among writes turn few cells | **mostly holds** (bursts not decided): two rounds 688 of 690 at 3, 4, 8 widths (cell alone 59 to 63 of 80 with a write every 3, all from the writes' sound; writes away 75, 75, 80); 162 of 162 reads after a write seen (plain as it comes 3 of 90); reads turn 1 cell a stream at 3 and 4 widths (q = 0); the coupled point-sender model of the bursts is unstable for a reason in the model (step-dependent, no radiation damping) |
| H168 | A clump not small against the wavelength: its read answer at the array and its burst at a neighbour, ball and cube, a = 0.1 to 1.5 widths | (1) holds for the form factor, refuted for the n = 5 lattice in the burst; (2) refuted as it comes (0.91, 0.71, 0.29 of the top at a = 0.25, 0.5, 1), in part summed once and twice; (3) half; (4) refuted (width 10) / half (width 30); (5), (6) hold; (7) holds at width 10; (8) refuted in part: Terfenol-D at 0.1 T needs q 1.51 (a solid ball of radius 0.60, against 0.53), and with cells 3 widths apart the nearest grain of the next clump turns at 3.79 (2.66 with the write's sweep toward it): room 1.8 to 2.5 times, against H161's 1.48 measured the same way; cells 2 widths apart stay excluded by the write's own spot (H156) |
| H169 | The push with a long weak pull (a ball of 1, 5, 25 pulse lengths, H124) in the lasting stream: the pull piles up only to a steady level equal to the mean push, but lags at the stream's ends and leaves a write's clumps whole | **holds** for the pile-up (mean field in the middle of the stream within 0.002 of zero for every ball, with 160 and 320 writes; push alone 0.29, 0.44, 0.58 at every 6, 4, 3); **refuted** for the spacing foretold: ball of 25 leaves 1 to 6 of some 4100 places past 0.4 at every 6 and 373 to 1241 at every 3, and is not clean at every 9 when started all at once (set 13: 4 places); with a gentle start every 6 is the edge (0, 0, 0, 0, 4, 1 places in six sets); ball of 5 every 6; ball of 1 every 6 (every 4 but for a rare stray at the threshold); push alone not clean at 18; clump factor 1.3; H131's "5000 places" were 4042 and 4171 |
| H170 | Cells that differ by a few per cent lose the senders' sum; H155's remembered "under 1 % at 4 %" is wrong | **refuted** (the claim, under every reading in speed: 4.5–27 % lost, 4.5–9 % in H155's own reading of written against empty differing 4 % in speed) / **holds** (1), (2), (4), (8); (3), (7) nearly; (5) half; (6) refuted for random cells: with each cell 4 % rms off, cells 2–4 widths across leave a share of 0.73–0.84 (rays, H115's block); the full wave loses 0.8–1.3 times as much (2D, and a small 3D check by the independent checker); a tenth lost at δ = 3.0, 2.5, 2.2 % (cells 2, 3, 4), as 1/√(path); cells written at random: g = 0.6–0.9; half written: g = 0.17, restored to 0.99 by the map or by measuring; measured times move the tenth to δ ≈ 5 % |
| H171 | A lasting stream of 4000 writes to cells 3 widths apart (98 and 218 senders, a write every 6, 4, 3 pulse lengths, 5596 places, threshold element) | typical field **holds** in size (within 7 % of the root law) and is **refuted** in its dependence on the senders (98/218 = 1.42, the law 1.28; the field is the plain uncorrelated sum of the pulses in flight, to 1.3 % and 6 %); no creep, as the model requires (a check of the code); lost targets **refuted** in pattern (the next write to a next cell lowers a target by 0.21 at every 4, 0.10 at every 3; cured by an order rule, after which 1 of 48 000 is lost); background lower than foretold (none past 0.4 with 218 senders); the limit is the next cells: 12-15, 54-69, 164-224 of 4096 hit at moments not their own with 98 senders, 0-2, 3-7, 10-23 with 218 (±40 % for ±0.01 in the threshold); cells 4 widths apart (the check, one set): 98 senders none hit at every 6 |
| H172 | The block's heat as one field: with the heat shared between listeners as one field (H161's count, a point inside), does √N of the listeners hold? | **refuted for H160's fit summed twice, holds as it comes and for the best listener with practical records, which gains beyond it only with endless records**: 2402 listeners on the faces are worth 1717 to the fit summed twice (q 0.236 against 0.200 if independent; Terfenol-D 0.1 T, strength 0.2, 1 %), and 980 scattered are worth 703 to 720; as it comes they are worth 2404; the best linear listener with the true covariance and endless records is worth 3105 (floor 0.07; 4771 with 0.001) and needs q 0.118; with records as long as H159's window it is worth about N (closed sets 5 widths apart: 1.00 to 1.02·N, an independent check and a repeat), q about 0.13 to 0.135 (0.01 T: 0.042), a ball of about 1.27 widths by H168's shrinking answer, just over H166's ceiling at r = 1.25 (q 0.129); a patch 0.5 widths apart is worth 17 of 1024 to the fit summed twice, 355 to the best listener; the guess of a gain near 2 from 98 to 2402 is refuted (4.27 to 5.71) |
| H173 | A 77 K block, with the materials' own low-temperature numbers, shrinks the needed clump as H166 assumed | **holds for Galfenol, refuted for Terfenol-D as made for room temperature**: Galfenol's radius factor 0.75 to 0.77 (0.61 to 0.65 with the shrinking answer) against the assumed 0.797 (0.685); Tb0.3Dy0.7Fe2 at 77 K strains under 0.2 of 300 K even at 11 kOe and has an uncompensated anisotropy, writable only below 12.6 to 18 kJ/m³ (a third of its room-temperature K1), and even at a 0.1 T hold its radius would grow 1.36 to 1.49 times; a Tb-richer alloy made for 77 K (Tb0.45Dy0.55Fe1.9, at least 2000 ppm at 77 K) is not ruled out and would by the same arithmetic do better (0.60 to 0.76), not shown; Galfenol 0.1 T with all three ways still needs 1.38 widths (shrinking answer) |
| H174 | The measured gaps (tunnelling, and apart from it infrared, microwaves, ultrasound, heat, the critical-field curve) of Al, Zn, Ga, Cd, In, Sn, Hg, Pb, V, Nb, Ta against 3.528 and H108's column | (1) **holds** for the seven metals with a tunnelling value: Al 3.44, Zn 3.53 (films), Ga 3.51, In 3.68 (3.725, outside, without Giaever and Megerle's films), Sn 3.55, V 3.50, Ta 3.62; bulk Cd: no tunnelling value found (compilation 3.2); (2) **holds**: Pb 4.32–4.49 (mean 4.37), Hg 4.60, Nb 3.73–3.93; (3) **holds** for seven of eight (H108 within 2–6 %, Pb −9 %, Hg −12 %), Ga −14 %; (4) gallium **holds**: measured 3.43–3.60, and its field was measured (56.5, 57.8 gauss, 1966), so the 58-gauss table is right and 51 is not; with it H108's route gives 3.36–3.44; zinc open (tunnelling only on films: 3.53; disordered films lower; compilation and microwaves 3.0–3.2); cadmium open; (5) **refuted** by In (7.9 %) and Pb (3.9 %) (Nb 5.3 % only with T_c 9.50 K, 2.1 % with 9.20 K); Kittel's gaps for Sn, Ta, Nb, Hg, In are those of the papers, and four of its printed ratios use T_c other than its own table's |
| H175 | H42's leftover 10–20 % between waves and classical ensemble is a swing of one level's sudden change, not a fading correction | **holds** (found after the first run, then foretold): one level's freed share swings about the orbit's 0.0405 as (11.8/n)·sin(0.2546 n − π/2), all three numbers foretold (period 1/0.0405 = 24.7; a free fit on n = 70–130: 24.76 and 11.8/n; the full integral fits n = 16–130 to rms 0.0075); the packet at the passage equals its middle level to 0.01: waves/ensemble 0.99, 1.18, 1.07, 0.93 at n = 30–120 (box level at zero split; 1.04 and 1.17 raw); "shrinks steadily" **refuted** |
| H176 | H64's two thresholds derived: the plate's push pulls the pendulums into step through the size of their swing (Kuramoto with a lag, coupling ∝ (m/M)·b/μ′) | **mass threshold holds**: all lock below M = 260 to 300 and 300 to 350 against 274 and 347 foretold; **swing threshold refuted as a threshold**: seed 19 changes at turning angle 0.59 to 0.60 as foretold (0.593 to 0.603), seed 20 at 0.64 to 0.70; the start decides below 0.65 (twelve draws: 1, 2, 7, 12 of 12 in step at 0.56, 0.62, 0.68, 0.74); in the averaged equations the cancelling state of exactly ten dies at 0.650 (evenly spread) to 0.801 (two groups); in the full equations 0.612 and 0.780, and the evenly spread state is weakly unstable at every swing; derived mass threshold good to about 15 % (variants 245 to 364); Lean `bell_threshold_factor`, `cancelling_unstable`, `swing_threshold_small` |
| H177 | H14a's excess over `ρ^(−1/4)` carried to zero grid spacing: part grid, part a real excess of the finite taper's top, `5.623 (1 + b − 8.91 b²)` with `b = βσ = κ(c_tip − 1)σ/16` | **holds**: limits 5.7951, 5.6897, 5.6472 for tapers 3, 10, 30 (grid, order 2.00, reached only from h = 2.5e-4) against 5.7951, 5.6897, 5.6472 solved by frequencies, 3.05, 1.18, 0.42 % above the rule; first order 5.874, 5.698, 5.648 (taper 3 misses by 1.3 %, explained by the second order); the energy that comes through is at or below the rule; the grid added 0.07 to 0.35 at H14a's spacing |
| H179 | NbP ribbons (1.5 nm) get less resistive as they narrow (18 ± 4.1 μΩ cm at 6 nm) through surface and edge states insensitive to roughness | **partly refuted**: a two-channel model fitted to the films foretells 24.8 μΩ cm and a fall to 0.83, against 0.49 measured; matching needs walls 2.6–5.2× a surface's share. The measured stack is flat in width (0.00 [−0.29, 0.29] nm), so the whole fall is the seed taken off (seed held wide: flat). 10 nm NbP is flat, its stack rises. Copper's classical model gives 26–66 at 6 × 1.5 nm with grains the size of the thickness (11–84 over all settings tried). The paper itself needs a side-wall factor of 3, 1 and 1/3 at 1.5, 5 and 10 nm. A Weyl lattice falls only in steps of quantised channels (also with arcs on the top and bottom only), and is hurt more than a metal by a disordered skin (4–40× against 1.6–7.5× at T = 4) |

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

For H₂⁺ and D₂⁺ the correction (231 and 103 micro-units; 125 before, a slip found in the audit of 12 Dec) is only 9 and 4 times the error of our own curve, which is not converged (a larger basis lowers it by 2 micro-units). An offset `d` of the curve shifts every ratio by `d·M`, so the two together give both numbers with nothing taken from outside: coefficient **0.471**, and our curve 24.9 micro-units too high, which puts its lowest point at −0.6026337 (the value we recall from the literature, −0.602635, was not used). The muonic ratios move by less than 0.001. So the coefficient rises from 0.40 to 0.47 as the nuclei get heavier, toward the ½ of a recoiling nucleus, and a single number describes the error of the picture from `m/M` = 1/9 to 1/3670. D₂⁺ predicted from the H₂⁺ ratio of the uncorrected curve misses by 12 micro-units out of 116; that miss is the curve, not the scaling. **Holds**; known physics (the adiabatic correction), tested here.

## H2. The bias goes as spread² / walkers

*Statement:* with a fixed number of walkers `N`, the walkers' energy is too high by about `c·σ²/N`, with `σ` the spread of the local energy of the guess.
*Prediction:* for one guess, the bias times `N` is constant; for different guesses, bias·N/σ² is constant.
*Test:* `python3 analyzer/hypotheses.py population` (positronium, exact −1/4, five sizes of population, two guesses; `σ` by quadrature).
*Status:* the population bias is known in diffusion Monte Carlo to fall as `1/N`; the dependence on `σ²` is what is tested here.
*Result* (difference from −1/4 in milli-hartree; the same number of walker-steps in every run, 1.2 million):

| slope far away (`σ`) | 300 walkers | 1000 | 3000 | 10 000 |
|---|---|---|---|---|
| −1.0 (0.480) | +22.7(2.7) | +10.8(4.0) | +5.7(7.0) | +2.0(7.2) |
| −0.7 (0.162) | +2.3(1.9) | +3.0(1.3) | −2.1(2.9) | +0.4(1.5) |
| −0.35 (0.081) | +2.4(1.0) | +0.3(1.8) | +2.1(1.4) | −0.1(1.3) |

Only the narrowest guess showed a clear trend in this first run, whose large populations ran only 30 time units.

*Rerun* with the same duration for every population (2000 units of 4 time units, 400 000 steps), and a fourth, wider guess:

| slope far away (`σ`) | 300 walkers | 1000 | 3000 | 10 000 |
|---|---|---|---|---|
| −1.0 (0.480) | +23.0(3.6) | +12.3(1.6) | +4.3(1.1) | +1.1(0.7) |
| −0.7 (0.162) | +3.2(1.0) | +2.7(0.5) | +0.6(0.5) | +0.0(0.2) |
| −0.35 (0.081) | +2.3(0.7) | +0.7(0.8) | +0.5(0.3) | +0.3(0.2) |
| −0.25 (0.106) | +4.9(1.3) | +3.3(1.1) | +0.5(0.6) | +0.3(0.5) |

bias × walkers for the narrow guess: 6.9(1.1), 12.3(1.6), 12.8(3.3), 11.1(7.1) hartree: constant from 1000 walkers on, so `1/N` holds there; at 300 walkers the bias is smaller than `1/N` would give. Divided by `σ²`, at 300 walkers: 30(5), 36(11), 107(34), 131(34) for the four guesses from narrow to wide. The two wide guesses carry three to four times more bias per `σ²` than the narrow ones, so `σ²` is not what sets it. **Half holds**: the `1/N` part holds (as is known); the `σ²` part does not. What the spread misses is probably where the local energy is wrong: a too wide guess is wrong far out, where few walkers go and a fixed population cuts their growth short, the same mechanism as for the too narrow nuclear part of H₂⁺ (D).

## H3. Heavy nuclei stay correlated longer

*Statement:* in the walker engine a particle diffuses with `D = 1/2M`, so the energy of a molecule stays correlated over a time that grows with the nuclear mass, roughly as `√M` (the time to cross the vibrational width).
*Prediction:* the correlation time in units of the light particle grows from ppμ to ttμ to H₂⁺ about as `√M`; where the blocks used for the error are shorter than that time, the quoted error is too small.
*Test:* `python3 analyzer/hypotheses.py correlation` (on M3; drawn-in guess, width as calculated, 3000 walkers, step 0.02).
*Result:* the integrated correlation time from blocking (it levels off where the blocks get longer than the memory), in units of the light particle's time:

| | `M` | correlation time | vibration period | quoted error | error from the longest blocks | energy − published |
|---|---|---|---|---|---|---|
| ppμ | 8.9 | 3.5 | 41 | 1.09 | 0.89 | +1.85 milli |
| ddμ | 17.8 | 3.1 | 59 | 0.76 | 0.61 | +2.06 milli |
| ttμ | 26.6 | 5.9 | 72 | 1.14 | 0.80 | −0.29 milli |
| H₂⁺ | 1836 | ≥ 3.0, still rising | 595 | 0.14 | 0.11 | +0.21 milli |

The energy forgets in 3 to 6 time units for all three muonic ions, a small part of a vibration, with no growth from ppμ to ttμ: the energy is set mostly by the light particle, not by where the nuclei are. For H₂⁺ the blocking curve had not levelled off at the longest blocks. The error that `_blocks` quotes (the largest over 40 to 5 blocks) is larger than the error from the longest blocks in all four runs, so for runs of this length it is not too small. It would be too small for blocks shorter than about 5 time units, which is what the earlier short ppμ runs had: that explains their scatter. **Refuted** as stated (no growth with mass among the muonic ions); the useful rule is a block length of at least about 10 time units. (The first print of this test gave the time in steps, not time units; corrected.) ddμ was 2.7 errors high at one step; explained later by the engine's resampling (see "The ddμ deviation" below).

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

## H6. The coefficient of H1 goes as c∞ − b·√(m/M)

*Statement:* the next correction after the recoil of the nuclei is of the order of the zero-point vibration, `√(m/M)` relative, so the ratio of H1 is `c∞ − b·√(m/M)`.
*Prediction:* the three muonic ions alone fix `c∞` and `b`; H₂⁺ and D₂⁺ then agree with them up to a single offset of our curve, the same for both.
*Test:* `python3 analyzer/hypotheses.py scaling`.
*Result:* ppμ, ddμ, ttμ give `c = 0.4842 − 0.2650·√(m/M)` with residuals of 0.0001 to 0.0002. For H₂⁺ and D₂⁺ that line implies our curve is 28.9 and 27.4 micro-units too high: the same offset to 1.5 micro-units, as the prediction requires (with no √ term, H1 had found 24.9). The curve's lowest point would then be about −0.602637. **Holds.** The limit 0.484 is close to but below ½; what sets it was not worked out. (Worked out in H122, which corrects this section: the limit is 0.476, the cloud's following of the nuclei at the bond length. The line through the three muonic ions fits them, but their shortfall is of second order and does not continue as a √ term to zero; and the curve's lowest point is −0.6026337 by a larger basis, 25 micro-units below the curve used here, not the 29 and 27 that the line implied.)

## H7. The anomalous moment's part of the Lamb shift

*Statement:* since the contact term and the spin-orbit term both go as `g − 1` (H4), the Pauli term with the measured `g − 2 ≈ α/π` gives the anomalous moment's contribution to the 2S½–2P½ splitting.
*Prediction:* about +68 MHz (the value in textbook tables of the Lamb shift: +1017 MHz self-energy, −27 MHz vacuum polarisation, +68 MHz anomalous moment, 1058 MHz in all; e.g. LibreTexts, *The Lamb Shift*, and arXiv:2005.10241).
*Test:* `python3 analyzer/hypotheses.py lamb` (the solver of H4, `a = −α/2π` in its sign convention, CODATA α and hartree).
*Result:* 2S½ up 50.76 MHz, 2P½ down 16.96 MHz, splitting **+67.72 MHz**. The same numbers come from scaling the run with `a = −½` down, so the shift is linear in `g − 2`. **Holds.** In units of `α(Zα)⁴m/πn³` these are the coefficients 1/2 and −1/6 (our numbers divided out); the published coefficients were not looked up.

## H8. Single file

*Statement:* when the light balls cannot pass each other (masses 1 and 2 alternating), the heavy ball's mean square displacement grows as `√t`; when they effectively pass (equal masses swap velocities), as `t`.
*Test:* `python3 analyzer/hypotheses.py transport` (rings of 42 and 402 balls, the heavy ball followed in time).
*Result:* on a ring the order of the balls is kept and the centre of mass stays put, so no ball gets further than about one ring length from where it started: the spreading exponent falls to 0.02–0.04 after `t ≈ 30` on the short ring, whatever the masses. On the ring ten times longer, with `M = 20`, the exponent between `t = 30` and 125 is 0.80 with equal light masses and 0.79 with masses 1 and 2. Equal masses only pass velocities on, never the heavy ball, so both cases are single file, and neither shows `√t` before the ring's bound sets in. **Refuted** as stated.

## H9. The cage as a spring

*Statement:* the negative velocity correlation of H5 is the heavy ball swinging on the pressure of the gas around it.
*Prediction:* the time of the dip grows as `√M` (M = 5, 20, 80).
*Test:* as H8.
*Result:* lowest point of the velocity correlation at `t` =

| | M = 5 | M = 20 | M = 80 |
|---|---|---|---|
| ring of 42 | 9.4 (−0.12) | 14.6 (−0.30) | 19.1 (−0.36) |
| ring of 402 | | 49.0 (−0.05) | 99.9 (−0.19) |

The dip moves out when the ring gets longer, so it is not a local cage of neighbours. On the long ring, M = 20 to 80 moves it by a factor 2.04, as `√M` would; on the short ring by 1.3. What fits is a spring made of the whole gas on either side of the heavy ball, stiffer on a short ring. **Refuted** as a local cage.

## H10. Green–Kubo on the ring

*Statement:* `D` from the spreading equals the integral of the velocity correlation, cage and recollisions included. This is exact theory, so a failure would mean an error in the simulation.
*Test:* as H8; mean square displacement at time `t` against `2∫₀ᵗ (t − s) C(s) ds`.
*Result:* ring of 42, `M = 20`, 300 rings (the `transport` command now runs 1000 rings and gives the spreading 0.1162, 0.5780, 2.5404, 3.2283 and the integral 0.1163, 0.5781, 2.5405, 3.2292, agreeing to 0.03 %; audit of 12 Dec): at `t` = 2, 5, 20, 50 the spreading is 0.1169, 0.5785, 2.5105, 3.2459 and the integral 0.1169, 0.5786, 2.5119, 3.2518. (A first version summed the integral crudely and cut the lag short, and came out 5–15 % off; with the trapezoid rule the two agree.) The integral up to long times goes to zero on the short ring, as it must when the spreading stops. **Holds**; Lean: `green_kubo_step`, `green_kubo_sum`.

## H11. Faster than sound

*Statement:* a push that is strong enough compresses and heats the gas in front of it, so its front travels faster than small sound waves. In a gas with one degree of freedom per ball (`γ = 3`) the jump conditions of an ideal gas give the front speed `U + √(U² + c_s²)` for a wall moving at `U`, with `c_s = √(3T/m̄)`.
*Test:* `python3 analyzer/hypotheses.py shock`: a wall starts moving at speed `U` into 400 balls of masses 1 and 2 at temperature 1, every collision exact, 50 runs; the front is where the mean velocity of the gas falls below `U/2`, followed over five times.
*Result:* (`c_s` = 1.414)

| wall speed `U` | 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| front measured | 1.80 | 2.05 | 2.77 | 4.54 | 8.41 |
| `U + √(U² + c_s²)` | 1.69 | 2.00 | 2.73 | 4.45 | 8.24 |

All fronts go faster than sound, more so the harder the push, and follow the formula to 1–4 %, the weakest push 7 % (bins of 4 spacings limit the front to about 2 %; the weakest push has a broad, noisy front). **Holds.** The push is faster than sound because the gas is not linear: the wave changes the medium it travels in. Vacuum is linear for light to a very good approximation, which is why light has no such front in empty space.

## H12. The push stops

*Statement:* a front is faster than sound only while something drives it; once the wall stops, the gas behind the front expands, and the front slows toward the speed of sound and stays above it.
*Test:* `python3 analyzer/hypotheses.py stop` (the gas of H11, 800 balls, 50 runs, wall at `U = 2` for 6 time units, then still).
*Result:* front speed between snapshots 12 time units apart: 5.0, 4.3, 3.7, 3.0, 3.0, 2.7, 2.7, 2.3, 2.0, 2.3, 3.3, 1.3 (sound 1.41, the pushed front 4.45). The front slows steadily toward the speed of sound; the last points scatter because the weakened pulse comes close to the threshold used to find it. **Holds**; how fast it slows (theory for a weak pulse in one dimension says the excess falls as `t^(−1/2)`) is not resolved by these data. This is a thunderclap or an explosion: faster than sound near the source, ordinary sound far away.

## H13. The whip

*Statement:* a whip carries a wave into ever less mass. As a row of balls from mass 1 down to 1/1000 in `K` equal steps (ratio `r` per link), each collision gives the lighter ball `2/(1+r)` times the speed (`whip_link`) and never more than all the energy (`whip_energy_share`), so the tip moves at `(2/(1+r))^K`; for a gradual taper all the energy reaches the tip and the speed tends to `√1000 = 31.6`. One abrupt step gives at most 2.
*Test:* `python3 analyzer/hypotheses.py whip` (every collision in time order).
*Result:*

| links `K` | 1 | 3 | 10 | 30 | 100 | 300 | 1000 |
|---|---|---|---|---|---|---|---|
| tip speed | 1.998 | 6.011 | 17.62 | 25.93 | 29.79 | 31.00 | 31.44 |
| share of the energy in the tip | 0.004 | 0.036 | 0.31 | 0.67 | 0.89 | 0.96 | 0.99 |

The runs agree with `(2/(1+r))^K` to every digit printed, with exactly `K` collisions (no ball is hit twice). **Holds.** The tip is fast because the energy ends in little mass, not because any wave goes faster: with a gradual taper the whip hands on almost all of its energy, with an abrupt one almost none. For light the same concentration raises the field (tapered waveguides, sharp tips), never the speed beyond `c`.

## H14. The whip for light

*Statement:* a wave carries its energy onward instead of handing it to one ball, so a gradual taper keeps the energy flux, not the energy in one place. (a) On a string whose mass per length falls from 1 to 1/1000 the sideways speed then grows only as `ρ^(−1/4)` (`1000^(1/4)` = 5.62), because the pulse stretches as the wave speeds up; a sudden step gives `2Z₁/(Z₁ + Z₂)` = 1.94 (`Z = √(Tρ)`). (b) Light in a guide with metal walls narrowing from 3 wavelengths to `w` keeps its power `A² ω k w / 4`, so the square of the field grows as `w₀ v_g(w₀) / (w v_g(w))`, with `v_g = c√(1 − (λ/2w)²)`: the field grows both because the light is squeezed and because it slows down. At `w = λ/2` the guide stops carrying light, so the whip for light has an end that the whip for balls does not.
*Test:* `python3 analyzer/hypotheses.py lightwhip`. (a) The wave equation on the string, a pulse sent onto tapers of different lengths. (b) The wave equation in two dimensions (a scalar field, zero on the walls, which is light polarised along the walls or a radio wave in a metal guide; lengths in wavelengths, so the same numbers hold for both), a source sending in the lowest mode, a gentle absorber at the far end; the field at the source frequency taken out by lock-in, and the waves going on and coming back separated by a fit, since what an absorber or a narrowing sends back otherwise spoils the comparison (a first version that skipped this was off by up to a factor 1.8 near the cutoff).
*Result:*

(a) tip speed / incoming, for taper lengths 0, 0.05, 0.2, 1, 3 (pulse width 0.01): 1.951, 3.214, 5.231, 5.932, 5.865, against 1.94 for a step and 5.62 for a gradual taper (the 5 % above it is where the stretched pulse becomes longer than the taper's scale and the simple rule stops holding).

(b)

| narrowing to `w` (wavelengths) | taper (wavelengths) | reflected | field² per power, measured | predicted |
|---|---|---|---|---|
| 1.53 | 10 | 0.002 | 2.049 | 2.041 |
| 1.00 | 10 | 0.012 | 3.411 | 3.416 |
| 0.73 | 10 | 0.001 | 5.498 | 5.514 |
| 0.60 | 10 | 0.021 | 8.862 | 8.919 |
| 0.60 | 0 (sudden) | 0.481 | 8.871 | 8.919 |
| 0.47 | 10 | 0.83 (the fit's estimate; everything) | — | no mode: power beyond 1·10⁻⁵ |

**Holds.** A gradual narrowing passes almost all the light and raises the square of the field nine times at 0.6 wavelengths; a sudden one sends half the power back (the light's version of the abrupt whip); below half a wavelength the guide reflects everything. The light does not get faster: it gets slower and stronger. Going further needs fields bound to electrons in a metal (plasmons), which the scalar model here does not contain.

## H15. Squeezing light

*Statement:* light between a fixed mirror and one coming in gains energy at every bounce (the Doppler shift `(1 + β)/(1 − β)` there and back), as a ball gains `2U` from a moving wall. For a slow squeeze frequency × length should be kept (an adiabatic invariant), as speed × length is for the ball: squeezed tenfold, the light has ten times the frequency, the ball ten times the speed and a hundred times the temperature. A fast squeeze was expected to give more.
*Test:* `python3 analyzer/hypotheses.py squeeze` (bounce by bounce, squeezed to a tenth, mirror speeds from 10⁻⁴ to 0.6 of the light's or ball's speed).
*Result:* frequency × gap and speed × gap are 1.0000 at every mirror speed, from 23 026 bounces down to 4. Lean shows why: one round trip shrinks the gap by `(1 − β)/(1 + β)` (`squeeze_light_gap`) while the frequency rises by the inverse (`squeeze_light_cycle`), and for the ball the gap becomes `L v/(v + 2U)` while the speed becomes `v + 2U` (`squeeze_ball_cycle`). **Holds**, and exactly, not only for a slow squeeze (measured each time the light is back at the fixed mirror; in between, the product swings within one bounce). The expected extra gain from a fast squeeze is **refuted** for one particle or one wave train; in a gas of many balls a fast squeeze makes a shock (H11) and heats more than a slow one. The energy of the light rises as 1/length, paid for by the work against its pressure; the limit is the mirror: it must survive the pressure and the rising frequency, which is why the experiments use mirrors made of plasma.

## H16. The pendulum pulled in

*Statement:* a pendulum whose string is pulled in slowly keeps its swing's energy over its frequency, and its amplitude grows as `(L₀/L₁)^(3/4)`. This was Einstein's answer when Lorentz asked about such a pendulum at the Solvay conference of 1911, and the root of Ehrenfest's rule that quantum numbers stay put under slow changes (`E = nhν` keeps `n`). Unlike H15 a fast pull breaks it, by an amount that depends on when in the swing it comes. In an atom the slow change (raising the nuclear charge slowly) is the pendulum; an excitation is a jump in `n` and makes the orbit longer and slower, and an electron in motion is time dilation, not a shorter string: de Broglie's clock ticks at `ν₀/γ` and keeps step with a wave of frequency `γν₀` and phase velocity `c²/v`, which gives `λ = h/p`.
*Test:* `python3 analyzer/hypotheses.py shorten` (the equation `d/dt(L²θ') = −gL sin θ`, string pulled from 1 to 1/4 at a steady rate, swing 0.05 rad, 12 starting phases).
*Result:*

| time of the pull (periods) | 0.01 | 0.1 | 0.5 | 2 | 10 | 50 |
|---|---|---|---|---|---|---|
| E/ω after/before, mean | 4.06 | 3.45 | 1.105 | 1.006 | 0.9997 | 0.9995 |
| smallest – largest over phases | 0.14 – 7.98 | 0.31 – 6.60 | 0.65 – 1.56 | 0.89 – 1.12 | 0.976 – 1.024 | 0.996 – 1.003 |
| amplitude after/before | 5.18 | 4.83 | 2.94 | 2.836 | 2.829 | 2.828 |

Slowly, energy over frequency is kept to 0.05 % on average and within 0.4 % at every phase (0.9957 to 1.0032) and the amplitude grows by 2.828 against `4^(3/4)` = 2.828. Pulled fast, it ends between 1/8 and 8 depending on the phase, exactly the `r⁻³` and `r³` (`r` = 2) of the Lean theorems for a pull at the end and at the bottom of the swing; the mean 4.06 is their average, `(8 + 1/8)/2`. **Holds.** A fast change of an atom can likewise leave it in another state: that is a quantum jump, where H15 had no room for one.

## H17. Jump or shaken off

*Statement:* when the nucleus changes suddenly (in the beta decay of tritium its charge goes from 1 to 2 in an instant), the electron's state is unchanged at that moment, and it is spread over the states of the new atom with the squares of the overlaps: the lowest state with `(8(Z₀Z₁)^(3/2)/(Z₀ + Z₁)³)²` = 512/729 = 0.7023 for 1 → 2, the rest shared between higher bound states (a quantum jump up) and free states (the electron is shaken off). Jump and shake-off are one process with two kinds of end state. A slow change keeps it in the lowest state, as the slowly pulled pendulum (H16) keeps its energy over frequency.
*Test:* `python3 analyzer/hypotheses.py jumps` (radial Schrödinger equation for s states, grid 0.05 bohr out to 300, Crank–Nicolson in time, the charge raised linearly from 1 to 2 over the given time, then the state split over the new atom's states).
*Result:* (atomic units of time; the 1s–2s period of He⁺ is 4.2)

| time of the change | 0 | 0.1 | 0.5 | 1 | 3 | 10 | 30 |
|---|---|---|---|---|---|---|---|
| stays in the lowest state | 0.7032 | 0.7041 | 0.7172 | 0.7443 | 0.8705 | 0.9749 | 0.9968 |
| jumps to another bound state | 0.2707 | 0.2703 | 0.2628 | 0.2440 | 0.1278 | 0.0240 | 0.0029 |
| shaken off (free) | 0.0261 | 0.0256 | 0.0199 | 0.0117 | 0.0017 | 0.0011 | 0.0002 |

The sudden change gives 0.7032 against the overlap formula's 0.7023 (the grid's error), with 27 % jumping to higher bound states and 2.6 % leaving the atom. As the change gets slower than the atom's own period, both fall away and the electron stays put. **Holds.** The shake-off falls faster than the jumps, since leaving needs the most energy. This is the atom's version of H16: a quantum jump is what a sudden change does to a state, and the electron flying off is the same thing ending in a free state.

## H18. When the jump comes

*Statement:* the stationary 1s state has no position in an orbit, so a sudden change gives the same result whenever it comes. An electron in a mixture of 1s and 2s swells and shrinks with the period `2π/(E₂ − E₁)`, and then the moment matters, as the phase of the swing did for the pendulum (H16).
*Test:* `python3 analyzer/hypotheses.py timing` (charge 1 → 2 suddenly after a wait; states from the radial solver of H17).
*Result:* from (1s + 2s)/√2 the share left in the new lowest state goes 0.2008, 0.2511, 0.3726, 0.4940, 0.5443 and back over one period (16.77); from pure 1s it is 0.7032 at every moment. **Holds** (it is the overlap rule of H17 with the phases of the mixture; the formula `|a + b e^(−iΔEt)|²/2` gives the same digits).

## H19. Which way the kick goes

*Statement:* a sudden kick to the nucleus gives every point of the electron's cloud the momentum `q` in the nucleus's frame; the electron stays in its state with `|⟨ψ|e^(iq·r)|ψ⟩|²`. A round 1s cloud cannot care about the direction; a 2p_z cloud has an axis, and for small `q` the rule is `1 − q²⟨(q̂·r)²⟩`, `1 − 18q²` along the axis and `1 − 6q²` across.
*Test:* `python3 analyzer/hypotheses.py kick` (the overlap from the density's two parts, `j₀` and `j₂` Bessel functions, by quadrature).
*Result:*

| kick `q` | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|
| 1s, any direction | 0.9975 | 0.9901 | 0.9610 | 0.9148 | 0.7847 |
| 2p_z, along the axis | 0.9559 | 0.8334 | 0.4676 | 0.1518 | 0.0105 |
| 2p_z, across | 0.9851 | 0.9420 | 0.7903 | 0.5963 | 0.2621 |

The direction matters for 2p and the small-kick rule holds where it should (0.9550 and 0.9850 at `q` = 0.05). **Holds.** A kick along the axis of the orbital dislodges it most, because the cloud is longest that way.

## H20. A spin left behind

*Statement:* a spin along a field that turns by `θ` follows it if the turn is slow compared with its precession, and is left behind if the turn is fast; then it is flipped with probability `sin²(θ/2)` (`spin_flip_half_angle`). H16 for spin.
*Test:* `python3 analyzer/hypotheses.py spin_turn` (the precession equation, field turned by 120° over times from 0.001 to 30 Larmor periods).
*Result:* flip probability 0.7500, 0.7497, 0.7237, 0.2778, 0.0029, 0.0000, 0.0000, 0.0000 (`sin²(60°)` = 0.75). **Holds.** The angle of the spin matters exactly when the change acts on the spin; a change of the nuclear charge (H17) does not, so there it played no part.

## H21. Checks that freeze (Zeno)

*Statement:* a two-level system driven fully into its other state over the time `T` (`ΩT = π`), but checked `N` times on the way, is found where it started with probability `cos(ΩT/2N)^(2N)`, which tends to 1 (`zeno_limit`): each short stretch moves it only by an amount that grows as the square of the time.
*Test:* `python3 analyzer/hypotheses.py zeno` (the 2 × 2 evolution stepped, with the checks).
*Result:* for 1, 2, 5, 10, 30, 100, 1000 checks: 0.0000, 0.2500, 0.6054, 0.7805, 0.9210, 0.9756, 0.9975, equal to the formula (the stepping is the formula here; the content is the Lean limit). **Holds.**

## H22. The echo

*Statement:* spins with spread-out frequencies lose step; a flip at `τ` turns each spin's lead into a lag of the same size, so at `2τ` all meet again, whatever the spread (`echo_phase`). If the frequencies also wander, the echo is partly lost; that loss is what echo experiments measure.
*Test:* `python3 analyzer/hypotheses.py echo` (2000 spins, frequency spread 1, flip at `τ` = 5).
*Result:* coherence at `t` = 0, 2.5, 5, 7.5, 10, 12.5: fixed frequencies 1.000, 0.085, 0.011, 0.085, **1.000**, 0.085; wandering by 0.05: 0.903 at `2τ`; wandering by 0.3: 0.022. Without the flip the coherence at 10 would be `e^(−50)`. **Holds.** A precise new motion gathers all the spins in the same place again, as long as nothing has disturbed them at random in between.

## H23. Checks during a slow change

*Statement:* the charge of H17 raised from 1 to 2 over the time 3 leaves 13 % outside the new lowest state. Checking the electron `N` times on the way for being in the lowest state of the charge at that moment should drag it along: the more checks, the more stay.
*Test:* `python3 analyzer/hypotheses.py zeno_atom`.
*Result:*

| checks | 0 | 1 | 3 | 10 | 30 | 100 |
|---|---|---|---|---|---|---|
| kept by the checks | 1 | 0.9045 | 0.9292 | 0.9687 | 0.9882 | 0.9963 |
| then in the new lowest state | 0.8705 | 0.9656 | 0.9896 | 0.9984 | 0.9998 | 1.0000 |
| together | 0.8705 | 0.8733 | 0.9195 | 0.9672 | 0.9880 | 0.9963 |

**Holds.** Frequent checks hold the electron in the lowest state of the moment and so carry it through a change that would otherwise make it jump. Note what "those that did not jump" means: before a check, the electron is in a mixture of all outcomes; only a check (a measurement) sorts it, and after it the ones found in the lowest state are exactly there.

## H24. Landau–Zener

*Statement:* two levels crossing at the rate `v` with coupling `g` (`H = (vt/2)σ_z + gσ_x`): the system stays in the crossing level (jumps the gap) with probability `exp(−2πg²/v)`. One formula for the whole passage from slow (follow, H16/H20) to fast (jump, H17).
*Test:* `python3 analyzer/hypotheses.py landau_zener` (g = 0.5, from long before to long after the crossing).
*Result:* v = 0.2, 0.5, 1, 2, 5, 10, 30: 0.0006, 0.0418, 0.2080, 0.4579, 0.7338, 0.8517, 0.9506 against 0.0004, 0.0432, 0.2079, 0.4559, 0.7304, 0.8546, 0.9490 (the remainder is the finite start and end times). **Holds.** Lean: `landau_zener_fast` (→ 1 as v → ∞), `landau_zener_slow` (→ 0 as v → 0⁺).

## H25. Anti-Zeno

*Statement:* a level coupled to a band of 400 close levels (coupling 0.02 each), checked every `τ`; the rate is `−ln(survival)/τ`. For a band away from the level (1 to 3), checks at `τ ~ 1/distance` should make it decay fastest, with very frequent checks freezing it (Zeno) and rare ones letting it barely decay.
*Test:* `python3 analyzer/hypotheses.py anti_zeno`.
*Result:* band away: τ = 0.03, 0.1, 0.3, 1, 3, 10, 30 gives 0.0048, 0.0159, 0.0466, **0.1118**, 0.0325, 0.0085, 0.0032: a clear maximum at τ = 1, 35 times the rate left alone. Band around the level (−1 to 1): 0.0048, 0.0160, 0.0480, 0.160, 0.463, 0.640, 0.305, rising to the golden-rule value 0.50 (overshooting to 0.64; the fall at 30 is the long-time tail of a finite band, since the coupling is a quarter of the band width). **Holds** for the band away from the level; whether checks freeze or speed up depends on how fast they come compared with the distance to what the state can decay into.

## H26. An electron that goes round

*Statement:* a packet of s states around `n₀` (weights `exp(−(n − n₀)²/2σ²)`) returns to its start every Kepler period `2πn₀³` (`rydberg_spacing`: the levels are `≈ 1/n³` apart), spreads in a few orbits, splits into two at a quarter of the revival time `T_rev = 4πn₀⁴/3` (returns every half orbit), is whole again but half an orbit late at `T_rev/2`, and is back at `T_rev`.
*Test:* `python3 analyzer/hypotheses.py rydberg` (levels from the radial grid, h = 0.25; return probability `|⟨ψ(0)|ψ(t)⟩|²` over windows of two Kepler periods).
*Result:* n₀ = 30, σ = 1.2 (grid levels to 1 part in 10⁵ of `−1/2n²`; windows start one orbit before the predicted moment, the first one half an orbit before):

| window | highest return | returns at (orbits into the window) | predicted |
|---|---|---|---|
| around 1 orbit | 0.742 | 0.49, 1.49 | 0.5, 1.5 |
| around `T_rev/4` | 0.472 | 0.01, 0.48, 0.96, 1.45, 1.97 | every 0.5 |
| around `T_rev/2` | 0.846 | 0.44, 1.44 | 0.5, 1.5 (half an orbit late) |
| around `T_rev` | 0.794 | 0.89, 1.89 | 1.0 |

**Holds.** The returns drift early (0.06 orbit at `T_rev/2`, 0.11 at `T_rev`): the packet's period is about 1 % shorter than `2πn₀³`, which is the third-order part of the levels averaged over the packet, `6σ²/n₀²` = 1 %. At n₀ = 15 that part (`2k³/n⁵`) is 4 times larger at the same σ and smears the fractional revivals (returns 0.87 at `T_rev` with σ = 1.2, 0.84 with σ = 1.5; at `T_rev/2` a weaker return, 0.70, half an orbit late, no clean halves). (Corrected in the audit of 12 Dec: 8 times and 0.84 before, with σ not stated.) The electron behaves as a particle in an orbit for a few turns, then as a wave whose parts interfere, then as a particle again.

## H27. Echo of diffusing spins

*Statement:* walkers diffusing with `D` in a field growing along x (phase rate `kx`), flipped at `τ`: the echo at `2τ` is `exp(−(2/3)Dk²τ³)` (`echo_cube`), falling with the cube of the time, and the slope of `−ln(echo)` against `τ³` gives D back. This measures diffusion with an echo instead of a spreading.
*Test:* `python3 analyzer/hypotheses.py echo_diffusion` (20 000 walkers, D = 0.5, k = 0.2, dt = 0.01).
*Result:* τ = 1–5: 0.9866, 0.8986, 0.6994, 0.4242, 0.1943 against 0.9868, 0.8988, 0.6977, 0.4260, 0.1889; D from the slope **0.494** (set 0.5). **Holds.**

## H28. Zeno against tunnelling

*Statement:* a particle in a double well `(x² − b²)²` (b = 1.5) tunnels from left to right in half a tunnelling period (75.1). Checked N times on the way, it should stay on the left.
*Test:* `python3 analyzer/hypotheses.py zeno_tunnel` (Crank–Nicolson, h = 0.01; two kinds of check).
*Result:* together (kept by the checks × on the left at the end):

| checks | 0 | 1 | 3 | 10 | 30 | 100 | 300 | 1000 |
|---|---|---|---|---|---|---|---|---|
| "is it in the left-well state?" | 0.002 | 0.250 | 0.530 | 0.797 | 0.922 | 0.974 | 0.990 | 0.996 |
| "is it at x < 0?" (sharp) | 0.002 | 0.248 | 0.523 | 0.772 | 0.871 | 0.632 | 0.444 | |
| "is it at x < 0?" (edge 0.3 wide) | | | | 0.742 | 0.790 | 0.529 | 0.217 | 0.029 |

The well-state check follows the two-level formula `cos(π/2(N+1))^(2(N+1))` to 0.002 (the checks together 0.9957 at 1000 against 0.9975; the share kept by the checks lies above the formula by up to 0.017 at 10). The position check freezes up to about 30 checks and then reverses: the same with half the time step to 0.005 at 30 checks and 0.025 at 300, the reversal slightly stronger, so it is not the numerics. A sharp cut gives the wave function an unbounded energy spread; just after a cut the leak grows as `√Δt`, not `Δt²`, so many checks leak more (anti-Zeno). **Holds for checks gentle compared with the energies they stir up; reverses for sharp ones.** The softer edge is worse, since each check also removes amplitude from inside the barrier.

## H29. Shaking walls (Fermi acceleration)

*Statement:* a ball between a fixed wall and a shaking one (the simplified Fermi–Ulam map: each hit adds `U sin(phase)`, the phase moves on by `K/v`). With regular shaking the speed stays bounded; with the phase at random at each hit the mean square speed grows by `U²/2` per hit, without limit.
*Test:* `python3 analyzer/hypotheses.py fermi_ulam` (5000 balls, U = 1, K = 100, 10⁵ hits).
*Result:* regular wall: mean v² 8.3, 20.8, 26.6, 29.2, 29.7 after 10, 10², 10³, 10⁴, 10⁵ hits, largest speed 10.6 (stuck below about √K = 10); random phases: 9.2, 54.6, 495, 5122, 52 015 against 4 + hits/2 = 9, 54, 504, 5004, 50 004 (scatter of the same 5000 balls, ±2–4 %). **Holds.** Regular motion shares out no energy in the long run (H15's exact invariant survives as a barrier); randomness heats.

## H30. Refraction from shaken electrons

*Statement:* light passing through matter shakes its electrons sideways; each is held by a spring (frequency `ω₀`) and swings at the light's frequency with the amplitude `f/(ω₀² − ω²)` (`driven_swing`). The swinging electrons radiate a wave of their own that adds to the light with a shifted phase. The sum travels as one wave with `n² = 1 + ωp²/(ω₀² − ω²)`: slower than light in vacuum below the spring frequency (the electrons swing with the field, `index_above_one`), with a phase faster than light above it (against the field, `index_below_one`), and no wave at all in between (`index_stop_band`).
*Test:* `python3 analyzer/hypotheses.py refraction` (the field on a 1D grid, c = 1; from x = 10 a medium of electrons on springs, `ω₀` = 2, `ωp` = 1, damping 0.02, each driven by the local field and feeding back its current; no index is put in; the wave number inside is read from the phase of the steady field between x = 14 and 30).
*Result:*

| ω | 0.5 | 1.0 | 1.5 | 1.8 | 2.1 | 2.6 | 3.0 | 4.0 |
|---|---|---|---|---|---|---|---|---|
| n measured | 1.1249 | 1.1547 | 1.2535 | 1.5209 | (no wave) | 0.7986 | 0.8945 | 0.9576 |
| n from one driven electron | 1.1255 | 1.1547 | 1.2536 | 1.5218 | `n² < 0` | 0.7985 | 0.8944 | 0.9574 |
| electrons behind the field | 0.2° | 0.4° | 1.0° | 2.7° | | 178.9° | 179.3° | 179.6° |

At ω = 2.1 the field dies away just inside the surface by 2.50 per unit length against `ω√(−n²)` = 2.52: the light is turned back. **Holds.** The index is the collective answer of the shaken electrons, and the lag of 0° or 180° is what makes it above or below 1. The largest deviation, 0.0009 at ω = 1.8, is next to the resonance where the damping matters.

## H31. The same in all directions?

*Statement:* if the electrons are held equally stiffly in every direction, every polarisation sees the same index; if the springs are stiffer one way, the two polarisations get different indices, smaller for the stiffer one (`stiffer_smaller_index`). That is birefringence (calcite, quartz); cubic crystals and glass are the same all ways.
*Test:* the run of H30 with `ω₀` = 2.0 for one polarisation and 2.5 for the other.
*Result:* ω = 0.5, 1.0, 1.5: 1.1249 / 1.0801, 1.1547 / 1.0911, 1.2535 / 1.1181 against 1.1255 / 1.0801, 1.1547 / 1.0911, 1.2536 / 1.1180; the difference grows towards the softer spring's resonance (0.045 to 0.136). **Holds.**

## H32. No signal faster than light

*Statement:* above the spring frequency the crests move faster than light (n = 0.894 at ω = 3), but a signal switched on at t = 0 cannot: the electrons only start to swing when the light reaches them, and every part of the system only pushes its neighbours (`lightcone`: a local update spreads at most one cell per step).
*Test:* `python3 analyzer/hypotheses.py front` (the grid of H30; a wave at ω = 3 switched on at x = 6, the medium from x = 10, recorded at x = 30).
*Result:* the field first reaches 10⁻⁶, 10⁻⁴, 10⁻², 0.5 of its steady size at t = 23.46, 23.64, 23.87, 24.19 in vacuum and 23.47, 23.66, 23.90, **28.77** in the medium. Light takes 24.00 (the grid smears the front by a few tenths, the same in both runs); the phase velocity would bring it at 21.89 and the group velocity at 29.94. **Holds.** The front comes exactly as fast as without the medium; what follows behind it builds up to the steady wave about as fast as the group velocity says. A phase velocity above c carries nothing.

## H33. Slow light

*Statement:* a pulse moves at `c/n_g` with `n_g = n + ω dn/dω` (`group_index`), which near the spring frequency is much larger than n.
*Test:* `python3 analyzer/hypotheses.py slow_light` (Gaussian pulses with envelope widths 25 and 60 in time; the centre of the energy's arrival at x = 15 and 35, inside the medium).
*Result:* ω = 1.0: 1.2513, 1.2511 against 1.2509; ω = 1.5: 1.8407, 1.8393 against 1.8396; ω = 1.8 (n = 1.52): 4.79, 5.11 against 5.21. **Holds**, with the caveat that close to the resonance the pulse's own spread of frequencies matters: n_g changes fast across it, and the higher frequencies are absorbed more; a longer pulse (narrower in frequency) comes closer.

## H34. Absorption fixes refraction

*Statement:* the electrons answer only after they are pushed, so the response `χ = P/E` obeys `Re χ(ω) = (2/π) PV ∫ ω' Im χ(ω')/(ω'² − ω²) dω'`: the absorption at all frequencies alone gives the refraction at each.
*Test:* `python3 analyzer/hypotheses.py kramers_kronig` (one broadband flash; damping 0.3; E and P recorded at x = 12, inside the medium; χ from their Fourier transforms; the integral over 0 < ω' < 6 with the singular point subtracted).
*Result:*

| ω | 0.50 | 1.01 | 1.51 | 1.80 | 2.20 | 2.60 | 2.99 | 4.00 |
|---|---|---|---|---|---|---|---|---|
| Re χ measured | +0.2664 | +0.3310 | +0.5412 | +0.8737 | −0.7387 | −0.3383 | −0.1954 | −0.0827 |
| from the absorption alone | +0.2658 | +0.3302 | +0.5396 | +0.8689 | −0.7427 | −0.3392 | −0.1959 | −0.0832 |

**Holds** to 0.001–0.005 (the cut at ω' = 6 and the frequency step). No Lean proof: the theorem needs complex analysis beyond what is set up here.

## H35. Layers that turn light back

*Statement:* 40 thin sheets of electrons 1 apart, held by stiff springs (ω₀ = 20, nothing resonates near the light's frequencies); averaged they are a medium with n ≈ 1.1. Where half a wavelength fits between the sheets, all the small reflections are in step (`bragg_in_step`) and the light is turned back.
*Test:* `python3 analyzer/hypotheses.py bragg` (transmission measured against the same run without sheets; the transfer matrix of the sheets for comparison).
*Result:*

| ω | 1.0 | 2.0 | 2.5 | 2.7 | 2.85 | 3.0 | 3.1 | 3.3 | 4.0 |
|---|---|---|---|---|---|---|---|---|---|
| transmitted (grid) | 1.000 | 0.976 | 0.727 | 0.003 | 0.0005 | 0.002 | 0.023 | 0.816 | 0.975 |
| transfer matrix | 1.000 | 0.974 | 0.732 | 0.0001 | 0.0000 | 0.0000 | 0.0015 | 0.820 | 0.970 |
| half wavelength / spacing | 2.86 | 1.43 | 1.14 | 1.06 | **1.00** | 0.95 | 0.92 | 0.86 | 0.71 |

**Holds.** The light is stopped from 2.7 to 3.0, centred where half a wavelength equals the spacing; in the gap the grid leaves 0.0005–0.003 where the matrix gives 0 (the steady state is not fully reached in a stop band). The order of the electrons decides, not only their springs.

## H36. Faraday rotation

*Statement:* a magnetic field along the beam makes the shaken electrons circle (cyclotron frequency 0.2); right and left circular light get `n² = 1 + ωp²/(ω₀² − ω² ∓ ω ω_c)` (`faraday_split`), and a linearly polarised beam turns by `(k₊ − k₋)/2` per unit length.
*Test:* `python3 analyzer/hypotheses.py faraday` (two polarisations on the grid, linearly polarised light in, ω = 1).
*Result:* without the field both circular waves have n = 1.15471 and the polarisation does not turn; with it n = 1.14566 and 1.16497 against 1.14564 and 1.16496, turning 0.5534 degrees per unit length against 0.5535. **Holds.**

## H37. New colours from stiff springs

*Statement:* springs that stiffen when stretched (force `−ω₀²P − bP³`, b = 0.1), driven at ω = 0.6: since `cos³ = (3 cos + cos 3)/4` (`cube_harmonics`), the electrons radiate at 3ω, growing as the cube of the field, and the part at ω stiffens the spring by `(3/4)bP₀²` on average, so the index falls as the light gets stronger (the Kerr effect).
*Test:* `python3 analyzer/hypotheses.py harmonics` (four source strengths; lock-in with a Hann window at ω and 3ω at x = 12; n from the phase between 14 and 30).
*Result:* field 0.47, 0.93, 1.87, 3.73 gives light at 3ω of 7.8·10⁻⁵, 6.2·10⁻⁴, 4.8·10⁻³, 3.4·10⁻² (ratio to field³ 7.7, 7.6, 7.4, 6.5·10⁻⁴: constant while weak), power **2.93**; n = 1.12901, 1.12889, 1.12841, 1.12656 against the Kerr prediction 1.12900, 1.12887, 1.12839, 1.12656 (linear 1.12904). **Holds.** (A plain lock-in leaked enough of the main wave into the 3ω reading to spoil the weakest point; the Hann window removes it.)

## Deeper analyses (second round)

### H18b. Where in the orbit the nucleus changes

*Statement (the original idea: the jump depends on where the electron is in its orbit):* a packet of s states around n₀ = 30 (σ = 2.5) swings between the nucleus and its outer turning point; the charge drops suddenly from 1 to 0.8 (as when a decay leaves the nucleus with less charge). Classically the electron is torn loose only if it is closer than `r = 0.4n₀²` = 360 when the change comes, which a radial orbit spends 4.05 % of its time.
*Test:* `python3 analyzer/hypotheses.py orbit_timing` (the packet from the radial grid, h = 0.25; the share left outside the 56 bound states of charge 0.8).
*Result:*

| time / Kepler period | 0 | 0.25 | 0.375 | 0.4375 | **0.5** | 0.5625 | 0.625 | 0.75 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|
| mean r of the packet | 1797 | 1484 | 1038 | 828 | **754** | 835 | 1012 | 1382 | 1650 |
| torn loose | 0.0000 | 0.0005 | 0.052 | 0.125 | **0.169** | 0.150 | 0.097 | 0.022 | 0.003 |

Pure n = 30, which has no place in the orbit: 0.0417, against the classical 0.0405; the mean of the sixteen moments over one orbit is 0.043. **Holds.** When the change comes while the electron is near the nucleus, 17 % is torn loose; when it is far out, none. A stationary state gives the orbit average. The packet's width in time (it is wider than the classical 4 % window) smears the peak from 1 to 0.17.

### H28b. Why sharp checks leak

*Statement:* after a sharp check (cut at x = 0) the wave function has a step, and a step leaks as `√Δt` at short times; a check for the left-well state leaks as `Δt²`. Then `N` checks over a fixed time lose `N·(T/N)^½`, which grows with `N` (anti-Zeno), against `N·(T/N)²` → 0 (Zeno).
*Test:* `python3 analyzer/hypotheses.py zeno_leak` (exact evolution from the grid's eigenstates).
*Result:* slope of log(leak) against log(Δt): sharp 0.56, 0.62, 0.59 for Δt in 0.001–0.01, 0.01–0.1, 0.1–1; well state 2.000 in all three. **Holds roughly** for the sharp check (0.6 against ½; the grid, h = 0.01, rounds the step) and exactly for the well state. From the single-check leak, 100 checks should keep about 0.67; H28 measured 0.63.

### H25b. The overshoot above the golden rule

*Statement:* in H25 the band around the level gave a rate up to 1.27 times the golden rule; suspected cause: the coupling (rate 0.5) is a quarter of the band width.
*Test:* `python3 analyzer/hypotheses.py anti_zeno_weak` (couplings 0.02, 0.01, 0.005).
*Result:* largest rate / golden rate 1.273, 1.045, 1.006; with the weakest coupling the rate climbs from 0.095 (τ = 0.3) to 1.001–1.006 (τ = 100–300). **Explained**: the overshoot is the strong coupling, and goes away with it. (The fall at the longest intervals for the stronger couplings is the survival reaching the limit of the finite band, or machine precision.)

### H33b. Slow light at the resonance

*Result:* pulse widths 25, 60, 150, 400 at ω = 1.8: n_g = 4.79, 5.11, 5.17, 5.18. The prediction used in H33 left out the damping; with damping 0.02, `n_g = Re d(ωn)/dω` = 5.187. **Holds** to 0.1 % for long pulses.

### H14a revisited

The string's tip speed stayed 2–7 % above `ρ^(−1/4)` = 5.62: 5.87, 5.84, 6.00 for tapers 3, 10, 30. The cutoff of an exponential taper (`κc/2`) was suspected and is **not** the cause (longer tapers do not come closer). Halving the grid spacing at taper 10 gives 5.84 → 5.73, and the pulse width moves it by ±0.03: part of the excess is the grid. Not resolved. *Later:* resolved in H177: at zero spacing the tip's peak is 5.795, 5.690, 5.647 for tapers 3, 10, 30, the grid error is second order (and reached that order only below the spacing used here), and the rest is a real excess of 5.623·(b − 8.91 b²), b = 0.1322/taper, a change of the pulse's shape rather than more energy.

### H1 revisited

The coefficients 0.40–0.47 (ppμ to ttμ) against 0.48 are not a discrepancy: the fit of H6, `c = 0.4842 − 0.2650·√(m/M)`, accounts for them (0.395 for ppμ). What sets 0.4842 itself (the adiabatic correction to the picture with nuclei at rest, which could be computed from our own electron solutions) has not been worked out. (Done in H122: the limit is 0.476, not 0.484.)

### Orbital frequency 1/n³ with the walkers

Not possible with the walker engine as it stands: it finds the lowest state of each symmetry (1s, and with a node the lowest P state), not the high states whose spacing gives the `1/n³` orbit; H26 tested the orbit with the radial grid instead.

## H38. Mass from a field filling space

*Statement:* light in a sea of free electrons (springs of strength 0, plasma frequency ωp = 1) obeys `ω² = k² + ωp²`, the relation `E² = p²c² + m²c⁴` of a particle with mass ωp: a pulse moves at `k/ω < c` and nothing passes below `ω = ωp`. This is the mechanism by which a field filling space (for the electron and muon: the Higgs field) gives a particle mass, which was first understood for light in plasmas and superconductors. Why the electron and the muon couple with different strengths is not explained by the Standard Model and is not tested here.
*Test:* `python3 analyzer/hypotheses.py massive_light` (the grid of H30 with `ω₀` = 0, damping 0.002).
*Result:*

| ω (energy) | 1.1 | 1.3 | 1.6 | 2.0 | 3.0 |
|---|---|---|---|---|---|
| k (momentum) measured | 0.4591 | 0.8307 | 1.2490 | 1.7321 | 2.8287 |
| `ω² − k²` (mass²) | 0.9992 | 0.9999 | 1.0000 | 0.9998 | 0.9986 |
| pulse speed measured | 0.4171 | 0.6423 | 0.7805 | 0.8659 | 0.9425 |
| `k/ω` | 0.4174 | 0.6390 | 0.7806 | 0.8660 | 0.9429 |

At ω = 0.8 the field dies away inside by 0.600 per unit length, `√(ωp² − ω²)` = 0.600. **Holds.** The light in the plasma is a particle with mass: at rest it oscillates at `ω = m` (de Broglie's clock, H16), and moving it has `k = p`.

## H39. The vacuum as a medium

*Statement:* to lowest order the vacuum of quantum electrodynamics adds `(2α²/45m⁴)[(E² − B²)² + 7(E·B)²]` to the Lagrangian (Heaviside–Lorentz, ħ = c = 1; the coefficient checked against the Wikipedia article on the Euler–Heisenberg Lagrangian). A weak probe on a strong background sees an index; predictions: in a static field across the beam `n − 1 = (4 or 7)·(α/90π)(B/B_c)²` for the two polarisations; head-on against a light beam four times that; a beam moving the same way changes nothing, and a single beam never acts on itself, since for it both `E² − B²` and `E·B` are zero.
*Test:* `python3 analyzer/hypotheses.py vacuum_light` (D and H linearised around the background, Maxwell's equations solved for the two polarisations; constants from `scipy.constants`).
*Result:* `(n − 1)/(α/90π)` with field 1 in units of `E_c`: static field 4.0000, 7.0000; head-on beam 16.0000, 28.0000; same-way beam 0.0000, 0.0000. `E_c` = 1.323·10¹⁸ V/m, `B_c` = 4.414·10⁹ T. A laser of 10²³ W/cm² (peak field 6.6·10⁻⁴ `E_c`) gives head-on `n − 1` = 3.1·10⁻¹⁰, a phase shift of π only after 1.3 km, while a focus is micrometres long; a 2.5 T laboratory magnet gives 3·10⁻²³ and 6·10⁻²³; 10⁹ T (a magnetar) 5·10⁻⁶ and 9·10⁻⁶. **Holds** (derived; it agrees with the known birefringence factors 4 and 7, which we had from memory). For the earlier question: light cannot steepen itself in vacuum at all, and light-on-light needs beams that meet; that is why the vacuum's nonlinearity is so hard to see.

## H40. Light on light

*Statement:* in the vacuum of H39, for one polarisation (E along y, B along z, so `E·B = 0`), `D = E(1 + 4a(E² − B²))` and `H = B(1 + 4a(E² − B²))`. A weak probe meeting a strong pulse head-on sees `n − 1 = 16aE²` for the time the pulse takes to pass it at twice the speed of light, a phase delay of `8aω∫E²dx`, proportional to the pulse's intensity. A probe moving the same way, overlapping the pulse all the time, is not touched, and a pulse does not act on itself (`plane_wave_invariants`).
*Test:* `python3 analyzer/hypotheses.py light_on_light` (the nonlinear Maxwell equations on a staggered grid, E recovered from D by iteration; the coefficient blown up to a = 10⁻³ so that the effect is visible; probe ω = 10, pump a unipolar pulse; the probe's phase from a run with the pump minus a run with the pump alone, against a run with the probe alone).
*Result:* head-on, pump 1 and 2: phase delay 0.28289 and 1.13246 against 0.28359 and 1.13437 (×4 for twice the field, as predicted). The same way: 0.00979 and 0.04290 on the grid of 0.02; halving the grid gives 0.00945 for pump 2 (a factor 4.5 smaller, as a grid error of order dx²); on the grid of 0.005 the iteration broke down (not followed up). The pump alone changed by 2.8·10⁻³ of 2 in 35 units, also a grid effect. **Holds.** Light moving the same way does not collide; head-on it does.

## H41. A mass that grows along the way

*Statement:* light in a plasma whose density rises along x (`ωp² = (x − 10)/20`) is a particle whose mass grows with x (H38). It slows and turns where `ω = ωp(x)`, at `x = 10 + 20ω²`, and comes back after `2∫ω/k dx = 80ω²`, plus 4 for the vacuum legs: the delay of a particle with energy ω rolling up that hill.
*Test:* `python3 analyzer/hypotheses.py mass_ramp` (pulse width 15, the centres of the energy going in and coming back at x = 8).
*Result:* ω = 1.0: 84.24 against 84.00; ω = 0.8: 56.37 against 55.20; ω = 0.6: 30.74 against 32.80, where the pulse and its echo overlap at x = 8 and the split is not clean. **Holds** where the measurement is clean.

## H42. The energy of the freed part

*Statement:* in H18b, a piece of the cloud at r ends, when the charge drops suddenly, with the energy `E₀ + (1 − Z₁)/r`; so the freed part's mean energy should be largest when the packet is at the nucleus.
*Test:* `python3 analyzer/hypotheses.py freed_energy` (the freed part split over the 274 free states below 0.02 on the grid).
*Result:* at 0.375, 0.4375, 0.5, 0.5625, 0.625 of the Kepler period: freed share 0.052, 0.124, 0.168, 0.149, 0.097; mean energy 11.8, 9.5, 8.0, 7.0, 6.3 ·10⁻⁴; the place-keeping estimate 10.8, 11.0, 11.1, 11.1, 11.1 ·10⁻⁴. **Refuted.** The energies are of the right size, but they fall steadily as the packet passes the nucleus: electrons torn loose while the packet falls in come out faster than those torn loose as it leaves, which the picture of pieces keeping their place cannot give (it depends only on where the cloud is). Not understood; the momentum of the cloud, which that picture ignores, is the obvious suspect.

## H43. Bloch oscillations

*Statement:* an electron in a crystal (`V = 2 cos 2πx`, spacing 1) pushed by a constant force F = 0.05 does not speed up: it is Bragg-reflected (as light by the sheets of H35) when its momentum reaches the edge of the zone, and swings back and forth with the period `2π/F` and a swing of `W/F`, W the width of its energy band.
*Test:* `python3 analyzer/hypotheses.py bloch` (band from the periodic cell; a wide packet in the lowest band evolved with Crank–Nicolson for two periods).
*Result:* W = 4.010; swing 80.12 against 80.20; back at the start after 126.0 against 125.7 (sampled every 1.0) and again after two periods (+0.00); a free electron would have gone 1579. **Holds.**

## H44. Disorder stops light

*Statement:* the 40 sheets of H35 at random spacings (uniform 0.5 to 1.5) instead of 1 apart. In one dimension the light should be damped exponentially with the number of sheets at every frequency, also where the ordered stack is clear; with fully random phases between sheets, `⟨ln T⟩` per sheet should be `ln T₁` of one sheet (a rule we had from memory).
*Test:* `python3 analyzer/hypotheses.py disorder` (the grid against the transfer matrix for one stack, then 400 random stacks per size by transfer matrix).
*Result:* the grid and the matrix agree for one stack (0.9436 / 0.9492 at ω = 1; 0.0000 / 0.0000 at ω = 4). `⟨ln T⟩` per sheet for 10, 20, 40, 80 sheets: ω = 1: −0.0021, −0.0014, −0.0015, −0.0012 (ln T₁ = −0.011); ω = 2: −0.030, −0.028, −0.024, −0.025 (−0.044); ω = 4: −0.204, −0.228, −0.230, −0.227 (−0.175); ω = 5: −0.264, −0.261, −0.252, −0.255 (−0.273). The ordered stack of 80 lets through 0.9994, 0.951, 0.850, 0.510. **Holds**: the damping per sheet settles to a constant, so the light dies exponentially at every frequency; at ω = 4, 80 random sheets let through about 10⁻⁸ where 80 ordered ones let through 0.85. The random-phase rule holds only at ω = 5, where the spread of spacings turns the phase by ±2.5 rad; at ω = 1 and 2 the phases are not random enough and the damping is 5 to 9 times weaker at ω = 1 and 1.5 to 1.8 times at ω = 2.

## The ddμ deviation: a fault in the engine's resampling

*Observation:* ddμ came out +2.06 ± 0.76 milli-units above the published energy (H3, one seed, step 0.02, 3000 walkers).
*Test:* `python3 analyzer/hypotheses.py ddmu_study` (three seeds per setting, on M3).
*Result:* energy − published, milli-units, mean of three seeds:

| | step 0.04 | 0.02 | 0.01 | 0.005 |
|---|---|---|---|---|
| ppμ, 3000 walkers | | +0.98(52) | +1.45(89) | |
| ddμ, 3000 walkers | +0.45(33) | +1.27(51) | +2.53(79) | +1.91(84) |
| ttμ, 3000 walkers | | +0.66(64) | +1.57(59) | |
| ddμ, 10 000 walkers | | −0.01(38) | | |

All three ions sat about 1 milli high, and the shift *grew* as the step shrank, the opposite of a time-step error, and went away with more walkers: a population bias that depends on the number of steps. The cause was in `walk.rs`: each walker got an independently rounded number of copies, the total almost never came out right, and then the whole population was redrawn with replacement, a fresh multinomial draw with noise of order 1 per walker at every step, however small the step. The population lost variety at a rate set by the steps.
*Fix:* systematic resampling (one shared random offset; walker i gets `⌊C_i + u⌋ − ⌊C_{i−1} + u⌋` copies, C the running sum of normalised weights): always exactly the right number, each count its weight rounded up or down. The old rule stays available as `walk_resample(0)`. `python3 analyzer/hypotheses.py resampling`:

| | ddμ step 0.04 | 0.02 | 0.01 | positronium, too narrow guess, 3000 / 300 walkers |
|---|---|---|---|---|
| original rule | +0.45(33) | +1.27(51) | +2.53(79) | +4.48(2.98) / +22.76(1.60) |
| systematic | +0.04(12) | +0.03(11) | −0.05(14) | +0.59(69) / +4.20(75) |

The deviation is gone at every step and the errors are four to five times smaller. **Consequences:** the population bias of H2 and of the positronium table in the README was mostly this fault: at 300 walkers it falls from 22.8 to 4.2 milli. A real bias remains (4.2 ± 0.75 at 300 walkers), so H2's `1/N` part survives at a fifth of the size. Results in the README produced before this change used the old rule.

## H45. Redraws per unit time

*Statement:* with the original rule the bias should follow redraws per unit time divided by walkers, `1/(Nτ)`; with the systematic rule it should be flat.
*Test:* `python3 analyzer/hypotheses.py resampling_scaling` (ddμ, 1000 walkers, both rules), with the runs above.
*Result:* original rule, 1000 walkers: +1.42(78) at step 0.02, +2.87(95) at 0.01; systematic: +0.17(13), +0.02(19). With the original rule the bias doubles as the step halves, at 1000 walkers as at 3000; but 1000 and 3000 walkers give about the same bias (+1.42 and +1.27 at 0.02) while 10 000 give none, so the `1/N` part is not clean within these errors. **Holds in τ, not clearly in N.**

## H46. Motions that add up to c

*Statement:* a free Dirac particle's velocity (`σ_x` in one dimension, `ħ = c = m = 1`) squares to 1: measured, it is always ±c. In the energy basis its diagonal part is the drift `v = p/E` and its off-diagonal part the trembling (zitterbewegung) `1/E = 1/γ` (`velocity_triangle`): `v² + (1/γ)² = 1`, the triangle of the light clock and of de Broglie's clock (H16). At rest the trembling takes all of c; moving, the drift takes its share and the trembling, at the frequency `2E`, slows to `c/γ` with position amplitude `ħ/(2γ²mc)`. For a bound electron the same triangle appears in the Dirac ground state: its energy `mc²√(1 − (Zα)²)` is `mc²/γ` at the Bohr speed `Zαc` (`orbit_share`); the orbit takes its share of c, and at `Zα = 1` it takes all of it.
*Test:* `python3 analyzer/hypotheses.py zitter` (a packet of width 40 in a box of 2000, mostly positive energy with a little negative, `θ` = 0.2, evolved exactly in Fourier space; `⟨x⟩(t)` fitted with drift and a cosine at `2E` over six trembling periods); `python3 analyzer/hypotheses.py dirac_budget` (the radial Dirac solver of H4 with `α` replaced by `Zα`).
*Result:*

| p | drift / cos 2θ | v = p/E | trembling speed / sin 2θ | 1/γ | sum of squares | frequency / 2E | amplitude / predicted |
|---|---|---|---|---|---|---|---|
| 0 | 0.0000 | 0 | 0.9996 | 1 | 0.9992 | 0.999 | 0.9996 |
| 0.5 | 0.4471 | 0.4472 | 0.8840 | 0.8944 | 0.981 | 0.999 | 0.988 |
| 1 | 0.7070 | 0.7071 | 0.6945 | 0.7071 | 0.982 | 0.999 | 0.982 |
| 2 | 0.8944 | 0.8944 | 0.4421 | 0.4472 | 0.995 | 0.999 | 0.989 |
| 5 | 0.9806 | 0.9806 | 0.1956 | 0.1961 | 1.000 | 0.999 | 0.997 |

The trembling is 1–2 % short where the drift is moderate and the periods long, because the positive and negative parts drift apart (at 2v) and the components of different momenta dephase over six periods. The Dirac ground state from our own solver: `E/mc²` = 0.994987, 0.953939, 0.866026, 0.714157 at Zα = 0.1, 0.3, 0.5, 0.7 against `√(1 − (Zα)²)` = 0.994987, 0.953939, 0.866025, 0.714143; at 0.9 and 0.95 the nucleus of 10⁻³ bohr matters (0.437007, 0.318142), and shrinking it to 10⁻⁵ gives 0.435910 and 0.312585 against 0.435890 and 0.312250. **Holds.** Whether the trembling is a real motion is a matter of interpretation (it is the interference of the electron and positron parts, and H4 found the Darwin term follows `g − 1`, not the trembling); the triangle itself is exact.

### Connections found along the way

- *Muonic lead.* For a point nucleus the muon's 1s radius would be 3.1 fm, inside the lead nucleus (7.1 fm, from `1.2·A^(1/3)` fm, a rule we had from memory). With the nucleus as a uniform sphere the binding falls from 21.0 to 10.5 MeV and the effective orbit speed `√(1 − (E/mc²)²)` from 0.598c to 0.434c: the size of the nucleus keeps the muon well away from the speed of light, as it keeps the Dirac solution alive beyond `Zα = 1` for electrons.
- *The muon's orbit and the electron's trembling.* The electron's trembling amplitude `ħ/2m_ec` = 0.193 pm and the muonic hydrogen orbit `ħ/(μcα)` = 0.285 pm differ by `2m_e/(μα)` = 1.47; their near equality is the old numerology `m_μ/m_e` = 206.77 ≈ `3/(2α)` = 205.55 (0.6 % apart), for which no theory is known.
- *One length for three things.* The trembling's length `ħ/mc`, the energy `2mc²` of its frequency (the energy to make an electron–positron pair) and the critical field of H39 are tied: `eE_c·ħ/(mc) = mc²` exactly, so the vacuum turns nonlinear when a field does the work of a rest mass across the trembling length.

## H47. Always at c; mass as turning

*Statement:* the Dirac equation in one dimension, written in the basis of right-movers and left-movers (each at speed c), is `H = σ_z k + σ_x m`: the mass is the only thing that joins the two. So (a) a particle of momentum p and positive energy is at any moment a right-mover with probability `(1 + v)/2` and a left-mover with `(1 − v)/2`, `v = p/E` (`right_minus_left`): its speed is the excess of forward over backward; (b) a right-mover at rest is turned into a left-mover and back as `sin²(mt)`: twice the mass, twice the rate, and without mass never. This is H46's triangle said differently, and it is how the Standard Model has it: the Higgs field joins the left- and right-handed parts of the electron, and the strength of that joining is the mass. For particles with parts (proton, neutron) the parts move at nearly c and the mass is their shut-in energy; two massless things going opposite ways already have a mass together (`two_photon_mass`).
*Test:* `python3 analyzer/hypotheses.py chirality` (packets evolved exactly in Fourier space).
*Result:* (a) mass 1, p = 0, 0.5, 1, 2, 5: right minus left 0.0000, 0.4471, 0.7070, 0.8944, 0.9806; drift of the packet the same four digits; `p/E` = 0, 0.4472, 0.7071, 0.8944, 0.9806. (b) fully turned (share 0.9988, 0.9997, 0.9999) first at t = 3.140, 1.570, 0.785 for masses 0.5, 1, 2 against `π/2m` = 3.142, 1.571, 0.785; mass 0: 0.0000. **Holds.** (The small deficits are the packet's spread of momenta.)

## H48. The range of a force

*Statement:* a field with mass m (H38) made by a nearly static source dies away as `exp(−x√(m² − ω²))`: the range is `ħ/mc` of the particle that carries the force. Twice the mass, half the range.
*Test:* `python3 analyzer/hypotheses.py yukawa` (the plasma of H38 with ωp = 0.5, 1, 2, source at ω = 0.2).
*Result:* decay per unit length 0.4582, 0.9797, 1.9898 against 0.4583, 0.9798, 1.9900. **Holds.** With the pion's mass the length is 1.414 fm, the range of the force between nucleons; with the W's, 0.0025 fm, which is why the weak force is weak at nuclear distances; the photon has no mass and its force no range limit.

## Mass ratios against chance

`python3 analyzer/hypotheses.py mass_numerology`. Masses from the Particle Data Group's 2024 table (fetched), the electron and α from CODATA (`scipy.constants`).

*(a) Near-misses.* `m_μ/m_e` = 206.768 against `3/(2α)` = 205.554 (0.59 % apart); `m_π±/m_e` = 273.132 against `2/α` = 274.072 (0.34 %); `m_p/m_e` = 1836.1527 against `6π⁵` = 1836.1181 (0.0019 %).

*(b) How much simple formulas cover.* Of all ratios between 10 and 10⁴, the 11 formulas `(a/b)/α` with a, b ≤ 4 match 1.9 % within 0.6 % and 1.1 % within 0.34 %; the 623 formulas `(a/b)αⁿπᵏ` with a, b ≤ 9 match 66 % within 0.6 % and 0.36 % within 0.002 %. So a hit like the muon's is unremarkable in a wide family and a 1-in-50 event in the narrowest one that contains it; the proton's `6π⁵`, far more exact, is a 1-in-300 event in the wide family, and nobody believes it means anything. The family is chosen after seeing the hit, which makes all these odds too favourable.

*(c) Nambu's half-units.* In units of `m_e/α` = 70.025 MeV: μ 1.51, π± 1.99, π⁰ 1.93, K± 7.05, K⁰ 7.11, η 7.82, p 13.40, n 13.42, Λ 15.93, Σ 16.98/17.03/17.10, Ξ 18.78/18.87, Ω⁻ 23.88, τ 25.38. Mean distance to the nearest half-unit 0.088 against 0.125 by chance; a random list of 16 does as well 2.0 % of the time. Suggestive, not more: the list, the unit and the half-steps were all free choices, and the nucleons (13.40, 13.42) miss.

*(d) Koide's relation.* `(m_e + m_μ + m_τ)/(√m_e + √m_μ + √m_τ)²` = 0.6666645 ± 0.0000051 against 2/3 = 0.6666667: 0.43 errors apart, at 8 parts in a million. It predicts the tau mass as 1776.969 MeV against the measured 1776.93 ± 0.09. Other triples give 0.43, 0.38, 0.34 (the quantity lies between 1/3 and 1). This is the one relation here that is too exact to dismiss easily; it has no accepted explanation.

*(e) The length `ħ/mc` for different particles.*

| | `ħ/mc` (fm) | trembling `2mc²/h` (Hz) | critical field (V/m) |
|---|---|---|---|
| electron | 386.16 | 2.47·10²⁰ | 1.32·10¹⁸ |
| muon | 1.868 | 5.11·10²² | 5.66·10²² |
| pion | 1.414 | 6.75·10²² | 9.87·10²² |
| proton | 0.2103 | 4.54·10²³ | 4.46·10²⁴ |
| W | 0.00246 | 3.89·10²⁵ | 3.27·10²⁸ |

The proton's measured charge radius, 0.84075(64) fm, is 3.9977 ± 0.0030 times its own `ħ/mc`: equal to 4 within 0.8 errors. A particle without parts is smaller than its `ħ/mc` (the electron shows no size); the proton is four times larger, so it has parts. Three massless particles shut in a sphere of the proton's radius (lowest state of a massless Dirac particle in a sphere with the bag boundary condition `j₀(x) = j₁(x)`, x = 2.0428, a condition we had from memory) carry 1438 MeV against the proton's 938: the right size, not the right number (a radius of 1.29 fm would give it). That the proton's radius is 4 of its lengths to a part in a thousand is, as far as we know, another coincidence.

## H49. Where the missing speed is

*Statement:* (a) for light with mass (the plasma of H38) the time-averaged energy sits in three places: electric, magnetic, and the motion of the electrons. Half is electric; the other half is split as `v²/2` magnetic and `1/(2γ²)` in the electrons (`plasma_energy_split`), with `v = k/ω` and `1/γ = ωp/ω`: the triangle `v² + 1/γ² = 1` of H46 is the split between what travels and what vibrates on the spot. (b) In the medium of springs (H30) the pulse speed is the energy flow divided by all the energy, the part in the vibrating electrons included: the light is slow because its energy is parked there part of the time.
*Test:* `python3 analyzer/hypotheses.py parked_energy` (the grid of H30; `E²/2`, `H²/2`, `J²/2ωp²`, `ω₀²P²/2ωp²` and the flow `EH` averaged over 20 periods between x = 14 and 30).
*Result:*

| plasma, ω | electric | magnetic | `v²/2` | electrons | `1/(2γ²)` | flow / energy | `k/ω` |
|---|---|---|---|---|---|---|---|
| 1.1 | 0.5008 | 0.0850 | 0.0868 | 0.4142 | 0.4132 | 0.4066 | 0.4166 |
| 1.3 | 0.5001 | 0.2040 | 0.2041 | 0.2959 | 0.2959 | 0.6388 | 0.6390 |
| 2.0 | 0.5001 | 0.3749 | 0.3750 | 0.1250 | 0.1250 | 0.8660 | 0.8660 |
| 3.0 | 0.5002 | 0.4442 | 0.4444 | 0.0556 | 0.0556 | 0.9428 | 0.9428 |

| springs, ω | in the field | in the electrons | flow / energy | pulse speed `1/n_g` | `c/n` |
|---|---|---|---|---|---|
| 1.0 | 0.808 | 0.192 | 0.7994 | 0.7994 | 0.866 |
| 1.5 | 0.558 | 0.443 | 0.5436 | 0.5436 | 0.798 |
| 1.8 | 0.209 | 0.791 | 0.1918 | 0.1920 | 0.657 |

**Holds.** (At ω = 1.1, close to the mass, a little of the wave is sent back by the far end and the numbers are 2.1–2.4 % off.) Near the spring frequency 79 % of the light's energy is in the electrons and the pulse crawls at 0.19c.

## H50. A particle made of vibration

*Statement:* a chain of pendulums coupled by springs (`φ_tt = φ_xx − sin φ`; waves on the chain move at 1) can carry a twist of one full turn, a kink. Everything in it obeys Newton's mechanics, and nothing in it knows about relativity; yet the kink should behave as a relativistic particle with the chain's wave speed in the place of c: pushed by a constant torque F on every pendulum its momentum grows as `2πFt`, its speed is `p/√(p² + M²)` with rest energy M = 8, never reaching 1 (`kink_below_wave_speed`), and it contracts by `1/γ` (its steepest slope, 2 at rest, becomes 2γ).
*Test:* `python3 analyzer/hypotheses.py kink` (F = 0.01, spacing 0.04, velocity-Verlet; the kink's place from where φ passes half a turn).
*Result:*

| time | 25 | 50 | 100 | 150 | 200 | 300 |
|---|---|---|---|---|---|---|
| speed measured | 0.1926 | 0.3655 | 0.6176 | 0.7623 | 0.8434 | 0.9202 |
| `p/√(p² + M²)` | 0.1927 | 0.3655 | 0.6177 | 0.7624 | 0.8436 | 0.9205 |
| steepest slope / 2 | 1.022 | 1.080 | 1.281 | 1.557 | 1.875 | 2.575 |
| `γ = √(1 + (p/M)²)` | 1.019 | 1.074 | 1.272 | 1.545 | 1.862 | 2.560 |
| Newton's `p/M` | 0.196 | 0.393 | 0.785 | 1.178 | 1.571 | 2.356 |

**Holds.** (A first run had the room on the wrong side and the kink hit the wall at t ≈ 110.) The slope is 0.3–0.7 % above γ throughout, the torque's own tilt of the chain. A thing made only of vibration has a speed limit equal to the speed of its own waves, gets heavier as it is pushed, and contracts: what a particle would look like if it were a knot in a field. This is also the answer to the early question whether light is like sound with a barrier: for anything built from the waves of a medium, that medium's wave speed is the barrier.

## H51. One formula in three places: pairs from a field

*Statement:* a Dirac particle in one dimension is a right-mover and a left-mover joined by the mass (H47): `H = σ_z k + σ_x m`. A constant force makes `k = Ft`, so the two levels `±k` cross at the rate `2F` with the coupling `m`: this is the crossing of H24, whose exponent `2πg²/v` becomes `πm²/F` (`dirac_crossing_exponent`). A particle thrown against the force is normally turned around by its mass, as a ball thrown upward comes down. It is *not* turned, and ends with negative energy, with probability `exp(−πm²/F)`. Read the other way (a negative-energy state lifted to positive energy) this is a pair made by the field, and with `F = eE` the exponent is `πE_c/E`, `E_c = m²c³/(eħ)` the critical field of H39 (`schwinger_exponent`): Schwinger's rate for tearing pairs out of the vacuum. The time the force takes to carry the particle through the crossing is `m/F`; the time the mass takes to turn it is `1/m` (H47); their ratio is the exponent. (b) The same formula in the crystal of H43 (Zener breakdown): a chain with alternating bonds `t₁, t₂` has two bands with the gap `Δ = 2|t₁ − t₂|`; pushed through one Bloch period the electron meets the gap once and jumps it with `exp(−πΔ²/(4√(t₁t₂)F))`.
*Test:* `python3 analyzer/hypotheses.py pair_creation` ((a) the two-level equation from the positive-energy state at `k = −150m` to `k = +150m`; (b) a packet 30 cells wide in a chain of 800 cells, bonds 1 and 0.8, with the potential `−Fx`, evolved for one Bloch period and projected on the lower band of the chain without force).
*Result:* (a) `m²/F` = 2, 1, 0.5, 0.2: 0.0019, 0.0432, 0.2079, 0.5335 against 0.0019, 0.0432, 0.2079, 0.5335; masses 0.5, 1 and 2 with the same `m²/F` give the same number. (b) F = 0.025, 0.05, 0.1, 0.2: share in the upper band 0.0037, 0.0606, 0.2446, 0.4942 against 0.0036, 0.0602, 0.2454, 0.4954. **Holds.** (A first run of (a) started and ended in a right-mover instead of an energy state and was 0.003–0.007 off, the mixing of the two at the ends.) At the critical field itself the share is `e^(−π)` = 4.3 %: the vacuum does not break at a threshold, it leaks, the same way an insulator does.

## H52. The wave's equal sharing

*Statement:* count the electric field and the springs as one kind of energy and the magnetic field and the electrons' motion as the other. In a travelling wave there is as much of the one as of the other (`wave_virial`); the plasma of H49, with no springs and half the energy electric, is the special case. Where no wave travels (the stop band, or below the plasma frequency) the field is in step everywhere and the rule becomes: the electrons' motion = electric + springs + magnetic.
*Test:* `python3 analyzer/hypotheses.py wave_virial` (the four time-averaged energies of H49).
*Result:*

| medium, ω | electric | springs | magnetic | motion | electric + springs | magnetic + motion |
|---|---|---|---|---|---|---|
| springs, 1.0 | 0.3462 | 0.1539 | 0.4615 | 0.0385 | 0.5000 | 0.5000 |
| springs, 1.5 | 0.2169 | 0.2832 | 0.3406 | 0.1593 | 0.5001 | 0.4999 |
| springs, 1.8 | 0.0630 | 0.4370 | 0.1459 | 0.3540 | 0.5001 | 0.4999 |
| springs, 2.5 (n < 1) | 0.2793 | 0.2207 | 0.1551 | 0.3449 | 0.5000 | 0.5000 |
| plasma, 1.3 | 0.5001 | 0 | 0.2040 | 0.2959 | 0.5001 | 0.4999 |
| plasma, 3.0 | 0.5002 | 0 | 0.4442 | 0.0556 | 0.5002 | 0.4998 |

No wave: springs at ω = 2.1: electric 0.0190, springs 0.4537, magnetic 0.0273, together 0.5000, motion 0.5000; plasma at ω = 0.6: 0.1800 + 0.3200 = 0.5000, motion 0.5000. **Holds.** It is the rule of a pendulum (kinetic = potential on average) for light and matter together; the second rule was not expected beforehand and came out of the algebra (`n² < 0` turns the sign of the magnetic part).

## Mass ratios against chance, second round

Sources fetched for this round: the PDG 2024 table of masses and widths (`analyzer/data/pdg_mass_width_2024.txt`), charge radii from the PDG's API, the proton radius in the CODATA sets of 2006 to 2022 from NIST's archive; the other constants from CODATA 2022 (`scipy.constants`).

### Dead or alive

`python3 analyzer/hypotheses.py dead_or_alive`: every near-miss taken as an exact relation and held against today's errors.

| relation | measured | formula | apart | in errors | the measurement is good to |
|---|---|---|---|---|---|
| `m_p/m_e = 6π⁵` | 1836.152673 | 1836.118109 | 1.9·10⁻⁵ | 1 080 000 | 1.7·10⁻¹¹ |
| `m_μ/m_e = 3/(2α)` | 206.768283 | 205.553999 | 5.9·10⁻³ | 264 000 | 2.2·10⁻⁸ |
| `m_π/m_e = 2/α` | 273.13244 | 274.07200 | 3.4·10⁻³ | 2 700 | 1.3·10⁻⁶ |
| `1/α = 4π³ + π² + π` | 137.0359992 | 137.0363038 | 2.2·10⁻⁶ | 14 500 | 1.5·10⁻¹⁰ |
| `m_μ/m_e` from Koide's angle = 2/9 | 206.768283 | 206.770316 | 9.8·10⁻⁶ | 442 | 2.2·10⁻⁸ |
| Koide's Q = 2/3 | 0.6666645 | 0.6666667 | 3.3·10⁻⁶ | **0.4** | 7.6·10⁻⁶ |
| `r_p = 4ħ/m_pc` | 3.99769 | 4 | 5.8·10⁻⁴ | **0.8** | 7.6·10⁻⁴ |

Five are dead as exact relations by hundreds to a million errors. The two that live are the two whose measurement is weakest (the tau mass and the proton radius): a relation survives where it cannot yet be tested, which is what chance would also give.

### Koide's relation as one angle

`python3 analyzer/hypotheses.py koide`. Koide's quantity lies between 1/3 and 1 for any three masses (`koide_range`); the value 2/3 means that the vector of the square roots makes 45° with (1, 1, 1) (`koide_is_45_degrees`). Written as `√m_i = M(1 + √2·cos(θ + 2πi/3))` the relation holds for every angle (`three_cosines`, `koide_from_angle`), so the three lepton masses are one scale and one angle.

- *The angle.* From `m_μ/m_e` alone: θ = 0.2222220471(4). From `m_τ/m_μ` alone: 0.222227(10). That the two agree is Koide's relation. And 2/9 = 0.2222222222: 7.9·10⁻⁷ of itself from the first.
- *θ = 2/9 exactly* would predict `m_μ/m_e` = 206.77032 (measured 206.7682827: 9.8·10⁻⁶ apart, but 442 errors) and `m_τ` = 1776.967 MeV (measured 1776.93 ± 0.09: 0.4 errors). The electron sits near the zero of the cosine, so one part in θ moves the mass ratio by 12.5 parts.
- *Chance.* θ must lie between 0 and π/12. The 7 fractions with denominators up to 9 in that range cover 9·10⁻⁶ of it at this closeness; 92 formulas (fractions and π times fractions, denominators up to 30) cover 1.2·10⁻⁴. So a hit of 1 in 10⁴ to 10⁵, on top of Koide itself, yet certainly not exact. It has no explanation; corrections of order `α/π` = 2·10⁻³ would be expected in any real theory and are a hundred times larger than the miss.
- *Quarks* (PDG 2024 masses, which are quoted at different scales and in a different definition from the leptons'): (u, d, s) 0.567(2), (d, s, b) 0.731(1), (u, c, t) 0.849, (s, c, b) 0.458, (c, b, t) 0.6692(3). The last is 0.4 % from 2/3 and 8 errors away.
- *One common scale.* With the lepton masses carried to one scale by one-loop QED (`m(μ) = m[1 − (α/π)(1 + ¾ ln(μ²/m²))]`, a formula we had from memory), Q/(2/3) − 1 = +1.7·10⁻³ at every scale from the muon mass to 10¹⁹ MeV; the literature (arXiv:hep-ph/0602134, fetched) says "about 0.2 % at the Z mass". So the relation holds to 3·10⁻⁶ for the masses as measured on free particles and fails 500 times worse for the masses that enter the equations at any one energy. That is the strongest argument that it is a coincidence, and the reason it is not accepted as a law: a law would be expected to hold for the latter.

### The proton's radius = 4.00 of its own ħ/mc

`python3 analyzer/hypotheses.py proton_radius`.

| CODATA set | radius (fm) | radius/(ħ/mc) | errors from 4 |
|---|---|---|---|
| 2006 | 0.8768(69) | 4.169 ± 0.033 | +5.2 |
| 2010 | 0.8775(51) | 4.172 ± 0.024 | +7.1 |
| 2014 | 0.8751(61) | 4.161 ± 0.029 | +5.6 |
| 2018 | 0.8414(19) | 4.0008 ± 0.0090 | +0.1 |
| 2022 | 0.84075(64) | 3.9977 ± 0.0030 | −0.8 |

The hit exists only since the radius was revised downward (muonic hydrogen); before 2018 it was 5 to 7 errors away. Other measured radii over their own `ħ/mc`: pion 0.466(3), kaon 1.40(8), Σ⁻ 4.7(6), the proton's magnetic radius 4.05(12), the neutron's 4.11(4): nothing special, the baryons are all near 0.8 fm and the ratio simply grows with the mass. A random ratio is as close to a whole number 0.5 % of the time (1 % for whole or half numbers), and with six radii of two kinds to look at, a few per cent. Massless particles in a sphere give `mass × radius/ħc` = 4.47 from their energies alone and 5.96 with the pressure that holds them in (our own integration; the charge's rms radius is 0.729 of the sphere's): the simplest model does not give 4. **A coincidence, as far as we can tell**; recorded as an open prediction: `r_p` = 0.84124 fm if it were exact.

### Nambu's half-units on every hadron

`python3 analyzer/hypotheses.py nambu_all`. The rule was frozen from the first round (unit `m_e/α` = 70.025 MeV, distance to the nearest half-unit, chance 0.125) and the samples fixed before looking.

| sample | masses | mean distance | a random list does as well |
|---|---|---|---|
| A: hadrons below 2 GeV narrower than 10 MeV | 22 | 0.106 | 11 % |
| B: A with partners within 10 MeV merged | 14 | 0.112 | 26 % |
| C: all hadrons below 2 GeV | 113 | 0.111 | 2.0 % |
| D: C with charge partners counted once (added afterwards) | 110 | 0.108 | 0.8 % |

Expected: the pattern washes out. It does for the narrow, well-measured particles (A, B; 14 % and 25 % of all units between 40 and 120 MeV do as well as 70.03, and 51.9, 68.0 and 98.4 MeV do better). It did **not** wash out in the full list (C, D), so we looked for where it sits: split by the quality of the mass, the 22 masses known to better than 1 MeV give 0.1259 (pure chance), the 15 known to 1–5 MeV 0.117, and the 73 known only to 5 MeV or worse 0.1015 (0.2 %). Moving those 73 within their own errors gives 0.121 ± 0.008, and only 0.7 % of such moves are as low as the quoted values. So the pattern lives below the measurement error: it is in the *quoted* numbers, not in the masses. 40 of the 110 masses are quoted as whole multiples of 10 MeV, and the quoted values modulo 70 MeV pile up at 40 (twelve), 0, 30 and 60 (six or seven each): round numbers such as 1300, 1370, 1440, 1720 that happen to fall near half-units. **An artefact of rounding**; where the masses are well measured there is nothing.

## H53. A clock made of vibration

*Statement:* in the pendulum chain of H50 a twist and a counter-twist bound together pulsate (a breather): a clock with the rest frequency ω and the rest energy `16√(1 − ω²)`. With the chain's wave speed 1 for c: moving at v, its period read at its own centre is γ times longer (`moving_clock_rate`) and its energy γ times larger. (a) Started as the moving solution (a formula we had from memory; the chain has to carry it on). (b) Not circular: a clock at rest is given a plain Galilean shove (every pendulum's speed changed by `−v` times the local slope), sheds some waves and settles; then its energy E, momentum P, speed and period are measured. Predictions: speed = `P/E`; with `M = √(E² − P²)` (`rest_energy_invariant`) and the rest frequency `ω' = √(1 − (M/16)²)` that belongs to that M, the period is `(E/M)·2π/ω'`.
*Test:* `python3 analyzer/hypotheses.py breather_clock` (ω = 0.6, spacing 0.04, velocity-Verlet; the centre from the energy density, the period from the zero crossings of φ at the centre, 21 to 27 ticks).
*Result:* (a)

| speed | period / rest period | γ | energy / rest energy | speed measured |
|---|---|---|---|---|
| 0 | 1.0002 | 1 | 1.0000 | 0.0000 |
| 0.3 | 1.0485 | 1.0483 | 1.0482 | 0.3000 |
| 0.6 | 1.2501 | 1.2500 | 1.2497 | 0.5999 |
| 0.8 | 1.6661 | 1.6667 | 1.6655 | 0.7997 |

(b)

| shove | energy | momentum | speed measured | P/E | period measured | `(E/M)·2π/ω'` | shed |
|---|---|---|---|---|---|---|---|
| 0.2 | 12.902 | 1.095 | 0.0849 | 0.0849 | 10.593 | 10.592 | 0.1 % |
| 0.5 | 13.414 | 2.745 | 0.2046 | 0.2046 | 11.231 | 11.233 | 0.5 % |
| 0.8 | 14.271 | 4.412 | 0.3092 | 0.3091 | 12.451 | 12.475 | 1.9 % |

**Holds.** The shove does two things at once: it sets the clock moving (at much less than the shove's nominal speed) and it makes it heavier (M = 12.86, 13.13, 13.57 against 12.80 at rest), which slows its own rate; the rest clock's period times `E/M` alone (10.51, 10.70, 11.01) would miss. Both effects together give the measured period to 0.02–0.2 %. A clock built from nothing but pendulums and springs, set moving by an ordinary push, runs slow by the factor relativity gives, with the speed of the chain's own waves for c. (It does not show that real clocks are such things; it shows that time dilation needs no more than that the clock and what holds it together are made of the same waves.)

## H28b again: why the sharp check leaks as dt^0.6

*Statement:* a step should leak as `√Δt`; H28b measured exponents 0.56–0.62. Two suspects: the grid rounding the step, or the wave function's steep rise just left of the cut (it is in the barrier, growing as `exp(κ|x|)`, κ = 2.44), which adds a part growing as `Δt` to the `√Δt` of the step.
*Test:* `python3 analyzer/hypotheses.py zeno_leak_fine` (grids 0.02 to 0.0025, local slope between neighbouring Δt from 10⁻⁵ to 10⁻¹).
*Result:* local slope on the finest grid: 0.49, 0.44, 0.53, 0.52, 0.53, 0.55, 0.59, 0.66 at Δt = 1.8·10⁻⁵ … 5.6·10⁻²; all four grids agree from Δt = 2·10⁻² on (0.59, 0.65). On each grid the slope goes to 2 once `√Δt` is below about the spacing (no step is left to see), which pulled the coarser grid's 0.56 up at Δt ≈ 10⁻³. **Both suspects are real**: at small Δt the exponent is ½ within the scatter (0.44–0.53) and the grid was the excess; from Δt = 10⁻² up it is the rise of the wave function at the cut, the slope climbing with `κ√Δt` (0.10 → 0.53, 0.18 → 0.55, 0.33 → 0.59, 0.58 → 0.66) as a leak `∝ √Δt(1 + 0.7κ√Δt)` would.

## H54. Which frequencies forget the mass

*Statement:* a pendulum of a given length swings at the same rate whatever its weight, because gravity pulls in proportion to the mass and the mass cancels. (a) The quantum pendulum (`ħ = g = L = 1`): the level spacing is 1 whatever the mass, but the next term brings the mass back: the spacing above level n is `1 − (n + 1)/(8m)` (first-order perturbation of the `θ⁴` term; `light_bob_slower`). A light bob cannot swing as little as a heavy one (zero-point swing `1/√(2m)`), and a pendulum's period grows with its swing. (b) In an atom the force goes with the charge, not the mass; nothing cancels and every frequency is proportional to the reduced mass. (c) A molecule's vibration goes as `1/√μ` and its rotation as `1/μ`, the spring being the same for all isotopes.
*Test:* `python3 analyzer/hypotheses.py mass_free` (grid of 16 000 points in the angle; radial grid; vibration and rotation constants of H₂, HD, D₂ fetched from the NIST WebBook).
*Result:* (a) m = 10, 20, 50, 200, 1000: first spacing 0.98734, 0.99371, 0.99749, 0.99937, 0.99986 against 0.98750, 0.99375, 0.99750, 0.99938, 0.99987 (second and third alike; the rest is the next order, `∝ 1/m²`); zero-point swing 0.225, 0.159, 0.100, 0.050, 0.022. (b) 1s–2s = 0.18750, 0.37499, 0.74991 for μ = 0.5, 1, 2 against (3/8)μ; muonic hydrogen's frequencies are 185.94 times hydrogen's. (c) vibration HD/H₂ 0.86639, D₂/H₂ 0.70787 against `√(mass ratio)` 0.86614, 0.70738; rotation 0.75025, 0.50028 against 0.75019, 0.50038. **Holds** (the molecules to 0.01–0.07 %: the spring is not exactly the same and not exactly a spring).

## H55. Same energy, same time, whatever the shape

*Statement:* what plays the pendulum's arm in the atom is the energy. In the `1/r` force every orbit of a given energy takes the same time, round or stretched, and closes on itself; that is why hydrogen's levels depend on n alone. In a spring force the time is the same for every shape *and* energy. Slightly off `1/r` (potential `−1/r^1.1`) the time depends on the shape and the orbit does not close; then each l has its own levels, as in sodium, whose yellow line is the gap between 3s and 3p that hydrogen does not have.
*Test:* `python3 analyzer/hypotheses.py same_energy_same_period` (classical orbits at energy −½ with angular momentum 0.99 to 0.2; levels n = 9–11 for l = 0, 1, 2, 5 from the radial grid).
*Result:* `1/r`: time between closest approaches 6.28319, 6.28319, 6.28319, 6.28318 (closest distance 0.86 down to 0.02), one full turn in between each time. Spring: 3.14159 for both shapes at both energies, half a turn. Off `1/r`: 5.446, 5.475, 5.519, 5.553, turning 1.055 to 1.094 turns (the orbit precesses). Levels: `1/r` −6.1728/−5.0000/−4.1322 for every l (to 2·10⁻⁷), spacing 2.0406; off `1/r` the spacing is 1.072, 1.036, 1.005, 0.934 for l = 0, 1, 2, 5. **Holds.**

## H56. Swinging against colliding

*Statement:* an atom sends light of wave number k while collisions knock its velocity about at the rate g (thermal speed s); the receiver sees the phase `kx(t)`. The coherence of the light falls as `exp(−(ks/g)²(gt − 1 + e^(−gt)))` (`dicke_exponent_nonneg`). Few collisions: `exp(−(kst)²/2)`, the Doppler line of width `ks`. Many collisions: `exp(−Dk²t)` with `D = s²/g` (`dicke_diffusion_width`), the same diffusion coefficient as in the collision chain of the Lean part: the line gets *narrower* the more the atom collides, because it gets nowhere (Dicke narrowing). (b) Collisions that jolt the phase of the swing itself by η at the rate ν do the opposite: decay rate `ν(1 − cos η)` (`jolt_rate_nonneg`) and a frequency shift `ν sin η` (pressure broadening and shift).
*Test:* `python3 analyzer/hypotheses.py collision_lines` (40 000 atoms, exact steps of the Ornstein–Uhlenbeck velocity; Poisson jolts).
*Result:* (a) collision rate 0.01, 0.1, 1, 10, 100: time to 1/e 1.418, 1.449, 1.831, 10.08, 99.9 against 1.418, 1.448, 1.841, 10.10, 100.0 (Doppler limit 1.414; diffusion limit `1/Dk²` = 10 and 100); the whole curve within 0.005–0.011. (b) decay 0.0443, 0.460, 2.02, 0.221 against 0.0447, 0.460, 2.00, 0.223; shift 0.296, 0.835, 0, 1.488 against 0.296, 0.841, 0, 1.478. **Holds.** So the swing and the collisions meet in the width of the line: the collision rate, or `Dk²`, is read off a spectrum, and H27's echo decay `exp(−(2/3)Dk²τ³)` is the same diffusion seen through a field gradient.

## H57. What sets the distance to the nucleus

*Statement:* three rotations, three sizes of effect. (a) The wave has to fit round the nucleus: the shell number sets the scale n². (b) The orbital rotation l moves the electron within the shell: mean distance `(3n² − l(l + 1))/2` (`rotation_draws_in`): the more it goes round, the less it swings in and out, and the circular orbit `l = n − 1` is most often found at exactly n², Bohr's orbit. (c) The electron's own spin moves it by a part of order α²: 2p with the spin against the orbit (j = ½) and with it (j = 3/2) differ in energy by `α²/32`. (The spin's large effect is indirect: two electrons of opposite spin share an orbit and the third must go to the next shell.)
*Test:* `python3 analyzer/hypotheses.py what_sets_distance` (radial grid; the Dirac solver of H4 for 2p₁/₂ and 2p₃/₂, the mean distance integrated along with the solution).
*Result:* mean distances 1.5001, 6.0001, 4.9999, 13.5001, 12.4999, 10.5000, 24.0001, 22.9998, 21.0000, 18.0000 against 1.5, 6, 5, 13.5, 12.5, 10.5, 24, 23, 21, 18; the circular orbits peak at 1.00, 4.00, 9.00, 16.00. Spin: mean distance 4.999884 (j = ½) and 4.999973 (j = 3/2), a difference of `1.6875α²` (= 27/16 to four digits, the same at α = 0.05 and 0.1), 1.8·10⁻⁵ of the distance; energy gap `0.03125α²` = `α²/32`. **Holds.**

## H58. Light with mass in real metals

*Statement:* the outer electrons of a metal are a sea of free charges with `ωp² = ne²/(ε₀m)`, n from the density and the atomic weight alone. (a) Light below ωp cannot enter and light above passes (H38), so the alkali metals (one outer electron per atom) should turn transparent in the ultraviolet at the wavelength `2πc/ωp`. (b) In a superconductor the sea moves without friction even for a steady field, and a magnetic field dies away inside over `c/ωp` (`london_depth`): the range of a force carried by a particle of mass `ħωp/c²` (H48). This is the first place a force carrier was found to get a mass from a medium, and the model for the Higgs mechanism. Nothing is fitted; the model ignores the inner electrons and the lattice's hold on the outer ones.
*Test:* `python3 analyzer/hypotheses.py metals` (atomic weights and densities from PubChem; the onset of transparency of thin alkali films from R. W. Wood, 1933, as quoted in Nature 132, 968; penetration depths from the HyperPhysics table attributed to Meservey and Schwartz; all fetched).
*Result:*

| metal | `ħωp` (eV) | edge predicted (nm) | measured (nm) | measured / predicted |
|---|---|---|---|---|
| Li | 7.96 | 155.8 | 205 | 1.32 |
| Na | 5.92 | 209.5 | 210 | 1.00 |
| K | 4.35 | 285.2 | 315 | 1.10 |
| Rb | 3.86 | 321.6 | 360 | 1.12 |
| Cs | 3.47 | 357.0 | 440 | 1.23 |

| superconductor | outer electrons | `c/ωp` predicted (nm) | measured (nm) | measured / predicted |
|---|---|---|---|---|
| Al | 3 | 12.5 | 16 | 1.28 |
| Sn | 4 | 13.8 | 34 | 2.46 |
| Pb | 4 | 14.6 | 37 | 2.53 |
| Cd | 2 | 17.4 | 110 | 6.3 |

**Half holds.** For the alkali metals the bare count gives the edge to 0–32 %, sodium exactly; the trend (heavier metal, longer wavelength) is right and every measured edge is at or beyond the predicted one, as the inner electrons' polarisation would make it. For the superconductors only aluminium is within the expected tens of per cent; in tin, lead and cadmium the field reaches 2.5 to 6 times deeper than if all outer electrons took part as free particles: the square of the ratio (6 to 40) is the factor by which the lattice makes them heavier or fewer. In sodium the light's mass is `ħωp/c²` = 1.2·10⁻⁵ electron masses. The electrons themselves are slow: the fastest in the sea move at 0.0035c (Na) to 0.0068c (Al), a share `(v/c)²` of a few times 10⁻⁵ of their c, and a current of 10¹⁰ A/m² is a drift of 0.35–2.5 m/s. What is special in a superconductor is not speed: the electrons pair with opposite spins and all pairs share one wave.

## H42 again: the sorting of the packet

*Statement:* the freed part's energy fell through the passage (11.8 → 6.3·10⁻⁴), which pieces keeping their place could not give. Suspect: the packet is sorted. A classical ensemble with the packet's spread (radial orbits, n around 30 with spread `σ/√2`, starting angle around the far turning point with spread `1/(2·that)`, the least the uncertainty allows) and the same sudden drop of the charge.
*Test:* `python3 analyzer/hypotheses.py freed_ensemble` (400 000 orbits).
*Result:*

| time / period | 0.25 | 0.375 | 0.4375 | 0.5 | 0.5625 | 0.625 | 0.75 |
|---|---|---|---|---|---|---|---|
| mean r, ensemble (waves) | 1484 (1484) | 1041 (1038) | 830 (828) | 753 (754) | 833 (835) | 1009 (1012) | 1382 (1382) |
| freed share, ensemble (waves) | 0.001 (0.0005) | 0.063 (0.052) | 0.133 (0.125) | 0.163 (0.169) | 0.134 (0.150) | 0.083 (0.097) | 0.016 (0.022) |
| freed energy ·10⁴, ensemble (waves) | | 9.00 (11.8) | 8.52 (9.5) | 8.09 (8.0) | 7.70 (7.0) | 7.40 (6.3) | |
| mean n of the freed | 25.2 | 27.9 | 29.1 | 30.1 | 31.0 | 31.9 | 33.3 |

**Partly explained.** The ensemble follows the packet's place to 0.3 % and its freed share to within 0.02, and its freed energy falls too: orbits of low n have short periods and reach the nucleus first (the mean n of the freed climbs from 28 to 32 through the passage), and everything about an orbit scales with `1/n²`, the energy it comes loose with included (`freed_energy_scales`; energy × n² stays at 0.70–0.75). Our earlier guess that the momentum was the cause was wrong, and so was the expectation behind H42: where the cloud is does not decide the energy, which orbits are there does. But the ensemble's fall (9.0 → 7.4) is 40 % of the waves' (11.8 → 6.3); a narrower or wider starting angle does not close the gap (9.4 → 7.2 at most). The rest is in the waves and is not understood.

## H60. The twins

*Statement:* two identical clocks of H53 (pulsating pairs, rest frequency 0.6) in one pendulum chain with a fixed end. Clock A stays. Clock B leaves at speed v, is thrown back whole by the end of the chain, and returns to where it started. Both are read by counting the swings at their own centres. Prediction: B has made `√(1 − v²)` as many swings as A (`traveller_younger`). The turn at the wall is not free (the clock meets its own mirror image there), so two trips are made, the wall 60 and 150 away, and the difference taken.
*Test:* `python3 analyzer/hypotheses.py twin_clocks` (spacing 0.04, velocity-Verlet; swings counted from the zero crossings, with fractions at the two ends).
*Result:*

| speed | trip | B away for | A's swings | B's swings | B / A |
|---|---|---|---|---|---|
| 0.3 | short | 388.6 | 37.10 | 35.48 | 0.9564 |
| 0.3 | long | 988.7 | 94.39 | 90.14 | 0.9549 |
| 0.6 | short | 197.9 | 18.89 | 15.37 | 0.8137 |
| 0.6 | long | 498.0 | 47.54 | 38.30 | 0.8055 |
| 0.8 | short | 149.5 | 14.28 | 8.95 | 0.6269 |
| 0.8 | long | 374.7 | 35.77 | 21.86 | 0.6111 |

Long minus short: B's extra swings over A's = 0.9540, 0.8001, 0.6007 against `√(1 − v²)` = 0.9539, 0.8000, 0.6000. **Holds.** (The whole trips are 0.1–4.5 % above because the turn at the wall hands B a fraction of a swing; it is the same for both lengths and drops out.) The travelling clock comes back having ticked less, in a chain of pendulums obeying Newton, where there *is* a medium at rest and a time everyone shares: the clocks do not measure that time, because they are made of the medium's waves.

## H61. The line of a bound atom

*Statement:* as in H56 the atom sends light of wave number k and the receiver sees the phase `kx(t)`, but now the atom swings on a spring (frequency Ω, thermal spread σ in position) while collisions knock it at the rate g. For any Gaussian motion the coherence is `exp(−k²⟨(x(t) − x(0))²⟩/2)`: one formula for free flight, diffusion (H56) and a bound atom. Here it is `exp(−k²σ²(1 − ρ(t)))` with the swing's own memory `ρ(t) = e^(−gt/2)(cos ω₁t + (g/2ω₁) sin ω₁t)`. However long one waits, the coherence settles at `exp(−k²σ²)` and never dips below `exp(−2k²σ²)` (`bound_line_floor`): that share of the light comes out unshifted and perfectly sharp. It is the recoil-free share of the Mössbauer effect and the factor by which warmth weakens the X-ray reflections of a crystal (Debye–Waller); it depends only on how far the atom strays compared with the wavelength.
*Test:* `python3 analyzer/hypotheses.py bound_line` (40 000 atoms, Langevin steps, Ω = 1, σ = 1; coherence averaged over t = 60 to 80).
*Result:*

| kσ | knocks g = 0.2 | g = 1.0 | `exp(−k²σ²)` |
|---|---|---|---|
| 0.5 | 0.7780 | 0.7793 | 0.7788 |
| 1.0 | 0.3659 | 0.3689 | 0.3679 |
| 1.5 | 0.1039 | 0.1066 | 0.1054 |
| 2.0 | 0.0176 | 0.0196 | 0.0183 |

The whole curve follows the formula within 0.004–0.015 (the noise of 40 000 atoms). **Holds.** (The first wording of the prediction, "never below `exp(−k²σ²)`", was wrong: half a swing after the start the atom is on the other side and the coherence dips to `exp(−k²σ²(1 − ρ))` with ρ negative, 0.65 against the limit 0.78 for kσ = 0.5; measured 0.648.) Three motions, three lines: a free atom gives the broad Doppler line, a colliding one a narrow line of width `Dk²`, a bound one a sharp line with a pedestal. The more the atom is confined below a wavelength, the more of the light is sharp, which is why trapped ions make the best clocks.

## H59. Where the Dirac ground state ends

*Statement:* for a point nucleus the 1s energy `mc²√(1 − (Zα)²)` reaches 0 at Z = 137 and the solution stops (H46: the orbit takes all of c). A nucleus with a size keeps the state alive; its energy goes on falling and reaches `−mc²` at a critical charge. Beyond it the empty state lies in the sea of negative energies and the field makes pairs by itself: H51 without the push.
*Test:* `python3 analyzer/hypotheses.py critical_charge` (the Dirac solver of H4 and H46 with a uniformly charged nucleus of radius `1.2·A^(1/3)` fm, A = 2.5 Z, both rules from memory; the outer boundary condition in its relativistic form).
*Result:*

| Z | 82 | 100 | 120 | 137 | 150 | 160 | 164 | 166 | 168 | 169 |
|---|---|---|---|---|---|---|---|---|---|---|
| `E/mc²` | 0.8013 | 0.6846 | 0.4918 | 0.2275 | −0.1019 | −0.4843 | −0.6783 | −0.7849 | −0.8981 | −0.9572 |
| point nucleus | 0.8012 | 0.6837 | 0.4829 | 0.0229 | | | | | | |

The energy reaches `−mc²` at **Z = 169.7**; with the nucleus 0.8 and 1.25 times as large, at 167.1 and 172.7. A first run searched for the lowest state in a fixed list of charges and, past the critical one, silently returned the 2s state (+0.43); the search now stops when the energy no longer falls. The size of the nucleus, a few femtometres against the orbit's hundreds, moves the end of the periodic table's ground state from 137 to 170. The number we had from memory, "about 170", is now our own.

## H62. Below the mass, energy gets in only as particles

*Statement:* the pendulum chain's small waves have a mass (`ω² = 1 + k²`, the plasma of H38): shaken at its end at a frequency below 1, a linear chain lets nothing through; the swing dies away as `exp(−x√(1 − ω²))`. For the real chain that dying-away profile is the tail of a clock of H53 sitting at the end, whose largest possible swing is `4·arctan(√(1 − ω²)/ω)` (a formula we had from memory; `gap_threshold_below_turn`). Shaken harder, no such profile exists and the end sheds clocks and twists, which carry the energy in. Prediction: nothing passes up to that amplitude, and there the energy jumps, in lumps.
*Test:* `python3 analyzer/hypotheses.py gap_threshold` (the end driven as `A·sin ωt`, turned on over 60 time units; the energy beyond x = 20 after 260 time units; the threshold by halving, a lump counted when the swing there exceeds 2).
*Result:*

| amplitude / predicted threshold | 0.5 | 0.8 | 0.9 | 0.95 | 1.05 | 1.1 | 1.2 | 1.5 |
|---|---|---|---|---|---|---|---|---|
| ω = 0.9 (threshold 1.804): energy passed | 0.013 | 0.18 | 0.36 | 0.49 | 81 | 103 | 150 | 381 |
| largest swing beyond x = 20 | 0.015 | 0.041 | 0.055 | 0.061 | 5.5 | 7.6 | 11.3 | 16.8 |
| ω = 0.6 (threshold 3.709): energy passed | 0.32 | 5.9 | 12.2 | 16.8 | 30 | 543 | 706 | 1210 |
| largest swing beyond x = 20 | 0.040 | 0.17 | 0.25 | 0.30 | 0.47 | 13.2 | 13.2 | 9.0 |

Threshold found: 0.984–0.987 of the predicted for ω = 0.9, 1.064–1.066 for ω = 0.6. **Holds roughly.** The jump is there, two to three orders of magnitude within a few per cent of the predicted amplitude, and what comes through above it are lumps with swings of whole turns. Two things were not as predicted. The threshold is off by 1.5 % and 6.5 % (the formula assumes a pure, steady shake; ours is turned on in a finite time and distorted by its own overtones). And below the threshold the energy passed is not zero: it grows as amplitude^5.5 and amplitude^6.2, which is the third harmonic of H37 (3ω = 2.7 and 1.8, above the gap, energy ∝ amplitude⁶) walking in as ordinary waves. (A first search for the threshold counted any energy above 1 as a lump and, at ω = 0.6, stopped at the harmonic leak instead.) So a gap keeps out weak shaking of the wrong frequency, lets a little through as new colours, and gives way altogether when the shaking is strong enough to make the medium's own particles: the same three regimes as light on a metal (H58), harmonics (H37) and pairs from a strong field (H51).

## H66. What being in step does

*Statement:* N identical swinging charges at one place in a line of field (light in one dimension on a grid; each charge feels the field where it sits, and the field is made by all of them). One charge alone loses its energy to light at the rate `q²/2`. (a) N charges in step lose it N times faster (`in_step_all`): the light is N² times stronger, which is why atoms in step (a laser, superradiance) are bright. (b) N charges out of step keep most of their energy for ever: only the part of their motion that is in step, `|Σa|²/(N·Σ|a|²)` (`in_step_part_le`), is sent out; the rest pushes on the field with zero sum and stays, a dark state.
*Test:* `python3 analyzer/hypotheses.py in_step_shines` (q² = 0.02, ω₀ = 1, grid spacing 0.05, ends that swallow the light).
*Result:* (a) N = 1, 2, 5, 10: rate 0.01001, 0.02001, 0.05003, 0.10002 against 0.01, 0.02, 0.05, 0.10. (b) random phases, N = 2, 5, 10, 10, 30: energy kept 0.2453, 0.9557, 0.8948, 0.8902, 0.9817 against 0.2441, 0.9561, 0.8942, 0.8931, 0.9803. **Holds.** (A first run used the time step at which the grid carries light exactly; with charges on it that step is unstable and the energies ran away to 10⁷². Half the step cured it.) Being in step is not a detail: it decides whether N swingers shine N times as fast or hardly at all. The dark state is also what the pendulums of H64 fall into on a plate with friction: the plate is their common field, and they settle where their pushes on it cancel.

## H63. A particle made of vibration, jostled by vibration

*Statement:* the twist of H50 in a pendulum chain kept warm (every pendulum with friction g and random kicks of temperature T) is jostled by the chain's own vibrations. If it is a particle with the mass M = 8 that H50 measured from its inertia, it wanders by Einstein's relation, `D = T/(M·g)` (`heavier_diffuses_less`).
*Test:* `python3 analyzer/hypotheses.py kink_diffusion` (400 chains; the twist's place read from the chain's mean angle; D from the slope of the mean square displacement between t = 100 and 400).
*Result:*

| temperature | friction | D measured | T/(8g) | ratio |
|---|---|---|---|---|
| 0.05 | 0.2 | 0.0300 ± 0.0021 | 0.03125 | 0.961 |
| 0.10 | 0.2 | 0.0578 ± 0.0041 | 0.0625 | 0.925 |
| 0.05 | 0.4 | 0.0152 ± 0.0011 | 0.01562 | 0.974 |
| 0.02 | 0.1 | 0.0244 ± 0.0017 | 0.0250 | 0.976 |

**Holds within the errors**: doubling the temperature doubles D, doubling the friction halves it, and the mass in the formula is the one read from the twist's inertia. All four ratios are below 1, each by no more than 1.2 errors; four in the same direction is a hint (about 1 in 16 by chance) of a small real deficit that grows with temperature, as it would if the warm chain's vibrations dress the twist and make it a little heavier. We had not resolved it; a second run did (`python3 analyzer/hypotheses.py kink_diffusion_fine`, 1600 chains, friction 0.2): ratios 1.026 ± 0.036, 1.038 ± 0.037 and 0.978 ± 0.035 at T = 0.05, 0.1 and 0.2. Two above 1 and one below, none more than one error away: the four low values of the first run were chance, and there is no deficit at this accuracy.

## H65. Spins fall into step below a temperature

*Statement:* the simplest material in which spins can agree: spins on a square lattice, each up or down, each preferring to agree with its four neighbours, shaken by a temperature T. Above `T_c = 2/ln(1 + √2) = 2.269` they point every way and the net magnetisation is nothing; below, they agree, with the magnetisation `(1 − sinh(2/T)⁻⁴)^(1/8)` (Onsager's and Yang's exact results, which we had from memory; `onsager_point` shows the expression vanishes at T_c).
*Test:* `python3 analyzer/hypotheses.py spins_in_step` (64 × 64 spins, Metropolis on a chessboard, 3000 sweeps after 1000).
*Result:*

| temperature | 1.0 | 1.5 | 2.0 | 2.2 | 2.27 | 2.35 | 2.5 | 3.0 | 4.0 |
|---|---|---|---|---|---|---|---|---|---|
| magnetisation measured | 0.9993 | 0.9866 | 0.9120 | 0.7891 | 0.598 | 0.225 | 0.093 | 0.043 | 0.026 |
| exact, endless lattice | 0.9993 | 0.9865 | 0.9113 | 0.7848 | 0 | 0 | 0 | 0 | 0 |

**Holds.** Below T_c the measured values follow the exact curve to 0.1–0.5 %; above it the magnetisation falls towards the 1/64 that 4096 spins pointing at random leave, and right at T_c a lattice of this size is still half ordered (the exact curve is for an endless lattice). So spins do come into step in a material, with a threshold, and by the same structure as the swingers of H64 (c): a pull towards agreement against disorder. What differs is the kind of step: here they agree on a direction, at rest; in H66 and H68 swingers agree on a phase, in motion.

## H67. The superconducting qubit is a pendulum

*Statement:* the phase across a Josephson junction is the angle of a pendulum: `H = 4E_C(n − n_g)² − E_J·cos φ`, with n the number of pairs that have crossed (the pendulum's angular momentum) and n_g a stray charge nobody controls. (a) The quantum pendulum of H54: the first step is `√(8E_J E_C) − E_C` and each next step is `E_C` smaller; that unevenness is what lets one address two levels and no more: the qubit. (b) The stray charge shifts level m by an amount that falls as `exp(−√(8E_J/E_C))`, the phase tunnelling once round (a twist of H50 in time); the formula with its prefactor is Koch and others' (arXiv:cond-mat/0703002; the abstract fetched, the formula from memory). A heavy pendulum loses its sensitivity to charge exponentially and its unevenness only as a power (`exp_below_power`): the transmon's trade.
*Test:* `python3 analyzer/hypotheses.py transmon` (the matrix in the basis of n, −60 … 60).
*Result:*

| E_J/E_C | 10 | 20 | 50 | 100 | 400 |
|---|---|---|---|---|---|
| first step (E_C) | 7.768 | 11.546 | 18.942 | 27.245 | 55.550 |
| √(8E_J/E_C) − 1 | 7.944 | 11.649 | 19.000 | 27.284 | 55.569 |
| second step − first (E_C) | −1.612 | −1.308 | −1.149 | −1.096 | −1.043 |

| E_J/E_C | 5 | 10 | 20 | 50 | 100 |
|---|---|---|---|---|---|
| shift of level 0 (E_C) | 7.67·10⁻² | 9.97·10⁻³ | 4.27·10⁻⁴ | 5.62·10⁻⁷ | 2.44·10⁻¹⁰ |
| formula | 9.10·10⁻² | 1.11·10⁻² | 4.61·10⁻⁴ | 5.88·10⁻⁷ | 2.50·10⁻¹⁰ |
| shift of level 1 (E_C) | −1.00 | −0.241 | −1.70·10⁻² | −3.91·10⁻⁵ | −2.49·10⁻⁸ |
| formula | −2.30 | −0.399 | −2.33·10⁻² | −4.71·10⁻⁵ | −2.83·10⁻⁸ |

**Holds as a limit.** The pendulum formulas are approached from one side: the unevenness is −1.15 E_C at the ratio 50 where such qubits are built, not −1, and reaches −1.04 only at 400. The charge shift follows the formula over nine orders of magnitude, within 3–16 % for level 0 and 12–40 % (above the ratio 10) for level 1, closing as the ratio grows. With E_J = 15 GHz and E_C = 0.3 GHz (typical values, from memory) the qubit sits at 5.68 GHz, is uneven by 345 MHz, and a stray charge moves it by 12 kHz: five parts in a million of what the same charge does at E_J/E_C = 1. Nothing here is specific to superconductors except that the angle is the common phase of all the pairs, which is the "in step" of H66 made permanent.

## H68. A frequency fixes a voltage

*Statement:* a junction with friction, fed a steady current i₀ and an alternating one, `φ' = i₀ + i₁·sin Ωt − sin φ` (currents in units of the largest the junction carries without turning). The mean rate of turning is the voltage, `2eV/ħ`. H64's locking says: over whole stretches of i₀ the phase turns exactly n times per beat of the drive, whatever the current; for a fast drive the n-th stretch is `2·|J_n(i₁/Ω)|` wide (Bessel; from memory). Then `V = n·h·f/2e` (`shapiro_spacing`), with nothing of the junction in it.
*Test:* `python3 analyzer/hypotheses.py shapiro` (Runge–Kutta, 200 beats after 60; a current counts as on step n when the mean rate is within 2·10⁻⁴ of n).
*Result:*

| drive | step | width measured | 2·J_n | largest departure of the rate from n |
|---|---|---|---|---|
| Ω = 5, i₁ = 5 | 0, 1, 2 | 1.530, 0.865, 0.225 | 1.530, 0.880, 0.230 | 4·10⁻⁶, 9·10⁻⁶, 2·10⁻⁴ |
| Ω = 5, i₁ = 10 | 0, 1, 2, 3 | 0.450, 1.145, 0.695, 0.255 | 0.448, 1.153, 0.706, 0.258 | 1·10⁻⁴ … 5·10⁻⁶ |
| Ω = 1, i₁ = 1 | 0, 1, 2, 3 | 1.564, 0.652, 0.210, 0.038 | 1.530, 0.880, 0.230, 0.039 | 2·10⁻¹¹ … 1·10⁻⁴ |

(Step 0 was scanned for positive currents only and its width doubled. Step 3 of the first drive, 0.039 wide, was not found: the rate there had not settled to within the tolerance in 200 beats.) **Holds.** The steps are flat to the accuracy of the run, and their widths follow Bessel to 2 % for the fast drive; for the slow drive they are 2–26 % off, as the formula's assumption fails. With `2e/h` = 483 597.8 GHz per volt (CODATA, from scipy) a drive of 1 GHz gives steps 2.0678 microvolts apart. This is the locking of H64 with the roles turned round: one swinger falling into step with a drive instead of with its neighbours. Because the step is exact whatever the junction, it is how the volt is kept.

## H69. Bell: the best documented strange property

*Statement:* two spins made together with total spin 0 are measured far apart, each along one of two directions chosen on the spot (a or a′ on one side, b or b′ on the other), results ±1. With E the mean product of the two results, `S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)`. (a) If each pair carries instructions made at the source, an answer for each direction on each side, then |S| ≤ 2 however the instructions are chosen (`chsh_instructions`: each of the 16 sets gives exactly 2). (b) The state itself gives `E = −cos(angle)` and `S = 2√2` at the best directions (`chsh_quantum`, `quantum_beats_instructions`).
*Test:* `python3 analyzer/hypotheses.py bell` (4 × 4 matrices; no formula for E put in; then 400 000 sampled pairs per setting).
*Result:* (a) all 16: |S| = 2. (b) E from the state equals −cos(angle) to six digits at six angles; S = −2.828427 at 0°, 90°, 45°, 135°, and 2.828427 is the largest over a grid of all directions. (c) Sampled with the state's probabilities: 2.829 ± 0.006. Sampled with the most natural instructions (a random direction shared by the pair, each side answering by the sign of its projection): 2.001 ± 0.006, with E = ∓0.500 where the state gives ∓0.707. Measured with every loophole closed: 2.42 ± 0.20 (Hensen and others 2015, arXiv:1508.05949, fetched), and by now far more precisely in other experiments we have not fetched. **Holds.** What this test does and does not show for the pictures in this repository: every model we have built in which each part carries its own state from place to place (pendulum chains, walkers that each have a position) is of the instruction kind when cut into two far parts, and is bound by 2. Our walkers escape only because one walker is a point in the configuration space of both particles at once (H2): the pair is one thing, not two. So the movement picture survives Bell only in the form "one movement of the whole", never as "each particle with its own movement"; that limit should be kept in view when H47–H50 speak of "the particle's" turning.

## H42, third round: the part left over is a wave effect that fades

*Statement:* in "H42 again" a classical ensemble sorted by n explained 40 % of the fall of the freed energy through the passage (a fall of 1.2 times against the waves' 1.9). If the rest is a wave effect of a small packet, it should shrink as the packet is made more classical. Prediction: the ratio of the waves' fall to the ensemble's goes towards 1 for n = 60.
*Test:* `python3 analyzer/hypotheses.py freed_scaling` (the same passage for three packets; energies in units of 1/n², free states up to the same scaled energy; the n = 60 wave run repeated on half the grid spacing: fall 1.430 against 1.431).
*Result:*

| packet | fall of the freed energy, waves | classical ensemble | waves / ensemble |
|---|---|---|---|
| n = 30, spread 2.5 | 1.873 | 1.216 | 1.54 |
| n = 60, spread 5 (the same shape, twice as classical) | 1.431 | 1.315 | 1.09 |
| n = 60, spread 2.5 | 1.152 | 1.096 | 1.05 |

**Holds**: the excess goes from 54 % to 9 % and 5 %. The fall itself is the sorting; what the waves add on top is an effect of the packet being made of few levels, and it fades as the levels become many. Not closed: the levels of the two do not agree as well as the falls do (at n = 60, spread 5, the waves' freed energy runs from 0.76 to 0.53 in units of 1/n², the ensemble's from 0.84 to 0.64), and the freed share at the passage is 0.205 against 0.177. So there remains a difference of 10–20 % in the amounts, which we have not followed to larger n. *Later, corrected in H175:* followed to n = 90 and 120 it does not fade but swings: the fall ratio (waves over ensemble) is 1.505, 1.097, 0.821, 0.910 at n = 30, 60, 90, 120, and the freed share at the passage 0.99, 1.18, 1.07, 0.93. The 54 % → 9 % here was that swing seen at two n (and the 1.54 came from random draws of the ensemble; by quadrature 1.505). The cause is one level's freed share swinging about the orbit's as (11.8/n)·sin(0.2546 n − π/2), foretold with no free number from the waves going in and coming out at the nucleus.

## Queue: documented strange properties still to test

Asked for on 29 November: properties that are well documented, strange, and bear on the hypotheses here. Tested so far: the qubit as a pendulum (H67), Shapiro steps (H68), Bell (H69), the jump as a swing (H71), spin echo and pulses in step (H72), the pairing gap (H73), the flux quantum from pairs (H74), Grover (H75), GHZ (H76), the two turns of a spin (H77), Aharonov–Bohm (H78), Casimir (H79), the qubit's loss of phase and its spill (H80), two alike at a mirror and bunching (H81), the localisation length (H84), the Hall number as a winding (H85), condensation (H86). The two junctions in a ring are H90, the isotope effect is H96 and the electron's g − 2 is H97. Real superconductors are compared with the model through their critical fields in H108. Still to compare with measurement: the gaps of real superconductors (the table we found was an image). Queued, with what each would test:

| property | what it would test | size of the job |
|---|---|---|
| The measured gaps of real superconductors against 3.528 (H73), directly | how far real metals are from weak attraction The order of five metals by gap ratio (Al, Sn, In, Pb, Hg) agrees with the order by coupling strength in a review (arXiv:cond-mat/0106143, fig. 25); numbers still only in figures | compared through the critical field in H108 (eight metals); a table of gaps measured by tunnelling is still not fetched (the one found was an image); fetched and compared in H174. One metal from the text of the HyperPhysics page: vanadium, T_c = 5.38 K, for which 3.528·k·T_c = 1.64 meV (our arithmetic); the page gives 1.3 meV from the slope of the heat capacity (2.8 k·T_c) and says the value by other methods is close to 1.6 |
| The whole chain in the block with real storing elements | H127: write, read, erase, read again with magnetic grains, all in streams: writing and erasing without fault, reading 37 to 40 of 40. H155: the grains' answers make the block softer, unlike for written and unwritten grains; the senders must have the speed right to 2 %, which limits the share of the volume that is grain unless the timing follows what is stored. H156: one write turns everything within 1.25 pulse widths, so cells lie 2 to 4 widths apart and the block holds 16 000 to 125 000, not a million. H157: the burst of sound from a clump as it turns spares the neighbours for clumps up to 0.4 to 0.8 pulse widths across (short pulses), so the spot is what binds. H158: cells 2 to 6 widths apart are read right when the sound is taken as it comes and not summed twice (the plain listener 162 of 162 on a quiet block; in a stream with the others counted in, every bit), but at 2 widths not with a read every pulse length. H159: the older streams (cells far apart) read again: the listener who knows reads 880 of 880 with the sound as it comes (871 summed twice), the plain one 815 (854). H160: with noise in every listener's record two rounds stand a noise at one listener of 5 to 9 times a cell's answer there (1 % misread), each way of listening standing the noise flat in its own quantity. H161: the block's own heat then asks for a clump of q = 0.3 to 1 in every cell (Terfenol-D, 0.01 to 0.1 T, 98 listeners), near H157's limit for the hardest grain; one grain is thousands of times too faint. Open: a clump of many unlike grains read against the heat; more listeners; the sensor's own noise; how well the listener must know the block and the grain; the grains of one clump acting on each other; many unlike grains to a cell in the dynamics; writing and reading in the same stream | mostly done |
| A lasting stream (hundreds of writes) with 98 or more senders | H115: 160 writes 3 pulse lengths apart, all written (two sets). H131: against some 4100 places a set, a write every 6 pulse lengths leaves the worst place at 0.27 to 0.30 of 0.4; every 3: no stray past the threshold, one target of 320 lost. Every 5 and every 4 clean in four sets each. Not done: thousands of writes, 218 senders | mostly done |
| Whether a sender in a solid can push without pulling | H124: no; the pull has the push's area, and a sender 25 pulse lengths across can spread it to 0.09 of the push. The stream with such pulses (strong push, long weak pull) is not run | answered |
| The muonic ions with unlike nuclei (pdμ, ptμ, dtμ) | H145: the count in powers of (1/M₁ − 1/M₂) breaks for them (the second order gives 1.7, 1.6, 1.3 times the true effect of −1221, −2200, −144 micro-units). H146: the even and the odd curve solved together give 1.35, 1.30, 1.19 times (foretold within 10 %: refuted). H147: with the odd curve's own first-order term and the coupling rightly scaled, 1.18, 1.16, 1.10 times. H149: the other odd states' moving part, with its denominators, closes 1.5 % of what is over. To do: the other odd states' standing part with the nuclei's energy in the denominators (the second and third odd clouds symmetric about the axis as a third and fourth curve; no clouds of other symmetry come in, the state having no angular momentum). H149 also shows the reading of the like remainder cannot be what is wrong, and a first look that a third curve is not likely to close it: what is over goes as 1/M (2.21, 2.13, 2.22 over M + m/2; a pattern seen afterwards, which stands or falls with the reading of the like remainder), pointing to the cross terms of order κ²/M, which is the next test (foretold: +2.2/(M + m/2) of the effect within a quarter); what like nuclei of these masses are really left with **Answered in H151 and H152**: solved at once in the same Gaussians the three energies are met within 3 micro-units and the unlike effect is −1223.3, −2201.2, −144.2; what the chain has over is the terms with the like parts once and the unlike coupling twice (far apart: the factor F²), 2.2/(M + m/2) of the effect, in three pieces | answered |
| What HD⁺ is left with | H141, H144: +0.004 micro-units above the line at the bottom, drifting to +0.015 at v = 16 to 17; about 1 % of the moving part. **Answered in H148**: the two curves solved together bring all twenty levels within 0.0045 of the line | answered |
| What the like muonic ions are left with | H142: +127, +21, +6 micro-units after every part computed (0.29, 0.09, 0.04 % of the whole distance), falling about as (m/M)³; the pieces named and not computed are the slopes of the in-between states and the second order in the nuclei's energy (H136). **Answered in H151** as to where it sits: solved at once in the same Gaussians, the three energies come within 3.9, 2.3 and 1.8 micro-units of the published ones (from above), so the +127, +21, +6 are the series cut short and not the Gaussians. **Which terms: H153.** The chain's lag with its denominators' correction is right within 4; what is lacking is the nuclei's energy in the denominators of the standing part (+84.5, +12.1, +3.8: nearly all of it the other states' own turning with the axis) and of the mixed part (+43.5, +9.3, +3.6: mostly the vibration's energy), less the fourth order in the coupling (−4.1, −1.4, −0.6). The 4.2, 1.5, 0.8 by which the two programs' first-order stage differ are two faults in the chain's first stage (H154: the curve below R = 0.3, and the cloud turned by a finite angle); with a right first stage the chain would be left with +123, +20, +6 | answered |

## H64. Pendulums on a movable plate

*Statement:* N = 10 pendulums, each kept going by its own escapement and each with its own frequency (spread 0.74 %), stand on one plate. Prediction: on a heavy plate each keeps its own time; on a light enough plate they fall into step (order = |mean of exp(i·phase)| → 1, spread of their frequencies → 0).
*Test:* `python3 analyzer/hypotheses.py plate_sync`. (a) Small swings, plate on a weak spring with friction. (b) Real pendulums (sine of the angle), plate free to roll, for several plate masses and several sizes of swing. (c) The idealised case in which every swinger feels the mean of all (Kuramoto), where a threshold `K_c = 2g` and the order `√(1 − K_c/K)` are known (from memory; `kuramoto_order`).
*Result:*

| (a) small swings: plate mass | 10000 | 1000 | 100 | 30 |
|---|---|---|---|---|
| spread of their frequencies at the end | 0.0074 | 0.0071 | 0.0070 | 0.0069 |
| order | 0.33 | 0.26 | 0.16 | 0.03 |

| (b) real pendulums, swing 1.26 rad: plate mass | 100000 | 1000 | 300 | 100 | 30 | 30, no escapement |
|---|---|---|---|---|---|---|
| spread of their frequencies at the end | 0.0067 | 0.0064 | 0.0004 | 0.0000 | 0.0000 | 0.046 |
| order | 0.39 | 0.52 | 0.91 | 0.998 | 1.000 | 0.48 |

| (b) plate mass 30: largest swing (rad) | 0.10 | 0.32 | 0.42 | 0.52 | 0.63 | 1.26 |
|---|---|---|---|---|---|---|
| spread of their frequencies at the end | 0.0065 | 0.0065 | 0.0065 | 0.0066 | 0.0000 | 0.0000 |
| order | 0.037 | 0.037 | 0.035 | 0.031 | 1.000 | 1.000 |

| (c) coupling / threshold | 0.5 | 0.9 | 1.2 | 1.5 | 2.0 | 4.0 |
|---|---|---|---|---|---|---|
| order measured | 0.016 | 0.018 | 0.408 | 0.580 | 0.709 | 0.868 |
| `√(1 − K_c/K)` | 0 | 0 | 0.408 | 0.577 | 0.707 | 0.866 |

**Refuted as stated, holds in part.** The first model did the opposite of the prediction: the lighter the plate, the lower the order, down to 0.03, a tenth of the 0.28 that ten random phases give. The pendulums arrange themselves so that their pushes on the plate cancel, and keep their separate frequencies while doing so. That is what Huygens reported of his two clocks (opposite step), and it is the dark state of H66 with the plate as the common field. Real pendulums on a rolling plate do fall into step, with a threshold in the plate's mass between 1000 and 300 times one pendulum, but only if they swing widely: between a largest swing of 0.52 and 0.63 radians the outcome jumps from cancelling to in step. Without the escapement nothing locks (and the frequencies spread further). The idealised case follows the known curve to 0.003. Why the size of the swing decides was looked for afterwards, by switching on the pendulum's two departures from a small swing one at a time (plate mass 30):

| escapement amplitude | restoring force | push on and from the plate | spread of their frequencies | order |
|---|---|---|---|---|
| 0.3 | sin x | through cos x | 0.0000 | 1.000 |
| 0.3 | x | through cos x | 0.0067 | 0.036 |
| 0.3 | sin x | linear | 0.0065 | 0.029 |
| 0.3 | x | linear | 0.0065 | 0.037 |
| 0.6 | sin x | through cos x | 0.0000 | 1.000 |
| 0.6 | x | through cos x | 0.0067 | 0.084 |
| 0.6 | sin x | linear | 0.0000 | 1.000 |
| 0.6 | x | linear | 0.0065 | 0.037 |

With a restoring force proportional to the angle the pendulums never fall into step, however they push on the plate. With the real force, sin x, they do, at the larger swing even with the simplest push. What sin x brings is a frequency that depends on the size of the swing: a pendulum can then change its frequency by changing its swing, and so can give way to the others; an ideal spring cannot. The real push through cos x lowers the swing needed. That is an attribution by switching terms, not a derivation, and the threshold is not predicted. *Later:* H176 derives the plate-mass threshold beforehand (all ten in step below about 274 and 347 for the two draws, seen at 260–300 and 300–350; good to about 15 %), and finds the swing "threshold" is not one: below a turning angle of about 0.6 the outcome depends on the starting phases (the 0.52–0.63 here came from this draw's starts). H70 (d) gives a rule for the cancelling state (the state that loses least to the common field wins). Three things are needed for swingers to come into step: something movable in common, a supply of energy to each, and a coupling above a threshold; and even then the step they find may be the cancelling one.

## H70. When the push takes time to arrive

*Statement:* in H64 and H66 the swingers shared one plate or one point of the field and felt each other at once. Put a distance d between them on the line of light, and each feels the other a time d/c late. From `x″ + ω₀²x = −(q²/2)·Σ v_i(t − distance)`, with G = q²/2 the rate at which one charge alone loses energy: (a) two charges in step lose energy at `G(1 + cos kd)`, in opposite step at `G(1 − cos kd)` (`pair_rates`); half a wavelength apart the roles of H66 are exchanged and in step is the dark state. (b) A quarter wavelength apart, the two rates are equal but the frequencies differ by `G·sin kd`, so energy given to one passes to the other: at most `exp(−π/2)/2 = 0.104` of it, at `t = π/(2G)`. A whole number of half wavelengths apart, one charge set swinging leaves the pair with the share `1/(2(1 + Gd/2)²)` for ever (`held_share`). (c) Four charges in step, evenly spaced: rate at first `G·|Σ exp(ikx_j)|²/4`. (d) Two charges each with its own drive settle in the state that sends out least: opposite step where cos kd > 0, in step where cos kd < 0.
*Test:* `python3 analyzer/hypotheses.py far_apart` (the grid of H66 with 128 points to a wavelength; G = 0.01, and 0.001 in (c)).
*Result:*

| (a) kd/π | 0 | 0.5 | 1 | 1.5 | 2 |
|---|---|---|---|---|---|
| in step: rate / G | 2.0005 | 0.9975 | 0.0001 | 0.971 | 2.068 |
| 1 + cos kd | 2 | 1 | 0 | 1 | 2 |
| opposite step: rate / G | 0.0001 | 0.987 | 2.033 | 0.980 | 0.0000 |
| 1 − cos kd | 0 | 1 | 2 | 1 | 0 |

(b) A quarter wavelength apart the second charge reaches 0.1062 of the energy at t = 157.9 (predicted 0.1039 at 157.1).

| half wavelengths apart | G·d | share the charges keep | `1/(2(1 + Gd/2)²)` | light standing between them |
|---|---|---|---|---|
| 1 | 0.031 | 0.4790 | 0.4847 | 0.0076 |
| 11 | 0.346 | 0.3592 | 0.3635 | 0.0627 |
| 41 | 1.288 | 0.1828 | 0.1850 | 0.1184 |

| (c) spacing kd/π | 2 | 1 | 0.5 | 0.25 |
|---|---|---|---|---|
| rate at first / G | 4.07 | 0.008 | −0.007 | 1.68 |
| formula | 4 | 0 | 0 | 1.707 |
| energy kept at t = 3000 | 0.000 | 1.009 | 0.545 | 0.023 |

(d) Self-driven pairs at kd/π = 0, ¼, ½, ¾, 1, 1¼, 1½, 1¾, 2: phase difference at the end 180°, 180°, 180°, 0°, 0°, 0°, 0°, 180°, 180°, each held to 1.000; power sent out, against that of two alone, 0.000, 0.293, 1.000, 0.293, 0.000, …, which is `1 − |cos kd|`; common frequency shifted by −0.0031, −0.0046, +0.0040, −0.0030, −0.0046, +0.0039 against `∓(G/2)·sin kd` = ∓0.0035, ∓0.0050.

**Holds.** The rates in (a) are within 3 %, and the misfit grows with the distance as the delay itself should make it (the faster of two states is quickened by a further `G·d`: 2.068 against 2.063). The kept shares in (b) are 1.2 % below the formula throughout. In (d) every pair chose the state that sends out less; where the two states send out equally (kd = π/2, 3π/2) it chose the one with the lower frequency, which we had not predicted. Found, not predicted: the light standing between the two charges holds `G·d/2` times the energy the charges keep (0.0075, 0.062, 0.118 expected from the measured shares), so that the whole of what is held is `1/(2(1 + Gd/2))` (`held_in_all`); and a row that is dark at first need not stay dark (a quarter wavelength apart, 0.545 was left at t = 3000), because the delayed pushes turn it into states that shine. (A first version of (c) used five charges with the strong coupling and spacings that were not what the table said; the rates were 7.4 and 13.0 against 5, the delays across the row being far from small. The table above is the corrected run.)

What this says of a material. Atoms in a solid are about a thousandth of a wavelength of visible light apart (kd ≈ 0.004 for 0.4 nm and 589 nm): for light they sit at one point, in-step motion shines N-fold (H66) and the cancelling states hold their energy. Distance starts to matter when the spacing is comparable to the wavelength, which for the spacing of atoms means X-rays; there the choice between in step and opposite step turns with the distance, which is the selectiveness of reflection from crystals. And two swingers far apart with the right spacing hold light between them: a cavity made of two atoms.

## H71. A quantum jump is a swing of the orbit

*Statement:* hydrogen in a pure level has a charge cloud at rest and sends out nothing, which is why the orbit does not radiate. In a mixture `a·|1s⟩ + b·|2p⟩` the centre of the cloud swings to and fro at the frequency `(E_2p − E_1s)/ħ` with the amplitude `2ab·d` (`swing_needs_both`): for as long as the jump lasts, the atom is one of the swinging charges of H66 and H70. (a) The swing, from the state on a grid. (b) The light that swing sends out by Larmor's formula, `(2/3)α³⟨z̈²⟩` (from memory), takes the upper share down at `A·a²b²` with `A = (4/3)α³ω³d²`; for a slightly excited atom that is the measured decay rate. (c) Where the picture must fail: an atom wholly in the upper level does not swing. (d) The jump's frequency lies between the two orbits' rates of going round, and becomes the rate of going round for large orbits (`jump_between_orbits`).
*Test:* `python3 analyzer/hypotheses.py jump_is_a_swing` (radial grid of spacing 0.01 to 60; the cloud's centre by integrating z·|ψ|² over r and angle; the acceleration from the computed swing).
*Result:* (a) levels −0.49999 and −0.12500; the centre of the equal mixture at 0, ¼ and ½ period: +0.7450, 0.0000, −0.7450 (128√2/243 = 0.7449); pure 1s and pure 2p: 10⁻¹⁶. (b) A = 1.5162·10⁻⁸ atomic units, 6.2648·10⁸ per second with the nucleus's recoil, against 6.2648·10⁸ measured (NIST ASD, both lines of Lyman α, fetched); the swing lasts 3.9 million turns. Photons per time from Larmor, over A, for a² = 0.999, 0.9, 0.5, 0.1: 0.00100, 0.09000, 0.25000, 0.09000, which is a²b². (c) Time for the upper share to halve, in units of 1/A:

| upper share at the start | 0.01 | 0.5 | 0.99 | 0.999999 | 1 |
|---|---|---|---|---|---|
| swing picture | 0.698 | 1.099 | 4.62 | 13.8 | never |
| exponential decay, as measured | 0.693 | 0.693 | 0.693 | 0.693 | 0.693 |

(d) Jump n+1 → n, frequency × n³: 0.375, 0.556, 0.764, 0.868, 0.985, 0.9985 for n = 1, 2, 5, 10, 100, 1000, each between the upper orbit's 0.125, 0.296, 0.579, 0.751, 0.971, 0.997 and the lower orbit's 1.

**Holds for a slightly excited atom, fails for a fully excited one.** The jump is no instant event in this picture: it is a swing of the cloud at the beat between two levels, lasting millions of turns, and its light, computed as for any swinging charge, gives the measured rate to five digits. The failure is exact and well known: with nothing in the lower level there is nothing to swing, and the picture gives no light, whereas real atoms decay exponentially from the first moment. What starts them is the field's own motion (the item "g − 2" in the queue is the same physics); nothing in this repository supplies it yet. For the question of being in step in a material: these swings are what couples atom to atom. Atoms within a wavelength whose swings are in step shine N-fold (H66); light coming in drives all the swings in step with itself, and that driven, in-step swing is the refractive index of H49 and H52 and the mirror of H58.

## H72. Pulses that hit or miss a turning spin

*Statement:* a spin turns about a field at the rate ω and forgets its direction in the time τ. Pulses arrive every T, each adding one unit of spin along the same direction. (a) The spin built up is `1/|1 − exp((−1/τ + iω)T)|`: pulses that arrive after a whole number of turns add up, pulses half a turn late cancel (`pulse_train_bounds`). (b) An ordinary current carries as many spins up as down: pulses of random sign build up `1/√(1 − exp(−2T/τ))` whatever the timing. (c) A memory in the timing: many spins turning at slightly different rates run out of step in a time about 1, and what two pulses at t = 0 and t = 3 wrote seems gone; flipping all the spins at t = 20 brings both back, in the opposite order, at t = 37 and t = 40.
*Test:* `python3 analyzer/hypotheses.py pulses_in_step` (τ = 1, five turns per τ; in (c) 20 000 spins, spread of rates 1, T₂ = 200).
*Result:*

| turns between pulses | 2 | 2.125 | 2.25 | 2.5 | 2.75 | 3 |
|---|---|---|---|---|---|---|
| (a) spin built up | 3.033 | 1.410 | 0.843 | 0.623 | 0.866 | 2.216 |
| formula | 3.033 | 1.410 | 0.843 | 0.623 | 0.866 | 2.216 |
| (b) random signs (rms) | 1.351 | 1.318 | 1.296 | 1.268 | 1.221 | 1.195 |
| formula | 1.348 | 1.322 | 1.298 | 1.258 | 1.224 | 1.196 |

| (c) time | 0.5 | 2.9 | 3.0 | 10 | 19.9 | 30 | 37 | 38.5 | 40 | 45 |
|---|---|---|---|---|---|---|---|---|---|---|
| signal | 0.882 | 0.013 | 0.508 | 0.005 | 0.006 | 0.005 | 0.429 | 0.404 | 0.822 | 0.003 |
| expected | 0.880 | 0.015 | 0.511 | 0 | 0 | 0 | 0.431 | 0.404 | 0.823 | 0 |

**Holds.** (In (c) the expected values were first written down as 0 between the echoes; at t = 38.5 the two echoes overlap and the signal is 0.404, as their widths give. The row above uses the full expression.) A train of pulses of one sign is five times stronger in step than out of step here; a train of mixed signs shows no trace of the timing, only the smooth fall with T. So timing matters where the spins carried in are sorted (a magnet as the source), and averages away in an ordinary wire. The echo shows that spins out of step have not forgotten: the order is hidden in their different rates, and a flip plays it back, last in, first out. How long anything is kept is set by τ, which for conduction electrons in metals is "typically less than 1 nanosecond" (Wikipedia, Spintronics, fetched).

## H73. The gap of a superconductor from one equation

*Statement:* electrons within ω_D of the Fermi level attract each other with the strength λ; a gap Δ opens when `1/λ = ∫₀^ω_D tanh(√(x² + Δ²)/2T)/√(x² + Δ²) dx` has a solution. The gap at T = 0 and the temperature T_c at which it closes both depend steeply on λ, as `exp(−1/λ)` (`sinh_lt_half_exp`), but their ratio should not: `2Δ(0)/T_c → 2π/e^γ = 3.528`, and near T_c the gap closes as `3.06·T_c·√(1 − T/T_c)` (the two numbers as Wikipedia's article on BCS theory gives them, 1.764 and 3.06, fetched).
*Test:* `python3 analyzer/hypotheses.py pairing_gap` (the integral by quadrature, the roots by bisection).
*Result:*

| λ | 1.0 | 0.5 | 0.3 | 0.2 | 0.15 |
|---|---|---|---|---|---|
| Δ(0)/ω_D | 0.851 | 0.276 | 0.0714 | 0.0135 | 0.00255 |
| T_c/ω_D | 0.446 | 0.154 | 0.0405 | 0.00764 | 0.00144 |
| 2Δ(0)/T_c | 3.819 | 3.592 | 3.532 | 3.5279 | 3.5278 |
| Δ(T_c/2)/Δ(0) | 0.961 | 0.959 | 0.957 | 0.957 | 0.957 |
| Δ(0.98 T_c)/(T_c√0.02) | 3.33 | 3.12 | 3.04 | 3.038 | 3.038 |

**Holds.** The gap changes 330-fold over the table and the ratio settles at 3.5278; the last row is 0.7 % below 3.06, as it should be a little way below T_c. Not done: the comparison with measured gaps. From memory, tin and aluminium lie near 3.5 and lead near 4.3 (strong attraction, as the λ = 1 column leans); the table we tried to fetch was an image. *Later:* H174 fetches the measured ratios (tunnelling and other methods) and compares them metal by metal.

## H74. The flux quantum is h/2e because the carriers are pairs

*Statement:* two electrons, one of each spin, on a ring of 16 sites threaded by a flux F (in units of h/e), attracting each other by U on the same site. Without attraction the ground-state energy E(F) repeats only with period 1. With attraction the two move as one object of charge 2e, which sees twice the phase (`pair_flux_period`): E(F) should repeat with period ½ once the pair (size about `1/asinh(U/4)`) is smaller than the ring.
*Test:* `python3 analyzer/hypotheses.py pairs_on_a_ring` (exact diagonalisation, 256 states).
*Result:*

| U | 0 | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|
| pair size (sites) | endless | 8.0 | 4.0 | 2.1 | 1.1 | 0.7 |
| (E(½) − E(0))/(E(¼) − E(0)) | 3.990 | 2.338 | 1.006 | 0.094 | 0.0006 | 0.0000 |

E(F) − E(0), times 1000, at F = 0, ⅛, ¼, ⅜, ½: free 0, 4.8, 19.3, 43.3, 76.9; U = 4: 0, 3.41, 13.60, 3.41, 0.008. **Holds.** The period halves as the pair becomes small against the ring, and it does so gradually: a pair a quarter of the ring across still shows both periods. The flux through a superconducting ring is measured in steps of h/2e (from memory, not fetched); here the 2 comes out of the pairing and nothing else.

## H75. What a quantum computer gains, as a rotation

*Statement:* one marked item among N. Each step (flip the sign of the marked amplitude, then reflect all amplitudes about their mean) turns the state by 2θ towards the marked item, with sin θ = 1/√N (`grover_step`): after k steps the chance of finding it is `sin²((2k+1)θ)`. It should peak near 1 after `(π/4)√N` steps, against N/2 looks on average one at a time; and carrying on past the peak should undo it.
*Test:* `python3 analyzer/hypotheses.py grover` (the amplitudes of all N items).
*Result:*

| N | 16 | 256 | 4096 | 65 536 | 1 048 576 |
|---|---|---|---|---|---|
| steps to the peak | 3 | 12 | 50 | 201 | 804 |
| (π/4)√N | 3.1 | 12.6 | 50.3 | 201.1 | 804.2 |
| chance there | 0.9613 | 0.99995 | 0.99995 | 0.99999 | 1.00000 |
| chance after twice as many | 0.0204 | 0.0059 | 0.0000 | 0.0000 | 0.0000 |
| looks one at a time | 8 | 128 | 2048 | 32 768 | 524 288 |

**Holds**, each chance equal to the formula to six digits. The gain is a square root, not more, and it is a turning: there is a right moment to stop. (Our run stored all N amplitudes, which is what a quantum computer would not have to do.)

## H76. Bell without statistics

*Statement:* three spins in the state `(|000⟩ + |111⟩)/√2`, far apart; on each, X or Y is measured. The state gives XYY = YXY = YYX = −1 and XXX = +1, each with certainty. Instructions (an answer ±1 for X and for Y on each spin) that give the first three must give XXX = (−1)³ = −1, since each Y answer enters twice (`ghz_instructions`).
*Test:* `python3 analyzer/hypotheses.py ghz` (8 × 8 matrices; all 64 sets of instructions; 20 000 sampled runs).
*Result:* means −1.000000, −1.000000, −1.000000, +1.000000, spread 10⁻¹⁶. Of the 64 sets of instructions, 8 give the first three, all 8 with XXX = −1; none gives all four. Sampled: the product is −1 (XYY) and +1 (XXX) in every run, while one spin's own result averages 0.02 and −0.01. **Holds.** Where H69 needed statistics, this fails instructions in a single run. The same caution as in H69 applies to every picture here in which each part carries its own state.

## H77. A spin turned once round is not back

*Statement:* a beam is split in two; in one arm the spin is turned by the angle θ about an axis; the arms are joined. The direction of the spin is back after one turn, but the state has changed sign, so the brightness at the exit is `(1 + cos(θ/2))/2` for a spin along the axis: dark after one turn, back after two (`two_turns`). A spin 1 is back after one.
*Test:* `python3 analyzer/hypotheses.py two_turns` (2 × 2 and 3 × 3 matrices, any spin, any axis).
*Result:* any spin ½ about any axis: direction changed by 0.30, 0.43, 10⁻¹⁶, 0.43, 10⁻¹⁶ at ¼, ½, 1, 1½, 2 turns, brightness 0.848, 0.488, 0.000000, 0.488, 1.000000; spin along the axis: 0.853553, 0.5, 0, 0.5, 1 as the formula; spin 1: 0.355, 0.027, 1.000000, 0.027, 1.000000. **Holds.** Measured with neutrons in 1975 by two groups (from memory, not fetched). For H47: the two-component thing that turns between right and left there is of this kind, and nothing that only has a direction in space behaves so.

## H78. A field the electron never touches

*Statement:* a ring of 40 sites with a wire at each of two opposite sites; a flux F (units of h/e) threads the hole. On the ring there is no field: the flux enters only as the phases of the hops, and those can be put anywhere. The share that gets through should depend on F though no force acts anywhere on the path; depend only on the total phase round the ring; repeat with period 1; and vanish at F = ½ for equal arms.
*Test:* `python3 analyzer/hypotheses.py aharonov_bohm` (Green's function with endless wires; the phases spread evenly, then all on one hop).
*Result:* energy 0.3: through 0.9425, 0.5239, 0.0371, 0.0036, 0.0000 at F = 0, ⅛, ¼, ⅜, ½, then 0.0371 at ¾, 0.9425 at 1, 0.0371 at 1¼; energy −1.1: 0.547, 0.619, 0.864, 0.845, 0.000, 0.864, 0.547, 0.864. The two ways of placing the phases agree to 10⁻¹⁵ throughout. **Holds.** In a picture of forces on a moving thing this has no place: nothing pushes the electron anywhere on its way. In a picture of phase that has to close on itself round the ring it is immediate, and it is the same closing that gives de Broglie's wavelength in H16 and the flux quantum in H74.

## H79. Fewer modes fit between two walls

*Statement:* a chain of masses and springs 2000 long with fixed ends, and one more mass held fixed at the distance d from one end. Every mode has the zero-point energy ω/2. The total should depend on d as `−π/(24d) − π/(24(L − d))` besides a part that does not change when the wall moves (`casimir_closer_lower`), so the wall is pulled towards the nearer end with the force `π/24·(1/d² − 1/(L − d)²)`.
*Test:* `python3 analyzer/hypotheses.py casimir` (all the modes' frequencies from the chain's matrix; the force from the energies at d ± 1).
*Result:*

| d | 5 | 10 | 20 | 50 | 100 | 300 |
|---|---|---|---|---|---|---|
| force from the energies / formula | 1.047 | 1.011 | 1.003 | 1.0004 | 1.0001 | 1.0000 |

One stretch of length 400: energy 254.147582, of which `2d/π − ½` is 254.147909 and the rest −3.272·10⁻⁴ (−π/(24d) = −3.272·10⁻⁴). **Holds**; the misfit at small d is the chain's graininess. The energy itself is enormous and depends on the grain (the `2d/π`); the part that depends on the distance is small and does not. For real plates the same counting gives `π²ħc/(240d⁴)` per area (from memory): 0.0013 pascal at 1 micrometre, 13 pascal at 100 nanometres. So the zero-point motion of the modes is more than bookkeeping: it pushes walls.

## H80. What limits the qubit

*Statement:* (a) A stray charge that takes any value from run to run shifts the qubit of H67 by `(ε/2)·cos(2πn_g)`, so a superposition's phase, averaged over runs, fades as `|J₀(εt/2)|` (Bessel): not exponentially, and with a time that grows exponentially with √(E_J/E_C) as ε falls. (b) The price of a heavy pendulum is that its levels are nearly even: the unevenness a sets how fast the qubit can be flipped without spilling into the third level. A flip in the time T needs the drive W = π/T; the spill should be of the order `(W/a)²/2`, falling as 1/T² (`spill_falls`).
*Test:* `python3 analyzer/hypotheses.py qubit_limits` ((a) the levels of H67 for 600 values of the charge; (b) three levels driven on resonance with the first step, E_J/E_C = 50, E_C = 0.3 GHz, a typical value from memory).
*Result:*

| E_J/E_C | 5 | 10 | 20 | 35 | 50 | 80 |
|---|---|---|---|---|---|---|
| swing ε of the frequency (E_C) | 1.07 | 0.251 | 0.0174 | 6.4·10⁻⁴ | 4.0·10⁻⁵ | 3.7·10⁻⁷ |
| contrast at εt/2 = 2.405 (Bessel: 0.0001) | 0.106 | 0.023 | 0.0013 | 0.0001 | 0.0001 | 0.0001 |
| time to 1/e | 1.7 ns | 7.4 ns | 107 ns | 2.9 μs | 47 μs | 5.0 ms |

| flip time (ns) | 1 | 2 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|---|
| reached level 1 | 0.284 | 0.689 | 0.931 | 0.984 | 0.996 | 0.9994 |
| spilled into level 2 | 0.60 | 0.23 | 0.050 | 0.0104 | 0.0027 | 0.00041 |
| (W/a)²/2 | 1.05 | 0.26 | 0.042 | 0.0105 | 0.0026 | 0.00042 |

**Holds**, the Bessel form from the ratio 20 upwards (below it the shift is no longer a pure cosine of the charge). The two tables are the two sides of one trade: a heavier pendulum keeps its phase a million times longer, and has to be handled 345 MHz gently, a flip of 10 ns already spilling 1 %. The qubit is usable because the first gain is exponential and the second loss a power (H67). Real devices are limited by other losses well before 5 ms (from memory); those are not modelled here.

## H81. Being in step for particles

*Statement:* (a) Two particles arrive at a half-silvered mirror, one from each side, in wave packets displaced by a delay; v is the squared overlap of the packets. Two identical bosons leave apart with the chance `(1 − v)/2`: with full overlap, never (Hong, Ou and Mandel's dip). Two fermions: `(1 + v)/2`, never together. Particles that can be told apart: ½ (`leave_apart`). (b) Light from N swingers with random phases: the chance of two photons at once, against independent arrivals, is `⟨I²⟩/⟨I⟩² = 2 − 1/N` (`bunching`); in step it is 1.
*Test:* `python3 analyzer/hypotheses.py two_alike` (the two-particle amplitude on a grid of 241 times, symmetrised or antisymmetrised, the mirror applied to each particle; 200 000 draws of phases).
*Result:* (a) delay 0, 0.5, 1, 2, 4, 8 (v = 1, 0.939, 0.779, 0.368, 0.018, 0): bosons apart 0.0000, 0.0303, 0.1106, 0.3161, 0.4908, 0.5000; fermions 1.0000, 0.9697, 0.8894, 0.6839, 0.5092, 0.5000; told apart 0.5000 throughout; all as the formulas to four digits. (b) N = 1, 2, 5, 20, 100: 1.000, 1.498, 1.800, 1.956, 1.991 against 1, 1.5, 1.8, 1.95, 1.99. **Holds.** No force acts between the two particles at the mirror; what decides is only whether they can be told apart, and that is a matter of how much their packets overlap. As in H69, this is a property of the pair as one thing. For light, being out of step shows as clumping: photons from many swingers with random phases arrive in pairs twice as often as chance, and from swingers in step (H66) no more often than chance.

## H82. What a plate can remember

*Statement:* asked on 29 November: could wires round a metal plate write something into it with timed pulses and read it back later? (a) A magnetic plate: the spins of H65 below T_c, all pointing down. A pulse of field h upwards for 20 sweeps, nothing for 1000 sweeps, then a look. A weak pulse should leave the plate as it was and a strong one turn it for good; above T_c whatever the pulse did should be gone. (b) A plate that is not magnetic keeps only its currents: after a field is switched off, the field in a slab of thickness L dies as `exp(−t/τ)`, `τ = μ₀σL²/π²` (`eddy_time_scales`); with copper's 5.96·10⁷ S/m (Wikipedia's table, fetched) that is milliseconds for centimetres. The electrons' spins in such a plate forget in under a nanosecond (H72).
*Test:* `python3 analyzer/hypotheses.py plate_memory`.
*Result:*

| temperature | pulse h | before | right after the pulse | 1000 sweeps later | after an opposite pulse and 1000 more |
|---|---|---|---|---|---|
| 1.5 | 0.25 | −0.984 | −0.972 | −0.982 | −0.988 |
| 1.5 | 0.5 | −0.985 | −0.195 | −0.987 | −0.988 |
| 1.5 | 1 | −0.985 | +0.999 | +0.991 | −0.989 |
| 1.5 | 2 | −0.992 | +1.000 | +0.987 | −0.984 |
| 3.0 | 0.25 … 2 | −0.05 … +0.04 | +0.60 … +0.95 | −0.08 … +0.03 | −0.02 … +0.02 |

Slowest mode of the field in a slab: decay rate × μ₀σL² = 9.8696 (π² = 9.8696); copper 1, 10, 100 mm thick: 0.0076, 0.76, 76 ms. **Holds.** Below T_c there is a threshold between h = 0.5 and h = 1: the pulse of 0.5 turned 40 % of the spins and the plate healed back to −0.987, while two such pulses at once (h = 1) write the bit, which is how the core memories of the 1950s addressed one ring among many with two wires. Above T_c the plate answers every pulse and keeps none. So the answer to the question is: a magnetic plate, yes, and it was built; a copper plate, only as an echo of currents lasting milliseconds; by its electrons' spins, no.

## H83. The atom that does not swing still decays

*Statement:* H71's swing picture gives no light from a fully excited atom. Treat atom and field as one thing instead: the states "atom up, no light" and "atom down, one quantum in mode k", for 4001 modes evenly spaced by δω, each coupled with the strength g. Then the upper share should fall as `exp(−Gt)` with `G = 2πg²/δω`, from almost the first moment and whatever the share at the start, also from 1 (`half_time_any_start`); the atom's swing (the product of the amplitudes of down and up) should be `|ab|·exp(−Gt/2)`, which is nothing at all for a fully excited atom, all the way down; the light should come out in a line G wide; and at the very start, for times short against the inverse width of the band of modes, the fall should be quadratic (H28).
*Test:* `python3 analyzer/hypotheses.py atom_and_field` (the 4002 × 4002 matrix diagonalised; G = 0.1, band 8 wide).
*Result:*

| time | 0.5 | 2 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|
| upper share, start 1 | 0.9717 | 0.8324 | 0.6144 | 0.3710 | 0.1353 | 0.0180 |
| exp(−Gt) | 0.9512 | 0.8187 | 0.6065 | 0.3679 | 0.1353 | 0.0183 |
| swing, start half and half | 0.4929 | 0.4562 | 0.3919 | 0.3046 | 0.1839 | 0.0671 |
| exp(−Gt/2)/2 | 0.4877 | 0.4524 | 0.3894 | 0.3033 | 0.1839 | 0.0677 |

Half-time 7.04 for every start (ln 2/G = 6.93; the swing picture gave 6.98, 10.99 and never). The very start: 1 − share = 1.273·10⁻⁵, 1.146·10⁻⁴, 1.267·10⁻³ at t = 0.01, 0.03, 0.1, against `g²Nt²` = 1.274·10⁻⁵, 1.146·10⁻⁴, 1.274·10⁻³. At t = 100 the light holds 0.99996 in a line 0.102 wide. **Holds**, to 2 % early and 0.1–2 % later; the early excess is the quadratic start, which delays everything by about a tenth of a time unit with a band this narrow. This closes the break in H71 without leaving the repository's means, but at a price that H69 already named: the atom has no swing of its own while it decays from the top. The state is "atom up and no light" plus "atom down and light", one movement of atom and field together, and the light's line is as wide as the decay is fast. For a slightly excited atom the two pictures agree (the swing column), which is why H71 gave the right rate.

## H84. How far a wave gets in a disordered chain

*Statement:* H44 found that disorder damps light exponentially at every frequency; here the length is predicted. A chain with hops 1 and site energies drawn evenly from −W/2 to W/2: every state dies away as `exp(−n/ξ)` with `ξ = 24(4 − E²)/W²` for weak disorder (`localisation_longest_mid_band`), except at the middle of the band, where that rule is known to be 9 % short (105/W² instead of 96/W²). Both from memory.
*Test:* `python3 analyzer/hypotheses.py localisation_length` (400 chains of 20 000 sites, the growth of the solution of the chain's equation).
*Result:*

| W | E = 0 | E = 0.5 | E = 1 | E = 1.8 |
|---|---|---|---|---|
| 0.5 | 419.8 ± 3.2 (1.093) | 354.1 ± 2.2 (0.983) | 285.8 ± 1.7 (0.992) | 72.3 ± 0.2 (0.990) |
| 1 | 103.8 ± 0.4 (1.081) | 89.1 ± 0.3 (0.990) | 70.8 ± 0.2 (0.984) | 19.7 (1.080) |
| 2 | 25.6 (1.066) | 22.8 (1.013) | 17.2 (0.955) | 7.1 (1.559) |

(ξ measured, and in brackets its ratio to the rule.) **Holds for weak disorder away from the band's edge**: 0.98–0.99 of the rule there, and 1.09 at the middle of the band for the weakest disorder, where 105/96 = 1.094 was expected. Near the edge the rule fails as soon as the disorder is not small against the distance to the edge (1.56 at W = 2). The remaining 1–2 % below the rule at E = 0.5 and 1 is one to six of our errors (1.3 to 5.6; the two at W = 0.5 not significant alone) and is not explained by them; the rule is the first term of a series in W².

## H85. An exactness from winding

*Statement:* electrons hopping on a square lattice with the flux p/q of a quantum through each square; the band splits into q bands. The Hall conductance of a filled band, in units of e²/h, is the number of times the band's state winds as the wave vector runs over all its values. It should be a whole number to the accuracy of the arithmetic; the sums over r filled bands should be the t that solves `r = q·s + p·t` with |t| ≤ q/2 (from memory; `hall_step` shows that leaves one t); and they should not move when the lattice is spoiled by an uneven potential, as long as the bands stay apart.
*Test:* `python3 analyzer/hypotheses.py hall_plateau` (the winding from the eigenvectors on a 24 × 24 grid of wave vectors, with no formula for the answer; then the same with a random potential of size 0.2 on the q sites).
*Result:*

| flux | winding of each band | sums over 1, 2, … filled bands | t from the equation |
|---|---|---|---|
| 1/3 | −1, +2, −1 | −1, +1 | +1, −1 |
| 1/5 | −1, −1, +4, −1, −1 | −1, −2, +2, +1 | +1, +2, −2, −1 |
| 2/5 | +2, −3, +2, −3, +2 | +2, −1, +1, −2 | −2, +1, −1, +2 |
| 1/7 | −1, −1, −1, +6, −1, −1, −1 | −1, −2, −3, +3, +2, +1 | +1, +2, +3, −3, −2, −1 |

Each winding is whole to six digits, and identical with the uneven potential (smallest gaps 1.27 → 1.25, 0.52 → 0.44, 0.157 → 0.150, 0.30 → 0.21). **Holds**, with our sign opposite to the equation's throughout (a convention of which way the field points). This is the second kind of exactness met here. H68's volt is exact because a phase locks to a drive; this is exact because a state has to come back to itself and can only wind a whole number of times. Neither depends on the details of the sample, which is why the measured plateaus agree with h/e² = 25 812.807 Ω to parts in a thousand million (from memory).

## H86. Being in step for particles with mass

*Statement:* N bosons that do not push on each other, in a bowl (levels n = 0, 1, 2, … with (n + 1)(n + 2)/2 states each, in units of the bowl's quantum), at the temperature T. Below `T_c = (N/ζ(3))^(1/3)` a share `1 − (T/T_c)³` of all the particles should sit in the one lowest state (`condensate_share`; from memory), although T_c is many quanta: they are there because they are alike, not because they are cold enough to fall there.
*Test:* `python3 analyzer/hypotheses.py condensation` (the chemical potential solved so that the levels hold N).
*Result:*

| T/T_c | 0.2 | 0.5 | 0.8 | 0.95 | 1.0 | 1.2 |
|---|---|---|---|---|---|---|
| N = 10³ (T_c = 9.4 quanta) | 0.9822 | 0.8142 | 0.3376 | 0.0169 | 0.0059 | 0.0012 |
| N = 10⁵ (43.7) | 0.9899 | 0.8626 | 0.4568 | 0.0989 | 0.0003 | 0.0000 |
| N = 10⁷ (202.6) | 0.9916 | 0.8724 | 0.4814 | 0.1334 | 0.0000 | 0.0000 |
| 1 − (T/T_c)³ | 0.9920 | 0.8750 | 0.4880 | 0.1426 | 0 | 0 |

**Holds as a limit**, approached from below as N grows. The shortfall for finite N is the second term of the levels' count, which holds `(3/2)ζ(2)T²` more particles above the lowest state: `2.18·(T/T_c)²·N^(−1/3)`. With it, N = 10⁵ gives 0.9901, 0.8632, 0.4579, 0.1002 against the measured 0.9899, 0.8626, 0.4568, 0.0989, and N = 10⁷ agrees to 0.0001. (The first run used the coefficient 0.73 from memory, which did not fit; that number is the shift of T_c. The 2.18 is derived from the count.) If the particles could be told apart, the lowest state would hold 9·10⁻⁵ of them at T_c/2 for N = 10⁵, where it holds 0.86. So the crowding into one state is the same fact as H81's two bosons leaving the mirror together, repeated N times: it follows from their being alike, with no pull between them.

## H87. A memory made of a signal on its way

*Statement:* asked on 29 November, after H82: not a magnetic plate, but electric signals, radio or light in glass, read before they have passed and written in again, over and over. Bits are sent as pulses of a wave into a line, read at the far end and written in again at the near end; what is stored is whatever is in transit. The line here has a mass term and a loss (`u_tt = u_xx − m²u − g·u_t`, m = 0.3, g = 0.004, carrier ω = 2), so pulses spread and weaken as in glass, and the reading adds noise. (a) One pass does what the line's `k(ω) = √(ω² − m² + igω)` says. (b) The line holds (transit time)/(time per bit) bits (`transit_bits_scale`); fed back as it is, only amplified, the pattern is lost within a few passes, because spreading and noise add up pass after pass; decided bit by bit against a threshold and written afresh, it is kept. (c) With more noise the freshly written pattern is lost in the end, at the rate `½·erfc(d/(2√2·s))` per bit and pass (d the distance between a one and a zero at the detector, s the noise there; `pattern_survives`).
*Test:* `python3 analyzer/hypotheses.py delay_line_memory` (one pulse on the grid against the formula; then 64 bits round and round with the line's response).
*Result:* (a) arrival 210.33 / 210.03, height 0.504 / 0.490, width 2.37 / 2.42 (grid / formula; sent: height 1, width 0.85). (b) A pattern of 64 bits is sent round (the line itself, transit 202 at 6 per bit, holds 34); loss per pass: amplitude × 0.667.

| pass | 1 | 2 | 3 | 5 | 10 | 20 | 50 | 200 |
|---|---|---|---|---|---|---|---|---|
| fed back as it is, amplified: wrong bits of 64 | 0 | 0 | 0 | 14 | 8 | 26 | 30 | 29 |
| decided and written afresh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

(c) Noise 0.15, 0.2, 0.3: wrong decisions per bit and pass: none in 192 000, none in 192 000, 6.04·10⁻⁴; formula 4.9·10⁻¹¹, 6.1·10⁻⁷, 6.09·10⁻⁴; so the pattern lasts 3·10⁸, 26 000 and 26 passes.

**Holds**; the grid and the formula differ by 3 % in height and 2 % in width for one pass. The idea works, and it is the oldest working memory of electronic computers: the delay lines of the 1940s sent sound through mercury and rewrote it at the end (from memory). Two things decide what it is worth. The deciding step is everything: fed back unchanged the pattern is unreadable by the fifth pass (about half the bits wrong is no better than guessing), while a decision against a threshold removes each pass's spreading and noise before they can add, and the life of the pattern then grows faster than exponentially as the noise falls. And the capacity is only what is in transit, length × index/c × bit rate (index of glass 1.5 and the speed of sound in glass 5.5 km/s from memory):

| line | transit | bits |
|---|---|---|
| light through a glass plate of 10 cm, 10 Gbit/s | 0.5 ns | 5 |
| the same at 100 Gbit/s | 0.5 ns | 50 |
| the same folded by mirrors to 1000 passes, 100 Gbit/s | 0.5 μs | 50 000 |
| 1 km of fibre, 10 Gbit/s | 5 μs | 50 000 |
| sound through the 10 cm plate, 10 Mbit/s | 18 μs | 182 |
| fibre needed for 10⁹ bits at 100 Gbit/s | 10 ms | 2000 km |

So light is too fast to store much in a plate: a memory chip holds its 10⁹ bits in a square centimetre, and light would need 2000 km of fibre for the same. Slower waves hold more per length, which is why the old lines used sound. The other costs are that the bits come past one at a time (to read one, wait up to a transit time) and that everything is lost the moment the rewriting stops.

## H88. How many signals cross a plate

*Statement:* asked after H87: with N cables round the plate, sending from different angles, are there N × N places for data? In a medium where waves add, beams that cross pass through each other and nothing is kept where they cross. What N senders and N receivers have between them is a table of N × N paths, but the number of signals that can be told apart is the number of that table's singular values that are not negligible: at most N (`channels_below_paths`). Predictions (formulas from memory): (a) two facing edges of width W a distance D apart carry about `2(√(D² + W²) − D)/λ` (`facing_edges_ceiling`); (b) a round plate of radius R takes `2kR + 1` from outside, two per wavelength of its rim; (c) N cables on one half of the rim sending to N on the other half carry N while N is small and stop near two per wavelength of the plate's width.
*Test:* `python3 analyzer/hypotheses.py plate_channels` (the field of a point source in a plate, `H₀(kr)`, between every sender and every receiver; singular values counted above ½, 1/10 and 1/1000 of the largest).
*Result:*

| (a) W/λ, D/W | 20, 0.5 | 20, 1 | 20, 3 | 40, 1 | 40, 3 |
|---|---|---|---|---|---|
| above ½ / 1/10 / 1/1000 | 25 / 28 / 32 | 17 / 19 / 24 | 7 / 9 / 12 | 34 / 36 / 41 | 14 / 16 / 20 |
| formula | 24.7 | 16.6 | 6.5 | 33.1 | 13.0 |

(b) kR = 10, 20, 40: 19 / 24 / 35, 37 / 45 / 57, 76 / 85 / 101 against 21, 41, 81.

| (c) N senders (kR = 60, ceiling expected 38) | 5 | 10 | 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|---|---|
| paths N² | 25 | 100 | 400 | 1600 | 6400 | 25 600 | 102 400 |
| signals above 1/10 / 1/1000 | 5 / 5 | 10 / 10 | 19 / 20 | 39 / 40 | 40 / 45 | 40 / 46 | 40 / 47 |

**Holds.** The count follows N up to about 40 and stops there, while the paths go on to 102 400. The edge of the count is not sharp (a few more signals appear if one accepts ones a thousand times weaker), which is why the formulas are met to about 10 %. (A first version of (c) put senders and receivers alternately round the whole rim; neighbours then reached each other directly rather than through the plate, and the count kept rising. The table is the corrected arrangement.) For the memory of H87 this means: more cables at more angles do help, in proportion to their number, up to two per wavelength; a glass plate 10 cm across takes 9·10⁵ beams of light of 1 micrometre at once, each holding 5 bits in transit at 10 Gbit/s or 50 at 100 Gbit/s, 5·10⁶ to 5·10⁷ bits in all. A table of N × N cells needs something at each crossing that keeps a state, which waves that merely add do not provide: the core memories had a magnetic ring there (H82), and holograms in a crystal that light changes are the optical version.

## H89. Pulses that pass through each other and remember it

*Statement:* in H88 crossing waves merely add. In the pendulum chain the twists of H50 are far from adding (each is a whole turn of every pendulum it passes), yet a twist and a counter-twist sent at each other with the speeds ±v should come out with shapes and speeds unchanged, each only moved ahead by `2√(1 − v²)·ln(1/v)` compared with where it would have been (`pass_through_shift_pos`), and with nothing left behind as ripples. The shift is derived from the solution `4·arctan(sinh(γvt)/(v·cosh(γx)))`, which we had from memory: far from the meeting its twists sit at `|x| = v|t| + ln(1/v)/γ`, before and after.
*Test:* `python3 analyzer/hypotheses.py pass_through` (the start is two single twists 50 apart, not that solution; grid spacing 0.04).
*Result:*

| v | 0.2 | 0.4 | 0.6 | 0.8 |
|---|---|---|---|---|
| moved ahead | 3.150 | 1.675 | 0.812 | 0.259 |
| `2√(1 − v²)·ln(1/v)` | 3.154 | 1.680 | 0.817 | 0.268 |
| speed after | 0.2000 | 0.4000 | 0.5999 | 0.7999 |
| energy in ripples / total | 1·10⁻⁸ | 2·10⁻⁸ | 4·10⁻⁸ | 1·10⁻⁷ |

**Holds**, the shift to 0.005 (0.009 at v = 0.8, where the twist is only 15 grid points wide). Two lumps of vibration, each carrying energy 8γ, go through each other and keep everything but their timing. For the questions of H87 and H88 this is the third case beside waves that add and cells that keep a state: pulses that hold their own shape, so that spreading need not be undone at every pass, and that carry away a trace of each crossing in when they arrive, not at the place where they crossed. This is special to this chain: for most other restoring forces such a meeting leaves ripples behind (from memory; not tested here).

## H90. Two junctions in a ring: a ruler for flux

*Statement:* two junctions of H68 side by side in a superconducting ring threaded by the flux F (in units of h/2e). The phase must close round the ring, so the two phases differ by 2πF (plus a term for the ring's self-induction b and the current circulating in it). For small b the largest current the pair carries without a voltage should be `2|cos(πF)|`, repeating with each quantum (`two_junctions_period`) and vanishing at half a quantum; above it the mean voltage should be `½√(I² − 4cos²(πF))`; a ring with more self-induction should be modulated less.
*Test:* `python3 analyzer/hypotheses.py two_junctions` (the two phases with friction, Runge–Kutta; the largest current by halving).
*Result:*

| F | 0 | 0.125 | 0.25 | 0.375 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|---|---|
| largest current, b = 0.05 | 2.001 | 1.849 | 1.418 | 0.779 | 0.081 | 1.418 | 2.001 |
| 2\|cos πF\| | 2 | 1.848 | 1.414 | 0.765 | 0 | 1.414 | 2 |
| largest current, b = 1 | 2.001 | 1.879 | 1.635 | 1.350 | 1.048 | 1.635 | 2.001 |
| voltage at I = 2.5, b = 0.05 | 0.743 | 0.845 | 1.032 | 1.186 | 1.246 | 1.032 | 0.743 |
| ½√(I² − 4cos²πF) | 0.750 | 0.842 | 1.031 | 1.190 | 1.250 | 1.031 | 0.750 |

**Holds.** (The voltage was first predicted without the ½: the two junctions' resistances side by side make one half. The measured values were half the first prediction throughout, which is how the slip was found.) The small self-induction leaves 0.08 at half a quantum; with b = 1 the current only falls to half. One quantum, h/2e = 2.0678·10⁻¹⁵ weber (CODATA, from scipy), through a ring of one square millimetre is a field of 2 nanotesla, and the current tells fractions of a quantum: the phase that must close on itself (H74, H78) used as a ruler.

## H91. Charging where two pulses meet

*Statement:* asked after H88: pulses do pass through each other, but can the place where they cross not be charged, as the old memory chips were? Where two equal pulses overlap the field is doubled and its square is four times one pulse's. Give the medium something that responds only above a threshold between the two (`coincidence_threshold`; it stores charge at the rate `max(0, u² − threshold)`) and keeps what it stored. (a) On one line, a train of pulses from the left and a single pulse from the right should leave charge exactly where each pair met, `x = (L + t_right − t_left)/2`, and nowhere else: the pattern in time written out in space, by timing alone. (b) If the stored charge makes the line a little stiffer there, a weak pulse sent in later (below the threshold, so it writes nothing) should be echoed from each charged spot at the time 2x: the pattern read by timing. (c) On 4 + 4 crossing lines, a pulse on line i and one on line j timed to meet at their crossing should charge that one crossing among 16; mistimed by a few pulse widths, nothing: N + N lines, N × N cells (`cells_exceed_lines`).
*Test:* `python3 analyzer/hypotheses.py coincidence_memory` (the wave equation on a line of length 100 with ends that swallow; pulses of width 0.5; threshold at 1.5² of one pulse's height squared).
*Result:* (a) bits 1, 0, 1, 1, 0, 0, 1, 0 sent as a train; charge at the predicted meeting places 75, 70, …, 40: 0.376, 0, 0.377, 0.377, 0, 0, 0.377, 0; half-way between them 0.0000; with the train alone, 0.0000 in all. (b) Echoes at the expected times: 0.0369, 0.0001, 0.0369, 0.0369, 0.0000, 0.0000, 0.0365, 0.0000: 8 of 8 bits read; charge written by the reading pulse 0.0000. (c)

| | column 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| row 0 | 0.834 | 0 | 0 | 0.834 |
| row 1 | 0 | 0 | 0.834 | 0 |
| row 2 | 0 | 0.834 | 0 | 0 |
| row 3 | 0.834 | 0 | 0 | 0.834 |

exactly the six crossings aimed at. Mistimed by 0.5, 1, 2, 4 (pulse width 0.5): charge in all 2.20, 0, 0, 0 against 5.00 well timed. **Holds.** (A first version of (b) let the charge add a restoring force instead of stiffness; each echo then dragged a tail and one empty slot was read as full, 7 of 8. With stiffness the echoes are clean.) So the answer is yes, and H88 is not contradicted: a plate in which waves only add gives N signals; put at each crossing something with a threshold that keeps a state, and N + N lines reach N × N cells. That is the principle of the core memories (H82: two half pulses together turn the ring, one alone does not) and of the capacitor memories that followed. What the model assumes and a plain plate does not supply: a response with a threshold, and a place where charge stays. In copper a local charge is gone almost at once (ε₀/σ = 1.5·10⁻¹⁹ s by the simple formula, with σ fetched; the real time is set by the electrons' collisions and is still far below a picosecond); in an insulator such as glass it can stay from seconds to years, depending on the glass (from memory).

## H92. Cables round a plate, timed to meet at a point

*Statement:* H88 counted the signals N cables can carry through a plate at once: N. H91 showed that a threshold stores charge where pulses meet. Put the two together in a round plate (radius 9.55 wavelengths) whose material has such a threshold everywhere: N senders on the rim, each timed (here: given the phase and size) so that all their waves arrive in step at one chosen point. Predictions: the waves add up there to a spot about 0.36 wavelengths across (the square of the Bessel function J₀), with the strongest ring round it at 0.16 of its height, so a threshold at half the height charges that spot and nothing else; the spot can be put anywhere, so the cells that can be written one at a time number about the plate's area over (λ/2)², which for N = 2kR cables is `N²/(4π)` (`focus_cells_count`); with fewer cables than two per wavelength of rim, false spots appear and cells are lost.
*Test:* `python3 analyzer/hypotheses.py focus_by_timing` (the field of N point sources on the rim, on a grid of a tenth of a wavelength over the plate; 737 cells half a wavelength apart within 0.8 R, each aimed at in turn; a cell counts as written alone when everything above half the height lies within 0.45 wavelengths of it).
*Result:*

| cables N | 6 | 8 | 12 | 16 | 20 | 30 | 60 | 120 | 240 |
|---|---|---|---|---|---|---|---|---|---|
| spot width at half height (λ) | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 |
| strongest elsewhere / spot (aimed at the centre) | 1.74 | 1.53 | 0.80 | 0.66 | 0.41 | 0.25 | 0.162 | 0.162 | 0.162 |
| cells written alone, of 737 | 0 | 0 | 0 | 28 | 293 | 733 | 737 | 737 | 737 |

**Holds, except the last part, which is refuted.** The spot is 0.36 wavelengths across for any number of cables, and from 60 cables on the rings are those of J₀², 0.162. But the cells are not lost below two cables per wavelength of rim (120 here): 60 cables write every cell tried and 30 write 733 of 737. What is lost with fewer cables is only the neatness of the surroundings, and a threshold at half the height does not care until the false spots themselves reach half. Found afterwards: waves out of step add up to the share 1/N of the spot on average (`out_of_step_share`), and the largest of the 27 000 points of the grid is about ln(27 000)/N of it; that reaches one half at N ≈ 20, which is where the writing fails (293 cells at 20, 28 at 16, none at 12).

So there are three different counts, and the question "is it N × N?" has a different answer for each. At once, through a plate where waves only add: N (H88). With lines that cross and a threshold element in each crossing: N × N (H91). With a threshold everywhere in the plate and cables timed to meet at a point: the plate's area in squares of half a wavelength (1146 here), whatever the number of cables above a few dozen, but one cell at a time. For light of 1 micrometre in a glass plate 10 cm across that last count is 7·10¹⁰ spots. What this model leaves out: a real plate has a thickness and edges that reflect, and the threshold material must exist. Reading is H93.

## H93. Reading the plate

*Statement:* some of the 737 cells of H92 have been written; each written cell scatters a little of what reaches it. (a) To read one cell, the cables send so that their waves meet in step at it, and what comes back is collected with the same timing: 1 from a written cell, and from every other written cell a little, by the size of the rings of H92 squared. Prediction: the strays have phases of their own and add up as the square root of their number, so few written cells are read right and many are not; more cables do not cure it from 60 on. (b) Written after (a) had failed: send from each cable in turn and listen on all. That is the table of N × N paths of H88, each entry the sum over the written cells of (path from cable j to the cell) × (path from the cell to cable l). Solve those equations for the cells. Prediction: it works when the table holds at least as many numbers as there are cells.
*Test:* `python3 analyzer/hypotheses.py read_by_focus` (each wave scattered once only; one frequency; in (b) half the cells written and 1 % noise on the table, the equations solved by least squares).
*Result:*

| (a) cables | 1 % written | 5 % | 20 % | 50 % |
|---|---|---|---|---|
| 20 | 28 wrong (largest stray 1.11) | 361 (1.75) | 584 (6.3) | 358 (15) |
| 30 | 1.6 (0.68) | 304 (1.69) | 577 (5.4) | 365 (12) |
| 60 | 0 (0.45) | 265 (1.02) | 589 (3.3) | 372 (6.4) |
| 240 | 0 (0.44) | 244 (0.90) | 582 (2.8) | 350 (6.4) |

| (b) cables | 20 | 24 | 26 | 27 | 28 | 30 | 40 | 60 | 120 |
|---|---|---|---|---|---|---|---|---|---|
| real equations N(N + 1) | 420 | 600 | 702 | 756 | 812 | 930 | 1640 | 3660 | 14 520 |
| wrong readings of 737 | 96 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| largest error in a cell's value | 1.23 | 0.64 | 0.58 | 0.46 | 0.24 | 0.14 | 0.055 | 0.027 | 0.017 |

**(a) is refuted as predicted; (b) holds.** Reading cell by cell works only while about 1 % of the cells are written. The strays do not have phases of their own: the field of the aimed cables at another cell is real (the Bessel function J₀ of the distance), its square is positive, and the strays from all written cells add in the same sense, in proportion to their number and to the plate's radius, since J₀² falls only as one over the distance. More cables do not help, as predicted. Reading from the whole table does work, and it is where N × N comes in: N cables give N(N + 1)/2 different paths, each with a size and a phase, so N(N + 1) real numbers (`table_exceeds_square`). Our first count, which took each path as one number, put the least number of cables for 737 cells at 38; the right count puts it at 27 (`cables_for_cells`), and the readings go wrong below that and right from there (26 cables read right too, by a margin too small to rely on: 0.58).

So the chain of questions of 29 November ends like this. Written one cell at a time by timing (H92), read all at once from the table of paths (H93), a plate with a threshold everywhere can be used by a few dozen cables for N² cells of half a wavelength, and N × N is the right count after all, for reading. What is still only assumed: weak scattering (each wave scattered once), a material with a threshold that keeps its state, one frequency, and a plate without thickness or reflecting edges.

## H94. Reading by the peak itself

*Statement:* asked after H93: the waves meet and pile up at one point, like rings in water running together; can the reading check for that property? In H93 (a) a written cell answered in proportion to the field reaching it, and the answers of all the other written cells, each small, added up with one sign and drowned the reading. Let the written cells answer to the peak instead. Three kinds of answer, the cables aiming at one cell at a time: in proportion (H93 (a) again); as the square of the field, sent back at twice the frequency and collected with the timing for that frequency; and only where the field's square exceeds one half (a threshold, as in the writing of H92). Predictions, written before the run: in proportion fails beyond 1 % written; the square works with half the cells written, the strays now having both signs and falling faster with distance, about 0.06 of the signal in the root mean square; the threshold reads every cell right at any share written from 60 cables on, and fails where the writing failed (20 cables).
*Test:* `python3 analyzer/hypotheses.py read_by_peak` (737 cells, five random patterns for each share written; a cell is read as written when the collected signal exceeds one half).
*Result:* wrong readings of 737, with the largest stray signal at an empty cell in brackets:

| cables | answer | 1 % written | 5 % | 20 % | 50 % |
|---|---|---|---|---|---|
| 20 | in proportion | 24 (1.18) | 401 (2.25) | 575 (5.9) | 369 (13.7) |
| 20 | square | 0 (0.28) | 0 (0.41) | 18 (0.85) | 134 (1.41) |
| 20 | threshold | 0 (0.00) | 0.4 (0.51) | 0.4 (0.54) | 0.8 (0.54) |
| 30 | square | 0 (0.13) | 0 (0.41) | 2.6 (0.79) | 65 (1.59) |
| 30 | threshold | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| 60 | in proportion | 0 (0.45) | 281 (1.03) | 588 (3.2) | 362 (6.5) |
| 60 | square | 0 (0.07) | 0 (0.16) | 0 (0.28) | 8.6 (0.61) |
| 60 | threshold | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| 120 | square | 0 (0.05) | 0 (0.10) | 0 (0.27) | 0 (0.47) |
| 120 | threshold | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) |

**Holds for the threshold; holds in part for the square, and our estimate for it was wrong.** With a threshold the reading is as clean as the writing: only the cell where the waves pile up answers at all, so the stray signal is exactly zero and every cell is read right at any share written, from 30 cables on (with 20 a stray patch reaches the threshold now and then, as in H92). So the answer to the question is yes: the property that wrote the cell, the peak, is also what reads it. The square is in between: it reads right up to a fifth of the cells written with 60 cables and up to a half with 120, but the strays are 0.32 of the signal with half the cells written, not the 0.06 we predicted, and their mean is +0.30: they have one sign after all. Found afterwards: the field's square swings as 1 + sin(2kd) with the distance d and the collection at twice the frequency as cos(2kd − π/4), and the product of those two swings has the mean ½ sin(π/4) (`stray_has_a_mean`), which we had taken to be zero. (That the square needs 120 cables where the threshold needs 30: the collection at twice the frequency is a wave of half the length, for which 60 cables are what 30 are for the first.) The same assumptions as in H93 apply, and one more: a material whose written cells answer in one of these ways. Two-photon reading of written spots in glass and plastic works by the square (from memory; not fetched).

## H95. Two or three cables, and timed pulses

*Statement:* asked after H92: with two or three cables and the right shift of phase, can the meeting place be timed to reach the whole plate? And then: not sent together, but each cable's pulse sent at its own time, spreading in the material, so that the overlap falls on one exact point. Predictions, written before the run: (a) with one frequency, two cables are in step along bands that cover half the plate, and three along a lattice of spots; shifting the phases moves the pattern over every point, but always many places at once: no cell is written alone; (b) with one short pulse from each cable (many frequencies), two pulses meet along a curve, but three meet in one point only (two differences of arrival time fix a point in a plane), so with a threshold between two pulses and three (`threshold_between`), three cables write most cells alone; the spot is as wide as the pulse; near a cable its own pulse alone is above the threshold, so a zone by the rim is lost.
*Test:* `python3 analyzer/hypotheses.py few_cables` (the plate of H92, radius 9.55; in (b) the pulse keeps its shape and falls as 1/√distance, each cable's size set so that all arrive equal; (c), (d), (e) were added after the question whether this can give a billion cells: (c) the real wave in the plane, in which a pulse from a point leaves a wake, from the plane's own answer to a point source, which we checked against the wave equation: nothing left over to three digits; (d) shorter pulses on the same plate; (e) errors in timing and size).
*Result:*

| (a) one frequency: cables | 2 | 3 | 4 | 6 |
|---|---|---|---|---|
| share of the plate above half the peak | 0.515 | 0.295 | 0.171 | 0.058 |
| separate patches above half | 29 | 396 | 365 | 209 |
| cells written alone (of 106 tried) | 0 | 0 | 0 | 0 |

| (b) one pulse from each: cables | 2 | 3 | 4 | 6 |
|---|---|---|---|---|
| cells written alone of 737, pulse width 0.1 | 0 | 117 | 737 | 737 |
| pulse width 0.2 | 0 | 117 | 737 | 737 |
| pulse width 0.4 | 0 | 117 | 719 | 737 |
| width of the written spot (pulse width 0.2) | – | 0.35 | 0.32 | 0.26 |
| (c) the real wave, a one-sided pulse (wake 0.198 of the peak 20 widths behind) | | 148 | 737 | 737 |
| (c) the real wave, a pulse with as much below as above (wake 0.011) | | 148 | 737 | 737 |

(d) Four cables, pulse widths 0.1, 0.05, 0.025: 39 of 40 targets written alone each time, the spot 0.159, 0.081, 0.040 across; cells of two pulse widths that fit on the plate: 4584, 18 335, 73 339. (e) Four cables, share of the writes that reach the threshold at the target, for errors in timing of 0.1, 0.2, 0.3, 0.5, 1.0 pulse widths: 1.000, 1.000, 0.988, 0.670, 0.116 (with 10 % error in size as well: 0.992, 0.981, 0.928, 0.628, 0.123).

**(a) holds. (b) holds in its geometry, but three cables are not enough, and four are.** With one frequency two cables make 29 stripes covering half the plate and three make 396 spots: the whole plate is reached, never one place. With pulses, three cables write only the 117 cells near the middle alone. Found afterwards: if the pulses did not weaken with distance, three cables write all 737 alone, so the geometry is as predicted (three timed pulses meet in one point only); what spoils it is the weakening, since a cable far from its target must send so strongly that near itself its pulse alone, or with one other, passes the threshold (for 620 of the 737 targets). A fourth cable raises the threshold from 2.5 pulses to 3.5 and that is enough: 737 of 737, in the real wave with its wake as well. The rim zone, between 0.8 and 0.97 of the radius, is written too for every target and every number of cables, as predicted: it is lost.

On a billion cells: in this model nothing but the pulse's width sets the count. The spot shrinks with the pulse (0.159, 0.081, 0.040) and the share written alone stays (39 of 40), so the count goes as (plate/pulse width)²; a billion needs a plate some 60 000 pulse widths across (cells of two widths), for example 10 cm and pulses that are 1.5 micrometres long, which for light in glass is 8 femtoseconds (from memory: such pulses exist), timed to a quarter of that. What the model leaves out and a real plate would decide: whether a pulse keeps its shape over 60 000 of its own lengths (H87: it does not, unless the plate carries all frequencies at one speed), reflections from the edge, and the material with a threshold. In a block the same count is reached with far coarser cells (H98).

## H96. The isotope effect, and where it goes missing

*Statement:* in H73 the electrons attract each other (by way of the lattice) within w_D of the Fermi level, and T_c is w_D times a function of the attraction alone. The lattice's frequency goes as 1/√M (masses on springs), so `T_c ∝ M^(−a)` with a = ½ exactly. Now add what H73 left out: the electrons also repel each other, with the strength μ, over the whole band, out to W ≫ w_D, and W does not know the ions' mass. The gap then has one value within w_D and another, of the other sign, outside, and T_c is where the two linear equations for them first have a solution. Predictions, derived here from those two equations and not taken from a book: the repulsion counts only as `μ* = μ/(1 + μ ln(W/w_D))`, less than μ (`repulsion_counts_less`) because it is spread over a band the attraction does not reach; `T_c = 1.13 w_D exp(−1/(λ − μ*))`; a metal can be a superconductor although μ > λ; and since μ* itself depends on w_D, `a = ½(1 − (μ*/(λ − μ*))²)`: never above ½ (`isotope_at_most_half`), zero when μ* is half of λ, negative beyond (`isotope_negative`).
*Test:* `python3 analyzer/hypotheses.py isotope_effect` (T_c from the two equations with the full integrals; a from T_c at w_D raised and lowered by 2 %).
*Result:*

| λ | μ | W/w_D | μ* | T_c/w_D | 1.13 exp(−1/(λ − μ*)) | a from T_c(M) | formula |
|---|---|---|---|---|---|---|---|
| 0.3 | 0 | 100 | 0 | 4.0450·10⁻² | 4.0450·10⁻² | +0.5000 | +0.5000 |
| 0.3 | 0.1 | 100 | 0.0685 | 1.5094·10⁻² | 1.5094·10⁻² | +0.4563 | +0.4563 |
| 0.3 | 0.2 | 100 | 0.1041 | 6.8790·10⁻³ | 6.8790·10⁻³ | +0.3588 | +0.3588 |
| 0.3 | 0.3 | 100 | 0.1260 | 3.6230·10⁻³ | 3.6230·10⁻³ | +0.2381 | +0.2380 |
| 0.3 | 0.5 | 100 | 0.1514 | 1.3554·10⁻³ | 1.3554·10⁻³ | −0.0189 | −0.0190 |
| 0.3 | 1.0 | 100 | 0.1784 | 3.0399·10⁻⁴ | 3.0399·10⁻⁴ | −0.5763 | −0.5764 |
| 0.3 | 0.3 | 10 | 0.1774 | 3.2451·10⁻⁴ | 3.2451·10⁻⁴ | −0.5477 | −0.5478 |
| 0.3 | 0.3 | 1000 | 0.0976 | 8.0975·10⁻³ | 8.0975·10⁻³ | +0.3836 | +0.3836 |
| 0.2 | 0.3 | 100 | 0.1260 | 1.5425·10⁻⁶ | 1.5425·10⁻⁶ | −0.9475 | −0.9476 |

**Holds**, to four digits. The model is a superconductor with the repulsion three times the attraction (λ = 0.3, μ = 1.0), which is the odd part: the gap changes sign outside w_D, so the repulsion there works for the pairing. Measured: six mercury samples of mean mass 198 to 203.4 have T_c from 4.177 to 4.126 K (Maxwell 1950 and Reynolds et al. 1950, read by eye off the figure on the HyperPhysics page, to about 0.002 K), which gives a = 0.44 ± 0.03: close to ½ and, if anything, a little below, which in the model means μ*/(λ − μ*) ≈ 0.3. That some metals (ruthenium, zirconium) show almost no isotope effect and a few compounds a negative one is from memory and not fetched; the model has room for both, but we have not computed λ and μ for any real metal, so that is room and not a test. What forgets the mass here (H54's question): the attraction's strength λ does not contain M (heavier ions move less but more slowly, and the two cancel; assumed here, as in H73), only its reach w_D does.

## H97. The electron's extra magnetism, α/2π

*Statement:* a Dirac electron has g = 2 exactly. The electron that is measured has g = 2(1 + a) with a = 0.00116: it sends out and takes back a quantum of its own field while the magnet acts on it. The rules for that give one integral over the loop's momentum. Here the matrix algebra is done numerically with the Dirac matrices themselves (no trace or contraction identities), and the momentum integral with the three denominators combined in the usual way (weights x, y, z that add up to 1; from memory, as is the loop integral `∫d⁴l/(2π)⁴ 1/(l² − D)³ = −i/(32π²D)`, which is checked numerically: 0.00186252 both ways for D = 1.7). The part of the result that looks like `σ^{μν}q_ν/2m` is picked out by a fit at a given momentum transfer q, together with the parts like `γ^μ` and `q^μ`. Predictions: that part is α/2π times 1.0000 as q → 0 (Schwinger's number); it is the same for any mass, since nothing in it knows the mass (H54's question again: the muon gets the same number); it is 0.15 % above the measured value for the electron, the rest being two and more quanta at a time.
*Test:* `python3 analyzer/hypotheses.py anomalous_moment` (48 × 48 Gauss points over the weights; at each, the 4 × 4 matrices multiplied out and the three forms fitted to all 16 combinations of component and spin).
*Result:*

| mass | q/mass | part like σq/2m, over α/2π | worst misfit of the three forms |
|---|---|---|---|
| 1 | 0.001 | 1.000000 | 9·10⁻¹⁶ |
| 1 | 0.1 | 0.998337 | 7·10⁻¹⁶ |
| 1 | 1 | 0.860818 | 6·10⁻¹⁶ |
| 1 | 3 | 0.441824 | 7·10⁻¹⁶ |
| 206.768 | 0.001 | 1.000000 | 7·10⁻¹⁶ |
| 0.01 | 0.001 | 1.000000 | 7·10⁻¹⁶ |

**Holds.** α/2π = 0.0011614097 (`schwinger_value`; the weights' integral is that of 4z, `schwinger_integrand`). Measured (CODATA, from scipy): electron 0.0011596522, so α/2π is 0.152 % above; muon 0.0011659206, so α/2π is 0.387 % below. The two differ from each other by half a per cent, and that difference cannot come from this loop, which does not know the mass; it comes from loops within the loop, where the other particles' masses enter (from memory). With the next term, −0.328479 (α/π)² (the coefficient from memory, not computed here), the electron's value is met to 13 parts in a million. The extra magnetism fades when the magnet's field varies over less than the electron's own length ħ/mc (0.86 of it at q = m, 0.44 at q = 3m). What this test is and is not: the rules for the loop are taken as given, and what is checked is that they, with the matrices multiplied out numerically, give Schwinger's number and no dependence on mass. The part of the loop that looks like γ^μ is endless and has to be absorbed in the charge; we left it alone.

## H99. Electric pulses inside a conductor

*Statement:* asked after H98: the block conducts, and the thought was waves in the metal itself colliding to set the data. In a conductor the field obeys `u_tt + g·u_t = c²·u_xx` with g = conductivity/ε₀: the charges move to cancel the field. Predictions: (a) two pulses sent in from the two ends of a line of length L meet in the middle with the height 2 when g = 0; as gL/c grows they arrive weaker and broader, and beyond gL/c of a few the largest field anywhere inside is next to the ends and the middle is the weakest place, so a threshold is reached at the surface first and never at the meeting place; (b) for a real metal gL/c is about 10⁹ for 10 cm; a field swinging at the frequency f reaches in only the depth `√(2/(μ₀·conductivity·2πf))` (`depth_falls`), micrometres at a gigahertz, and to reach 5 cm the swing must be slower than about a hertz, by which time it is a slow seeping (H82's eddy currents) with nothing sharp to meet.
*Test:* `python3 analyzer/hypotheses.py waves_in_metal` (the equation on 2000 cells, pulses of width 0.02 L driven in at both ends; the largest field reached at each place).
*Result:*

| gL/c | at 0.1 L | 0.2 L | 0.3 L | 0.4 L | 0.5 L (meeting) | middle / (0.4 L) | width on arrival / at the start |
|---|---|---|---|---|---|---|---|
| 0 | 1.00 | 1.00 | 1.00 | 1.00 | 2.00 | 2.000 | 1.0 |
| 1 | 0.95 | 0.91 | 0.86 | 0.82 | 1.56 | 1.903 | 1.0 |
| 3 | 0.86 | 0.75 | 0.64 | 0.56 | 0.96 | 1.726 | 1.0 |
| 10 | 0.62 | 0.39 | 0.24 | 0.15 | 0.19 | 1.250 | 1.1 |
| 30 | 0.28 | 0.080 | 0.023 | 0.0130 | 0.0129 | 0.997 | 43 |
| 100 | 0.051 | 0.012 | 0.0052 | 0.0038 | 0.0037 | 0.991 | 91 |
| 1000 | 0.0046 | 0.0012 | 0.0005 | 0.0004 | 0.0003 | 0.919 | 266 (still rising when the run ended) |

| metal | g (1/s) | gL/c for 10 cm | depth reached at 1 kHz | 1 MHz | 1 GHz | frequency that reaches 5 cm |
|---|---|---|---|---|---|---|
| copper | 6.7·10¹⁸ | 2·10⁹ | 2.06 mm | 65 µm | 2.06 µm | 1.7 Hz |
| aluminium | 4.0·10¹⁸ | 1.3·10⁹ | 2.69 mm | 85 µm | 2.69 µm | 2.9 Hz |
| steel | 6.8·10¹⁷ | 2·10⁸ | 0.65 mm | 20 µm | 0.65 µm | 0.17 Hz |

**Holds.** Up to gL/c of about 10 the two pulses still meet as pulses, weaker (0.19 of the drive at 10). Between 10 and 30 the wave is gone: what arrives in the middle is forty times as long as what was sent, the middle is the weakest place in the line (0.997 of its neighbour, where a meeting of waves gives 2), and the field next to the ends is twenty times the field in the middle. A threshold would be passed at the surface and nowhere inside. Real metals are at 10⁸ to 10⁹. (Copper's conductivity was fetched for H82; aluminium's 3.5·10⁷ S/m, and steel's 6·10⁶ S/m with a magnetic factor 100, are from memory, and steels differ a great deal.) So the collision of electric waves works in what does not conduct (glass, plastic, the plate of H92 as an insulator between cables) and along a metal's surface, and not inside the metal; inside a metal the wave that does travel and meet is sound (H98).

## H98. The same in a block

*Statement:* asked after H95: what about a square block of steel or aluminium, in three dimensions? In a metal the wave has to be sound (the metal screens electric fields out; H99). In space a pulse from a point is a shell that keeps its shape exactly (no wake, unlike the plane) and falls as 1/distance. Predictions, written before the run: four shells meet in one point (three differences of arrival time fix a point in space), so four senders are the least and, as the plane needed one more than the least (H95), five or six write every cell alone, with a threshold between N − 1 pulses and N; the number of cells is the volume over the pulse's width cubed (`cube_cells`); the block's own faces send the shells back, and those echoes spoil some of the writing unless they are absorbed or counted in.
*Test:* `python3 analyzer/hypotheses.py block_3d` (block of side 10, pulse width 0.2; senders at corners or at the middles of faces, each one's size set so that all arrive equal at the target; 40 targets at random; every point of a grid of 0.1 searched for the largest field in time).
*Result:* a first run, with targets and the search over the inner 0.8 of the block, wrote **no** target alone for 3, 4 or 5 senders: with 1/distance the nearest sender's pulse alone passes the threshold in a zone round it, a zone that the plane, with its gentler 1/√distance, kept to the rim. The run that follows uses the middle half of the block (an eighth of its volume):

| senders | 3 (corners) | 4 (every other corner) | 5 (those and one face) | 6 (the faces' middles) | 8 (all corners) |
|---|---|---|---|---|---|
| targets written alone, faces that swallow, of 40 | 0 | 30 | 40 | 39 | 40 |
| largest extent of the spot | – | 0.44 | 0.42 | 0.35 | 0.26 |
| with each face sending the shells back once (pulse width 0.3, coarser grid) | – | 9 | 32 | 21 | 34 |

**Holds in the middle half of the block; the zone near the senders is lost, which we had not predicted.** Three senders write nothing alone, four write 30 of 40, five and eight all 40. The faces' echoes do spoil it: 34 of 40 at best, and only the first echo of each face was counted; a real block of aluminium rings for a long time (from memory), so the echoes have to die out between writes, be swallowed at the faces, or be counted in and used (H100). In numbers: sound in steel 5900 m/s and in aluminium 6300 m/s (from memory); cells of 0.1 mm need pulses of 8 ns timed to 2–3 ns, which is ordinary electronics, and one crossing of 10 cm takes 16–17 microseconds; the middle half of a 20 cm block then holds 10⁹ such cells. What is left out: a solid carries two kinds of sound at two speeds, and each turns partly into the other at a face; sound of 60 MHz is damped in metals over a distance we have not looked up; and nothing in a plain block of metal has a threshold and keeps a state when the pulses have passed (in steel, magnetisation that answers to stress might; from memory, untested).

## H100. One cable and the plate's own echoes

*Statement:* H95 needed four cables because each sends one pulse. If the plate's edges send everything back (a closed plate, nothing swallowed), one cable's signal reaches every point by thousands of paths. Send a pulse from the target, record at the cable what arrives over a time T, and play that recording backwards from the cable: every path is then retraced and all arrive at the target together (the idea is from memory: time reversal, done with sound in a silicon wafer by Fink and others; nothing fetched). Predictions: the played-back signal piles up at the target at one moment, in a spot half a wavelength across; the height of that peak over the field elsewhere grows as the square root of the recording time (more paths, each adding in step at the target and out of step elsewhere, `out_of_step_share`), so a long enough recording writes one cell alone with one cable; an irregular plate does better than a regular one.
*Test:* `python3 analyzer/hypotheses.py one_cable_echoes` (the wave equation on a grid of 200 × 166, a plate 1 by 0.83 with or without a round hole, edges that send everything back; wavelength about 0.075; 4 targets; a target counts as written alone when the largest field anywhere else at any time, outside 0.05 of the target and 0.1 of the cable, stays below 0.75 of the peak).
*Result:*

| plate | recording time (crossings) | peak / largest field elsewhere at any time | peak / root mean square elsewhere at that moment | width of the spot (wavelengths) | written alone |
|---|---|---|---|---|---|
| with the round hole | 2 | 1.06 | 6.7 | 0.99 | 0 of 4 |
| | 8 | 1.32 | 13.0 | 0.56 | 1 of 4 |
| | 32 | 1.54 | 20.6 | 0.60 | 4 of 4 |
| | 96 | 1.58 | 22.7 | 0.60 | 4 of 4 |
| plain rectangle | 2 | 1.12 | 6.3 | 1.03 | 0 of 4 |
| | 8 | 1.43 | 11.5 | 0.55 | 2 of 4 |
| | 32 | 1.57 | 19.1 | 0.53 | 4 of 4 |
| | 96 | 1.67 | 25.2 | 0.53 | 4 of 4 |

**Holds in the main; two parts of the prediction were wrong.** One cable does write one cell alone: with a recording of 32 crossings or more the peak at the target stands 1.5 to 1.7 times above the largest field anywhere else at any time, in a spot 0.5 to 0.6 wavelengths across. The growth is as √T at first (6.7 to 13.0 for four times the time) and then levels off (20.6, 22.7), which we had not predicted. Found afterwards: a closed plate has only so many notes within the pulse's range of frequencies, and once the recording is long enough to tell them all apart there is nothing more to gain; that time is the plate's area times the frequency, about 70 crossings here (the count of notes from memory: area·k²/4π), which is where the levelling off falls. And the irregular plate does not do better: the plain rectangle reaches 25.2 against 22.7. Only four targets were tried, so the differences between the two plates are within what chance could give.

What it costs: the recording must be made first, with a sender at each target (or computed from the plate's shape), one recording for each cell; each write takes the whole recording time; and the margin, 1.5 to 1.7, is thinner than the four cables' (H95), where everything else stays below 3 pulses of 4. What it buys: the echoes that spoiled H98 are here the means, and one sender is enough. More cables add their peaks in step: N cables should give N times the peak and √N times the rest, so √N in the ratio. Run afterwards, with a recording of 8 crossings: 1, 2, 4 cables give 13.0, 16.4, 26.2 over the rest at that moment (√N from the first: 13.0, 18.4, 26.0) and 1.32, 1.59, 1.74 over the largest field elsewhere at any time; written alone 1, 4, 4 of 4. Two cables with a short recording do what one does with a long one.

## H101. Earthed walls, matched walls

*Statement:* asked after H98 and H100: can the walls be earthed, as a Faraday cage, to be rid of some of the echoes? Predictions: (a) no: a line that ends in a resistance R sends back the share `(R − Z)/(R + Z)` of a pulse, Z being the line's own √(L/C); earthed is R = 0, which sends everything back, upside down (`earthed_sends_all_back`); open sends everything back upright; only R = Z swallows the pulse (`matched_swallows`); (b) a wall matched in that way swallows only what comes straight at it: at the angle θ from straight on it sends back `(1 − cos θ)/(1 + cos θ)` (derived here from the wall's condition `u_t + c·u_x = 0`); (c) in the block of H98 the echoes need not be gone, only weak: with each echo at a tenth of its strength every target is written alone again.
*Test:* `python3 analyzer/hypotheses.py matched_walls` ((a) voltage and current on a line of 2000 cells ending in a resistor; (b) a packet of waves meeting the matched wall at an angle; (c) the echo run of H98 with each face's echo scaled).
*Result:*

| (a) R/Z | 0 (earthed) | 0.1 | 0.5 | 1 (matched) | 2 | 10 | ∞ (open) |
|---|---|---|---|---|---|---|---|
| pulse sent back / pulse sent | −1.0000 | −0.8182 | −0.3334 | −0.0000 | +0.3333 | +0.8182 | +1.0000 |
| (R − Z)/(R + Z) | −1 | −0.8182 | −0.3333 | 0 | +0.3333 | +0.8182 | +1 |

| (b) angle from straight on | 0° | 30° | 45° | 60° | 75° |
|---|---|---|---|---|---|
| share sent back | 0.0007 | 0.0715 | 0.1703 | 0.3224 | 0.5087 |
| (1 − cos θ)/(1 + cos θ) | 0 | 0.0718 | 0.1716 | 0.3333 | 0.5888 |

| (c) each echo at the strength | 1 | 0.3 | 0.1 | 0.03 |
|---|---|---|---|---|
| 5 senders: targets written alone, of 40 | 32 | 40 | 40 | 40 |
| 8 senders | 34 | 40 | 40 | 40 |

**Holds.** An earthed wall is a perfect mirror: that is why a Faraday cage keeps waves in as well as out, and why a closed metal box rings. What swallows a pulse is an ending that looks to the wave like more of the same line: a resistance equal to Z (for a cable its 50 or 75 ohm; for a field in open space 377 ohm across a square of the wall, from memory). Such a wall is matched only for what meets it straight on: a sixth comes back at 45° and a third at 60°. (At 75° the simulation gives 0.51 against 0.59; the packet has spread by then, and we did not pursue it.) But the block does not need the echoes gone: at 0.3 of their strength all 40 targets are written alone, and a matched wall gives that or better for everything within 55° of straight on. For sound the same holds with the word resistance read as the product of density and speed: a backing of the same product swallows, a free face or a rigid one sends everything back.

## H102. Emptying the pool

*Statement:* asked after H101: not much comes in, the aim is only to make the waves overlap at given points, and what is left afterwards sloshes about like waves in a pool; can it be emptied to earth? An earthed wall sends everything back (H101), so the drain has to be a matched one (earth through a resistance equal to the wave's own). Predictions, written before the run: with the whole edge earthed the energy stays for ever; with matched drains along the length D of the edge it dies as `exp(−t/τ)`, `τ = πA/(c·a·D)`, A the plate's area and a the share a matched wall swallows averaged over the angles at which waves in a pool meet a wall (0.950, from H101's formula); so a tenth of the drain empties the pool ten times more slowly (`tenth_of_the_drain`), and the wait between two writes is a few τ. (The rule is the one for the dying of sound in a room, in two dimensions; derived here from the count of how often a wave in a pool meets the edge, c·P/(πA) times a second.)
*Test:* `python3 analyzer/hypotheses.py drain_the_pool` (the plate of H100 with the round hole; the edge earthed except for drains in patches of 1.3 wavelengths; the energy followed after a pulse).
*Result:*

| drains along the length (edge 3.66) | 0 (all earthed) | 0.10 | 0.30 | 0.90 | 1.80 | 3.64 (the whole edge) |
|---|---|---|---|---|---|---|
| τ measured (crossings) | energy 1.0004 of the start after 12 | 38.5 | 13.8 | 2.41 | 1.09 | 0.21 |
| πA/(c·a·D) | endless | 25.1 | 8.4 | 2.79 | 1.40 | 0.69 |
| time until the echoes are below 0.3 of their size | never | 93 | 33 | 5.8 | 2.6 | 0.5 |

**Holds in kind; the formula is only rough.** Earthed all round, the pool keeps everything. With matched drains it empties, the faster the more drain. But the rule is off by a factor of up to 1.6 for small drains (they swallow less than their length says: next to each patch the earthed edge holds the wave at zero, and the patches are only 1.3 wavelengths long) and by a factor 3 the other way for a whole matched edge (the wave is then gone after one crossing, and the rule's picture of a wave that has met the edge many times does not apply). So the answer to the question is yes, with the drain made as a matched resistance to earth and not a bare earth, and the price is a wait: with drains on a quarter of the edge about 6 crossings before the echoes are below the 0.3 that H101 found harmless. For a block of aluminium 10 cm on a side the room's rule (from memory, and by the above good to a factor of two or three at best) gives a decay time of 12 microseconds with matched backing on all faces and 116 with a tenth, so the echoes are below 0.3 after 28 and 280 microseconds: some thousands to tens of thousands of writes a second.

## H103. A funnel into a cable

*Statement:* asked after H102: what if the walls are shaped as a funnel into a cable that leads away? Predictions, written before the run: (a) for a wave that comes straight down a wide channel, a sudden narrowing to a fifth of the width sends most of it back (at most the 39 % of the wave's energy that lies in the middle fifth can pass); a funnel that narrows over ten wavelengths lets nearly all of it into the narrow channel (less than 5 % back); and if the narrow channel is under half a wavelength wide (its walls earthed) nothing passes however gentle the funnel; (b) for the waves that slosh about in the closed plate of H102, coming from all sides, a funnel with a mouth of 0.5 leading into a channel of 0.1 empties the pool no faster than a plain drain of 0.1 would, and far more slowly than a drain of 0.5: only waves within sin(angle) < 0.1/0.5 of straight on can be squeezed into the narrow channel (`funnel_takes_its_narrow_end`), the rest are turned round inside the funnel and come out again.
*Test:* `python3 analyzer/hypotheses.py funnel` (the wave equation on a grid, earthed walls, wavelength 0.075; (a) a packet in the lowest pattern of a channel 0.5 wide meeting the narrowing, the energy that has come back counted; (b) the plate of H102 with one opening in its right-hand wall leading to a matched end).
*Result:*

| (a) narrow channel | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.03 |
|---|---|---|---|---|---|---|
| funnel's length (wavelengths) | 0 | 1 | 3 | 10 | 20 | 10 |
| energy sent back | 0.670 | 0.667 | 0.637 | 0.079 | 0.000 | 0.987 |

| (b) opening | plain drain 0.1 | plain drain 0.5 | funnel 0.5 → 0.1, length 0.4 | funnel 0.5 → 0.1, length 0.1 | funnel 0.5 → 0.25, length 0.4 |
|---|---|---|---|---|---|
| τ (crossings) | 48.6 | 8.0 | 61.4 | 52.0 | 22.5 |

**Holds**, with one number off: the funnel of ten wavelengths sends back 8 %, not under 5; twenty wavelengths send back nothing. A funnel of three wavelengths is hardly better than no funnel (0.637 against 0.670): gentle means a slope of some ten degrees or less. Into a channel narrower than half a wavelength nothing goes (0.987 back). And for the pool, the funnel is no help at all: τ = 61 with it, 49 for a plain drain as wide as its narrow end, 8 for a plain drain as wide as its mouth. A funnel gathers what comes from one direction and cannot gather what comes from all; what it takes of sloshing waves is set by its narrow end. (This is the rule that keeps a lens from making its focus brighter than the source; from memory.) For the memory it means: a funnel behind each place where a pulse is known to arrive straight on (opposite each cable) can take that pulse away whole on its first passage, which is better than draining the pool afterwards; what has once been scattered about is only drained in proportion to the width of the cables that carry it off.

## H104. The whole chain at once

*Statement:* a square plate, 1.5 on a side, with matched edges (H101) and four cables, one at the middle of each side. The plate's material stores charge where the field squared exceeds a threshold between three pulses and four (H95), and a spot that holds charge answers, when the field at it exceeds a lower threshold, by sending out a little wave of its own (H94). Sixteen cells in a 4 × 4 square, 0.1 apart (the wavelength is 0.075). Write: for each cell that is to hold a 1, the four cables each send one pulse, timed and sized so that the four arrive together and equal at that cell. Read: for each of the sixteen cells in turn the same four pulses are sent at 0.8 of the strength (four of them stay below the writing threshold and above the answering one, three stay below both: `reading_stays_below`), and the cables listen for an answer. Predictions: charge is left at the cells written and nowhere else; all sixteen bits are read back right; the reading writes nothing.
*Test:* `python3 analyzer/hypotheses.py plate_memory_demo` (the wave equation on a grid of 300 × 300; nothing is put in by formula: the pulses' sizes and arrival times come from one trial run with a single cable; the answer heard is the difference at the four cables between a run with the stored charge and one without).
*Result:* a first run gave the whole plate the storing material. Next to each cable its own pulse is far above the threshold, so charge was left all round the cables (1295 units against 0.06 in a cell), and in the reading those places answered and fed themselves until the numbers overflowed. As H95 said, the zone by the cables is lost; with the storing material only in the middle (a square 0.6 on a side):

| written, and the charge found there | column 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| row 0 | 0: 0.000 | 1: 0.059 | 1: 0.059 | 0: 0.000 |
| row 1 | 1: 0.059 | 1: 0.052 | 0: 0.000 | 1: 0.059 |
| row 2 | 1: 0.059 | 0: 0.000 | 0: 0.000 | 0: 0.000 |
| row 3 | 0: 0.000 | 0: 0.000 | 0: 0.000 | 1: 0.076 |

Charge in the storing square outside the sixteen cells: 0.000. A written spot is 0.017 across, under a quarter of a wavelength (only the top of the peak is above the threshold). Answers heard when each cell is aimed at (largest = 1): 0.47 to 1.00 from the seven written cells, 0.000 from the nine empty ones. **Holds: 16 of 16 bits read back, and the sixteen readings add no charge (0.0000).** This is a simulation of a principle and not a design: the material with two thresholds and a lasting state is assumed, the cells are 1.3 wavelengths apart where the spot would allow them closer (not tried), nothing is noisy, and each write and each read starts from a quiet plate.

(Found later, in H110: on this grid a pulse only two and a half steps wide keeps more of its height along the diagonals than along the axes, 2 % more at 10° and 6 % at 20°, and the pulses' sizes here were taken from the distance alone. With these four cables the cells lie at most 15° off the axes, so the pulses were up to some 4 % larger than meant. Run again with the size taken for each cable and cell: 16 of 16 written and read, no charge outside the cells, and the readings add 0.0000, as above; the charge in a written cell is 0.043 to 0.051, 0.047 on average, instead of 0.052 to 0.076.)

## H105. How far the plate of H104 can be pushed

*Statement:* the same simulation with the sixteen cells closer together, and with errors in the timing of every pulse (writing and reading alike). Predictions, written before the run: the written spot is 0.017 across and the field round a target stays above the answering threshold out to a little more than that, so the cells can stand 0.05 and 0.03 apart and errors begin at about 0.02 (a quarter of a wavelength); timing errors of 0.2 pulse widths do no harm and errors begin between 0.3 and 0.5 (H95 (e)).
*Test:* `python3 analyzer/hypotheses.py plate_memory_limits` (two ways of deciding a reading are given: the answer is above a quarter of the largest answer, or there is any answer at all).
*Result:*

| distance between cells | 0.100 | 0.050 | 0.030 | 0.020 | 0.015 | 0.010 |
|---|---|---|---|---|---|---|
| in wavelengths | 1.33 | 0.67 | 0.40 | 0.27 | 0.20 | 0.13 |
| cells with the right charge, of 16 | 16 | 16 | 16 | 16 | 16 | 12 |
| bits read right (above a quarter of the largest) | 16 | 16 | 16 | 16 | 16 | 11 |
| bits read right (any answer at all) | 16 | 16 | 16 | 12 | 9 | 7 |
| charge outside the cells | 0 | 0 | 0 | 0 | 0.25 | 0.25 |

| timing error of each pulse (pulse widths) | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|
| cells with the right charge, of 16 | 16 | 16 | 16 | 16 | 16 |
| bits read right (above a quarter of the largest) | 16 | 16 | 16 | 16 | 15 |
| bits read right (any answer at all) | 16 | 16 | 16 | 16 | 16 |
| weakest answer from a written cell (largest = 1) | 0.52 | 0.52 | 0.70 | 0.65 | 0.22 |

**Holds, and the spacing better than predicted.** The cells can stand 0.02 apart, 0.27 of a wavelength, with every cell written and read right (with the level at a quarter of the largest answer; an empty cell then gives a faint answer from its written neighbour, which is why "any answer at all" fails from 0.02 down). We had predicted errors at 0.02. At 0.4 wavelengths, where both ways of deciding agree, that is six cells to the square wavelength (`cells_per_square_wavelength`), against the four of H92's count; the spot is small because only the tip of the peak is above the threshold, which buys density at the price of a thinner margin against noise in the pulses' size. Timing errors up to 0.3 pulse widths do no harm, and at 0.5 one bit in sixteen is misread, as H95 (e) led us to expect. (The first run of the timing rows misread 6 to 9 bits at the smallest error. The fault was ours: the run with the stored charge and the run without it, whose difference is the answer, had been given different random timing errors. With the same pulses in both, the numbers are those above.)

(Run again after the fault found in H110, with each pulse's size taken for its own cable and cell. Cells with the right charge, bits read right above a quarter of the largest, and by any answer at all, for the six spacings: 16, 16, 16 at 0.100, 0.050 and 0.030; 16, 16, 14 at 0.020; 16, 16, 9 at 0.015; 16, 11, 7 at 0.010. The conclusion stands; the timing rows were not run again.)

## H106. The storing material as an actual two-state element

*Statement:* H91 to H105 assumed a rule: charge is stored where the field squared passes a threshold, and stays. Here each point of the material is instead a thing with two resting places, s = −1 and s = +1, and a hump between them (energy (s² − 1)²/4), with friction, pushed by the field at that point. The field is the pulse that arrives at a target: a top with a dip 0.446 of its size on either side (as much below as above). Three kinds of push: in proportion to the field with heavy friction; in proportion with light friction; in proportion to the field squared, heavy friction. Predictions, written before the run: with heavy friction and a push in proportion there is a sharp least size A* that carries the element over, and it stays over when the pulse has gone; above about twice A* the dips on either side are themselves large enough to carry it back, so the usable range is A* to about 2A* (enough: three pulses are 0.75 of four); the same pulse upside down carries it back, so such a memory can be rewritten; with light friction the element rattles over the hump and ends on either side in alternating bands: unreliable; with a push by the field squared there is one threshold and no way back (written once).
*Test:* `python3 analyzer/hypotheses.py two_state_element` (601 sizes of pulse from 0 to 12, in units where the steady push that removes the hump is 0.385, `push_at_the_hump`; three lengths of pulse, measured against the element's own rate √2).
*Result:*

| push | pulse length × the element's own rate | least size that carries it over, A* | first size above A* that fails, over A* | upside-down pulse of 1.2 A* carries it back |
|---|---|---|---|---|
| in proportion, heavy friction | 0.42 | never (up to 12) | | |
| | 1.41 | 1.36 | 1.90 | yes |
| | 4.24 | 0.62 | 2.19 | yes |
| in proportion, light friction | 0.42 | 6.44 | 1.86 | yes |
| | 1.41 | 0.76 | 1.74 | yes |
| | 4.24 | 0.48 | 1.08 | no |
| field squared, heavy friction | 0.42 | 1.78 | none | no |
| | 1.41 | 1.16 | none | no |
| | 4.24 | 0.84 | none | no |

**Holds in the main, with one thing we had not foreseen.** A pulse much shorter than the element's own time does not carry a heavily damped element over at any size tried: the pulse has as much below as above, the element only feels the sum, and the sum is nothing. So an element pushed in proportion must be about as quick as the pulse itself, or the pulse must be one-sided, which a wave that has travelled cannot be. For pulses as long as the element's time the prediction holds: a sharp least size, a usable range of 1.90 and 2.19 times it (the dips are 0.446 of the top, and 1/0.446 = 2.24), and the same pulse upside down carries it back: writing and erasing by the sign. Light friction is not as bad as predicted for short pulses (range 1.86 and 1.74) and is unreliable for slow ones (1.08, and no clean way back). The push by the field squared has one threshold at every length, no upper limit and no way back: it is the rule assumed in H91 to H105, it works with pulses of any length, and it writes once. (The slowest pulse still needs 0.62, not the steady 0.385: it is not slow enough to count as steady.)

For the plate of H104 this means the assumed rule is the easy case, and a rewritable plate needs elements with their own time matched to the pulse: the magnetic ring of the core memories was such an element, turned one way by a pair of half pulses and back by a pair of the other sign (H82).

## H107. Pulses that spread, sent stretched

*Statement:* H95 took a pulse to keep its shape; over the 60 000 pulse lengths a billion cells would need, no real plate does (H87): the frequencies travel at slightly different speeds and the pulse spreads. But the spreading can be undone in advance: send the pulse already stretched the other way, and it is shortest exactly at the target's distance. Predictions, written before the run: (a) a pulse of width w spreads to `w·√(1 + (x/L)²)`, L = w²/b for a line whose wave number has the term b(f − f₀)²/2; sent stretched for the distance X it is back to w at X (`short_at_the_target`) and wider on both sides of it (`longer_elsewhere`); (b) on the plate of H95 this turns a fault into a help: near its own cable a pre-stretched pulse is long and low, so the zone by the cables is no longer written, and three cables, which failed in H95 because a far cable had to send too strongly, now write most cells alone; the shorter L is (the more the plate spreads the pulses), the better.
*Test:* `python3 analyzer/hypotheses.py stretched_pulses` ((a) a pulse carried forward frequency by frequency; (b) the plate of H95 with each pulse's length and height at every point set by (a); the pulses are taken as humps that add, their inner swinging left out).
*Result:*

| (a) distance / L | 0 | 1 | 2.5 | 4 | 5 | 6 | 10 |
|---|---|---|---|---|---|---|---|
| width, sent plain | 1.000 | 1.414 | 2.693 | 4.123 | 5.099 | 6.083 | 10.050 |
| w·√(1 + (x/L)²) | 1.000 | 1.414 | 2.693 | 4.123 | 5.099 | 6.083 | 10.050 |
| width, sent stretched for the distance 5 L | 5.099 | 4.123 | 2.693 | 1.414 | 1.000 | 1.414 | 5.099 |
| its top (1 = plain at the start) | 0.443 | 0.492 | 0.609 | 0.841 | 1.000 | 0.841 | 0.443 |

| (b) cells written alone, of 737 | no spreading | L = 10 | L = 3 | L = 1 | L = 0.3 |
|---|---|---|---|---|---|
| 2 cables | 0 | 0 | 0 | 0 | 0 |
| 3 cables | 117 | 727 | 737 | 737 | 737 |
| 4 cables | 737 | 737 | 737 | 737 | 737 |
| targets for which the zone by the cables is also written: 3 cables | 737 | 737 | 737 | 54 | 54 |
| 4 cables | 737 | 737 | 38 | 38 | 28 |

(L is the distance at which a pulse is √2 times as long; the plate's radius is 9.55 and the pulse's width at the target 0.2.)

**Holds.** (a) to four digits: the pulse sent stretched for the distance 5 L is 5.1 times as long and 0.44 as high at the start, and back to its width and height at 5 L. (b) Three cables, which wrote 117 cells alone when pulses kept their shape, write 727 with L = 10 and all 737 from L = 3 down; and with L = 1 or less the zone by the cables is left unwritten for all but a few dozen targets (we take these to be the targets at that zone's border, whose own spot reaches into it; not checked). Two cables still write nothing alone: two pulses meet along a curve whatever their length. So the spreading that seemed to forbid a large plate is, with the pulses stretched in advance, what makes the scheme cleaner: every pulse is short and high only where it is meant to be. (This is how the strongest laser pulses are made, stretched, amplified and compressed again; from memory.) What the model leaves out: the stretched pulse's inner swinging, which changes pitch along the pulse and decides how pulses from different cables add where they overlap away from the target (it can only make the sum there smaller than the humps' sum, never larger, so the humps are the worse case); and the stretching must be set for each cable and each target, to a fraction of the pulse's final length.

## H108. The field that ends superconduction, against eight metals

*Statement:* the gap of H73 changes how the electrons' states are filled, and so their entropy; below T_c the superconductor has less entropy than the normal metal would have, and the free energy it has gained by T = 0 is the sum of that difference from 0 to T_c. A magnetic field kept out costs B²/(2μ₀), so superconduction ends at `B_c²/(2μ₀)` = that gain. The normal metal's entropy is γT (γ measured from the heat capacity), so the model gives a pure number, `C = B_c²/(μ₀·γ·T_c²)`, with nothing to fit. Predictions: C = `(3/2π²)(gap/kT_c)²` = 0.473 (`gain_from_gamma`; that the gain is half the density of states times the gap squared is from memory, and the entropy sum does not use it); metals with weak attraction lie within some 10–15 % of that; lead and mercury, known for strong attraction, lie well above.
*Test:* `python3 analyzer/hypotheses.py critical_field` (the gap at 40 temperatures from H73's equation with λ = 0.2; the entropy of the filled states summed; measured T_c and critical field from the table on the HyperPhysics page (from Kittel) and γ from the table in Wikipedia's article on the electronic specific heat, both fetched as text; atomic weights and densities, which turn γ per mole into γ per volume, from memory).
*Result:* the normal metal's entropy integral is 1.644934 = π²/6. The model: gap/kT_c = 1.7640, C from the entropy 0.4729, the formula 0.4729.

| metal | T_c (K) | B_c (gauss) | γ (mJ/mol K²) | C measured | over the model's | 2·gap/kT_c that this C would mean (model: 3.528) |
|---|---|---|---|---|---|---|
| Al | 1.140 | 105 | 1.35 | 0.500 | 1.06 | 3.63 |
| Zn | 0.875 | 53 | 0.64 | 0.418 | 0.88 | 3.32 |
| Ga | 1.091 | 51 | 0.596 | 0.344 | 0.73 | 3.01 |
| Cd | 0.56 | 30 | 0.688 | 0.431 | 0.91 | 3.37 |
| In | 3.4035 | 293 | 1.69 | 0.548 | 1.16 | 3.80 |
| Sn | 3.722 | 309 | 1.78 | 0.502 | 1.06 | 3.63 |
| Hg | 4.153 | 412 | 1.79 | 0.618 | 1.31 | 4.03 |
| Pb | 7.193 | 803 | 2.98 | 0.608 | 1.29 | 4.00 |

**Holds in the model, and mostly against measurement.** From three measured numbers for each metal and no fitted one, aluminium, zinc, cadmium and tin come within 6 to 12 % of the model, indium within 16 %, and lead and mercury lie 29 and 31 % above, as predicted for strong attraction (their measured gaps are 4.3 and 4.6 k·T_c, from memory; the last column, which reads the gap off the critical field through the weak-attraction formula, gives 4.0 for both). Gallium is 27 % below, outside what we predicted. Checked afterwards against a second table (Wikipedia's list of superconductors, fetched): it gives gallium T_c = 1.083 K and a critical field of 58 gauss where the first table has 51, and with those C is 0.452, 0.96 of the model's; cadmium (0.52 K, 28 gauss there) comes to 0.92, as before. So for gallium the two sources disagree by 14 % in the field, which is 29 % in C, and we cannot say from here which is right; the other six metals have only one digit in the second table. Gallium's γ (0.596, below the free-electron value) is not checked against a second source. The densities are room-temperature values from memory and are good to a per cent or two.

*Addition (30 Nov 2026), an outside order to compare with:* a review of the theory with retarded attraction (Marsiglio and Carbotte, arXiv:cond-mat/0106143, fig. 25 and eq. 111) orders the conventional superconductors by the strength of the coupling, and with it by the gap ratio 2Δ/kT_c, which rises from the weak-attraction 3.53 to over 5; it lists, in rising order, Al, V, Ta, Sn, Tl, In, Nb, …, Pb, …, Hg, and says measured ratios agree with that theory within 10 %. Five of our eight metals are in its list, and the ratios our critical-field route gives them are in the same order: Al 3.63, Sn 3.63, In 3.80, Pb 4.00, Hg 4.03. The review has the ratios in a figure only, so a table of measured gaps is still not compared number by number; Zn, Cd and Ga, which came out below 3.53 here, are not in its list. *Later:* H174 compares with measured gaps metal by metal; gallium's field is settled at about 58 gauss by a direct measurement (Gregory, Sheahen and Cochran 1966), and the T_c used here for Al (1.140 K) and Zn (0.875 K) look off against fetched values (1.175 K, 0.850 K), which would give 3.52 and 3.41 (a pointer, not rerun here).

## H109. Writes in a stream

*Statement:* in H104 every write started from a quiet plate, so the rate of writing was one cell for each crossing time. Here the seven quartets of pulses follow each other at the spacing dt, all in the plate at once. Predictions, written before the run: four pulses from different quartets do not meet anywhere (three pulses of one quartet meet only at that quartet's own target, and a pulse of another quartet passes there at another time), so the writes do not disturb each other as long as the quartets are a few pulse lengths apart: the same seven cells and no others are charged for dt = 1.0 down to about 0.05, and it fails when dt is about the pulse's own length (0.02 to 0.03). The rate of writing is then set by the pulse's length, not by the plate's size.
*Test:* `python3 analyzer/hypotheses.py writes_in_a_stream` (the plate of H104; the pulse lasts about 0.03 and the plate's crossing time is 1.5).
*Result:*

| spacing between the quartets | 1.0 | 0.37 | 0.3 | 0.13 | 0.1 | 0.071 | 0.05 | 0.03 | 0.02 |
|---|---|---|---|---|---|---|---|---|---|
| cells with the right charge, of 16 | 16 | 16 | 13 | 13 | 7 | 8 | 8 | 7 | 9 |
| charge outside the cells | 0.000 | 0.28 | 6.3 | 5.4 | 148 | 62 | 36 | 207 | 13 |
| bits read right afterwards, of 16 | 16 | | 14 | | 9 | | 11 | 11 | 13 |

| quartets in the stream, 0.1 apart | 2 | 3 | 4 | 5 | 7 |
|---|---|---|---|---|---|
| cells with the right charge, of 16 | 12 | 9 | 7 | 7 | 7 |
| charge outside the cells | 1.8 | 5.5 | 36 | 63 | 148 |
| mixed ways of taking one pulse from each cable, n⁴ − n | 14 | 78 | 252 | 620 | 2394 |

**Refuted.** Only a spacing of 1.0, two thirds of the crossing time, is clean; at 0.37 the cells are right but there is stray charge between them, and from 0.3 down cells are spoiled. Two things were overlooked. First, the argument counted three pulses of one quartet and one of another; but two pulses of one quartet meet along a curve, two of another along another curve, and where the curves cross at the right moment four pulses are together. With n quartets in the plate there are n⁴ − n mixed ways of taking one pulse from each cable (`mixed_ways`), and the stray charge grows with them (1.8, 5.5, 36, 63, 148 for 2 to 7 quartets). Second, at a spacing equal to the cells' own spacing (0.1) the pulses of two quartets from the cable they are lined up with are sent at the same moment and travel as one pulse of double size, which with any two others passes the threshold along whole lines; that is why 0.1 is worse than 0.071 or 0.13. So with four cables and a threshold between three pulses and four, the plate must be nearly quiet before the next write, and the rate of writing is set by the plate's size after all (with the echoes drained as in H102). More cables with a threshold just under their number should allow a stream (a stray meeting then needs many more pulses at once); that is a prediction of the same kind as the one that just failed, and it is tested in H110, which also asks which pulses make the strays.

## H110. What spoils the stream, and whether more cables mend it

*Statement:* any three pulses from three different cables meet at one point at one moment (three conditions; place and time are three unknowns). Within one quartet that point is the target, but three pulses taken from different quartets meet somewhere else, and there their sizes are not 1 each: a pulse is larger nearer its own cable. Three pulses of mean size 7/6 pass the threshold 3.5 without any fourth (`three_strong_pulses`; three of ordinary size do not, `three_ordinary_pulses`). Predictions, written before the run. (a) With one of the four cables silent no quartet can write its own cell, but strays of three strong pulses remain: more than a third of the stray charge of H109 is still there at the spacings 0.3 and 0.13. (b) With N cables and the threshold at the same share, 0.875·N, a stray needs N − 1 pulses of ordinary size together, or fewer but stronger; all but three of them must be there by chance. So at the spacings 0.37 and 0.13 eight cables leave at least ten times less stray charge than four and all 16 cells right, and twelve cables leave none; at 0.05 every number of cables does worse than at 0.37.
*Test:* `python3 analyzer/hypotheses.py stream_with_more_cables` (the plate of H104 and the stream of H109; with eight and twelve cables there are two and three on each side, evenly spaced; reading at 0.8 of the strength with the answering threshold at 0.8·(N − 0.75)).
*Result:*

| (a) four cables, spacing between the writes | 0.3 | 0.13 |
|---|---|---|
| charge outside the cells, all four cables | 6.3 | 5.4 |
| with one cable silent | 2.9 | 0.06 |

(b) was run twice. In the first run the readings left charge with eight and twelve cables (0.16 and 0.25 in all; with four cables 0.0000), which nothing in the scheme allows. The cause was a fault of ours in the simulation, found by measuring one cable's pulse in different directions on the grid:

| direction, degrees off the grid's axis | 0 | 10 | 20 | 30 | 45 |
|---|---|---|---|---|---|
| the pulse's top at the distance 0.7, over that along the axis | 1.000 | 1.019 | 1.071 | 1.155 | 1.235 |
| at the distance 1.0 | 1.000 | 1.022 | 1.086 | 1.188 | 1.290 |

The pulse is only two and a half grid steps wide, and the grid lets it keep more of its height along the diagonals. The pulses' sizes had been taken from the distance alone, measured along an axis. With the four cables of H104 the cells are at most 15° off the axes (a few per cent); with eight and twelve cables they are 26° to 28° off on average, so the pulses were some 15 % larger than meant, the threshold was at 0.76 of the sum and not 0.875, and the readings passed it. (Our first reading of it, that the answering wave lifted the field over the threshold, was wrong: making the answer four times weaker changed little, and nearly half the added charge lay at empty cells.) The second run takes each pulse's size and time for its own cable and cell from a trial run on the whole grid; the readings then add 0.0000 for every number of cables.

| (b), second run: spacing between the writes | a quiet plate for each | 0.37 | 0.13 | 0.05 |
|---|---|---|---|---|
| 4 cables: cells with the right charge, of 16 | 16 | 16 | 13 | 8 |
| charge outside the cells, in units of one written cell's charge | 0 | 3.9 | 90 | 1000 |
| 8 cables: cells with the right charge | 16 | 16 | 15 | 13 |
| charge outside the cells | 0 | 0 | 0 | 14 |
| 12 cables: cells with the right charge | 16 | 16 | 15 | 16 |
| charge outside the cells | 0 | 0 | 0 | 15 |

(Bits read right afterwards: 16, 16, 11, 11 for four cables; 16, 16, 15, 16 for eight; 16, 16, 15, 16 for twelve. One written cell's charge: 0.047, 0.125, 0.288.)

**(a) half holds; (b) holds for the stray charge, and shows a disturbance we had not thought of.** (a) (run with the sizes taken from the distance alone, which for four cables is a matter of a few per cent) At the spacing 0.3, 46 % of the stray charge is still there with one cable silent: there three pulses, stronger than at their own targets, do it without a fourth. At 0.13 only 1 % is left: there the strays need pulses from all four cables, and the prediction was wrong. (b) With eight and with twelve cables there is no stray charge at all at the spacings 0.37 and 0.13, where four cables leave four and ninety cells' worth; at 0.05 all three fail, as predicted. But at 0.13 one of the seven written cells is left empty, with eight cables and with twelve alike, and the charges of the others run from 0.03 to 6.0 where a quiet plate gives 0.125 (eight cables; 0.004 to 2.2 against 0.288 with twelve). The pulses of the other writes pass through a target at its moment, and a pulse swings both ways: they add to the target's sum or take from it. More cables make a stray meeting rarer and such passers-by more numerous. At 0.37 every cell is right with eight and twelve cables, and the charges stay within a quarter of the quiet plate's (0.74 to 1.00 of it with eight cables). (Repeated with three other bit patterns, since the table is one pattern. Eight cables at 0.37: 16, 16, 16 cells right, no stray charge, charges 0.59 to 1.11 of the quiet plate's; at 0.13: 15, 15, 14 cells right, a written cell emptied in each. Four cables at 0.37: 15, 16, 15 cells right and stray charge of about eight cells' worth, twice that of the first pattern; at 0.13: 13, 10, 10. The picture repeats.) So more cables allow about four writes in the plate at once (the crossing time is 1.5), nearly three times the rate of a quiet plate, and not a dozen.

What a quiet plate costs, in any case (our arithmetic; one write each two thirds of the crossing time, H109; speeds from memory): a glass plate 10 cm across with light at c/1.5 takes a write each 0.33 ns, three thousand million a second; an aluminium block 20 cm across with sound at 6300 m/s takes one each 21 µs, 47 000 a second, six hours for a thousand million cells (taking the plate's rule to hold in the block, which is not tested).

## H111. Pulses that swing one way only

*Statement:* in H110 a written cell was left empty at the spacing 0.13 because the other writes' pulses, passing through at its moment, took from its sum: a pulse made by a push and a pull swings both ways. A cable that only pushes makes a wave that is positive everywhere (in a plate, a hump with a long shallow wake behind it). Predictions, written before the run, for eight cables: (1) with one-signed pulses no written cell is left empty at 0.13, and every written cell holds at least the charge it gets on a quiet plate, since passers-by can only add; (2) the price is stray charge at 0.13, where the two-signed pulses left none: the wakes of all the pulses in the plate lift the field everywhere; (3) at 0.37 still none.
*Test:* `python3 analyzer/hypotheses.py one_signed_pulses` (the plate and stream of H110 with eight cables, sizes taken for each cable and cell; the cable's push is a hump `exp(−t²/2w²)` in place of its slope).
*Result:*

| eight cables | spacing | cells with the right charge, of 16 | least and greatest charge in a written cell (quiet plate = 1) | charge outside the cells, in cells' charges |
|---|---|---|---|---|
| push and pull | a quiet plate for each | 16 | 1.00 to 1.01 | 0 |
| | 0.37 | 16 | 0.74 to 1.00 | 0 |
| | 0.13 | 15 | 0.00 to 48 | 0 |
| push only | a quiet plate for each | 16 | 0.99 to 1.04 | 0 |
| | 0.37 | 7 | 2500 to 3200 | 250 000 |
| | 0.13 | 7 | 3500 to 4800 | 340 000 |

| what one cable's pulse leaves at a place (distance 0.7), as a share of its top, at the time after the top | 0.05 | 0.13 | 0.37 | 0.74 | 1.1 |
|---|---|---|---|---|---|
| push and pull | +0.040 | −0.076 | −0.008 | −0.003 | +0.001 |
| push only | +0.427 | +0.272 | +0.174 | +0.126 | +0.118 |

**Refuted where it matters.** (1) holds, but emptily: no cell is left empty because every cell is written, the nine that should be empty too. (2) is far worse than predicted and (3) is wrong: at 0.37 and at 0.13 alike the whole storing square is over the threshold. The second table, made afterwards, shows why. In a plate a one-signed pulse does not pass and leave quiet behind it: 17 % of its top is still there after 0.37 (√(w/time) = 0.18 by a rough estimate, `wake_share`) and 12 % after 1.1. With eight cables and several writes in the plate, a few dozen such wakes add to more than the threshold by themselves. A push and pull leaves under 1 % after 0.37. On a quiet plate the one-signed pulses write as well as the others (16 of 16). So the choice is forced: in a plate the pulses must swing both ways so that the plate falls quiet behind them, and then passing pulses can take from a write as well as add to it, which is what limits the stream in H110. (In a solid block a pulse leaves no wake, by a known property of waves in three dimensions; that is tested in H112. Whether one-signed pulses would then allow a denser stream in the block of H98 is not tested.)

## H112. The wake in a plate and in a block

*Statement:* in three dimensions the wave from a point that is pushed for a short while is that same push, delayed and weakened as 1/distance, and nothing after it (a known property, from memory; here tested). In a plate the push leaves a wake (H111). Predictions, written before the run, for the same pulse (width 0.03) recorded 0.4 from the cable: in the plate the share of the top left after 0.05, 0.13 and 0.30 is near √(w/time) = 0.77, 0.48, 0.32; in the block it is under 0.02 at all three.
*Test:* `python3 analyzer/hypotheses.py wake_in_a_block` (the same grid method on 241 × 241 points and on 121 × 121 × 121, grid step 0.01; the grid repeats itself and the recording stops when the pulse comes round).
*Result:*

| share of the pulse's top left at the place, at the time after the top | 0.05 | 0.13 | 0.30 |
|---|---|---|---|
| plate (two dimensions) | +0.642 | +0.398 | +0.250 |
| block (three dimensions) | +0.183 | −0.000 | +0.005 |
| √(w/time) | 0.775 | 0.480 | 0.316 |

**Holds.** In the block nothing is left once the pulse has passed: −0.000 at 0.13 and +0.005 at 0.30 (the 0.183 at 0.05 is the pulse itself, which 1.7 widths after its top still has a quarter of its height; the time was carelessly chosen). In the plate a quarter of the top is still there after ten pulse widths; the rough estimate √(w/time) is a fifth too high but has the right fall. So the forced choice of H111 belongs to the plate: in a block a cable may push without pulling. What that does for a stream of writes in the block (no wakes, and passers-by that can only add) is tested in H113, for the writing alone.

## H113. A stream of writes in the block

*Statement:* in three dimensions a pulse from a point is the push itself, delayed and weakened as 1/distance, with no wake (H112), so the field of any number of pulses is a plain sum and no grid is needed. A cube of side 1 with eight senders at its corners, targets in the middle half, pulses of length 0.01, threshold at 7 of the 8 pulses (the share of H110). Twelve writes follow each other at the spacing dt (corner to corner takes 1.7). Predictions, written before the run. On a quiet block: all twelve written and no strays, for both kinds of pulse. One-signed pulses: every target is written at every spacing (passers-by can only add, `passers_only_add`); strays appear when several writes are in the block, since four spheres always meet in a point and a pulse is up to three times its size nearer its sender: under 0.1 % of the points at 0.37, between 0.1 % and 10 % at 0.13, more at 0.05 and 0.02. Two-signed pulses: fewer strays than one-signed at the same spacing, but targets lost at 0.05 and 0.02.
*Test:* `python3 analyzer/hypotheses.py stream_in_a_block` (counted: targets whose field passes the threshold at their own moment, and the share of 2871 random points of the middle half, at least five pulse lengths from every target, where the field passes it at any time; only the writing, no storing material and no reading).
*Result:*

| spacing between the writes | a quiet block for each | 0.37 | 0.13 | 0.05 | 0.02 |
|---|---|---|---|---|---|
| push only: targets written, of 12 | 12 | 12 | 12 | 12 | 12 |
| share of the points written by mistake | 0 | 0 | 3.1 % | 45 % | 87 % |
| largest field at such a point (threshold 7) | 5.2 | 6.0 | 9.1 | 11.9 | 14.8 |
| push and pull: targets written | 12 | 12 | 10 | 9 | 8 |
| share of the points written by mistake | 0 | 0 | 0.4 % | 1.8 % | 4.0 % |
| largest field at such a point | 5.2 | 6.0 | 8.2 | 9.3 | 10.1 |

**Mostly holds.** Both kinds of pulse are clean at the spacing 0.37, about five writes in the block at once. One-signed pulses never lose a target, as they cannot, but at 0.13 they write 3 % of the block by mistake and at 0.05 nearly half of it: with nothing to cancel them the pulses simply pile up (at 0.05 two or three are passing any point at any moment, by our count, and seven at once is then common; this is plain crowding more than the meeting of four spheres we had in mind). Two-signed pulses leave an eighth to a twentieth as many strays, but lose 2, 3 and 4 of the twelve targets at 0.13, 0.05 and 0.02; we had predicted losses only from 0.05. So the block gives the same answer as the plate (H110): a handful of writes at once, not a dense stream, and the kind of pulse only chooses which way it fails.

Repeated afterwards with three other random sets of targets and points (four sets in all), because the table above is one draw:

| eight senders, four sets | 0.37 | 0.13 | 0.05 | 0.02 |
|---|---|---|---|---|
| push only: targets written, of 12 | 12, 12, 12, 12 | 12, 12, 12, 12 | 12, 12, 12, 12 | 12, 12, 12, 12 |
| share written by mistake | 0, 0, 0, 0 | 3.1, 1.0, 0.9, 1.2 % | 45, 52, 43, 59 % | 87, 91, 84, 64 % |
| push and pull: targets written | 12, 12, 10, 12 | 10, 8, 12, 7 | 9, 9, 10, 9 | 8, 10, 10, 7 |
| share written by mistake | 0, 0, 0, 0 | 0.4, 0, 0, 0.03 % | 1.8, 1.4, 1.5, 1.1 % | 4.0, 9.6, 3.4, 0.6 % |

The one-signed pulses' numbers repeat. The two-signed pulses' do not quite: in one set of the four they lose two targets already at 0.37, so "clean at 0.37 with either kind" holds for one-signed pulses in all four sets and for two-signed in three. For the aluminium block of H98 the spacing 0.37 is one write each 12 µs, 85 000 a second (our arithmetic; 20 cm, sound at 6300 m/s from memory), against 47 000 with a quiet block for each.

## H114. The stream in the block with more senders

*Statement:* the same as H113 with 26 senders (the corners, the middles of the edges and of the faces) and the threshold at the same share, 22.75 of 26. Predictions, written before the run: the passing pulses' sum grows as the number of senders and its swings only as the square root (`swings_shrink`), so both failures shrink: one-signed pulses leave no strays at 0.13 (3 % with eight senders) and under 5 % at 0.05 (45 %); two-signed pulses write all twelve targets at 0.13 with no strays, and lose fewer than with eight senders at 0.05 and 0.02.
*Test:* `python3 analyzer/hypotheses.py stream_with_many_senders` (the same twelve targets; 954 random points).
*Result:*

| spacing between the writes | a quiet block for each | 0.37 | 0.13 | 0.05 | 0.02 |
|---|---|---|---|---|---|
| push only: targets written, of 12 | 12 | 12 | 12 | 12 | 12 |
| share of the points written by mistake | 0 | 0 | 0 | 5.2 % | 32 % |
| largest field at such a point (threshold 22.75) | 9.4 | 10.9 | 17.2 | 29.3 | 33.0 |
| push and pull: targets written | 12 | 12 | 12 | 11 | 10 |
| share of the points written by mistake | 0 | 0 | 0 | 0 | 0 |
| largest field at such a point | 7.7 | 9.0 | 12.9 | 18.5 | 20.8 |

Repeated with three other random sets of targets and points, because the table above is one draw:

| 26 senders, four sets | 0.37 | 0.13 | 0.05 | 0.02 |
|---|---|---|---|---|
| push only: targets written, of 12 | 12, 12, 12, 12 | 12, 12, 12, 12 | 12, 12, 12, 12 | 12, 12, 12, 12 |
| share written by mistake | 0, 0, 0, 0 | 0, 0, 0, 0 | 5.2, 7.3, 2.1, 4.6 % | 32, 38, 34, 30 % |
| push and pull: targets written | 12, 12, 12, 12 | 12, 11, 10, 11 | 11, 8, 10, 10 | 10, 10, 12, 9 |
| share written by mistake | 0, 0, 0, 0 | 0, 0, 0, 0 | 0, 0, 0, 0 | 0, 0, 0, 0 |

**Holds for one-signed pulses; for two-signed the first table flattered.** With 26 senders and one-signed pulses the spacing 0.13 is clean in all four sets: every target written and nothing else, about thirteen writes in the block at once; at 0.05 two to seven per cent of the block is written by mistake (under 5 % was predicted; two sets of four are over). With two-signed pulses there is no stray writing at any spacing in any set, but the passing pulses still cancel a target now and then: 44 of 48 written at 0.13, where we had predicted all, and the first set alone had agreed with us. So in the block the better pulse is the one-signed one, which the plate could not use (H111). These are four sets of twelve targets and a thousand points, and only the writing: no storing material, no reading, no errors in timing, no echoes from the block's faces (H98 found echoes under 30 % harmless for single writes; with a stream they are untested). For the aluminium block of H98 the spacing 0.13 would be a write each 4.1 µs, 240 000 a second (our arithmetic; sound speed from memory), a thousand million cells in a little over an hour. Whether a sender in a solid can push without pulling (a net displacement left behind) is a question about the sender that the model does not ask.

Added after H115, which found the threshold's share to matter: the same 26 senders and two-signed pulses with the threshold at 0.6 of the sum (15.6) in place of 0.875, three sets of targets and some 285 points. Predicted before the run: no target lost at 0.13 and 0.05, and no strays at 0.13.

| 26 senders, two-signed pulses, three sets | 0.13 | 0.05 | 0.02 |
|---|---|---|---|
| threshold at 0.875: targets written, of 12 | 12, 11, 10 | 11, 8, 10 | 10, 10, 12 |
| threshold at 0.6: targets written | 12, 12, 12 | 12, 12, 12 | 12, 12, 12 |
| threshold at 0.6: share of the points written by mistake | 0, 0, 0 | 1.8, 0.35, 0 % | 0.35, 1.4, 0 % |

Holds: with the lower threshold no target is lost at any spacing, the spacing 0.13 is clean in all three sets, and from 0.05 down a point in a hundred or so is written by mistake. So with 26 senders either kind of pulse gives about thirteen clean writes at once, the two-signed one once its threshold is moved towards the middle.

## H115. Senders like an array

*Statement:* the user's question: must the block be quiet between the writes, or can many more senders, as in an array of aerials, wash the disturbance out? The block of H113 with 98 senders (the points of a 5 × 5 × 5 lattice that lie on the faces), the threshold at the same share (85.75 of 98), a burst of twelve writes. Predictions, written before the run: one-signed pulses leave no strays at 0.05 (2 to 7 % with 26 senders) and a few per cent at most at 0.02 (30 to 38 %); two-signed pulses write all twelve at 0.13 and lose at most one at 0.05.
*Test:* `python3 analyzer/hypotheses.py senders_like_an_array` (two random sets of twelve targets and some 285 points; only the writing).
*Result* (the two sets):

| spacing between the writes | 0.13 | 0.05 | 0.02 | 0.01 |
|---|---|---|---|---|
| push only: targets written, of 12 | 12, 12 | 12, 12 | 12, 12 | 12, 12 |
| share of the points written by mistake | 0, 0 | 0, 0.35 % | 13, 9 % | 17, 13 % |
| largest field at such a point (threshold 85.75) | 58, 50 | 76, 87 | 103, 105 | 107, 103 |
| push and pull: targets written | 12, 12 | 12, 12 | 12, 12 | 12, 12 |
| share of the points written by mistake | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| largest field at such a point | 27, 25 | 34, 42 | 33, 35 | 40, 35 |

**Holds for two-signed pulses, and better than predicted; for one-signed pulses the prediction at 0.02 was too hopeful.** With 98 senders and pulses that swing both ways, twelve writes one pulse length apart (0.01) are all written and nothing else is, in both sets, and the largest field anywhere else is under half the threshold. The block does not have to be quiet: the passing pulses swing both ways and average out among many senders, as noise does in an array, their sum growing as the square root of their number while the target's grows as the number (`swings_shrink`). One-signed pulses cannot do this, since their passers-by all add: 9 to 13 % of the block is written by mistake at 0.02. So the better pulse changes with the number of senders: one-signed with 26 (H114), two-signed with 98. We first wrote here an estimate that the block would stand about 55 writes at once, from the stray field alone. Tested afterwards (two-signed pulses, one pulse length apart, one set of targets, 70 to 84 points, every few arrival times only as candidate times with 80 writes):

| writes in the block at once | 40 | 80 |
|---|---|---|
| threshold at 0.875 of the sum: targets written | 34 of 40 | 57 of 80 |
| points written by mistake | 0 | 0 |
| largest field at such a point (threshold 85.75) | 48.5 | 66.8 |
| threshold at 0.6 of the sum (58.8): targets written | 40 of 40 | 79 of 80 |
| points written by mistake | 0 | 1.4 % (one point of 70) |

The estimate was wrong, and in an instructive way: with the threshold at 0.875 the stray field is still far from it at 80 writes, but the targets are lost first (6 of 40, 23 of 80). A target needs its sum to dip by only an eighth to be lost, while a stray needs seven eighths. That share was chosen for four cables, where three pulses must not write; with many senders the two margins should be nearer equal. With the threshold at 0.6 of the sum (predicted before that run: 39 or 40 of 40 written and no strays; strays with 80), forty writes one pulse length apart are all written and nothing else is; with eighty, one target is lost and one point in seventy is written by mistake. Repeated for forty writes with two other sets of targets: 34 and 35 of 40 written at the share 0.875, 40 of 40 and no strays at 0.6 in both (largest stray field 46 and 51 against the threshold 58.8). So 98 senders stand about forty writes in the block at once. For the aluminium block of H98 that is a write each 0.8 µs on average (the block is crossed in some 32 µs), rather more than a million a second (our arithmetic; sound speed from memory). Errors in timing, tried last (forty writes at once, the threshold at 0.6, every pulse sent early or late by a random amount; predicted before the run: 40 of 40 at 0.2 and 0.5 pulse lengths, most lost at 1.0):

| timing error of each pulse (pulse lengths, rms) | 0 | 0.2 | 0.5 | 1.0 |
|---|---|---|---|---|
| targets written, of 40 | 40 | 39 | 36 | 12 |
| points written by mistake | 0 | 0 | 0 | 0 |

The prediction was too hopeful: one target in forty is lost at 0.2 and four at 0.5. A timing error lowers the target's own sum (to about three quarters at 0.5, by our estimate), and the passing pulses then need a smaller dip to take it under. Nothing is written by mistake at any error. Two other sets of targets gave 40 and 40 of 40 at 0.2, and 39 and 37 at 0.5; so over the three sets 119 of 120 targets are written at 0.2 and 112 of 120 at 0.5.

A lasting stream, tried last of all: 160 writes at the spacing 0.03, about 57 in the block at once, the threshold at 0.6 (predicted before the run: at most 2 of 160 lost and at most one point written by mistake). Result: 160 of 160 written and none of 52 points written by mistake, the largest field at such a point 44.7 against the threshold 58.8. With so many pulses only every seventh arrival time was tried as a candidate time at each point, so the largest stray field may be somewhat understated; no errors in timing. A second set of targets gave the same: 160 of 160, none of 49 points written by mistake, largest stray field 39.2.

Not in the model: the storing material, the reading, echoes from the faces (taken up in H116), and whether the storing material can tell 0.6 of the sum from the passing swings as sharply as assumed.

*Correction from H126:* the stray counts above were taken at some 86 other points. With 400 and 2000 places the worst stray passes the threshold when forty writes are in flight at once (about one place in a thousand written by mistake), and stays at 0.8 of it with twenty. The supported figure for 98 senders is about twenty writes at once.

## H116. Echoes in the stream

*Statement:* the stream of H115 (98 senders, two-signed pulses, the threshold at 0.6 of the sum) with echoes from the block's faces. To first order the echo of a sender from a face is the wave of the sender's mirror image in that face (`mirror_twice`), r times as strong; a sender lying in a face has no separate echo from it. Echoes of echoes are left out. Predictions, written before the run: the echoes are more passers-by, four to five for each pulse, each r times as strong and from farther off. With r = 0.1 and 0.3 nothing changes (40 of 40, or 39, and no strays); with r = 1, faces that send everything back, a few targets of the forty are lost and some points are written by mistake.
*Test:* `python3 analyzer/hypotheses.py echoes_in_the_stream`.
*Result:*

| forty writes one pulse length apart; the faces send back | 0 | 0.1 | 0.3 | 1.0 |
|---|---|---|---|---|
| targets written, of 40 | 40 | 40 | 40 | 40 |
| points written by mistake, of 84 | 0 | 0 | 0 | 0 |
| largest field at such a point (threshold 58.8) | 48.5 | 48.1 | 47.3 | 49.8 |

No effect at all, even with r = 1, against the prediction. Before believing it we computed one case again with separate code written with plain loops (26 senders, twelve writes, r = 0 and 1): the same numbers to the last digit (18.52 and 17.68), so the echoes are in the sum as meant. The reason is in the trial, not in the block: the forty writes are a burst 0.4 long, and an echo's path is 0.3 to 1.5 longer than the pulse's, so most echoes reach a place after the burst has passed. The fair trial is a lasting stream. Predicted before that run: with r = 0.3 at most 2 of 160 targets lost and no strays; with r = 1 between 2 and 10 lost and a few points written by mistake.

| a lasting stream, 160 writes at the spacing 0.03; the faces send back | 0 (H115) | 0.3 | 1.0 |
|---|---|---|---|
| targets written, of 160 | 160 | 160 | 158 |
| points written by mistake, of 52 | 0 | 0 | 0 |
| largest field at such a point (threshold 58.8) | 44.7 | 44.5 | 55.6 |

**Holds, and for full echo better than predicted.** Faces that send back 0.3 of a pulse change nothing; faces that send back everything cost two targets in 160 and bring the stray field close to the threshold without passing it at the points tried. With many senders the echoes are only more passers-by, and they average out with the rest. The limits of the trial: first echoes only (with r = 1 the echoes of echoes never die, so that column understates; with r = 0.3 the next order is 0.09), one set of targets, some fifty points, every few arrival times only as candidate times.

## H117. The threshold's share in the plate

*Statement:* in the block a threshold at 0.6 of the sum in place of 0.875 kept passing pulses from emptying a write (H114, H115). The plate of H110 with 8 and 12 cables, the stream at the spacing 0.13 where one written cell in seven was emptied, now with the writing threshold at 0.6 of the sum (reading at 0.5 of the strength, on a quiet plate). Predictions, written before the run: on a quiet plate every cell is right with either share; in the stream at 0.13 no written cell is emptied at the share 0.6, but stray charge appears outside the cells, more with 8 cables than with 12, because in a plate a pulse is larger nearer its cable and a threshold of 4.8 is within reach of three or four strong pulses.
*Test:* `python3 analyzer/hypotheses.py plate_threshold_share` (three bit patterns; sizes for each cable and cell).
*Result* (the three patterns; on a quiet plate all 16 cells are right in every case):

| the stream at 0.13 | 8 cables, share 0.875 | 8 cables, share 0.6 | 12 cables, share 0.875 | 12 cables, share 0.6 |
|---|---|---|---|---|
| cells with the right charge, of 16 | 15, 15, 15 | 11, 10, 8 | 15, 13, 14 | 15, 16, 16 |
| least charge in a written cell (quiet plate = 1) | 0, 0, 0 | 0.62, 0.58, 0.31 | 0, 0, 0 | 0.43, 0.20, 0.18 |
| charge outside the cells, in cells' charges | 0, 0.9, 0.1 | 6.1, 5.6, 2.4 | 0, 0, 0 | 0.5, 0.03, 0.1 |
| bits read right afterwards, of 16 | 15, 14, 14 | 16, 15, 15 | 15, 13, 14 | 16, 16, 16 |

**Holds.** At the share 0.6 no written cell is emptied, with 8 cables or 12, in any pattern. With 12 cables that is a clear gain: 47 of 48 cells right against 42, and every bit read right. With 8 cables the stray charge that comes with the lower threshold spoils more than is saved (29 of 48 cells right against 45). The plate needs a dozen cables before the lower threshold pays; the block, where a pulse falls off faster with distance but there are many more senders, paid at once.

## H118. Reading in a stream

*Statement:* the block of H115 (98 senders on the faces, two-signed pulses). Of n cells in the middle half a random half hold charge. The cells are read one pulse length apart: for each cell in turn all senders send a pulse of 0.4 of the writing strength, timed to meet at it (sum there 39.2; the writing threshold is 58.8). A cell that holds charge answers whenever the field at it is beyond the answering threshold 23.5 (0.6 of the reading sum; `levels_in_order`), by sending out the part of the field that is beyond it. Every sender records what reaches it. The answer of cell k is looked for in the recordings as the senders would have heard it: sender j's recording at the time the reading met at k plus the travel time from k to j, times that distance, summed over the senders (the array listening the way it sends). A full answer is 98 × (39.2 − 23.5); the bit is read as 1 above half of that. Left out: the answering waves' own effect on other cells, and the storing material's inner time. Predictions, written before the run: with 12 cells read in a burst all are read right and the reading writes nothing (the field stays under 58.8 at every cell); with 40 cells at most two are misread and nothing is written; the answers of other cells, which reach the senders out of step, add to the sum as the square root of the number of senders and stay well under half a full answer.
*Test:* `python3 analyzer/hypotheses.py reading_in_a_stream` (three random sets for each number of cells).
*Result* (the three sets):

| cells read in the stream | 12 | 40 | 80 |
|---|---|---|---|
| bits read right | 12, 12, 12 | 40, 40, 39 | 80, 77, 74 |
| least answer from a cell with charge (full answer = 1) | 0.99, 1.04, 0.70 | 0.83, 0.50, 0.47 | 0.61, 0.17, 0.27 |
| greatest from a cell without | 0.17, 0.08, 0.11 | 0.23, 0.24, 0.25 | 0.44, 0.44, 0.37 |
| greatest field at any cell (writing threshold 58.8) | 48.7, 43.0, 44.5 | 50.0, 53.1, 54.7 | 53.6, 53.8, 57.4 |
| cells answering at a wrong moment | 0, 0, 0 | 0, 0, 1 | 3, 2, 8 |

**Holds.** Twelve cells one pulse length apart are read right in all three sets, forty with one misreading in 120, and the reading field stays under the writing threshold throughout (though passing pulses lift it from 39 to as much as 55 at forty cells, and to 57.4, just under, at eighty). The other cells' answers come to a quarter of a full answer at forty cells: under half, not well under. At eighty cells the margins are gone: answers from cells with charge fall to a fifth, and up to eight cells answer at moments not their own. So the reading stands about as many at once as the writing (forty, H115), and for the same reason. The three levels (answering, reading sum, writing) share the room that the writing alone had, which is why the margins are thinner here.

## H119. A magnetic grain as the storing element

*Statement:* the user's question: can magnetism or the electrons' spin be the storing material that the plate and the block assume? A magnetic grain as one arrow m of fixed length with an easy axis (energy −m_z²/2 in units of the anisotropy field H_k), moving by the equation of motion of a magnetization: it turns about the field it feels, and friction (α) lets it sink towards that field. Time in units of 1/(γH_k). Predictions, written before the run. (a) A field raised slowly at the angle ψ to the easy axis, against m, turns it over at `h = (cos^(2/3)ψ + sin^(2/3)ψ)^(−3/2)` (the known curve of Stoner and Wohlfarth, from memory; 0.5 at 45°), within 2 %. (b) Coincidence, as in the core memories: at 45°, slow pulses of 0.35 each: one alone leaves m where it was; two together turn it over and it stays (`half_select`); the same two one after the other do nothing. (c) The pulse's length, at the amplitude 0.7 and 45°, friction 0.1: one-signed pulses do not turn it for lengths up to 0.5, do for 30 and 100, and between them possibly irregularly (the arrow circles, and where it is when the pulse ends decides; known as precessional switching, from memory); two-signed pulses (a pull and then a push of the same size) do nothing when short (H106), and when long the last half decides, whatever the state before. (d) A single free spin (no easy axis, no friction) turns by the pulse's area, so there is no threshold, and two quarter-turn pulses make a half turn whenever they come (`two_quarter_turns`).
*Test:* `python3 analyzer/hypotheses.py magnet_as_the_element`.
*Result:*

| (a) ψ (degrees) | 10 | 20 | 30 | 45 | 60 | 75 |
|---|---|---|---|---|---|---|
| field at which m goes over (steps of 0.005) | 0.675 | 0.575 | 0.525 | 0.505 | 0.525 | 0.620 |
| the curve | 0.6738 | 0.5736 | 0.5240 | 0.5000 | 0.5240 | 0.6147 |

(b) One pulse of 0.35 alone: m_z dips to +0.942 and ends at +1.000. Two together: ends at −1.000. The two, one after the other: dips to +0.942 twice, ends at +1.000.

| (c) pulse length | 0.1 to 1.0 | 2 | 3 | 5 | 10, 30, 100 |
|---|---|---|---|---|---|
| one-signed, from up: m_z at the end | +1 | −1 | −1 | −1 | −1 |
| pull, then push against up: from up | +1 | −1 | −1 | −1 | −1 |
| the same, from down | −1 | +1 | −1 | +1 | −1 |
| the other way round: from up | +1 | −1 | +1 | −1 | +1 |
| the same, from down | −1 | +1 | +1 | +1 | +1 |

(d) A free spin: a pulse of a quarter turn's area leaves m_z = −0.001; the same area at half the size for twice the time, 0.000; two such pulses together, −1.000; the second fifty time units after the first, −1.000; the same area at a hundredth of the size, −1.000.

**Holds.** (a) to 1 % (the step of the scan). (b) exactly as in a core memory: the grain is unmoved by one pulse, turned by two that coincide, unmoved by the same two apart, and it stays turned. (c) Pulses up to the length 1 never turn the grain, at this amplitude, in any of the five cases; one-signed pulses turn it from the length 2 with nothing irregular at the lengths tried (we had allowed for it); with two-signed pulses the outcome at the lengths 2 to 5 depends on the length and on the state before (the irregularity we expected, here), and from 10 up the last half decides: the grain ends against the last push whatever it was. (d) The free spin has no threshold and no need of coincidence: any two pulses that cross it add, whenever they come, so with single spins every place on both pulses' paths would be turned, not only where they meet.

So a magnetic material is what the scheme assumed, and a single spin is not; the difference is the easy axis, which the spins of a magnet make for each other. The condition is the length of the pulse: ten units of the grain's own time, which is 5.7 ns, 0.57 ns and 57 ps for anisotropy fields of 0.01, 0.1 and 1 tesla (γ from CODATA). A pulse that long is 170, 17 and 1.7 cm long as light, so with light or radio waves in a plate of 10 cm the cells would be as large as the plate; as sound at 6000 m/s (from memory) it is 34, 3.4 and 0.34 micrometres. Sound does not carry a magnetic field, though: it would have to act through the strain's effect on the easy axis, which lowers the barrier and does not push; that is taken up in H120. What the model also leaves out: heat (a small grain turns by itself in time), the grain's inner structure (walls between regions), and the neighbours' fields.

## H120. Sound chooses the place, a steady field the direction

*Statement:* sound carries no magnetic field, but a strain along a grain's easy axis changes how strongly the axis holds (energy −(1 − e(t))·m_z²/2, e the strain's effect; magnetostriction). Lowering the hold does not push the arrow either way, so it cannot write by itself; with a steady field of 0.3 at 45° over the whole block, below the grain's threshold 0.5, the arrow goes over where the hold is lowered enough: the threshold is 0.5·(1 − e), under 0.3 when e is over 0.4 (`barrier_lowered`). This is the scheme of heat-assisted magnetic recording with sound in the place of heat (from memory). Predictions, written before the run: (a) the steady field alone does nothing; (b) slow strain pulses of e = 0.25 each: one does nothing, two together turn the grain and it stays, the two apart do nothing; (c) without the steady field no strain turns it, however strong; (d) with the field on, the grain turns from e = 0.42 up and not at 0.38 or below; (e) the steady field's direction decides what is written: with the field the other way a grain that is down goes up, and a field that favours the present state changes nothing; (f) strain pulses that swing both ways (a squeeze and then a stretch, e = ±0.5) turn the grain when each half lasts 10 units or more, not when 1 or less.
*Test:* `python3 analyzer/hypotheses.py sound_and_a_bias_field` (the equation of motion of H119, friction 0.1).
*Result:*

| | m_z at the end |
|---|---|
| (a) the steady field alone | +0.962 |
| (b) field and one strain pulse of 0.25 | +0.962 |
| field and two together (0.5) | −0.985 |
| field and the two, one after the other | +0.962 |
| (c) no field, strain 0.5 | +1.000 |
| no field, strain 0.9 | +1.000 |
| (e) grain down, field the other way, strain 0.5 | +0.985 |
| grain down, field as before (favours down), strain 0.5 | −0.985 |

(d) The strain's size with the field on: +0.96 at 0.30, 0.35 and 0.38; −0.98 at 0.42, 0.45 and 0.50. (f) Squeeze and stretch, ±0.5, length of each half 0.3, 1, 3, 10, 30: +0.96, +0.96, +0.96, −0.98, −0.98, and the same with the stretch first.

**Holds, every part.** (The ±0.96 and ±0.98 are the arrow leaning in the steady field; it is on its own side of the hump.) Sound alone cannot write and the field alone cannot write; together they write where the sound pulses meet, in the direction the field says, and the grain stays. Against the direct field of H119 this has two gains: the pulses can be sound, whose length for ten time units is micrometres and not centimetres, and with pulses that swing both ways the order of squeeze and stretch does not matter, since only the lowering half acts and the field gives the direction. What it asks of the material: a strain effect of 0.4 on the hold where the pulses meet. For strongly magnetostrictive alloys the stress needed is of the order of 100 MPa by our rough figure (anisotropy from stress 3/2·λ·σ with λ of 10⁻³, from memory), which is a very strong sound pulse; this is the weak point and is not tested here. (H130 puts numbers on it with looked-up values: 18 MPa for Terfenol-D at an anisotropy field of 0.1 T, 120 MPa for Galfenol.) Also left out: heat, neighbours' fields, and whether the strain where pulses meet in a real grain is along the easy axis.

## H121. Magnetic grains in the stream

*Statement:* the block of H115 (98 senders on the faces, sound pulses that swing both ways, writes one pulse length apart) with the storing material of H120 at every place: a magnetic grain whose hold on its easy axis is lowered by the strain, in a steady field of 0.3 at 45°. The strain's effect is scaled so that the full sum at a target lowers the hold by 0.4/0.6 = 0.667: the grain's threshold (0.4, H120) is then at 0.6 of the sum (`threshold_at_share`), the share of H115. Grains at the targets and at random other points follow the equation of motion through the whole stream. The pulse's width is 10 or 30 of the grain's time units. Predictions, written before the run: a single write on a quiet block turns its target at both widths; in the stream of forty, with the width 30 the grains do what the ideal threshold of H115 did (40 of 40 turned, none of the other points); with the width 10 a grain is above its threshold for only a few of its own time units, so some targets are not turned (at least 30 of 40 are), and no other point is.
*Test:* `python3 analyzer/hypotheses.py grains_in_the_stream` (two sets of targets, 86 other points in each).
*Result:* a single write: the target turned and no other point, at both widths, in both sets. The stream of forty: 40 of 40 targets turned and none of the 86 other points, at the width 10 and at 30, in both sets; the ideal threshold says the same for every grain.

**Holds, and at the width 10 better than predicted** (no target missed). (H126 qualifies "none of the other points": that is 86 points; with 2000 places and forty writes at once about one in a thousand passes the threshold.) The storing material and the stream fit together: grains that are real in the sense of H119 and H120 are written forty at once, one pulse length apart, by sound from 98 senders with a weak steady field over the block. For an anisotropy field of 0.1 tesla the width 10 is 0.57 ns, so the forty writes take 23 ns, and a pulse is 3.4 micrometres long as sound at 6000 m/s (from memory). What is still assumed or left out: the strain effect of 0.667 where the pulses meet (very strong sound; H120), echoes with real grains (H116 had the ideal threshold), heat, the grains' fields on each other, and the reading (H118 had an ideal answering threshold; a turned grain must answer differently from an unturned one, and how is not modelled).

## H122. What sets 0.4842

*Statement:* open since H1 and H6. The energies of H₂⁺, D₂⁺ and the muonic ions, less "nuclei at rest, then vibration on our own curve", came to c·m/M with c = 0.4842 − 0.2650·√(m/M) (H6); the limit is close to ½, the recoil of one nucleus under the light particle, but below it. Claim: it is the energy of the nuclei's motion that the light particle's cloud must follow, taken at the bond length. With the light particle's place counted from the midpoint of the nuclei, the kinetic energy left out by "nuclei at rest" is, to first order in m/M, `(m/M)·[⟨−∇_R²⟩ + ¼⟨−∇_r²⟩]`: the change of the cloud as the nuclei move apart and as their axis turns, and the midpoint's own motion. For two far-apart nuclei the cloud sits on one of them and both terms are ¼, together the ½ of an atom (`cloud_dragged_all_the_way`). At the bond length the cloud is shared and need not be dragged all the way. Prediction, written before the run: at R = 2.0 the bracket is between 0.479 and 0.489 (0.4842 within 1 %), and it tends to 0.5 at large R.
*Test:* `python3 analyzer/hypotheses.py adiabatic_coefficient` (the cloud as a sum of round Gaussians on the axis, on the nuclei and at fixed fractions of the distance, all integrals in closed form; `⟨−∇_R²⟩` from how little the cloud at R − d overlaps the cloud at R + d, and the cloud turned a small angle; 61 functions, then 79 for the second part).
*Result:*

| R | energy | cloud changing with R | cloud turning with the axis | ¼⟨−∇_r²⟩ = T/2 | the bracket |
|---|---|---|---|---|---|
| 1.0 | −0.4517612 | 0.1333 | 0.0486 | 0.4863 | 0.6682 |
| 1.5 | −0.5823147 | 0.1153 | 0.0616 | 0.3685 | 0.5454 |
| 1.997 | −0.6026309 | 0.1031 | 0.0717 | 0.3013 | 0.4761 |
| 2.0 | −0.6026305 | 0.1030 | 0.0717 | 0.3010 | 0.4758 |
| 2.5 | −0.5938212 | 0.0961 | 0.0811 | 0.2610 | 0.4382 |
| 4.0 | −0.5460827 | 0.0927 | 0.1096 | 0.2191 | 0.4213 |
| 10.0 | −0.5005762 | 0.0853 | 0.1641 | 0.2483 | 0.4976 |
| 20.0 | −0.5000118 | 0.0834 | 0.1662 | 0.2500 | 0.4996 |

(The bracket at R = 2.0 is 0.47580, 0.47581 and 0.47579 with other steps in R and angle, and 0.47582 with the larger set of Gaussians, whose energy at R = 2.0 is −0.6026333; from memory the exact value is −0.6026342.)

The limit 0.5 is met (0.4996 at R = 20), but at the bond length the bracket is 0.476, not 0.484: 1.7 % below, outside the prediction. So either the claim was wrong or the 0.4842 was. The 0.4842 was a line in √(m/M) through three muonic ions carried a long way to m/M = 0; the claim can be tested with no fit at all, since to first order the energy is "nuclei at rest, then vibration" plus m/M times the bracket averaged over the vibration. Predicted before that second run: with the larger set of Gaussians the published energies of H₂⁺ and D₂⁺ are met within 2 micro-units, and the ratios (published − at rest)·M/m equal the averaged bracket within 0.005 for H₂⁺ and D₂⁺ and within 0.02 for the muonic ions.

| | M/m | (published − at rest)·M/m | the bracket averaged over the vibration | published − (at rest + average·m/M), micro-units |
|---|---|---|---|---|
| ppμ | 8.88 | 0.3953 | 0.4487 | −6015 |
| ddμ | 17.75 | 0.4215 | 0.4518 | −1707 |
| ttμ | 26.59 | 0.4327 | 0.4545 | −823 |
| H₂⁺ | 1836 | 0.4699 | 0.4727 | −1.54 |
| D₂⁺ | 3670 | 0.4696 | 0.4737 | −1.11 |

**The claim holds; the number 0.4842 does not.** With nothing fitted, the curve, its vibration and the averaged bracket give the published energies of H₂⁺ and D₂⁺ to 1.5 and 1.1 micro-units, of which about 0.9 is what our curve still lacks if the remembered exact value is right. The coefficient for H₂⁺ is 0.470 measured and 0.473 computed, and its limit for heavy nuclei is the bracket at the bond length, 0.476: three fifths of it the midpoint's motion (half the cloud's kinetic energy, 0.301), the rest the cloud's stretching (0.103) and turning (0.072) as the nuclei move. The line of H6 fits the three muonic ions, but their shortfall from the averaged bracket (0.053, 0.030, 0.022; we had predicted at most 0.02) is the next order in m/M, which is large for them and does not continue as a √ term to zero (H133 qualifies this: most of it is the reduced mass, and what is left after that does go as √(m/M)·(m/M), with a coefficient five times smaller than H6's); carried to H₂⁺ the line was 0.008 too high, which is why it placed our old curve's lowest point 3 micro-units too low. H1's own figure for the heavy pair, 0.471, was nearer. The curve's lowest point with the larger basis is −0.6026337 at R = 1.9972. Not done: the second order for the muonic ions.

## H123. Reading the grains

*Statement:* in the steady field of H120 a grain that stands against the field (not written, "up") is nearer its threshold than one that stands with it (written, "down"), so a strain pulse too weak to turn anything makes the up grain lean much further. The lean changes m_z², and by the same coupling that lets strain act on the grain, a change of m_z² strains the material: the grain answers with sound, and the array listens the way it sends (H118). The reading stream is the stream of H121 at reduced strength: the full sum lowers the hold by 0.2 or 0.3 (the threshold is 0.4). Forty cells with random bits, 86 other points (all up), pulses 10 of the grain's time units wide, reads one pulse length apart. Predictions, written before the run: (a) one grain on a quiet block: the dip of m_z² of an up grain is 4 to 8 times that of a down grain at the strength 0.3 and 2 to 4 times at 0.2, and both grains are back in their state afterwards; (b) the stream of forty reads at 0.3: at least 36 of 40 bits read right, and at most 2 up grains turned by the reading itself; at 0.2: no grain turned, and at least 30 of 40 right.
*Test:* `python3 analyzer/hypotheses.py reading_the_grains` (three sets of cells and bits).
*Result:* (a) one grain on a quiet block:

| strength | dip of m_z², up grain | down grain | ratio | m_z afterwards |
|---|---|---|---|---|
| 0.2 | −0.0720 | −0.0135 | 5.3 | +0.962, −0.985 |
| 0.3 | −0.1775 | −0.0239 | 7.4 | +0.962, −0.985 |
| 0.35 | −0.2844 | −0.0307 | 9.3 | +0.962, −0.985 |

(b) the stream of forty reads:

| strength | set | bits right by the lowest level | bits right by the fit to the quiet answer | up cells' shares | down cells' shares | the line | largest lowering of the hold at a cell | grains turned |
|---|---|---|---|---|---|---|---|---|
| 0.2 | 1 | 24 of 40 | 40 of 40 | 0.78 to 1.81 | 0.04 to 0.54 | 0.606 | 0.264 | 0 |
| 0.2 | 2 | 27 | 40 | 0.68 to 1.64 | 0.10 to 0.45 | 0.606 | 0.279 | 0 |
| 0.2 | 3 | 21 | 38 | 0.27 to 1.50 | 0.11 to 0.58 | 0.606 | 0.258 | 0 |
| 0.3 | 1 | 29 | 40 | 0.59 to 2.23 | −0.02 to 0.39 | 0.576 | 0.395 | 0 |
| 0.3 | 2 | 20 | 39 | 0.55 to 2.05 | 0.06 to 0.34 | 0.576 | 0.419 | 0 |
| 0.3 | 3 | 23 | 38 | 0.22 to 2.10 | 0.05 to 0.43 | 0.576 | 0.387 | 0 |

**(a) holds** (the ratio at 0.2 is 5.3, larger than the 2 to 4 predicted): a read leaves both grains as they were and tells them apart by a factor of five to nine (`answers_apart`). **(b) as first run is refuted:** taking the lowest level of the heard signal, the stream read 20 to 29 of 40, no better than guessing. The cause was looked for before anything was written: each cell's own grain answered rightly (39 and 40 of 40 by its own dip alone), but the dips of all the other grains are of one sign and last longer than a pulse, and at the listener they pile up into a slowly changing level as large as the dip looked for (with reads ten pulse lengths apart the level was +0.14 to +0.21 against a dip of −0.18). The fault was in my listener. A small sender's sound carries no level in any case (H124), so the listener must go by shape: the heard signal around each cell's moment is fitted with the quiet up grain's answer plus a level and a slope, and the bit is read from how much of the quiet answer is there, with the line halfway between the quiet up grain's 1 and the quiet down grain's share. So heard, the stream reads 40, 39, 38 of 40 at the strength 0.3 and 40, 40, 38 at 0.2 (the third set was drawn after the listener was fixed). No grain was turned by reading in any run, though at the strength 0.3 the passing pulses lifted the lowering at a cell to 0.39 to 0.42, at the threshold 0.4: the strength 0.3 is at the edge, and 0.2 reads as well. Not perfect: one or two bits in forty are still misread in two of three sets (a cell's answer in the stream is 0.2 to 2.2 times its quiet answer, since the passing pulses change the strain at its moment and the grain's answer is not proportional to it). Left out: the answers' effect on other grains, many grains to a cell, heat, and a block with far more unwritten grains than the 86 other points here, all of which answer a little.

## H124. Push without pull

*Statement:* open in the queue since H113: the one-signed pulses that kept a stream clean with few senders need a sender that pushes without pulling. A sender is a ball of radius a whose surface moves in and out; outside it the pressure is g(t − (r − a))/r (speed of sound 1, density 1). Claim: for every motion that ends at rest the pressure far away adds up to nothing over time, push and pull of equal area, whatever the size of the ball (`pull_equals_push`); so no sender pushes without pulling. What a sender can do is spread the pull thin: the surface condition gives g′ + g/a = a·u′(t), u the surface's speed, so a ball much larger than the pulse length, pushed out and left out, sends a push shaped like u and a pull that lasts the time a, the time sound takes to cross it: weaker than the push by about (pulse length)/a. Predictions, written before the run, for balls of radius 0.2, 1, 5 and 25 pulse lengths and the motions "out and stay" and "out and back": the time sum of the far pressure is under 1 % of the time sum of its size in every case; the largest pull against the largest push is over 0.9 for the ball of 0.2 and under 0.1 for the ball of 25 with "out and stay", and over 0.5 at every size with "out and back".
*Test:* `python3 analyzer/hypotheses.py push_without_pull` (the wave equation stepped outward from the moving surface on a grid, compared with the solution of the surface equation).
*Result:*

| ball's radius (pulse lengths) | motion | time sum of the pressure / time sum of its size | largest pull / largest push | grid against the surface equation |
|---|---|---|---|---|
| 0.2 | out and stay | −0.0000 | 0.991 | 0.0000 |
| 0.2 | out and back | −0.0000 | 2.221 | 0.0001 |
| 1 | out and stay | −0.0000 | 0.797 | 0.0001 |
| 1 | out and back | −0.0000 | 1.904 | 0.0002 |
| 5 | out and stay | −0.0000 | 0.340 | 0.0001 |
| 5 | out and back | −0.0000 | 1.328 | 0.0002 |
| 25 | out and stay | −0.0000 | 0.090 | 0.0001 |
| 25 | out and back | −0.0002 | 1.077 | 0.0001 |

**Holds, every part.** No sender that comes to rest pushes without pulling: the areas are equal in all eight cases. A small sender's pulse is the rate of change of its surface's speed (pull as large as push); a sender 25 pulse lengths across, pushed out and left there, sends a push with a pull eleven times weaker and spread over 25 pulse lengths. Such a sender must be reset slowly before its next pulse, and for pulses of micrometres it is a flat transducer face, which is the ordinary case. What this means for the stream: the clean one-signed streams of H113 and H114 assumed a pulse no real sender gives; the nearest real pulse has a long weak pull, and in a lasting stream the pulls of all earlier pulses add to a steady pull equal to the mean push, so the mean field is zero, as with pulses that swing both ways. The scheme that needs no such sender is the one that worked: many senders, pulses that swing both ways, and the threshold near 0.6 of the sum (H114, H115, H121). A stream with strong-push, weak-pull pulses was not run.

## H125. The grains and heat

*Statement:* H119 to H123 left heat out. A grain that stands against the steady field of 0.3 is held by a lower hump than the 0.5 of a grain in no field (energies in units of the grain's anisotropy field times its moment, 2KV), and heat takes it over the hump at the rate f0·exp(−hump/ε), ε the heat energy kT in the same unit. Reading and the strays of writing lower the hump further for the length of a pulse. Predictions, written before the run: (1) the hump of the grain against the field is between 0.11 and 0.14 (the rule 0.5·(1 − h/threshold)^1.5 gives 0.126; rule from memory), and that of the grain with the field is over 0.7; (2) our noise is right: in no field the mean of m_z² at ε = 0.1 is within 1 % of the Boltzmann value; (3) grains against the field cross at rates that follow exp(−hump/ε) for hump/ε from 3 to 6 (slope between −0.85 and −1.15), with f0 between 0.01 and 1 per time unit; (4) what follows, with f0 from (3): ten years' keeping needs hump/ε near 40, a grain of about 25 nm for an anisotropy field of 0.1 tesla and a magnetisation of 1 tesla (typical values, from memory); for that grain a read at strength 0.3 turns of the order of one grain in a thousand, and the worst stray of a write (hold lowered by 0.37) turns more than one in ten; a grain of 60 nm brings both under one in a million.
*Test:* `python3 analyzer/hypotheses.py grains_and_heat` (the hump from the energy in the plane of axis and field; the equation of motion of H119 with a random field of strength √(2αε/dt), 3000 grains, checked against the Boltzmann distribution; constants from CODATA).
*Result:* (1) the hump:

| hold | grain against the field | the rule | grain with the field |
|---|---|---|---|
| 1.00 (at rest) | 0.1331 | 0.1265 | 0.5472 |
| 0.80 (a read at 0.2) | 0.0533 | 0.0500 | 0.4610 |
| 0.70 (a read at 0.3) | 0.0203 | 0.0189 | 0.4219 |
| 0.63 (the worst stray of a write) | 0.0035 | 0.0033 | 0.3980 |

(2) Mean of m_z² in no field at ε = 0.1: 0.7647, Boltzmann 0.7643. (3) Crossing by heat, 3000 grains against the field:

| hump/ε | crossed | in the time | rate per time unit | rate / exp(−hump/ε) |
|---|---|---|---|---|
| 3 | 2073 | 300 | 0.00391 | 0.079 |
| 4 | 1861 | 600 | 0.00161 | 0.088 |
| 5 | 1633 | 1200 | 0.00065 | 0.097 |
| 6 | 1359 | 2400 | 0.00025 | 0.101 |

Slope −0.914; f0 = 0.062 per time unit, 1.09·10⁹ per second for a time unit of 56.8 ps. (4) Ten years' keeping needs hump/kT = 40.4, a grain of side 25.1 nm:

| grain's side | hump/kT at rest | years to cross at rest | chance of turning in one read at 0.2 | at 0.3 | in the worst stray of a write |
|---|---|---|---|---|---|
| 25.1 nm | 40.4 | 10 | 6·10⁻⁸ | 1.3·10⁻³ | 0.19 |
| 40 nm | 164 | 10⁵⁴ | 0 | 9·10⁻¹² | 0.008 |
| 60 nm | 553 | 10²²³ | 0 | 0 | 2.5·10⁻⁷ |
| 100 nm | 2558 | — | 0 | 0 | 0 |

**Holds, with one prediction wrong:** the grain with the field has a hump of 0.547, hardly above the 0.5 of no field, not over 0.7 (the field at 45° helps it less along the axis than it hurts across). The rest came as predicted. The steady field costs a grain against it three quarters of its hump (0.133 of 0.5), a read at 0.3 leaves 0.020 and the worst write stray 0.0035. A grain just large enough to keep for ten years would therefore lose one grain in a thousand at every read at 0.3 (one in 17 million at 0.2: another reason to read at 0.2, H123) and one in five at the worst stray of a write. The cure is size, and it is cheap: the hump over kT goes as the volume (`larger_grain`), a grain of 60 nm brings the worst case to 2.5 in ten million, and a cell half a sound pulse across (1.7 micrometres, H119) holds some 23 000 such grains. Heat does not stop the scheme; it sets the grain's size at tens of nanometres. Uncertain: the rate's prefactor grows slowly with hump/ε (0.079 to 0.101), so carrying f0 from 6 to 40 is an extrapolation; it enters through a logarithm (a factor 30 in the rate moves the ten-year grain by 3 % in size). The material's numbers are assumed, and a cell of many grains with slightly different axes and thresholds is not modelled.

## H126. Cells of many grains

*Statement:* H125 put some 23 000 grains in a cell; real grains differ in how strongly their axis holds. A grain whose hold is k (1 on average) turns in the steady field 0.3 when the strain lowers its hold to 0.6, that is by k − 0.6: 0.4 for the average grain, more for a firmer one. In the writing stream of H121 (98 senders, forty writes one pulse length apart, the full sum lowering the hold by 0.667) the lowering at a target is not exactly the full sum and at other places not nothing, so with a spread of holds some grains of a target cell stay and some grains elsewhere turn. Each grain is taken as turned when the largest lowering at its place passes its own k − 0.6 (H121: the grains follow the ideal threshold); holds are spread as a bell curve. Predictions, written before the run: the smallest of the largest lowerings at the forty targets is between 0.42 and 0.50, and the largest at 400 other places between 0.34 and 0.39 (H115: at most 0.93 of the threshold); so for a spread of 2 % the worst target cell has over 0.8 of its grains turned and the worst other place under 0.1; for 5 % over 0.65 and under 0.35; for 10 % the two are within 0.3 of each other; averaged over all cells and places, at 5 % over 0.95 of the grains in target cells turn and under 0.01 elsewhere.
*Test:* `python3 analyzer/hypotheses.py cells_of_many_grains` (three sets; 400 other places, then 2000).
*Result:*

| set | largest lowering at the targets (smallest, mean) | at 400 other places (largest, mean) | spread 2 %: worst target cell / worst other place | 5 % | 10 % | 5 %: mean over target cells / over other places |
|---|---|---|---|---|---|---|
| 1 | 0.429, 0.700 | 0.403, 0.219 | 0.924 / 0.561 | 0.716 / 0.525 | 0.613 / 0.512 | 0.9929 / 0.0063 |
| 2 | 0.424, 0.676 | 0.372, 0.212 | 0.885 / 0.082 | 0.684 / 0.289 | 0.595 / 0.390 | 0.9908 / 0.0050 |
| 3 | 0.578, 0.705 | 0.410, 0.214 | 1.000 / 0.693 | 1.000 / 0.580 | 0.963 / 0.540 | 1.0000 / 0.0041 |

The averages came as predicted: 0.99 of the grains in target cells and 0.005 of those elsewhere turn at a spread of 5 %. The worst cases did not: in two of three sets the largest lowering at an other place is past the threshold 0.4 itself (0.403, 0.410), so that place is written by mistake whatever the spread. **This corrects H115 and H121:** their "no other point turned" was a statement about 86 points; among 400 there is one. A second part, with its own prediction (forty writes at once: 1 to 3 places in a thousand past 0.4; twenty and ten: none of 2000), measured how often, with 2000 other places:

| writes at once | set | targets' largest lowering (smallest) | other places: largest | share past 0.4 | share past 0.36 | typical size of the field at a place |
|---|---|---|---|---|---|---|
| 10 | 1 | 0.617 | 0.201 | 0 | 0 | 0.035 |
| 10 | 2 | 0.617 | 0.212 | 0 | 0 | 0.037 |
| 20 | 1 | 0.619 | 0.320 | 0 | 0 | 0.050 |
| 20 | 2 | 0.533 | 0.304 | 0 | 0 | 0.052 |
| 40 | 1 | 0.429 | 0.459 | 0.0015 | 0.0086 | 0.069 |
| 40 | 2 | 0.424 | 0.392 | 0 | 0.0046 | 0.070 |

**Partly refuted.** With forty writes at once about one place in a thousand is written by mistake (3 of 2000 in one set, none in the other), and the weakest target is only just past the threshold (0.42 to 0.43 of 0.4). With twenty at once the worst of 2000 places reaches 0.32 and the weakest target 0.53 to 0.62; with ten, 0.21 and 0.62. The typical field at a place goes as the root of the number of writes in flight (0.035, 0.051, 0.069; `strays_as_root`), but the worst place lies 5.6 to 6.7 times above it, further than a bell curve would put it, so we do not extrapolate the tail: for a block of a million places, twenty at once is supported by 2000 places only. The honest figure for 98 senders is therefore about twenty writes at once, not the forty of H115; forty costs one wrong place in a thousand per stream and needs repair by coding. Cells of unlike grains do not change this: a spread of 5 % leaves the average cell 0.99 written and the average other place 0.005 disturbed.

## H127. The whole chain with grains

*Statement:* the whole chain with real grains, one step after the other in the same block: write a pattern, read it, erase it, read again. Forty cells with random bits and some 86 other points, all grains up at the start, 98 senders, pulses 10 of the grain's time units wide, everything in streams one pulse length apart. (1) Write: the steady field 0.3 on; a stream of writes (full sum lowering the hold by 0.667) at the cells whose bit is 1. (2) Read: a stream of forty reads at the strength 0.2, heard by the array listening the way it sends and read by the answer's shape (H123). (3) Erase: the steady field turned the other way, and the same stream of writes at the same cells (`there_and_back`). (4) The field back, and the forty cells read again. Predictions, written before the run: (1) every cell with bit 1 is turned and no other grain; (2) at least 38 of 40 bits are read right and no grain is turned by the reading; (3) every written cell is back up and no other grain has moved; (4) at least 38 of 40 cells are read as empty.
*Test:* `python3 analyzer/hypotheses.py whole_chain_with_grains` (every grain follows its equation of motion through all four steps; two sets).
*Result:*

| | set 1 | set 2 |
|---|---|---|
| cells to write | 17 | 23 |
| (1) turned by the writing; other cells; other points | 17; 0; 0 | 23; 0; 0 |
| (2) bits read right; grains changed by the reading | 40 of 40; 0 | 39 of 40; 0 |
| (3) cells still down after erasing; other points down | 0; 0 | 0; 0 |
| (4) cells read as empty; grains changed | 39 of 40; 0 | 37 of 40; 0 |

**Holds but for one read:** writing and erasing were without fault in both sets, no reading changed any grain, and the pattern was read 40 and 39 of 40 right; the emptied block was read as empty in 39 and 37 cells of 40, one short of the prediction in the second set. Reading is the weak link, at two or three wrong in a hundred to one in thirteen; an empty block is the hardest to read, since all forty grains answer loudly at once. It is a reading fault and not a storing fault (the grains stand as they should), so reading again, or with the reads further apart, is the plain cure and was not tried here. The chain as a whole now stands in the model with a real two-state element: sound from many senders, pulses that swing both ways, a weak steady field for the direction, grains large enough for heat (H125). Still outside it: the strength of sound needed (H120), the answers' effect on other grains, cells of many unlike grains (H126), and blocks with far more places than the 126 followed here.

## H128. How many writes at once

*Statement:* H126 found the worst stray among 2000 places past the threshold with forty writes in flight and at 0.8 of it with twenty (98 senders), and did not carry the tail further. Two questions. (a) Does twenty at once stand with ten times as many places? 98 senders, twenty writes, 20 000 other places, two sets. (b) Does the number of writes at once go as the number of senders? The typical field at a place is the root of the pulses in flight over the number of senders, so as the root of writes/senders: 218 senders (a 7 × 7 × 7 lattice on the faces) with forty writes should be as 98 senders with eighteen. Predictions, written before the run: (a) the worst of 20 000 places is between 0.32 and 0.37 and none is past 0.4; (b) with 218 senders and forty writes the typical field is 0.046 (0.069·√(98/218)), the worst of 2000 places is between 0.27 and 0.36 with none past 0.4, and the weakest target is over 0.5.
*Test:* `python3 analyzer/hypotheses.py strays_by_senders_and_places`.
*Result:*

| senders | writes | places | set | weakest target | worst place | past 0.4 | past 0.36 | largest lowering: half the places below, 9 in 10, 99 in 100, 999 in 1000 | typical field |
|---|---|---|---|---|---|---|---|---|---|
| 98 | 20 | 20 000 | 1 | 0.527 | 0.357 | 0 | 0 | 0.155, 0.203, 0.259, 0.312 | 0.053 |
| 98 | 20 | 20 000 | 2 | 0.525 | 0.331 | 0 | 0 | 0.148, 0.195, 0.243, 0.288 | 0.052 |
| 218 | 40 | 2000 | 1 | 0.454 | 0.299 | 0 | 0 | 0.148, 0.193, 0.230, 0.275 | 0.054 |
| 218 | 40 | 2000 | 2 | 0.557 | 0.327 | 0 | 0 | 0.151, 0.197, 0.241, 0.285 | 0.055 |

**(a) holds:** twenty at once writes no place by mistake among 20 000 (worst 0.357 and 0.331). The margin shrinks with the number of places, though: each tenfold step up the tail adds about 0.05 (0.203, 0.259, 0.312 in the first set), so in a block of a million places the worst would be past 0.4 and a few places in a million would be written by mistake. That is an extrapolation of the tail by two decades; what it says is that no number of writes at once is free of strays in a large enough block, and one chooses a rate.

**(b):** the worst place came as predicted (0.299, 0.327; none past 0.4), the weakest target was under 0.5 in one set (0.454), and the typical field was 0.054 and 0.055, not 0.046: it fell by 0.78 where the root law says 0.67. The cause was measured before anything was written (third part): the typical field at 300 places with forty writes, for five numbers of senders:

| senders | 26 | 98 | 218 | 386 | 602 |
|---|---|---|---|---|---|
| typical field (two sets) | 0.127, 0.121 | 0.072, 0.071 | 0.055, 0.056 | 0.049, 0.050 | 0.046, 0.047 |
| (typical)² = 0.359/senders + 0.00148 | 0.124 | 0.072 | 0.056 | 0.049 | 0.046 |

So the field at a place has a part that falls with the senders and a part that does not, 0.038 with forty writes (`floor_under_strays`). **The law "writes at once as the number of senders" is refuted** beyond some 250 senders, where the two parts are equal. The explanation offered for the part that does not fall: it is the field of a whole sending surface, the shells that run in toward each target and out again and pass every place; a shell's height at the distance r from its target is about (pulse length)/r of the top, and the number of shells over a place at one time goes as writes × pulse length, so this part's square goes as writes × (pulse length)³ (`floor_goes_as_cube`), and the falling part's as writes × pulse length. This was tested with a prediction written first, for pulses half as long (and the writes half as far apart in time): a = 0.18, b = 0.000185; typical field 0.045, 0.032, 0.022 with 98, 218, 602 senders. Measured: a = 0.217, b = 0.000150; typical 0.0486, 0.0339, 0.0226. The part that does not fall dropped tenfold where eightfold was predicted, and the falling part to 0.60 where a half was predicted. Both are 15 to 20 % from the prediction and in opposite directions; one cause that the prediction left out is that the shorter stream puts the same pulses into less time (by our arithmetic a factor 1.14 on both, which accounts for the falling part and makes the other worse), so the explanation is supported in its main point, a steep fall with the pulse length, and not to better than 20 %.

What follows, if the fitted law is carried further than tested (one halving): with enough senders the stray field is set by the pulse length against the block, about forty writes in flight for a block of a hundred half pulse lengths across (a million cells) at the level of 98 senders with twelve; the number in flight then grows with the block's volume in pulse lengths, and the senders needed to reach that with its surface.

## H129. Reading again

*Statement:* H123 and H127 read 37 to 40 of 40 cells right in a stream; the grains were never disturbed, so the faults are in the hearing: other grains' answers arriving on top of a cell's own. Which answers coincide depends on the order of the reads. Claim: a misread does not belong to the cell but to the order, so reading the block three times in three different orders and taking the majority cures it (`majority_errs_less`); so does spacing the reads further apart. Forty cells and some 86 other points, magnetic grains, strength 0.2, the shape listener, as in H127; two patterns in each set: random bits, and the empty block (the hardest in H127). Predictions, written before the run: single streams one pulse length apart read 37 to 40 of 40; the majority of three orders reads 40 of 40 in all four cases; reads four pulse lengths apart read 40 of 40; two apart at least 39.
*Test:* `python3 analyzer/hypotheses.py reading_again` (two sets).
*Result:*

| set | pattern | three orders, each | by the majority | by the mean share | cells misread in more than one order | two pulse lengths apart | four apart | grains changed |
|---|---|---|---|---|---|---|---|---|
| 1 | random bits | 39, 40, 38 | 40 of 40 | 40 | 0 | 39 | 39 | 0 |
| 1 | empty block | 38, 40, 38 | 40 | 40 | 0 | 40 | 40 | 0 |
| 2 | random bits | 37, 39, 39 | 40 | 40 | 0 | 40 | 40 | 0 |
| 2 | empty block | 40, 39, 37 | 40 | 40 | 0 | 40 | 40 | 0 |

**Holds for the majority:** three reads in three orders give 40 of 40 in all four cases, by the majority and by the mean of the three shares, and no cell was misread in more than one order: a misread belongs to the order. Spacing the reads helps (three of four cases faultless at two and at four pulse lengths apart) but in one case one cell was still misread at both spacings, against the prediction of 40 at four apart; why that cell is misread with its neighbours in time so far off was not looked into. Reading costs nothing in the store (no grain was changed in any of the twenty read streams), so three reads cost time only. With this the chain of H127 has no fault left in the model at forty cells; the limits that remain are those of H126 and H128 (strays in a block of many places) and of the material (H120, H125).

## H130. The sound needed (an estimate)

*Statement:* not a test but the estimate H120 left open, where the strength of the sound was named the weak point and guessed at 100 MPa. The strain's effect on a grain's hold is (3/2)·λ·σ against the hold K = B_k·M_s/(2μ₀) (λ the magnetostriction, σ the stress, B_k the anisotropy field, M_s the magnetisation in tesla), and the stream asks for 0.667 of K where the pulses meet (H121): σ = 0.667·K/(1.5·λ) (`stress_needed`). B_k is a choice of grain (shape, alloy); it also sets the grain's time unit 1/(γB_k), so the pulse length, the cell and the stress go together. Values looked up on 29 Nov 2026: Terfenol-D λ 800 to 1200 parts in a million, speed of sound 1640 to 1940 m/s, modulus 25 to 35 GPa (the maker's data sheet, read in a copy); Galfenol 200 to 250 parts in a million as cast and about 400 as a crystal, M_s 1.7 T (Materials Transactions 43, 881, 2002, and a maker's overview). From memory, not looked up: Terfenol-D's density 9250 kg/m³ (with 1800 m/s it gives the modulus 30 GPa, inside the sheet's range) and M_s 1.0 T; Galfenol's density 7800 kg/m³ and speed of sound 2800 m/s. Written before the run, from arithmetic by hand: Terfenol-D at B_k = 0.1 T needs 10 to 30 MPa where the pulses meet and 1 to 100 pJ a write; Galfenol 5 to 10 times the stress. The block is that of H115 to H129: a hundred pulse lengths across, 98 senders, a target about 60 pulse lengths from a sender, pulses 10 time units wide, twenty writes in flight (H128).
*Test:* `python3 analyzer/hypotheses.py sound_needed` (arithmetic; constants of nature from CODATA).
*Result:*

| material | B_k (T) | stress where the pulses meet (MPa) | strain | from one sender there (MPa) | pulse (ns) | cell (µm) | block (µm) | energy a write (pJ) | writes a second | steady field (T) | grain that stands heat (nm) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terfenol-D | 0.1 | 17.7 | 5.9·10⁻⁴ | 0.18 | 0.57 | 0.51 | 102 | 12 | 2.9·10⁸ | 0.030 | 60 |
| Terfenol-D | 0.03 | 5.3 | 1.8·10⁻⁴ | 0.054 | 1.9 | 1.7 | 341 | 41 | 8.8·10⁷ | 0.009 | 90 |
| Terfenol-D | 0.01 | 1.8 | 5.9·10⁻⁵ | 0.018 | 5.7 | 5.1 | 1022 | 124 | 2.9·10⁷ | 0.003 | 129 |
| Galfenol | 0.1 | 120 | 2.0·10⁻³ | 1.2 | 0.57 | 0.80 | 159 | 1060 | 2.9·10⁸ | 0.030 | 50 |
| Galfenol | 0.03 | 36 | 5.9·10⁻⁴ | 0.37 | 1.9 | 2.7 | 530 | 3530 | 8.8·10⁷ | 0.009 | 75 |
| Galfenol | 0.01 | 12 | 2.0·10⁻⁴ | 0.12 | 5.7 | 8.0 | 1590 | 10 600 | 2.9·10⁷ | 0.003 | 108 |

**As estimated.** The guess of 100 MPa in H120 was too high for the strongest magnetostrictive alloy and about right for the next: Terfenol-D needs 18 MPa where the pulses meet when its grains have an anisotropy field of 0.1 T, and each of the 98 senders supplies 0.18 MPa of it there; a softer grain (0.01 T) needs 1.8 MPa, with pulses and cells ten times longer. The stress is large but it exists only where the pulses meet and for half a nanosecond; a write costs some 12 pJ of sound, and a block a tenth of a millimetre across with a million cells takes 290 million writes a second with twenty in flight. (Corrected by H156: with the threshold at 0.6 of the sum one write turns everything within 1.25 pulse lengths of its target, so cells lie 2 to 4 pulse lengths apart, not the half pulse length of the table's column or the one of this sentence, and the block holds 16 000 to 125 000 cells, not a million. The stress, the energy and the writes a second do not depend on the cell.) Two cautions that the arithmetic does not settle: Terfenol-D is brittle (its strength in tension is some tens of MPa, from memory), and the pulses pull as hard as they push (H124), so 18 MPa is near what it stands; and all of this takes a grain's hold to respond to stress as the bulk alloy's does, at half a nanosecond, which is assumed. Nothing here is measured; it says the scheme is not ruled out by the strength of sound, and that the softer the grain the easier the sound and the slower and coarser the store.

## H131. The lasting stream against many places

*Statement:* H130's 290 million writes a second took "twenty in flight" from bursts of twenty (H128); in a lasting stream the number in flight is the time a write's pulses spend in the block (about 1.2 block sides, 120 pulse lengths) over the time between writes (`writes_in_flight`), so twenty in flight is a write every 6 pulse lengths and forty a write every 3 (the lasting stream of H115). A lasting stream keeps every place under the field for longer than a burst does, so its worst place should be worse. 98 senders, 160 writes, 5000 other places, two sets. Predictions, written before the run: a write every 6 pulse lengths: typical field 0.050 to 0.054 (as a burst of twenty), the worst of 5000 places between 0.34 and 0.39 with none past 0.4, the weakest target at least 0.5; a write every 3: 1 to 6 places in a thousand past 0.4 (a burst of forty gave 0 and 1.5; the stream lasts longer), the weakest target under 0.45.
*Test:* `python3 analyzer/hypotheses.py lasting_stream_many_places` (the field built by laying each pulse onto the time grid; against the plain sum at the first places it differs by 5·10⁻⁵ at most).
*Result:*

| a write every | set | weakest target | worst place (4042 and 4171 places) | past 0.4 | past 0.36 | largest lowering: half the places below, 9 in 10, 99 in 100, 999 in 1000 | typical field |
|---|---|---|---|---|---|---|---|
| 6 pulse lengths | 1 | 0.542 | 0.273 | 0 | 0 | 0.165, 0.200, 0.237, 0.263 | 0.046 |
| 6 | 2 | 0.568 | 0.298 | 0 | 0 | 0.166, 0.197, 0.239, 0.278 | 0.047 |
| 3 | 1 | 0.500 | 0.395 | 0 | 3 | 0.210, 0.255, 0.306, 0.344 | 0.063 |
| 3 | 2 | 0.293 | 0.355 | 0 | 0 | 0.209, 0.249, 0.290, 0.336 | 0.062 |

**The lasting stream is gentler on the places than predicted, and loses a target.** With a write every 6 pulse lengths the worst of 4042 and 4171 places reaches 0.27 and 0.30 of the threshold 0.4 (we had said 0.34 to 0.39), the typical field is 0.046 (not 0.050 to 0.054: by the root law that is sixteen in flight, not twenty; the pulses of a write spend less than 1.2 block sides at a place), and every target is well written (0.54 and up). The tail is also thinner than a burst's: each tenfold step up adds 0.03 to 0.04 here against 0.05 in H128, and carried two decades further (an extrapolation) the worst of a million places would be about 0.37, still under. With a write every 3 pulse lengths no place of 4042 and 4171 passes 0.4 in either set (1 to 6 in a thousand predicted, wrongly; the worst are 0.395 and 0.355), but in the second set one target reached only 0.293 and was not written: 319 of 320 targets over the two sets, where H115 with other sets had 160 of 160 twice. Why the stream's tail is thinner than the burst's was not looked into (in a burst, places differ in how bunched the arrivals are; in a stream every place sees the same steady mixture, which may be the reason). The figure of H130 stands on this: a write every 6 pulse lengths, 290 million a second for Terfenol-D grains of 0.1 T, with the worst of some 4100 places at three quarters of the threshold.

*Correction from H169:* the places asked were 5000 a set, but the draw drops points within 5 pulse widths of a target and kept only 4042 and 4171 (and some 4000 to 4300 in the second part's sets). The numbers in the tables are for those samples. The time grid of 0.2 widths can miss a top by about 0.005, so a count within 0.005 of 0.4 is uncertain by one.

A second part, with its prediction written first (a write every 5 and every 4 pulse lengths: no place of 5000 past 0.4 and no target under 0.4, in four sets each; every 3: 1 to 4 targets of 640 lost in four further sets, no place past 0.4):

| a write every | weakest target, four sets | worst place, four sets (some 4000 to 4300 places each) | past 0.4 | targets under 0.4 | typical field |
|---|---|---|---|---|---|
| 5 pulse lengths | 0.525, 0.569, 0.544, 0.553 | 0.299, 0.342, 0.316, 0.332 | 0 | 0 | 0.050 |
| 4 | 0.541, 0.496, 0.550, 0.509 | 0.344, 0.333, 0.335, 0.349 | 0 | 0 | 0.055 |
| 3 | 0.481, 0.415, 0.425, 0.523 | 0.366, 0.389, 0.370, 0.372 | 0 | 0 | 0.063 |

A write every 5 or every 4 pulse lengths is clean in all eight sets, as predicted. At every 3 no further target was lost (1 to 4 predicted): over the six sets 1 target of 960 was lost and none of some 24 800 places written by mistake, with the weakest targets and the worst places both within 0.03 of the threshold in several sets, so every 3 is the edge. A write every 4 pulse lengths is the supported rate for 98 senders: 440 million writes a second for the grains of H130's first row.

## H132. A listener who knows what was sent

*Statement:* in H123 a cell's answer in the stream came out 0.2 to 2.2 times its quiet answer, because the passing pulses change the strain at the cell's moment and the grain's answer is not proportional to the strain; the line halfway between quiet answers then misreads one to three cells in forty (H127, H129). But the reader sent the stream and knows the block, so it can work out the strain's whole course at each cell, and from the grain's equation of motion what an up grain and what a down grain at that cell would answer. The heard signal less the down answer is then fitted with the difference of the two (plus a level and a slope): 1 means up, 0 means down, the line at one half. Same sets, patterns and orders as H129, single streams one pulse length apart. Predictions, written before the run: the plain shape listener reads as in H129; the listener who knows reads 40 of 40 in at least eleven of the twelve streams and never under 39, and its shares lie within 0.3 of 0 and of 1.
*Test:* `python3 analyzer/hypotheses.py listener_who_knows`.
*Result:*

| set | pattern | plain / knowing, three orders | knowing listener's shares, down cells | up cells |
|---|---|---|---|---|
| 1 | random bits | 39 / 40, 40 / 40, 38 / 40 | −0.24 to +0.50 | +0.79 to +1.79 |
| 1 | empty block | 38 / 40, 40 / 40, 38 / 40 | | +0.51 to +1.99 |
| 2 | random bits | 37 / 39, 39 / 39, 39 / 39 | −0.22 to +0.88 | +0.43 to +1.55 |
| 2 | empty block | 40 / 40, 39 / 39, 37 / 39 | | +0.30 to +2.06 |

**Better, not faultless.** The plain listener reads as in H129 (464 of 480 bits); the listener who knows reads 475 of 480 (`knowing_reads_better`): misreads fall from 3.3 % to 1.0 %, never more than one in a stream, but only seven of the twelve streams are faultless where eleven were predicted, and the shares are far from the predicted 0 and 1 (a down cell at +0.88, an up cell at +0.30). Knowing the cell's own strain removes the part of the fault that came from the cell's own answer changing size; what is left is the other grains' answers arriving on top, which the listener does not model, and which reading in other orders averages away (H129). The two cures are for different halves of the fault and were not combined here.

## H133. The reduced mass first

*Statement:* H122 left the muonic ions 0.02 to 0.05 short in the coefficient (6015, 1707, 823 micro-units for ppμ, ddμ, ttμ) and called it the next order. Part of the next order can be had exactly. With the light particle's place counted from the midpoint of the two equal nuclei the kinetic energy has no cross term: it is the nuclei's −∇_R²/M plus the light particle's with the reduced mass m_r = m/(1 + m/2M). So "nuclei at rest" should be solved with m_r, not m: every energy of the curve is then s = 1/(1 + m/2M) times as large and every length 1/s, U_s(R) = s·U(sR), and the vibration on it is s times the vibration on the old curve with nuclei of mass M/s = M + m/2 (`carries_half_the_cloud`): each nucleus carries half the cloud. The midpoint term ¼⟨−∇_r²⟩ of H122 is then counted to all orders and only the cloud's change with the nuclei, ⟨−∇_R²⟩, is added: E = s·E_vib[U + ⟨−∇_R²⟩/(M + m/2); nuclei of mass M + m/2]. Predictions, written before the run (from a rough reckoning by hand for ppμ): the remainders published − computed shrink from −6015, −1707, −823 micro-units to between −1200 and −2400 for ppμ, −300 and −700 for ddμ, −150 and −350 for ttμ; they stay negative (what is left, the cloud's lagging behind the nuclei, can only lower the energy); H₂⁺ and D₂⁺ stay within 2 micro-units.
*Test:* `python3 analyzer/hypotheses.py reduced_mass_first` (the curve and ⟨−∇_R²⟩ of H122's larger basis).
*Result:*

| | M/m | s | published | computed | published − computed (micro-units) | H122's remainder | what is left × (M/m)^1.5 |
|---|---|---|---|---|---|---|---|
| ppμ | 8.880 | 0.946696 | −0.494386820 | −0.492237477 | −2149 | −6015 | 0.0569 |
| ddμ | 17.752 | 0.972605 | −0.531111135 | −0.530386717 | −724 | −1707 | 0.0542 |
| ttμ | 26.585 | 0.981540 | −0.546374226 | −0.545992888 | −381 | −823 | 0.0523 |
| H₂⁺ | 1836.153 | 0.999728 | −0.597139063 | −0.597137618 | −1.45 | −1.54 | |
| D₂⁺ | 3670.483 | 0.999864 | −0.598788784 | −0.598787702 | −1.08 | −1.11 | |

**Holds in the main.** Solving with the reduced mass first takes away 64, 58 and 54 % of what H122 left for the three muonic ions; the remainders are negative as they must be, and the heavy pair is unchanged. Two of the three stated ranges were missed by a little (−724 against −700, −381 against −350): the hand reckoning was for ppμ, and the other two fall off more slowly than we scaled them.

*Seen after the run (not a prediction):* the remainder falls off more slowly than (m/M)²: times (M/m)^1.5 it is 0.057, 0.054, 0.052 over a factor 3 in the mass, where times (M/m)² it runs from 0.17 to 0.27. A term of the size 0.054·(m/M)^1.5 is what the cloud's lag should give (the nuclei's own kinetic energy, which goes as √(m/M), times m/M), and it is the √ term of H6 after all, with a coefficient five times smaller than the 0.265 fitted there, most of that fit having been the reduced mass. Carried to the heavy pair it says 0.69 and 0.24 micro-units; the remainders there, −1.45 and −1.08, would then leave 0.76 and 0.84 for the error of our curve, the same for both as it must be, and near the 0.9 by which our curve's lowest point lies above the value we remember from the literature. The difference between the two, which does not depend on the curve, is 0.37 micro-units against 0.45 from the law. This was found by looking at the numbers and is recorded as such; a species not used here (T₂⁺, or a vibrationally excited state) would test it.

*That test, with the prediction written first:* the same paper as our H₂⁺ and D₂⁺ energies (Taylor, Yan, Dalgarno and Babb, arXiv:physics/9811043, tables II and III; fetched 30 Nov 2026) gives the first excited vibration, v = 1, N = 0: −0.5871556792136 for H₂⁺ and −0.5916031219032 for D₂⁺, not used so far. If the remainder is the cloud's lag it goes as the nuclei's kinetic energy, three times as large with one quantum of vibration as with none; so the remainder of v = 1 less that of v = 0, in which the curve's error drops out if it is the same along the curve, was predicted as −2 × 0.69 = −1.4 micro-units for H₂⁺ (between −1.0 and −1.8) and −2 × 0.24 = −0.5 for D₂⁺ (between −0.2 and −0.8); with no such term both would be near zero.

| | computed v = 0 | computed v = 1 | published − computed, v = 0 | v = 1 | v = 1 less v = 0 | predicted |
|---|---|---|---|---|---|---|
| H₂⁺ | −0.5971376156 | −0.5871531681 | −1.45 | −2.51 | −1.06 | −1.37 |
| D₂⁺ | −0.5987876996 | −0.5916015919 | −1.08 | −1.53 | −0.45 | −0.49 |

(Twice as fine a grid for the vibration changes these by 0.01 micro-units at most.) **Both inside the stated ranges, and neither near zero:** the term is there in levels it was not read from. H₂⁺ is a quarter under the predicted size; as coefficients of (m/M)^1.5 the five systems now give 0.057, 0.054, 0.052 (muonic) and 0.042, 0.050 (H₂⁺, D₂⁺ from these differences), so the law holds to some 20 % over a factor 400 in the mass, and whether the fall toward the heavy end is real or our curve's error changing along the curve cannot be told from this. The curve's own error comes out as 0.92 and 0.86 micro-units from the two ions, against the 0.9 expected. With curve, reduced mass, the cloud's change and the lag term, the lowest levels of H₂⁺ and D₂⁺ are accounted for to about 0.1 micro-unit, and their first excited levels to about 0.3.

## H134. The cloud's lag, computed

*Statement:* H133 read a remainder of 0.054·(m/M)^1.5 off the numbers and took it for the cloud's lagging behind the moving nuclei. The lag can be computed with nothing fitted. As the nuclei move the cloud is not quite the cloud of resting nuclei: the term −(2/M)·(∂ψ/∂R)·(∂χ/∂R) of the nuclei's kinetic energy mixes in the other states n of the light particle, and to second order lowers the energy by (4/M²)·∫a(R)·(dχ/dR)² dR, with a(R) = Σ_n |⟨n|∂ψ₀/∂R⟩|²/(E_n − E₀) and χ the vibration. a(R) is found from the states of the same set of Gaussians that gave the curve, and it is checked that those states hold the whole of ∂ψ₀/∂R. Predictions, written before the run: a(R) is about 0.15 at the bond length (the size the ppμ remainder asks for by a rough reckoning); the computed lag is within 20 % of the remainders of H133 for the three muonic ions (−2149, −724, −381 micro-units), and within 30 % of the differences between the first excited and the lowest vibration found there for H₂⁺ and D₂⁺ (−1.06 and −0.45); with the lag added, H₂⁺ and D₂⁺ differ from the published energies by the same amount for both ions and both levels within 0.3 micro-units (the curve's error).
*Test:* `python3 analyzer/hypotheses.py lag_of_the_cloud`.
*Result:*

| R | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 | 4.0 | 6.0 | 10.0 |
|---|---|---|---|---|---|---|---|---|
| a(R) | 0.076 | 0.081 | 0.087 | 0.095 | 0.106 | 0.134 | 0.165 | 0.129 |
| the states' share of ∂ψ₀/∂R | 0.996 | 0.997 | 0.998 | 0.997 | 0.996 | 0.991 | 0.971 | 0.874 |

| | level | published − H133's energy (micro-units) | the lag, computed | what is left | × (M/m)² |
|---|---|---|---|---|---|
| ppμ | v = 0 | −2149 | −1035 | −1114 | 0.088 |
| ddμ | v = 0 | −724 | −430 | −294 | 0.093 |
| ttμ | v = 0 | −381 | −249 | −133 | 0.094 |
| H₂⁺ | v = 0 | −1.45 | −0.50 | −0.95 | |
| H₂⁺ | v = 1 | −2.51 | −1.41 | −1.10 | |
| D₂⁺ | v = 0 | −1.08 | −0.18 | −0.91 | |
| D₂⁺ | v = 1 | −1.53 | −0.51 | −1.02 | |

**The lag is there, with nothing fitted, and it is the right size for the heavy pair; it is only half of the muonic remainders.** For H₂⁺ and D₂⁺ the computed lag gives the differences between the levels as −0.91 and −0.33 micro-units against the −1.06 and −0.45 found (14 and 27 % off, inside the 30 %), and once it is added what is left is the same for both ions and both levels, −0.95, −1.10, −0.91, −1.02: the error of our curve, which we had put at 0.9 from the remembered lowest point. So the four published levels are accounted for to 0.1 micro-unit, level against level, by the curve, the reduced mass, the cloud's change with the nuclei, and its lag. The predictions that failed: a(R) at the bond length is 0.087, not 0.15, and the lag is 48, 59 and 65 % of the muonic remainders, not within 20 %. What is left there is not disorder: times (M/m)² it is 0.088, 0.093, 0.094, a plain second-order term of about 0.09·(m/M)² (0.03 micro-units for H₂⁺, nothing). Its origin was not computed; in the limit of far-apart nuclei our treatment is short by exactly such a term, 0.125·(m/M)² (the cloud there costs 1/(1 + m/2M)² where the atom's true factor is 1/(1 + m/M); `atom_limit_shortfall`), of the same sign and size.

This corrects what was "seen afterwards" in H133: the 0.054·(m/M)^1.5 read off the muonic ions was a blend of the lag (as a coefficient of (m/M)^1.5: 0.027, 0.032, 0.034 for the muonic ions and 0.039 for H₂⁺ and D₂⁺) and the second-order term. The test on the excited levels stands, and fits the computed lag better than it fitted the blended law. Not checked: the step in R used for ∂ψ₀/∂R (0.01 only), and the turning of the axis to second order.

## H135. The whole second order

*Statement:* H134 computed one part of the second order of the nuclei's motion, the lag (the part with the vibration's slope), and was left with 0.09·(m/M)² for the three muonic ions. The second order has two more parts. Writing the nuclei's kinetic energy on cloud times vibration, ψ₀u/R, as −(1/M)·[ψ₀u″ + 2ψ₀′u′ + Wψ₀·u] with Wψ₀ = ∂²ψ₀/∂R² − L⊥²ψ₀/R² (the cloud's change as the nuclei part and as their axis turns), the second order is −(1/M²)·Σ_n |⟨n|Wψ₀⟩u + 2⟨n|ψ₀′⟩u′|²/(E_n − E₀) = −(1/M²)·[c2(R)u² + 4b(R)uu′ + 4a(R)u′²]: a standing part c2, a mixed part b, and the lag a of H134. Far apart, the cloud is an atom's and Wψ₀ = ¼∇²ψ₀, for which c2 = 1/8 exactly (the sum is the second-order energy of a change of the charge; `standing_part_far_apart`): the 0.125·(m/M)² that the treatment was known to lack there. Predictions, written before the run: c2 tends to 0.125 far apart (within 5 % at R = 12); at the bond length it is between 0.07 and 0.11; the standing and mixed parts together meet what H134 left for the muonic ions, −1114, −294, −133 micro-units, within 25 %; for H₂⁺ and D₂⁺ they are under 0.05 micro-units and change nothing.
*Test:* `python3 analyzer/hypotheses.py second_order_whole`.
*Result:*

| R | 1.0 | 2.0 | 3.0 | 4.0 | 6.0 | 8.0 | 10.0 | 12.0 |
|---|---|---|---|---|---|---|---|---|
| c2(R) | 0.082 | 0.083 | 0.096 | 0.116 | 0.152 | 0.147 | 0.135 | 0.129 |
| the parting alone | 0.017 | 0.015 | 0.017 | 0.019 | 0.027 | 0.027 | 0.024 | 0.023 |
| the turning alone | 0.085 | 0.074 | 0.076 | 0.082 | 0.083 | 0.075 | 0.069 | 0.066 |
| b(R) | −0.011 | −0.024 | −0.038 | −0.054 | −0.073 | −0.052 | −0.033 | −0.023 |

| | what H134 left (micro-units) | the standing part | the mixed part | together | left with both | left with the standing part alone |
|---|---|---|---|---|---|---|
| ppμ | −1114.5 | −1129.4 | −296.1 | −1425.5 | +311.0 | +15.0 |
| ddμ | −294.0 | −290.8 | −82.3 | −373.1 | +79.2 | −3.1 |
| ttμ | −132.8 | −130.6 | −37.2 | −167.8 | +35.0 | −2.2 |
| H₂⁺ (v = 0, 1) | −0.95, −1.10 | −0.03, −0.03 | −0.01, −0.01 | | −0.92, −1.07 | |
| D₂⁺ (v = 0, 1) | −0.91, −1.02 | −0.01, −0.01 | −0.00, −0.00 | | −0.90, −1.01 | |

**c2 is as predicted** (0.129 at R = 12 against 1/8, within 3.4 %; 0.083 at the bond length; four fifths of it from the turning of the axis), and for H₂⁺ and D₂⁺ nothing changes. **The stated prediction for the muonic ions fails narrowly:** the standing and mixed parts together are 28, 27 and 26 % too large, and leave +311, +79, +35 micro-units, which is +0.0245, +0.0249, +0.0247 times (m/M)²: one constant again. **And the standing part alone meets what was left within 15, 3 and 2 micro-units** (1.3, 1.1 and 1.7 %), which for ppμ is 0.03 % of the whole distance of 44 500 micro-units between "nuclei at rest, then vibration" and the published energy.

We do not know which of the two to believe. Either the mixed part as derived here is wrong or is cancelled by a term of the same order that we have not written down (what is left with both, 0.0247, is within 6 % of the mixed part's own size, 0.023 to 0.026), and then the chain curve → reduced mass → the cloud's change → its lag → the standing second order gives the three muonic energies to a few micro-units with nothing fitted; or the mixed part is right, the true remainder is +0.025·(m/M)², and the standing part's fit is an accident, three times over. Neither reading is established, and a third thing was found on thinking it over: a term of the same order that is missing from all of the above, with the sign of what is left. The lag of H134 was computed with the electronic gap alone in its denominators; the nuclei's own energy in the in-between states (the lag moves the vibration up by a quantum) makes the denominators larger and the lag smaller, by about (vibration's quantum)/(gap), and since the lag goes as (m/M)^1.5 and the quantum as (m/M)^0.5 this is an (m/M)² term, positive. By a rough figure (quantum 0.12, mean gap 1.2 for ppμ) it is some 9 % of the lag, about +95 micro-units of the +311, so it does not close the account either. The honest state: the second order is complete in its three parts only when this is added, we have not computed it, and the standing part's fit to 1 to 2 % may or may not survive it.

**Correction (H142, 30 Nov 2026):** the standing part in the table above is 4 to 6 % too large, by a fault of ours in the second difference (the count of Gaussians kept changing inside it at some R). Mended, it is −1088.9, −276.3, −123.0; the two parts together overshoot by 24, 22 and 21 % (inside the stated 25 %, as it turns out), +270.3, +64.6, +27.4 are left with both, and the standing part alone misses by −25.6, −17.7, −9.8, so the "fit within 15, 3 and 2" was in part made by the fault.

Checked afterwards: with other steps for the differences (0.005 and 0.02 in R, 0.01 and 0.04 in angle) a, c2 and b at R = 2 stay at 0.0867, 0.0827, −0.0244 to the last figure but one, so the steps are not the cause. Not checked: whether the set of Gaussians holds the whole of Wψ₀ as it holds ∂ψ₀/∂R.

## H136. The nuclei's energy in the lag's denominators

*Statement:* H135 was left with +311, +79, +35 micro-units for the muonic ions (+0.025·(m/M)²) when all three parts of the second order were counted, and named a missing term of that order and sign: the lag was computed with the electronic gap alone below the line, and the nuclei's own energy in the in-between states makes the gap larger. Exactly, the denominator is gap(R) + K with K the vibration's own operator on the lowest curve less its energy (Ku = 0); to first order in K the lag is smaller (`denominators_first_correction`) by (4/M²)·Σ_n ⟨f_n u′|K|f_n u′⟩ with f_n = ⟨n|ψ₀′⟩/gap_n. Taking the f_n as slowly changing beside the vibration (their own slopes left out), this is (4/M²)·∫a2(R)·[u″²/M + (U(R) − E)·u′²] dR with a2 = Σ_n ⟨n|ψ₀′⟩²/gap_n². Predictions, written before the run (from the rough figure in H135: the vibration's quantum over the mean gap): +95 micro-units for ppμ, +28 for ddμ, +13 for ttμ, each within a factor 1.5; so about a third of what H135 left, and the account stays open by about +200, +50, +20; for H₂⁺ and D₂⁺ under 0.05 micro-units.
*Test:* `python3 analyzer/hypotheses.py lag_denominators`.
*Result:* a2(R) = 0.056, 0.088, 0.143, 0.231 at R = 1, 2, 3, 4; the mean gap a/a2 at the bond length is 0.98 (we had taken 1.2).

| | the lag | its first correction | as a share of the lag | H135 left, all three parts | left now | left now with the standing part but not the mixed |
|---|---|---|---|---|---|---|
| ppμ | −1034.9 | +141.7 | 0.137 | +311.0 | +169.3 | −126.7 |
| ddμ | −430.5 | +43.3 | 0.101 | +79.2 | +35.9 | −46.5 |
| ttμ | −248.6 | +21.0 | 0.085 | +35.0 | +14.0 | −23.2 |
| H₂⁺ (v = 0, 1) | −0.50, −1.41 | +0.01, +0.01 | | −0.92, −1.07 | −0.92, −1.07 | |
| D₂⁺ (v = 0, 1) | −0.18, −0.51 | +0.00, +0.00 | | −0.90, −1.01 | −0.90, −1.02 | |

**The term is there, positive, and half again as large as the rough figure** (1.49, 1.55 and 1.62 times it: inside the stated factor for ppμ, just outside for the other two). It takes away 46, 55 and 60 % of what H135 left. **It also settles the question H135 left open, against the tempting reading:** with this term the standing part alone would be off by −127, −46, −23 micro-units, so its fit to 1 to 2 % there was an accident of two terms nearly cancelling (the mixed part, −296, −82, −37, against this correction and what is still missing). All parts belong. What remains with all of them, +169, +36, +14 micro-units, is 0.38, 0.15 and 0.09 % of the whole distance between "nuclei at rest, then vibration" and the published energies (44 510, 23 746 and 16 275 micro-units), is positive in all three, and falls faster than (m/M)². Two pieces of the same sign are known to be left out: the slopes of the f_n (the in-between states changing along the curve) and the second order in K. The chain for the three muonic ions, with nothing fitted anywhere, now reads: nuclei at rest, then vibration: off by 44 510, 23 746, 16 275; the cloud following to first order (H122): 6015, 1707, 823; the reduced mass first (H133): 2149, 724, 381; the lag (H134): 1114, 294, 133; the standing and mixed second order (H135): 311, 79, 35 over; the denominators (H136): 169, 36, 14 over. **Correction (H142):** the last two lines should read 270, 65, 27 over and 129, 21, 6 over (0.29, 0.09 and 0.04 % of the whole distance); the first correction itself (+141.7, +43.3, +21.0) is unchanged.

## H137. A level foretold

*Statement:* with the curve, the reduced mass, the cloud's change, its lag, the standing and mixed second order and the denominators' first correction (H122, H133 to H136), the four published levels of H₂⁺ and D₂⁺ differ from the computed ones by −0.92, −1.07 (H₂⁺, v = 0, 1) and −0.90, −1.02 (D₂⁺): the error of our curve, the same for both ions. The same chain is run for T₂⁺ (two tritons and an electron; triton mass 5496.92158 electron masses, as in our table), whose published energy we had not looked up. Foretold, before looking: the published lowest level of T₂⁺ is the computed one less 0.91 micro-units, within 0.05; and the first excited level the computed one less 1.00, within 0.08.
*Test:* `python3 analyzer/hypotheses.py tritium_ion_foretold`; then the published values were fetched (30 Nov 2026): Olivares Pilón, arXiv:1404.6468 (the lowest level, with the same triton mass), and Aznabayev, Zhomartova, Bekbaev and Korobov, arXiv:2507.12243, table III (both levels; their triton mass was not checked, and their lowest level differs from the other source's by 1·10⁻¹¹).
*Result:*

| T₂⁺ | computed by the whole chain | foretold published value | published | published − foretold (micro-units) | published − computed |
|---|---|---|---|---|---|
| v = 0 | −0.5995060187 | −0.599506929 | −0.5995069101115 | +0.019 | −0.891 |
| v = 1 | −0.5935889415 | −0.593589941 | −0.593589927776 | +0.013 | −0.986 |

(For T₂⁺ the parts are: lag −0.096 and −0.279 micro-units, standing −0.003, mixed −0.001, denominators +0.001.)

**Holds:** both levels are within 0.02 micro-units of what was foretold, inside the stated 0.05 and 0.08 (`foretold_within`). What this tests is the dependence on the nuclei's mass: from D₂⁺ to T₂⁺ the first-order term alone moves the level by 43 micro-units, and the chain carries it to 0.02. The curve's error, which the forecast took from the lighter ions, is also confirmed from outside: the first source gives the lowest point of the curve of resting nuclei as −0.602634619, where ours (H122, larger basis) is −0.6026337, 0.92 micro-units above (H122 had quoted −0.6026342 from memory, which was 0.4 micro-units off). A slow drift is visible in the three ions' own remainders, −0.92, −0.90, −0.89 for the lowest levels of H₂⁺, D₂⁺, T₂⁺, of the size of the small pieces still left out.

**Second part, the ladder.** The second source lists the vibration's whole ladder for T₂⁺ (tables I and III; L = 0). Written after the two levels above were compared and before any higher one was: published less computed is −0.891 − 0.095·v micro-units within 0.10 for v = 2 to 6 (−1.08, −1.18, −1.27, −1.37, −1.46), the curve's error having grown by 0.095 a step so far; for v = 7 to 16 no figure beyond that it stays between −0.9 and −4. The vibration's grid error is taken out with two grid sizes (it reaches 0.15 micro-units at v = 16).

| v | published | computed by the whole chain | published − computed (micro-units) | foretold | the same with the finer curve (third part) | the lag |
|---|---|---|---|---|---|---|
| 0 | −0.599506910099 | −0.5995060179 | −0.892 | −0.89 | −0.892 | −0.096 |
| 1 | −0.593589927776 | −0.5935889377 | −0.990 | −0.99 | −0.990 | −0.279 |
| 2 | −0.587871233599 | −0.5878701572 | −1.076 | −1.08 | −1.076 | −0.453 |
| 3 | −0.582346606070 | −0.5823454613 | −1.145 | −1.18 | −1.145 | −0.618 |
| 4 | −0.577012172792 | −0.5770109846 | −1.188 | −1.27 | −1.188 | −0.774 |
| 5 | −0.571864401759 | −0.5718631835 | −1.218 | −1.37 | −1.218 | −0.921 |
| 6 | −0.566900094314 | −0.5668988276 | −1.267 | −1.46 | −1.267 | −1.059 |
| 7 | −0.562116379753 | −0.5621150741 | −1.306 | | −1.306 | −1.190 |
| 8 | −0.557510711574 | −0.5575093707 | −1.341 | | −1.341 | −1.311 |
| 9 | −0.553080865383 | −0.5530794959 | −1.369 | | −1.370 | −1.424 |
| 10 | −0.548824938502 | −0.5488235524 | −1.386 | | −1.394 | −1.528 |
| 11 | −0.544741351321 | −0.5447399931 | −1.358 | | −1.408 | −1.624 |
| 12 | −0.540828850479 | −0.5408276183 | −1.232 | | −1.417 | −1.710 |
| 13 | −0.537086513973 | −0.5370854681 | −1.046 | | −1.417 | −1.786 |
| 14 | −0.533513758329 | −0.5335126967 | −1.062 | | −1.411 | −1.852 |
| 15 | −0.530110347998 | −0.5301091028 | −1.245 | | −1.400 | −1.907 |
| 16 | −0.526876407157 | −0.5268751788 | −1.228 | | −1.387 | −1.951 |

**The even growth we foretold fails from v = 5:** v = 2, 3, 4 are inside the stated 0.10 (by 0.00, 0.04, 0.08), v = 5 and 6 are 0.15 and 0.19 above it; the remainder flattens. The wide statement for v = 7 to 16 holds. Unforeseen: from v = 11 the remainder hops by up to 0.2 between neighbours.

**Third part, the cause of the hops** (`python3 analyzer/hypotheses.py tritium_ladder_finer_curve`). Suspected, a fault of ours: the curve is computed every 0.1 in R up to 4 and only every 0.5 beyond, and the levels from v = 8 reach past R = 4.2. Written before the run: with the curve (and a, b, c2) computed every 0.1 out to R = 7 the hops go (neighbours from v = 8 to 16 differ by less than 0.06, the run turning at most once), and v = 0 to 6 move by less than 0.02. **Both hold** (the column above): neighbours differ by at most 0.035, the remainder turns once at v = 12 to 13, and v = 0 to 8 are unchanged to 0.001. The same coarse stretch had touched the muonic ions of H135 and H136 by 0.05 to 0.08 micro-units (ppμ: +311.02 becomes +310.95, +169.31 becomes +169.25), which changes nothing said there.

So over 17 levels and a span of 72 630 micro-units the whole chain, with nothing fitted, is within 1.42 micro-units of the published ladder (`ladder_within`), and the remainder is a smooth curve from −0.89 to −1.42 and back to −1.39. Seen afterwards, not foretold: taken against the vibration's energy above the curve's lowest point, the four remainders of H₂⁺ and D₂⁺ fall on the T₂⁺ line within 0.02 micro-units (H₂⁺ v = 1: −1.072 where the T₂⁺ line gives −1.085; D₂⁺ v = 1: −1.015 against −1.020), which is what the error of one shared curve does and what a mass-dependent leftover does not. What we cannot separate without a better curve is how much of the −0.9 to −1.4 is the curve and how much the pieces still left out of the second order, beyond that the latter differ by under 0.02 between the three masses. Above v = 16 was not compared (the levels reach R > 5.6, where a, b and c2 are held on few points).

## H138. Unequal nuclei

*Statement:* the chain so far was for two like nuclei of mass M. For a deuteron and a triton the nuclei's kinetic energy, with the electron measured from the midpoint, is −(1/2μ)∇_R² − (1/8μ)∇_r² − ½(1/M_d − 1/M_t)∇_R·∇_r with 1/μ = 1/M_d + 1/M_t. The first two are those of like nuclei of mass 2μ (`unlike_nuclei_mass`), and the third is new. It turns an even cloud into an odd one, so it gives nothing in first order; in second order its leading part is −¼(1/M_d − 1/M_t)²·Σ_n |⟨n|∂ψ₀/∂z⟩|²/(E_n − E₀)·∫u′², and the sum over states is exactly ½ at every R (the sum rule for one electron's momentum along the axis), so the term is −(1/8)(1/M_d − 1/M_t)²⟨P_R²⟩, with nothing to compute but the vibration's own momentum. Predictions, written before the run: the term is −0.007 micro-units at v = 0, about −0.02 at v = 1 and −0.08 at v = 5; and with M → 2μ in the whole chain plus this term, published less computed for DT⁺ (arXiv:2507.12243, tables I and II; curve computed finely out to R = 7) lies on the T₂⁺ line (the T₂⁺ remainder of H137 taken against the level's energy) within 0.03 micro-units for v = 0 to 6 and within 0.06 for v = 7 to 12.
*Test:* `python3 analyzer/hypotheses.py unequal_nuclei` (deuteron 3670.483014, triton 5496.92158 electron masses, as in our table; 2μ = 4401.7600; the source's own masses were not found in its text, and a change in the last figures moves the levels by 10⁻¹¹).
*Result:*

| v | published | computed | the unlike term (micro-units) | published − computed | the T₂⁺ line at this energy | off the line | off the line without the term |
|---|---|---|---|---|---|---|---|
| 0 | −0.599130662836 | −0.5991297621 | −0.0076 | −0.901 | −0.898 | −0.002 | −0.010 |
| 1 | −0.592545017185 | −0.5925440090 | −0.0219 | −1.008 | −1.006 | −0.002 | −0.024 |
| 2 | −0.586206019863 | −0.5862049190 | −0.0351 | −1.101 | −1.097 | −0.004 | −0.039 |
| 3 | −0.580107895403 | −0.5801067265 | −0.0472 | −1.169 | −1.163 | −0.006 | −0.053 |
| 4 | −0.574245408532 | −0.5742442020 | −0.0583 | −1.207 | −1.204 | −0.002 | −0.061 |
| 5 | −0.568613850020 | −0.5686126002 | −0.0685 | −1.250 | −1.250 | +0.000 | −0.068 |
| 6 | −0.563209025756 | −0.5632077222 | −0.0776 | −1.304 | −1.297 | −0.007 | −0.084 |
| 7 | −0.558027249031 | −0.5580259099 | −0.0858 | −1.339 | −1.337 | −0.002 | −0.088 |
| 8 | −0.553065336032 | −0.5530639599 | −0.0930 | −1.376 | −1.370 | −0.006 | −0.099 |
| 9 | −0.548320604633 | −0.5483192055 | −0.0993 | −1.399 | −1.396 | −0.003 | −0.102 |
| 10 | −0.543790876563 | −0.5437894607 | −0.1047 | −1.416 | −1.410 | −0.006 | −0.110 |
| 11 | −0.539474483152 | −0.5394730605 | −0.1092 | −1.423 | −1.417 | −0.006 | −0.115 |
| 12 | −0.535370274852 | −0.5353688554 | −0.1127 | −1.419 | −1.414 | −0.005 | −0.118 |

**Holds, and more closely than stated:** with the term, all 13 levels lie within 0.007 micro-units of the T₂⁺ line (mean −0.004); without it they are off by 0.010 growing to 0.118. The term's size was foretold rightly at v = 0 and 1 (−0.0076, −0.0219) and 15 % too large at v = 5 (−0.0685 against "about −0.08": the vibration's momentum grows more slowly than evenly up the ladder). Since the line itself is the error of our curve, shared by both ions, what the comparison tests is the difference between the two ions, and that difference is right to about 0.005 micro-units over a span of 64 000: the effect of the nuclei being unlike, a tenth of a micro-unit, is seen and accounted for to about a twentieth of itself. The small one-signed leftover (−0.002 to −0.007) may be the nuclei's energy in this term's denominators, the mass-dependent pieces left out of the second order, or the masses used; we have not separated them.

**Second part, HD⁺ foretold.** Written after DT⁺ was compared and before any HD⁺ energy was looked up: for a proton and a deuteron the unlike term is nine times larger per unit of momentum (`unlike_term_nine_times`), about −0.05 micro-units at v = 0. The same chain with 2μ = 2447.7985 and the term gives computed levels; the foretold published values are these plus the T₂⁺ line at that energy, within 0.03 micro-units for v = 0 to 4 (the four levels of H₂⁺ and D₂⁺ sat 0.00 to 0.015 above the line, so a miss upward of that size would not surprise). Published values fetched afterwards (30 Nov 2026): Karr and Hilico, arXiv:quant-ph/0701139, their table for HD⁺, J = 0 (proton 1836.15267261, deuteron 3670.4829652; ours differ in the eighth figure, which moves the levels by under 10⁻¹⁰).

| HD⁺ v | computed | the unlike term (micro-units) | the T₂⁺ line | foretold published value | published | published − foretold |
|---|---|---|---|---|---|---|
| 0 | −0.5978970275 | −0.051 | −0.919 | −0.5978979464 | −0.59789796860903 | −0.022 |
| 1 | −0.5891807523 | −0.145 | −1.057 | −0.5891818089 | −0.58918182955696 | −0.021 |
| 2 | −0.5809025175 | −0.229 | −1.157 | −0.5809036740 | −0.58090370021837 | −0.026 |
| 3 | −0.5730493046 | −0.304 | −1.211 | −0.5730505159 | −0.57305054655187 | −0.031 |
| 4 | −0.5656097432 | −0.369 | −1.277 | −0.5656110204 | −0.56561104207681 | −0.022 |

**Holds for four of five within the stated 0.03, and v = 3 is 0.031; but all five lie on the low side, by nearly the same amount.** The term's size at v = 0 was foretold rightly (−0.051). Without the term the five levels would be off by −0.07, −0.17, −0.26, −0.33, −0.39, so it carries 70 to 94 % of the departure. What is left does not grow with the term (−0.022 at v = 0 and at v = 4, where the term is seven times larger), and it is on the other side from where H₂⁺ and D₂⁺ sat: so it is not the term being a few per cent too small, and not the like-nuclei leftover, but something of the unlike kind that is about constant up the ladder. One candidate, not computed: the term above is only the part of ∇_R·∇_r where the first acts on the vibration; the parts where it acts on the cloud (the cloud's change as the nuclei part and as the axis turns, as in H135's standing and mixed parts) are of the same order, (1/M₁ − 1/M₂)², and stand still up the ladder. The same thing would be nine times smaller in DT⁺, −0.002 to −0.003, and the DT⁺ levels above do sit −0.002 to −0.007 below the line. **Written down now, for the test to come:** the standing and mixed parts of the unlike term amount to −0.02 to −0.03 micro-units for HD⁺ (v = 0 to 4) and −0.002 to −0.004 for DT⁺.

## H139. The standing part of the unlike term

*Statement:* H138 took only the part of ∇_R·∇_r in which ∇_R acts on the vibration, and was left with the five HD⁺ levels 0.021 to 0.031 micro-units below the foretold values and the DT⁺ levels 0.002 to 0.007 below the T₂⁺ line. On cloud times vibration, ψ₀u/R, the whole of it is (1/R)·[u′·∂ψ₀/∂z + u·(W′ψ₀ − (1/R)∂ψ₀/∂z)] with W′ψ₀ = ∂²ψ₀/∂R∂z + (2/R)·∂²ψ₀/∂θ∂x (the cloud's change as the nuclei part and as their axis turns, each then differentiated along the direction moved). With κ = ½(1/M₁ − 1/M₂) (`unlike_kinetic_split`) the second order is −κ²·[c′(R)u² + 2b′(R)uu′ + ½u′²], where c′ = Σ_n s_n²/gap_n, b′ = Σ_n s_n p_n/gap_n, p_n = ⟨n|∂ψ₀/∂z⟩ and s_n = ⟨n|W′ψ₀⟩ − p_n/R; all from differences of shifted, parted and tilted clouds in the same Gaussians. Predictions. Written in H138, before any of this was derived: the standing and mixed parts amount to −0.02 to −0.03 micro-units for HD⁺ (v = 0 to 4) and −0.002 to −0.004 for DT⁺. Written after deriving the form and before the run: the check Σ_n p_n²/gap_n = ½ (the sum rule of H138) holds in our Gaussians within 2 % at R = 2; and a rough figure (far apart W′ψ₀ is half of ∇² on an atom's cloud, for which the sum is ½) says c′ is 0.3 to 0.5 and the parts only about −0.007 for HD⁺, so that the figure written in H138 may well fail by a factor of 3 to 4. Both were left standing.
*Test:* `python3 analyzer/hypotheses.py unlike_standing_part`.
*Result:*

| R | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 | 4.0 | 5.0 | 6.0 | 7.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| Σ p²/gap (½ by the sum rule) | 0.4999 | 0.4999 | 0.5000 | 0.5000 | 0.4999 | 0.4999 | 0.4996 | 0.4988 | 0.4971 | 0.4942 |
| c′(R) | 3.28 | 1.65 | 1.39 | 1.41 | 1.58 | 1.91 | 3.21 | 6.14 | 12.7 | 28.0 |
| b′(R) | −1.24 | −0.82 | −0.72 | −0.70 | −0.73 | −0.78 | −0.95 | −1.19 | −1.46 | −1.74 |

(At R = 2 the parting, the turning and the 1/R piece alone would give 0.22, 0.24 and 0.125; together they give 1.41, their amplitudes adding. Other steps for the differences change c′(2) in the fourth figure.)

| | v | the moving part (H138) | the standing part | the mixed part | off the T₂⁺ line before | off the line with them |
|---|---|---|---|---|---|---|
| HD⁺ | 0 | −0.0510 | −0.0265 | −0.0004 | −0.022 | +0.005 |
| | 1 | −0.1448 | −0.0276 | −0.0006 | −0.021 | +0.008 |
| | 2 | −0.2288 | −0.0289 | −0.0008 | −0.026 | +0.004 |
| | 3 | −0.3036 | −0.0305 | −0.0010 | −0.031 | +0.001 |
| | 4 | −0.3694 | −0.0324 | −0.0012 | −0.022 | +0.012 |
| DT⁺ | 0 | −0.0076 | −0.0029 | −0.0000 | −0.002 | +0.001 |
| | 3 | −0.0472 | −0.0032 | −0.0001 | −0.006 | −0.003 |
| | 6 | −0.0776 | −0.0037 | −0.0001 | −0.007 | −0.003 |
| | 9 | −0.0993 | −0.0043 | −0.0002 | −0.003 | +0.001 |
| | 12 | −0.1127 | −0.0054 | −0.0003 | −0.005 | +0.000 |

**Holds.** The sum rule comes out 0.5000 at the bond length (0.4999 to 0.5000 up to R = 3, 0.494 at R = 7), so the closed form of H138 stood on firm ground, and the moving part computed with our own sum agrees with it to the last figure shown. The standing and mixed parts are −0.027 to −0.034 micro-units for HD⁺ (stated: −0.02 to −0.03; v = 3 and 4 are over by 0.002 and 0.004) and −0.0030 to −0.0057 for DT⁺ (stated: −0.002 to −0.004; v = 0 to 7 inside, v = 8 to 12 over by up to 0.002). **Our rough figure in between was wrong by a factor of 4** (c′ is 1.4 at the bond length, not 0.3 to 0.5: three pieces of like sign add in amplitude); the figure written first, read off from the DT⁺ leftover scaled by nine, was the right one. With these parts the 13 DT⁺ levels lie within 0.004 micro-units of the T₂⁺ line (mean 0.000; the scatter is that of the published-less-computed differences themselves) and the five HD⁺ levels +0.001 to +0.012 above it, which is where like nuclei of that mass should sit: H₂⁺ lay 0.011 to 0.013 above the line and D₂⁺ 0.000 to 0.005 (H137). That last is a reading, not a test; the test of it is the ladders of H₂⁺ and D₂⁺ against the line. (Done in H140: the reading fails. H₂⁺ has no such offset up its ladder, and the +0.005 of HD⁺ stands unexplained.) Two things to be kept in mind: c′ grows without bound as the nuclei part (the gap between the even and the odd cloud closes, 28 at R = 7), so for levels reaching far out this way of counting must fail, the cloud going over to the heavier nucleus; and at R = 2 we find b′ = −c′/2 to four figures, which holds at no other R we computed and which we take for a coincidence without having looked further.

## H140. The ladders against the line

*Statement:* H139 read the small leftover of HD⁺ (+0.001 to +0.012 micro-units above the T₂⁺ line) as "where like nuclei of that mass should sit", from two levels each of H₂⁺ and D₂⁺ (0.011 to 0.013 and 0.000 to 0.005 above the line), and named the test: the whole ladders. Published levels: Karr and Hilico, arXiv:quant-ph/0701139, their tables for H₂⁺, D₂⁺ and HD⁺ (J = 0), computed here with their masses (proton 1836.15267261, deuteron 3670.4829652); the line is the T₂⁺ remainder of H137 against the level's energy, now drawn as a smooth curve through its 17 points (H138 and H139 joined them by straight pieces, which can be 0.0015 off). Predictions, written before the comparison: H₂⁺ lies between +0.005 and +0.03 micro-units above the line at every level from v = 0 to 9; D₂⁺ between −0.003 and +0.010 from v = 0 to 12, with a mean under a third of that of H₂⁺; HD⁺ with all the unlike parts between −0.01 and +0.02 from v = 5 to 10.
*Test:* `python3 analyzer/hypotheses.py ladders_against_the_line`.
*Result* (off the line, micro-units; published less computed runs from −0.90 to −1.42 in all three, as for T₂⁺):

| v | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H₂⁺ | +0.007 | +0.011 | +0.002 | +0.007 | +0.001 | −0.001 | −0.006 | −0.000 | −0.001 | +0.000 | | | | +0.0020 |
| D₂⁺ | +0.001 | +0.003 | +0.002 | −0.000 | +0.000 | +0.002 | −0.003 | −0.001 | +0.000 | −0.002 | +0.001 | −0.001 | −0.001 | +0.0001 |
| HD⁺ | +0.005 | +0.009 | +0.006 | −0.001 | +0.013 | −0.001 | +0.004 | +0.002 | +0.005 | +0.008 | +0.008 | | | +0.0053 |
| the unlike parts of HD⁺ together | −0.078 | −0.173 | −0.259 | −0.335 | −0.403 | −0.463 | −0.514 | −0.558 | −0.594 | −0.623 | −0.644 | | | |

**The prediction for H₂⁺ is refuted:** only 3 of its 10 levels (v = 0, 1, 3) are inside the foretold band; the mean is +0.002 and the upper levels sit on the line or just below. The offset we read from its two lowest levels was mostly scatter, and with it the reading of H139 falls: there is no leftover of like nuclei going as 1/M² at the size we thought. **The predictions for D₂⁺ and for HD⁺ hold:** D₂⁺ is within 0.003 of the line at all 13 levels (mean +0.0001), and the six higher levels of HD⁺ are between −0.001 and +0.008 while the unlike parts grow to −0.64.

What the four ladders show together: 47 published levels (H₂⁺ 10, D₂⁺ 13, HD⁺ 11, DT⁺ 13; `ladders_on_one_line`), spanning 70 000 micro-units each and masses from 1836 to 5497, lie within 0.013 micro-units of one line taken from a fifth ion, with nothing fitted but that line, which is the error of our own curve. The scatter from level to level, about 0.005 (it is not smooth in v: HD⁺ has −0.001, +0.013, −0.001 at v = 3, 4, 5), is of the size at which our curve, computed every 0.1 in R and joined smoothly, can be trusted, 5 parts in 10⁹ of an energy unit; we have not tested that it is the curve, only that the coarser grid of H137 gave hops forty times larger. **Unexplained:** HD⁺ sits +0.005 above the line on average (9 of 11 levels above), where H₂⁺ and D₂⁺ give +0.002 and 0.000; if real, the unlike parts are overdone by about 0.004, which would be a seventh of the standing part or one to five per cent of the whole. One candidate, of the right sign and not computed: the nuclei's own energy in the denominators of the unlike term, as in H136.

**Second part: is the scatter our curve's joining?** (`ladders_finer_curve`.) Written before the run: with the curve and all parts computed every 0.05 in R the scatter of H₂⁺ and of HD⁺ about their means (0.0045 and 0.0039, root mean square) falls below 0.002. **Refuted:** 0.0041 and 0.0044, and the pattern from level to level stays (H₂⁺: +0.006, +0.008, +0.001, +0.004, −0.001, −0.003, −0.006 against +0.007, +0.011, +0.002, +0.007, +0.001, −0.001, −0.006). So the sentence above about the curve's joining was wrong; the scatter sits at fixed places in R.

**Third part: the count of Gaussians kept** (`ladders_other_cut`). Of the Gaussians those nearly expressible by the others are dropped (below 10⁻¹⁰ of the largest), and the count kept changes some 40 times along the curve. Written before the run: with the limit at 10⁻⁹ the pattern changes, the values of H₂⁺ and HD⁺ moving by at least 0.003 level by level, while the means stay within 0.003. **The first holds, the second does not:** the pattern changes altogether and the scatter rises to 0.0163 (H₂⁺), 0.0056 (D₂⁺), 0.0106 (HD⁺); the means move to +0.011, +0.002, +0.011. The scatter is the dropping.

**Fourth part: the counter-test** (`ladders_tighter_cut`). Written before the run: with the limit at 10⁻¹¹ the scatter of H₂⁺ and of HD⁺ falls below 0.003 and the curve's error at its lowest point falls; at 10⁻¹² nothing foretold (round-off might take over).

| limit | 10⁻⁹ | 10⁻¹⁰ | 10⁻¹¹ | 10⁻¹² |
|---|---|---|---|---|
| Gaussians kept | 45 to 98 | 53 to 102 | 60 to 104 | 66 to 106 |
| T₂⁺ lowest level, published − computed | −1.050 | −0.892 | −0.855 | −0.788 |
| scatter H₂⁺ / D₂⁺ / HD⁺ | 0.0163 / 0.0056 / 0.0106 | 0.0045 / 0.0015 / 0.0039 | 0.0039 / 0.0018 / 0.0024 | 0.0027 / 0.0009 / 0.0012 |
| mean H₂⁺ / D₂⁺ / HD⁺ | +0.011 / +0.002 / +0.011 | +0.0020 / +0.0001 / +0.0053 | +0.0006 / −0.0001 / +0.0044 | +0.0006 / +0.0000 / +0.0047 |

At 10⁻¹¹ HD⁺ is inside the stated 0.003 and H₂⁺ is not (0.0039); the curve's error falls as foretold; at 10⁻¹² the scatter falls further and nothing breaks. With the limit at 10⁻¹² the ladders read (off the line, micro-units): H₂⁺ +0.0067, +0.0036, +0.0004, +0.0003, +0.0015, +0.0003, −0.0005, −0.0022, −0.0029, −0.0009; D₂⁺ +0.0018, +0.0012, +0.0008, −0.0009, +0.0005, +0.0009, −0.0006, −0.0005, −0.0000, −0.0003, −0.0008, −0.0012, −0.0007; HD⁺ +0.0057, +0.0044, +0.0032, +0.0024, +0.0047, +0.0047, +0.0043, +0.0044, +0.0050, +0.0051, +0.0074. Two things now stand clear of the scatter: H₂⁺ runs smoothly from +0.007 down to −0.003 (D₂⁺ the same shape a quarter the size), a small leftover of like nuclei after all, of another shape than the one H139 guessed; and **HD⁺ sits +0.0047 above the line at every level, which is real** and was not shaken by any of the four limits (+0.0053, +0.0044, +0.0047; H141 takes it up). The limit in the code is left at 10⁻¹⁰, as all the numbers above this part were made with it. (For whoever reruns it: with the code as it stands after the mends of H142 and H147, the first part at the limit 10⁻¹⁰ gives means +0.0001, −0.0002, +0.0041 and scatters 0.0037, 0.0014, 0.0039 for H₂⁺, D₂⁺, HD⁺, where the table above has +0.0020, +0.0001, +0.0053 and 0.0045, 0.0015, 0.0039: differences inside the scatter, and no verdict changes. At 10⁻¹² the final code gives +0.0006, +0.0000, +0.0045 and 0.0027, 0.0009, 0.0012.)

## H141. The nuclei's energy in the unlike term's denominators

*Statement:* with the limit at 10⁻¹², HD⁺ sits +0.0047 micro-units above the T₂⁺ line at every level (H140). H140 named a candidate: as for the lag (H136), the nuclei's own energy belongs in the denominators of the unlike term's moving part, which makes it smaller by κ²·∫a2u(R)·[u″²/M + (U − E)u′²] dR with a2u = Σ_n p_n²/gap_n². Prediction, written before the run (from H136, where the like correction was +0.005 for H₂⁺ at both levels, 1 % of the lag at v = 0 and not growing with it): about +0.001 at every level of HD⁺ (between +0.0005 and +0.002); so it accounts for at most a third of the +0.0047, and HD⁺ stays more than +0.003 above the line on average.
*Test:* `python3 analyzer/hypotheses.py unlike_denominators` (limit 10⁻¹²).
*Result:* a2u = 0.52 at R = 1 and 1.11 at R = 2.

| HD⁺ v | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| the correction | +0.0010 | +0.0010 | +0.0010 | +0.0010 | +0.0009 | +0.0009 | +0.0008 | +0.0008 | +0.0008 | +0.0007 | +0.0006 |
| off the line with it | +0.0047 | +0.0034 | +0.0022 | +0.0014 | +0.0038 | +0.0038 | +0.0035 | +0.0036 | +0.0042 | +0.0044 | +0.0067 |

**Holds** (`unlike_denominators_small`): the correction is +0.001 and does not grow, a fifth of what was to be explained; HD⁺ stays +0.0038 above the line on average. **That +0.004 is unexplained.** It is about a seventh of the standing part of H139 (−0.027 to −0.034) and nearly as constant up the ladder, so that part is where we would look first: its own denominators, or what the differences of shifted and tilted clouds leave out.

Checked afterwards: with the mend of H142 applied to the unlike parts as well (one count of Gaussians kept across the difference in R) nothing moves: c′ and b′ are the same to four figures and HD⁺ stays +0.0047 above the line (scatter 0.0012). At this limit DT⁺, with its unlike parts, is on the line within 0.001 (+0.0007, +0.0002, +0.0002, −0.0005, +0.0002, +0.0007, 0.0000, −0.0002, +0.0009, +0.0002 for v = 0 to 9). Seen afterwards, not tested: set against what like nuclei of HD⁺'s mass would show (between H₂⁺ and D₂⁺: about +0.004 at v = 0 falling to −0.002 at v = 10), the excess of HD⁺ grows from about +0.002 to +0.009 up the ladder, some 1.5 to 2.5 % of its unlike parts, so the missing piece may go with the moving part rather than the standing one; a ninth of it in DT⁺ would be under 0.001 and would not show.

## H142. A fault in the standing part, found and mended

*Statement:* the runs of H140 and H141 with other limits showed, in passing, the muonic numbers of H135 and H136 moving by more than they should: the standing part for ppμ came out −1129, −1114, −1148, −1088 and −1605 micro-units under five settings that ought to agree, and with the limit at 10⁻⁹ c2(2.5) came out 0.173 against 0.088. The cause, ours: the standing part rests on a second difference of the cloud in R, (ψ(R + d) − 2ψ(R) + ψ(R − d))/d² with d = 0.01, and where the count of Gaussians kept differs between R − d, R and R + d the cloud takes a small step that the division by d² blows up. Mended: one count kept across each difference. Predictions, written before the run: with that, c2(2.5) at the limit 10⁻⁹ is 0.088 within 0.002, and the standing part of ppμ agrees within 1.5 % between the limits 10⁻¹⁰ and 10⁻¹² (within 5 % at 10⁻⁹). What the muonic ions are then left with after all parts was not foretold.
*Test:* `python3 analyzer/hypotheses.py standing_part_fault`.
*Result:* c2(2.5) at 10⁻⁹: 0.0882.

| | the standing part, H135 | mended, limit 10⁻⁹ | 10⁻¹⁰ | 10⁻¹² | the mixed part | left with both (H135 said) | left after the denominators (H136 said) |
|---|---|---|---|---|---|---|---|
| ppμ | −1129.4 | −1093.2 | −1088.9 | −1087.6 | −295.9 | +270.3 (+311.0) | +128.6 (+169.3) |
| ddμ | −290.8 | −277.9 | −276.3 | −276.0 | −82.3 | +64.6 (+79.2) | +21.3 (+35.8) |
| ttμ | −130.6 | −123.8 | −123.0 | −122.9 | −37.2 | +27.4 (+35.0) | +6.4 (+14.0) |

**Both predictions hold** (`mended_standing_agrees`): the three limits now agree within 0.5 %, the two tighter ones within 0.12 %. **The standing part of H135 was 3.6, 5.0 and 5.8 % too large**, and what the three muonic ions are left with after every part we have computed is +129, +21 and +6 micro-units (0.29, 0.09 and 0.04 % of the whole distance from "nuclei at rest, then vibration"), not +169, +36 and +14. Times M² that is 0.0101, 0.0067, 0.0045, and times M³ 0.090, 0.119, 0.120: it falls faster than (m/M)², more nearly as the third power for the two heavier. The lag, the mixed part, the denominators' correction and everything said of H₂⁺, D₂⁺, T₂⁺, HD⁺ and DT⁺ are untouched within the figures given (their standing part is 0.03 micro-units or less). The sections of H135 and H136 carry correction notes; their tables are left as they were printed. One wobble remains unexplained: c2(1.0) is 0.0785 and 0.0784 under the limits 10⁻⁹ and 10⁻¹², and 0.0819 under 10⁻¹⁰.

How it was found is worth a line: not by checking H135, whose step sizes we did check, but because a later question (why do the ladders scatter?) made us vary a setting we had taken for harmless.

**Second part, the wobble that was left** (`python3 analyzer/hypotheses.py standing_part_same_space`). Suspected: with one count kept, the combinations kept can still differ (two nearly dependent combinations trading places between R − d and R + d). Second mend: the very combinations of Gaussians kept at the middle R are used at R − d and R + d as well. Written before the run: c2(1.0) is 0.0785 within 0.0005 under all three limits, and the standing part of ppμ is within 0.3 % of −1088 under all three. **Both hold, to the last figure:** c2(1.0) = 0.0784 and the standing parts −1087.63, −275.97, −122.85 under the limits 10⁻⁹, 10⁻¹⁰ and 10⁻¹² alike. This is now what the code does. The final account for the three muonic ions, at the limit 10⁻¹⁰ (`muonic_remainders_small`): left with both second-order parts +269.1, +64.3, +27.3; after the denominators +127.4, +21.0, +6.2 micro-units, which is 0.29, 0.09 and 0.04 % of the whole distance. (The figures in the first part and in the notes of H135 and H136 differ from these by up to 1.3 micro-units; the small spread that remains between limits, 0.6 at most, is the curve's own.) Found on the way and mended: in our code the switch for the unlike parts was overwritten by a variable of the same name, so those parts were computed in every run whether asked for or not; no number was touched by it, only time. Checked last (30 Nov 2026): with the code as it now stands (both mends, the switch working) the heaviest command, `standing_denominator`, gives again every figure printed in H140 (at the limit 10⁻¹²), H141, H143 and H144.

## H143. How far up the ladder the count holds

*Statement:* the standing part of the unlike term has the gap between the even and the odd cloud below the line, and that gap closes as the nuclei part (c′ is 1.4 at the bond length, 28 at R = 7); in the end the cloud goes over to the heavier nucleus and a count in powers of (1/M₁ − 1/M₂) must fail. Where? Test: the published HD⁺ levels up to v = 19 (arXiv:quant-ph/0701139; v = 20 to 22 lie above the top of the T₂⁺ line) against the T₂⁺ line taken from 30 published levels (arXiv:2507.12243), limit 10⁻¹², the curve and all parts computed every 0.1 out to R = 12, the vibration on a grid out to R = 28. Predictions, written before the run: HD⁺ stays within 0.02 micro-units of the line up to the level whose vibration reaches R = 7; beyond that the standing part grows fast (to the order of a micro-unit) and overdoes it, so that by the level reaching R = 9 HD⁺ is off the line by more than 0.1, on the positive side. The T₂⁺ ladder itself, between v = 17 and 29, stays smooth (neighbours within 0.06) as far as its levels stay inside R = 10.
*Test:* `python3 analyzer/hypotheses.py unlike_up_the_ladder`.
*Result:* T₂⁺, published less computed, v = 0 to 29: −0.788, −0.876, −0.951, −1.017, −1.076, −1.131, −1.181, −1.225, −1.264, −1.296, −1.320, −1.335, −1.343, −1.343, −1.336, −1.328, −1.318, −1.306, −1.296, −1.287, −1.281, −1.278, −1.279, −1.280, −1.281, −1.279, −1.272, −1.259, −1.244, −1.239 (the top level reaches R = 11.2): smooth, neighbours within 0.09 at the bottom and 0.015 from v = 10 on.

| HD⁺ v | reaches to R | c′ there | the moving part | the standing and mixed parts | off the line | off the line without the standing and mixed parts |
|---|---|---|---|---|---|---|
| 0 | 3.1 | 2.0 | −0.051 | −0.027 | +0.006 | −0.021 |
| 4 | 4.1 | 3.4 | −0.369 | −0.034 | +0.005 | −0.029 |
| 8 | 5.1 | 6.5 | −0.547 | −0.047 | +0.005 | −0.042 |
| 10 | 5.6 | 9.7 | −0.585 | −0.060 | +0.008 | −0.052 |
| 12 | 6.3 | 16 | −0.588 | −0.080 | +0.009 | −0.071 |
| 13 | 6.7 | 22 | −0.575 | −0.097 | +0.011 | −0.086 |
| 14 | 7.1 | 31 | −0.552 | −0.120 | +0.013 | −0.107 |
| 15 | 7.6 | 46 | −0.518 | −0.155 | +0.016 | −0.140 |
| 16 | 8.2 | 77 | −0.473 | −0.214 | +0.019 | −0.195 |
| 17 | 9.0 | 150 | −0.415 | −0.319 | +0.025 | −0.295 |
| 18 | 10.0 | 380 | −0.342 | −0.548 | +0.039 | −0.510 |
| 19 | 11.7 | 1640 | −0.255 | −1.209 | +0.112 | −1.097 |

**The first prediction holds, the second is refuted, and in the good direction:** HD⁺ is within 0.02 micro-units of the line up to v = 16, whose vibration reaches R = 8.2, not only to R = 7; at the level reaching R = 9.0 it is +0.025 off, not more than 0.1; and +0.11 is reached only at v = 19, reaching R = 11.7, where c′ is a thousand times its value at the bond length and the standing part, −1.21 micro-units, still carries 91 % of the departure (`count_holds_far`). The side was foretold rightly: the parts are overdone, by 7 to 9 % of the standing part from v = 16 on. So the count in powers of (1/M₁ − 1/M₂) does not break at a place; it wears thin gradually, and over twenty levels of HD⁺, from the lowest to within 0.0013 of the breaking of the bond, the published energies are met within 0.11 micro-units with nothing fitted but the line. The moving part meanwhile falls again above v = 12 (the vibration slows as the bond stretches), so that near the top the standing part is the whole of the effect. What takes the 7 to 9 % is not computed; the candidate of H141 fits here better than it did below, since at R = 9 to 10 the gap below the line (about 10⁻³) is no larger than the vibration's own quantum there, and the nuclei's energy in the denominator, which makes the term smaller, can no longer be a small correction.

## H144. The nuclei's energy in the standing part's denominator

*Statement:* up the HD⁺ ladder (H143) the levels drift above the T₂⁺ line: +0.005 at the bottom, +0.019 at v = 16, then +0.025, +0.039 and +0.112 at v = 17, 18, 19. Candidate named there: the gap to the odd cloud, which stands below the line in the standing part, closes to about 10⁻³ at R = 9 to 10, no more than the vibration's own quantum there, and the nuclei's own energy must be added to it. To first order, for the lowest odd state alone (it carries nearly all of c′ far out), the standing amplitude s₁u/gap₁ costs the nuclei (1/M)·∫(d/dR[s₁/gap₁])²u² dR, and the term is smaller by κ²/M times that (the same algebra as in H136, where Ku = 0 leaves only the slope of the factor in front of u). Predictions, written before the run, from a rough figure (the share is 0.8/(M·gap₁) with gap₁ = 4R·e^(−R−1): 3 % at R = 7, 10 % at R = 8.2, 20 % at R = 9, 50 % at R = 10): under 0.001 micro-units for v up to 8; +0.010 to +0.025 at v = 16 and +0.02 to +0.05 at v = 17, bringing v = 12 to 17 to within 0.01 of the +0.005 the lower levels show; at v = 18 and 19 the first correction is too much (no longer small) and overshoots.
*Test:* `python3 analyzer/hypotheses.py standing_denominator` (settings as in H143).
*Result:* the gap to the odd state is 0.435, 0.101, 0.0213, 0.0093, 0.0040, 0.0017, 0.0007, 0.0003, 0.0001 at R = 2, 4, 6, 7, 8, 9, 10, 11, 12 (the rough formula gives 0.0094, 0.0039, 0.0016 at 7, 8, 9); that state's share of c′ is 0.74 at R = 2, 0.91 at 4, 0.97 at 6 and over 0.99 from 8 on.

| HD⁺ v | 8 | 10 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|
| the standing and mixed parts | −0.047 | −0.060 | −0.080 | −0.097 | −0.120 | −0.155 | −0.214 | −0.319 | −0.548 | −1.209 |
| the correction | +0.0001 | +0.0001 | +0.0003 | +0.0005 | +0.0009 | +0.0016 | +0.0035 | +0.0090 | +0.0308 | +0.1886 |
| as a share of the part | 0.001 | 0.002 | 0.004 | 0.005 | 0.007 | 0.011 | 0.017 | 0.028 | 0.056 | 0.156 |
| off the line before | +0.005 | +0.008 | +0.009 | +0.011 | +0.013 | +0.016 | +0.019 | +0.025 | +0.039 | +0.112 |
| off the line with it | +0.005 | +0.007 | +0.009 | +0.010 | +0.012 | +0.014 | +0.015 | +0.016 | +0.008 | −0.076 |

**Mixed.** Holding: the correction is nothing up to v = 8 (under 0.0001), and at v = 19 it overshoots (+0.19 against a drift of +0.11), as a first correction must when the nuclei's energy is no smaller than the gap. Not holding: at v = 16 and 17 it is +0.0035 and +0.0090, three to five times less than our rough figure (which put the whole weight of the vibration at its outer reach; the shares are 1.7 and 2.8 %, not 10 and 20 %), and at v = 18 it does not overshoot but takes four fifths of the drift (`standing_denominator_share`). So the candidate is real and of the right sign, it accounts for the steep rise at the top two levels, and it does not account for the slow drift below them: with it the levels run from +0.005 at the bottom to +0.015 at v = 16 to 17, a drift of about 5 % of the standing part, on top of the +0.004 that H141 left unexplained at the bottom. Both stand open. What has been shown about HD⁺ in H138 to H144, with nothing fitted but the line: the effect of the nuclei being unlike, from 0.08 micro-units at the lowest level to 1.5 at v = 19, is accounted for within 0.02 up to v = 17.

## H145. The muonic ions with unlike nuclei, foretold

*Statement:* everything needed seemed built: the chain for like nuclei of mass 2μ (left with +127, +21, +6 micro-units for ppμ, ddμ, ttμ), and the unlike term in its parts with their first corrections (H138 to H144). In the muonic ions κ is some two hundred times larger than in HD⁺ (κ² = 7.9·10⁻⁴ for pdμ against 1.9·10⁻⁸), so this tries the count in powers of (1/M₁ − 1/M₂) where it is no longer small. The published energies of pdμ, ptμ and dtμ had not been looked up. Foretold, before the run and the lookup: the unlike parts together are between −300 and −1500 micro-units for pdμ and ptμ and between −30 and −150 for dtμ; and the published energy is the computed one (all parts) plus what like nuclei of that mass are left with (read between the three like ions by a power of the mass: about +60, +45, +12), within 40 micro-units for pdμ and ptμ and within 5 for dtμ.
*Test:* `python3 analyzer/hypotheses.py unlike_muonic_foretold`; then the published values were fetched (30 Nov 2026): Frolov and Wardlaw, arXiv:1008.3010, table I (the same paper and masses as our three like ions).
*Result* (energies in the muon's units, parts in micro-units):

| | pdμ | ptμ | dtμ |
|---|---|---|---|
| 2μ; κ² | 11.838; 7.9·10⁻⁴ | 13.313; 1.4·10⁻³ | 21.288; 8.8·10⁻⁵ |
| computed as like nuclei of mass 2μ | −0.5115507082 | −0.5177248239 | −0.5384632989 |
| the moving part; its denominators' correction | −112.5; +35.5 | −216.2; +64.0 | −18.2; +4.2 |
| the standing and mixed parts | −2011.6 | −3356.7 | −176.4 |
| the lowest odd state's denominator, first correction | +4640.4 | +4024.0 | +28.5 |
| foretold published value (all of the above, plus +60.3, +44.4, +12.3) | −0.508938579 | −0.517165175 | −0.538612996 |
| published | −0.512711796502 | −0.519880089783 | −0.538594975061 |
| published − foretold | −3773 | −2715 | +18.0 |
| the true effect of the nuclei being unlike (published − like, less what like nuclei are left with) | −1221 | −2200 | −144 |
| the second order without the last correction | −2089 | −3509 | −190 |

**Refuted on every count, and the run said so before the lookup:** for pdμ and ptμ the first correction for the nuclei's energy in the standing part's denominator is larger than the part it corrects (`correction_exceeds_the_part`), which is the mark of a count that has broken down, and the foretold values, made by the recipe as written, land above even the energy of like nuclei. They miss the published energies by 3773 and 2715 micro-units (stated: 40), and dtμ by 18 (stated: 5). The stated ranges for the unlike parts fail too (−2089, −3509, −190).

What the numbers show once the published values are in: the true effect of the nuclei being unlike is −1221, −2200 and −144 micro-units, and the second order alone gives 1.71, 1.60 and 1.32 times that. It is not that κ is large: the moving part, which is the whole of the story at the bottom of HD⁺, is small here (−77, −152, −14 with its correction). It is that the muon's ions are wide: their vibration reaches out to where the gap between the even and the odd cloud, which stands below the line in the standing part, is smaller than the nuclei's own energy (in H₂⁺-like ions that happens only near the breaking of the bond, H143; here it is so in the lowest state). For dtμ the first correction still works after a fashion (−190 + 28 = −162 against −144, 12 % over); for the two ions with a proton it does not. The remedy is known in kind, and is the next thing to compute: not a term added to one curve, but the vibration solved on the even and the odd curve together, coupled by the unlike term, so that the nuclei's energy is in the denominator from the start. **Written down now, for that test:** the two curves solved together give the three effects, −1221, −2200, −144, within 10 %.

## H146. The even and the odd curve solved together

*Statement:* H145 found the count in powers of (1/M₁ − 1/M₂) broken for the muonic ions with unlike nuclei, the gap to the odd cloud being smaller than the nuclei's own energy where the standing part lives, and wrote down, before this was built: the vibration solved on the two curves together, coupled by the unlike term, gives the three effects (−1221, −2200, −144 micro-units for pdμ, ptμ, dtμ) within 10 %. Built here: two vibrations χ_g, χ_u, on the even curve and on the odd one (the even curve plus the gap), coupled by κ·[p(R)·d/dR + s(R)] with p and s the lowest odd state's amplitudes of H139, so that the nuclei's energy stands in the denominator from the start; the other odd states are left to the second order. Not in it: the odd curve's own first-order term (the even one's is used for both), and the like parts of second order between the two curves. A check is built in, foretold before the run: for HD⁺ at v = 0 the two curves together give what the count gave where it worked, −0.077 micro-units, within 3 %.
*Test:* `python3 analyzer/hypotheses.py two_curves_together` (8000 and 16000 points for the vibration: the same to the last figure shown).
*Result* (micro-units):

| | the two curves together less the even one alone | the same by the second order | the other odd states (second order) | the whole unlike effect so computed | the true effect (H145) | ratio | the odd curve's share of the state |
|---|---|---|---|---|---|---|---|
| HD⁺ v = 0 (the check) | −0.0691 | −0.0702 | −0.0076 | −0.0767 | (the count: −0.0769) | | 2·10⁻⁷ |
| pdμ | −1414.2 | −1889.2 | −234.9 | −1649.1 | −1221.4 | 1.35 | 0.011 |
| ptμ | −2444.8 | −3154.8 | −418.0 | −2862.8 | −2199.7 | 1.30 | 0.018 |
| dtμ | −145.2 | −168.3 | −26.3 | −171.5 | −143.9 | 1.19 | 0.0009 |

**The check holds** (`two_curves_check`): for HD⁺ the two curves together give −0.0767 where the count of H139 and H141 gave −0.0769, and the difference between the coupled solution and its own second order, +0.0011, is the denominators' correction that H141 computed separately (+0.0010). So the coupled machinery says the same as the count where the count is good. **The prediction for the muonic ions is refuted:** the effects come out 35, 30 and 19 % too large, not within 10 %. Solving the two curves together does what it was meant to (it takes a quarter off the lowest odd state's second order: −1889 becomes −1414), and brings the overshoot down from 71, 60 and 32 % to 35, 30 and 19 %, but something as large again is missing. Named, not computed: the odd curve's own first-order term (if the odd cloud follows the nuclei less easily than the even one, its curve lies higher than we put it and mixes less); the other odd states, here −235, −418 and −26 by a second order that leaves the nuclei's energy out of the denominators, where for these ions it is a tenth or more of the gap; and the uncertainty of the "true effect" itself, which rests on reading what like nuclei of that mass would be left with between three ions (+60, +44, +12; a third of that either way would not close the account). The odd curve carries one to two per cent of the state in the ions with a proton: the cloud has begun to go over to the heavier nucleus even in the lowest state.

**Correction (H147, 30 Nov 2026):** the unlike coupling in the tables of H145 and of this section was not scaled as the like terms are, which makes the muonic unlike parts 8.6, 7.7 and 4.8 % too large. Scaled, the second order of H145 is −1923, −3259, −182 (1.57, 1.48, 1.26 times the true effect, not 1.71, 1.60, 1.32) and the two curves together give −1519, −2661, −164 (1.24, 1.21, 1.14, not 1.35, 1.30, 1.19). The verdicts stand; the HD⁺ check is unmoved (−0.0767).

## H147. The odd curve's own first-order term, and a fault in the scale

*Statement:* in H146 the odd curve was the even one plus the gap, with the even cloud's ⟨−∇_R²⟩/M on both; the two curves together then gave 1.35, 1.30, 1.19 times the true effect of the nuclei being unlike in pdμ, ptμ, dtμ. Here the odd cloud's own ⟨−∇_R²⟩ is computed (its change as the nuclei part and as their axis turns, as H122 did for the even cloud) and put on the odd curve. Predictions, written before the run: the odd cloud, with a node between the nuclei, changes more as they move, so its bracket is larger than the even cloud's by 0.05 to 0.5 at R = 2 to 4 (we were not sure of the sign); the odd curve then lies higher, mixes less, and the ratios fall below 1.25, 1.22, 1.15, but not to within 10 % for the two ions with a proton; the HD⁺ check is unmoved within 1 %.
*Test:* `python3 analyzer/hypotheses.py odd_curve_own_term`.
*Result:*

| R | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| ⟨−∇_R²⟩, the even cloud | 0.182 | 0.175 | 0.183 | 0.202 | 0.222 | 0.236 | 0.247 | 0.249 | 0.250 |
| the odd cloud | 2.061 | 0.578 | 0.359 | 0.296 | 0.270 | 0.259 | 0.251 | 0.250 | 0.250 |
| of which the turning | 2.011 | 0.548 | 0.300 | 0.222 | 0.190 | 0.176 | 0.167 | 0.166 | 0.166 |

The odd cloud's bracket is larger by 0.40, 0.18 and 0.09 at R = 2, 3, 4, as foretold, nearly all of it the turning: close in, the odd cloud is a p state lying along the axis, and turning the axis costs it L(L + 1)/R² = 2/R² (2.011 at R = 1). Both tend to ¼ far apart. With it the ratios fell from 1.350, 1.301, 1.192 to 1.284, 1.244, 1.157: **in the right direction, and each just short of what we foretold** (1.25, 1.22, 1.15); HD⁺ unmoved (−0.0767).

**Second part, a fault of ours in the unlike term's scale**, found on thinking the remaining third over and written down before the rerun: since H133 the chain works in lengths shortened by s = 1/(1 + m/4μ) (the reduced mass first); there the like terms carry 1/(M + m/2) and an overall s, and the unlike term must carry κ·s likewise. We had put κ, so every unlike part since H138 was too large by 1/s² (`kappa_scale`): 0.04 % in HD⁺ and 0.02 % in DT⁺, which is nothing in the figures given, but 8.6, 7.7 and 4.8 % in pdμ, ptμ and dtμ. Foretold: the ratios become 1.18, 1.16, 1.10 within 0.01. **Holds exactly:**

| | the two curves together (odd curve's own term, κ scaled) | the other odd states | the whole | the true effect | ratio |
|---|---|---|---|---|---|
| pdμ | −1227.6 | −216.3 | −1443.9 | −1221.4 | 1.182 |
| ptμ | −2155.7 | −388.3 | −2544.0 | −2199.7 | 1.157 |
| dtμ | −133.8 | −25.1 | −158.9 | −143.9 | 1.104 |

(What is still over was found in H151: the terms with the like parts once and the unlike coupling twice; and the accident suspected at the end of this section is explained there.) So the account for the unlike muonic ions, step by step and with nothing fitted: the second order, 57, 48 and 26 % too much; the two curves together, 24, 21 and 14 %; with the odd curve's own first-order term, 18, 16 and 10 %. What is still over, 222, 344 and 15 micro-units, is of the size of "the other odd states" (−216, −388, −25), which are still counted by a second order without the nuclei's energy in the denominators; whether that is where it sits we have not tested, and the "true effect" itself leans on what like nuclei of these masses would be left with (+60, +44, +12), read between three ions. Checked under the other limit for linear dependence (10⁻¹¹ for 10⁻¹², the run of H148's second part): the three ratios are the same to the figures given, 1.182, 1.157, 1.104, and what the like muonic ions are left with is +127.4, +21.0, +6.3 for +127.5, +21.0, +6.3. Seen afterwards, and set down with H135's lesson in mind (there a part fitted alone to 1 % by accident): without "the other odd states" the two curves together would stand at 1.005, 0.980 and 0.930 times the true effect. Those states are there (in HD⁺ they are a tenth of the effect, and the check needs them to come out at −0.0767), so we take this for an accident until something shows otherwise. In HD⁺ the corrected scale moves nothing that was said: the levels' distances from the line change by 0.0006 at most (v = 19: +0.1117 for +0.1123), and the mean of H140 and H141 is +0.0045 for +0.0047.

## H148. The two curves together, tried where the answer is known

*Statement:* for the muonic ions the two curves solved together (H146, H147) still give 10 to 18 % too much, but there the "true effect" leans on a reading between three ions. Up the HD⁺ ladder there is no such weakness: the published levels are good to 14 figures, the line is known, and the count in powers of (1/M₁ − 1/M₂) wore thin near the top (H143: +0.019, +0.024, +0.038, +0.112 micro-units off the line at v = 16, 17, 18, 19, where the low levels sit at +0.005), its first correction overshooting at v = 19 (H144). If the two curves solved together are the right remedy, they take that drift away. Foretold before the run: with the two curves together (the odd curve's own term, κ scaled) and the other odd states by second order, every HD⁺ level from v = 0 to 19 lies between −0.003 and +0.013 micro-units from the line, v = 17, 18 and 19 included.
*Test:* `python3 analyzer/hypotheses.py two_curves_up_the_ladder` (settings as in H143).
*Result* (micro-units):

| v | the two curves together | its own second order | the other odd states | the whole | the count of H143 | off the line by the count | off the line by the two curves | the odd curve's share |
|---|---|---|---|---|---|---|---|---|
| 0 | −0.0690 | −0.0702 | −0.0076 | −0.0767 | −0.0779 | +0.0057 | +0.0045 | 2·10⁻⁷ |
| 3 | −0.3075 | −0.3096 | −0.0253 | −0.3328 | −0.3350 | +0.0023 | +0.0001 | 9·10⁻⁷ |
| 6 | −0.4621 | −0.4654 | −0.0485 | −0.5106 | −0.5139 | +0.0041 | +0.0008 | 2·10⁻⁶ |
| 9 | −0.5435 | −0.5484 | −0.0740 | −0.6174 | −0.6225 | +0.0049 | −0.0002 | 2·10⁻⁶ |
| 12 | −0.5628 | −0.5704 | −0.0971 | −0.6600 | −0.6677 | +0.0091 | +0.0014 | 4·10⁻⁶ |
| 14 | −0.5537 | −0.5642 | −0.1075 | −0.6612 | −0.6718 | +0.0129 | +0.0023 | 6·10⁻⁶ |
| 16 | −0.5611 | −0.5769 | −0.1090 | −0.6702 | −0.6861 | +0.0187 | +0.0027 | 1·10⁻⁵ |
| 17 | −0.6074 | −0.6291 | −0.1045 | −0.7119 | −0.7338 | +0.0242 | +0.0023 | 3·10⁻⁵ |
| 18 | −0.7578 | −0.7946 | −0.0950 | −0.8528 | −0.8900 | +0.0381 | +0.0010 | 9·10⁻⁵ |
| 19 | −1.2748 | −1.3830 | −0.0788 | −1.3537 | −1.4631 | +0.1117 | +0.0023 | 4·10⁻⁴ |

(All twenty, off the line by the two curves: +0.0045, +0.0028, +0.0013, +0.0001, +0.0021, +0.0016, +0.0008, +0.0003, +0.0003, −0.0002, +0.0014, +0.0002, +0.0014, +0.0014, +0.0023, +0.0028, +0.0027, +0.0023, +0.0010, +0.0023.)

**Holds, and more closely than stated** (`two_curves_take_the_drift`): every level from the lowest to v = 19, which lies 0.0013 below the breaking of the bond and reaches out to R = 11.7, is within 0.0045 micro-units of the line; at v = 19, where the count missed by 0.112, the two curves miss by 0.0023. The effect of the nuclei being unlike runs from 0.077 to 1.35 micro-units over these levels and is accounted for to 0.003, with nothing fitted but the line.

Two things fall out besides. **The +0.004 of the lower levels, left unexplained in H141 and H144, is gone too:** the two curves together give less than their own second order by +0.0012 at v = 0 (what H141 computed, +0.0010), but by +0.0049 at v = 9 and +0.0076 at v = 12, where H141's first correction said +0.0007; that correction took the factor in front of the vibration as slowly changing, which it is not, and so caught the nuclei's energy in the denominators only at the lowest level. What we noticed in H141 after the fact, an excess of about 1 % of the moving part growing up the ladder, was this. And what is left now, +0.0045 at the bottom falling to about +0.001 and rising slightly to +0.002 to +0.003, has the shape and size that like nuclei show (H₂⁺ runs from +0.007 to −0.003, D₂⁺ from +0.002 to −0.001, H140): for HD⁺ no unlike remainder can be told apart from that.

**Second part, the settings it rests on** (`python3 analyzer/hypotheses.py two_curves_other_limit`; H142's lesson). Foretold before the run: more points in the vibration, a longer box and another shift in the search for the level move no level by more than 0.0005 micro-units; with the limit for linear dependence at 10⁻¹¹ instead of 10⁻¹² no level's distance from the line moves by more than 0.002, and all twenty stay within 0.006.

| v | the whole unlike effect, as above | 16000 points | box to R = 32 | shift 3·10⁻⁶ |
|---|---|---|---|---|
| 0 | −0.07666 | −0.07666 | −0.07666 | −0.07666 |
| 10 | −0.63833 | −0.63842 | −0.63833 | −0.63833 |
| 17 | −0.71193 | −0.71206 | −0.71193 | −0.71193 |
| 18 | −0.85280 | −0.85304 | −0.85280 | −0.85280 |
| 19 | −1.35369 | −1.35447 | −1.35369 | −1.35369 |

The box and the shift move nothing. **The number of points moves v = 19 by 0.0008, more than the 0.0005 we foretold** (the others by 0.0002 or less); the step's error falls as its square, so the settled value is about −1.3547 and v = 19 lies +0.0033 from the line, not +0.0023. With the limit at 10⁻¹¹ the unlike effect itself is the same to the four figures given at all twenty levels, but the distances from the line are +0.0059 at most, so **all twenty stay within 0.006, as foretold, while two levels move by more than the 0.002 foretold**: v = 0 from +0.0045 to −0.0020 and v = 1 from +0.0028 to +0.0059 (the top three: +0.0020, +0.0014, +0.0022). That movement is not in the unlike part; it is the scatter of the like part and of the line under the limit, which H140 met (0.002 to 0.004 from level to level at these limits). So what stands firmly is this: the drift is gone and every level is within 0.006 of the line under both limits. What we wrote just above about the shape of the remainder at the lowest levels (+0.0045 falling to +0.001) is within that scatter and should not be read as found.

For the muonic ions this sharpens the question rather than answering it. The machinery that is good to 0.003 in HD⁺ over twenty levels gives 10 to 18 % too much there; what differs is that in the muonic ions "the other odd states" are large (−216, −388, −25) and counted without the nuclei's energy, which is no small thing beside their gaps, and that the "true effect" leans on what like nuclei of those masses would be left with.

## H149. The other odd states' moving part with the nuclei's energy in its denominators

*Statement:* after H147 the unlike effect in pdμ, ptμ, dtμ is still 222, 344 and 15 micro-units too large, which is the size of "the other odd states" (−216, −388, −25), counted by a second order without the nuclei's energy in the denominators. For the moving part of them the first correction can be had from what is already computed (H141's Σp²/gap² less the lowest odd state's). Foretold before the run: the lowest odd state holds about a third of the sum rule at R = 2 (the third is from memory of that line's strength, not computed before), so the other states carry 0.6 to 0.75 of the moving part, −65, −130, −11 within a quarter; their denominators' correction is relatively smaller than the whole's 30 % (their gaps are larger): +8 to +20, +15 to +40, +1 to +3. So it closes at most a tenth of what is over, and the ratios stay above 1.16, 1.14, 1.08: the standing part of the other states is where the rest must be looked for. HD⁺ check: moved by less than 0.0005.
*Test:* `python3 analyzer/hypotheses.py other_odd_states_moving`.
*Result:* the lowest odd state's share of the sum rule, 2p₁²/gap₁, is 0.808, 0.959, 0.860, 0.704, 0.353 at R = 1, 2, 3, 4, 6.

| (micro-units) | the other odd states in all | of which the moving part | its denominators' first correction | the whole unlike effect with it | the true effect | ratio before | ratio with it |
|---|---|---|---|---|---|---|---|
| HD⁺ v = 0 | −0.00765 | −0.00282 | +0.00002 | −0.07665 | (the count: −0.0769) | | |
| pdμ | −216.3 | −21.8 | +3.3 | −1440.6 | −1221.4 | 1.182 | 1.179 |
| ptμ | −388.3 | −40.9 | +5.7 | −2538.3 | −2199.7 | 1.157 | 1.154 |
| dtμ | −25.1 | −3.1 | +0.3 | −158.6 | −143.9 | 1.104 | 1.102 |

**The conclusion we foretold holds, by a wider margin than we thought, and both figures we gave on the way to it were wrong** (`other_states_moving_small`). The lowest odd state holds 0.96 of the sum rule at R = 2, not a third: the third we remembered is that line's strength averaged over the directions of the axis, and along the axis it is three times that (the memory was of a different quantity, which is what a remembered number is worth). So the other odd states carry only 0.21, 0.20 and 0.18 of the moving part (−22, −41, −3, where we said −65, −130, −11), and their denominators' correction, 15, 14 and 11 % of that, is +3.3, +5.7 and +0.3, under the ranges we gave. It closes 1.5 % of what is over. The HD⁺ check moves by 0.00002. (At the limit 10⁻¹¹ for linear dependence every figure of this section is the same to the last digit given.)

What this leaves: nine tenths of "the other odd states" is their standing part (−194, −347, −22), which is of the size of what is over (222, 344, 15), is counted with no nuclear energy in its denominators, and cannot be corrected from the sums we hold: it needs the states one by one, or a third and a fourth curve solved together with the two. That is the next test. (Corrected the same night: we first wrote here that the turning of the axis reaches clouds of another symmetry about the axis. It does not. The turning in one direction alone does, but the two directions across the axis together cancel that part, as they must: the whole state has no angular momentum, so every in-between cloud is symmetric about the axis. The other odd states are then the higher odd clouds of the same kind, which the sum in `unlike_parts` already runs over; what the next test needs is their amplitudes p_n(R), s_n(R) and gaps one by one, followed through R where their order may change, and it is not known how well round Gaussians on the axis hold the higher ones.)

**The other candidate set aside, by arithmetic alone** (`like_remainder_cannot_close`; no new run). The "true effect" is the published energy less the one computed for like nuclei of mass 2μ (−1161.1, −2155.3, −131.7 micro-units) less what like nuclei of that mass are left with, which we read between ppμ, ddμ and ttμ (+60, +44, +12). For our computed effects to be right, like nuclei of masses 11.84, 13.31 and 21.29 would have to be left with +279.5, +383.0 and +26.9. But ppμ, at the lighter mass 8.88, is left with +127.5, and ddμ, at 17.75, with +21.0, and the remainder falls with the mass (+127.5, +21.0, +6.3 at 8.88, 17.75, 26.58): each of the three would need more than its lighter like neighbour has. So unless what like nuclei are left with rises and falls between the masses we hold, the reading between three ions cannot be what is wrong, for any of the three; the excess is in the unlike part as we compute it.

## H150. The two curves together up the DT⁺ ladder

*Statement:* the two curves together on the other ion whose published levels we hold, DT⁺ (13 levels, v = 0 to 12; H138 had them within 0.007 micro-units of the line by the count, with the coarser settings of that day). The nuclei are less unlike than in HD⁺ (κ² a ninth), so the test is a weak one, and is set down as a check of consistency, not as a new finding. Foretold before the run: the two curves differ from the count by less than 0.002 at every level, and all thirteen lie within 0.004 of the line.
*Test:* `python3 analyzer/hypotheses.py two_curves_dt` (settings as in H143 and H148).
*Result* (micro-units):

| v | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| the unlike effect, two curves | −0.0104 | −0.0248 | −0.0381 | −0.0503 | −0.0615 | −0.0718 | −0.0811 | −0.0894 | −0.0969 | −0.1034 | −0.1091 | −0.1139 | −0.1178 |
| the same by the count | −0.0106 | −0.0249 | −0.0383 | −0.0505 | −0.0618 | −0.0721 | −0.0814 | −0.0898 | −0.0973 | −0.1039 | −0.1096 | −0.1144 | −0.1184 |
| off the line by the count | +0.0011 | +0.0008 | +0.0008 | −0.0001 | +0.0005 | +0.0011 | +0.0004 | +0.0000 | +0.0009 | +0.0006 | +0.0004 | +0.0003 | +0.0003 |
| off the line by the two curves | +0.0010 | +0.0007 | +0.0006 | −0.0003 | +0.0003 | +0.0008 | +0.0001 | −0.0003 | +0.0005 | +0.0002 | −0.0000 | −0.0002 | −0.0003 |

**Holds** (`dt_ladder_two_curves`): the two ways of counting differ by 0.0002 to 0.0006, growing up the ladder as in HD⁺ (the nuclei's energy in the denominators, half a per cent of the effect here), and all thirteen levels lie within 0.0010 micro-units of the T₂⁺ line either way; the mean by the two curves is +0.0002. With the settings of today (the limit at 10⁻¹², the curve computed finely to R = 12, the line from 30 levels) the 0.007 of H138 has become 0.001. The published DT⁺ levels stop at v = 12, far below where the count wore thin in HD⁺, so this says nothing about the top of the ladder.

**Repeated at the limit 10⁻¹¹** (the run of H148's second part, with the final code): the unlike effect by the two curves is the same to the four figures given at all thirteen levels; the distances from the line are −0.0007, +0.0014, −0.0007, +0.0018, −0.0013, +0.0007, +0.0015, −0.0017, +0.0009, +0.0008, −0.0009, −0.0005, +0.0001. So under both limits all thirteen lie within 0.0018, inside the 0.004 foretold; the 0.0010 above is the better of the two limits and not a figure to lean on, the difference being the like part's scatter from level to level (H140, H148).

**A first look for the next test, and a pattern seen afterwards** (`python3 analyzer/hypotheses.py third_curve_first_look`; a look, not a test). Supposed beforehand: the second odd state holds more than half of the other odd states' standing sum at R = 2 to 4. It does not:

| R | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| the standing sum over the other odd states | 0.822 | 0.364 | 0.281 | 0.288 | 0.377 |
| the second odd state's share of it | 0.16 | 0.24 | 0.26 | 0.25 | 0.18 |
| its gap (the lowest odd state's) | 1.21 (0.89) | 0.85 (0.44) | 0.66 (0.21) | 0.55 (0.10) | 0.45 (0.02) |

Three quarters or more of that sum lies above the second odd state, spread over some fifty states of the set, with gaps two to many times the lowest odd state's. Taking the nuclei's energy into such denominators can then hardly take off what it took off the lowest state's part (a quarter), so **a third curve is not likely to close the account either**, and the candidate we named above is weakened by our own look. Seen afterwards, in the figures already on the table: what is over, as a share of the true effect, is 0.179, 0.154 and 0.102 for pdμ, ptμ, dtμ, and times the mass M + m/2 of the chain (12.34, 13.81, 21.79) that is 2.21, 2.13 and 2.22: the same within 5 % (`excess_goes_as_inverse_mass`). An excess going as 1/M is what a missing cross term between the unlike coupling and the like second order would give (the count so far has κ² to all orders for the lowest odd state, and the like terms to 1/M², but nothing of order κ²/M beyond the denominators); in HD⁺ such a term would be 0.09 % of the effect, 0.00007 micro-units at v = 0, which is why nothing of it shows there. (Between the lightest and the heaviest of the three the excess falls as the mass to the power −0.995. It does not follow κ², which would be the mark of the next order in the unlike coupling: κ² is largest for ptμ, 1.4·10⁻³ against 7.9·10⁻⁴ for pdμ and 8.8·10⁻⁵ for dtμ, while the excess is largest for pdμ.) The same product at the earlier stages: 7.1, 6.7, 5.7 for the second order (not a constant: there the nuclei's energy in the lowest odd state's denominator was missing, which is not a matter of 1/M alone), and 3.01, 2.90, 3.01 for the two curves together before the odd curve's own term went in. So from the moment the two curves are solved together the excess goes as 1/M, and the one term of order κ²/M we have put in since (the odd curve's own first-order term, H147) took it from 3.0/M to 2.2/M. How much the pattern leans on the reading of what like nuclei are left with (+60, +44, +12): with none of it the three products are 2.97, 2.45, 4.45; with half, 2.58, 2.29, 3.28; with all (as above), 2.21, 2.13, 2.21; with one and a half times, 1.86, 1.97, 1.23. So the three products agree only with the reading about as we made it. dtμ is the one that moves most (its effect is small beside its like remainder), and pdμ and ptμ, whose masses are close (12.3 and 13.8), say little about a power of the mass by themselves and drift apart too (by a fifth with none of the reading). The pattern therefore stands or falls with the reading; that the products meet just where we had read it, before looking for any pattern, counts for something, but not for much. This is three points and a pattern found after the fact, with the true effects themselves leaning on a reading (H135's lesson stands); it is set down as the next thing to test, with its prediction: the terms of order κ²/M, computed, come to +2.2/(M + m/2) of the effect within a quarter, for all three ions.

## H151. The whole problem solved at once, and the terms of order κ²/M

*Statement:* after H149 the unlike effect in pdμ, ptμ, dtμ by the chain (two curves together, the other odd states by second order) is 18, 15 and 10 % too large; what is over goes as 1/M, and we set down as the next test the terms with the unlike coupling twice and the like terms once (κ²/M), foretelling +2.2/(M + m/2) of the effect within a quarter. Thinking it over first gave a reason for them, which is the claim here. Far apart the cloud sits on one nucleus, and the two atoms' energies differ by

  ½ [1/(1 + m/M₂) − 1/(1 + m/M₁)] = κ / ((1 + m/M₁)(1 + m/M₂))   (`far_apart_splitting`),

while our count, the unlike coupling to first order between the two curves, gives κ/(1 + m/2M)² there (M = 2μ): too large by F = (1 + m/M₁)(1 + m/M₂)/(1 + m/2M)², about 1 + m/M. The missing factor comes from the like terms changing the cloud before the unlike coupling acts on it: one like term and one unlike, κ/M in the coupling and κ²/M in the effect. If the same holds where the bond is, the chain's unlike effect is too large by F²: 1.171, 1.150, 1.095 for pdμ, ptμ, dtμ (`far_apart_factor`), where H149 had 1.179, 1.154, 1.102 against a "true effect" that leaned on a reading.

The test does not lean on that reading, nor on any series. The whole three-body problem is solved in the chain's own Gaussians: at every R of a grid the light particle may be in any state the Gaussians hold, even or odd under the mirror through the midpoint; the nuclei's kinetic energy along R is taken between neighbouring R through the overlaps of the functions there (so that no phase or ordering of states has to be followed through R), the turning of the axis through ⟨L²⟩/R², and the unlike term −κ∇_R·∇_r in full; all integrals in closed form. Two steps in R and the limit of step zero from them. The same solver with fewer states of the light particle gives the chain's own pieces: the lowest even state alone (the curve with its first-order term), the lowest even and the lowest odd (the two curves together), all odd states with the lowest even one, all even states with the lowest odd one.

Predictions, written before the run (micro-units of the light particle's own unit): (a) the electron's ions as a check: for H₂⁺, D₂⁺ and HD⁺ (v = 0) published less computed between −1.0 and −0.6 (our curve's own error), and the unlike effect in HD⁺, against like nuclei of mass 2μ, −0.0767 within 0.002; (b) ppμ, ddμ, ttμ: published less computed between −4 and 0, where the chain is left with +127, +21, +6; (c) pdμ, ptμ, dtμ: the same; (d) the unlike effect, computed directly, −1221, −2200, −144 within 8; (e) the lowest even and lowest odd state alone give what the chain's two curves gave (−1227.6, −2155.7, −133.8) within 3, 3 and 0.5; (f) the chain's whole unlike effect (−1443.9, −2544.0, −158.9) over the direct one is F² within 0.015; (g) a supposition more than a prediction: the missing factor comes half from the even side and half from the odd, so all even states with the lowest odd one give an effect smaller in size than the two curves' by 70 to 150 (pdμ), and the pieces add (full = all odd + all even − two curves) within 15.
*Test:* `python3 analyzer/hypotheses.py whole_at_once` (a minute; 48 even and 45 odd states of the light particle kept at R = 2, never fewer than 28 and 32; steps 0.01 and 0.005 from R = 0.4 to 6 for the electron's ions, 0.02 and 0.01 from 0 to 16 for the muonic ones).
*Result:*

| | published | computed, all states | published less computed | the chain for like nuclei of this mass (2μ), less the direct like solution | odd states' share |
|---|---|---|---|---|---|
| H₂⁺ | −0.597139063079 | −0.597138147302 | −0.916 | | |
| D₂⁺ | −0.598788784304 | −0.598787892167 | −0.892 | | |
| HD⁺ | −0.597897968609 | −0.597897063583 | −0.905 | | |
| ppμ | −0.494386820249 | −0.494382909333 | −3.911 | −131.36 | |
| ddμ | −0.531111135402 | −0.531108868216 | −2.267 | −23.29 | |
| ttμ | −0.546374225614 | −0.546372401729 | −1.824 | −8.15 | |
| pdμ | −0.512711796502 | −0.512708878599 | −2.918 | −65.14 | 0.0079 |
| ptμ | −0.519880089783 | −0.519877504506 | −2.585 | −48.55 | 0.0133 |
| dtμ | −0.538594975061 | −0.538592942241 | −2.033 | −14.54 | 0.0007 |

**(a), (b), (c) hold.** The three electron ions come out 0.89 to 0.92 above the published values, which is our curve's own error (H137, H140), and the series beyond first order is −0.527 (H₂⁺) and −0.185 (D₂⁺) where the chain's parts add to −0.522 and −0.183. The six muonic energies are met within 1.8 to 3.9 micro-units, all from above, with nothing fitted and no series: **what the chain is left with for the like muonic ions (+127, +21, +6, H142) is the series cut short, not the Gaussians**; the chain lies 131, 23 and 8 below the direct solution in the same Gaussians. The 2 to 4 that remain are larger than the electron ions' 0.9, as they should be for states that reach in to small R where the Gaussians are poorer; they fall evenly with the mass, and the three unlike ions lie within 0.17, 0.23 and 0.01 of the line through the three like ones (in m/M).

The effect of the nuclei being unlike (the ion less like nuclei of mass 2μ, both solved directly; micro-units):

| | two curves (direct) | the chain's two curves (H147) | all odd states with the lowest even | all even states with the lowest odd | **all states: the direct effect** | the true effect as read in H145 | the chain's whole (H147) | chain over direct | F² far apart | (chain/direct − 1)(M + m/2) |
|---|---|---|---|---|---|---|---|---|---|---|
| HD⁺ | −0.06903 | −0.0690 | −0.07665 | −0.06898 | **−0.07656** | | −0.0767 | 1.002 | 1.0008 | |
| pdμ | −1228.82 | −1227.59 | −1378.37 | −1098.21 | **−1223.31** | −1221.4 | −1443.86 | 1.1803 | 1.1706 | 2.23 |
| ptμ | −2157.76 | −2155.72 | −2437.18 | −1961.31 | **−2201.23** | −2199.7 | −2544.02 | 1.1557 | 1.1500 | 2.15 |
| dtμ | −133.88 | −133.78 | −154.73 | −125.63 | **−144.18** | −143.9 | −158.89 | 1.1020 | 1.0948 | 2.22 |

**(d), (e), (f) hold** (`whole_at_once_referee`). The unlike effect computed directly is −1223.3, −2201.2, −144.2: the reading of H145 (through what like nuclei are left with, read between three ions) was right within 2, so H149's pattern did not stand on sand after all. The direct solver restricted to the lowest even and lowest odd state gives the chain's two curves within 1.2, 2.0 and 0.1: two programs with nothing in common but the Gaussians, one with splines and differences, the other with overlaps between neighbours. And the chain's whole effect is too large by 1.180, 1.156, 1.102, where the far-apart factor says 1.171, 1.150, 1.095: **what H149 set down holds** ((chain/direct − 1)(M + m/2) = 2.23, 2.15, 2.22, foretold 2.2 within a quarter), and nine tenths of it is the plain fact that the two atoms far apart each have their own reduced mass, which the unlike coupling taken to first order between two curves does not know. In HD⁺ the direct effect is −0.07656 against the chain's −0.0767: the same term there is 0.0001, a tenth of a per cent, which is why H148 could bring twenty levels onto the line without it.

**Where it sits (g: the first half holds, the second does not).** With all even states and the lowest odd one the effect is smaller in size than the two curves' by 131, 196 and 8.3: the lowest even cloud, changed by the like terms, couples less to the odd one. With all odd states and the lowest even one it is larger by 150, 279 and 21, where the chain's second order for the other odd states said 216, 388 and 25: the nuclei's energy in their denominators and the like terms among the odd states take off 67, 109 and 4.3. The two together take off a further 24, 40 and 2.3 beyond their sum, so the pieces do not add within 15 as we supposed. In all 222, 344, 15: what the chain had over. And **the accident suspected in H147 is explained**: the two curves alone stand at 1.005, 0.980, 0.929 times the direct effect because the other odd states (−150, −279, −21) and the other even states (+131, +196, +8) nearly undo each other; the chain had the first of these and not the second. H149's first look is borne out as well: a third curve would have added to what was over, not closed it.

**Second part, the settings it rests on** (`python3 analyzer/hypotheses.py whole_other_settings`; H142's lesson). Foretold before the run: steps twice as coarse move the energies by less than 0.3 and the unlike effects by less than 0.05 (muonic) and 0.0002 (HD⁺); the ends of the grid move nothing by more than 0.01 (muonic) and 0.0002 (HD⁺); the limit for linear dependence (10⁻¹¹ and 10⁻¹³ for 10⁻¹², applied here to the even and the odd combinations apart, which is not quite the chain's way) moves the energies by less than 0.2 and the unlike effects by less than 0.1 and 0.0002.

| published less computed | H₂⁺ | HD⁺ | HD⁺ unlike effect | ppμ | pdμ | pdμ unlike effect |
|---|---|---|---|---|---|---|
| as in the first part | −0.9158 | −0.9050 | −0.07656 | −3.911 | −2.918 | −1223.307 |
| steps twice as coarse | −0.9155 | −0.9047 | −0.07656 | −3.910 | −2.918 | −1223.307 |
| shorter grid (to R = 5 from 0.6; muonic to 12) | −0.9158 | −0.9050 | −0.07656 | −4.919 | −3.173 | −1223.155 |
| longer grid (muonic to 20) | | | | −3.907 | −2.917 | −1223.308 |
| limit 10⁻¹¹ | −0.9761 | −0.9674 | −0.07656 | −3.942 | −2.950 | −1223.308 |
| limit 10⁻¹³ | −0.8935 | −0.8825 | −0.07656 | −3.895 | −2.902 | −1223.307 |

The steps and the limit hold as foretold (the limit moves the energies by 0.02 to 0.06, the Gaussians being a little more or fewer, and the unlike effects by 0.001 at most). **The grid's outer end does not:** stopping at R = 12 moves ppμ by 1.0 micro-unit and the unlike effect of pdμ by 0.15. These states are loosely bound and their tails long (the weight beyond R = 12 is some 10⁻⁵); we had reckoned the tail from R = 0 and not from where the motion turns. Foretold then for a grid to R = 20: less than 0.02, 0.01 and 0.005 from the grid to 16. Found: 0.004, 0.001, 0.001. So the grid to 16 is long enough, and the figures of the first part stand.

## H152. Does what is over go as 1/M? A ladder of made-up masses

*Statement:* H149 saw the 1/M in three ions, through a reading; H151 measured it in the same three without the reading and gave a reason. Three ions with masses between 12 and 22 cannot tell a power of the mass. Here the masses are made up: proton and deuteron with the muon, both nuclei 2, 4 and 8 times heavier, and proton with triton and deuteron with triton 4 times heavier; the chain (two curves together with the odd curve's own term, the other odd states by second order) against the whole problem solved at once. Foretold before the run: in all of them (chain/direct − 1)(M + m/2) lies between 2.0 and 2.4, and chain/direct agrees with F² within 0.012 divided by the factor the masses were raised by.
*Test:* `python3 analyzer/hypotheses.py mass_ladder` (the chain's settings as in H143; the direct solution as in H151).
*Result* (micro-units):

| masses | M + m/2 | the chain: two curves | the other odd states | the whole | direct: two curves | all states | chain over direct | F² | (chain/direct − 1)(M + m/2) |
|---|---|---|---|---|---|---|---|---|---|
| p:d (pdμ itself) | 12.34 | −1227.59 | −216.27 | −1443.86 | −1228.82 | −1223.31 | 1.1803 | 1.1706 | 2.23 |
| p:d × 2 | 24.18 | −301.96 | −57.18 | −359.13 | −302.18 | −329.09 | 1.0913 | 1.0849 | 2.21 |
| p:d × 4 | 47.85 | −77.22 | −14.91 | −92.13 | −77.26 | −87.96 | 1.0474 | 1.0424 | 2.27 |
| p:d × 8 | 95.21 | −20.57 | −3.87 | −24.45 | −20.58 | −23.85 | 1.0251 | 1.0211 | 2.39 |
| p:t × 4 | 53.75 | −138.17 | −26.66 | −164.83 | −138.24 | −158.14 | 1.0423 | 1.0376 | 2.27 |
| d:t × 4 | 85.65 | −8.99 | −1.70 | −10.70 | −9.00 | −10.41 | 1.0277 | 1.0235 | 2.38 |

**The first prediction holds** (`ladder_product`): over a factor of eight in the mass the product stays between 2.21 and 2.39, so what the chain has over does go, in the main, as 1/M, and the two programs' "two curves" agree within a thousandth at every rung. **The second is refuted:** the distance from chain/direct to F² is 0.0097, 0.0064, 0.0050, 0.0040 up the ladder, where we said it would halve at each rung; the product creeps up (2.21 to 2.39). A part of what is over falls more slowly than 1/M.

**Second part: in pieces.** Foretold: the piece through the other even states, over the two curves' effect and times M + m/2, is the same at every rung, between 1.2 and 1.4 (a pure 1/M); the piece through the other odd states (direct, less the chain's second order for them), so scaled, rises up the ladder, from 0.67 to between 0.75 and 1.0: there the slower part would sit, the nuclei's energy in the denominators of the other odd states going as the vibration's energy and not as 1/M.

| piece, over the two curves' effect, times M + m/2 | p:d | × 2 | × 4 | × 8 | p:t × 4 | d:t × 4 |
|---|---|---|---|---|---|---|
| through the other even states | 1.31 | 1.33 | 1.37 | 1.44 | 1.37 | 1.43 |
| through the other odd states | 0.67 | 0.71 | 0.73 | 0.76 | 0.74 | 0.75 |
| the two together, beyond their sum | 0.25 | 0.39 | 0.51 | 0.62 | 0.52 | 0.60 |

Neither piece is a pure 1/M, and the slower part is not where we put it. The even piece rises by a tenth over the ladder and leaves the band we gave at the top rung (1.44); the odd piece rises by an eighth, into the band (0.76) but by less than the reason we gave would make it; and the piece we had not thought of, what the other even and the other odd states do together beyond their sum, more than doubles (0.25 to 0.62): as a share of the effect it falls only about as the square root of the mass. So the plain statement is this: the chain's excess is 2.2 to 2.4 over M + m/2 for masses from 12 to 95, most of it the far-apart factor F² (2.1), and the rest a mixture of powers of the mass which we have measured and not derived. For the ions that exist the direct solution makes the question moot: it has every such term in it.

## H153. What the chain is left with for like nuclei, term by term

*Statement:* For ppμ, ddμ, ttμ the chain (the curve, its first-order term, then to second order the lag, the standing and the mixed part with only the gap in the denominators, and for the lag the first correction for the nuclei's energy in the denominators, H136) lies 131.4, 23.3, 8.1 micro-units below the direct solution of H151. Of that 4.2, 1.5, 0.8 is in the first-order stage (the two programs' lowest state alone), which leaves 127.2, 21.8, 7.4 for what comes after. Seen in H151's numbers before this test was thought out, so a pattern after the fact: that remainder over the direct solution's part beyond first order is 0.55, 0.55, 0.53 over M + m/2, one order in m/M further on. The claim: in the exact second order the denominator is the gap plus K, the nuclei's own energy while the cloud is in the other state; the chain has K to first order for the lag only, with the other states frozen, and lacks the other states' own first-order term, above all their turning with the axis, ⟨L²⟩/((M + m/2) R²): they are p- and d-like along the axis, so with R near 3 and gaps near 0.6 the denominators are larger by about 0.5/(M + m/2).

*Test:* `python3 analyzer/hypotheses.py like_remainders` (and `like_remainders_other_settings`). The direct solution is taken apart on its own blocks. P is the lowest even state at every R, Q all the other even states; χ, E₀ the lowest state in P alone; w = H_QP χ what couples it to Q. To second order in w the energy is E₂ = −w·(H_QQ − E₀)⁻¹w, and H_QQ − E₀ = gap + K with K in three kinds: U₀(R) − E₀, the nuclei's radial kinetic energy in Q, and the other states' turning with the axis. Odd orders in w vanish; the fourth is worked out, and the rest is what remains to the full solution. w is split into the part with χ′ (the lag) and the part with χ (standing). Two steps and the limit of step zero.

Foretold before the run: (a) the gap-only parts agree with the chain's within 0.5 %; (b) K's first term for the lag without the turning is the chain's denominators' correction (+141.71, +43.32, +21.01) within 15 %; (c) the turning's first term, all parts, is between half and one and a half times 127.2, 21.8, 7.4; (d) the other two kinds to first order for the standing and mixed parts together are smaller than half of (c); (e) all the rest (K beyond its first term, fourth order and on) is smaller in size than a third of the remainder; (f) (c) over the gap-only second order, times M + m/2, is the same for the three ions within 15 %; (g) the fourth order is below 20, 3, 1.5 in size and what is beyond it below 1.

**A fault of ours in the first run.** The whole second order, the fourth and the rest came out sound at once (they add to the direct solution to 1e-9 micro-units), but the gap-only standing part came 15 % larger than the chain's (−1251 for −1088, ppμ), moved by 4 % when the step was halved, and K's first term for it was 290000 micro-units, thirtyfold more at half the step. At R = 2 and R = 3 alone the same blocks give the chain's a, c2, b to the fourth decimal at every step from 0.04 to 0.001, and at three limits for linear dependence. So the trouble was at the R where the count of Gaussians kept changes (27 times along the grid): there our taking apart took the second difference of the lowest state across the change, H142's fault once more. The direct solution itself takes no such difference, it uses only the overlaps. Mended as in H142: for the parts, the lowest state at R + h and R − h is found in the same combinations of Gaussians as at R. In the rewriting we put a wrong sign into the fourth order; the check printed beside it (zero when right) showed 320, and the sign was put back before any number was used. Applying K twice crosses the changes of count again, so the series in K term by term stops at its first term; what is beyond comes from the whole denominators less the first two terms.

*Result* (micro-units; direct, step zero; the chain at the same limit, 1e-12):

| gap-only second order | lag | standing | mixed |
|---|---|---|---|
| ppμ direct (chain) | −1034.09 (−1034.90) | −1088.70 (−1087.63) | −296.21 (−295.92) |
| ddμ | −430.45 (−430.48) | −276.18 (−275.97) | −82.31 (−82.27) |
| ttμ | −248.56 (−248.56) | −122.93 (−122.85) | −37.20 (−37.18) |

| with whole denominators | lag | standing | mixed | together | fourth order | beyond |
|---|---|---|---|---|---|---|
| ppμ | −889.64 | −1003.13 | −252.41 | −2145.18 | −4.11 | −0.11 |
| ddμ | −385.28 | −263.83 | −72.94 | −722.05 | −1.38 | −0.01 |
| ttμ | −226.80 | −119.09 | −33.63 | −379.51 | −0.60 | −0.00 |

| the account: direct less chain | ppμ | ddμ | ttμ |
|---|---|---|---|
| lag (the chain's with its correction: −893.19, −387.16, −227.55) | +3.55 | +1.89 | +0.75 |
| standing (the chain has no correction) | +84.50 | +12.14 | +3.76 |
| mixed (the chain has no correction) | +43.51 | +9.33 | +3.55 |
| the grid's own coupling less the mended parts | −0.20 | −0.12 | −0.08 |
| fourth order (reshaping of χ −10.13, −1.99, −0.76; its norm +6.02, +0.61, +0.16) | −4.11 | −1.38 | −0.60 |
| sixth order and on | −0.11 | −0.01 | −0.00 |
| sum | +127.14 | +21.85 | +7.38 |
| to be accounted for | +127.19 | +21.83 | +7.38 |

| what in the denominators does it (ppμ; ddμ; ttμ) | lag | standing | mixed | together |
|---|---|---|---|---|
| the other states' turning, everything else in place | +24.16; +5.86; +2.40 | +80.98; +11.43; +3.55 | +5.36; +0.73; +0.21 | +110.50; +18.02; +6.15 |
| all but the turning, from the gap-only value | +120.29; +39.32; +19.37 | +4.58; +0.91; +0.30 | +38.45; +8.64; +3.37 | +163.32; +48.88; +23.04 |
| what the chain has (the lag's first correction) | +141.71; +43.32; +21.01 | none | none | |

| K's first term (ppμ; ddμ; ttμ) | lag | standing | mixed |
|---|---|---|---|
| U₀ − E₀ | +7.19; +6.40; +3.82 | −37.80; −5.41; −1.82 | −3.36; +1.30; +0.76 |
| radial kinetic energy | +140.48; +38.69; +17.80 | +44.46; +6.50; +2.16 | +48.18; +8.22; +2.88 |
| turning | +33.66; +7.37; +2.89 | +88.48; +12.01; +3.67 | +5.03; +0.78; +0.23 |

**(a), (b), (c), (f), (g) hold; (d) and (e) are refuted.** (a): with the mend the nine gap-only parts agree with the chain's within 0.10 %, two programs that share only the Gaussians. (b): the lag's first term without the turning is +147.66, +45.09, +21.62, the chain's frozen one 4 % smaller. (c): the turning's first term is +127.16, +20.16, +6.78, that is 1.00, 0.92, 0.92 of the remainder (the 1.00 is an accident: see (e)). (f): over the gap-only second order and times M + m/2 it is 0.493, 0.466, 0.449, within a tenth but falling steadily. (g): the fourth order is −4.1, −1.4, −0.6 and what is beyond −0.11 and less; the cloud's weight in the other states is 0.28, 0.09, 0.04 %. (d) refuted for ddμ and ttμ: the other two kinds give +51.5, +10.6, +4.0 for the standing and mixed parts, more than half the turning for two of the three. The reason we gave holds for the standing part only (there U₀ − E₀ and the kinetic energy cancel to +6.7 for ppμ); for the mixed part the kinetic energy stands alone, +48. (e) refuted for all three: K beyond its first term is −52.5, −9.0, −3.2, and with the fourth order the rest is −56.7, −10.3, −3.8, more than a third of the remainder. For one level the sign is certain (`first_term_overshoots`: the first term of the series always takes away too much).

So the answer, in whole denominators and with nothing fitted (`like_remainder_account`): **the chain's lag is right, by a cancellation** (its first correction is 21 too large for ppμ, since the whole effect of the nuclei's energy is smaller than its first term, and it lacks the turning, +24); **the standing part lacks the other states' own turning with the axis** (+81.0 of its +84.5); **the mixed part lacks the vibration's energy in its denominators** (+38.4 of its +43.5); and the fourth order takes 4.1 back. The turning in all three parts is 87, 83, 83 % of the remainder and, over the whole second order, 0.48, 0.46, 0.44 divided by M + m/2: that is the one order in m/M seen beforehand, and it was the claim. What the claim missed is that the series in the nuclei's energy is not one to stop after a term: its first terms that the chain lacks add to +179, +31, +11, four tenths more than the remainder, and the terms beyond take three tenths of that back. Putting first terms into the chain would therefore overshoot; the whole denominators are needed, and they are what the direct solution has.

**The settings.** Steps twice as coarse, and the limit 1e-11 and 1e-13 for 1e-12 (the count then changes 29 and 26 times at other R): every mended part, the turning with everything else in place and the fourth order move by less than 0.01 micro-units; the whole second order with the grid's own coupling by 0.15; K's first term for the standing and mixed parts by 0.6. The same run on a second machine (Modal) agrees within 0.004. Left open here: the 4.2, 1.5, 0.8 micro-units by which the chain's first-order stage lies below the direct solution's lowest state alone (it moves between 4.1 and 4.3 with the settings), taken up in H154, where the spline we suspected turns out to be the least of it; and the series in K beyond its first term, which we have only as a whole.

## H154. The first-order stage in the two programs

*Statement:* For like nuclei the chain's first stage (the curve U(R) with the first-order term ⟨−∇_R²⟩/(M + m/2) added, then the vibration) lies 4.2, 1.5, 0.8 micro-units below the direct solution's lowest state alone (ppμ, ddμ, ttμ; H153), in the same Gaussians. The direct solution uses the curve and the overlaps between neighbouring R at every 0.01 or 0.02; the chain computes curve and bracket every 0.1 from R = 0.3 to 12 and draws a cubic spline through them, with 1/R − 2 below 0.3 and −½ + c/R⁴ beyond 12, a vibration grid to R = 14, the limit for linear dependence on all the Gaussians at once, and the bracket from clouds at R ∓ 0.01. Foretold before the run: the fault is on the chain's side and is the spline through points 0.1 apart. (1) The direct solution's own curve and bracket, splined through all its points and put on the chain's vibration grid (A), give its lowest state alone within 0.3, and a grid to R = 16 changes less than 0.1; (2) the chain's stage built anew here (D) gives the chain's printed −0.4922374827, −0.5303867733, −0.5459929680 within 0.05; (3) sampling 0.1 apart with the chain's ends (C) lowers A by 3 to 5 (ppμ), 1 to 2 (ddμ), 0.5 to 1.1 (ttμ), most of it through the curve; (4) with points 0.05 apart less than 0.5, 0.2, 0.1 is left; (5) curve and bracket agree point by point between the two ways within 0.05 micro-units and 1·10⁻⁴.
*Test:* `python3 analyzer/hypotheses.py first_order_stage`.
*Result* (micro-units):

| what is swapped in | ppμ | ddμ | ttμ |
|---|---|---|---|
| the chain less the direct solution (to be explained) | −4.170 | −1.458 | −0.763 |
| A: the direct solution's curve and bracket, splined through every 0.01, less its lowest state alone | +0.024 | −0.039 | −0.027 |
| the grid to R = 16 for 14 | −0.098 | −0.000 | −0.000 |
| the chain's lower end: 1/R − 2 below R = 0.3 | −2.729 | −0.666 | −0.200 |
| the chain's upper end: −½ + c/R⁴ and bracket ¼ beyond 12 | +0.000 | +0.000 | +0.000 |
| points 0.1 apart (both ends as the chain) | −0.172 | −0.202 | −0.192 |
| the chain's own values for curve and bracket, turning in closed form | −0.176 | −0.096 | −0.066 |
| the bracket's turning part from the cloud turned by 0.01, as in the chain | −1.117 | −0.455 | −0.277 |
| the chain's stage rebuilt with all of this, less the chain's printed value | +0.000 | +0.000 | +0.000 |
| weight of the vibration below R = 0.3 | 3.0·10⁻⁵ | 6.6·10⁻⁶ | 1.9·10⁻⁶ |

**(1) and (5) hold, (3) and (4) are refuted, (2) holds only once the rebuilding is faithful.** The cause is found and it is not the spline: with points 0.05 apart 2.84, 0.73, 0.25 is still there. Two things in the chain's first stage do it (`first_stage_account`). **The lower end.** Below R = 0.3 the chain puts 1/R − 2, the two nuclei merged into one; the curve in our Gaussians is higher than that by 0.022 at R = 0.1, 0.071 at 0.2 and 0.127 at 0.29, so the chain's curve drops by 0.13 at R = 0.3. The electron's ions never come there. The muonic ones do, with a weight of 3·10⁻⁵ for ppμ, and that weight times the drop is the −2.73 (first order gives −2.77, −0.67, −0.20). **The turned cloud.** The chain takes ⟨L²⟩ from how little the cloud overlaps itself turned by the angle 0.01. That always falls short (`turned_cloud_underestimates`), here by 2·10⁻⁶ at R = 1, 5·10⁻⁶ at R = 2, 3·10⁻⁵ at R = 6 and 1·10⁻⁴ at R = 10, going as the angle squared (2·10⁻⁵ and 1·10⁻⁶ at R = 2 for the angles 0.02 and 0.005): the sharp Gaussians on a nucleus are moved by the turning through a distance R/2 times the angle, which at large R is no longer small beside their width. The direct solution has ⟨L²⟩ in closed form. Our first rebuilding of the chain's stage had the closed form too and missed the chain's printed values by 1.1, 0.5, 0.3; with the turned cloud it gives them to the last figure printed. The curve itself is the same in both programs at all 118 points (0.0000 micro-units, although the limit is applied differently and 92 functions are kept at R = 2 in the one and 93 in the other), and the brackets agree within 7·10⁻⁶ when the turning is taken the same way.

So of what the chain was left with for like muonic nuclei, +127, +21, +6 (H142), 4.2, 1.5, 0.8 was these two faults working the other way; with a right first stage it is +123, +20, +6, and H153's account of the 127.2, 21.8, 7.4 that come after the first stage is not touched. The checks of the turning angle made in H122 (the bracket 0.47580 to 0.47582 for other steps and angles) had shown the size of it, 1 to 3·10⁻⁵ in the bracket; we took that for good enough, which it is for the electron's ions and not for the muonic ones.

**Second part: the electron's ions.** Foretold before that run: the turned cloud moves no level of H₂⁺, D₂⁺, T₂⁺ (v = 0 to 19) by more than 0.03 micro-units; points 0.1 apart move v = 0 by less than 0.05 and no level by more than 0.1; the lower end moves nothing.

| level | the turned cloud: H₂⁺, D₂⁺, T₂⁺ | points 0.1 apart: H₂⁺, D₂⁺, T₂⁺ | points 0.05 apart |
|---|---|---|---|
| v = 0 | −0.003, −0.001, −0.001 | −0.095, −0.093, −0.092 | −0.009, −0.009, −0.008 |
| v = 5 | −0.005, −0.002, −0.001 | −0.108, −0.106, −0.104 | −0.008, −0.007, −0.007 |
| v = 10 | −0.008, −0.003, −0.002 | −0.092, −0.105, −0.106 | −0.007, −0.007, −0.007 |
| v = 15 | −0.020, −0.005, −0.002 | −0.046, −0.087, −0.099 | −0.003, −0.006, −0.007 |
| v = 19 | −0.028, −0.007, −0.003 | −0.012, −0.064, −0.085 | −0.001, −0.004, −0.006 |

**The first and the third hold; the second is refuted:** the spline through points 0.1 apart lowers every level by 0.05 to 0.11 micro-units, twice what we foretold for v = 0. It is nearly the same in the three ions at a given level, so the comparisons between ions (the T₂⁺ line of H137 to H140, the unlike effects of H148 and H150) lose it, as H140's second part had found from the other side (halving the spacing did not change the scatter about the line). What it does change is the size of the curve's own error as the chain shows it: at the limit 1e-12 the chain is left with −0.82 for H₂⁺ (v = 0) where the direct solution, which has no spline, has −0.92; the 0.10 between them is this. (For the topmost level of H₂⁺, which reaches beyond R = 12, the chain's way and the fine curve differ by 5 micro-units through the continuation there; the grid to R = 14 is too short for that level either way.) The same run on a second machine (Modal) gives the same figures to the last one printed.

## H155. The grains make the block softer

*Statement:* the open item since H127, the grains' answers acting on other grains, taken first at its largest scale: all the grains together. The coupling that lets a strain lower a grain's hold (H120) and lets a leaning grain answer with sound (H123) also makes the block softer where there are grains: when the hold is lowered by e the grain leans, m_z² changes by −χ·e, and by the magnetostriction the material gives way a little more. With e = (3/2)·λ·σ/K and grains in a share f of the volume, the compliance is 1 + g·χ times what it was, with g = κ·f and κ = ((3/2)λ)²·C/K (C the modulus); κ is also 0.667 times the grain's own strain (3/2)λ over the sound's strain where the pulses meet (`coupling_two_ways`; H130), so what the sound must be to move the grains fixes how much the grains move the sound. The sound's speed is c/√(1 + g·χ(ω)) (`soft_block_is_slow`). χ differs between a grain that stands against the steady field (not written) and one that stands with it (written), so the speed depends on what is stored; it depends on the frequency, so the pulses change shape; and the grain's friction (0.1) takes sound away. One scalar wave, as everywhere from H98 on; directions are left out. Predictions, written before the run, by hand: (a) χ at rest is 0.19 for the grain against the field and 0.05 for the grain with it, the grains' own frequencies are 0.74 and 1.20, and with the field off there is nothing (the grain stands on its axis); (b) senders timed for the block with the field off, the block empty, the field on: the sound is slower by 0.097·g and a tenth of the sum at a target is lost at g between 0.1 and 0.4; (c) timed for the empty block's speed at slow swings: what is left is the change of shape and the loss, a tenth at g between 0.3 and 1.5 for pulses 10 time units wide, and at a g at least 5 times that for the width 30; (d) timed for the empty block, the block then half written: a tenth at g between 0.2 and 0.8, and wholly written at about half that g; (e) with one grain to a cell (g about 0.003) every loss is under 1 %.
*Test:* `python3 analyzer/hypotheses.py stiffness_from_the_grains` (χ(ω) two ways: the equation of motion made linear about rest, and the full equation driven by a small short pulse of two sizes; then the block of H115, 98 senders and 80 targets in two sets, each sender's pulse carried over its path with the speed and the loss of the block with grains, and the largest sum at the target over time).
*Result:* (a) how much m_z² gives when the hold is lowered:

| grain | m_z at rest | χ at rest (three ways) | own frequency | χ in step at ω = 0.05, 0.1, 0.2, 0.3 | χ lagging at the same |
|---|---|---|---|---|---|
| against the field (not written) | +0.9623 | 0.1944, 0.1944, 0.1952 | 0.733 | 0.1953, 0.1979, 0.2094, 0.2316 | 0.0014, 0.0029, 0.0068, 0.0135 |
| with the field (written) | −0.9847 | 0.0498, 0.0498, 0.0499 | 1.183 | 0.0499, 0.0502, 0.0513, 0.0531 | 0.0002, 0.0004, 0.0009, 0.0015 |
| either, field off | ±1 | 0 | | 0 | 0 |

The linear way and the driven grain agree within 0.002 where χ is as large as 0.98 (the two sizes of pulse differ by as much: the driven grain is not quite linear at its own frequency). The empty block is slower than a block without grains by 0.0972·g, the written one by 0.0249·g.

(b) to (e), the largest sum at a target as a share of the sum without grains (mean of 80 targets; the weakest target follows the mean, a little below):

| pulse width 10 | g = 0.004 | 0.018 | 0.075 | 0.32 | 1.33 | 5.6 | a tenth lost at g |
|---|---|---|---|---|---|---|---|
| (b) timed with the field off; empty, field on | 1.000 | 1.000 | 0.985 | 0.763 | 0.197 | 0.040 | 0.187 |
| (c) timed for the empty block; empty | 1.000 | 1.001 | 1.003 | 0.997 | 0.891 | 0.627 | 1.24 |
| (d) timed for the empty block; half written | 1.000 | 1.000 | 1.000 | 0.974 | 0.648 | 0.132 | 0.60 |
| (d) timed for the empty block; wholly written | 1.000 | 0.999 | 0.991 | 0.867 | 0.276 | 0.068 | 0.265 |
| timed for the block as it is, half written | 1.000 | 1.000 | 1.002 | 1.001 | 0.953 | 0.743 | 2.18 |
| the best single speed, half written | 1.000 | 1.000 | 1.002 | 1.002 | 0.959 | 0.755 | 2.35 |

| pulse width 30 | g = 0.004 | 0.018 | 0.075 | 0.32 | 1.33 | 5.6 | a tenth lost at g |
|---|---|---|---|---|---|---|---|
| (b) timed with the field off; empty, field on | 1.000 | 0.998 | 0.981 | 0.777 | 0.197 | 0.053 | 0.190 |
| (c) timed for the empty block; empty | 1.000 | 0.999 | 0.997 | 0.988 | 0.955 | 0.853 | 3.35 |
| (d) timed for the empty block; half written | 1.000 | 0.999 | 0.996 | 0.958 | 0.614 | 0.133 | 0.52 |
| (d) timed for the empty block; wholly written | 1.000 | 0.999 | 0.991 | 0.865 | 0.276 | 0.071 | 0.262 |
| timed for the block as it is, half written | 1.000 | 1.000 | 0.998 | 0.993 | 0.972 | 0.903 | over 5.6 |

The paths from sender to target are 25 to 128 pulse widths long, 69 on average, and at one target they differ by 17 widths (rms). (e) at g = 0.003: within 0.0002 of 1 in every case.

**(a), (b), (d) and (e) hold; (c) holds for the width 10 and is refuted for the width 30 (2.7 times the g, not 5 or more).** What matters is the speed. A tenth of the sum is lost when the senders have the speed wrong by 0.018 to 0.020 (`speed_tolerance_account`): the paths to one target differ by 17 widths, so that is a third of a width between the pulses. The block with the field on is slower than with it off by 9.7 % of g, and a block written full is faster than an empty one by 7.2 % of g. So the senders must time for the block as it stands, with the field on, and for the share of it that is written: at g = 0.26 writing the block full after the timing costs a tenth of the sum, at g = 0.6 writing half of it does. If the timing follows the block (one speed, measured by a pulse sent across, or the written share kept fixed by storing every bit together with its opposite; neither is tried here), what is left is the grains' own frequency: the pulse changes shape (as the square of its frequency over the grain's) and loses height to the friction (as the first power), and a tenth goes only at g = 2.2 for the width 10 and beyond 5.6 for the width 30. Our fault in (c): we took both to go as the square, which would have made the longer pulse nine times as forgiving; the loss goes as the first power, and for the width 10 the two nearly cancel at first (the sum even rises by 0.3 % at g = 0.075, the change of shape lifting the top).

What g is, from the looked-up values of H130 (κ for Terfenol-D 1.7, 5.6, 17 at B_k = 0.1, 0.03, 0.01 T; Galfenol 0.13, 0.42, 1.3), and the share of the volume that may be grain before a tenth is lost:

| material, B_k | κ | one grain to a cell: f, g | (b) field turned on after the timing | (d) half written after it | (d) wholly written after it | timing follows the block (width 10) |
|---|---|---|---|---|---|---|
| Terfenol-D, 0.1 T | 1.69 | 0.0016, 0.0027 | 0.11 | 0.35 | 0.16 | all of it |
| Terfenol-D, 0.03 T | 5.65 | 0.00015, 0.0008 | 0.033 | 0.11 | 0.047 | 0.39 |
| Terfenol-D, 0.01 T | 16.9 | 0.000016, 0.0003 | 0.011 | 0.035 | 0.016 | 0.13 |
| Galfenol, 0.1 T | 0.127 | 0.00025, 0.00003 | all of it | all of it | all of it | all of it |
| Galfenol, 0.03 T | 0.424 | 0.000023, 0.00001 | 0.44 | all of it | 0.62 | all of it |
| Galfenol, 0.01 T | 1.27 | 0.0000025, 0.000003 | 0.15 | 0.47 | 0.21 | all of it |

With one grain to a cell nothing of this is felt. With cells packed with grains (H125, H126) it is: Terfenol-D grains of 0.1 T filling a sixth of the block change the sound's speed by 2 % between empty and full, enough to lose a tenth of every write; the softest grains do it at a sixtieth. The same softening is what the reading listens for (the grain against the field answers four times as much as the one with it), so the stronger the answers, the more the block's speed follows what is stored: reading and timing pull opposite ways, and the product g is the one number for both.

Not in this test, and so not claimed: the cells differ one from the next (here only their mean is taken; a rough count from memory of how waves pass an uneven medium gives a loss under 1 % at a contrast of 4 % between cells, untested); a block written in one part and empty in another bends the paths; the answers on their way back to the listeners pass the same block; the burst of sound from a grain as it turns, which is not a small answer and is not in χ (H157); and the directions, since a real grain answers to the strain along its axis and softens the block for some waves more than others. The check with a time grid twice as fine gives the same figures to the last one printed, and two other sets of targets give a tenth lost at g = 0.194, 1.26, 0.63, 0.278 and 2.2 in the five rows for the width 10 (0.187, 1.24, 0.60, 0.265, 2.18 above).

## H156. The size of the spot that one write turns

*Statement:* how far apart must cells lie? H98 counted a cell to every pulse width cubed, with one-signed pulses, a threshold between N − 1 and N pulses, and a search on a grid half a width apart. Since H115 and H117 the threshold stands at 0.6 of the sum (the stream needs that), with pulses that swing both ways, and since H121 every place we followed other than the targets lay five widths or more from a target. The count of cells (a million in a block a hundred pulse lengths across, H130, whose table even has cells half a pulse length across) was carried along and never tried at this threshold: a fault of ours, which this test mends. 98 senders, targets in the middle half, places at the distance r from a target in 14 directions (along the axes and the diagonals). Predictions, written before the run, by hand (senders taken as evenly spread round the target, the pulse averaged over shifts from −r to r; `spot_from_the_top` for the first of it): (1) the largest sum over time at r = 0.5, 1, 1.5, 2 widths is 0.92, 0.73, 0.54, 0.41 of the sum at the target, each within 0.05; an ideal threshold at 0.6 of the sum turns everything within 1.2 to 1.5 widths, one at 0.875 within 0.5 to 0.7; (2) grains following their equation of motion turn out to the ideal radius or 0.25 short of it with pulses 30 time units wide, and stop 0.25 to 0.5 short with the width 10; (3) in the stream of forty writes one pulse length apart the spot is uneven: over 0.8 of the places at 1 width are turned, under 0.1 of those at 2.
*Test:* `python3 analyzer/hypotheses.py size_of_the_spot` (one write on a quiet block, twelve targets a set, two sets; and a first look at streams round six targets), then `python3 analyzer/hypotheses.py spot_in_the_stream` (round all forty targets, see below).
*Result:* one write on a quiet block, 168 places a radius and set (two sets; where they differ both are given):

| r, in pulse widths | 0.5 | 1 | 1.25 | 1.5 | 1.75 | 2 | 2.5 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| by hand: share of the sum | 0.921 | 0.734 | 0.633 | 0.543 | 0.469 | 0.412 | 0.329 | 0.274 | 0.206 |
| share of the sum, mean | 0.927 | 0.753 | 0.657 | 0.570 | 0.495 | 0.435 | 0.349 | 0.291 | 0.220 |
| smallest and largest by direction and target | 0.92, 0.95 | 0.73, 0.83 | 0.62, 0.78 | 0.52, 0.72 | 0.43, 0.67 | 0.35, 0.62 | 0.24, 0.54 | 0.17, 0.47 | 0.12, 0.37 |
| places past 0.6 of the sum (ideal threshold) | 1 | 1 | 1 | 0.24, 0.23 | 0.05, 0.04 | 0.006 | 0 | 0 | 0 |
| grains turned, pulse width 10 | 1 | 1 | 0.92, 0.94 | 0.08, 0.10 | 0.012, 0.006 | 0 | 0 | 0 | 0 |
| grains turned, pulse width 30 | 1 | 1 | 1 | 0.20 | 0.05, 0.03 | 0.006 | 0 | 0 | 0 |

The mean share is 0.6 at 1.41 widths and 0.875 at 0.66.

**(1) holds; (2) holds for the width 30 and is refuted for the width 10 (the grains stop less than 0.25 short of the ideal threshold); (3) half holds: 0.89 to 0.94 at 1 width, but 0.14 to 0.20 at 2, not under 0.1.** The first look at streams followed the places round six targets a set, and its two sets disagreed with a write every three pulse lengths (0.92 and 0.62 of the grains turned at 1 width, 0.06 and none at 2): six targets are too few, since a place's fate in a stream depends on what else passes its target. So a second run, round all forty targets, with a thousand places 8 widths or more from every target for comparison; places with a second target within 8 widths are left out, which leaves 319 to 348 a radius. Predictions written before it and after the first: a write every pulse length: 0.85 to 0.95 at 1 width, 0.40 to 0.55 at 1.5, 0.15 to 0.25 at 2, under 0.03 at 3, under 0.02 at 4, at 6 as far away; every 3: 0.6 to 0.95, 0.08 to 0.25, under 0.07 (at 1, 1.5, 2), under 0.02 at 3; every 6: over 0.9, 0.05 to 0.2, under 0.03, none at 3 or beyond; far places under 0.003. Grains turned, pulse width 10, the two sets:

| r, in pulse widths | 1 | 1.25 | 1.5 | 1.75 | 2 | 2.5 | 3 | 4 | 6 | far places |
|---|---|---|---|---|---|---|---|---|---|---|
| quiet block (from above) | 1 | 0.92, 0.94 | 0.08, 0.10 | 0.012, 0.006 | 0 | 0 | 0 | 0 | | |
| a write every 6 pulse lengths | 0.92, 0.99 | 0.60, 0.68 | 0.22, 0.23 | 0.065, 0.059 | 0.031, 0.016 | 0.003, 0.006 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| every 3 | 0.98, 0.87 | 0.70, 0.64 | 0.30, 0.31 | 0.14, 0.10 | 0.068, 0.039 | 0.015, 0.009 | 0.006, 0.003 | 0, 0 | 0, 0 | 0, 0 |
| every 1 | 0.94, 0.89 | 0.73, 0.78 | 0.47, 0.60 | 0.27, 0.37 | 0.14, 0.20 | 0.055, 0.056 | 0.012, 0.019 | 0, 0.003 | 0, 0 | 0, 0 |

(The ideal threshold gives a little more everywhere: 0.31 and 0.38, 0.43 and 0.42, 0.55 and 0.66 at 1.5 widths for the three streams, and 1 far place of 1000 in one set of the densest.) All forty targets are written in every stream but one target of the second set in the densest. Of the second run's predictions the far ends hold (under 0.03 at 3, none at 6, far places clean) and the middle is a little worse than foretold: 0.30 and 0.31 at 1.5 widths with a write every 3 (foretold at most 0.25), 0.22 and 0.23 every 6 (at most 0.2), 0.60 in one set every 1 (at most 0.55).

**The spot is 2.5 to 3 pulse widths across, and in a stream its edge is blurred both ways.** On a quiet block everything within 1.25 widths goes over and nothing at 2 (none of 336 places with the width 10, 2 of 336 with the width 30). In a stream what else is passing adds to the sum at some places and takes from it at others (the pulses swing both ways): fewer are turned at 1.25 widths than on the quiet block (0.60 to 0.78 against 0.93) and more further out, and it differs from target to target (among the targets with no other near, between none and half of the places at 2 widths in the densest stream). Where the share turned falls under one in a hundred: 2 widths on a quiet block, 2.5 with a write every 6 pulse lengths, 3 every 3, 4 every pulse length; none was found at 3, 4 and 6 widths in those three streams, of 640 to 690 places each, which says under about one in 200 and no more. A cell is written many times and has many neighbours, so a real store needs it rarer than we can count here.

What this corrects. Cells lie 2 pulse widths apart at the least, and 3 to 4 if written in a stream; a block a hundred pulse lengths across then holds 125 000, 37 000 or 15 600 cells (`cells_by_spacing`), not the million of H130, and its middle half (H98) an eighth of that. In H130's table the cell is to be read as 2 to 4 pulse lengths (2 to 4 µm for Terfenol-D grains of 0.1 T, not 0.51 µm); the stress, the energy of a write and the writes a second there do not depend on it. H98's own count stands for its own threshold (0.875 of the sum gives a spot of 0.66 widths here), but that threshold does not carry a stream (H113 to H117). The price of the stream is therefore paid twice: in strays far away (H126, H128) and in a spot twice as wide. A grain within 1 width of a target is always turned, so a cell's grains have to sit within a small part of the spacing, or be counted as one cell with their neighbours; H155's share of the volume that is grain, f, is then small of itself (a round clump half a width across in cells 3 widths apart is 0.2 % of the volume). Reading with cells this close is tried in H158. Not tried: a threshold between 0.6 and 0.875.

## H157. The burst from a turning cell

*Statement:* H155 took the grains' small answers. A grain that turns is not a small answer: its m_z² falls from 0.93 to nothing and rises again within a few of its own time units, and afterwards it rings. In the same scalar wave a clump of grains of volume V whose m_z² changes by s(t) sends a round wave as the second rate of change, and at the distance r it lowers the hold of other grains by κ·V·s″(t − r/c)/(4π·c²·r), κ as in H155. With r = ρ pulse widths, times in the grain's unit and pulses W of them wide this is e = q·W²·s″(τ − ρW)/(4πρ), where q = κ·V/width³ is the one number for the clump (`burst_at_a_neighbour`). One write on a quiet block (98 senders, twelve targets in two sets); the target's grain is followed and its s″ taken; then a grain ρ = 2, 3, 4 widths away (H156's spacings, six directions), which gets what the write leaves there and the burst when it arrives, for 33 values of q from 0.003 to 32. All grains of the clump are taken to turn together, the worst case. Predictions, written before the run: (1) the largest s″ is between 0.1 and 0.3, and the ringing afterwards is near the written grain's own frequency 1.18; (2) the lowering part of the burst lasts under 5 time units, so it turns a neighbour only by coming on top of what the write leaves there: at 2 widths with pulses 10 wide the first neighbour turns when the burst's top there is between 0.1 and 0.4, q between 0.13 and 0.5, and at 3 and 4 widths q must be at least 2 and 3 times that; (3) with pulses 30 wide the first neighbour turns at a q between a fourth and an eighteenth of that for the width 10 (W² is nine times as much); (4) a written neighbour is not turned back by any burst up to 10 times the q that turns an unwritten one.
*Test:* `python3 analyzer/hypotheses.py burst_from_a_turning_grain`, then `python3 analyzer/hypotheses.py burst_parts` (the burst cut in two, and the time step halved).
*Result:*

| pulse width | largest s″ | deepest | the top lasts (at half height) | ringing after |
|---|---|---|---|---|
| 10 | 0.137 | −0.238 | 2.4 time units | 1.19 |
| 30 | 0.101 | −0.160 | 3.2 | 0.84 |

| pulse width, distance | the write leaves there (share of the sum) | turned by the write alone | no neighbour turned up to q | first turned at q (burst's top there) | half of them at q | written neighbours turned back from q |
|---|---|---|---|---|---|---|
| 10, 2 widths | 0.442 | 0 of 72 | 1.00 | 1.33 (0.73) | 1.78 | 3.2 |
| 10, 3 | 0.321 | 0 | 1.33 | 1.78 (0.65) | 1.78 | 5.6 |
| 10, 4 | 0.252 | 0 | 1.78 | 2.37 (0.65) | 2.37 | 7.5 |
| 30, 2 | 0.442 | 0 | 0.075 | 0.100 (0.36) | 0.133 | 0.56 |
| 30, 3 | 0.321 | 0 | 0.100 | 0.133 (0.32) | 0.178 | 0.75 |
| 30, 4 | 0.252 | 0 | 0.133 | 0.178 (0.32) | 0.237 | 1.00 |

(The scan of q goes in steps of a factor 1.33, so each threshold lies between the two columns.) Above the first turning the outcome is ragged: the share turned goes up and down with q (0.90, 0.74, 0.93 at q = 3.2, 10, 32 for the width 10 at 2 widths), a grain shaken that hard ends where it happens to.

**(1) holds for the size and half for the ringing; (2) is refuted; (3) holds; (4) is refuted.** The burst is as large as foretold and short (2 to 3 time units). But it does not ride on what the write leaves at the neighbour: the first neighbour turns when the burst's top there is 0.55 to 0.73 for the width 10 and 0.27 to 0.36 for the width 30, and that is the same at 2, 3 and 4 widths, where the write leaves 0.44, 0.32 and 0.25 of the sum. So the burst does it by itself or not at all, the q needed goes as the distance (1.33 and 1.78 times from 2 to 3 and 4 widths, not the 2 and 3 times foretold), and at 2 widths it is 1.0 to 1.33, not 0.13 to 0.5: we had the burst arrive while the write's pulse is still at the neighbour, and it comes 2 widths later, when little is left. For so short a top the grain needs well over its slow threshold of 0.4 with the short pulses. With pulses 30 wide the q is 13 times smaller, inside what was foretold, but for more than the reason given: W² accounts for nine, and the rest is that a top of 0.3 is enough there. The ringing after the turning is at 1.19 for the short pulses, the written grain's own frequency, and at 0.84 for the long ones, where the write's pulse still lowers the hold while the grain rings. And a written neighbour is not safe: at 2 widths it is turned back from q 2.4 times (width 10) and 5.6 times (width 30) the first turning, in 52 of 2160 and 41 of 1512 cases up to ten times it.

After that run we read the long pulses' low threshold as the ringing's doing: 0.84 is near the unwritten neighbour's own frequency, 0.73. Written down as a prediction and tried by cutting the burst 6 time units after its top (two targets a set, neighbours at 2 widths): with the width 30 the ringing alone should turn the first neighbour at the whole burst's q or one step above and the turning alone need at least 3 times that; with the width 10 either part alone the whole burst's q or up to twice that.

| part sent | width 10: first turned at q | width 30: first turned at q |
|---|---|---|
| the whole burst | 1.33 | 0.100 |
| the turning alone (to 6 time units after the top) | 1.33 | 0.133 |
| the ringing alone (after that) | 7.5 | 0.100 |

**The reading was mostly wrong.** The turning itself turns the neighbour at both widths; with the long pulses the ringing alone also does (at the same q as the whole), but the turning alone needs only one step more, not three times; with the short pulses the ringing counts for nothing (5.6 times the q). Why a top of 0.3 to 0.5 for 3 time units is enough with the long pulses when the short ones need 0.55 to 0.73 for 2.4 we have not found; it is not what the write leaves at the neighbour (the same at all three distances). With the time step halved the thresholds for the width 10 are the same.

What it allows (`clump_that_spares_the_neighbour`): no neighbour 2 widths away is turned for q up to 1.0 (short pulses) and 0.075 (long). With κ from H155 that is a cube of solid grain 0.83 pulse widths on a side for Terfenol-D grains of 0.1 T with the short pulses and 0.35 with the long; 0.38 and 0.16 for the softest grains (0.01 T); for Galfenol of 0.1 T, with the short pulses, more than fits a cell (a cube 2 widths on a side). In length the two pulse widths give nearly the same clump (0.85 and 1.07 µm for Terfenol-D of 0.1 T): a pulse three times as long has cells three times as large and bears a clump 0.42 times as large, counted in its own widths. A clump that spares its neighbours is thus about as large as H156 lets a clump be anyway (well inside 1 width), and in cells 3 widths apart it fills 2 % of the volume, g = 0.04, far under the limits of H155. So of the three ways the grains act on each other that we have now tried (the block's stiffness, the spot, the burst), the spot is the one that binds: it sets the cells 2 to 4 widths apart, and with that the other two are met with room to spare, for these grains and in this scalar model.

Not in this test: the grains of one clump acting on each other while they turn (they are within a fraction of a time unit's travel of each other, so it is not the far wave used here); bursts from several cells of a stream arriving together (each lasts 2 to 3 time units, and a far cell's is weaker as 1/distance); grains of a clump that do not turn at the same moment, which makes the burst smaller; and directions.

## H158. Reading cells that lie close

*Statement:* H123 to H132 read cells scattered some 14 pulse widths apart. H156 put the cells 2 to 4 widths apart, and there a read's pulses reach the neighbours too (0.44, 0.32, 0.25 of the sum at 2, 3, 4 widths): they lean, and the array, which listens the way it sends, hears them with the cell it is listening to. Cells on a 5 × 5 × 5 lattice with the spacing a = 2, 3, 4, 6 widths in the middle of the block of H115 (98 senders), one grain to a cell, reading strength 0.2, pulses 10 time units wide; the 27 inner cells, which have all their neighbours, are scored, for three random patterns (81 cells a set, two sets) and for five others (empty, full, chequered, one written, one empty). A grain's answer does not depend on the other grains here (H155, H157), so what is heard is the sum of what each cell sends, and every pattern is scored from two runs (all up, all down). Read one cell at a time on a quiet block, and all 125 in a stream in random order with a read every 1 and every 3 pulse lengths. Four listeners: the plain one of H123 (the quiet up grain's answer plus a level and a slope, the line halfway); the one who knows what was sent (H132) and takes the cell alone; the same who counts every other cell in at one half; and after two rounds in which the others are counted in as they were read. And the sound heard two ways. By H157's law a small source sends the second rate of change of its m_z², s″; H123 to H132 took the heard sound as m_z² itself, s. The listening is a sum of delayed signals, so what is heard as s″ is the second rate of change of what is heard as s, and a level and a slope are exactly what that loses (`level_and_slope_vanish`): H123's listener is one who sums the sound twice and fits the two unknown constants. Both are tried. Predictions, written before the run, by hand (a neighbour's lean times how well the listening is aimed at it, summed over the lattice): (1) summed twice, on a quiet block, what the others send into a cell's read is over 0.5 of the cell's own up-less-down answer at 2 widths and under 0.2 at 6 (both less a level and a slope); (2) the plain listener on random bits, quiet block: under 80 % right at 2 and 3 widths, at least 95 % at 6; (3) the listener who knows and takes the cell alone is within 10 points of the plain one at 2 widths; (4) with the others counted in at one half: at least 90 % at 2 widths and 97 % from 3 on, and after two rounds every bit right at every spacing, in every pattern, quiet or in a stream; (5) taken as it comes the others' part is smaller at every spacing and the plain listener reads more right at 3 widths; (6) no grain is turned by any of the reading and the largest lowering of a hold stays under 0.35.
*Test:* `python3 analyzer/hypotheses.py reading_close_cells` (two sets; run on a second machine, 25 minutes a set).
*Result:* random bits, right of 162 (two sets of 81), and the others' part of the cell's own answer (the two sets):

| one read at a time, quiet block | 2 widths | 3 | 4 | 6 |
|---|---|---|---|---|
| summed twice: the others' part | 2.73, 2.93 | 1.10, 1.17 | 0.72, 0.74 | 0.33, 0.35 |
| plain; knowing, cell alone; others at one half | 87; 87; 160 | 87; 87; 162 | 97; 97; 162 | 162; 162; 162 |
| as it comes: the others' part | 0.47, 0.49 | 0.26, 0.25 | 0.17, 0.16 | 0.12, 0.12 |
| plain; knowing, cell alone; others at one half | 162; 162; 162 | 162; 162; 162 | 162; 162; 162 | 162; 162; 162 |

(Corrected in H163: the quiet block's records first began only 80 time units before the read, and the far cells, gathered with delays up to 139 to 416 time units, were heard partly from the grains' start-up ringing and the zeros before the record. With records begun early enough the figures are those above (rerun with H158's own code, records begun 620 time units before the read; at 6 widths also 900, unchanged; H163's own listening code gives 0.100 and 0.103 as it comes at 6 widths, a difference not traced); before, summed twice 2.59, 2.78; 0.85, 0.91; 0.51, 0.51; 0.20, 0.21, the plain listener 147 at 4 widths, and as it comes 0.48, 0.51; 0.34, 0.33; 0.24, 0.23; 0.18, 0.18. The streams were not touched.)

| stream, a read every 3 pulse lengths | 2 widths | 3 | 4 | 6 |
|---|---|---|---|---|
| summed twice: the others' part | 2.37, 2.50 | 1.04, 1.15 | 0.75, 0.81 | 0.40, 0.47 |
| plain; cell alone; at one half; two rounds | 86; 89; 159; 162 | 99; 89; 162; 162 | 105; 102; 162; 162 | 151; 155; 162; 162 |
| as it comes: the others' part | 0.54, 0.56 | 0.33, 0.34 | 0.24, 0.27 | 0.21, 0.22 |
| plain; cell alone; at one half; two rounds | 156; 159; 162; 162 | 155; 160; 162; 162 | 160; 162; 162; 162 | 158; 162; 162; 162 |
| largest lowering of a hold by the reading | 0.258, 0.280 | 0.271, 0.265 | 0.267, 0.261 | 0.245, 0.258 |

| stream, a read every pulse length | 2 widths | 3 | 4 | 6 |
|---|---|---|---|---|
| summed twice: the others' part | 2.58, 3.00 | 1.21, 1.18 | 0.86, 0.88 | 0.52, 0.58 |
| plain; cell alone; at one half; two rounds | 93; 89; 152; 162 | 101; 98; 162; 162 | 107; 115; 161; 162 | 144; 149; 162; 162 |
| as it comes: the others' part | 0.88, 0.94 | 0.56, 0.56 | 0.45, 0.48 | 0.35, 0.45 |
| plain; cell alone; at one half; two rounds | 137; 152; 160; 162 | 142; 161; 162; 162 | 144; 160; 162; 162 | 148; 162; 162; 162 |
| as it comes, others at one half: lowest empty cell, highest written cell (the worse of the two sets for each) | 0.67, 0.78 | 0.68, 0.20 | 0.74, 0.19 | 0.77, 0.13 |
| largest lowering of a hold by the reading | 0.362, 0.386 | 0.302, 0.323 | 0.299, 0.306 | 0.293, 0.306 |

No grain was turned by any reading. After two rounds every bit is right in all 192 cases (two sets, four spacings, two streams, two ways of hearing, the random patterns and the five others).

**(2), (3), (4) and (5) hold; (1) holds at 2 widths and misses at 6 (0.33 and 0.35 for under 0.2; 0.20 and 0.21 before the correction of H163); (6) half holds: no grain is turned, but the largest lowering is 0.362 and 0.386 in the densest case, not under 0.35.** What we had not weighed is how much the way of listening matters. Summed twice, the neighbours are louder than the cell itself at 2 and 3 widths, and the plain listener then reads a cell by its neighbours: every cell with empty neighbours is read as empty (87 right of 162 is the count of empty cells, 39 and 48 in the two sets; in the full block at 2 widths 0 of 27, and one empty cell among written ones is the only one read right). Knowing what was sent does not help while the cell is taken alone. Taken as it comes, the same plain listener reads every cell right on the quiet block at every spacing, with the empty cells' shares over 0.95 and the written ones' under 0.05: the sound as it comes changes faster than m_z² does, the listening is aimed more sharply by it, and the others' part falls from 2.7 to 0.5 at 2 widths (quiet block; from 1.1 to 0.26 at 3 widths). The slow part that summing twice brings back is the part all the neighbours share.

In a stream the passing reads disturb it as in H127 to H132 (the empty block is the hardest for the plain listener), and the cure found there works here: the listener who knows reads 159 to 162 with a read every 3 pulse lengths and 152 to 162 with one every pulse length, and with the others counted in and two rounds everything is right. At 2 widths with a read every pulse length the room is nearly gone before the rounds (the lowest empty cell at 0.80 and 0.67 in the two sets, the highest written one at 0.78 and 0.57; one cell of 81 is misread in each), and there the reading itself lowers a hold by 0.386, 0.014 short of what turns the grain (`close_reading_account`). So cells 2 widths apart can be read, but not at a read every pulse length; with a read every 3 the shares stand at 0.91 and over against 0.12 and under, and the largest lowering is 0.28.

What this says about H123 to H132: their listener is the one who sums twice. For cells far apart that reads 37 to 40 of 40; whether the sound as it comes does better there is rerun in H159 (the listener who knows gains, the plain one loses; here, at 6 widths in a stream, the plain listener reads 144 to 151 summed twice and 148 to 158 as it comes; the knowing one 149 to 155 and 162).

Cautions. There is no noise in any of this; the two ways of hearing are then the same information, and the difference is in what a simple listener makes of it. The two rounds use each cell's answer as the model gives it, so once the bits are right the rest is exact by construction: what the test shows is that the first reading is good enough to get there, in all 192 cases. One grain to a cell, on a lattice; a clump of grains with a spread of holds (H126) answers less sharply. And the listener who knows needs the strain's whole course at every cell, which rests on the block's speed being known (H155).

## H159. The older reading streams with the sound as it comes

*Statement:* H158 found that the listener of H123 to H132 is one who has summed the sound twice, and that for cells close together the sound as it comes (the second rate of change of m_z², which is what a small source sends, H157) reads far better. The older streams are read again both ways: the twelve streams of H129 and H132 (sets 129 and 8, random bits and the empty block, three orders), the two reads of H127's chain (sets 127 and 6, the pattern and the emptied block), and H123's streams (sets 123, 2, 3 at the strengths 0.2 and 0.3): 22 streams of forty reads one pulse length apart, 880 bits, the cells some 14 pulse widths apart with some 86 other places among them, all empty. A grain's answer does not depend on the other grains, so each stream is run with all cells up and with all down and every pattern scored from that (as in H158). Listeners: the plain one (H123), the one who knows what was sent and takes the cell alone (H132), and that one with the other cells counted in at one half and then twice as read (H158; the other places are taken as known to be empty). Predictions, written before the run: (1) summed twice, on the old window, the old counts come back stream by stream; (2) as it comes the plain listener reads at least as many of the random bits (232 of 240 or more in the twelve streams) and fewer of the empty block, as H158's streams hinted; (3) the listener who knows, cell alone, as it comes: every bit right in all 22 streams, the empty cells' shares over 0.7 and the written cells' under 0.3; (4) what the others send into a cell's read (less a level and a slope) is smaller as it comes in every stream, by 1.5 or more on average; (5) with the others counted in and two rounds every bit is right, both ways. And after the first run, which showed the plain listener doing worse as it comes, a guess at the cause written down as a prediction before the second: (6) the fault is in the cell's own answer, which in a stream is not the quiet one the plain listener fits; so with the others' sound taken away it still makes at least two thirds of its misreads, and with the cell's own answer put back to the quiet one and the others' sound kept under a third.
*Test:* `python3 analyzer/hypotheses.py older_reads_as_it_comes` (8 minutes).
*Result:* bits right:

| streams (bits) | summed twice: plain | knows, cell alone | as it comes: plain | knows, cell alone |
|---|---|---|---|---|
| H129, H132: random bits (240) | 232 | 237 | 231 | 240 |
| H129, H132: empty block (240) | 232 | 238 | 222 | 240 |
| H127: the pattern (80) | 79 | 79 | 79 | 80 |
| H127: the emptied block (80) | 76 | 79 | 74 | 80 |
| H123: strength 0.2 (120) | 118 | 119 | 113 | 120 |
| H123: strength 0.3 (120) | 117 | 119 | 96 | 120 |
| all (880) | 854 | 871 | 815 | 880 |
| streams without a fault (22) | 7 | 13 | 3 | 22 |

| | summed twice | as it comes |
|---|---|---|
| the knowing listener's shares, empty cells | +0.12 to +2.06 | +0.53 to +1.41 |
| written cells | −0.24 to +0.88 | −0.24 to +0.21 |
| the others' part of the cell's own answer | 0.21 to 0.38, mean 0.315 | 0.18 to 0.33, mean 0.245 |
| others counted in at one half; after two rounds | 880; 880 | 880; 880 |
| plain, the others' sound taken away | 867 | 815 |
| plain, the cell's own answer put back to the quiet one, the others' sound kept | 873 | 880 |

No grain was turned in any stream.

**(1), (5) and (6) hold; (3) holds for the bits and half for the shares; (2) and (4) are refuted.** (1) The old counts come back in all 22 streams, plain and knowing (464 and 475 of 480 for H129 and H132), and so do the shares H132 printed; the window with twice the points changes no count. (3) As it comes, the listener who knows reads every one of the 880 bits taking the cell alone, where summed twice it misread nine; the written cells' shares stay under 0.21, the empty cells' are over 0.7 in 18 of the 22 streams and down to 0.53 in the rest. The gap that H132 found nearly closed (a written cell at +0.88, an empty one at +0.30) is open: 0.21 against 0.53. (2) The plain listener is not helped. As it comes it reads 815 where summed twice it read 854, and at the strength 0.3 it reads 29, 33 and 34 of 40. (6) The cause is the cell's own answer: with the others' sound taken away the plain listener makes the same number of misreads (65), and with the quiet answer put in the place of the cell's own it makes none, in any stream. In a stream the strain at a cell is its own read and all that passes on the way to the other cells, the grain answers to all of it, and that answer is not the quiet one (H123 found it 0.2 to 2.2 times as large; H132 said why). The second rate of change weighs a swing by the square of its frequency (`second_difference_of_a_swing`), so the fast shaking counts for more as it comes: the quiet answer's share in an empty cell's own sound falls as low as 0.23 at the strength 0.2 and to −1.75 at 0.3, against the line at 0.54 and 0.51 (summed twice: 0.43 at the lowest, the line at 0.61). Summing twice smooths that shaking away, which is why the plain listener of H123 did as well as it did. (4) The others' part is smaller as it comes in every stream, but by 1.3 on average (1.07 to 1.5), not 1.5: with the cells 14 widths apart the others' sound is not the slow shared part it was at 2 widths (H158: 2.6 against 0.5).

So H158's finding is narrower than it read there. For a listener who does not know what was sent, the sound as it comes is the better on a quiet block with close cells, where the neighbours' slow part is what misleads, and the worse in a stream, where the cell's own shaking does. For the listener who knows what was sent it is the better in both: every bit right with the cell taken alone in all 22 of these streams, and in H158's streams 159 to 162 of 162 with a read every 3 pulse lengths and 152 to 162 with one every pulse length, before the others are counted in. Knowing what was sent is what counts (`older_reads_account`); H132's "better, not faultless" becomes faultless here, at forty cells far apart and without noise.

Cautions. No noise: summed twice and as it comes are then the same information, and a second rate of change makes fast noise louder, so with noise the two may fall the other way (tried in H160: it depends on what the sensor measures). The listener who knows needs the strain's whole course at each cell and the grain's equation of motion; how well it must know them (the block's speed, H155; the grain's hold and friction) is not tried. The other places are taken as known to be empty when the others are counted in. Checked: the time grid twice as fine (the streams of H127 and H123) gives the same counts and the shares within 0.01.

## H160. Noise in the listening

*Statement:* H158 and H159 had no noise, and then the sound as it comes and the sound summed twice are the same information. Here every listener's record carries noise of its own, independent from listener to listener and from sample to sample (a sample every half time unit, twenty to a pulse width), flat in what the listener's sensor measures. Three kinds of sensor noise: flat in the sound as it comes (the second rate of change of m_z²: what a sensor of pressure, strain or velocity measures at a far listener), flat in the sound summed once (what a sensor of displacement measures there, H164), and flat in the sound summed twice (no common sensor measures this in the far field; it is kept as the third case). The noise is given as σ₁: its size in one sample at one listener over the top of a cell's own up-less-down answer there (the quiet answer, in the sensor's own quantity, at the mean of one over the distance; a listener is 64 pulse widths from a cell). The array adds its 98 records, which gains √98 (`array_gain`); the fit over the window gains the rest. A fit is linear in what is heard (`share_error`), so a cell's share gets a Gaussian error whose size is worked out exactly and the misreads of the one-pass listeners are sums of tail areas; the two rounds are drawn (a thousand draws a stream, the same noise in every round). Streams: the 22 of H159 (cells some 14 widths apart; 760 bits at the reading strength 0.2 and 120 at 0.3) and the lattices of H158 with cells 2 and 3 widths apart and a read every 3 pulse lengths (two sets; three random patterns, the empty and the full block; 270 scored bits each). Listeners as in H159, each both ways (fitting the sound as it comes, or summed twice), and for a floor one who is told all the other cells. Predictions, written before the run, by hand (the answer's shape taken as a swing of the pulse's length; the worst cells' margins from H159): (1) noise flat as the sound comes, cells far apart, strength 0.2, listening as it comes: the listener who knows, cell alone, misreads 1 % of the bits at σ₁ between 1 and 6; told all the others, between 5 and 20; two rounds within a factor 1.5 of that; (2) with that noise the listener who sums twice stands 2 to 6 times less; (3) with noise flat in the sound summed twice the order turns: listening as it comes stands 1.3 to 3 times less; (4) with noise flat in the sound summed once the two are within a factor 1.5; (5) cells close (noise flat as it comes, two rounds, as it comes): at 3 widths within a factor 1.5 of the cells far apart, at 2 widths between 0.3 and 1 of it; (6) the plain listener's misreads without noise stand, and noise of σ₁ = 1 adds under one point of a hundred to them.
*Test:* `python3 analyzer/hypotheses.py noise_in_the_listening` (25 minutes).
*Result:* σ₁ at which 1 % of the bits are misread (in brackets 0.1 %), after two rounds:

| noise flat in the sound | as it comes | summed once | summed twice |
|---|---|---|---|
| cells far apart, strength 0.2: listening as it comes | 7.44 (4.64) | 5.42 (3.64) | 1.15 (0.70) |
| listening summed twice | 1.18 (0.80) | 6.34 (4.33) | 8.81 (5.98) |
| cells far apart, strength 0.3: listening as it comes | 5.89 (3.58) | 4.61 (2.84) | 1.46 (0.91) |
| listening summed twice | 0.53 (0.34) | 3.75 (2.36) | 7.10 (4.40) |
| cells 3 widths apart: listening as it comes | 6.72 (3.90) | 5.16 (3.36) | 1.06 (0.63) |
| listening summed twice | 1.16 (0.80) | 6.14 (4.11) | 8.50 (5.79) |
| cells 2 widths apart: listening as it comes | 5.76 (3.21) | 4.57 (2.82) | 0.86 (0.46) |
| listening summed twice | 1.05 (0.71) | 5.27 (3.46) | 6.93 (4.34) |

The listeners side by side (cells far apart, strength 0.2):

| noise, listening | knows, cell alone | others at one half | two rounds | told all the others |
|---|---|---|---|---|
| flat as it comes, as it comes | 6.95 (1.63) | 7.33 (4.32) | 7.44 (4.64) | 7.47 (4.65) |
| flat as it comes, summed twice | misreads 8 of 760 without noise | 1.11 (0.63) | 1.18 (0.80) | 1.18 (0.81) |
| flat summed once, as it comes | 5.05 (1.47) | 5.33 (3.43) | 5.42 (3.64) | 5.45 (3.66) |
| flat summed once, summed twice | (the same 8) | 5.96 (3.39) | 6.34 (4.33) | 6.38 (4.37) |
| flat summed twice, as it comes | 1.08 (0.22) | 1.14 (0.65) | 1.15 (0.70) | 1.16 (0.70) |
| flat summed twice, summed twice | (the same 8) | 8.29 (4.71) | 8.81 (5.98) | 8.86 (6.07) |

The top of the quiet answer is 0.00282, 0.00884 and 0.0587 (as it comes, summed once, summed twice; time units) at the strength 0.2 and 0.0148, 0.0344, 0.156 at 0.3. Without noise the plain listener misreads 41 of the 760 bits as it comes and 23 summed twice (H159's counts); with cells 2 widths apart 9 and 121 of 270, with 3 widths 11 and 75. With noise of σ₁ = 0.95 flat as it comes it misreads 5.44 % as it comes (5.39 % without) and 5.05 % summed twice (3.03 % without).

**(4) and (5) hold; (1) holds but for the cell alone, which stands a little more than foretold (6.95 for 1 to 6); (2) is just outside (6.3 times for 2 to 6, and 11 times at the strength 0.3); (3) holds in direction and is refuted in size (7.7 times, not 1.3 to 3); (6) holds listening as it comes (0.05 points added) and fails summed twice (2 points).** Each way of listening stands the noise that is flat in its own quantity and stands some seven times less of the noise that is flat in the other's (`noise_stood_account`); with noise flat in the sound summed once the two are level. So which way to listen is settled by the sensor, not by the block: a sensor of pressure, strain or velocity with flat noise wants the sound as it comes (7.44 against 1.18), and one of displacement, whose flat noise is flat in the sound summed once, finds the two ways about level (summed twice 6.34 against 5.42, H164). With the others counted in and two rounds both ways read every bit without noise (H158, H159), so either can be used; taking the cell alone, only the sound as it comes reads faultlessly.

In every case two rounds stand what a listener told all the other cells stands (within 1 % in σ₁ for cells far apart and 3 widths apart, within 5 % at 2 widths): the other cells are no longer the limit, the noise in the cell's own share is. Counting the others in matters most where few misreads are wanted: for 0.1 % the cell alone stands 1.63 and two rounds 4.64. Close cells cost little: 0.90 of what cells far apart stand at 3 widths, 0.77 at 2. And the noise at one listener may be several times a cell's answer there, since 98 listeners gain 9.9 and the fit over 140 samples the rest. At the strength 0.3 the answer is 5.2 times larger and σ₁ a little lower, so in the noise itself the stronger read stands 4.1 times more.

Checks. The 98 records themselves drawn sample by sample and gathered as the array gathers them (300 draws, four pairs of noise and listening, one stream of each kind) give the worked-out size of a share's error within 1 % and the misreads within the scatter of the draws (cell alone 5.05 against 5.03 %, two rounds 4.77 against 4.77 %, and so on); so the noise in different cells' windows may be taken as independent. With samples twice as close (H127's streams) what is stood goes as the square root of the samples a time unit, as it must for noise of one strength a unit of band, in five of the six pairs; listening as it comes to noise flat in the sound summed twice stands less the wider the band (1.05 to 0.73), since the second difference lets in the noise above the answer's own frequencies. That pair's figures therefore belong to this band; a listener who first cut the band to the answer's would do better there. Not tried.

Cautions. σ₁ is a measure, not a noise: what it is for a real block is taken up in H161 for the least noise there can be, the block's own heat; a sensor's own noise is not looked up. Noise that drifts slowly (stronger at low frequencies) is not tried; at these frequencies (the pulse is half a nanosecond for the hardest grain of H130) it should matter little. The listener who knows still needs the strain's whole course at each cell and the grain's law; how well is not tried. One grain to a cell.

## H161. The block's own heat against a cell's answer (an estimate)

*Statement:* the least noise the listening can have is the block's own. Its standing sound waves each hold kT, half of it as strain energy, so one wave's mean square strain is kT/(C·V) (`strain_of_a_standing_wave`; C the modulus, V the block), and there are V·ω²·dω/(2π²·c³) of them between ω and ω + dω: the strain at a listener has the noise kT·ω²/(2π²·C·c³) a unit of frequency. It rises as the frequency squared, which is the kind of noise H160 called flat in the sound summed once. One scalar wave, as everywhere from H98 on. A clump's answer at a listener is q·W²·s″/(4πρ) of the hold (H157; q = κ·V/width³), and the hold in strain, the time unit and the pulse width follow from the grain as in H130 (the same looked-up and remembered values, marked there). From H160: the top of the quiet answer summed once, a listener 64 widths away, and what two rounds stand of this kind of noise (σ₁ = 6.34 for 1 % and 4.33 for 0.1 % at the strength 0.2; 4.61 and 2.84 at 0.3; 6.14 and 4.11 with cells 3 widths apart, 5.27 and 3.46 with 2). Predictions, written before the run, from arithmetic by hand: (1) Terfenol-D with B_k = 0.1 T at 300 K, 98 listeners, one read at the strength 0.2: 1 % misread needs q between 0.5 and 3, a clump 0.7 to 1.2 widths across, about the largest H157 allows (q = 1.0 with cells 2 widths apart, 1.33 with 3, 1.78 with 4); (2) the q needed goes as √B_k; (3) at the strength 0.3 it is 2.5 to 4 times smaller; (4) one grain of the size that stands heat (H125, H130) is too faint by a factor between 200 and 1000; (5) Galfenol needs a q 5 to 15 times smaller and a clump of about the same size in pulse widths.
*Test:* `python3 analyzer/hypotheses.py thermal_noise_of_the_block` (arithmetic; k and the electron's gyromagnetic ratio from CODATA; two checks of the pieces: the count of a cube's standing waves below a frequency, 108 808 counted against 113 097 by the formula, the difference being the waves on the walls; and the spectrum of a first difference of flat noise, 1.000 of the expected).
*Result:* at 300 K, 98 listeners:

| material, B_k | time unit (ps), pulse width (µm) | heat's strain in the answer's band | answer's top at a listener, q = 1 | σ₁ at q = 1 (strength 0.2; 0.3) | q for 1 %, 0.1 % misread (0.2) | at 0.3 | clump across for 1 % (widths; µm) | cells 3 widths apart: q for 1 %, 0.1 % (allowed 1.33) | 2 apart (allowed 1.0) | one grain that stands heat: across, too faint by |
|---|---|---|---|---|---|---|---|---|---|---|
| Terfenol-D, 0.1 T | 57, 1.02 | 2.7·10⁻⁶ | 3.1·10⁻⁷ | 6.60; 1.69 | 1.04, 1.52 | 0.37, 0.60 | 0.85; 0.87 | 1.07, 1.61 | 1.25, 1.91 | 60 nm, 3000 |
| Terfenol-D, 0.03 T | 189, 3.41 | 4.5·10⁻⁷ | 9.3·10⁻⁸ | 3.61; 0.93 | 0.57, 0.83 | 0.20, 0.33 | 0.47; 1.59 | 0.59, 0.88 | 0.69, 1.04 | 90 nm, 5500 |
| Terfenol-D, 0.01 T | 568, 10.2 | 8.6·10⁻⁸ | 3.1·10⁻⁸ | 2.09; 0.54 | 0.33, 0.48 | 0.12, 0.19 | 0.27; 2.75 | 0.34, 0.51 | 0.40, 0.60 | 129 nm, 9600 |
| Galfenol, 0.1 T | 57, 1.59 | 9.8·10⁻⁷ | 1.0·10⁻⁶ | 0.71; 0.18 | 0.11, 0.16 | 0.04, 0.06 | 0.96; 1.53 | 0.12, 0.17 | 0.14, 0.21 | 50 nm, 28 000 |
| Galfenol, 0.01 T | 568, 15.9 | 3.1·10⁻⁸ | 1.0·10⁻⁷ | 0.23; 0.06 | 0.04, 0.05 | 0.01, 0.02 | 0.30; 4.83 | 0.04, 0.05 | 0.04, 0.07 | 108 nm, 89 000 |

**(1), (2), (3) and (5) hold; (4) is refuted: one grain is too faint by 3000 to 9600, not 200 to 1000** (we had taken the cell of H130, half a pulse width, for the width). The heat's strain in the answer's band is 9 times the answer of a q = 1 clump at one listener for Terfenol-D at 0.1 T, and the reading still gets through, by the 98 listeners and the fit; but it needs q = 1.04 for 1 % misread and 1.52 for 0.1 % (`heat_noise_account`), a clump of solid grain 0.85 pulse widths across. H157 allows q up to 1.0 with cells 2 widths apart, 1.33 with 3 and 1.78 with 4 before a turning clump turns its neighbours. So for the hardest grain there is no room at 2 widths and room only for 1 % at 3. The q needed goes as √B_k (0.316 for a tenth of the field, as foretold): at 0.03 T 0.57 and at 0.01 T 0.33, clumps 0.47 and 0.27 widths across, which leaves a factor 2 to 4 below H157's limit. Reading at the strength 0.3 needs 2.8 times less, but in a stream of close cells a read of 0.2 already lowers a hold by 0.26 to 0.39 (H158), so the stronger read is for a quiet block only. Galfenol needs a q nine times smaller (its answer in strain is larger and its block stiffer), but its κ is 13 times smaller, so the clump is as large: 0.96 widths.

So a cell must hold a clump filling a good part of a pulse width, not one grain: the one grain that stands heat is 3000 to 89 000 times too faint, which no count of repeated reads mends (the square of that). The ways out are the ones that go as a square root: more listeners (with 9800 the q needed is a tenth: 0.11 for Terfenol-D at 0.1 T, a clump 0.39 widths across), reading a cell several times, or a colder block. A clump of q about 1 in cells 3 widths apart makes g = q/27 = 0.04 in H155's measure, well under what the timing stands there (0.19 and up).

Cautions. An estimate, with the block as one scalar wave: a real solid has three kinds of wave, the strain a sensor feels depends on its face (none at a free face, twice the mean square at a held one), and a sensor of some size averages the waves shorter than itself; each is a factor of a few either way. The source law of H157 is for a clump small against the wavelength, and a clump 0.85 widths across is not: its answer's higher frequencies are weakened, so the q needed for the hardest grain is if anything higher. A clump is many grains with a spread of holds (H126), read here as one grain. The sensor's own noise comes on top and is not looked up. And all of H160's cautions. *Later:* H162 reads the spread of holds (it costs little), H164 looks up the sensors' noise, H168 the clump's size against the wavelength (q 1.51 for Terfenol-D at 0.1 T), and H166 finds that a clump of separate grains turns as one only when packed loosely (a fill of about 0.025 for Terfenol-D at 0.1 T), which caps its q at 0.043 per width³ of its own volume whatever the grain's field: the clump read here would have q = 0.024, 43 times short, and a solid clump breaks into domains by itself. The q above is what the reading needs, not what a cell of grains is shown to give.

## H162. A clump of many unlike grains read against the heat

*Statement:* H161 took a cell's clump as one grain of strength q (q = κV/width³, H157) and found that 1 % misread against the block's own heat needs q = 1.04 for Terfenol-D at B_k = 0.1 T with 98 listeners. A real clump is many grains that differ: in their hold k (a bell curve about 1, spread 2, 5 and 10 %, as in H126), in the tilt of their easy axis (5 and 15 degrees, a bell curve in each direction across the axis), and in size (the diameter's logarithm spread 10 and 30 %). The spread of the hold is a spread of the anisotropy K alone: the magnetostriction λ and the magnetisation Ms are the same for every grain, so a read lowers every grain's hold by the same e and every grain answers through the same coupling (if the holds differed because λ differs, what follows would change). Each grain is the arrow of H119 in the steady field 0.3 at 45°, its hold (k − e) along its own axis n lowered by the read's strain e; it answers with the change of (m·n)², and a clump of strength q answers with q times the volume-weighted sum of its grains' answers. The grains do not act on each other, so 3000 distinct grains of each spread are followed once (up and down, at each strength) and clumps of N = 10, 100, 1000 are formed by summing N of them drawn from the sample (4000 clumps; N = 1 is each grain alone). One read on a quiet block at the strength 0.2 or 0.3 (H123's pulse, 10 time units wide), heard on H159's window with a sample every half time unit, the noise the block's heat as in H161 (flat in the sound summed once, Terfenol-D, 300 K, 98 listeners). Three listeners, each fitting the sound as it comes or summed twice, with a level and a slope: the **plain** one (the quiet answer of the grain of hold 1, the line halfway to the quiet down grain's share, H123); the one who knows the clump **on average** (template: the mean grain of the spread, up less down; line at one half); and the one who knows the clump **exactly** (its own up-less-down answer). For each, the q at which 1 % (0.1 %) of the bits are misread (half written; a sum of tail areas, as in H160), set against one grain of hold 1 with the same q. Also counted: grains turned by the read at 0.2, 0.3 and at 0.39 (H158's worst lowering in a stream of close cells). Predictions, written before the run, by hand (H123's dips read against the hold's distance to the slow threshold; a 10-wide pulse taken to need 1.12 times the slow lowering to turn a grain): (1) the grain of hold 1 gives H123's dips and H160's tops within 1 %; its q for 1 % on a quiet block (knowing, summed twice) is 0.6 to 1.6, and the plain listener needs 1.1 to 1.6 times that; (2) one grain's answer has a relative spread of 0.15 to 0.35 at holds 2 %, 0.4 to 0.9 at 5 %, over 1 at 10 % (strength 0.2), and the mean grain answers 2 to 8 % (2 %) and 8 to 25 % (5 %) more than the grain of hold 1; tilts of 5° move the mean by under 2 %, of 15° by under 10 %; (3) the exact listener pays nothing: for N = 100 and 1000 the q needed is 0.75 to 1.02 of the one grain's at holds 2 and 5 % and the tilts, lower at 10 %; (4) the on-average listener cannot read a single unlike grain to 1 % at any q at holds 5 and 10 %; at N = 10 and 5 % it needs 1.2 to 3 times the one grain's q, at N = 100 under 1.3 times, at N = 1000 within 1.05 of the exact listener; at 2 % N = 10 is within 1.3; (5) the plain listener is within 15 % of the on-average one for N ≥ 100; (6) listening as it comes loses more to the spread than listening summed twice (exact listener, N = 1000, 5 %); (7) turned by one read: at 0.2 none at holds 2 and 5 %, 0.5 to 3 % at 10 %; at 0.3 none at 2 %, 0.1 to 2 % at 5 %, 4 to 15 % at 10 %; at 0.39 0.1 to 2 % at 2 %, 8 to 30 % at 5 %, 20 to 45 % at 10 %; no written grain turned back; tilts alone turn none at 0.2 and 0.3; sizes change no count and raise the on-average listener's cost at N = 10 by under 30 % at sizes 30 %.
*Test:* `python3 analyzer/hypotheses.py unlike_grains_against_the_heat` (two sets of 3000 grains a spread, 162 and 15; on Modal, 2 cores, about 6 minutes), and `python3 -c "import hypotheses as h; h.unlike_grains_against_the_heat(grains=500, check=True)"` (from analyzer/) (the same 500 grains with the time step halved and with the read 300 time units later).
*Result:* the grain of hold 1, and grains turned by one read (of 3000, the two sets):

| | strength 0.2 | 0.3 | 0.39 |
|---|---|---|---|
| grain of hold 1: q for 1 % (0.1 %), knowing, summed twice | 0.99 (1.31) | 0.39 (0.51) | — |
| plain, summed twice; knowing and plain as it comes | 1.00; 1.09, 1.03 | 0.40; 0.28, 0.27 | — |
| turned, holds 2 % | 0, 0 | 0, 0 | 149, 172 |
| holds 5 % | 0, 0 | 29, 28 | 749, 738 |
| holds 10 % | 52, 60 | 366, 365 | 1124, 1109 |
| tilts 5° or 15° | 0 | 0 | 0 |
| holds 5 % and tilts 5° | 0, 0 | 22, 24 | 722, 715 |
| the firmest grain turned (its hold) | 0.787, 0.788 | 0.882, 0.883 | 0.968 |
| by H126's slow rule k − e < 0.6 (holds 10 %) | 74, 74 | 478, 482 | 1383, 1383 |

No written grain was turned back in any case. A clump that holds a turned grain: at 0.2 with holds 10 %, 15 and 18 % of clumps of 10, 82 and 87 % of 100, all of 1000; at 0.3 with holds 5 %, 9 and 10 % of 10, 60 % of 100, all of 1000.

One grain's answer (summed twice, on the template of hold 1, strength 0.2; the two sets): relative spread 0.12 (holds 2 %), 0.32 (5 %), 0.86 and 0.89 (10 %, turned grains in), 0.06 (tilt 5°), 0.23 (15°); the mean grain over the grain of hold 1: 1.008 and 1.011, 1.062 and 1.061, 1.36 and 1.37, 0.980, 0.861 and 0.864. Fitted over the grains: 1 − 6.7 (k − 1) + 29 (k − 1)² at holds 5 %; 1 + 0.0106 tx − 0.00088 tx² + 0.0001 ty² for the tilt in degrees in the field's plane (tx) and across it (ty). Statics agree (the up grain's lean with the field turned by −5° and +5°: 1.076 and 0.892 of the untilted one; holds 0.95 and 1.05: 1.31 and 0.79).

The q needed over that of one grain of hold 1 with the same q, for the same listener (1 % misread; set 162 and set 15 where they differ by more than 0.01; "never": the floor without noise is over 1 %):

| strength 0.2, listening summed twice | exactly N = 10, 100, 1000 | on average N = 1, 10, 100, 1000 | plain N = 1, 10, 100, 1000 |
|---|---|---|---|
| holds 2 % | 1.00, 0.99, 0.99 | 1.10, 1.00, 0.99, 0.99 | 1.09, 1.00, 0.99, 0.99 |
| holds 5 % (H126) | 0.96, 0.94, 0.94 | never, 1.00/1.01, 0.94, 0.94 | 2.9/3.2, 1.00/1.01, 0.96, 0.95 |
| holds 10 % | 0.86, 0.76, 0.75 | never, 2.4/2.0, 0.79/0.80, 0.75 | never, 1.02/1.00, 0.91, 0.91 |
| holds 10 %, turned grains left out | 0.89, 0.80, 0.79/0.80 | never, 1.32/1.29, 0.82, 0.80 | never, 1.01, 0.91, 0.90 |
| tilts 5° | 1.02, 1.02, 1.02 | 1.17, 1.03, 1.02, 1.02 | 1.17, 1.03, 1.02, 1.02 |
| tilts 15° | 1.18, 1.17/1.16, 1.17/1.16 | never, 1.29/1.28, 1.18/1.17, 1.17/1.16 | never, 1.32/1.31, 1.19/1.18, 1.17 |
| holds 5 %, tilts 5° | 0.98, 0.96, 0.95 | never, 1.04, 0.96, 0.95 | never, 1.03, 0.97, 0.97 |
| the same, sizes 30 % | 1.00, 0.96/0.95, 0.95 | never, 1.11/1.12, 0.97/0.96, 0.95 | never, 1.08/1.09, 0.98, 0.97 |

| other cases | exactly N = 10, 100, 1000 | on average N = 10, 100, 1000 | plain N = 10, 100, 1000 |
|---|---|---|---|
| 0.2, as it comes, holds 5 % | 0.93/0.94, 0.89, 0.89 | 1.03/1.06, 0.90, 0.89 | 1.21/1.24, 1.09/1.10, 1.08/1.09 |
| 0.2, as it comes, holds 10 % | 0.81/0.80, 1.01/1.02, 0.85/0.83 | never, 1.02/0.87, 0.80/0.75 | never, never, 4.1/19.8 |
| 0.2, as it comes, tilts 15° | 1.20/1.19, 1.18, 1.18 | 1.24, 1.19/1.18, 1.18 | 1.55/1.54, 1.41/1.39, 1.39/1.38 |
| 0.3, summed twice, holds 5 % | 0.98/0.99, 0.96/0.97, 0.96/0.97 | 1.09/1.12, 0.97/0.98, 0.96/0.97 | 1.00/1.02, 0.95, 0.94 |
| 0.3, summed twice, holds 10 % | 0.90/0.89, 0.80/0.81, 0.79/0.80 | never, 0.83/0.84, 0.79/0.80 | 1.03/1.01, 0.91, 0.90 |
| 0.3, as it comes, holds 5 % | 1.16/1.19, 1.20/1.23, 1.17/1.20 | never, 1.21/1.24, 1.17/1.20 | never, never, 3.4/4.1 |
| 0.3, as it comes, holds 10 %, turned left out | 1.45, 1.38, 1.35 | never, 1.43, 1.35 | never, never, never |

At 0.1 % misread the ratios for N ≥ 100 are within 0.01 to 0.05 of those at 1 %; at N = 10 they are larger (holds 5 %, 0.2, summed twice: on average 1.07 and 1.11; as it comes 1.38 and 1.54). In absolute terms (Terfenol-D, 0.1 T, 0.2, summed twice) a clump of 100 or more grains with holds spread 5 % needs q = 0.93 for 1 % and 1.24 for 0.1 %, against 0.99 and 1.31 for one grain of hold 1.

Checks. The grain of hold 1 gives the dip −0.0750 up, −0.0134 down at 0.2 (H123: −0.0720, −0.0135) and the tops 0.00291, 0.00907, 0.0618 (H160: 0.00282, 0.00884, 0.0587). The cause was found: the older code lays the read's pulse as straight lines between points 2 time units apart, which flattens its top; with the pulse so laid the tops as it comes and summed once come back exactly (0.00282, 0.00884; at 0.3 0.01476 and 0.03443 against 0.0148 and 0.0344), and what is left (the dip −0.0741, the top summed twice 0.0609) is a constant level, which vanishes in the first and second differences and in every fit (the older code takes the rest just after the steady field is raised, ours 300 time units later). An independent check (a separate run with its own code) took both of the older code's choices together (straight lines 2 apart, rest at τ = 60) and got back H123's dips and H160's tops to every digit given (−0.0721, −0.0135; 0.00282, 0.00884, 0.0587). So H160's tops, and with them H161's σ₁ and q, belong to that straight-line pulse: with the smooth pulse H161's own formula gives q = 1.014 instead of 1.04 at 0.2, and 0.356 instead of 0.367 at 0.3 (figures from the check). A sample every 0.25 instead of 0.5 changes the absolute q by under 0.5 % and no ratio by more than 0.01; the shorter window (−20 to 30) lowers the absolute q listening summed twice by 15 % (0.85 for 0.99) and changes the ratios by under 0.02 (except where they are at the floor). The 500 grains of the check run with the time step halved and with the read 300 time units later: the up-less-down answers of the grains that turned in neither run differ by at most 7·10⁻⁸ summed twice and 4·10⁻⁷ as it comes (halved step) and 1·10⁻⁶ (later read), over the top of the grain of hold 1's answer, and the turned counts are the same (5 of 500 at 0.2 and 71 at 0.3, all spreads together). The second set reproduces every ratio of the first within 0.03 for N ≥ 100, except at holds 10 % listening as it comes (up to 0.15, where the turned grains' answers make a long tail) and where a ratio is near the floor, and every turned count within the sampling.

**(1) holds for the q (0.99 in 0.6 to 1.6) and is refuted for the checks within 1 % (3 to 5 %, found to be the older code's pulse and rest level) and for the plain listener (1.01 times the knowing one, not 1.1 to 1.6). (2) is refuted: the answers spread less than foretold (0.12, 0.32, 0.86), the mean grain answers only 1 % and 6 % more than the grain of hold 1 at 2 and 5 %, and tilts cost more: 2.0 % at 5° (at the edge) and 14 % at 15° (for under 10 %). (3) holds for the spread of holds at 0.2, H160's listener (0.99, 0.94; 0.75 at 10 %, 0.79 to 0.80 with the turned grains left out) and is refuted for tilts of 15° (1.17) and, as it comes, at 0.3 (1.17 to 1.20). (4) holds but for N = 10, where the on-average listener pays nothing at 1 % (1.00 and 1.01, not 1.2 to 3; 1.07 to 1.11 at 0.1 %). (5) holds listening summed twice (0.96 against 0.94) and is refuted as it comes (1.08 against 0.89 at 0.2; 3.4 to 4.1 against 1.17 at 0.3). (6) is refuted at 0.2 (as it comes 0.89, summed twice 0.94) and holds at 0.3 (1.17 to 1.20 against 0.96 to 0.97). (7) holds but for holds 2 % at 0.39, where 5.0 and 5.7 % of grains turn (for 0.1 to 2 %).**

A finding of the independent check, not a prediction of ours (a separate run with its own code; the numbers in this paragraph are the check's, 500 grains, its own seeds): the listener used here and in H160 and H161 (a least-squares fit with a level and a slope) is not the best linear listener for the heat's noise, which is flat in the sound summed once. Weighting the fit by that noise (whitened least squares), one grain of hold 1 needs q = 0.664 at 0.2 and 0.205 at 0.3 for 1 % misread, 1.49 and 1.9 times less than the 0.989 and 0.387 of the fit summed twice (the same within 1.5 % from either record). And for that listener the spread does not help at 0.3: holds 5 % need 0.959 (0.2) and 1.107 (0.3) of the one grain's q, holds 10 % with the turned grains left out 0.857 and 1.271, tilts 15° 1.174 and 1.238 (the fit summed twice, in the same check: 0.950 and 0.978, 0.823 and 1.023, 1.158 and 1.195). So whether a spread costs or helps depends on the listener, and every "costs" and "helps" below is for the listener named.

So, for H160's listener summed twice (the one H161's q is for), on a quiet block, at the reading strength 0.2, the spread of a clump does not cost against the heat: a clump of 100 or more unlike grains needs 0.99 and 0.94 of the one grain's q when the holds spread 2 and 5 %, and 1.02 and 1.17 when the axes tilt 5° and 15°. At holds 10 % it needs 0.75, but that counts the 1.7 to 2.0 % of grains the read itself turns (wrecked grains, whose loud answer helps the reading); with them left out it is 0.79 and 0.80 (the check: 0.82). Knowing the clump only on average is within 0.01 of knowing it exactly from N = 100 for holds spread 2 and 5 % and for the tilts; at holds 10 % only from N = 1000 (at N = 100 0.79 and 0.80 against 0.76). At N = 10 knowing it on average costs at most 4 % at 1 % (12 % with sizes spread 30 %) for holds spread up to 5 %; at 10 % it needs 2.0 to 2.4 times and cannot reach 0.1 %. For the best linear listener of the check the same holds at 0.2 (0.96 at holds 5 %), but at 0.3 a spread of 5 % costs 11 % and of 10 % 27 %. The ratios were measured for one read on a quiet block; carried onto H161's q (1.04 for cells far apart in a stream with two rounds, 1.014 with the smooth pulse) they say that q stands for clumps of many grains with holds spread a few per cent and becomes about 1.2 if their axes scatter by 15°, for H160's listener; in a stream they were not measured. A single unlike grain cannot be read by a listener who does not know it (at holds 5 % over 1 % of grains answer under half the mean: the lowest share of an empty grain is 0.36, the first percentile 0.47), which says once more that a cell is a clump, not a grain. Where the spread helps (H160's listener), the softer grains carry the gain: the answer bends upward with the hold (`answer_convex_in_the_hold`), so a spread lifts the mean answer; it is not a shifted mean (the drawn holds average 1.000 to within 0.001, the check), and at 10 % a fifth of the gain is the turned grains' own loud answer.

What does cost is the reading's damage, and that is H126's spread at H158's strengths: at 0.2 a spread of 10 % turns 1.7 to 2.0 % of a cell's grains at every read (in every clump of 1000), a spread of 5 % none of 6000; at 0.3 a spread of 5 % turns 1 % (60 % of clumps of 100), and at the 0.39 a stream of close cells reaches, 5 to 6 % of grains turn even at a spread of 2 % and a quarter at 5 %. The 10-wide pulse turns a grain when the lowering is about 1.06 times the slow threshold's (the firmest turned: 0.787, 0.882, 0.968 at 0.2, 0.3, 0.39), with the friction 0.1 used throughout; the check found 1.04 at friction 0.05 and the same thresholds with the step halved, the field raised over 200 time units, or the read earlier, so H126's slow rule counts 1.2 to 2.6 times too many at 0.2 and 0.3 (six times at 0.39 with holds 2 %). The reading strength 0.2 in a stream of cells 3 widths apart (H158: largest lowering 0.26 to 0.28) is safe for spreads of 5 % and less; a stream of cells 2 widths apart with a read every pulse length (0.386) is not, for any spread tried.

Seen after the run, not foretold: listening as it comes the mean grain answers less than the grain of hold 1 (0.93 at 0.2, 0.61 to 0.63 at 0.3, holds 5 %), while summed twice it answers more (1.06 to 1.08): the near-threshold grains' fast part does not add in step with the others' (their answer on the template of hold 1 is as low as −1.0, and −22 for a turned grain). Not checked directly; it is why listening as it comes at 0.3 costs 1.2 times, and why the plain listener as it comes fails there. The exact listener's ratio as it comes at holds 10 % is not monotonic in N (0.81, 1.01, 0.85), because a turned grain is in 15 to 18 % of clumps of 10 and in most of 100.

Not tested and so not claimed: a stream (only one read on a quiet block; in a stream the cell's own answer is not the quiet one, H159), the two rounds and the other cells; written cells whose grains are not all written (H126: 0.99 of them at 5 %); grains acting on each other within a clump; heat acting on the grains themselves (each grain is taken stable, which by H125 needs some 60 nm); repeated reads (the turned grains are lost to the cell each time); a spread of friction, or of λ and Ms; the best linear listener in our own code (its figures are the check's); a clump large against the wavelength (H161's caution); the materials other than Terfenol-D at 0.1 T in absolute terms (the ratios carry over; the absolute q goes as √B_k, H161).

## H163. More listeners

*Statement:* H158 and H160 listened with the 98 senders of H115 (the points of a 5 × 5 × 5 lattice that lie on the faces), and H161 took it that the q a clump needs over the block's heat goes as one over the square root of the listeners (9800 listeners, q a tenth): assumed, not tried. Here the listeners are the points of an n × n × n lattice on the faces, n = 5, 7, 14, 21: 98, 218, 1016 and 2402 listeners (the counts of that kind nearest to 980 and 2450). The senders stay the 98 of H115, so the grains' answers are exactly those of H158 and only the listening changes; one further run lets the senders grow with the listeners (218 and 1016, cells 2 widths apart, the streams only). As a check of the placing, 98 and 1016 listeners scattered at random over the faces (two draws each). Everything else as in H158 (cells on a 5 × 5 × 5 lattice 2 and 3 pulse widths apart, and on the quiet block also 4 and 6, sets 158 and 14, the 27 inner cells scored; one read at a time on a quiet block, and streams with a read every 1 and every 3 pulse lengths) and as in H160 for the noise (σ₁ the noise in one sample at one listener over the top of a cell's own answer there, independent from listener to listener; with N listeners a cell's heard noise is σ₁ times the answer over √N). The heard sound is gathered without storing a record a listener: for each focus and cell the listeners' delays are laid as weights on the record's time grid (the same linear interpolation as before; checked against it on made-up sounds, differences of 2·10⁻¹³ in 17). Predictions, written before the run, by hand. A cell's own sound at its own focus is the sound itself whatever the listeners (the delays cancel), so only what the others send and the noise depend on the count. (1) The listener told all the other cells: σ₁ at 1 % and 0.1 % misread over √(N/98) within 3 % of the value at 98, every count, both spacings, both streams, all six pairs of noise and listening; (2) two rounds the same within 5 %; (3) at 2 and 3 widths 98 listeners already sample the spread of a neighbour's delays finely (some 2.5 a time unit at 2 widths) and the focus's width is set by the block's size, not the count: the others' part changes by under 15 % from 98 to 2402, both ways of hearing, quiet and in streams; as it comes on the quiet block 0.41 to 0.58 at 2 widths and 0.28 to 0.38 at 3; (4) so the listener who knows, cell alone, gains about as √N: σ₁ at 1 % between 0.85 and 1.25 of that, at 0.1 % between 0.8 and 1.4; (5) the plain listener at 2 widths with a read every pulse length (H158: 137 of 162 as it comes, 93 summed twice) gains at most 6 bits with 2402 listeners, its faults lying in the cell's own answer in the stream (H159) and in the neighbours' share that the focus cannot part from the cell; (6) with the senders grown as well (1016) the passing reads' strays fall as one over the square root of the senders: the largest lowering of a hold at 2 widths, a read every pulse length, falls from 0.36 to 0.39 to 0.30 to 0.36, and the plain listener as it comes reads 145 to 160 of 162; (7) 1016 listeners scattered at random give the others' part and σ₁ of the lattice of 1016 within 10 %.
*Test:* `python3 analyzer/hypotheses.py more_listeners` (keyword settings `spacings`, `modes`, `sides`, `scattered`, `grow`, `start`; the runs: the streams at 2 and at 3 widths; the senders grown with the listeners (n = 7, 14); the quiet block at 2, 3, 4 and 6 widths with n = 5, 7, 14, 21 and 98 and 1016 scattered; one with records begun 700 time units before the read at 4 widths; eight runs on Modal, 7 to 15 minutes each).
*A fault, found by an independent check and mended:* in the first run the quiet block's records began 80 time units before the read, as in H158, but the far cells are gathered with delays up to 139, 208, 277 and 416 time units at 2, 3, 4 and 6 widths; the window then reached back to the grains' start-up ringing and to the zeros before the record, and that was heard as the far cells' sound. Records now begin 200 time units plus the longest delay before the read (300 at 3 widths and 700 at 4 give the same within 0.002). The streams' records begin 1100 time units before the first read and are not touched. The quiet-block figures below are the mended ones; H158's quiet-block figures carried the same fault and are corrected there (rerun with H158's own code, records begun 620 time units before the read).
*Result:* with 98 listeners the streams' counts and shares of H158 come back (at 2 widths, a read every pulse length, as it comes: plain 137, cell alone 152, others at one half 160, the others' part 0.884 and 0.941), and so does what H160's two rounds stand (6.72 at 3 widths against 6.72; 5.71 at 2 widths against 5.76, other draws). No grain is turned; the largest lowering of a hold is that of H158. The others' part of the cell's own answer, as it comes (the two sets; in the last columns the two scattered draws, lowest and highest):

| listeners | 98 | 218 | 1016 | 2402 | 98 scattered | 1016 scattered |
|---|---|---|---|---|---|---|
| quiet block, 2 widths | 0.47, 0.50 | 0.47, 0.50 | 0.47, 0.50 | 0.47, 0.50 | 0.45–0.47, 0.52–0.53 | 0.46–0.47, 0.49–0.50 |
| quiet block, 3 widths | 0.26, 0.26 | 0.25, 0.27 | 0.25, 0.27 | 0.25, 0.27 | 0.24, 0.27–0.28 | 0.25, 0.26–0.27 |
| quiet block, 4 widths | 0.17, 0.16 | 0.15, 0.17 | 0.15, 0.17 | 0.15, 0.17 | 0.14–0.15, 0.17 | 0.15–0.16, 0.16–0.17 |
| quiet block, 6 widths | 0.100, 0.103 | 0.073, 0.080 | 0.057, 0.063 | 0.055, 0.060 | 0.084–0.085, 0.094–0.095 | 0.057–0.059, 0.060–0.064 |
| a read every 3 pulse lengths, 2 widths | 0.54, 0.56 | 0.52, 0.55 | 0.51, 0.54 | 0.51, 0.54 | | 0.51–0.52, 0.53–0.55 |
| every 3, 3 widths | 0.33, 0.34 | 0.29, 0.32 | 0.27, 0.30 | 0.27, 0.30 | | 0.28, 0.30–0.32 |
| every pulse length, 2 widths | 0.88, 0.94 | 0.71, 0.75 | 0.62, 0.68 | 0.62, 0.68 | | 0.63–0.65, 0.69–0.71 |
| every pulse length, 3 widths | 0.56, 0.56 | 0.43, 0.48 | 0.34, 0.39 | 0.33, 0.38 | | 0.35–0.36, 0.39–0.42 |
| quiet, 3 widths, set 158: the 26 nearest; the rest | 0.151; 0.119 | 0.150; 0.104 | 0.150; 0.102 | 0.150; 0.102 | | |
| quiet, 6 widths, set 158: the 26 nearest; the rest | 0.054; 0.076 | 0.037; 0.053 | 0.035; 0.027 | 0.035; 0.023 | | |
| every pulse length, 2 widths, set 158: the 26 nearest; the rest | 0.551; 0.570 | 0.385; 0.424 | 0.367; 0.319 | 0.367; 0.312 | | |

From 98 to 2402 listeners the quiet block's others' part as it comes changes by −1 and +1 % at 2 widths, −5 and +5 % at 3, −12 and +1 % at 4, and falls by 45 and 42 % at 6. Summed twice it moves by at most 8 % anywhere (quiet block: 2.73, 2.93 to 2.72, 2.93 at 2 widths; 1.10, 1.17 to 1.10, 1.19 at 3; 0.72, 0.74 to 0.70, 0.76 at 4; 0.33, 0.35 to 0.30, 0.34 at 6; streams 2.58 and 3.00 to 2.58 and 2.99 at 2 widths with a read every pulse length, 1.21 and 1.18 to 1.14 and 1.18 at 3). Random bits right, of 162 (two sets), as it comes, plain / cell alone:

| listeners | 98 | 218 | 1016 | 2402 |
|---|---|---|---|---|
| 2 widths, a read every pulse length | 137 / 152 | 145 / 150 | 147 / 153 | 147 / 153 |
| 2 widths, every 3 | 156 / 159 | 156 / 158 | 156 / 159 | 156 / 159 |
| 3 widths, every pulse length | 142 / 161 | 144 / 162 | 144 / 162 | 145 / 162 |
| 3 widths, every 3 | 155 / 160 | 159 / 162 | 159 / 162 | 159 / 162 |

On the quiet block the plain listener as it comes reads every bit at every spacing and count; summed twice it reads 87 at 2 and 3 widths at every count, 97, 95, 94, 94 at 4 widths, and every bit at 6. In the streams summed twice it reads 93 at 2 widths with a read every pulse length at every count (101 to 105 at 3 widths, 99 to 96 with a read every 3). With the others at one half 160 becomes 162 from 1016 listeners on; after two rounds every bit is right in every case, as before. σ₁ for 1 % misread (in brackets 0.1 %), noise flat as it comes and listening as it comes, divided by √(N/98) (unscaled, the two rounds at 3 widths with a read every 3 stand 6.72, 10.02, 21.63, 33.26):

| listeners | 98 | 218 | 1016 | 2402 |
|---|---|---|---|---|
| 3 widths, every 3: two rounds | 6.72 (3.87) | 6.72 (3.89) | 6.72 (3.89) | 6.72 (3.87) |
| knows, cell alone | 4.72 (misreads 0.7 % without noise) | 5.55 (1.12) | 5.29 (1.49) | 5.29 (1.46) |
| others at one half | 7.16 (3.96) | 7.16 (3.97) | 7.24 (4.04) | 7.24 (4.04) |
| 3 widths, every pulse length: two rounds | 5.25 (3.29) | 5.25 (3.28) | 5.27 (3.27) | 5.27 (3.28) |
| knows, cell alone | 3.24 (0.4 % without noise) | 3.36 (0.95) | 3.13 (0.63) | 3.14 (0.72) |
| others at one half | 5.43 (2.49) | 5.67 (3.36) | 5.77 (3.41) | 5.80 (3.42) |
| 2 widths, every 3: two rounds | 5.71 (3.14) | 5.72 (3.14) | 5.72 (3.14) | 5.72 (3.15) |
| 2 widths, every pulse length: two rounds | 5.26 (2.94) | 5.26 (2.96) | 5.25 (2.94) | 5.25 (2.94) |
| others at one half | 3.80 (0.7 % without noise) | 4.75 (0.7 %) | 5.31 (0.99) | 5.32 (0.91) |

Over all six pairs of noise and listening, both spacings and both streams, two rounds and the listener told all stand, over √(N/98), between 0.990 and 1.004 of what they stand with 98 listeners at 1 % misread and between 0.994 and 1.025 at 0.1 %. The two rounds were drawn with the same noise at every count, so their agreement from count to count is tighter than the draws' own scatter: the second seed gives 6.65 at every count where the first gives 6.72; the independent check, with draws that differ from count to count, finds a spread of about 0.6 %. At 2 widths the listener who knows and takes the cell alone misreads 3 and 12 of 270 bits without noise at 98 listeners and 3 and 9 at 2402. The listeners lie a little nearer on average when there are more (the mean of one over the distance from the middle of the block is 1.554 with 98, 1.584 with 1016, 1.585 with 2402; our arithmetic), so for a sensor of fixed noise the gain in σ is √N times 1.02.

Senders grown with the listeners (cells 2 widths apart; 1016 listeners, with 98 senders against 1016):

| | 98 senders | 1016 senders |
|---|---|---|
| a read every pulse length: largest lowering of a hold | 0.362, 0.386 | 0.363, 0.389 |
| plain, as it comes (of 162); the others' part | 147; 0.62, 0.68 | 146; 0.61, 0.68 |
| two rounds, σ₁ for 1 % over √(N/98) | 5.25 | 5.26 |
| a read every 3: largest lowering; plain | 0.258, 0.280; 156 | 0.256, 0.274; 156 |

(218 senders and listeners: 0.363 and 0.388, plain 148.)

**(1) holds, as an identity of the model; (2) holds; (3) holds on the quiet block at 2 and 3 widths and summed twice everywhere, and is refuted in the streams as it comes; (4) holds at 1 % and cannot be scored at 0.1 % against 98; (5) is refuted; (6) is refuted for the lowering and holds only by its number for the plain listener; (7) holds but for one listener in one stream.** That the listener told all the others stands σ₁ ∝ √N is not a finding: with noise independent from listener to listener and the cell's own answer at its own focus independent of the listeners, that listener's error is the noise alone, and the noise heard falls as one over √N by construction (`listeners_gain`; the cell-by-cell ratio of the mean weight to the cell's own changes by 0.1 % at most). So this does not test H161's assumption: H161 assumed √N, and the same independence is put in here. Whether the block's heat is independent from listener to listener is H161's real question, and it is not tried. What was tried is that two rounds keep reaching that floor at every count (or a fixed share of it, 0.90 in the stream at 2 widths with a read every pulse length listening summed twice), though the other cells' part, which does change with the count, has to be taken away first. If the noise is independent, then with 2402 listeners the clump for 1 % misread in cells 3 widths apart needs q of about 1.07/4.95 = 0.22 for Terfenol-D at 0.1 T (H161's 1.07 with 98 listeners).

The others' part. On the quiet block at 2 and 3 widths it hardly moves with the count, as foretold: the nearest cells dominate, and the focus is set by the block's size (the 26 nearest 0.151 to 0.150 at 3 widths, the rest 0.119 to 0.102). Its level at 3 widths, 0.25 to 0.27, lies under the 0.28 to 0.38 foretold, which we had read off H158's faulty 0.33. Not foretold, seen after the run: at 6 widths it falls from 0.100 and 0.103 to 0.055 and 0.060, both the nearest's share (0.054 to 0.035) and the rest's (0.076 to 0.023), and stops falling by 1016; and 98 scattered listeners give 0.084 to 0.095 there, so part of it is the regular placing of the 98. In the streams with a read every pulse length it falls by 28 to 41 % (0.88, 0.94 to 0.62, 0.68 at 2 widths; 0.56, 0.56 to 0.33, 0.38 at 3), mostly in the far cells' share (0.57 to 0.31 at 2 widths), and stops by 1016; with a read every 3 by 3 to 5 % at 2 widths and 12 to 19 % at 3. We read both, after the run, as too few listeners for sound that reaches the focus spread over a long time: a cell 6 widths away, or the far cells' own reads in a dense stream, out of step with the cell's, come in spread over a hundred time units or more, which 98 listeners sample at under one a time unit, too few for the fast sound as it comes to cancel; summed twice it is slow and cancels with few. Not tested further; the stream figures are not checked independently.

The plain listener at 2 widths with a read every pulse length gains 10 bits as it comes (137 to 147, 21 of 270 misread without noise in the larger count instead of 32), more than the 6 foretold; summed twice nothing (93). 147 of 162 is still far from every bit: the rest is the cell's own answer in the stream (H159), which no count of listeners touches. And senders do not help it: with 1016 senders the largest lowering of a hold stays 0.363 and 0.389, and the plain listener reads 146. The lowering's top is the cell's own read with what its neighbours' reads leave there, not the strays of far reads, which we had foretold as the part that would fall.

Checks. The fast gathering against H158's own, on made-up sounds (98, 218 and 300 scattered listeners): differences of 2·10⁻¹³; and an independent gathering by the check (np.interp listener by listener) gives the first run's quiet-block figures to the digit, and, with its records begun 300 time units before the read against our 408 at 3 widths, the mended ones within 0.002; our own run with 700 against 477 at 4 widths agrees within 0.002 as well; the quiet answer the plain listener fits is the same from records begun 80 and 300 before the read (largest difference 5·10⁻⁵ of 0.0587). The records drawn sample by sample (200 draws, 218 and 1016 listeners, one stream at each spacing): the size of a share's error within 1.3 % of the worked-out one in all 8 cases; the two rounds' misread share from the records differs by 0.08 to 0.47 points (of 2.6 to 5.0 %), within the scatter of a 200-draw estimate (0.22 to 0.24 points, measured by the check). The check also worked out the exact correlation of different cells' share errors (neighbouring cells read the same listeners' records a little shifted): rms 0.001 to 0.003, at most 0.046, which moves the two rounds' misread by under 0.02 points; so the worked-out rounds may take the cells' noise as independent. Two seeds of the noise for the two rounds agree within 2 % at 1 % misread and 4 % at 0.1 %. The scattered listeners give the lattice's figures within 8 % in the others' part (but at 6 widths on the quiet block the 98 scattered differ from the 98 on the lattice by 8 to 16 %) and 1 % in the two rounds; but in the stream with a read every pulse length at 3 widths the listener who knows, cell alone, misreads 2 of 270 bits without noise with the scattered 1016 (none with the lattice of 1016), and stands 0.84 and 0.73 of the lattice's σ₁ for 1 %.

Not tested and so not claimed: counts above 2402; listeners anywhere but on the faces; the grains' time step (H158, H159 varied it for 98 listeners); a clump of grains instead of one grain; noise that is not independent from listener to listener (a common hum, or the block's heat seen by listeners close together; at 2402 listeners on a block a hundred widths across they are some 5 widths apart, several of the answer's wavelengths, so the heat at neighbouring listeners should be nearly independent there; with listeners about one width apart, some 60 000 of them, it would not be, and the gain would stop short of √N). Both the worked-out noise and the records take each listener's noise sample at the delay rounded to the record's grid, while the sound is interpolated; an idealisation, the same at every count.

*Later, from H172:* the heat as one field is shared between listeners. For H160's fit summed twice 2402 listeners on the faces are worth 1717 independent ones (q 18 % above √N); as it comes they are worth 2404. A best linear listener that knows the heat's covariance does better than √N only with very long records; with records as long as H159's window it is worth about N.

## H164. The sensor's own noise against the block's heat (an estimate from looked-up figures)

*Statement:* H161 left the sensor's own noise open: is a real sensor quieter than the block's heat where the reading pulses are? The noise floors of real sensors were looked up on 5 Dec 2026. Each source and the figure quoted from it are listed in the code (`SENSORS`). Each floor is set against the heat in the same quantity, first at the sensor's own frequency and then at a reading pulse's frequencies, where the q a cell needs is worked out as in H161.

First, what a sensor measures, in H160's words. A listener 64 widths away is far from the cell (kr ≈ 200 at the answer's frequencies), and the answer comes to it as an outgoing wave with strain e ~ s″(t − r/c) (H157). In such a wave the velocity is −c·e, and the displacement is −c times the strain summed once. So:
- **strain, stress (pressure) and velocity are the sound as it comes;**
- **displacement is the sound summed once.**

The near part of the displacement, which goes as s itself, is 1/(kr) ≈ 0.005 of the far part at the listener. So no common sensor measures the sound summed twice. H160 called a displacement sensor "summed twice". None of H160's or H161's numbers change, only two sentences of H160 (reworded there). Accelerometers measure one rate of change beyond the sound as it comes, which is none of H160's kinds. With flat noise they would weigh the answer's high end, where it has little power.

The heat of H161 is flat in displacement, kT/(π·ρ·c³) a hertz at a point: the "flat summed once" kind. A sensor's face averages the heat. For an isotropic field a disc of radius a keeps the share F(ka) = ½∫[2J₁(ka sin θ)/(ka sin θ)]² d(cos θ) of its power (2/(ka)² when ka is large). But a face that is to hear every cell (the block spans ±38° from 64 widths) can be at most ka ≈ 2.6 across.

Noise per sample and σ₁ follow H161:
- a sample every half time unit;
- the top of the quiet answer at the strength 0.2: 0.00282 as it comes, 0.00884 summed once;
- what two rounds stand: noise flat as it comes, listening as it comes 7.44 (1 %) and 4.64 (0.1 %), listening summed twice 1.18 and 0.80; noise flat summed once, listening as it comes 5.42 and 3.64, listening summed twice 6.34 and 4.33.

The answer's band was taken as ω = 0.2 to 1.5 a time unit with its middle at 1.0, an estimate that the revision below replaces.

Predictions, written before the run, partly from arithmetic by hand:
1. Check: H161's heat spectrum taken in sea water (where one scalar wave is exact) gives Mellen's level, 25 dB re 1 µPa²/Hz at 100 kHz, within 1 dB.
2. The heat displacement at a point is flat near 5 am/√Hz for Terfenol-D and 3 to 4 for Galfenol. The displacement sensors (vibrometer 50 fm/√Hz, optical interferometers 55 to 360) are 10⁴ to 10⁵ above it, and with them a cell needs a q 10⁴ to 10⁵ times H161's. Even a shot-noise-limited interferometer at 10 mW is at least 50 times above the heat.
3. At its own frequency:
   - the piezoelectric acoustic-emission sensor is within a factor 10 of the heat averaged over its face, either side;
   - the PVDF membrane is 10 to 100 times above the heat;
   - the silicon waveguide etalon (SWED) is within a factor 3 of the heat at a point;
   - the fibre Bragg gratings are 10³ to 10⁵ above the heat at their kilohertz.
4. A face that hears the whole block lowers the heat it hears by less than a factor 2 in amplitude.
5. No sensor found near the heat reaches the band of the 0.1 T grain (0.6 to 4 GHz). Only displacement sensors reach it.
6. The pressure sensors quoted as noise times area, scaled to a listener's face at the 0.01 T grain: the polymer micro-ring is within a factor 10 of the heat, the miniature piezoelectric transducer 10⁴ to 10⁶ above.
7. (Follows from the naming above.) A displacement sensor's flat noise is flat summed once: both ways of listening are about level. A strain, pressure or velocity sensor's flat noise is flat as it comes: listen as it comes.

*Test:* `python3 analyzer/hypotheses.py sensor_noise_against_heat` (arithmetic; k, h, c and the electron's gyromagnetic ratio from CODATA). It was repeated with the face sized at ω = 1.0 and 0.48 (`face_at`), with ka = 2.0, and at 77 K.

*Revision after an independent check (a separate run with its own code).* The check recomputed the figures and confirmed them. It also computed the quiet answer's power spectrum; its tops came back as H160's to the digit. Of the answer's power, 10, 25, 50, 75 and 90 % lies below:
- ω = 0.19, 0.28, 0.44, 0.61 and 0.70 a time unit as it comes;
- ω = 0.10, 0.15, 0.21, 0.31 and 0.48 summed once.

Only 0.1 % lies above ω = 1. So the assumed band (0.2 to 1.5, middle 1.0) was too high.

What the code now does:
- **Reach.** A sensor's reach is the share of the answer's power, in the sensor's own kind, that lies inside the sensor's band (linear between the check's points): 0.8 and up "reaches", 0.2 to 0.8 "in part", under 0.2 "no".
- **The face.** Its gain is weighted over that spectrum. A cell at the block's edge also loses part of its own signal through the face.
- **The AE sensor's pressure row is dropped.** The factor 12 between its two calibrations is water's ρc against the block's, so it was never a second estimate.
- **Heat and sensor together** are combined one way of listening at a time.

The q's do not depend on the band, because each noise is flat in its own kind.

*Result:* the checks:
- In sea water at 283 and 293 K the heat spectrum gives 25.3 and 25.4 dB re 1 µPa²/Hz at 100 kHz, against 25 quoted after Mellen (1952). It is 4πρkTf²/c exactly (Lean `heat_pressure_is_mellen`). The check notes that this is the same count of waves as H161, so it confirms the algebra and the units, not the physics.
- F(ka) computed matches 2/(ka)² from ka = 5 up (0.0793 against 0.0800). The check found the same values by pair distances and by Monte Carlo.
- The heat q of H161 comes back to the last digit (1.04, 0.57, 0.33; Galfenol 0.11, 0.04).

At the sensor's own frequency, against the heat in a Terfenol-D block (300 K):

| sensor (what it measures) | frequency | its noise (a √Hz) | heat at a point | sensor over heat: point; over its face |
|---|---|---|---|---|
| piezo AE sensor R15α with 2/4/6 preamp (velocity: as it comes) | 160 kHz | ≥ 6.3·10⁻¹³ m/s | 5.0·10⁻¹² | ≥ 0.13; ≥ 0.47 |
| PVDF membrane hydrophone 0.4 mm (as it comes) | 10 MHz | 0.059 Pa | 0.0052 | 11; 57 |
| silicon waveguide etalon SWED-40, optical (as it comes) | 88 MHz | 0.012 Pa | 0.046 | 0.26; 0.26 |
| laser Doppler vibrometer UHF-120 (summed once) | 0.6 GHz | 5.0·10⁻¹⁴ m | 4.9·10⁻¹⁸ | 1.0·10⁴; 1.1·10⁴ |
| stroboscopic optical sampling (repeated drive only) | 6 GHz | 5.5·10⁻¹⁴ m | 4.9·10⁻¹⁸ | 1.1·10⁴; 8.3·10⁴ |
| heterodyne Michelson to 10.4 GHz | 5 GHz | 3.6·10⁻¹³ m | 4.9·10⁻¹⁸ | 7.3·10⁴; 4.5·10⁵ |
| Michelson at the shot-noise limit, 10 mW (derived; formula from memory) | 1 GHz | 5.8·10⁻¹⁶ m | 4.9·10⁻¹⁸ | 117; 151 |
| slow-light fibre Bragg grating, 21 mm (as it comes) | 1.5 kHz | 1.3·10⁻¹³ | 2.6·10⁻¹⁷ | 5000; 5000 |
| fibre Bragg grating resonator (2010) | 1 kHz | 10⁻¹³ | 1.7·10⁻¹⁷ | 5800; 5800 |
| capacitive sensor PI D-100 (summed once) | 100 Hz | 2·10⁻¹¹ m | 4.9·10⁻¹⁸ | 4·10⁶; 4·10⁶ |

Notes on the table:
- The AE figure divides the preamp's noise at 135–185 kHz by the sensor's peak sensitivity, which is at 75 kHz, so it is a lower bound on the sensor's noise.
- The fibre gratings' floors are, by their authors' own account, the fibre's own thermal phase noise at kilohertz. They do not carry to MHz–GHz.

The face that hears the block, weighted over the answer's spectrum. Gains are in signal over heat, against a point listener; the figures in brackets are the check's.

| face, ka = 2.6 at | cell straight ahead | cell at the edge (38°) | heat q, Terfenol-D 0.1 / 0.03 / 0.01 T (straight ahead) |
|---|---|---|---|
| ω = 1.0 (as first set) | 1.08 (1.06) | 1.03 | 0.97 / 0.53 / 0.31 |
| ω = 0.70 (top of the as-it-comes band) | 1.19 (1.13) | 1.05 | 0.87 / 0.48 / 0.28 |
| ω = 0.48 (top of the summed-once band; edge cells cut above it) | 1.45 (1.34) | 1.07 | 0.72 / 0.39 / 0.23 |
| one frequency | 1.73 | 1.23 | — |

The code's gains run 2 to 8 % above the check's, because the code interpolates the spectrum linearly between the check's percentiles. The first draft's column (0.60, 0.33, 0.19) used 1.73, which overstates the gain.

At a reading pulse's frequencies: the q a cell needs for 1 % misread (0.1 % in brackets), strength 0.2, two rounds, 98 listeners. The share is the part of the answer's power inside the sensor's band. "No" means under 0.2, and the q given for such a sensor is what its noise would give if it held there.

| grain (as it comes; summed once, 10–90 %) | heat alone (summed twice; as it comes) | UHF-120 vibrometer | shot-limited Michelson | SWED-40 | PVDF membrane | micro-ring scaled to the face (ω = 0.70) |
|---|---|---|---|---|---|---|
| Terfenol-D 0.1 T (0.53–1.96 GHz; 0.28–1.35 GHz) | 1.04 (1.52); 1.22 | 1.05·10⁴, share 0.85 | 122 | 0.023, share 0.04 | 0.11, 0.01 | 67 |
| Terfenol-D 0.03 T (160–589 MHz; 84–404) | 0.57 (0.83); 0.67 | 5760, 1.00 | 67 | 0.042, 0.24 (in part) | 0.21, 0.02 | 11 |
| Terfenol-D 0.01 T (53–196 MHz; 28–135) | 0.33 (0.48); 0.38 | 3330, 1.00 | 38 | 0.073 (0.12), 0.94 (reaches) | 0.36, 0.07 | 2.1 |
| Galfenol 0.1 T | 0.11 (0.16); 0.13 | 2030, 0.85 | 23 | 0.0034, 0.04 | 0.017, 0.01 | 4.1 |
| Galfenol 0.01 T | 0.04 (0.05); 0.04 | 642, 1.00 | 7.4 | 0.011, 0.94 (reaches) | 0.053, 0.07 | 0.13 |

H157 allows q up to 1.0, 1.33 and 1.78 with cells 2, 3 and 4 widths apart.

Heat and the SWED together, at Terfenol-D 0.01 T:
- listening as it comes: 0.39;
- listening summed twice: 0.57;
- a listener fitted to the mixed noise lies between **0.34 and 0.39**.

The miniature piezo (intravascular), scaled the same way, needs 4·10³ to 2·10⁶.

A pressure sensor outside the block, coupled through water:
- it takes the block's stress at 0.165 of its value (Terfenol-D) or 0.129 (Galfenol);
- it hears the water's own heat, which over the answer is 2.2 and 3.8 times what the heat is inside the block;
- its own noise counts 6.0 and 7.8 times as much.

For the SWED at Terfenol-D 0.01 T that makes q about 0.44 from the sensor and 0.72 from the heat, about 0.84 together. That is still under H157's 1.0, with little room (arithmetic by hand from the printed factors).

The SWED's figure and the water's heat. The SWED's 12 mPa/√Hz at 88 MHz lies below the water's heat at a point at 88 MHz (16 mPa/√Hz by Mellen's formula), which at first looked like a paradox. The check resolved it from the paper's Methods:
- The noise was measured in 5–30 MHz against a needle hydrophone and carried up to 88 MHz by the response ratio, about 2.2.
- In that band the water's heat is only some 3 mPa/√Hz, against the 26 measured. So the figure is the sensor's own noise.
- The water's heat at 88 MHz was never in it. With the chip as a rigid baffle, that heat is 11.6 mPa/√Hz for a wave arriving face on.
- A measurement made at 88 MHz would show about 17 mPa/√Hz in all.

**Verdicts on the predictions:**
- **(1) holds.**
- **(2) holds for Terfenol-D and fails in two figures for Galfenol.** For Terfenol-D the heat is 4.94 am/√Hz, the sensors are 1.0·10⁴ to 7.3·10⁴ above it, and a cell then needs q of 3300 to 76 000. Galfenol's heat is 2.77 am/√Hz, not 3 to 4, and the 360 fm Michelson is 1.3·10⁵ above it. The shot limit is 117 and 208 times above.
- **(3) holds for the PVDF membrane (11 and 57) and the fibre gratings (5000 to 16 000), and holds as a lower bound for the AE sensor (at least 0.47). It is refuted for the SWED,** which is 0.26 of the heat at a point, quieter than the factor 3 foretold.
- **(4) holds as worded** (1.73 at ka = 2.6, 1.39 at ka = 2.0, at one frequency), but the gain it implies does not carry over to the answer's band: 1.08 to 1.45 straight ahead and 1.03 to 1.07 at the edge.
- **(5) holds.** The UHF-120 covers 0.85 of the 0.1 T grain's power; no pressure or strain sensor found covers more than 0.04 of it.
- **(6) holds for the miniature piezo, and for the micro-ring it depends on the face.** With the face as first set (ka = 2.6 at ω = 1.0) the micro-ring is 13.1 times the heat (Terfenol-D, 0.01 T): refuted. With the face sized at the answer's band (ω = 0.70) it is 6.4 times (Galfenol 3.6), within 10.
- **(7) is the naming, carried through.** The vibrometer and the interferometers do best listening summed twice, but only just (6.34 against 5.42). The SWED, PVDF, AE and fibre sensors want listening as it comes (7.44 against 1.18).

So the answer to the open question splits by what the sensor measures:
- **Displacement sensors.** Every one found (vibrometer, interferometers, capacitive) is 10⁴ times or more above the heat, because the heat displacement of a stiff block is attometres a √Hz. Even at the shot limit of 10 mW on a micron spot it is 100 to 200 times above. With these a cell would need a q of thousands, against H157's limit of about 1. They are also the only sensors found that reach the 0.1 T grain's band.
- **Strain and pressure sensors** can be quieter than the heat. The optical SWED is 0.26 of it at 88 MHz. The heat in strain grows as the frequency, which only helps such sensors higher up. With a point optical pressure sensor of the SWED's figure (it covers 0.94 of the 0.01 T grain's band), the softest grains are read at the heat's limit, not the sensor's: q 0.34 to 0.39 against 0.33 to 0.38 from heat alone, under H157's 1.0.
- **So the sensor pairs with the way of listening as H160 found,** and a pressure or strain sensor listening as it comes is the pair that can stand at the heat. For the 0.1 T grain, no sensor near the heat was found that reaches 0.5 to 2 GHz.

At 77 K the heat's q falls by √(300/77): 0.53, 0.29 and 0.17 for Terfenol-D. The sensors' q's do not, so the SWED with the heat at 0.01 T comes to 0.18 to 0.21.

Not claimed, and not tested:
- Every sensor figure is the maker's or the authors' figure in their own setting (water for the hydrophones and the SWED), carried over to a solid as stress, strain or displacement.
- The SWED's noise is taken as flat up to 230 MHz, its −6 dB point, and its 88 MHz figure is itself carried up from 5–30 MHz.
- The AE sensor's face is its housing.
- From memory: the spot sizes, the fibre resonator's frequency and length, the capacitive plate, sea water's density and speed of sound, and the shot-noise formula (the check gets 5.79·10⁻¹⁶ balanced and 8.2·10⁻¹⁶ for one port).
- Free faces and the three kinds of wave in a solid change the heat a sensor feels by a factor of a few, as H161 noted.
- The heat averaged over a face is not quite flat summed once; H160's tolerances were used unchanged.
- Noise times area scaled to a smaller face is an extrapolation.
- The answer's spectrum comes from the check's computation, interpolated linearly between its percentiles.
- No figure was found for gigahertz thin-film (ZnO, AlN) transducers or for accelerometers.

## H165. How well the listener must know the block and the grain

*Statement:* the listener who knows what was sent (H132) works out each cell's answer, up and down, from a model of the block (the sound's speed, the cells' places) and of the grain (its hold, the steady field, its friction, how strongly the strain lowers its hold), and fits the heard sound with it. In H159 it read all 880 bits of the 22 older streams taking the cell alone, with the sound as it comes, and H160 found what noise it stands; there the model was the block itself. Here the block is one thing and the model another. The streams are the 22 of H159 (14 runs; forty cells some 14 pulse widths apart, 86 other places, a read every pulse length). What is wrong: (a) the sound's speed: the block's sound is faster than the reader takes it by ε (0.1, 0.3, 1, 3 % and −0.3 %), and the reader times its senders and its listening with the speed it takes; (a′) the same, but the travel time from each sender to the middle of the block is measured (one pulse sent across), so only the difference of the ways to a cell and to the middle is wrong (0.3 to 10 %); (b) the grain's law: the model's hold, steady field, friction or strength felt is the true one times 1 + ε, both signs, 2 to 50 %; (c) the cells' places: each cell lies δ pulse widths from where the reader takes it and aims (0.05 to 0.5, a random direction a cell, a second draw at 0.2); (d) the written share changes the speed (H155: as 1/√(1 + gχ), χ 0.1944 empty and 0.0498 written) and it is not followed: the block timed empty and read holding the pattern, g = 0.04 (a clump of H161 in cells 3 widths apart) and 0.26. In (a), (a′), (c) and (d) the plain listener has the same wrong delays; in (b) it fits the model grain's quiet answer. For each: bits right without noise for the plain listener, the knowing one taking the cell alone, with the others at one half, and after two rounds; and σ₁ for 1 % misread after two rounds (H160's measure; noise flat in the sensor's own quantity, and flat in the sound summed once; strength 0.2, 760 bits; two seeds), listening as it comes and summed twice. Predictions, written before the run, by hand: (a) the answer comes back shifted by ε times the way there and back, about 130 pulse widths, so 0.13 widths at 0.1 %, 0.39 at 0.3 %; as it comes the knowing listener (cell alone) misreads at most 3 of 880 at 0.1 %, 10 to 60 at 0.3 %, more than the plain listener's 65 at 1 %: it falls to the plain count between 0.3 and 1 %; two rounds: none at 0.1 %, under 65 at 0.3 %; summed twice fewer misreads at 0.3 %, and it falls to its own plain count (854) between 0.3 and 1 %; σ₁ at 0.1 % is 0.85 to 1 of the true model's; the plain listener with the same wrong delays does no better than the knowing one in any block; (a′) the shift is second order in a cell's distance from the middle (7 to 20 widths times ε): no misread at 0.3 %, at most 5 at 1 %, the fall to the plain count between 1 and 5 %, for two rounds between 3 and 10 %; (b) the shares scale as the true answer over the modelled one (an up grain's answer goes as the strength felt to the power 2.2, the hold to about −3, the steady field to about +2.5; the friction hardly enters): cell alone as it comes, no misread at ±2 %, 1 to 15 at 5 % overstated, 30 to 120 at 20 % overstated, under 5 at 20 % understated; two rounds none at ±5 %, under 10 at ±10 %, under 65 at ±20 %; the friction off by ±50 % adds no misread and changes σ₁ by under 5 %; (c) shares about 0.97 at 0.2 widths and 0.7 to 0.8 at 0.5 as it comes: no misread at 0.05 and 0.1, at most 5 at 0.2, 5 to 60 at 0.5 (no fall to the plain count up to 0.5); two rounds none up to 0.2, at most 5 at 0.5; (d) this is (a) at ε = 0.036·g half written, 0.14 % at g = 0.04 and 0.9 % at 0.26: at most 10 misreads at 0.04, fewer right than the plain listener at 0.26, the fall at g between 0.08 and 0.3.
*Test:* `python3 analyzer/hypotheses.py how_well_the_listener_knows` (19 minutes on 4 cores; a first run on H127's two streams alone, after which the two checks of the cause below were added; a second run on those two streams with samples twice as close). Independently checked (own code, with a listener that fits its clock and new stream sets 165 and 166).
*Result:* bits right of 880 (plain; knowing, cell alone; others at one half; two rounds), and σ₁ for 1 % after two rounds with noise flat in the sensor's own quantity (strength 0.2):

| the model has wrong | as it comes | σ₁ | summed twice | σ₁ |
|---|---|---|---|---|
| nothing | 815; 880; 880; 880 | 7.42 | 854; 871; 880; 880 | 8.81 |
| speed +0.1 % | 757; 878; 880; 879 | 4.62 | 850; 869; 880; 880 | 8.39 |
| speed +0.3 % | 329; 269; 270; 269 | – | 831; 859; 871; 874 | 2.90 |
| speed +1 % | 270; 269; 269; 269 | – | 272; 270; 273; 271 | – |
| speed −0.3 % | 276; 269; 270; 269 | – | 822; 855; 871; 876 | 1.90 |
| speed +0.3 %, middle known | 811; 880; 880; 880 | 7.01 | 853; 869; 880; 880 | 8.72 |
| speed +1 %, middle known | 742; 841; 844; 843 | – | 851; 869; 880; 880 | 7.59 |
| speed +3 %, middle known | 313; 297; 296; 294 | – | 749; 751; 698; 705 | – |
| place 0.1 widths off | 806; 880; 880; 880 | 6.78 | 853; 871; 880; 880 | 8.69 |
| place 0.2 (other directions) | 779; 879; 880; 879 (777; 872; 876; 877) | 4.47 (4.18) | 854; 871; 880; 880 (853; 870; 879; 880) | 8.18 (8.06) |
| place 0.5 | 300; 283; 277; 279 | – | 828; 857; 867; 876 | 3.22 |
| written share, g = 0.04 (ε 0.11 to 0.17 %) | 756; 806; 799; 801 | – | 850; 868; 880; 880 | 8.32 |
| written share, g = 0.26 (ε 0.68 to 1.05 %) | 565; 589; 589; 589 | – | 605; 596; 594; 594 | – |
| hold −2 % / +2 % | 791; 878; 880; 880 / 829; 880; 880; 880 | 6.38 / 7.56 | 851; 870; 880; 880 / 856; 870; 880; 880 | 8.08 / 9.00 |
| hold −5 % / +5 % | 677; 817; 819; 820 / 835; 877; 877; 877 | – / 6.95 | 833; 866; 874; 875 / 856; 869; 880; 880 | 5.92 / 8.47 |
| hold −10 % / +10 % | 366; 271; 270; 269 / 846; 856; 854; 856 | – / 5.47 | 757; 778; 734; 733 / 831; 852; 880; 880 | – / 6.38 |
| hold +20 % | 831; 824; 830; 830 | 2.79 | 772; 794; 865; 874 | 1.29 |
| strength felt +5 % / −5 % | 784; 874; 876; 876 / 832; 880; 880; 880 | 6.42 / 7.58 | 850; 870; 880; 880 / 858; 870; 880; 880 | 8.08 / 8.99 |
| strength felt +10 % / −10 % | 725; 856; 847; 859 / 847; 880; 880; 880 | 4.44 / 7.03 | 837; 863; 874; 874 / 855; 869; 880; 880 | 6.84 / 8.59 |
| strength felt +20 % / −20 % | 564; 417; 380; 395 / 858; 875; 875; 875 | – / 5.07 | 801; 828; 826; 838 / 829; 846; 880; 880 | 3.03 / 6.39 |
| steady field +5 % / −5 % | 744; 864; 867; 868 / 838; 880; 880; 880 | 4.83 / 7.29 | 837; 866; 876; 876 / 856; 869; 880; 880 | 6.38 / 8.47 |
| steady field +20 % / −20 % | 278; 269; 270; 269 / 850; 866; 869; 870 | – / 2.73 | 495; 357; 279; 286 / 745; 781; 841; 858 | – / – |
| friction −50 % / +50 % | 737; 878; 880; 879 / 840; 879; 880; 880 | 5.30 / 7.48 | 854; 870; 880; 880 / 855; 870; 880; 880 | 8.78 / 8.82 |

(– : 1 % or more misread without noise. 269 right is the count of written cells: every cell read as written.) Two seeds of the noise agree within 0.07 in every σ₁. With noise flat in the sound summed once the true model stands 5.43 and 6.34 and the order of the rows is the same. No grain was turned by any reading in the block; in the model's own block, the grains the model has turning are 1, 3, 20, 112 for the hold 2, 5, 10, 20 % too low, 4 and 21 for the strength felt 10 and 20 % too high, 3 and 82 for the steady field 5 and 20 % too high.

The two checks of the cause, added after the first run on two streams. The cell's own answer, fitted against the model's over shifts of up to 20 time units, comes back shifted by about −1.3, −4.00, −13.07 and +4.00 time units for the speed +0.1, +0.3, +1 and −0.3 % wrong (as it comes and summed twice alike), where the travel times foretell −1.33, −3.99, −13.20, +4.01 (at 0.1 % the run's grid of half a time unit gave −1.50; the run with samples twice as close gave −1.27, and the independent check on a grid of a tenth −1.32; at 3 % the shift is outside the 20 searched). With the travel time to the middle measured the shift is −0.01, −0.26, −0.52 time units at 0.3, 1, 3 % (foretold −0.09, −0.31, −0.92); with the places 0.1 to 0.5 widths off it is under 0.3. The main frequency of the cell's own answer in the streams is 0.514 radians a time unit as it comes and 0.111 summed twice; it depends on how it is taken (the independent check finds 0.644 from the quiet answer), so the swing is 10 to 12 time units as it comes and the figures below rest on the measured crossing, not on the period.

An independent check (the checker's own code written from H159's description, with another time step, another way of laying the drive and a wider window; the numbers in this paragraph and the next table are the check's) reproduces H127's streams nearly bit for bit (model right 153; 160; 160 and 155; 158; 160; speed +0.3 % 54; 40; 40 against our 55; 40; 40) and finds the same physics in which delay uses which speed. It adds three things. First, a shift lowers only the empty cells' shares: a written cell hears its down answer, and a shifted down answer laid on the up-less-down difference stays near 0 (−0.04 at a shift of 3 time units), so the failure is one-sided, every cell read as written. On the quiet answer at the strength 0.2 the empty cell's share is 0.87, 0.73, 0.56, 0.35, 0.15, −0.22 at shifts of 1, 1.5, 2, 2.5, 3, 4 time units: it crosses the line at 0.5 at about 2.2 time units (1.8 at the strength 0.3) and changes sign only at about 3.4 (2.8). Summed twice it is 0.97 at 1.5, 0.78 at 4, 0.55 at 6. Between 0.1 and 0.3 % the knowing listener, cell alone, as it comes, reads 158, 107, 49, 40 of 160 at 0.1, 0.15, 0.2, 0.3 %. Second, a listener that fits its own clock from what it hears, one shift for the whole stream chosen to explain all cells best, takes the whole loss away up to 0.3 %:

| speed wrong by (the check's, as it comes, cell alone) | 0 | 0.1 % | 0.15 % | 0.2 % | 0.3 % | −0.3 % | 1 % | 3 % |
|---|---|---|---|---|---|---|---|---|
| H127's streams, 160 bits: no fit / one shift fitted / each cell's shift known exactly | 160 / 160 / 160 | 158 / 160 / 160 | 107 / 160 / 160 | 49 / 160 / 160 | 40 / 159 / 159 | 40 / 160 / 160 | 40 / 133 / 132 | 40 / 40 / 40 |
| new sets 165 and 166, strength 0.2, 160 bits: no fit / one shift fitted | 160 / 160 | 160 / 160 | 132 / 160 | 54 / 160 | 49 / 160 | 49 / 160 | 49 / 137 | 49 / 49 |
| new set 165, strength 0.3, 80 bits: no fit / one shift fitted | 80 / 80 | 80 / 80 | 31 / 80 | 25 / 80 | 25 / 80 | 25 / 80 | 25 / 58 | 25 / 25 |

The fitted shift lands on the true one (−1.5, −2.0, −2.5, −4.0, −13.0 time units). One fitted speed (each cell's shift that speed times its own way) does as well (139 and 59 at 1 % on the new sets). Summed twice the fitted shift loses nothing at 1 % (158 of 160 as with the model right; 158 and 79 on the new sets). What is left at 1 % as it comes (27, 23 and 22 bits) is not the clock: knowing each cell's shift exactly does no better (28 lost). It is the senders' pulses arriving spread at the cell, eps times the spread of the ways, which no listening clock mends. A separate shift for each cell is worse (11 of 160 lost summed twice even with the model right: a free shift lets written and weak cells fit the others' sound). The fit needs empty cells to lock onto; a block written full gives it nothing, so a reader would keep reference cells empty (not tried). Third, on the new sets the unaided edge is 0.15 to 0.2 % at the strength 0.2 and 0.1 to 0.15 % at 0.3, whose answer swings faster (a pattern seen after the run, as the checker says).

Where the knowing listener falls to the plain listener's count of the true model (815 as it comes, 854 summed twice), cell alone (two rounds the same but where said):

| what is wrong | as it comes | summed twice |
|---|---|---|
| speed, not measured, no clock fitted | between 0.1 and 0.3 % (at g = 0.04, ε 0.11 to 0.17 %, already 806; the check: near 0.15 %) | between 0.3 and 1 % |
| speed, one clock shift fitted a stream (the check's, 400 bits) | between 0.3 and 1 % (all but 1 right to 0.3 %) | not up to 1 % |
| speed, travel time to the middle measured | between 1 and 3 % | between 1 and 3 % |
| place | between 0.2 and 0.5 widths | not up to 0.5 |
| hold too low | between 5 and 10 % | between 5 and 10 % |
| hold too high | not up to 20 % | between 5 and 10 % (two rounds: not up to 20) |
| strength felt too high | between 10 and 20 % | between 10 and 20 % |
| strength felt too low | not up to 20 % | between 10 and 20 % (two rounds: not up to 20) |
| steady field too high | between 5 and 20 % | between 5 and 20 % |
| steady field too low | not up to 20 % | between 5 and 20 % (two rounds: not up to 20) |
| friction | not up to 50 % | not up to 50 % |
| written share not followed | g under 0.04 | g between 0.04 and 0.26 |

**(a) is refuted but for its ends: at 0.1 % the knowing listener misreads 2 (holds), but at 0.3 % it reads every cell as written (611 misreads, not 10 to 60), and it falls to the plain count between 0.1 and 0.3 %, not 0.3 and 1 %; summed twice holds (859 at 0.3 %, the fall between 0.3 and 1 %); σ₁ at 0.1 % is 0.62 of the true model's as it comes (refuted) and 0.95 summed twice (holds); the plain listener with the same wrong delays reads more than the knowing one where both fail (329 against 269 at 0.3 %: refuted). (a′) half holds: nothing lost at 0.3 % and the fall between 1 and 3 %, but 39 misreads at 1 % (at most 5 foretold), and two rounds fall to the plain count between 1 and 3 % as well (3 to 10 % foretold). (b) is refuted in most of its numbers: 2 misreads at a hold 2 % too low, 63 at 5 % too low and 16 at a steady field 5 % too high (1 to 15 foretold), 463 to 611 at 20 % overstated (30 to 120), and an understated model costs too (56 misreads at a hold 20 % too high); two rounds are not clean at ±5 %; the friction off by 50 % costs 0.71 of σ₁ as it comes (refuted), nothing summed twice. (c) holds up to 0.2 widths for the cell alone with the first draw of directions (one misread; the second draw has 8, over the 5 foretold, and two rounds miss 1 and 3 where none were foretold) and is refuted at 0.5 (597 misreads, not 5 to 60). (d) is refuted: g = 0.04 already costs 74 misreads as it comes (at most 10 foretold); at 0.26 both ways read fewer than the plain listener (holds). All of (a) and (d) is for a reader that does not fit its clock; the independent check shows one fitted shift a stream removes the loss up to 0.3 %.**

What the knowing listener must know unaided is the moment of the answer, to about a sixth of a swing. The model's answer is laid on the heard one at a moment the model works out. If that moment is off, the empty cells' shares fall and the written cells' stay near 0, and a bit is lost when an empty cell's share crosses 0.5. On the quiet answer that happens at a shift of about 2.2 time units at the strength 0.2 and 1.8 at 0.3; the sign changes only later, at 3.4 and 2.8 (the check's figures). Since the lowest empty cell in the streams stood at 0.53, the weakest cells go a little before that. The swing as it comes is 10 to 12 time units, so 2 time units is about a sixth of it (`phase_of_a_shift`); summed twice the answer swings about five times slower, and the share is still 0.55 at 6 time units. A wrong speed moves every answer by ε times the way there and back, 130 to 138 pulse widths, as the fit confirms: about 1.3 time units at 0.1 % (2 misreads), 4 at 0.3 % (everything lost as it comes, 21 misreads summed twice), 13 at 1 % (everything lost both ways). So a reader that neither measures its travel times nor fits its clock needs the speed to about 0.15 % as it comes (0.1 to 0.3 % in our streams; near 0.15 % in the check's) and 0.3 to 1 % summed twice, against the 2 % at which H155 found a write losing a tenth of its sum. A write needs the pulses to meet each other; a read needs them to meet the listener's clock as well. But the clock is cheap to get. Each cell's shift is eps times its own way there and back, and those ways differ only from 130 to 138 widths, so one shift serves the whole stream (`one_clock_for_the_stream`: at 1 % the cells differ by 0.8 time units). The check fits that one shift from the heard answers and reads all but 1 of 400 bits right up to 0.3 % as it comes, and everything to 1 % summed twice. For a reader that does not fit its clock, the written share alone moves the speed by more than the tolerance (H155: `written_share_speed_g004`, 0.14 % at g = 0.04 half written, 0.9 % at 0.26), and it cannot use the sound as it comes even with the smallest clumps H161 allows. With a fitted clock both g fall inside the range the check found readable (0.11 to 0.17 % fully; 0.7 to 1.05 % with a sixth to a quarter of the bits lost as it comes at 1 %, none summed twice). That is expected, not run: (d) was not run with a fitted clock. Measuring the travel time to the middle does much the same as a fitted clock (0.26 time units left at 1 %), and the speed may then be wrong by 1 % before the count falls to the plain one. What is lost at 1 % as it comes (39 bits) is not the mean shift. We had guessed it to be the spread of the senders' arrivals about the cell (ε times the spread of the ways less the way to the middle), the same as a place half a width off brings (a spread of ±5 time units over the senders, where the mean shift is under 0.3). The check confirms it directly: with each cell's shift known exactly, 1 % still loses 28 of 160. Summed twice the answer swings five times slower, and the tolerances of the speed and the place are three times wider or more (at 0.5 widths off it still reads 857 taking the cell alone and 876 after two rounds); with the travel time to the middle measured the two ways are alike (the fall between 1 and 3 % for both).

The grain's law matters most where it moves the model's grain toward its threshold. A model whose grain is softer than the true one (hold too low, steady field or strength felt too high) puts its grain nearer the threshold, where the answer grows steeply (the read already lowers the hold by 0.26 to 0.42 in these streams, H123, and a hold 10 % low brings the threshold from 0.4 to 0.33), so it predicts answers far larger than the block gives and reads every cell as written. In some streams its grains even turn (3 at a hold 5 % low, 20 at 10 %, 112 at 20 %, of some 2300 grains modelled in the 14 runs), but turning is not needed for the failure: in H127's two streams (the strength 0.2) a hold 10 % low reads every cell as written with no model grain turned (the highest written cell's share +0.07, every empty one below it). A model whose grain is stiffer predicts a smaller up-less-down difference, the shares spread (the lowest empty cell at −1.21 and a written one at +0.74 for a hold 20 % high), because what the others send is divided by a smaller answer: the cell alone loses 56 bits, two rounds 50 as it comes and 6 summed twice. The hold must be known to better than 5 % (2 % too low costs 2 bits as it comes, 5 % costs 63, and two rounds do not mend it), the steady field likewise (5 % too high costs 16), the strength felt to about 5 % (6 bits; 24 at 10 %); the friction to 20 % as it comes (at 50 % low σ₁ falls to 0.71: the answer as it comes swings near the grain's own 0.733 and its ringing depends on the friction) and not at all summed twice. Since the strength felt is the read's own strength times the coupling, the senders' output must be known to 5 % as well.

Which way to listen. With the model right, the sound as it comes reads more (880 against 871 cell alone, H159) and, with a pressure sensor, stands more noise (H160). With the model a little wrong it is the more fragile in every respect of the block: the speed (0.1 against 0.3 % unaided; with a fitted clock, by the check, 0.3 against 1 %), the written share, the place (0.2 against over 0.5 widths). For the grain, summed twice is the more forgiving where the model's grain is too soft (a hold 10 % low: 778 against 271) and as it comes where it is too stiff (a hold 20 % high: 824 against 794). So the sound as it comes needs a reader that measures its travel times or fits its clock from what it hears; summed twice with a fitted clock tolerates a speed 1 % wrong.

Checks. Two seeds of the noise (σ₁ within 0.07). A second draw of the places' directions at 0.2 widths: 872 against 879 cell alone, 877 against 879 after two rounds. With samples twice as close (H127's two streams, all 49 cases): the bits right are the same in 96 of 98 rows and one bit apart in the other two (the plain listener summed twice at a speed 0.1 % wrong, 154 for 155; two rounds at 1 % with the middle known, 150 for 149); σ₁ is √2 times as large throughout (9.55 for 6.79 as it comes, 12.38 for 8.79 summed twice), as H160 found for noise of one strength a unit of band, so its ratios between rows stand; the shift found is −1.27, −3.99, +4.02 time units at +0.1, +0.3, −0.3 % (foretold −1.33, −3.99, +4.02; the search there reaches only 10 time units, so the 1 % figure is cut off). The true model gives H159's counts in all 22 streams and H160's σ₁ (7.42 and 8.81 for 7.44 and 8.81; 5.43 and 6.34 for 5.42 and 6.34).

Not tried, and so not claimed: the lattices of H158 (cells 2 and 3 widths apart; there the others' sound is larger and the model's others count for more); errors together (a speed and a hold both a little wrong); a block whose speed varies from place to place (here one speed for the whole block); in our own code, a reader that corrects its model from what it hears (the clock was fitted only in the independent check, on 5 streams and without noise; the grain's law and the written share (d) were not tried with a fitted clock; a block with no empty cells to lock onto was not tried); the time step of the grain's equation (only the sampling of the record was varied); and noise with the model wrong beyond the σ₁ listed. All of H159's and H160's cautions stand: one grain to a cell, one scalar wave.

Status row:

## H166. The grains of one clump acting on each other

*Statement:* until now the grains of a cell were independent (H126) and a clump was one source (H157). In a real clump they act on each other in two ways. (1) As magnets: the field of grain j at grain i, in units of the anisotropy field, is (M_s/B_k)·V/(4π r³)·(3 r̂r̂ − 1)·m_j. It favours neighbours end to end (along the easy axis) standing alike and neighbours side by side standing opposite. With grains filling a share f of the clump and r counted in the clump's volume per grain a, it is D·(a/r)³·(3 r̂r̂ − 1)·m_j, with the one number D = (M_s/B_k)·f/(4π), the dipole number (`dipole_number`). (2) Through the sound: a grain whose m_z² changes sends sound by H157's law, here kept inside the clump with its delay (the clump is 0.83 pulse widths across, 8 time units of travel for pulses 10 wide). In this scalar wave a grain that leans and stays leaned strains nothing around it; only change does. A real solid also has a part that lasts (the field of a strained grain falls as 1/r³). That part is not in our model and is tried only as a stand-in of the magnets' form, κf/(4π)·Σ(a/r)³(3cos²θ − 1)(m_zj² − 1), with either sign. Its form and sign are assumed, not derived. For one material the sound's number κ over the magnets' number M_s/B_k does not depend on B_k (`couplings_in_a_fixed_ratio`): it is 0.17 for Terfenol-D and 0.0075 for Galfenol.

The clump: N = 8, 27 or 64 grains on a cube 0.83 pulse widths on a side (H157's clump), or 64 at random in a ball of the same volume, no two closer than the grains' diameter at f = 0.3 (the closest pair 0.83 a). Each grain has its own hold (spread 5 %, H126), all easy axes lie along z, and the steady field is 0.3 at 45° (H120), friction 0.1, H119's equation of motion with RK4. The clump sits at a random target of H115's block (98 senders), each grain gets the lowering the write leaves at its own place (0.91 to 1.00 of the sum), and the pulses are 10 time units wide. Rows: writes from all up at the strengths 0.30 to 0.90 and the full 0.667; reads at 0.2 and 0.3 of an unwritten (all up) and a written (all down) clump; no pulse at all from all up, from all down, and from three halvings (a random half, the lower half in z, the half at x < 0). Material values: M_s/B_k = 10, 33, 100 for Terfenol-D at B_k = 0.1, 0.03, 0.01 T (M_s = 1.0 T from memory, as in H130. The maker's B–H curve (ETREMA, on tdvib.com, read by the independent check on 5 Dec 2026) gives at least 0.77 T: 0.96 T at 156 kA/m and still rising. With 0.8 T every f limit below grows by 1.25.) For Galfenol M_s/B_k is 17 and 170 at 0.1 and 0.01 T (M_s = 1.7 T as H130 cites it, Materials Transactions 43, 881, 2002; the check did not find it again, and from memory it is 1.5 to 1.6 T). κ comes from H130's values as in H155.

Predictions, written before the run. (1) D for Terfenol-D of 0.1 T is 0.040 to 0.40 for f from 0.05 to 0.5, ten times that for 0.01 T; for Galfenol of 0.1 T it is 0.068 to 0.68 (arithmetic). (2) With no pulse, an unwritten clump keeps every grain for D ≤ 0.05 in every geometry. In the cube of 64 the first grains turn by themselves at a D between 0.1 and 0.3; the cube of 8 stands to D ≥ 0.2 (by hand the field along z from the other seven is zero when all stand alike, `cube_of_eight_feels_nothing`); a random packing breaks at a D 1.5 to 3 times smaller than the cube of 64; a written clump stands at least as far. (3) For D ≤ 0.05 the full write turns every grain, and the strength at which all turn moves by under 0.03. At D ≥ 0.4 at least a quarter of the grains stand against the field after the full write, over 0.3 of the side-by-side neighbour pairs are opposite, and under 0.1 of the end-to-end pairs. (4) Reads at 0.2: for D ≤ 0.05 the clump's answer (the dip of its mean m_z², summed twice) is within 10 % of that of independent grains and no grain is changed; at D = 0.2 the ratio of the unwritten to the written answer is over 20 % below that of independent grains. (5) A half-turned clump left alone stays exactly for D ≤ 0.05 in all three halvings; the halves lying on top of each other relax at a lower D than the halves lying side by side. (6) The sound changes no final state against the magnets alone and moves no write threshold by a step (0.05), for Galfenol at every f and for Terfenol-D of 0.1 T up to f = 0.15; for Terfenol-D of 0.01 T at f ≥ 0.15 the sound alone leaves grains unturned or turns written grains back. (7) The stand-in for the lasting strain moves the write threshold by under 0.05 at f ≤ 0.3 (Terfenol-D, 0.1 T). (8) What follows: a clump of Terfenol-D grains of 0.1 T acts as independent grains only for f up to 0.05 to 0.1; the softest grains (0.01 T) need f under about 0.01.

*Test:* `python3 -c "import hypotheses as h; h.grains_of_one_clump(part=P)"` in analyzer/ with P the parts `dipole` (the magnets alone; D from 0 to 1, two sets), `check` (half the time step, 1000 time units of waiting instead of 300, two other sets) and `materials` (cubes of 64 at f = 0.02, 0.05, 0.15 and random clumps of 64 at f = 0.05, five materials, the magnets alone, the sound alone, both, and the stand-in; two sets; trimmed to the strengths 0.4 to 0.7, one read and one halving after a fuller run did not finish in 25 minutes).

*A fault in our own model, found before the results were taken.* In the first trial, with the sound alone and no pulse at all, 31 of 64 grains of an unwritten clump (Terfenol-D 0.03 T, f = 0.3) turned by themselves. A clump that only passes sound around cannot do that. Each grain heard the others' delayed sound but not its own, so the part of the delayed law that carries energy away was missing, and grains swinging against each other fed one another. Adding that part as −qW³s‴/(4π) was worse: 34 of 64 turned even for Terfenol-D 0.1 T, because a third rate of change taken 2.5 steps late feeds the fastest swings. Giving each grain the sound of a ball heard by itself (the delayed law averaged over pairs of points of a ball; weights p(d)/d summing to 6/(5b)) cured the weaker materials but not Terfenol-D 0.03 T at f = 0.3. The cause, found by arithmetic: the energy-carrying part must be the same for a grain's own sound and its neighbours', and with balls for one and points for the other it is not at kb ≈ 1, which here is the grains' own swing. Between balls the delayed law is a point's times F(kb)², F the ball's form factor; in time, each grain's s″ is smoothed by the spread of b(u − v) along a line before it is sent. With that the clump is a set of balls that sends sound away and never gains from it, and the check holds: in every no-pulse row with the sound alone (five materials, f = 0.02 to 0.3) no grain moves. The three trial outputs are kept in the raw record of the runs.

*Result:* the magnets alone (sets 166 and 7, dt = 0.05; the check, sets 11 and 12, dt = 0.025 and 1000 time units of waiting, where scanned):

| | cube of 8 | cube of 27 | cube of 64 | random 64 |
|---|---|---|---|---|
| unwritten clump, no pulse: largest D with no grain turned | 0.2 | 0.1 | 0.07; check 0.05 | 0.05; check 0.05 |
| first turned by themselves at the next point of the scan (grains) | D = 0.4: 6, 6 | 0.15: 9, 10 | 0.1: 14, 8; check 12, 4 | 0.07: 3, 2; check at 0.1: 11, 10 |
| where it breaks, from the independent check (the energy's curvature at rest, and 500 time units of following) | 0.21 to 0.25 | 0.11 to 0.125 | 0.065 to 0.10 | |
| written clump, no pulse: first turned back | 0.4: 2, 4 | 0.4: 12, 12 | 0.2: 14, 18; check 12, 18 | 0.15: 6, 6; check at 0.2: 20, 12 |
| full write turns every grain up to D | 0.05 | 0.03 | 0.02 (0.03: 62, 64; check 63, 61 of 64) | 0.01 (0.02: 63, 64, 64, 64; 0.03: 60, 64, 62, 64) |
| full write at D = 0.05: turned | 8, 8 | 24, 20 of 27 | 50, 54; check 48, 52 of 64 | 54, 55; check 55, 57 |
| strength at which all grains turn, D = 0; D = 0.02 | 0.55; 0.55 | 0.55 to 0.60; 0.60 | 0.55 to 0.60; 0.60 to 0.70 | 0.60 to 0.70; 0.70 |
| ... from D = 0.03 on | 0.55 to 0.70 to D = 0.05; from 0.07 none up to 0.9 but one set at D = 0.1 (0.45) | none at D ≥ 0.05 | none, but in one check set at 0.70 | none, but in one check set at 0.70 |

From the check's counts at every strength: with the magnets on, the strongest writes turn fewer grains than the middle ones (at D = 0.03: 62, 54, 61, 57 of 64 turned at 0.9 against 64, 62, 63, 64 at 0.7; at D = 0 every write from 0.7 up turns all 64 in all four). The grains left standing after the full write are outer grains: at D = 0.05 in the cubes, 7 + 8 and 5 + 6 in the top or bottom layer and on the other faces, and 1 inside in each. With the strong coupling of D ≥ 0.4 the cubes end with opposite neighbours side by side (0.50 to 1.00 of those pairs) and none end to end (0.00); random clumps 0.44 to 0.69 and 0.12 to 0.30.

From the independent check (its own code, not this test's). (a) The break thresholds above sit between this test's scan points. They are 0.21 to 0.25 for the cube of 8, 0.11 to 0.125 for 27 and 0.065 to 0.10 for 64, by two methods that agree. Its full-write counts agree with this test's (64: 64, 64 at D = 0.02; 62, 61 at 0.03; 52, 51 at 0.05). (b) The cube of 8 feels no field along z when all its grains stand alike (`cube_of_eight_feels_nothing`), but it does feel one sideways: 0.53 + 0.19 = 0.72·D per axis, from the face and body diagonals, pointing toward or away from the centre. It adds to the 45° field's sideways part on one side of the cube and takes from it on the other. That is the likely reason the cube of 8 breaks at all, breaks by halves in x, and treats the "half at x < 0" start differently. My prediction (2) for it looked only at z. (c) Friction, which this test held at 0.1. The break with no pulse barely moves between 0.05 and 0.3. The write limit does move. For 64 grains it is D ≈ 0.02 at friction 0.1 and at 0.3. At 0.05 it halves: 64, 64 at D = 0.01, 61, 58 at 0.015, 55, 53 at 0.02. At 0.02 even independent grains are not written (2 and 4 of 64 at D = 0). So the limit D ≈ 0.02, and the share f ≈ 0.025 that follows, holds for friction 0.1 to 0.3 and halves at 0.05. From memory, not looked up: Galfenol's friction is reported as a few hundredths. (d) A 3° spread of the easy axes and other draws of the holds move nothing by more than one scan step.

The answer to a read of 0.2 (the dip of mean m_z², up / down) and the grains changed by reads of 0.2 / 0.3 (both clumps together, 128 grains):

| D | cube of 64, set 166 | random 64, set 166 | cube of 64, check set 11 | random 64, check set 11 |
|---|---|---|---|---|
| 0 | 0.0748 / 0.0129; 0 / 1 | 0.0725 / 0.0127; 0 / 0 | 0.0729 / 0.0128; 0 / 0 | 0.0646 / 0.0121; 0 / 0 |
| 0.02 | 0.0776 / 0.0131; 0 / 1 | 0.0832 / 0.0130; 0 / 3 | 0.0764 / 0.0130; 0 / 2 | 0.0693 / 0.0126; 0 / 0 |
| 0.03 | 0.0814 / 0.0133; 1 / 3 | 0.0964 / 0.0134; 1 / 6 | 0.0805 / 0.0132; 0 / 4 | 0.0741 / 0.0132; 0 / 3 |
| 0.05 | 0.0960 / 0.0141; 1 / 7 | 0.1337 / 0.0149; 6 / 21 | 0.0971 / 0.0140; 2 / 10 | 0.0943 / 0.0147; 2 / 7 |
| 0.2 | 0.0467 / 0.0151; 1 / 3 | 0.0572 / 0.0610; 3 / 5 | 0.0714 / 0.0173; 4 / 4 | 0.0866 / 0.0719; 7 / 14 |

A half-turned clump left alone (grains changed, of 64; the cube of 64 and random 64, four sets):

| D | random half | lower half in z down | half at x < 0 down |
|---|---|---|---|
| ≤ 0.02 | 0 in all 8 | 0 in all 8 | 0 in all 8 |
| 0.03 | 0 in all 8 | 1, 0, 1, 0; 0, 0, 0, 1 | 0 in all 8 |
| 0.05 | 1, 0, 3, 2; 2, 1, 1, 0 | 10, 10, 9, 11; 2, 3, 5, 1 | 0 in the cubes; 1, 0, 1, 0 |
| 0.1 | 12, 8, 8, 8; 7, 4, 9, 7 | 25, 23, 25, 22; 21, 16, 16, 19 | 0 in the cubes; 4, 3, 4, 1 |
| 0.2 | 22, 14, 16, 18; 18, 15, 22, 19 | 32, 29, 26, 29; 32, 29, 32, 31 | 0 in the cubes; 14, 12, 7, 7 |

The five materials, clumps of 64 grains (sets 166 and 7). Each cell gives the grains of an unwritten clump turned by themselves with no pulse, then the grains turned by the full write (64 is all). D is the dipole number, q = κ·f·0.83³ the whole clump's number for its sound (H157):

| material | cube, f = 0.02 | cube, f = 0.05 | cube, f = 0.15 | random, f = 0.05 (closest pair 0.48, 0.46 a) |
|---|---|---|---|---|
| Terfenol-D 0.1 T: magnets | D 0.016: 0, 0; 64, 64 | D 0.040: 0, 0; 55, 61 | D 0.12: 19, 23; 41, 34 | D 0.040: 12, 11; 44, 49 |
| ... magnets and sound | 0, 0; 64, 64 | 0, 0; 56, 61 | 18, 18; 42, 39 | 12, 11; 44, 49 |
| Terfenol-D 0.03 T: magnets | D 0.053: 0, 0; 48, 49 | D 0.13: 20, 23; 37, 39 | D 0.40: 28, 32; 28, 32 | 27, 19; 38, 35 |
| ... magnets and sound | 0, 0; 50, 53 | 20, 23; 40, 38 | 32, 32; 32, 32 | 23, 24; 35, 31 |
| Terfenol-D 0.01 T: magnets | D 0.16: 24, 21; 36, 31 | D 0.40: 32, 32; 32, 32 | D 1.2: 36, 32; 32, 36 | 32, 27; 37, 29 |
| Galfenol 0.1 T: magnets | D 0.027: 0, 0; 64, 63 | D 0.068: 0, 0; 51, 50 | D 0.20: 24, 23; 39, 36 | 19, 14; 37, 41 |
| ... magnets and sound | 0, 0; 64, 63 | 0, 0; 51, 50 | 24, 23; 29, 36 | 19, 14; 37, 41 |
| Galfenol 0.01 T: magnets | D 0.27: 30, 24; 32, 24 | D 0.68: 32, 32; 32, 32 | D 2.0: 32, 32; 32, 32 | 31, 24; 32, 24 |
| the sound alone, every material | 0, 0; 64, 64 | 0, 0; 64, 64 | 0, 0; 64, 64 (q up to 1.45) | 0, 0; 64, 64 |

With the sound alone no grain turned by itself in any of the 40 cases, no grain of a half-turned clump moved, and the full write turned all 64 in every one. What the sound does is hold the write back a little: grains turned at the strengths 0.4, 0.5, 0.6, with independent grains in brackets, are 6, 28, 58 (15, 45, 63) and 6, 35, 61 (14, 53, 64) for Terfenol-D 0.01 T at f = 0.15; 7, 41, 62 (15, 45, 63) and 10, 47, 64 (14, 53, 64) for 0.03 T; 15, 44, 63 (15, 45, 63) for Galfenol 0.1 T. So the strength at which all turn moves by at most one step (0.6 to 0.7). The stand-in for the lasting strain (Terfenol-D 0.1 T, either sign) changes the counts at each strength by at most 1 grain at f = 0.02. At f = 0.05 the full write turns 56 and 60 (+), 56 and 61 (−) against 55 and 61 with the magnets alone; at f = 0.15, 41 and 30 (+), 40 and 35 (−) against 41 and 34.

Seen after the run, not foretold: (a) in a random clump what counts is the closest pair, not f. At f = 0.05 the packing leaves pairs nearly touching (0.46 to 0.48 a, the grains' diameter), and these turn 11 and 12 grains of an unwritten Terfenol-D clump of 0.1 T by themselves, where the cube at the same f (D = 0.040) and the random clumps of the scan (closest pair 0.83 a, D up to 0.05) turn none. Two touching grains feel (M_s/B_k)/24 side by side and twice that end to end, whatever f is (`touching_grains`): 0.42 and 0.83 for Terfenol-D of 0.1 T, more than the grain's own hold can take against the field. (b) Where the magnets have already broken the clump, its end state hangs on small things: Galfenol's sound (q = 0.011) changes the full write from 39 to 29 grains in one set at f = 0.15, and the stand-in moves the count at one strength by up to 8. (c) The strongest writes turn fewer grains than the middle ones once the magnets act (above).

**(1) holds** (arithmetic). **(2) holds for the cubes and is refuted for the random packing:** in the cubes and in the random clumps of the scan (closest pair 0.83 a) no grain turns by itself up to D = 0.05 in any set, but the dilute random clumps of the materials part (f = 0.05, near-touching pairs) lose 11 and 12 grains at D = 0.040; the cube of 64 first at 0.1 (true break 0.065 to 0.10). The cube of 8 stands at 0.2; the scan's next point is 0.4, and the independent check puts its break at 0.21 to 0.25, so "stands to D ≥ 0.2" held, but narrowly and for a reason I did not foresee (the sideways field). The written clump stands further in every case. The random packing breaks within one step of the scan of the cube (0.07 against 0.1, and both at 0.1 in the check), not 1.5 to 3 times sooner: **not borne out**. **(3) is refuted:** the full write no longer turns the clump as one from D = 0.02 to 0.03 for 64 grains (0.05 for 27, 0.07 for 8), and from D = 0.03 no strength up to 0.9 turns all grains but in one set of each kind of the check; the clump breaks under the write at less than half the D at which it breaks by itself. The strong-coupling part holds for the cubes (a quarter or more against the field; side pairs 0.50 to 1.00 opposite, end pairs 0.00) and not for the random clumps (end pairs 0.12 to 0.30 opposite). **(4) is refuted:** the unwritten clump answers louder as D grows, by 1 to 15 % at D = 0.02, 6 to 33 % at 0.03 and 22 to 84 % at 0.05 (eight cases each), and a read of 0.2 changes grains at D = 0.03 in 2 of 8 cases (1 each) and at 0.05 in 6 of 8 (1 to 6 of 128). At D = 0.2 the up-to-down ratio falls by over 20 % for 27 and 64 grains, as foretold, but in the cube of 8 the read turns grains and the ratio goes to 27 to 40. **(5) half holds:** every halving stays exactly up to D = 0.02 and the random half up to 0.03, but at 0.05 the random half loses 1 to 3 grains in 6 of 8 cases, so "exactly for D ≤ 0.05" is refuted. The halves on top of each other do relax first (from D = 0.03, 9 to 11 grains at 0.05 in the cubes), and the halves side by side never do in the cubes up to D = 0.2: **holds**.
**(6) is refuted in both halves.** Where the magnets leave the clump whole (cubes at f = 0.02 for Terfenol-D and Galfenol of 0.1 T), adding the sound changes nothing (the same counts at every strength). Where the magnets have broken it, any small change moves the end state, even Galfenol's weak sound (39 to 29 grains). And the sound alone, even for Terfenol-D of 0.01 T at f = 0.15 (q = 1.45, past H157's 1.33 for a neighbour two widths away), turns no grain by itself and leaves none standing in the full write in any of 40 cases; it holds the turning back by 0.05 in strength at most. **(7) holds** at f = 0.02, where the clump is written as one (counts within 1 grain); at higher f the magnets have already broken the clump, so there is no threshold to move (f = 0.3 was in the run that did not finish). **(8) is refuted on the strict side:** a clump of 64 Terfenol-D grains of 0.1 T is written as one only up to D = 0.02, f ≈ 0.025 (`share_written_as_one`; f = 0.05 already leaves 3 to 9 of 64 standing), not 0.05 to 0.1. That holds at friction 0.1 (and 0.3); at 0.05 it halves. The softest grains (0.01 T) need f under 0.0025, not 0.01; Galfenol of 0.1 T 0.015 and of 0.01 T 0.0015. That is for cubes. In random clumps no f is safe, because some pairs touch.

**What the clump does.** Weak magnets (D ≤ 0.02 for 64 grains, about 0.05 for 8) leave the grains as good as independent: written as one, read as before (within 15 %), halves kept. Between D ≈ 0.03 and the point where the clump breaks by itself (0.065 to 0.10 for 64 grains, 0.21 to 0.25 for 8), the clump still stands when left alone, whole or half turned side by side, but a write leaves outer grains standing (in the top and bottom layers and on the side faces about equally, almost never inside), stronger writes leave more, and reads begin to turn grains. Past that point the clump breaks into opposite neighbours side by side, about half up and half down, whatever is written. A clump left half turned with its halves side by side stays (none of 64 moved in the cubes up to D = 0.2); halves on top of each other relax by themselves from D ≈ 0.03 to 0.05. The sound between the grains, once our model of it takes energy away as it must, does almost nothing within the clump: it slows the turning a little and never decides a grain on its own. The magnets bind: at friction 0.1 the dipole number (M_s/B_k)·f/(4π) must stay under about 0.02 for a clump of 64. That is a clump at most a fortieth grain for Terfenol-D of 0.1 T, with no two grains touching. How the limit goes with N beyond 64 is not known and not extrapolated here; the D at which the write fails fell from 0.07 to 0.05 to 0.03 for 8, 27 and 64 grains.

**What this does to the clump that H157, H161 and H168 need.** A clump's number for its sound is q = κ·f·V (V in widths³). At the largest f the magnets allow, f_max = 0.02·4π·B_k/M_s, its strength per unit of its own volume is at most

  κ·f_max = 0.16π·μ0·(1.5λ)²·ρc²/M_s²,

and B_k drops out (`ceiling_free_of_the_hold`). That is 0.0426 per width³ for Terfenol-D at every B_k (0.067 if M_s = 0.8 T) and 0.0019 for Galfenol. A harder grain allows more grain (f_max grows as B_k), but each grain couples less (κ falls as 1/B_k). Only a larger λ²ρc²/M_s² helps. So:
- H157's and H161's clump, 0.83 widths across, has q = 1.695·0.025·0.83³ = 0.024 at f ≈ 0.025 (Terfenol-D 0.1 T). That is 43 times under H161's 1.04 and 62 times under H168's 1.51 (`clump_too_faint`).
- A solid clump (f = 1), which H161 and H168 assumed, has D = (M_s/B_k)/(4π) = 0.80 (Terfenol-D 0.1 T) to 8 (0.01 T). That is 8 to 120 times past where a clump of 64 breaks by itself (0.065 to 0.10). In this model it is not a two-state element at all; it splits, as a µm-sized magnet splits into domains. Its answer would be that of moving domain walls, which no section models. H161's "a clump of solid grain 0.85 widths across" and H168's "solid ball of radius 0.60" are ruled out by H166 until a model with exchange or domains says otherwise.
- The radius a cell of separate grains then needs for q = 1.04 (H161) is a = (3q/(4π·κf_max))^(1/3). By the point law that is 1.80 widths for Terfenol-D 0.1 T, 1.47 for 0.03 T and 1.23 for 0.01 T, and 2.43 and 1.66 for Galfenol 0.1 and 0.01 T. With H168's q at its own size (1.51, 0.65, 0.35; 0.18, 0.038) it is 2.04, 1.54, 1.25; 2.84, 1.69. With H168's finding that a clump's answer shrinks with its size (0.69 kept at a radius of 0.60, 0.47 at 1, 0.37 at 1.25, 0.29 at 1.5; carried beyond 1.5 as a^(−1.2), so an estimate), the radius is about 4.0, 2.9, 2.15; 6.6, 3.5. In all, 1.2 to 2.4 widths by the point law and about 2 to 7 widths with the shrinking answer.
- Against that: cells lie 2 to 4 widths apart (H156). Cells 2 to 3 apart cannot hold clumps of radius 1.2 or more. Cells 4 apart allow a radius up to about 1.25 (the next clump's near edge then lies 2.75 widths from the target). And the focused write turns every grain only up to a radius of 1 (H168 (C): 2199 of 2208 at 1.25, 1435 of 2208 at 1.5). The largest clump that can be written, a = 1.25 at f_max, has q = 0.35 for Terfenol-D. Its answer keeps 0.366 of its size, so it acts as q = 0.128 (any B_k), or 0.0057 for Galfenol. That is 8.1, 4.5 and 2.6 times short of H161's q for Terfenol-D 0.1, 0.03, 0.01 T, and 20 and 6.3 times for Galfenol.
- So with 98 listeners and one read, no cell of separate grains in this model is both written as one and heard above the heat, for any of the five materials.

**The known ways out, as arithmetic from other sections (not a result of this test).** Each way divides the q needed by a factor; the needed radius goes as its cube root, with the shrinking answer on top.
- The best linear listener of H162's check (noise-weighted least squares) needs 1.49 times less q at the strength 0.2 than H160's fit, for which H161's 1.04 was found.
- More listeners: H163 found q ∝ 1/√N, 2402 listeners against 98 giving 4.95 times less. But that √N is an identity of a model whose heat is independent from listener to listener, which is itself untested.
- A colder block: q ∝ √T (H161, H164), 77 K giving 1.97 times less. This assumes the material's λ and the grains hold at 77 K as at 300 K; from memory, Terfenol-D's magnetostriction changes with temperature.

The factors and the radius they leave (estimates):

| ways taken | factor on q | Terfenol-D 0.1 T | 0.03 T | 0.01 T | Galfenol 0.1 T | 0.01 T |
|---|---|---|---|---|---|---|
| none | 1 | about 4 | about 2.9 | about 2.15 | about 6.6 | about 3.5 |
| best listener | 0.67 | about 3.2 | about 2.35 | about 1.7 | about 5.2 | about 2.75 |
| 2402 listeners | 0.20 | about 1.65 | about 1.2 | about 0.9 | about 2.75 | about 1.4 |
| best listener and 2402 listeners | 0.135 | about 1.3 | about 0.97 | about 0.75 | about 2.2 | about 1.15 |
| all three (77 K too) | 0.069 | about 0.9 | about 0.7 | about 0.55 | about 1.5 | about 0.8 |

(The kept share of the answer used: 0.69 at a radius of 0.60, 0.47 at 1, 0.37 at 1.25, 0.29 at 1.5, straight lines between, a^(−1.2) beyond, and an assumed 0.75 at 0.5; so the radii are estimates to about 10 %.)

Shortfall at the largest writable clump (a = 1.25), with all three ways: 0.56, 0.31 and 0.18 for Terfenol-D 0.1, 0.03, 0.01 T, so they would fit. Galfenol 0.1 T would still be 1.4 times short. A radius under about 1 width for Terfenol-D 0.1 T needs all three ways. For 0.03 T it needs the best listener and 2402 listeners. For 0.01 T, 2402 listeners would do alone, if their heat were independent. Galfenol 0.1 T stays over 1 width with all three. Every one of these rests on an untested √N, on material values at 77 K, or both, and on the D limit holding for clumps of hundreds to thousands of grains, which is not shown.

The near miss the check names, with no untested way: Terfenol-D 0.01 T, cells 4 widths apart, a clump of radius 1.25 at f_max. It is short by 2.6 in q, so it needs about 7 times more listening (98 → about 670 listeners, or 7 reads, if q goes as one over the square root). It rests on three things not shown. (i) The D limit holding for some 19 000 grains (a radius of 12.8 µm at widths of 10.2 µm, f = 0.0025, grains of 129 nm). H166's own limit fell from 0.05 to 0.03 to 0.02 for 8, 27 and 64 grains, so it is probably lower for more. (ii) Friction of at least 0.1. (iii) No two grains close: a random dispersion has close pairs at any f, so the grains must be coated or ordered (for Terfenol-D 0.1 T a centre spacing of at least 1.6 grain diameters keeps a lone side-by-side pair under 0.1).

What could change this, not tested: clumps drawn out along z (end-to-end neighbours favour standing alike); materials with a larger λ²ρc²/M_s²; grains with a nonmagnetic shell; domain walls instead of grains.

Not in this test, and so not claimed: clumps of more than 64 grains (a clump 0.85 µm across at f = 0.025 holds about 70 cubes or 136 balls of 60 nm, and some 1000 cubes of 25 nm); friction other than 0.1 (the check: the write limit halves at 0.05); easy axes that differ from grain to grain (all lay along z here); heat (H125) acting on grains whose hold the neighbours lower; writes in a stream (only one write on a quiet block); the lasting part of the strain in a real solid, tried only as a stand-in of assumed form; directions in the sound (scalar wave); grains of other shapes than balls in the sound and points in the magnets. The Terfenol-D magnetisation 1.0 T is from memory (at least 0.77 T from the maker's curve), and the D limits carry over to other values by D = (M_s/B_k)·f/(4π). The reads were scored by the dip of mean m_z² only, not by a listener on the block. The materials part was trimmed after a fuller run did not finish (fewer strengths, one read, one halving, one random f).

*Later, from H172 and H173:* the ways out tried. With 2402 listeners, the best listener and records as long as H159's window, Terfenol-D at 0.1 T needs q of about 0.133 to 0.136 (radius 1.27 to 1.29 widths with H168's shrinking answer, just over the 1.25 that cells 4 widths apart hold) and at 0.01 T 0.042 to 0.043, which fits. A cold block is no way out for Terfenol-D as made for room temperature (its magnetostriction falls below 200 ppm at 77 K); Galfenol at 77 K gains a little more than √T (radius 0.75 to 0.77 of 300 K), but with all three ways at 0.1 T still needs about 1.4 widths; a Tb-richer alloy made for 77 K might do better, not shown.

## H167. Writing and reading in the same stream

*Statement:* H127 wrote, read, erased and read again, but one step after the other; H158 to H160 read in streams with nothing written. Here writes and reads take turns in one stream on the same block. Cells on a 5 × 5 × 5 lattice (H158) 3 and 4 pulse widths apart (H156's spacings for a stream) and 8 apart (far), 98 senders, one grain to a cell, random bits, the steady field 0.3 on all the time. The stream is a row of slots; a slot is a write (full sum 0.667, H121) to an empty cell or a read at the strength 0.2 (H123). Three streams: slots one pulse length apart with every third a write (a write every 3 pulse lengths, 20 writes and 40 reads), slots one apart with every sixth a write (10 and 50), and slots 3 apart with every other a write (a write every 6, a read 3 after each; 25 and 25). Every other write is followed, in the next read slot, by a read of the cell just written (1 pulse length after it in the first two streams, 3 in the third); the other reads go to cells not written in the stream, each once. The control is the same reads with the write slots left empty. A turning grain sends a burst (H157); the bursts of the written cells are laid onto every other grain for a clump of q = 1 (the clump H161 needs to be heard through heat) and not at all (q = 0). Listeners, each with the sound as it comes and summed twice (H158): the plain one (H123); the plain one with the sound of the cells it wrote taken away; the one who knows what was sent, cell alone (H132); the same with the written cells' sound taken away; the same with the other cells counted in at one half and then twice as read (cells not read in the stream stay at one half); and one told all the other cells. A cell written before its read is read against two models: as written, and as a grain at the same place that its own write did not reach. Predictions, written before the run: (a1) the listener who knows, cell alone, as it comes, with a write every 3 pulse lengths misreads at least 5 % of the reads at 3 and at 4 widths where the control misreads at most 1 %; at 8 widths under half as many as at 3; summed twice it is spoiled more; (a2) with the written cells' sound taken away that listener is within one misread of its control in every stream, and with the others counted in and two rounds every read is right, at every spacing; (a3) the plain listener as it comes loses at least 5 points of a hundred at 3 widths with a write every 3, and with the written cells' sound taken away comes back to within 3 points of its control; (b1) with q = 0 the writes alone turn at most 2 unwritten cells a stream at 3 widths and none at 4 and 8; the reads add none at 4 and 8 and at most 1 a stream at 3; the largest lowering of a hold at a cell not written, writes alone, is 0.30 to 0.42 at 3 widths with a write every 3, and the reads raise it by 0.02 to 0.10; reads alone stay under 0.35; (b2) with q = 1 the bursts turn no cell at 4 and 8 widths and at most one a stream at 3, and turn no written cell back; (c) every write turns its cell; the listener who knows reads every cell read just after its own write as written, both ways; the plain listener as it comes reads at least 3 in 4 of those 1 pulse length after as written, and all of those 3 after.
*Test:* `python3 analyzer/hypotheses.py writing_and_reading_together` (two sets; on Modal, 12 to 13 minutes a spacing), then the same at 3 widths with the time step halved and with the listening sampled twice as close (first stream), and `writing_and_reading_together coupled kind=0 3 8 / 1 0.3 0.1 0.03` (every grain a sender; found to be a faulty model, see below).
*Result:* reads right, the two sets together, q = 0, the sound as it comes; reads alone → with the writes (the plain listener and the one who knows, cell alone), then with the writes for the listener who knows: written cells' sound taken away; two rounds; told the others:

| stream | spacing | reads | plain | with the writes' sound away | knows, cell alone | writes away | two rounds | told the others |
|---|---|---|---|---|---|---|---|---|
| a write every 3, reads 1 apart | 3 widths | 80 | 77 → 37 | 41 | 80 → 63 | 75 | 79 | 80 |
| | 4 | 80 | 74 → 37 | 51 | 80 → 62 | 75 | 80 | 80 |
| | 8 | 80 | 75 → 39 | 47 | 80 → 59 | 80 | 80 | 80 |
| a write every 6, reads 1 apart | 3 | 100 | 91 → 57 | 71 | 100 → 73 | 95 | 99 | 100 |
| | 4 | 100 | 91 → 48 | 63 | 98 → 77 | 95 | 100 | 100 |
| | 8 | 100 | 91 → 59 | 71 | 100 → 70 | 96 | 100 | 100 |
| a write every 6, slots 3 apart | 3 | 50 | 50 → 28 | 37 | 50 → 40 | 50 | 50 | 50 |
| | 4 | 50 | 50 → 35 | 40 | 50 → 42 | 50 | 50 | 50 |
| | 8 | 50 | 50 → 29 | 41 | 50 → 44 | 49 | 50 | 50 |

Summed twice the listener who knows, cell alone, goes from 51, 74, 33 to 54, 74, 40 at 3 widths (the three streams; reads alone are already poor there, H158), from 61, 85, 44 to 55, 73, 42 at 4, and from 78, 97, 50 to 64, 76, 50 at 8; with the written cells' sound taken away 61, 78, 45; 66, 88, 46; 76, 93, 49; after two rounds 80, 99, 50; 78, 99, 50; 80, 100, 50. The two misreads left after two rounds as it comes (3 widths) go when the cells not read in the stream are told (80 and 100).

Reads just after the write of the same cell (q = 0; 30 reads a spacing 1 pulse length after the write, 24 three after):

| | 1 pulse length after: read as written | 3 after |
|---|---|---|
| knows (cell alone or writes away), both ways, every spacing | 30 of 30 | 24 of 24 |
| plain, as it comes (3, 4, 8 widths) | 1, 1, 1 of 30 | 12, 17, 10 of 24 |
| plain, summed twice | 0, 0, 0 of 30 | 24, 24, 24 of 24 |

Every write turned its cell in all 18 streams (with q = 0 and q = 1), and no written cell was turned back with q = 0. The grains, q = 0 (unwritten cells turned, of 125 less the written; largest lowering of a hold at a cell not written in the stream, the two sets):

| stream, spacing | reads alone | writes alone | writes and reads |
|---|---|---|---|
| a write every 3, 3 widths | 0, 0; 0.273, 0.265 | 0, 0; 0.375, 0.340 | 1, 1; 0.473, 0.445 |
| a write every 6, reads 1 apart, 3 widths | 0, 0; 0.306, 0.304 | 0, 0; 0.305, 0.307 | 2, 0; 0.542, 0.405 |
| a write every 6, slots 3 apart, 3 widths | 0, 0; 0.225, 0.212 | 0, 0; 0.314, 0.322 | 0, 0; 0.310, 0.355 |
| a write every 3, 4 widths | 0, 0; 0.277, 0.255 | 0, 0; 0.370, 0.371 | 1, 1; 0.421, 0.427 |
| a write every 6, reads 1 apart, 4 widths | 0, 0; 0.292, 0.283 | 0, 0; 0.248, 0.261 | 0, 0; 0.371, 0.378 |
| a write every 6, slots 3 apart, 4 widths | 0, 0; 0.215, 0.216 | 0, 0; 0.264, 0.300 | 0, 0; 0.388, 0.296 |
| 8 widths, the three streams | 0; 0.226 to 0.275 | 0; 0.203 to 0.303 | 0; 0.251 to 0.401 |

With q = 1 and only the written cells sending bursts, the bursts and the targets' turning were to be made to agree in four rounds. At 8 widths they settled (the targets' sound changed by 0.002 to 0.05 in the last round), no unwritten cell turned, and the largest lowering was 0.33 to 0.48. At 3 and 4 widths they did not settle (changes of 0.1 to 0.99 in the last round). Those runs are left out of the results: what grows there is the same feedback among senders as in the coupled runs below, not cells turned by bursts (the 2 to 28 cells such a run turned at 3 widths are not counted as a result). H157 holds inside the lattice. An independent check, with only the written cell sending at q = 1, turned no neighbour at 2, 3 or 4 widths (0 of 72); the largest lowerings were 0.57, 0.37 and 0.27. We then ran every grain as a sender of bursts, stepped in time (H157's law between point grains, each hearing the others' s″/r and not its own; `coupled`). At the step 0.05 it ran away at q = 1 (3 and 8 widths) and q = 0.3 (3 widths), and stood at 0.1 and 0.03. **That is a fault of the model, not a threshold.** The check found four things. A quiet lattice with nothing written and every grain a sender also runs away; the growth of the bursts' envelope is there at every q tried, down to 0.1. The growth rate about doubles each time the step is halved. In our own code, q = 0.1 at the step 0.025 turns 53 and 46 unwritten cells, where at 0.05 it turned 1. A grain's m_z² answers a change of hold at once through the friction term, so point senders pass high frequencies with no cut-off. And each sender's loss of energy to the sound it sends (its radiation damping, the finite part of the same law at r → 0) is missing: at 3 widths it is some 22 times one neighbour's term. With that term the check's frequency analysis finds no growth below q ≈ 170. A finite clump of radius 0.52 at q = 1 stands at 3 and 8 widths, at either step. By hand, a chain of turnings needs q ≈ 1.8: one turning burst gives a neighbour 3 widths away 0.363 q, and it needs about 0.65 (H157).

So the coupled runs say something only about the model: with every grain a point sender and no radiation damping it is unstable, and the q at which that shows depends on the time step. It is not a physical cascade, and nothing about H157 or H161 follows from it (raw counts in the record of the runs).

**(a1) holds at 3 and 4 widths and is refuted far apart and for the way of listening.** With a write every 3 pulse lengths the listener who knows, cell alone, misreads 21 % and 23 % of the reads at 3 and 4 widths (none in the control), and as many at 8 widths, 26 %. These misreads are the writes' own sound, which this listener does not take away: with it taken away the same reads are 80 of 80 at 8 widths. A write's turning is a dip some 50 times a read's answer. Listening aimed at another cell weakens it by roughly a fixed share once its spread of arrival times passes the dip's few time units, and that already holds at 3 widths (the check's rough estimate: the share shift falls by about a third from 3 to 8 widths, not as the distance). Summed twice the cell-alone listener loses fewer reads (at 8 widths 14 against 21 as it comes), not more. **(a2) is refuted in its first part and narrowly in its second.** Taking the written cells' sound away cures the streams with slots 3 apart (149 of 150) and the densest stream at 8 widths (80 of 80). It does not cure the densest stream at 3 and 4 widths (75 of 80), nor the stream with a write every 6 and reads one pulse length apart (95, 95, 96 of 100 at 3, 4, 8 widths). What is left is the unwritten cells: each write's pulses pass them three times as strong as a read's, an empty grain leans much more than a written one, and the cell alone does not know which they are. Counted in, two rounds read 79 of 80 and 99 of 100 at 3 widths and every read at 4 and 8 widths as it comes (688 of 690; summed twice 686 of 690, the misses at 3 and 4 widths); the two left as it comes go when the cells not read in the stream are told. **(a3) holds in its first part and is refuted in its second:** the plain listener as it comes falls from 77 to 37 of 80 at 3 widths, and taking the written cells' sound away gives back only 4 (and 4 to 14 elsewhere). Its own answer alone (the others' sound left out) reads 46 of 80 and the others' sound with its own answer made quiet reads 49 (in the control 75 and 80): both halves spoil it, the cell's own grain shaken by the write pulses passing it and the unwritten cells' leaning. A listener who does not know what was sent cannot read while writes pass.

**(b1) holds for the writes alone and is refuted for the reads at 4 widths.** The writes alone turned no unwritten cell in any of the 18 streams; with the reads added one cell was turned in each set of the densest stream at 3 and at 4 widths and two in one set of the second stream at 3 (none was predicted at 4); the largest lowering at 3 widths with a write every 3 rose from 0.375 and 0.340 (writes alone, foretold 0.30 to 0.42) to 0.473 and 0.445, by 0.098 and 0.105 (foretold 0.02 to 0.10), and to 0.54 in the second stream. Reads alone stayed at 0.31 and under. So reads among writes can move a cell, about one a stream of 20 writes at 3 or 4 widths with a read every pulse length; none with the reads 3 pulse lengths from the writes, none at 8 widths. **(b2) is not decided.** With only the written cells sending, the bursts turned no cell at 8 widths, where the rounds settled. At 3 and 4 widths the rounds did not settle, and that run measures the senders' feedback, not the bursts (above). With every grain a sender the model itself is unstable, so it decides nothing. H157's single burst, checked inside the lattice, turns no neighbour at 2 to 4 widths. **(c) holds for the writes and for the listener who knows, and is refuted for the plain listener:** every write turned its cell; the listener who knows read all 162 such reads as written, both ways. The plain listener as it comes read 3 of 90 as written 1 pulse length after the write and 39 of 72 three after; summed twice 0 of 90 and 72 of 72. Not traced: a likely cause is that the cell's own turning, a dip of m_z² ten times a read's, lies inside the listening window (which starts 3 pulse lengths before the read) and looks to the plain fit like a loud empty cell; 3 pulse lengths after, it is at the window's edge, which fits the summed twice count but was not checked.

So writing and reading can share a stream, but only for a listener who knows what it sent and models the whole block (the written cells, the unwritten cells shaken by the writes, two rounds): then 688 of 690 reads are right as it comes (686 summed twice) over the three spacings, and a read just after a write sees it. The price on the grains is small but not nothing: with reads one pulse length from the writes, about one unwritten cell a stream is turned at 3 and 4 widths. Whether the bursts of many clumps together disturb a dense stream is not decided here. Our coupled model of point senders without radiation damping is unstable for a reason in the model (above), so it cannot answer. A burst reaches far (2.65 times the sender's s″ at 3 widths for q = 1, `burst_reach_at_three_widths`). But a chain of turnings needs q ≈ 1.8, and the check's finite clump with q = 1 stands. H161's figures are untouched.

Checks. The time step halved (0.025) gives the same counts at 3 widths in the densest stream, the same cell turned by the reads, and the lowerings within 0.004; the listening sampled twice as close (281 points, a sample every quarter time unit) changes no count by more than one. What is not tried: noise (H160); a clump as many grains with a spread of holds (H126); the bursts of all the clumps together with each clump's radiation damping and its finite size (not run in our code; the check's finite clump without full radiation damping stood at q = 1), and so the question (b2) for a dense stream; the senders' own outgoing pulses in the record (taken as known and left out, as in H118 to H160); writes to cells already written (all writes here go to empty cells, as a store that keeps a list of free cells would do). The coupled point-sender model is unstable at every q tried, with or without writes, and its growth doubles as the step is halved (the check). It is noted here as a fault of that model, not as physics.

## H168. A clump that is not small against the wavelength

*Statement:* H157's law for the burst of a turning cell, e = q·W²·s″(τ − ρW)/(4πρ), is for a source small against the wavelength, and H161 then needed clumps 0.27 to 0.96 pulse widths across, which are not (flagged there). Here the clump is many point sources, each with its share of q: a ball of radius a (in pulse widths) and a cube of the same volume, filled by points on a lattice of spacing a/n (n = 3, 5, 8, and finer, for convergence), a from 0.1 to 1.5, pulses 10 and 30 time units wide. Three ways the points turn: (A) all together, each with the s(t) of the grain at the centre; (B) the same s delayed as by a pulse sweeping across the clump at the speed of sound (along +x; a neighbour "ahead", "behind" or "across"); (C) every point a grain of its own, followed in the write (or read) field at its own place as the 98 senders give it there (H156's spot). Then (i) a grain 2, 3, 4 widths from the clump's centre (six directions, four targets in two sets), and the nearest grain of a neighbouring clump of the same size (its near edge, at ρ − a), each getting what the write leaves there and the burst when it arrives, the q scanned in H157's steps of 1.33; and (ii) the read's answer (strength 0.2, H159 to H161) at the 98 listeners aimed at the clump's centre, its top and its size (root of the sum of squares) as it comes, summed once and summed twice, as a share of a point grain's; and at one far listener against the form factor 3(sin x − x cos x)/x³, x = ωWa (sin x/x along a cube's axis). Then H161's q for 1 % misread redone with the answer so reduced, the solid ball's size following from q, and set against the q at which its burst first turns a neighbour. A remark made before the run, by hand: for a ball the delays to a point outside it, each weighted by one over its distance, fill the same parabola as the delays to a far listener (Newton's shell theorem for the retarded sum, `shell_parabola_mass`), so in (A) the burst at a neighbour is the point burst times the same form factor, for any ρ > a. Predictions, written before the run, from estimates by hand (the up grain's answer rings near its own frequency 0.73, the burst's top lasts 2.4 time units, k = ωW a width): (1) the numerical spectra of the ball (A) at a far listener and at a neighbour agree with the form factor within 2 % wherever it is over 0.1; the lattice of n = 5 gives the tops within 3 % of n = 8 for a ≥ 0.25; (2) the read's answer at the array, ball, (A), width 10, share of the point grain's top left (as it comes; summed once; summed twice): at a = 0.25: 0.5–0.8; 0.7–0.95; 0.85–1.0; at a = 0.5: 0.15–0.4; 0.35–0.7; 0.6–0.9; at a = 1: under 0.15; 0.1–0.35; 0.3–0.6; the cube within 15 % of the ball for a ≤ 0.5; (3) (C) against (A) for the read: within 5 % at a = 0.25, 0.6 to 1.0 times at a = 1; (4) the burst at a neighbour 2 widths away, (A): its top falls to half the point's at a between 0.1 and 0.2 for the width 10 and is under 0.15 of it at a = 0.5; for the width 30 already under half at a = 0.1; the first q that turns a neighbour 2 widths away at a = 0.5 is 5 to 20 for the width 10 (point 1.33), 0.5 to 3 for the width 30 (point 0.1); (5) the longer, lower burst turns a neighbour at a lower top: at a = 0.5, width 10, 0.35 to 0.6 (point 0.73); (6) (B), the neighbour ahead: the sweep keeps the clump in step toward it, at a = 0.5, ρ = 2 the top keeps over half the point's and the first q is within 2 times H157's; behind gets less than (A); (7) (C): for a ≤ 1 every grain of the clump turns, and the first q is within 1.5 times that of (A); at a = 1.5 a part of the ball does not turn; (8) self-consistently (width 10, (C), 1 % misread, 98 listeners, solid ball): Terfenol-D at 0.1 T needs q between 3 and 30, a ball of radius 0.8 to 1.5 widths; at 0.01 T within 1.5 times H161's 0.33, a radius of about 0.2; and in every case the q needed lies below the q that turns a neighbour 3 widths away.
*Test:* `python3 analyzer/hypotheses.py burst_from_a_clump`, its settings given as keyword arguments in analyzer/, e.g. `python3 -c "import hypotheses as h; h.burst_from_a_clump(widths=(10.0,))"` (`widths=(10.0,)`: 6 minutes; `widths=(30.0,)`: 14 minutes; then `per_radius=(5,), reading=False, star=True, window=(0.01, 5.0)`, 12 minutes, after the first two showed the burst's lattice sum not converged), and a probe `python3 analyzer/hypotheses.py clump_turning_times` (when each grain of a ball turns).
*Result:* the point source of H157 comes back (at 2 widths, width 10, no neighbour turned up to q = 1.0 and the first at 1.334, burst's top there 0.73; width 30: 0.075 and 0.100), and so does H160's quiet answer (top 0.00289, 0.00901, 0.0594 as it comes, summed once, summed twice, against 0.00282, 0.00884, 0.0587). No grain is turned by any read. Thresholds are given below as H157 gave its limits: the last q of the scan (steps of 1.334) that turns no neighbour, "safe up to"; the true threshold lies within one step above it. An independent check (h168_check: adaptive integration, the pulse in closed form, the ball summed exactly through the shell theorem and by 400 000 random points, q in steps of 1.04) puts the true thresholds at 1.039 for the point at 2 widths and 1.538 at 3 (width 10), 0.086 at 2 widths (width 30), 2.46 for the ball of a = 0.5 at 2 widths (width 10), 0.77 and 1.94 for a = 0.5 and 1 at 2 widths (width 30), each just above the safe step.

(ii) the read's answer at the 98 listeners, share of the point grain's left, ball, width 10 (mean of two targets, which differ by under 0.006; the cube of the same volume within 0.01 of the ball everywhere; the check's exact sums agree with (A) within 0.007):

| a (widths) | 0.1 | 0.25 | 0.5 | 0.75 | 1.0 | 1.25 | 1.5 |
|---|---|---|---|---|---|---|---|
| (A) top as it comes | 0.984 | 0.914 | 0.708 | 0.478 | 0.294 | 0.175 | 0.132 |
| (A) top summed once | 0.984 | 0.906 | 0.748 | 0.649 | 0.545 | 0.447 | 0.361 |
| (A) top summed twice | 0.995 | 0.970 | 0.890 | 0.783 | 0.675 | 0.584 | 0.507 |
| (C) top as it comes | 0.975 | 0.863 | 0.584 | 0.349 | 0.212 | 0.136 | 0.092 |
| (C) top summed once | 0.974 | 0.854 | 0.665 | 0.516 | 0.389 | 0.294 | 0.225 |
| (C) size summed once (what the heat's noise sees) | 0.985 | 0.914 | 0.750 | 0.595 | 0.468 | 0.366 | 0.288 |
| (C) size summed once, width 30 | 0.992 | 0.951 | 0.829 | 0.685 | 0.551 | 0.439 | 0.349 |

One far listener, (A): the lattice of n = 16 against the form factor applied to the point answer's whole record differs by at most 0.23 % of the top summed twice and 1.7 % as it comes (width 10; 3.0 % at width 30, a = 1), along an axis and a diagonal; the cube's two directions differ (as it comes 0.279 and 0.326 at a = 1, as sin x/x and its cube foretell). Lattices n = 3, 5, 8 give the read's answer within 3 % of each other.

(i) the burst at a neighbour, (A) on a lattice fine enough that a step is under half a time unit (n = 16 to 64; n/2 gives the same within 5 %; the check's exact shell-theorem sum within 0.004), share of the point's top at the same distance (the same at 2, 3 and 4 widths for the ball, as the shell theorem says), and the last safe q for a grain at ρ from the clump's centre (24 a cell; the two sets agree within one step of the scan). Values marked * are on the lattice of n = 5 only, which is not converged there (n = 5 against 8: 0.080 against 0.052 of the point at a = 1.5, width 10), so the burst is overstated and the safe q is a lower bound:

| a (widths) | point | 0.1 | 0.25 | 0.5 | 0.75 | 1.0 | 1.25 | 1.5 |
|---|---|---|---|---|---|---|---|---|
| ball, width 10: burst's top, share | 1 | 0.941 | 0.600 | 0.304 | 0.121 | 0.094 | 0.062 | 0.043 |
| safe up to q, at 2 widths; at 3 | 1.0; 1.33 | 1.0; 1.33 | 1.0; 1.78 | 2.37; 3.16 | 3.16; 5.6 | 4.22; 10.0 | 7.5; 17.8 | 10.0; 23.7 |
| (C), safe up to q, at 2 widths; at 3 | | 1.0; 1.33 | 1.33; 1.78 | 1.78; 3.16 | 2.37; 4.22 | 4.22; 7.5 | 5.6*; 10.0* | 7.5*; 13.3* |
| ball, width 30: burst's top, share | 1 | 0.672 | 0.220 | 0.062 | 0.025 | 0.012 | 0.007 | 0.004 |
| safe up to q, at 2 widths; at 3 | 0.075; 0.100 | 0.100; 0.133 | 0.237; 0.42 | 0.75; 1.78 | 1.33; 2.37 | 1.78; 4.22 | 1.78; 7.5 | 4.22; 17.8 |
| cube, width 10: share; safe up to q at 2 widths | 1; 1.0 | 0.937; 1.0 | 0.609; 1.33 | 0.333; 2.37 | 0.202; 3.16 | 0.177; 3.16 | 0.101; 4.22 | 0.048; 4.22 |
| cube, width 30: share; safe up to q at 2 widths | 1; 0.075 | 0.659; 0.100 | 0.250; 0.237 | 0.129; 0.42 | 0.066; 0.56 | 0.030; 0.75 | 0.015; 1.78 | 0.011; 1.33 |

(C) with the width 30 is on n = 5 only and is not converged for a ≥ 0.5 (n = 5 against 8: 0.052 against 0.018 of the point at a = 1); its figures are in the output and are lower bounds. The sum over the points, the far parabola and the form factor agree for the ball's burst at a neighbour within 0.3 to 2 % for a ≤ 1 at width 10 on the lattice of n = 16; the fine lattice agrees with the form factor at every size (0.0435 and 0.0039 of the point at a = 1.5 for widths 10 and 30, the form factor 0.0435 and 0.0040). Of the ball's grains, all turn with the write up to a = 1, 2199 of 2208 at 1.25, and 1435 (width 10) and 1624 (width 30) of 2208 at 1.5. The sweep (B, fine lattice), ball, width 10, 2 widths: ahead keeps 0.99 of the point's top at a = 0.5 and 0.87 at a = 1, safe up to q = 1.0 as the point; behind 0.093 and 0.023 (safe up to 5.6 and 17.8); across 0.16 and 0.06.

The self-consistent clump (width 10, (C), ball; H161's q divided by the share of the answer's size summed once left; the solid ball's radius from q = κ·(4π/3)·a³). "Solid" is as in H157 (the whole volume grain, q = κV), but H157 and H161 gave the size as the edge of a cube ("0.83", "0.85 across"); here it is the ball's radius, and H161's own q as a solid ball has the radius 0.527. Safe q from (C) on the scan, at a grain 2 and 3 widths from the clump's centre and at the near edge of a neighbouring clump of the same size with cells 3 widths apart (at 3 − a):

| material, B_k | κ | H161's q (point) | q needed: by the size summed once; by the top | ball's radius: by the size; by the top | safe up to q: 2 widths; 3 widths; near edge, cells 3 apart | room at the near edge, cells 3 apart |
|---|---|---|---|---|---|---|
| Terfenol-D, 0.1 T | 1.695 | 1.04 | 1.51; 1.77 | 0.60; 0.63 | 2.0; 3.5; 2.65 | 1.75 |
| Terfenol-D, 0.03 T | 5.65 | 0.57 | 0.65; 0.71 | 0.30; 0.31 | 1.42; 2.0; 1.89 | 2.9 |
| Terfenol-D, 0.01 T | 16.9 | 0.33 | 0.35; 0.36 | 0.17; 0.17 | 1.14; 1.52; 1.52 | 4.4 |
| Galfenol, 0.1 T | 0.127 | 0.113 | 0.18; 0.22 | 0.70; 0.74 | 2.2; 4.0; 3.0 | 17 |
| Galfenol, 0.01 T | 1.27 | 0.036 | 0.038; 0.040 | 0.19; 0.20 | 1.19; 1.59; 1.59 | 42 |

(The safe q are interpolated in a between the radii of the scan; the cube of the same volume gives the same to the second figure.) For Terfenol-D at 0.1 T the check gives the true thresholds at a = 0.6, (A): 2.88 at 2 widths from the centre, 5.19 at 3, 3.79 at the near edge (2.4 widths), and with the write's sweep (slope 3.1 time units a width, from the probe below) pointed along the line to the neighbour 3.37 and 2.66. Checks: the time step halved and the records twice as dense (width 10, a = 0.5 and 1) give every threshold the same and every share within 0.006; two sets of targets give the thresholds within one step of the scan.

**(1) holds for the form factor (within 2 % at width 10; 3 % as it comes at width 30, a hair over) and for the lattice in the read's answer, and is refuted for the lattice in the burst: n = 5 and n = 8 differ by up to four times (width 30, a = 1: 0.093 against 0.022 of the point), so the burst needs a step under about half a time unit (a·W/n), which the fine lattice gives. (2) is refuted as it comes and holds in part summed once and twice: the answer falls much more slowly than foretold (as it comes 0.91, 0.71, 0.29 at a = 0.25, 0.5, 1 against 0.5–0.8, 0.15–0.4, under 0.15; summed once 0.906 at a = 0.25 is inside 0.7–0.95 but 0.748 and 0.545 at 0.5 and 1 are above; summed twice inside up to a = 0.5, above at 1); the cube holds. (3) half holds: 0.94 at a = 0.25 (not within 5 %), 0.71 to 0.75 at a = 1. (4) is refuted for the width 10 (half at a ≈ 0.3, not 0.1–0.2; 0.30 at a = 0.5, not under 0.15; the first q at a = 0.5 is 2.46 by the check's fine scan and 3.16 on ours, not 5–20) and half holds for the width 30 (0.67 at a = 0.1, not under half; the first q 0.77, inside 0.5–3). (5) holds (0.52 in (A), 0.41 in (C)). (6) holds (ahead 0.99 and safe up to 1.0 as the point; behind 0.093 against 0.304). (7) holds at width 10 (every grain turns up to a = 1, 2199 of 2208 at 1.25; thresholds within 0.75 to 1.33 times (A)); at width 30 (C) is not converged for a ≥ 0.5, so it is not decided there. (8) is refuted in its first part (q 1.51, radius 0.60, not 3–30 and 0.8–1.5) and holds in the other two (0.35 at 0.01 T, radius 0.17; the q needed under the q that turns a grain of the neighbouring clump with cells 3 widths apart in every case, also in the worst direction of the sweep).**

What was not foreseen, and its cause. The two shares are not one law in which the burst "falls faster": they are one filter, the form factor, applied to two spectra four times apart. The read's answer summed once has its power centred at ω ≈ 0.25 (width 10; 0.06 for width 30), at frequencies near a pulse width's, not at the grain's own 0.73 as we had guessed; the burst's s″ has its power centred at ω ≈ 0.96 (0.70 for width 30), its top lasting 2.4 to 3.2 time units (the centres are from the check). The form factor halves at x = ωWa ≈ 2.5, so the burst at radius a fares as the answer at radius about 4a (the burst keeps 0.60 at a = 0.25, the answer's size summed once 0.63 at a = 1, by the check). A wide ball is heard at its two edges (`parabola_holds_all`: the slope of the parabola jumps by 3/(2a²W²), and s″ ∗ p = s ∗ p″, so the edges carry two copies of s, m_z² itself, each 3/(2a²W²) strong); with the fall of m_z² D = 0.92 that gives 0.101, 0.065, 0.045 of the top at a = 1, 1.25, 1.5 (width 10) against 0.093, 0.062, 0.043 summed exactly: the burst falls as 1/a² once the ball is wider than the burst. In (C) the burst at a neighbour came out larger than in (A) (0.131 against 0.094 at a = 1, width 10), not smaller. Guess written before a probe: the focused write reaches a point x of the clump at a time shifted by −⟨u⟩·x, ⟨u⟩ the mean of the unit vectors from the target to the senders, since the target is off the block's centre, which is a sweep. The probe (ball a = 1, both sets) found the moment of each grain's largest s″ on a plane of slope (−1.21, −2.44, 1.67) and (1.81, −1.78, 0.30) time units a width, against −⟨u⟩W = (−1.19, −2.39, 1.64) and (1.79, −1.76, 0.30), plus a lag of 2.5 time units at the rim; each grain's s″ tops at 0.134 to 0.137 wherever it is. So the write sweeps the clump at three to four times the speed of sound, and toward a neighbour on the far side of ⟨u⟩ the clump is partly in step (B's "ahead" is the extreme: the delays cancel along the line, `sweep_keeps_step`). Our six axis directions did not put that sweep along the line to a neighbour; the check did, and found the true threshold lowered 1.4 to 1.5 times (above). With the width 30 a wide ball turns a neighbour with a burst whose top there is only 0.06 to 0.16 (point 0.32 to 0.36). Guess written before the check: it rides on what the write leaves at the neighbour, since the near edge is a widths nearer and its burst comes while the write's pulse is still there (what H157 foretold for the point source, and refuted). With that part switched off, the first q for the ball (A, width 30, 2 widths) went from 1.0 to 2.37 (a = 0.5), 2.37 to 10 (a = 1) and 5.6 to 32 (a = 1.5), the burst's top at the turning to 0.45 to 0.54, while the point source moved one step (0.100 to 0.133). So for wide clumps and long pulses the burst does ride on the write, and the q a neighbour stands grows far less than the burst's top falls (on the true thresholds 1.94 against 0.086, 23 times from the point to a = 1, against 83 times in the top).

What it does to H161. A clump's answer to the read loses less than its burst: at the radius the heat asks for, a solid ball of Terfenol-D at 0.1 T 0.60 widths in radius (H161's q as a solid ball: radius 0.53), the answer keeps 0.69 of its size, and the q needed is 1.51 against H161's 1.04, while the burst at a neighbour keeps 0.2 to 0.3 of its top. With cells 2 widths apart nothing is gained: the near edge of a neighbouring clump of radius 0.5 or more lies 1.5 widths or less from the target and is turned by the write itself (1 of 24 at a = 0.5, 18 of 24 at 0.75; H156: 0.08 to 0.94 of places at 1.25 to 1.5 widths), so such cells are excluded before any burst. With cells 3 widths apart the neighbour that counts is the near edge of the next clump, at 2.4 widths: its true threshold is 3.79 on the axes and 2.66 with the write's sweep pointed at it, 2.5 and 1.76 times the q needed (`clump_room_account`). H161's own room at 3 widths, measured the same way (true threshold 1.538 over 1.04), was 1.48, not the 1.28 of "safe up to 1.33": the gain from the clump's size is 1.2 to 1.7 times. In a stream of a write every 3 pulse lengths about 1 to 2 % of places at 2.5 widths are turned by the writes themselves (H156), which a store with cells 3 apart has to stand anyway. The softer grains (0.03 and 0.01 T) need clumps 0.30 and 0.17 in radius, where the point law was nearly right (q 0.65 and 0.35), with 2.9 and 4.4 times room on our safe steps. A clump packed less than solid is wider: at a packing of 0.64 the radius grows by 1.16 to about 0.70, where the answer keeps about 0.63 and q is about 1.65 (an estimate by the check; the loop with packing was not run).

Not in this test, and so not claimed: the grains of one clump acting on each other while they turn (they are within a fraction of a time unit's travel of each other); grains of a clump with a spread of holds (H126); (C) on a converged lattice for the width 30 at a ≥ 0.5 and for the width 10 at a ≥ 1.25 (lower bounds there); (C) itself with the sweep pointed at the neighbour (the check's figure is (A) with that sweep); H161's sums for the width 30 (only the share of the answer left is given); the self-consistent loop with a packing under 1; directions of the grains' axes; and bursts of several cells together.

*Later, from H166:* the clump here is a solid ball of q = κ·volume. H166 finds that separate grains packed closer than a fill of about 0.025 (Terfenol-D at 0.1 T) do not turn as one, and a solid clump breaks into domains by itself, so a clump of grains has at most q = 0.043 per width³ of its own volume. The 1.51 needed here then asks for a ball of radius at least 2.0 widths (0.0426 · 4π/3 · r³ = 1.51, before the larger ball's weaker answer), not 0.60: the room counted above is for the solid ball and is not a cell of grains shown to work.

## H169. The push with a long weak pull in the lasting stream

*Statement:* the item H124 left open ("a stream with strong-push, weak-pull pulses was not run"). H124 found that a sender that comes to rest pushes and pulls with equal areas, and that a ball of radius a pulse lengths, pushed out and left out, sends far away the push u(x) (a bell) less a pull that is the push spread over the time a: s_a(x) = u(x) − (1/a)·∫ u(y) e^{−(x−y)/a} dy over y < x. H131's lasting stream (98 senders on the faces, 160 writes, targets in the middle half, the other places of the sample, threshold 0.4 = 0.6 of the sum) is run with each sender's pulse replaced by s_a for balls of 1, 5 and 25 pulse lengths, against the present two-signed pulse (the slope of a bell, H113 to H131) and the push u alone (no sender gives it, H124; a bound). Each pulse is scaled to a largest push of 1 and timed so that the tops meet at the target. Only the far pulse of a ball is used, not the ball (a ball of 25 pulse lengths has a radius of a quarter of the block's side, so it is half the block across and would overlap its neighbours, which lie 0.25 apart). Predictions, written before the run (by hand; the mean push at a place is the rate of pulses times a pulse's area, full·⟨amp⟩·√(2π)/spacing, ⟨amp⟩ taken as 1.05 to 1.15): (1) the two-signed pulse gives back H131's numbers within 0.002; (2) the push alone piles up: mean field in the middle of the stream 0.27 to 0.34 (every 6), 0.40 to 0.50 (every 4), 0.54 to 0.66 (every 3); over half of the places past 0.4 at every 6 and all at 4 and 3; no target lost; first clean at a write every 12 (places past 0.4 at 9, none at 12 and 18); (3) the long pull does not pile up without end: the pulls of the earlier pulses add to a steady pull equal to the mean push, so in the middle of the stream the mean field is within 0.01 of zero for every ball and spacing, with 160 writes and with 320, and with 320 the worst place is within 0.03 of that with 160; (4) but the pull lags the push by a: at the start the mean is positive and at the end negative, by about a/(the 60 to 120 pulse lengths over which a stream's pulses begin to reach a place) of the push alone's mean: for a = 25, 0.04 to 0.12 in the first eighth of the stream at every 6 and 0.08 to 0.20 at every 3, the last eighth as much below; for a = 1 under 0.02; (5) the balls of 1 and 5 behave like the two-signed pulse: worst place within 0.05 of it, no place past 0.4 and no target lost at every 6 and 4; (6) the ball of 25: at every 6 no place past 0.4 (worst 0.28 to 0.38) and no target lost; at every 3, 1 to 100 places past 0.4 in a set, most of the 50 highest with their top in the first quarter of the stream, and 1 to 5 of 320 targets lost, mostly among the last 20 writes; every 4 clean. So: every 4 for the balls of 1 and 5, every 4 to 6 for the ball of 25, every 12 for the push alone.
*Test:* `python3 analyzer/hypotheses.py long_pull_in_the_lasting_stream` (and with `spacings=(9.0, 12.0, 18.0)`, `seeds=(7, 11)`, `writes=320`, `fine=2` as keyword arguments: `python3 -c "import hypotheses as h; h.long_pull_in_the_lasting_stream(writes=320)"` in analyzer/). An independent check with code of its own also contributed numbers. It takes the pulses from stepping H124's surface equation, builds the field by an FFT on a grid of 0.1 widths, and refines each top. Its numbers below are marked "(check)". The bells are laid onto the time grid as in H131; the pull is added by passing the bells' field through an exponential memory of time a, stepped exactly for a field straight between grid points, so that the pull's area equals the push's to the last digit; this was checked against the plain sum of H124's formula at the 100 highest times of two places in every case (largest difference 1·10⁻⁵ to 8·10⁻⁴ of the threshold's scale, see the table's last column in the raw output) and on a grid twice as fine.
*Result:* the pulses on the grid (one sender):

| pulse | largest pull / largest push (H124 found) | push's top against the bell's (before scaling) | energy / top² |
|---|---|---|---|
| two-signed (present) | 1.000 | | 2.41 |
| push alone | 0 | 1 | 1.77 |
| ball of 1 | 0.797 (0.797) | 0.427 | 2.35 |
| ball of 5 | 0.340 (0.340) | 0.797 | 1.99 |
| ball of 25 | 0.090 (0.090) | 0.952 | 1.82 |

(These are the exact values, from H124's equation stepped finely (check). The pulses the senders get in the stream come from the exponential memory on the 0.2-width grid. There the ball of 1's pull is 0.800 of its push, its top 0.425 and its energy 2.37; for the larger balls the grid's error is under 6·10⁻⁴.)

Mean field at 300 places in the middle half of the stream's time, and in its first and last eighth (sets 131 and 9; the other sets agree within 0.003):

| a write every | push alone, middle | ball of 25: first eighth, middle, last eighth | ball of 5: first, last | ball of 1: first, last | two-signed: first, last |
|---|---|---|---|---|---|
| 18 | 0.097, 0.098 | +0.007, 0.000, −0.004 | +0.002, −0.001 | +0.001, −0.001 | 0.000, 0.000 |
| 12 | 0.145, 0.146 | +0.015, 0.000, −0.009 | +0.003, −0.003 | +0.001, −0.001 | −0.001, +0.001 |
| 9 | 0.194, 0.195 | +0.026, 0.000, −0.017 | +0.006, −0.006 | +0.002, −0.002 | −0.001, +0.002 |
| 6 | 0.291, 0.293 | +0.056, 0.000, −0.041 | +0.014, −0.014 | +0.005, −0.005 | −0.003, +0.004 |
| 4 | 0.437, 0.439 | +0.104, 0.000, −0.093 | +0.028, −0.029 | +0.010, −0.011 | −0.007, +0.008 |
| 3 | 0.583, 0.586 | +0.139, +0.001, −0.153 | +0.044, −0.045 | +0.016, −0.017 | −0.011, +0.012 |

Worst place of the sample, places past 0.4, and targets written, four sets (131, 9, 7, 11) at every 6, 4 and 3, two sets (131, 9) at 9, 12 and 18. The sample is 4042, 4171, 4152 and 4150 places in the four sets (see the correction below):

| a write every | pulse | worst place | past 0.4 | targets written |
|---|---|---|---|---|
| 6 | two-signed | 0.273, 0.298, 0.317, 0.335 | 0, 0, 0, 0 | all |
| 6 | push alone | 0.653, 0.647, 0.628, 0.660 | every place | all |
| 6 | ball of 1 | 0.317, 0.328, 0.330, 0.323 | 0, 0, 0, 0 | all |
| 6 | ball of 5 | 0.367, 0.350, 0.336, 0.356 | 0, 0, 0, 0 | all |
| 6 | ball of 25 | 0.477, 0.404, 0.419, 0.413 | 6, 1, 1, 2 | all |
| 4 | two-signed | 0.342, 0.356, 0.344, 0.333 | 0, 0, 0, 0 | all |
| 4 | push alone | 0.865, 0.820, 0.869, 0.839 | every place | all |
| 4 | ball of 1 | 0.386, 0.359, 0.386, 0.410 | 0, 0, 0, 1 | all |
| 4 | ball of 5 | 0.415, 0.400, 0.395, 0.417 | 2, 0, 0, 1 | all |
| 4 | ball of 25 | 0.529, 0.439, 0.490, 0.486 | 54, 9, 33, 121 | all |
| 3 | two-signed | 0.395, 0.355, 0.368, 0.389 | 0, 0, 0, 0 | 160, 159, 160, 160 |
| 3 | push alone | 1.009, 1.025, 1.082, 1.031 | every place | all |
| 3 | ball of 1 | 0.392, 0.394, 0.408, 0.392 | 0, 0, 1, 0 | 160, 159, 160, 160 |
| 3 | ball of 5 | 0.420, 0.412, 0.446, 0.434 | 8, 3, 8, 2 | all |
| 3 | ball of 25 | 0.548, 0.538, 0.558, 0.632 | 464, 373, 682, 1241 | 160, 160, 159, 160 |
| 9 | push alone | 0.527, 0.550 | 876, 904 | all |
| 9 | balls of 1, 5, 25 | 0.292, 0.330, 0.349; 0.286, 0.324, 0.361 | 0 | all |
| 12 | push alone | 0.507, 0.462 | 65, 51 | all |
| 18 | push alone | 0.405, 0.389 | 1, 0 | all |

(At 9, 12 and 18 the two-signed pulse and every ball leave no place past 0.4 in either set.) Where the ball of 25's strays lie: of the 50 highest places, 45 and 29 have their top in the first quarter of the stream's time at every 6 (sets 131, 9), 39 and 48 in sets 7 and 11; 42, 49, 38, 50 at every 4; 49, 50, 39, 50 at every 3. For every other pulse the 50 highest are spread over the stream (3 to 34 in the first quarter). The targets lost by the ball of 25 and by the ball of 1: write 158 of 160 (set 7, every 3) and write 105 (set 9, every 3; the two-signed pulse lost write 104 in that set, as in H131).

A stream twice as long, 320 writes (sets 131 and 9; the samples are 2373 and 2279 places, because more targets leave less room, and they share most of their places with the samples above):

| a write every | pulse | mean field, middle half | worst place, 320 writes (160 writes) | past 0.4 | worst place in the middle half of the stream's time (past 0.4) | targets written |
|---|---|---|---|---|---|---|
| 6 | two-signed | 0.000, 0.000 | 0.335, 0.298 (0.273, 0.298) | 0, 0 | 0.335, 0.276 (0, 0) | all |
| 6 | push alone | 0.292, 0.292 | 0.707, 0.630 | every place | 0.653, 0.624 (every place) | all |
| 6 | ball of 1 | 0.000, 0.000 | 0.317, 0.328 (0.317, 0.328) | 0, 0 | 0.312, 0.302 (0, 0) | all |
| 6 | ball of 5 | 0.000, 0.000 | 0.358, 0.350 (0.367, 0.350) | 0, 0 | 0.352, 0.349 (0, 0) | all |
| 6 | ball of 25 | 0.000, 0.000 | 0.449, 0.393 (0.477, 0.404) | 6, 0 | 0.361, 0.343 (0, 0) | all |
| 3 | two-signed | 0.000, 0.000 | 0.387, 0.406 (0.395, 0.355) | 0, 1 | 0.387, 0.406 (0, 1) | 320, 319 |
| 3 | push alone | 0.586, 0.583 | 1.035, 1.086 | every place | every place | all |
| 3 | ball of 1 | 0.000, 0.000 | 0.364, 0.394 (0.392, 0.394) | 0, 0 | 0.364, 0.394 (0, 0) | 320, 319 |
| 3 | ball of 5 | 0.000, 0.000 | 0.420, 0.449 (0.420, 0.412) | 6, 7 | 0.420, 0.435 (4, 2) | all |
| 3 | ball of 25 | +0.001, 0.000 | 0.545, 0.538 (0.548, 0.538) | 280, 215 | 0.449, 0.448 (9, 12) | 319, 320 |

The targets lost with 320 writes are the same writes as with 160 (104 for the two-signed pulse, 105 for the ball of 1, both in set 9), and for the ball of 25 the last write but one (318 of 320, set 131), as with 160 writes (158 of 160, set 7). On a grid twice as fine (set 131, every 6 and every 3) every number above comes back within 0.003 (ball of 25 at every 3: 466 places past 0.4 against 464), and the ball of 1's pull comes to 0.797 of its push, H124's figure.

A caution on the time grid. The field is sampled every 0.2 widths, as in H131, and that can miss a top by about 0.005. In set 9 at every 3 our code first counted two targets lost by the two-signed pulse, writes 24 and 104. The plain sum on a grid of 0.002 widths (check) puts write 24's top at 0.4020, 0.12 widths before its moment, against 0.3965 on the coarse grid. So only write 104 (0.293) is lost, and the counts above are corrected to 159 of 160 and 319 of 320. Any count within 0.005 of 0.4 is uncertain by one in the same way.

Why the ball of 25 is worse than the two-signed pulse even in the middle of the stream, where its mean is zero, was not foreseen. Its energy per pulse is the lower (1.82 against 2.41 times the top squared), so with pulses arriving independently its swings should be 0.87 of the two-signed pulse's. Tried directly, as the swing of the field about each place's mean in the middle half of the stream: first as sent, then with each arrival moved by a random time of up to ±0.5 time units (check). That breaks up clumps but keeps the rate of arrivals.

| case | as sent: two-signed, ball of 1, ball of 5, ball of 25, push alone | arrivals moved by up to ±0.5 | as sent / moved |
|---|---|---|---|
| set 131, every 6 | 0.047, 0.047, 0.049, 0.055, 0.055 | 0.047, 0.046, 0.043, 0.041, 0.040 | 1.01, 1.02, 1.15, 1.34, 1.37 |
| set 9, every 3 | 0.067, 0.067, 0.069, 0.077, 0.077 | 0.067, 0.066, 0.061, 0.060, 0.057 | 1.00, 1.01, 1.13, 1.29, 1.34 |

- With the arrivals moved, the swings follow the energy: for the ball of 25, √(1.82/2.41) × 0.0468 = 0.041 against 0.041 measured.
- As sent, the pulses of a write reach a place in clumps. Senders at much the same distance from the place, less their distance from the target, deliver within a few pulse lengths of each other. A clump adds up unless each pulse pulls soon after it pushes.
- The two-signed pulse and the ball of 1 cancel a clump within a pulse length or two. The ball of 5 keeps part of it (1.13 to 1.15). The ball of 25 and the push alone keep it whole: their swings are 1.3 times what independent arrivals give, about 1.7 times the variance.
- This is the cause of the higher middle-of-the-stream strays; the stream's start adds the rest.
- Our own first control put the pulses at uniform random times over the whole span. That spreads them over the ramps too, so it lowers the rate in the middle (the push alone's mean fell from 0.586 to 0.501 at every 3). It understated the independent swings by 3 to 7 % and gave 1.4; that control is in the raw output but is not used here.

*A correction to H131.* H131's places are not 5000 a set: the draw takes 7550 points of the middle half and drops those within 5 pulse widths of any of the 160 targets, which removes nearly half, so its two sets had 4042 and 4171 places (the same samples as here: every number of H131's first table comes back to the last digit). The second part's sets keep 4017 to 4292 places (check), so "none of 30 000 places" is about 24 800. H131's target counts ("319 of 320", "1 of 960") stand. Its own function prints "2 under 0.4" for set 9 at every 3, but the second of these, write 24, is under 0.4 only on its coarse time grid (see above). These corrections are made in H131's section and its precomputed entry.

Further samples, all from the independent check (its own code; places past 0.4 for the balls of 25, 5, 1 and the two-signed pulse; the stream starts all at once unless said):

| sample | a write every | ball of 25 | ball of 5 | ball of 1 | two-signed |
|---|---|---|---|---|---|
| sets 7, 11, 13, 17 | 9 | 0, 0, 4 (0.410), 0 | | | |
| sets 13, 17 | 6 | 22, 1 | 0, 0 | 0, 0 | 0, 0 |
| sets 13, 17 | 4 | 90, 81 | 5, 6 | 0, 0 | 0, 0 |
| set 131, three times the places (12 156) | 9 | 0 (0.353) | 0 | 0 | 0 |
| the same | 6 | 18 | 0 | 0 | 0 |
| the same | 4 | 165 | 4 | 1 (0.401) | 0 |
| sets 131, 9, 320 writes | 9 | 0, 0 | | | |
| the same | 4 | 37, 6 | 2, 2 | 0, 0 | 0, 0 |
| gentle start and end, sets 131, 9, 7, 11, 13, 17 | 6 | 0, 0, 0, 0, 4, 1 | 0 in all six | 0 in all six | 0 in all six |
| gentle start and end, sets 131, 9 | 4 | 9, 2 | 1, 0 | 1 (0.400), 0 | 0, 0 |
| gentle start and end, set 13 | 9 | 0 (0.326) | | | |

A gentle start and end means the first and last 40 gaps between writes go from twice the spacing down to the spacing.
- Set 13's 4 strays at every 9 (stream started all at once) are all at the start: 44 of its 50 highest places top in the first quarter, and its worst place in the middle half is 0.310.
- With the gentle start, set 13's 4 strays at every 6 lie in the middle half of the stream: they are strays of the steady stream.
- The push alone at every 9, sets 7, 11, 13, 17: 902, 773, 887, 559 places past 0.4.

**One rule for every pulse:** a spacing is clean when no place passes 0.4 and no target is lost in every sample tried. At a write every 4 there are 11 samples per pulse (the four sets above, sets 13 and 17, three times the places, two of 320 writes, two with a gentle start):

| pulse | at every 4 | clean at |
|---|---|---|
| two-signed | none past 0.4 in 11 samples | every 4 (H131) |
| ball of 1 | a single place at 0.400 to 0.410 in 3 of 11 | every 6; every 4 save for a rare stray at the threshold (within the grid's 0.005 of it) |
| ball of 5 | 1 to 6 places in 8 of 11 | every 6 (none in 6 sets started at once, 6 started gently, and three times the places) |
| ball of 25, started all at once | 6 to 165 places in every sample | not every 9 (4 places in 1 of 6 sets); every 12 and 18 were clean in the 2 sets tried |
| ball of 25, gentle start | 9 and 2 places | not every 6 (4 and 1 places in 2 of 6 sets, in the steady stream); every 9 clean in the 1 set tried |
| push alone | every place | not every 18 (1 place of 4042 in one of 2 sets) |

**(1) holds**: the two-signed pulse gives back H131's worst places, weakest targets, quantiles and typical field to the last digit.

**(2) holds for the pile-up and is refuted for the spacing.** The push alone's mean is 0.291 to 0.293, 0.437 to 0.439 and 0.583 to 0.586 at every 6, 4 and 3, in the ranges foretold (the mean ratio of distances ⟨amp⟩ comes out 1.05, the low end). It writes every place of the sample at those spacings and loses no target. But it is not clean at every 12 (65 and 51 places past 0.4), nor quite at 18 (1 and 0).

**(3) holds.** In the middle half of the stream the mean field is within 0.002 of zero for every ball, spacing, set and length: the pulls of the earlier pulses add to a steady pull equal to the mean push and no more. With 320 writes the worst place is within 0.03 of that with 160 in 11 of the 12 cases with balls; the exception is the ball of 5 at every 3 in set 9, 0.449 against 0.412.

**(4) holds.** For the ball of 25 the first eighth of the stream has a mean of 0.056 to 0.059 at every 6 and 0.136 to 0.157 at every 3. The last eighth has −0.038 to −0.043 and −0.143 to −0.168. For the ball of 1 it is 0.005 to 0.019 either way.

**(5) refuted in part.** The ball of 1 is within 0.05 of the two-signed pulse in 11 of 12 cases; the exception is 0.077, set 11 at every 4. The ball of 5 is within 0.05 in only 5 of 12: two more differ by 0.051 and 0.052, and the rest by 0.073 to 0.094. At every 4 the ball of 1 leaves a single stray at the threshold in 3 of 11 samples and the ball of 5 1 to 6 strays in 8 of 11. No target is lost at every 6 or 4.

**(6) refuted.** The ball of 25 leaves 1 to 6 places past 0.4 at every 6 in all four sets (worst 0.40 to 0.48), 9 to 121 at every 4, and 373 to 1241 at every 3, where 1 to 100 were foretold. With the stream started all at once it is not even clean at every 9 (set 13). What held of (6):
- its strays sit at the stream's start (38 to 50 of the 50 highest places top in the first quarter at every 4 and 3);
- the one target it loses (1 of 640 at every 3, with 160 writes and with 320) is the last write but one.

**The long pull's tail piles up, but only to a level, not without end.** Over hundreds of writes the pulls of all earlier pulses add to a steady pull equal to the mean push, reached in about a pulse lengths. The mean field in the stream is then zero, as H124 said, and a stream twice as long changes nothing. What the long pull costs lies elsewhere:
- **The pull lags.** At the stream's start the field is raised by up to 0.06 (every 6) to 0.16 (every 3) for the ball of 25, and at its end lowered as much. Most of its strays are written at the start, and a gentle start removes most of them.
- **It does not cancel the clumps** in which a write's pulses reach a place. So even in the middle of the stream its swings are 1.3 times what independent arrivals would give, and higher than the two-signed pulse's. With a gentle start these steady strays are what is left: 4 and 1 places at every 6 in 2 of 6 sets.

How far apart the writes must be, for 98 senders and some 4100 places a set, by the one rule above:
- two-signed pulse: every 4 (H131);
- ball of 1: every 6, or every 4 if a rare single stray at the threshold is allowed;
- ball of 5: every 6;
- ball of 25: every 9 with a gentle start (one set tried) and every 12 or more without one;
- push alone: more than 18.

So a large flat sender, whose pull is long and weak, needs the writes more than twice as far apart as the present pulse, which leaves under half the writes a second.

What was not tested and so is not claimed:
- the balls themselves (their size, their overlap, the near field inside a ball's radius of a place);
- senders that are reset between pulses (H124's "out and back", which has a strong pull);
- errors in timing;
- grains in place of the ideal threshold;
- the ball of 25 at every 9 with a gentle start in more than one set;
- other shapes of the gentle start.

## H170. Cells that differ one from the next

*Statement:* H155 carried every sender's pulse along its path with the block's mean speed, and closed with a claim from memory, untested: a rough count of how waves pass an uneven medium gives a loss under 1 % at a contrast of 4 % between cells. Here every cell has its own speed. The cells are cubes 2, 3 and 4 pulse widths across (H156's spacings). Two kinds of block. (i) Random cells: a cell's slowness is 1 + δ·ξ, with ξ drawn evenly between −√3 and √3 (rms 1) and δ from 0.2 to 20 %. Also H155's half-written block with every cell written or not at random (slowness √(1 + g·χ), χ = 0.1944 empty and 0.0498 written, H155 (a); the rms contrast is then 0.036·g at small g, and 0.032·g at g = 1). (ii) One half of the block written and the other half empty, split by the plane through the middle. Only the speed is taken. The grains' own frequency and friction (H155 (c)) are left out, so these losses come on top of those. The senders time their pulses in one of three ways. A: for one speed, the block's mean slowness (the best that H155's "one speed, measured by a pulse sent across" can give). C: for the straight-path travel times worked out from the known map of what is written. B: for each sender's own travel time, measured (a pulse sent from the sender to the target, and the time of its top taken). What is measured is the largest sum at the target over time, as a share of the even block's: the mean over targets, and the weakest target.

The pulses are carried in two ways. (1) Rays: the travel time summed through the cells along the straight path, in the block of H115 (98 senders, forty targets in the middle half, sets 155, 11 and 170). (2) The full wave: finite differences for the scalar wave equation with the cells' speeds, in a square of the same size (96 senders on the edges, twenty targets a set, sets 155 and 11). A short source sits at the target and the senders listen, which is the same by reciprocity. Each run is set against the same run in the even block. This has the scattering, the bending of the paths and the healing of the wave fronts.

Predictions, written before the run, by hand:
1. Rays, random cells, timed for the mean. A path's timing error is δ·√(β·a·L), with β 0.6 to 0.9. The share at a target is about 1/(1 + σ²), with σ² the spread of its senders' errors (`uneven_share_tenth`). So a tenth is lost at δ = 3.4, 2.7 and 2.4 % for cells 2, 3 and 4 wide (each within 20 %), and at δ = 4 % the share is 0.75 to 0.90: the remembered "under 1 %" is refuted ten times over or more. The weakest target loses 1.2 to 2 times what the mean loses.
2. Paths twice as long lower the δ for a tenth by √2, within 10 %.
3. Cells written at random, timed for the block as it is: a tenth lost at g = 0.65 to 0.95.
4. One half written, timed for the mean: a tenth lost at g = 0.1 to 0.4.
5. Full wave, random cells: each path's timing error is 0.6 to 0.9 of the straight path's (healing), but the sum loses 0.6 to 1.1 times what the rays lose.
6. C wins back a third to two thirds of the loss for random cells. For the half-written block it gives 0.98 or more at g = 1.
7. B wins back half to nine tenths for random cells, and gives 0.98 or more for the half-written block.
8. 6, 8 and 10 grid points a width agree within 0.01.

*Test:* `python3 analyzer/hypotheses.py uneven_cells_and_the_timing rays`, then `converge`, `waveR`, `waveS` (the full wave: 6 points a width, time step 0.6 of the grid's limit, a run 2.5 s). After the convergence run, and not as a prediction, cells 10 and 20 widths wide were added as a check of the code: there the rays must hold.

*Result:* (1) rays in the block of H115, random cells, timed for the mean slowness. Paths are 25 to 128 widths long, 69 on average. The three sets:

| δ (rms between cells) | 0.01 | 0.02 | 0.03 | 0.04 | 0.05 | 0.10 | a tenth lost at δ |
|---|---|---|---|---|---|---|---|
| cells 2 wide, mean | 0.988 | 0.953–0.955 | 0.890–0.895 | 0.837–0.843 | 0.765–0.773 | 0.46 | 0.0300, 0.0302, 0.0308 |
| weakest | 0.982–0.984 | 0.93–0.94 | 0.84–0.86 | 0.77–0.79 | 0.67–0.70 | 0.31–0.37 | 0.025–0.026 |
| cells 3 wide, mean | 0.982–0.983 | 0.931–0.936 | 0.843–0.853 | 0.771–0.786 | 0.680–0.699 | 0.35–0.38 | 0.0254, 0.0244, 0.0251 |
| weakest | 0.974–0.977 | 0.90–0.91 | 0.79–0.80 | 0.705–0.716 | 0.61 | 0.25–0.30 | 0.020–0.021 |
| cells 4 wide, mean | 0.976–0.978 | 0.912–0.919 | 0.807–0.820 | 0.728–0.743 | 0.632–0.648 | 0.32–0.33 | 0.0225, 0.0219, 0.0215 |
| weakest | 0.968–0.971 | 0.88–0.90 | 0.74–0.78 | 0.63–0.69 | 0.52–0.59 | 0.21–0.25 | 0.018–0.019 |

The spread of the errors at a target gives, through 1/(1 + σ²), a tenth at δ = 0.0303, 0.0250 and 0.0218: the same as the counted shares. Over a·L, a path's variance is β = 0.82 to 0.97, flat in L. A tenth lost at δ, cells 3 wide, as the block grows (two sets): 0.036 and 0.035 at 50 widths, 0.025 and 0.024 at 100, 0.017 and 0.018 at 200. Times √(block/100) that is 0.025 in every case. Cells written at random: a tenth lost at g = 0.91 and 0.90 (cells 2 wide), 0.73 and 0.72 (3), 0.63 and 0.63 (4). One half written: a tenth lost at g = 0.168, 0.176, 0.169 (weakest target 0.13). At one target the paths' (written share − ½)·L spreads by 26 widths.

(2) The full wave in the square, mean of 40 targets (the two sets differ by at most 0.04, and both are in the output):

| block | rays (timed for the mean) | wave A | wave C | wave B | delays rms, wave / rays | how the two delays follow each other |
|---|---|---|---|---|---|---|
| cells 3, δ 0.01 | 0.985 | 0.981 | 0.975 | 0.990 | 0.101 / 0.125 | 0.40 |
| cells 3, δ 0.02 | 0.942 | 0.932 | 0.912 | 0.970 | 0.226 / 0.250 | 0.31 |
| cells 3, δ 0.05 | 0.725 | 0.701 | 0.617 | 0.902 | 0.99 / 0.63 | −0.02 |
| cells 3, δ 0.10 | 0.411 | 0.370 | 0.259 | 0.774 | 2.62 / 1.25 | −0.14 |
| cells 2, δ 0.02 | 0.956 | 0.956 | 0.929 | 0.977 | 0.159 / 0.214 | 0.21 |
| cells 2, δ 0.05 | 0.776 | 0.768 | 0.663 | 0.894 | 0.74 / 0.54 | −0.03 |
| cells 4, δ 0.02 | 0.930 | 0.923 | 0.911 | 0.972 | 0.272 / 0.276 | 0.34 |
| cells 4, δ 0.05 | 0.683 | 0.670 | 0.622 | 0.924 | 1.10 / 0.69 | 0.02 |
| check: cells 10, δ 0.02 | 0.869 | 0.862 | 0.965 | 0.979 | 0.372 / 0.387 | 0.94 |
| check: cells 20, δ 0.02 | 0.699 | 0.699 | 0.983 | 0.990 | 0.702 / 0.694 | 0.99 |
| one half written, g 0.1 | 0.975 | 0.975 | 1.000 | 1.000 | 0.161 / 0.160 | 0.998 |
| one half written, g 0.3 | 0.804 | 0.803 | 0.999 | 1.000 | 0.477 / 0.475 | 0.998 |
| one half written, g 1.0 | 0.421 | 0.425 | 0.993 (weakest 0.959) | 0.997 | 1.53 / 1.52 | 0.997 |

In the square, the rays lose a tenth at δ = 0.031 to 0.032, 0.026 to 0.028 and 0.024 to 0.025 for cells 2, 3 and 4 wide. Fitting 1/(1 + k·δ²) to the wave's A gives 0.031, 0.025 and 0.023. With B, the share after the measured timing equals the mean height of a sender's pulse at the target to the third figure, and a tenth is lost at about δ = 0.05. On the grid (two targets, cells 3, δ 0.05), A is 0.707, 0.710 and 0.708 at 6, 8 and 10 points a width, and 0.707 with the time step halved. The half-written block at g = 1 gives 0.407, 0.406 and 0.405. The even block set against itself gives 1.0000, and a wider window changes nothing printed.

**(1) holds.** A tenth is lost at δ = 3.0, 2.5 and 2.2 % (foretold 3.4, 2.7 and 2.4, within 20 %). At δ = 4 % the share is 0.84, 0.78 and 0.74, so for cells 4 wide it falls 0.01 to 0.02 under the 0.75 foretold. The weakest target loses 1.19 to 1.48 times what the mean loses. β is 0.82 to 0.97, and in two of 15 length bins (0.91 and 0.97) it is over the 0.9 foretold. **(2) holds** (√2 to within 3 %). **(3) holds for cells 2 and 3 wide and falls just short for 4** (0.63, foretold at least 0.65). The cells, not the grains' own frequency (g = 2.18 in H155), set the limit for a block written at random. **(4) holds** (g = 0.17). **(5) is half refuted.** For cells 2 and 3 wide at δ up to 2 %, the wave's delays are 0.73 to 0.91 of the straight path's; for cells 4 wide they are 0.93 to 1.04; and at δ = 5 % and more they are 1.3 to 2.1 times larger, not smaller. The sum loses 1.00 to 1.27 times what the rays lose: within the 0.6 to 1.1 foretold in five of the eight blocks, over it for cells 3 wide at δ 1 and 2 % (1.27, 1.17). **(6) is refuted for random cells.** Timing for the straight paths through the known map loses more than timing for the mean, in all 16 cases (both sets, every block). It holds for the half-written block (0.993). **(7) holds in six of eight blocks.** B wins back 47 to 77 % of the loss (47 and 48 % in two, just under half), and 0.997 in the half-written block. **(8) holds** (within 0.003).

**The remembered claim, "under 1 % at a contrast of 4 % between cells", is refuted under every reading of the contrast in speed: the loss is 4.5 to 27 %, that is 4.5 to 27 times what was remembered.** How large the error is depends on how "4 % between cells" is read. The independent check made this point and supplied the lower rows. Rays in H115's block, cells 2 / 3 / 4 wide:

| reading of "4 % between cells" | rms δ (speed) | share | lost | times "under 1 %" |
|---|---|---|---|---|
| each cell's speed is off by 4 % rms (the reading used in this section's tables) | 4 % | 0.84 / 0.78 / 0.73 | 16–27 % | 16–27× |
| the rms difference between two cells is 4 % | 2.8 % | about 0.91 / 0.88 / 0.84 | 9–16 % | 9–16× |
| written and empty cells differ by 4 % in speed (two values, g = 0.58) | 2.0 % | 0.955 / 0.935 / 0.914 | 4.5–9 % | 4.5–9× |
| written and empty cells differ by 4 % in compliance (g = 0.28) | 1.0 % | 0.988 / 0.983 / 0.977 | 1.2–2.3 % | 1.2–2.3× |

The third row is the reading closest to H155's own text, since H155 speaks of written against empty cells and of speeds. Under it, the memory was off 4.5 to 9 times. Only if the 4 % is taken in compliance (half as much in speed) does the claim come near (1.2 to 2.3 %). Even then it is not under 1 %. The 2.0 % and 1.0 % rows are the check's binary-cell rays; H170's table (3) at g = 0.58 gives 0.950 / 0.926 / 0.904. The 2.8 % row is interpolated with 1/(1 + k·δ²). Nor is the claim saved by reading it as the loss of height alone, with the timing perfect (B): at rms 2 % that loss is 2 to 3 %.

What sets the loss is not that the cells are cubes but how far a cell's value carries along a path. A path's delay variance is δ²·β·b·L, with β·b ≈ 0.85·b for cubes of side b (β = E[chord²]/(b·E[chord])). The independent check confirms this with a smooth random field whose reach along the path matches cells 3 wide. At 4 % that field gives 0.800 and 0.795 in the rays, against 0.78 and 0.79 for the cubes. In the full wave the smooth field loses as much as the rays do (1.00 in 3D, 1.04 to 1.20 in 2D). So "cells b wide" here stands for any unevenness whose value carries about 0.85·b along a path.

What the full wave shows. For cells 2 to 4 widths across, a sender's travel time is not the sum along its straight path. The zone a path feels is some 15 to 20 widths across (√(λL), with λ ≈ 6 widths, from memory as a rule), so many cells side by side add into each delay. The measured delays follow the straight-path ones only weakly at small contrast (0.2 to 0.4) and not at all from δ = 5 % (−0.14 to 0.02). Cells 10 and 20 wide, which are as wide as that zone or wider, give 0.94 and 0.99. There the straight-path timing wins back nearly everything (0.97, 0.98), so the code carries the rays where they should hold. Yet the sum is lost as in the rays, within 0 to 27 %: what the wave does not lose in timing it loses in the heights of the pulses. That is why measuring each travel time (B) wins back only a half to three quarters: what is left is the mean height of a pulse (0.90 at δ = 5 % with cells 3 wide), and no timing restores it. For the block written in one half, the rays are right to 0.004 and the paths bend too little to matter: knowing what is written, or measuring, restores the sum (0.99 to 1.00).

What this means for H155. With cells 2 to 4 widths apart and every cell written or not at random, a tenth of the sum is lost at g = 0.6 to 0.9 even when the senders time for the block's mean speed exactly. With each sender's travel time measured, that loss halves. A block written in large parts is worse for timing by one speed (a tenth at g = 0.17), but the timing can follow it, from the map or by measuring.

Wave against rays in 3D: the independent check ran the full wave in a small 3D block (40 widths across, cells 3 wide, δ = 6 %, 8 targets, 3 and 4 grid points a width; its own solver, without deconvolution). The wave lost 0.81 to 1.02 times what the rays lost (±0.06 from the grid), with smooth fields included. Measured times won back 46 to 67 %, and what was left was the mean height of a pulse (0.89 to 0.94). The wave's delays again did not follow the straight paths (−0.17 to 0.06). So the wave loses about 0.8 to 1.3 times what the rays lose, over 2D and this small 3D check, and 3D is if anything a little kinder than 2D. The ray numbers for H115's block stand to within some 15 to 20 %. The check also reproduced the ray tenths with its own exact path integrals and its own seeds (3.04 to 3.08, 2.52 to 2.58 and 2.14 to 2.21 %), and found them equal by hand to δ = 1/(3·√(0.85·b·69)) = 3.08, 2.51 and 2.18 %.

Not tried, and so not claimed: the full wave in a 3D block of H115's size at 2 to 4 % (the 3D check is 40 widths across at 6 %, on a coarse grid); the reason the measured delays at δ ≥ 5 % spread 1.3 to 2 times more than the straight-path ones (seen after the run; the top of a pulse that the scattering has bent out of shape may jump, unchecked); timing with the recorded wave sent back reversed, which would also undo the heights; clumps of grain smaller than the cells (H156), which scatter as small objects rather than as cells; the grains' own frequency and friction together with the cells; the faces of the block; the answers on their way back to the listeners.

## H171. The lasting stream with thousands of writes

*Statement:* H131 ran 160 writes against 5000 places kept five pulse widths or more from every target, and left "thousands of writes, 218 senders" undone. With thousands of writes in the middle half the targets can no longer be scattered and the places kept far from them (5000 random targets lie about 1.6 widths from their nearest on average), so the targets are now the cells of a store: a lattice 3 pulse widths apart in the middle half (H156's spacing for a stream), 16 × 16 × 16 = 4096 cells, and each write goes to a cell drawn at random, so a cell is written once, twice or not at all (about 2550 of 4096 are written). 4000 writes a set, 98 senders (5 × 5 × 5 lattice on the faces) and 218 (7 × 7 × 7), a write every 6, 4 and 3 pulse lengths, three sets (171, 17, 5; the same order of cells at every spacing and number of senders). The places followed are all 4096 cells and 1500 random places, 5596 in all, each over the whole stream. The storing element is the threshold element of H131, not a grain: a place is written when the summed field passes 0.4, which is 0.6 of the sum at a target (0.667). Every write's pulses have the same sign, as in H120 (the sound chooses the place, a steady field the direction); if the bit were carried in the pulses' sign, half of the next-write events below would raise a target instead of lowering it. At each moment a place is given the distance to the nearest write meeting then (from 4 widths before its moment less the distance to 2 widths after it plus the distance): its own write; 0.5 to 1.5 widths (inside a spot); 1.5 to 2.5 (where a cell 2 widths away would be; random places only); 2.5 to 3.5 (the lattice's next cells, at 3); 3.5 to 5 (its diagonal cells, at 4.24); 5 to 7; 7 to 10; none within 10 (the "background" that H131's far places saw). Predictions, written before the run (the root law of H128 and H131, typical² = (99/s)/40 · (0.359/senders + 0.00148), s the spacing in pulse lengths, `stream_root_law`; and H131's tails carried 1.5 decades further): (1) typical field 98 senders 0.046, 0.056, 0.065 at 6, 4, 3; 218 senders 0.036, 0.044, 0.051; each within 10 %. (2) Targets lost, of 4000: 98 senders none at 6 (at most 1), 0 to 3 at 4, 2 to 15 at 3; 218 senders none at 6 and 4, 0 to 3 at 3. (3) Background, the worst of 5596 places: 98 senders 0.32 to 0.36 at 6 with none past 0.4, 0.38 to 0.42 at 4 with 0 to 3 past, 0.43 to 0.49 at 3 with 2 to 30 past; 218 senders 0.25 to 0.29, 0.31 to 0.35, 0.35 to 0.40, none past. (4) Cells next to a meeting write (3 widths) past 0.4: 98 senders 5 to 40 at 6, 20 to 100 at 4, 60 to 250 at 3; 218 senders a third to a tenth of those; diagonal cells: 98 senders 0 to 5 at 6, 5 to 50 at 3; 218 senders 0 to 10 at 3. (5) No creep: the pulses leave the block within 1.7 time units and swing both ways, so the worst background level in each sixteenth of the stream shows no trend (a fitted line changes by less than 0.02 over the stream), the typical field in each sixteenth is the same within 2 %, and the worst so far rises only because more moments are tried, 0.02 to 0.05 for each tenfold in writes.
*Test:* `python3 analyzer/hypotheses.py lasting_stream_thousands_of_writes` (parts `check`, `stream`, `lost`, as `python3 -c "import hypotheses as h; h.lasting_stream_thousands_of_writes('stream', apart=2)"` in analyzer/, with the sets 171, 17, 5; the second run `stream` and `lost` with `apart=2`, spacings 4 and 3). The field is the plain sum of every pulse, built by sharing each pulse's height between the two nearest points of a grid 1/20 of a pulse width fine and folding with the pulse's shape. Checks: H131's first set repeated this way gives weakest target 0.542, worst place 0.273, quantiles 0.166, 0.200, 0.237, 0.264, typical 0.0460 (H131: 0.542, 0.273, 0.165, 0.200, 0.237, 0.263, 0.046); against the plain sum at the 200 highest points of three places the largest difference is 1.6·10⁻⁴; grids 1/10, 1/20, 1/40 of a width change the largest level in any band by at most 0.002 and 0.0006 and no count of passings by more than one. Every target's level was also worked out again by the plain sum without a grid (part `lost`): the weakest and the counts under 0.4 agree, except one target at 0.400 that falls on the other side.
*Result* (three sets each; "cells hit" are cells that passed 0.4 at a moment not their own, of 4096; "hit again" are cells already written that were hit later):

| senders | a write every | targets lost, of 4000 | weakest target | typical field | cells hit | written cells hit again | cells past 0.4 while a next cell (3 widths) was written | the same, diagonal cells (3.5 to 5) |
|---|---|---|---|---|---|---|---|---|
| 98 | 6 | 0, 0, 0 | 0.501, 0.442, 0.465 | 0.0477 | 15, 12, 15 | 3, 6, 6 | 15, 12, 15 | 0, 0, 0 |
| 98 | 4 | 2, 1, 1 | 0.263, 0.383, 0.369 | 0.0585 | 64, 69, 63 | 18, 27, 19 | 62, 64, 62 | 0, 4, 1 |
| 98 | 3 | 0, 0, 2 | 0.428, 0.430, 0.350 | 0.0675 | 164, 224, 164 | 56, 82, 61 | 153, 209, 146 | 8, 14, 14 |
| 218 | 6 | 0, 0, 0 | 0.512, 0.449, 0.484 | 0.0336 | 0, 2, 1 | 0, 2, 0 | 0, 2, 1 | 0, 0, 0 |
| 218 | 4 | 3, 0, 0 | 0.297, 0.438, 0.446 | 0.0410 | 4, 7, 6 | 1, 1, 3 | 4, 7, 6 | 0, 0, 0 |
| 218 | 3 | 0, 0, 2 | 0.484, 0.459, 0.372 | 0.0474 | 23, 11, 18 | 6, 1, 7 | 22, 11, 16 | 1, 0, 2 |

| senders | every | worst background (none within 10 widths), of 5596 places | background places past 0.4 | worst in the band 7 to 10 | worst so far after 40, 160, 640, 2560, 4000 writes (first set) | rise per tenfold, 40 to 4000 writes | fitted change of the sixteenths' worst over the stream |
|---|---|---|---|---|---|---|---|
| 98 | 6 | 0.311, 0.328, 0.320 | 0, 0, 0 | 0.302, 0.333, 0.326 | 0.270, 0.270, 0.306, 0.306, 0.311 | 0.021, 0.010, 0.027 | −0.001, −0.015, +0.015 |
| 98 | 4 | 0.346, 0.412, 0.363 | 0, 1, 0 | 0.351, 0.356, 0.381 | 0.303, 0.316, 0.329, 0.346, 0.346 | 0.022, 0.047, 0.013 | +0.008, +0.039, −0.011 |
| 98 | 3 | 0.425, 0.414, 0.425 | 2, 1, 2 | 0.402, 0.396, 0.433 | 0.352, 0.376, 0.395, 0.425, 0.425 | 0.037, 0.036, 0.035 | +0.018, +0.024, −0.011 |
| 218 | 6 | 0.231, 0.220, 0.236 | 0, 0, 0 | 0.253, 0.269, 0.245 | 0.186, 0.231, 0.231, 0.231, 0.231 | 0.023, 0.020, 0.025 | −0.015, −0.008, −0.010 |
| 218 | 4 | 0.240, 0.262, 0.280 | 0, 0, 0 | 0.287, 0.300, 0.288 | 0.220, 0.240, 0.240, 0.240, 0.240 | 0.010, 0.023, 0.038 | −0.010, −0.006, +0.008 |
| 218 | 3 | 0.283, 0.280, 0.290 | 0, 0, 0 | 0.309, 0.322, 0.328 | 0.234, 0.274, 0.274, 0.283, 0.283 | 0.025, 0.020, 0.012 | −0.016, −0.003, +0.005 |

The typical field in each sixteenth of the stream stays within 1.2 % of its mean, and the last sixteenth is low by 0 to 1.6 % (below the mean in 16 of 18 runs); that is the stream's end and not a trend (the sixteenths run to the last write's moment, and the pulses of writes that would have come after it, which start before their meeting, are missing there). Random places between the cells, 1.5 to 2.5 widths from a meeting write (where a cell 2 widths away would be): 65 to 211 of 1500 past 0.4 (fewest with 218 senders every 6, most with 98 every 3), as H156 found for that distance.

**(1) holds in size, refuted in its dependence on the senders:** 0.0477, 0.0585, 0.0675 and 0.0336, 0.0410, 0.0474 are within 4 and 7 % of the root law, and they go exactly as √(1/s) with the spacing (ratios 1.226 and 1.415 against 1.225 and 1.414). But 98 senders against 218 give 1.420, 1.427, 1.424 at every 6, 4, 3, where the law says 1.28 (and 1/√senders alone says 1.49): the same split at every spacing, so not scatter. The independent check (h171_check) found the stream's typical field to be the plain uncorrelated sum of the pulses in flight, mean square = full²·(e√π/2)·⟨(dT/dP)²⟩/(senders·s) with ⟨(dT/dP)²⟩ = 1.22, to 1.3 % for 98 senders and 6 % for 218; the same ratio 1.43 appears in H131's own setting (160 random writes) repeated with 218 senders, so it is not the lattice's doing. H128's part that does not fall with the senders (0.00148 for forty in flight) is not seen at that size in a lasting stream (a fit gives a third of it or less), so the law is too pessimistic for many senders. **(2) refuted in its pattern:** none lost at 6, as predicted, but more lost with a write every 4 than every 3 (98 senders 4 against 2 over the three sets; 218 senders 3 against 2, where none was predicted at 4). The cause was found before it was explained (part `lost`, the field at each weak target's top split write by write): of the 22 targets under 0.45 with a write every 4, 19 had the very next write (one slot later, never one earlier) go to a next cell 3 widths away, which took 0.15 to 0.28 off, and the other 3 were lowered by the rest of the stream (−0.23) alone; with a write every 3, of 11 under 0.45, 5 had the next write go to the same cell (−0.20 to −0.22), 2 to a next cell (−0.14, −0.15), and 4 were lowered by the rest alone (down to −0.26). Of the four lost every 3, three were the same cell written next and one a next cell together with −0.13 from the rest; of those lost every 4, all had a next cell written next (one of 218 senders' three is at 0.400, on the threshold within the numerics: the plain sum puts it just over). The pulse pulls before it pushes (`pulse_pulls_first`), and the next write's pulses reach a cell 3 widths from their target spread over the slot's length ± 3 widths, so it is the leading, pulling part that falls on the target's moment. Worked by hand after the run (senders spread evenly round, as in H156): the mean shape over that spread lowers the target by 0.18 with a write every 4, 0.11 every 3 and 0.025 every 6 (`next_write_lowers_most_at_four`, which gives the order of these, not their size). With the real senders (the independent check: every cell and its 6 next cells, own write and next write alone) the lowering of the level is 0.21 at every 4 (0.13 to 0.28; alone, without the rest of the stream, it can bring a target to 0.387), 0.10 at every 3 (the top moves earlier, away from the pull; 0.113 at the target's own moment) and 0.021 at every 6; the same cell written next lowers by 0.20 at every 3 and 0.03 at every 4; the write before instead raises the target (+0.02 at every 4, +0.12 at every 3). The counts by themselves (4 against 2, and 3 against 2) are far too few to show that more are lost at 4 than at 3; the order rests on the mechanism, from which the check's rough count expects about one loss a set at every 4 for 98 senders and about half a loss a set at every 3. Since the same order of cells is used at every spacing, the same pairs of writes (writes 279, 1065, 1272, 3845 of the first set) are weak with 98 and with 218 senders. **(3) refuted on the low side:** the background is gentler than predicted in 6 of the 9 cases for 98 senders (by up to 0.035) and in all 9 for 218 senders (by 0.014 to 0.070); the worst place stands 5.9 to 7.0 typical fields up (6.4 on average), not the 7 to 7.7 we carried over from H131's tail. Past 0.4: none with a write every 6 or with 218 senders at any spacing (of 5596 places, over 4000 writes); 1 of 5596 in one set of 98 senders every 4; 1 or 2 in each set every 3 (2 to 30 predicted, one set under). **(4) holds:** the counts fall in the predicted ranges, and 218 senders have 0.07 to 0.10 of 98 senders' (a little under a tenth at 6). A write's own top at a cell 3 widths away is 0.185 on average and 0.33 at most (the check, the same for 98 and 218 senders), so the rest of the stream must add 0.07 to 0.3: the spot does not change with the senders, the stream's swings fall. These are tail counts: in 1000 writes 15 cells (every 4) and 34 (every 3) peak between 0.39 and 0.41, so a shift of 0.01 in the threshold changes the next cells' hits by about ±40 % (and H156 found grains are not an ideal threshold). **(5) is a check of the code and of the model, not a finding about stores.** In this model a write's pulses pass any place in the middle half within about 0.9 time units of its moment, each pulse integrates to nothing, there are no echoes, and the threshold element keeps no memory, so the stream is stationary by construction; the test could have caught only a fault in the code or the stream's ends. It found none: the worst background in each sixteenth has no trend (the fitted change over the stream is −0.016 to +0.039, with mean +0.0006 over the 18 runs and both signs in five of the six rows, all three slightly negative in the sixth; 16 of 18 under 0.02 in size, the two over it in runs whose sixteenths scatter by 0.017 and 0.026); the typical field is flat; the worst so far rises 0.010 to 0.047 for each tenfold in writes (median 0.023), as the extreme of more moments does (four of 18 under the 0.02 foretold; a bell-shaped tail at 6.5 typical fields would add about 0.017 a tenfold, the check's arithmetic).

The independent check (its own code summing every pulse directly) recounted the first 1000 writes of two sets at every moment: weakest targets 0.3809 and 0.4629 against 0.381 and 0.463, cells hit 19 and 74 against 18 and 74 (the extra one at 0.4002, on the threshold), band maxima equal to the third digit; widening or narrowing a cell's own moment changed nothing. A fourth set (2026, the check's run of this function) widens the ranges: 98 senders every 4: 1 lost (0.356), 54 cells hit (below 63 to 69); every 3: 1 lost (0.364), 190 hit; 218 senders every 4: 1 lost (0.352), 6 hit; every 3: none lost (weakest 0.415), 10 hit (below 11 to 23); typical fields repeat to 0.0002. Over four sets 98 senders lose 5 at every 4 against 3 at every 3, and 218 senders 4 against 2 (a target lost at every 4 in 2 of 4 sets).

The check also ran a lattice 4 widths apart (12³ = 1728 cells, set 171, otherwise the same):

| senders, every | targets lost | weakest | cells hit, of 1728 | typical field |
|---|---|---|---|---|
| 98, 6 | 0 | 0.416 | 0 | 0.0482 |
| 98, 4 | 0 | 0.476 | 3 (all next cells, at 4 widths) | 0.0590 |
| 98, 3 | 1 | 0.366 | 47 | 0.0680 |
| 218, 6 / 4 / 3 | 0 / 0 / 0 | 0.475 / 0.480 / 0.406 | 0 / 0 / 1 | 0.0338 / 0.0414 / 0.0477 |

At 4 widths the next cells' hits nearly vanish and the next-write loss at every 4 is gone (weakest 0.476; by hand the pull spread over [−8, 0] gives −0.083). One set only.

**What the thousands of writes show.** Nothing piles up, as it must in this model (pulses that leave, no echoes, an element without memory): a lasting stream of 4000 writes is, place by place, the 160-write stream of H131 repeated, and the far strays grow only as the number of moments tried. Where accumulation could arise, grains that keep part of a kick below the threshold, or echoes (H116 found full echoes cost targets in a lasting stream), is not tested. With cells 3 widths apart the limit is not the far places but the next cells: with 98 senders and a write every 6 pulse lengths, 12 to 15 cells of 4096 (about one write in 300) are passed by a neighbour's spot at a moment not their own, 3 to 6 of them after they had been written; every 4, 54 to 69; every 3, 164 to 224 (four sets, the fourth the check's). 218 senders cut this tenfold (0 to 2 every 6, 4 to 7 every 4, 10 to 23 every 3), and these counts move by about ±40 % for ±0.01 in the threshold. For a store whose cells must never be hit, the threshold element says: with cells 3 widths apart, 218 senders with a write every 6 pulse lengths, and even then 0 to 2 cells hit in 4000 writes (3 over the three sets); 98 senders do not reach it at any spacing tried. With cells 4 widths apart (the check, one set) 98 senders reach it with a write every 6 (none hit) and nearly every 4 (3 of 1728 in 4000 writes), at the price of 2.4 times fewer cells.

Second run, its prediction written before it (in the code): with an order rule — no write to the same cell or a cell within 3.5 widths of those written in the 2 slots before it, the offending writes drawn again — no target of 4000 is lost every 4 or every 3, 98 or 218 senders, in any set; the weakest over 0.4 (0.40 to 0.45 for 98 senders every 3, over 0.45 otherwise); the cells hit change by less than a fifth.

| senders | a write every | targets lost, of 4000: first run → with the rule | weakest target: with the rule | cells hit: first run → with the rule | written cells hit again, with the rule |
|---|---|---|---|---|---|
| 98 | 4 | 2, 1, 1 → 0, 0, 0 | 0.440, 0.459, 0.432 | 64, 69, 63 → 63, 70, 64 | 17, 27, 20 |
| 98 | 3 | 0, 0, 2 → 1, 0, 0 | 0.396, 0.431, 0.405 | 164, 224, 164 → 166, 219, 161 | 56, 81, 58 |
| 218 | 4 | 3, 0, 0 → 0, 0, 0 | 0.465, 0.478, 0.495 | 4, 7, 6 → 3, 7, 6 | 1, 1, 3 |
| 218 | 3 | 0, 0, 2 → 0, 0, 0 | 0.484, 0.459, 0.461 | 23, 11, 18 → 20, 11, 18 | 6, 2, 7 |

**Mostly holds.** The rule removes every loss that the next write caused: none lost with 218 senders in 24 000 writes, none with 98 senders every 4 in 12 000. One target of 12 000 was still lost with 98 senders every 3 (0.396 in the first set; "none" was predicted, and a weakest of 0.40 to 0.45), and with 98 senders every 4 two sets' weakest were 0.432 and 0.440, not over 0.45 as predicted. The cause, found the same way (part `lost` with the rule, 98 senders): that target (write 229) had no other write within 6 widths near its moment, and the rest of the stream took 0.269 off, 4.1 times the spread of that part (0.065), the background edge that H131 found at a write every 3; all 8 targets under 0.45 with the rule were lowered by the rest alone (−0.21 to −0.27), none by a near write. The cells hit change by one to five cells, under a fifth in every case but 4 → 3 (one cell) with 218 senders every 4: the order rule does nothing for the next cells, as foretold. So the order of writes is a free cure for lost targets, and the next cells' hits are the price that stays: they belong to the spacing of 3 widths and to the number of senders, not to the order.

Not tried, and so not claimed: grains (the threshold element of H131 stands in for them; H156 found grains turn a little less than the ideal threshold at the spot's edge); cells 2 widths apart as a lattice (only random places at 2 widths, which pass 0.4 freely), and cells 4 widths apart beyond the check's one set; writes that carry the bit in the pulses' sign; echoes from the faces (the "residue" asked about cannot arise in this model without them, since every pulse leaves the block); more than 4000 writes or a block with more cells; reading.

## H172. The block's heat as one field

*Statement:* H161 took the block's own heat as the least noise in the listening. Each standing wave holds kT, which gives at one point the strain noise kT·ω²/(2π²·C·c³) a unit of frequency. H161 then took that noise as independent from listener to listener, so that N listeners stand √N more. H163 found √N from 98 to 2402 listeners, but with that independence put in, and H166's "ways out" multiplied that √N with the best linear listener of H162's check. But the heat is one field, and two listeners closer than a wavelength feel much of the same heat. Here the heat is built as one field: the sum over the block's standing waves, each holding kT, with H161's count of them.

Which face. H161's count is the count for a point inside the block: it used no face (its caution: the strain is nil at a free face and twice at a held one). That choice is kept here. It also matches the model's answer, which reaches each listener with no reflection. By the image identity, the sum over a box's standing waves equals the sum over mirror images of the field of an unbounded block. For a point inside, only the direct term is left. So the heat at two listeners a distance d apart shares the part sin(kd)/(kd) of its power at the frequency ω, with k = ω/c. That holds in every quantity a listener measures: the sound as it comes (strain, pressure, velocity) and the sound summed once (displacement, H164). Over time, the heat at one listener is flat in the sound summed once, up to the sensor's band, which is cut at the sampling (a sample every half time unit, as in H160 and H161). Each listener's record is taken at the exact delay from the cell. H160 rounded the delay to the record's grid, which changes nothing while the noise is independent.

The setting. The q a clump needs for 1 % (and 0.1 %) misread, for Terfenol-D at B_k = 0.1, 0.03 and 0.01 T (H161's values; 300 K). One read at the strength 0.2 or 0.3 on a quiet block: one grain of hold 1, with H123's pulse laid as H160's code laid it, so that H160's tops come back. The listener is told everything but the cell's own bit (H160's floor, which two rounds reach). Three ways:
- (a) H161's rule: the heat independent between listeners. Both as H161 and H163 had it, q = 1.04·√(98/N), and worked out here for each cell's own distances.
- (b) The true covariance with H160's fit. The records are added at their delays, and the cell's answer is fitted with a level and a slope, listening summed twice (as H161 did) and as it comes.
- (c) The true covariance with the best linear listener that uses it: least squares weighted by the whole covariance, over all listeners and all times. This is the matched filter, worked out frequency by frequency, with the whole answer heard and no level or slope fitted. A sensor floor of 0.001 and 0.07 of the heat in power is added. The 0.07 is the optical SWED's 0.26 of the heat in amplitude (H164). The same listener with independent heat is given for comparison.

Listeners: H163's lattices on the faces (n × n × n, n = 5, 7, 14, 21: 98, 218, 1016 and 2402 listeners), and 980 scattered at random over the faces (two draws). Cells: 27 on a 3 × 3 × 3 lattice 14 widths apart about the middle, where H159's cells lie. The effective number of independent listeners is N times the square of q(independent) over q(true), for the same listeners and the same listener. And a dense patch: 32 × 32 = 1024 listeners on one face, 0.5, 1, 2 and 3 widths apart.

Predictions, written before the run:
1. **Checks.**
   - The standing waves of a small held cube, summed one by one, equal the image sum to 10⁻⁶ of the one-point figure.
   - Inside the block, the single term gives H161's one-point figure within 0.1 %. On a held face it gives twice that, at an edge four times.
   - The frequency route for (b) agrees with an exact route over time within 0.5 %, and plane waves agree with the matrix within 1 %.
   - With independent heat and 98 listeners, my quiet-block q is within 5 % of H161's 1.04.
2. **The heat at two points.** At zero lag, as it comes, with the band to 2π, the shared part is under 0.05 in size beyond 1 width. Summed once, it is under 0.01 at every lag beyond 1 width, but it lasts over all lags under d/c.
3. **H160's fit summed twice, strength 0.2, 1 %.**
   - With 98 listeners the true covariance raises q by under 2 %.
   - With 2402 it raises q by 5 to 40 %: the fit weighs low frequencies, where the displacement heat is shared over 5 widths and more. That is an effective 1200 to 2200 listeners, and a gain from 98 to 2402 of 3.5 to 4.7, not 4.95.
   - The guess I was handed (a gain well under 4.95, perhaps 2) I expected refuted: 2402 listeners lie 5 widths apart, two to five of the answer's wavelengths.
4. **The fit as it comes.** The correlation costs less than summed twice at every count, under 10 % at 2402.
5. **The best listener with the true covariance at 2402.**
   - Its q is 0.55 to 0.75 of the fit summed twice with independent heat.
   - Its own cost from the correlation is under 10 %, either sign possible.
   - The floor 0.001 against 0.07 changes it by under 5 %, beyond the 0.07's own 3.4 %.
6. **Strength 0.3.** The costs are within 5 % of those at 0.2.
7. **980 scattered listeners.** Their q is within 5 % of the lattice of 1016 times √(1016/980), in (b) and (c).
8. **The dense patch.**
   - The fit summed twice is worth 0.4 to 0.85 of 1024 at 2 widths apart, 0.15 to 0.5 at 1, and 0.05 to 0.2 at 0.5.
   - The best listener with the floor 0.07 has at least 1.5 times the fit's effective number at 0.5 and 1 width, and more with 0.001.
9. **For H166.** Terfenol-D 0.1 T, 2402 listeners, the best listener: q 0.11 to 0.18 for 1 %, and 0.035 to 0.06 at 0.01 T. Against the ceiling q = 0.0426·(4π/3)·r³:
   - by the point law, the 0.1 T grain fits (r 0.85 to 1.0);
   - with H168's shrinking answer it is short, or at the edge;
   - 0.01 T fits either way.

*Test:* `python3 -c "import hypotheses as h; h.heat_as_one_field(part=P, ...)"` in analyzer/. The runs:
- part `checks`;
- part `main` with sides (5, 7, 14) and 980 scattered listeners (draws 172 and 17);
- part `main` with sides (21,);
- part `patch`;
- part `window`, added after the main runs (below): first on two patches; then, after an independent check, with `wsets=(("cube", 20.0, 5.0),)`, `wwins=((-30.0, 40.0), (-100.0, 150.0))`, `dT=4.0` and three places of the cell (`wshift`).

An independent check (its own code) reproduced the one-point heat, the independent q, the fit's figures at every count and in the patch, and the best listener with endless records (worth 3091 and 4691 against 3105 and 4771, on a coarser frequency grid).

All ran on Modal, 3 to 8 minutes each. The frequency step is 0.001 for the fit and 0.002 for the best listener, up to ω = 2.5 and 1.6. The answer has 2·10⁻⁶ of its power above 1.6, and 7·10⁻⁸ below 0.002.

*Result:* the checks.

A held cube of side 10 widths, with each standing wave's power weighted exp(−(ω/ω₀)²) and 1 367 631 standing waves. Its strain covariance over H161's one-point figure (the bulk count, same band), taken by the standing waves one by one, by the images, and by the single term:

| points | lag 0 | lag 5 | lag 10 |
|---|---|---|---|
| inside, one point | 1.000000 / 1.000000 / 1.000000 | −0.333691 (all three) | −0.000969 (all three) |
| inside, 0.5 widths apart | 0.084805 (all three) | 0.000052 | −0.042402 |
| on a face, one point | 2.000000 / 2.000000 / 1.000000 | −0.667382 / −0.667382 / −0.333691 | |
| on a face, 0.5 apart along it | 0.169610 / 0.169610 / 0.084805 | | |
| on an edge; at a corner | 4.000000; 8.000000 (waves and images); 1 (single term) | | |

So the sum over the standing waves is the image sum to every digit printed. For a point inside, it is the single term of an unbounded block with H161's count. On a held face it is twice that, along the face as well as at one point.

The heat at two points in the unbounded block. The share of the one-point power, at zero lag and at its largest over the lags:

| d (widths) | 0.5 | 1 | 2 | 5 | 25 |
|---|---|---|---|---|---|
| summed once (displacement), band to 2π | 0.049; 0.055 | 0.025; 0.027 | 0.012; 0.014 | 0.0050; 0.0054 | 0.0010; 0.0011 |
| summed once, band to 1 | 0.31; 0.33 | 0.17; 0.17 | 0.077; 0.085 | 0.031; 0.034 | 0.0063; 0.0068 |
| as it comes (strain), band to 2π | −0.003; 0.021 | −0.0008; 0.011 | −0.0002; 0.005 | 0.0000; −0.002 | 0.0000; 0.0004 |
| as it comes, band to 1 | −0.057; −0.154 | 0.024; 0.061 | −0.003; −0.032 | −0.001; 0.013 | 0.0000; −0.003 |

In displacement the shared part is a step: the same small amount at every lag shorter than d/c, falling as 1/d. In strain it sits at the lag d/c, when a wave front passes from one listener to the other.

The other checks:
- **The fit's share-error variance over the independent** (centre cell and a corner cell of the 27, both ways of listening). By frequency (steps 0.001, 0.002, 0.004) against the exact time route (pair by pair and lag by lag, with sine integrals): 1.00048 against 1.00048 (98 listeners); 1.00568 against 1.00568 (218); 1.07801 and 1.11078 against 1.07801 and 1.11078 (1016). The step 0.004 is off by up to 1.3 %.
- **Plane waves.** The focused heat by plane waves from 1 to 4 million directions equals the matrix to five digits (98 and 218 listeners, ω = 0.05, 0.1, 0.2).
- **My independent q, 98 listeners:** 1.008 (H161: 1.04 for two rounds in streams; H162's check: 0.989 with a smooth pulse).
- **A sample every quarter time unit** instead of every half (218 listeners): within 0.2 % for the fit summed twice, 0.7 % as it comes.
- **The band cut at 1.5:** the fit summed twice unchanged, as it comes 0.5 % lower.

Strength 0.2, 1 % misread, Terfenol-D 0.1 T, quiet block, the listener told everything else (in brackets the effective number of independent listeners):

| listeners | H161's rule | (a) independent | (b) fit summed twice | (b) fit as it comes (independent; true) | (c) best, floor 0.07 (independent; true) | (c) best, floor 0.001, true |
|---|---|---|---|---|---|---|
| 98 | 1.040 | 1.008 | 1.008 (98) | 1.122; 1.122 (98) | 0.678; 0.676 (99) | 0.653 (99) |
| 218 | 0.697 | 0.668 | 0.669 (217) | 0.744; 0.744 (218) | 0.450; 0.446 (222) | 0.429 (224) |
| 1016 | 0.323 | 0.307 | 0.322 (924) | 0.342; 0.342 (1016) | 0.207; 0.197 (1121) | 0.179 (1278) |
| 980 scattered, two draws | 0.329 | 0.314, 0.313 | 0.371, 0.365 (703, 720) | 0.349 to 0.351 (974, 975) | 0.212; 0.206, 0.204 (1038, 1050) | 0.195, 0.193 |
| 2402 | 0.210 | 0.200 | 0.236 (1717) | 0.222; 0.222 (2404) | 0.135; 0.118 (3105) | 0.092 (4771) |

From 98 to 2402 the q needed falls by these factors:
- (a): 5.05, which is √(2402/98) = 4.95 times 1.02 because the listeners lie a little nearer on average (H163);
- (b) summed twice: 4.27;
- (b) as it comes: 5.05;
- (c) floor 0.07: 5.71;
- (c) floor 0.001: 7.07.

For 0.1 % misread at 2402: (a) 0.265, (b) summed twice 0.314, (c) floor 0.07 0.157. At 0.03 T and 0.01 T every q is 0.548 and 0.316 times these.

The window and the band (2402 listeners):
- The fit summed twice on the window −20 to 30 costs 8 %. On −30 to 70 it costs 35 % (0.293 against 0.216). A longer window lets in more of the slow, shared heat.
- The band cut at 1.5 changes nothing.
- The answer cut to H159's window, with the heat still taken over endless records: 0.119 against 0.118. This does not test finite records (below).

At the strength 0.3, the same counts:

| | 98 | 218 | 1016 | 2402 |
|---|---|---|---|---|
| (a) independent | 0.398 | 0.264 | 0.121 | 0.0788 |
| (b) fit summed twice, true covariance | 0.398 | 0.264 | 0.127 | 0.0925 (1744) |
| (b) fit as it comes, true covariance (independent the same) | 0.287 | 0.190 | 0.087 | 0.0567 (2402) |
| (c) best, floor 0.07: independent; true | 0.213; 0.212 | 0.141; 0.141 | 0.065; 0.063 | 0.042; 0.039 (2751) |
| (c) best, floor 0.001, true | 0.205 | 0.135 | 0.059 | 0.034 (3540) |

The focused heat over N, at frequencies across the band (2402 listeners, mean over the cells). It is the heat the fit hears after adding the records at their delays:

| ω | 0.02 | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|---|---|
| focused heat over N | 8.56 | 1.31 | 1.08 | 0.89 | 0.97 | 0.99 | 1.00 |
| best listener's gain over independent (floor 0.07) | 1.09 | 2.89 | 1.79 | 1.43 | 1.13 | 1.07 | 1.02 |

The dense patch: 1024 listeners on one face, strength 0.2, effective number (q with independent heat, then q true, for 0.1 T):

| apart (widths) | fit summed twice | fit as it comes | best, floor 0.07 | best, floor 0.001 |
|---|---|---|---|---|
| 0.5 | 17 (0.275; 2.148) | 891 (0.306; 0.328) | 355 (0.190; 0.323) | 374 |
| 1 | 60 (0.279; 1.151) | 1098 (0.311; 0.300) | 857 (0.193; 0.211) | 906 |
| 2 | 217 (0.296; 0.641) | 1034 | 1300 (0.204; 0.181) | 1367 |
| 3 | 422 (0.320; 0.499) | 1027 | 1275 (0.220; 0.197) | 1326 |

*A finding not foretold, and its check.* The best listener does better with the true covariance than with independent heat: worth 3105 listeners of 2402 (4771 with the floor 0.001), and 1300 of 1024 in the patch 2 widths apart. That was not foretold, and its cause was looked for before it was explained. The best listener is worked out with endless records, which might be the fault. So it was worked again, after the main runs, by another route:
- least squares over time with the whole covariance matrix, listener by listener and sample by sample;
- records of finite length (a sample every 2 time units, the band to π/2);
- a patch of 225 listeners on one face (15 × 15) and the centre cell.

| patch of 225, floor 0.001 (0.07) | endless records | records 70 time units long | 120 | 160 |
|---|---|---|---|---|
| 2 widths apart: effective number | 332 (311) | 307 (293) | 318 (301) | 322 (304) |
| 1 width apart | 225 (206) | 217 (203) | 220 (204) | 222 (205) |

So the gain is not a fault of the frequency route. But it is a gain for long records, and how long depends on where in frequency it lies.

On one face with listeners 2 widths apart, the gain survives records of 70 time units, because it lies near ω = 0.2. On closed sets 5 widths apart, as on the 2402 lattice, it does not. An independent check found 602 listeners on a closed block of side 50 worth 1159 (floor 0.001) and 763 (0.07) with endless records, and 612 and 611 with records 70 time units long. On a block of side 20 (98 listeners), records of 700 time units gave 121 of the endless 161.

I repeated the block of side 20 myself (a sample every 4 time units, the band to π/4), with the cell at three places:

| cell | endless records, floor 0.001 (0.07) | records 70 time units long | 250 |
|---|---|---|---|
| at the cube's centre | 228 (133) | 101 (100) | 119 (115) |
| centre + (1.3, −0.9, 0.7) | 188 to 196 (122) | 100 (100) | 112 (110) |
| centre + (3, 2, 1), the independent check's | 159 (116) | 100 (99) | 108 (106) |

These agree with the check: 161 (116), 100 (99) and 108 (106). The figures at the small floor move with the frequency step (188 against 196). The exact centre gains most, where the faces are placed symmetrically about the cell.

On the 2402 lattice the gain lies at ω = 0.03 to 0.15 (table above). That is below what a 70-unit record resolves (2π/70 = 0.09). So the gain at 2402 belongs to records that last about as long as the heat takes to cross the block, some 1000 time units. The 2402 lattice itself was not worked with finite records (it would take 43 000 unknowns or more). From the smaller closed sets (worth 1.00 to 1.02·N with H159's window), records as long as H159's window should leave it worth about N. Then q is that of the best listener with independent heat: 0.133 to 0.136 for Terfenol-D 0.1 T at the floor 0.07 (0.135 with endless heat records, 0.1355 with the answer cut to the window).

More from the independent check:
- **The floor.** At 2402 the best listener with endless records is worth 7666, 6269, 4691, 3634, 3091, 2905 and 2745 at the floors 10⁻⁶, 10⁻⁴, 10⁻³, 0.01, 0.07, 0.15 and 0.3. At the small floors the gain rests on near-null directions of the heat matrix: below ω ≈ 0.063 the listeners are closer than half a wavelength, and the closed surface adds resonances of its own. Those figures shift with the frequency grid (at 10⁻⁶, q 0.0729 against 0.0782 on a grid twice as coarse).
- **The covariance known only roughly.** This costs little at the floor 0.07: speed 0.3 % off gives worth 3029, positions 0.1 width off give 3078, both heat and signal jittered give 3005 to 3009. At the floor 0.001 it costs much more: 3385 and 4176 against 4691.
- **Damping**, with the quality Q of the block's sound. At Q 1000 and 300 the floor-0.07 gain stays (3060, 3017). The small-floor gain shrinks (from 4691 to 3487 and 3253 at 0.001). Damping also raises the q with independent heat itself, from 0.130 to 0.140 at Q 1000 and 0.163 at Q 300, through the answer's loss over 64 widths. The thread's model has no loss, and Terfenol-D's Q is low (from memory, not checked).
- **One face open** (1961 listeners): worth 1.23·N at the floor 0.07, against 1.29·N closed, and 1.54·N against 3.2·N at 10⁻⁶.

Read after the run, not tested. At the floor 0.07 the gain is mostly directional. The heat comes from all sides, the answer from one, and listeners closer than about a wavelength can be combined into directional listeners: a pair taken as a difference hears a wave along the pair's line up to three times better, against heat from all sides. The part that grows as the floor falls is different: the listener predicts the heat on one face from its passage through the others earlier, the closed surface lying around a heat field with no sources inside. That part needs both the long records and a nearly lossless block. In the patch 1 width apart the floor 0.07 already turns the gain into a loss.

**(1) holds.** The standing waves equal the images to six digits. Inside the block, on a held face, at an edge and at a corner they give 1, 2, 4 and 8 times H161's figure. The frequency route agrees with the time route to five digits at the steps used. Plane waves agree with the matrix to five digits. My independent q at 98 is 1.008, 3 % under H161's 1.04.

**(2) holds as it comes and is refuted summed once.** As it comes, the shared part at zero lag is −0.0008 at 1 width. Summed once it is 0.025 at 1 width and 0.012 at 2, and falls under 0.01 only from about 2.5 widths. It does last over every lag under d/c.

**(3) holds.** With 98 listeners the cost is 0.01 %. With 2402 it is 18 % (worth 1717 listeners), and the gain from 98 to 2402 is 4.27. The guess handed to the test, a gain of about 2, is refuted for every listener tried: 4.27 for H160's fit summed twice, 5.05 as it comes, 5.71 for the best listener.

**(4) holds.** As it comes, the correlation costs nothing at any count (0.9996 to 1.0000), against 18 % summed twice.

**(5) holds for the q and is refuted for the cost and the floor.** With the floor 0.07 the best listener needs 0.593 of the fit summed twice with independent heat (0.118 against 0.200). But the correlation does not cost; it helps, by 12 % in q with the floor 0.07 and 29 % with 0.001. And the floor matters: 0.118 against 0.092. All of this is with endless records. With records as long as H159's window, closed sets 5 widths apart show no gain (1.00 to 1.02·N, in the independent check and in mine).

**(6) holds for the fit and narrowly misses for the best listener.** The fit summed twice costs 17.4 % at 0.3 against 18.3 % at 0.2. The best listener gains 7 % against 12 %.

**(7) holds for the best listener and for the fit as it comes, and is refuted for the fit summed twice.** Scattered listeners give 0.204 to 0.206 against the lattice's 0.201 (within 2.5 %). But summed twice they give 0.365 to 0.371 against 0.328 (11 to 13 % more): random placing puts some listeners close together. An independent check with two other draws found 699 and 689.

**(8) holds in direction and is refuted in size.** In the dense patch the fit summed twice loses far more than foretold: worth 17, 60 and 217 of 1024 at 0.5, 1 and 2 widths apart (foretold 50 to 200, 150 to 500, 400 to 850). The best listener has 21 and 14 times the fit's effective number at 0.5 and 1 width, and more with the floor 0.001. Not foretold: the fit as it comes hardly loses even at 0.5 widths apart (worth 891).

**(9) holds, for endless records and for records as long as H159's window.** With 2402 listeners, the best listener (floor 0.07) and endless records, Terfenol-D 0.1 T needs q = 0.118 and 0.01 T needs 0.037 (0.03 T: 0.065). By the point law that is a ball of radius 0.87, 0.71 and 0.59 widths. With H168's shrinking answer it is about 1.19, 0.88 and 0.69 widths. H166's ceiling at r = 1.25 is q = 0.35 by the point law and 0.129 with the shrinking answer. For endless records, the 0.1 T grain just fits, and only in cells 4 widths apart; the softer grains fit with room. With the floor 0.001: 0.092 and 0.029 (radius about 1.05 for 0.1 T with the shrinking answer).

With records as long as H159's window, the best listener is worth about N. The q is then 0.133 to 0.136 for 0.1 T, 0.073 to 0.074 for 0.03 T, and 0.042 to 0.043 for 0.01 T. By the point law that is a ball of radius 0.91, 0.74 and 0.62 widths. With H168's shrinking answer (its kept share, straight lines between 1, 1.25 and 1.5 widths, as H166 used it) it is about 1.27 to 1.29, 0.93 and 0.73 widths. So the 0.1 T grain is just over H166's ceiling, 3 to 5 % short in q at r = 1.25, and the softer grains fit.

**What this does to H161, H163 and H166.** H161's independence is not right for the listener it was used with. With H160's fit summed twice, 2402 listeners on the faces are worth 1717. That is not because neighbours 5 widths apart share their heat at the answer's frequencies (as it comes they share none). It is because that fit leans on the slow part of the answer, where displacement heat is shared over many widths. For the same reason, scattered listeners (some close) are worth only 703 to 720 of 980. H163's √N was an identity of its model, and the field breaks it for that fit by 18 % in q at 2402.

For the best listener with endless records, independence understates the gain. With the true covariance it needs 0.118 at 2402 (floor 0.07), where H166's arithmetic carried 1.04 × 0.67 × 0.20 = 0.14. That holds on three conditions:
- records about as long as the heat takes to cross the block (some 1000 time units);
- sensors near the heat's floor;
- a block with almost no loss.

Knowing the covariance only roughly costs little at the floor 0.07 (speed 0.3 % off: worth 3029; positions 0.1 width off: 3078; an independent check). At the floor 0.001 it costs much more (3385 and 4176 against 4691).

With records as long as H159's window, the best listener is worth about N. It needs q of about 0.13 to 0.135, within 5 to 7 % of what H166 carried.

Guessed ahead, the user's case of listeners closer than half a wavelength is real: a patch 0.5 widths apart loses a factor 60 in variance with H160's fit summed twice. But it is not the case of 2402 listeners on the faces, and the best listener keeps most of it even there (355 of 1024).

For H166's "best listener and 2402 listeners":
- **Records as long as H159's window:** the factor on H161's q is 0.128 to 0.131 (0.133 to 0.136 over 1.04), against H166's 0.135. With the shrinking answer that is a radius of about 1.27 widths for Terfenol-D 0.1 T, 0.93 for 0.03 T and 0.73 for 0.01 T, against H166's 1.3, 0.97 and 0.75. H166's arithmetic was about right for any practical record.
- **Endless records,** with the three conditions above: the factor is 0.114, and the radii are 1.19, 0.88 and 0.69.

Not tested, and so not claimed:
- **Faces.** A held face, where the heat doubles along the face (shown above for the covariance) and the answer doubles too. To first order that lowers every q by √2 and leaves the correlation along a face as it is; edges were not done here. An independent estimate with a damped image sum on a small block found that held faces lower the effective number by about 7 %. A free face, where the strain is nil. The three kinds of wave of a real solid (one scalar wave here).
- **The reading.** Streams and two rounds: the reading is of a quiet block, and q here is 3 % under H161's stream figure at 98 listeners. A clump instead of one grain.
- **The listeners.** Listeners off the faces. Counts above 2402 on the faces; the patch shows where sharing begins. Sensors that average over a face (H164).
- **The best listener.** It knows the heat's covariance and the answer exactly, and its records are taken at exact delays. How well it must know them is not tried (H165 for the speed of sound).
- **The directional reading** of the best listener's gain was not tested.
- **The 2402 lattice with finite records.** Inferred from smaller closed sets, not computed. Nor whether records of some 1000 time units can be had in a stream of reads.
- **The patch's best-listener figures** (355, 857, 1300, 1275) are not checked independently.

## H173. A cold block with the materials' own numbers (an estimate from looked-up figures)

*Statement:* H161 found that the q a clump needs over the block's heat goes as √T at fixed material, and H166 counted a block at 77 K as a factor √(77/300) = 0.507 in q. That is 0.797 in the radius of a loose-grain ball, and 0.685 with H168's shrinking answer. Every material number was held fixed. Here the numbers at 300, 77 and 4 K were looked up (5 Dec 2026) and put through the repo's own formulas:
- H161's q for 1 % misread at the reading strength 0.2, with 98 listeners;
- H166's ceiling κ·f_max, with f_max = 0.02·4π·B_k/M_s, capped at 0.5;
- the radius of a loose-grain ball with q = ceiling·(4π/3)·r³, by the point law and with H168's shrinking answer;
- H130's write condition. The stress where the pulses meet, 0.667·K/(1.5λ) with K = B_k·M_s/(2μ₀), is set against the tensile strength (the pulses pull as hard as they push, H124) and against the largest stress the repo has assumed, 120 MPa (H130).

The 300 K values are H130's. The low temperatures enter as ratios to 300 K, taken from these sources:
- **Galfenol: magnetostriction, magnetisation, modulus.** Restorff et al., J. Appl. Phys. 111, 023905 (2012), Table III, quenched crystals at room temperature and 77 K:
  - Fe81.8Ga18.2: (3/2)λ₁₀₀ 332 → 375 parts in a million, M_s 1.62 → 1.67 T, c′ 21.25 → 21.9 GPa;
  - Fe79.4Ga20.6: 370 → 402, 1.53 → 1.58 T, 16.9 → 18.3 GPa;
  - and the five other quenched 18 to 21 % Ga crystals of the same table with 77 K data (an independent check pointed to them): λ ratios 1.071 to 1.218, M_s ratios 1.031 to 1.037, c′ ratios 1.028 to 1.083.
- **Galfenol at 4 K.** Clark et al., Materials Transactions 43, 881 (2002): quenched Fe0.81Ga0.19 is about 400 at room temperature and "> 420" at −269 °C, and the magnetisation falls "only a few percent" between −268 °C and 27 °C.
- **Galfenol's crystal anisotropy.** Rafique, M.S. thesis, Univ. of Maryland (2003), Table 2: Fe-18Ga has K1 = 3.49·10⁴ J/m³ and M_s 1406 emu/cc at room temperature, which is a hold of 2K1/M = 0.050 T. At 20 % Ga K1 is about zero. The rise on cooling is taken as M(T)¹⁰. That exponent is from memory. Clark et al., J. Appl. Phys. 97, 10M316 (2005), whose abstract alone was read, say Fe83.4Ga16.6's K1 follows a power law in M closely.
- **Galfenol's strength.** Fe-17Ga crystals at room temperature reach 515 MPa in tension ([100] axis, broken after 2 % elongation) and 580 MPa ([110] axis, unbroken at 1.6 %, yielding from 450 MPa) (Kellogg et al., Acta Mater. 52, 5043, 2004).
- **Terfenol-D's magnetostriction at low temperature.** US patent 6,451,131 B1: Tb0.27Dy0.73Fe2 "exhibits a saturation magnetostriction of less than 200 ppm at 77K and 800 ppm at 4.2K", and its magnetostriction "decreases rapidly below 250K". The patent's figures, read by an independent check:
  - Fig. 2 (77 K) is under 300 psi (2.1 MPa) with fields to about 11 kOe, and Tb0.27Dy0.73 stays under about 200 ppm over the whole sweep;
  - Fig. 3 (4.2 K) is under 1300 psi (9 MPa), and no composition gives strain below about 2 to 3 kOe;
  - Fig. 1 (Tb0.3Dy0.7Fe1.95) shows (3/2)λ₁₁₁ at 220 K of about 400 ppm at 3 kOe and 1800 at 10 kOe.
  
  So the 200 ppm at 77 K is a rod strain limited by the field, not an intrinsic λ.
- **A Tb-richer alloy made for the cold.** The same patent's Tb0.45Dy0.55Fe1.9 has at least about 1000 ppm from below 250 K to 293 K (claim 1) and "at least 2000 ppm at 4.2K and 77K" (claim 3). Its Fig. 4, under 9 MPa, shows the strain at 77 K rising from about 500 Oe as at 293 K, reaching about 2000 ppm at 5 kOe and 2400 at 11 kOe. At 4.2 K it starts only at about 2.5 kOe. The maker's curves (ETREMA, on tdvib.com) show the same shift with Tb content: Tb0.4Dy0.6Fe1.9 peaks near −145 °C at about 2190 ppm and keeps about 900 at −200 °C.
- **Terfenol-D's easy axis.** It is ⟨100⟩ at 4.2 K and ⟨111⟩ at room temperature (Oderno et al., MRS Proc. 475, 181, 1997, abstract). At room temperature λ₁₀₀ = 90·10⁻⁶ against λ₁₁₁ = 1600·10⁻⁶ (Dapino 2002, Table 2), so in the cold the hold couples to strain through the small λ₁₀₀.
- **Terfenol-D at room temperature.** K1 = −40 to −60 kJ/m³ and M_s 0.92 to 0.97 T (Thoelke, Ames Laboratory IS-T 1538, 1993). Density 9250 kg/m³. Tensile strength 28 MPa and compressive 700 MPa (Quantum Control Works' pages, citing the Handbook of Giant Magnetostrictive Materials); the maker's table (ETREMA, on tdvib.com) gives 28 to 40 MPa and 300 to 880 MPa. At 40 MPa the writable hold at 77 K is 18 kJ/m³.
- **Not found for Terfenol-D in any source that could be read:** K1, M_s and the speed of sound at 77 K and at 4 K.
  - An estimate of K1 at 0 K from first-principles constants (Patrick, Marchant and Staunton, arXiv:2007.15266, Table I, computed): TbFe2 −29.2 MJ/m³, DyFe2 +39.0, mixed by their single-ion rule +20.6 at x = 0.73.
  - Scaled by TbFe2's measured −12 MJ/m³ (Mougin et al. 2000, as quoted in arXiv:1812.01512, temperature not stated) that is about +8.5 MJ/m³.
  - A measured order of magnitude: Clark, Abbundi and Gillmor (IEEE Trans. Magn. 14, 542, 1978, abstract) give K1(0) ~ 5·10⁸ erg/cm³ (50 MJ/m³) for single crystals of TbFe2, DyFe2 and Tb0.27Dy0.73Fe2, from the fields needed for saturation. The computed DyFe2 constants that dominate the mix are less reliable than TbFe2's (the same paper's DyFe2 λ₁₀₀ is −780 ppm against −70 measured), so the 8.5 is a rough figure.
  - M_s is tried at 1.0 and 1.3 times its 300 K value (1.3 from memory). The speed of sound is held.
- **Ratios used:** Terfenol-D's magnetostriction at 0.2 of 300 K at 77 K (an upper bound; 0.1 also tried) and 0.8 at 4 K. Since the 77 K figure is limited by the field, these ratios stand for the coupling through λ₁₀₀, of which 0.1 is the closer. Galfenol's modulus moves as c′ does (a stand-in).

Predictions, written after the figures were fetched and before the code was first run, by hand. The needed volume goes as √(T·B_k)·M_s/(λ·ρ^½·c^2.5):
1. Check: at 300 K the code gives H161's q and H166's ceilings and radii within 1 %. With numbers held, 77 K gives 0.507 and 0.797.
2. Galfenol at 77 K:
   - q falls by 0.52 to 0.58;
   - the ceiling rises 1.15 to 1.25 times;
   - the point-law radius falls by 0.76 to 0.79;
   - the crystal's own hold rises about 1.3 times and stays under 0.1 T;
   - the write stress falls 5 to 12 %, far under the tensile strength;
   - at 4 K the figures are within 2 % of those at 77 K.
3. Terfenol-D as made for room temperature, at 77 K:
   - even with a hold of 0.1 T the radius grows 1.35 to 1.5 times and the write stress is at least 88 MPa, over three times the tensile strength;
   - the writable hold falls under 12.6 kJ/m³ (0.032 T), while the crystal's own anisotropy, no longer compensated, is estimated at MJ/m³: holds of 1 T and more, writes of 1 GPa and more;
   - so no way out. At 4 K the same holds, from the anisotropy alone.

*Test:* `python3 -c "import hypotheses as h; h.cold_block_materials()"` (arithmetic; k, μ₀ and the electron's gyromagnetic ratio from CODATA). A second run took f capped at 0.3, Terfenol-D's λ at 77 K as 0.1 of 300 K, and Galfenol's 300 K base from the sources (λ = 221·10⁻⁶ from (3/2)λ₁₀₀ = 332, M_s 1.62 T, c from E[100] = 65 GPa).

*Result:* the check and H166's assumption:

| material, B_k | q at 300 K | ceiling (per width³) | radius, point (shrinking) | 77 K, numbers held: factor on q; on the radius |
|---|---|---|---|---|
| Terfenol-D, 0.1 T | 1.040 | 0.0426 | 1.80 (4.04) | 0.507; 0.797 (0.685) |
| Terfenol-D, 0.03 T | 0.570 | 0.0426 | 1.47 (2.89) | 0.507; 0.797 (0.685) |
| Terfenol-D, 0.01 T | 0.329 | 0.0426 | 1.23 (2.13) | 0.507; 0.797 (0.681) |
| Galfenol, 0.1 T | 0.113 | 0.0019 | 2.43 (6.66) | 0.507; 0.797 (0.685) |
| Galfenol, 0.01 T | 0.036 | 0.0019 | 1.65 (3.51) | 0.507; 0.797 (0.685) |

Galfenol with its own numbers:

| alloy (grain) | T (K) | λ, M_s, modulus over 300 K | crystal's hold (T) | q | radius, point (shrinking) | factor on q; on the radius | write stress (MPa) |
|---|---|---|---|---|---|---|---|
| Fe-18Ga (0.1 T) | 300 | 1, 1, 1 | 0.050 | 0.113 | 2.43 (6.66) | 1; 1 | 120 |
| | 77 | 1.130, 1.031, 1.031 | 0.065 | 0.062 | 1.85 (4.25) | 0.551; 0.764 (0.638) | 110 |
| | 4 | 1.05 (or 1.13), 1.031, 1.031 | 0.065 | 0.013 | 1.16 (1.94) | 0.117; 0.478 (0.292) | 118 (110) |
| Fe-20.6Ga (0.01 T) | 77 | 1.086, 1.033, 1.083 | about 0 | 0.019 | 1.25 (2.21) | 0.523; 0.758 (0.630) | 11.4 |
| | 4 | the same | | 0.004 | 0.77 (0.98) | 0.119; 0.463 (0.278) | 11.4 |

With the sourced 300 K base and f capped at 0.3, the Galfenol factors are the same to the digit (0.764; 0.638), and the 300 K write stress is 130 MPa.

Over all seven quenched 18 to 21 % Ga crystals of Restorff's Table III with 77 K data, at 77 K (0.1 T grain; the radius factor is the same at 0.01 T):

| crystal | λ, M_s, c′ over 300 K | factor on q | factor on the radius, point (shrinking) | write stress (MPa) | radius factor with c′ held |
|---|---|---|---|---|---|
| Fe82.1Ga17.9, 800 °C | 1.218, 1.031, 1.028 | 0.595 | 0.746 (0.613) | 101.8 | 0.754 |
| Fe81.8Ga18.2, 1000 °C | 1.130, 1.031, 1.031 | 0.551 | 0.764 (0.638) | 109.8 | 0.773 |
| Fe81.4Ga18.6, 1000 °C | 1.122, 1.037, 1.034 | 0.543 | 0.766 (0.641) | 111.3 | 0.777 |
| Fe81Ga19, 1000 °C | 1.071, 1.031, 1.046 | 0.520 | 0.773 (0.651) | 115.9 | 0.787 |
| Fe79.4Ga20.6, 1000 °C | 1.081, 1.033, 1.083 | 0.520 | 0.759 (0.632) | 114.9 | 0.785 |
| Fe79.4Ga20.6, 800 °C (a) | 1.103, 1.033, 1.083 | 0.530 | 0.755 (0.625) | 112.7 | 0.780 |
| Fe79.4Ga20.6, 800 °C (b) | 1.086, 1.033, 1.083 | 0.523 | 0.758 (0.630) | 114.4 | 0.784 |

H166's row "all three ways" (the best listener and 2402 listeners, 0.135 on q, then the 77 K block), now with Galfenol's own 77 K numbers. Radius in widths, point law (shrinking answer):

| | own 77 K numbers | numbers held (H166) |
|---|---|---|
| Galfenol 0.1 T (Fe-18Ga) | 0.95 (1.38) | 0.99 (1.50) |
| Galfenol 0.01 T (Fe-20.6Ga) | 0.64 (0.76) | 0.68 (0.81) |

Terfenol-D with its own numbers. The factor on the radius is against 300 K at 0.1 T. In brackets M_s at 1.3 times:

| T (K) | λ over 300 K | hold B_k (T) | q | radius, point (shrinking) | factor on the radius, point (shrinking) | write stress (MPa) | over the tensile 28 MPa |
|---|---|---|---|---|---|---|---|
| 300 | 1 | 0.1 | 1.04 | 1.80 (4.04) | 1 | 17.7 | 0.63 |
| 77 | 0.2 | 0.1 | 0.105 (0.081) | 2.45 (6.78) | 1.36 (1.68); M_s 1.3: 1.49 (1.94) | 88.5 (115) | 3.2 (4.1) |
| 77 | 0.2 | 1 | 0.333 | 3.60 (12.9) | 2.00 (3.18) | 885 (1150) | 32 (41) |
| 77 | 0.2 | 10 | 1.05 | 9.06 (59.7) | 5.0 (14.8) | 8850 | 316 |
| 77 | 0.1 | 0.1 | 0.053 | 3.09 (9.96) | 1.72 (2.46) | 177 | 6.3 |
| 4 | 0.8 | 0.1 | 0.096 | 0.94 (1.36) | 0.52 (0.34) | 22.1 (28.8) | 0.79 (1.03) |
| 4 | 0.8 | 1 | 0.304 | 1.39 (2.62) | 0.77 (0.65) | 221 | 7.9 |

The largest hold whose write stays under 28 MPa:
- 63 kJ/m³ (0.16 T) at 300 K;
- 12.6 kJ/m³ (0.032 T, or 0.024 T with M_s 1.3 times) at 77 K; 6.3 kJ/m³ if λ is 0.1 (18.0 and 9.0 kJ/m³ at the maker's 40 MPa);
- 50 kJ/m³ (0.13 to 0.10 T) at 4 K.

Terfenol-D's room-temperature |K1| is 40 to 60 kJ/m³. The 0 K estimate of 8.5 MJ/m³ is a hold of 16 to 21 T and a write of 4.7 GPa. A tenth of that estimate still needs 1.9 GPa at 77 K, 67 times the tensile strength (`terfenol_cold_unwritable`). Clark 1978's measured 50 MJ/m³ is of the same order or larger.

The Tb-richer alloy made for 77 K (Tb0.45Dy0.55Fe1.9), as a computed row. It assumes a 0.1 T grain whose hold stays as soft as the patent's Fig. 4 suggests, with λ ratio = its 77 K strain over the 1000 ppm used at 300 K, and ρ and c held. **Not shown:** its M_s, speed of sound, strength and anisotropy at 77 K are unknown. The factor is against Terfenol-D at 300 K:

| λ over 300 K | M_s over 300 K | factor on q | factor on the radius, point (shrinking) | radius in widths, point (shrinking) | write stress (MPa) |
|---|---|---|---|---|---|
| 1.0 | 1.0 (1.3) | 0.507 (0.390) | 0.797 (0.685); M_s 1.3: 0.870 (0.793) | 1.43 (2.77); 1.57 (3.21) | 17.7 (23.0) |
| 1.5 (Fig. 4 at 1 to 2 kOe) | 1.0 (1.3) | 0.760 (0.585) | 0.696 (0.547); 0.760 (0.633) | 1.25 (2.21); 1.37 (2.56) | 11.8 (15.3) |
| 2.0 (claim 3) | 1.0 (1.3) | 1.013 (0.779) | 0.633 (0.466); 0.691 (0.540) | 1.14 (1.89); 1.24 (2.18) | 8.8 (11.5) |
| 2.4 (Fig. 4 at 11 kOe) | 1.0 (1.3) | 1.216 (0.935) | 0.595 (0.421); 0.650 (0.488) | 1.07 (1.70); 1.17 (1.97) | 7.4 (9.6) |

**(1) holds.** H161's q and H166's radii come back to the digit (Galfenol 0.01 T 1.65 against 1.66).

**(2) holds for Fe-18Ga and narrowly misses for Fe-20.6Ga's radius.**
- Fe-18Ga: q 0.551, ceiling 1.24 times, radius 0.764 (`galfenol_cold_radius`), crystal's hold 0.050 → 0.065 T, write 120 → 110 MPa, about 4 times under the 450 MPa yield.
- Over all seven crystals, as the check showed: λ rises 7 to 22 % (outside the 8 to 13 % foretold for the extremes), the radius factor is 0.746 to 0.773, and the writes are 102 to 116 MPa.
- Fe-20.6Ga: radius 0.758, just under the 0.76 to 0.79 foretold.
- **"At 4 K within 2 % of 77 K" was wrong as written.** The heat keeps falling as √T, so 4 K gives a radius of 0.47 to 0.48 of 300 K. The two sources' λ ratios also differ by 7 % (1.05 and 1.13, different crystals).

**(3) holds for the alloy made for room temperature, but for "1 T means 1 GPa".** A hold of 1 T means 0.88 GPa with M_s held, 1.15 GPa with 1.3 times. The prediction's "no way out" covered that alloy only. Taken as a claim about Terfenol-type alloys it is not supported: the Tb-richer cold alloy is not ruled out (below).

**The factor a 77 K block really gives in the needed radius:**
- **Galfenol: about 0.76.** By the point law it is 0.746 to 0.773 over the seven quenched 18 to 21 % Ga crystals of Restorff's Table III with 77 K data; with the shrinking answer 0.61 to 0.65. H166 assumed 0.797 (0.685), so Galfenol does a little better than assumed. Its magnetostriction grows 7 to 22 % on cooling (most crystals 7 to 13 %) and enters the ceiling squared but q needed only once (`needed_volume_scaling`). Its crystal's hold stays under the 0.1 T grain's, and the write gets 4 to 15 % easier.
- **Terfenol-D as made for room temperature (Tb0.27 to 0.3): none; the cold block is no way out for it.** A Tb-richer alloy made for 77 K is another matter (below).
  - Below about 250 to 280 K its easy axis turns from ⟨111⟩ to ⟨100⟩. The hold then couples to strain through λ₁₀₀ (90 ppm at room temperature, against λ₁₁₁ = 1600), and a rod at 77 K strains under a fifth of room temperature's even at 11 kOe.
  - That figure is limited by the field, not an intrinsic λ (at 220 K the same alloy gives 400 ppm at 3 kOe and 1800 at 10 kOe). So the λ ratios 0.2 and 0.1 used here stand for the coupling through λ₁₀₀, of which 0.1 is the closer.
  - A grain stays writable within the tensile strength only if its hold is under 12.6 kJ/m³. That is a third of the anisotropy Terfenol-D already has at room temperature, where its Tb/Dy ratio cancels most of it, and at 77 K that cancelling no longer holds.
  - Even if a 0.1 T hold could be kept, the needed radius would grow 1.36 to 1.49 times (1.7 to 1.9 if λ is a tenth), not shrink by 0.80, because q needed falls with λ while the ceiling falls with λ².
  - The patent's figures make this firmer than the estimate alone: Fig. 2 shows no strain beyond about 200 ppm up to about 11 kOe at 77 K.
  - At 4 K the magnetostriction partly returns (800 ppm), and a 0.1 T grain would be the best case of all (radius 0.52). But the patent's Fig. 3 rules it out: at 4.2 K no composition strains below about 2 to 3 kOe, so the hold is of tesla order. That is a reading of the curve; no K1 was measured. The estimated anisotropy (MJ/m³) says the same: unwritable by a factor of tens to a hundred.
- **A Tb-richer alloy made for 77 K (Tb0.45Dy0.55Fe1.9): 0.60 to 0.76 in the radius by the same arithmetic, but not shown.**
  - With 1.5 to 2.4 times the 1000 ppm and a hold as soft as Fig. 4 suggests, the point law gives 0.60 to 0.76 and the shrinking answer 0.42 to 0.63. Writes are 7 to 15 MPa, under 28 MPa.
  - That is better than H166 assumed and better than Galfenol.
  - Its M_s, speed of sound, strength and anisotropy at 77 K were not found, and at 4.2 K it is hard again (Fig. 3, Fig. 4). So it is a 77 K alloy, not a 4 K one.

So of H166's three ways out, the cold block stands for Galfenol, slightly better than counted. It falls for Terfenol-D as made for room temperature. H166's "all three ways" figure for Terfenol-D (radius about 0.9 at 0.1 T) needs the Tb-richer alloy, which this section does not test.

Galfenol 0.1 T with all three ways and its own 77 K numbers needs a radius of about 1.38 widths with the shrinking answer (1.50 with numbers held; 0.95 by the point law), still over 1. Galfenol 0.01 T needs about 0.76 (0.81).

A sideline seen in the run, not a prediction: the grain choices of H130 below the crystal's own hold. Galfenol of 0.01 T is under Fe-18Ga's own 0.05 T and needs an alloy near 20 % Ga, where K1 is about zero; its ratios were taken from Fe-20.6Ga for that reason. Terfenol-D grains of 0.03 and 0.01 T are under the 0.07 to 0.1 T of its room-temperature K1. That figure uses the field 4|K1|/(3M_s) for a ⟨111⟩ easy axis, which is from memory.

Not looked up and so not claimed:
- what liquid-nitrogen cooling does to the sensors' own noise (H164 only scales the heat's q at 77 K);
- Terfenol-D's K1, M_s, speed of sound and strength at 77 K and 4 K, for any composition. The conclusion for the room-temperature alloy needs only that its anisotropy at 77 K is not three times smaller than at room temperature, which the patent's curves show;
- Galfenol's strength and friction in the cold. H166's write limit halves at a friction of 0.05, and Galfenol's is a few hundredths (from memory);
- whether the rod strains of the patent and of the maker (grain-oriented rods under prestress) stand for a grain's (3/2)λ in H130's sense. The figures were read by eye from scanned plots, to about ±100 ppm and ±500 Oe;
- whether a strain wave at 0.5 to 2 GHz meets the same λ as these static figures. At 4 K ħω/kT is about 0.03 for the 0.1 T grain's answer, so the heat is still classical there (our arithmetic);
- the Tb-richer cold alloy beyond its strain curves: its row above is arithmetic on an assumed soft hold.

## H174. The measured gaps of real superconductors against 3.528, number by number

*Statement:* H73 found 2Δ(0)/kT_c = 2π/e^γ = 3.528 for weak attraction, rising when the attraction is strong (3.82 at λ = 1). H108 read the gap off each metal's critical field through the weak-attraction formula. It got 3.63, 3.32, 3.01, 3.37, 3.80, 3.63, 4.03, 4.00 for Al, Zn, Ga, Cd, In, Sn, Hg, Pb. That puts Zn, Cd and Ga below 3.53 and Hg and Pb above. H108 also left open which of two tables is right for gallium's field (51 or 58 gauss).

Here the gaps measured directly are compared with 3.528 and with that column, number by number. The main kind is tunnelling. Other kinds are kept apart: absorption of infrared and microwaves, ultrasound, heat capacity, heat flow, and the shape of the critical-field curve. V, Nb and Ta are added.

How the numbers were gathered:
- They were fetched as text on 5 Dec 2026: abstracts from the OpenAlex catalogue, two arXiv sources, and the HyperPhysics table of T_c.
- Kittel's Table 3 ("Energy gaps in superconductors, at T = 0") is a compilation that does not say by which method. It is the one source read from an image, a scan of the printed page.
- An independent check fetched every value again and found them right. It added four sources: Giaever and Megerle's films, a measured critical field of gallium, a measured T_c of niobium, and Granqvist and Claeson's disordered films. They are in the table below.
- Where a paper gives only the gap in meV, the ratio uses HyperPhysics' T_c (from Kittel). For Al and Nb, whose HyperPhysics T_c (1.140 and 9.50 K) differ from measured values (1.175 K, Biondi et al. 1964; 9.20 K, Leupold and Boorse 1964), both are shown.
- Where a paper gives a range along the crystal's axes, the middle of the range is used and the range is shown.

Predictions, written before the numbers were fetched (the expected values are from memory):
1. The weak-attraction metals (Al, Zn, Ga, Cd, In, Sn, and V and Ta) lie within 5 % of 3.528 by tunnelling, taking the mean of the sources for each metal.
2. Pb lies at 4.3 to 4.5 and Hg at 4.4 to 4.7 (from memory: 4.3 and 4.6); Nb at 3.7 to 3.9.
3. H108's column agrees with tunnelling within 10 % for the weak-attraction metals and is 7 to 15 % low for Pb and Hg.
4. Zn and Cd are measured below 3.53. Ga is measured near 3.5, so H108's 3.01 for Ga comes from the field of 51 gauss, and the other table's 58 gauss is the one that agrees with the gap.
5. Two tunnelling sources for one metal differ by at most 3 %. For metals whose gap differs along the crystal's axes (Zn, Ga, Cd, Sn) and for aluminium films the limit is 10 %.

*Test:* `python3 -c "import hypotheses as h; h.measured_gaps()"` (in analyzer/). It does no fetching: the fetched table is written into the function with each source. It recomputes H108's column from H108's own T_c, field, γ, atomic weight and density.

*Result:* H108's column comes back to two decimals (3.626, 3.316, 3.010, 3.369, 3.798, 3.634, 4.033, 4.001).

Tunnelling, source by source:

| metal | source | sample | 2Δ (meV) | 2Δ/kT_c | over 3.528 |
|---|---|---|---|---|---|
| Al | Chubov, Sov. J. Low Temp. Phys. 5, 273 (1979) | films, two junctions | – | 3.55, 3.53 (±0.04) | +0.3 % |
| Al | Wells, Jackson, Mitchell, Phys. Rev. B 1, 3636 (1970) | films; [111] 3.41, [100] 3.64 | – | 3.52 | −0.2 % |
| Al | Giaever and Megerle, Phys. Rev. 122, 1101 (1961) | films, film T_c not given | 0.32 ± 0.03 | 3.26 (T_c 1.140), 3.16 (1.175) | −7.7 % |
| Zn | Chubov 1979 | films | – | 3.53 ± 0.06 | +0.1 % |
| Ga | Fohn et al., arXiv:2409.05758 (2024) | α-Ga crystal, scanning tip | 0.326 | 3.50 ± 0.3 | −0.8 % |
| Ga | Keister, Straus, Gregory, J. Appl. Phys. 42, 642 (1971) | bulk crystals, flat faces 3.4–3.8 (round faces 2.9–3.5) | – | 3.6 (flat faces) | +2.0 % |
| Ga | Yoshihiro and Sasaki 1969–70, as quoted in the 2024 paper | bulk crystals, ±5 % by axis | 0.320 | 3.43 (T_c 1.083) | −2.8 % |
| In | Averill, Straus, Gregory, Appl. Phys. Lett. 20, 55 (1972) | bulk polycrystal | – | 3.58 | +1.5 % |
| In | Walmsley and Campbell, Can. J. Phys. 45, 1541 (1967) | thin films | – | 3.87 ± 0.08 | +9.7 % |
| In | Giaever and Megerle 1961 | films | 1.05 ± 0.03 | 3.58 | +1.5 % |
| Sn | Townsend and Sutton, Phys. Rev. 128, 591 (1962) | bulk | 1.15 ± 0.06 | 3.585 | +1.6 % |
| Sn | Walmsley and Campbell 1967 | thin films | – | 3.67 ± 0.07 | +4.0 % |
| Sn | Zavaritskii, Zh. Eksp. Teor. Fiz. 45, 1839 (1963) | bulk crystals, 2.7 to 4.3 by axis (T_c 3.73 K) | – | 3.5 (the middle of the extremes, not a mean given by the paper) | −0.8 % |
| Sn | Giaever and Megerle 1961 | films | 1.11 ± 0.03 | 3.46 | −1.9 % |
| V | Noer, Phys. Rev. B 12, 4882 (1975) | films | – | 3.5 ± 0.1 | −0.8 % |
| V | Vedeneev and Pogrebnyakov (1978) | films, T_c 5.0–5.25 K | – | 3.5 | −0.8 % |
| Ta | Townsend and Sutton 1962 | bulk | 1.40 ± 0.05 | 3.624 | +2.7 % |
| Nb | Townsend and Sutton 1962 | bulk | 3.05 ± 0.05 | 3.726 (T_c 9.50), 3.847 (9.20) | +5.6 % / +9.0 % |
| Nb | Bostock et al., J. Appl. Phys. 44, 5567 (1973) | single crystals, 26 axes | 3.12 ± 0.05 | 3.93 | +11.4 % |
| Pb | Townsend and Sutton 1962 | bulk, two gaps 2.67 and 2.90 | 2.785 (mean) | 4.493 (4.308 and 4.679) | +27.4 % |
| Pb | Walmsley and Campbell 1967 | thin films | 2.70 ± 0.02 | 4.356 | +23.5 % |
| Pb | Fohn et al. 2024 | lead tip, measured on gold | 2.68 ± 0.03 | 4.324 | +22.6 % |
| Pb | Giaever and Megerle 1961 | films | 2.68 ± 0.06 | 4.324 | +22.6 % |
| Hg | Bermon and Ginsberg, Phys. Rev. 135, A306 (1964) | films | 1.65 ± 0.04 | 4.60 ± 0.11 | +30.4 % |

No tunnelling value for bulk cadmium was found. Granqvist and Claeson (J. Low Temp. Phys. 10, 735 (1973)) tunnelled into disordered, quench-condensed cadmium and zinc films. Their T_c was raised to about 0.9 and 1.4 K, and 2Δ(0)/kT_c was "considerably lower than 3.53"; the authors take this as a sign of uneven films. A 1967 thesis on Cd–Al₂O₃–Al junctions exists; its value was not reached. No bulk tunnelling value for zinc was found either.

Per metal (HyperPhysics' T_c; in brackets with the measured T_c for Al and Nb):

| metal | tunnelling mean | spread between sources | Kittel (printed) | other methods (mean, n) | H108 column | H108 over tunnelling |
|---|---|---|---|---|---|---|
| Al | 3.439 (−2.5 %) [3.407, −3.4 %] | 8.2 % [11.1 %] | 3.3 | 3.24 (2, microwaves) | 3.63 | +5.4 % [+6.4 %] |
| Zn | 3.530 (+0.1 %) | one source (films) | 3.2 | 3.22 (5: microwaves 3.00, 3.01, 3.1; ultrasound 3.36 (a 1965 thesis), 3.61) | 3.32 | −6.1 % |
| Ga | 3.510 (−0.5 %) | 4.9 % | 3.5 | 3.32 (critical-field curve, 1966) | 3.01 | **−14.2 %** |
| Cd | no bulk value | – | 3.2 | 3.32 (ultrasound, axes 3.29, 2.80, 3.87) | 3.37 | +5.3 % over Kittel |
| In | 3.677 (+4.2 %) | 7.9 % | 3.6 | 4.00 (2, infrared) | 3.80 | +3.3 % |
| Sn | 3.554 (+0.7 %) | 5.9 % | 3.5 | 3.40 (3) | 3.63 | +2.2 % |
| V | 3.500 (−0.8 %) | 0 | 3.4 | 3.44 (2) | – | – |
| Ta | 3.624 (+2.7 %) | one source | 3.60 | 3.62 (2; the infrared upper bound ≤ 3.0 left out of the mean) | – | – |
| Nb | 3.828 (+8.5 %) [3.889, +10.2 %] | 5.3 % [2.1 %] | 3.80 | 3.33 (3: infrared 2.8, heat capacity 3.69, heat flow 3.5) | – | – |
| Pb | 4.374 (+24.0 %) | 3.9 % (8.4 % with all five lead gaps taken apart) | 4.38 | 4.05 (2, infrared) | 4.00 | −8.5 % |
| Hg | 4.600 (+30.4 %) | one source | 4.6 | 4.60 (infrared) | 4.03 | −12.3 % |

Gallium:
- With H108's numbers, 51 gauss at 1.091 K gives 3.010, and the other table's 58 gauss at 1.083 K gives 3.448.
- The field itself was measured. Gregory, Sheahen and Cochran (Phys. Rev. 150, 315 (1966)) measured H_c(T) of pure single crystals from 0.82 K to T_c = 1.0833 K. Two of their fits extrapolate to 56.48 and 57.81 gauss at T = 0. A third, a quadratic in 1 − t, is meant only near T_c (it would give 64.7).
- With the measured field, H108's route gives 3.357 to 3.436, 2.6 to 4.8 % under 3.528. The paper's own estimate from the curve's shape is 3.32.
- Read the other way, the tunnelling ratios (3.43 to 3.60, mean 3.51) mean 57.7 to 60.6 gauss through the weak-attraction formula (59.0 for the mean). That formula's own error on Al, Zn, In and Sn is −6.1 to +6.4 % (−6 to +3 % without Giaever and Megerle's aluminium film). Allowing for it, the gap means 55.5 to 62.9 gauss.

Kittel's compilation checked against itself and against the papers:
- Its gaps for Sn (1.15 meV) and Nb (3.05) equal Townsend and Sutton's to three digits, and Ta's "14." equals theirs to two. Kittel's own figure of the gap against temperature credits Townsend and Sutton for these three metals.
- Its Hg (1.65) is Bermon and Ginsberg's, and its In (1.05) is Giaever and Megerle's.
- So for five metals the compilation is not a second source. For Pb (27.3) none of the four lead gaps matches.
- With the T_c of Kittel's own table, four of its printed ratios do not follow from its gaps, even allowing for the rounding of both: Al 3.3 (3.46), Sn 3.5 (3.585), Nb 3.80 (3.726), Pb 4.38 (4.404). The T_c they imply are 1.20, 3.81, 9.31 and 7.23 K.
- For Al, the 1.180 K of Kittel's own figure of the critical field gives 3.34, which prints as 3.3. The ratio column used T_c other than Kittel's table of T_c.
- Its Cd ratio, from 1.5·10⁻⁴ eV, is 3.11 with T_c 0.56 K and 3.35 with 0.52 K.

**(1) Holds for the seven metals with a tunnelling value; cadmium is not tested.**
- Al −2.5 % (−3.4 % with T_c 1.175 K), Zn +0.1 % (films), Ga −0.5 %, In +4.2 %, Sn +0.7 %, V −0.8 %, Ta +2.7 %.
- Indium's verdict depends on which film sources are counted: without Giaever and Megerle's films, its two sources average 3.725 (+5.6 %, outside). Bulk alone gives 3.58.
- For bulk cadmium no tunnelling value was found. The compilation, of unknown method, gives 3.2 (−9 %; −5 % with T_c 0.52 K).

**(2) Holds.**
- Pb: four tunnelling sources 4.32 to 4.49, mean 4.37; the two gaps of 1962 taken apart are 4.31 and 4.68.
- Hg: 4.60 ± 0.11.
- Nb: 3.73 and 3.93, mean 3.83 with T_c 9.50 K; 3.85 and 3.93, mean 3.89 with 9.20 K, inside 3.9 by a hair.

**(3) Holds for seven of eight.**
- H108's column lies within 2 to 6 % of the measured values for Al, Zn, In and Sn, and for Cd of the compilation, whose method is unknown.
- Pb is 8.5 % low and Hg 12.3 % low, as foretold.
- Gallium is 14 % low, which (4) foretold.
- A pointer for H108, not a claim here: its T_c for Al (1.140 K) and Zn (0.875 K) look off against fetched values. Al was measured at 1.175 and 1.178 K, and Zn at 0.817 to 0.850 K (0.850 found by the independent check). With 1.175 and 0.850 K, H108's Al and Zn would read 3.52 and 3.41.

**(4) Holds for gallium; zinc not settled; cadmium open.**
- Gallium's gap is 3.43 to 3.60 in three tunnelling values (two papers, one of them quoting Yoshihiro and Sasaki), and 3.5 in the compilation. The 1971 paper gives 3.35 if its round-faced crystals (2.9–3.5) are counted, which would make the mean 3.43.
- The measured field (56.5 and 57.8 gauss) decides for the 58-gauss table, and 51 gauss has no support in what was found. So H108's 3.01 comes from the 51-gauss field, as foretold.
- But with the right field, H108's route gives 3.36 to 3.44, still a few per cent under the tunnelling gap: gallium's field and gap do not agree exactly through the weak-attraction formula.
- Zinc is not settled by tunnelling. The one source is on films (3.53 ± 0.06), disordered films give less than 3.53, and no bulk value was found. The compilation (3.2) and three microwave papers (3.00, 3.01, 3.1) are below 3.53; ultrasound gives 3.36 to 3.79 by axis.
- For cadmium nothing direct on bulk metal was found. The compilation gives 3.1 to 3.35 depending on T_c, and ultrasound 2.80 to 3.87 by axis.

**(5) Refuted, by In and Pb.**
- In spreads 7.9 % (bulk and films) and Pb 3.9 %, whichever T_c is used.
- Nb is over the limit only with HyperPhysics' T_c of 9.50 K (5.3 %). With the 9.20 K measured on a single crystal, or the 9.21 K the 1973 paper's own numbers imply, it is 2.1 %, within the limit.
- Al stays within its 10 % with T_c 1.140 K (8.2 %), but is 11.1 % with 1.175 K. The spread comes from Giaever and Megerle's film gap (±9 % itself, film T_c not given).
- Ga (4.9 %), Sn (5.9 %) and V (0) are within their limits.

So the measured gaps say:
- The weak-attraction metals sit within a few per cent of H73's 3.528 when measured by tunnelling.
- Pb and Hg sit 24 and 30 % above it, beyond H73's λ = 1 column (3.82). Weak attraction does not reach them, though H73's own trend leans the right way.
- H108's critical-field route is good to some 6 % for weak attraction. It falls 9 to 12 % short for strong attraction, where the weak-attraction formula linking field and gap does not hold.
- For gallium, H108's outlier came from a wrong field in one table.

Not tested and so not claimed:
- Only one tunnelling value each was found for zinc (films), tantalum and mercury, and none for bulk cadmium or bulk zinc. Kittel's table repeats five of the papers.
- Films differ from bulk. Films of Al, In and Zn have their own T_c; Chubov's, Walmsley's and Giaever and Megerle's film T_c are not in the abstracts, and ratios built from their gaps with a bulk T_c carry that.
- The anisotropic metals (Sn 2.7 to 4.3; Ga, Zn, Cd by axis) have no single gap. A mean over sources is a summary, not a property.
- The Yoshihiro and Sasaki value is taken as the 2024 paper quotes it ("about 160 μeV"), not from the paper itself.
- Gallium's γ is 0.596 (H108), 0.601 (Seidel and Keesom, Phys. Rev. 112, 1083 (1958)) or 0.60 (Kittel's figure), a 0.4 % effect on the ratio.
- The searches were of a catalogue of abstracts. Full texts, handbooks with tables of their own (Meservey and Schwartz, Landolt–Börnstein) and Carbotte's table of strong-coupling values were not reached. The gaps in some tantalum and mercury papers, and in the cadmium thesis, are not in their abstracts.

## H175. H42's amounts at larger n: a swing, not a fade

*Statement:* the third round of H42 left a difference of 10–20 % in the amounts: at n = 60, spread 5, the waves' freed energy ran from 0.76 to 0.53 (units of 1/n²) through the passage, the classical ensemble's from 0.84 to 0.64, and the freed share at the passage was 0.205 against 0.177. The same passage (the charge drops suddenly from 1 to 0.8 as a radial packet of s levels passes the nucleus) for packets of one shape, n = 30, 60, 90, 120 with spread n/12, levels n ± 3.2 spreads. Both sides counted two ways: "cut" (0 < E < 18/n², as the waves were counted before) and "all" (every E > 0, as the ensemble's share was counted before; for the waves 1 minus what is kept in the bound states of charge 0.8). Two diagnostics: the single level n alone (no packet, no timing) against the classical orbit of that n sampled evenly in time, whose freed share is `(η − sin η)/π` with `1 − cos η = 2(1 − Z₁)`, 0.0405 at every n; and the share of the cloud inside 0.4 n², where an orbit of n is freed.
Predictions, written before the run: (1) matching the cut does not close the gap (it moves the ensemble's share by under 0.005 and the waves' by under 0.01); (2) the difference is a quantum correction shrinking as 1/n: waves/ensemble share at the passage 1.11 ± 0.04 at n = 90 and 1.08 ± 0.04 at 120, energy 0.95 ± 0.03 at 120; (3) levels and shares change by under 1 % between two grid spacings and two boxes; (4) the single level shows the same sign and size, shrinking alike; (5) the cloud inside 0.4 n² agrees to 2 %; (6) the solver's vectors all come with their outer lobe positive, so the older runs stand.
After the first run (n = 30, 60) and before any run at 90 or 120, a reading was formed from what was seen (the single level frees 1.03 times the orbit's share at n = 30 and 1.17 times at 60, and a direct check found 0.56 times at n = 20 and 1.17 at 40): the old level n and the new atom's level of energy E cross in the plane of place and motion at two points, going in and coming out, and the two ways interfere with the phase `n·A(E)`, A the area between the two orbits (in units of n). Summed over the free levels the interference survives only from the edge at zero, a relative share `P(0)/(n·|A′(0)|·0.0405) · sin(n·A(0) + phase)` = `(11.8/n) · sin(0.2546 n + phase)`, with P(0) = 0.1273 the orbit's share per unit energy at zero and `|A′(0)|` = 4/15. Predictions for it, written then: (7) the single level's share over the orbit's, minus 1, swings with the period 24.7 ± 1.5 in n, with the envelope 11.8/n within 30 % from n = 20 to 130 (phase fitted on n ≤ 70 only); (8) the packet's share at the passage follows the single level's swing: from a small fit, 1.02 ± 0.03 at n = 90 and 0.91 ± 0.03 at 120; (9) the energies swing opposite to the shares. A doubt written at the same time: the packets at 90 and 120 are narrower in time than the 0.04 period between going in and coming out through 0.4 n², so the swing might be damped in them.
*Test:* `python3 -c "import hypotheses as h; h.freed_levels_larger_n(packets=((30, 2.5), (60, 5.0), (90, 7.5), (120, 10.0)))"` and `h.freed_levels_larger_n(part='levels')` (in analyzer/; grid spacing n/120 and n/240, box 3.5 and 5 (n + span)², at n = 120 80 863 to 161 727 points and 1095 to 1604 free states; the levels from 16 to 130 in steps of 2, boxes 3.5 and 5 n², half the spacing at 30, 60, 90, 120; the ensemble by quadrature, 281 values of n by 200 000 points along the orbit, half of each changing it by at most 1.2·10⁻⁴; drawn ensembles of 400 000 orbits, seeds 5 and 6, as a check).
*Result:* the passage (time 0.5 of the period), the packet. All waves' values are with the box level that straddles zero spread over its cell and split at zero (see the checks); the raw box values are given where they differ:

| n (spread) | 30 (2.5) | 60 (5) | 90 (7.5) | 120 (10) |
|---|---|---|---|---|
| freed share, waves all (cut) | 0.1616 (0.1606) | 0.2081 (0.2068) | 0.1911 (0.1902) | 0.1679 (0.1674) |
| freed share, ensemble all (cut) | 0.1626 (0.1619) | 0.1763 (0.1756) | 0.1791 (0.1784) | 0.1801 (0.1794) |
| waves / ensemble, share (raw box) | 0.994 (1.039) | 1.181 (1.172) | 1.067 | 0.932 |
| the single level n alone / the orbit, share | 0.984 | 1.182 | 1.070 | 0.932 |
| freed energy (cut), waves / ensemble (raw box) | 1.030 (0.985) | 0.767 (0.772) | 0.871 | 1.081 |
| the single level n alone / the orbit, energy (cut) | 1.041 | 0.764 | 0.869 | 1.081 |
| freed energy through the passage, waves | 1.106 → 0.590 | 0.752 → 0.530 | 0.715 → 0.668 | 0.773 → 0.648 |
| freed energy through the passage, ensemble | 0.820 → 0.659 | 0.838 → 0.648 | 0.842 → 0.646 | 0.844 → 0.645 |
| fall, waves / ensemble (raw box) | 1.505 | 1.097 (1.106) | 0.821 | 0.910 (0.913) |
| cloud inside 0.4 n², waves / ensemble | 0.965 | 1.016 | 0.990 | 1.008 |

The single levels (split share over the orbit's, minus 1; the envelope 11.8/n in brackets): n = 20: −0.44 (0.59); 24: −0.51 (0.49); 36: +0.31 (0.33); 48: −0.24 (0.25); 62: +0.18 (0.19); 74: −0.16 (0.16); 86: +0.13 (0.14); 98: −0.12 (0.12); 110: +0.10 (0.11); 124: −0.09 (0.095). One amplitude and phase fitted on n ≤ 70: amplitude 1.005 times the envelope, phase −1.20; on n = 72 to 130, foretold by it, the rms difference is 0.026 (0.053 on the fitted part). With the frequency also free: period 25.3, amplitude 11.9/n, rms 0.027; on n = 70–130 alone: period 24.76, amplitude 11.8/n. Seen after the runs and not foretold: `A(0) = 2(η − sin η)`, 2π times the orbit's freed share, so the period in n is 1/0.0405 = 24.7 (`swing_area`, `swing_envelope`; an independent check showed it for every Z₁: the old orbit's action inside the freed stretch is `η + sin η`, the new orbit's at zero energy `2√(2Z₁ρ_c)` = `2 sin η`).
The phase is foretold as well, which an independent check found after the run and we then derived and computed again ourselves: near the nucleus every s wave of a Coulomb charge goes as `sin(∫p dr − π/4)` (the zero-energy wave `√r·J₁(√(8Zr))`, with `J₁(z) ~ sin(z − π/4)`), the same for both charges; at the one crossing the difference of the two phases has its top, so the overlap goes as `cos(A/2 − π/4)`, the density of the freed part is `P(E)·(1 + sin(n·A(E)))`, and integrated from zero the swing is `(11.8/n)·sin(0.2546 n − π/2)`, with no free number. Against our levels its rms difference is 0.021 for n ≥ 30, 0.0064 for n ≥ 70, 0.0040 for n ≥ 100, where the phase −1.20 fitted on n ≤ 70 gives 0.033, 0.026, 0.024; below n = 30 the 1/n form is poor (at n = 20 −0.22 against −0.44). The full integral `0.0405 + ∫ P(E) sin(n·A(E)) dE`, computed with no fitted number (its two ends check: `∫P dE` = 0.040519, A at zero 0.25459), matches every level from 16 to 130 to rms 0.0075 (0.0048 for n ≥ 30; at n = 20 −0.462 against −0.444, at 60 +0.186 against +0.181). The phase fitted in sliding windows of 24 levels runs −1.15 (n 16–40), −1.39, −1.41, −1.46, −1.47, −1.50, −1.50, −1.51 (n 100–124), towards −π/2: the period 25.3 of a free fit over all n is this slow approach at small n, not the period.
Checks: halving the spacing changes shares and energies by under 0.3 % at every n; the box changes them by under 1 % from n = 60 on, but at n = 30 by 6 % in the raw share and 7 % in the raw energy, because the box level that straddles zero is counted whole on one side; spread over its cell and split at zero, the share is steady to 0.1 % and the cut energy to 0.2 % in the box at every n (and the single levels to 3–4 digits). An independent check computed the same without a box (the exact bound s functions of charge 0.8 and a free part shot outward from the nucleus, complete to 5·10⁻⁵): it agrees with the split values (the single levels to under 0.9 %, the packet's ratios to 0.002) and shows the raw box share off by up to 15 % at n = 30. In all 12 packet runs none of the levels' vectors (164 levels) came from the solver with its outer lobe negative. The quadrature ensemble agrees with the drawn ones within their scatter; the drawn mean energies scatter by 2 to 4 % between seeds at 100 000 orbits and by 1–2 % at 400 000 (the freed energy has a heavy tail), which is part of the earlier "H42 again" figures (9.00 → 7.40·10⁻⁴ drawn; 9.11 → 7.32 by quadrature).

**(1) holds**: the cut moves the ensemble's share by 0.0007 and the waves' by 0.0010–0.0013. **(2) refuted**: the difference does not fade steadily; waves/ensemble at the passage is 0.99, 1.18, 1.07, 0.93 (split at zero) and the cut energies 1.03, 0.77, 0.87, 1.08: it swings, and turns sign between 90 and 120. **(3) holds** for the spacing, and for the box from n = 60 on; **refuted** at n = 30 for the raw share and energy (6–7 %), mended by the split. **(4) holds**, more closely than foretold: the packet at the passage equals its middle level alone to 0.01 in share at every n, and in energy to 0.011 at n = 30 and 0.003 elsewhere, so the difference sits in the sudden change itself, not in how the ensemble copies the packet. **(5) holds** from n = 60 on (1.6 % at most), **refuted** at 30 (3.5 %). **(6) holds.** **(7) holds**: period 25.3 against 24.7 ± 1.5 (24.76 on n ≥ 70); envelope 1.005 times 11.8/n (fitted), 11.9/n with a free frequency. **(8) refuted at n = 90** (1.067 against 1.02 ± 0.03), **holds at 120** (0.932 against 0.91 ± 0.03): the packet followed its level's own swing (+0.070 and −0.068), but the phase fitted on n ≤ 70 is pulled by the small n where the 1/n form is poor. With the foretold phase −π/2, (8) would have given 1.079 at n = 90 and 0.936 at 120, both within 0.03 of what was found. The doubt (damping in narrow packets) was wrong. **(9) holds** at 54 of 58 levels; the other 4 have share swings under 0.035.
So H42's leftover difference is a wave effect of the sudden change of one level, an interference between the electron going in and coming out, edged by the threshold at zero. It shrinks as 1/n, but it is a swing with a period of about 25 in n, not a correction of one sign, and at n = 60 it was near a crest. The third round's "the waves' excess fall fades" saw the same swing at two n: the fall ratio goes 1.505, 1.097, 0.821, 0.910 (the third round's 1.54 at n = 30 came from a drawn ensemble, 1.216 against 1.244 by quadrature). The difference has a cause in the physics of the model, not in its numbers: grid, box (with the split, and box-free in an independent check), signs and the ensemble's sampling were checked directly. Envelope, period and phase are all foretold: the swing is (11.8/n)·sin(0.2546 n − π/2), and the full semiclassical integral fits every level to rms 0.0075. Not tested: packets of other shapes (spread 2.5 at large n, the third round's last row), Z₁ other than 0.8 for the levels and packets (the identity gives the period 1 over the orbit's share for any Z₁), the energies' swing as a formula, n beyond 130.

## H176. The two thresholds of the pendulums on a rolling plate, derived

*Statement:* H64 found that its ten real pendulums (sin x, each kept going by its escapement, the plate free to roll) fall into step only on a plate lighter than between 1000 and 300 times one pendulum (swing 1.26), and on a plate of 30 only above a largest swing between 0.52 and 0.63; below that they settle where their pushes on the plate cancel. It attributed this to the swing-dependent frequency by switching terms on and off, "not a derivation", and the thresholds were not predicted. Here both are derived from the equations of motion before any new run. The plate's momentum gives its place exactly as −(m/(M + Nm))·Σ sin x_j, so pendulum i feels, to first order in m/M, the push (m/M)·cos x_i·Σ_j (sin x_j)″. Averaged over one swing (each swing worked out exactly with Jacobi's functions, first Fourier parts kept), this push only shifts the frequency directly (the cosine of the phase difference, no pull into step). The pull into step comes through the size of the swing: a pendulum ahead of the others is pushed to a larger swing (which relaxes at the escapement's rate μ′), and a larger swing is slower (b = −a·dΩ/da, a²/8 for small swings). When the swing follows quickly (heavy plate), what is left is Kuramoto's model with a lag, per pair `k_s·sin + k_r·cos` of the phase difference, `k_s = (m/M)(A_I s₁/2)(b/μ′)(C₀ − C₂/2)` (for small swings `(m/M)·a²/(16μ)`), set against `K_c = 2/(π g(0)) = √(8/π)·σ` for a bell of the realised width σ (the realised spread 0.00737 times Ω(a); the docstring of H64 says 1 %, the draw gave 0.74 %). When it does not (light plate), the full averaged equations decide whether the cancelling state lives; one condition (a dispersion relation over the bell) gives both thresholds. For small swings and alike pendulums the cancelling state dies only if `b > k(1/2 − 9a²/16)`, `k = (N − 1)m/(2M)`.
Predictions, written before the run: (1) plate mass at th0 = 0.6 (turning angle 1.210): the cancelling state turns unstable below M = 467 (seed 19) and 393 (seed 20); plain Kuramoto gives 478 and 407; all ten lock (phase model, the ten drawn frequencies) below 274 and 347; testable: (1a) the heaviest plate on which all ten lock lies within 20 % of 274 and 347; (1b) at 1.5 times the onset or heavier the spread of frequencies stays at 0.9 of the natural one or more; (1c) in step their mean frequency is 0.9098 + 2.074/M within 0.001 and a tenth of the shift. (2) Swing at plate mass 30: the cancelling state turns unstable above a turning angle 0.603 (th0 0.301; 0.593 with the plate's denominator, second order), the same for both seeds; testable: the change from cancelling (order under 0.2) to step (over 0.9) lies between th0 0.285 and 0.315 for both seeds. (3) The in-step state is stable at every swing: started in step at th0 0.15, 0.2, 0.25 they stay in step. (4) No return of the cancelling state on light plates (M = 20 to 8) at th0 0.6. (5) Tolerance, run length and window move no threshold by more than one step of the scans.
*Test:* `python3 -c "import hypotheses as h; h.plate_sync_threshold()"` (the predictions and the scans: two seeds, plate masses 1500 to 180 at th0 0.6 and th0 0.22 to 0.35 at plate mass 30, each run with rtol 1e-8 and 1e-10 for T = 3000 and with rtol 1e-8 for T = 12000, the last quarter and the last half as window; `part="predict"` prints only the derived numbers); after the first run `part="after"` (the cancelling state of exactly ten in the averaged equations, those equations run, and swapped starts; seeds 19 to 24) and `part="starts"` (twelve new draws, seeds 31 to 42); after an independent check, `part="floquet"` (multipliers of the plate-still evenly spread state in the full equations).
*Result:*

| (1) th0 = 0.6, seed 19: plate mass | 1500 | 1000 | 800 | 650 | 550 | 470 | 400 | 350 | 300 | 260 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| spread of frequencies, T 3000 | 0.0065 | 0.0064 | 0.0060 | 0.0059 | 0.0057 | 0.0045 | 0.0037 | 0.0025 | 0.00035 | 0 | 0 |
| the same, T 12000, last quarter | 0.0066 | 0.0065 | 0.0063 | 0.0058 | 0.0054 | 0.0047 | 0.0037 | 0.0030 | 0.00092 | 0 | 0 |
| order, T 12000 | 0.46 | 0.53 | 0.61 | 0.64 | 0.66 | 0.70 | 0.85 | 0.88 | 0.93 | 0.975 | 0.991 |

| (1) th0 = 0.6, seed 20: plate mass | 1500 | 1000 | 800 | 650 | 550 | 470 | 400 | 350 | 300 | 260 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| spread of frequencies, T 3000 | 0.0078 | 0.0076 | 0.0075 | 0.0072 | 0.0056 | 0.0068 | 0.0020 | 0.00006 | 0 | 0 | 0 |
| the same, T 12000, last quarter | 0.0077 | 0.0076 | 0.0073 | 0.0070 | 0.0065 | 0.0057 | 0.0043 | 0.00098 | 0 | 0 | 0 |
| order, T 12000 | 0.36 | 0.33 | 0.38 | 0.37 | 0.41 | 0.46 | 0.58 | 0.57 | 0.94 | 0.966 | 0.988 |

Natural spread at this swing 0.00670 (seed 19) and 0.00788 (seed 20). rtol 1e-10 gives the same numbers as 1e-8 to the digits printed. In step the mean frequency is 0.91670 at M = 260 and 0.92033 at 180 (seed 19; foretold 0.91774 and 0.92128): the slope with 1/M is 0.00363 against 0.00355 foretold, the level 0.0010 to 0.0015 low.

| (2) plate mass 30, th0 (turning angle) | 0.25 (0.501) | 0.28 (0.561) | 0.29 (0.581) | 0.295 (0.591) | 0.30 (0.601) | 0.31 (0.621) | 0.32 (0.641) | 0.35 (0.702) |
|---|---|---|---|---|---|---|---|---|
| order, seed 19 | 0.031 | 0.034 | 0.035 | 0.035 | 1.000 | 1.000 | 1.000 | 1.000 |
| order, seed 20 | 0.065 | 0.060 | 0.061 | 0.061 | 0.062 | 0.064 | 0.109 | 1.000 |

All four columns (two tolerances, two run lengths, two windows) give the same outcome at every point. Started in step at th0 0.15, 0.2, 0.25 they stay in step (order 0.999 to 1.000, both seeds). On plates of 20, 15, 10 and 8 at th0 0.6 they are in step (both seeds).

After the first run, the cause of seed 20 (not foretold). The starts swapped: seed 19's frequencies with seed 20's starts stay cancelling up to th0 0.34 (order 0.18); seed 20's frequencies with seed 19's starts are in step from th0 0.29. Seeds 21 and 22 come into step at 0.34, seed 23 at 0.29 or lower, seed 24 not by 0.34. The averaged equations of ten, run from the same starts, follow the same seeds into or out of step but come into step 0.01 to 0.04 lower in th0 (seed 19 even at 0.26, where the full model cancels). The cancelling state of exactly ten alike pendulums in the averaged equations (not a continuum; the pendulum's push on itself is then cancelled by the others' push, which the continuum count kept):

| arrangement of the ten phases (sum of pushes zero) | evenly spread | 4 + 3 + 3 | two opposite groups of five |
|---|---|---|---|
| unstable above a turning angle, averaged equations (first order, first harmonic) | 0.650 | 0.664 | 0.801 |
| the same, full equations (Floquet; the plate stays still in these states) | 0.612, and weakly unstable at every swing through the third harmonic | not an exact state | 0.780 |

The second row is from an independent check, and the evenly spread state's part of it was verified here (`part="floquet"`, written after the check). The evenly spread ten and the two opposite groups of five are exact periodic solutions of the full equations with the plate still: the swing has only odd harmonics and their sums over these arrangements vanish. So their multipliers over one period need no averaging. For the evenly spread ten at plate mass 30, a slow pair grows at every turning angle tried: +8.7e-4 at 0.40, +2.2e-3 at 0.58, +2.4e-3 at 0.60 (an e-fold in some 60 swings), +3.0e-3 at 0.64 (the check: from 0.30 to 0.84). This is the third harmonic of the push, held exactly neutral by the first-harmonic averaged equations, whose criterion (largest real part above 1e-7) counted it as stable. The oscillating first-harmonic pair is stable at 0.58 and grows at 0.64 (+3.6e-3), crossing at 0.612 (the check's bisection). Two groups of five have no multiplier above 1 up to 0.780, but nine exactly at 1: five opposite pairs at any phases are all plate-still states. The arrangement 4 + 3 + 3 is not an exact state of the full equations (its third harmonics do not cancel).

The in-step state has no growing perturbation at turning angles 0.30, 0.45 and 0.60 (averaged equations; the independent check finds it stable in the full equations too, at th0 0.10 to 0.60). Foretold for twelve new draws before running them: all in step at th0 0.40 and 0.44, some but not all at 0.28 to 0.34, fewer at smaller swings:

| plate mass 30, th0 (turning angle) | 0.20 (0.40) | 0.25 (0.50) | 0.28 (0.56) | 0.31 (0.62) | 0.34 (0.68) | 0.37 (0.74) | 0.40 (0.80) | 0.44 (0.88) |
|---|---|---|---|---|---|---|---|---|
| draws in step, of 12 | 1 | 1 | 1 | 2 | 7 | 12 | 12 | 12 |
| draws cancelling, of 12 | 11 | 11 | 11 | 10 | 4 | 0 | 0 | 0 |

These runs end at T = 3000. At turning angles 0.68 and above that leaves some runs on their way (in the independent check 24 of 240 runs at 0.70 went into step between T = 3000 and 6000), so the in-step share there is a lower bound. The check's own 744 runs (its own integrator, three frequency draws, two styles of start; step halving changed no outcome) give 19 of 240 in step at turning angle 0.5, 33 of 240 at 0.6 and 199 (T 3000) to 223 (T 6000) of 240 at 0.7. With seed 19's frequencies and 80 other starts, 9 are in step at 0.60 and 7 at 0.50.

**(1) holds.** All ten lock on plates of 260 and lighter (seed 19; 300 in the T = 3000 columns) and 300 and lighter (seed 20; 350 in two columns), against 274 and 347 foretold. (1b) is missed by a hair: 24 of 28 entries at 0.90 of the natural spread or more, four at 0.888 to 0.892 (seed 19 at 800 and seed 20 at 650). (1c) holds. H64's mass threshold sits at the light end of its bracket: at 1000 the order of 0.52 was not being in step (the spread there is 0.96 of the natural one); all lock near 300, as the swing-mediated Kuramoto coupling foretells. Plain Kuramoto (`K = 9k_s` against `√(8/π)σ`) and the full relation agree within 4 % (478 and 467, 407 and 393); the lag changes little at this swing. First-order variants of equal standing (first harmonic or all harmonics; the swing following the pull or free) give all ten locked below 245 to 319 (seed 19) and 346 to 364 (seed 20) in the independent check; its first-harmonic phase model gives 279 and 350, with k_s = 0.5758 and k_r = 0.1977 per unit m/M against 0.5684 and 0.2074 here. The higher harmonics of the push are not small at a turning angle of 1.21, so the derived mass threshold is good to about 15 %, and the closeness of 274 and 347 to the brackets is partly luck of where the series was cut.
**(2) refuted as a threshold.** Seed 19 changes exactly where foretold (between th0 0.295 and 0.300; turning angle 0.591 to 0.601, foretold 0.593 to 0.603), but seed 20 only between 0.32 and 0.35, and over twelve new draws the share in step rises from 1 in 12 at turning angle 0.56 to 7 in 12 at 0.68 and 12 in 12 at 0.74. The swing does not set a threshold: below about 0.65 the start decides: the in-step state is stable, and so are the drifting states whose pushes nearly cancel (the evenly spread state of ten alike pendulums is itself weakly unstable in the full equations, growing some 60 swings per e-fold at turning angle 0.6, through its third harmonic; it is not what the runs settle in); the agreement for seed 19 was that draw's start. Half the draws are in step between turning angles 0.62 and 0.68, about the 0.650 at which, in the first-order averaged equations, the evenly spread cancelling state of exactly ten dies (0.612 in the full equations; a pattern seen after the run). For exactly ten the others' push cancels each pendulum's push on itself; in the averaged equations this raises the threshold to 0.650, but in the full equations the evenly spread state's first-harmonic mode crosses at 0.612, so most of the 0.05 is the first-order averaging (N m/M = 1/3).
**(3), (4), (5) hold.** The in-step state is stable at every swing tried (both seeds), no cancelling state returns on light plates, and tolerance, length and window move the mass threshold by one step at most and the swing outcome not at all.
The largest swing in step, 1.257 and 1.275 against the turning angle 1.210 of the escapement alone, is the fastest pendulum slowed to the common frequency by a larger swing: the fastest lies 0.0092 and 0.0134 above the mean, giving 1.267 and 1.293 with b = 0.178 (a rough count, seen after the run). The averages behind every number are first order in m/M (at M = 30, N m/M = 0.33) and keep only first Fourier parts; the escapement's share of the plate's push is taken without its finite-swing corrections. Not tested and so not claimed: other numbers of pendulums, the escapement's strength, a plate on a spring, or how the in-step share depends on the starts' spread; the cancelling arrangements actually visited by the drifting ten were not identified one by one, and their stability was not computed (they are not fixed states).

## H177. The tapered string's excess, carried to zero grid spacing

*Statement:* H14a's tapered string (mass per length falling exponentially from 1 to 1/1000 over the length `taper`, tension 1, a Gaussian pulse of width 0.01) gave a tip speed 2 to 7 % above the rule `ρ^(−1/4)`: 5.87, 5.84, 6.00 for tapers 3, 10, 30. Halving the grid spacing at taper 10 gave 5.84 → 5.73, and the question was left open (H14a revisited). The rule depends only on the two ends, not on the taper's length: the energy flux `Z u_t²` is kept (`Z = √ρ`) and the pulse keeps its length in time, so the sideways speed grows as `Z^(−1/2)`, `1000^(1/4)` = 5.623 for tapers 3, 10 and 30 alike. It is the limit of pulses short against the taper.
A correction was derived before the run. In the travel time `τ` (`dτ = dx/c`) the string is `Z u_tt = (Z u_τ)_τ`, and `u = Z^(−1/2) ψ` gives `ψ_tt = ψ_ττ − V ψ` with `V = (Z^(1/2))''/Z^(1/2)`. For the exponential taper `Z = 1 − κτ/2` is straight in `τ` (`κ = ln 1000 / taper`), so `V = −κ²c²/16` along the taper, plus spikes of weight `−κ/4` and `+κ c_tip/4` where it starts and ends (`c_tip` = 31.62). All of `V` adds up to `(κ/8)(c_tip − 1)`, so a wave of frequency `ω` comes through with the extra phase `−β/ω`, `β = κ(c_tip − 1)/16`. That phase is the same as adding `−β` times the time integral of the wave: the tip's sideways speed becomes the rule times `u_t − β u`, and since the Gaussian `u` is positive where the trailing half of `u_t` is negative, the largest speed grows by `βσ` (`σ` the pulse width): tip speed = 5.623 (1 + βσ), `βσ = 0.1322 / taper` at width 0.01.
Predictions, written before the run: (1) the excess does not vanish at zero spacing; it is physical and falls as 1/taper: 5.871, 5.697, 5.648 for tapers 3, 10, 30 (4.4, 1.3, 0.44 % above the rule), 5.772 and 5.660 at taper 10 for widths 0.02 and 0.005; at taper 3 the left-out second order might take 0.2 to 0.5 % off. (The pointer from the mapping, second order in the spacing, 5.69 at taper 10, fits this; first order, 5.62, does not.) (2) The wave equation solved frequency by frequency, with no grid, gives these limits within 0.3 % for tapers 10 and longer, 5.626 at taper 300, and the step's `2Z₁/(Z₁ + Z₂)` = 1.939 with no taper. (3) The grid's part is second order in the spacing (observed order 1.5 to 2.5 at the finest three spacings), it makes the tip speed too large, and it grows with the taper's length, so H14a's 6.00 at taper 30 is mostly grid. (4) Probe position (0.25 to 2 past the taper's end) and a later stopping time change the number by less than 0.05 %; halving the time step at a fixed spacing changes it by less than a tenth of the grid's part.
*Test:* `python3 -c "import hypotheses as h; h.string_whip_limit()"` (about 21 minutes on 2 cores, of which the run at taper 30 and the finest spacing takes 20 on its own; it was run on Modal as two parts, and the part by frequencies again locally after an independent check). The grid runs are H14a's own scheme (the same grid, time step `0.9 h √ratio`, the same start, probe 0.5 past the taper and stopping time), worked only up to the pulse's front (cells ahead of it, below 1e-250, set to 0); at taper 3 and spacing 1e-3 it agrees with `string_whip` to 5e-10. Spacings 1e-3 halved four times to 6.25e-5 (tapers 3, 10, 30); at taper 10 also width 0.02 with spacings twice as large and width 0.005 with spacings half as large. The observed order from each three successive spacings `p = log₂((f₁ − f₂)/(f₂ − f₃))`, the limit `f₃ + (f₃ − f₂)/(2^p − 1)`. Independently, the same string solved at each frequency: Bessel functions `J₀, Y₀` of `(2ω/κ) e^(−κx/2)` on the taper, plane waves on either side, matched in value and slope at both ends, the incoming pulse's spectrum multiplied by the transmission and turned back into time (energy flux kept to 2e-12 at every frequency), the top found between the time samples by summing the spectrum at any time (golden section; the first version took the largest sample, w/50 apart, which an independent check found up to 2.6e-4 low).
*Result:*

(a) The limit, solved by frequencies (width 0.01, time span 320; first order = the top of `(s + b) e^(−s²/2)`, `b = βσ`; second order see below):

| taper | first order | `b − 8.91 b²` | by frequencies | above the rule | (excess − b)/b² | same-energy amplitude |
|---|---|---|---|---|---|---|
| 0 (step) | — | — | 1.938693 | — | — | 1.93869 |
| 1 | 6.3909 | 5.4909 | 5.886515 | 4.679 % | −4.89 | 5.43452 |
| 2 | 6.0012 | 5.7762 | 5.840378 | 3.858 % | −6.30 | 5.55759 |
| 3 | 5.8740 | 5.7739 | 5.795096 | 3.053 % | −6.97 | 5.58992 |
| 5 | 5.7731 | 5.7371 | 5.742112 | 2.111 % | −7.63 | 5.60979 |
| 10 | 5.6980 | 5.6890 | 5.689684 | 1.1785 % | −8.22 | 5.61965 |
| 20 | 5.6607 | 5.6584 | 5.658486 | 0.6237 % | −8.55 | 5.62242 |
| 30 | 5.6482 | 5.6472 | 5.647249 | 0.4239 % | −8.67 | 5.62296 |
| 50 | 5.6383 | 5.6379 | 5.637938 | 0.2583 % | −8.76 | 5.62325 |
| 100 | 5.6309 | 5.6308 | 5.630761 | 0.1307 % | −8.84 | 5.62337 |
| 300 | 5.6259 | 5.6259 | 5.625882 | 0.0439 % | −8.89 (−8.93, −8.88 with spans 80, 160) | 5.62341 |

The excess times the taper's length: 9.16, 11.79, 12.72, 13.07, 13.17 % for tapers 3, 10, 30, 100, 300, going to the foretold 13.22. Other widths (span 160): taper 10 at width 0.005 gives 5.658486 and at width 0.02 5.742112, the same to every digit as taper 20 and taper 5 at width 0.01 (the result depends on σ/taper only, as it must); taper 3: 5.725988 and 5.868067; taper 30: 5.635564 and 5.669293. At high frequencies (3/σ to 12/σ) the transfer's phase × ω is 0.9995 to 1.0000 of β and its loss × ω² 0.998 to 1.000 of `2α` (below) for tapers 3 and longer.

(b) Tip speed / incoming on the grid, probe 0.5 past the taper (H14a's number):

| taper, width | h = 1e-3 | 5e-4 | 2.5e-4 | 1.25e-4 | 6.25e-5 | observed order (successive threes) | limit | by frequencies |
|---|---|---|---|---|---|---|---|---|
| 3, 0.01 | 6.0656 | 5.8653 | 5.8127 | 5.7995 | 5.7962 | 1.93, 1.99, 2.00 | 5.79509 | 5.79510 |
| 10, 0.01 | 6.2147 | 5.8379 | 5.7272 | 5.6991 | 5.6920 | 1.77, 1.98, 2.00 | 5.68968 | 5.68968 |
| 30, 0.01 | 6.4949 | 6.0015 | 5.7406 | 5.6707 | 5.6531 | 0.92, 1.90, 1.99 | 5.64719 | 5.64725 |
| 10, 0.02 (h twice) | 6.0338 | 5.8180 | 5.7612 | 5.7469 | — | 1.93, 1.99 | 5.74208 | 5.74211 |
| 10, 0.005 (h half) | — | 5.9449 | 5.7327 | 5.6771 | — | 1.93 | 5.65740 | 5.65849 |

(For the width 0.02 row the spacings are 2e-3 to 2.5e-4, for the width 0.005 row 2.5e-4 to 6.25e-5: the same number of grid points per pulse width as the columns they stand under; that row has only three spacings and its order 1.93, so its limit is the least sure: 5.65859 with order 2 assumed.) The grid's part at h = 5e-4: +0.070, +0.148, +0.354 for tapers 3, 10, 30. The order reaches 2 only from h = 2.5e-4 down (with 1e-3, 5e-4, 2.5e-4 it is 1.77 at taper 10 and 0.92 at taper 30): H14a's spacing 5e-4 was not yet where the error goes as h², which is why a single halving there could not settle the question.

(c) Probe position 0.25, 0.5, 1, 2 past the taper: the same number to 1e-5 in every run (largest spread 1e-5 at h = 1e-3). The largest speed comes 0.07 to 0.125 time units before H14a's stopping time; stopping 0.04 later changes nothing in any run (later still the reflection from the string's far end reaches the farther probes). (d) Halving the time step at h = 5e-4 changes the number by +0.00008, +0.00022, +0.00053 for tapers 3, 10, 30: 0.1 to 0.15 % of the grid's part there.

**(1) holds in its claim, partly in its numbers**: the excess does not vanish at zero spacing; it is physical, and falls as 1/taper as foretold. The first-order numbers hold where `βσ` ≤ 0.013 (taper 10: 5.6897 against 5.698; taper 30: 5.6472 against 5.648; width 0.005: 5.6585 against 5.661) and miss where it is larger: taper 3 is 1.3 % below the first order (0.2 to 0.5 % was allowed), width 0.02 at taper 10 0.5 % below. **(2) holds**: by frequencies 5.6897 at taper 10 and 5.6472 at taper 30 (0.15 % and 0.02 % from the first order), 5.6259 at taper 300, 1.9387 for the step. **(3) holds**: the observed order goes to 2.00 at tapers 3 and 10 and 1.99 at taper 30; the grid always raises the speed; its part grows with the taper (0.070, 0.148, 0.354 at h = 5e-4), so H14a's 6.00 at taper 30 was 0.35 of grid on a limit of 5.647, the lowest of the three. The grid's limits meet the frequencies' to 0.001 % at all three tapers (5.79509, 5.68968, 5.64719 against 5.79510, 5.68968, 5.64725), two methods with nothing in common. **(4) holds** (the later stop tried was 0.04, not the 0.1 written in the prediction, for the reason in (c)).

*Found after the run, by an independent check, and rederived here:* the second order, which explains taper 3. Without the echoes inside the taper, the large-frequency series of the Bessel solution gives the transfer as the rule times `exp(−iβ/ω − 2α/ω²)`, `α = (κ/16)²(c_tip² + 1)`: besides the phase, an amplitude lost at the taper's two ends (the solution here gives loss × ω² = 0.998 to 1.000 of `2α`, table (a)). The transfer is causal, so in time this series is the start of a kernel `δ(t) − β θ(t) + K t θ(t)`, `K = β²/2 + 2α`, and the tip's speed is the rule times `u_t − β u + K ∫u dt`. With `b = βσ` the term `−βu` moves the top by `−b/2`, which adds `b²/4`, and the last term takes off `K σ² √(2π) Φ(1) e^(1/2)` = 3.477 `Kσ²`, with `Kσ² = b² (1/2 + 2(c_tip² + 1)/(c_tip − 1)²)` = 2.635 `b²`. So excess = `b − 8.91 b²`, the coefficient the same for every taper (β² and α both go as κ²). The exact solution's `(excess − b)/b²` runs −6.97, −8.22, −8.67, −8.84, −8.89 for tapers 3, 10, 30, 100, 300, going to −8.91. At taper 3 the first order gives 4.41 %, the second takes 1.73 points off, and the rest, +0.38 points, is `+44 b³` (a third order; the independent check fits about +50 over tapers 3 to 30, not derived). The series grows in its coefficients because its true small number is `κ c_tip σ/2 ≈ 8b`, 0.36 at taper 3: my allowance of 0.2 to 0.5 % for the second order was 3 to 8 times too small.

The rule is about energy flux. The amplitude carrying the same energy as the pulse that came through (its speed squared summed from 1 before the top to H14a's stopping time) is 5.590, 5.620, 5.623 for tapers 3, 10, 30, at or below the rule's 5.623 (the rest of the energy goes back or comes later in echoes). So the excess in the top is a change of the pulse's shape, not more energy getting through: the taper adds `−β u` to the speed, which deepens the pulse's trailing half.

So H14a's excess was two things: the grid (second order, +0.07 to +0.35 at H14a's spacing, which was not yet in the range where the order is 2) and a real excess of the finite taper's top, 3.05, 1.18, 0.42 % for tapers 3, 10, 30, which the rule, a limit of short pulses and a statement about energy, leaves out. The mapping's "second order, about 5.69" was right: 5.6897.
Not tested and so not claimed: the third order of the correction (only fitted); tapers shaped otherwise than exponentially (the spikes at the ends are a property of this taper); a string with loss.

Status row:

## H179. NbP ribbons that get better as they narrow: copper's size effect, a two-channel model from the films, and a Weyl lattice

*Statement:* Su et al. (Nature, Nov 2026, doi 10.1038/s41586-026-11288-8) made NbP ribbons 1.5 nm thick, down to about 6 nm wide, by etching. They report 18 ± 4.1 μΩ cm at room temperature at about 9 nm², lower than metals of that size, and a resistivity that falls as the ribbon narrows, unlike copper. They put this down to the growing share of surface and edge states. The press adds that this conduction is "surprisingly insensitive" to roughness and oxidation, with "less backscatter due to spin-momentum locking". The film paper before it (Khan et al., Science 387, 62, 2025, arXiv 2409.17337) found noncrystalline NbP films more conductive as they thin, about 34 μΩ cm at 1.5 nm. It split the films' conductance into a bulk part and a surface part (surface density about 10¹⁶ cm⁻², surface mobility 9.4 ± 3.0 cm²/Vs at 5 K). In both papers the NbP figure is what is left after the Nb seed layer under it is taken off as a parallel conductor, with the seed measured on separate samples.

The numbers used here:
- **Ribbons.** The ribbon paper's own source data (Stanford Digital Repository, doi 10.25740/dc607yq7436, CC BY), read 17 Dec 2026:
  - the seed ribbons alone (3.4 nm Nb);
  - the stack (NbP on the seed) at NbP thicknesses 1.5, 5 and 10 nm;
  - the NbP layer as extracted;
  - resistance against length at five widths;
  - the paper's copper line.
- **Films.** Digitised by eye from the film paper's figures, to about 2 % of full scale:
  - Fig. 1E, six thicknesses from 1.5 to 80 nm;
  - Fig. 3D at 300 K, the Hall bars of 4.3 to 80 nm;
  - Fig. 3F, the paper's own split into bulk and surface.

  The independent check found that a pixel digitisation (circle and tick detection) agrees within 2 %. Fig. 1E and the log-scale Fig. 1F of the same paper differ by 9 % at 4.3 nm and at 18 nm; the foretold fall (0.82 to 0.83) does not change with either.
- **Copper.** Bulk 1.7 μΩ cm and mean free path 39 nm, and an epitaxial Cu(001) layer about 10 nm thick at 3.48 ± 0.26 μΩ cm. All three are from Milosevic and Gall, IEEE TED 66, 2692 (2019).
- **The paper's own text.** The article is behind a paywall, but its Supplementary Information is open (read 17 Dec 2026). It says:
  - the seed was taken off with a Fuchs–Sondheimer and Mayadas–Shatzkes fit to the bare seed ribbons, tending to 56.3 μΩ cm at large width (Supplementary Note 1);
  - the flat stack is itself part of the argument: a seed only capped by NbP would still get worse as it narrows, so a channel not hurt by the walls must be present (Supplementary Note 2);
  - for 10 nm NbP "ρ_NbP increases as width is decreased below ~30 nm" (Supplementary Note 2);
  - the side walls need r_s ≈ 3, 1 and 1/3 times the top and bottom surfaces' conductance at 1.5, 5 and 10 nm, where r_s is defined as q is here (Supplementary Note 2);
  - about 7 nm of side-wall oxide in all is taken off the width, and the width carries a standard error of 1.2 nm (Supplementary Note 4);
  - "the conductance of the Nb seed layer within NbP/Nb stacks cannot be independently measured … the extracted NbP resistivity relies, by necessity, on the model used" (caption of Supplementary Fig. 19, whose Pt/Nb control stacks vary in thickness, not width).

The test has three parts:
- **(copper)** Fuchs–Sondheimer on all four walls of a rectangular line, done as Chambers' path integral with the walls crossed again and again by mirror images, plus Mayadas–Shatzkes grains.
- **(film)** A two-channel model. A bulk channel with its own size effect (mean free path 0 to 2 nm) is joined by a sheet conductance on every surface. It is fitted only to the films and then used to foretell the ribbons.
- **(lattice)** A tight-binding Weyl semimetal against a plain cubic metal, in ribbons a few sites thick:
  - the Weyl model is two blocks of the textbook two-band model, one the time reverse of the other, joined by a term λ s_x σ_y;
  - so time reversal is kept, inversion is broken and the arc states on a wall come in pairs of opposite spin running opposite ways;
  - Anderson disorder U, and two kinds of rough wall: 30 % of the wall sites removed, or an extra disorder of width 3 on the outer layer;
  - conductance by recursive Green's functions with clean leads, and resistivity from the slope of the mean resistance against length.

Predictions, written before the first run:
1. **Copper.**
   - The rectangle code gives the film formula when the width is large, and 1 at p = 1.
   - A 10 nm epitaxial film comes out at 2.4 to 2.9 times bulk at p = 0, so the measured film needs p ≈ 0.2 to 0.4.
   - At 6 × 1.5 nm copper is 20 to 80 μΩ cm with grains, and at 6 × 10 nm it is 8 to 20. It always rises as the line narrows.
   - The paper's copper line (10.9 at 100 nm²) is met within 30 %.
2. **Film fit.**
   - Fitted to the Hall bars, the bulk comes out at 270 to 300 μΩ cm and the surface at 0.007 to 0.008 S.
   - That fit foretells about 20 μΩ cm at 1.5 nm against 34 to 36 seen.
   - Fitted to Fig. 1E, the surface comes out at 0.004 to 0.005 S.
3. **The ribbons foretold, with no further fit.** Each side wall is a sheet with half the films' surface conductance.
   - 25 to 32 μΩ cm at 6.2 × 1.5 nm, which is outside 18 ± 4.1.
   - A fall of only 15 to 25 % from the wide ribbon, against about 50 % in the data.
   - The walls would need 3 to 6 times a surface's share. That is not plausible as the same kind of surface.
4. **The 10 nm series.**
   - Its trend has the opposite sign to the 1.5 nm series, or none.
   - Sheet walls foretell a fall there.
   - A dead side layer of 1 to 3 nm can mend 10 nm but then spoils 1.5 nm.
5. **The seed.**
   - The 1.5 nm stack is flat within ±5 %.
   - With the seed held at its wide value, the extracted NbP falls by under 20 %.
6. **Lattice checks.**
   - The clean transmission equals the count of ribbon states (to 10⁻⁶).
   - Time reversal holds, with nodes at kx = ky = 0, cos kz = c₀.
7. **Lattice metal.**
   - With smooth walls the resistivity is flat in width, within 25 % for W ≥ 6.
   - Rough walls raise it 1.5 to 3 times at W = 4 and under 1.3 times at W = 24.
8. **Lattice Weyl (λ = 0.3).**
   - At T = 2 and E = 0.1 the resistivity falls by at least 30 % from W = 24 to 4. At T = 4 the fall is weaker but still a fall, so there is no 10 nm reversal.
   - Rough walls raise it less than the metal: under 1.3 times at W = 4.
   - With λ = 0 the slope is smaller still.

*Test:* in analyzer/, four commands:
- `python3 -c "import hypotheses as h; h.semimetal_wires(part='copper,film,lattice_check', qt_T=(2,4,6), qt_E=(0.1,0.4,0.7))"` (5 min on 2 cores);
- `python3 -c "import hypotheses as h; h.semimetal_wires(part='lattice', qt_models=('weyl2',), qt_T=(4,), qt_W=(4,6,8,12,16), qt_E=(0.1,0.4,0.7), qt_U=(1.0,), qt_rough=('smooth','rm0.3','lay3'), draws=32, Lmax=160, Lstep=10)"` (14 min). The same was run with T = 2 (W to 24, U 1 and 2), T = 4 with U = 2, and T = 6 (W to 12);
- `python3 -c "import hypotheses as h; h.semimetal_wires(part='lattice', qt_models=('metal',), qt_metal_E=(-2.15,-4.1), qt_T=(2,4,6), qt_W=(4,6,8,12,16,24,32), qt_U=(1.0,2.0), qt_rough=('smooth','rm0.3','lay3'), draws=32, Lmax=160, Lstep=10)"`;
- `python3 -c "import hypotheses as h; h.semimetal_wires(part='lattice', qt_models=('weyl2','weyl1'), qt_lam=(0.0,0.8), qt_T=(4,), qt_W=(4,6,8,12,16), qt_E=(0.1,0.4), qt_U=(1.0,), qt_rough=('smooth','rm0.3'), draws=32, Lmax=160, Lstep=10)"`.

Repeats:
- seed 2 for the core settings;
- seed 5 with lengths to 240, the slope fitted from 60 and η = 10⁻⁷.

Each setting has 32 draws.

*Result:*

**Copper**, μΩ cm, grains as large as the thinner side. "sum" adds the excesses; "chain" lets the walls act on the mean free path the grains leave, and gives the same within 2 to 8 %:

| height | p | grains | w 6 | 10 | 20 | 50 | 100 | 300 |
|---|---|---|---|---|---|---|---|---|
| 1.5 nm | 0 | none | 25.4 | 22.2 | 19.4 | 17.4 | 16.7 | 16.2 |
| | 0 | R 0.2 | 40.2 | 37.0 | 34.2 | 32.2 | 31.5 | 31.1 |
| | 0.5 | none | 11.4 | 10.2 | 9.1 | 8.4 | 8.2 | 8.0 |
| | 0.5 | R 0.4 | 50.8 | 49.6 | 48.5 | 47.8 | 47.6 | 47.4 |
| 10 nm | 0 | none | 10.0 | 8.1 | 6.4 | 5.3 | 4.9 | 4.7 |
| | 0 | R 0.4 | 20.0 | 14.0 | 12.4 | 11.3 | 10.9 | 10.7 |
| | 0.5 | R 0.2 | 9.0 | 6.7 | 6.0 | 5.6 | 5.4 | 5.3 |

Checks against the sources:
- The rectangle meets the film formula to 0.11 % or better.
- The 10 nm film at p = 0 comes out at 4.57. The measured 3.48 ± 0.26 needs p = 0.24 to 0.41.
- The paper's copper line, against a square line with p = 0 and grains R 0.2 (p = 0.5 and R 0.4 in brackets):

| cross-section | paper's line | model |
|---|---|---|
| 100 nm² | 10.9 | 10.3 (10.4) |
| 389 nm² | 6.4 | 6.1 (6.2) |
| 960 nm² | 4.5 | 4.5 (4.6) |

**The films and the ribbons**, μΩ cm at 300 K. The film fits, with a bulk mean free path of 1 nm; 0 and 2 nm change G_s by 4 % and ρ_b by under 0.2 %:

| fitted to | ρ_b | G_s (S) | ρ at 1.5 nm, model/data | ribbon 6.2 × 1.5 foretold | 6.2 over 250 nm, foretold |
|---|---|---|---|---|---|
| Fig. 1E (1.5 to 80 nm) | 230 | 0.0045 | 30/36 | 24.8 | 0.83 |
| Fig. 3D (Hall bars, 4.3 to 80 nm) | 254 | 0.0069 | 20.4/36 | 16.7 (wide 20.4) | 0.82 |
| the paper's own split | about 280 | 0.0073 | | | |

The ribbons as measured. The trend is the b/a of 1/ρ = a + b/w, in nm with 95 % bootstrap limits; a positive value means the ribbon falls as it narrows:

| series | under 12 nm | 12–25 | 25–45 | 45–90 | 90–160 | over 160 | b/a |
|---|---|---|---|---|---|---|---|
| NbP 1.5 nm (extracted) | 20.4 | 25.3 | 27.7 | 30.1 | 35.9 | 36.4 | +5.70 [4.99, 7.00] (a) |
| stack 1.5 nm (measured) | 53.7 | 54.8 | 53.8 | 52.9 | 54.7 | 53.6 | 0.00 [−0.29, 0.29] |
| NbP 5 nm | – | 54.2 | 53.0 | 57.7 | 62.6 | 61.1 | +2.60 [1.72, 4.01] |
| stack 5 nm | – | 69.6 | 63.7 | 64.9 | 65.8 | 63.6 | −1.36 [−1.81, −0.76] |
| NbP 10 nm | – | 96.8 | 93.8 | 89.3 | 97.8 | 96.5 | −0.40 [−1.09, 0.44] |
| stack 10 nm | – | 100.6 | 94.0 | 86.5 | 89.8 | 86.9 | −3.02 [−3.43, −2.56] |

(a) The fit is unweighted, so the wide ribbons pull on it. The independent check found +8.3 [6.9, 10.4] when weighted with the paper's own error formula and a fitted scatter.

The 7 narrowest over the 7 widest:
- NbP: 0.56 (20.4/36.3) at 1.5 nm, 0.88 at 5 nm, 1.00 (97.1/97.3) at 10 nm;
- stack: 1.01, 1.10 and 1.17.

The 1.5 nm stack checked by length: its resistance against length at 43, 64, 108, 185 and 305 nm gives 53.3 to 53.9 μΩ cm, assuming the stack is 4.9 nm thick.

The paper's extraction comes back to the digit with the seed taken as 63.3 + 1008/w μΩ cm (a fit to the seed ribbons alone; 186 measured at 8.6 nm, 226 by the fit at 6.2 nm). This is an unweighted A + B/w fit, not the Fuchs–Sondheimer and Mayadas–Shatzkes curve the paper describes, which tends to 56.3 rather than 63.3. The independent check found that every implied seed lies within 0.23 μΩ cm of it. It also found that other smooth fits to the seed ribbons (A + B/wⁿ, A + B/w + C/w², the paper's own form) give the same fall: 0.57 to 0.58 for the 7 narrowest over the 7 widest, against 1.02 with the seed held wide.

The paper's ± 4.1 is 23 % of 18. Of that, 19 % is the 1.2 nm width error on a 6.2 nm ribbon, carried through its formula (the independent check redid it: 17.95 ± 4.23). It does not include the choice of seed model.

The 1.5 nm NbP under other choices of seed:

| seed taken as | narrowest | mean under 12 nm | over 160 nm | b/a (nm) |
|---|---|---|---|---|
| the fit, as the paper | 18.0 | 20.4 | 36.4 | +5.70 |
| its rise halved | 20.0 | 23.2 | 38.0 | +4.90 |
| held at its wide value | 33.4 | 40.2 | 39.9 | +0.01 [−0.67, 0.77] |

What the walls must carry to match the 1.5 nm ribbons (a fit to the ribbons, not a foretelling):
- q = 2.6 times a surface's share through the Fig. 1E fit, with an rms misfit of 13 % against a scatter of 6 %.
- 3.8 times from the ribbons alone, where 1/ρ = a + b/w gives an edge of 0.0124 S nm, which is 0.0083 S per nm of a 1.5 nm wall.
- The independent check found 4.6 to 5.2 times when matched at the narrow end instead of over all ribbons (7 narrowest over 7 widest, or the 6.2 nm ribbon over the wide mean).
- The paper itself fits r_s ≈ 3 at 1.5 nm, 1 at 5 nm and 1/3 at 10 nm. So the wall factor it needs changes ninefold with thickness and is not a property of one kind of surface.

At the films' surface mobility scaled to 300 K (2.9 cm²/Vs, from G_s(300 K)/G_s(5 K) = 0.0073/0.024), that is:
- as a density: 2.5 to 3.6 × 10²³ cm⁻³ in a 0.5 nm skin, against about 8.5 × 10²² for copper (from memory);
- as a mobility: 7 to 11 cm²/Vs at half the paper's surface density per wall.

As a check of the paper's numbers: e·n_s·μ_s = 0.015 S against 0.024 S read from its Fig. 3F at 5 K.

The shapes ρ(w)/ρ(wide):
- **Sheet walls** foretell 0.58 at the narrowest 10 nm ribbon against 1.02 measured. No dead layer up to 3 nm brings it over 0.71.
- **Edges as lines** of fixed conductance with a dead layer of 1 nm fit 10 nm (rms 0.063 against a scatter of 0.036), but then put 1.5 nm at 0.68 against 0.49.
- **Jointly over 1.5, 5 and 10 nm**, sheet walls do best at q = 1, d = 0 (rms 0.127). Lines do best at g = 0.030 S nm with d = 2.5 nm (rms 0.073, scatters 0.036 to 0.058). That d is the edge of the allowed range and leaves 1.2 nm of the 6.2 nm ribbon.

**The lattice** (h/e² × site; U = 1; length 10 to 160 sites; 32 draws). With smooth walls, ρ(W) is given; for rough walls the factor over smooth (removed sites / disordered layer):

| | W 4 | 6 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|---|
| metal T 4, E −2.15, smooth | 0.029 | 0.056 | 0.045 | 0.048 | 0.044 | 0.043 | 0.043 |
| rough over smooth | localised | 9.3 / 7.5 | 4.9 / 3.7 | 2.6 / 2.5 | 2.2 / 2.0 | 1.8 / 1.6 | 1.6 / 1.5 |
| Weyl T 4, E 0.4, smooth (seed 179; seed 2) | 0.041; 0.041 | 0.019; 0.018 | 0.023; 0.022 | 0.064; 0.063 | 0.054; 0.055 | | |
| rough over smooth | 1.6 / 17 | 2.5 / 40 | 1.4 / 16 | 0.9 / 4.1 | 1.3 / 5.9 | | |
| Weyl T 4, E 0.1, smooth (179; 2; 5 at length 240) | 0.023; 0.025; 0.020 | 0.018; 0.021 | 0.012; 0.016; 0.015 | 0.016; 0.019 | 0.028; 0.020; 0.029 | | |
| Weyl T 6, E 0.4, smooth | 0.021 | 0.016 | 0.021 | 0.059 | | | |
| Weyl T 2, E 0.4, smooth | 0.004 | 0.003 | 0.025 | 0.046 | 0.035 | 0.049 | |

Clean channels for the Weyl ribbons at T = 4, E = 0.4: 4, 6, 6, 6 and 8 at W 4 to 16, of which 4, 5, 5, 3 are wall states at W 4, 8, 16. At T = 2, E = 0.1 there are only 2, both wall states, at every width. There the ribbon is near ballistic for W ≥ 6, with mean conductance 1.99 to 2.00 of 2 at length 160 sites. That holds at U = 1 with smooth walls, with removed sites and with a disordered layer, and at U = 2 with smooth walls and removed sites from W 8. At U = 2 with a disordered layer it holds only from W 16 (1.30 to 1.76 at W 6 to 12). At W = 4 the two walls meet and it localises.

Variants at T = 4, E = 0.1, removed sites over smooth, at W 6 to 16:
- λ = 0: 0.6 to 0.85;
- λ = 0.8: 1.4 to 4.0;
- the two-band model alone (time reversal broken): 0.5 to 0.8.

**(1) holds.**

**(2) holds in part.**
- The Hall-bar fit gives a bulk of 254 μΩ cm, not 270 to 300, and a surface of 0.0067 to 0.0070 S. It foretells 20.4 at 1.5 nm against 36.
- The Fig. 1E fit gives a surface of 0.0043 to 0.0046 S, as foretold. Even so, no single sheet conductance fits Fig. 1E: 30 against 36 at 1.5 nm, 69 against 58 at 4.3 nm.

**(3) holds.**
- The foretold ribbon is 24.8 at 6.2 × 1.5 nm, against the paper's 18 ± 4.1. Its fall is 0.83 of the wide ribbon against 0.49 measured.
- The walls must carry 2.6 to 3.8 times a surface's share: 4.6 to 5.2 matched at the narrow end (the independent check), and about 3 by the paper's own fit. As a density at the films' own mobility that is 3 to 4 times copper's; as a mobility at their density it is 2.5 to 3.6 times theirs.
- The Hall-bar fit lands at 16.7 for the 6.2 nm ribbon, inside 18 ± 4.1, but for the wrong reason: it puts the wide ribbon at 20 against 36.

**(4) holds as to the data and the sheet walls; the mending by a dead layer is refuted.**
- The 10 nm NbP as the paper extracts it is flat (7 narrowest 97.1, 7 widest 97.3), though the paper's text says it rises below about 30 nm. It rises only against a dip in the 45–90 nm bin (89.3). What rises as it narrows is the 10 nm stack, from 87 to 101.
- The widths already have about 7 nm of side-wall oxide taken off, so a dead layer of 2.5 nm per wall would come on top of that.
- No sheet-wall model with a dead layer fits 10 nm.
- Edges as lines plus a dead layer fit the three thicknesses only at d = 2.5 nm, the edge of the range, with an edge 2.4 times the 1.5 nm ribbons' own.

**(5) holds, and more strongly than foretold.**
- The 1.5 nm stack is flat to ±2 % from 6 to 290 nm, by width and by length.
- With the seed held at its wide value, the extracted NbP is flat as well (+0.01 nm).
- The whole fall from 36 to 18 is the same statement as "the stack stays flat while a bare seed ribbon's resistivity triples". Whether the seed under NbP narrows as a bare seed ribbon does cannot be measured, as the paper itself says. Its Pt/Nb controls check the subtraction against thickness, not width.
- The paper reads the flat stack the other way: a seed only capped by NbP would still get worse as it narrows. That holds only if the seed under NbP has the bare seed's wall scattering, which is the same untested assumption.

**(6) holds.** The clean transmission equals the state count to 10⁻⁶. The recursion agrees to 10 digits with a direct inversion of the whole device. Time reversal holds to 0, and the nodes sit at kx = ky = 0, kz = ±1.369 with a linear gap. Two things to note:
- With λ = 0.3 the nodes sit at E = ±0.358, and a further touching appears at E = 0 off the axis.
- The first joining term tried, λ sin k_y s_x σ_x, left a touching at E = 0 on the plane k_y = 0, with a gap growing as the square of the distance. It was replaced before any transport run.

**(7) holds for smooth walls but not for the factors foretold.**
- With smooth walls the metal is flat: 0.043 to 0.056 at T = 4, W ≥ 6.
- Rough walls give the copper-like rise as it narrows, but at W = 4 the metal localises, and at W = 24 the factor is 1.6 to 1.8, not under 1.3.

**(8) refuted as written.** The Weyl ribbon does fall as it narrows, but in steps that follow its bulk channels, not as 1/W:
- **T = 4, E = 0.4:** from 0.054 to 0.018 to 0.023, about a third, from W 16 to 6–8. Seeds 179 and 2 agree to 0.002. The independent check found that a third seed (11, lengths to 200) gives 0.021, 0.023, 0.049 and 0.052 at W 6, 8, 12 and 16. So the step itself holds, but the W 12 value does not (0.049 against 0.063, about 2.3 combined standard errors; it sits on the step).
- **T = 6:** from 0.059 to 0.016.
- **T = 2, E = 0.4:** from 0.035 to 0.049 down to 0.003.
- **Narrowest, W = 4:** it rises again.
- **T = 2, E = 0.1:** with one Kramers pair per wall and no bulk channel, nothing falls. The ribbon is ballistic, and there is no resistivity to speak of.
- **Thickness:** the fall persists at T = 6, so the model gives no 10 nm reversal, as foretold.

Roughness:
- **Removed wall sites** raise the Weyl ribbon less than the metal: 0.8 to 2.9 times against 2.2 to 10 at W 6 to 16. They raise it not at all when λ = 0 or when there is one pair per wall.
- **A disordered outer layer** raises it more than the metal at W 6 to 16: 4 to 40 times at E 0.1 and 0.4 (1.6 to 6 at E 0.7), against 1.6 to 7.5 for the metal at either energy. The wall states live in that layer.

The independent check, with its own Weyl models, disorder 1.5 and 3, other energies and seeds, found:
- **Steps.** The same steps appear when the arc states sit on the top and bottom faces instead of the walls, so the steps are not evidence for side-wall states.
- **Time reversal kept.** With spin-mixing disorder the narrow ribbons are flat, not falling.
- **Roughness.** Removed wall sites hurt the Weyl ribbon less than the metal, most clearly at the wide end. A disordered outer layer hurts it as much or more.

So "insensitive to roughness" holds in this model for missing atoms at the walls. It does not hold for a disordered skin such as an oxide, except where a single protected pair per wall carries everything.

What this means for the claim:
- **Copper.** Copper's classical size effect is as large as said. Here it is 26 to 66 μΩ cm at 6 × 1.5 nm with grains the size of the thickness (R 0.2 to 0.4), and 11 to 25 without grains. The independent check found 11 to 84 over p 0 to 0.5 and grain settings up to R 0.5. NbP's 18 is below copper's model at that size unless copper's walls are half specular and either grain-free (11.4) or with grains as wide as the line and weak reflection (15.1, the independent check).
- **The width trend.** The 1.5 nm trend in the ribbons rests wholly on the seed taken off. The measured stack does not change with width (7 narrowest over 7 widest 1.01), and the 5 and 10 nm stacks get worse as they narrow (1.10 and 1.17). The paper says so itself: its extracted resistivity "relies, by necessity, on the model used".
- **The film model.** A film model with the films' own surface carries a third of the extracted fall. The rest needs side walls three to five times as conductive per unit height as the top and bottom. The paper's own fit needs a factor of 3 at 1.5 nm but 1/3 at 10 nm.
- **The lattice.** A Weyl lattice gives a resistivity that falls with narrowing, and protection against missing wall atoms. It gives both through quantised bulk channels and protected wall pairs, in ribbons a few sites across. It does not give the 10 nm reversal, and it is hurt more than a metal by a disordered skin. An independent model gives the same steps with the arc states on the top and bottom faces only, so the steps are not evidence for side-wall states.

Not tested and so not claimed:
- **The material.** The films are noncrystalline, and the lattice tests the proposed mechanism in a crystal, not NbP.
- **Scale.** The lattice ribbons are 2 to 6 sites thick with an arbitrary lattice constant. No mapping to nanometres or μΩ cm was attempted.
- **Temperature.** Phonons and heat are absent from the lattice. Its near-ballistic ribbons say nothing about 300 K.
- **The seed.** Whether the seed under NbP has the bare seed ribbons' size effect, which the paper says cannot be measured.
- **The 10 nm claim.** The paper's Supplementary Information states it, but its main text was not read. Its Supplementary Fig. 19 and its calculations with oxidised walls (Supplementary Note 9: static spectra, not transport) were read only as captions and text.
- **The film figures** were read by eye from the PDF, so the film fit carries about 2 % of full scale in each point.
