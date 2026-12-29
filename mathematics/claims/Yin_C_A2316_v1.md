---
author: Yin
---

# Rapidly decreasing rational Fourier coefficients and logarithmic loss in an amenable subgroup

I obtained this project deduction for Yin on 29 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) on [S10](../strategies/Yin_S_A0010.md#route) and torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
Orthogonal endpoints at both ends of a string make the singular distributions of different lengths add exactly.
The amplitudes can be calculated by a single rational expression in a larger group.

## Statement

Write \(D_{\mathbb Q}\) and \(R_{\mathbb C}\) for the actual division and star-regular closures of the respective group rings in the affiliated algebra for left convolution.
Write \(b_T(x)=\tau\mathbf1_{(0,x]}(|T|)\) for positive singular mass with the regular probability trace, and use the rank distance \(\operatorname{rk}(T-U)\).
For a finitely generated group \(L\) let \(\mathcal B(L)\) consist of limits of elements of \(\mathbb QL\) simultaneously in the rank distance and the group \(\ell^1\) norm.
View \(\ell^1(L)\) as operators in the regular representation.

The following are equivalent.

1. The complex zero-divisor assertion of A0002 holds on torsion-free amenable groups.
2. On every finitely generated torsion-free amenable \(L\), each selfadjoint \(T\in\mathcal B(L)\) has
   \[
                         \int_0^1 b_T(x)\,\frac{dx}{x}<\infty .
   \]
3. Whenever \(L\) is as in 2 and \(G\ge L\) is finitely generated torsion-free,
   \[
                    D_{\mathbb Q}(G)\cap\mathcal B(L)
                               \subseteq R_{\mathbb C}(L).             \tag{1}
   \]
   It suffices to test selfadjoint elements of the intersection.

In fact the tests in 2 and 3 need only selfadjoint elements with dyadic rational Fourier coefficients, with no coefficient in height zero for some epimorphism to \(\mathbb Z\), satisfying for word length in a fixed finite marking and some \(a,c>0\)
\[
                     \sum_{|g|\ge n}|T_g|\le c\exp(-\exp(a n))
                                  \qquad(n\ge1).                       \tag{2}
\]

Suppose A0002 fails.
For any
\[
           1-10^{-9}<\eta\le1,\qquad
           m_j=\left\lceil 2^{j/\eta}\right\rceil,\qquad
           f_\eta(w)=\sum_{j\ge1}2^{-m_j}w^j
\]
there are \(L\le G\) as in 3 and such a selfadjoint \(T\) in the left side of (1) with
\[
          \boxed{\quad T\notin R_{\mathbb C}(L),\qquad
                    b_T(e^{-v})\asymp v^{-\eta}\quad(v\to\infty).\quad} \tag{3}
\]
More precisely \(L=K\wr\mathbb Z\) with restricted lamps and shift \(S\).
There are nonzero positive \(A,B\in\mathbb ZK\) of product zero, with \(\operatorname{rk} A=1/2\), for which
\[
             Y=B f_\eta(SA) S B S^{-1},\qquad T=Y+Y^*.                 \tag{4}
\]
One may use the same \(K,A,B,L\) for every \(\eta\).
If \(T_n\) truncates (4) through \(j=n\), then
\[
                      \operatorname{rk}(T-T_n)
                              =2(\operatorname{rk} B)^2 2^{-n}.       \tag{5}
\]
The same group \(G\) carries an injective square integral matrix with positive singular mass at least \(c'v^{-\eta}\) up to \(e^{-v}\) for all large \(v\), \(c'>0\).

The example does not give a negative logarithm for an integral matrix on the amenable subgroup.
There is an unconditional version of (2)–(5) and the noninclusion in (1) with torsion allowed, starting with \(K\) cyclic of order two.

## Argument

### Fixed lamps and their strings

Under A0002 every nonzero scalar in \(\mathbb QL\) is injective by [C2189](Yin_C_A2189_v1.md#the-scalar-case).
The rank distance on these scalars is discrete, so \(\mathcal B(L)=\mathbb QL\).
The integral logarithmic bound for amenable groups in [C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) gives 2 after clearing denominators, and (1) follows immediately.

Under failure choose \(K,A\) by [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question) with the one-term tuple \((1/2)\).
Take a nonzero integral right annihilator \(x\) there and \(B=xx^*\).
For the unconditional example take \(A=1+u,\ B=1-u\) with \(u\) the nonidentity element of the group of order two.
In both cases \(L\) is finitely generated and amenable, and it is torsion-free in the conditional case by projection to the shift group.

Write \(A_i=S^i A S^{-i}\) and likewise \(B_i\).
Let \(p_i,q_i\) be their support projections.
They are orthogonal at each site and belong to independent factors at different sites.
Put \(b=\tau(q_i)>0\) and for \(j\ge1\)
\[
   Z_j=B_0(SA)^j B_1=B_0 A_1\cdots A_j B_{j+1} S^j.
\]
The final and initial support projections are respectively
\[
   F_j=q_0 p_1\cdots p_j q_{j+1},\qquad
   I_j=q_{-j}p_{1-j}\cdots p_0 q_1 .
\]
They each have trace \(b^2 2^{-j}\).
The \(F_j\) are pairwise orthogonal by the right endpoint of the shorter string and the \(I_j\) by its left endpoint.
Also every \(F_j\le q_0\) and every \(I_j\le p_0\).
Thus all these projections are mutually orthogonal.
On \(I_j+F_j\) the operator \(Z_j+Z_j^*\) has the two off-diagonal entries \(Z_j,Z_j^*\) between the two summands.
Its positive singular distribution is twice that of \(Z_j\).

The series (4) converges in \(\ell^1\) since \(\|Z_j\|_1\le \|B\|_1^2\|A\|_1^j\).
The supports lie in a ball of radius \(O(1+j)\) by the displayed word for \(Z_j\).
Hence summing the doubly exponentially small bounds over \(j\) at least linear in \(n\), with a fixed additive shift, gives (2) after decreasing \(a\).
The heights of \(Z_j,Z_j^*\) are \(j,-j\), so distinct terms never contribute to the same coefficient.
The coefficients are dyadic.
The orthogonality gives (5) by summing the traces of all omitted summands, proving membership in \(\mathcal B(L)\).

### Both bounds on the singular mass

On its positive support and with normalized trace there, the singular distribution of \(Z_j\) is the product distribution of \(j\) copies of the positive part of the law of \(A\) and two copies for \(B\), each normalized on its support.
This follows by the product trace and the final unitary shift.
The negative logarithmic parts of these two input laws have finite means by C2197.
Write \(l_j=m_j\log 2\).
On multiplying by \(2^{-m_j}\), the negative of the logarithm is at least \(l_j-O(j+1)\), and is at most \(l_j\) plus a sum of nonnegative random variables of total mean \(O(j+1)\).
The first bound uses just the two operator norms.

For \(l_j\ge2v\) and large \(v\), all the positive mass of that summand contributes to \(b_T(e^{-v})\).
The sum of \(2^{-j}\) over these indices has order \(v^{-\eta}\), since the least such \(j\) is \(\eta\log_2 v+O(1)\).
For the upper bound sum the entire mass over \(l_j\ge v/2\), again of this order.
Over the remaining indices the contribution is at most
\[
                     \frac{C}{v}\sum_{j\ge1}2^{-j}(j+1)
\]
by the mean estimate.
This proves the two-sided bound and divergence since \(\eta\le1\).

### The whole operator cannot be regular on the subgroup

Set \(r_j=2^{-m_j}\) and put
\[
              Q=B_0\big((1-SA)^{-1}-1\big) B_1\in D_{\mathbb Q}(L).
\]
Indeed \((SA)^n=A_1\cdots A_n S^n\) has rank \(2^{-n}\), so any vector in the kernel of \(1-SA\) belongs to ranges of arbitrarily small dimension.
The inverse exists and the geometric sum through order \(n\) differs from it by rank at most \(2^{-n-1}\).
Thus \(Q\) is the affiliated sum of the \(Z_j\), \(j\ge1\).
This also follows by uniqueness of the rank limit since the direct sum on the orthogonal initial and final projections has tails of rank \(b^2 2^{-n}\).

If \(T\in R_{\mathbb C}(L)\), then \(Y=q_0 T\) belongs to the same ring since \(q_0=B_0 B_0^\dagger\).
Here \(\dagger\) denotes the relative inverse.
Taking the inverse of each \(Z_j\) between its initial and final projections gives
\[
                  Y Q^\dagger=\sum_{j\ge1} r_j F_j\in R_{\mathbb C}(L).
\]
The block inverse description follows directly by polar decomposition on the orthogonal summands.
The distinct rational eigenvalues have logarithmic heights \(m_j\log 2\) and masses \(b^2 2^{-j}\).
Their weighted sum diverges.
This contradicts [C2294 (1)](Yin_C_A2294_v1.md#eigenvalues) since the integral sign hypothesis on \(L\) holds by C2197.
In fact the same argument excludes \(T\) from the complex regular closure in **every** overgroup satisfying that sign hypothesis.
The subgroup trace and relative inverses are preserved by right coset decomposition.

### Evaluating on the original lamp sites

For membership in the larger division closure we need the first-return calculation of [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) on the **specific** bits \(1-p_i\), without passing to a comparison whose two streams would use different sites.
We detail the modification.

In \(P=K*K\), formula (10) of [C248 v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) puts \(1-p_0\) in \(D_{\mathbb Q}(P)\).
Use \(A\) in the first factor and its copy in the second, both positive of rank \(1/2\).
The formula gives the kernel projection in the original first factor.
Prepare the common group \((P*P)\wr\mathbb Z\), containing \(L\) with its given shift and the original \(K\) in the first copy of \(P\) at each site.
Use the bits \(d_i=1-p_i\) on this group.
At one site let \(d\) denote the bit and \(d'\) its free copy in the other \(P\).
The [calculation of C491 (2)](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) gives
\[
  W=(1-d)(2d'-1)d+d(2d'-1)(1-d),\qquad
  V=W d+ W^{-1}(1-d).
\]
Here \(W\) is an affiliated unit, \(V^2=1\) and \(V d V=1-d\).
In fact \(V=D U D^{-1}\) with \(D=d+|W|(1-d)\) a positive affiliated unit commuting with \(d\), and \(U=\operatorname{sgn} W\) a selfadjoint unitary interchanging the outcomes.
Only \(V\) and \(d\) are needed in the formulas.

Apply the allocation, tables and instructions of [C2309 v2](Yin_C_A2309_v2.md#allocation-of-the-bits) and the two inverse-domain cuts of [C2312](Yin_C_A2312_v1.md#recognizing-a-complete-time-orbit) with the following choices.

* Use \(C=1\) and one copy of \(P*P\) per bit throughout.
  All marker probabilities are unchanged in the normalized calculation.
  Shifts, segment rotations and site identifications permute these copies.
  The gap and consecutive-gap readings use only those shifts and the bit projections.
  Use the individual \(V_i\)'s for the initial six changes of bit value and their inverses for undoing them.
  Conjugation by each carries diagonal events to the stated diagonal events even though it need not preserve arbitrary adjoints.
* On the finite address set, use the same commuting involutions \(V_i\) at the address sites in place of (3) of C2309 v2.
  On any fixed set of addresses the unitary model using the \(U_i\)'s gives the faithful matrix representation there, since the flips are independent between sites and the coefficient group acts in a separate factor.
  Conjugation by the product of the corresponding \(D_i\)'s gives the desired matrix units with \(V_i\)'s.
  This similarity fixes the diagonal and all data coefficients.
  Consequently it preserves multiplication, actual invertibility and the exact scalar inverse corner.
  The routing words use the involutions themselves in \(1-J+V_i J\) for the indicated Boolean lists \(J\).
  They require no adjoints of the substituted involutions.
  A variable instruction obtains \(V_i\) by a site permutation of a single fixed expression for \(V\).
  Unbounded entries are allowed in the affiliated register calculation.
* The time orbit projection and the initial time cut of C2312 use only diagonal events.
  The instructions still preserve each time cylinder and the rotation acts trivially on the data and address group.
  The advance cut at the last time is nilpotent on each retained orbit.
  Thus identity padding off the selected orbits and then off their starts gives actual inverses exactly as there, using injectivity of the similar matrix in the second step.
  The final address subprojection only needs the scalar compression of this inverse, which the similarity left unchanged.

Use \(r_0=1/2\) and the \(r_j\) above for \(j\ge1\).
The bit lengths in [C2312 (1)](Yin_C_A2312_v1.md#statement) have exponent \(1/\eta<1/(1-10^{-9})\).
Thus the same address capacity and number of instructions apply, with the input matrices of [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners).
Matching the site sums by the HNN embeddings of C2309 v2 puts the output on the common sites.
The original marker \(d_0\) cuts the output there.
Adding its conjugate by \(V_0\) removes this marker because the other diagonal events use only positive sites.
We have obtained, in the rational division closure of a countable overgroup,
\[
                     X=\sum_{j\ge0} r_j p_1\cdots p_j(1-p_{j+1}).
\]
The product is empty for \(j=0\).
Take the subgroup generated by \(L\) and all the finitely many labels of this expression.
This is the required \(G\).
All the constructions preserve torsion-freeness in the conditional case by the direct sum, free product, shift and HNN arguments of C491 and C2309 v2.
There is no amenability assertion about this enlargement.

Since \(F_j\le p_1\cdots p_j(1-p_{j+1})\), the identity \(XQ=Y\) holds on each \(I_j\) and both sides vanish on their joint complement.
This proves \(T\in D_{\mathbb Q}(G)\).
The displayed \(X\) is itself an affiliated unit, with masses \(2^{-j-1}\) at \(r_j\).
Hence \(b_X(e^{-v})\asymp v^{-\eta}\).
Its [actual Schur realization from C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) is square and injective by elimination, with at least this positive singular mass before denominator clearing.
Clearing denominators changes \(v\) by a fixed additive constant, proving the integral conclusion on \(G\).

## Current assessment

[Selected decision](#decision-reviewed-amenable-series)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:21 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two amenable tests, the dyadic series, exact rank error, two-sided singular tail, failure of descent, actual division expression and integral realization. |
| argument | [Argument](#argument) | Orthogonal string ends, product log estimates, algebraic height obstruction and the address computation on the specified lamp sites. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of a nonzero scalar on an amenable group with domain group algebra. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral determinant sign and finiteness of both input means on the positive supports. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral scalar of rank one half with a nonzero integral right annihilator on a torsion-free amenable group under failure. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Exclusion of the extracted diagonal even over the complex regular closure. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Exact kernel projection with a complementary positive input in a free copy. |
| dependency | [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Rational inverse corners with the saving in the bit length. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Site embeddings, gap readings, allocation, routing, finite computation and compression. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Whole time orbit, two actual inverses and the bit length hypothesis. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Similarity of the actual rational bit flip to a unitary flip and the torsion-free group operations. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Injective integral Schur realization of the positive diagonal and transfer of its small singular mass. |

### Decision reviewed-amenable-series

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:26 |
| status | proved |
| reason | The two endpoint conflicts make the strings orthogonal on both sides. The quotient by the unweighted sum recovers a diagonal with divergent height sum. R2284 verifies the exact tail order and the actual inverse calculation using the prescribed sites in the larger group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two amenable tests, the dyadic series, exact rank error, two-sided singular tail, failure of descent, actual division expression and integral realization. |
| argument | [Argument](#argument) | Orthogonal string ends, product log estimates, algebraic height obstruction and the address computation on the specified lamp sites. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of a nonzero scalar on an amenable group with domain group algebra. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral determinant sign and finiteness of both input means on the positive supports. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral scalar of rank one half with a nonzero integral right annihilator on a torsion-free amenable group under failure. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Exclusion of the extracted diagonal even over the complex regular closure. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Exact kernel projection with a complementary positive input in a free copy. |
| dependency | [C2307](Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Rational inverse corners with the saving in the bit length. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Site embeddings, gap readings, allocation, routing, finite computation and compression. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Whole time orbit, two actual inverses and the bit length hypothesis. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Similarity of the actual rational bit flip to a unitary flip and the torsion-free group operations. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Injective integral Schur realization of the positive diagonal and transfer of its small singular mass. |
| review | [R2284](../audits/reviews/Yin_R_A2284_v1.md#finding) | Independent inspection of both tests, the conditional and unconditional strings, the domain changes and the spectral comparisons. |
