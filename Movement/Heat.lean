import Movement.Basic
import Movement.Spectrum

/-!
# 4. From the random walk to the heat equation

* `master_equation`: the number of paths ending at `x` obeys
  `N(n+1, x) = N(n, x-1) + N(n, x+1)`.
* `discrete_heat`: the probabilities therefore satisfy a discrete heat equation.
* `diffusive_scaling`: with grid spacing `h` and time step `τ` this is a finite
  difference heat equation with diffusion coefficient `D = h² / 2τ`.
* `second_difference_tendsto`: the discrete Laplacian converges to `f''`.
* `heatKernel_solves`: the Gaussian `exp(-x²/4Dt)/√t` solves `∂ₜu = D ∂ₓₓu`.
* `reactionDiffusion_solves`: with walkers that also die at a rate `c`, the
  kernel times `exp(-c t)` solves `∂ₜu = D ∂ₓₓu - c u`.
* `eigenstate_reaction_diffusion`, `steady_iff_shift_eq_energy`: an eigenstate
  of `-D ∂ₓₓ + V` with energy `E`, under diffusion with death rate `V - E_T`,
  only changes size, at the rate `E_T - E`; it is steady exactly when `E_T = E`.
  This is what `analyzer/diffusion_mc.py` uses to find energies.
* `importance_sampling` (with `product_second_derivative`, `drift_flux_derivative`):
  the walkers do not sample `ψ` but `f = g ψ`, with `g` a guess. Then `f` drifts
  along `2D g'/g`, diffuses, and reacts at the rate set by the local energy
  `E_L = (−D g'' + V g)/g`. That is the equation `cikernel/src/walk.rs` simulates.
* `local_energy_exact`: if the guess is an eigenstate, `E_L = E` everywhere, so
  every walker reports the same energy (zero variance).
* `mixed_estimator_exact`: the mean of `E_L` over `f` is `⟨ψ, H g⟩ / ⟨ψ, g⟩`, which
  is the exact energy for any guess, because `H` is symmetric.
* `excited_states_die_out`: in a mixture, a higher state shrinks relative to the
  lowest one as `exp(−(E₁ − E₀) t)`; this is why the walkers find the ground state.
* `odd_state_node`: a state that is odd under reflection vanishes on the mirror
  plane. That zero surface is exact (used for the P state of two particles).
-/

namespace Movement

open Filter Topology

/-! ### The master equation -/

section Master

theorem count_step (L : List ℤ) (x : ℤ) :
    (step L).count x = L.count (x - 1) + L.count (x + 1) := by
  induction L with
  | nil => rfl
  | cons a L ih =>
    simp only [step, List.flatMap_cons] at ih ⊢
    rw [List.count_append, ih]
    simp only [List.count_cons, List.count_nil, beq_iff_eq]
    split_ifs <;> omega

/-- Number of ±1 paths of length `n` that end at `x`. -/
def paths (n : ℕ) (x : ℤ) : ℕ := (positions n).count x

/-- **Master equation.** To be at `x` after `n+1` steps you were at `x-1`
or `x+1` after `n` steps. -/
theorem master_equation (n : ℕ) (x : ℤ) :
    paths (n + 1) x = paths n (x - 1) + paths n (x + 1) :=
  count_step _ _

/-- Probability of being at `x` after `n` steps. -/
noncomputable def prob (n : ℕ) (x : ℤ) : ℝ := paths n x / 2 ^ n

theorem prob_step (n : ℕ) (x : ℤ) :
    prob (n + 1) x = (prob n (x - 1) + prob n (x + 1)) / 2 := by
  simp only [prob, master_equation, Nat.cast_add, pow_succ]
  field_simp

/-- **Discrete heat equation.** The change in probability over one time step
is half the discrete Laplacian (second difference) in space. -/
theorem discrete_heat (n : ℕ) (x : ℤ) :
    prob (n + 1) x - prob n x =
      (1 / 2) * (prob n (x + 1) - 2 * prob n x + prob n (x - 1)) := by
  rw [prob_step]; ring

end Master

/-! ### Diffusive scaling: `D = h² / 2τ` -/

section Scaling

/-- If a field on a grid (spacing `h`, time step `τ`) is updated by averaging
its two neighbours, it satisfies the finite-difference heat equation
`Δₜu/τ = D · Δₓ²u/h²` with `D = h²/(2τ)`. -/
theorem diffusive_scaling {u : ℝ → ℝ → ℝ} {h τ t x : ℝ} (hh : h ≠ 0) (hτ : τ ≠ 0)
    (hstep : u (t + τ) x = (u t (x - h) + u t (x + h)) / 2) :
    (u (t + τ) x - u t x) / τ =
      h ^ 2 / (2 * τ) * ((u t (x + h) - 2 * u t x + u t (x - h)) / h ^ 2) := by
  rw [hstep]; field_simp; ring

/-- **Einstein relation.** `n` steps of length `h`, one every `τ` seconds:
the mean squared displacement `n·h²` equals `2Dt` with `t = nτ`. -/
theorem einstein_relation {h τ : ℝ} (n : ℕ) (hτ : τ ≠ 0) :
    (n : ℝ) * h ^ 2 = 2 * (h ^ 2 / (2 * τ)) * (n * τ) := by
  field_simp

end Scaling

/-! ### Continuum limit of the discrete Laplacian -/

section Limit

/-- The second difference quotient converges to the second derivative:
`(f(x+h) − 2f(x) + f(x−h)) / h² → f''(x)` as `h → 0`. -/
theorem second_difference_tendsto {f f' : ℝ → ℝ} {f'' x : ℝ}
    (hf : ∀ y, HasDerivAt f (f' y) y) (hf' : HasDerivAt f' f'' x) :
    Tendsto (fun h => (f (x + h) - 2 * f x + f (x - h)) / h ^ 2) (𝓝[≠] 0) (𝓝 f'') := by
  -- numerator and its derivative
  have hN : ∀ h, HasDerivAt (fun h => f (x + h) - 2 * f x + f (x - h))
      (f' (x + h) - f' (x - h)) h := by
    intro h
    have h1 := (hf (x + h)).comp_const_add x h
    have h2 := (hf (x - h)).comp_const_sub x h
    have := (h1.sub_const (2 * f x)).add h2
    exact this
  have hD : ∀ h : ℝ, HasDerivAt (fun h : ℝ => h ^ 2) (2 * h) h := by
    intro h; simpa using hasDerivAt_pow 2 h
  -- derivative of the numerator's derivative at 0 is 2 f''
  have hG : HasDerivAt (fun h => f' (x + h) - f' (x - h)) (2 * f'') 0 := by
    have h1 : HasDerivAt (fun h => f' (x + h)) f'' 0 :=
      HasDerivAt.comp_const_add x 0 (by simpa using hf')
    have h2 : HasDerivAt (fun h => f' (x - h)) (-f'') 0 :=
      HasDerivAt.comp_const_sub x 0 (by simpa using hf')
    convert h1.sub h2 using 1; ring
  have hlim : Tendsto (fun h => (f' (x + h) - f' (x - h)) / (2 * h)) (𝓝[≠] 0) (𝓝 f'') := by
    have := hG.tendsto_slope_zero
    have h2 : Tendsto (fun t : ℝ => (1 / 2 : ℝ) * (t⁻¹ • ((f' (x + (0 + t)) - f' (x - (0 + t)))
        - (f' (x + 0) - f' (x - 0))))) (𝓝[≠] 0) (𝓝 ((1 / 2) * (2 * f''))) :=
      this.const_mul _
    have e : (1 / 2 : ℝ) * (2 * f'') = f'' := by ring
    rw [e] at h2
    refine h2.congr fun t => ?_
    simp only [zero_add, add_zero, sub_zero, sub_self, smul_eq_mul]
    ring
  refine HasDerivAt.lhopital_zero_nhdsNE (f' := fun h => f' (x + h) - f' (x - h))
    (g' := fun h => 2 * h) (Eventually.of_forall hN) (Eventually.of_forall hD) ?_ ?_ ?_ hlim
  · filter_upwards [self_mem_nhdsWithin] with h hh
    exact mul_ne_zero two_ne_zero hh
  · have : Tendsto (fun h => f (x + h) - 2 * f x + f (x - h)) (𝓝 0) (𝓝 0) := by
      have := (hN 0).continuousAt.tendsto
      simpa [two_mul] using this
    exact this.mono_left nhdsWithin_le_nhds
  · have : Tendsto (fun h : ℝ => h ^ 2) (𝓝 0) (𝓝 0) := by
      have := (hD 0).continuousAt.tendsto
      simpa using this
    exact this.mono_left nhdsWithin_le_nhds

/-- The mode of a walk with steps `1/√n`: `n (cos(k/√n) − 1) → −k²/2`. -/
theorem cos_scaled_limit (k : ℝ) :
    Tendsto (fun n : ℕ => (n : ℝ) * (Real.cos (k / Real.sqrt n) - 1)) atTop (𝓝 (-(k ^ 2) / 2)) := by
  have hb : ∀ᶠ n : ℕ in atTop,
      |(n : ℝ) * (Real.cos (k / Real.sqrt n) - 1) - (-(k ^ 2) / 2)| ≤ k ^ 4 * (5 / 96) / n := by
    filter_upwards [eventually_ge_atTop (⌈k ^ 2⌉₊ + 1)] with n hn
    have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast le_trans (Nat.le_add_left 1 _) hn
    have hn0 : (0 : ℝ) < n := by linarith
    have hk2 : k ^ 2 ≤ n := le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (Nat.le_succ _) hn)
    set x := k / Real.sqrt n with hxdef
    have hx2 : x ^ 2 = k ^ 2 / n := by rw [hxdef, div_pow, Real.sq_sqrt hn0.le]
    have hx : |x| ≤ 1 := by
      rw [← sq_le_one_iff_abs_le_one, hx2]
      exact (div_le_one hn0).mpr hk2
    have hc := Real.cos_bound hx
    have e : (n : ℝ) * (Real.cos x - 1) - (-(k ^ 2) / 2) = n * (Real.cos x - (1 - x ^ 2 / 2)) := by
      rw [hx2]
      field_simp
      ring
    have h4 : |x| ^ 4 = k ^ 4 / n ^ 2 := by
      calc |x| ^ 4 = (|x| ^ 2) ^ 2 := by ring
        _ = (x ^ 2) ^ 2 := by rw [sq_abs]
        _ = k ^ 4 / n ^ 2 := by rw [hx2]; ring
    rw [e, abs_mul, abs_of_pos hn0]
    calc (n : ℝ) * |Real.cos x - (1 - x ^ 2 / 2)| ≤ n * (|x| ^ 4 * (5 / 96)) :=
          mul_le_mul_of_nonneg_left hc hn0.le
      _ = k ^ 4 * (5 / 96) / n := by rw [h4]; field_simp
  have hz : Tendsto (fun n : ℕ => k ^ 4 * (5 / 96) / (n : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat _
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero' (Eventually.of_forall fun n => norm_nonneg _) ?_ hz
  simpa [Real.norm_eq_abs] using hb

/-- **The walk's distribution converges to the heat kernel, mode by mode.** With
`n` steps of length `1/√n` (so that the mean squared distance stays 1), the mean
of `cos(k x)` over all paths is `cosⁿ(k/√n)` (`walk_mode`), and this tends to
`exp(−k²/2)`: the damping that the heat equation gives the same mode
(`norm_heat_mode` with `D t = 1/2`). Every Fourier mode of the walk's
distribution converges to that of the Gaussian, which is the central limit
theorem for this walk in the form physicists use. -/
theorem walk_mode_tendsto (k : ℝ) :
    Tendsto (fun n : ℕ => Real.cos (k / Real.sqrt n) ^ n) atTop (𝓝 (Real.exp (-(k ^ 2) / 2))) := by
  set c : ℕ → ℝ := fun n => Real.cos (k / Real.sqrt n) with hc
  have hlim := cos_scaled_limit k
  have h1 : Tendsto (fun n : ℕ => c n - 1) atTop (𝓝 0) := by
    have h := hlim.div_atTop tendsto_natCast_atTop_atTop
    refine h.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with n hn
    have hn0 : (n : ℝ) ≠ 0 := by positivity
    simp only [hc]
    field_simp
  have hc1 : Tendsto c atTop (𝓝 1) := by simpa using h1.add_const 1
  have hpos : ∀ᶠ n in atTop, 0 < c n := hc1.eventually (lt_mem_nhds one_pos)
  have upper : Tendsto (fun n : ℕ => (n : ℝ) * (c n - 1)) atTop (𝓝 (-(k ^ 2) / 2)) := hlim
  have lower : Tendsto (fun n : ℕ => (n : ℝ) * (c n - 1) / c n) atTop (𝓝 (-(k ^ 2) / 2)) := by
    have h := upper.div hc1 one_ne_zero
    rw [div_one] at h
    exact h
  have hlog : Tendsto (fun n : ℕ => (n : ℝ) * Real.log (c n)) atTop (𝓝 (-(k ^ 2) / 2)) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' lower upper ?_ ?_
    · filter_upwards [hpos] with n hn
      have h := Real.one_sub_inv_le_log_of_pos hn
      have e : (n : ℝ) * (c n - 1) / c n = n * (1 - (c n)⁻¹) := by field_simp
      rw [e]
      exact mul_le_mul_of_nonneg_left h (Nat.cast_nonneg n)
    · filter_upwards [hpos] with n hn
      exact mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos hn) (Nat.cast_nonneg n)
  have hexp := (Real.continuous_exp.tendsto _).comp hlog
  refine hexp.congr' ?_
  filter_upwards [hpos] with n hn
  simp only [Function.comp]
  rw [Real.exp_nat_mul, Real.exp_log hn]

end Limit

/-! ### The heat kernel solves the heat equation -/

section Kernel

/-- The Gaussian heat kernel (up to a constant factor): the shape a random
walk's distribution takes in the continuum limit. Its width grows like `√t`. -/
noncomputable def heatKernel (D t x : ℝ) : ℝ := Real.exp (-x ^ 2 / (4 * D * t)) / √t

theorem heatKernel_dt {D t : ℝ} (hD : D ≠ 0) (ht : 0 < t) (x : ℝ) :
    HasDerivAt (fun t => heatKernel D t x)
      (heatKernel D t x * (x ^ 2 / (4 * D * t ^ 2) - 1 / (2 * t))) t := by
  -- write t = s² so that √t = s
  obtain ⟨s, hs0, rfl⟩ : ∃ s : ℝ, 0 < s ∧ t = s ^ 2 :=
    ⟨√t, Real.sqrt_pos.mpr ht, (Real.sq_sqrt ht.le).symm⟩
  have hsq : √(s ^ 2) = s := Real.sqrt_sq hs0.le
  have hs : √(s ^ 2) ≠ 0 := by rw [hsq]; exact hs0.ne'
  have h4 : 4 * D * s ^ 2 ≠ 0 := by positivity
  have h0 : HasDerivAt (fun t : ℝ => -x ^ 2 / (4 * D * t))
      ((0 * (4 * D * s ^ 2) - -x ^ 2 * (4 * D * 1)) / (4 * D * s ^ 2) ^ 2) (s ^ 2) :=
    (hasDerivAt_const (s ^ 2) (-x ^ 2)).div ((hasDerivAt_id (s ^ 2)).const_mul (4 * D)) h4
  have h1 : HasDerivAt (fun t : ℝ => Real.exp (-x ^ 2 / (4 * D * t)) / √t) _ (s ^ 2) :=
    h0.exp.div (Real.hasDerivAt_sqrt (pow_pos hs0 2).ne') hs
  show HasDerivAt (fun t : ℝ => Real.exp (-x ^ 2 / (4 * D * t)) / √t) _ (s ^ 2)
  refine h1.congr_deriv ?_
  simp only [heatKernel, hsq]
  field_simp
  ring

theorem heatKernel_dx (D t x : ℝ) :
    HasDerivAt (fun x => heatKernel D t x) (heatKernel D t x * (-x / (2 * D * t))) x := by
  have hin : HasDerivAt (fun x : ℝ => -x ^ 2 / (4 * D * t)) (-x / (2 * D * t)) x := by
    have := ((hasDerivAt_pow 2 x).neg).div_const (4 * D * t)
    convert this using 1
    simp; ring
  have h1 : HasDerivAt (fun x : ℝ => Real.exp (-x ^ 2 / (4 * D * t)) / √t) _ x :=
    hin.exp.div_const (√t)
  show HasDerivAt (fun x : ℝ => Real.exp (-x ^ 2 / (4 * D * t)) / √t) _ x
  refine h1.congr_deriv ?_
  simp only [heatKernel]
  ring

theorem heatKernel_dxx (D t x : ℝ) :
    HasDerivAt (fun x => heatKernel D t x * (-x / (2 * D * t)))
      (heatKernel D t x * (x ^ 2 / (4 * D ^ 2 * t ^ 2) - 1 / (2 * D * t))) x := by
  have h1 := heatKernel_dx D t x
  have h2 : HasDerivAt (fun x : ℝ => -x / (2 * D * t)) (-1 / (2 * D * t)) x :=
    ((hasDerivAt_id x).neg).div_const _
  convert h1.mul h2 using 1
  by_cases h : D * t = 0
  · rcases mul_eq_zero.mp h with rfl | rfl <;> simp
  · have hD : D ≠ 0 := left_ne_zero_of_mul h
    have ht : t ≠ 0 := right_ne_zero_of_mul h
    field_simp; ring

/-- **The heat equation.** `∂ₜu = D · ∂ₓₓu` for the Gaussian kernel: the
time derivative (from `heatKernel_dt`) equals `D` times the second space
derivative (from `heatKernel_dxx`). -/
theorem heatKernel_solves {D t : ℝ} (hD : D ≠ 0) (ht : 0 < t) (x : ℝ) :
    heatKernel D t x * (x ^ 2 / (4 * D * t ^ 2) - 1 / (2 * t)) =
      D * (heatKernel D t x * (x ^ 2 / (4 * D ^ 2 * t ^ 2) - 1 / (2 * D * t))) := by
  have := ht.ne'
  field_simp

/-! ### Diffusion with reaction -/

/-- **Diffusion with reaction.** Walkers that diffuse and also die at the
constant rate `c` (multiply, if `c < 0`): the heat kernel times `exp(-c t)`
solves `∂ₜu = D · ∂ₓₓu - c · u`. Splitting a time step into a diffusion part
and a reaction part is exact in this case. -/
theorem reactionDiffusion_solves {D t : ℝ} (hD : D ≠ 0) (ht : 0 < t) (c x : ℝ) :
    HasDerivAt (fun t => Real.exp (-c * t) * heatKernel D t x)
      (D * (Real.exp (-c * t) *
          (heatKernel D t x * (x ^ 2 / (4 * D ^ 2 * t ^ 2) - 1 / (2 * D * t))))
        - c * (Real.exp (-c * t) * heatKernel D t x)) t := by
  have h1 : HasDerivAt (fun t : ℝ => Real.exp (-c * t)) (Real.exp (-c * t) * (-c * 1)) t :=
    ((hasDerivAt_id t).const_mul (-c)).exp
  have h2 := heatKernel_dt hD ht x
  refine (h1.mul h2).congr_deriv ?_
  rw [heatKernel_solves hD ht x]
  ring

/-- **An eigenstate under diffusion with reaction.** Let `ψ` be an eigenstate
of `-D ∂ₓₓ + V` with energy `E` at the point considered: `-D ψ'' + V ψ = E ψ`.
Then `u(t) = exp(-(E - E_T) t) · ψ` solves `∂ₜu = D ∂ₓₓu - (V - E_T) u`: under
diffusion with death rate `V - E_T` the eigenstate keeps its shape and only
changes size, at the rate `E_T - E`. -/
theorem eigenstate_reaction_diffusion {D V E E_T ψ ψ'' : ℝ} (h : -D * ψ'' + V * ψ = E * ψ)
    (t : ℝ) :
    HasDerivAt (fun t => Real.exp (-(E - E_T) * t) * ψ)
      (D * (Real.exp (-(E - E_T) * t) * ψ'') - (V - E_T) * (Real.exp (-(E - E_T) * t) * ψ)) t := by
  have h1 : HasDerivAt (fun t : ℝ => Real.exp (-(E - E_T) * t))
      (Real.exp (-(E - E_T) * t) * (-(E - E_T) * 1)) t :=
    ((hasDerivAt_id t).const_mul (-(E - E_T))).exp
  refine (h1.mul_const ψ).congr_deriv ?_
  linear_combination Real.exp (-(E - E_T) * t) * h

/-- **The energy is the shift that keeps the population steady.** The size
`exp(-(E - E_T) t)` of the eigenstate is the same at all times exactly when the
shift `E_T` equals the energy `E`. -/
theorem steady_iff_shift_eq_energy (E E_T : ℝ) :
    (∀ t : ℝ, Real.exp (-(E - E_T) * t) = 1) ↔ E_T = E := by
  constructor
  · intro h
    have h1 := h 1
    rw [Real.exp_eq_one_iff] at h1
    linarith
  · rintro rfl
    intro t
    simp

end Kernel

/-! ### Diffusion with a guess: what the walkers actually simulate -/

section Guess

/-- The second derivative of a product: `(g ψ)'' = g'' ψ + 2 g' ψ' + g ψ''`, with
`g₁, g₂, ψ₁, ψ₂` the first and second derivatives. -/
theorem product_second_derivative {g g₁ g₂ ψ ψ₁ ψ₂ : ℝ → ℝ} {x : ℝ}
    (hg : ∀ y, HasDerivAt g (g₁ y) y) (hg₁ : HasDerivAt g₁ (g₂ x) x)
    (hψ : ∀ y, HasDerivAt ψ (ψ₁ y) y) (hψ₁ : HasDerivAt ψ₁ (ψ₂ x) x) :
    (∀ y, HasDerivAt (fun y => g y * ψ y) (g₁ y * ψ y + g y * ψ₁ y) y) ∧
      HasDerivAt (fun y => g₁ y * ψ y + g y * ψ₁ y) (g₂ x * ψ x + 2 * g₁ x * ψ₁ x + g x * ψ₂ x) x := by
  refine ⟨fun y => (hg y).mul (hψ y), ?_⟩
  exact ((hg₁.mul (hψ x)).add ((hg x).mul hψ₁)).congr_deriv (by ring)

/-- The drift flux. Where `g ≠ 0`, the walkers' density `f = g ψ` moving with the
drift velocity `2D g'/g` carries the flux `2D (g'/g) f = 2D g' ψ`. -/
theorem drift_flux_eq {D g g₁ ψ : ℝ} (hg : g ≠ 0) : 2 * D * (g₁ / g) * (g * ψ) = 2 * D * g₁ * ψ := by
  field_simp

/-- The slope of the drift flux `2D g' ψ`. -/
theorem drift_flux_derivative {g₁ g₂ ψ ψ₁ : ℝ → ℝ} {x : ℝ} (D : ℝ)
    (hg₁ : HasDerivAt g₁ (g₂ x) x) (hψ : HasDerivAt ψ (ψ₁ x) x) :
    HasDerivAt (fun y => 2 * D * g₁ y * ψ y) (2 * D * (g₂ x * ψ x + g₁ x * ψ₁ x)) x := by
  have h := (hg₁.mul hψ).const_mul (2 * D)
  refine h.congr_deriv ?_ |>.congr_of_eventuallyEq (Filter.Eventually.of_forall fun y => by simp only [Pi.mul_apply]; ring)
  ring

/-- **Importance sampling.** Let `ψ` solve diffusion with reaction,
`∂ₜψ = D ψ'' − (V − E_T) ψ`, and let `g` be a guess. Then `f = g ψ` satisfies
`∂ₜf = D f'' − (2D g' ψ)' − (E_L − E_T) f` with the local energy
`E_L = (−D g'' + V g)/g`: diffusion, a drift along `2D g'/g` (the flux of
`drift_flux_eq`), and reaction at the rate `E_L − E_T`. Here `f''` and the slope of
the flux are written out as `product_second_derivative` and
`drift_flux_derivative` give them. The potential `V` itself has gone; only `E_L`
is left, and where the guess is good `E_L` hardly varies. -/
theorem importance_sampling {D V E_T g g₁ g₂ ψ ψ₁ ψ₂ ψₜ : ℝ} (hg : g ≠ 0)
    (h : ψₜ = D * ψ₂ - (V - E_T) * ψ) :
    g * ψₜ = D * (g₂ * ψ + 2 * g₁ * ψ₁ + g * ψ₂) - 2 * D * (g₂ * ψ + g₁ * ψ₁)
      - ((-D * g₂ + V * g) / g - E_T) * (g * ψ) := by
  rw [h]
  field_simp
  ring

/-- **Zero variance.** If the guess is itself an eigenstate, `−D g'' + V g = E g`,
the local energy is `E` at every point: every walker reports the exact energy. -/
theorem local_energy_exact {D V E g g₂ : ℝ} (hg : g ≠ 0) (h : -D * g₂ + V * g = E * g) :
    (-D * g₂ + V * g) / g = E := by
  rw [h]
  field_simp

/-- **The mixed estimate is exact.** The walkers average `E_L = (H g)/g` over
`f = g ψ`, which is `⟨ψ, H g⟩ / ⟨ψ, g⟩`. If `H` is symmetric and `H ψ = E ψ`,
this is `E` for every guess `g` that overlaps `ψ`: a poor guess costs noise, not
accuracy, as long as the walkers really sample `g ψ`. -/
theorem mixed_estimator_exact {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {H : E →ₗ[ℂ] E} (hH : H.IsSymmetric) {μ : ℂ} {ψ g : E} (hψ : ψ ≠ 0) (h : H ψ = μ • ψ)
    (hov : inner ℂ ψ g ≠ 0) :
    inner ℂ ψ (H g) / inner ℂ ψ g = μ := by
  rw [← hH ψ g, h, inner_smul_left, symmetric_eigenvalue_real hH hψ h]
  exact mul_div_cancel_right₀ μ hov

/-- **Higher states die out.** Under diffusion with reaction each eigenstate
changes size as `exp(−(E − E_T) t)` (`eigenstate_reaction_diffusion`). In a
mixture `c₀ ψ₀ + c₁ ψ₁` with `E₀ < E₁`, the ratio of the two parts goes to zero,
whatever the shift `E_T`: the walkers forget the higher state. -/
theorem excited_states_die_out {c₀ c₁ E₀ E₁ E_T : ℝ} (hc : c₀ ≠ 0) (hE : E₀ < E₁) :
    Tendsto (fun t => (c₁ * Real.exp (-(E₁ - E_T) * t)) / (c₀ * Real.exp (-(E₀ - E_T) * t)))
      atTop (𝓝 0) := by
  have key : ∀ t, (c₁ * Real.exp (-(E₁ - E_T) * t)) / (c₀ * Real.exp (-(E₀ - E_T) * t)) =
      c₁ / c₀ * Real.exp (-((E₁ - E₀) * t)) := by
    intro t
    rw [show -((E₁ - E₀) * t) = -(E₁ - E_T) * t - -(E₀ - E_T) * t by ring, Real.exp_sub]
    field_simp
  simp_rw [key]
  have h := (Real.tendsto_exp_neg_atTop_nhds_zero.comp
    (tendsto_id.const_mul_atTop (sub_pos.mpr hE))).const_mul (c₁ / c₀)
  simpa using h

/-- **An exact zero surface.** A state that is odd under reflection,
`ψ(−z) = −ψ(z)`, vanishes on the mirror plane `z = 0`. Walkers that keep to one
side of that plane therefore lose nothing (the P state of two particles). -/
theorem odd_state_node {ψ : ℝ → ℝ} (h : ∀ z, ψ (-z) = -ψ z) : ψ 0 = 0 := by
  have h0 := h 0
  rw [neg_zero] at h0
  linarith

end Guess

end Movement
