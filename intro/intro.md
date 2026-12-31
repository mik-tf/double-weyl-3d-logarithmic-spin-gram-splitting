---
title: "Two Weakly Coupled Bound States at a 3D Massive Double-Weyl Edge: Logarithmic Binding and Spin-Gram Splitting"
author: "Michaël Perreault"
description: "A plain-language companion to the proof that a 3D massive double-Weyl Hamiltonian traps exactly two weak-coupling bound states near the upper gap edge with a shared logarithmic rate and an exact second-order spin-Gram splitting."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Two bound states at a massive double-Weyl edge"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In three spatial dimensions, a massive double-Weyl quasiparticle opens an energy gap $(-D, D)$ whose band edge bends quartically along the two transverse directions and quadratically along the third axis, mirroring the quadratic-linear touching of the massless node at $D = 0$. When an arbitrarily weak attractive potential well $U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$ ($U \ge 0$, $U \not\equiv 0$) with finite second spatial moment is added, that anisotropic dispersion reduces three-dimensional momentum integration to an effective two-dimensional radial-axial law, generating an infrared logarithmic divergence inside a two-dimensional spin subspace. Consequently, any such localized well traps exactly two bound states just below $+D$ at weak coupling while leaving $(-D, 0]$ empty, with both levels sharing the same leading exponential binding rate and scalar prefactor, while separated at order $v$ in binding ratio by a symmetry-sensitive spin-Gram invariant (and remaining identically degenerate whenever axial or $z$-reflection symmetry holds). It accompanies the research paper *Two weakly coupled bound states, logarithmic binding rate, and spin-Gram splitting at a three-dimensional massive double-Weyl edge*.

**Keywords.** double-Weyl Hamiltonian, anisotropic dispersion, weak coupling, bound states, spin-Gram splitting, Birman-Schwinger operator.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822497](https://doi.org/10.5281/zenodo.25822497). Preprint. CC BY 4.0.*

# Why two levels emerge in three dimensions {#sec.intro}

In standard three-dimensional Schrödinger quantum mechanics, a sufficiently shallow attractive well traps no bound states at all because the kinetic energy scales quadratically in all three directions, making the momentum-space integral $\int |k|^{-2} dk$ converge near $k = 0$. At a three-dimensional massive double-Weyl edge ($\sqrt{D^2 + q(k)} - D \approx q(k)/(2D)$) formed by pairing two opposite-chirality two-band double-Weyl sectors classified by Fang, Gilbert, Dai, and Bernevig [FGDB12] into a gapped four-component Hamiltonian modeled after Ahn, Mele, and Min [AMM17], the effective dispersion $q(k) = k_\perp^4 + k_z^2$ is quartic transversely and quadratic axially, matching the quadratic-linear touching ($k_\perp^2$ vs. $|k_z|$) when $D = 0$.

Integrating over the transverse polar angle and setting $t = k_\perp^2$ collapses the normalized three-dimensional volume element $dk/(2\pi)^3$ to $dt\,dk_z/(8\pi^2)$. Near $t = k_z = 0$ and slightly below $+D$ (writing $E = D - \varepsilon$ with $\varepsilon > 0$ and spectral parameter $s := D^2 - E^2 > 0$), the integral of $(t^2 + k_z^2 + s)^{-1}$ diverges logarithmically as $\frac{1}{16\pi}\ln((1+s)/s)$, matching an effective two-dimensional plane even in three dimensions. Because the massive four-component Hamiltonian carries two upper-band spin states at $+D$, this logarithmic singularity appears with rank two, forcing exactly two weak-coupling bound states into $(0, D)$ while keeping $(-D, 0]$ empty.

# Shared rate versus second-order spin splitting {#sec.splitting}

Remarkably, writing $M := \int_{\mathbb{R}^3} U(x)\,dx > 0$ for the total potential mass, $A := DM/(8\pi)$ for the logarithmic slope, $\varepsilon_\mp(v) := D - E_\mp(v) > 0$ ($E_- \le E_+$) for the two binding energies, $P$ for the rank-two projection onto the upper-band divergence channels, $Q = I - P$ for the complementary subspace, and $B$ for the compact Birman-Schwinger remainder, let $c_- \le c_+$ denote the ordered eigenvalues of the $2\times 2$ effective spin-Gram matrix $C := P B Q B P$. Both the leading $O(\ln(1/\varepsilon))$ term and the $O(1)$ constant shift $b$ in $v^{-1} = A\ln(1/\varepsilon_\mp) + b + v c_\pm + O(v^2)$ are completely blind to spin because the upper-band Green's function block is proportional to the $2\times 2$ identity matrix in spin space. As a result, $\varepsilon_+(v)/\varepsilon_-(v) \to 1$ as $v \to 0^+$.

Any splitting between the two bound states arises at second order in the Birman-Schwinger perturbation expansion through virtual transitions into the lower bands, governed by $C = P B Q B P$, which produces an $O(v)$ separation in the relative binding ratio $\ln(\varepsilon_-/\varepsilon_+)/v \to (c_+ - c_-)/A$. Evaluating the Pauli-matrix product yields $c_+ - c_- = \frac{4}{M}\sqrt{(\int U X Z)^2 + (\int U Y Z)^2}$, where $X, Y, Z$ measure the transverse quadrupolar and axial dipolar responses of the potential. Figure 1 illustrates the anisotropic band-edge geometry alongside the symmetry-protected doublet and asymmetric splitting curve.

![Anisotropic band-edge dispersion and second-order spin-Gram splitting. Panel (a) compares the transverse branch $E(k_\perp, 0) = \sqrt{D^2 + k_\perp^4}$ (solid blue) with the axial branch $E(0, k_z) = \sqrt{D^2 + k_z^2}$ (dashed red) across the gap $(-D, D)$, showing the two weak-coupling levels $E_-(v) < E_+(v)$ emerging below $+D$. Panel (b) contrasts the exact symmetry-protected weak-coupling doublet under axial or $z$-reflection symmetry ($\varepsilon_-/\varepsilon_+ = 1$, dotted gray) against the $O(v)$ relative binding split produced when a non-vanishing spin-Gram vector is activated (solid blue).](figures/fig1_double_weyl_edge.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots normalized energy E/D against momentum, showing the flatter transverse branch sqrt(D^2+k_perp^4) in solid blue, the steeper axial branch sqrt(D^2+k_z^2) in dashed red, a shaded gap (-D, D), and two green horizontal bound-state levels E_+ and E_- just below +D. Panel (b) plots the relative binding split (eps_-/eps_+ - 1) times 10^3 against coupling v from 0 to 0.45, comparing the flat zero line for axial or z-even potentials against a straight upward-sloping solid blue line for asymmetric potentials.
-->

Whenever the potential is axially symmetric around the $z$-axis or symmetric under $z \mapsto -z$, antiunitary symmetry locks the two levels in exact two-fold degeneracy at weak coupling. Breaking both symmetries does not by itself guarantee a nonzero splitting if $\int U X Z$ and $\int U Y Z$ vanish accidentally, but smooth three-bump asymmetric wells activate the mixed transverse-axial moment and split the two levels cleanly at order $v$.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Barry Simon, whose Birman-Schwinger weak-coupling framework in *The bound state of weakly coupled Schrödinger operators in one and two dimensions* [Sim76], together with Chen Fang, Matthew J. Gilbert, Xi Dai, and B. Andrei Bernevig's classification *Multi-Weyl Topological Semimetals Stabilized by Point Group Symmetry* [FGDB12], led us to the massive double-Weyl spectral analysis on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

Full proofs, Lean 4 formalization, and pure-Python checks appear in the accompanying paper *Two weakly coupled bound states, logarithmic binding rate, and spin-Gram splitting at a three-dimensional massive double-Weyl edge*.

# References {#sec.refs .unnumbered}

- [AMM17] S. Ahn, E. J. Mele, and H. Min, *Optical conductivity of multi-Weyl semimetals*, Phys. Rev. B **95**, 161112 (2017), doi:10.1103/PhysRevB.95.161112, arXiv:1609.08566.
- [FGDB12] C. Fang, M. J. Gilbert, X. Dai, and B. A. Bernevig, *Multi-Weyl Topological Semimetals Stabilized by Point Group Symmetry*, Phys. Rev. Lett. **108**, 266802 (2012), doi:10.1103/PhysRevLett.108.266802.
- [Sim76] B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Phys. **97**, 279-288 (1976), doi:10.1016/0003-4916(76)90038-5.
