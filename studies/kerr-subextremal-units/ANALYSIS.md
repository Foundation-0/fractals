# The integer left over at the Kerr threshold

At $\chi=24/25$ the horizon radical is $7/25$, so twice the horizon frequency is $3/4$. For $n=2$ and $m=1$ the threshold factors as

$$
X^3-8X+3=(X+3)(X^2-3X+1).
$$

The smaller positive root is $(3-\sqrt5)/2=\varphi^{-2}$, where $\varphi=(1+\sqrt5)/2$. The extremal example in [#68](https://github.com/Foundation-0/fractals/pull/68) gives $\varphi^{-1}$. In looking for a relation between the two it helps to ask what fixed the third root in each case. The sum of the three roots vanishes. So the trace of the quadratic already determines the remaining root, and specifying its norm determines the spin.

## Conventions and branch

Take $n,m>0$ rational, $0<\chi<1$ rational and the nonnegative horizon radical. Integer labels will be specified separately. In the units of [the gravitational atom](../../gravitational-atom/atom.js),

$$
s=\sqrt{1-\chi^2},\qquad
t=2\Omega_H=\frac{\chi}{1+s}=\frac{1-s}{\chi},\qquad
\chi=\frac{2t}{1+t^2},\qquad s=\frac{1-t^2}{1+t^2}.
$$

Thus $0<t<1$ and $t^2=(1-s)/(1+s)$. Here $s$ is rational exactly when $t$ is rational. Equivalently $\chi=2uv/(u^2+v^2)$ with integers $u>v>0$ and $t=v/u$. We call these spins Pythagorean. Otherwise $t$ has degree two, trace $2/\chi$ and norm one. The other root of $\chi t^2-2t+\chi=0$ is $1/t>1$.

Write $L=2n^2$, $C=n^2m$. The equality $\alpha(1-\alpha^2/(2n^2))=mt/2$ gives

$$
P(X)=X^3-LX+Ct,\qquad
P(ny)=n^3(y^3-2y+h),\qquad h=mt/n.
$$

The strict growth test is $P(\alpha)>0$. We ask when **$\alpha$** is an algebraic integer of norm $\pm1$. Scaling can change that question. All statements use the truncated frequency in the small coupling model. See [Baumann, Chia and Porto](https://arxiv.org/abs/1804.03208) for the physical setting.

The discriminant is $4L^3-27C^2t^2=n^6(32-27h^2)$. The minimum on the positive axis is at $X=n\sqrt{2/3}$. There is one negative root. A positive discriminant gives two positive roots, one on either side of the minimum. Only the lower one lies on the increasing part of the frequency curve. A negative discriminant gives none. At equality the two positive roots coalesce. With $z=32n^2/(27m^2)$ the fold requires

$$
t_*=\sqrt z,\qquad \chi_*=\frac{24\sqrt6\,nm}{27m^2+32n^2}.
$$

Only $z<1$ puts this fold inside the chart. Then $\chi<\chi_*$ is equivalent to positive discriminant. At $m\le n$ we have $z>1$ and the fold is inaccessible. Neither $z=1$ nor a rational spin at the fold is possible for these labels. Thus every positive unit found below is strictly below the fold in $t$, even when its root is on the upper branch. A clipped endpoint in `alphaMax` need not solve $P=0$.

## Rational horizon parameter

Let $X^2-kX+e$ be the minimal polynomial, with signed integer trace $k$, norm $e=\pm1$ and $D=k^2-4e$ positive and nonsquare. For $e=1$ this means $|k|\ge3$, for $e=-1$ it means $|k|\ge1$. The factorisation is forced.

$$
P(X)=(X+k)(X^2-kX+e),\qquad k^2=2n^2+e,\qquad Ct=ek.
$$

These conditions are sufficient by multiplication. Put $K=|k|$. Positivity gives $k=eK$. Since $2n^2$ is integral, a reduced denominator of $n$ has square dividing 2, hence $n$ is integral. This proves the **complete quadratic rule** on this chart, even for rational labels.

$$
K+n\sqrt2=(1+\sqrt2)^j,\qquad e=(-1)^j,\qquad
j\ge1,\qquad m>K/n^2,\qquad t=K/(n^2m).
$$

Indeed $K^2-2n^2=e$. For $n>1$, $n<K<2n$. Division by $1+\sqrt2$ takes $(K,n)$ to $(2n-K,K-n)$, decreasing $n$ and switching the norm until $(1,1)$. Multiplication reverses every step. In particular $K$ is odd, $n$ is even for norm $+1$ and odd for norm $-1$ by reduction modulo 8. At extremality $n^2m=K$ would force $n=1$ for integer labels since $\gcd(K,n)=1$. Below extremality the factor $t$ absorbs this divisibility constraint. This is precisely where an argument for isolation at the endpoint would fail.

For $n\ge2$ all positive integer $m$ work. For $n=1$ one needs $m>1$. With norm $+1$ both quadratic roots are positive and straddle 1. With norm $-1$ the positive rational root $K$ lies above the minimum since $3K^2>2n^2$. The positive quadratic root is therefore lower. Equivalently the discriminant at these points is $(K^2-4e)(3K^2-2n^2)^2>0$.

| $n$ | $K$ | Minimal polynomial | Lower root | Number with $m\le n$ |
|---:|---:|---|---|---:|
| 1 | 1 | $X^2+X-1$ | $(\sqrt5-1)/2$ | 0 |
| 2 | 3 | $X^2-3X+1$ | $(3-\sqrt5)/2$ | 2 |
| 5 | 7 | $X^2+7X-1$ | $(\sqrt{53}-7)/2$ | 5 |
| 12 | 17 | $X^2-17X+1$ | $(17-\sqrt{285})/2$ | 12 |
| 29 | 41 | $X^2+41X-1$ | $(\sqrt{1685}-41)/2$ | 29 |

The next $n$ is 70. Thus the first negative norm in the specified range occurs at $(5,1,7/25,175/337)$ in the order $(n,m,t,\chi)$. The trace of $\sqrt2-1$ is $-2$, since its polynomial is $X^2+2X-1$. The trace of $2-\sqrt3$ is $4$. Parity excludes both here.

### Cubics

An irreducible cubic unit requires the monic polynomial itself to have integer coefficients and constant $+1$, since $Ct>0$. Again $n$ must be integral. At $n=1$ the polynomial has root 1. For $n\ge2$ neither possible rational root $\pm1$ works. Consequently **all cubic units** occur at

$$
n\in\mathbb Z,\qquad n\ge2,\qquad m>1/n^2,\qquad t=1/(n^2m).
$$

All three roots have norm $-1$. The signs at $0,1,2n$ give both positive branches. This accounts for $465-1=464$ lower roots through $n=30$ with $1\le m\le n$. For any spin, $t=(L\alpha-\alpha^3)/C$ belongs to $\mathbb Q(\alpha)$. A field of degree three cannot contain a quadratic field. This closes the cubic question on the other chart as well.

## Rational spin with irrational horizon parameter

Now $\mathbb Q(t)=\mathbb Q(\alpha)$ for any quadratic root. Conjugating the root changes the right hand side of the frequency equation. Reducing $L\alpha-\alpha^3$ modulo the proposed quadratic gives

$$
A=L+e-k^2,\qquad Ct=A\alpha+ke.
$$

The trace and norm of the right hand side are

$$
T=k(A+2e),\qquad N=e\big((L+e)^2-Lk^2\big).
$$

Thus the **necessary and sufficient test** for a given $(n,m,\chi)$ on this chart is

$$
D>0\text{ nonsquare},\quad A\ne0,\quad N=C^2,\quad \chi T=2C,
\qquad \alpha=\frac{k-\operatorname{sgn}(A)\sqrt D}{2}.
$$

Indeed $T^2-4N=A^2D$. The two values of $(A\alpha+ke)/C$ have product one and sum $2/\chi>2$. The displayed sign picks the smaller one. This also explains why merely squaring the spin equation can certify a spurious root. Test $\alpha>0$ and then $3\alpha^2<L$ for the lower branch. To decide a tuple, try each $e$, taking both signs of the integral square root of $((L+e)^2-eC^2)/L$ if one exists. To generate all tuples, choose $n,k,e$, require $N$ a positive rational square, $A\ne0$, $T>0$ and the stated condition on $D$, then set $m=\sqrt N/n^2$ and $\chi=2\sqrt N/T$.

### Integer labels

Since $N\equiv e\pmod{n^2}$ and $C^2=n^4m^2$, **$n=1$**. The positive norm would require $m^2=9-2k^2$ with $|k|\ge3$. For negative norm the trace forces $k=-K$ and we obtain the complete second family

$$
m+K\sqrt2=(1+\sqrt2)^{2i+1},\qquad i\ge1,\qquad
\chi=\frac{2m}{K(K^2+1)},\qquad
\alpha=\frac{\sqrt{K^2+4}-K}{2}.
$$

This follows from $m^2-2K^2=-1$ by the same descent. The omitted first solution has $A=0$. For $K\ge5$ the root is below $1/K$, hence lower. The first example has $m=7$, $\chi=7/65$ and $t=(65-12\sqrt{29})/7$. It is possible to have a rational spin, an irrational horizon radical and a quadratic unit at the same time. Every such integer example lies outside $m\le n$.

Consequently, for integer labels the positive quadratic units are exactly those from the first Pell rule and this second one. There are no sporadic additions. The 48 rows count one lower root per triple. The positive norm rows each supply an upper unit as well. Restricting to $m<n$ leaves 44 quadratic and 435 cubic triples.

## Which traces survive rational labels?

The tuple test above involves only rational arithmetic and square tests. There is a second way to ask the question. Given just a trace, is there **any** rational choice of labels on the irrational chart? The following gives a selection rule in terms of two Mordell–Weil groups. It uses the actual rational groups. Local solubility alone does not suffice.

Write $w=2n+1/n$, $z_0=2n-1/n$, $y=nm$. Then $w^2-z_0^2=8$. The norm equation becomes

$$
e=+1:\quad y^2=w^2-2K^2,\qquad
e=-1:\quad y^2=2K^2-z_0^2.
$$

For $e=+1$ positive roots require $k=K\ge3$. For $e=-1$ they require $k=-K\le-1$. Indeed $L\alpha-\alpha^3$ and its conjugate must both be positive. If the roots have opposite signs the positive one must have the smaller absolute value, since its square is below $L$ and the other square is above $L$.

* For positive norm, $K$ occurs exactly when $E_+\colon Y^2=X(X-8)(X-2K^2)$ has **positive rank** over $\mathbb Q$.
* For negative norm, $-K$ occurs exactly when the image of $E_-\colon Y^2=X(X-8)(X+2K^2)$ under the three square class maps, in the displayed factor order, contains **$(-1,-1,1)$**. In particular $K$ must be odd and coprime to 3.

Here a square class means a nonzero rational modulo rational squares. For each root $r$ of the right hand side $f$, use the class of $X-r$, with $f'(r)$ at $(r,0)$ and 1 at infinity. Each map is a homomorphism. In fact substituting a line and evaluating the resulting monic cubic at $r$ gives a square for the product of the three differences. If one difference vanishes, cancel $X-r$ and evaluate again. Vertical lines pair equal classes. In particular doubles have trivial classes. Given generators one need only take their sums with coefficients zero or one. These are exact trace criteria, with no assumption of a uniform algorithm for finding generators.

For $E_+$ take $X=w^2$. Then $X-8=z_0^2$ and $X-2K^2=y^2$. Such a point cannot be torsion. Torsion would force integral coordinates by [the integrality lemma for Weierstrass equations, Lemma 10.4](https://qk206.user.srcf.net/notes/elliptic_curves.pdf#page=41). Two integer squares differing by 8 must be 9 and 1, whereas $X>2K^2\ge18$. Conversely, nonzero multiples of a point of infinite order can be taken arbitrarily close to infinity on the real curve. This follows by taking differences in a convergent subsequence on the compact projective group. Double these multiples to get arbitrarily large $X$ with all three differences squares. Take $n=(w+|z_0|)/4$, $m=y/n$ with $w,y>0$. Then $A>0$, $T>0$ for sufficiently large $X$, and the smaller positive unit lies below the minimum's location. Taking the other $n=(w-|z_0|)/4$ with $k=-K$ gives negative roots only.

For $E_-$ set $X=-z_0^2$. Then $X-8=-w^2$ and $X+2K^2=y^2$. None of the three points with $Y=0$ gives the required classes. At $0$ the second class is $-2$, at $8$ the first is positive and at $-2K^2$ the first is $-2$. A torsion point with those classes would again require $w^2=9$, $z_0^2=1$. But at $X=-1$ the tangent formula gives

$$
X(2P)=\frac{(1+16K^2)^2}{36(2K^2-1)},
$$

which is nonintegral. Thus any matching point has infinite order. Taking $n=(w-|z_0|)/4$ gives $A<0$, $T>0$ for $k=-K$, selecting the positive root. There are infinitely many choices since adding doubles preserves the classes. Even the lower branch is available for every such trace. The doubles of an infinite order point are dense in the identity component of the [real curve](https://geolis.math.tecnico.ulisboa.pt/fb/silverman%20slides%20ell%20curves%20Slides.pdf#page=38) since an infinite subgroup of a circle is dense. Translating by the matching point gives density on the bounded oval $-2K^2\le X\le0$. For $K\ge2$, near $X=0$ we have $n$ near $1/\sqrt2$ and $\alpha<1/K$, which suffices. For $K=1$, use the larger choice $n=(w+|z_0|)/4$ just below $1$ so $A<0$ and $3\alpha^2<2n^2$.

For the congruences put $n=a/b$ in lowest terms. Then $(b^2 C)^2=2K^2a^2b^2-(2a^2-b^2)^2$ must be an integer square for negative norm. If $K$ is even, the right side is 3 modulo 4 for odd $b$ and 12 modulo 16 for even $b$. If $3\mid K$ it is 2 modulo 3. This excludes $\sqrt2-1$ even here.

For example $n=4$, $m=17/16$, $\chi=17/25$ gives $(5-\sqrt{21})/2$ of positive norm. At $n=7$, $m=1/49$, $\chi=1/5$ the same test selects the **upper** root $5+2\sqrt6$. Thus even traces of positive norm need a separate argument.

### Why trace four fails

At $K=4$, dividing $X$ by 4 and $Y$ by 8 in $E_+$ gives $E\colon v^2=x(x-2)(x-8)$. Its rank is zero. Here are the details using [descent by 2-isogeny, Lemmas 16.3–16.5](https://qk206.user.srcf.net/notes/elliptic_curves.pdf#page=60).

For $v^2=x(x^2+ax+b)$ the companion coefficients are $-2a,a^2-4b$. The two image sizes multiply to $4\cdot2^{\mathrm{rank}}$. The image consists of signed squarefree divisors $d$ of $b$ for which

$$
q^2=d u^4+a u^2v^2+(b/d)v^4
$$

has a solution with coprime integers $u,v$. On $E$ the pair is $(-10,16)$. Only $1,2$ are possible by sign and both occur, from infinity and $(2,0)$. On the companion $(20,36)$ we have $1,-2$ from infinity and $(-2,0)$. For $d=\pm3,\pm6$, reduction modulo 3 forces $3\mid uv$ because $20\equiv2$. Exactly one factor is divisible by 3, so the right hand side has valuation one. For $d=-1$ it is 3 modulo 4 if $u$ is odd and 12 modulo 16 otherwise. For $d=2$ it is 2 modulo 4 at opposite parities and 8 modulo 16 for two odd inputs. This exhausts the companion. The product is four. Hence $2-\sqrt3$ is excluded over all the rational labels considered here.

## What the counts omit

For clarity one can also close the other degrees in the integer range $1\le m\le n$, with no upper bound on $n$.

* A rational unit is $\pm1$. Only $+1$ works and requires $Ct=L-1$, $n\ge2$ and $m\ge2$. It is lower.
* On the irrational chart put $F=\mathbb Q(t)$. As $F\subseteq\mathbb Q(\alpha)$, the remaining possible degrees over $\mathbb Q$ are four and six. A quartic unit would have a quadratic minimal polynomial over $F$. Write $P=(X-r)(X^2+rX+B)$ over $F$. Then $r$ is integral, $B=r^2-L$ is a unit and $-rB=Ct$. With $R=\mathrm{N}_{F/\mathbb Q}(r)$ and $S=\mathrm{Tr}_{F/\mathbb Q}(r)$ this gives $R=\pm C^2$ and
  $\mathrm{N}(B)=(R+L)^2-LS^2=\pm1$. Reduction modulo $n^2$ forces $n=m=1$. Now $R=\mathrm{N}(B)$, giving either $R=1$, $S^2=4$ or $R=-1$, $S^2=1$. In the first case $r=\pm1$ and in the second $r^2=Sr+1$. Both give rational $2r-r^3=t$, impossible.
* A sextic unit has minimal polynomial $P\overline P=(X^3-LX)^2+(2C/\chi)(X^3-LX)+C^2$. Necessarily $C=1$, hence $n=m=1$, and $2/\chi$ is an integer $j\ge3$. Conversely $t$ then satisfies $t^2-jt+1=0$ and is an irrational unit. If $P$ had a root $r$ in $F$, it would be integral and $-r(r^2-2)=t$ would make both factors units. The same trace calculation just excluded this. Thus $P$ is irreducible over $F$, giving degree six and norm $+1$. In particular $\chi=2/3$ has a sextic lower unit.

The restriction on the labels matters in these last statements. The 48 are exhaustive for degree two in the stated finite label range. They could never be a census of units of every degree.

## Exact checks

The verifier descends and multiplies in $\mathbb Z[\sqrt2]$, recomposes the coefficients, checks the discriminant and locates the roots by their derivative signs. In [the certificate](CERT.json) the coefficients are in decreasing degree. In the irrational examples `side` is the sign before $\sqrt D$ in the numerator of the root.

The independent calculation uses $2\alpha=k\pm\sqrt D$ and cubes it by multiplication. It recovers $8Ct$ in both embeddings without calling the classifier. A finite trace bound suffices even though spin denominators are unrestricted. For rational $t$, $k^2=L+e$. Otherwise $k^2\le ((2n^2+1)^2+n^6)/(2n^2)$ when $m\le n$. Both bounds give $|k|\le n^2+2n+2$. The scan reconstructs all fields of the 48 rows, tests both sheets on the irrational examples and counts the cubic triples independently.

Each recorded quadratic is paired with two nearby rational spins having irrational $t$ and two nearby rational $t$ values. The program checks that none carries a quadratic or cubic unit at the same labels. The residue checks exhaust primitive classes for the trace four descent. The general group and field arguments above supply the proofs beyond the finite tests.
