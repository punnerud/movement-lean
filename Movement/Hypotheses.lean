import Mathlib

/-!
# What Lean says about the hypotheses (HYPOTHESES.md)

The numerical tests are in `analyzer/hypotheses.py`; these are the exact
statements under them.

* H1: the recoil of a single nucleus, the `1/2` that the coefficient of the
  nuclei-at-rest error tends to;
* H4, H7: the contact (Darwin) term and the spin-orbit term both carry the
  factor `g − 1`; with `g − 2 = α/π` this is the anomalous moment's part of
  the Lamb shift, `α³/12π` hartree for 2S½ − 2P½;
* H5: equal sharing when the total momentum is held at zero, `(1 − mᵢ/M) T`;
* H13: one link of a whip doubles the speed at most and never gains energy;
* H15: squeezing light or a ball between walls keeps frequency × gap or
  speed × gap, exactly;
* H16: a sudden pull on a pendulum does not keep energy over frequency;
  de Broglie's clock keeps step with its wave, which gives `λ = h/p`;
* H20–H22: a spin left behind flips with `sin²(θ/2)`; frequent checks
  freeze a driven system (Zeno); a flip at `τ` brings all spins back at `2τ`;
* H10: the spreading of a walk is a double sum of the velocity correlation
  (Green–Kubo, discrete), so each new step adds `C 0 + 2 Σ C (k+1)`.
-/

namespace Movement

open Finset Filter Topology

/-! ### H1: the recoil of the nucleus -/

/-- **The recoil coefficient.** A light particle (mass 1) bound to a nucleus of
mass `M` has the energy of reduced mass `M/(1+M)`, `−(M/(1+M))/2` instead of
`−1/2`. The difference times `M` is `1/2 − 1/(2(1+M))`. -/
theorem recoil_coefficient {M : ℝ} (hM : 0 < M) :
    M * (-(M / (1 + M)) / 2 - (-1 / 2)) = 1 / 2 - 1 / (2 * (1 + M)) := by
  have h : (1 + M) ≠ 0 := by linarith
  field_simp
  ring

/-- ... and it tends to `1/2` as the nucleus gets heavy. -/
theorem recoil_limit :
    Tendsto (fun M : ℝ => 1 / 2 - 1 / (2 * (1 + M))) atTop (𝓝 (1 / 2)) := by
  have h : Tendsto (fun M : ℝ => 2 * (1 + M)) atTop atTop :=
    Tendsto.const_mul_atTop (by norm_num : (0 : ℝ) < 2)
      (tendsto_atTop_add_const_left _ 1 tendsto_id)
  have h2 : Tendsto (fun M : ℝ => 1 / (2 * (1 + M))) atTop (𝓝 0) :=
    (tendsto_inv_atTop_zero.comp h).congr (fun M => by simp only [Function.comp, one_div])
  have h3 := (tendsto_const_nhds (x := (1 / 2 : ℝ))).sub h2
  rw [sub_zero] at h3
  exact h3

/-! ### H4 and H7: the factor `g − 1` -/

/-- **Darwin plus Pauli.** The contact term of the Dirac electron has the
coefficient `1/8` (times `ħ²∇²V/m²c²`); an anomalous moment `a` (`g = 2 + 2a`)
adds `a/4` through the Pauli term. Together: `(g − 1)/8`. A circulating point
charge has `g = 1`, and then nothing is left. -/
theorem contact_term_factor (a : ℝ) : (1 : ℝ) / 8 + a / 4 = ((2 + 2 * a) - 1) / 8 := by
  ring

/-- **Spin-orbit plus Thomas.** The spin-orbit coupling is `g/2` from the moment
minus `1/2` from Thomas precession (times `(1/r) dV/dr L·S / m²c²`):
`(g − 1)/2`, the same factor. -/
theorem spin_orbit_factor (g : ℝ) : g / 2 - 1 / 2 = (g - 1) / 2 := by
  ring

/-- The two vanish together, and only at `g = 1`. -/
theorem contact_and_spin_orbit_vanish_together (g : ℝ) :
    (g - 1) / 8 = 0 ↔ (g - 1) / 2 = 0 := by
  constructor <;> intro h <;> linarith

/-- **The anomalous moment's part of the Lamb shift (H7).** In hartree, with
`|ψ₂ₛ(0)|² = 1/8π` and for 2p½ `⟨1/r³⟩ = 1/24`, `⟨L·S⟩ = −1`: the contact term
`(g − 1)(π/2)α²|ψ(0)|²` and the spin-orbit term `(g − 1)(α²/2)⟨1/r³⟩⟨L·S⟩`.
The part beyond `g = 2` in 2S½ − 2P½ is `(g − 2) α²/12`, and with
`g − 2 = α/π` it is `α³/12π` (67.8 MHz). -/
theorem lamb_anomalous_part {α g : ℝ} (hπ : Real.pi ≠ 0) (hg : g - 2 = α / Real.pi) :
    ((g - 2) * (Real.pi / 2) * α ^ 2 * (1 / (8 * Real.pi)))
      - ((g - 2) * (α ^ 2 / 2) * (1 / 24) * (-1)) = α ^ 3 / (12 * Real.pi) := by
  rw [hg]
  field_simp
  ring

/-! ### H5: equal sharing at fixed total momentum -/

/-- **Equal sharing with the total momentum held at zero.** Velocities `vᵢ`
independent with `⟨vᵢvⱼ⟩ = δᵢⱼ T/mᵢ` (equal sharing), then the motion of the
centre of mass taken out, `wᵢ = vᵢ − P/M` with `P = Σ mⱼvⱼ`, `M = Σ mⱼ`.
Expanding `⟨mᵢwᵢ²⟩` gives `(1 − mᵢ/M) T`: a heavy ball gets less than a light
one, as the ring simulation measured (0.3218 against 0.3223 predicted). -/
theorem fixed_momentum_share {n : ℕ} (m : Fin n → ℝ) (T : ℝ) (hm : ∀ i, 0 < m i)
    (i : Fin n) :
    m i * (T / m i - 2 / (∑ j, m j) * (∑ j, m j * (if i = j then T / m i else 0))
      + 1 / (∑ j, m j) ^ 2 * ∑ j, ∑ k, m j * m k * (if j = k then T / m j else 0))
      = (1 - m i / ∑ j, m j) * T := by
  have hpos : 0 < ∑ j, m j := Finset.sum_pos (fun j _ => hm j) ⟨i, Finset.mem_univ _⟩
  have hi : m i ≠ 0 := (hm i).ne'
  have h1 : ∑ j, m j * (if i = j then T / m i else 0) = T := by
    rw [Finset.sum_eq_single i]
    · rw [if_pos rfl]
      field_simp
    · intro j _ hj
      rw [if_neg (Ne.symm hj), mul_zero]
    · intro h
      exact absurd (Finset.mem_univ i) h
  have h2 : ∑ j, ∑ k, m j * m k * (if j = k then T / m j else 0) = T * ∑ j, m j := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    have hj : m j ≠ 0 := (hm j).ne'
    rw [Finset.sum_eq_single j]
    · rw [if_pos rfl]
      field_simp
    · intro k _ hk
      rw [if_neg (Ne.symm hk), mul_zero]
    · intro h
      exact absurd (Finset.mem_univ j) h
  rw [h1, h2]
  have hM : (∑ j, m j) ≠ 0 := hpos.ne'
  field_simp
  ring

/-! ### H10: Green–Kubo, discrete -/

/-- **One more step of the walk.** If the steps have the correlation
`⟨vᵢvⱼ⟩ = C |i − j|`, the mean square of their sum is the double sum of `C`.
Adding step `n` adds `C 0 + 2 Σ_{k<n} C (k+1)`. -/
theorem green_kubo_step (C : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range (n + 1), ∑ j ∈ range (n + 1), C (Nat.dist i j)
      = ∑ i ∈ range n, ∑ j ∈ range n, C (Nat.dist i j)
        + C 0 + 2 * ∑ k ∈ range n, C (k + 1) := by
  have hrow : ∑ i ∈ range n, C (Nat.dist i n) = ∑ k ∈ range n, C (k + 1) := by
    have h := Finset.sum_range_reflect (fun k => C (k + 1)) n
    rw [← h]
    apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.mem_range] at hi
    congr 1
    rw [Nat.dist_eq_sub_of_le hi.le]
    omega
  have hcol : ∑ j ∈ range n, C (Nat.dist n j) = ∑ k ∈ range n, C (k + 1) := by
    rw [← hrow]
    apply Finset.sum_congr rfl
    intro j _
    rw [Nat.dist_comm]
  simp_rw [Finset.sum_range_succ]
  rw [Finset.sum_add_distrib, hrow, hcol, Nat.dist_self]
  ring

/-- **Green–Kubo for the walk.** The mean square displacement after `n` steps
is the sum over steps of `C 0 + 2 Σ_{k<m} C (k+1)`; once `C` has died out,
each step adds the same amount, `2D = C 0 + 2 Σ_k C (k+1)`. Any correlation is
allowed, negative ones (the cage of the ring) included. -/
theorem green_kubo_sum (C : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, ∑ j ∈ range n, C (Nat.dist i j)
      = ∑ m ∈ range n, (C 0 + 2 * ∑ k ∈ range m, C (k + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [green_kubo_step, ih, Finset.sum_range_succ]
    ring

/-! ### H13: the whip -/

/-- **One link of the whip.** A ball of mass `m` and speed `v` hits a ball of
mass `r m` at rest: the elastic formula `2 m₁ u₁ / (m₁ + m₂)` gives the lighter
ball the speed `2 v / (1 + r)`, up to twice as fast. -/
theorem whip_link {m r v : ℝ} (hm : 0 < m) (hr : 0 < r) :
    2 * m * v / (m + r * m) = 2 / (1 + r) * v := by
  have h1 : m + r * m ≠ 0 := by positivity
  have h2 : 1 + r ≠ 0 := by positivity
  field_simp

/-- **A link never gains energy.** The share of the energy the lighter ball
takes is `r (2/(1+r))² = 4r/(1+r)² ≤ 1`, with equality only for `r = 1`. So a
whip of `K` links has the tip speed `(2/(1+r))^K` and at most all the energy:
the speed grows without limit only because the mass at the tip shrinks. -/
theorem whip_energy_share {r : ℝ} (hr : 0 < r) : r * (2 / (1 + r)) ^ 2 ≤ 1 := by
  have h : 0 < (1 + r) ^ 2 := by positivity
  rw [div_pow, mul_div_assoc', div_le_one h]
  nlinarith [sq_nonneg (1 - r)]

/-! ### H15: squeezing light and a ball between two walls -/

/-- **One round trip of light against a mirror coming in.** Light leaves the
fixed mirror at `0` at time `t₀`, when the other mirror (speed `β`, `c = 1`) is
at `1 − β t₀`; it meets it at `t_h = (1 + t₀)/(1 + β)` and is back at `0` at
`t₁ = t_h + (1 − β t_h)`. The gap has then shrunk by `(1 − β)/(1 + β)`. -/
theorem squeeze_light_gap {β t₀ : ℝ} (h : 1 + β ≠ 0) :
    1 - β * ((1 + t₀) / (1 + β) + (1 - β * ((1 + t₀) / (1 + β))))
      = (1 - β * t₀) * (1 - β) / (1 + β) := by
  field_simp <;> ring

/-- ... while the Doppler shift there and back raised the frequency by
`(1 + β)/(1 − β)`: frequency × gap is the same after every round trip, for any
speed of the mirror, not only for a slow one. -/
theorem squeeze_light_cycle {β L ω : ℝ} (h1 : 1 + β ≠ 0) (h2 : 1 - β ≠ 0) :
    (ω * ((1 + β) / (1 - β))) * (L * (1 - β) / (1 + β)) = ω * L := by
  field_simp <;> ring

/-- **The same for a ball.** A ball of speed `v` leaves the fixed wall when the
gap is `L`; the wall coming in at `U` adds `2U`, and when the ball is back the gap
is `L v / (v + 2U)`. Speed × gap is kept, exactly. -/
theorem squeeze_ball_cycle {v U L : ℝ} (h : v + 2 * U ≠ 0) :
    (v + 2 * U) * (L * v / (v + 2 * U)) = v * L := by
  field_simp <;> ring

/-! ### H16: the pendulum pulled in, and de Broglie's clock -/

/-- **A sudden pull, at the bottom of the swing.** Pulling the string in fast
keeps the angular momentum `L² θ'`, so pulling from `L₀ = r² L₁` multiplies `θ'`
by `r⁴`, and the frequency `√(g/L)` by `r`. The swing's energy over its
frequency then grows by `r³` (8 for a string pulled to a quarter). -/
theorem sudden_pull_kinetic {L₁ ω₀ θ' r : ℝ} (hL : L₁ ≠ 0) (hω : ω₀ ≠ 0) (hθ : θ' ≠ 0)
    (hr : r ≠ 0) :
    (L₁ ^ 2 * (θ' * r ^ 4) ^ 2 / 2 / (r * ω₀)) / ((r ^ 2 * L₁) ^ 2 * θ' ^ 2 / 2 / ω₀)
      = r ^ 3 := by
  field_simp <;> ring

/-- **... and at the end of the swing**, where only the height counts
(`g L θ²/2`), it falls by `r³`. Which of the two, or what in between, depends on
when the pull comes: a fast pull does not keep energy over frequency, as the
run showed (from 1/8 to 8). -/
theorem sudden_pull_potential {g L₁ ω₀ θ r : ℝ} (hg : g ≠ 0) (hL : L₁ ≠ 0) (hω : ω₀ ≠ 0)
    (hθ : θ ≠ 0) (hr : r ≠ 0) :
    (g * L₁ * θ ^ 2 / 2 / (r * ω₀)) / (g * (r ^ 2 * L₁) * θ ^ 2 / 2 / ω₀) = 1 / r ^ 3 := by
  field_simp <;> ring

/-- **De Broglie's clock.** A clock moving at `v` with rest frequency `ν₀` ticks
at `ν₀/γ` (time dilation); a wave of frequency `γν₀` and phase velocity `c²/v`
has, at the clock's place `x = v t`, the phase `γν₀ (t − v x / c²)`. The two keep
in step because `1/γ = γ (1 − v²/c²)`. -/
theorem de_broglie_clock {γ v c : ℝ} (hγ0 : γ ≠ 0) (hγ : γ ^ 2 * (1 - v ^ 2 / c ^ 2) = 1) :
    1 / γ = γ * (1 - v ^ 2 / c ^ 2) := by
  symm
  rw [eq_div_iff hγ0]
  linear_combination hγ

/-- **... and the wavelength is `h/p`.** With `ν₀ = m c²/h`, phase velocity over
frequency is `(c²/v)/(γ m c²/h) = h/(γ m v)`. -/
theorem de_broglie_wavelength {h m v c γ : ℝ} (hh : h ≠ 0) (hm : m ≠ 0) (hv : v ≠ 0)
    (hc : c ≠ 0) (hγ : γ ≠ 0) :
    (c ^ 2 / v) / (γ * (m * c ^ 2 / h)) = h / (γ * m * v) := by
  field_simp <;> ring

/-! ### H20–H22: spin turned fast, checks that freeze, echoes -/

/-- **A spin left behind (H20).** A spin along a field that is turned suddenly
by `θ` points at `θ` to it; the probability of finding it flipped is
`(1 − cos θ)/2 = sin²(θ/2)`. -/
theorem spin_flip_half_angle (θ : ℝ) : (1 - Real.cos θ) / 2 = Real.sin (θ / 2) ^ 2 := by
  have h := Real.cos_two_mul (θ / 2)
  rw [show 2 * (θ / 2) = θ by ring] at h
  have h2 := Real.sin_sq_add_cos_sq (θ / 2)
  linarith

/-- **The Zeno limit (H21).** Driven for a fixed time and checked `N` times, a
two-level system stays put with probability `cos(a/N)^(2N)` (`a = ΩT/2`), and
this tends to 1: frequent checks freeze it. (The same kind of limit as
`walk_mode_tendsto`, where the steps were `1/√n` and the limit `e^(−k²/2)`.) -/
theorem zeno_limit (a : ℝ) :
    Tendsto (fun N : ℕ => Real.cos (a / N) ^ (2 * N)) atTop (𝓝 1) := by
  have lower : ∀ᶠ N : ℕ in atTop, 1 - 2 * a ^ 2 / N ≤ Real.cos (a / N) ^ (2 * N) := by
    filter_upwards [eventually_ge_atTop (⌈a ^ 2⌉₊ + 1)] with N hN
    have hN1 : (1 : ℝ) ≤ N := by exact_mod_cast le_trans (Nat.le_add_left 1 _) hN
    have hN0 : (0 : ℝ) < N := by linarith
    have ha2 : a ^ 2 ≤ N := le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (Nat.le_succ _) hN)
    set x := a / (N : ℝ) with hxdef
    have hx2 : x ^ 2 = a ^ 2 / N ^ 2 := by rw [hxdef, div_pow]
    have hx2le : x ^ 2 ≤ 1 / N := by
      rw [hx2, div_le_div_iff₀ (by positivity) hN0]
      nlinarith [mul_le_mul_of_nonneg_right ha2 hN0.le]
    have hsq : x ^ 2 ≤ 1 := le_trans hx2le (by rw [div_le_one hN0]; exact hN1)
    have hx : |x| ≤ 1 := by
      rw [← sq_le_one_iff_abs_le_one]
      exact hsq
    have hc := Real.cos_bound hx
    have h4 : |x| ^ 4 = (x ^ 2) ^ 2 := by
      calc |x| ^ 4 = (|x| ^ 2) ^ 2 := by ring
        _ = (x ^ 2) ^ 2 := by rw [sq_abs]
    rw [h4] at hc
    have hcx : 1 - x ^ 2 ≤ Real.cos x := by
      have := (abs_le.mp hc).1
      nlinarith [sq_nonneg x, mul_le_mul_of_nonneg_left hsq (sq_nonneg x)]
    have hbase : (-2 : ℝ) ≤ -x ^ 2 := by linarith
    have hb := one_add_mul_le_pow hbase (2 * N)
    have hpos : (0 : ℝ) ≤ 1 + -x ^ 2 := by linarith
    have e : (2 : ℝ) * N * (a ^ 2 / N ^ 2) = 2 * a ^ 2 / N := by field_simp <;> ring
    calc 1 - 2 * a ^ 2 / N ≤ 1 + ((2 * N : ℕ) : ℝ) * (-x ^ 2) := by
          rw [hx2]; push_cast; linarith
      _ ≤ (1 + -x ^ 2) ^ (2 * N) := hb
      _ ≤ Real.cos x ^ (2 * N) := pow_le_pow_left₀ hpos (by linarith) _
  have upper : ∀ᶠ N : ℕ in atTop, Real.cos (a / N) ^ (2 * N) ≤ 1 := by
    filter_upwards with N
    rw [pow_mul]
    exact pow_le_one₀ (sq_nonneg _) (Real.cos_sq_le_one _)
  have hl : Tendsto (fun N : ℕ => 1 - 2 * a ^ 2 / (N : ℝ)) atTop (𝓝 1) := by
    have := (tendsto_const_div_atTop_nhds_zero_nat (2 * a ^ 2)).const_sub (1 : ℝ)
    simpa using this
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl tendsto_const_nhds lower upper

/-- **The echo (H22).** A spin with frequency offset `δ` has turned by `δτ` at
the flip; the flip reverses that, and by `2τ` it has turned back by the same
amount: the phase is zero for every `δ`, so all spins meet again. -/
theorem echo_phase (δ τ : ℝ) : -(δ * τ) + δ * (2 * τ - τ) = 0 := by ring

/-! ### H24, H26, H27: crossing levels, orbiting packets, echoes of diffusing spins -/

/-- **Fast crossing jumps (H24).** The Landau–Zener probability of staying in
the crossing level, `exp(−c/v)` with `c = 2πg²/ħ`, tends to 1 as the crossing
rate `v` grows: a fast passage jumps across the gap. -/
theorem landau_zener_fast (c : ℝ) : Tendsto (fun v : ℝ => Real.exp (-c / v)) atTop (𝓝 1) := by
  have h : Tendsto (fun v : ℝ => -c / v) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
  have := (Real.continuous_exp.tendsto 0).comp h
  rw [Real.exp_zero] at this
  exact this

/-- **Slow crossing follows (H24).** The same probability tends to 0 as `v`
goes to 0 from above: a slow passage follows the level and never jumps. -/
theorem landau_zener_slow {c : ℝ} (hc : 0 < c) :
    Tendsto (fun v : ℝ => Real.exp (-c / v)) (𝓝[>] 0) (𝓝 0) := by
  have h1 : Tendsto (fun v : ℝ => c * v⁻¹) (𝓝[>] 0) atTop := Tendsto.const_mul_atTop hc tendsto_inv_nhdsGT_zero
  have h2 : Tendsto (fun v : ℝ => -c / v) (𝓝[>] 0) atBot := by
    refine (tendsto_neg_atTop_atBot.comp h1).congr (fun v => ?_)
    simp [div_eq_mul_inv]
  exact Real.tendsto_exp_atBot.comp h2

/-- **The orbit in the levels (H26).** Neighbouring hydrogen levels
`−1/2n²` are `(2n + 1)/(2n²(n + 1)²)` apart, `≈ 1/n³`: a packet of them
returns every `2π n³`, the Kepler period of the Bohr orbit. -/
theorem rydberg_spacing {n : ℝ} (hn : 0 < n) :
    -(1 / (2 * (n + 1) ^ 2)) - -(1 / (2 * n ^ 2)) = (2 * n + 1) / (2 * n ^ 2 * (n + 1) ^ 2) := by
  have h1 : n + 1 ≠ 0 := by positivity
  field_simp
  ring

/-- **The echo of diffusing spins falls with the cube of the time (H27).** A
walker with diffusion constant `D` in a field gradient `k`, flipped at `τ`,
collects a phase whose variance is `2Dk² ∫₀^{2τ} G(s)² ds`, where `G` is
`−s` before the flip and `−(2τ − s)` after; that is `(4/3) D k² τ³`, and the
echo `exp(−variance/2)` is `exp(−(2/3) D k² τ³)`. -/
theorem echo_cube (D k τ : ℝ) :
    2 * D * k ^ 2 * ((∫ s in (0 : ℝ)..τ, s ^ 2) + ∫ s in τ..2 * τ, (2 * τ - s) ^ 2)
      = 4 / 3 * D * k ^ 2 * τ ^ 3 := by
  have h := intervalIntegral.integral_comp_sub_left (fun s : ℝ => s ^ 2) (2 * τ) (a := τ) (b := 2 * τ)
  rw [h, show 2 * τ - 2 * τ = 0 by ring, show 2 * τ - τ = τ by ring, integral_pow]
  ring

/-! ### H30–H31: the index of refraction from shaken electrons -/

/-- **A driven electron (H30).** In steady swing at the light's frequency `ω`,
`−ω² x = −ω₀² x + f` (spring `ω₀`, push `f` per unit mass): the swing is
`f/(ω₀² − ω²)`, with the field below the spring frequency and against it above. -/
theorem driven_swing {ω ω₀ f x : ℝ} (hne : ω₀ ^ 2 - ω ^ 2 ≠ 0)
    (h : -(ω ^ 2 * x) = -(ω₀ ^ 2 * x) + f) : x = f / (ω₀ ^ 2 - ω ^ 2) := by
  rw [eq_div_iff hne]
  linarith

/-- **Light slowed below the spring frequency (H30).** `n² = 1 + ωp²/(ω₀² − ω²)`
is above 1 when `ω < ω₀`. -/
theorem index_above_one {ω ω₀ ωp : ℝ} (hp : ωp ≠ 0) (h : ω ^ 2 < ω₀ ^ 2) :
    1 < 1 + ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) := by
  have : 0 < ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) := div_pos (by positivity) (by linarith)
  linarith

/-- **Phase faster above it (H30).** For `ω₀² + ωp² < ω²`, `0 < n² < 1`. -/
theorem index_below_one {ω ω₀ ωp : ℝ} (hp : ωp ≠ 0) (h : ω₀ ^ 2 + ωp ^ 2 < ω ^ 2) :
    0 < 1 + ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) ∧ 1 + ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) < 1 := by
  have hd : ω₀ ^ 2 - ω ^ 2 < 0 := by nlinarith [sq_nonneg ωp]
  have hp2 : 0 < ωp ^ 2 := by positivity
  constructor
  · have : ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) > -1 := by
      rw [gt_iff_lt, lt_div_iff_of_neg hd]
      linarith
    linarith
  · have : ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) < 0 := div_neg_of_pos_of_neg hp2 hd
    linarith

/-- **No wave in between (H30).** For `ω₀² < ω² < ω₀² + ωp²`, `n² < 0`: the
light dies away inside and is turned back. -/
theorem index_stop_band {ω ω₀ ωp : ℝ} (h1 : ω₀ ^ 2 < ω ^ 2) (h2 : ω ^ 2 < ω₀ ^ 2 + ωp ^ 2) :
    1 + ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) < 0 := by
  have hd : ω₀ ^ 2 - ω ^ 2 < 0 := by linarith
  have : ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) < -1 := by
    rw [div_lt_iff_of_neg hd]
    linarith
  linarith

/-- **Stiffer springs, smaller index (H31).** Below both spring frequencies, the
polarisation whose electrons are held more stiffly is slowed less: equal
springs in all directions give one index, unequal ones two. -/
theorem stiffer_smaller_index {ω a b ωp : ℝ} (hp : ωp ≠ 0) (ha : ω ^ 2 < a ^ 2) (hab : a ^ 2 < b ^ 2) :
    1 + ωp ^ 2 / (b ^ 2 - ω ^ 2) < 1 + ωp ^ 2 / (a ^ 2 - ω ^ 2) := by
  have hp2 : 0 < ωp ^ 2 := by positivity
  have := div_lt_div_of_pos_left hp2 (by linarith : 0 < a ^ 2 - ω ^ 2) (by linarith : a ^ 2 - ω ^ 2 < b ^ 2 - ω ^ 2)
  linarith

/-! ### H32–H37: fronts, pulses, layers, magnets, harmonics -/

/-- **Nothing outruns the local update (H32).** If each value at the next step
is a function of itself and its two neighbours, with nothing coming from
nothing (`f 0 0 0 = 0`), a disturbance confined to `[a, b]` at the start is
confined to `[a − s, b + s]` after `s` steps. Light and electrons that only
push their neighbours carry no signal faster than their own front, whatever the
crests do. -/
theorem lightcone (f : ℝ → ℝ → ℝ → ℝ) (hf : f 0 0 0 = 0) (u : ℕ → ℤ → ℝ)
    (hu : ∀ s i, u (s + 1) i = f (u s (i - 1)) (u s i) (u s (i + 1))) (a b : ℤ)
    (h0 : ∀ i, (i < a ∨ b < i) → u 0 i = 0) :
    ∀ s : ℕ, ∀ i, (i < a - s ∨ b + s < i) → u s i = 0 := by
  intro s
  induction s with
  | zero => intro i hi; exact h0 i (by simpa using hi)
  | succ n ih =>
    intro i hi
    rw [hu]
    rcases hi with h | h
    · rw [ih (i - 1) (Or.inl (by push_cast at h; omega)), ih i (Or.inl (by push_cast at h; omega)),
        ih (i + 1) (Or.inl (by push_cast at h; omega))]
      exact hf
    · rw [ih (i - 1) (Or.inr (by push_cast at h; omega)), ih i (Or.inr (by push_cast at h; omega)),
        ih (i + 1) (Or.inr (by push_cast at h; omega))]
      exact hf

/-- **The group index (H33).** A pulse moves at `dω/dk`; with `k = ω n(ω)`
(`c = 1`), `dk/dω = n + ω n'`, which near a resonance is far above `n`. -/
theorem group_index {n : ℝ → ℝ} {n' ω : ℝ} (h : HasDerivAt n n' ω) :
    HasDerivAt (fun w => w * n w) (n ω + ω * n') ω := by
  have := (hasDerivAt_id' ω).mul h
  convert this using 1
  ring

/-- **Reflections in step (H35).** Where a half wavelength fits between the
sheets (`ω n d = π`), the round trip between neighbouring sheets turns the
phase by a whole turn, so all the small reflections add up. -/
theorem bragg_in_step {ω n d : ℝ} (h : ω * n * d = Real.pi) :
    Complex.exp (2 * ((ω * n * d : ℝ) : ℂ) * Complex.I) = 1 := by
  rw [h]
  exact Complex.exp_two_pi_mul_I

/-- **Two circular indices in a magnetic field (H36).** With `a = ω₀² − ω²` and
`c = ω ω_c`, the two circular waves differ by `n₊² − n₋² = 2 ωp² c / (a² − c²)`,
which vanishes with the field. -/
theorem faraday_split {a c p : ℝ} (h1 : a - c ≠ 0) (h2 : a + c ≠ 0) :
    (1 + p / (a - c)) - (1 + p / (a + c)) = 2 * p * c / (a ^ 2 - c ^ 2) := by
  have h3 : a ^ 2 - c ^ 2 ≠ 0 := by
    have : a ^ 2 - c ^ 2 = (a - c) * (a + c) := by ring
    rw [this]; exact mul_ne_zero h1 h2
  field_simp
  ring

/-- **The third harmonic and the Kerr shift (H37).** `cos³ x = (3 cos x + cos 3x)/4`:
a spring force `b P³` driven at `ω` answers partly at `3ω` and partly at `ω`,
the latter stiffening the spring by `(3/4) b P₀²` on average. -/
theorem cube_harmonics (x : ℝ) : Real.cos x ^ 3 = (3 * Real.cos x + Real.cos (3 * x)) / 4 := by
  rw [Real.cos_three_mul]
  ring

/-! ### H38–H39: mass from a filled space, light on light -/

/-- **Light in a plasma has a mass (H38).** With `n² = 1 − ωp²/ω²` and `k = nω`,
`ω² − k² = ωp²`: the energy–momentum relation of a particle of mass `ωp`. -/
theorem plasma_mass {ω ωp n k : ℝ} (hω : ω ≠ 0) (hn : n ^ 2 = 1 - ωp ^ 2 / ω ^ 2) (hk : k = n * ω) :
    ω ^ 2 - k ^ 2 = ωp ^ 2 := by
  rw [hk, mul_pow, hn]
  field_simp
  ring

/-- **A massive particle moves at `p/E` (H38).** For `E(p) = √(p² + m²)`,
`dE/dp = p/E`: below light speed for any `m ≠ 0`. -/
theorem massive_group_velocity {m p : ℝ} (hm : m ≠ 0) :
    HasDerivAt (fun q => Real.sqrt (q ^ 2 + m ^ 2)) (p / Real.sqrt (p ^ 2 + m ^ 2)) p := by
  have hpos : 0 < p ^ 2 + m ^ 2 := by positivity
  have h := ((hasDerivAt_pow 2 p).add_const (m ^ 2)).sqrt hpos.ne'
  convert h using 1
  field_simp
  ring

/-- **A single beam does not act on itself (H39).** For a plane wave, `B` is `E`
turned by a right angle about the direction of travel, with the same size:
both invariants of the field vanish, and so does every vacuum correction built
from them. -/
theorem plane_wave_invariants (e₂ e₃ : ℝ) :
    let E : Fin 3 → ℝ := ![0, e₂, e₃]
    let B : Fin 3 → ℝ := ![0, -e₃, e₂]
    (∑ i, E i ^ 2) - (∑ i, B i ^ 2) = 0 ∧ ∑ i, E i * B i = 0 := by
  simp [Fin.sum_univ_three]
  constructor <;> ring

/-! ### H46: drift and trembling share the speed of light -/

/-- **The velocity triangle (H46).** For a Dirac particle with `E² = p² + m²`
(`c = 1`), the drift `p/E` and the trembling `m/E = 1/γ` are the diagonal and
off-diagonal parts of a velocity whose square is 1: `(p/E)² + (m/E)² = 1`, the
light clock's triangle. -/
theorem velocity_triangle {p m E : ℝ} (hE : E ≠ 0) (h : E ^ 2 = p ^ 2 + m ^ 2) :
    (p / E) ^ 2 + (m / E) ^ 2 = 1 := by
  rw [div_pow, div_pow, ← add_div, ← h]
  exact div_self (pow_ne_zero 2 hE)

/-- **The orbit's share (H46).** The Dirac ground state energy
`√(1 − (Zα)²)` (in units of `mc²`) and the Bohr speed `Zα` (in units of `c`)
are the two sides of the same triangle: what the orbit takes, the inner clock
loses, and at `Zα = 1` nothing is left. -/
theorem orbit_share {v : ℝ} (hv : v ^ 2 ≤ 1) : Real.sqrt (1 - v ^ 2) ^ 2 + v ^ 2 = 1 := by
  rw [Real.sq_sqrt (by linarith)]
  ring

/-! ### H47–H48: always at c; mass as turning; one length -/

/-- **Forward minus backward (H47).** In the basis of right- and left-movers
the positive-energy state at momentum `k` has weights `(E + k)²` and `m²`
(unnormalised); the excess of right over left is `k/E`, the particle's speed. -/
theorem right_minus_left {E k m : ℝ} (hE : E ≠ 0) (hm : m ≠ 0) (h : E ^ 2 = k ^ 2 + m ^ 2) :
    ((E + k) ^ 2 - m ^ 2) / ((E + k) ^ 2 + m ^ 2) = k / E := by
  have hm2 : 0 < m ^ 2 := by positivity
  have hd : (E + k) ^ 2 + m ^ 2 ≠ 0 := (by have := sq_nonneg (E + k); linarith : (0 : ℝ) < (E + k) ^ 2 + m ^ 2).ne'
  rw [div_eq_div_iff hd hE]
  linear_combination (E + k) * h

/-- **Two massless things have a mass together (H47).** Two photons of energy
`ε` going opposite ways, seen from a frame moving at `v` (`g = γ`,
`g²(1 − v²) = 1`): energies `εg(1 ± v)`, and `E² − P² = (2ε)²` whatever `v`:
together they are a particle of mass `2ε`. -/
theorem two_photon_mass {ε g v : ℝ} (h : g ^ 2 * (1 - v ^ 2) = 1) :
    (ε * g * (1 + v) + ε * g * (1 - v)) ^ 2 - (ε * g * (1 + v) - ε * g * (1 - v)) ^ 2 = (2 * ε) ^ 2 := by
  have e : (ε * g * (1 + v) + ε * g * (1 - v)) ^ 2 - (ε * g * (1 + v) - ε * g * (1 - v)) ^ 2
      = 4 * ε ^ 2 * (g ^ 2 * (1 - v ^ 2)) := by ring
  rw [e, h]
  ring

/-- **One length (H39, H46, H48).** The critical field `E_c = m²c³/(eħ)` does
the work `mc²` on a charge `e` across the length `ħ/mc`, the length of the
trembling and the range of a force carried by a particle of mass `m`. -/
theorem critical_field_work {e m c ħ : ℝ} (he : e ≠ 0) (hm : m ≠ 0) (hc : c ≠ 0) (hh : ħ ≠ 0) :
    e * (m ^ 2 * c ^ 3 / (e * ħ)) * (ħ / (m * c)) = m * c ^ 2 := by
  field_simp

/-! ### H49–H50: the triangle as a split of energy; a particle made of vibration -/

/-- **The triangle as energy (H49).** For light in a plasma (`n² = 1 − ωp²/ω²`)
the energies per field amplitude squared are: electric 1, magnetic `n²`,
electrons' motion `ωp²/ω²`. The last two add up to the first: half the energy
is electric, and `v² + 1/γ² = 1` is how the other half is split between what
travels and what vibrates on the spot. -/
theorem plasma_energy_split {ω ωp n : ℝ} (hn : n ^ 2 = 1 - ωp ^ 2 / ω ^ 2) :
    n ^ 2 + ωp ^ 2 / ω ^ 2 = 1 := by
  rw [hn]; ring

/-- **Never at the wave speed (H50).** A kink of rest energy `M ≠ 0` with
momentum `p` moves at `p/√(p² + M²)`, below the chain's wave speed 1 however
long it is pushed. -/
theorem kink_below_wave_speed {p M : ℝ} (hM : M ≠ 0) : |p / Real.sqrt (p ^ 2 + M ^ 2)| < 1 := by
  have hM2 : 0 < M ^ 2 := by positivity
  have hpos : 0 < p ^ 2 + M ^ 2 := by positivity
  have hs : 0 < Real.sqrt (p ^ 2 + M ^ 2) := Real.sqrt_pos.mpr hpos
  rw [abs_div, abs_of_pos hs, div_lt_one hs]
  calc |p| = Real.sqrt (p ^ 2) := (Real.sqrt_sq_eq_abs p).symm
    _ < Real.sqrt (p ^ 2 + M ^ 2) := Real.sqrt_lt_sqrt (sq_nonneg p) (by linarith)

/-! ### H51–H52: one formula in three places; the wave's equal sharing -/

/-- **Landau–Zener for a Dirac particle (H51).** Levels `±Ft` cross at the rate
`v = 2F` with the coupling `g = m`: the exponent `2πg²/v` of H24 is `πm²/F`. -/
theorem dirac_crossing_exponent (m F : ℝ) :
    2 * Real.pi * m ^ 2 / (2 * F) = Real.pi * m ^ 2 / F := by
  rw [mul_assoc, mul_div_mul_left _ _ (two_ne_zero)]

/-- **Schwinger's exponent (H51).** With the force `F = eE` the exponent is
`π E_c / E`, `E_c = m²/e` the critical field of H39 (`ħ = c = 1`). -/
theorem schwinger_exponent (m e E : ℝ) :
    Real.pi * m ^ 2 / (e * E) = Real.pi * (m ^ 2 / e) / E := by
  rw [mul_div_assoc, mul_div_assoc, div_div]

/-- **The wave's equal sharing (H52).** Per `E²/2` of electric energy a
travelling wave in the spring medium (`n² = 1 + ωp²/(ω₀² − ω²)`) carries
`n²` magnetic, `ω²ωp²/(ω₀² − ω²)²` in the electrons' motion and
`ω₀²ωp²/(ω₀² − ω²)²` in the springs: electric + springs = magnetic + motion. -/
theorem wave_virial {ω ω₀ ωp n : ℝ} (h : ω₀ ^ 2 - ω ^ 2 ≠ 0)
    (hn : n ^ 2 = 1 + ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2)) :
    1 + ω₀ ^ 2 * ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) ^ 2 = n ^ 2 + ω ^ 2 * ωp ^ 2 / (ω₀ ^ 2 - ω ^ 2) ^ 2 := by
  rw [hn]
  field_simp <;> ring

/-! ### Koide's relation as geometry -/

/-- **Koide's quantity lies between 1/3 and 1.** With `a, b, c` the square
roots of three masses, `(a² + b² + c²)/(a + b + c)²` is at least 1/3 (all
equal) and below 1 (one mass only). -/
theorem koide_range {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    1 / 3 ≤ (a ^ 2 + b ^ 2 + c ^ 2) / (a + b + c) ^ 2 ∧
      (a ^ 2 + b ^ 2 + c ^ 2) / (a + b + c) ^ 2 < 1 := by
  have hs : 0 < (a + b + c) ^ 2 := by positivity
  constructor
  · rw [le_div_iff₀ hs]
    nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (a - c)]
  · rw [div_lt_one hs]
    nlinarith [mul_pos ha hb, mul_pos hb hc, mul_pos ha hc]

/-- **2/3 is 45 degrees.** The squared cosine of the angle between
`(a, b, c)` and `(1, 1, 1)` is `(a + b + c)²/(3(a² + b² + c²))`; Koide's value
2/3 makes it 1/2. -/
theorem koide_is_45_degrees {a b c : ℝ} (hS : a + b + c ≠ 0)
    (h : (a ^ 2 + b ^ 2 + c ^ 2) / (a + b + c) ^ 2 = 2 / 3) :
    (a + b + c) ^ 2 / (3 * (a ^ 2 + b ^ 2 + c ^ 2)) = 1 / 2 := by
  have hs : (a + b + c) ^ 2 ≠ 0 := pow_ne_zero 2 hS
  rw [div_eq_iff hs] at h
  have hq : 3 * (a ^ 2 + b ^ 2 + c ^ 2) ≠ 0 := by
    rw [h]; exact mul_ne_zero (by norm_num) (mul_ne_zero (by norm_num) hs)
  rw [div_eq_iff hq]
  linear_combination (-3 / 2 : ℝ) * h

/-- Three directions a third of a turn apart: the cosines add to 0 and their
squares to 3/2. -/
theorem three_cosines (θ : ℝ) :
    Real.cos θ + Real.cos (θ + 2 * Real.pi / 3) + Real.cos (θ + 4 * Real.pi / 3) = 0 ∧
      Real.cos θ ^ 2 + Real.cos (θ + 2 * Real.pi / 3) ^ 2 + Real.cos (θ + 4 * Real.pi / 3) ^ 2 = 3 / 2 := by
  have c2 : Real.cos (2 * Real.pi / 3) = -(1 / 2) := by
    rw [show (2 * Real.pi / 3 : ℝ) = Real.pi - Real.pi / 3 by ring, Real.cos_pi_sub, Real.cos_pi_div_three]
  have s2 : Real.sin (2 * Real.pi / 3) = Real.sqrt 3 / 2 := by
    rw [show (2 * Real.pi / 3 : ℝ) = Real.pi - Real.pi / 3 by ring, Real.sin_pi_sub, Real.sin_pi_div_three]
  have c4 : Real.cos (4 * Real.pi / 3) = -(1 / 2) := by
    rw [show (4 * Real.pi / 3 : ℝ) = Real.pi / 3 + Real.pi by ring, Real.cos_add_pi, Real.cos_pi_div_three]
  have s4 : Real.sin (4 * Real.pi / 3) = -(Real.sqrt 3 / 2) := by
    rw [show (4 * Real.pi / 3 : ℝ) = Real.pi / 3 + Real.pi by ring, Real.sin_add_pi, Real.sin_pi_div_three]
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hcs := Real.sin_sq_add_cos_sq θ
  rw [Real.cos_add, Real.cos_add, c2, s2, c4, s4]
  constructor
  · ring
  · linear_combination (3 / 2 : ℝ) * hcs + (1 / 2 : ℝ) * Real.sin θ ^ 2 * h3

/-- **Koide from an angle.** If the square roots of three masses are
`M(1 + s·cᵢ)` with `s² = 2` and the `cᵢ` three cosines a third of a turn
apart (`three_cosines`), Koide's quantity is exactly 2/3 whatever the angle:
the relation leaves one free angle, which the measured masses put at 0.2222. -/
theorem koide_from_angle {s c₁ c₂ c₃ : ℝ} (hs : s ^ 2 = 2) (h0 : c₁ + c₂ + c₃ = 0)
    (h2 : c₁ ^ 2 + c₂ ^ 2 + c₃ ^ 2 = 3 / 2) :
    ((1 + s * c₁) ^ 2 + (1 + s * c₂) ^ 2 + (1 + s * c₃) ^ 2) /
      ((1 + s * c₁) + (1 + s * c₂) + (1 + s * c₃)) ^ 2 = 2 / 3 := by
  have hsum : (1 + s * c₁) + (1 + s * c₂) + (1 + s * c₃) = 3 := by linear_combination s * h0
  have hsq : (1 + s * c₁) ^ 2 + (1 + s * c₂) ^ 2 + (1 + s * c₃) ^ 2 = 6 := by
    linear_combination 2 * s * h0 + s ^ 2 * h2 + (3 / 2 : ℝ) * hs
  rw [hsq, hsum]
  norm_num

/-! ### H53: a clock made of vibration -/

/-- **The moving clock's rate (H53).** A pulsation `sin(ωγ(t − vx))` read at
the moving centre `x = vt` runs at `ω/γ`: time dilation, with the chain's wave
speed 1 in the place of `c`. -/
theorem moving_clock_rate {ω g v t : ℝ} (hg : g ≠ 0) (h : g ^ 2 * (1 - v ^ 2) = 1) :
    ω * g * (t - v * (v * t)) = ω * t / g := by
  rw [eq_div_iff hg]
  linear_combination ω * t * h

/-- **Rest energy from energy and momentum (H53).** A thing of rest energy `M`
moving at `v` has `E = γM`, `P = γMv`: then `E² − P² = M²`, which is how the
shoved clock's rest energy is read off. -/
theorem rest_energy_invariant {M g v : ℝ} (h : g ^ 2 * (1 - v ^ 2) = 1) :
    (g * M) ^ 2 - (g * M * v) ^ 2 = M ^ 2 := by
  linear_combination M ^ 2 * h

/-! ### H54–H57: frequencies, mass, collisions, distance -/

/-- **The mass comes back (H54).** The quantum pendulum's spacing above level
`n` is `1 − (n + 1)/(8m)` (in units of the classical frequency): a lighter bob
swings slower, though the classical frequency does not know the mass. -/
theorem light_bob_slower {m₁ m₂ n : ℝ} (h1 : 0 < m₁) (h : m₁ < m₂) (hn : 0 ≤ n) :
    1 - (n + 1) / (8 * m₁) < 1 - (n + 1) / (8 * m₂) := by
  have h2 : 0 < m₂ := h1.trans h
  have : (n + 1) / (8 * m₂) < (n + 1) / (8 * m₁) :=
    div_lt_div_of_pos_left (by linarith) (by positivity) (by linarith)
  linarith

/-- **Going round keeps it closer (H55, H57).** The mean distance
`(3n² − l(l + 1))/2` falls as the orbital rotation `l` grows. -/
theorem rotation_draws_in {n l l' : ℝ} (hl : 0 ≤ l) (h : l < l') :
    (3 * n ^ 2 - l' * (l' + 1)) / 2 < (3 * n ^ 2 - l * (l + 1)) / 2 := by
  nlinarith [mul_pos (sub_pos.mpr h) (by linarith : (0 : ℝ) < l + l' + 1)]

/-- **The Doppler line's exponent is never negative (H56).** In
`exp(−(ks/g)²(gt − 1 + e^{−gt}))` the bracket is `≥ 0`: the coherence only falls. -/
theorem dicke_exponent_nonneg (x : ℝ) : 0 ≤ x - 1 + Real.exp (-x) := by
  have := Real.add_one_le_exp (-x)
  linarith

/-- **Many collisions: the diffusion width (H56).** The leading part of the
exponent, `(ks/g)²·gt`, is `D k² t` with `D = s²/g`: the more collisions, the
narrower the line. -/
theorem dicke_diffusion_width {k s g t : ℝ} (hg : g ≠ 0) :
    (k * s / g) ^ 2 * (g * t) = s ^ 2 / g * k ^ 2 * t := by
  field_simp

/-- **Jolts to the phase only broaden (H56).** The decay rate `ν(1 − cos η)`
of a swing whose phase is jolted by `η` at the rate `ν` is never negative. -/
theorem jolt_rate_nonneg {ν η : ℝ} (hν : 0 ≤ ν) : 0 ≤ ν * (1 - Real.cos η) :=
  mul_nonneg hν (by linarith [Real.cos_le_one η])

/-! ### H58, H42: light's range in a metal; the scaling of the freed energy -/

/-- **The depth a field reaches into a superconductor (H58).** Light of mass
`ħωp/c²` carries a force of range `ħ/(mc)` (H48), which is `c/ωp`. -/
theorem london_depth {ħ ωp c : ℝ} (hh : ħ ≠ 0) (hw : ωp ≠ 0) (hc : c ≠ 0) :
    ħ / (ħ * ωp / c ^ 2 * c) = c / ωp := by
  field_simp

/-- **Everything about an orbit scales with `1/n²` (H42).** An electron at
`r = n²ρ` on the orbit of energy `−1/(2n²)`, when the charge drops by `q`,
is left with `(−1/2 + q/ρ)/n²`: orbits of low `n` come loose with more energy. -/
theorem freed_energy_scales {n ρ q : ℝ} (hn : n ≠ 0) (hρ : ρ ≠ 0) :
    -1 / (2 * n ^ 2) + q / (n ^ 2 * ρ) = (-1 / 2 + q / ρ) / n ^ 2 := by
  field_simp <;> ring

/-! ### H60: the twins -/

/-- **The traveller comes back having ticked less (H60).** A clock that has
moved at any speed `v ≠ 0` shows the fraction `√(1 − v²) < 1` of the swings of
the one that stayed. -/
theorem traveller_younger {v : ℝ} (h0 : v ≠ 0) : Real.sqrt (1 - v ^ 2) < 1 := by
  have hv : 0 < v ^ 2 := lt_of_le_of_ne (sq_nonneg v) (Ne.symm (pow_ne_zero 2 h0))
  rw [Real.sqrt_lt' one_pos]
  nlinarith [hv]

/-! ### H61: the line of a bound atom -/

/-- **A bound atom's coherence has a floor (H61).** With the swing's memory
`ρ` between −1 and 1 and `a = k²σ² ≥ 0`, the coherence `exp(−a(1 − ρ))` stays
between `exp(−2a)` and 1: it cannot die away, as a free atom's does. -/
theorem bound_line_floor {a ρ : ℝ} (ha : 0 ≤ a) (h1 : -1 ≤ ρ) (h2 : ρ ≤ 1) :
    Real.exp (-(2 * a)) ≤ Real.exp (-(a * (1 - ρ))) ∧ Real.exp (-(a * (1 - ρ))) ≤ 1 := by
  constructor
  · apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg ha (by linarith : (0 : ℝ) ≤ 1 + ρ)]
  · calc Real.exp (-(a * (1 - ρ))) ≤ Real.exp 0 :=
          Real.exp_le_exp.mpr (by nlinarith [mul_nonneg ha (by linarith : (0 : ℝ) ≤ 1 - ρ)])
      _ = 1 := Real.exp_zero

/-! ### H62–H65: thresholds -/

/-- **The largest swing the end can hold (H62).** The threshold amplitude
`4·arctan(√(1 − ω²)/ω)` lies below a full turn's `2π`: shaken harder than
this (less than half a turn each way is always enough), the chain's end sheds
particles. -/
theorem gap_threshold_below_turn (r : ℝ) : 4 * Real.arctan r < 2 * Real.pi := by
  have := Real.arctan_lt_pi_div_two r
  linarith

/-- **Einstein's relation for a twist (H63).** With `D = T/(M g)`, a heavier
twist diffuses less: the mass that sets the inertia sets the wandering. -/
theorem heavier_diffuses_less {T g M₁ M₂ : ℝ} (hT : 0 < T) (hg : 0 < g) (h1 : 0 < M₁) (h : M₁ < M₂) :
    T / (M₂ * g) < T / (M₁ * g) := by
  apply div_lt_div_of_pos_left hT (by positivity)
  nlinarith

/-- **The order above the threshold (H64).** With `r² = 1 − K_c/K`, the order
is 0 at the threshold and below 1 for any finite coupling. -/
theorem kuramoto_order {K Kc : ℝ} (hc : 0 < Kc) (h : Kc ≤ K) :
    0 ≤ 1 - Kc / K ∧ 1 - Kc / K < 1 := by
  have hK : 0 < K := hc.trans_le h
  constructor
  · have : Kc / K ≤ 1 := (div_le_one hK).mpr h
    linarith
  · have : 0 < Kc / K := div_pos hc hK
    linarith

/-- **Onsager's temperature (H65).** At `T_c = 2/ln(1 + √2)` the exact
magnetisation `(1 − sinh(2/T)⁻⁴)^(1/8)` vanishes, because
`sinh(ln(1 + √2)) = 1`. -/
theorem onsager_point : Real.sinh (Real.log (1 + Real.sqrt 2)) = 1 := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hp : (0 : ℝ) < 1 + Real.sqrt 2 := by positivity
  rw [Real.sinh_eq, Real.exp_neg, Real.exp_log hp]
  field_simp
  nlinarith [h2]

/-! ### H66: in step and out of step -/

/-- **Only the part in step is sent out (H66).** For `n` swinging charges with
amplitudes `a i`, the energy of the common motion, `(∑ a)²/n`, never exceeds
the whole, `∑ a²`; what is left over pushes on the field with zero sum and
stays. Equality is all in step. -/
theorem in_step_part_le {n : ℕ} (a : Fin n → ℝ) :
    (∑ i, a i) ^ 2 ≤ (n : ℝ) * ∑ i, a i ^ 2 := by
  have h := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin n))) (f := a)
  simpa using h

/-- **In step, N times the rate (H66).** `n` equal amplitudes in step carry
`(n·a)²/n = n·a²` in the common motion: all of their energy, sent out `n`
times as fast as one alone. -/
theorem in_step_all {n a : ℝ} (hn : n ≠ 0) : (n * a) ^ 2 / n = n * a ^ 2 := by
  field_simp

/-! ### H67–H69: the qubit, the volt, and Bell -/

/-- **The transmon's trade (H67).** The sensitivity to stray charge falls as
`exp(−x)` with `x = √(8 E_J/E_C)`, the unevenness of the levels only as a
power, `1/x`: the exponential is always the smaller. -/
theorem exp_below_power {x : ℝ} (hx : 0 < x) : Real.exp (-x) < 1 / x := by
  have h := Real.add_one_le_exp x
  rw [Real.exp_neg, inv_eq_one_div]
  exact one_div_lt_one_div_of_lt hx (by linarith)

/-- **A frequency fixes a voltage (H68).** The steps `V_n = n·h·f/(2e)` are
evenly spaced by `h·f/(2e)`, with nothing of the junction in it. -/
theorem shapiro_spacing {h f e : ℝ} (n : ℝ) (he : e ≠ 0) :
    (n + 1) * h * f / (2 * e) - n * h * f / (2 * e) = h * f / (2 * e) := by
  field_simp
  ring

/-- **Instructions give exactly 2 (H69).** If each side carries an answer
`±1` for both of its directions, the combination
`a·b − a·b' + a'·b + a'·b'` is `±2` for every one of the 16 sets of answers;
so no mixture of instructions exceeds 2 on average. -/
theorem chsh_instructions {a a' b b' : ℝ} (ha : a = 1 ∨ a = -1) (ha' : a' = 1 ∨ a' = -1)
    (hb : b = 1 ∨ b = -1) (hb' : b' = 1 ∨ b' = -1) :
    |a * b - a * b' + a' * b + a' * b'| = 2 := by
  rcases ha with rfl | rfl <;> rcases ha' with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hb' with rfl | rfl <;> norm_num

/-- **The pair of total spin 0 gives 2√2 (H69).** With `E = −cos(angle)` and
the directions 0°, 90° on one side, 45°, 135° on the other. -/
theorem chsh_quantum :
    -Real.cos (Real.pi / 4) - (-Real.cos (Real.pi - Real.pi / 4)) + -Real.cos (Real.pi / 4)
      + -Real.cos (Real.pi / 4) = -(2 * Real.sqrt 2) := by
  rw [Real.cos_pi_sub, Real.cos_pi_div_four]
  ring

/-- **And 2√2 is more than 2 (H69).** -/
theorem quantum_beats_instructions : (2 : ℝ) < 2 * Real.sqrt 2 := by
  have h : (1 : ℝ) < Real.sqrt 2 := by
    rw [show (1 : ℝ) = Real.sqrt 1 by simp]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  linarith

/-! ### H70: when the push takes time to arrive -/

/-- **What one state gains the other loses (H70).** The rates of the in-step
and opposite-step states of two charges, `G(1 ± cos kd)`, are both between 0
and `2G` and always add up to `2G`. -/
theorem pair_rates {G : ℝ} (θ : ℝ) (hG : 0 ≤ G) :
    0 ≤ G * (1 + Real.cos θ) ∧ 0 ≤ G * (1 - Real.cos θ) ∧
      G * (1 + Real.cos θ) + G * (1 - Real.cos θ) = 2 * G := by
  have h1 := Real.neg_one_le_cos θ
  have h2 := Real.cos_le_one θ
  refine ⟨mul_nonneg hG (by linarith), mul_nonneg hG (by linarith), by ring⟩

/-- **The share two distant charges keep (H70).** With `x = G·d/2 > 0`, the
share `1/(2(1 + x)²)` is below the half that two charges at one point keep:
the further apart, the less. -/
theorem held_share {x : ℝ} (hx : 0 < x) : 1 / (2 * (1 + x) ^ 2) < 1 / 2 := by
  apply one_div_lt_one_div_of_lt (by norm_num)
  nlinarith [sq_nonneg x]

/-- **Charges and the light between them (H70).** The charges keep
`1/(2(1 + x)²)` and the light standing between them `x` times that; together
`1/(2(1 + x))`. -/
theorem held_in_all {x : ℝ} (hx : 0 < x) :
    1 / (2 * (1 + x) ^ 2) + x * (1 / (2 * (1 + x) ^ 2)) = 1 / (2 * (1 + x)) := by
  have h : (1 + x) ≠ 0 := by positivity
  field_simp

/-! ### H71–H72: the jump as a swing; pulses in step -/

/-- **The jump's frequency lies between the two orbits' (H71).** The light of
the jump `n + 1 → n` has the frequency `(1/n² − 1/(n+1)²)/2`, always between
the rates of going round of the upper orbit, `1/(n+1)³`, and the lower,
`1/n³`; for large orbits the three agree. -/
theorem jump_between_orbits {n : ℝ} (hn : 0 < n) :
    1 / (n + 1) ^ 3 < (1 / n ^ 2 - 1 / (n + 1) ^ 2) / 2 ∧
      (1 / n ^ 2 - 1 / (n + 1) ^ 2) / 2 < 1 / n ^ 3 := by
  have h1 : (0 : ℝ) < n + 1 := by linarith
  have hn0 : n ≠ 0 := ne_of_gt hn
  have h10 : n + 1 ≠ 0 := ne_of_gt h1
  constructor
  · have e : (1 / n ^ 2 - 1 / (n + 1) ^ 2) / 2 - 1 / (n + 1) ^ 3
        = (3 * n + 1) / (2 * n ^ 2 * (n + 1) ^ 3) := by
      field_simp <;> ring
    have : 0 < (3 * n + 1) / (2 * n ^ 2 * (n + 1) ^ 3) := by positivity
    linarith
  · have e : 1 / n ^ 3 - (1 / n ^ 2 - 1 / (n + 1) ^ 2) / 2
        = (3 * n + 2) / (2 * n ^ 3 * (n + 1) ^ 2) := by
      field_simp <;> ring
    have : 0 < (3 * n + 2) / (2 * n ^ 3 * (n + 1) ^ 2) := by positivity
    linarith

/-- **A swing needs both levels (H71).** The swinging part of the charge is
`2ab` with `a² + b² = 1`; it is at most 1 (equal shares) and vanishes in a
pure level. -/
theorem swing_needs_both {a b : ℝ} (h : a ^ 2 + b ^ 2 = 1) : 2 * a * b ≤ 1 := by
  nlinarith [sq_nonneg (a - b)]

/-- **Pulses in and out of step (H72).** A train of pulses, each leaving the
share `q` of the last one's spin turned by the angle `θ`, builds up
`1/|1 − q·e^{iθ}|`; the square of that denominator lies between `(1 − q)²`
(in step) and `(1 + q)²` (out of step). -/
theorem pulse_train_bounds {q : ℝ} (θ : ℝ) (hq : 0 ≤ q) :
    (1 - q) ^ 2 ≤ 1 - 2 * q * Real.cos θ + q ^ 2 ∧ 1 - 2 * q * Real.cos θ + q ^ 2 ≤ (1 + q) ^ 2 := by
  have h1 := Real.neg_one_le_cos θ
  have h2 := Real.cos_le_one θ
  constructor <;> nlinarith [mul_nonneg hq (by linarith : (0 : ℝ) ≤ 1 - Real.cos θ),
    mul_nonneg hq (by linarith : (0 : ℝ) ≤ 1 + Real.cos θ)]

/-! ### H73–H79: the queue of strange properties -/

/-- **The gap is above its weak-coupling value (H73).** At `T = 0` the gap is
`ω_D/sinh(1/λ)`; since `sinh x < eˣ/2`, it exceeds `2·ω_D·e^(−1/λ)`, which it
approaches for weak attraction. -/
theorem sinh_lt_half_exp (x : ℝ) : Real.sinh x < Real.exp x / 2 := by
  rw [Real.sinh_eq]
  have := Real.exp_pos (-x)
  linarith

/-- **Pairs halve the period (H74).** An object of charge `2e` sees twice the
phase: its energy, a function of `cos(2π·2F)`, is the same at `F + 1/2`. -/
theorem pair_flux_period (F : ℝ) :
    Real.cos (2 * Real.pi * (2 * (F + 1 / 2))) = Real.cos (2 * Real.pi * (2 * F)) := by
  rw [show 2 * Real.pi * (2 * (F + 1 / 2)) = 2 * Real.pi * (2 * F) + 2 * Real.pi by ring]
  exact Real.cos_add_two_pi _

/-- **One step of the search is a turn by `2θ` (H75).** -/
theorem grover_step (k θ : ℝ) :
    Real.sin ((2 * k + 3) * θ)
      = Real.sin ((2 * k + 1) * θ) * Real.cos (2 * θ) + Real.cos ((2 * k + 1) * θ) * Real.sin (2 * θ) := by
  rw [show (2 * k + 3) * θ = (2 * k + 1) * θ + 2 * θ by ring, Real.sin_add]

/-- **Three spins: instructions fail in every run (H76).** If each spin
carries answers `x, y = ±1`, the product of the three results `x₁y₂y₃`,
`y₁x₂y₃`, `y₁y₂x₃` is `x₁x₂x₃`, since each `y` enters twice. So three results
of −1 force `x₁x₂x₃ = −1`, where the state gives +1. -/
theorem ghz_instructions {x₁ x₂ x₃ y₁ y₂ y₃ : ℝ} (h₁ : y₁ ^ 2 = 1) (h₂ : y₂ ^ 2 = 1) (h₃ : y₃ ^ 2 = 1) :
    (x₁ * y₂ * y₃) * (y₁ * x₂ * y₃) * (y₁ * y₂ * x₃) = x₁ * x₂ * x₃ := by
  linear_combination (x₁ * x₂ * x₃ * y₂ ^ 2 * y₃ ^ 2) * h₁ + (x₁ * x₂ * x₃ * y₃ ^ 2) * h₂
    + (x₁ * x₂ * x₃) * h₃

/-- **One turn changes the sign, two restore it (H77).** The brightness
`(1 + cos(θ/2))/2` has `cos(θ/2)` reversed after one turn and back after two. -/
theorem two_turns (θ : ℝ) :
    Real.cos ((θ + 2 * Real.pi) / 2) = -Real.cos (θ / 2) ∧
      Real.cos ((θ + 4 * Real.pi) / 2) = Real.cos (θ / 2) := by
  constructor
  · rw [show (θ + 2 * Real.pi) / 2 = θ / 2 + Real.pi by ring, Real.cos_add_pi]
  · rw [show (θ + 4 * Real.pi) / 2 = θ / 2 + 2 * Real.pi by ring, Real.cos_add_two_pi]

/-- **Closer walls, lower energy (H79).** With the zero-point energy
`−π/(24 d)`, moving the walls together lowers it: they attract. -/
theorem casimir_closer_lower {d d' : ℝ} (hd : 0 < d) (h : d < d') :
    -(Real.pi / (24 * d)) < -(Real.pi / (24 * d')) := by
  have : Real.pi / (24 * d') < Real.pi / (24 * d) :=
    div_lt_div_of_pos_left Real.pi_pos (by positivity) (by linarith)
  linarith

/-! ### H80–H82: the qubit's limits, two alike, a plate's memory -/

/-- **A slower flip spills less (H80).** The spill into the third level is of
the order `W²/(2a²)` with the drive `W = π/T`: a weaker drive gives less. -/
theorem spill_falls {W W' a : ℝ} (ha : a ≠ 0) (h0 : 0 < W') (h : W' < W) :
    W' ^ 2 / (2 * a ^ 2) < W ^ 2 / (2 * a ^ 2) := by
  have ha2 : 0 < 2 * a ^ 2 := by positivity
  have hsq : W' ^ 2 < W ^ 2 := by nlinarith
  exact div_lt_div_of_pos_right hsq ha2

/-- **Together or apart (H81).** With the overlap `0 ≤ v ≤ 1`, two bosons
leave a half-silvered mirror apart with the chance `(1 − v)/2 ≤ 1/2`, two
fermions with `(1 + v)/2 ≥ 1/2`, and the two chances add up to 1. -/
theorem leave_apart {v : ℝ} (h0 : 0 ≤ v) (h1 : v ≤ 1) :
    0 ≤ (1 - v) / 2 ∧ (1 - v) / 2 ≤ 1 / 2 ∧ 1 / 2 ≤ (1 + v) / 2 ∧ (1 - v) / 2 + (1 + v) / 2 = 1 := by
  refine ⟨by linarith, by linarith, by linarith, by ring⟩

/-- **Light out of step bunches (H81).** For `N ≥ 1` swingers with random
phases the chance of two photons at once is `2 − 1/N` times that of
independent arrivals: 1 for one swinger, below 2 always. -/
theorem bunching {N : ℝ} (hN : 1 ≤ N) : 1 ≤ 2 - 1 / N ∧ 2 - 1 / N < 2 := by
  have hpos : 0 < N := by linarith
  have h1 : 1 / N ≤ 1 := by
    rw [div_le_one hpos]
    exact hN
  have h2 : 0 < 1 / N := by positivity
  constructor <;> linarith

/-- **A plate's currents last as the square of its thickness (H82).** -/
theorem eddy_time_scales (μ σ L : ℝ) :
    μ * σ * (2 * L) ^ 2 / Real.pi ^ 2 = 4 * (μ * σ * L ^ 2 / Real.pi ^ 2) := by
  ring

/-! ### H83–H84 -/

/-- **The same half-time whatever the start (H83).** With the upper share
`b²·exp(−G t)`, the time to halve is `ln 2 / G` for every `b`, also `b = 1`:
unlike the swing picture of H71. -/
theorem half_time_any_start {G : ℝ} (b : ℝ) (hG : G ≠ 0) :
    b ^ 2 * Real.exp (-(G * (Real.log 2 / G))) = b ^ 2 / 2 := by
  have h : G * (Real.log 2 / G) = Real.log 2 := by field_simp
  rw [h, Real.exp_neg, Real.exp_log (by norm_num)]
  ring

/-- **A wave gets furthest in the middle of the band (H84).** By the
weak-disorder rule `ξ = 24(4 − E²)/W²`, no energy does better than `96/W²`. -/
theorem localisation_longest_mid_band (E W : ℝ) : 24 * (4 - E ^ 2) / W ^ 2 ≤ 96 / W ^ 2 := by
  have h : 24 * (4 - E ^ 2) ≤ 96 := by nlinarith [sq_nonneg E]
  gcongr

/-! ### H85–H86 -/

/-- **The Hall number is fixed up to steps of `q` (H85).** If `r` filled bands
satisfy `r = q·s + p·t` in two ways and `p`, `q` have no common factor, the
two `t` differ by a multiple of `q`; with `|t| ≤ q/2` that leaves one. -/
theorem hall_step {p q s t s' t' : ℤ} (h : q * s + p * t = q * s' + p * t') (hc : IsCoprime p q) :
    q ∣ (t - t') := by
  have h2 : q ∣ (t - t') * p := ⟨s' - s, by linear_combination h⟩
  exact hc.symm.dvd_of_dvd_mul_right h2

/-- **The share in the lowest state (H86).** `1 − (T/T_c)³` runs from 1 at
`T = 0` to 0 at `T_c`. -/
theorem condensate_share {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) : 0 ≤ 1 - t ^ 3 ∧ 1 - t ^ 3 ≤ 1 := by
  have h2 : t ^ 2 ≤ 1 := by nlinarith
  have h3 : t ^ 3 ≤ 1 := by
    calc t ^ 3 = t * t ^ 2 := by ring
      _ ≤ 1 * 1 := mul_le_mul h1 h2 (sq_nonneg t) zero_le_one
      _ = 1 := one_mul 1
  have h4 : 0 ≤ t ^ 3 := pow_nonneg h0 3
  constructor <;> linarith

/-! ### H87: a memory made of a signal in transit -/

/-- **What a line holds (H87).** The bits in transit are the transit time
`L/v` times the bit rate `R`: twice the length, twice the bits. -/
theorem transit_bits_scale (L v R : ℝ) : 2 * L / v * R = 2 * (L / v * R) := by
  ring

/-- **How long a rewritten pattern lasts (H87).** If each decision is wrong
with the chance `p`, a pattern of `n` decisions is still whole with the
chance `(1 − p)^n ≥ 1 − n·p`. -/
theorem pattern_survives {p : ℝ} (hp : p ≤ 1) (n : ℕ) : 1 - n * p ≤ (1 - p) ^ n := by
  have h := one_add_mul_le_pow (show (-2 : ℝ) ≤ -p by linarith) n
  calc 1 - n * p = 1 + n * (-p) := by ring
    _ ≤ (1 + -p) ^ n := h
    _ = (1 - p) ^ n := by rw [← sub_eq_add_neg]

/-! ### H88: how many signals cross a plate -/

/-- **Fewer signals than paths (H88).** `N` senders give at most `N` signals
that can be told apart, and for `N ≥ 2` that is fewer than the `N²` paths. -/
theorem channels_below_paths {N : ℕ} (h : 2 ≤ N) : N < N ^ 2 := by
  nlinarith

/-- **The ceiling between two facing edges (H88).** The count
`2(√(D² + W²) − D)/λ` never exceeds `2W/λ`, two per wavelength of width,
reached when the edges are close. -/
theorem facing_edges_ceiling {D W : ℝ} (hD : 0 ≤ D) (hW : 0 ≤ W) :
    2 * (Real.sqrt (D ^ 2 + W ^ 2) - D) ≤ 2 * W := by
  have h : D ^ 2 + W ^ 2 ≤ (D + W) ^ 2 := by nlinarith [mul_nonneg hD hW]
  have h2 := Real.sqrt_le_sqrt h
  rw [Real.sqrt_sq (by linarith)] at h2
  linarith

/-! ### H89: twists pass through each other -/

/-- **Moved ahead, never back (H89).** For `0 < v < 1` the shift
`2·√(1 − v²)·ln(1/v)` of a twist that has passed through a counter-twist is
positive: the two pull each other through. -/
theorem pass_through_shift_pos {v : ℝ} (h0 : 0 < v) (h1 : v < 1) :
    0 < 2 * Real.sqrt (1 - v ^ 2) * Real.log (1 / v) := by
  have hs : 0 < Real.sqrt (1 - v ^ 2) := Real.sqrt_pos.mpr (by nlinarith)
  have hl : 0 < Real.log (1 / v) := Real.log_pos (one_lt_one_div h0 h1)
  positivity

/-! ### H90–H91 -/

/-- **Two junctions repeat with each flux quantum (H90).** The largest
current `2|cos(πF)|` is the same at `F + 1`. -/
theorem two_junctions_period (F : ℝ) :
    |Real.cos (Real.pi * (F + 1))| = |Real.cos (Real.pi * F)| := by
  rw [show Real.pi * (F + 1) = Real.pi * F + Real.pi by ring, Real.cos_add_pi, abs_neg]

/-- **A threshold between one pulse and two (H91).** For a pulse of height
`A > 0`, the threshold `(1.5·A)²` lies above one pulse's `A²` and below the
`(2A)²` where two meet. -/
theorem coincidence_threshold {A : ℝ} (hA : 0 < A) :
    A ^ 2 < (1.5 * A) ^ 2 ∧ (1.5 * A) ^ 2 < (2 * A) ^ 2 := by
  constructor <;> nlinarith [sq_pos_of_pos hA]

/-- **More cells than lines (H91).** `N + N` crossing lines reach `N·N`
crossings, which for `N ≥ 3` is more than the lines. -/
theorem cells_exceed_lines {N : ℕ} (h : 3 ≤ N) : N + N < N * N := by
  nlinarith

/-! ### H92: cables timed to meet at a point -/

/-- **Cells in a round plate (H92).** With `N = 4πR/λ` cables (two per
wavelength of rim) the plate's area over `(λ/2)²` is `N²/(4π)`. -/
theorem focus_cells_count {N lam : ℝ} (hl : lam ≠ 0) :
    Real.pi * (N * lam / (4 * Real.pi)) ^ 2 / (lam / 2) ^ 2 = N ^ 2 / (4 * Real.pi) := by
  have hp := Real.pi_ne_zero
  field_simp <;> ring

/-- **In step against out of step (H92).** `N` waves of size `a` arriving in
step give `(N·a)²`; arriving with unrelated phases they give `N·a²` on
average: the share `1/N`, which is why a threshold at half the height is
safe once `N` is large. -/
theorem out_of_step_share {N a : ℝ} (hN : N ≠ 0) (ha : a ≠ 0) : N * a ^ 2 / (N * a) ^ 2 = 1 / N := by
  field_simp <;> ring

/-! ### H93: reading the plate -/

/-- **What the table of paths holds (H93).** Sending from each of `N` cables
and listening on all gives `N(N+1)/2` different complex numbers, that is
`N(N+1)` real ones: more than `N²`, so of the order `N × N` cells can be
solved for. -/
theorem table_exceeds_square (N : ℕ) : N ^ 2 ≤ N * (N + 1) := by
  nlinarith

/-- **Twenty-seven cables for 737 cells (H93).** -/
theorem cables_for_cells : 26 * (26 + 1) < 737 ∧ 737 ≤ 27 * (27 + 1) := by
  norm_num

/-! ### H94–H95: reading by the peak; few cables -/

/-- **The strays of the squared answer have a mean (H94).** A swing
`sin a` times a swing `cos b` is half the sum of a swing at `a + b` and one
at `a − b`; with `a = 2kd` and `b = 2kd − π/4` the second does not swing at
all: it is `sin(π/4)`. -/
theorem stray_has_a_mean (a b : ℝ) :
    Real.sin a * Real.cos b = (Real.sin (a + b) + Real.sin (a - b)) / 2 := by
  rw [Real.sin_add, Real.sin_sub]; ring

/-- **A threshold between `N − 1` pulses and `N` (H95).** -/
theorem threshold_between (N : ℝ) : N - 1 < N - 1 / 2 ∧ N - 1 / 2 < N := by
  constructor <;> linarith

/-! ### H96: the isotope effect -/

/-- **The isotope exponent is at most one half (H96).** -/
theorem isotope_at_most_half (r : ℝ) : (1 - r ^ 2) / 2 ≤ 1 / 2 := by
  nlinarith [sq_nonneg r]

/-- **A negative isotope effect (H96)** when the repulsion that counts is
more than half the attraction (`r = μ*/(λ − μ*) > 1`). -/
theorem isotope_negative {r : ℝ} (h : 1 < r) : (1 - r ^ 2) / 2 < 0 := by
  nlinarith

/-- **The repulsion counts for less (H96).** `μ* = μ/(1 + μ·L) < μ` for a
band wider than the attraction's reach (`L = ln(W/w_D) > 0`). -/
theorem repulsion_counts_less {mu L : ℝ} (hmu : 0 < mu) (hL : 0 < L) :
    mu / (1 + mu * L) < mu := by
  have h : 0 < 1 + mu * L := by positivity
  have h2 : 0 < mu * (mu * L) := by positivity
  have key : mu < mu * (1 + mu * L) := by nlinarith
  calc mu / (1 + mu * L) < mu * (1 + mu * L) / (1 + mu * L) := by
        exact div_lt_div_of_pos_right key h
    _ = mu := by field_simp

/-! ### H97: the electron's extra magnetism -/

/-- **What is left to integrate (H97).** The loop's part like `σq/2m` has
the numerator `4z(1 − z)` over `(1 − z)²`, and the weights `x + y = 1 − z`
give another `1 − z`: what is left is `4z`. -/
theorem schwinger_integrand {z : ℝ} (h : z ≠ 1) :
    4 * z * (1 - z) / (1 - z) ^ 2 * (1 - z) = 4 * z := by
  have h1 : 1 - z ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp <;> ring

/-- **Schwinger's number (H97).** The integral of `4z` from 0 to 1 is 2, and
`(α/4π)·2 = α/2π`. -/
theorem schwinger_value (α : ℝ) : α / (4 * Real.pi) * 2 = α / (2 * Real.pi) := by
  have hp := Real.pi_ne_zero
  field_simp <;> ring

/-! ### H98–H99: a block; pulses inside a conductor -/

/-- **A billion cells in a block (H98).** A thousand cells on each side. -/
theorem cube_cells : (1000 : ℕ) ^ 3 = 10 ^ 9 := by norm_num

/-- **The depth reached falls with the frequency (H99).** The square of the
depth is `2/(k·f)` (`k = μ₀·conductivity·2π`): four times the frequency, a
quarter of it, so half the depth. -/
theorem depth_falls {k f : ℝ} (hk : k ≠ 0) (hf : f ≠ 0) :
    2 / (k * (4 * f)) = 2 / (k * f) / 4 := by
  field_simp <;> ring

/-! ### H101: earthed walls, matched walls -/

/-- **An earthed end sends everything back, upside down (H101).** -/
theorem earthed_sends_all_back {Z : ℝ} (hZ : Z ≠ 0) : (0 - Z) / (0 + Z) = -1 := by
  rw [zero_sub, zero_add, neg_div, div_self hZ]

/-- **A matched end swallows the pulse (H101).** -/
theorem matched_swallows (Z : ℝ) : (Z - Z) / (Z + Z) = 0 := by
  simp

/-! ### H102: emptying the pool -/

/-- **A tenth of the drain, ten times the wait (H102).** -/
theorem tenth_of_the_drain {A c a D : ℝ} (hc : c ≠ 0) (ha : a ≠ 0) (hD : D ≠ 0) :
    Real.pi * A / (c * a * (D / 10)) = 10 * (Real.pi * A / (c * a * D)) := by
  field_simp <;> ring

/-! ### H103–H104: a funnel; the whole chain -/

/-- **A funnel takes its narrow end's worth (H103).** Of waves from all
sides a funnel of mouth `M` and narrow end `W` passes those within
`sin(angle) < W/M` of straight on; that share of what meets the mouth is
`M·(W/M) = W`. -/
theorem funnel_takes_its_narrow_end {M W : ℝ} (hM : M ≠ 0) : M * (W / M) = W := by
  field_simp

/-- **Reading stays below the writing threshold (H104).** Four pulses at
0.8 of the strength stay below the writing threshold 3.5 and above the
answering threshold 2.6; three of them stay below that one too. -/
theorem reading_stays_below :
    (0.8 : ℝ) * 4 < 3.5 ∧ (2.6 : ℝ) < 0.8 * 4 ∧ (0.8 : ℝ) * 3 < 2.6 := by
  norm_num

/-! ### H106: a two-state element -/

/-- **The push at the hump's steepest place (H106).** The restoring push of
the energy `(s² − 1)²/4` is `s − s³`; where `s² = 1/3` it is `(2/3)·s`, its
largest value, `2/(3√3)`. -/
theorem push_at_the_hump {s : ℝ} (h : s ^ 2 = 1 / 3) : s - s ^ 3 = 2 / 3 * s := by
  have h3 : s ^ 3 = s * s ^ 2 := by ring
  rw [h3, h]; ring

/-! ### H105, H107: limits; stretched pulses -/

/-- **Cells in a square wavelength (H105).** Cells `0.4` wavelengths apart:
`1/0.4² = 6.25` to the square wavelength. -/
theorem cells_per_square_wavelength : (1 : ℝ) / 0.4 ^ 2 = 6.25 := by norm_num

/-- **Short again at the target (H107).** A pulse sent stretched for the
distance `X` has the width `w·√(1 + ((x − X)/L)²)`; at `x = X` that is `w`. -/
theorem short_at_the_target (w X L : ℝ) :
    w * Real.sqrt (1 + ((X - X) / L) ^ 2) = w := by
  simp

/-- **Longer everywhere else (H107).** `1 + y² ≥ 1`, so away from the target
the pulse is longer, and (its energy being the same) lower. -/
theorem longer_elsewhere (y : ℝ) : 1 ≤ 1 + y ^ 2 := by
  nlinarith [sq_nonneg y]

/-! ### H108: the critical field -/

/-- **The gain in terms of γ (H108).** With the density of states
`N = 3γ/(2π²k²)` (from `γ = (2π²/3)·N·k²`), the gain `½·N·Δ²` is
`3γΔ²/(4π²k²)`. -/
theorem gain_from_gamma {γ k Δ : ℝ} (hk : k ≠ 0) :
    1 / 2 * (3 * γ / (2 * Real.pi ^ 2 * k ^ 2)) * Δ ^ 2 = 3 * γ * Δ ^ 2 / (4 * Real.pi ^ 2 * k ^ 2) := by
  have hp := Real.pi_ne_zero
  field_simp <;> ring

/-! ### H109: writes in a stream -/

/-- **Mixed ways of taking one pulse from each of four cables (H109)** when
`n` quartets are in the plate at once: `n⁴ − n`. Fourteen for two quartets,
2394 for seven. -/
theorem mixed_ways : (2 : ℕ) ^ 4 - 2 = 14 ∧ (7 : ℕ) ^ 4 - 7 = 2394 := by
  norm_num

/-! ### H110: three strong pulses -/

/-- **Three strong pulses pass the threshold (H110).** Three pulses, each at
least 7/6 of the size a pulse has at its own target, together reach the
threshold 3.5 that was set between three ordinary pulses and four. -/
theorem three_strong_pulses {a b c : ℝ} (ha : 7 / 6 ≤ a) (hb : 7 / 6 ≤ b) (hc : 7 / 6 ≤ c) :
    7 / 2 ≤ a + b + c := by
  linarith

/-- **Three ordinary pulses do not (H110).** -/
theorem three_ordinary_pulses {a b c : ℝ} (ha : a ≤ 1) (hb : b ≤ 1) (hc : c ≤ 1) :
    a + b + c < 7 / 2 := by
  linarith

/-! ### H111: the wake of a one-signed pulse -/

/-- **The wake's share by the rough estimate (H111).** A pulse of width
0.012, at the time 0.37 after its top: `√(w / time)` is more than 0.18. -/
theorem wake_share : (0.18 : ℝ) < Real.sqrt (0.012 / 0.37) := by
  rw [Real.lt_sqrt (by norm_num)]
  norm_num

/-! ### H113: a stream of writes in the block -/

/-- **Passing pulses that swing one way only cannot take from a write (H113).** -/
theorem passers_only_add {own others : ℝ} (h : 0 ≤ others) : own ≤ own + others := by
  linarith

/-! ### H114: more senders -/

/-- **The swings' share falls as the square root (H114).** A sum that grows as
`n` with swings that grow as `√n`: the swings are `1/√n` of the sum. -/
theorem swings_shrink {n : ℝ} (hn : 0 < n) : Real.sqrt n / n = 1 / Real.sqrt n := by
  have h := Real.sqrt_pos.mpr hn
  rw [div_eq_div_iff (ne_of_gt hn) (ne_of_gt h), one_mul]
  exact Real.mul_self_sqrt (le_of_lt hn)

/-! ### H116: echoes -/

/-- **The mirror image of the mirror image is the sender (H116).** A face at
`f`, a sender at `x`: its image is at `2f − x`. -/
theorem mirror_twice (f x : ℝ) : 2 * f - (2 * f - x) = x := by
  ring

/-! ### H118: reading in a stream -/

/-- **The three levels are in order (H118).** With `n` senders: the answering
threshold `0.6·(0.4 n)` is below the reading sum `0.4 n`, which is below the
writing threshold `0.6 n`. -/
theorem levels_in_order {n : ℝ} (hn : 0 < n) : 0.6 * (0.4 * n) < 0.4 * n ∧ 0.4 * n < 0.6 * n := by
  constructor <;> linarith

/-! ### H119: a magnetic grain as the storing element -/

/-- **Half-select (H119).** At 45° the grain turns at half the anisotropy
field: one pulse of 0.35 is below it, two together are above. -/
theorem half_select : (0.35 : ℝ) < 0.5 ∧ (0.5 : ℝ) < 0.35 + 0.35 := by
  constructor <;> norm_num

/-- **Two quarter turns make a half turn (H119).** A free spin turned by
`π/2` and by `π/2` again points the other way, whenever the turns come. -/
theorem two_quarter_turns : Real.cos (Real.pi / 2 + Real.pi / 2) = -1 := by
  rw [add_halves]
  exact Real.cos_pi

/-! ### H120: sound and a steady field -/

/-- **The lowered barrier (H120).** With the grain's hold lowered by half the
threshold `0.5·(1 − e)` is under the steady field 0.3; lowered by a quarter
it is still over it. -/
theorem barrier_lowered : (0.5 : ℝ) * (1 - 0.5) < 0.3 ∧ (0.3 : ℝ) < 0.5 * (1 - 0.25) := by
  constructor <;> norm_num

/-! ### H121, H122 -/

/-- **The grain's threshold at the share 0.6 (H121).** With the full sum
lowering the hold by `0.4/0.6`, the share 0.6 of it is the threshold 0.4. -/
theorem threshold_at_share : (0.4 / 0.6 : ℝ) * 0.6 = 0.4 := by
  norm_num

/-- **A cloud dragged all the way (H122).** A cloud that sits on one nucleus
moves half as far as the distance between the nuclei changes, so
`⟨−∇_R²⟩ = (1/2)²·k` with `k = ⟨−∇_r²⟩`; with the midpoint's `¼·k` that is
`½·k`, the recoil of an atom. -/
theorem cloud_dragged_all_the_way (k : ℝ) : (1 / 2 : ℝ) ^ 2 * k + 1 / 4 * k = 1 / 2 * k := by
  ring

/-! ### H124: push without pull -/

/-- **Pull equals push (H124).** The surface equation `g' + g/a = a·u'`
summed over time reads `(g_T − g_0) + I/a = a·(u_T − u_0)` with `I` the time
sum of `g`. If the sender and the pressure start and end at the same values,
`I = 0`: as much pull as push, for every radius. -/
theorem pull_equals_push (a I g0 gT u0 uT : ℝ) (ha : a ≠ 0)
    (h : (gT - g0) + I / a = a * (uT - u0)) (hg : gT = g0) (hu : uT = u0) : I = 0 := by
  rw [hg, hu, sub_self, sub_self, mul_zero, zero_add] at h
  rcases div_eq_zero_iff.mp h with h | h
  · exact h
  · exact absurd h ha

/-! ### H123: reading the grains -/

/-- **The answers stand apart (H123).** At the reading strengths 0.2 and 0.3
the dip of the grain against the field is more than five times that of the
grain with it. -/
theorem answers_apart : (5 : ℝ) * 0.0135 < 0.0720 ∧ (5 : ℝ) * 0.0239 < 0.1775 := by
  constructor <;> norm_num

/-! ### H125: the grains and heat -/

/-- **A larger grain (H125).** The hump over the heat energy goes as the
grain's volume: a grain of side 60 nm has more than thirteen times that of
the 25.1 nm grain that just keeps for ten years. -/
theorem larger_grain : (13 : ℝ) < (60 / 25.1) ^ 3 := by
  norm_num

/-! ### H127: the whole chain -/

/-- **There and back (H127).** A grain turned half a turn by the writing and
half a turn by the erasing stands as at the start. -/
theorem there_and_back : Real.cos (Real.pi + Real.pi) = 1 := by
  rw [← two_mul]
  exact Real.cos_two_pi

/-! ### H126: strays and the number of writes -/

/-- **Strays go as the root of the writes (H126).** Four times as many
writes in flight double the typical field at a place. -/
theorem strays_as_root : Real.sqrt (40 / 10) = 2 := by
  rw [show (40 / 10 : ℝ) = 2 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)

/-! ### H128: the stray field's two parts -/

/-- **A floor under the strays (H128).** With `(typical)² = a/N + b`, no
number `N` of senders brings the square under `b`. -/
theorem floor_under_strays (a b N : ℝ) (ha : 0 ≤ a) (hN : 0 < N) : b ≤ a / N + b := by
  have h := div_nonneg ha hN.le
  linarith

/-- **The floor goes as the cube (H128).** Pulses half as long: an eighth. -/
theorem floor_goes_as_cube : ((1 : ℝ) / 2) ^ 3 = 1 / 8 := by
  norm_num

/-! ### H129: reading again -/

/-- **The majority errs less (H129).** If each read errs one time in twenty,
independently, the majority of three errs `3p² − 2p³`, under one in a
hundred. -/
theorem majority_errs_less :
    3 * (1 / 20 : ℝ) ^ 2 - 2 * (1 / 20 : ℝ) ^ 3 < 1 / 100 := by
  norm_num

/-! ### H130: the sound needed -/

/-- **The stress needed (H130).** If the strain's effect `(3/2)·λ·σ` is to be
the share `e` of the hold `K`, then `σ = 2·e·K/(3·λ)`. -/
theorem stress_needed (e K lam sig : ℝ) (hl : lam ≠ 0)
    (h : e * K = 3 / 2 * lam * sig) : sig = 2 * e * K / (3 * lam) := by
  field_simp
  linarith

/-! ### H131: the lasting stream -/

/-- **Writes in flight (H131).** A write's pulses spend 120 pulse lengths in
the block; with a write every 6 pulse lengths twenty are in flight, with one
every 3, forty. -/
theorem writes_in_flight : (120 : ℝ) / 6 = 20 ∧ (120 : ℝ) / 3 = 40 := by
  constructor <;> norm_num

/-! ### H132: a listener who knows -/

/-- **Knowing reads better (H132).** 475 of 480 bits against 464 of 480. -/
theorem knowing_reads_better : (464 : ℝ) / 480 < 475 / 480 := by
  norm_num

/-! ### H133: the reduced mass first -/

/-- **Each nucleus carries half the cloud (H133).** With the curve scaled by
`s = 1/(1 + m/(2M))`, the nuclei vibrate as if their mass were
`M/s = M + m/2`. -/
theorem carries_half_the_cloud (M m : ℝ) (hM : 0 < M) :
    M / (1 / (1 + m / (2 * M))) = M + m / 2 := by
  have hM' : M ≠ 0 := ne_of_gt hM
  rw [div_div_eq_mul_div, div_one, mul_add, mul_one]
  congr 1
  field_simp

/-! ### H134: the cloud's lag -/

/-- **The shortfall far apart (H134).** With `x = m/M`, the treatment of H133
gives the far-apart cloud the factor `1/(1 + x/2)²` where the atom's true
factor is `1/(1 + x)`; the first is the smaller, by about `x²/4`. -/
theorem atom_limit_shortfall (x : ℝ) (hx : 0 < x) :
    1 / (1 + x / 2) ^ 2 < 1 / (1 + x) := by
  have h1 : 0 < 1 + x := by linarith
  have hx2 : 0 < x ^ 2 := pow_pos hx 2
  have h2 : 1 + x < (1 + x / 2) ^ 2 := by
    have : (1 + x / 2) ^ 2 = 1 + x + x ^ 2 / 4 := by ring
    rw [this]
    linarith
  exact one_div_lt_one_div_of_lt h1 h2

/-! ### H135: the whole second order -/

/-- **The standing part far apart (H135).** There `W ψ₀ = ¼∇²ψ₀`, the sum
over states of `|⟨n|∇²ψ₀⟩|²/(E_n − E₀)` is `4·(1/2)`, and `c2 = 1/8`. -/
theorem standing_part_far_apart : ((1 : ℝ) / 4) ^ 2 * (4 * (1 / 2)) = 1 / 8 := by
  norm_num

/-! ### H136: the lag's denominators -/

/-- **The first correction is on the safe side (H136).** For a gap `g > 0`
and the nuclei's energy `k ≥ 0`, `1/(g + k)` is at least `1/g − k/g²`: the
first correction never takes away too much. -/
theorem denominators_first_correction (g k : ℝ) (hg : 0 < g) (hk : 0 ≤ k) :
    1 / g - k / g ^ 2 ≤ 1 / (g + k) := by
  have hgk : 0 < g + k := by linarith
  have h : 1 / (g + k) - (1 / g - k / g ^ 2) = k ^ 2 / (g ^ 2 * (g + k)) := by
    field_simp
    ring
  have h2 : 0 ≤ k ^ 2 / (g ^ 2 * (g + k)) :=
    div_nonneg (sq_nonneg k) (mul_pos (pow_pos hg 2) hgk).le
  linarith

/-! ### H137: a level foretold -/

/-- **Foretold within the stated bounds (H137).** The published T₂⁺ levels
lie 0.891 and 0.986 micro-units below the computed ones; 0.91 (within 0.05)
and 1.00 (within 0.08) were foretold. -/
theorem foretold_within :
    |(-0.891 : ℝ) - (-0.91)| < 0.05 ∧ |(-0.986 : ℝ) - (-1.00)| < 0.08 := by
  constructor <;> norm_num [abs_lt]

/-- **The ladder (H137).** The largest remainder up the T₂⁺ ladder, 1.417
micro-units, over the ladder's span of 72 630, is under two parts in a
hundred thousand. -/
theorem ladder_within : (1.417 : ℝ) / 72630 < 2 / 100000 := by
  norm_num

/-! ### H138: unequal nuclei -/

/-- **Unlike nuclei as like ones (H138).** Two nuclei of masses `a` and `b`
move apart as two like nuclei of mass `2ab/(a+b)` would: `1/a + 1/b = 2/M`. -/
theorem unlike_nuclei_mass (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    1 / a + 1 / b = 2 / (2 * a * b / (a + b)) := by
  have hab : a + b ≠ 0 := (add_pos ha hb).ne'
  have ha' : a ≠ 0 := ha.ne'
  have hb' : b ≠ 0 := hb.ne'
  field_simp
  <;> ring

/-- **Nine times larger (H138).** Per unit of the vibration's momentum the
unlike term of a proton and a deuteron is about nine times that of a
deuteron and a triton. -/
theorem unlike_term_nine_times :
    (9 : ℝ) < ((1 / 1836.152701 - 1 / 3670.483014) / (1 / 3670.483014 - 1 / 5496.92158)) ^ 2 ∧
    ((1 / 1836.152701 - 1 / 3670.483014) / (1 / 3670.483014 - 1 / 5496.92158)) ^ 2 < (91 : ℝ) / 10 := by
  constructor <;> norm_num

/-! ### H139: the unlike term whole -/

/-- **The kinetic energy of two unlike nuclei (H138, H139).** With `x` the
momentum of their parting and `y` that of the light particle counted from
the midpoint, the nuclei carry `x − y/2` and `x + y/2`; their energy is that
of like nuclei plus a cross term with `(1/a − 1/b)/2`. -/
theorem unlike_kinetic_split (a b x y : ℝ) :
    (x - y / 2) ^ 2 / (2 * a) + (x + y / 2) ^ 2 / (2 * b) =
      (1 / a + 1 / b) / 2 * x ^ 2 + (1 / a + 1 / b) / 8 * y ^ 2
        - (1 / a - 1 / b) / 2 * (x * y) := by
  ring

/-! ### H140: the ladders against the line -/

/-- **Four ladders on one line (H140).** The levels compared number
`10 + 13 + 11 + 13 = 47`, and the largest distance from the line, 0.0127
micro-units, is under 0.013. -/
theorem ladders_on_one_line : 10 + 13 + 11 + 13 = 47 ∧ (0.0127 : ℝ) < 0.013 := by
  constructor <;> norm_num

/-! ### H141, H142 -/

/-- **The unlike denominators' correction is small (H141).** It is 0.0010
micro-units where 0.0047 was to be explained: under a third. -/
theorem unlike_denominators_small : (0.0010 : ℝ) / 0.0047 < 1 / 3 := by
  norm_num

/-- **The mended standing part agrees between limits (H142).** For ppμ it is
1088.91, 1087.64 and 1093.17 micro-units under the limits 1e-10, 1e-12 and
1e-9: within 1.5 % and 5 % as foretold. -/
theorem mended_standing_agrees :
    ((1088.91 : ℝ) - 1087.64) / 1087.64 < 15 / 1000 ∧
    ((1093.17 : ℝ) - 1087.64) / 1087.64 < 5 / 100 := by
  constructor <;> norm_num

/-! ### H143: how far the count holds -/

/-- **The count holds far up the ladder (H143).** At the HD⁺ level reaching
`R = 9` the distance from the line is 0.0245 micro-units, under the 0.1
foretold; and at `v = 19` the standing part, 1.2089, still carries more than
nine tenths of the departure. -/
theorem count_holds_far :
    (0.0245 : ℝ) < 0.1 ∧ (9 : ℝ) / 10 < (1.2089 - 0.1123) / 1.2089 := by
  constructor <;> norm_num

/-! ### H144: the standing part's denominator -/

/-- **The correction at v = 18 (H144).** Of the drift of 0.0385 micro-units it
takes 0.0308: four fifths, and no more than the whole. -/
theorem standing_denominator_share :
    (4 : ℝ) / 5 ≤ 0.0308 / 0.0385 ∧ (0.0308 : ℝ) < 0.0385 := by
  constructor <;> norm_num

/-- **What the muonic ions are left with (H142).** After every part computed,
127.4, 21.0 and 6.2 micro-units remain of distances of 44 510, 23 746 and
16 275: under 0.3 %, 0.1 % and 0.05 %. -/
theorem muonic_remainders_small :
    (127.4 : ℝ) / 44510 < 3 / 1000 ∧ (21.0 : ℝ) / 23746 < 1 / 1000 ∧
    (6.2 : ℝ) / 16275 < 5 / 10000 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H145: where the count breaks -/

/-- **The correction exceeds the part (H145).** For pdμ and ptμ the first
correction to the standing part is larger than the part itself; for dtμ it
is not. -/
theorem correction_exceeds_the_part :
    (2011.59 : ℝ) < 4640.36 ∧ (3356.66 : ℝ) < 4023.97 ∧ (28.46 : ℝ) < 176.38 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H146: the two curves together -/

/-- **The check and the miss (H146).** For HD⁺ the two curves together give
0.0767 where the count gave 0.0769 (within 3 %); for pdμ, ptμ, dtμ they give
more than 1.1 times the true effect. -/
theorem two_curves_check :
    ((0.0769 : ℝ) - 0.0767) / 0.0769 < 3 / 100 ∧
    (11 : ℝ) / 10 < 1649.10 / 1221.4 ∧ (11 : ℝ) / 10 < 2862.75 / 2199.7 ∧
    (11 : ℝ) / 10 < 171.54 / 143.9 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H147: the scale of the unlike term -/

/-- **The scale of the unlike term (H147).** Left unscaled, the unlike parts
of pdμ (like nuclei of mass 11.8384) were too large by `(1 + 1/(2·11.8384))²`,
between 8 and 9 per cent; for HD⁺ (mass 2447.8) by under a tenth of a
per cent. -/
theorem kappa_scale :
    (108 : ℝ) / 100 < (1 + 0.5 / 11.8384) ^ 2 ∧ (1 + 0.5 / 11.8384 : ℝ) ^ 2 < 109 / 100 ∧
    (1 + 0.5 / 2447.8 : ℝ) ^ 2 < 1001 / 1000 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H148: the two curves take the drift away -/

/-- **The two curves take the drift away (H148).** At the HD⁺ level `v = 19`
the count missed the line by 0.1117 micro-units and the two curves together
by 0.0023; the largest miss of the twenty levels, 0.0045, is inside the
0.013 foretold. -/
theorem two_curves_take_the_drift :
    (0.0023 : ℝ) < 0.1117 / 40 ∧ (0.0045 : ℝ) < 0.013 := by
  constructor <;> norm_num

/-- **The settings H148 rests on.** Under the other limit the largest miss of
the twenty levels, 0.0059, is inside the 0.006 foretold; a finer step moves
the top level by 0.00078, more than the 0.0005 foretold, and the settled miss
there, 0.0033, is still under a thirtieth of the count's 0.1117. -/
theorem two_curves_other_settings :
    (0.0059 : ℝ) < 0.006 ∧ (0.0005 : ℝ) < 1.35447 - 1.35369 ∧ (0.0033 : ℝ) < 0.1117 / 30 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H149: the other odd states' moving part -/

/-- **The other odd states' moving part is small (H149).** In pdμ it is 21.84
of the 103.55 micro-units of the moving part, under a quarter, and its
denominators' correction, 3.29, is under a fiftieth of the 222.46 that the
computed effect is over the true one. -/
theorem other_states_moving_small :
    (21.84 : ℝ) < 103.55 / 4 ∧ (3.29 : ℝ) < (1443.86 - 1221.4) / 50 := by
  constructor <;> norm_num

/-! ### H150: the two curves up the DT⁺ ladder -/

/-- **DT⁺ by the two curves (H150).** The largest miss of the thirteen levels,
0.0010 micro-units, is inside the 0.004 foretold, and the largest difference
from the count, 0.1184 − 0.1178, inside the 0.002 foretold. -/
theorem dt_ladder_two_curves :
    (0.0010 : ℝ) < 0.004 ∧ (0.1184 : ℝ) - 0.1178 < 0.002 := by
  constructor <;> norm_num

/-- **The like remainder cannot close the account (H149).** For the computed
unlike effects of pdμ, ptμ, dtμ to be right, like nuclei of their masses would
have to be left with more than the lighter like ion is: more than ppμ's 127.45
for the first two, more than ddμ's 21.02 for the third. -/
theorem like_remainder_cannot_close :
    (127.45 : ℝ) < -1161.09 - (-1440.57) ∧ (127.45 : ℝ) < -2155.27 - (-2538.28) ∧
    (21.02 : ℝ) < -131.68 - (-158.56) := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- **What is over goes as the inverse mass (H149, seen afterwards).** The
excess of the computed unlike effect over the true one, as a share, times the
chain's mass, lies between 2.1 and 2.25 for pdμ, ptμ and dtμ alike. -/
theorem excess_goes_as_inverse_mass :
    (2.1 : ℝ) < (1440.57 / 1221.4 - 1) * 12.3384 ∧ (1440.57 / 1221.4 - 1 : ℝ) * 12.3384 < 2.25 ∧
    (2.1 : ℝ) < (2538.28 / 2199.7 - 1) * 13.8134 ∧ (2538.28 / 2199.7 - 1 : ℝ) * 13.8134 < 2.25 ∧
    (2.1 : ℝ) < (158.56 / 143.9 - 1) * 21.7884 ∧ (158.56 / 143.9 - 1 : ℝ) * 21.7884 < 2.25 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H151: the whole problem solved at once; the terms of order κ²/M -/

/-- **Far apart (H151).** The two atoms' energies, `-1/(2(1 + 1/M₁))` and
`-1/(2(1 + 1/M₂))` in the light particle's units, differ by
`κ / ((1 + 1/M₁)(1 + 1/M₂))` with `κ = (1/M₁ - 1/M₂)/2`. -/
theorem far_apart_splitting (M₁ M₂ : ℝ) (h₁ : 0 < M₁) (h₂ : 0 < M₂) :
    (1 / 2 : ℝ) * (1 / (1 + 1 / M₂) - 1 / (1 + 1 / M₁)) =
      ((1 / M₁ - 1 / M₂) / 2) / ((1 + 1 / M₁) * (1 + 1 / M₂)) := by
  have h3 : (1 + 1 / M₁) ≠ 0 := by positivity
  have h4 : (1 + 1 / M₂) ≠ 0 := by positivity
  field_simp
  ring

/-- **The far-apart factor (H151).** For pdμ (masses 8.880244 and 17.751675
muon masses, `2μ = 11.8384`) the chain's unlike effect is too large far apart
by `F²` with `F = (1 + 1/M₁)(1 + 1/M₂)/(1 + 1/(2·2μ))²`: between 1.170 and
1.172. -/
theorem far_apart_factor :
    (1.170 : ℝ) < ((1 + 1 / 8.880244) * (1 + 1 / 17.751675) / (1 + 0.5 / 11.8384) ^ 2) ^ 2 ∧
    ((1 + 1 / 8.880244) * (1 + 1 / 17.751675) / (1 + 0.5 / 11.8384 : ℝ) ^ 2) ^ 2 < 1.172 := by
  constructor <;> norm_num

/-- **The direct solution as referee (H151).** The unlike effect solved at
once is within 8 micro-units of the one read in H145 for pdμ, ptμ, dtμ, and
the chain's whole effect over it is within 0.015 of the far-apart factor
squared. -/
theorem whole_at_once_referee :
    (1223.31 : ℝ) - 1221.4 < 8 ∧ (2201.23 : ℝ) - 2199.7 < 8 ∧ (144.18 : ℝ) - 143.9 < 8 ∧
    (1443.86 : ℝ) / 1223.31 - 1.1706 < 0.015 ∧ (0 : ℝ) < 1443.86 / 1223.31 - 1.1706 ∧
    (2544.02 : ℝ) / 2201.23 - 1.1500 < 0.015 ∧ (0 : ℝ) < 2544.02 / 2201.23 - 1.1500 ∧
    (158.89 : ℝ) / 144.18 - 1.0948 < 0.015 ∧ (0 : ℝ) < 158.89 / 144.18 - 1.0948 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H152: a ladder of made-up masses -/

/-- **The product up the ladder (H152).** With the nuclei of pdμ made 2, 4
and 8 times heavier, the chain's excess over the direct solution, times the
chain's mass, stays between 2.0 and 2.4. -/
theorem ladder_product :
    (2.0 : ℝ) < (359.132 / 329.089 - 1) * 24.177 ∧ (359.132 / 329.089 - 1 : ℝ) * 24.177 < 2.4 ∧
    (2.0 : ℝ) < (92.130 / 87.961 - 1) * 47.853 ∧ (92.130 / 87.961 - 1 : ℝ) * 47.853 < 2.4 ∧
    (2.0 : ℝ) < (24.447 / 23.848 - 1) * 95.207 ∧ (24.447 / 23.848 - 1 : ℝ) * 95.207 < 2.4 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H153: what the chain is left with for like nuclei -/

/-- **The denominator's series, with what is left over (H153).** With the gap `g`
and the nuclei's own energy `k` in the denominator,
`1/(g + k) = 1/g − k/g² + k²/(g²(g + k))`: the first two terms are what the
chain had (for the lag), the last is everything beyond. -/
theorem denominator_series (g k : ℝ) (hg : 0 < g) (hk : 0 < g + k) :
    1 / (g + k) = 1 / g - k / g ^ 2 + k ^ 2 / (g ^ 2 * (g + k)) := by
  have h1 : g ≠ 0 := ne_of_gt hg
  have h2 : g + k ≠ 0 := ne_of_gt hk
  field_simp
  ring

/-- **The first term takes away too much (H153).** For one level with coupling
`w`, the second-order energy with the whole denominator lies below the gap-only
value corrected by the first term of the series. -/
theorem first_term_overshoots (w g k : ℝ) (hg : 0 < g) (hk : 0 < g + k) :
    -(w ^ 2 / (g + k)) ≤ -(w ^ 2 / g) + w ^ 2 * k / g ^ 2 := by
  have h := denominator_series g k hg hk
  have h3 : 0 ≤ w ^ 2 * (k ^ 2 / (g ^ 2 * (g + k))) :=
    mul_nonneg (sq_nonneg w) (div_nonneg (sq_nonneg k) (le_of_lt (mul_pos (pow_pos hg 2) hk)))
  have h4 : w ^ 2 / (g + k) = w ^ 2 * (1 / (g + k)) := by ring
  have h5 : w ^ 2 * (1 / g - k / g ^ 2 + k ^ 2 / (g ^ 2 * (g + k))) =
      w ^ 2 / g - w ^ 2 * k / g ^ 2 + w ^ 2 * (k ^ 2 / (g ^ 2 * (g + k))) := by ring
  rw [h4, h, h5]
  linarith

/-- **The account for like nuclei (H153).** For ppμ, ddμ, ttμ the pieces (lag,
standing, mixed, the grid's own coupling, fourth order, beyond) add to what the
chain is left with within 0.1 micro-units, and the other states' turning with
the axis in the denominators is between 0.8 and 0.9 of it. -/
theorem like_remainder_account :
    (3.553 + 84.499 + 43.512 - 0.199 - 4.112 - 0.109 : ℝ) - 127.189 < 0.1 ∧
    (-0.1 : ℝ) < 3.553 + 84.499 + 43.512 - 0.199 - 4.112 - 0.109 - 127.189 ∧
    (1.885 + 12.138 + 9.331 - 0.116 - 1.379 - 0.013 : ℝ) - 21.833 < 0.1 ∧
    (-0.1 : ℝ) < 1.885 + 12.138 + 9.331 - 0.116 - 1.379 - 0.013 - 21.833 ∧
    (0.754 + 3.763 + 3.554 - 0.084 - 0.600 - 0.003 : ℝ) - 7.384 < 0.1 ∧
    (-0.1 : ℝ) < 0.754 + 3.763 + 3.554 - 0.084 - 0.600 - 0.003 - 7.384 ∧
    (0.8 : ℝ) < 110.502 / 127.189 ∧ (110.502 : ℝ) / 127.189 < 0.9 ∧
    (0.8 : ℝ) < 18.023 / 21.833 ∧ (18.023 : ℝ) / 21.833 < 0.9 ∧
    (0.8 : ℝ) < 6.149 / 7.384 ∧ (6.149 : ℝ) / 7.384 < 0.9 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H154: the first-order stage in the two programs -/

/-- **A cloud turned by a finite angle underestimates the turning (H154).** For a
part of the cloud with angular momentum `m` about the turning axis, the chain's
estimate `2 (1 − cos (m θ)) / θ²` from the cloud turned by the angle `θ` never
exceeds the true `m²`. -/
theorem turned_cloud_underestimates (m θ : ℝ) (hθ : θ ≠ 0) :
    2 * (1 - Real.cos (m * θ)) / θ ^ 2 ≤ m ^ 2 := by
  have h := Real.one_sub_sq_div_two_le_cos (x := m * θ)
  have hpos : 0 < θ ^ 2 := by positivity
  have h2 : (m * θ) ^ 2 = m ^ 2 * θ ^ 2 := by ring
  rw [div_le_iff₀ hpos]
  linarith

/-- **The account for the first-order stage (H154).** For ppμ, ddμ, ttμ the
pieces (the lower end, the turned cloud, the points 0.1 apart, the two ways of
differencing, the direct solution's own spline) add to the chain less the
direct solution within 0.005 micro-units. -/
theorem first_stage_account :
    (-2.729 - 1.117 - 0.172 - 0.176 + 0.024 : ℝ) - (-4.170) < 0.005 ∧
    (-0.005 : ℝ) < -2.729 - 1.117 - 0.172 - 0.176 + 0.024 - (-4.170) ∧
    (-0.666 - 0.455 - 0.202 - 0.096 - 0.039 : ℝ) - (-1.458) < 0.005 ∧
    (-0.005 : ℝ) < -0.666 - 0.455 - 0.202 - 0.096 - 0.039 - (-1.458) ∧
    (-0.200 - 0.277 - 0.192 - 0.066 - 0.027 : ℝ) - (-0.763) < 0.005 ∧
    (-0.005 : ℝ) < -0.200 - 0.277 - 0.192 - 0.066 - 0.027 - (-0.763) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H155: the grains make the block softer -/

/-- **One coupling, two ways (H155).** If lowering the hold by `e` takes the
stress `σ = C·ε` with `e·K = (3/2)·λ·σ` (H130), then the number that says how
much softer the grains make the block, `((3/2)λ)²·C/K`, is `e` times the
grain's own strain `(3/2)λ` over the sound's strain `ε`: what the sound must
be to move the grains fixes how much the grains move the sound. -/
theorem coupling_two_ways (lam K C e eps : ℝ) (hK : K ≠ 0) (he : eps ≠ 0)
    (h : e * K = 3 / 2 * lam * (C * eps)) :
    (3 / 2 * lam) ^ 2 * C / K = e * (3 / 2 * lam) / eps := by
  rw [div_eq_div_iff hK he]
  linear_combination (-(3 / 2 * lam)) * h

/-- **A softer block is slower, by at most half the softening (H155).** With
the compliance `1 + x` times what it was (`x = g·χ ≥ 0`), the time the sound
takes grows by the factor `√(1 + x)`, between 1 and `1 + x/2`. -/
theorem soft_block_is_slow (x : ℝ) (hx : 0 ≤ x) :
    1 ≤ Real.sqrt (1 + x) ∧ Real.sqrt (1 + x) ≤ 1 + x / 2 := by
  constructor
  · calc (1 : ℝ) = Real.sqrt 1 := Real.sqrt_one.symm
      _ ≤ Real.sqrt (1 + x) := Real.sqrt_le_sqrt (by linarith)
  · calc Real.sqrt (1 + x) ≤ Real.sqrt ((1 + x / 2) ^ 2) :=
          Real.sqrt_le_sqrt (by nlinarith [sq_nonneg x])
      _ = 1 + x / 2 := Real.sqrt_sq (by linarith)

/-- **The speed must be right to under two parts in a hundred (H155).** Half
the two grains' answers at rest, 0.1944 and 0.0498, are the slowing 0.0972·g
of the empty block and 0.0249·g of the written one, 0.0723·g apart; a tenth
of the sum is lost at g = 0.187 when the field is turned on after the timing
and at g = 0.265 when the block is written full after it: both are a speed
off by between 0.018 and 0.0195. -/
theorem speed_tolerance_account :
    (0.1944 : ℝ) / 2 = 0.0972 ∧ (0.0498 : ℝ) / 2 = 0.0249 ∧
    (0.0972 : ℝ) - 0.0249 = 0.0723 ∧
    (0.018 : ℝ) < 0.0972 * 0.187 ∧ (0.0972 : ℝ) * 0.187 < 0.0195 ∧
    (0.018 : ℝ) < 0.0723 * 0.265 ∧ (0.0723 : ℝ) * 0.265 < 0.0195 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H156: the size of the spot -/

/-- **Cells by their spacing (H156).** A block a hundred pulse widths across
holds a million cells one width apart, 125 000 at two widths, about 37 000
at three and 15 625 at four. -/
theorem cells_by_spacing :
    (100 : ℝ) ^ 3 = 1000000 ∧ ((100 : ℝ) / 2) ^ 3 = 125000 ∧
    (37037 : ℝ) < ((100 : ℝ) / 3) ^ 3 ∧ ((100 : ℝ) / 3) ^ 3 < 37038 ∧
    ((100 : ℝ) / 4) ^ 3 = 15625 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **The spot from the pulse's top (H156).** Near its top the pulse is
`1 - x²` (x in pulse widths), and at the distance `r` from the target the
pulses arrive shifted by amounts spread evenly from `-r` to `r`, mean square
`r²/3`: the sum there is about `1 - r²/3`, which is still over 0.6 at one
width and over 0.875 only inside 0.61 widths. -/
theorem spot_from_the_top (r : ℝ) :
    (r ^ 2 / 3 < 0.4 ↔ r ^ 2 < 1.2) ∧ (1 - (1 : ℝ) ^ 2 / 3 > 0.6) ∧
    (1 - (0.61 : ℝ) ^ 2 / 3 > 0.875) ∧ (1 - (0.62 : ℝ) ^ 2 / 3 < 0.875) := by
  refine ⟨⟨fun h => by linarith, fun h => by linarith⟩, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H157: the burst from a turning cell -/

/-- **The burst at a neighbour, in the grain's own units (H157).** A clump of
volume `V` whose `m_z²` changes at the second rate `b` per (time unit `τ₀`)²
lowers the hold at the distance `ρ` pulse widths by `κ·V·(b/τ₀²)/(k·c²·ρ·w)`
(`k = 4π`); with the pulse width `w = c·τ₀·W` that is `q·W²·b/(k·ρ)`,
`q = κ·V/w³`: the clump enters only by its size in cubic pulse widths times
the coupling. -/
theorem burst_at_a_neighbour (kap V b tau0 c rho W k : ℝ) (hc : c ≠ 0)
    (ht : tau0 ≠ 0) (hr : rho ≠ 0) (hW : W ≠ 0) (hk : k ≠ 0) :
    kap * V * (b / tau0 ^ 2) / (k * c ^ 2 * (rho * (c * tau0 * W))) =
      kap * V / (c * tau0 * W) ^ 3 * W ^ 2 * b / (k * rho) := by
  first
    | (field_simp; ring)
    | field_simp

/-- **The clump that spares its neighbour (H157).** No neighbour two pulse
widths away is turned for `q = κ·V/width³` up to 1.0 (pulses 10 time units
wide) and 0.075 (30 wide). For Terfenol-D grains of 0.1 T (κ = 1.695) that
is a cube of grain 0.83 widths on a side and 0.35; for the softest grains
(κ = 16.948) 0.38 and 0.16. -/
theorem clump_that_spares_the_neighbour :
    (0.83 : ℝ) ^ 3 * 1.695 < 1.0 ∧ (1.0 : ℝ) < 0.84 ^ 3 * 1.695 ∧
    (0.35 : ℝ) ^ 3 * 1.695 < 0.075 ∧ (0.075 : ℝ) < 0.36 ^ 3 * 1.695 ∧
    (0.38 : ℝ) ^ 3 * 16.948 < 1.0 ∧ (1.0 : ℝ) < 0.39 ^ 3 * 16.948 ∧
    (0.16 : ℝ) ^ 3 * 16.948 < 0.075 ∧ (0.075 : ℝ) < 0.17 ^ 3 * 16.948 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H158: reading cells that lie close -/

/-- **A level and a slope are what the second difference cannot see (H158).**
The sound a small source sends is the second rate of change of its `m_z²`
(H157); a listener who sums it twice gets `m_z²` back but for a level and a
slope, the two constants H123's listener fits. -/
theorem level_and_slope_vanish (a b t h : ℝ) :
    (a + b * (t + h)) - 2 * (a + b * t) + (a + b * (t - h)) = 0 := by
  ring

/-- **Reading close cells, the counts (H158).** On a quiet block with cells
2 or 3 pulse widths apart the listener who sums twice reads 87 of 162 right
(under 80 %), the one who takes the sound as it comes 162; in the densest
stream at 2 widths the reading lowers a hold by 0.386, 0.014 short of the
threshold. -/
theorem close_reading_account :
    (87 : ℝ) / 162 < 0.8 ∧ (147 : ℝ) / 162 > 0.9 ∧ (160 : ℝ) / 162 > 0.97 ∧
    (0.386 : ℝ) < 0.4 ∧ (0.4 : ℝ) - 0.386 < 0.015 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H159: the older reading streams with the sound as it comes -/

/-- **The second difference of a swing (H159).** Taking the sound as it
comes multiplies a swing of frequency `ω` by `-2 (1 - cos (ω h))`, which for
small steps is `-(ω h)²`: fast shaking of a grain counts for more than the
slow dip of its read, and a listener who fits the quiet answer is thrown by
it. -/
theorem second_difference_of_a_swing (ω t h : ℝ) :
    Real.cos (ω * (t + h)) - 2 * Real.cos (ω * t) + Real.cos (ω * (t - h))
      = -2 * (1 - Real.cos (ω * h)) * Real.cos (ω * t) := by
  rw [mul_add, mul_sub, Real.cos_add, Real.cos_sub]
  ring

/-- **The older streams read both ways, the counts (H159).** Of 880 bits in
22 streams the plain listener reads 854 with the sound summed twice and 815
with it as it comes; the listener who knows reads 871 and 880; the others'
part falls by 1.3, not the 1.5 foretold. -/
theorem older_reads_account :
    (815 : ℝ) < 854 ∧ (871 : ℝ) < 880 ∧ (880 : ℝ) - 815 = 65 ∧
    (0.315 : ℝ) / 0.245 < 1.5 ∧ (0.315 : ℝ) / 0.245 > 1.28 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H160, H161: noise in the listening -/

/-- **What an array gains (H160).** `N` listeners each hear the answer `a`
and their own noise of mean square `σ²`; added, the answer is `N a` and the
noise's mean square `N σ²`, so the answer's power over the noise's is `N`
times one listener's. -/
theorem array_gain (N a σ : ℝ) (hN : N ≠ 0) (hσ : σ ≠ 0) :
    (N * a) ^ 2 / (N * σ ^ 2) = N * (a ^ 2 / σ ^ 2) := by
  first | (field_simp; ring) | field_simp

/-- **A share's error is the noise laid along the answer (H160).** Fitting
`b` times a known answer `x` to what is heard, `b x + n`, gives
`(x·(b x + n)) / (x·x)`: off by `(x·n) / (x·x)`, linear in the noise. -/
theorem share_error (b xx xn : ℝ) (hxx : xx ≠ 0) :
    (b * xx + xn) / xx - b = xn / xx := by
  first | (field_simp; ring) | field_simp

/-- **How much noise is stood, the counts (H160).** Noise as a multiple of a
cell's answer at one listener, for 1 % misread after two rounds: 7.44 when
the noise is flat in the sound as it comes and the listening is as it comes,
1.18 for the listener who sums twice (over 6 times less); with noise flat in
the sound summed twice, 8.81 against 1.15; with noise flat in the sound
summed once the two are within a fifth; close cells stand 0.90 and 0.77 of
what cells far apart stand. -/
theorem noise_stood_account :
    (7.44 : ℝ) / 1.18 > 6 ∧ (8.81 : ℝ) / 1.15 > 7 ∧ (6.34 : ℝ) / 5.42 < 1.2 ∧
    (6.72 : ℝ) / 7.44 > 0.9 ∧ (5.76 : ℝ) / 7.44 > 0.77 ∧ (5.76 : ℝ) / 7.44 < 1 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **A standing wave's strain at temperature `T` (H161).** Half of `kT` is
strain energy, `½ C ε² V`, so the mean square strain of one standing wave is
`kT / (C V)`. -/
theorem strain_of_a_standing_wave (kT C V : ℝ) (hC : C ≠ 0) (hV : V ≠ 0) :
    1 / 2 * C * (kT / (C * V)) * V = kT / 2 := by
  first | (field_simp; ring) | field_simp

/-- **The clump that is heard over the block's heat (H161).** Terfenol-D at
0.1 T, 98 listeners, one read at the strength 0.2: the heat is 6.60 times
the answer of a clump of `q = 1` at one listener, and two rounds stand 6.34
for 1 % misread and 4.33 for 0.1 %: `q` of 1.04 and 1.52, against the 1.33
that H157 allows with cells 3 widths apart. The `q` needed goes as the square
root of the grain's field. -/
theorem heat_noise_account :
    (6.60 : ℝ) / 6.34 < 1.05 ∧ (6.60 : ℝ) / 6.34 > 1.04 ∧ (6.60 : ℝ) / 4.33 > 1.52 ∧
    (1.07 : ℝ) < 1.33 ∧ (1.33 : ℝ) < 1.61 ∧
    (0.316 : ℝ) ^ 2 < 0.1 ∧ (0.1 : ℝ) < 0.317 ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! H162: a clump of many unlike grains read against the heat.

`answer_convex_in_the_hold`: a grain's answer, written as a + b (k - 1) + c (k - 1)^2 in its hold k,
averaged over two grains whose holds lie the same distance s on either side of 1, is a + c s^2:
the first-order part cancels, and when c > 0 (the answer bends upward, as fitted: c about 21 to 39)
the mean grain answers more than the grain of hold 1.

`q_needed_scales`: a listener's misread depends on q m / sigma only (q the clump's strength, m the
margin of its share, sigma the share's error at q = 1); two listeners or clumps that misread alike
have q2 / q1 = (m1 sigma2) / (m2 sigma1). -/

theorem answer_convex_in_the_hold (a b c s : ℝ) :
    ((a + b * s + c * s ^ 2) + (a + b * (-s) + c * (-s) ^ 2)) / 2 = a + c * s ^ 2 := by
  ring

theorem mean_grain_answers_more (a b c s : ℝ) (hc : 0 < c) (hs : s ≠ 0) :
    a < ((a + b * s + c * s ^ 2) + (a + b * (-s) + c * (-s) ^ 2)) / 2 := by
  rw [answer_convex_in_the_hold]
  have : 0 < s ^ 2 := lt_of_le_of_ne (sq_nonneg s) (Ne.symm (pow_ne_zero 2 hs))
  nlinarith

theorem q_needed_scales (q1 q2 m1 m2 s1 s2 : ℝ) (hm2 : m2 ≠ 0) (hs1 : s1 ≠ 0)
    (hs2 : s2 ≠ 0) (hq1 : q1 ≠ 0) (h : q1 * m1 / s1 = q2 * m2 / s2) :
    q2 / q1 = (m1 * s2) / (m2 * s1) := by
  rw [div_eq_div_iff hs1 hs2] at h
  rw [div_eq_div_iff hq1 (mul_ne_zero hm2 hs1)]
  linear_combination -h

/-! H164: the algebra behind the sensor-against-heat estimate (not built here; built on Modal later).

`heat_pressure_is_mellen`: H161's strain spectrum kT w^2 / (pi C c^3) (one-sided, a hertz), turned
into pressure by C = rho c^2 and with w = 2 pi f, is Mellen's thermal pressure 4 pi rho kT f^2 / c.

`heat_displacement_is_flat`: the same spectrum turned into displacement (u = strain c / w for a wave
of speed c) is kT / (pi rho c^3), with no frequency left in it: flat in displacement, which is the
sound summed once. -/

theorem heat_pressure_is_mellen (ρ c k f : ℝ) (hρ : ρ ≠ 0) (hc : c ≠ 0) :
    (ρ * c ^ 2) ^ 2 * (k * (2 * Real.pi * f) ^ 2 / (Real.pi * (ρ * c ^ 2) * c ^ 3))
      = 4 * Real.pi * ρ * k * f ^ 2 / c := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  first | (field_simp; ring) | field_simp

theorem heat_displacement_is_flat (ρ c k w : ℝ) (hρ : ρ ≠ 0) (hc : c ≠ 0) (hw : w ≠ 0) :
    c ^ 2 * (k * w ^ 2 / (Real.pi * (ρ * c ^ 2) * c ^ 3)) / w ^ 2
      = k / (Real.pi * ρ * c ^ 3) := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  first | (field_simp; ring) | field_simp

/-! ### H163: more listeners -/

/-- **Why the listener told all goes as √N (H163).** With `N` listeners and
noise independent from listener to listener, a cell's heard noise is
`σ₁ A / √N` (each listener's noise `σ₁` times the answer `A`, added over `N`
records and divided by `N`). A listener misreads a given share when that
noise reaches the error `e` it stands, so the `σ₁` it stands is `e √N / A`,
and from `M` to `N` listeners it grows by `√(N / M)` whenever `e` and `A`
stay. For the listener told all the other cells they do: `e` is one half and
`A` is the cell's own sound at its own focus, where the delays cancel. So in
this model that listener's √N is an identity, not a finding; the runs show
only that two rounds keep reaching it. -/
theorem listeners_gain (N M e A : ℝ) (hN : 0 ≤ N) (hM : 0 < M) (he : e ≠ 0) (hA : A ≠ 0) :
    (e * Real.sqrt N / A) / (e * Real.sqrt M / A) = Real.sqrt (N / M) := by
  have hsM : Real.sqrt M ≠ 0 := (Real.sqrt_pos.mpr hM).ne'
  rw [Real.sqrt_div hN]
  first | (field_simp; ring) | field_simp

/-- **More listeners, the counts (H163).** Two rounds at 3 widths with a read
every 3 pulse lengths stand 6.72 with 98 listeners and 33.26 with 2402: the
square of the ratio is the ratio of the counts within 1 % (the identity
above, reached by the rounds). On the quiet block at 3 widths the others'
part goes from 0.258 and 0.255 to 0.246 and 0.268, within 6 % (records begun
early enough); in the stream with a read every pulse length at 2 widths the
far cells' share falls from 0.570 to 0.312, under 0.55 of itself; the plain
listener there gains 10 bits (137 to 147 of 162), more than the 6 foretold. -/
theorem more_listeners_account :
    (33.26 / 6.72 : ℝ) ^ 2 > 0.99 * (2402 / 98) ∧ (33.26 / 6.72 : ℝ) ^ 2 < 1.01 * (2402 / 98) ∧
    (0.258 : ℝ) - 0.246 < 0.06 * 0.258 ∧ (0.268 : ℝ) - 0.255 < 0.06 * 0.255 ∧
    (0.312 : ℝ) / 0.570 < 0.55 ∧ (147 : ℝ) - 137 > 6 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! H165: how well the listener who knows must know the block.
Pure arithmetic behind the result; not built here (the Lean build happens on Modal later). -/

/-- A speed wrong by eps moves a cell's answer by eps times the way there and back
(64 pulse widths each way by the mean of one over the distance): at eps = 0.3 % that is
0.384 pulse widths (3.8 time units), and at 0.1 % it is 0.128 (1.3 time units). -/
theorem shift_of_a_wrong_speed :
    (3 : ℚ) / 1000 * (64 + 64) = 48 / 125 ∧ (1 : ℚ) / 1000 * (64 + 64) = 16 / 125 := by
  constructor <;> norm_num

/-- What decides the count is the shift at which an empty cell's share crosses the line at 0.5:
about 2.2 time units on the quiet answer at the strength 0.2 (the independent check; the sign
changes only at about 3.4). The answer as it comes swings at 0.514 (its main frequency in the
streams) to 0.644 radians a time unit (the check, from the quiet answer), and with either
frequency that crossing lies between a sixth and a quarter of a swing: 2 p / 6 < 2.2 * w and
2.2 * w < 2 p / 4. The bound is stated for any p between 3.14 and 3.15 (which contains pi), not
for `Real.pi` itself. -/
theorem phase_of_a_shift (p : ℝ) (h1 : 3.14 < p) (h2 : p < 3.15) :
    2 * p / 6 < (2.2 : ℝ) * 0.514 ∧ (2.2 : ℝ) * 0.644 < 2 * p / 4 := by
  constructor <;> linarith

/-- One clock serves the whole stream: each cell's shift is eps times its own way there and back,
and those ways run from 130 to 138 pulse widths (10 time units each). At eps = 1 % the cells'
shifts differ by 0.8 time units and at 0.3 % by 0.24, both under the 2.2 at which a share
crosses 0.5. -/
theorem one_clock_for_the_stream :
    (1 : ℚ) / 100 * (138 - 130) * 10 = 4 / 5 ∧ (4 / 5 : ℚ) < 22 / 10 ∧
    (3 : ℚ) / 1000 * (138 - 130) * 10 = 6 / 25 := by
  norm_num

/-- H155's law for the speed of a block with grains, c / sqrt(1 + g chi), chi = 0.1944 for an
empty grain and 0.0498 for a written one: timed for the empty block and read half written at
g = 0.26, the square of the true speed over the taken one lies between 1.009^2 and 1.0095^2,
so the speed is wrong by 0.90 to 0.95 %. -/
theorem written_share_speed_g026 :
    let r : ℚ := (1 + 1944 / 10000 * (26 / 100)) /
      (1 + 26 / 100 * (1944 / 10000 * (1 / 2) + 498 / 10000 * (1 / 2)))
    (1009 / 1000 : ℚ) ^ 2 < r ∧ r < (10095 / 10000 : ℚ) ^ 2 := by
  norm_num

/-- The same at g = 0.04: between 1.0014^2 and 1.0015^2, the speed wrong by 0.14 to 0.15 %. -/
theorem written_share_speed_g004 :
    let r : ℚ := (1 + 1944 / 10000 * (4 / 100)) /
      (1 + 4 / 100 * (1944 / 10000 * (1 / 2) + 498 / 10000 * (1 / 2)))
    (10014 / 10000 : ℚ) ^ 2 < r ∧ r < (10015 / 10000 : ℚ) ^ 2 := by
  norm_num

/-! ### H166: the grains of one clump acting on each other -/

/-- **The dipole number (H166).** The field of grain `j` at grain `i`, in units
of the anisotropy field, is `(M_s/B_k)·V/(4π r³)` times the angle's factor; with
grains filling the share `f` of the clump and `r` counted in the clump's volume
per grain `a` (`a³ = V/f`), it is `D·(a/r)³` with `D = (M_s/B_k)·f/(4π)`. -/
theorem dipole_number (ratio V f a r pi : ℝ) (hf : f ≠ 0) (ha : a ≠ 0) (hr : r ≠ 0)
    (hpi : pi ≠ 0) (hV : V = f * a ^ 3) :
    ratio * V / (4 * pi * r ^ 3) = ratio * f / (4 * pi) * (a / r) ^ 3 := by
  subst hV
  first
    | (field_simp; ring)
    | field_simp

/-- **The two couplings in a fixed ratio (H166).** With the hold
`K = B_k·M_s/(2μ₀)`, the strain's number `κ = ((3/2)λ)²·C/K` (H155) over the
magnets' number `M_s/B_k` is `(9/2)·λ²·C·μ₀/M_s²`: the anisotropy field drops
out, so for one material the sound's coupling within a clump is a fixed share of
the magnets' at every grain hardness (0.17 for Terfenol-D, 0.0075 for Galfenol,
with H130's values). -/
theorem couplings_in_a_fixed_ratio (lam C Bk Ms mu : ℝ) (hB : Bk ≠ 0) (hM : Ms ≠ 0)
    (hmu : mu ≠ 0) :
    ((3 / 2 * lam) ^ 2 * C / (Bk * Ms / (2 * mu))) / (Ms / Bk) =
      9 / 2 * lam ^ 2 * C * mu / Ms ^ 2 := by
  first
    | (field_simp; ring)
    | field_simp

/-- **A cube of eight feels nothing along its axis (H166).** For eight grains on
the corners of a cube, all standing alike along `z`, the field along `z` at one
grain from the other seven, in units of `D`: the neighbour end to end gives `2`,
the two side by side `−1` each, the two face diagonals across the axis
`(3·½ − 1)/(√2)³` each, the one in the plane across it `−1/(√2)³`, the body
diagonal `(3·⅓ − 1)/(√3)³ = 0`. They add to nothing. (`s` and `t` stand for
`√2` and `√3` but are left free: this is the algebra only. It covers the field
along `z` only; sideways each grain feels about 0.72·D per axis, from the
independent check.) -/
theorem cube_of_eight_feels_nothing (s t : ℝ) (hs : s ≠ 0) (ht : t ≠ 0) :
    2 - 1 - 1 + 2 * ((3 * (1 / 2) - 1) / s ^ 3) + (0 - 1) / s ^ 3 +
      (3 * (1 / 3) - 1) / t ^ 3 = 0 := by
  first
    | (field_simp; ring)
    | field_simp

/-- **How little of a clump may be grain (H166).** A clump of 64 grains is
still written as one up to the dipole number `D = 0.02`. For Terfenol-D grains
of 0.1 T (`M_s/B_k = 10`, `M_s` from memory) that is a share of grain between
0.025 and 0.026, since `D = 10·f/(4π)`; with `3.14 < π < 3.15`. -/
theorem share_written_as_one (p : ℝ) (h1 : 3.14 < p) (h2 : p < 3.15) :
    10 * 0.025 / (4 * p) < 0.02 ∧ 0.02 < 10 * 0.026 / (4 * p) := by
  have hp : 0 < 4 * p := by linarith
  constructor
  · rw [div_lt_iff₀ hp]; linarith
  · rw [lt_div_iff₀ hp]; linarith

/-- **Two touching grains (H166).** For two round grains of diameter `d`
touching, the field of one at the other, in units of `M_s/B_k`, is
`V/(4π d³)` with `V = π d³/6`, that is `1/24` side by side (and twice that end
to end), whatever share of the clump is grain: 0.42 and 0.83 for Terfenol-D of
0.1 T (`M_s/B_k = 10`). -/
theorem touching_grains (p d : ℝ) (hp : p ≠ 0) (hd : d ≠ 0) :
    (p * d ^ 3 / 6) / (4 * p * d ^ 3) = 1 / 24 := by
  first
    | (field_simp; ring)
    | field_simp

/-- **The ceiling on a clump's strength is free of the hold (H166).** A clump's
number for its sound is `q = κ·f·V`. With `κ = ((3/2)λ)²·C/K`,
`K = B_k·M_s/(2μ₀)` (H155) and the largest share the magnets allow,
`f_max = 0.02·4π·B_k/M_s`, the strength per unit volume `κ·f_max` is
`0.16·π·μ₀·((3/2)λ)²·C/M_s²`: the anisotropy field cancels. With H130's values
that is 0.0426 per width³ for Terfenol-D and 0.0019 for Galfenol, at every
`B_k`. -/
theorem ceiling_free_of_the_hold (lam C Bk Ms mu p : ℝ) (hB : Bk ≠ 0) (hM : Ms ≠ 0)
    (hmu : mu ≠ 0) :
    ((3 / 2 * lam) ^ 2 * C / (Bk * Ms / (2 * mu))) * (0.02 * 4 * p * Bk / Ms) =
      0.16 * p * mu * (3 / 2 * lam) ^ 2 * C / Ms ^ 2 := by
  first
    | (field_simp; ring)
    | field_simp

/-- **H157's clump at the share the magnets allow is too faint (H166).** At
`f = 0.025` a clump 0.83 widths on a side of Terfenol-D grains of 0.1 T
(κ = 1.695) has `q = 1.695·0.025·0.83³ < 0.025`. That is over 40 times under
H161's 1.04 and over 60 times under H168's 1.51. -/
theorem clump_too_faint :
    (1.695 : ℝ) * 0.025 * 0.83 ^ 3 < 0.025 ∧
    40 * ((1.695 : ℝ) * 0.025 * 0.83 ^ 3) < 1.04 ∧
    60 * ((1.695 : ℝ) * 0.025 * 0.83 ^ 3) < 1.51 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H167: writing and reading in the same stream -/

/-- **The written cells' sound taken away (H167).** What the array hears is a
sum: the read cell's own answer `a`, the sound of the cells written in the
stream `w`, and the rest `r`. A listener who knows what it sent and takes `w`
away is left with `a + r` exactly; what still spoils its reads is `r`, the
unwritten cells leaning under the passing write pulses. -/
theorem written_sound_taken_away (a w r : ℝ) : (a + w + r) - w = a + r := by
  ring

/-- **A burst's reach at three widths (H167).** A clump with `q = 1`, pulses
10 time units wide, lowers the hold of a grain 3 pulse widths away by
`100 s'' / (12 π)` (H157's law): more than twice the second rate of change of
its own `m_z²`. Only the coefficient; it says nothing about many senders
together (a model of point senders without radiation damping is unstable for
reasons of its own and was not taken as physics). -/
theorem burst_reach_at_three_widths : (2 : ℝ) < 100 / (12 * Real.pi) := by
  have h4 := Real.pi_le_four
  have hp := Real.pi_pos
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- **Writing and reading together, the counts (H167).** With a write every 3
pulse lengths and cells 3 widths apart (two sets, 80 reads, q = 0), the
listener who knows what was sent and takes the cell alone reads 63 right
against 80 with the writes left out: more than 5 % misread. Taking the written
cells' sound away gives 75, more than one short of 80; after two rounds 79. -/
theorem writing_and_reading_account :
    (80 - 63 : ℝ) / 80 > 0.05 ∧ (80 : ℝ) - 75 > 1 ∧ (79 : ℝ) / 80 > 0.98 ∧
    (0.473 : ℝ) > 0.4 ∧ (0.375 : ℝ) < 0.4 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H168: the burst and the answer of a clump that is not small against the wavelength -/

/-- **The shell theorem for the retarded sum (H168).** A uniform ball of radius `a`
seen from a point at the distance `ρ > a` from its centre: the share of the ball at
the distance `r` from the point, each part weighted by one over its distance, is
`π (a² − (r − ρ)²) / ρ` (per unit `r`), a parabola in `r` centred on `ρ` — the same
parabola a far listener sees in the delays. Its integral, by the antiderivative
`a² r − (r − ρ)³ / 3` taken from `ρ − a` to `ρ + a`, is `4 a³ / 3`, so times `π / ρ` it
is the ball's volume over `ρ`: the near neighbour hears the point source times the
far form factor `3 (sin x − x cos x) / x³`, for any `ρ > a`. -/
theorem shell_parabola_mass (a ρ : ℝ) :
    (a ^ 2 * (ρ + a) - ((ρ + a) - ρ) ^ 3 / 3) - (a ^ 2 * (ρ - a) - ((ρ - a) - ρ) ^ 3 / 3)
      = 4 * a ^ 3 / 3 := by
  ring

/-- **A wide clump is heard at its two edges (H168).** The delays of a ball of radius
`a` (in pulse widths, `W` time units each) fill the parabola
`p(t) = 3 (a² W² − t²) / (4 a³ W³)` on `|t| ≤ a W`; it holds all of the clump
(`∫ p = 1`, by the antiderivative below), and its slope jumps at the edges by
`3 / (2 a² W²)`. Since the clump's sound is `s'' ∗ p = s ∗ p''`, a ball much wider
than the burst is heard as two copies of `s` (`m_z²` itself), at its near and far
edge, each `3 / (2 a² W²)` strong: it falls as one over the square of the clump's
size. -/
theorem parabola_holds_all (a W : ℝ) (ha : a ≠ 0) (hW : W ≠ 0) :
    3 * (a ^ 2 * W ^ 2 * (a * W) - (a * W) ^ 3 / 3) / (4 * a ^ 3 * W ^ 3)
      - 3 * (a ^ 2 * W ^ 2 * (-(a * W)) - (-(a * W)) ^ 3 / 3) / (4 * a ^ 3 * W ^ 3) = 1 ∧
    -6 * (-(a * W)) / (4 * a ^ 3 * W ^ 3) = 3 / (2 * a ^ 2 * W ^ 2) := by
  have hd : (4 * a ^ 3 * W ^ 3 : ℝ) ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 3 ha)) (pow_ne_zero 3 hW)
  have he : (2 * a ^ 2 * W ^ 2 : ℝ) ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 ha)) (pow_ne_zero 2 hW)
  constructor
  · rw [div_sub_div_same, div_eq_one_iff_eq hd]
    ring
  · rw [div_eq_div_iff hd he]
    ring

/-- **A sweep at the speed of sound keeps the clump in step ahead of it (H168).** A part
of the clump `x` widths along the sweep turns `x W` later and lies `x` widths nearer a
neighbour straight ahead: the two cancel, and what is left is only the spread across
the line of sight. -/
theorem sweep_keeps_step (ρ x W : ℝ) : (ρ - x) * W + x * W = ρ * W := by
  ring

/-- **The clump's account, like for like (H168).** Terfenol-D at 0.1 T, pulses 10 wide:
the read's answer of a solid ball 0.60 widths in radius keeps 0.69 of its size, so
H161's q of 1.04 becomes under 1.51. With cells 3 widths apart the nearest grain of the
next clump (2.4 widths from the centre) first turns at q 3.79 on the axes and 2.66 with
the write's sweep pointed at it (true thresholds, scan in steps of 1.04): over 2.4 and
1.7 times the q needed. H161's room measured the same way (the point at 3 widths first
turns at 1.538) is under 1.5, so the clump's size gains between 1.15 and 1.75 times.
With pulses 30 wide a ball 1 width in radius keeps 0.012 of the point's burst (over 80
times less) but turns a neighbour at 1.94 against the point's 0.086 (under 24 times):
the burst rides on what the write leaves. Cells 2 widths apart are left out: there the
next clump's near edge lies inside the write's own spot (H156). -/
theorem clump_room_account :
    (1.04 : ℝ) / 0.69 < 1.51 ∧
    (3.79 : ℝ) / 1.51 > 2.4 ∧ (2.66 : ℝ) / 1.51 > 1.7 ∧ (1.538 : ℝ) / 1.04 < 1.5 ∧
    ((2.66 : ℝ) / 1.51) / ((1.538 : ℝ) / 1.04) > 1.15 ∧
    ((3.79 : ℝ) / 1.51) / ((1.538 : ℝ) / 1.04) < 1.75 ∧
    (1 : ℝ) / 0.012 > 80 ∧ (1.94 : ℝ) / 0.086 < 24 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! H169: the push with a long weak pull in the lasting stream. Plain algebra behind the run
(not built here; the Lean build happens on Modal later). -/

/-- One step of the exponential memory (step `h`, `l = exp (-h / τ)`), stepped exactly for a field
that is straight between grid points, weighs the field at the step's two ends by `A - B` and `B`,
with `A = τ (1 - l)` and `B = τ - τ² (1 - l) / h`. The two weights add to `A`, and `A / (1 - l)`
is `τ`. This is only that algebra: the geometric series of later steps, and with it the claim that
the pull's area equals the push's on the grid, is not proved here. -/
theorem memory_weights_sum (τ h l : ℝ) (hl : l ≠ 1) :
    ((τ * (1 - l) - (τ - τ ^ 2 * (1 - l) / h)) + (τ - τ ^ 2 * (1 - l) / h)) / (1 - l) = τ := by
  have h1 : (1 - l) ≠ 0 := sub_ne_zero.mpr (Ne.symm hl)
  rw [div_eq_iff h1]
  ring

/-- The push alone in the stream of 98 senders: the mean field is `full * amp * sqrt (2 π) / s`
for a write every `s` pulse lengths. Take `full = 2/3`, `sqrt (2 π)` between 2.506 and 2.507, and
the mean amplitude ratio `amp` between 1.04 and 1.053 (the run's means of 0.291 to 0.293 at
`s = 6` give 1.045 to 1.052). Then every 6 gives a mean between 0.289 and 0.294, and every 18
between 0.096 and 0.098, against the run's 0.097 and 0.098. -/
theorem push_alone_mean (amp r : ℝ) (ha : 1.04 ≤ amp) (hb : amp ≤ 1.053)
    (hr1 : 2.506 ≤ r) (hr2 : r ≤ 2.507) :
    (0.289 ≤ (2 / 3 : ℝ) * amp * r / 6 ∧ (2 / 3 : ℝ) * amp * r / 6 ≤ 0.294) ∧
    (0.096 ≤ (2 / 3 : ℝ) * amp * r / 18 ∧ (2 / 3 : ℝ) * amp * r / 18 ≤ 0.098) := by
  have h1 : 1.04 * 2.506 ≤ amp * r := mul_le_mul ha hr1 (by norm_num) (by linarith)
  have h2 : amp * r ≤ 1.053 * 2.507 := mul_le_mul hb hr2 (by linarith) (by norm_num)
  refine ⟨⟨by nlinarith, by nlinarith⟩, ⟨by nlinarith, by nlinarith⟩⟩

/-! H170: cells that differ one from the next. Pure algebra behind the counts (not built here). -/

/-- Only the arithmetic of the tenth: 1 / (1 + 1/9) = 9/10. The share law itself (the pulse of
H115, spread by timing errors that fall as a bell of variance s, keeps the share 1 / (1 + s) of its
top) is worked out by hand and not proved here; its algebraic steps are the two theorems after this. -/
theorem uneven_share_tenth (s : ℝ) (h : s = 1 / 9) : 1 / (1 + s) = 9 / 10 := by
  subst h; norm_num

/-- The spread pulse is c^(-3/2) x exp(-x^2/(2c)) e^(1/2), with c = 1 + s. Its slope is the
exponential times c^(-3/2) (1 - x^2/c), so the top lies where x^2 = c. -/
theorem spread_pulse_top_where (c x : ℝ) (hc : 0 < c) : 1 - x ^ 2 / c = 0 ↔ x ^ 2 = c := by
  constructor
  · intro h
    have hc0 : c ≠ 0 := hc.ne'
    field_simp at h
    linarith
  · intro h
    rw [h, div_self hc.ne']
    norm_num

/-- At the top, x = r with r^2 = c: the factor before the exponential is c^(-3/2) r = 1 / c, and
the exponential there, exp(-1/2), cancels against the e^(1/2) of the pulse's normalisation. So the
top is 1 / (1 + s). -/
theorem spread_pulse_top_value (r : ℝ) (hr : 0 < r) : 1 / (r ^ 2 * r) * r = 1 / r ^ 2 := by
  have hr0 : r ≠ 0 := hr.ne'
  field_simp <;> ring

/-- One half written (slowness nw), the other empty (ne), timed for the mean slowness: a path of
length L with the share f of it in the written half arrives late by L (nw - ne) (f - 1/2). -/
theorem half_written_delay (L nw ne f : ℝ) :
    L * (nw * f + ne * (1 - f)) - (nw + ne) / 2 * L = L * (nw - ne) * (f - 1 / 2) := by
  ring

/-- If a path's timing error has variance beta a L delta^2, the same loss on paths twice as long
needs delta^2 halved. -/
theorem longer_paths_need_less_contrast (beta a L d1 d2 : ℝ) (hb : 0 < beta) (ha : 0 < a) (hL : 0 < L)
    (h : beta * a * (2 * L) * d2 ^ 2 = beta * a * L * d1 ^ 2) : d2 ^ 2 = d1 ^ 2 / 2 := by
  have hp : 0 < beta * a * L := by positivity
  have h2 : beta * a * L * (2 * d2 ^ 2 - d1 ^ 2) = 0 := by linear_combination h
  rcases mul_eq_zero.mp h2 with h3 | h3
  · exact absurd h3 hp.ne'
  · linarith

/-! ### H171: the lasting stream with thousands of writes -/

/-- **The store's lattice (H171).** Cells 3 pulse widths apart fit 16 to a side in the
middle half (50 widths across), 4096 in all; an inner cell's next cells lie at 3 widths and
its diagonal cells at `3√2`, whose square 18 lies between 3.5² and 5², the band 3.5 to 5. -/
theorem lattice_of_cells :
    (16 : ℝ) * 3 ≤ 50 ∧ (50 : ℝ) < 17 * 3 ∧ (16 : ℝ) ^ 3 = 4096 ∧
    (3.5 : ℝ) ^ 2 < 3 ^ 2 + 3 ^ 2 ∧ (3 : ℝ) ^ 2 + 3 ^ 2 < 5 ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **The root law carried to the stream (H171's prediction).** With the typical field's
square `(99 / s) / 40 · (0.359 / N + 0.00148)` (H128, H131), 218 senders with a write every
3 pulse lengths are foretold between 0.0505 and 0.0510, and 98 senders with a write every 6
between 0.0455 and 0.0465. (Measured 0.0474 and 0.0477: right in size, but the law's
dependence on the senders is not what the stream shows.) -/
theorem stream_root_law :
    (0.0505 : ℝ) ^ 2 < (99 / 3) / 40 * (0.359 / 218 + 0.00148) ∧
    (99 / 3 : ℝ) / 40 * (0.359 / 218 + 0.00148) < 0.0510 ^ 2 ∧
    (0.0455 : ℝ) ^ 2 < (99 / 6) / 40 * (0.359 / 98 + 0.00148) ∧
    (99 / 6 : ℝ) / 40 * (0.359 / 98 + 0.00148) < 0.0465 ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **The pulse pulls before it pushes (H171).** The pulse's shape `(x + 1)·exp(-(x + 1)²/2)`
(x in pulse widths from its top) is below zero for every `x < -1`: the part that arrives
before the top lowers the field. So the next write, meeting a few widths after a target's
moment at a cell 3 widths away, reaches the target with that part first (H171's lost
targets). -/
theorem pulse_pulls_first (x : ℝ) (hx : x < -1) :
    (x + 1) * Real.exp (-(x + 1) ^ 2 / 2) < 0 :=
  mul_neg_of_neg_of_pos (by linarith) (Real.exp_pos _)

/-- **The next write lowers most at a spacing of 4 (H171, after the run).** With senders
spread evenly round, the next write's pulses reach a cell `r = 3` widths from its target
shifted evenly over `x ∈ [-s - 3, -s + 3]`, and the mean of the shape there is
`(exp(-(a+1)²/2) - exp(-(b+1)²/2))·√e / 6`. Its size is `1 - exp(-18)` for s = 4
(from -7 to -1) and `exp(-1/2) - exp(-25/2)` for s = 3 (from -6 to 0): the first is the
larger, so a write every 4 pulse lengths loses more to its next write than every 3. This gives
the order of the lowering only, not its size: by this hand estimate 0.18 and 0.11, with the
real senders on the cube's faces 0.21 and 0.10 (the independent check). -/
theorem next_write_lowers_most_at_four :
    Real.exp (-(1 / 2 : ℝ)) - Real.exp (-(25 / 2)) < 1 - Real.exp (-18) := by
  have h1 : Real.exp (-(1 / 2 : ℝ)) < 1 := by
    rw [← Real.exp_zero]; exact Real.exp_lt_exp.mpr (by norm_num)
  have h2 : Real.exp (-18 : ℝ) < Real.exp (-(25 / 2)) := Real.exp_lt_exp.mpr (by norm_num)
  linarith

/-- **The worst so far is the worst of the parts (H171).** Over a stream cut into parts, the
worst level so far is the largest of the parts' worst levels; so if the parts show no trend,
the worst so far can rise only because more parts are tried. -/
theorem worst_so_far_of_parts (a b : ℝ) : a ≤ max a b ∧ b ≤ max a b :=
  ⟨le_max_left a b, le_max_right a b⟩

/-! ### H173: a cold block with the materials' own numbers -/

/-- **What the needed volume goes as (H173).** H161's `q` needed goes as
`a·λ/M_s` (with `a` standing for `√(T·B_k)·√(ρ/c)` and the constants), and H166's
ceiling as `λ²/M_s²` (times `ρc²` and constants). Their ratio, the volume a
loose-grain ball must have, goes as `a·M_s/λ`: a larger magnetostriction
shrinks the ball, a larger magnetisation swells it, and the temperature enters
only through `a`. -/
theorem needed_volume_scaling (a lam Ms : ℝ) (hl : lam ≠ 0) (hM : Ms ≠ 0) :
    (a * lam / Ms) / (lam ^ 2 / Ms ^ 2) = a * Ms / lam := by
  first
    | (field_simp; ring)
    | field_simp

/-- **Terfenol-D at 77 K cannot be written (H173).** H130's stress where the
pulses meet is `0.667·K/(1.5·λ)`. With Terfenol-D's magnetostriction at 77 K at
most a fifth of the `10⁻³` used at 300 K (`λ = 2·10⁻⁴`), a hold as small as
room temperature's least `|K1|` (40 kJ/m³) already needs more than three times
the tensile strength of 28 MPa, and a hold of 12.6 kJ/m³ is about the most that
stays under it. -/
theorem terfenol_cold_unwritable :
    (0.667 : ℝ) * 40000 / (1.5 * 0.0002) > 3 * 28000000 ∧
    (0.667 : ℝ) * 12600 / (1.5 * 0.0002) < 28100000 := by
  constructor <;> norm_num

/-- **Galfenol's radius factor at 77 K (H173).** With Restorff's 77 K ratios
(λ 1.130, M_s 1.031, modulus 1.031) the q needed falls to 0.551 of 300 K and the
ceiling rises 1.2385 times; the point-law radius goes as the cube root of their
ratio, which lies between 0.76 and 0.77, against H166's assumed `0.797`. -/
theorem galfenol_cold_radius :
    (0.76 : ℝ) ^ 3 < 0.551 / 1.2385 ∧ (0.551 : ℝ) / 1.2385 < 0.77 ^ 3 := by
  constructor <;> norm_num

/-- **Galfenol's spread over seven crystals (H173).** Over the seven quenched
18 to 21 % Ga crystals of Restorff's Table III with 77 K data the point-law
radius factor runs from 0.746 to 0.773: every one lies under H166's assumed
`0.797`, whose cube is `0.507`. -/
theorem galfenol_spread_under_assumed :
    (0.773 : ℝ) < 0.797 ∧ (0.746 : ℝ) ^ 3 < 0.507 ∧ (0.773 : ℝ) ^ 3 < 0.507 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- **The Tb-richer cold alloy writes (H173).** H130's write stress
`0.667·K/(1.5·λ)` with `K = B_k·M_s/(2μ₀)` is 17.7 MPa for Terfenol-D's 300 K
numbers at 0.1 T and goes as `M_s/λ`. With 1.5 times the magnetostriction and
1.3 times the magnetisation (the worst row computed) it stays under the 28 MPa
tensile strength; with 2.4 times it is above 7 MPa. This is arithmetic on an
assumed soft hold, not a property of the alloy, whose hold at 77 K is unknown. -/
theorem tb_rich_writable :
    (17.7 : ℝ) * 1.3 / 1.5 < 28 ∧ (17.7 : ℝ) / 2.4 > 7 := by
  constructor <;> norm_num

/-! ### H174: the measured gaps against 3.528 -/

/-- **From a gap in meV to the ratio (H174).** A tunnelling paper that gives only the gap is read
with the metal's T_c and Boltzmann's constant `k = 0.0861733` meV per kelvin: lead's thin-film
2·gap of 2.70 meV at T_c = 7.193 K is between 4.35 and 4.36 times k·T_c, 23 to 24 % above the
weak-attraction 3.528; mercury's 4.60 is more than 30 % above it. -/
theorem gap_in_meV_to_ratio :
    (4.35 : ℝ) < 2.70 / (0.0861733 * 7.193) ∧ 2.70 / (0.0861733 * 7.193) < (4.36 : ℝ) ∧
    (1.23 : ℝ) * 3.528 < 4.35 ∧ (4.36 : ℝ) < 1.24 * 3.528 ∧ (1.30 : ℝ) * 3.528 < 4.60 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **Gallium's measured field at T = 0 (H174).** Gregory, Sheahen and Cochran (1966) fit the
measured field as `H_c(t) = 56.48·((1 − t²) − 0.0314·sin(π(1 − t²)))`; at `t = 0` the sine is
`sin π = 0`, so the field at T = 0 is 56.48 gauss. -/
theorem gallium_field_at_zero :
    (56.48 : ℝ) * ((1 - 0 ^ 2) - 0.0314 * Real.sin (Real.pi * (1 - 0 ^ 2))) = 56.48 := by
  norm_num [Real.sin_pi]

/-- **Gallium through H108's route (H174).** H108 reads the ratio as `2·√(2π²C/3)` with
`C = B_c² / (μ₀ γ T_c²)`, so the ratio goes as `B_c / T_c`. From 3.010 with 51 gauss at 1.091 K,
the measured 56.48 and 57.807 gauss at 1.0833 K give more than 0.95 and less than 0.98 of 3.528:
the right field brings H108's gallium within a few per cent of weak attraction, still below it.
And 51 gauss lies more than 8 % under 55.5 gauss, the lowest field the tunnelling gaps allow
through that formula with its own error on Al, Zn, In and Sn. -/
theorem gallium_measured_field :
    (0.95 : ℝ) * 3.528 < 3.010 * (56.48 / 51) * (1.091 / 1.0833) ∧
    3.010 * (57.807 / 51) * (1.091 / 1.0833) < (0.98 : ℝ) * 3.528 ∧
    (51 : ℝ) * 1.08 < 55.5 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### H177: the tapered string carried to zero grid spacing -/

/-- **The rule (H177).** The sideways speed grows as `ρ^(-1/4)`; from 1 to 1/1000 that is
`1000^(1/4)`, which lies between 5.623 and 5.624, for every taper length. -/
theorem whip_rule_bounds :
    (5.623 : ℝ) ^ 4 < 1000 ∧ (1000 : ℝ) < 5.624 ^ 4 := by
  constructor <;> norm_num

/-- **What the taper adds up to (H177).** In the travel time the string is a wave with the
term `V ψ`; for the exponential taper `V = -κ²c²/16` along it, whose sum over the taper is
`-(κ/8)(c_tip - 1)`, and the two ends add `-κ/4` and `+κ c_tip/4`. Together `(κ/8)(c_tip - 1)`:
a wave of frequency `ω` comes through with the extra phase `-β/ω`, `β = (κ/16)(c_tip - 1)`
(half the total over `ω`); in time this adds `-β` times the running integral of the wave. -/
theorem taper_potential_total (κ c : ℝ) :
    -(κ / 8) * (c - 1) + (-(κ / 4)) + κ * c / 4 = (κ / 8) * (c - 1) := by
  ring

/-- **The top of the corrected pulse (H177).** The tip's sideways speed in time is
`(s + ε)·exp(-s²/2)` (s in pulse widths, `ε = β σ`); its top is where `s² + ε s - 1 = 0`,
at `s = (-ε + √(ε² + 4))/2`. -/
theorem corrected_top (ε : ℝ) :
    ((-ε + Real.sqrt (ε ^ 2 + 4)) / 2) ^ 2 + ε * ((-ε + Real.sqrt (ε ^ 2 + 4)) / 2) - 1 = 0 := by
  have h : Real.sqrt (ε ^ 2 + 4) ^ 2 = ε ^ 2 + 4 := Real.sq_sqrt (by positivity)
  linear_combination (1 / 4 : ℝ) * h

/-- **Richardson's step (H177).** If the error goes as `C h^p` with `2^p = q`, three spacings
each halved (errors `C e q²`, `C e q`, `C e`) give differences in the ratio `q`, and
`f₃ + (f₃ - f₂)/(q - 1)` is the limit. -/
theorem richardson_step (L C e q : ℝ) (hq : q ≠ 1) (he : e ≠ 0) (hC : C ≠ 0) :
    ((L + C * e * q ^ 2) - (L + C * e * q)) / ((L + C * e * q) - (L + C * e)) = q ∧
    (L + C * e) + ((L + C * e) - (L + C * e * q)) / (q - 1) = L := by
  have hq' : q - 1 ≠ 0 := sub_ne_zero.mpr hq
  constructor
  · have hd : (L + C * e * q) - (L + C * e) = C * e * (q - 1) := by ring
    rw [hd, div_eq_iff (mul_ne_zero (mul_ne_zero hC he) hq')]
    ring
  · have hd : (L + C * e) - (L + C * e * q) = -(C * e) * (q - 1) := by ring
    rw [hd, mul_div_assoc, div_self hq']
    ring

/-- **The second order's amplitude part in units of `b` (H177, found after the run by an
independent check).** With `β = κ(c - 1)/16`, `b = βσ` and the amplitude lost at the taper's ends
`2α/ω²`, `α = (κ/16)²(c² + 1)`, the term `2ασ²` of `Kσ² = b²/2 + 2ασ²` is
`2 b² (c² + 1)/(c - 1)²`: like `b²`, it does not depend on the taper's length. -/
theorem second_order_amplitude_term (κ c σ : ℝ) (hc : c - 1 ≠ 0) :
    2 * ((κ / 16) ^ 2 * (c ^ 2 + 1)) * σ ^ 2 =
      2 * (κ * (c - 1) / 16 * σ) ^ 2 * (c ^ 2 + 1) / (c - 1) ^ 2 := by
  rw [eq_div_iff (pow_ne_zero 2 hc)]
  ring

/-- **The top moves (H177).** Near its top `s = 1` the trailing lobe `s·e^(-s²/2)` has
curvature `-2e^(-1/2)`, and `b·e^(-s²/2)` has slope `-b·e^(-1/2)` there: the top moves by
`δ = -b/2`, and the gain, `-(slope)²/(2·curvature)`, is `b² e^(-1/2)/4`, i.e. `b²/4` of the
top `e^(-1/2)`. -/
theorem top_moves_gain (b E : ℝ) (hE : E ≠ 0) :
    -(-b * E) / (-2 * E) = -b / 2 ∧ -((-b * E) ^ 2) / (2 * (-2 * E)) / E = b ^ 2 / 4 := by
  have h2 : (-2 : ℝ) * E ≠ 0 := mul_ne_zero (by norm_num) hE
  constructor
  · rw [div_eq_iff h2]
    ring
  · rw [div_div, div_eq_iff (mul_ne_zero (mul_ne_zero two_ne_zero h2) hE)]
    ring

/-! ### H175: the amounts left over in H42, followed to larger n -/

/-- **Where an orbit is freed (H175).** On a radial orbit of `n` the place is
`r = n² ρ` with `ρ = 1 − cos η` (η the eccentric angle); after the charge drops by `q`
the energy there is `−1/(2n²) + q/(n² ρ)`, which is above zero exactly when `ρ < 2q`:
the same stretch of the orbit (`1 − cos η < 0.4` for the drop 1 → 0.8) at every `n`. -/
theorem freed_where (n ρ q : ℝ) (hn : n ≠ 0) (hρ : 0 < ρ) :
    0 < -1 / (2 * n ^ 2) + q / (n ^ 2 * ρ) ↔ ρ < 2 * q := by
  have hn2 : 0 < n ^ 2 := lt_of_le_of_ne (sq_nonneg n) (Ne.symm (pow_ne_zero 2 hn))
  have hρ' : ρ ≠ 0 := hρ.ne'
  have hb : 0 < 2 * n ^ 2 * ρ := by nlinarith [mul_pos hn2 hρ]
  have e : -1 / (2 * n ^ 2) + q / (n ^ 2 * ρ) = (2 * q - ρ) / (2 * n ^ 2 * ρ) := by
    first | (field_simp; ring) | field_simp
  rw [e, div_pos_iff]
  constructor
  · rintro (⟨h1, _⟩ | ⟨_, h2⟩)
    · linarith
    · linarith
  · intro h
    left
    exact ⟨by linarith, hb⟩

/-- **The 3-4-5 corner of the drop 1 → 0.8 (H175).** The orbit is freed while
`1 − cos η < 2·(1 − 0.8)`, i.e. `cos η > 3/5`; at the edge `sin η = 4/5`, so one orbit
sampled evenly in time is free the share `(η − 4/5)/π` of its period (0.0405 at any n),
with mean freed energy `−1/2 + (1/5)·η/(η − 4/5)` in units of `1/n²` (0.957). -/
theorem freed_edge_sine (η : ℝ) (hc : Real.cos η = 3 / 5) (hs : 0 ≤ Real.sin η) :
    Real.sin η = 4 / 5 := by
  have h := Real.sin_sq_add_cos_sq η
  rw [hc] at h
  nlinarith [h, hs]

/-- **The swing's period is one over the freed share (H175).** The area between the old
orbit and the new atom's orbit of zero energy, `2((2θ + sin 2θ) − 2√(2·Z₁·r_x))` with
`2θ = η` and, for the drop 1 → 0.8, `√(2·0.8·0.4) = 4/5 = sin η`, is `2(η − sin η)`:
`2π` times the orbit's freed share `(η − sin η)/π`. So the freed share of a single level
swings with the period `1 / 0.0405 = 24.7` in n (a free fit on n = 70–130 gives 24.76). -/
theorem swing_area (η : ℝ) :
    2 * ((η + 4 / 5) - 2 * Real.sqrt (2 * (4 / 5) * (2 / 5))) = 2 * Real.pi * ((η - 4 / 5) / Real.pi) := by
  have hs : Real.sqrt (2 * (4 / 5) * (2 / 5) : ℝ) = 4 / 5 := by
    rw [show (2 * (4 / 5) * (2 / 5) : ℝ) = (4 / 5) ^ 2 by norm_num]
    exact Real.sqrt_sq (by norm_num)
  have hp : Real.pi ≠ 0 := Real.pi_ne_zero
  rw [hs]
  first | (field_simp; ring) | field_simp

/-- **The swing's envelope (H175).** The orbit's share per unit energy at zero, `(2/5)/π`,
over the slope of the area, `4/15`, and the orbit's share `(η − 4/5)/π`, is
`3 / (2(η − 4/5))` (11.78 for `η = arccos 0.6`): the freed share of level n differs from
the orbit's by at most about `11.8/n` of it (fitted: 1.005 times that). -/
theorem swing_envelope (η : ℝ) (hη : η - 4 / 5 ≠ 0) :
    (2 / 5 / Real.pi) / (4 / 15 * ((η - 4 / 5) / Real.pi)) = 3 / (2 * (η - 4 / 5)) := by
  have hp : Real.pi ≠ 0 := Real.pi_ne_zero
  first | (field_simp; ring) | field_simp

/-- **The density at one crossing (H175, after an independent check).** Both waves go as
`sin(∫p dr − π/4)` near the nucleus, so their overlap at the one crossing goes as
`cos(A/2 − π/4)`, and its square is `(1 + sin A)/2`: the freed part's density is
`P(E)·(1 + sin(n·A(E)))`. -/
theorem crossing_density (x : ℝ) : Real.cos (x / 2 - Real.pi / 4) ^ 2 = (1 + Real.sin x) / 2 := by
  rw [Real.cos_sq]
  have h : 2 * (x / 2 - Real.pi / 4) = x - Real.pi / 2 := by ring
  rw [h, Real.cos_sub_pi_div_two]
  ring

/-- **The swing's phase (H175).** Integrating `P(E) sin(n A(E))` by parts from zero, where
`A′ < 0`, leaves `−(P(0)/(n|A′(0)|))·cos(n A(0))`, which is the swing
`(11.8/n)·sin(n A(0) − π/2)`: the phase −π/2 with no free number. -/
theorem swing_phase (y : ℝ) : -Real.cos y = Real.sin (y - Real.pi / 2) := by
  rw [Real.sin_sub_pi_div_two]

/-- **The mean freed energy of one orbit (H175).** With `X = η − sin η` the time spent free
(in the eccentric angle, `dM = (1 − cos η) dη`), the energy summed over that time is
`−X/2 + q η`, so the mean is `−1/2 + q η / X`. -/
theorem freed_orbit_mean (η X q : ℝ) (hX : X ≠ 0) :
    (-(1 / 2) * X + q * η) / X = -1 / 2 + q * η / X := by
  first | (field_simp; ring) | field_simp

/-! ### H176: the two thresholds of the pendulums on a rolling plate -/

/-- **Kuramoto's threshold for a bell (H176).** For frequencies spread as a bell of width `σ`,
`g(0) = 1 / (√(2π) σ)`, and `K_c = 2 / (π g(0)) = (2 √(2π) / π) σ`, whose factor squared is
`8 / π`: so `K_c = √(8/π) σ ≈ 1.596 σ`. -/
theorem bell_threshold_factor :
    (2 * Real.sqrt (2 * Real.pi) / Real.pi) ^ 2 = 8 / Real.pi := by
  have hp : (0 : ℝ) < Real.pi := Real.pi_pos
  have hs : Real.sqrt (2 * Real.pi) ^ 2 = 2 * Real.pi := Real.sq_sqrt (by positivity)
  rw [div_pow, mul_pow, hs]
  first | (field_simp; ring) | field_simp

/-- **The cancelling state of alike pendulums (H176), first-harmonic averaged equations.** Its
first-harmonic perturbations obey `Λ² + μ Λ + c = 0` with `c = (κ/2)(κ/2 − b)`; when the swing's
slowing `b` exceeds `κ/2`, `c < 0` and the root `(−μ + √(μ² − 4c))/2` is positive: the state is
unstable. (A statement of that approximation only: in the full equations the evenly spread state is
also weakly unstable through its third harmonic at every swing.) -/
theorem cancelling_unstable {μ c : ℝ} (hμ : 0 < μ) (hc : c < 0) :
    ∃ Λ : ℝ, 0 < Λ ∧ Λ ^ 2 + μ * Λ + c = 0 := by
  have hD : 0 ≤ μ ^ 2 - 4 * c := by nlinarith
  set s := Real.sqrt (μ ^ 2 - 4 * c) with hs
  have hs2 : s ^ 2 = μ ^ 2 - 4 * c := Real.sq_sqrt hD
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have hsμ : μ < s := by nlinarith
  refine ⟨(-μ + s) / 2, by linarith, ?_⟩
  nlinarith [hs2]

/-- **The swing threshold for small swings (H176), first order in m/M and first harmonic.** With the swing's slowing `b = a²/8` and the
plate's pull `k (1/2 − 9a²/16)`, the cancelling state is unstable exactly when
`a² (1/8 + 9k/16) > k/2`, i.e. above `a² = (k/2) / (1/8 + 9k/16)`. -/
theorem swing_threshold_small {k a2 : ℝ} (hk : 0 < k) :
    a2 / 8 > k * (1 / 2 - 9 * a2 / 16) ↔ a2 > (k / 2) / (1 / 8 + 9 * k / 16) := by
  have hd : 0 < 1 / 8 + 9 * k / 16 := by positivity
  rw [gt_iff_lt, gt_iff_lt, div_lt_iff₀ hd]
  constructor <;> intro h <;> nlinarith

/-- **The numbers (H176).** At plate mass 30 with nine others, `k = 9 / 60 = 0.15`, and the
small-swing threshold `a² = 0.075 / 0.209375` lies between `0.598²` and `0.599²`. -/
theorem swing_threshold_at_30 :
    (0.598 : ℝ) ^ 2 < (0.15 / 2) / (1 / 8 + 9 * 0.15 / 16) ∧
    (0.15 / 2 : ℝ) / (1 / 8 + 9 * 0.15 / 16) < 0.599 ^ 2 := by
  constructor <;> norm_num

/-! ### H172: the block's heat as one field -/

/-- **Two listeners that share their heat (H172).** Two records with noise of the
same size `σ` and the share `r` in common, added and halved, keep the noise
`σ²(1 + r)/2`: the pair is worth `2/(1 + r)` independent listeners. With
`r = 0` it is H161's rule, with `r = 1` the second listener adds nothing. -/
theorem two_listeners_share (σ r : ℝ) :
    (σ ^ 2 + σ ^ 2 + 2 * r * σ ^ 2) / 4 = σ ^ 2 * (1 + r) / 2 := by
  ring

/-- **A shared part that the fit does not see (H172).** In the sound summed once
(displacement) the heat at two listeners `d` apart is shared as a step: the same
small amount at every lag shorter than `d/c`. A fit whose weights `g` add to
nothing (it fits a level and a slope) and whose lags all lie inside that step
takes `∑ₖ ∑ₗ gₖ gₗ c = (∑ g)² c = 0` from it: such far pairs cost nothing; only
pairs whose step edge comes within the fit's reach do. -/
theorem shared_step_unseen {n : ℕ} (g : Fin n → ℝ) (c : ℝ) (h : ∑ k, g k = 0) :
    ∑ k, ∑ l, g k * g l * c = 0 := by
  calc ∑ k, ∑ l, g k * g l * c = ∑ k, g k * ((∑ l, g l) * c) := by
        apply Finset.sum_congr rfl
        intro k _
        rw [Finset.sum_mul, Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro l _
        ring
    _ = 0 := by simp [h]

/-- **The heat as one field, the counts (H172).** With 2402 listeners on the
faces and the heat built as one field (strength 0.2, 1 % misread, Terfenol-D
0.1 T, quiet block): H160's fit summed twice needs q 0.2361 where independent
heat gives 0.1996, so it is worth about 1717 independent listeners (between
1700 and 1720), and it gains 1.0080/0.2361 over the 98 listeners, between 4.2
and 4.3 (not 4.95). The best linear listener with the true covariance and a
sensor floor of 0.07 needs 0.1184 against 0.1346 with independent heat: worth
more than 3100. And 0.1184 lies under H166's ceiling at a radius of 1.25 widths
with H168's kept share 0.37, `0.0426·(4π/3)·1.25³·0.37`, here with π taken as
3.14 (under π, so the ceiling is understated). -/
theorem heat_field_account :
    (0.1996 / 0.2361 : ℝ) ^ 2 * 2402 > 1700 ∧ (0.1996 / 0.2361 : ℝ) ^ 2 * 2402 < 1720 ∧
    (1.0080 / 0.2361 : ℝ) > 4.2 ∧ (1.0080 / 0.2361 : ℝ) < 4.3 ∧
    (0.1346 / 0.1184 : ℝ) ^ 2 * 2402 > 3100 ∧
    (0.1184 : ℝ) < 0.0426 * (4 / 3) * 3.14 * 1.25 ^ 3 * 0.37 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **With records as long as H159's window (H172).** On closed sets of listeners 5
widths apart the best listener is worth about `N` (a cube of side 20: 100 of 98 with
70-unit records, against 159 with endless ones). Then at 2402 listeners it needs the q
of the best listener with independent heat, 0.133 to 0.136 for Terfenol-D 0.1 T. That
is over H166's ceiling with H168's kept share at a radius of 1.25 widths (0.129, π
taken as 3.15, over π, so the ceiling is overstated), and 0.133 is within it at 1.28
widths with the kept share 0.3604 (π taken as 3.14, under π). Over H161's 1.04 it is a
factor under 0.131, against the 0.135 H166 carried. -/
theorem practical_records_account :
    (100 : ℝ) / 98 < 1.03 ∧ (159 : ℝ) / 98 > 1.6 ∧
    (0.133 : ℝ) > 0.0426 * (4 / 3) * 3.15 * 1.25 ^ 3 * 0.37 ∧
    (0.133 : ℝ) < 0.0426 * (4 / 3) * 3.14 * 1.28 ^ 3 * 0.3604 ∧
    (0.136 : ℝ) / 1.04 < 0.131 ∧ (0.133 : ℝ) / 1.04 > 0.127 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### H179: the arithmetic of a ribbon with two channels (not built here) -/

/-- **When a ribbon gets better as it narrows (H179).** A ribbon of width `w` and thickness `t`
whose inside conducts as a film of sheet conductance `G` over the width `w - 2d` left after a dead
layer `d` on each side wall, and whose two side walls each add an edge conductance `g`, has the
resistivity `ρ(w) = w t / (G (w - 2d) + 2g)`. Of two widths `w₁ < w₂` the narrower is the better
conductor exactly when the edge beats what the dead layer takes away: `G d < g`. With no dead
layer that is any `g > 0`; the paper's 10 nm ribbons, flat in width, sit at `g ≈ G d`. -/
theorem ribbon_falls_iff (t G g d w₁ w₂ : ℝ) (ht : 0 < t) (hw : w₁ < w₂)
    (h₁ : 0 < G * (w₁ - 2 * d) + 2 * g) (h₂ : 0 < G * (w₂ - 2 * d) + 2 * g) :
    w₁ * t / (G * (w₁ - 2 * d) + 2 * g) < w₂ * t / (G * (w₂ - 2 * d) + 2 * g) ↔ G * d < g := by
  rw [div_lt_div_iff₀ h₁ h₂]
  have hp : 0 < t * (w₂ - w₁) := mul_pos ht (by linarith)
  constructor
  · intro h
    by_contra hc
    push_neg at hc
    nlinarith [mul_nonneg hp.le (by linarith : (0 : ℝ) ≤ G * d - g)]
  · intro h
    nlinarith [mul_pos hp (by linarith : (0 : ℝ) < g - G * d)]

/-- **The seed taken off (H179).** The paper gets the NbP layer's resistivity from the stack's as
`ρ_N = t_N / (t_tot / ρ_stack - t_S / ρ_S)`, the seed `S` measured on separate ribbons. At a fixed
stack, the more resistive the seed is taken to be, the less resistive the NbP comes out: a seed
whose resistivity triples as it narrows turns a stack that is flat in width into an NbP layer
that falls. -/
theorem seed_more_nbp_less (tN A tS ρ₁ ρ₂ : ℝ) (htN : 0 < tN) (htS : 0 < tS)
    (h₁ : 0 < ρ₁) (h₁₂ : ρ₁ < ρ₂) (hd : 0 < A - tS / ρ₁) :
    tN / (A - tS / ρ₂) < tN / (A - tS / ρ₁) := by
  have hs : tS / ρ₂ < tS / ρ₁ := div_lt_div_of_pos_left htS h₁ h₁₂
  have hlt : A - tS / ρ₁ < A - tS / ρ₂ := by linarith
  exact div_lt_div_of_pos_left htN hd hlt

end Movement
