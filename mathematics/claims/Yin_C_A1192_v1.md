---
author: Yin
---
# Approximating logarithmic singular values on intervals of unit trace

When the logarithmic scale moves, ordinary weak convergence can hide most of the determinant.
The following criterion describes exactly when all the scales of a fixed matrix, up to bounded absolute error in integral, can be given by a list of real numbers of length its width.
The unit of length is the trace of the identity in one coordinate.
There is no discreteness assumption on ranks.

I give this result for Yin on 22 December 2026 UTC as part of the [determinant investigation](../tasks/Yin_T_A0006_v2.md#contract).
The proof uses the [valuation at a loss of rank](Yin_C_A1191_v1.md#two-alternatives).
A small error in rank need not give a small error in logarithmic integral.
The bound on the product of a small rank and a moving center is what allows reduction over the limiting division ring.

## Statement

Use the [families, conventions and regular expressions of C1191](Yin_C_A1191_v1.md#scalar-hypothesis).
For a matrix \(M\) of width \(n\), let \(q_M\) be the decreasing rearrangement on \((0,n)\) of the real spectral variable
\[
                     \ell(|M|),\qquad \ell(s)=
             \begin{cases}\log s&s>0,\\0&s=0.\end{cases}
\]
In particular a kernel contributes at the **number zero**, among the logarithms.
Write
\[
    w(M)=\inf_{b_i\in\mathbb R}
            \sum_{i=1}^n\int_{i-1}^{i}|q_M(t)-b_i|\,dt .           \tag{1}
\]
The infimum uses a median on each interval and permits the value infinity for the integral.
The constants can be taken in decreasing order.

The following conditions on the family are equivalent.

* For every fixed scalar regular expression its logarithm with the above convention is integrable, with uniformly bounded mean absolute deviation about its mean.
* For every fixed regular matrix \(M\), \(\sup w(M)<\infty\).

More precisely take any sequence and ultrafilter as in C1191.
Under these conditions, in the first alternative of that result all \(b_i\) can be taken zero for a bound along the ultrafilter.
In the second alternative reduce \(M\) over the division ring \(E\) with the valuation \(v\), using invertible multipliers over its valuation ring and allowing diagonal elements of either sign of value.
If \(a_1,\ldots,a_r\) are the nonzero diagonal elements, take representatives by regular expressions.
Use the decreasing list with multiplicities
\[
          \big\{m(a_{1,j}),\ldots,m(a_{r,j}),
                         \underbrace{0,\ldots,0}_{n-r}\big\}.        \tag{2}
\]
The error in (1) with these constants is bounded along the ultrafilter.
Thus every list giving bounded error there agrees after sorting, to within bounded distance in every coordinate, with the negatives of the pivot values in the sense of the ordered quotient in C1191, padded with zeros.
For polynomial inputs the number of constants tending to minus infinity along the ultrafilter equals the rank lost in the limit.

### A bound for changing coordinates

In any finite tracial von Neumann algebra, for a rectangular affiliated \(M\) and square invertible affiliated \(U,V\) of matching sizes,
\[
  \int_0^n |q_{UMV}-q_M|\,dt
       \le \mathrm t|\log |U||+\mathrm t|\log |V|| .                \tag{3}
\]
The two traces on the right have the respective matrix sizes.
Invertible here means invertible in the affiliated algebra.
No integrability is required of \(M\).

## Argument

### Area between tails

For real laws of the same finite mass, the integral distance of their decreasing rearrangements equals the integral over \(t\in\mathbb R\) of the absolute difference of their masses on \((t,\infty)\).
Indeed write the distance of two real numbers as the integral of the difference in absolute value of the two upper indicators.
At fixed \(t\) the upper sets for the rearrangements are nested initial intervals, giving the assertion by integration.
In particular sorting two lists does not increase their matching cost, by the same upper indicators before sorting.
The assertion about medians follows by integrating the upper and lower masses on either side of a proposed constant.
If an integral is infinite for all constants we may still choose medians.

Use the tails
\[
                   N_M(t)=\mathrm t\mathbf1_{(e^t,\infty)}(|M|).
\]
The upper tail for \(q_M\) is \(N_M(t)\) plus the nullity for \(t<0\), and \(N_M(t)\) for \(t\ge0\).
For a pair of matrices of the same size and rank it follows that the integral distance is exactly \(\int|N_M-N_{M'}|\).
It is unchanged on passing to both adjoints because the positive singular distributions are unchanged.

### Expansion in a positive direction

Take a square \(P\ge I\) on the left.
Then \(N_{PM}\ge N_M\).
For bounded matrices this follows by using the high spectral subspace of \(M\), on which norms cannot decrease, and intersecting with the complementary low space of \(PM\).

First suppose \(P,M\) are bounded.
For \(\epsilon>0\) put \(H=MM^*+\epsilon I\) in the output size.
The tails for the positive square roots of \(PHP\) and \(H\) are ordered by the same argument applied to \(PH^{1/2}\).
The integral of their difference is
\[
                    \tfrac12\mathrm t(\log(PHP)-\log H)
                              =\mathrm t\log P .
\]
For the last equality put \(B=\log P,\ H_s=e^{sB}He^{sB}\).
On \(0\le s\le1\) these operators lie between common positive scalar bounds.
Differentiate the trace of the logarithm by its uniformly differentiable power series in \(I-H_s/c\) for \(c\) above their upper bound.
Cyclicity gives derivative \(\mathrm t(H_s^{-1}H'_s)=2\mathrm t B\).
As \(\epsilon\downarrow0\) the tails converge at every common continuity point by norm convergence of the positive matrices.
Fatou's inequality gives
\[
                 \int_{\mathbb R}(N_{PM}-N_M)\le\mathrm t\log P .    \tag{4}
\]

For general \(P,M\) use the bounded truncations \(\min(P,L)\) with \(L\ge1\) and the polar truncations of \(M\) at \(L\).
The changes have ranks tending to zero, also for the product by the sum and product inequalities.
For any two matrices \(X,Y\) of the same size
\[
                        |N_X(t)-N_Y(t)|\le\operatorname{rk}(X-Y).    \tag{5}
\]
Intersect the high space of one with the kernel of the difference and the low space of the other.
For unbounded inputs the high space can first be cut at a finite upper threshold, so both maps are defined and their difference agrees there with the affiliated difference on the intersection.
Thus the tails converge pointwise in the truncation, which gives the ordering and (4) by Fatou.
Rank is unchanged by the invertible multiplier.
The area formula therefore proves (3) for this left expansion.

An inverse expansion is handled by applying the expansion to the resulting product.
Polar decomposition writes each invertible multiplier as a unitary times the product of an expansion and an inverse expansion, by separating the positive and negative parts of the logarithm.
The sum of the two costs is the absolute logarithmic integral.
Unitary factors preserve the laws.
Passing to adjoints for right multiplication and using the triangle inequality proves (3).

### Reduction and the error in rank

The matrix condition implies the scalar one by the mean versus median inequality.
Assume the scalar condition.
Each individual regular matrix and its relative inverse have finite positive logarithmic moments by [C1191 (8)](Yin_C_A1191_v1.md#taking-limits) and the entry moments.
In particular \(w(M)\) is finite at every member.
If the desired uniform bound failed we could take a sequence with \(w(M_j)\rightarrow\infty\).
It thus suffices to prove the precise assertions along every sequence and ultrafilter.

The first alternative follows from the moment bounds in C1191.
In the second use the pivot algorithm of [C1191](Yin_C_A1191_v1.md#which-ranks-are-lost).
Lift its permutations and transvections to actual matrices on the sequence by choosing fixed regular expressions for the coefficients.
The lifts \(U_j,V_j\) are invertible everywhere by the reverse operations.
Their entries and those of their inverses represent elements of the valuation ring.
For a nonzero such element the scalar centers are bounded above along \(\omega\).
For an element representing zero the absolute centers are bounded by [C1191 (9)](Yin_C_A1191_v1.md#consequences-of-a-moving-center).
Thus all these entries have bounded positive logarithmic moments along \(\omega\) by the scalar condition.
The same is true of the four matrices by the entry estimate.
Polar decomposition identifies the positive logarithmic moment of the inverse with the negative moment on the support.
By (3) the cost of the actual change of coordinates is bounded along \(\omega\).

Put
\[
             X_j=U_jM_jV_j,\qquad
             D_j=\operatorname{diag}(a_{1,j},\ldots,a_{r,j},0,\ldots).
\]
Each entry of \(X_j-D_j\) has rank tending to zero.
We must control the integral cost of replacing \(X_j\) by \(D_j\), since their ranks need not agree.
Let \(L_j\) be one plus the largest absolute scalar center among the entries of
\[
                         X_j,\quad D_j,\quad X_j^\dagger,\quad D_j^\dagger,
\]
taking a maximum of zero for an empty list.
Applying [C1191 (10)](Yin_C_A1191_v1.md#consequences-of-a-moving-center) to each entry support of the difference and each of the finitely many centers gives
\[
                   L_j\operatorname{rk}(X_j-D_j)=O_\omega(1).
\]
Here the projection for a scalar entry \(z\) can be taken to be \(z^\dagger z\), and matrix rank is at most the sum of the entry ranks.

On \([-L_j,L_j]\) the area between the two upper tails of rearranged logarithms is at most \(4L_j\operatorname{rk}(X_j-D_j)\), by (5) and the analogous rank difference bound for nullities.
Outside this interval each individual excess integral
\[
                    \int_0^n (|q_Y(t)|-L_j)^+\,dt ,
                      \qquad Y=X_j,\ D_j ,
\]
is bounded along \(\omega\).
Indeed the positive excess is bounded by the sum of entry excesses above \(L_j-\log h\) using (8) of C1191 for \(h\) entries and integrating upper tails.
For each entry this costs at most its mean absolute deviation plus \(\log h\), since its center is at most \(L_j\).
The inverse gives the same estimate on the negative side, with the empty case immediate.
Adding these four bounds controls the remaining area.
This proves the claimed bounded cost even when ranks disagree.

Finally the law of \(D_j\) is the sum of the laws of the diagonal entries, with the other columns contributing zeros.
Matching the whole law of each scalar logarithm to its own center costs precisely its mean absolute deviation.
Sorting cannot increase this integral distance, by the upper indicator argument.
This proves the assertion for (2) and the uniform equivalence.
The comparison of two sorted lists follows by the triangle inequality, since each step has length one.
For a polynomial input all entries have nonnegative value and the number of positive pivot values is exactly the rank loss by [C1191 (4)](Yin_C_A1191_v1.md#two-alternatives).

## Current assessment

[Selected decision](#decision-reviewed-unit-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:14 |
| status | open |
| reason | I submit the matrix criterion with the identification of the centers and the integral bound on a change of coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform equivalence, choice of centers, rank loss and the estimate for a change of coordinates. |
| argument | [Argument](#argument) | Expansion, truncation, elimination and both parts of the integral error from a rank difference. |
| dependency | [C1191](Yin_C_A1191_v1.md#statement) | Two alternatives, pivot reduction, scalar estimates (8) to (10) and the rank count. |

### Decision reviewed-unit-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:20 |
| status | proved |
| reason | Using the pivot algorithm of C1191, the change of coordinates costs bounded absolute logarithmic integral. The projection estimate controls the effect of ranks tending to zero even when scales diverge. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform equivalence, choice of centers, rank loss and the estimate for a change of coordinates. |
| argument | [Argument](#argument) | Expansion, truncation, elimination and both parts of the integral error from a rank difference. |
| dependency | [C1191](Yin_C_A1191_v1.md#statement) | Two alternatives, pivot reduction, scalar estimates (8) to (10) and the rank count. |
| review | [R1143](../audits/reviews/Yin_R_A1143_v1.md#finding) | The criterion, integral bounds and all choices in that algorithm, including fixed regular representatives, with the estimates of C1191. |
