# Which units occur at the Kerr threshold?

At $n=m=1$ and extremal spin the lower root is $1/\varphi$. At $n=2$, $m=1$ and spin $24/25$ it is **the square of that number**. Is squaring the mechanism that produces the other thresholds?

The next example, at $n=5$, has norm $-1$. What recurs is the integer left over when the quadratic is divided out of the cubic. Together with $n$ it gives the two coefficients of a power of $1+\sqrt2$.

For rational spins strictly between zero and one, the [classification](ANALYSIS.md) gives the following census of the **lower** root. The labels are integers with $1\le m\le n\le30$. Each entry counts triples $(n,m,\chi)$.

| Degree | Norm | $n$ | Count |
|---|---|---|---:|
| 2 | $+1$ | 2, 12 | 14 |
| 2 | $-1$ | 5, 29 | 34 |
| 3 | $-1$ | 2 through 30 | 464 |

The 48 quadratics exhaust their part of this range. There is no denominator cutoff on the spin. Allowing $m>n$ introduces a second Pell equation because the two horizon parameters at the same spin are reciprocals. At $(1,7,7/65)$ the spin is rational and the horizon radical is irrational. Allowing rational labels as well leads to two elliptic curves.

This accompanies [the cubic caustic in #68](https://github.com/Foundation-0/fractals/pull/68). All results concern the unscaled coupling in the [leading approximation](../../gravitational-atom/atom.js). Ordinary hydrogenic labels require $m\le\ell<n$. The simulator is unchanged. **N0** for priority.

## Replay

Run in this directory with Python 3.10 or later. The three programs use the standard library.

```sh
python3 -I -B verify.py | cmp - CERT.json
python3 -I -B crosscheck.py
python3 -I -B mutants.py
sha256sum -c SHA256SUMS
```

[verify.py](verify.py) computes the [certificate](CERT.json) and checks its bytes before printing it. Use `--emit` to regenerate it without reading the file. [crosscheck.py](crosscheck.py) starts with candidate roots and substitutes them in the frequency equation. [mutants.py](mutants.py) changes one expression per run and requires the corresponding arithmetic check to fail even with optimisation enabled. The [test file](../../tests/kerr-subextremal-units.mjs) runs all three through `npm test`.
