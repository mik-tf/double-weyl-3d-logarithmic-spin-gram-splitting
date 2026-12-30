#!/usr/bin/env python3
"""Generate publication-quality Annals figures for the 3D massive double-Weyl paper."""

import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "figure.dpi": 300,
})


def make_fig1():
    # Data verified by code/verify_double_weyl.py (Section 4, Asymmetric Hermite W=(1+0.6x+0.5z)exp(-r^2/2))
    eps = np.array([1e-2, 1e-4, 1e-6, 1e-8, 1e-10])
    L = np.log(1.0 / eps)
    v1 = np.array([0.81514902, 0.39678189, 0.25901351, 0.19200847, 0.15274036])
    v2 = np.array([0.81556763, 0.39682635, 0.25902529, 0.19201315, 0.15274268])
    v3 = np.array([3.619152, 3.517194, 3.514751, 3.514617, 3.514579])

    M_exact = (math.pi ** 1.5) * (1.0 + 0.5 * (0.6 ** 2 + 0.5 ** 2))
    A = M_exact / (8.0 * math.pi)
    res1 = 1.0 / v1 - A * L
    res2 = 1.0 / v2 - A * L

    # Axisymmetric Gaussian residual (30-digit mpmath radial + 48-pt GL angular check, Section 4)
    eps_g = np.array([1e-4, 1e-8, 1e-12, 1e-16, 1e-20])
    b_gauss = np.array([-0.169123215555, -0.172208821646, -0.172239837000, -0.172240147195, -0.172240150297])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8), constrained_layout=True)

    # Panel (a): Common scalar constant b and logarithmic subtraction
    ax1.plot(L, res1, "o-", color="#1b4f72", lw=1.6, ms=5.0, label=r"$v_1^{-1} - A\ln(1/\varepsilon)$ (Asym. Hermite)")
    ax1.plot(L, res2, "s--", color="#2e86c1", lw=1.2, ms=4.0, alpha=0.85, label=r"$v_2^{-1} - A\ln(1/\varepsilon)$ (Asym. Hermite)")
    ax1.plot(np.log(1.0 / eps_g[:3]), b_gauss[:3], "^-", color="#b03a2e", lw=1.5, ms=5.0, label=r"Axisymmetric Gaussian ($b_{\mathrm{diag}} = -0.172240$)")
    ax1.axhline(-0.17224015, color="#b03a2e", ls=":", lw=1.0, alpha=0.6)
    ax1.set_ylim(-0.178, -0.098)
    ax1.set_xlabel(r"$\ln(1/\varepsilon)$")
    ax1.set_ylabel(r"Subleading residual $v_j^{-1} - A\ln(1/\varepsilon)$")
    ax1.set_title("(a) Common scalar constant $b$ across both states")
    ax1.grid(True, ls=":", lw=0.5, alpha=0.5)
    ax1.legend(loc="center right", bbox_to_anchor=(0.98, 0.25), frameon=True, framealpha=0.95, fontsize=7.6)

    # Panel (b): 2-state weak-coupling count vs 3rd threshold and negative half-gap bound
    ax2.semilogy(L, v1, "o-", color="#1b4f72", lw=1.6, ms=5.0, label=r"$v_1(\varepsilon)$ (1st bound state)")
    ax2.semilogy(L, v2, "s--", color="#2874a6", lw=1.2, ms=4.0, label=r"$v_2(\varepsilon)$ (2nd bound state)")
    ax2.semilogy(L, v3, "D-", color="#922b21", lw=1.5, ms=4.5, label=r"$v_3(\varepsilon)$ (56-mode num. $\approx 3.515$)")
    ax2.axhline(4.419033, color="#6c3483", ls="-.", lw=1.3, label=r"Num. $1/\lambda_{\max}(K(0)) = 4.419$")
    ax2.axhspan(0.08, 3.5146, color="#d6eaf8", alpha=0.18, label="Numerical 2-state window")
    ax2.set_xlabel(r"$\ln(1/\varepsilon)$")
    ax2.set_ylabel(r"Critical coupling $v_j(\varepsilon)$")
    ax2.set_ylim(0.09, 8.0)
    ax2.set_title("(b) Two weak-coupling states vs. higher exclusion")
    ax2.grid(True, which="both", ls=":", lw=0.5, alpha=0.5)
    ax2.legend(loc="center right", frameon=True, framealpha=0.92)

    for ext in ("pdf", "png"):
        fig.savefig(OUT_DIR / f"fig1_spectrum_splitting.{ext}", bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8), constrained_layout=True)

    # Panel (a): Symmetry protection vs asymmetric spin-Gram splitting
    labels = [
        "Axisym.\nGauss",
        "2-Gauss\nz-even",
        "3-Gauss\nasym.",
        "Hermite A\n(3-term)",
        r"3-Bump" + "\n" + r"$\sigma=0.35$",
        r"3-Bump" + "\n" + r"$\sigma=0.18$",
    ]
    vals = np.array([2.296e-19, 1.220e-19, 9.226e-4, 9.799e-4, 8.175e-4, 5.629e-3])
    # Floor zero-machine values at 1e-16 for log bar visualization with label
    vals_plot = np.maximum(vals, 1e-16)
    colors = ["#7f8c8d", "#7f8c8d", "#1f618d", "#1f618d", "#117864", "#117864"]
    x = np.arange(len(labels))
    bars = ax1.bar(x, vals_plot, color=colors, edgecolor="#1c2833", linewidth=0.7, width=0.62)
    ax1.set_yscale("log")
    ax1.set_ylim(1e-17, 3e-2)
    ax1.axhline(1e-14, color="#7f8c8d", ls="--", lw=0.9)
    ax1.text(0.5, 4e-14, "Symmetry floor\n(<1e-14)", fontsize=7.6, color="#424949", ha="center",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#bdc3c7", alpha=0.9))
    for xi, vp, v_orig in zip(x, vals_plot, vals):
        txt = "<1e-15" if v_orig < 1e-14 else f"{v_orig:.2e}"
        ax1.text(xi, vp * 1.6, txt, ha="center", va="bottom", fontsize=7.3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel(r"Spin-Gram splitting $\Delta c$")
    ax1.set_title(r"(a) Symmetry protection vs. $\Delta c > 0$")
    ax1.grid(True, axis="y", ls=":", lw=0.5, alpha=0.5)

    # Panel (b): Shrinking-width 3-bump polarization growth & BS splitting convergence
    eps = np.array([1e-2, 1e-4, 1e-6, 1e-8, 1e-10])
    L = np.log(1.0 / eps)
    split_bs = np.array([7.7245e-4, 7.1160e-4, 6.7762e-4, 6.6062e-4, 6.5069e-4])
    dc_fft = 7.1224e-4
    ax2.plot(1.0 / L, split_bs * 1e4, "o-", color="#1b4f72", lw=1.6, ms=5.5,
             label=r"Hermite B BS $(v_1^{-1} - v_2^{-1})/v_1$")
    ax2.axhline(dc_fft * 1e4, color="#b03a2e", ls="--", lw=1.4,
                label=r"Hermite B FFT $\Delta c = 7.122\times 10^{-4}$")
    ax2.fill_between([0.0, 0.25], [dc_fft * 1e4 * 0.90] * 2, [dc_fft * 1e4 * 1.10] * 2,
                     color="#f5b7b1", alpha=0.18, label=r"$\pm 10\%$ Galerkin band")
    ax2.set_xlim(0.0, 0.24)
    ax2.set_ylim(5.5, 8.5)
    ax2.set_xlabel(r"$1 / \ln(1/\varepsilon) \propto v$")
    ax2.set_ylabel(r"Scaled splitting ($10^{-4}$)")
    ax2.set_title(r"(b) $O(v)$ logarithmic splitting verification")
    ax2.grid(True, ls=":", lw=0.5, alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    for ext in ("pdf", "png"):
        fig.savefig(OUT_DIR / f"fig2_spin_gram_splitting.{ext}", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("Generated fig1_spectrum_splitting and fig2_spin_gram_splitting.")
