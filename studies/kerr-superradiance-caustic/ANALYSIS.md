# The threshold as a depressed cubic

In the units of [the gravitational atom](../../gravitational-atom/atom.js), set $s=\sqrt{1-\chi^2}$, $0<\chi\le1$, and take positive integers $n,m$. Then

$$
t=2\Omega_H=\frac{\chi}{1+s}=\frac{1-s}{\chi},\quad
t^2=\frac{1-s}{1+s},\quad
\chi=\frac{2t}{1+t^2},\quad 0<t\le1.
$$

The Cayley transform gives **the square** of $t$. This matters for the coefficient field. With $y=\alpha/n$ and $h=mt/n$ the threshold becomes

$$
P(\alpha)=\alpha^3-2n^2\alpha+n^2mt=n^3 f(y),\qquad f(y)=y^3-2y+h.
$$

For positive $m$, the strict growth inequality in `grows` is $P>0$. Equality marks a threshold. All branch counts below concern these equalities.

## The fold and its domain

By the depressed cubic discriminant, or by taking minus the resultant with the derivative,

$$
\Delta=n^6(32-27h^2)=n^4(32n^2-108m^2\Omega_H^2).
$$

The three root differences each scale by $n$. Put $c=\sqrt{2/3}$. The extrema are at $\pm c$, with $f(-c)=h+4c/3>0$ and $f(c)=h-4c/3$. Since $f(0)=h>0$, there is always one simple negative root. On the positive axis $f$ decreases and then increases, giving the complete table.

| Condition | Positive roots of $f$ | Where $f>0$ for $y>0$ |
|---|---|---|
| $\Delta>0$ | $0<y_-<c<y_+<\sqrt2$ | $(0,y_-)$ and $(y_+,\infty)$ |
| $\Delta=0$ | $c$ twice | everywhere except $c$ |
| $\Delta<0$ | none | everywhere |

At equality $f=(y-c)^2(y+2c)$. More locally $f(c+u)=h-4c/3+u^2(3c+u)$, so the two offsets divided by $\sqrt{4c/3-h}$ tend to $\pm1/\sqrt{3c}$ from below the fold. The upper interval is a formal extrapolation. `alphaMax` brackets only $[0,nc]$ and clips to $nc$ at and above the fold. In particular a clipped endpoint need not be a zero.

Set $z=32n^2/(27m^2)$. The inverse spin map increases strictly up to $t=1$. Thus for $z<1$,

$$
t_*=\sqrt z,\qquad
\chi_*=\frac{2\sqrt z}{1+z}=\frac{24\sqrt6\,nm}{27m^2+32n^2}.
$$

Compare $\chi^2$ with $4z/(1+z)^2$ for the three rows in order. This comparison works even at equality, with rational cut and no rounding. For $z>1$ only the first row occurs. Substitution into the inverse map outside its domain would silently replace $t_*$ by its reciprocal. The value $z=1$ is impossible for integer labels since $32/27$ is no rational square. In particular $m\le n$ implies $z>1$. The double root is a property of the polynomial family beyond the ordinary hydrogenic selection rules. It cannot certify a merger of physical levels.

## Every rational factor

Fix rational $t=a/b$ in lowest terms. For every coprime signed $u$ and positive $v$ set

$$
A=u(2v^2-u^2)>0,\qquad g=\gcd(av^3,bA).
$$

Then **all** reducible pairs, with multiplicities of the labels allowed, are

$$
(n,m)=k\left(\frac{av^3}{g},\frac{bA}{g}\right),\qquad k=1,2,\ldots
$$

Indeed a rational root $r=u/v$ of $f$ requires $mt/n=2r-r^3=A/v^3$, and this construction solves precisely that ratio. Conversely a reducible cubic over the rationals must have a rational root. Since $\gcd(A,v)=1$, $v^3$ is the reduced denominator of $h$. This gives a finite decision for any input. Check that denominator is a cube and test signed divisors of the numerator for $u$.

At extremality the family reduces to $(n,m)=k(v^3,A)$. Keeping negative $u$ matters, for example $(1,4)$ has $r=-2$. Division yields

$$
f(y)=(y-r)(y^2+ry+r^2-2),\qquad
\alpha_{\pm}=\frac{n}{2v}\left(-u\pm\sqrt{8v^2-3u^2}\right).
$$

A square discriminant would give $w^2+3u^2=8v^2$ with integer $w$. Modulo 3 this forces $3\mid w,v$, then modulo 9 it forces $3\mid u$, a contradiction. Thus precisely one root is rational and the cofactor is irreducible. If $r>0$ it is the lower root iff $3r^2<2$. If $r<0$, the cofactor gives two positive roots or a nonreal pair according to its discriminant. A rational $h$ cannot equal $4c/3$. If there is no rational root, all roots have degree three.

### The golden factor

Modulo $\alpha^2+\alpha-1$ the remainder is $(2-2n^2)\alpha+n^2mt-1$. For rational $t$, vanishing requires $n=1$ and $mt=1$. Hence $(1,1,1)$ is unique **at extremality for this unscaled polynomial**. There $P=(\alpha-1)(\alpha^2+\alpha-1)$ and the positive quadratic root has square $(3-\sqrt5)/2<2/3$. The rational root is above the maximum's location. The scaled variable $y$ has the same golden factor whenever $mt=n$. Even the unscaled example recurs at $(1,2,4/5)$. There is no global uniqueness across spins.

## What if only the horizon radius is rational?

Rational $s$ makes $q=t^2$ rational. If $q$ is a nonsquare, $P$ has an irrational constant term, so **no** pair gives a factorisation over $\mathbb Q$. One can still classify every root of degree at most two over $\mathbb Q$. Since $t=(n/m)(2y-y^3)$ belongs to $\mathbb Q(y)$, such a root has to generate $\mathbb Q(t)$. Write $y=A+B t$ with $A,B$ rational. Comparing coefficients gives exactly

$$
A(A^2+3B^2q-2)=0,\qquad m/n=B(2-3A^2-B^2q).
$$

Either $A=0$ and $m/n=B(2-B^2q)$, or $2-3B^2q=A^2$ is a nonzero rational square and $m/n=B(8B^2q-4)$. Keep positive ratios, take all integer multiples of the reduced pair, and apply the branch table to $y$. These are finite cubic rational-root tests for $B$ given $q,m/n$. At $q=1/3$, $m/n=4/3$, the three roots are $2t,1-t,-1-t$. This case includes two positive quadratics but no rational factor. The fold itself has rational $s$ and irrational $t$.

For completeness the same test extends to **arbitrary** spin. A $t$ of degree above two or transcendental precludes any root of degree at most two. For quadratic $t=p+d\sqrt D$ with rational $p,d$, $d\ne0$, and squarefree integer $D>1$, take $y=A+B\sqrt D$. The rational solutions of

$$
A(2-A^2-3DB^2)=(m/n)p,\qquad B(2-3A^2-DB^2)=(m/n)d
$$

are necessary and sufficient by the same field argument. To enumerate, put $L=(m/n)p$, $M=(m/n)d$, $T=2-DB^2-M/B$ with $B\ne0$. Test the rational roots after clearing denominators in $T(2-T/3-3DB^2)^2=3L^2$. Its leading term before clearing is $-64D^3 B^6/9$. Check both signs of $A$ from $A^2=T/3$ in the original equations. This discards roots introduced by squaring. Alternatively every such boundary can be generated by choosing a real quadratic $y$, taking $t=(n/m)(2y-y^3)$ and retaining $0<t\le1$.

## What an adjacency spectrum forgets

A separate finite question from [issue 46](https://github.com/Foundation-0/fractals/issues/46) has an exact obstruction. At a fixed radius omit self counts and let $d_i$ be the number of neighbours. For the **degree diagonal** with characteristic coefficients $1,c_1,c_2,\ldots$, Faddeev–LeVerrier gives

$$
\sum_i d_i(d_i-1)=c_1^2-2c_2+c_1.
$$

Indeed $-c_1=\sum d_i$ and $2c_2=(\sum d_i)^2-\sum d_i^2$. The left side counts ordered pairs of distinct neighbours of one centre. The adjacency characteristic polynomial alone loses that information.

Use the four axis points $(\pm r,0),(0,\pm r)$ and a fifth point $(0,b)$ at counting radius 5. For $(r,b)=(4,0)$ this gives a star, for $(3,20)$ a four-cycle and an isolate. Both adjacency polynomials are $\lambda^3(\lambda^2-4)$. Both have $\sum d_i=8$, while $\sum d_i^2$ is 20 and 16 respectively. Thus even the entire adjacency spectrum and the $q=2$ count together fail at $q=3$. A hull computed only from those inputs must also agree on the two examples. This says nothing about a particular survey's radial derivative or the accuracy of a weak-clustering expansion.

## Why the endpoint changes meaning

| Level | Reason |
|---|---|
| L0 | A reported endpoint can fail the threshold equation. |
| L1 | The search stops at the frequency maximum. |
| L2 | The derivative changes sign there and a double zero requires equality at the maximum. |
| L3 | Scaling by $n$ leaves the one parameter $mt/n$. |
| L4 | The horizon bounds $t$ by one, excluding the fold for physical labels. |
| L5 | Existence is an order comparison. Algebraic degree additionally depends on the coefficient field, as the nonsquare example shows. |

## Sources and scope

[Detweiler (1980)](https://doi.org/10.1103/PhysRevD.22.2323) gives the small-coupling setting. See [Brito, Cardoso and Pani](https://arxiv.org/abs/1501.06570) for superradiance and [Baumann, Chia and Porto](https://arxiv.org/abs/1804.03208) for the level approximation used here. The depressed cubic, its discriminant and Vieta relations are classical Cardano theory. The certificate combines those facts with a rational parametrisation and a modular exclusion. N0, with no claim of priority.
