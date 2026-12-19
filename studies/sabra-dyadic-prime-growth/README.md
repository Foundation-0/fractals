# Prime factors of the dyadic Sabra equal-flux coefficients

With both fluxes set to one and wavenumbers $k_n=2^n$, the exact rational
continuation of the Sabra shell law in [fractals#69](https://github.com/Foundation-0/fractals/pull/69) gives

$$
3k_n\Sigma_n=1-(-1/2)^n,
\qquad
\Sigma_n=\frac{2^n-(-1)^n}{3\cdot 4^n}=\frac{J_n}{4^n}.
$$

Here $J_0=0$, $J_1=1$ and $J_{n+2}=J_{n+1}+2J_n$ is the Jacobsthal sequence.
Since each $J_n$ for $n\geq1$ is odd, it is coprime to every power of two.
The numerator of the reduced rational coefficient is therefore exactly
$J_n$, and the denominator is $4^n$. The two unit-flux equations and the
rational recurrence $\Sigma_{n+2}=\Sigma_{n+1}/4+\Sigma_n/8$ are formalised
in the same file.

Applying the slope-two abc estimate and the order argument from
[math0#191](https://github.com/Foundation-0/math0/pull/191) to the two neighbours
$2^n\pm1$ gives, for every $\eta>0$,

$$
P^+(J_n)>n^{2-\eta}\qquad\text{for all sufficiently large }n,
$$

where $P^+$ denotes the largest prime factor. The estimate at $\eta=1$
ensures that eventually this prime exceeds three, so division by three
preserves it. The theorem `Sabra.sigma_prime_bound` states the result directly
on the canonical reduced numerator of $\Sigma_n$.

The consequence concerns the arithmetic of an exact rational shell
coefficient. It gives no measured turbulence scaling exponent, dynamical
stability result or black-hole selection rule. The Kerr quadratic unit follows
from its constant term, and dyadic frequencies already admit the resonance
$4-3\cdot2+2\cdot1=0$. Prime growth alone gives no generic KAM small-divisor bound.

## Reproduction

Lean 4.36.0, [lsernau/abc-lean at 6b1a33c](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16)
and the companion sources at [math0 commit d9c06cf](https://github.com/Foundation-0/math0/tree/d9c06cf0ed2b203d11c71588fc41b3b15f3ef622).
With a built checkout of abc-lean at that commit and GitHub CLI access to
the companion sources, run from this directory

```sh
bash build_sabra.sh /path/to/abc-lean
python3 -I -B verify_sabra_prime.py
python3 -I -O -B verify_sabra_prime.py
python3 -I -B -W error verify_sabra_prime.py
```

The Lean file prints the axioms of the principal theorems. The allowed
axioms are `propext`, `Classical.choice` and `Quot.sound`. The independent
standard-library Python verifier checks both fluxes, the recurrence and
rational reduction for shells 1 through 128. Removing all factors at most
$n$ leaves a residual greater than one for $4\le n\le128$, certifying
$P^+(J_n)>n$ in that finite range. It also checks the Kerr factorisation and
frequency resonance controls. The eventual estimate is supplied by Lean.
