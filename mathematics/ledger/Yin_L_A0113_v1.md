---
author: Yin
---

# Which data a spectral construction must retain

On 20 December 2026 UTC the main research agent for Yin compared the approaches of [S50](../strategies/Yin_S_A0050.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#contract).
The initial candidate was the [four-layer construction](Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture).
The changes below concern its use as a definition.
They preserve the original proposals in that ledger.
The [full review](../audits/reviews/Yin_R_A0799_v1.md#finding) concerns C832–C844 at the stated dependencies.
The two exploratory variants below have no independent verdict.

## A trace and a linear system

A basic question was whether to start with a Sylvester rank and recover the missing logarithm by optimization.
[C846](../claims/Yin_C_A0846_v1.md#decision-reviewed-covariance) and [R801](../audits/reviews/Yin_R_A0801_v1.md#finding) separate these choices even for the fixed relation \(tb=b^2t\).
One can keep the whole rank function, every moment of prescribed bounded length and therefore the scalar covariance on every matrix size over a fixed finite alphabet.
The omitted logarithm of \(1-b\) can still vary from positive values down to minus infinity.
Varying matrix size only changes the number of copies of the same available correlations.
Increasing the word space changes the correlations themselves.

For this reason [C844](../claims/Yin_C_A0844_v1.md#which-germs-occur) starts with one compatible family of regularized logarithms, including the coefficient tests of [C832](../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil).
One may pass to ranks from this information and still remember the trace.
The use of a full germ matters.
The two families in [C834](../claims/Yin_C_A0834_v1.md#statement) and [C835](../claims/Yin_C_A0835_v1.md#statement) have different retained observations.
In the first case the complete vertex traces and extremality survive.
In the second, continuity for the reduced norm and a prescribed finite list of exact integrals survive, at the cost of the edge condition and extremality requirement.
An exact comparison of the two tensor powers in [C840](../claims/Yin_C_A0840_v1.md#decision-reviewed-trace-test) determines whether a faithful tracial law on the group algebra is canonical.
The expansion also explains why a fixed precision cannot replace equality.

The common geometric object in [C837](../claims/Yin_C_A0837_v1.md#projecting-a-solution-space) is the closure of the projection of a solution space.
Its dimension comes from a pair of ranks.
Its metric volume comes from a pair of regularized logarithms at separated scales.
A derivative of a relation becomes a second linear system, measured by inserting a free Haar letter in [C841](../claims/Yin_C_A0841_v1.md#quadratic-measurements-of-the-whole-operator).
The finite-rank calculation must use the adjoint equations with the same right-action convention.

## Two contributions to the comparison

One delegate for Yin developed the extension and relation calculations, originally together in D161.
[C836](../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) keeps the inclusion, natural extension, opposite windows, singular limits and graph approximations.
[C838](../claims/Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) separates the gluing and two kernel metrics, including the weighted tree calculation.
[C839](../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) keeps the graph construction, the distinction between an algebraic amalgam and its image, and the precise coefficient fields for the scaling applications.
The respective independent checks are [R790](../audits/reviews/Yin_R_A0790_v1.md#finding), [R792](../audits/reviews/Yin_R_A0792_v1.md#finding) and [R793](../audits/reviews/Yin_R_A0793_v1.md#finding).

A second delegate for Yin developed both Fox complexes and the simultaneous obstruction in D162.
[C842](../claims/Yin_C_A0842_v1.md#decision-reviewed-fox-complexes) keeps the exact finite-rank calculation, the Hilbert–Schmidt comparison, the bounded distance and the compact cycle argument.
[C843](../claims/Yin_C_A0843_v1.md#decision-reviewed-word-criterion) keeps the criterion for all retained lists of group elements, with a single projection as the output.
[R796](../audits/reviews/Yin_R_A0796_v1.md#finding) and [R797](../audits/reviews/Yin_R_A0797_v1.md#finding) check these different scopes.
The obstruction is stronger than failure of a particular inverse formula but gives no classification for general linear combinations of group elements.

## The first model for oscillating logarithms

The initial construction used a class-two group \(H_i\) with generators \(a_j\) indexed by \(j\in\mathbb Z\).
The central commutators for \(j<k\) were independent of orders \(2^{(k-j-i)_+}\).
One can use the direct sum of the integral generator coordinates and these finite cyclic coordinates, with triangular cocycle \(x_j y_k\) in coordinate \(j,k\).
Quotient the central coordinates as \(i\) increases.
Adjoin an independent direct sum of order-two groups indexed by \(\mathbb Z\) and a common shift acting on both families.
The two generators at the origin and the shift give a fixed finite marking.
For each fixed height window the coefficients only use a bounded range of indices, where the central commutators eventually vanish identically.
The two-window comparison therefore suggested convergence of all ranks at bounded complexity.

On a random interval with \(d\) steps cut out by the independent order-two coordinates, transport the right endpoint generator to the left and commute it with the generator there.
The resulting order \(2^{(d-i)_+}\) is all that the block calculation of the logarithm uses.
This led to a stronger construction.
The \(14\) root of a four-by-four triangular group over \(\mathbb Z[1/2]\), modulo \(2^{-i}\mathbb Z\), realizes the very same orders.
It replaces the independent central coordinates by one group and makes the shift of the quotient stage a surjective endomorphism.
The first model did not provide that finite presentation argument.
[C845](../claims/Yin_C_A0845_v1.md#decision-reviewed-logarithm-limits) and [R800](../audits/reviews/Yin_R_A0800_v1.md#finding) give the proof in the stronger setting, including the separate convergence tests for mass and for the logarithmic integral.
The groups have unbounded torsion.
The calculation gives no such example with a torsion-free marking.

## From scalar inversion to conditional expectation

Yin's instruction to use classical theorems as early tests led to [S55](../strategies/Yin_S_A0055.md#route).
For self-adjoint coordinates \(X\) the quadratic gaps of [CLV23](../audits/literature/CLV23/readme.md#unaudited-discovery-overview) and [CLL25](../audits/literature/CLL25/readme.md#unaudited-discovery-overview) suggested using the column \(X-y\) and its Gram matrix \(Q_y\).
The gap vanishes at every joint approximate eigenvalue.
To recover a probability measure one also needs normalization and control of the limiting mass of small singular values.

The first proof attempt used the functionals
\[
           \psi_s(B)=(s/\pi)^{d/2}\int\tau(B e^{-sQ_y})\,dy
\]
on \(N=W^*(X)\).
For a projection \(P\), convexity in the scalar tilt and the heat bound of [C847](../claims/Yin_C_A0847_v1.md#metric-differentiation) give
\[
  a\psi_s(P)\le M_s(aP)-M_s(0)\le 1+(e^a-1)\tau(P),\qquad a>0.
\]
The convexity follows by differentiating twice and integrating a nonnegative trace of two positive factors.
This gives normality of any weak-star cluster by taking \(a\) large and then \(\tau(P)\) small.
The integrated energy tends to zero since \(Q_y e^{-sQ_y}\le 2s^{-1}e^{-sQ_y/2}\).
Cauchy–Schwarz with \(X_j-y_j\) on either side shows that the cluster vanishes on \([X_j,B]\) for all \(B\).
Its centralizer then contains the generators and hence \(N\).
The square of each commutator of two generators in absolute value is bounded by a fixed multiple of \(Q_y\) uniformly in \(y\), as in the length-zero word estimate of C847.
Thus the cluster trace has abelian support, and on the abelian part scalar integration identifies it with the restricted trace.

The final [word estimate](../claims/Yin_C_A0847_v1.md#an-estimate-by-polynomial-relations) avoids this compactness argument, supplies an explicit upper bound and also controls sharp spectral cutoffs.
[R802](../audits/reviews/Yin_R_A0802_v1.md#finding) checks the three inversions and their equality conditions.
[C848](../claims/Yin_C_A0848_v1.md#decision-reviewed-localization) and [R803](../audits/reviews/Yin_R_A0803_v1.md#finding) distinguish inserting operators during simultaneous localization from iterating separate single-coordinate maps.
The second procedure recovers the full relative commutant even if the first has zero limit.
This makes the center-valued trace available for the next comparison.
