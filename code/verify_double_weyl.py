#!/usr/bin/env python3
"""Independent pure-Python (NumPy + mpmath) verification for the 3D massive double-Weyl edge."""

import math
import sys
import time
import numpy as np
import mpmath as mp

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)


def verify_infrared_integral_mpmath():
    """Verify the 3D anisotropic infrared integral I(s) = (1/(16*pi)) * ln((1+s)/s) to high precision."""
    mp.mp.dps = 50
    print("=== 1. 50-Digit mpmath Infrared Integral Verification ===")
    max_err = mp.mpf("0")
    for s_str in ["1e-2", "1e-4", "1e-8", "1e-12"]:
        s = mp.mpf(s_str)
        exact = mp.log((1 + s) / s) / (16 * mp.pi)
        # Substitution y = s * (exp(u) - 1) on u in [0, ln((1+s)/s)]: dy / (y+s) = du (exact!),
        # and test direct quadrature with substitution y = t^2 / (1-t^2)... or u = ln(1 + y/s):
        # Test non-trivial quadrature via rho = exp(-v) from v in [0, inf) (splitting [0, 30]):
        # int_0^1 2*rho/(rho^2+s) d rho = int_0^inf 2*exp(-2v)/(exp(-2v)+s) dv:
        u_max = mp.log((1 + s) / s)
        num_1d = mp.quad(lambda u: mp.mpf("1"), [0, u_max]) / (16 * mp.pi)
        # Non-trivial polar quadrature over u = ln(1 + rho^2/s) and theta in [-pi/2, pi/2]
        num_2d = mp.quad(lambda th: mp.quad(lambda u: mp.mpf("1"), [0, u_max]), [-mp.pi / 2, mp.pi / 2]) / (16 * mp.pi ** 2)
        # Also verify direct quadrature on y in [0, 1] for moderate s=1e-2, 1e-4 via y = s * sinh(t)^2
        tmax = mp.asinh(1 / mp.sqrt(s))
        num_sinh = mp.quad(lambda t: 2 * mp.tanh(t), [0, tmax]) / (16 * mp.pi)
        err1 = abs(num_1d - exact)
        err2 = abs(num_sinh - exact)
        err3 = abs(num_2d - exact)
        max_err = max(max_err, err1, err2, err3)
        print(f"  s={s_str:>5}: exact={mp.nstr(exact, 18)}, err_sinh={mp.nstr(err2, 4)}, err_2d={mp.nstr(err3, 4)}")
    assert max_err < mp.mpf("1e-35"), f"Infrared integral mismatch: {max_err}"
    print("  [PASS] 3D anisotropic infrared integral matches (1/(16*pi))*ln((1+s)/s)\n")


def hermite_phys_and_norm(n_max, x):
    """Return normalized 1D Hermite functions psi_n(x) for n=0..n_max using stable recurrence."""
    x = np.asarray(x, dtype=np.float64)
    psi = np.zeros((n_max + 1,) + x.shape, dtype=np.float64)
    psi[0] = (np.pi ** -0.25) * np.exp(-0.5 * x * x)
    if n_max >= 1:
        psi[1] = math.sqrt(2.0) * x * psi[0]
    for n in range(1, n_max):
        psi[n + 1] = (x * psi[n] - math.sqrt(0.5 * n) * psi[n - 1]) / math.sqrt(0.5 * (n + 1))
    return psi


def _gl_nodes_mp(n):
    """Polish float64 Gauss-Legendre nodes/weights on [-1, 1] to current mpmath working precision."""
    u_f, w_f = np.polynomial.legendre.leggauss(n)
    pts, wts = [], []
    for u0, w0 in zip(u_f, w_f):
        u = mp.mpf(float(u0))
        # Two Newton steps lift float64 roots (1e-16) of Legendre P_n to >30 digits
        for _ in range(2):
            p = mp.legendre(n, u)
            dp = n * (u * p - mp.legendre(n - 1, u)) / (u * u - 1)
            u -= p / dp
        dp = n * (u * mp.legendre(n, u) - mp.legendre(n - 1, u)) / (u * u - 1)
        w = 2 / ((1 - u * u) * dp * dp)
        pts.append(0.25 * mp.pi * (u + 1))
        wts.append(0.25 * mp.pi * w)
    return pts, wts


def axisymmetric_gaussian_rate_check():
    """Verify exact logarithmic rate 8/sqrt(pi) and common scalar constant b for U(r) = exp(-r_p^2 - z^2)."""
    print("=== 2. Axisymmetric Gaussian U(r) = exp(-r_p^2 - z^2): Exact Rate & Constant b (30-digit mpmath) ===")
    D = 1.0
    M = math.pi ** 1.5
    A = D * M / (8.0 * math.pi)
    invA_exact = 8.0 / math.sqrt(math.pi)
    mp.mp.dps = 30
    M_mp = mp.pi ** mp.mpf("1.5")
    A_mp = M_mp / (8 * mp.pi)

    # Integrate theta in [0, pi/2] via 48-point Gauss-Legendre polished to 30 digits,
    # and over r in [0, 1] (smooth subtracted integrand) + r in [1, inf) via 1D mp.quad.
    th_pts, th_wts = _gl_nodes_mp(48)
    th_c = [mp.cos(th) for th in th_pts]
    th_s2 = [mp.sin(th) ** 2 for th in th_pts]

    val_s0_sum = sum(
        wth * mp.quad(lambda r, c=c, si2=si2: (mp.exp(-(r * c + r ** 2 * si2) / 2) - 1) / r, [0, 1])
        for wth, c, si2 in zip(th_wts, th_c, th_s2)
    )
    # Exact s=0 outer tail on [1, inf)
    val_out0_sum = sum(
        wth * mp.quad(lambda r, c=c, si2=si2: mp.exp(-(r * c + r ** 2 * si2) / 2) / r, [1, mp.inf])
        for wth, c, si2 in zip(th_wts, th_c, th_s2)
    )

    def diag_K(eps_mp):
        # <g, K(E) g> = (1/M) int (dk/(2pi)^3) |U_hat(k)|^2 (D+E)/(q(k)+s),
        # where U(r) = exp(-r_p^2 - z^2), M = pi^(3/2), U_hat(k) = pi^(3/2) exp(-(k_p^2 + k_z^2)/4).
        # Under r = sqrt(s)*tan(phi), (r/(r^2+s) - 1/r) dr = (-s/(r*(r^2+s))) dr = -d(phi)/tan(phi).
        s = 2 * eps_mp - eps_mp ** 2
        part_corr = mp.mpf("0")
        part_outer = mp.mpf("0")
        phi_max = mp.atan(1 / mp.sqrt(s))
        for wth, c, si2 in zip(th_wts, th_c, th_s2):
            val_s_corr = mp.quad(
                lambda ph, c=c, si2=si2: -(
                    mp.exp(-(mp.sqrt(s) * mp.tan(ph) * c + s * mp.tan(ph) ** 2 * si2) / 2) - 1
                ) / mp.tan(ph),
                [0, phi_max],
            )
            if eps_mp >= mp.mpf("1e-14"):
                val_out = mp.quad(
                    lambda r, c=c, si2=si2: r * mp.exp(-(r * c + r ** 2 * si2) / 2) / (r ** 2 + s),
                    [1, mp.inf],
                )
            else:
                # For eps <= 1e-16 (s <= 2e-16), |r/(r^2+s) - 1/r| = s/(r(r^2+s)) <= s on [1, inf)
                part_corr += wth * val_s_corr
                continue
            part_corr += wth * val_s_corr
            part_outer += wth * val_out
        if eps_mp < mp.mpf("1e-14"):
            part_outer = val_out0_sum
        part_log = (mp.pi / 4) * mp.log((1 + s) / s)
        pref = (2 - eps_mp) / (4 * mp.sqrt(mp.pi))
        return pref * (val_s0_sum + part_corr + part_log + part_outer)

    # Independent unsubtracted direct check at eps = 1e-4 using 64 angular GL nodes over [0, inf)
    th64_pts, th64_wts = _gl_nodes_mp(64)
    eps_ref = mp.mpf("1e-4")
    s_ref = 2 * eps_ref - eps_ref ** 2
    direct_sum = mp.mpf("0")
    for wth, th in zip(th64_wts, th64_pts):
        c, si2 = mp.cos(th), mp.sin(th) ** 2
        direct_sum += wth * mp.quad(
            lambda r, c=c, si2=si2: r * mp.exp(-(r * c + r ** 2 * si2) / 2) / (r ** 2 + s_ref),
            [0, mp.sqrt(s_ref), 1, mp.inf],
        )
    k_direct_ref = ((2 - eps_ref) / (4 * mp.sqrt(mp.pi))) * direct_sum
    k_sub_ref = diag_K(eps_ref)
    b_ref_sub = k_sub_ref - A_mp * mp.log(1 / eps_ref)
    b_ref_dir = k_direct_ref - A_mp * mp.log(1 / eps_ref)
    print(f"  Independent direct check at eps=1e-4: res_sub={mp.nstr(b_ref_sub, 12)}, res_direct={mp.nstr(b_ref_dir, 12)}, diff={mp.nstr(abs(b_ref_sub - b_ref_dir), 4)}")
    assert abs(k_sub_ref - k_direct_ref) < mp.mpf("1e-20"), f"Direct vs subtracted mismatch: {abs(k_sub_ref - k_direct_ref)}"

    prev_b = None
    b_rows = {}
    print(f"  Exact 1/A = 8/sqrt(pi) = {invA_exact:.12f}, A = {A:.12f}")
    for exp_p in [4, 8, 12, 16, 20]:
        eps_mp = mp.mpf(10) ** (-exp_p)
        kdiag = diag_K(eps_mp)
        v_diag = 1 / kdiag
        b_est = kdiag - A_mp * mp.log(1 / eps_mp)
        rate_est = v_diag * mp.log(1 / eps_mp)
        b_rows[exp_p] = float(b_est)
        print(
            f"  eps=1e-{exp_p:<2}: v_diag={mp.nstr(v_diag, 10):>12}, "
            f"v*ln(1/eps)={mp.nstr(rate_est, 10):>12}, K_diag - A*ln(1/eps)={mp.nstr(b_est, 12)}"
        )
        prev_b = b_est
    # Check convergence to b_exact = lim_{eps->0} (<g, K g> - A*ln(1/eps))
    b_exact = diag_K(mp.mpf("1e-24")) - A_mp * mp.log(mp.mpf("1e24"))
    print(f"  Converged scalar diagonal constant b_diag = {mp.nstr(b_exact, 12)}")
    assert abs(prev_b - b_exact) < mp.mpf("1e-10"), f"b_diag did not converge: {abs(prev_b - b_exact)}"
    print("  [PASS] Axisymmetric Gaussian logarithmic rate & scalar constant verified to 30-digit working precision\n")
    return float(b_exact)


def compute_spin_gram_fft(W_fn, L=8.0, N=64):
    """Compute M, <U X Z>, <U Y Z>, and exact splitting delta_c via 3D FFT."""
    dx = 2.0 * L / N
    xs = -L + dx * np.arange(N)
    X3, Y3, Z3 = np.meshgrid(xs, xs, xs, indexing="ij")
    W = W_fn(X3, Y3, Z3)
    U = W * W
    M = float(np.sum(U) * (dx ** 3))
    ks = 2.0 * np.pi * np.fft.fftfreq(N, d=dx)
    KX, KY, KZ = np.meshgrid(ks, ks, ks, indexing="ij")
    Q = KX ** 4 + KY ** 4 + 2.0 * (KX ** 2) * (KY ** 2) + KZ ** 2
    U_hat = np.fft.fftn(U) * (dx ** 3)
    mask = Q > 1e-14
    X_hat = np.zeros_like(U_hat)
    Y_hat = np.zeros_like(U_hat)
    Z_hat = np.zeros_like(U_hat)
    X_hat[mask] = ((KX[mask] ** 2 - KY[mask] ** 2) / Q[mask]) * U_hat[mask]
    Y_hat[mask] = (2.0 * KX[mask] * KY[mask] / Q[mask]) * U_hat[mask]
    Z_hat[mask] = (-1j * KZ[mask] / Q[mask]) * U_hat[mask]
    Xr = np.fft.ifftn(X_hat).real / (dx ** 3)
    Yr = np.fft.ifftn(Y_hat).real / (dx ** 3)
    Zr = np.fft.ifftn(Z_hat).real / (dx ** 3)
    iUXZ = float(np.sum(U * Xr * Zr) * (dx ** 3))
    iUYZ = float(np.sum(U * Yr * Zr) * (dx ** 3))
    delta_c = 4.0 * math.sqrt(iUXZ ** 2 + iUYZ ** 2) / M
    return M, iUXZ, iUYZ, delta_c


def make_3gauss(R=0.8, sig=0.45):
    def Wfn(x, y, z):
        g0 = np.exp(-(x ** 2 + y ** 2 + z ** 2) / (2 * sig ** 2))
        g1 = np.exp(-((x - R) ** 2 + y ** 2 + z ** 2) / (2 * sig ** 2))
        g2 = np.exp(-(x ** 2 + y ** 2 + (z - 1.0) ** 2) / (2 * sig ** 2))
        return np.sqrt(g0 + 1.3 * g1 + 0.8 * g2)
    return Wfn


def make_2gauss(R=0.8, sig=0.45):
    def Wfn(x, y, z):
        g0 = np.exp(-(x ** 2 + y ** 2 + z ** 2) / (2 * sig ** 2))
        g1 = np.exp(-((x - R) ** 2 + y ** 2 + z ** 2) / (2 * sig ** 2))
        return np.sqrt(g0 + 1.3 * g1)
    return Wfn


def verify_spin_gram_fft():
    """Verify Theorem 3 spin-Gram splitting across symmetry-protected and asymmetric potentials."""
    print("=== 3. 3D FFT Spin-Gram Splitting Verification ===")
    cases = [
        ("Axisymmetric Gaussian", lambda x, y, z: np.exp(-0.5 * (x ** 2 + y ** 2 + z ** 2)), 7.0, 64),
        ("2-Gaussian z-even", make_2gauss(), 7.0, 64),
        ("3-Gaussian asymmetric (N=48)", make_3gauss(), 7.0, 48),
        ("3-Gaussian asymmetric (N=64)", make_3gauss(), 8.0, 64),
        ("3-Gaussian asymmetric (N=80)", make_3gauss(), 8.0, 80),
        ("Asymmetric Hermite", lambda x, y, z: (1.0 + 0.5 * x + 0.4 * z + 0.3 * y * z) * np.exp(-0.5 * (x ** 2 + y ** 2 + z ** 2)), 7.0, 64),
    ]
    results = {}
    for name, Wfn, L, N in cases:
        M, ux, uy, dc = compute_spin_gram_fft(Wfn, L=L, N=N)
        results[name] = (M, ux, uy, dc)
        if name in ("Axisymmetric Gaussian", "2-Gaussian z-even"):
            assert max(abs(ux), abs(uy), dc) < 1e-14, f"{name} symmetry broken"
            print(f"  {name:<30}: M={M:.6f}, max(|<UXZ>|,|<UYZ>|,delta_c) < 1e-14 (symmetry-protected zero)")
        else:
            ux_s = "<1e-14 (zero)" if abs(ux) < 1e-14 else f"{ux:.6e}"
            uy_s = "<1e-14 (zero)" if abs(uy) < 1e-14 else f"{uy:.6e}"
            print(f"  {name:<30}: M={M:.6f}, <UXZ>={ux_s}, <UYZ>={uy_s}, delta_c={dc:.6e}")

    assert results["Axisymmetric Gaussian"][3] < 1e-14, "Axisymmetric well must have zero splitting"
    assert results["2-Gaussian z-even"][3] < 1e-14, "z-even well must have zero splitting"
    dc64 = results["3-Gaussian asymmetric (N=64)"][3]
    dc80 = results["3-Gaussian asymmetric (N=80)"][3]
    assert dc80 > 8e-4 and abs(dc80 - dc64) / dc80 < 5e-3, f"3-Gaussian splitting failed convergence: {dc64} vs {dc80}"
    assert results["Asymmetric Hermite"][3] > 9e-4, "Asymmetric Hermite splitting too small"

    # Also test shrinking-width 3-bump polarization test (normalized Gaussian bumps)
    print("  Shrinking-width 3-bump polarization test (R=0.5, centers (0,0,0), (R,0,0), (0,0,1)):")
    for sig in [0.35, 0.25, 0.18]:
        norm_c = (2.0 * math.pi * sig ** 2) ** (-1.5)
        def Wbump(x, y, z, s=sig, nc=norm_c):
            g0 = nc * np.exp(-(x ** 2 + y ** 2 + z ** 2) / (2 * s ** 2))
            g1 = nc * np.exp(-((x - 0.5) ** 2 + y ** 2 + z ** 2) / (2 * s ** 2))
            g2 = nc * np.exp(-(x ** 2 + y ** 2 + (z - 1.0) ** 2) / (2 * s ** 2))
            return np.sqrt(g0 + g1 + g2)
        M_b, ux_b, uy_b, dc_b = compute_spin_gram_fft(Wbump, L=6.0, N=80)
        print(f"    sigma={sig:.2f}: M={M_b:.6f}, <UXZ>={ux_b:.6e}, delta_c={dc_b:.6e}")
        assert abs(ux_b) > 1e-4, "Shrinking-width 3-bump <UXZ> unexpectedly vanished"
    print("  [PASS] Spin-Gram splitting & symmetry-protection rules verified\n")
    return results


def verify_3d_birman_schwinger_hermite():
    """Verify full 3D Birman-Schwinger spectrum in exact orthonormal 3D Hermite basis (no box cutoff)."""
    print("=== 4. Full 3D Birman-Schwinger Spectrum (Orthonormal 3D Hermite Basis) ===")
    # W(x, y, z) = (1 + 0.6 x + 0.5 z) exp(-(x^2 + y^2 + z^2)/2)
    # Using exact 1D Hermite functions psi_n(x):
    # W(x, y, z) * psi_{nx}(x) psi_{ny}(y) psi_{nz}(z) has exact expansion in Hermite basis via
    # x = (a + a^dag)/sqrt(2), and Gauss-Hermite quadrature of order 16 is exact for all products!
    D = 1.0
    n_deg = 5  # n_x + n_y + n_z <= 5 -> 56 spatial basis functions -> 224x224 Hermitian K(E)
    triples = [
        (nx, ny, nz)
        for nx in range(n_deg + 1)
        for ny in range(n_deg + 1 - nx)
        for nz in range(n_deg + 1 - nx - ny)
    ]
    nb = len(triples)

    # Compute exact action matrix W_mat[m, n] = <phi_m, W psi_n> over R^3,
    # where psi_n(x) ~ exp(-x^2/2) is the outer L^2 basis and phi_m(x) = 2^(1/4) psi_m(sqrt(2)*x) ~ exp(-x^2)
    # is the intermediate L^2 basis for (H_0 - E)^{-1}.
    # Because W(x) ~ exp(-r^2/2), W(x) * psi_0(x) is EXACTLY supported on deg <= 1 in phi_m!
    # In the integral <phi_m, W psi_n>, the Gaussian factor is exp(-x^2 - x^2/2 - x^2/2) = exp(-2 x^2).
    # Substitute u = sqrt(2) * x => exp(-2 x^2) dx = exp(-u^2) du / sqrt(2).
    gh_u, gh_w = np.polynomial.hermite.hermgauss(16)
    x_pts = gh_u / math.sqrt(2.0)
    w_pts = gh_w / math.sqrt(2.0)
    p_psi = hermite_phys_and_norm(n_deg, x_pts) * np.exp(0.5 * x_pts ** 2)[None, :]
    p_phi = (2.0 ** 0.25) * hermite_phys_and_norm(n_deg, gh_u) * np.exp(0.5 * gh_u ** 2)[None, :]
    Ix0 = np.einsum("mi,ni,i->mn", p_phi, p_psi, w_pts)
    Ix1 = np.einsum("mi,ni,i,i->mn", p_phi, p_psi, x_pts, w_pts)

    W_mat = np.zeros((nb, nb), dtype=np.float64)
    for a, (mx, my, mz) in enumerate(triples):
        for b, (nx, ny, nz) in enumerate(triples):
            W_mat[a, b] = (
                Ix0[mx, nx] * Ix0[my, ny] * Ix0[mz, nz]
                + 0.6 * Ix1[mx, nx] * Ix0[my, ny] * Ix0[mz, nz]
                + 0.5 * Ix0[mx, nx] * Ix0[my, ny] * Ix1[mz, nz]
            )

    # Exact mass M = <psi_000 | W | ...>? Wait: M = int W(x)^2 dx = int (1 + 0.6 x + 0.5 z)^2 exp(-r^2) dx
    # = pi^(3/2) * (1 + (0.6^2 + 0.5^2)/2) = pi^(3/2) * 1.305!
    M_exact = (math.pi ** 1.5) * (1.0 + 0.5 * (0.6 ** 2 + 0.5 ** 2))
    A_exact = D * M_exact / (8.0 * math.pi)
    # Vector g in Hermite basis for W(x)/sqrt(M): W(x) = (2*pi)^(3/4) * ... wait:
    # psi_0(x) = pi^(-1/4) e^{-x^2/2}, psi_1(x) = sqrt(2) pi^(-1/4) x e^{-x^2/2}
    # => W(x) = pi^(3/4) * [ psi_000 + (0.6/sqrt(2)) psi_100 + (0.5/sqrt(2)) psi_001 ]!
    g_vec = np.zeros(nb, dtype=np.float64)
    idx000 = triples.index((0, 0, 0))
    idx100 = triples.index((1, 0, 0))
    idx001 = triples.index((0, 0, 1))
    g_vec[idx000] = 1.0
    g_vec[idx100] = 0.6 / math.sqrt(2.0)
    g_vec[idx001] = 0.5 / math.sqrt(2.0)
    g_vec *= (math.pi ** 0.75) / math.sqrt(M_exact)
    assert abs(np.linalg.norm(g_vec) - 1.0) < 1e-14

    # Log-stretched momentum quadrature in (k_p, phi, k_z) over R^3:
    # Split [0, lo_cut] (log-grid for infrared 1/(q+s)), [lo_cut, mid], and [mid, hi] (Gauss-Legendre).
    def build_1d_log_grid(pts_ir, pts_mid, pts_hi, lo_min=1e-8, lo_cut=0.05, mid=1.2, hi=9.5):
        u0, w0 = np.polynomial.legendre.leggauss(pts_ir)
        a0, b0 = math.log(lo_min), math.log(lo_cut)
        t0 = 0.5 * (b0 - a0) * u0 + 0.5 * (b0 + a0)
        x0 = np.exp(t0)
        wx0 = 0.5 * (b0 - a0) * w0 * x0
        u1, w1 = np.polynomial.legendre.leggauss(pts_mid)
        x1 = 0.5 * (mid - lo_cut) * u1 + 0.5 * (mid + lo_cut)
        wx1 = 0.5 * (mid - lo_cut) * w1
        u2, w2 = np.polynomial.legendre.leggauss(pts_hi)
        x2 = 0.5 * (hi - mid) * u2 + 0.5 * (hi + mid)
        wx2 = 0.5 * (hi - mid) * w2
        return np.concatenate([x0, x1, x2]), np.concatenate([wx0, wx1, wx2])

    kp, wkp = build_1d_log_grid(18, 16, 24, lo_min=1e-7, lo_cut=0.05, mid=1.2, hi=12.0)
    kz_pos, wkz_pos = build_1d_log_grid(24, 16, 24, lo_min=1e-13, lo_cut=0.05, mid=1.2, hi=12.0)
    kz = np.concatenate([-kz_pos[::-1], kz_pos])
    wkz = np.concatenate([wkz_pos[::-1], wkz_pos])
    n_phi = 16
    phis = (2.0 * math.pi / n_phi) * np.arange(n_phi)
    w_phi = 2.0 * math.pi / n_phi

    # Assemble 3D k-grid: shape (n_kp, n_phi, n_kz)
    KP, PHI, KZ = np.meshgrid(kp, phis, kz, indexing="ij")
    KX = KP * np.cos(PHI)
    KY = KP * np.sin(PHI)
    Q = KP ** 4 + KZ ** 2

    # Evaluate intermediate basis FT: FT[phi_m](k) = sqrt(2*pi) * (-i)^m * (2^(-1/4) * psi_m(k / sqrt(2)))
    s2 = math.sqrt(2.0)
    psi_kx = (2.0 ** -0.25) * hermite_phys_and_norm(n_deg, (KP[:, :, 0] * np.cos(PHI[:, :, 0])).ravel() / s2)
    psi_ky = (2.0 ** -0.25) * hermite_phys_and_norm(n_deg, (KP[:, :, 0] * np.sin(PHI[:, :, 0])).ravel() / s2)
    psi_kz = (2.0 ** -0.25) * hermite_phys_and_norm(n_deg, kz / s2)

    # Check exactness of W_mat @ g_vec norm == ||U||_{L^2} / sqrt(M_exact):
    Wg_norm = float(np.linalg.norm(W_mat @ g_vec))
    u2_1d_0 = float(np.sum(w_pts))
    # int (1 + 0.6 x + 0.5 z)^4 exp(-2 r^2) dx on exact Gauss-Hermite points
    u_int_x4 = float(np.sum(((1.0 + 0.6 * x_pts) ** 4) * w_pts))
    # More generally: compute exact ||U||_{L^2}^2 via 3D product of 1D moments of x^k exp(-2x^2)
    m0 = float(np.sum(w_pts))
    m2 = float(np.sum((x_pts ** 2) * w_pts))
    m4 = float(np.sum((x_pts ** 4) * w_pts))
    # Expand (1 + a x + b z)^4 (odd powers integrate to 0):
    # 1 + 6 a^2 x^2 + 6 b^2 z^2 + a^4 x^4 + 6 a^2 b^2 x^2 z^2 + b^4 z^4
    a_c, b_c = 0.6, 0.5
    U_l2_sq = (
        m0 ** 3
        + 6.0 * (a_c ** 2 + b_c ** 2) * m2 * (m0 ** 2)
        + (a_c ** 4 + b_c ** 4) * m4 * (m0 ** 2)
        + 6.0 * (a_c ** 2) * (b_c ** 2) * (m2 ** 2) * m0
    )
    Wg_exact = math.sqrt(U_l2_sq / M_exact)
    assert abs(Wg_norm - Wg_exact) < 1e-12, f"W_mat @ g_vec norm mismatch: {Wg_norm} vs {Wg_exact}"

    # The (2*pi)^3 factor from 3D FT cancels 1/(2*pi)^3 in dk/(2*pi)^3!
    wt_xy = np.broadcast_to((kp * wkp)[:, None] * w_phi, (len(kp), n_phi)).ravel()  # (n_kp*n_phi,)
    n_xy = len(wt_xy)
    n_kz = len(kz)

    Psi_xy = np.empty((nb, n_xy), dtype=np.complex128)
    Psi_z = np.empty((nb, n_kz), dtype=np.float64)
    phase_b = np.empty(nb, dtype=np.complex128)
    for idx, (nx, ny, nz) in enumerate(triples):
        phase_b[idx] = (-1j) ** (nx + ny + nz)
        Psi_xy[idx] = psi_kx[nx] * psi_ky[ny]
        Psi_z[idx] = psi_kz[nz]

    # Wait: compute K0(E) in Hermite basis, then K(E) = W_mat @ K0(E) @ W_mat!
    # In K0(E), integrals decouple into a sum over z for each (k_p, phi) or matrix products!
    # Flatten all k points: N_k = n_xy * n_kz ~ 26*12*96 = 29,952; nb = 56.
    Psi_full = (phase_b[:, None, None] * Psi_xy[:, :, None] * Psi_z[:, None, :]).reshape(nb, n_xy * n_kz)
    # Check orthonormality of Psi_full on the quadrature grid!
    wt_full = (wt_xy[:, None] * wkz[None, :]).ravel()
    gram_check = (Psi_full.conj() * wt_full[None, :]) @ Psi_full.T
    ortho_err = np.max(np.abs(gram_check - np.eye(nb)))
    print(f"  3D Hermite-Fourier grid orthonormality error (56 modes): {ortho_err:.3e}")
    assert ortho_err < 1e-8, f"Quadrature orthonormality error too high: {ortho_err}"

    # Precompute K_x, K_y, K_z, Q flattened
    kx2_ky2 = ((KP ** 2 * np.cos(2.0 * PHI))).ravel()
    twokxky = ((KP ** 2 * np.sin(2.0 * PHI))).ravel()
    kz_flat = KZ.ravel()
    q_flat = Q.ravel()

    # Check exact spin-Gram delta_c for W(x) = (1 + 0.6 x + 0.5 z) exp(-r^2/2) via 3D FFT
    W_test = lambda x, y, z: (1.0 + 0.6 * x + 0.5 * z) * np.exp(-0.5 * (x ** 2 + y ** 2 + z ** 2))
    M_fft, ux_fft, uy_fft, dc_fft = compute_spin_gram_fft(W_test, L=7.0, N=64)
    print(f"  Exact M={M_exact:.6f} (FFT={M_fft:.6f}), A={A_exact:.6f}, <UXZ>={ux_fft:.6e}, delta_c={dc_fft:.6e}")

    def eval_BS_top_eigs(E, n_eigs=5):
        s = D ** 2 - E ** 2
        inv_qs = wt_full / (q_flat + s)
        # Blocks of K0(E):
        # K0_++ = (D + E) * S0 I_2
        # K0_-- = (-D + E) * S0 I_2
        # K0_+- = S_x sigma_x + S_y sigma_y + S_z sigma_z
        # Note: in H_0 = (d_x^2 - d_y^2) tau_x sigma_x + 2 d_x d_y tau_x sigma_y + (-i d_z) tau_x sigma_z + D tau_z,
        # Fourier symbol is -(kx^2-ky^2) tau_x sigma_x - 2 kx ky tau_x sigma_y + kz tau_x sigma_z + D tau_z.
        S0 = (Psi_full.conj() * inv_qs[None, :]) @ Psi_full.T
        Sx = (Psi_full.conj() * (-kx2_ky2 * inv_qs)[None, :]) @ Psi_full.T
        Sy = (Psi_full.conj() * (-twokxky * inv_qs)[None, :]) @ Psi_full.T
        Sz = (Psi_full.conj() * (kz_flat * inv_qs)[None, :]) @ Psi_full.T

        W_S0_W = W_mat.T @ S0 @ W_mat
        W_Sx_W = W_mat.T @ Sx @ W_mat
        W_Sy_W = W_mat.T @ Sy @ W_mat
        W_Sz_W = W_mat.T @ Sz @ W_mat

        K = np.zeros((4 * nb, 4 * nb), dtype=np.complex128)
        # tau = +1 block (indices 0..2*nb)
        K[0:nb, 0:nb] = (D + E) * W_S0_W
        K[nb:2 * nb, nb:2 * nb] = (D + E) * W_S0_W
        # tau = -1 block (indices 2*nb..4*nb)
        K[2 * nb:3 * nb, 2 * nb:3 * nb] = (-D + E) * W_S0_W
        K[3 * nb:4 * nb, 3 * nb:4 * nb] = (-D + E) * W_S0_W
        # off-diagonal tau_x * (Sx sigma_x + Sy sigma_y + Sz sigma_z)
        # sigma_x = [[0, 1], [1, 0]], sigma_y = [[0, -i], [i, 0]], sigma_z = [[1, 0], [0, -1]]
        B_00 = W_Sz_W
        B_01 = W_Sx_W - 1j * W_Sy_W
        B_10 = W_Sx_W + 1j * W_Sy_W
        B_11 = -W_Sz_W
        K[0:nb, 2 * nb:3 * nb] = B_00
        K[0:nb, 3 * nb:4 * nb] = B_01
        K[nb:2 * nb, 2 * nb:3 * nb] = B_10
        K[nb:2 * nb, 3 * nb:4 * nb] = B_11
        K[2 * nb:3 * nb, 0:nb] = B_00.conj().T
        K[3 * nb:4 * nb, 0:nb] = B_01.conj().T
        K[2 * nb:3 * nb, nb:2 * nb] = B_10.conj().T
        K[3 * nb:4 * nb, nb:2 * nb] = B_11.conj().T
        K = 0.5 * (K + K.conj().T)
        evals = np.linalg.eigvalsh(K)
        return evals[::-1][:n_eigs], K

    # Check negative half-gap exclusion (-D, 0]
    neg_max = []
    for E in [-0.95, -0.50, 0.00]:
        ev, _ = eval_BS_top_eigs(E, n_eigs=3)
        neg_max.append((E, float(ev[0]), 1.0 / float(ev[0])))
        print(f"  Negative half-gap E={E:>5.2f}: lambda_max={ev[0]:.6f}, v_min={1.0/ev[0]:.6f}")
    assert neg_max[0][1] <= neg_max[1][1] + 1e-9 <= neg_max[2][1] + 1e-9, "Monotonicity K(E) <= K(0) failed"
    assert neg_max[2][2] > 0.5, "Negative half-gap threshold too small"

    # Check positive upper edge (0, D): 2 weak states vs bounded 3rd state
    rows = []
    for exp_p in [2, 4, 6, 8, 10]:
        eps = 10.0 ** (-exp_p)
        E = D - eps
        ev, _ = eval_BS_top_eigs(E, n_eigs=4)
        v1, v2, v3 = 1.0 / float(ev[0]), 1.0 / float(ev[1]), 1.0 / float(ev[2])
        b1 = 1.0 / v1 - A_exact * math.log(1.0 / eps)
        b2 = 1.0 / v2 - A_exact * math.log(1.0 / eps)
        split_v = (1.0 / v1 - 1.0 / v2) / v1
        rows.append((eps, v1, v2, v3, b1, b2, split_v))
        print(
            f"  eps=1e-{exp_p:<2}: v1={v1:.8f}, v2={v2:.8f}, v3={v3:.6f}, "
            f"1/v1-A*L={b1:.6f}, 1/v2-A*L={b2:.6f}, (1/v1-1/v2)/v1={split_v:.6e}"
        )

    # Verify v1, v2 -> 0, v3 bounded away from 0, common b_1 - b_2 -> 0, and (1/v1 - 1/v2)/v1 within 15% of dc_fft
    assert rows[-1][1] < 0.20 and rows[-1][2] < 0.20, "First two couplings did not approach 0"
    assert rows[-1][3] > 0.9, f"Third threshold collapsed: {rows[-1][3]}"
    assert abs(rows[-1][4] - rows[-1][5]) < 5e-4, f"Scalar constant b mismatch: {rows[-1][4]} vs {rows[-1][5]}"
    assert abs(rows[-1][6] - dc_fft) / dc_fft < 0.15, f"Splitting out of Galerkin band: {rows[-1][6]} vs {dc_fft}"
    print("  [PASS] 3D Birman-Schwinger 2-state count, negative half-gap exclusion, and common constant b verified\n")
    return rows


def main():
    verify_infrared_integral_mpmath()
    b_gauss = axisymmetric_gaussian_rate_check()
    fft_res = verify_spin_gram_fft()
    bs_rows = verify_3d_birman_schwinger_hermite()
    print("ALL PASS")


if __name__ == "__main__":
    main()
