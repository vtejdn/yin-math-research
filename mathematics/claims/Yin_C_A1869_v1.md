---
author: Yin
---

# Sharp loss in passing from the circle mean to one angle

A single bounded operator can attain the power loss in the angular estimate at every sufficiently small scale.
The operator can have all positive power traces zero.
At the endpoint of quadratic decay of the radial error a family attains the same comparison with uniform constants.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the fields in C1866](Yin_C_A1866_v1.md#one-bounded-example) to test [C1868 (4)](Yin_C_A1868_v1.md#statement).

## Statement

Use \(g_h,\bar g_h,J_\zeta\) and \(L\) of [C1868](Yin_C_A1868_v1.md#statement).
For \(0<\delta<2\) and \(b>0\) there is a bounded \(X\) in a finite tracial probability algebra with \(\|X\|\le3\), \(L=0\),
\[
 \|X^n\|\le C\exp(C n^{b/(1+b)}),\qquad
                  J_1(r)\le C(1-r)^{\delta-1}\quad(1/2\le r<1),
\]
and, as \(T\to\infty\),
\[
  g_{e^{-T}}(1)\asymp T^{-\delta/b},\qquad
  \bar g_{e^{-T}}\asymp T^{-(1+\delta)/b}.                          \tag{1}
\]
For \(\delta=1\) every positive power of \(X\) has trace zero.

For \(\delta=2\) there is a family of finite matrix algebras with tracial states, with the same norm, growth, \(L\) and \(J_1\) bounds uniformly, attaining both orders in (1) at a sequence of scales \(T\to\infty\), one member per scale.
In particular one cannot increase the exponent \(\delta/(1+\delta)\) in [C1868 (4)](Yin_C_A1868_v1.md#statement) for any \(0<\delta\le2\).

## Argument

### Fields and growth

Use the angle law \(\delta |x|^{\delta-1}dx/(2\pi^\delta)\) on \((-\pi,\pi]\).
For \(0<u=|x|\le1\) take the field
\[
           m=\lceil u^{-b}\rceil,\qquad
           X(x)=e^{ix}I_m+2u S_m ,
\]
where \(S_m\) is the upper shift with ones on the first superdiagonal.
Elsewhere take the scalar \(e^{ix}\).
As in [C1866](Yin_C_A1866_v1.md#one-bounded-example), use the integral of normalized matrix traces.
The proof of power growth there applies pointwise with \(\beta=b/(1+b)\), independently of the angle law.
The Brown probability is the image of the angle law under \(x\mapsto e^{ix}\), by the triangular logarithm in each fiber and the [Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002).
In particular \(L=0\) and the power traces are the ordinary moments of the phase.
For \(s=1-r\), \(1/2\le r<1\), one has \(|1-re^{ix}|^2\ge c(s^2+x^2)\).
Thus \(J_1(r)\le C s^{\delta-1}\int_0^\infty y^{\delta-1}/(1+y^2)\,dy\) by scaling, which gives the estimate when \(0<\delta<2\).

### The distinguished angle

At angle one the top right inverse entry of \(I-X(x)\) has modulus
\[
           (2u)^{m-1}|1-e^{ix}|^{-m}\ge 2^{m-1}/u .
\]
When \(u\le c_0 T^{-1/b}\) and \(T\) is large, choosing \(c_0\) sufficiently small makes the logarithm of this bound at least \(2T\).
The smallest singular value therefore contributes at least \(T/m\) to \(g_{e^{-T}}(1)\) in this fiber.
Since \(1/m\ge u^b/2\), integration gives the lower bound \(c T^{-\delta/b}\).

### The mean over the circle

Write \(h=e^{-T}\), \(d=|1-\zeta e^{ix}|\) and \(G\) for the value of \(g_h(\zeta)\) in a single fiber.
The mean of any function of \(d\) alone is independent of \(x\).
In particular for \(0<A\le4\) and \(B\ge A\),
\[
   \int_{\{d\le A\}}\log(B/d)\,dm_{\mathbb T}(\zeta)
                      \le C A(1+\log(B/A)),                        \tag{2}
\]
where \(m_{\mathbb T}\) is normalized Haar measure.
Indeed the measure of \(d\le a\) is at most \(C a\) for all \(a>0\), so integrate the excess of \(\log(A/d)\) above zero.

Every fiber has unregularized logarithm \(\log d\) and norm at most three for \(X\).
Thus \(0\le G\le\log(5/d)\) almost everywhere.
In a scalar fiber the mean is \(O(e^{-T/2}(1+T))\) by using (2) for \(d\le e^{-T/2}\) and \(G\le h^2/(2d^2)\) otherwise.
For matrix fibers with \(u\le e^{-c_1 T}\), \(c_1=1/(4(b+1))\), the integrated contribution is \(O(e^{-c_1\delta T})\) by (2) with the full circle.
Otherwise \(m/u\le2e^{T/4}\).
When \(d>4u\) all singular values are at least \(d/2\), so \(G\le 2h^2/d^2\), exponentially small uniformly in these fibers.

For \(0<d\le4u\) the inverse geometric sum gives
\[
          \|(I-\zeta X(x))^{-1}\|
                \le \frac{m}{4u}(4u/d)^m .
\]
On \(d\ge A=4u\exp(-T/(4m))\) in this range, multiplying by \(h\) gives \(O(e^{-T/2})\), hence \(G=O(e^{-T})\).
On \(d\le A\) use the upper bound \(G\le\log(7u/d)\), since the norm of the pencil is at most \(6u\) and \(h\le u\).
By (2) the remaining mean is at most
\[
                   C u(1+T/m)e^{-T/(4m)}
                             \le C' u e^{-c T u^b}.
\]
Integrating with weight \(u^{\delta-1}\) and substituting \(v=T u^b\) proves the upper bound \(C T^{-(1+\delta)/b}\) for the mean.
The reverse bound for the mean and the upper bound at angle one now follow simultaneously from [C1868 (4)](Yin_C_A1868_v1.md#statement) and the lower bound at angle one.

### Quadratic radial error

Let \(m\to\infty\) along integers and \(a=m^{-1/b}\).
Take the single matrix block above at \(x=a\), of size \(m\), and fill the remaining coordinates with the scalar \(-1\) to reach dimension \(m\lceil a^{-2}\rceil\).
Use the normalized trace.
The block has weight comparable to \(a^2\), so its contribution to \(J_1(r)\) is at most \(C s a^2/(s^2+a^2)\le C s\), and the other coordinates give at most \(s\).
The norm, power growth and \(L\) claims hold as before.
At \(T=(\log2)m/4\) the inverse entry estimate gives at least \(T/m\) in the block and hence \(c a^2\) in the full trace.
The mean estimate for this block, where \(a>e^{-c_1 T}\) for large \(m\), is \(O(a)\).
The other coordinates contribute only an exponentially small mean.
This gives an upper bound \(C a^3\) in the full trace.
Since \(a\asymp T^{-1/b}\), the two other bounds follow once again by (4) of C1868.

## Current assessment

[Selected decision](#decision-reviewed-angular-sharpness)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:09 |
| status | open |
| reason | The angular integral for variable block sizes and the endpoint family await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharpness for each angular exponent up to two, including a fixed example for every exponent below two. |
| argument | [Argument](#argument) | A singular inverse entry at one angle and bounds for the regularized logarithm on shrinking arcs. |
| dependency | [C1866](Yin_C_A1866_v1.md#decision-reviewed-stretched-exponential) | Pointwise growth estimate for the matrix field. |
| dependency | [C1868](Yin_C_A1868_v1.md#decision-initial) | Passage from a mean upper bound and a pointwise lower bound to the other two inequalities. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Identification of Brown measure by logarithmic potential. |

### Decision reviewed-angular-sharpness

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:11 |
| status | proved |
| reason | I accept the sharp orders after checking the inverse entry, the uniform arc split, the endpoint normalization and the two uses of the angular comparison against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharpness for each angular exponent up to two, including a fixed example for every exponent below two. |
| argument | [Argument](#argument) | A singular inverse entry at one angle and bounds for the regularized logarithm on shrinking arcs. |
| dependency | [C1866](Yin_C_A1866_v1.md#decision-reviewed-stretched-exponential) | Pointwise growth estimate for the matrix field. |
| dependency | [C1868](Yin_C_A1868_v1.md#decision-reviewed-angular-tails) | Passage from a mean upper bound and a pointwise lower bound to the other two inequalities. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Identification of Brown measure by logarithmic potential. |
| review | [R1832](../audits/reviews/Yin_R_A1832_v1.md#finding) | Independent inspection of both constructions and the angular estimate at the invoked scope. |
