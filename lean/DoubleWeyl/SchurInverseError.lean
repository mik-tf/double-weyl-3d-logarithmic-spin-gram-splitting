import Mathlib

namespace DoubleWeyl

theorem schur_inverse_error
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (Q K : E →L[ℂ] E) (T L : ℝ) (x y : E)
    (hQ : ‖Q‖ ≤ 1) (hK : ‖K‖ ≤ L) (hL : 0 ≤ L) (hLT : L < T)
    (heq : (T : ℂ) • y - Q (K (Q y)) = x) :
    ‖y‖ ≤ ‖x‖ / (T - L) ∧
    ‖y - ((1 / T : ℝ) : ℂ) • x‖ ≤ L * ‖x‖ / (T * (T - L)) := by
  have hTpos : 0 < T := lt_of_le_of_lt hL hLT
  have hTne : T ≠ 0 := ne_of_gt hTpos
  have hTLpos : 0 < T - L := sub_pos.mpr hLT
  have hQKy : ‖Q (K (Q y))‖ ≤ L * ‖y‖ := by
    calc ‖Q (K (Q y))‖
        ≤ ‖Q‖ * ‖K (Q y)‖ := Q.le_opNorm _
      _ ≤ 1 * ‖K (Q y)‖ := by gcongr
      _ = ‖K (Q y)‖ := one_mul _
      _ ≤ ‖K‖ * ‖Q y‖ := K.le_opNorm _
      _ ≤ L * ‖Q y‖ := by gcongr
      _ ≤ L * (‖Q‖ * ‖y‖) := by gcongr; exact Q.le_opNorm y
      _ ≤ L * (1 * ‖y‖) := by gcongr
      _ = L * ‖y‖ := by ring
  have hTy_eq : (T : ℂ) • y = x + Q (K (Q y)) := eq_add_of_sub_eq heq
  have hTy_norm : T * ‖y‖ ≤ ‖x‖ + L * ‖y‖ := by
    calc T * ‖y‖
        = |T| * ‖y‖ := by rw [abs_of_pos hTpos]
      _ = ‖(T : ℂ)‖ * ‖y‖ := by rw [Complex.norm_real, Real.norm_eq_abs]
      _ = ‖(T : ℂ) • y‖ := (norm_smul _ _).symm
      _ = ‖x + Q (K (Q y))‖ := by rw [hTy_eq]
      _ ≤ ‖x‖ + ‖Q (K (Q y))‖ := norm_add_le _ _
      _ ≤ ‖x‖ + L * ‖y‖ := by gcongr
  have hy_bound : ‖y‖ ≤ ‖x‖ / (T - L) := by
    rw [le_div_iff₀ hTLpos]
    linarith
  refine ⟨hy_bound, ?_⟩
  have hdiff : y - ((1 / T : ℝ) : ℂ) • x = ((1 / T : ℝ) : ℂ) • Q (K (Q y)) := by
    have h1 : ((1 / T : ℝ) : ℂ) • ((T : ℂ) • y - x) = ((1 / T : ℝ) : ℂ) • Q (K (Q y)) := by
      congr 1
      calc (T : ℂ) • y - x = (x + Q (K (Q y))) - x := by rw [hTy_eq]
        _ = Q (K (Q y)) := add_sub_cancel_left _ _
    have h2 : ((1 / T : ℝ) : ℂ) • ((T : ℂ) • y - x) = y - ((1 / T : ℝ) : ℂ) • x := by
      rw [smul_sub, smul_smul]
      have hT_c : ((1 / T : ℝ) : ℂ) * (T : ℂ) = 1 := by
        norm_cast
        exact one_div_mul_cancel hTne
      rw [hT_c, one_smul]
    rw [← h2, h1]
  rw [hdiff, norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos (one_div_pos.mpr hTpos)]
  calc (1 / T) * ‖Q (K (Q y))‖
      ≤ (1 / T) * (L * ‖y‖) := by gcongr
    _ ≤ (1 / T) * (L * (‖x‖ / (T - L))) := by gcongr
    _ = L * ‖x‖ / (T * (T - L)) := by field_simp

end DoubleWeyl
