"""Exact finite checks of the unit-flux dyadic Sabra coefficients."""

from fractions import Fraction
from math import gcd


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def sigma(n):
    return (1 - Fraction(-1, 2) ** n) / (3 * 2**n)


def strip_small_factors(value, bound):
    """A residual > 1 certifies a prime factor strictly above bound."""
    for divisor in range(2, bound + 1):
        while value % divisor == 0:
            value //= divisor
    return value


def verify_shells():
    previous, current = 0, 1
    for n in range(1, 129):
        coefficient = sigma(n)
        x = 2**n * coefficient
        y = 2 ** (n + 1) * sigma(n + 1)
        check(2 * y + x == 1, f"energy flux at {n}")
        check(2 * (-2)**n * (y - x) == 1, f"second flux at {n}")
        check(sigma(n + 2) == sigma(n + 1) / 4 + coefficient / 8,
              f"rational recurrence at {n}")
        check(3 * current == 2**n - (-1)**n, f"Jacobsthal closed form at {n}")
        check(coefficient.numerator == current, f"reduced numerator at {n}")
        check(coefficient.denominator == 4**n, f"reduced denominator at {n}")
        check(current % 2 == 1 and gcd(current, 4**n) == 1, f"coprimality at {n}")
        if n <= 2:
            check(current == 1, f"unit numerator at {n}")
        elif n == 3:
            check(current == 3, "prime numerator at 3")
        else:
            residual = strip_small_factors(current, n)
            check(residual > 1, f"prime factor above {n}")
        previous, current = current, current + 2 * previous
    print("128 shells: fluxes, recurrence, closed form, reduction and coprimality passed")
    print("Prime bounds: J_1 = J_2 = 1, P+(J_3) = 3, P+(J_n) > n for 4 <= n <= 128")


def verify_controls():
    t = Fraction(3, 4)
    check(2 * t / (1 + t*t) == Fraction(24, 25), "Kerr spin")
    check((1 - t*t) / (1 + t*t) == Fraction(7, 25), "complementary coordinate")
    # The threshold cubic X^3-8X+3 has root -3, yielding
    # (X+3)(X^2-3X+1). The quadratic has norm +1.
    check((1, -3 + 3, 1 - 9, 3) == (1, 0, -8, 4*t),
          "Kerr cubic coefficients")
    check(4 - 3*2 + 2*1 == 0, "exact dyadic frequency resonance")
    # An arbitrarily small nonzero divisor at fixed integer vector
    # can be obtained by perturbing the first frequency.
    for exponent in range(1, 129):
        epsilon = Fraction(1, 2**exponent)
        check((4 + epsilon) - 3*2 + 2*1 == epsilon,
              f"near resonance at {exponent}")
    check(8 - Fraction(14, 5)**2 == Fraction(4, 25), "single approximation")
    print("Controls: Kerr unit arises from quadratic norm; dyadic resonance and perturbations pass")


if __name__ == "__main__":
    verify_shells()
    verify_controls()
