---
author: Yin
---

# Lower estimates for singular counts under changes of coefficients

To control a small positive singular tail we can instead bound the number of large singular values from below.
The useful lower bound is lower semicontinuous in all scalar parameters even at the zero threshold.
It can then be minimized over compact families of trial subspaces without losing the estimate at zero.
This will allow rank changes in individual trials.

I obtained the following conversion on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
It uses the weight argument in [C1745](Yin_C_A1745_v1.md#statement) without requiring semialgebraic resolvents.

## Statement

Let \(A_\lambda(u)\) be a family of bounded matrices with the same input size \(n\), each over a finite von Neumann algebra with a faithful normal tracial state.
Allow arbitrary nonempty index set for \(\lambda\), varying algebras and real parameters \(u\in\mathbb R^p\).
Suppose we know a continuous semialgebraic function \(d\) with
\[
           \|A_\lambda(u)-A_\lambda(v)\|\le d(u,v),\qquad d(u,u)=0.
\]
Use the trace summed on matrix diagonals.
Write \(r_t(A)=\mathrm t\mathbf1_{(t,\infty)}(|A|)\) for \(t\ge0\), \(r=r_0\).
Suppose all \(r(A_\lambda(u))=\rho(u)\) with finite range.
For a finite set \(\mathcal F\) of real polynomials write
\[
           h_{\mathcal F}(u)=\min\left(\{(1+\|u\|^2)^{-1}\}
                \cup\{|f(u)|:f\in\mathcal F,\ f(u)\ne0\}\right).
\]
Say their signs determine \(\rho\) if identical sign lists, allowing zeros, imply equal values.

The following conditions are equivalent.

1. There is a nonnegative lower semicontinuous semialgebraic \(R\) on \(\mathbb R^p\times[0,\infty)\) satisfying
   \[
         R(u,t)\le r_t(A_\lambda(u)),\qquad R(u,0)=\rho(u) .             \tag{1}
   \]
2. The rank function \(\rho\) is semialgebraic and for some finite list \(\mathcal F\) and positive \(C,\alpha,N\),
   \[
          \rho(u)-r_t(A_\lambda(u))
                   \le C h_{\mathcal F}(u)^{-N} t^\alpha
                               \qquad(0<t\le1).                          \tag{2}
   \]

If they hold, one can take **any** list whose signs determine \(\rho\), with \(N=1\) and constants depending on that list.
One can also take \(h=1\) on any compact set of constant rank, with an exponent independent of the compact set.
All conversions to or from given semialgebraic data can be made effective for real algebraic constants, using positive integer \(C,N\) and positive rational \(\alpha\) in (2).
For the compact assertion only the common exponent is asserted effective unless a semialgebraic compact set with effective data is supplied.

### Holomorphic coefficients

Suppose \(u\) consists of the real coordinates of a complex tuple \(z\), with \(A_\lambda\) polynomial in \(z\) and no conjugate variables.
With effective data as above and either condition, one may compute a finite list of complex polynomials in \(z\), with algebraic coefficients, whose zero pattern determines \(\rho\).
There is a choice of real integral polynomials for (2) with \(N=1\).

## Argument

### A lower semicontinuous bound from the tails

Use the dimension comparison
\[
             r_t(A_\lambda(u))\ge r_{t+d(u,v)}(A_\lambda(v)).
\]
Indeed on the upper spectral space on the right, every nonzero vector has output norm strictly above \(t\) times its norm under the first matrix.
If the dimension exceeded the count on the left this space would intersect the lower spectral space nontrivially.
Assume (2).
Increase \(C\) to at least \(n\), the integer \(N\) to at least one, and take a smaller rational exponent if necessary.
The estimate then holds for all positive \(t\) by total mass and for \(t=0\) by equality.
Use
\[
 R(u,t)=\max\left(0,\sup_v\big\{\rho(v)-
               C h_{\mathcal F}(v)^{-N}(t+d(u,v))^\alpha\big\}\right).       \tag{3}
\]
It is semialgebraic by [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) and lower semicontinuous as a supremum of continuous functions of \(u,t\) for fixed \(v\).
The comparison gives the required upper limit on \(R\).
The choice \(v=u\) gives equality at zero.

### Arbitrary tests and compact sets

Assume (1), so \(\rho\) is semialgebraic and lower semicontinuous.
Take any list of polynomials as in the assertion, including for instance the polynomials from quantifier-free tests for the finitely many level sets.
For \(w=h_{\mathcal F}\) the sets \(\{\rho=r_0,\ w\ge a\}\) for fixed value \(r_0\) and \(a>0\) are compact.
The norm is bounded and each test on a specified sign list is either zero, at least \(a\) or at most \(-a\).
For a second choice let
\[
           w(u)=\min\left((1+\|u\|^2)^{-1},
                     \operatorname{dist}\big(u,\{v:\rho(v)<\rho(u)\}\big)\right)
\]
using infinite distance to the empty set.
Each \(\{\rho<r_0\}\) is closed by lower semicontinuity and the finite range.
Thus \(w\) is positive and semialgebraic.
The same compactness holds because rank \(r_0\) is closed relative to \(\{\rho\ge r_0\}\).
This second weight is bounded below by a positive constant on any compact set of constant rank.

For either weight consider
\[
                 b(t)=\sup_u w(u)(\rho(u)-R(u,t)).
\]
It is bounded, nonnegative and semialgebraic.
On each of the compact sets above the difference \(\rho(u)-R(u,t)\) tends uniformly to zero as \(t\downarrow0\).
Otherwise take a converging subsequence of parameters with positive limiting deficit and contradict lower semicontinuity at threshold zero.
There are finitely many rank values and the discarded part with \(w<a\) contributes at most \(na\).
Thus \(b(t)\to0\).
The [one-variable polynomial estimate in C1745](Yin_C_A1745_v1.md#two-choices-of-weight) gives \(b(t)\le C t^\alpha\) for \(0<t\le1\) for some positive rational \(\alpha\).
This gives both assertions by (1).

### Computation and complex zero tests

For effective data the finite rank list is computed by elimination and real root isolation on the image of the rank graph.
One can use only rational polynomial signs in formulas by specifying every real algebraic coefficient by a polynomial and an isolating interval, then eliminating the extra variables.
Clearing denominators gives the integral polynomials for (2).
For the two weights one can test the inequality for \(b\) directly by real elimination and enumerate positive integer constants and rational exponents until successful.
For a specified effective compact set of constant rank use the same search for its positive lower weight bound.
In (3) the prescribed numeric bounds can be rounded as above.

For holomorphic polynomial matrices use [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) at any one family member.
Each set \(\{\rho\le r_0\}\) is a complex algebraic set, hence given by finitely many polynomial equations by [Noetherianity](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras).
For increasing bounds on number and degree ask whether coefficients exist giving exactly this set.
This is a first-order real question using the semialgebraic rank graph.
If it has a solution it has one in real algebraic coordinates.
Indeed eliminate all but a first coordinate, choose an algebraic point in the nonempty one-dimensional projection by polynomial root isolation and rational samples between roots, then continue with the chosen coordinate fixed.
Thus the search terminates with algebraic coefficients.
Combining the lists over the finitely many ranks yields the claimed zero tests.

## Current assessment

[Selected decision](#decision-reviewed-lower-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:22 |
| status | open |
| reason | Uniformity at rank changes and the effective conversion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between semialgebraic lower estimates and weighted powers, uniformity on compact sets and effective zero tests for holomorphic coefficients. |
| argument | [Argument](#argument) | Supremum of translated bounds, compact weighted rank sets, algebraic rank loci and finite elimination. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial bound for a one-variable semialgebraic envelope tending to zero. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevel sets for complex polynomial matrices with bounded operator coefficients. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order real elimination with rational coefficients. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for a finite polynomial algebra. |

### Decision reviewed-lower-counts

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:24 |
| status | proved |
| reason | I accept the proof. R1710 confirmed lower semicontinuity across rank changes, uniform decay for both weights and recovery of complex zero tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between semialgebraic lower estimates and weighted powers, uniformity on compact sets and effective zero tests for holomorphic coefficients. |
| argument | [Argument](#argument) | Supremum of translated bounds, compact weighted rank sets, algebraic rank loci and finite elimination. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial bound for a one-variable semialgebraic envelope tending to zero. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevel sets for complex polynomial matrices with bounded operator coefficients. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order real elimination with rational coefficients. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for a finite polynomial algebra. |
| review | [R1710](../audits/reviews/Yin_R_A1710_v1.md#finding) | Independent check of both conversions, compact uniformity and effectivity including the holomorphic case. |
