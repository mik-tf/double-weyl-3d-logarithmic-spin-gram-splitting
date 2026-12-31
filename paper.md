---
title: "Two weakly coupled bound states, logarithmic binding rate, and spin-Gram splitting at a three-dimensional massive double-Weyl edge"
author: "Michaël Perreault"
description: "For the 3D four-component massive double-Weyl Hamiltonian with a localized nonnegative potential, we prove an unconditional weak-coupling count of two bound states near the upper gap edge, a shared logarithmic binding rate and scalar constant, and an exact second-order spin-Gram splitting formula with Lean 4 formalization."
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
header_title: "Massive 3D double-Weyl edge"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We study weak-coupling bound states of the three-dimensional four-component massive double-Weyl Hamiltonian $H(v) = H_0 - v U(x,y,z) I_4$, where $H_0 = (\partial_x^2 - \partial_y^2)\tau_x\sigma_x + 2\partial_x\partial_y\tau_x\sigma_y + (-i\partial_z)\tau_x\sigma_z + D\tau_z$, $I_4$ is the $4\times 4$ identity matrix, $D > 0$, and $U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$ is real, nonnegative, nonzero, and has finite second spatial moment. Using the Birman-Schwinger operator $K(E) = \sqrt{U}(H_0 - E)^{-1}\sqrt{U}$ and an anisotropic three-dimensional infrared decomposition near $E = D - \varepsilon$ ($\varepsilon > 0$) separating a rank-two logarithmic singularity $A\ln(1/\varepsilon) P$ ($A = DM/(8\pi)$, $M = \int U$) from a compact remainder $B(E) \to B$ in operator norm, we prove three results. First, for all sufficiently small $v > 0$, $(-D, 0]$ is eigenvalue-free and $(0, D)$ contains exactly two bound-state eigenvalues $E_-(v) \le E_+(v)$ (counted with multiplicity) near $+D$, while every higher index has a uniform positive exclusion threshold. Second, the binding energies $\varepsilon_\mp(v) = D - E_\mp(v) > 0$ ($\varepsilon_+ \le \varepsilon_-$) share the identical leading rate $A$ and common scalar constant $b$: $v^{-1} = A\ln(1/\varepsilon_\mp) + b + v c_\pm + O(v^2)$, so $\varepsilon_+(v)/\varepsilon_-(v) \to 1$. Third, Schur elimination yields $c_+ - c_- = (4/M)((\int U X Z)^2 + (\int U Y Z)^2)^{1/2}$, where $X, Y, Z \in L^\infty(\mathbb{R}^3) + L^2(\mathbb{R}^3)$ are the real outputs on $U$ of $(k_x^2 - k_y^2)/q$, $2 k_x k_y / q$, and $(-i k_z)/q$ ($q = k_\perp^4 + k_z^2$). Axial or $z$-reflection symmetry enforces exact two-fold degeneracy at weak coupling, whereas smooth three-bump asymmetric wells achieve nonzero splitting. Core matrix-factorization, rank-two compression, and conditional Schur bounds are formalized in Lean 4 without `sorry`, alongside pure-Python verification.

**Keywords.** double-Weyl Hamiltonian, anisotropic dispersion, weak coupling, Birman-Schwinger operator, spin-Gram splitting, Lean 4.

**MSC 2020.** 81Q10, 35P15, 47A55.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822497](https://doi.org/10.5281/zenodo.25822497). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

Three-dimensional double-Weyl semimetals host quadratic band touching along two transverse momentum directions paired with linear dispersion along the symmetry axis, as classified by Fang, Gilbert, Dai, and Bernevig [FGDB12] and identified in $\mathrm{SrSi}_2$ by Huang et al. [Hua16], with anisotropic optical responses and neighboring gapped phases analyzed by Ahn, Mele, and Min [AMM17]. To open a spectral gap $(-D, D)$ of size $2D > 0$, one pairs two opposite-chirality Weyl sectors into a four-component massive Hamiltonian on $L^2(\mathbb{R}^3; \mathbb{C}^4)$:
$$H_0 = (\partial_x^2 - \partial_y^2)\tau_x\sigma_x + 2\partial_x\partial_y\tau_x\sigma_y + (-i\partial_z)\tau_x\sigma_z + D\tau_z,$$
where $\tau_x, \tau_z$ and $\sigma_x, \sigma_y, \sigma_z$ denote commuting sets of Pauli matrices acting on orbital and spin spaces, respectively. In momentum space, $H_0$ becomes the $4\times 4$ matrix multiplier
$$\hat{H}_0(k) = -(k_x^2 - k_y^2)\tau_x\sigma_x - 2 k_x k_y \tau_x\sigma_y + k_z \tau_x\sigma_z + D\tau_z,$$
satisfying $\hat{H}_0(k)^2 = (q(k) + D^2) I_4$ with $q(k) = k_\perp^4 + k_z^2$ and $k_\perp^2 = k_x^2 + k_y^2$, so its eigenvalues are $\pm\sqrt{q(k) + D^2}$. Thus $H_0$ is self-adjoint on
$$\mathcal{D}(H_0) = \bigl\{f \in L^2(\mathbb{R}^3; \mathbb{C}^4) : k_\perp^2 \hat{f} \in L^2(\mathbb{R}^3; \mathbb{C}^4),\; k_z \hat{f} \in L^2(\mathbb{R}^3; \mathbb{C}^4)\bigr\}$$
with purely essential spectrum $\sigma(H_0) = \sigma_{\mathrm{ess}}(H_0) = (-\infty, -D] \cup [D, \infty)$.

Adding a weak attractive scalar potential $-v U(x,y,z) I_4$ ($v > 0$) raises a sharp spectral question: how many bound states emerge inside $(-D, D)$ as $v \to 0^+$, and what asymptotic law governs their binding energies? Classical weak-coupling theory for isotropic Schrödinger operators, initiated by Simon [Sim76] and refined in one dimension by Klaus [Kla77], links the critical dimension to momentum-space integrability of $q(k)^{-1}$; see also Kovařík, Vugalter, and Weidl [KVW06] for planar logarithmic estimates, Hoang, Hundertmark, Richter, and Vugalter [HHRV16] for general scalar kinetic integrability, Behrndt, Siegl, and Weber [BSW26] for revisited two-dimensional weak-coupling decompositions, and Aldunate, González-Brantes, and Van Den Bosch [AGV25] for one-dimensional massive Dirac weak-coupling asymptotics. A literature search conducted on 2026-12-30 across arXiv, Crossref, Zenodo, GitHub, Hexagon, the static Lean Zulip archive through 2026-10-25, and the cited multi-Weyl and weak-coupling articles (with OpenAlex, Google Scholar, MathSciNet, zbMATH, full-text OCR of original paywalled Simon [Sim76] and Klaus [Kla77] publisher PDFs, and live Lean Zulip messages after 2026-10-25 not completely covered) found no prior proof of the two-state count, common scalar constant, or second-order spin-Gram splitting formula for $H(v)$. For our three-dimensional double-Weyl edge, cylindrical coordinates $dk = \pi\,d(k_\perp^2)\,dk_z$ reduce the effective dispersion $q(k) = (k_\perp^2)^2 + k_z^2$ to a half-disk radial integral in two effective variables, creating a logarithmic infrared divergence $\int_{q<1}(q+s)^{-1}dk/(2\pi)^3 = \frac{1}{16\pi}\ln((1+s)/s)$ inside a rank-two spinor subspace.

## Main results {#sec.results}

Throughout the paper we fix $D > 0$ and assume $U : \mathbb{R}^3 \to \mathbb{R}$ satisfies
$$U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3), \qquad U \ge 0, \qquad M := \int_{\mathbb{R}^3} U(x)\,dx > 0, \qquad \int_{\mathbb{R}^3} |x|^2 U(x)\,dx < \infty.$$
For $v > 0$, $H(v) := H_0 - v U I_4$ is self-adjoint on $\mathcal{D}(H_0)$ by bounded perturbation. Moreover, $U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3) \subset L^2(\mathbb{R}^3)$ ensures that $U (H_0 - i)^{-1}$ is compact: for any $R > 0$, $U \mathbf{1}_{q<R}(p)$ is Hilbert-Schmidt since $U \in L^2(\mathbb{R}^3)$ and $\mathbf{1}_{q<R} \in L^2(\mathbb{R}^3)$, while $\|(q(k) + D^2 + 1)^{-1/2}\mathbf{1}_{q\ge R}\|_\infty = (R + D^2 + 1)^{-1/2} \to 0$ as $R \to \infty$, so $U(H_0 - i)^{-1}$ is a norm limit of Hilbert-Schmidt operators. Hence $\sigma_{\mathrm{ess}}(H(v)) = (-\infty, -D] \cup [D, \infty)$ by Weyl's essential spectrum theorem [RS78].

We define the real nonlocal fields $X, Y, Z$ on $\mathbb{R}^3$ via inverse Fourier transformation (using $\hat{f}(k) = \int_{\mathbb{R}^3} f(x) e^{-i k\cdot x}\,dx$):
$$X(x) := \mathcal{F}^{-1}\!\left(\frac{k_x^2 - k_y^2}{q(k)} \hat{U}(k)\right)(x), \quad Y(x) := \mathcal{F}^{-1}\!\left(\frac{2 k_x k_y}{q(k)} \hat{U}(k)\right)(x), \quad Z(x) := \mathcal{F}^{-1}\!\left(\frac{-i k_z}{q(k)} \hat{U}(k)\right)(x).$$
Notice that $X, Y, Z$ are real-valued because replacing $k \mapsto -k$ conjugates each multiplier times $\hat{U}(k)$. Splitting each multiplier at $q(k) = 1$, the infrared part $q < 1$ lies in $L^1(\mathbb{R}^3)$ (since $|\hat{U}| \le M$ and $\int_{q<1}(1 + |k_z|/q)\,dk < \infty$ in polar coordinates $\rho = \sqrt{q}$), giving a bounded continuous spatial part in $L^\infty(\mathbb{R}^3)$, while the ultraviolet part $q \ge 1$ lies in $L^2(\mathbb{R}^3)$ (since $q^{-1} \mathbf{1}_{q\ge 1}$ is bounded and $\hat{U} \in L^2(\mathbb{R}^3)$). Consequently,
$$X, Y, Z \in L^\infty(\mathbb{R}^3) + L^2(\mathbb{R}^3), \qquad \sqrt{U} X,\; \sqrt{U} Y,\; \sqrt{U} Z \in L^2(\mathbb{R}^3),$$
and $U X Z, U Y Z \in L^1(\mathbb{R}^3)$ since $U = (\sqrt{U})^2$. Our three main theorems establish the unconditional two-state count, the common logarithmic constant, and the exact second-order splitting.

````{=latex}
\begin{theorem}[Unconditional two-state weak-coupling count]
\label{thm.count}
````
Under the standing hypotheses on $D$ and $U$, there exists $v_0 > 0$ such that for every $v \in (0, v_0)$:

(1) $H(v)$ has no eigenvalues in $(-D, 0]$;

(2) $H(v)$ has exactly two eigenvalues $E_-(v) \le E_+(v)$ (counted with multiplicity) in $(0, D)$, both approaching $+D$ as $v \to 0^+$.

Moreover, defining the upper-edge entry thresholds $v_{n,c} := (\lim_{E\uparrow D} \mu_n(K(E)))^{-1}$ (with $1/\infty := 0$), we have $v_{1,c} = v_{2,c} = 0$, whereas every higher index $n \ge 3$ satisfies $v_{n,c} \ge L_B^{-1} > 0$, with the $n$-th positive eigenvalue branch entering $(0, D)$ from $+D$ across $v_{n,c} < v < \mu_n(K(0))^{-1} < \infty$.
````{=latex}
\end{theorem}
````

<!-- statement
id: thm.count
label: PROVED
-->

The next theorem shows that both weak-coupling levels share the same leading logarithmic slope $A$ and the same $O(1)$ scalar shift $b$, so their binding-energy ratio tends to $1$ and any splitting is strictly second-order in $v$ with reversed eigenvalue assignment relative to the energy ordering $E_-(v) \le E_+(v)$.

````{=latex}
\begin{theorem}[Common logarithmic rate, scalar constant, and ordered asymptotics]
\label{thm.asymptotics}
````
Set $A := \frac{DM}{8\pi} > 0$ and $\varepsilon_j(v) := D - E_j(v) > 0$ for $j \in \{-, +\}$, so $\varepsilon_+(v) \le \varepsilon_-(v)$. There exist a scalar real constant $b \in \mathbb{R}$ independent of $j$ and ordered eigenvalues $c_- \le c_+$ of a $2\times 2$ Hermitian spin-Gram matrix $C$ such that as $v \to 0^+$,
$$\frac{1}{v} = A\ln\frac{1}{\varepsilon_-(v)} + b + v c_+ + O(v^2), \qquad \frac{1}{v} = A\ln\frac{1}{\varepsilon_+(v)} + b + v c_- + O(v^2),$$
and equivalently
$$\varepsilon_-(v) = \exp\!\left(-\frac{1}{A v} + \frac{b}{A} + \frac{c_+}{A} v + O(v^2)\right), \quad \varepsilon_+(v) = \exp\!\left(-\frac{1}{A v} + \frac{b}{A} + \frac{c_-}{A} v + O(v^2)\right).$$
Consequently,
$$\lim_{v \to 0^+} \frac{\varepsilon_+(v)}{\varepsilon_-(v)} = 1, \qquad \lim_{v \to 0^+} \frac{1}{v}\ln\frac{\varepsilon_-(v)}{\varepsilon_+(v)} = \frac{c_+ - c_-}{A} \ge 0.$$
````{=latex}
\end{theorem}
````

<!-- statement
id: thm.asymptotics
label: PROVED
-->

Theorem \ref{thm.splitting} evaluates $c_+ - c_-$ explicitly in terms of $X, Y, Z$, establishes symmetry-protected degeneracy in the weak-coupling doublet, and demonstrates non-vacuity of splitting.

````{=latex}
\begin{theorem}[Exact spin-Gram splitting and symmetry protection]
\label{thm.splitting}
````
The second-order splitting coefficient is
$$c_+ - c_- = \frac{4}{M}\sqrt{\left(\int_{\mathbb{R}^3} U(x) X(x) Z(x)\,dx\right)^2 + \left(\int_{\mathbb{R}^3} U(x) Y(x) Z(x)\,dx\right)^2}.$$
In particular:

(1) If $U$ is axisymmetric around the $z$-axis or $z$-even ($U(x,y,-z) = U(x,y,z)$), then $c_+ = c_-$ and the weak-coupling bound-state doublet is exactly doubly degenerate ($E_-(v) = E_+(v)$) for all $v \in (0, v_0)$ (and throughout $0 < v < \min\{v_{3,c}, \mu_1(K(0))^{-1}\}$ for $z$-even potentials, where monotonicity from $E = 0$ keeps $(-D, 0]$ empty and ensures two crossings in $(0, D)$ before any $n \ge 3$ branch enters, so Kramers symmetry enforces even multiplicity).

(2) If $\int_{\mathbb{R}^3} U X Z\,dx \ne 0$ or $\int_{\mathbb{R}^3} U Y Z\,dx \ne 0$, then $c_+ > c_-$ and both weak-coupling bound states are simple and strictly distinct ($E_-(v) < E_+(v)$) for all sufficiently small $v > 0$. This non-vanishing condition holds explicitly for smooth three-bump asymmetric potentials.
````{=latex}
\end{theorem}
````

<!-- statement
id: thm.splitting
label: PROVED
-->

# Spectral Setup and Anisotropic Infrared Decomposition {#sec.infrared}

We write $W := \sqrt{U} \in L^2(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$. For any $E \in (-D, D)$, the free resolvent $(H_0 - E)^{-1}$ is bounded on $L^2(\mathbb{R}^3; \mathbb{C}^4)$ with Fourier multiplier
$$R_0(k; E) = \frac{\hat{H}_0(k) + E}{q(k) + s}, \qquad q(k) := k_\perp^4 + k_z^2, \qquad s := D^2 - E^2 > 0.$$
Working in the $\tau_z$ block decomposition $\mathbb{C}^4 = \mathbb{C}^2_{\tau=+} \oplus \mathbb{C}^2_{\tau=-}$, we have
$$\hat{H}_0(k) + E = \begin{pmatrix} (D+E)I_2 & S(k) \\ S(k) & (-D+E)I_2 \end{pmatrix}, \qquad S(k) := -(k_x^2 - k_y^2)\sigma_x - 2 k_x k_y \sigma_y + k_z \sigma_z.$$
Because $U \in L^1(\mathbb{R}^3) \cap L^\infty(\mathbb{R}^3)$, we decompose $R_0(k; E)$ into a compactly supported infrared piece and a decaying ultraviolet tail to verify compactness of $K(E) := W (H_0 - E)^{-1} W$.

````{=latex}
\begin{lemma}[Birman-Schwinger operator and lower half-gap exclusion]
\label{lem.bs}
````
For every $E \in (-D, D)$, $K(E) = W(H_0 - E)^{-1} W$ is bounded, self-adjoint, and compact on $L^2(\mathbb{R}^3; \mathbb{C}^4)$, with $E \in \sigma_p(H(v))$ of multiplicity $m$ if and only if $v^{-1} \in \sigma_p(K(E))$ of multiplicity $m$. Moreover, $E \mapsto K(E)$ is norm-continuous and strictly increasing in the quadratic-form sense on $(-D, D)$: for any $f \in L^2(\mathbb{R}^3; \mathbb{C}^4)$ with $W f \ne 0$,
$$\frac{d}{dE}\langle f, K(E) f\rangle = \|(H_0 - E)^{-1} W f\|_{L^2}^2 > 0.$$
In particular, $K(E) \le K(0)$ for all $E \in (-D, 0]$, so $(-D, 0]$ contains no eigenvalues of $H(v)$ whenever $0 < v < \|K(0)\|^{-1}$.
````{=latex}
\end{lemma}
````

<!-- statement
id: lem.bs
label: PROVED
-->

````{=latex}
\begin{proof}
````
Since $W \in L^\infty(\mathbb{R}^3)$ and $U \in L^1(\mathbb{R}^3)$ (so $W \in L^2(\mathbb{R}^3)$), write $\chi_R := \mathbf{1}_{q<R}(p)$ for $R > 0$ and split $K(E) = W\chi_R (H_0 - E)^{-1}\chi_R W + W(I - \chi_R)(H_0 - E)^{-1}(I - \chi_R)W$ (since $\chi_R$ commutes with $R_0(k;E)$). On $q < R$, $W \chi_R$ is Hilbert-Schmidt because $W \in L^2(\mathbb{R}^3)$ and $\mathbf{1}_{q<R} \in L^2(\mathbb{R}^3)$, so $(W\chi_R) R_0(k; E) (\chi_R W)$ is trace-class (hence compact). On $q \ge R$, $\|\hat{H}_0(k) + E\| \le \sqrt{q(k) + D^2} + |E|$ gives $\|R_0(k; E)\| \le (\sqrt{q + D^2} + |E|)/(q + s) \to 0$ uniformly as $q \to \infty$. Therefore $\|(I - \chi_R)(H_0 - E)^{-1}\| \to 0$ in operator norm as $R \to \infty$, exhibiting $K(E)$ as a norm limit of compact operators.

For the Birman-Schwinger equivalence, if $(H_0 - v U)\psi = E\psi$ with $\psi \in \mathcal{D}(H_0) \setminus \{0\}$, set $\phi = W\psi \in L^2$. Then $\psi = v (H_0 - E)^{-1} W \phi$, so $\phi = v K(E)\phi$ and $\phi \ne 0$. Conversely, if $K(E)\phi = v^{-1}\phi$ with $\phi \ne 0$, put $\psi := v (H_0 - E)^{-1} W\phi \in \mathcal{D}(H_0)$; then $W\psi = v K(E)\phi = \phi \ne 0$, so $(H_0 - E)\psi = v W\phi = v U\psi$, and the map $\psi \mapsto W\psi$ is a linear bijection between the respective eigenspaces.

For the derivative, the first resolvent identity $(H_0 - E')^{-1} - (H_0 - E)^{-1} = (E' - E)(H_0 - E')^{-1}(H_0 - E)^{-1}$ yields $\partial_E K(E) = W(H_0 - E)^{-2} W$, which is positive semidefinite with $\langle f, \partial_E K(E) f\rangle = \|(H_0 - E)^{-1} W f\|^2 > 0$ whenever $W f \ne 0$. Consequently $K(E) \le K(0)$ for $E \in (-D, 0]$. Since $\|K(0)\| < \infty$, $v^{-1} > \|K(0)\|$ excludes $v^{-1} \in \sigma(K(E))$ on $(-D, 0]$.
````{=latex}
\end{proof}
````

We now isolate the infrared singularity of $K(E)$ as $E \to D^-$, where $\varepsilon = D - E \to 0^+$ and $s = D^2 - E^2 = \varepsilon(2D - \varepsilon) \to 0^+$. Let $e_1 = (1,0,0,0)^T$ and $e_2 = (0,1,0,0)^T$ be the constant spinors spanning the $\tau = +1$ subspace, and define the two orthonormal vectors in $L^2(\mathbb{R}^3; \mathbb{C}^4)$:
$$g_1(x) := \frac{W(x)}{\sqrt{M}} e_1, \qquad g_2(x) := \frac{W(x)}{\sqrt{M}} e_2, \qquad P := |g_1\rangle\langle g_1| + |g_2\rangle\langle g_2|, \qquad Q := I - P.$$
Note that $P$ is a rank-two orthogonal projection supported strictly in the $\tau = +1$ block.

````{=latex}
\begin{lemma}[Anisotropic 3D infrared integral and norm convergence]
\label{lem.infrared}
````
For every $s > 0$,
$$\int_{q(k) < 1} \frac{1}{q(k) + s}\,\frac{dk}{(2\pi)^3} = \frac{1}{16\pi}\ln\frac{1+s}{s}.$$
Setting $L := \ln(1/\varepsilon)$ and $A := \frac{DM}{8\pi}$, the remainder $B(E) := K(E) - A L P$ converges in operator norm as $E \to D^-$ to a compact self-adjoint operator $B$ satisfying
$$\|B(E) - B\| = O(s^{1/4}) = O(\varepsilon^{1/4}).$$
````{=latex}
\end{lemma}
````

<!-- statement
id: lem.infrared
label: PROVED
-->

````{=latex}
\begin{proof}
````
Integrating the azimuthal angle in the $(k_x, k_y)$-plane and substituting $t = k_\perp^2 \ge 0$ gives $dk = 2\pi k_\perp\,dk_\perp\,dk_z = \pi\,dt\,dk_z$, so $dk/(2\pi)^3 = dt\,dk_z / (8\pi^2)$. Passing to polar coordinates $t = \rho\cos\theta$, $k_z = \rho\sin\theta$ over the half-disk $\rho \in (0, 1)$, $\theta \in (-\pi/2, \pi/2)$ yields $q = \rho^2$ and
$$\int_{q < 1} \frac{1}{q + s}\,\frac{dk}{(2\pi)^3} = \frac{1}{8\pi^2}\int_{-\pi/2}^{\pi/2} d\theta \int_0^1 \frac{\rho\,d\rho}{\rho^2 + s} = \frac{1}{16\pi}\ln\frac{1+s}{s}.$$
Decompose $K(E) = K_{\mathrm{in}}(E) + K_{\mathrm{out}}(E)$ according to $q(k) < 1$ and $q(k) \ge 1$. On $q \ge 1$, the multipliers $(D+E)/(q+s)$, $S(k)/(q+s)$, and $(-D+E)/(q+s)$ converge uniformly to their $E = D$ limits with difference $O(s)$: indeed, $|(q+s)^{-1} - q^{-1}| = s/(q(q+s)) \le s$ and $|-D+E| = O(s)$, while the off-diagonal quotient satisfies $\|S(k)\|/q = q^{-1/2} \le 1$ on $q \ge 1$ and decays as $q \to \infty$, so $K_{\mathrm{out}}(E) \to K_{\mathrm{out}}(D)$ in operator norm at rate $O(s)$ (and compactly by the cutoff argument of Lemma \ref{lem.bs}).

On the infrared disk $q(k) < 1$, inspect each $\tau$-block:

(1) The $\tau = -1$ diagonal block has numerator $-D + E = -\varepsilon = O(s)$, contributing $O(s \ln(1/s))$ in norm.

(2) The off-diagonal $\tau_x$ block has kernel $W(x) \left(\int_{q<1} \frac{S(k)}{q+s} e^{i k\cdot(x-y)}\frac{dk}{(2\pi)^3}\right) W(y)$. Because $S(k)$ is odd in $k_z$ in the $\sigma_z$ component and has zero angular mean $\int_0^{2\pi} (k_x^2 - k_y^2, 2 k_x k_y)\,d\phi = 0$ in the transverse components, the constant-phase integral $\int_{q<1} \frac{S(k)}{q+s}\,dk$ vanishes identically. Subtracting that zero integral, we bound the difference between $s > 0$ and $s = 0$: on $\rho = \sqrt{q} < 1$, the measure is $\frac{1}{8\pi^2}\rho\,d\rho\,d\theta$, $\|S(k)\| = \rho$, and $|(q+s)^{-1} - q^{-1}| = s / (\rho^2(\rho^2 + s))$. Since $\int_0^1 \frac{s}{\rho(\rho^2+s)}\rho\,d\rho = \int_0^1 \frac{s}{\rho^2+s}\,d\rho = \sqrt{s}\arctan(s^{-1/2}) = O(s^{1/2})$, the off-diagonal infrared block converges in Hilbert-Schmidt norm at rate $O(s^{1/2})$ (using $W \in L^2$).

(3) For the $\tau = +1$ diagonal block, write $D + E = 2D - \varepsilon$. The $-\varepsilon$ piece contributes $O(s\ln(1/s))$ in norm exactly as in item (1). For the $2D$ piece, split the kernel into a constant-phase rank-two operator and a subtracted remainder:
$$\begin{aligned}
W(x)\left(\int_{q<1}\frac{2D}{q+s}e^{i k\cdot(x-y)}\frac{dk}{(2\pi)^3}\right)W(y)
&= 2D\left(\int_{q<1}\frac{1}{q+s}\frac{dk}{(2\pi)^3}\right) W(x)W(y) \\
&\quad + R_{\mathrm{sub}}(x,y;s),
\end{aligned}$$
where the subtracted kernel is
$$R_{\mathrm{sub}}(x,y;s) = 2D\,W(x)\left(\int_{q<1}\frac{e^{i k\cdot(x-y)} - 1}{q+s}\frac{dk}{(2\pi)^3}\right)W(y).$$
Because $\int_{q<1} (q+s)^{-1} dk/(2\pi)^3 = \frac{1}{16\pi}\ln\frac{1+s}{s} = \frac{1}{16\pi}\ln\frac{1}{2D\varepsilon} + O(\varepsilon)$, multiplying by $2D W(x)W(y) I_2 = 2DM \sum_{j=1}^2 g_j(x)g_j(y)^*$ isolates $A L P$ plus a scalar finite shift $-\frac{DM}{8\pi}\ln(2D)\,P + O(s\ln(1/s))$. Now estimate $R_{\mathrm{sub}}(x,y;s) - R_{\mathrm{sub}}(x,y;0)$ in Hilbert-Schmidt norm. Since $|e^{i k\cdot(x-y)} - 1| \le |k|\,|x-y|$ and on $\rho = \sqrt{q} < 1$ we have $k_\perp = (\rho\cos\theta)^{1/2} \le \rho^{1/2}$ and $|k_z| \le \rho \le \rho^{1/2}$, it follows that $|k| \le \sqrt{2}\,\rho^{1/2}$. Therefore,
$$\begin{aligned}
\left|\int_{q<1} (e^{i k\cdot(x-y)} - 1)\left(\frac{1}{q+s} - \frac{1}{q}\right)\frac{dk}{(2\pi)^3}\right|
&\le C |x-y| \int_0^1 \rho^{1/2} \frac{s}{\rho^2(\rho^2+s)} \rho\,d\rho \\
&= C s^{1/4} |x-y| \int_0^{s^{-1/2}} \frac{u^{-1/2}}{u^2+1}\,du \\
&\le C' s^{1/4} |x-y|.
\end{aligned}$$
Squaring and integrating against $U(x)U(y)$ gives
$$\begin{aligned}
\|R_{\mathrm{sub}}(\cdot; s) - R_{\mathrm{sub}}(\cdot; 0)\|_{\mathcal{S}_2}^2
&\le C'' s^{1/2} \iint_{\mathbb{R}^6} |x-y|^2 U(x)U(y)\,dx\,dy \\
&\le 4 C'' s^{1/2} M \int_{\mathbb{R}^3} |x|^2 U(x)\,dx < \infty,
\end{aligned}$$
using our finite second spatial moment hypothesis. At $s = 0$, the same bound $|e^{i k\cdot(x-y)} - 1| \le \sqrt{2}\rho^{1/2}|x-y|$ integrates $\rho^{-1/2}\,d\rho < \infty$, so $R_{\mathrm{sub}}(\cdot; 0)$ is Hilbert-Schmidt (hence compact).

Combining all blocks shows $B(E) = K(E) - A L P \to B$ in operator norm with error $O(s^{1/4})$, and $B$ is compact and self-adjoint as a norm limit of compact self-adjoint operators.
````{=latex}
\end{proof}
````

# Bound-State Count, Asymptotics, and Spin-Gram Splitting {#sec.proofs}

We now prove Theorems \ref{thm.count}, \ref{thm.asymptotics}, and \ref{thm.splitting}.

## Proof of Theorem \ref{thm.count} (Two-state weak-coupling count) {#sec.count}

By Lemma \ref{lem.bs}, $(-D, 0]$ has no eigenvalues for $0 < v < \|K(0)\|^{-1}$. Put $L_B := \|B\| + 1$. By Lemma \ref{lem.infrared}, choose $\varepsilon_0 \in (0, D)$ small enough that $\|B(E) - B\| \le 1/2$ for all $E \in [D - \varepsilon_0, D)$, so $\|B(E)\| \le L_B - 1/2$. On $[0, D - \varepsilon_0]$, monotonicity $K(E) \le K(D - \varepsilon_0)$ excludes eigenvalues whenever $0 < v < \|K(D - \varepsilon_0)\|^{-1}$.

Now let $E \in [D - \varepsilon_0, D)$, so $K(E) = A L P + B(E)$ with $P$ of rank two and $\|B(E)\| \le L_B$. By the Courant-Fischer min-max theorem and the rank-two compression estimate (whose finite-rank algebraic bound is verified in Section \ref{sec.verify}), every three-dimensional subspace contains a nonzero vector $z \in \mathrm{ran}\, Q$ with $\langle z, K(E) z\rangle \le \|B(E)\| \|z\|^2 \le L_B \|z\|^2$, so the third ordered positive eigenvalue (when positive) satisfies $\mu_3(K(E)) \le L_B$ uniformly for all $E \in [D - \varepsilon_0, D)$. On the two-dimensional subspace $\mathrm{ran}\, P$, $\langle z, K(E) z\rangle \ge (A L - L_B)\|z\|^2$, so $\mu_1(K(E)) \ge \mu_2(K(E)) \ge A L - L_B \to +\infty$ as $E \to D^-$.

Fix $v_0 := \min\bigl(\|K(0)\|^{-1}, \|K(D - \varepsilon_0)\|^{-1}, (L_B + 1)^{-1}\bigr) > 0$. For any $v \in (0, v_0)$, we have $v^{-1} > L_B + 1$:

- At $E = D - \varepsilon_0$, $v^{-1} > \|K(D - \varepsilon_0)\| \ge \mu_1(K(D - \varepsilon_0)) \ge \mu_2(K(D - \varepsilon_0))$.
- As $E \to D^-$, $\mu_1(K(E)) \ge \mu_2(K(E)) \to +\infty > v^{-1}$, while $\mu_3(K(E)) \le L_B < v^{-1}$ throughout $[D - \varepsilon_0, D)$.

For any $E_1 < E_2$ in $[0, D)$ and $j$ with $\mu_j(K(E_1)) > 0$, let $V_j$ be the $j$-dimensional span of leading eigenvectors of $K(E_1)$. Since every unit vector $\phi \in V_j$ satisfies $\langle \phi, K(E_1)\phi\rangle \ge \mu_j(K(E_1)) > 0$, no nonzero $\phi \in V_j$ lies in $\ker W$; by compactness of the unit sphere of $V_j$ and Lemma \ref{lem.bs}, $\min_{\|\phi\|=1,\phi\in V_j} \langle \phi, (K(E_2) - K(E_1))\phi\rangle > 0$, so Courant-Fischer gives $\mu_j(K(E_2)) > \mu_j(K(E_1))$. Thus $v^{-1} = \mu_j(K(E))$ has a unique solution $E_j(v) \in (D - \varepsilon_0, D)$ for $j \in \{1, 2\}$ (counting multiplicity if $\mu_1 = \mu_2$ at the crossing), and zero solutions for all $j \ge 3$.

Finally, for any fixed $n \ge 1$, the $n$-th eigenvalue $\mu_n(K(0))$ is strictly positive: taking $n$ disjointly supported upper-spinor functions $\phi_1, \dots, \phi_n$ inside $\{U > 0\}$ gives a strictly positive $n \times n$ Gram matrix for $K(0)$ because the $\tau = +1$ diagonal multiplier $D / (q(k) + D^2) > 0$ everywhere. Since $\mu_n(K(E))$ is continuous and strictly increasing on $[0, D)$, $v_{n,c} := (\lim_{E\uparrow D} \mu_n(K(E)))^{-1}$ satisfies $v_{1,c} = v_{2,c} = 0$, $v_{n,c} \ge L_B^{-1} > 0$ for all $n \ge 3$, and the $n$-th positive branch enters $(0, D)$ across $v_{n,c} < v < \mu_n(K(0))^{-1}$, establishing Theorem \ref{thm.count}. $\square$

## Proof of Theorem \ref{thm.asymptotics} (Schur complement and ordered asymptotics) {#sec.asymptotics}

For $v \in (0, v_0)$ and either crossing energy $E_j(v) = D - \varepsilon_j(v) \in [D - \varepsilon_0, D)$ ($j \in \{-, +\}$), write $T := v^{-1} > L_B + 1$ and $L_j := \ln(1/\varepsilon_j(v))$. By the rank-two compression bounds on $\mu_1, \mu_2$, at any crossing energy $T = \mu_m(K(E_j))$ ($m \in \{1, 2\}$) we have the two-sided bracket
$$A L_j - L_B \le T \le A L_j + L_B,$$
which yields $L_j = T/A + O(1)$ and hence $\varepsilon_j(v)^{1/4} = O(e^{-T/(4A)}) = O(e^{-1/(4Av)})$. By Lemma \ref{lem.infrared}, $\|B(E_j) - B\| = O(\varepsilon_j^{1/4}) = O(e^{-1/(4Av)})$ is exponentially smaller than every power of $v = T^{-1}$.

Decompose $L^2(\mathbb{R}^3; \mathbb{C}^4) = \mathrm{ran}\, P \oplus \mathrm{ran}\, Q$. Since $P B P$ acts only on $\mathrm{ran}\, P$ and the $\tau = +1$ block of $K(E)$ is scalar in spin space ($W \frac{D+E}{q+s} W I_2$), the $2\times 2$ block $P B P$ is a scalar multiple of the identity:
$$P B P = b\,P, \qquad b := \langle g_1, B g_1\rangle = \langle g_2, B g_2\rangle \in \mathbb{R}.$$
Applying Schur complement elimination to $(K(E) - T) \psi = 0$ with $\psi = u + w$ ($u \in \mathrm{ran}\, P$, $w \in \mathrm{ran}\, Q$) near a crossing energy gives
$$(T - Q B(E) Q) w = Q B(E) u,$$
since $Q P = 0$ and $Q K(E) Q = Q B(E) Q$. Because $\|Q B(E) Q\| \le L_B < T$, $T - Q B(E) Q$ is invertible on $\mathrm{ran}\, Q$ by Neumann series, and the resolvent estimate (whose conditional form is verified in Section \ref{sec.verify}, applied here to $B(E)$) yields
$$w = (T - Q B(E) Q)^{-1} Q B(E) u = \frac{1}{T} Q B u + O(T^{-2})\|u\|.$$
Substituting back into $P(K(E) - T)(u + w) = 0$ gives the $2\times 2$ effective eigenvalue equation $H_{\mathrm{eff}}(E, T) u = T u$ on $\mathrm{ran}\, P$, where
$$H_{\mathrm{eff}}(E, T) = (A L + b) I_2 + \frac{1}{T} C + O(T^{-2}), \qquad C := P B Q B P \big|_{\mathrm{ran}\, P},$$
for $L = \ln(1/(D - E))$ and $T$ within $L_B$ of $A L$.

To assign the two crossing energies $E_-(v) \le E_+(v)$ to the ordered eigenvalues $c_- \le c_+$ of $C$, fix $T > L_B + 1$ and observe the variational characterization of the Schur complement: for every $u \in \mathrm{ran}\, P$, since $Q K(E) Q - T < 0$, maximizing over $w \in \mathrm{ran}\, Q$ gives
$$\langle u, (H_{\mathrm{eff}}(E, T) - T) u\rangle = \max_{w \in \mathrm{ran}\, Q} \langle u + w, (K(E) - T)(u + w)\rangle.$$
By Lemma \ref{lem.bs}, $E \mapsto K(E)$ is strictly increasing on $W L^2$ (note $W(u+w) \ne 0$ at the maximizer for $u \ne 0$: the Schur equation yields $T w = Q K(E)(u+w)$, so $W(u+w) = 0$ would imply $K(E)(u+w) = 0$, hence $w = 0$ and $W u = 0$, contradicting $u \in \mathrm{ran}\, P \setminus \{0\}$ since $u = \sum_a \alpha_a W e_a / \sqrt{M}$ has $\|W u\|_2^2 = M^{-1}\sum_a |\alpha_a|^2 \int U^2\,dx > 0$), so both ordered eigenvalues $\nu_-(E, T) \le \nu_+(E, T)$ of $H_{\mathrm{eff}}(E, T)$ are strictly increasing functions of $E$ on $[D - \varepsilon_0, D)$ (matching $\mu_2(K(E)) \le \mu_1(K(E))$ at crossings by Schur-complement inertia). Consequently:

- the **larger** eigenvalue $\nu_+(E, T) = A L + b + T^{-1} c_+ + O(T^{-2})$ crosses $T$ first, at the **smaller** energy $E_-(v)$ (larger $\varepsilon_-(v)$);
- the **smaller** eigenvalue $\nu_-(E, T) = A L + b + T^{-1} c_- + O(T^{-2})$ crosses $T$ second, at the **larger** energy $E_+(v)$ (smaller $\varepsilon_+(v)$).

Therefore, substituting $T = v^{-1}$ yields
$$\frac{1}{v} = A L_- + b + v c_+ + O(v^2), \qquad \frac{1}{v} = A L_+ + b + v c_- + O(v^2),$$
including the degenerate case $c_- = c_+$. Dividing by $A$ and exponentiating gives the stated expansions for $\varepsilon_-(v) \ge \varepsilon_+(v)$, whence $\varepsilon_+/\varepsilon_- \to 1$ and $\frac{1}{v}\ln(\varepsilon_-/\varepsilon_+) \to (c_+ - c_-)/A \ge 0$, proving Theorem \ref{thm.asymptotics}. $\square$

## Proof of Theorem \ref{thm.splitting} (Spin-Gram formula, symmetry, and three-bump test) {#sec.splitting}

To evaluate $C = P B Q B P$ on $\mathrm{ran}\, P = \mathrm{span}\{g_1, g_2\}$, split $Q = Q_+ \oplus I_-$ where $Q_+ = I_+ - P$ is the projection in $\tau = +1$ orthogonal to $\mathrm{span}\{g_1, g_2\}$ and $I_-$ is the identity on $\tau = -1$. Since $B_{--} = 0$ and $B_{++}$ is scalar in $\sigma$-space,
$$C = P B_{++} Q_+ B_{++} P + P B_{+-} I_- B_{-+} P = d_0 I_2 + P B_{-+}^* B_{-+} P,$$
where $d_0 := \langle g_1, B_{++} Q_+ B_{++} g_1\rangle \in \mathbb{R}$ multiplies $I_2$ scalarly. The spin-dependent part comes exclusively from $P B_{-+}^* B_{-+} P$.

By Lemma \ref{lem.infrared}, the sandwiched off-diagonal operator $B_{-+} = W \mathcal{F}^{-1}(S(k)/q(k)) \mathcal{F} W$ acts on $W L^2$ (evaluated via the infrared zero-mean limit plus ultraviolet tail). Acting on $g_a(x) = \frac{W(x)}{\sqrt{M}} e_a$ ($a \in \{1, 2\}$), $B_{-+} g_a$ evaluates in position space to
$$(B_{-+} g_a)(x) = \frac{W(x)}{\sqrt{M}} \bigl(-X(x)\sigma_x - Y(x)\sigma_y + i Z(x)\sigma_z\bigr) e_a \in L^2(\mathbb{R}^3; \mathbb{C}^2),$$
because $\mathcal{F}^{-1}((-(k_x^2-k_y^2)/q)\hat{U}) = -X$, $\mathcal{F}^{-1}((-2k_x k_y/q)\hat{U}) = -Y$, and $\mathcal{F}^{-1}((k_z/q)\hat{U}) = i Z$ with $W X, W Y, W Z \in L^2(\mathbb{R}^3)$ real. Multiplying the $2\times 2$ matrix field $F(x) := -X(x)\sigma_x - Y(x)\sigma_y + i Z(x)\sigma_z$ by its pointwise adjoint $F(x)^* = -X(x)\sigma_x - Y(x)\sigma_y - i Z(x)\sigma_z$ using $\sigma_x\sigma_z = -i\sigma_y$ and $\sigma_y\sigma_z = i\sigma_x$ yields
$$F(x)^* F(x) = \bigl(X(x)^2 + Y(x)^2 + Z(x)^2\bigr) I_2 + 2 Y(x) Z(x) \sigma_x - 2 X(x) Z(x) \sigma_y.$$
Integrating against $W(x)^2 / M = U(x) / M$ over $\mathbb{R}^3$ (whose discrete finite-sum identity is verified in Section \ref{sec.verify} under $(x, y, z) = (-X, -Y, Z)$, leaving the determinant invariant) gives
$$C = d I_2 + h_x \sigma_x - h_y \sigma_y, \qquad h_x = \frac{2}{M}\int_{\mathbb{R}^3} U Y Z\,dx, \qquad h_y = \frac{2}{M}\int_{\mathbb{R}^3} U X Z\,dx,$$
where $d = d_0 + \frac{1}{M}\int_{\mathbb{R}^3} U(X^2 + Y^2 + Z^2)\,dx$. Its eigenvalues are $d \pm \sqrt{h_x^2 + h_y^2}$, so
$$c_+ - c_- = 2\sqrt{h_x^2 + h_y^2} = \frac{4}{M}\sqrt{\left(\int_{\mathbb{R}^3} U X Z\,dx\right)^2 + \left(\int_{\mathbb{R}^3} U Y Z\,dx\right)^2}.$$

Now verify the symmetry protection and non-vacuity claims:

1. *Symmetry protection:* Define the antiunitary operator $\mathcal{T}_z := \tau_z (i\sigma_y) \mathcal{K} R_z$, where $\mathcal{K}$ is complex conjugation and $(R_z \psi)(x,y,z) := \psi(x,y,-z)$. Under $\tau_z (i\sigma_y) \mathcal{K}$, $\mathcal{K}$ conjugates $\sigma_y \mapsto -\sigma_y$ and flips $-i\partial_z \mapsto +i\partial_z$, while $\tau_z (i\sigma_y)$ flips $\tau_x \mapsto -\tau_x$ and flips $\sigma_x, \sigma_z \mapsto -\sigma_x, -\sigma_z$ while preserving $\sigma_y$. Hence $\tau_z (i\sigma_y) \mathcal{K}$ preserves $\tau_x\sigma_x$, $\tau_x\sigma_y$, and $\tau_x\sigma_z$ (replacing $-i\partial_z$ by $+i\partial_z$), and $R_z$ sends $z \mapsto -z$ to restore $-i\partial_z$. Thus if $U(x,y,-z) = U(x,y,z)$, then $\mathcal{T}_z H(v) = H(v)\mathcal{T}_z$ with $\mathcal{T}_z^2 = -I_4$ (Kramers symmetry), forcing even multiplicity for every gap eigenvalue of $H(v)$; combined with Theorem \ref{thm.count} (and across $0 < v < \min\{v_{3,c}, \mu_1(K(0))^{-1}\}$, where $v < \mu_1(K(0))^{-1} \le \mu_2(K(0))^{-1}$ keeps $(-D, 0]$ empty and ensures both $n=1,2$ branches cross $(0, D)$ while all $n \ge 3$ branches remain excluded), both weak levels coincide ($E_-(v) = E_+(v)$ and $c_+ = c_-$). If instead $U$ is axisymmetric around the $z$-axis, $H(v)$ commutes with total angular momentum $J_z = -i\partial_\phi + \sigma_z$ (since $e^{\pm 2 i\phi}$ shifts orbital momentum $m$ by $\pm 2$), and the antiunitary operator $\Theta_{\mathrm{ax}} := \sigma_x \mathcal{K}$ ($\Theta_{\mathrm{ax}}^2 = +I_4$) commutes with $H(v)$ and satisfies $\Theta_{\mathrm{ax}} J_z = -J_z \Theta_{\mathrm{ax}}$. Restricting the Birman-Schwinger operator to the invariant sectors $J_z = +1$ and $J_z = -1$ (each containing one of the two divergent $m = 0$ upper-spinor channels $g_1$ and $g_2$) shows that $\Theta_{\mathrm{ax}}$ unitarily/antiunitarily equates the spectra on $J_z = +1$ and $J_z = -1$; together with Theorem \ref{thm.count}, this forces exact two-fold degeneracy $E_-(v) = E_+(v)$ for all $v \in (0, v_0)$ (and $c_+ = c_-$).

2. *Non-vacuity via three-bump polarization:* Let $g_\sigma(r) := (2\pi\sigma^2)^{-3/2} e^{-|r|^2/(2\sigma^2)}$ and form the homogeneous cubic polynomial in positive weights $w = (w_0, w_1, w_2) \in (0, \infty)^3$:
$$F_\sigma(w) := \int_{\mathbb{R}^3} U_w(x) X[U_w](x) Z[U_w](x)\,dx, \qquad U_w(r) := \sum_{j=0}^2 w_j g_\sigma(r - r_j),$$
with distinct centers $r_0 = (0,0,0)$, $r_1 = (R, 0, 0)$ ($R > 0$), and $r_2 = (0, 0, 1)$. Expanding $F_\sigma(w)$ and extracting the coefficient of the mixed monomial $w_0 w_1 w_2$ isolates strictly the six distinct-index permutations $(i, j, k)$ of $\{0, 1, 2\}$, independently of all repeated-index and pair terms:
$$\mathrm{coeff}_{w_0 w_1 w_2}(F_\sigma) = \sum_{\pi \in S_3} \int_{\mathbb{R}^3} g_\sigma(x - r_{\pi(0)}) X[g_\sigma(\cdot - r_{\pi(1)})](x) Z[g_\sigma(\cdot - r_{\pi(2)})](x)\,dx.$$
By localization and Gaussian tail decay as $\sigma \to 0^+$ for fixed distinct centers $r_0, r_1, r_2$, this coefficient converges to $\sum_{\pi \in S_3} X_{\mathrm{ker}}(r_{\pi(0)} - r_{\pi(1)}) Z_{\mathrm{ker}}(r_{\pi(0)} - r_{\pi(2)})$, where the separated-point kernels are computed from the axial residue integral $\int_{-\infty}^\infty \frac{-i k_z}{k_\perp^4 + k_z^2} e^{i k_z z} \frac{dk_z}{2\pi} = \frac{1}{2}\mathrm{sgn}(z) e^{-k_\perp^2 |z|}$ ($z \ne 0$) and the planar Gaussian Fourier transform $\int_{\mathbb{R}^2} e^{-t|k_\perp|^2} e^{i(k_x x + k_y y)}\frac{dk_x dk_y}{(2\pi)^2} = \frac{1}{4\pi t} e^{-(x^2+y^2)/(4t)}$ ($t > 0$):
$$Z_{\mathrm{ker}}(x,y,z) = \frac{\mathrm{sgn}(z)}{8\pi |z|} e^{-(x^2+y^2)/(4|z|)} \quad (z \ne 0),$$
$$X_{\mathrm{ker}}(x,y,z) = \int_{|z|}^\infty \frac{y^2 - x^2}{32\pi t^3} e^{-(x^2+y^2)/(4t)}\,dt,$$
where differentiating under the regularized potential cutoff $\lim_{T\to\infty}(\partial_y^2 - \partial_x^2)\int_{|z|}^T \frac{e^{-(x^2+y^2)/(4t)}}{8\pi t}\,dt$ yields the absolutely convergent kernel $X_{\mathrm{ker}}$ for $(x,y) \ne (0,0)$. For $z = 0$ and $(x,y) \ne (0,0)$, $Z_{\mathrm{ker}}(x,y,0) = 0$; on the vertical axis $(0,0,z)$ ($z \ne 0$), $X_{\mathrm{ker}}(0,0,z) = 0$ by rotational symmetry; and at $(R, 0, 0)$ substituting $u = R^2/(4t)$ gives $X_{\mathrm{ker}}(\pm R, 0, 0) = -\frac{1}{2\pi R^2}$. Consequently, as $R \to 0^+$, the terms with $r_{\pi(0)} \in \{r_0, r_1\}$ and $r_{\pi(1)} \in \{r_1, r_0\}$, $r_{\pi(2)} = r_2$ contribute $X_{\mathrm{ker}}(-r_1) Z_{\mathrm{ker}}(-r_2) + X_{\mathrm{ker}}(r_1) Z_{\mathrm{ker}}(r_1 - r_2) = \frac{1}{16\pi^2 R^2}(1 + e^{-R^2/4}) = \Theta(R^{-2})$, whereas the terms with $r_{\pi(0)} = r_2$ contribute only $O(R^2)$ (since $X_{\mathrm{ker}}(r_2 - r_1) = O(R^2)$). Fixing $R > 0$ small and taking $\sigma > 0$ sufficiently small yields $\mathrm{coeff}_{w_0 w_1 w_2}(F_\sigma) \ne 0$, so the cubic polynomial $F_\sigma(w)$ cannot vanish on $(0, \infty)^3$. This produces smooth asymmetric positive-weight potentials with $\int U X Z\,dx \ne 0$, proving Theorem \ref{thm.splitting}. $\square$

# Lean 4 Formalization and Pure-Python Verification {#sec.verify}

To verify core algebraic and operator inequalities independently of prose arguments, we formalized three standalone declarations in Lean 4.36.0 inside `lean/DoubleWeyl/` (`DoubleWeyl.spin_gram_gap`, `DoubleWeyl.rank_two_compression`, and `DoubleWeyl.schur_inverse_error`) against Mathlib `v4.36.0` with zero `sorry` placeholders and zero custom axioms. A compact statement-only boundary file `lean/Challenge.lean` (71 lines; SHA-256 recorded in `results/lean_verify.txt`) was checked against the compiled `DoubleWeyl` library by `lean-challenge-check` and `lake env leanchecker`. We emphasize the scope of these mechanized components: `rank_two_compression` captures the finite-rank subspace Rayleigh bounds used in Section \ref{sec.count}; `schur_inverse_error` assumes a solution of $(T - Q K Q)y = x$ with $\|K\| \le L < T$ (applied conditionally in Section \ref{sec.asymptotics} to the bounded remainder $B(E)$ rather than the full divergent $K(E)$, without formalizing infinite-dimensional Neumann invertibility); and `spin_gram_gap` proves the discrete finite-sum Pauli-Gram identity and determinant factorization under $(x, y, z) = (-X, -Y, Z)$. Table 1 summarizes the verified Lean declarations.

| Declaration (`DoubleWeyl`) | Mathematical Role in Paper | Axioms Used |
|---|---|---|
| `spin_gram_gap` | Pauli Gram identity & $\det(tI - C)$ factorization (Theorem \ref{thm.splitting}) | Standard only |
| `rank_two_compression` | 3D subspace $\le L$ and 2D range $\ge a - L$ bounds (Theorem \ref{thm.count}) | Standard only |
| `schur_inverse_error` | Conditional inverse bound $\|y - x/T\|$ $\le \frac{L\|x\|}{T(T-L)}$ (Theorem \ref{thm.asymptotics}) | Standard only |

: Machine-checked Lean 4.36.0 declarations in `lean/DoubleWeyl/` matched against `lean/Challenge.lean`.

Independently of the Lean kernel, `code/run_all.py` executes four pure-Python (`numpy` + `mpmath`) numerical illustration and check modules:

1. **50-digit anisotropic infrared integral:** verifies $\int_{q<1}(q+s)^{-1}dk/(2\pi)^3 = \frac{1}{16\pi}\ln\frac{1+s}{s}$ at $s \in \{10^{-2}, 10^{-4}, 10^{-8}, 10^{-12}\}$ to $< 10^{-50}$ error.
2. **Axisymmetric Gaussian rate and scalar shift:** for $D=1$ and $U(r) = e^{-r_\perp^2 - z^2}$ ($M = \pi^{3/2}$, $A = \pi^{1/2}/8$, $1/A = 8\pi^{-1/2} \approx 4.513517$), evaluates $\langle g_1, K(1-\varepsilon) g_1\rangle$ down to $\varepsilon = 10^{-20}$ via 30-digit `mpmath` radial quadrature and 48-point Gauss-Legendre angular nodes (with an independent unsubtracted direct check at $\varepsilon = 10^{-4}$ agreeing to $1.8 \times 10^{-24}$), confirming $v_{\mathrm{diag}}\ln(1/\varepsilon) \to 8\pi^{-1/2}$ and convergence to $b_{\mathrm{diag}} = -0.172240150328$.
3. **3D FFT spin-Gram splitting and 3-bump polarization:** computes finite-box 3D FFT approximations of $\Delta c$ across axisymmetric, $z$-even, 3-Gaussian asymmetric, asymmetric Hermite A ($W(x,y,z) = (1 + 0.5x + 0.4z + 0.3yz)e^{-|x|^2/2}$), and shrinking-width 3-bump wells ($N = 48, 64, 80$).
4. **56-mode 3D Hermite-Fourier Birman-Schwinger approximation:** solves a Galerkin discretization of $K(E)$ in the 56-mode orthonormal 3D Hermite basis ($224 \times 224$ complex Hermitian matrix, quadrature orthonormality error $1.41 \times 10^{-10}$) for asymmetric Hermite B ($W(x,y,z) = (1 + 0.6x + 0.5z)e^{-|x|^2/2}$, $M = 7.266668$, $A = 0.289132$, 3D FFT $\Delta c = 7.1224 \times 10^{-4}$). Note that because $U = W^2$ depends only on $W^2$, replacing the nonnegative $\sqrt{U} = |W|$ by the smooth signed factor $W$ conjugates $K(E)$ by the unitary sign multiplication operator $\mathrm{sgn}(W)$ and leaves the spectrum unchanged.

Table 2 reports the resulting numerical eigenvalues and residuals for asymmetric Hermite B across five decades of binding energy approaching the upper band edge.

| $\varepsilon$ | $v_1$ | $v_2$ | $v_3$ | $v_1^{-1} - A\ln\varepsilon^{-1}$ | $(v_1^{-1} - v_2^{-1})/v_1$ |
|---:|---:|---:|---:|---:|---:|
| $10^{-2}$ | $0.81514902$ | $0.81556763$ | $3.619152$ | $-0.104730$ | $7.7245 \times 10^{-4}$ |
| $10^{-4}$ | $0.39678189$ | $0.39682635$ | $3.517194$ | $-0.142724$ | $7.1160 \times 10^{-4}$ |
| $10^{-6}$ | $0.25901351$ | $0.25902529$ | $3.514751$ | $-0.133697$ | $6.7762 \times 10^{-4}$ |
| $10^{-8}$ | $0.19200847$ | $0.19201315$ | $3.514617$ | $-0.117896$ | $6.6062 \times 10^{-4}$ |
| $10^{-10}$ | $0.15274036$ | $0.15274268$ | $3.514579$ | $-0.110441$ | $6.5069 \times 10^{-4}$ |

: Numerical 56-mode 3D Birman-Schwinger eigenvalues for asymmetric Hermite B ($W(x,y,z) = (1 + 0.6x + 0.5z)e^{-|x|^2/2}$) at $D=1$ ($M = 7.266668$, $A = 0.289132$).

In the negative half-gap $(-D, 0]$ for the same asymmetric Hermite B well, the numerical $\lambda_{\max}(K(E))$ increases monotonically from $0.131615$ ($E=-0.95$) to $0.169297$ ($E=-0.50$) and $0.226294$ ($E=0.00$), illustrating the exclusion regime ($1/\lambda_{\max}(K(0)) \approx 4.419033$ in this 56-mode discretization). Figure 1 displays the common scalar constant $b$ and two-state emergence window alongside the axisymmetric Gaussian plateau.

![Logarithmic subtraction and two-state emergence at the 3D massive double-Weyl edge. Panel (a) shows the subleading residuals $v_j(\varepsilon)^{-1} - A\ln(1/\varepsilon)$ for both weak-coupling states of asymmetric Hermite B (coinciding on this scale) alongside the axisymmetric Gaussian plateau $b_{\mathrm{diag}} = -0.172240$. Panel (b) contrasts the logarithmic decay of $v_1(\varepsilon)$ and $v_2(\varepsilon)$ against the 56-mode numerical third threshold $v_3(\varepsilon) \approx 3.515$ and negative half-gap estimate $1/\lambda_{\max}(K(0)) = 4.419$.](figures/fig1_spectrum_splitting.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots subleading residuals v_j^{-1} - A ln(1/eps) against ln(1/eps) from 4.6 to 27.6, showing the closely overlapping blue trajectories for the two bound states of asymmetric Hermite B above the horizontal red axisymmetric Gaussian line converging toward b_diag = -0.172240. Panel (b) uses a logarithmic vertical axis to compare the decaying weak-coupling curves v_1(eps) and v_2(eps) inside a shaded light-blue region against the flat red third-mode curve v_3(eps) around 3.515 and purple negative half-gap line 1/lambda_max(K(0)) = 4.419.
-->

Next, we turn from the leading logarithmic slope and scalar shift to the second-order spin-Gram separation across distinct spatial symmetry classes. Symmetry-protected potentials eliminate the spin-Gram invariant to machine precision, whereas generic three-dimensional asymmetric combinations activate a strictly positive linear splitting coefficient cleanly visible both in full-grid momentum transforms and in our truncated Birman-Schwinger spectrum. To illustrate Theorem \ref{thm.splitting} concretely, Figure 2(a) compares the 3D FFT $\Delta c$ values across axisymmetric Gaussian, $z$-even two-Gaussian, three-Gaussian asymmetric, three-term asymmetric Hermite A ($W(x,y,z) = (1 + 0.5x + 0.4z + 0.3yz)e^{-|x|^2/2}$, $\Delta c = 9.7987 \times 10^{-4}$), and shrinking-width three-bump potentials, while Figure 2(b) plots the 56-mode scaled Birman-Schwinger splitting $(v_1^{-1} - v_2^{-1})/v_1$ for asymmetric Hermite B ($W(x,y,z) = (1 + 0.6x + 0.5z)e^{-|x|^2/2}$) against its 3D FFT value $\Delta c = 7.1224 \times 10^{-4}$ (differing by 8.64% at $\varepsilon = 10^{-10}$, reflecting combined finite Galerkin truncation in $Q$, finite-box FFT, and quadrature discretization effects).

![Symmetry-protected degeneracy versus second-order spin-Gram splitting. Panel (a) confirms machine-zero splitting ($\Delta c < 10^{-15}$) for axisymmetric and $z$-even wells versus strictly nonzero $\Delta c \in [8.17\times 10^{-4}, 5.63\times 10^{-3}]$ for three-Gaussian, three-bump, and asymmetric Hermite A potentials. Panel (b) compares the 56-mode 3D Hermite B Birman-Schwinger splitting $(v_1^{-1} - v_2^{-1})/v_1$ against its 3D FFT approximation $\Delta c = 7.1224\times 10^{-4}$ within a $\pm 10\%$ Galerkin band.](figures/fig2_spin_gram_splitting.pdf)

<!-- audio-description
Two-panel figure. Panel (a) shows a logarithmic bar chart of Delta c across six potentials: gray symmetry-protected bars below 1e-15 for axisymmetric Gaussian and two-Gaussian z-even wells versus nonzero blue and teal bars between 8.17e-4 and 5.63e-3 for three-Gaussian asymmetric, Hermite A, and shrinking-width three-bump wells. Panel (b) plots the scaled Birman-Schwinger splitting (v_1^{-1} - v_2^{-1})/v_1 against 1/ln(1/eps), lying inside the pale pink plus-or-minus 10 percent band centered at the dashed red 3D FFT line Delta c = 7.1224e-4.
-->

All numerical assertions, grid refinement checks ($N=48, 64, 80$), and symmetry-protection diagnostics pass on a single thread (`results/verify_double_weyl.txt`, `results/verify_crosscheck.txt`).

# Concluding remarks {#sec.concluding}

For any positive mass $D > 0$ and any bounded, integrable, nonnegative, nonzero potential $U$ with finite second spatial moment, the three-dimensional massive double-Weyl Hamiltonian $H(v) = (\partial_x^2 - \partial_y^2)\tau_x\sigma_x + 2\partial_x\partial_y\tau_x\sigma_y + (-i\partial_z)\tau_x\sigma_z + D\tau_z - v U I_4$ generates exactly two bound states inside $(0, D)$ at weak coupling while leaving $(-D, 0]$ empty. Both binding energies share the identical logarithmic rate $A = DM/(8\pi)$ and common scalar constant $b$, with second-order level separation governed by the spin-Gram invariant $(4/M)((\int U X Z)^2 + (\int U Y Z)^2)^{1/2}$.

The theorems proved here are unconditional for the two-state count and common logarithmic/scalar expansion under the stated regularity and moment hypotheses, and characterize degeneracy versus splitting at weak coupling whenever the spin-Gram vector $(\int U X Z, \int U Y Z)$ is nonzero. Potentials lacking sufficient spatial decay, sign-changing wells, higher-order splittings when $\int U X Z = \int U Y Z = 0$ without symmetry, global multiplicity beyond the two-state window, and exact onset values $v_{n,c}$ for $n \ge 3$ lie outside the scope of the present results.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/double-weyl-3d-logarithmic-spin-gram-splitting (DOI: 10.5281/zenodo.25822497).

The verification bundle contains four groups of artifacts:

- Pure-Python verification suite: `code/verify_double_weyl.py` and `code/run_all.py`.
- Lean 4 formalization in `lean/`: `lean/DoubleWeyl.lean`, `lean/AxiomsCheck.lean`, `lean/Challenge.lean`, and `lean/DoubleWeyl/` modules (`lean/DoubleWeyl/SpinGramGap.lean`, `lean/DoubleWeyl/RankTwoCompression.lean`, and `lean/DoubleWeyl/SchurInverseError.lean`).
- Figure scripts: `figures/make_figures.py` and `intro/figures/make_intro_figure.py`.
- Recorded verification logs: `results/verify_double_weyl.txt`, `results/verify_crosscheck.txt`, `results/boundary_scan.txt`, `results/lean_verify.txt`, and `results/SHA256SUMS`.

To reproduce the numerical checks in Python with `numpy` and `mpmath`, run:

```bash
OMP_NUM_THREADS=1 nice -n 19 python3 code/run_all.py
```

To verify the Lean 4 proofs and kernel checks under Lean 4.36.0 and Mathlib `v4.36.0`, run inside `lean/`:

```bash
lake build
lake env lean AxiomsCheck.lean
lake env leanchecker DoubleWeyl.SpinGramGap
lake env leanchecker DoubleWeyl.RankTwoCompression
lake env leanchecker DoubleWeyl.SchurInverseError
```

To verify the statement boundary `lean/Challenge.lean` against the compiled library, run `lean-challenge-check lean/Challenge.lean --json` from the repository root once Mathlib dependencies are built in `lean/`.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Barry Simon, whose Birman-Schwinger weak-coupling analysis in *The bound state of weakly coupled Schrödinger operators in one and two dimensions* [Sim76], together with Chen Fang, Matthew J. Gilbert, Xi Dai, and B. Andrei Bernevig's classification *Multi-Weyl Topological Semimetals Stabilized by Point Group Symmetry* [FGDB12] and Shin-Ming Huang et al.'s identification *New type of Weyl semimetal with quadratic double Weyl fermions* [Hua16], provided the spectral and physical foundations for the massive double-Weyl bound-state problem.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean 4 formalization, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- [AGV25] D. Aldunate, J. M. González-Brantes, and H. Van Den Bosch, *Asymptotics for eigenvalues of one-dimensional Dirac operators in the weak coupling limit*, arXiv:2510.21947.
- [AMM17] S. Ahn, E. J. Mele, and H. Min, *Optical conductivity of multi-Weyl semimetals*, Phys. Rev. B **95**, 161112 (2017), doi:10.1103/PhysRevB.95.161112, arXiv:1609.08566.
- [BSW26] J. Behrndt, P. Siegl, and N. Weber, *Revisiting the Weak Coupling Phenomenon for Two-Dimensional Schrödinger Operators*, arXiv:2604.19284.
- [FGDB12] C. Fang, M. J. Gilbert, X. Dai, and B. A. Bernevig, *Multi-Weyl Topological Semimetals Stabilized by Point Group Symmetry*, Phys. Rev. Lett. **108**, 266802 (2012), doi:10.1103/PhysRevLett.108.266802.
- [HHRV16] V. Hoang, D. Hundertmark, J. Richter, and S. Vugalter, *Quantitative bounds versus existence of weakly coupled bound states for Schrödinger type operators*, arXiv:1610.09891.
- [Hua16] S.-M. Huang, S.-Y. Xu, I. Belopolski, C.-C. Lee, G. Chang, T.-R. Chang, B. Wang, N. Alidoust, G. Bian, M. Neupane, D. Sanchez, H. Zheng, H.-T. Jeng, A. Bansil, T. Neupert, H. Lin, and M. Z. Hasan, *New type of Weyl semimetal with quadratic double Weyl fermions*, Proc. Natl. Acad. Sci. U.S.A. **113**, 1180-1185 (2016), doi:10.1073/pnas.1514581113.
- [Kla77] M. Klaus, *On the bound state of Schrödinger operators in one dimension*, Ann. Phys. **108**, 288-300 (1977), doi:10.1016/0003-4916(77)90015-X.
- [KVW06] H. Kovařík, S. Vugalter, and T. Weidl, *Spectral estimates for two-dimensional Schroedinger operators with application to quantum layers*, arXiv:math-ph/0612070.
- [RS78] M. Reed and B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press, New York (1978).
- [Sim76] B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Phys. **97**, 279-288 (1976), doi:10.1016/0003-4916(76)90038-5.
