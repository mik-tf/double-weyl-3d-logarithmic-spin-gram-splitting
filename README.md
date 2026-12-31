# Two weakly coupled bound states, logarithmic binding rate, and spin-Gram splitting at a three-dimensional massive double-Weyl edge

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822497.svg)](https://doi.org/10.5281/zenodo.25822497)

Target repository (prerelease): https://github.com/mik-tf/double-weyl-3d-logarithmic-spin-gram-splitting

A rigorous spectral proof of an unconditional two-state weak-coupling bound-state count, shared logarithmic binding rate and scalar constant, and exact second-order spin-Gram splitting formula for the three-dimensional four-component massive double-Weyl Hamiltonian $H(v) = (\partial_x^2 - \partial_y^2)\tau_x\sigma_x + 2\partial_x\partial_y\tau_x\sigma_y + (-i\partial_z)\tau_x\sigma_z + D\tau_z - v U(x,y,z) I_4$ ($D > 0$, $v > 0$, $I_4$ the $4\times 4$ identity), supported by pure-Python numerical verification and Lean 4 formalization of the three core algebraic and conditional resolvent bounds.

## Main results

- **Unconditional two-state weak-coupling count (Theorem 1.1):** For every real, nonnegative, nonzero potential $U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$ with finite second spatial moment $\int_{\mathbb{R}^3} |x|^2 U(x)\,dx < \infty$, $H(v)$ has no eigenvalues in $(-D, 0]$ and possesses exactly two bound-state eigenvalues $E_-(v) \le E_+(v)$ (counted with multiplicity) inside $(0, D)$ near $+D$ for all sufficiently small $v > 0$, while every higher index has a uniform positive exclusion threshold.
- **Common logarithmic rate and scalar constant (Theorem 1.2):** With $M = \int_{\mathbb{R}^3} U(x)\,dx > 0$, $A = DM/(8\pi)$, and $\varepsilon_\mp(v) = D - E_\mp(v) > 0$ ($\varepsilon_+ \le \varepsilon_-$), both levels share the identical leading coefficient $A$ and common scalar constant $b$:
  $$v^{-1} = A\ln(1/\varepsilon_\mp(v)) + b + v c_\pm + O(v^2), \qquad \lim_{v \to 0^+} \frac{\varepsilon_+(v)}{\varepsilon_-(v)} = 1, \qquad \lim_{v \to 0^+} \frac{1}{v}\ln\frac{\varepsilon_-(v)}{\varepsilon_+(v)} = \frac{c_+ - c_-}{A}.$$
- **Exact spin-Gram splitting and symmetry protection (Theorem 1.3):** With $X, Y, Z \in L^\infty(\mathbb{R}^3) + L^2(\mathbb{R}^3)$ the real outputs on $U$ of $(k_x^2 - k_y^2)/q$, $2 k_x k_y / q$, and $(-i k_z)/q$ ($q = k_\perp^4 + k_z^2$),
  $$c_+ - c_- = \frac{4}{M}\sqrt{\left(\int_{\mathbb{R}^3} U X Z\,dx\right)^2 + \left(\int_{\mathbb{R}^3} U Y Z\,dx\right)^2}.$$
  Axial symmetry around the $z$-axis or $z$-reflection enforces exact two-fold degeneracy at weak coupling, whereas smooth three-bump asymmetric wells achieve strictly nonzero splitting and two simple distinct levels for all sufficiently small $v > 0$.

## Contents

- `double-weyl-3d-logarithmic-spin-gram-splitting.pdf` and `paper.md`: the research paper.
- `intro/`: a plain-language companion introduction (`intro.md`, `intro.pdf`) and figure (`intro/figures/make_intro_figure.py`).
- `figures/`: the manuscript figures (`figures/fig1_spectrum_splitting.pdf`, `figures/fig2_spin_gram_splitting.pdf`) and `figures/make_figures.py`.
- `lean/`: Lean 4 formalization (`lean/DoubleWeyl.lean`, `lean/DoubleWeyl/SpinGramGap.lean`, `lean/DoubleWeyl/RankTwoCompression.lean`, `lean/DoubleWeyl/SchurInverseError.lean`, `lean/AxiomsCheck.lean`, and `lean/Challenge.lean`).
- `code/`: pure-Python verification suite (`code/verify_double_weyl.py`, `code/run_all.py`) using `numpy` and `mpmath`.
- `results/`: verification logs (`results/verify_double_weyl.txt`, `results/boundary_scan.txt`, `results/lean_verify.txt`) and `results/SHA256SUMS`.
- `PROVENANCE.md`: timeline, authorship, and verification record.

Archive URL: https://github.com/mik-tf/double-weyl-3d-logarithmic-spin-gram-splitting

## Verification

On Linux with Python 3 (`numpy` and `mpmath`):

```bash
OMP_NUM_THREADS=1 nice -n 19 python3 code/run_all.py
```

For the Lean 4 formalization (Lean 4.36.0 and Mathlib v4.36.0):

```bash
cd lean && lake build && lake env lean AxiomsCheck.lean
```

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code and Lean 4 formalization are under the MIT license (`LICENSE`).
