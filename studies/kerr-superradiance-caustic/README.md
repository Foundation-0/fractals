# When does the Kerr threshold have two positive roots?

At extremal spin the leading-order threshold with $n=m=1$ admits both $1$ and $(\sqrt5-1)/2$. The distinction between them matters because [`alphaMax`](../../gravitational-atom/atom.js) searches only as far as the maximum of the frequency. Of those two roots only the smaller one lies in its interval.

Write $t=2\Omega_H$ and $h=mt/n$. Two positive roots merge at $27h^2=32$. Above that value the function still returns the upper endpoint, even though the threshold equation has no positive solution. For the hydrogenic labels $0<m\leq\ell<n$ the merger is inaccessible. Both the golden example and the fold concern the algebra of the extended model. The approximation assumes small coupling.

There is a second distinction even at fixed spin. At $t=1$, $(n,m)=(8,7)$ has rational **lower** root $4$. At $(1,1)$ it is the **upper** root that is rational. [The classification](ANALYSIS.md) parametrises every such factorisation and shows why both roots can never be rational. It also covers irrational $t$ and gives a separate five-point obstruction for [galaxy counts](ANALYSIS.md#what-an-adjacency-spectrum-forgets).

## Replay

Run in this directory with Python 3.10 or later.

```sh
python3 -I -B verify.py
sha256sum -c SHA256SUMS
```

The verifier compares its output byte for byte with [CERT.json](CERT.json). Use `--emit` to compute the same bytes without reading the certificate. The 2,497 checks include independent Sturm and divisor tests on 640 inputs. [The proofs](ANALYSIS.md) supply the all-parameter claims. [Follow-up tests](FUTURE_BACK_UNLOCKS.md) distinguish changes to the polynomial from changes to the physical model.

**N0.** This is an exact study of the repository's approximation. No priority claim, change to the simulator or independent review is implied.
