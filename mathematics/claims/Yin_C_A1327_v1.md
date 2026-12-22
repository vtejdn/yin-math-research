---
author: Yin
---

# Sharp bounds on the failure of additivity at every logarithmic cutoff

A scalar discrepancy between two products with the same singular laws of the individual factors forces a specific overlap of the two small singular tails.
Their separate logarithmic divergences need not provide it.
There are commuting examples with the discrepancy and with both tails of exact order the reciprocal of logarithmic depth.

I developed this test on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It concerns one way to obstruct the logarithms in [C1325](Yin_C_A1325_v1.md#a-product-identity).
The upper comparison for the loss uses the [absolute difference of quantiles in C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates).

## Statement

Work in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Use the normalized matrix trace for matrices.
For any contraction \(X\) put \(a_X=-\log|X|\), with value \(+\infty\) on the kernel.
Use the decreasing quantile \(a_X^\downarrow\) on \((0,1)\) of this extended spectral variable, and put
\[
             F_X(t)=\tau\mathbf1_{(t,\infty]}(a_X),\qquad
             L_T(X)=\int_0^T F_X(t)\,dt,\qquad T\ge0.
\]
Only finite cutoffs are used.
In the following bounds a kernel **does** contribute, at cost \(T\) per unit trace.

### Two products with given marginal laws

Write \(a=a_X^\downarrow\), \(b=a_Y^\downarrow\).
For arbitrary contractions \(X,Y\),
\[
 \int_0^1\min(T,a(u)+b(u))\,du
       \ \le\ L_T(XY)\ \le\
 \int_0^1\min(T,a(u)+b(1-u))\,du .                                  \tag{1}
\]
Both bounds are attained simultaneously for all \(T\) by choosing two commuting positive contractions with the given individual laws, using the same order or opposite orders respectively.
Equivalently the defect \(\delta_T=L_T(X)+L_T(Y)-L_T(XY)\) satisfies
\[
 \int_0^T\big(F_X(s)+F_Y(T-s)-1\big)_+\,ds
      \ \le\ \delta_T\ \le\
 H_T(X,Y):=\int_0^T\min\{F_X(s),F_Y(T-s)\}\,ds.                       \tag{2}
\]
In particular for \(X_1,\ldots,X_r\) contractions and \(s_i\ge0\), \(\sum_i s_i=T\),
\[
        \sum_i L_{s_i}(X_i)\le L_T(X_1\cdots X_r)
                            \le\sum_i L_T(X_i).                     \tag{3}
\]

Suppose \(X,Y,Z,W\) are injective contractions, the pairs of individual singular laws of \(X,Y\) and \(Z,W\) agree up to exchange and
\[
                            XY=e^{-d} ZW,\qquad d>0.                \tag{4}
\]
One may use equality of singular laws in (4), even across tracial algebras.
Then
\[
 \begin{split}
           d-o(1)&\le H_T(X,Y)-
                 \int_0^T\big(F_X(s)+F_Y(T-s)-1\big)_+\,ds,\\
      \liminf_{t\to\infty}t\big(F_X(t)+F_Y(t)\big)&\ge d .           \tag{5}
 \end{split}
\]
Each of \(L_T(X),L_T(Y)\) tends to infinity.
If \(F_X(t)+F_Y(t)=O(1/t)\), then both \(F_X(t)\) and \(F_Y(t)\) are bounded below by \(c/t\) for some \(c>0\) at all large \(t\).
This regime occurs already in an abelian probability algebra.
The example makes no assertion about rational group rings.

If the four injective factors in (4) are bounded matrices over a rational regular closure of a group in the sense of [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), there is one integral square matrix \(B\) on that group for which
\[
   \liminf_{t\to\infty}t\,\operatorname{Tr}_G
              \mathbf1_{(0,e^{-t}]}(|B|)>0.                         \tag{6}
\]
Here the trace is summed, zero is omitted and no rank hypothesis is required.
For bounded factors one can first multiply each of the four by the same small positive rational to make them contractions.

## Argument

### Splitting a cutoff

First assume \(X,Y\) boundedly invertible.
For \(s\in[0,T]\) raise the singular values of \(X\) below \(e^{-s}\) to that number by polar decomposition, and do the same for \(Y\) at \(e^{-(T-s)}\).
Call the results \(X',Y'\).
Then \(X^*X\le X'^*X'\), hence \((XY)^*XY\le(X'Y)^*X'Y\).
Next \(YY^*\le Y'Y'^*\) compares the products with their adjoints on the other side.
Positive ordering gives ordered singular laws by the [spectral subspace comparison](Yin_C_A1192_v1.md#expansion-in-a-positive-direction), and a square matrix and its adjoint have the same singular law.
The new product has inverse of norm at most \(e^T\).
Thus
\[
      L_T(XY)\ge L_T(X'Y')
              =-\tau\log|X'Y'|=L_s(X)+L_{T-s}(Y).                 \tag{7}
\]
The last equality uses logarithmic multiplicativity for bounded invertibles, for instance [C1192 before (4)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) with the positive invertible polar factors.

The maximum of the right side is \(\int_0^T\max(F_X(s),F_Y(T-s))\,ds\).
Indeed the first integrand decreases and the second increases, so one may split at their crossing, including at an endpoint.
For nonnegative numbers \(x,y\) the length in \((0,T)\) of the union of \(s<x\) and \(T-s<y\) is \(\min(T,x+y)\).
With \(x=a(u)\), \(y=b(u)\), the two sets of \(u\) at a fixed \(s\) are nested initial intervals, up to endpoints.
Integrating the union in the other order proves the lower bound in (1).

### The opposite order

Put \(M=Y\), \(V=e^{-T}(XY)^{-1}\), so \(MV=e^{-T}X^{-1}\).
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) with left factor the identity, the integral distance of the decreasing logarithmic quantiles of \(MV\) and \(M\) is at most \(\tau|\log|V||\).
The quantiles are \(a(u)-T\) and \(-b(1-u)\), while the absolute logarithmic integral of \(V\) is that of \(a_{XY}-T\).
Consequently
\[
             \int_0^1|a(u)+b(1-u)-T|\,du
                          \le \tau|a_{XY}-T|.
\]
The two signed variables inside the absolute values have the same integral by logarithmic multiplicativity.
Using \(2\min(T,x)=T+x-|x-T|\) proves the upper bound in (1).

For general contractions we may first replace \(X,Y\) by \(|X|,|Y^*|\) without changing either law or the product singular law.
Indeed replacing \(X\) preserves the product Gram matrix, and then replacing \(Y\) preserves the Gram matrix on the other side.
Raise the two positive operators to a floor \(e^{-N}\) by functional calculus.
The products converge in norm to their original product of positive operators.
The function \(u\mapsto\min(T,-\log u)\) extended at zero is continuous on \([0,1]\), and both integrals in (1) are unchanged for \(N\ge T\).
This gives (1) in general.

Multiplication operators on \((0,1)\) with values \(e^{-a(u)}\) and respectively \(e^{-b(u)}\) or \(e^{-b(1-u)}\) give sharpness, with \(e^{-\infty}=0\).
The defect in the two scalar comparisons is the integrated length of the intersection of the same two events in the proof of (7).
For the opposite order one interval is initial and the other terminal, so the intersection at \(s\) has length \((F_X(s)+F_Y(T-s)-1)_+\).
For the same order the length is the smaller of the two.
This proves (2).
It also proves (3) by induction using (7), now valid in general by (1), and the nonnegativity in (2).

### A discrepancy and its size

The product \(ZW\) is injective.
Hence \(L_T(XY)-L_T(ZW)\to d\) by bounded convergence applied to the difference of the scalar truncations of \(a_{ZW}+d\) and \(a_{ZW}\).
By (2) this difference of losses is at most the difference of the two bounds for the common pair of marginals.
This proves the first assertion of (5).
For \(T=2t\), splitting at \(t\) bounds \(H_{2t}\) by \(t(F_X(t)+F_Y(t))\).
If \(F_X\) were integrable, dominated convergence in \(s\) would give \(H_T\to0\) since \(F_Y(T-s)\to0\) for each fixed \(s\).
The same applies with the roles exchanged.

If the tails sum to at most \(K/t\) for large \(t\), the two intervals of length \(\eta T\) at the ends in \(H_T\), \(0<\eta<1/2\), contribute at most \(2K\eta/(1-\eta)\) together.
Choose \(\eta\) so this is below \(d/4\).
The remaining integral is at most \(T\min(F_X(\eta T),F_Y(\eta T))\) and at least \(d/2\) for large \(T\).
This gives both pointwise lower bounds.

For an example take an integer \(j\ge0\) with probabilities \(2^{-j-1}\), and \(h_j=2^j-1\).
Set \((a_X,a_Y)=(h_j,h_j)\), and let \((a_Z,a_W)\) be a fair independent ordering of \((h_{j+1},0)\) conditional on \(j\).
Use the exponentials of the negatives as the four factors.
Each marginal has mass \(1/2\) at zero in logarithmic coordinates and \(2^{-k-1}\) at \(h_k\) for \(k\ge1\).
Since \(h_{j+1}=2h_j+1\), interchanging the two pairs gives (4) with \(d=1\).
Both tails have the asserted order.

Finally apply the [small singular value bound in C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) to \(X,Y\).
Take the direct sum of the two integral tests and pad by zero rows or columns to a square.
For \(s=e^{-t}\) the positive cutoff in the tests is \(s/\sqrt{1+s^2}\le s\).
The summed positive mass of this square up to \(s\) therefore bounds \(F_X(t)+F_Y(t)\) from above, even with the normalization in (5).
The two original matrices have no kernel.
This proves (6).

## Current assessment

[Selected decision](#decision-reviewed-log-cutoffs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:30 |
| status | open |
| reason | The two sharp bounds and the necessary overlap for a scalar discrepancy await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), attainment, both scales and the group ring consequence. |
| argument | [Argument](#argument) | Equations (1)–(7), limiting steps, example and integral realization. |
| dependency | [C1192 quantiles](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Integral distance of logarithmic quantiles for one change of coordinates. |
| dependency | [C1192 expansion](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Spectral comparison and logarithmic multiplicativity for bounded invertibles. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Positive singular tail of an integral matrix for each rational regular expression. |

### Decision reviewed-log-cutoffs

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:34 |
| status | proved |
| reason | I accept the proof of both sharp comparisons, the overlap required at each large depth and the summed integral test. The sharp couplings require only realization on an interval and do not give group ring examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), attainment, both scales and the group ring consequence. |
| argument | [Argument](#argument) | Equations (1)–(7), limiting steps, example and integral realization. |
| dependency | [C1192 quantiles](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Integral distance of logarithmic quantiles for one change of coordinates. |
| dependency | [C1192 expansion](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Spectral comparison and logarithmic multiplicativity for bounded invertibles. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Positive singular tail of an integral matrix for each rational regular expression. |
| review | [R1280](../audits/reviews/Yin_R_A1280_v1.md#finding) | Complete proof and dependencies, including the two orderings, the normalization and positive spectrum in (6). |
