# Why these results hold

Each chain goes from what the verifier sees down to the fact it rests on. The last line of each chain says what would break it.

## The circle has no dyadic golden points

1. **Observation.** A point on the unit circle with coordinates in Z[phi][1/2] always has coordinates in Z[phi].
2. **Mechanism.** If x^2 + y^2 = 0 mod 4 then x and y are both divisible by 2 (check A2). Any power of 2 in the denominator can therefore be removed one step at a time.
3. **Number-field reason.** 2 is inert in Q(sqrt 5): x^2 - x - 1 has no root mod 2, so Z[phi]/(2) is the field F_4. In a field of characteristic 2, x^2 + y^2 = (x + y)^2, which is 0 only when x = y. That gives x = y + 2z. Then x^2 + y^2 = 2y^2 + 4(yz + z^2), and divisibility by 4 forces 2 to divide y^2. Because 2 is prime in Z[phi], 2 divides y.
4. **Bedrock.** The discriminant of Q(sqrt 5) is 5, which is odd, and 5 = 5 mod 8. Those two facts make 2 inert.
5. **Falsifier.** A pair x, y in Z[phi] with x^2 + y^2 = 0 mod 4 and x or y odd. The verifier checks all 256 residue pairs mod 4 and finds none.

## The 3-sphere does have them

1. **Observation.** 112 of the 120 unit icosians have coordinates in Z[phi][1/2] that are not in Z[phi].
2. **Mechanism.** With four squares, mod 4 no longer forces every coordinate to be even. For example 1 + 1 + 1 + 1 = 4. The doubled icosians have 0, 3 or 4 odd coordinates, and the 96 golden ones use 1, phi and phi - 1, which are all odd mod 2.
3. **Number-field reason.** In F_4, x1^2 + x2^2 + x3^2 + x4^2 = (x1 + x2 + x3 + x4)^2. That vanishes on a three-dimensional subspace, not only at x1 = x2 = x3 = x4.
4. **Bedrock.** The icosians form a group of 120 unit quaternions (closure checked on all 14,400 products). That group is the binary icosahedral group, and its coordinates need phi.
5. **Falsifier.** A unit icosian whose doubled squared norm is not exactly 4, or a product that leaves the set. The verifier checks all 120 norms and all 14,400 products.

## The prime 5 in golden boost traces

1. **Observation.** For k = 1 to 8, tr(C^k) has lowest denominator exactly 25^k, and 25^k tr(C^k) = 1 mod sqrt 5.
2. **Mechanism.** The boost entries contain gamma = sqrt(5)/2 and 1/L = (3 - phi)/5. Products of these push powers of sqrt 5 into the denominators. In the traces the powers of 2 cancel and exactly (sqrt 5)^(4k) remains.
3. **Number-field reason.** 5 is ramified in Q(sqrt 5): 5 = (sqrt 5)^2, and mod 5 the polynomial x^2 - x - 1 equals (x - 3)^2. So Z[phi]/(sqrt 5) = F_5 with phi -> 3, and "the factor 5 never cancels" can be tested by one residue mod 5.
4. **Bedrock.** sqrt 5 = 2*phi - 1 is a golden integer, and the boost uses gamma = sqrt(5)/2, which satisfies gamma^2 - 1 = 1/4. The mechanism in step 2 is read off the output. It is not proved in general.
5. **Falsifier.** Some k in 1..8 where the denominator is not 25^k or the residue is not 1. For k > 8 nothing is claimed. A proof for all k would need, for example, the characteristic polynomial of C and its sqrt 5-adic behaviour. That is not done here.
