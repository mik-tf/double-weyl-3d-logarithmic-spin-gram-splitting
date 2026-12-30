import Mathlib

/-!
# Challenge Statements for the 3D Massive Double-Weyl Edge

Compact, human-auditable statement-only boundary (`sorry` placeholders, zero hidden axioms)
checked against the compiled `DoubleWeyl` library via `lean-challenge-check`.
-/

namespace DoubleWeyl

noncomputable def pauliX : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, 1; 1, 0]

noncomputable def pauliY : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, -Complex.I; Complex.I, 0]

noncomputable def pauliZ : Matrix (Fin 2) (Fin 2) ℂ :=
  !![1, 0; 0, -1]

noncomputable def spinField (x y z : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (x : ℂ) • pauliX + (y : ℂ) • pauliY + (Complex.I * (z : ℂ)) • pauliZ

noncomputable def spinGramMatrix
    (n : ℕ) (u X Y Z : Fin n → ℝ) (M d0 : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (d0 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) +
    (1 / (M : ℂ)) •
      ∑ i : Fin n, (u i : ℂ) •
        ((spinField (X i) (Y i) (Z i)).conjTranspose * spinField (X i) (Y i) (Z i))

theorem spin_gram_gap
    (n : ℕ) (u X Y Z : Fin n → ℝ) (M d0 : ℝ) (hM : M ≠ 0) :
    spinGramMatrix n u X Y Z M d0 =
      ((d0 + (∑ i : Fin n, u i * (X i ^ 2 + Y i ^ 2 + Z i ^ 2)) / M : ℝ) : ℂ) •
          (1 : Matrix (Fin 2) (Fin 2) ℂ) -
        ((2 * ((∑ i : Fin n, u i * (Y i * Z i)) / M) : ℝ) : ℂ) • pauliX +
        ((2 * ((∑ i : Fin n, u i * (X i * Z i)) / M) : ℝ) : ℂ) • pauliY ∧
    ∀ t : ℂ,
      Matrix.det (t • (1 : Matrix (Fin 2) (Fin 2) ℂ) - spinGramMatrix n u X Y Z M d0) =
        (t - ((d0 + (∑ i : Fin n, u i * (X i ^ 2 + Y i ^ 2 + Z i ^ 2)) / M : ℝ) : ℂ)) ^ 2 -
          4 * ((((∑ i : Fin n, u i * (X i * Z i)) / M : ℝ) : ℂ) ^ 2 +
               (((∑ i : Fin n, u i * (Y i * Z i)) / M : ℝ) : ℂ) ^ 2) := by
  sorry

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
  sorry

theorem schur_inverse_error
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (Q K : E →L[ℂ] E) (T L : ℝ) (x y : E)
    (hQ : ‖Q‖ ≤ 1) (hK : ‖K‖ ≤ L) (hL : 0 ≤ L) (hLT : L < T)
    (heq : (T : ℂ) • y - Q (K (Q y)) = x) :
    ‖y‖ ≤ ‖x‖ / (T - L) ∧
    ‖y - ((1 / T : ℝ) : ℂ) • x‖ ≤ L * ‖x‖ / (T * (T - L)) := by
  sorry

end DoubleWeyl
