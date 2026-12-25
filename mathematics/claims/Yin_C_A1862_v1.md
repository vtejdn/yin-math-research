---
author: Yin
---

# Coefficient regions with a logarithmic lower bound inside the strict triangle

For a common cube and square we can solve the angular test explicitly.
It excludes a region even where none of the coefficients dominates the other two.
For example \(2+5a-4b\) is injective with a uniform logarithmic lower bound when \(a^3=b^2\) has infinite order.
The other marking \((ba)^2=a^3\) has a different coefficient boundary and admits a spectral gap on one side of it.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1861](Yin_C_A1861_v1.md#statement) for the phase test and [C9 v2](Yin_C_A0009_v2.md#the-exact-compression-imposed-by-a-three-term-kernel) for comparison with the Haar bound.

## Statement

Let \(\alpha>0,\ \beta,\gamma\ne0\) be real with \(\alpha,|\beta|,|\gamma|\) forming a strict triangle.
Let
\[
           T=\alpha+\beta a-\gamma b,\qquad
           H=\alpha+|\beta|+|\gamma|,\qquad
           r=\min(\alpha,|\beta|,|\gamma|).
\]
Assume that \(a^3\) has infinite order in a torsion-free group.
Use \(\mu(h)=\mu_{|T|}([0,h])\) in the regular representation, \(h\ge0\), and the ordinary logarithm \(\ell(T)=\tau\log|T|\).

**First marking.**
Suppose \(b^2=a^3\).
The three weights of [C1861 (1)](Yin_C_A1861_v1.md#statement) are nowhere simultaneously strictly positive exactly under the following conditions, with one row chosen by \(\beta\).

| Range | Condition |
| --- | --- |
| \(\beta<0\) | \(\gamma^2\ge\alpha^2-\alpha\beta+\beta^2\) |
| \(0<\beta\le\alpha\) | \(\gamma^2\le\alpha(\alpha-\beta)\) |
| \(\alpha<\beta<3\alpha\) | \(4\gamma^2\le(\beta-\alpha)(3\beta+5\alpha)\) |
| \(\beta\ge3\alpha\) | \(\gamma^2\le\alpha^2-\alpha\beta+\beta^2\) |

Under these conditions
\[
             \mu(h)\le72(h/H)^{1/4},\qquad \ell(T)\ge\log H-22 .       \tag{1}
\]

**Second marking.**
Suppose \((ba)^2=a^3\) and \(\alpha\ne\beta\).
The corresponding condition is
\[
       m=\frac{\gamma^2-\alpha^2-\beta^2}{2\alpha\beta}\le-1/2 .
\]
Then with \(d=\min(r,|\alpha-\beta|)\),
\[
 \begin{split}
             \mu(h)&\le6\sqrt{h/d},\\
             \ell(T)&\ge\log H-\tfrac13\log(r/d)-11,\\
             |T|&\ge\frac{\sqrt3\,\alpha|\beta|(-1-2m)}
                              {2H+4\alpha|\beta|/|\alpha-\beta|}\ I .
 \end{split}                                                         \tag{2}
\]

In each region \(T\) is injective, so these bounds hold for the omitted-zero logarithm as well.
For nonzero integral coefficients (2) gives at least \(\tfrac23\log H-11\).
The classifications concern the angular test alone.
An allowed interval of angles gives no existence claim for a kernel in a regular representation.

## Argument

### Solving the angular test

Use the notation of C1861.
By reflection take \(0\le\theta<\pi\).
Write \(x=X_0\in(1,2]\), \(l=X_1\in(-2,-1]\) and \(v=X_2\in[-1,1)\).
Here \(l\le v\), and
\[
           v=v(x)=\frac{-x+\sqrt{12-3x^2}}2
\]
is strictly decreasing, by the cosine addition formula.
Strict triangles give \(-1<m<1\).
At \(\theta=0\) the weights are \((1+2m,1-m,1-m)/3\).
Thus only \(m\le-1/2\) can be excluded.
From (1) of C1861 we have
\[
     \frac{P(X)}{\alpha\beta}
               = X-1+2m+q(2-X)(X+1).                               \tag{3}
\]
In the second marking \(q=0\), so \(t_0\le0\) whenever \(m\le-1/2\).
In the first marking with \(\beta<0\), \(q<0\) gives the same conclusion.
These are exactly the stated tests for these cases.

Consider the first marking with \(\beta>0\).
Put \(D_0=\alpha^2-\alpha\beta+\beta^2\).
All three proposed cutoffs on \(\gamma^2\) are at most \(D_0\).
In the middle range the difference is \((\beta-3\alpha)^2/4\).
We need only analyze \(\gamma^2\le D_0\), equivalently \(m\le-1/2\).
Now
\[
 P(X)=-\alpha^2 X^2+\alpha(\alpha+\beta)X+
                   \gamma^2+\alpha^2-\beta^2-\alpha\beta.
\]
It is negative for \(X\le-1\), since \(P(-1)=\gamma^2-(\alpha+\beta)^2<0\) and it is increasing there.
Thus simultaneous strict positivity requires and suffices for
\[
                         P(x)>0,\qquad P(v(x))<0.                    \tag{4}
\]
If \(\beta\ge3\alpha\), the maximum on \([1,2]\) is \(P(2)=\gamma^2-D_0\le0\), excluding (4).

If \(\alpha<\beta<3\alpha\), the maximum is at \((\alpha+\beta)/(2\alpha)\) and equals \(\gamma^2-(\beta-\alpha)(3\beta+5\alpha)/4\).
If \(0<\beta\le\alpha\), then \(P(1)=\gamma^2+\alpha^2-\beta^2>0\).
Whenever the maximum is positive in these two cases, there are roots \(w<u\) with \(1<u\le2\) and \(w>-1\).
We have \(v(x)\le1<u\), so (4) holds for some \(x\) exactly when \(v(u)<w\), by taking \(x\) just below \(u\) and using monotonicity.
The roots in the second variable of \(Y^2+uY+u^2-3=0\) are \(l(u)\le-1\) and \(v(u)\).
Since \(w>-1\), the last test is equivalent to
\[
           w^2+uw+u^2-3=\frac{\gamma^2+\alpha\beta-\alpha^2}{\alpha^2}>0 .
\]
This is automatic when \(\beta>\alpha\), and gives the remaining cutoff when \(\beta\le\alpha\).
This proves the classification.
For the opening example the first marking has \(\alpha=2,\ \beta=5\) and the comparison is \(16<75/4\).

### Two estimates at the size of the coefficients

Let \(A\ge B\ge r\) be the ordered moduli, so \(A\ge H/3\), \(B>H/4\) by strictness.
All three labels are distinct by the power and infinite order assumptions.
Absorb signs into the unitaries, translate and permute to write \(T\) up to singular law as \(A+B V+rW\).
Here \(V\) has Haar distribution by torsion-freeness.
On the small singular projection \(p\) up to \(h\) we have
\[
  \|(A+B V)p\|\le h+r,\qquad
  p(\operatorname{Re}V)p
         \le\left(\frac{r^2-A^2-B^2}{2AB}+\frac{Hh}{2AB}\right)p
         \le(-1/2+6h/H)p .                                         \tag{5}
\]
The bound on the real part uses the difference of the Gram operators of \((A+B V)p,-rWp\), with sum of norms at most \(H\).
For the last bound use \(r\le B\le A\).

The projection of \(|A+B V|\) up to \(h+r\) is injective on the range of \(p\), by the strict inequality on its spectral complement.
So its trace bounds \(\mu(h)\) by polar decomposition.
As \(|A+B e^{it}|\ge 2\sqrt{AB}|\cos(t/2)|\), the chord bound for sine gives
\[
           \mu(h)\le \sqrt3\,(h+r)/H\le4\max(h,r)/H .                 \tag{6}
\]
Apply the same [spectral comparison as in C9 v2](Yin_C_A0009_v2.md#finite-trace-isotropic-dimension) to the upper bound on the real part in (5).
For \(h\le H/12\) the threshold is in \([-1/2,0]\).
The Haar distribution of the real part has mass \(1/3\) below \(-1/2\) and density at most \(2/(\pi\sqrt3)\) on that interval.
For \(h>H/12\) use the total mass.
Thus
\[
                        \mu(h)\le 1/3+8h/H.                          \tag{7}
\]

### Uniformity in the first marking

Suppose first \(\beta>0\) and \(\beta\le6\alpha\), under the exclusion in the table.
We already know the weight at \(l\) is positive.
Consequently one of the weights at \(x,v\) is nonpositive.
The [projection test of C1861](Yin_C_A1861_v1.md#bounds-on-the-excluded-angles) gives \(|P(X_j)|\le Kh\) on the corresponding part carrying the small projection, since \(X_j\ge-1\) and \(|1+\lambda_j|\ge1\).
Here \(K=2H+4\alpha\le6H\), \(H<14\alpha\).
Apply the arc estimate in the same proof to \(s^2P(s+s^{-1})\), of degree four and maximum modulus at least \(\alpha^2\) by the leading coefficient.
With the cubing factor three and both signs of angle already counted in circle measure, this gives
\[
                  \mu(h)\le12(Kh/\alpha^2)^{1/4}
                       \le72(h/H)^{1/4}.
\]

In the other two ranges \(\beta<0\) or \(\beta>6\alpha\), (3) gives
\[
           P(x)/(\alpha\beta)\le-(2-x)/2
\]
since \(m\le-1/2\) and \(q(x+1)\le1/2\).
Use \(t_0\le0\), \(|1+\lambda_0|\ge\sqrt3\), and
\[
           2-x=4\sin^2(\theta/6)\ge 4\theta^2/(9\pi^2).
\]
The same projection test bounds the mass by
\[
            \mu(h)\le\frac32\sqrt{\frac{2Kh}{\sqrt3\,\alpha|\beta|}}
                          \le9\sqrt{h/r},
\]
using \(H<2(\alpha+|\beta|)\).
For \(h\le r\), take the geometric mean of two copies of this bound and one copy of (6), obtaining \(\mu(h)\le7(h/H)^{1/3}\).
For \(r<h\le H\) use (6) alone.
This proves the first inequality of (1) in all cases, with \(h>H\) immediate.

By integration of nonnegative level masses,
\[
            \log H-\ell(T)=\int_0^H\mu(h)\,\frac{dh}{h}.
\]
It is bounded by \(4(1+\log72)<22\) using also \(\mu(h)\le1\).

### The second marking

Equation (3) now gives \(P(x)/(\alpha\beta)=-(2-x)-(-1-2m)\).
The test at \(t_0\le0\) gives the spectral gap in (2) by keeping just the constant term in the absolute value.
Keeping \(2-x\) instead gives
\[
           \mu(h)\le\frac32\sqrt{\frac{Kh}{\sqrt3\,\alpha|\beta|}}
                          \le6\sqrt{h/d}
\]
as \(K/(\alpha|\beta|)\le12/d\).
To estimate the logarithmic loss, integrate the last bound capped at one up to \(d\), (7) from \(d\) to \(r\), and (6) capped at one from \(r\) to \(H\).
This gives at most
\[
      2(1+\log6)+\tfrac13\log(r/d)+8r/H+1+\log4
              <11+\tfrac13\log(r/d),
\]
since \(r\le H/3\).
For integral coefficients \(d\ge1\) and \(r\le H\), proving the last consequence.

## Current assessment

[Selected decision](#decision-reviewed-coefficient-regions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:39 |
| status | open |
| reason | The cutoff calculations and the estimates uniform in the coefficient ratios await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit coefficient tests for the two markings with power bounds, logarithmic estimates and a gap in the second marking. |
| argument | [Argument](#argument) | Quadratic sign conditions on the roots and integration using two Haar comparisons. |
| dependency | [C1861](Yin_C_A1861_v1.md#decision-reviewed-angular-criterion) | Angular weights, projection test and polynomial arc estimate. |
| dependency | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Haar law of a relative group unitary and comparison of projections under compression. |

### Decision reviewed-coefficient-regions

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:42 |
| status | proved |
| reason | I accept the classifications and bounds after checking the quadratic roots, the inequalities at all cutoffs and the integration over the three coefficient scales against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit coefficient tests for the two markings with power bounds, logarithmic estimates and a gap in the second marking. |
| argument | [Argument](#argument) | Quadratic sign conditions on the roots and integration using two Haar comparisons. |
| dependency | [C1861](Yin_C_A1861_v1.md#decision-reviewed-angular-criterion) | Angular weights, projection test and polynomial arc estimate. |
| dependency | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Haar law of a relative group unitary and comparison of projections under compression. |
| review | [R1825](../audits/reviews/Yin_R_A1825_v1.md#finding) | Independent inspection of the full statement, both classifications and the quantitative estimates. |
