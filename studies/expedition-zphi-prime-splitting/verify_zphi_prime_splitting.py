#!/usr/bin/env python3
"""Exact checks of how the primes 2 and 5 behave in the golden integers Z[phi].

Z[phi] is the set of numbers a + b*phi with a, b ordinary integers and
phi^2 = phi + 1 (phi is the golden ratio). Every number here is stored as a
pair of Python ints, or as a triple (a, b, d) meaning (a + b*phi)/d. There
are no floats, no external packages and no bare `assert` statements.

Checks:
  A. The prime 2 is inert (stays prime) in Z[phi].
     A1. Z[phi]/(2) is a field with 4 elements, and x^2 + y^2 = 0 mod 2
         holds exactly when x = y mod 2.
     A2. x^2 + y^2 = 0 mod 4 holds exactly when x = 0 and y = 0 mod 2.
         So no point of the unit circle needs a power of 2 in its denominator.
     A3. 2 + 3*phi equals phi^4, has norm 1 and is not divisible by 2.
  B. The 120 unit icosians (vertices of the 600-cell), doubled so all
     coordinates lie in Z[phi], have squared norm exactly 4 and are closed
     under the quaternion product (14,400 products). 112 of them have at least
     3 coordinates not divisible by 2, so the 3-sphere does have points with a
     factor 2 in the denominator, unlike the circle.
  C. The prime 5 is ramified in Z[phi]: 5 = sqrt(5)^2 with sqrt(5) = 2*phi - 1,
     and Z[phi]/(sqrt 5) is the field with 5 elements, phi -> 3. For two exact
     golden boosts B1, B2, the commutator C = B1 B2 B1^-1 B2^-1 has tr(C^k)
     with lowest denominator exactly 25^k, and 25^k * tr(C^k) = 1 mod sqrt(5),
     for k = 1..8.
  D. Controls: deliberately broken inputs that the checks must reject.

Run:
  python3 -I -B verify_zphi_prime_splitting.py
Exit code 0 means every check passed. Output is deterministic JSON.
"""

from __future__ import annotations

import json
import math
import sys
from itertools import permutations, product


class CheckFailed(Exception):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise CheckFailed(msg)


# -----------------------------------------------------------------------------
# Exact Z[phi]: (a, b) means a + b*phi, with phi^2 = phi + 1
# -----------------------------------------------------------------------------

ZPhi = tuple[int, int]
ZERO: ZPhi = (0, 0)
ONE: ZPhi = (1, 0)
PHI: ZPhi = (0, 1)


def zp_add(x: ZPhi, y: ZPhi) -> ZPhi:
    return (x[0] + y[0], x[1] + y[1])


def zp_sub(x: ZPhi, y: ZPhi) -> ZPhi:
    return (x[0] - y[0], x[1] - y[1])


def zp_neg(x: ZPhi) -> ZPhi:
    return (-x[0], -x[1])


def zp_mul(x: ZPhi, y: ZPhi) -> ZPhi:
    a, b = x
    c, d = y
    # (a + b phi)(c + d phi) = ac + (ad + bc) phi + bd (phi + 1)
    return (a * c + b * d, a * d + b * c + b * d)


def zp_scale(k: int, x: ZPhi) -> ZPhi:
    return (k * x[0], k * x[1])


def zp_pow(x: ZPhi, n: int) -> ZPhi:
    out = ONE
    for _ in range(n):
        out = zp_mul(out, x)
    return out


def zp_norm(x: ZPhi) -> int:
    """Field norm N(a + b*phi) = (a + b*phi)(a + b*phi') = a^2 + a*b - b^2."""
    return x[0] * x[0] + x[0] * x[1] - x[1] * x[1]


def zp_mod(x: ZPhi, n: int) -> ZPhi:
    """Reduce both integer coordinates mod n (valid for ideals (n), n in Z)."""
    return (x[0] % n, x[1] % n)


def zp_str(x: ZPhi) -> str:
    sign = "-" if x[1] < 0 else "+"
    return f"{x[0]} {sign} {abs(x[1])}*phi"


# -----------------------------------------------------------------------------
# A. The inert prime 2
# -----------------------------------------------------------------------------

def check_inert_two() -> dict:
    # x^2 - x - 1 (the minimal polynomial of phi) has no root mod 2,
    # so 2 stays prime in Z[phi] and Z[phi]/(2) has 2^2 = 4 elements.
    roots_mod2 = [r for r in range(2) if (r * r - r - 1) % 2 == 0]
    require(roots_mod2 == [], "x^2 - x - 1 must have no root mod 2")

    f4 = [(a, b) for a in range(2) for b in range(2)]
    # Field: every nonzero residue has a multiplicative inverse mod 2.
    for x in f4:
        if x == ZERO:
            continue
        inverses = [y for y in f4 if zp_mod(zp_mul(x, y), 2) == ONE]
        require(len(inverses) == 1, f"{zp_str(x)} must have one inverse mod 2")

    # A1. x^2 + y^2 = 0 mod 2  <=>  x = y mod 2 (16 residue pairs).
    pairs_mod2 = 0
    for x in f4:
        for y in f4:
            s = zp_mod(zp_add(zp_mul(x, x), zp_mul(y, y)), 2)
            require((s == ZERO) == (x == y), f"mod 2 square sum fails at {x}, {y}")
            pairs_mod2 += 1

    # A2. x^2 + y^2 = 0 mod 4  <=>  x = 0 and y = 0 mod 2 (256 residue pairs).
    r4 = [(a, b) for a in range(4) for b in range(4)]
    pairs_mod4 = 0
    zero_sum_pairs_mod4 = 0
    for x in r4:
        for y in r4:
            s = zp_mod(zp_add(zp_mul(x, x), zp_mul(y, y)), 4)
            both_even = zp_mod(x, 2) == ZERO and zp_mod(y, 2) == ZERO
            require((s == ZERO) == both_even, f"mod 4 square sum fails at {x}, {y}")
            pairs_mod4 += 1
            if s == ZERO:
                zero_sum_pairs_mod4 += 1
    require(zero_sum_pairs_mod4 == 16, "exactly the 4 x 4 even pairs sum to 0 mod 4")

    # A3. 2 + 3*phi = phi^4, a unit (norm 1) not divisible by 2.
    alpha: ZPhi = (2, 3)
    require(zp_pow(PHI, 4) == alpha, "phi^4 must equal 2 + 3*phi")
    require(zp_norm(alpha) == 1, "N(2 + 3*phi) must be 1")
    require(zp_mod(alpha, 2) != ZERO, "2 + 3*phi must not be divisible by 2")

    return {
        "min_poly_roots_mod_2": roots_mod2,
        "quotient_by_2_size": len(f4),
        "quotient_by_2_is_field": True,
        "two_squares_zero_mod_2_iff_equal_mod_2": True,
        "two_squares_residue_pairs_checked_mod_2": pairs_mod2,
        "two_squares_zero_mod_4_iff_both_even": True,
        "two_squares_residue_pairs_checked_mod_4": pairs_mod4,
        "two_squares_zero_mod_4_pair_count": zero_sum_pairs_mod4,
        "unit_2_plus_3phi_equals_phi_pow_4": True,
        "unit_2_plus_3phi_norm": zp_norm(alpha),
        "unit_2_plus_3phi_divisible_by_2": False,
    }


# -----------------------------------------------------------------------------
# B. The 120 unit icosians on the 3-sphere
# -----------------------------------------------------------------------------

Quat = tuple[ZPhi, ZPhi, ZPhi, ZPhi]


def build_doubled_icosians() -> list[Quat]:
    """All 120 unit icosians, multiplied by 2 so every coordinate is in Z[phi]."""
    verts: list[Quat] = []
    # 8 of type (+-2, 0, 0, 0) and permutations.
    for pos in range(4):
        for s in (-2, 2):
            v: list[ZPhi] = [ZERO, ZERO, ZERO, ZERO]
            v[pos] = (s, 0)
            verts.append((v[0], v[1], v[2], v[3]))
    # 16 of type (+-1, +-1, +-1, +-1).
    for signs in product((-1, 1), repeat=4):
        verts.append(((signs[0], 0), (signs[1], 0), (signs[2], 0), (signs[3], 0)))
    # 96 even permutations of (0, +-1, +-phi, +-(phi - 1)).
    even_perms = [
        p for p in permutations(range(4))
        if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0
    ]
    require(len(even_perms) == 12, "there are 12 even permutations of 4 items")
    base: list[ZPhi] = [ZERO, ONE, PHI, (-1, 1)]
    for perm in even_perms:
        for s1, s2, s3 in product((-1, 1), repeat=3):
            signed = [ZERO, zp_scale(s1, base[1]), zp_scale(s2, base[2]), zp_scale(s3, base[3])]
            v = [signed[perm[k]] for k in range(4)]
            verts.append((v[0], v[1], v[2], v[3]))
    return verts


def quat_norm2(v: Quat) -> ZPhi:
    n2 = ZERO
    for c in v:
        n2 = zp_add(n2, zp_mul(c, c))
    return n2


def qmul_doubled(p: Quat, q: Quat) -> Quat:
    """Hamilton product of p/2 and q/2, doubled again: returns (p*q)/2."""
    a, b, c, d = p
    e, f, g, h = q
    r0 = zp_sub(zp_sub(zp_sub(zp_mul(a, e), zp_mul(b, f)), zp_mul(c, g)), zp_mul(d, h))
    r1 = zp_sub(zp_add(zp_add(zp_mul(a, f), zp_mul(b, e)), zp_mul(c, h)), zp_mul(d, g))
    r2 = zp_add(zp_add(zp_sub(zp_mul(a, g), zp_mul(b, h)), zp_mul(c, e)), zp_mul(d, f))
    r3 = zp_add(zp_sub(zp_add(zp_mul(a, h), zp_mul(b, g)), zp_mul(c, f)), zp_mul(d, e))
    out: list[ZPhi] = []
    for r in (r0, r1, r2, r3):
        require(zp_mod(r, 2) == ZERO, f"icosian product coordinate {r} not divisible by 2")
        out.append((r[0] // 2, r[1] // 2))
    return (out[0], out[1], out[2], out[3])


def check_icosians(verts: list[Quat]) -> dict:
    require(len(verts) == 120, "expected 120 vertices")
    require(len(set(verts)) == 120, "expected 120 distinct vertices")
    for v in verts:
        require(quat_norm2(v) == (4, 0), f"vertex {v} squared norm is not exactly 4")

    vset = set(verts)
    products = 0
    for p in verts:
        for q in verts:
            require(qmul_doubled(p, q) in vset, f"product of {p} and {q} leaves the set")
            products += 1

    hist: dict[int, int] = {}
    escape = 0
    for v in verts:
        odd = sum(1 for c in v if zp_mod(c, 2) != ZERO)
        hist[odd] = hist.get(odd, 0) + 1
        if odd >= 3:
            escape += 1
    require(hist == {0: 8, 3: 96, 4: 16}, f"odd-coordinate histogram {hist} unexpected")
    require(escape == 112, f"expected 112 vertices with >= 3 odd coordinates, got {escape}")

    return {
        "vertex_count": len(verts),
        "squared_norm_of_every_doubled_vertex": zp_str((4, 0)),
        "closure_products_checked": products,
        "closed_under_quaternion_product": True,
        "coordinates_not_divisible_by_2_histogram": {str(k): hist[k] for k in sorted(hist)},
        "vertices_with_at_least_3_coordinates_not_divisible_by_2": escape,
    }


# -----------------------------------------------------------------------------
# C. The ramified prime 5 and exact golden boosts
# -----------------------------------------------------------------------------

# Exact Q(phi): (a, b, d) means (a + b*phi)/d, d > 0, gcd(|a|, |b|, d) = 1.
# With that reduction, d is the smallest positive integer that clears the
# denominator, so it is a canonical "denominator".
QPhi = tuple[int, int, int]
Q0: QPhi = (0, 0, 1)
Q1: QPhi = (1, 0, 1)


def qp(a: int, b: int, d: int) -> QPhi:
    require(d != 0, "zero denominator in Q(phi)")
    if d < 0:
        a, b, d = -a, -b, -d
    g = math.gcd(math.gcd(abs(a), abs(b)), d)
    return (a // g, b // g, d // g)


def qp_add(x: QPhi, y: QPhi) -> QPhi:
    return qp(x[0] * y[2] + y[0] * x[2], x[1] * y[2] + y[1] * x[2], x[2] * y[2])


def qp_sub(x: QPhi, y: QPhi) -> QPhi:
    return qp(x[0] * y[2] - y[0] * x[2], x[1] * y[2] - y[1] * x[2], x[2] * y[2])


def qp_mul(x: QPhi, y: QPhi) -> QPhi:
    p = zp_mul((x[0], x[1]), (y[0], y[1]))
    return qp(p[0], p[1], x[2] * y[2])


def qp_str(x: QPhi) -> str:
    return f"({zp_str((x[0], x[1]))})/{x[2]}"


Mat = list[list[QPhi]]


def mat_mul(A: Mat, B: Mat) -> Mat:
    n = len(A)
    out: Mat = []
    for i in range(n):
        row: list[QPhi] = []
        for j in range(n):
            acc = Q0
            for k in range(n):
                acc = qp_add(acc, qp_mul(A[i][k], B[k][j]))
            row.append(acc)
        out.append(row)
    return out


def mat_transpose(A: Mat) -> Mat:
    return [[A[j][i] for j in range(len(A))] for i in range(len(A))]


def mat_diag(entries: list[QPhi]) -> Mat:
    n = len(entries)
    return [[entries[i] if i == j else Q0 for j in range(n)] for i in range(n)]


def mat_trace(A: Mat) -> QPhi:
    acc = Q0
    for i in range(len(A)):
        acc = qp_add(acc, A[i][i])
    return acc


I4: Mat = mat_diag([Q1, Q1, Q1, Q1])

# L = |p|^2 = phi + 2 for both boost directions below; 1/L = (3 - phi)/5.
L_QP: QPhi = (2, 1, 1)
INV_L: QPhi = (3, -1, 5)
GAMMA: QPhi = (-1, 2, 2)  # sqrt(5)/2 = (2*phi - 1)/2
HALF: QPhi = (1, 0, 2)
# Quadratic form preserved by the boosts: -T^2 + L*(y1^2 + y2^2 + y3^2).
FORM: Mat = mat_diag([(-1, 0, 1), L_QP, L_QP, L_QP])


def make_boost(pvec: tuple[ZPhi, ZPhi, ZPhi]) -> Mat:
    """Boost in coordinates (T, y1, y2, y3) along p, with |p|^2 = L:
       T' = gamma*T + (p . y)/2
       y' = y + (gamma - 1) p (p . y)/L + p T/(2L)
    """
    p_qp = [(x[0], x[1], 1) for x in pvec]
    n2 = Q0
    for c in p_qp:
        n2 = qp_add(n2, qp_mul(c, c))
    require(n2 == L_QP, "boost direction must have |p|^2 = phi + 2")
    require(qp_mul(L_QP, INV_L) == Q1, "1/L must be the inverse of L")
    M: Mat = [[Q0 for _ in range(4)] for _ in range(4)]
    M[0][0] = GAMMA
    coeff = qp_mul(qp_sub(GAMMA, Q1), INV_L)
    for j in range(3):
        M[0][j + 1] = qp_mul(HALF, p_qp[j])
        M[j + 1][0] = qp_mul(qp_mul(HALF, INV_L), p_qp[j])
    for i in range(3):
        for j in range(3):
            val = qp_mul(coeff, qp_mul(p_qp[i], p_qp[j]))
            if i == j:
                val = qp_add(Q1, val)
            M[i + 1][j + 1] = val
    return M


def residue_mod_sqrt5(x: ZPhi, phi_image: int = 3) -> int:
    """Image of a + b*phi in Z[phi]/(sqrt 5) = F_5, sending phi to phi_image."""
    return (x[0] + phi_image * x[1]) % 5


def check_residue_map(phi_image: int) -> None:
    """phi -> phi_image defines a ring map Z[phi] -> F_5 killing sqrt(5)."""
    require((phi_image * phi_image - phi_image - 1) % 5 == 0,
            f"phi -> {phi_image} must satisfy phi^2 = phi + 1 mod 5")
    require(residue_mod_sqrt5((-1, 2), phi_image) == 0,
            f"phi -> {phi_image} must send sqrt(5) = 2*phi - 1 to 0")


def check_ramified_five(k_max: int = 8) -> dict:
    sqrt5: ZPhi = (-1, 2)
    require(zp_mul(sqrt5, sqrt5) == (5, 0), "(2*phi - 1)^2 must equal 5")
    require(abs(zp_norm(sqrt5)) == 5, "|N(sqrt 5)| must be 5, so the quotient has 5 elements")
    # x^2 - x - 1 = (x - 3)^2 mod 5: one double root, the mark of ramification.
    roots_mod5 = [r for r in range(5) if (r * r - r - 1) % 5 == 0]
    require(roots_mod5 == [3], "x^2 - x - 1 must have the single root 3 mod 5")
    for c in range(5):
        require((c * c - c - 1 - (c - 3) * (c - 3)) % 5 == 0, "x^2 - x - 1 = (x - 3)^2 mod 5")
    check_residue_map(3)

    p1: tuple[ZPhi, ZPhi, ZPhi] = (ZERO, ONE, PHI)   # (0, 1, phi)
    p2: tuple[ZPhi, ZPhi, ZPhi] = (PHI, ZERO, ONE)   # (phi, 0, 1)
    m1 = (zp_neg(p1[0]), zp_neg(p1[1]), zp_neg(p1[2]))
    m2 = (zp_neg(p2[0]), zp_neg(p2[1]), zp_neg(p2[2]))
    B1, B2, B1i, B2i = make_boost(p1), make_boost(p2), make_boost(m1), make_boost(m2)

    for name, B in (("B1", B1), ("B2", B2), ("B1_inv", B1i), ("B2_inv", B2i)):
        require(mat_mul(mat_mul(mat_transpose(B), FORM), B) == FORM,
                f"{name} must preserve -T^2 + (phi + 2)|y|^2")
    require(mat_mul(B1, B1i) == I4, "B(p1) B(-p1) must be the identity")
    require(mat_mul(B2, B2i) == I4, "B(p2) B(-p2) must be the identity")

    C = mat_mul(mat_mul(B1, B2), mat_mul(B1i, B2i))

    Ck = I4
    traces: list[str] = []
    denominators: list[int] = []
    residues: list[int] = []
    for k in range(1, k_max + 1):
        Ck = mat_mul(Ck, C)
        tr = mat_trace(Ck)
        require(tr[2] == 25 ** k, f"tr(C^{k}) denominator {tr[2]} is not 25^{k}")
        res = residue_mod_sqrt5((tr[0], tr[1]))
        require(res == 1, f"25^{k} tr(C^{k}) mod sqrt(5) is {res}, not 1")
        traces.append(qp_str(tr))
        denominators.append(tr[2])
        residues.append(res)

    return {
        "sqrt5_equals_2phi_minus_1": True,
        "min_poly_roots_mod_5": roots_mod5,
        "min_poly_is_square_mod_5": "(x - 3)^2",
        "residue_map_phi_to": 3,
        "boost_directions": ["(0, 1, phi)", "(phi, 0, 1)"],
        "boosts_preserve_form": "-T^2 + (phi + 2)(y1^2 + y2^2 + y3^2)",
        "boost_inverse_is_boost_of_negated_direction": True,
        "commutator": "C = B1 B2 B1^-1 B2^-1",
        "k_range": [1, k_max],
        "trace_C_pow_k": traces,
        "trace_C_pow_k_denominators": denominators,
        "trace_C_pow_k_denominator_equals_25_pow_k": True,
        "scaled_trace_residue_mod_sqrt5": residues,
    }


# -----------------------------------------------------------------------------
# D. Controls: broken inputs must be rejected
# -----------------------------------------------------------------------------

def must_fail(fn) -> bool:
    try:
        fn()
    except CheckFailed:
        return True
    return False


def run_controls(verts: list[Quat]) -> dict:
    def bad_vertex() -> None:
        broken = list(verts)
        v = broken[30]
        broken[30] = ((v[0][0] + 2, v[0][1]), v[1], v[2], v[3])
        for w in broken:
            require(quat_norm2(w) == (4, 0), "squared norm 4")

    def missing_vertex() -> None:
        subset = set(verts[:-1])
        for p in verts[:-1]:
            for q in verts[:-1]:
                require(qmul_doubled(p, q) in subset, "closure")

    def wrong_residue_map() -> None:
        check_residue_map(2)

    def wrong_denominator() -> None:
        tr = qp(7, 3, 25)
        require(tr[2] == 25 ** 2, "denominator 25^2")

    def wrong_form() -> None:
        B = make_boost((ZERO, ONE, PHI))
        euclid = mat_diag([(-1, 0, 1), Q1, Q1, Q1])
        require(mat_mul(mat_mul(mat_transpose(B), euclid), B) == euclid, "form")

    controls = {
        "perturbed_vertex_rejected": must_fail(bad_vertex),
        "icosians_minus_one_vertex_not_closed": must_fail(missing_vertex),
        "residue_map_phi_to_2_rejected": must_fail(wrong_residue_map),
        "wrong_denominator_rejected": must_fail(wrong_denominator),
        "boost_does_not_preserve_plain_minkowski_form": must_fail(wrong_form),
    }
    for name, ok in controls.items():
        require(ok, f"control {name} was not rejected")
    return controls


def main() -> int:
    try:
        verts = build_doubled_icosians()
        report = {
            "A_inert_prime_2": check_inert_two(),
            "B_icosians_on_3_sphere": check_icosians(verts),
            "C_ramified_prime_5": check_ramified_five(),
            "D_controls": run_controls(verts),
            "status": "PASS",
        }
    except CheckFailed as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
