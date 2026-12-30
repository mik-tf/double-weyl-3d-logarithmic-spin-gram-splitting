#!/usr/bin/env python3
"""Independent crosscheck runner (50-digit infrared integral and 3D FFT spin-Gram checks)."""

import verify_double_weyl


def main():
    verify_double_weyl.verify_infrared_integral_mpmath()
    verify_double_weyl.verify_spin_gram_fft()
    print("CROSSCHECK PASS")


if __name__ == "__main__":
    main()
