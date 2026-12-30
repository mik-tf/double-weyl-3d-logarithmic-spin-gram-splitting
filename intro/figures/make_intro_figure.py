#!/usr/bin/env python3
"""Generate the companion introduction figure for the 3D massive double-Weyl paper."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "stix",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "figure.dpi": 300,
})


def make_intro_fig():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.7), constrained_layout=True)

    # Panel (a): Anisotropic dispersion near +D and two weak-coupling levels
    k = np.linspace(-1.4, 1.4, 400)
    D = 1.0
    E_perp = np.sqrt(D ** 2 + k ** 4)
    E_z = np.sqrt(D ** 2 + k ** 2)
    ax1.plot(k, E_perp, color="#1b4f72", lw=1.8, label=r"Transverse $E(k_\perp, 0) = \sqrt{D^2 + k_\perp^4}$")
    ax1.plot(k, E_z, "--", color="#b03a2e", lw=1.6, label=r"Axial $E(0, k_z) = \sqrt{D^2 + k_z^2}$")
    ax1.plot(k, -E_perp, color="#1b4f72", lw=1.4, alpha=0.55)
    ax1.plot(k, -E_z, "--", color="#b03a2e", lw=1.2, alpha=0.55)
    ax1.axhspan(-D, D, color="#ebf5fb", alpha=0.22, label=r"Spectral gap $(-D, D)$")
    ax1.axhline(D, color="#5d6d7e", ls=":", lw=0.9)
    ax1.axhline(-D, color="#5d6d7e", ls=":", lw=0.9)
    # Two split bound states just below +D
    ax1.plot([-0.75, 0.75], [0.87, 0.87], color="#117864", lw=2.0, label=r"Two weak levels $E_-(v) < E_+(v)$")
    ax1.plot([-0.75, 0.75], [0.68, 0.68], color="#117864", lw=2.0)
    ax1.text(0.81, 0.88, r"$E_+$", color="#117864", fontsize=9.8, va="center", zorder=6)
    ax1.text(0.81, 0.68, r"$E_-$", color="#117864", fontsize=9.8, va="center", zorder=6)
    ax1.set_xlabel(r"Momentum ($k_\perp$ or $k_z$)")
    ax1.set_ylabel(r"Energy $E / D$")
    ax1.set_ylim(-1.75, 2.05)
    ax1.set_title("(a) Anisotropic massive edge & two bound states")
    ax1.grid(True, ls=":", lw=0.5, alpha=0.5)
    ax1.legend(loc="center", bbox_to_anchor=(0.5, 0.42), frameon=True, framealpha=0.95, fontsize=7.6)

    # Panel (b): Logarithmic binding ratio eps_-(v)/eps_+(v) (symmetry locked vs spin-Gram split)
    v = np.linspace(0.0, 0.45, 200)
    # Use verified Hermite parameters: A=0.289132, Delta c / A = 7.122e-4 / 0.289132 = 2.463e-3
    # Since E_-(v) <= E_+(v), binding energies satisfy eps_-(v) >= eps_+(v) and eps_-/eps_+ - 1 approx (Delta c / A)*v!
    slope_mille = (7.1224e-4 / 0.289132) * 1e3
    ratio_excess = (np.exp(slope_mille * 1e-3 * v) - 1.0) * 1e3
    ax2.plot(v, np.zeros_like(v), color="#7f8c8d", ls=":", lw=1.8,
             label=r"Axial or $z$-even ($c_+ = c_-$, weak doublet)")
    ax2.plot(v, ratio_excess, color="#1b4f72", lw=2.0,
             label=r"Asymmetric ($\varepsilon_-/\varepsilon_+ - 1 \approx \frac{\Delta c}{A} v$)")
    ax2.fill_between(v, 0.0, ratio_excess, color="#d6eaf8", alpha=0.22,
                     label=r"Second-order spin-Gram splitting")
    ax2.set_xlabel(r"Coupling strength $v$")
    ax2.set_ylabel(r"Relative binding split $(\varepsilon_-/\varepsilon_+ - 1)\times 10^3$")
    ax2.set_xlim(0.0, 0.45)
    ax2.set_ylim(-0.08, 1.35)
    ax2.set_title(r"(b) Symmetry protection vs. $O(v)$ binding split")
    ax2.grid(True, ls=":", lw=0.5, alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=8.0)

    for ext in ("pdf", "png"):
        fig.savefig(OUT_DIR / f"fig1_double_weyl_edge.{ext}", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_intro_fig()
    print("Generated intro/figures/fig1_double_weyl_edge.")
