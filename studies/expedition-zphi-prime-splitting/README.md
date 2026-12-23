# How the primes 2 and 5 behave in the golden integers

This folder holds one exact check, written in plain Python, about numbers built from the golden ratio.
It shows that halving can never produce a new point on a golden circle, that it can on the golden 3-sphere (the 600-cell), and how the prime 5 shows up in golden Lorentz boosts.
It is for anyone who builds geometry with exact golden-ratio coordinates and wants to know which denominators can appear.

## Plain-language layer

**The numbers.** The golden ratio is phi = (1 + sqrt 5)/2, about 1.618. It satisfies phi^2 = phi + 1.
The *golden integers*, written Z[phi], are all numbers a + b*phi where a and b are ordinary whole numbers.
They play the role that whole numbers play for ordinary fractions.
The vertices of the icosahedron and of the 600-cell (a four-dimensional solid with 120 corners) can be written with coordinates of this kind.

**What happens to a prime.** An ordinary prime can behave in three ways inside the golden integers.
A prime is *inert* if it stays prime there.
A prime is *ramified* if it becomes the square of a smaller golden prime.
(The third option, splitting into two different primes, does not concern us here.)
The prime 2 is inert. The prime 5 is ramified, because 5 = (sqrt 5)^2 and sqrt 5 = 2*phi - 1 is a golden integer.

**What the check finds.**

1. **The circle.** Take a point on the unit circle whose coordinates are golden integers divided by a power of 2.
   Then the power of 2 was never needed: both coordinates are already golden integers.
   So halving, bisecting or any other construction that only divides by 2 cannot reach new points of the circle.
2. **The 3-sphere.** In four dimensions this fails.
   112 of the 120 corners of the 600-cell have coordinates that are golden integers divided by exactly 2.
   The reason is simple: four odd squares can add up to a multiple of 4 (1 + 1 + 1 + 1 = 4), while two odd squares cannot.
3. **The prime 5.** Take two exact golden Lorentz boosts (the changes of frame used in special relativity, here written with golden-ratio entries) in two different directions.
   Their commutator C = B1 B2 B1^-1 B2^-1 measures how far the two boosts are from commuting.
   For k = 1 to 8, the trace of C^k is a golden fraction whose lowest denominator is exactly 25^k.
   No factor of 2 survives in these denominators, although the boosts themselves contain halves.
   The factor 5 never cancels.

**Why it matters.** Exact golden geometry, such as the 600-cell, icosahedral symmetry or golden quasicrystals, is often built step by step from simpler points.
These results say which primes can enter the denominators along the way.
A construction that only halves stays trapped on the circle but has room on the 3-sphere.
The prime 5 enters through sqrt 5, and in the boost traces it enters with a fixed, predictable power.

**What is not claimed.**

- The 25^k denominator is checked for k = 1 to 8 only, and for one pair of boost directions only. It is not proved for all k.
- The circle result is only about denominators that are powers of 2. Circle points with other denominators exist, for example (3/5, 4/5).
- That 2 is inert and 5 is ramified in Q(sqrt 5) is standard number theory. This folder does not claim it as new. It provides an exact, runnable check of the consequences listed here.
- Nothing here is about other primes or other number fields.

## Technical layer

Notation: Z[phi] = Z + Z*phi with phi^2 = phi + 1, and N(a + b*phi) = a^2 + ab - b^2 is the field norm.
All arithmetic is exact. Golden integers are pairs of Python ints. Golden fractions are triples (a, b, d) meaning (a + b*phi)/d, reduced so that gcd(a, b, d) = 1 and d > 0. With that reduction, d is the smallest positive integer that clears the denominator.

### A. The inert prime 2

- A0. x^2 - x - 1 has no root mod 2, so Z[phi]/(2) has 4 elements. Every nonzero residue has an inverse, so Z[phi]/(2) is the field F_4.
- A1. For all x, y in Z[phi]: x^2 + y^2 = 0 mod 2 if and only if x = y mod 2. Checked on all 16 residue pairs. Reduction mod 2 is a ring map, so this covers all of Z[phi].
- A2. For all x, y in Z[phi]: x^2 + y^2 = 0 mod 4 if and only if x = 0 and y = 0 mod 2. Checked on all 256 residue pairs mod 4. Exactly 16 pairs give 0.
- Consequence of A2 (short proof, not a separate computation): suppose x^2 + y^2 = 1 with x = a/2^k and y = b/2^k, a and b in Z[phi], k as small as possible. If k >= 1 then a^2 + b^2 = 4^k = 0 mod 4, so 2 divides a and b, and k was not minimal. So k = 0.
- A3. 2 + 3*phi = phi^4. It has norm 1 and is not divisible by 2.

### B. The 120 unit icosians

- The 120 unit icosians are the 8 points (±1, 0, 0, 0) and permutations, the 16 points (±1/2, ±1/2, ±1/2, ±1/2), and the 96 even permutations of (0, ±1/2, ±phi/2, ±(phi - 1)/2). They are the vertices of the 600-cell.
- Doubled to lie in Z[phi]^4, each has squared norm exactly 4 + 0*phi. All 120 are distinct.
- All 14,400 doubled quaternion products (p*q)/2 have coordinates in Z[phi] and land back in the set.
- Number of coordinates not divisible by 2, per doubled vertex: 0 for 8 vertices, 3 for 96, 4 for 16. So 112 vertices have at least 3 such coordinates. Each of these is a point of the unit 3-sphere with coordinates in Z[phi][1/2] that is not in Z[phi]^4.

### C. The ramified prime 5

- (2*phi - 1)^2 = 5 and |N(2*phi - 1)| = 5. Mod 5, x^2 - x - 1 = (x - 3)^2. The map a + b*phi -> a + 3b mod 5 is a ring map onto F_5 that sends sqrt 5 to 0.
- Boost along p in coordinates (T, y1, y2, y3), with L = |p|^2 = phi + 2 and gamma = sqrt(5)/2:
  T' = gamma*T + (p . y)/2, and y' = y + (gamma - 1) p (p . y)/L + p T/(2L).
- Directions p1 = (0, 1, phi) and p2 = (phi, 0, 1). Both have |p|^2 = phi + 2.
- Each of B(p1), B(p2), B(-p1), B(-p2) preserves the form -T^2 + (phi + 2)(y1^2 + y2^2 + y3^2), checked as B^T G B = G. Also B(p) B(-p) = I for both directions.
- With C = B(p1) B(p2) B(-p1) B(-p2), for each k = 1, ..., 8: the lowest denominator of tr(C^k) is exactly 25^k, and 25^k tr(C^k) = 1 mod sqrt 5. Since 25 = (sqrt 5)^4 and the residue is not 0, tr(C^k) has sqrt 5-adic valuation exactly -4k for these k.
- First value: tr(C) = (73 + 16*phi)/25. All eight values are in the certificate.

### D. Controls

The verifier also runs five broken inputs and requires each to be rejected: a perturbed vertex, the icosians with one vertex removed (not closed), the map phi -> 2 mod 5 (not a ring map), a wrong expected denominator, and the plain Minkowski form -T^2 + |y|^2 (not preserved by these boosts).

### How to run

Python 3.10 or newer, standard library only.

```bash
cd studies/expedition-zphi-prime-splitting
python3 -I -B verify_zphi_prime_splitting.py
python3 -I -O -B verify_zphi_prime_splitting.py
python3 -I -B -W error verify_zphi_prime_splitting.py
```

Each run prints the same JSON and exits with code 0. Any failed check prints `FAIL: ...` to stderr and exits with code 1. A run takes about 0.1 s.

### Receipt

The output of all three runs above was byte-identical on Python 3.12.16, with SHA-256
`0907a6c68ebd1f5366894c581658b24fc870e7a232d0b07b35ac897cb41cb71e`.
The same bytes are stored in [`zphi_prime_splitting_certificate.json`](./zphi_prime_splitting_certificate.json).

## Files

- [`verify_zphi_prime_splitting.py`](./verify_zphi_prime_splitting.py): the verifier.
- [`zphi_prime_splitting_certificate.json`](./zphi_prime_splitting_certificate.json): its output.
- [`WHY_PEEL.md`](./WHY_PEEL.md): the chain of reasons behind each result, and what would falsify it.
- [`AGENT_CONTEXT.md`](./AGENT_CONTEXT.md): a compact summary for automated readers.
