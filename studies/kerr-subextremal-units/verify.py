"""Which units occur at the leading Kerr threshold? All spins here are rational."""

from collections import Counter
from fractions import Fraction as Q
import json
from math import gcd, isqrt
from pathlib import Path
import sys


checks = Counter()


def check(condition, label):
    if not condition:
        raise AssertionError(label)
    checks[label] += 1


def root(q):
    """Nonnegative rational square root, if there is one."""
    if q >= 0:
        a, b = isqrt(q.numerator), isqrt(q.denominator)
        if a*a == q.numerator and b*b == q.denominator:
            return Q(a, b)
    return None


def spin(t):
    if not 0 < t < 1:
        raise ValueError("use the open outer horizon chart")
    return 2*t/(1 + t*t)


def positive_count(n, m, chi):
    z = Q(32, 27)*Q(n, m)**2
    if z > 1:
        return 2
    return 2*int(chi**2 < 4*z/(1+z)**2)


def sign(a, b, d):
    """Sign of a + b sqrt(d) with d positive and nonsquare."""
    if not b:
        return (a > 0) - (a < 0)
    if b < 0:
        return -sign(-a, -b, d)
    return 1 if a >= 0 or b*b*d > a*a else -1


def quadratic(k, e, n, side):
    d = k*k - 4*e
    check(d > 0 and root(d) is None, "minimal quadratic")
    if sign(k, side, d) < 0:
        branch = "negative"
    elif sign(3*(k*k+d) - 8*n*n, 6*k*side, d) < 0:
        branch = "lower"
    else:
        branch = "upper"
    return [k, e, side, branch]


def classify(n, m, chi):
    """Return all quadratic unit roots and the cubic unit norm, if any."""
    if any(type(v) not in (int, Q) for v in (n, m, chi)):
        raise TypeError("exact rational inputs required")
    n, m, chi = map(Q, (n, m, chi))
    if n <= 0 or m <= 0 or not 0 < chi < 1:
        raise ValueError("positive labels and subextremal spin required")
    L, C = 2*n*n, n*n*m
    s = root(1 - chi**2)
    units = []
    if s is not None:
        t = chi/(1+s)
        q = C*t
        if q.denominator == 1:
            for e in (-1, 1):
                k = e*int(q)
                if k*k == L+e:
                    units.extend(quadratic(k, e, n, side) for side in (-1, 1))
        if q == 1 and n.denominator == 1 and n > 1:
            return units, -1
    else:
        for e in (-1, 1):
            square = ((L+e)**2 - e*C*C)/L
            K = root(square)
            if not K or K.denominator != 1 or square <= 4*e:
                continue
            A = L+e-square
            for k in (-int(K), int(K)):
                if A and k*(A+2*e)*chi == 2*C:
                    side = -1 if A > 0 else 1
                    units.append(quadratic(k, e, n, side))
    return units, None


def pell_rows():
    rows = []
    prev_K, prev_n = 1, 0
    K, n = 1, 1
    blocks = []
    for j in range(1, 33):
        e = (-1)**j
        check(K*K - 2*n*n == e, "signed Pell recurrence")
        check(K % 2 == 1 and n % 2 == j % 2, "parity")
        check((2*n-K, K-n) == (prev_K, prev_n), "descent")
        if 1 < n <= 30:
            blocks.append([n, K, e])
        labels = range(1, n+1) if n <= 30 else (1, n)
        for m in labels:
            t = Q(K, n*n*m)
            if t == 1:
                check((n, m) == (1, 1), "excluded endpoint")
                continue
            chi = spin(t)
            s = (1-t*t)/(1+t*t)
            check(0 < s < 1 and s*s+chi*chi == 1 and chi == t*(1+s),
                  "horizon chart")
            r = -e*K
            check(e-r*r == -2*n*n and -r*e == n*n*m*t, "factorisation")
            delta = 32*n**6 - 27*K*K
            check(delta == (K*K-4*e)*(3*K*K-2*n*n)**2 and delta > 0,
                  "discriminant")
            check(positive_count(Q(n), Q(m), chi) == 2, "below fold")
            expected = ([[K, 1, -1, "lower"], [K, 1, 1, "upper"]] if e == 1
                        else [[-K, -1, -1, "negative"], [-K, -1, 1, "lower"]])
            check(classify(n, m, chi) == (expected, None), "Pell branch")
            if n <= 30:
                rows.append(dict(n=n, m=m, t=str(t), chi=str(chi), horizon_radical=str(s),
                                 quadratic=[1, r, e], rational_root=r, norm=e))
        prev_K, prev_n = K, n
        K, n = K + 2*n, K + n
    check(blocks == [[2, 3, 1], [5, 7, -1], [12, 17, 1], [29, 41, -1]],
          "blocks through 30")
    check(Counter(row["norm"] for row in rows) == {1: 14, -1: 34}, "48 labels")
    return rows


def cubic_rows():
    count = 0
    for n in range(2, 31):
        for m in range(1, n+1):
            t = Q(1, n*n*m)
            chi = spin(t)
            check(classify(n, m, chi) == ([], -1), "cubic locus")
            check(all(x**3 - 2*n*n*x + 1 for x in (-1, 1)), "no linear factor")
            check(positive_count(Q(n), Q(m), chi) == 2, "cubic branches")
            count += 1
    check(count == 464, "cubic count")
    return count


def irrational_chart():
    rows = []
    m, K = 1, 1
    for j in range(16):
        check(m*m - 2*K*K == -1, "second Pell equation")
        if j:
            chi = Q(2*m, K*(K*K+1))
            check(root(1-chi*chi) is None, "irrational horizon")
            check(classify(1, m, chi) == ([[-K, -1, 1, "lower"]], None),
                  "extended integer labels")
            check(positive_count(Q(1), Q(m), chi) == 2, "accessible fold")
            if j <= 3:
                rows.append([1, m, str(chi), -K, -1, 1, "lower"])
        m, K = 3*m + 4*K, 2*m + 3*K
    check(rows[0][:3] == [1, 7, "7/65"], "first irrational chart")
    rows.extend([
        [4, "17/16", "17/25", 5, 1, -1, "lower"],
        [7, "1/49", "1/5", 10, 1, 1, "upper"],
        ["1/4", 6, "2/47", -3, 1, 1, "negative"],
        ["1/2", 2, "2/7", -1, -1, 1, "upper"],
    ])
    for a, b, c, *expected in rows:
        n, m, chi = map(Q, (a, b, c))
        check(root(1-chi*chi) is None and classify(n, m, chi) == ([expected], None),
              "quadratic chart examples")
        k, e = expected[:2]
        w, z, y = 2*n + 1/n, 2*n - 1/n, n*m
        X = w*w if e == 1 else -z*z
        check(X*(X-8)*(X-2*e*k*k) == (w*z*y)**2 and X-2*e*k*k == y*y,
              "elliptic image")
        check((w+z)/4 == n and (w-z)/4 == 1/(2*n), "inverse coordinates")
        A = 2*n*n + e - k*k
        trace = k*(A+2*e)
        norm = e*((2*n*n+e)**2 - 2*n*n*k*k)
        check(trace**2 - 4*norm == A*A*(k*k-4*e), "trace discriminant")
        check(norm == (n*n*m)**2 and trace*chi == 2*n*n*m, "trace and norm")
    return rows


def residues():
    for a in range(3):
        for b in range(3):
            if a or b:
                check(-(2*a*a-b*b)**2 % 3 == 2, "trace divisible by three")
    for a in range(16):
        for b in range(16):
            if a % 2 or b % 2:
                for k in range(0, 16, 2):
                    value = 2*k*k*a*a*b*b - (2*a*a-b*b)**2
                    check(value % 16 not in (0, 1, 4, 9), "even negative norm trace")
    for n in range(2, 31):
        for e in (-1, 1):
            for k in range(1, 2*n+2):
                N = e*((2*n*n+e)**2 - 2*n*n*k*k)
                check(N % (n*n) == e % (n*n) != 0, "integer norm obstruction")
    excluded = {}
    for d in (-6, -3, -1, 2, 3, 6):
        modulus = 9 if d % 3 == 0 else 16
        squares = {i*i % modulus for i in range(modulus)}
        for u in range(modulus):
            for v in range(modulus):
                if gcd(u, v, modulus) == 1:
                    f = d*u**4 + 20*u*u*v*v + (36//d)*v**4
                    check(f % modulus not in squares, "trace four descent")
        excluded[str(d)] = modulus
    return excluded


def controls(rows):
    empty = ([], None)
    for row in rows:
        n, m, t, chi = row["n"], row["m"], Q(row["t"]), Q(row["chi"])
        for direction in (-1, 1):
            nearby = chi + Q(direction, 100*chi.denominator)
            check(root(1-nearby**2) is None and classify(n, m, nearby) == empty,
                  "off circle parametrisation")
            shifted = t + Q(direction, 100*n*n*m)
            check(classify(n, m, spin(shifted)) == empty, "rational chart neighbours")
        check(2/t/(1+1/t**2) == chi and 1/t > 1, "same spin wrong sheet")
    for bad in (Q(0), Q(1), Q(4, 3), Q(-3, 4)):
        try:
            spin(bad)
        except ValueError:
            continue
        raise AssertionError("accepted wrong sheet")
    check(classify(1, 2, Q(4, 5)) == ([[-1, -1, -1, "negative"],
                                        [-1, -1, 1, "lower"]], None), "golden exception")
    check(classify(Q(3, 2), 1, spin(Q(4, 9))) == empty, "nonintegral monic cubic")
    check(classify(1, 1, Q(2, 3)) == empty, "degree six control")
    check(positive_count(Q(1), Q(7), Q(1, 2)) == 0, "above fold")
    check(positive_count(Q(2), Q(1), Q(24, 25)) == 2, "unreachable fold")


def certificate():
    checks.clear()
    rows = pell_rows()
    cubics = cubic_rows()
    examples = irrational_chart()
    excluded = residues()
    controls(rows)
    return dict(checks=sum(checks.values()), by_test=dict(checks),
                polynomial=["1", "0", "-2 n^2", "n^2 m t"],
                discriminant="n^4 (32 n^2 - 27 m^2 t^2)",
                quadratic_counts={"norm +1": 14, "norm -1": 34},
                slice="1 <= m <= n <= 30, integer labels, 0 < chi < 1 rational",
                quadratic=rows, cubic_count=cubics, cubic_t="1/(n^2 m), n >= 2",
                irrational_t_columns=["n", "m", "chi", "trace", "norm", "side", "branch"],
                irrational_t_examples=examples, trace_four_exclusions=excluded)


if __name__ == "__main__":
    data = (json.dumps(certificate(), sort_keys=True, indent=2) + "\n").encode()
    if sys.argv[1:] == []:
        if data != Path(__file__).with_name("CERT.json").read_bytes():
            raise AssertionError("certificate mismatch")
    elif sys.argv[1:] != ["--emit"]:
        raise SystemExit("usage: verify.py [--emit]")
    sys.stdout.buffer.write(data)
