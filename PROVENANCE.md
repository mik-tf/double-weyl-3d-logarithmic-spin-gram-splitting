# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `3e2e348787` | Initial manuscript (`paper.md`), companion introduction (`intro/intro.md`), publication figures (`figures/fig1_spectrum_splitting.pdf`, `figures/fig2_spin_gram_splitting.pdf`, `intro/figures/fig1_double_weyl_edge.pdf`), pure-Python verification (`code/verify_double_weyl.py`, `code/run_all.py`), Lean 4 formalization (`lean/DoubleWeyl.lean`, `lean/Challenge.lean`), and boundary scan (`results/boundary_scan.txt`). |
| 2026-12-30 | `8a98c3bda5` | Round 2 mathematical and editorial revisions addressing all Round 1 cross-family referee findings: corrected reversed energy-to-coefficient ordering ($E_- \le E_+$ paired with $c_+ \ge c_-$), corrected field space $X, Y, Z \in L^\infty + L^2$ with $\sqrt{U} X, \sqrt{U} Y, \sqrt{U} Z \in L^2$, replaced three-bump non-vacuity with homogeneous cubic $w_0 w_1 w_2$ polarization and regularized convergent kernel $X_{\mathrm{ker}}$, scoped symmetry-protected degeneracy to the weak-coupling doublet, proved two-sided bracket $A L - L_B \le T \le A L + L_B$ and Schur monotonicity root assignment, added relative compactness of $U(H_0 - i)^{-1}$, and aligned numerical labels, `results/boundary_scan.txt`, and `intro/intro.md`. |
| 2026-12-30 | `56ff395e43` | Resolved Round 2 referee findings: replaced $\operatorname{ran} P \subset W L^2$ in Schur monotonicity with direct contradiction ($T w = Q K(E)(u+w)$), narrowed extended Kramers symmetry interval to $0 < v < \min\{v_{3,c}, \mu_1(K(0))^{-1}\}$, fixed Gaussian quadrature integrand (`-d phi / tan(phi)`) and $[1, \infty)$ outer integration with independent unsubtracted direct check ($b_{\mathrm{diag}} = -0.172240150328$), relabeled Figure 1 panel (b) to `Numerical 2-state window` and intro Figure 1 panel (a) to `Anisotropic massive edge`, updated Zulip archive summary and news coverage scope for OpenAlex HTTP 429, and scoped README and manifest Lean claims. |
| 2026-12-30 | `2243c68a32` | Tightened outer tail cutoff (`eps < 1e-14`) in `code/verify_double_weyl.py`, updated `results/verify_double_weyl.txt` and `results/SHA256SUMS`; received Round 4 ChatGPT referee `ACCEPT` and `Priority verdict: CLEAR`. |
| 2026-12-30 | `ef2e6f1e5f` | Applied Round 5 MT-45 writing, figure craft, opacity (`alpha <= 0.22`), legend spacing, Hermite A/B distinction, and `intro/intro.md` improvements across manuscripts and figures. |
| 2026-12-30 | `f4939c3fc0` | Distinguished Asymmetric Hermite A vs. Asymmetric Hermite B in Table 2 and defined $P, B, Q$ before $C$ in `intro/intro.md`; received Round 6 `MT-45: PASS` (9/9 items), `Verdict: ACCEPT`, `Priority verdict: CLEAR`, and `CONVERGING: yes`. |

## Authorship

- Idea and mathematical direction: Michaël Perreault, ORCID 0009-0003-0017-7658 (with consent of all named authors).
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, and `Qwen (Alibaba)`), checked by an independent cross-family referee.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Domain and relative compactness of $U(H_0 - i)^{-1}$ (Section 1.1) | new (uses cited Weyl theorem) | Unbounded 4x4 Fourier multiplier domain and Hilbert-Schmidt frequency-cutoff limit beyond current Mathlib scope | ChatGPT (OpenAI) |
| Weighted field membership $X,Y,Z \in L^\infty + L^2$ and $W X, W Y, W Z \in L^2$ (Section 1.1) | new | Fourier $L^1 + L^2$ split and Plancherel bound on $\mathbb{R}^3$ beyond current Mathlib scope | ChatGPT (OpenAI) |
| Lemma 2.1 (Birman-Schwinger compactness, monotonicity, and negative half-gap exclusion) | new | Unbounded 4x4 resolvent derivative and operator compactness beyond current Mathlib scope | ChatGPT (OpenAI) |
| Lemma 2.2 (Anisotropic 3D infrared integral $(16\pi)^{-1}\ln((1+s)/s)$ and $O(s^{1/4})$ norm convergence) | new | Weighted Hilbert-Schmidt shell estimate under finite second spatial moment beyond current Mathlib scope; integral verified to 50 digits in `mpmath` | ChatGPT (OpenAI) |
| Theorem 1.1 (Unconditional two-state weak-coupling count and higher thresholds) | new (uses cited min-max) | Assembly combining Lemma 2.1, Lemma 2.2, and Courant-Fischer min-max (algebraic rank-2 compression core formalized in `DoubleWeyl.rank_two_compression`) | ChatGPT (OpenAI) |
| Theorem 1.2 (Common logarithmic rate $A$, scalar constant $b$, and Schur monotonicity root assignment) | new | Infinite-dimensional Schur-complement asymptotics, two-sided bracket $A L \pm L_B$, and variational monotonicity (conditional solution bound formalized in `DoubleWeyl.schur_inverse_error`) | ChatGPT (OpenAI) |
| Theorem 1.3 (Exact spin-Gram splitting, weak-coupling symmetry protection, and $w_0 w_1 w_2$ cubic polarization) | new | Continuous 3D Fourier-transform Gram integration, antiunitary operators $\mathcal{T}_z$ and $\Theta_{\mathrm{ax}}$, and separated-center kernel limit (discrete Pauli-Gram identity formalized in `DoubleWeyl.spin_gram_gap`) | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

Priority auditor model family: ChatGPT (OpenAI)
Verdict: CLEAR (subject to accessible primary texts and secondary reconstruction of paywalled classics)
Date: 2026-12-30

Independent opposite-family priority audit explicitly checked proof bodies and intermediate estimates of adjacent literature (not merely title/abstract keyword searches):
1. Fang, Gilbert, Dai, and Bernevig (PRL 108, 266802, 2012; arXiv:1111.7309), Huang et al. (PNAS 113, 1180, 2016; arXiv:1503.05868), and Ahn, Mele, and Min (PRB 95, 161112, 2017; arXiv:1609.08566): checked supplementary rotation constraints, Berry-flux merging, and optical conductivity velocity matrix elements plus neighboring gapped phases; none treats attractive-well bound states or weak-coupling asymptotics.
2. Kovařík, Vugalter, and Weidl (arXiv:math-ph/0612070, 2006), Hoang, Hundertmark, Richter, and Vugalter (arXiv:1610.09891, 2016), Behrndt, Siegl, and Weber (arXiv:2604.19284, 2026), and Aldunate, González-Brantes, and Van Den Bosch (arXiv:2510.21947, 2025): checked radial modified Bessel kernel decompositions, kinetic-integrability cutoffs, and 1D/2D scalar and Dirac weak-coupling expansions; none counts a four-component 3D massive double-Weyl edge or derives its common scalar constant and second-order spin-Gram splitting.
3. Simon (Ann. Phys. 97, 279, 1976) and Klaus (Ann. Phys. 108, 288, 1977): checked bibliographic records, accessible abstracts, and the secondary Birman-Schwinger reconstruction in Behrndt, Siegl, and Weber (arXiv:2604.19284, eqs. (3.5)-(3.8)); original publisher full-text PDFs were inaccessible behind paywalls/access controls.
