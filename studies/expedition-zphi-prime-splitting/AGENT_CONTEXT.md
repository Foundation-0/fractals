# Agent context: golden integers, inert 2, ramified 5

## Files

| File | Role |
|---|---|
| `verify_zphi_prime_splitting.py` | Verifier. Python 3.10+, standard library only, exact ints, no floats, no bare `assert`. |
| `zphi_prime_splitting_certificate.json` | Verifier stdout, byte for byte. |
| `README.md` | Plain-language and technical description. |
| `WHY_PEEL.md` | Reason chain and falsifiers for each result. |

## Exact claims (all checked by the verifier)

Notation: Z[phi], phi^2 = phi + 1. Golden fractions are (a + b*phi)/d with gcd(a, b, d) = 1, d > 0.

| Key in JSON | Claim |
|---|---|
| `A_inert_prime_2.quotient_by_2_is_field` | Z[phi]/(2) has 4 elements and is a field. |
| `A_inert_prime_2.two_squares_zero_mod_2_iff_equal_mod_2` | x^2 + y^2 = 0 mod 2 iff x = y mod 2 (16 residue pairs). |
| `A_inert_prime_2.two_squares_zero_mod_4_iff_both_even` | x^2 + y^2 = 0 mod 4 iff x = y = 0 mod 2 (256 residue pairs). Implies: unit circle points over Z[phi][1/2] lie in Z[phi]^2 (proof in README, not a computation). |
| `A_inert_prime_2.unit_2_plus_3phi_*` | 2 + 3*phi = phi^4, norm 1, not divisible by 2. |
| `B_icosians_on_3_sphere.*` | 120 doubled unit icosians, squared norm exactly 4, closed under the quaternion product (14,400 products). Odd-coordinate histogram {0: 8, 3: 96, 4: 16}; 112 have at least 3 coordinates not divisible by 2. |
| `C_ramified_prime_5.min_poly_*`, `residue_map_phi_to` | (2*phi - 1)^2 = 5; x^2 - x - 1 = (x - 3)^2 mod 5; phi -> 3 is a ring map Z[phi] -> F_5 killing sqrt 5. |
| `C_ramified_prime_5.boosts_preserve_form` | B(p) preserves -T^2 + (phi + 2)|y|^2 for p in {p1, p2, -p1, -p2}; B(p) B(-p) = I. p1 = (0, 1, phi), p2 = (phi, 0, 1). |
| `C_ramified_prime_5.trace_C_pow_k_denominators` | C = B1 B2 B1^-1 B2^-1. For k = 1..8, lowest denominator of tr(C^k) is 25^k. |
| `C_ramified_prime_5.scaled_trace_residue_mod_sqrt5` | For k = 1..8, 25^k tr(C^k) = 1 mod sqrt 5. |
| `D_controls.*` | Five broken inputs are each rejected. |

## Commands

```bash
cd studies/expedition-zphi-prime-splitting
python3 -I -B verify_zphi_prime_splitting.py
python3 -I -O -B verify_zphi_prime_splitting.py
python3 -I -B -W error verify_zphi_prime_splitting.py
python3 -I -B verify_zphi_prime_splitting.py | sha256sum
```

## Expected output

- Exit code 0, JSON on stdout with `"status": "PASS"`.
- stdout SHA-256: `0907a6c68ebd1f5366894c581658b24fc870e7a232d0b07b35ac897cb41cb71e` (identical in all three modes on Python 3.12.16).
- Runtime: about 0.1 s.
- On any failed check: `FAIL: <message>` on stderr, exit code 1.

## Limits

- Trace denominators and residues: k = 1..8 only, one pair of boost directions only. Not proved for all k.
- The circle statement covers denominators that are powers of 2 only.
- 2 inert and 5 ramified in Q(sqrt 5) are standard facts. The folder checks consequences; it does not claim them as new.
- No dependence on other files in this repository.
