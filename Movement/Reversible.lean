import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Logic.Function.Basic

/-!
# 13. A reversible collision simulator on the integers

Section 2 proves the elastic collision formulas over `ℝ`. A computer works with integers (fixed point), so a
simulator has to round:

  `v₁ = ⌊((m₁ - m₂) u₁ + 2 m₂ u₂) / M⌋`,  `v₂ = ⌊((m₂ - m₁) u₂ + 2 m₁ u₁) / M⌋`,  `M = m₁ + m₂`.

Rounding throws information away, so one would expect that running the simulation backwards needs the rounding
remainders stored at every collision. It does not. This file proves:

* `collideInt_rel`: the relative velocity still reverses exactly, `v₁ - v₂ = u₂ - u₁`, so both velocities have the
  same remainder `r`;
* `collideInt_momentum`: momentum drops by exactly that remainder, `0 ≤ r < M`;
* `uncollide_collide`: `r` can be recomputed from the outgoing velocities alone, by the congruence
  `r ≡ M v₁ - 2 (m₁ v₁ + m₂ v₂) (mod M)`, and the explicit inverse `uncollideInt` gives back `(u₁, u₂)`;
* `collideInt_injective`: so the rounded collision is injective on `ℤ²`;
* `collideInt_equal_masses`: equal masses swap velocities with no rounding at all (`equal_masses_swap` on `ℤ`);
* `unstep_step`: a whole time step (collisions on any list of pairs, then every particle moves `x ↦ x + v`) is
  undone exactly by moving back and un-colliding the same pairs in reverse order.

The only information a time step destroys is *which* pairs collided. That list is the residual (`rRETL`:
transform, residual, inverse). The simulator in the companion repository
[rretl-llm](https://github.com/punnerud/rretl-llm) (`rev_sim.py`) stores just one bit per pair that could have
collided either way (about 1.2 bits per step for 64 particles), and rewinds 20 000 steps bit for bit. That one-bit
encoding of the list is checked there numerically, not here.

Lean's `/` and `%` on `ℤ` round towards `-∞` for a positive divisor, like Python's `//` and `%`.
-/

namespace Movement.Reversible

/-- The rounded elastic collision (Python: `n // M`). -/
def collideInt (m₁ m₂ u₁ u₂ : ℤ) : ℤ × ℤ :=
  (((m₁ - m₂) * u₁ + 2 * m₂ * u₂) / (m₁ + m₂), ((m₂ - m₁) * u₂ + 2 * m₁ * u₁) / (m₁ + m₂))

/-- The rounding remainder, recomputed from the outgoing velocities alone. -/
def remainder (m₁ m₂ v₁ v₂ : ℤ) : ℤ :=
  ((m₁ + m₂) * v₁ - 2 * (m₁ * v₁ + m₂ * v₂)) % (m₁ + m₂)

/-- The inverse: put the remainder back (`P` is the momentum before the collision) and collide again. -/
def uncollideInt (m₁ m₂ v₁ v₂ : ℤ) : ℤ × ℤ :=
  let r := remainder m₁ m₂ v₁ v₂
  let P := m₁ * v₁ + m₂ * v₂ + r
  ((2 * P - (m₁ + m₂) * v₁ - r) / (m₁ + m₂), (2 * P - (m₁ + m₂) * v₂ - r) / (m₁ + m₂))

section collision

variable {m₁ m₂ : ℤ}

/-- Both numerators leave the same remainder, and the quotients are linked to it. -/
private lemma collide_facts (h₁ : 0 < m₁) (h₂ : 0 < m₂) (u₁ u₂ : ℤ) :
    (m₁ + m₂) * (collideInt m₁ m₂ u₁ u₂).1 + ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂)
        = (m₁ - m₂) * u₁ + 2 * m₂ * u₂ ∧
    (m₁ + m₂) * (collideInt m₁ m₂ u₁ u₂).2 + ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂)
        = (m₂ - m₁) * u₂ + 2 * m₁ * u₁ ∧
    0 ≤ ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂) ∧
    ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂) < m₁ + m₂ := by
  have hM : 0 < m₁ + m₂ := by linarith
  have hn : (m₂ - m₁) * u₂ + 2 * m₁ * u₁
      = ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) + (m₁ + m₂) * (u₁ - u₂) := by ring
  have hr : ((m₂ - m₁) * u₂ + 2 * m₁ * u₁) % (m₁ + m₂)
      = ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂) := by
    rw [hn, Int.add_mul_emod_self_left]
  refine ⟨Int.mul_ediv_add_emod _ _, ?_, Int.emod_nonneg _ hM.ne', Int.emod_lt_of_pos _ hM⟩
  rw [← hr]
  exact Int.mul_ediv_add_emod _ _

/-- The relative velocity reverses exactly, even after rounding. -/
theorem collideInt_rel (h₁ : 0 < m₁) (h₂ : 0 < m₂) (u₁ u₂ : ℤ) :
    (collideInt m₁ m₂ u₁ u₂).1 - (collideInt m₁ m₂ u₁ u₂).2 = u₂ - u₁ := by
  obtain ⟨e₁, e₂, -, -⟩ := collide_facts h₁ h₂ u₁ u₂
  have hM : m₁ + m₂ ≠ 0 := by linarith
  apply mul_left_cancel₀ hM
  linear_combination e₁ - e₂

/-- Rounding costs momentum `r` with `0 ≤ r < M`, and nothing else. -/
theorem collideInt_momentum (h₁ : 0 < m₁) (h₂ : 0 < m₂) (u₁ u₂ : ℤ) :
    ∃ r, 0 ≤ r ∧ r < m₁ + m₂ ∧
      m₁ * (collideInt m₁ m₂ u₁ u₂).1 + m₂ * (collideInt m₁ m₂ u₁ u₂).2 + r = m₁ * u₁ + m₂ * u₂ := by
  obtain ⟨e₁, e₂, r0, rM⟩ := collide_facts h₁ h₂ u₁ u₂
  refine ⟨_, r0, rM, ?_⟩
  have hM : m₁ + m₂ ≠ 0 := by linarith
  apply mul_left_cancel₀ hM
  linear_combination m₁ * e₁ + m₂ * e₂

/-- The remainder need not be stored: it can be recomputed, and the inverse is exact. -/
theorem uncollide_collide (h₁ : 0 < m₁) (h₂ : 0 < m₂) (u₁ u₂ : ℤ) :
    uncollideInt m₁ m₂ (collideInt m₁ m₂ u₁ u₂).1 (collideInt m₁ m₂ u₁ u₂).2 = (u₁, u₂) := by
  obtain ⟨e₁, e₂, r0, rM⟩ := collide_facts h₁ h₂ u₁ u₂
  have hM : 0 < m₁ + m₂ := by linarith
  have hM0 : m₁ + m₂ ≠ 0 := hM.ne'
  generalize (collideInt m₁ m₂ u₁ u₂).1 = v₁ at e₁ ⊢
  generalize (collideInt m₁ m₂ u₁ u₂).2 = v₂ at e₂ ⊢
  generalize ((m₁ - m₂) * u₁ + 2 * m₂ * u₂) % (m₁ + m₂) = r at e₁ e₂ r0 rM
  have hP : m₁ * v₁ + m₂ * v₂ + r = m₁ * u₁ + m₂ * u₂ := by
    apply mul_left_cancel₀ hM0
    linear_combination m₁ * e₁ + m₂ * e₂
  have hrem : remainder m₁ m₂ v₁ v₂ = r := by
    have hx : (m₁ + m₂) * v₁ - 2 * (m₁ * v₁ + m₂ * v₂) = r + (m₁ + m₂) * (-u₁) := by
      linear_combination e₁ - 2 * hP
    unfold remainder
    rw [hx, Int.add_mul_emod_self_left, Int.emod_eq_of_lt r0 rM]
  have k₁ : 2 * (m₁ * v₁ + m₂ * v₂ + r) - (m₁ + m₂) * v₁ - r = (m₁ + m₂) * u₁ := by
    linear_combination 2 * hP - e₁
  have k₂ : 2 * (m₁ * v₁ + m₂ * v₂ + r) - (m₁ + m₂) * v₂ - r = (m₁ + m₂) * u₂ := by
    linear_combination 2 * hP - e₂
  simp only [uncollideInt, hrem, k₁, k₂, Int.mul_ediv_cancel_left _ hM0]

/-- Hence the rounded collision is injective on `ℤ²`: different pasts give different presents. -/
theorem collideInt_injective (h₁ : 0 < m₁) (h₂ : 0 < m₂) {u₁ u₂ w₁ w₂ : ℤ}
    (h : collideInt m₁ m₂ u₁ u₂ = collideInt m₁ m₂ w₁ w₂) : u₁ = w₁ ∧ u₂ = w₂ := by
  have hu := uncollide_collide h₁ h₂ u₁ u₂
  have hw := uncollide_collide h₁ h₂ w₁ w₂
  rw [h, hw] at hu
  exact Prod.mk.inj hu.symm

/-- Equal masses swap velocities exactly, with no rounding (`equal_masses_swap` on `ℤ`). -/
theorem collideInt_equal_masses {m : ℤ} (hm : 0 < m) (u₁ u₂ : ℤ) :
    collideInt m m u₁ u₂ = (u₂, u₁) := by
  have h2 : m + m ≠ 0 := by linarith
  have a : (m - m) * u₁ + 2 * m * u₂ = (m + m) * u₂ := by ring
  have b : (m - m) * u₂ + 2 * m * u₁ = (m + m) * u₁ := by ring
  simp only [collideInt, a, b, Int.mul_ediv_cancel_left _ h2]

end collision

/-! ## A whole time step -/

section step

variable {n : ℕ}

/-- Collide particles `i` and `j` (masses `m`, velocities `v`). -/
def collidePair (m : Fin n → ℤ) (i j : Fin n) (v : Fin n → ℤ) : Fin n → ℤ :=
  Function.update (Function.update v i (collideInt (m i) (m j) (v i) (v j)).1) j
    (collideInt (m i) (m j) (v i) (v j)).2

/-- Undo the collision of `i` and `j`. -/
def uncollidePair (m : Fin n → ℤ) (i j : Fin n) (v : Fin n → ℤ) : Fin n → ℤ :=
  Function.update (Function.update v i (uncollideInt (m i) (m j) (v i) (v j)).1) j
    (uncollideInt (m i) (m j) (v i) (v j)).2

theorem uncollidePair_collidePair {m : Fin n → ℤ} (hm : ∀ k, 0 < m k) {i j : Fin n} (hij : i ≠ j)
    (v : Fin n → ℤ) : uncollidePair m i j (collidePair m i j v) = v := by
  have hi : collidePair m i j v i = (collideInt (m i) (m j) (v i) (v j)).1 := by
    simp [collidePair, hij]
  have hj : collidePair m i j v j = (collideInt (m i) (m j) (v i) (v j)).2 := by
    simp [collidePair]
  have key := uncollide_collide (hm i) (hm j) (v i) (v j)
  funext k
  unfold uncollidePair
  rw [hi, hj, key]
  by_cases hk : k = j
  · subst hk; simp
  · by_cases hk' : k = i
    · subst hk'; simp [hk]
    · simp [hk, hk', collidePair]

/-- Collide a list of pairs, in order. -/
def collideAll (m : Fin n → ℤ) : List (Fin n × Fin n) → (Fin n → ℤ) → (Fin n → ℤ)
  | [], v => v
  | p :: ps, v => collideAll m ps (collidePair m p.1 p.2 v)

/-- Undo a list of collisions, last first. -/
def uncollideAll (m : Fin n → ℤ) : List (Fin n × Fin n) → (Fin n → ℤ) → (Fin n → ℤ)
  | [], v => v
  | p :: ps, v => uncollidePair m p.1 p.2 (uncollideAll m ps v)

theorem uncollideAll_collideAll {m : Fin n → ℤ} (hm : ∀ k, 0 < m k) :
    ∀ (ps : List (Fin n × Fin n)), (∀ p ∈ ps, p.1 ≠ p.2) →
      ∀ v, uncollideAll m ps (collideAll m ps v) = v
  | [], _, v => rfl
  | p :: ps, hps, v => by
    simp only [collideAll, uncollideAll]
    rw [uncollideAll_collideAll hm ps (fun q hq => hps q (List.mem_cons_of_mem p hq))]
    exact uncollidePair_collidePair hm (hps p (List.mem_cons_self ..)) v

/-- One time step: the pairs in `ps` collide, then every particle moves by its new velocity. -/
def step (m : Fin n → ℤ) (ps : List (Fin n × Fin n)) (s : (Fin n → ℤ) × (Fin n → ℤ)) :
    (Fin n → ℤ) × (Fin n → ℤ) :=
  let v := collideAll m ps s.2
  (s.1 + v, v)

/-- Undo one time step, given the same list of pairs (the residual). -/
def unstep (m : Fin n → ℤ) (ps : List (Fin n × Fin n)) (s : (Fin n → ℤ) × (Fin n → ℤ)) :
    (Fin n → ℤ) × (Fin n → ℤ) :=
  (s.1 - s.2, uncollideAll m ps s.2)

/-- Running a step backwards with its list of collisions restores positions and velocities exactly. -/
theorem unstep_step {m : Fin n → ℤ} (hm : ∀ k, 0 < m k) (ps : List (Fin n × Fin n))
    (hps : ∀ p ∈ ps, p.1 ≠ p.2) (s : (Fin n → ℤ) × (Fin n → ℤ)) :
    unstep m ps (step m ps s) = s := by
  simp only [step, unstep, add_sub_cancel_right, uncollideAll_collideAll hm ps hps]

end step

end Movement.Reversible
