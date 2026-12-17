"""Reconstruct the census from the two embeddings of each possible unit."""

from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json


total = 0


def require(ok, message):
    global total
    if not ok:
        raise AssertionError(message)
    total += 1


def multiply(x, y, d):
    a, b = x
    c, f = y
    return a*c + b*f*d, a*f + b*c


def positive(pair, d):
    a, b = pair
    if b == 0:
        return a > 0
    if a == 0 or (a > 0) == (b > 0):
        return b > 0
    return (a*a > d*b*b) == (a > 0)


def evaluate(n, k, e, side):
    # Work with twice alpha to keep the trace scan integral.
    d = k*k - 4*e
    x = (k, side)
    square = multiply(x, x, d)
    cube = multiply(square, x, d)
    target = tuple(8*n*n*u-v for u, v in zip(x, cube))
    slope = (8*n*n-3*square[0], -3*square[1])
    branch = "negative"
    if positive(x, d):
        branch = "lower" if positive(slope, d) else "upper"
    return target, branch


def census():
    found = []
    for n in range(1, 31):
        bound = n*n + 2*n + 2
        for k in range(-bound, bound+1):
            for e in (-1, 1):
                d = k*k-4*e
                if d <= 0 or isqrt(d)**2 == d:
                    continue
                (a, b), branch = evaluate(n, k, e, 1)
                if b:
                    # Both targets would have to be positive, with product (8 n^2 m)^2.
                    norm = multiply((a, b), (a, -b), d)[0]
                    require(a <= 0 or norm <= 0 or isqrt(norm)**2 != norm
                            or isqrt(norm) % (8*n*n) != 0 or isqrt(norm) > 8*n**3,
                            "unexpected irrational chart hit")
                    continue
                if a <= 0:
                    continue
                other, second = evaluate(n, k, e, -1)
                require(other == (a, 0) and "lower" in (branch, second), "lower embedding")
                r = -k
                require(8*r**3 - 16*n*n*r + a == 0, "remaining root")
                for m in range(1, n+1):
                    t = Q(a, 8*n*n*m)
                    if t >= 1:
                        continue
                    u, v = t.denominator, t.numerator
                    found.append(dict(n=n, m=m, chi=str(Q(2*u*v, u*u+v*v)), t=str(t),
                                      horizon_radical=str(Q(u*u-v*v, u*u+v*v)),
                                      quadratic=[1, -k, e], rational_root=r, norm=e))
    return found


def check_sheet(rows):
    for n, m, chi, k, e, side, wanted in rows:
        n, m, chi = map(Q, (n, m, chi))
        d = k*k-4*e
        for choice in (-1, 1):
            (a, b), branch = evaluate(n, k, e, choice)
            t = a/(8*n*n*m), b/(8*n*n*m)
            square = multiply(t, t, d)
            require(chi*(1+square[0]) == 2*t[0] and chi*square[1] == 2*t[1],
                    "spin equation")
            require(positive(t, d) and t[1] != 0, "positive irrational t")
            if positive((1-t[0], -t[1]), d):
                require(choice == side and branch == wanted, "outer horizon")
            else:
                require(choice != side, "reciprocal horizon")


def check_cubics():
    count = 0
    for n in range(1, 31):
        for m in range(1, n+1):
            for c in (-1, 1):
                if not 0 < c < n*n*m:
                    continue
                # Evaluate the polynomial at both possible rational roots.
                def f(x):
                    return x*(x*x-2*n*n)+c

                if f(-1)*f(1):
                    require(f(-2*n) < 0 < f(0) and f(1) < 0 < f(2*n),
                            "three real cubic embeddings")
                    count += 1
    return count


def main():
    record = json.loads(Path(__file__).with_name("CERT.json").read_bytes())
    rows = census()
    require(rows == record["quadratic"] and len(rows) == 48, "full table")
    check_sheet(record["irrational_t_examples"])
    count = check_cubics()
    require(count == record["cubic_count"] == 464, "cubic count")
    print(json.dumps(dict(crosschecks=total, quadratic=len(rows), cubic=count), sort_keys=True))


if __name__ == "__main__":
    main()
