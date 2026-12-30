import Mathlib

namespace DoubleWeyl

theorem rank_two_compression
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (e₁ e₂ : E) (he₁ : ‖e₁‖ = 1) (he₂ : ‖e₂‖ = 1) (he₁₂ : inner ℂ e₁ e₂ = 0)
    (B : E →L[ℂ] E) (a L : ℝ) (hB : ‖B‖ ≤ L) :
    (∀ u₁ u₂ u₃ : E,
      (∀ α₁ α₂ α₃ : ℂ, α₁ • u₁ + α₂ • u₂ + α₃ • u₃ = 0 → α₁ = 0 ∧ α₂ = 0 ∧ α₃ = 0) →
      ∃ z : E, z ≠ 0 ∧ (∃ α₁ α₂ α₃ : ℂ, z = α₁ • u₁ + α₂ • u₂ + α₃ • u₃) ∧
        inner ℂ e₁ z = 0 ∧ inner ℂ e₂ z = 0 ∧
        (inner ℂ z (((a : ℂ) * inner ℂ e₁ z) • e₁ + ((a : ℂ) * inner ℂ e₂ z) • e₂ + B z)).re ≤
          L * ‖z‖ ^ 2) ∧
    (∀ c₁ c₂ : ℂ,
      (a - L) * ‖c₁ • e₁ + c₂ • e₂‖ ^ 2 ≤
        (inner ℂ (c₁ • e₁ + c₂ • e₂)
          (((a : ℂ) * inner ℂ e₁ (c₁ • e₁ + c₂ • e₂)) • e₁ +
           ((a : ℂ) * inner ℂ e₂ (c₁ • e₁ + c₂ • e₂)) • e₂ + B (c₁ • e₁ + c₂ • e₂))).re) := by
  refine ⟨?_, ?_⟩
  · intro u₁ u₂ u₃ hlin
    let a₁ : ℂ := inner ℂ e₁ u₁
    let a₂ : ℂ := inner ℂ e₁ u₂
    let a₃ : ℂ := inner ℂ e₁ u₃
    let b₁ : ℂ := inner ℂ e₂ u₁
    let b₂ : ℂ := inner ℂ e₂ u₂
    let b₃ : ℂ := inner ℂ e₂ u₃
    have hcoeff : ∃ α₁ α₂ α₃ : ℂ,
        (α₁ ≠ 0 ∨ α₂ ≠ 0 ∨ α₃ ≠ 0) ∧
        α₁ * a₁ + α₂ * a₂ + α₃ * a₃ = 0 ∧
        α₁ * b₁ + α₂ * b₂ + α₃ * b₃ = 0 := by
      let m₁ : ℂ := a₂ * b₃ - a₃ * b₂
      let m₂ : ℂ := a₃ * b₁ - a₁ * b₃
      let m₃ : ℂ := a₁ * b₂ - a₂ * b₁
      by_cases hm : m₁ ≠ 0 ∨ m₂ ≠ 0 ∨ m₃ ≠ 0
      · refine ⟨m₁, m₂, m₃, hm, ?_, ?_⟩ <;> dsimp only [m₁, m₂, m₃] <;> ring
      · have hm' : m₁ = 0 ∧ m₂ = 0 ∧ m₃ = 0 := by
          push Not at hm
          exact hm
        rcases hm' with ⟨hm₁, hm₂, hm₃⟩
        by_cases ha : a₁ = 0 ∧ a₂ = 0 ∧ a₃ = 0
        · rcases ha with ⟨ha₁, ha₂, ha₃⟩
          by_cases hb12 : b₁ = 0 ∧ b₂ = 0
          · refine ⟨1, 0, 0, Or.inl one_ne_zero, ?_, ?_⟩
            · simp [ha₁, ha₂, ha₃]
            · simp [hb12.1]
          · refine ⟨b₂, -b₁, 0, ?_, ?_, ?_⟩
            · by_cases hb₂ : b₂ ≠ 0
              · exact Or.inl hb₂
              · have hb₂z : b₂ = 0 := not_ne_iff.mp hb₂
                have hb₁ : b₁ ≠ 0 := fun h => hb12 ⟨h, hb₂z⟩
                exact Or.inr (Or.inl (neg_ne_zero.mpr hb₁))
            · simp [ha₁, ha₂, ha₃]
            · ring
        · by_cases ha₁0 : a₁ ≠ 0
          · refine ⟨-a₂, a₁, 0, Or.inr (Or.inl ha₁0), by ring, ?_⟩
            have hdet : a₁ * b₂ - a₂ * b₁ = 0 := hm₃
            linear_combination hdet
          · have ha₁z : a₁ = 0 := not_ne_iff.mp ha₁0
            by_cases ha₂0 : a₂ ≠ 0
            · refine ⟨0, -a₃, a₂, Or.inr (Or.inr ha₂0), ?_, ?_⟩
              · rw [ha₁z]; ring
              · have hdet : a₂ * b₃ - a₃ * b₂ = 0 := hm₁
                linear_combination hdet
            · have ha₂z : a₂ = 0 := not_ne_iff.mp ha₂0
              have ha₃0 : a₃ ≠ 0 := fun h => ha ⟨ha₁z, ha₂z, h⟩
              refine ⟨1, 0, 0, Or.inl one_ne_zero, ?_, ?_⟩
              · rw [ha₁z, ha₂z]; ring
              · have h1 : a₃ * b₁ - a₁ * b₃ = 0 := hm₂
                rw [ha₁z] at h1
                simp only [zero_mul, sub_zero] at h1
                have hb₁z : b₁ = 0 := (mul_eq_zero.mp h1).resolve_left ha₃0
                simp [hb₁z]
    rcases hcoeff with ⟨α₁, α₂, α₃, hnz, h1, h2⟩
    let z : E := α₁ • u₁ + α₂ • u₂ + α₃ • u₃
    have hz_ne : z ≠ 0 := by
      intro hz0
      have h0 := hlin α₁ α₂ α₃ hz0
      rcases hnz with h | h | h
      · exact h h0.1
      · exact h h0.2.1
      · exact h h0.2.2
    have he₁z : inner ℂ e₁ z = 0 := by
      simp only [z, inner_add_right, inner_smul_right]
      change α₁ * a₁ + α₂ * a₂ + α₃ * a₃ = 0
      exact h1
    have he₂z : inner ℂ e₂ z = 0 := by
      simp only [z, inner_add_right, inner_smul_right]
      change α₁ * b₁ + α₂ * b₂ + α₃ * b₃ = 0
      exact h2
    refine ⟨z, hz_ne, ⟨α₁, α₂, α₃, rfl⟩, he₁z, he₂z, ?_⟩
    have hTz : ((a : ℂ) * inner ℂ e₁ z) • e₁ + ((a : ℂ) * inner ℂ e₂ z) • e₂ + B z = B z := by
      simp [he₁z, he₂z]
    rw [hTz]
    calc (inner ℂ z (B z)).re
        ≤ ‖inner ℂ z (B z)‖ := Complex.re_le_norm _
      _ ≤ ‖z‖ * ‖B z‖ := norm_inner_le_norm z (B z)
      _ ≤ ‖z‖ * (‖B‖ * ‖z‖) := by gcongr; exact B.le_opNorm z
      _ ≤ ‖z‖ * (L * ‖z‖) := by gcongr
      _ = L * ‖z‖ ^ 2 := by ring
  · intro c₁ c₂
    let z : E := c₁ • e₁ + c₂ • e₂
    have he₂₁ : inner ℂ e₂ e₁ = 0 := by
      rw [← inner_conj_symm, he₁₂, map_zero]
    have hnorm₁ : inner ℂ e₁ e₁ = (1 : ℂ) := by
      rw [inner_self_eq_norm_sq_to_K, he₁]
      simp
    have hnorm₂ : inner ℂ e₂ e₂ = (1 : ℂ) := by
      rw [inner_self_eq_norm_sq_to_K, he₂]
      simp
    have hiz₁ : inner ℂ e₁ z = c₁ := by
      simp only [z, inner_add_right, inner_smul_right, hnorm₁, he₁₂]
      ring
    have hiz₂ : inner ℂ e₂ z = c₂ := by
      simp only [z, inner_add_right, inner_smul_right, hnorm₂, he₂₁]
      ring
    have hP : ((a : ℂ) * inner ℂ e₁ z) • e₁ + ((a : ℂ) * inner ℂ e₂ z) • e₂ = (a : ℂ) • z := by
      rw [hiz₁, hiz₂]
      simp only [z, smul_add, smul_smul]
    have hTz : ((a : ℂ) * inner ℂ e₁ z) • e₁ + ((a : ℂ) * inner ℂ e₂ z) • e₂ + B z = (a : ℂ) • z + B z := by
      rw [hP]
    change (a - L) * ‖z‖ ^ 2 ≤ (inner ℂ z (((a : ℂ) * inner ℂ e₁ z) • e₁ + ((a : ℂ) * inner ℂ e₂ z) • e₂ + B z)).re
    rw [hTz, inner_add_right, Complex.add_re, inner_smul_right]
    have ha_re : ((a : ℂ) * inner ℂ z z).re = a * ‖z‖ ^ 2 := by
      have hz2 : (a : ℂ) * inner ℂ z z = ((a * ‖z‖ ^ 2 : ℝ) : ℂ) := by
        rw [inner_self_eq_norm_sq_to_K]
        simp only [Complex.coe_algebraMap]
        push_cast
        ring
      rw [hz2, Complex.ofReal_re]
    have hB_bound : -(inner ℂ z (B z)).re ≤ L * ‖z‖ ^ 2 := by
      calc -(inner ℂ z (B z)).re
          ≤ |-(inner ℂ z (B z)).re| := le_abs_self _
        _ = |(inner ℂ z (B z)).re| := abs_neg _
        _ ≤ ‖inner ℂ z (B z)‖ := Complex.abs_re_le_norm _
        _ ≤ ‖z‖ * ‖B z‖ := norm_inner_le_norm z (B z)
        _ ≤ ‖z‖ * (‖B‖ * ‖z‖) := by gcongr; exact B.le_opNorm z
        _ ≤ ‖z‖ * (L * ‖z‖) := by gcongr
        _ = L * ‖z‖ ^ 2 := by ring
    linarith

end DoubleWeyl
