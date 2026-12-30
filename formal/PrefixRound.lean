import Mathlib.Algebra.Order.Round
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-!
For a signed cumulative count P, let A be its cumulative positive part.
Rounding A must produce ordered nonnegative counts. At each position the
error against P costs its distance to the integers plus twice the discarded
negative mass. The factor two is needed at a half-integer.
-/

namespace Einstein.Prefix

theorem staircase {ι : Type*} [Preorder ι] {A : ι → ℝ}
    (h : Monotone A) (h₀ : ∀ v, 0 ≤ A v) :
    Monotone (fun v => round (A v)) ∧ ∀ v, 0 ≤ round (A v) := by
  have mono : Monotone (fun x : ℝ => round x) := by
    intro x y hxy
    simp only [round_eq]
    exact Int.floor_mono (add_le_add_left hxy _)
  refine ⟨mono.comp h, fun v => ?_⟩
  simpa using mono (h₀ v)

theorem errorBound (P A δ : ℝ) (near : |A - P| ≤ δ) :
    |P - (round A : ℝ)| ≤ |P - (round P : ℝ)| + 2 * δ := by
  have h := abs_sub_le P A (round A : ℝ)
  rw [abs_sub_comm P A] at h
  linarith [round_le A (round P), abs_sub_le A P (round P : ℝ)]

theorem sharp :
    ∃ P A : ℝ, 0 ≤ P ∧ P ≤ A ∧
      |P - (round A : ℝ)| = |P - (round P : ℝ)| + 2 * |A - P| ∧
      |P - (round A : ℝ)| > |P - (round P : ℝ)| + |A - P| := by
  refine ⟨0, 2⁻¹, le_rfl, ?_⟩
  norm_num [round_two_inv]

end Einstein.Prefix
