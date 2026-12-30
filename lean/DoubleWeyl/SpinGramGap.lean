import Mathlib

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

lemma spinField_gram (x y z : ℝ) :
    (spinField x y z).conjTranspose * spinField x y z =
      ((x ^ 2 + y ^ 2 + z ^ 2 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
        ((2 * y * z : ℝ) : ℂ) • pauliX +
        ((2 * x * z : ℝ) : ℂ) • pauliY := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [spinField, pauliX, pauliY, pauliZ, Matrix.conjTranspose_apply, Matrix.mul_apply,
      Fin.sum_univ_two, Complex.conj_ofReal] <;>
    ring_nf <;>
    simp [Complex.I_sq] <;>
    ring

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
  dsimp only [spinGramMatrix]
  set S2 : ℝ := ∑ i : Fin n, u i * (X i ^ 2 + Y i ^ 2 + Z i ^ 2)
  set SX : ℝ := ∑ i : Fin n, u i * (X i * Z i)
  set SY : ℝ := ∑ i : Fin n, u i * (Y i * Z i)
  have hM_c : (M : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hM
  have hsum :
      ∑ i : Fin n, (u i : ℂ) •
        ((spinField (X i) (Y i) (Z i)).conjTranspose * spinField (X i) (Y i) (Z i)) =
      (S2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
        ((2 * SY : ℝ) : ℂ) • pauliX + ((2 * SX : ℝ) : ℂ) • pauliY := by
    have h1 :
        ∑ i : Fin n, (u i : ℂ) •
          ((spinField (X i) (Y i) (Z i)).conjTranspose * spinField (X i) (Y i) (Z i)) =
        ∑ i : Fin n,
          (((u i * (X i ^ 2 + Y i ^ 2 + Z i ^ 2) : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
            ((2 * (u i * (Y i * Z i)) : ℝ) : ℂ) • pauliX +
            ((2 * (u i * (X i * Z i)) : ℝ) : ℂ) • pauliY) := by
      refine Finset.sum_congr rfl ?_
      intro i _
      rw [spinField_gram]
      simp only [smul_add, smul_sub, smul_smul]
      congr 1
      · congr 1
        · congr 1; push_cast; ring
        · congr 1; push_cast; ring
      · congr 1; push_cast; ring
    rw [h1]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_smul]
    congr 1
    · congr 1
      · congr 1; simp [S2]
      · congr 1; simp [SY, Finset.mul_sum]
    · congr 1; simp [SX, Finset.mul_sum]
  have hC :
      (d0 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) +
        (1 / (M : ℂ)) •
          ∑ i : Fin n, (u i : ℂ) •
            ((spinField (X i) (Y i) (Z i)).conjTranspose * spinField (X i) (Y i) (Z i)) =
      ((d0 + S2 / M : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
        ((2 * (SY / M) : ℝ) : ℂ) • pauliX + ((2 * (SX / M) : ℝ) : ℂ) • pauliY := by
    rw [hsum]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [pauliX, pauliY] <;>
      field_simp [hM_c]
  refine ⟨hC, ?_⟩
  intro t
  rw [hC, Matrix.det_fin_two]
  simp [pauliX, pauliY]
  ring_nf
  simp [Complex.I_sq]
  ring

end DoubleWeyl
