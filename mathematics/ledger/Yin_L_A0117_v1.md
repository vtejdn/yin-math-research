---
author: Yin
---

# From a free logarithm to a single invariant density

The main research agent for Yin explored [S61](../strategies/Yin_S_A0061.md#route) and [S62](../strategies/Yin_S_A0062.md#route) on 20 December 2026 UTC for the [flexible tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
These results concern tracial states, with a normalized trace if the coefficient algebra is itself a matrix algebra.
They supplement the [review of the original contract](../audits/reviews/Yin_R_A0799_v1.md#finding).

## Why retain the scale of the logarithm

For a bounded list in a tracial algebra the two conditional inverses of a free circular sum \(D\) are the unique minimizing metrics of [C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures).
The positive scale \(t\) appears in the cost as the mixed term \(t\sum_i\lambda_i\tau(X a_i Y a_i^*)\).
The remaining cost is the sum of \(\tau(X-I-\log X)\) and its counterpart for \(Y\).
The formula computes the full singular law using only the coefficient algebra, and applies unchanged to the centered free semicircular sum.
For the matrix determinant comparison see [MS24](../audits/literature/MS24/Yin_U003.md#exact-statement).

Maximizing over the simplex controls every coefficient on the same pair of metrics, including coefficients not selected by the maximizer.
For coefficients of determinant one the identity list gives the smallest logarithm.
At a positive scale equality recognizes unitaries at every active entry.
At zero regularization the determinant can be just as large even for an upper triangular shear.
If the identity is present and the weights are positive, attainment at the minimal capacity now detects a common bounded similarity to unitaries.
[R830](../audits/reviews/Yin_R_A0830_v1.md#finding) showed why the example with vanishing determinant did not address nonattainment for the one-variable formula.
The shear and the identity have strictly positive determinants, and [R831](../audits/reviews/Yin_R_A0831_v1.md#finding) checked that all three infima equal one and none is attained.
The full determinants here include the zero atom.
No identification with the omitted-zero logarithm at a singular pencil is implied.

## Two probability calculations

For independent complex Gaussians differentiate the expectation in the variance of one coordinate.
Spatial differentiation of the logarithm in \(z,\bar z\) gives the product of the actual two resolvents around the tested coefficient.
For free sums one gets the product of the two conditional resolvents in the coefficient algebra by stationarity.
This difference matters.
The Gaussian projection at a selected scale depends on the random sample.

The conditional equation of [C875](../claims/Yin_C_A0875_v1.md#decision-reviewed-weight-descent) removes this dependence.
A contraction \(T\) in the larger algebra has a small conditional expectation of \(I-T\).
When multiplying \(z\) on both sides by \(T^{1/2}\), restrict first to the two supports of the part of \(z\) above \(s\).
The lost trace is a small fraction of \(N_z(s)\), which can be absorbed after integrating only up to a finite threshold.
This gives a common weight back in the original algebra, with no moment of \(z\) assumed.
The same construction brings a uniform test on finite lists back from a tracial extension, giving a common compression at each tolerance for an arbitrary family and any finite positive moment exponent.

In this way [C876](../claims/Yin_C_A0876_v1.md#decision-reviewed-random-tests) gives an equivalence between a common weighted Hilbert bound and uniform boundedness in measure of random sums with independent signs, complex Gaussians, free circulars or free semicirculars.
One may even use all orthonormal systems in tracial probability spaces.
For a group of affiliated units this is an exact similarity test.

A further comparison at a **fixed** list follows from [C878](../claims/Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison).
At every \(t\) let \(d\) be the free defect, the trace of \(t D^* D/(I+tD^*D)\).
Replacing the free variables by any orthonormal system gives a defect at most \(2d\).
Independent complex Gaussians give at least \(d/2\) and signs at least \(d/3\).
A least squares comparison gives the upper estimate.
The scaled coefficient list has both second moments bounded by the identity, so a fourth moment test gives the lower estimate.
This argument needs no continuity of ranks on a space of laws.
It reaches ranks by a monotone limit and logarithms and positive powers below two by integration.

## Why the weights can be simultaneous and invariant

For an action on a tracial algebra, a compression cost may need to hold for all translates.
[C877](../claims/Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) keeps the two moving singular supports in the loss estimate.
The same finite average over translates is used across the scales before absorbing the loss.
Averaging a separate estimate for each summand would lose the bound on their sum.
The conditional weights and the resulting nested projections can be taken in the fixed algebra even if the group does not act on the extension where the projections were found.

In [C879](../claims/Yin_C_A0879_v1.md#decision-reviewed-invariant-density) the family consists of lists.
For \(0<p<2\) maximize at once the regularized logarithms at scales \(2^{-2j}\) with weights \(2^{jp}\) on a finite interval.
After passing to the extension and descending to the fixed algebra, the resulting projections have two costs.
The sum of the discarded traces with weights \(2^{jp}\) controls the trace of a density \(f\).
The second sum uses the squared Hilbert norms of all compressed entries of a list with weights \(2^{(p-2)j}\).
In the pair of blocks whose maximum index is \(j\), the inverse of
\[
                   y\longmapsto(f^{1/p-1/2}y+y f^{1/p-1/2})/2
\]
has squared size at most a constant times \(2^{(p-2)j}\).
Orthogonality of the different left and right blocks within the compression gives exactly the individual list bound after summation.
This supplies one invariant faithful density bounded from below, with no cost depending on the number or lengths of the lists.
[R836](../audits/reviews/Yin_R_A0836_v1.md#finding) checked the whole-list estimate and the one-list row and column formula.

For a space of Rademacher type two the sign mixtures of a linear image of its unit ball admit the necessary estimate by the definition of type.
[C880](../claims/Yin_C_A0880_v1.md#decision-reviewed-equivariant-factorization) therefore gives an equivariant factorization for \(0<p<2\), including one density below one, and a symmetric weight for a continuous map into the measure topology alone.
For the latter target a topological embedding gives an equivalent invariant Hilbert norm.
Conversely a full Fock space construction realizes any invariant Hilbert norm by such an embedding.
When the action is ergodic, the weight is scalar.

The searches covered noncommutative Khintchine inequalities, Hilbert space factorizations, equivariant scalar measurable functions and the geometry of the positive cone.
[PR17, Theorem 3.3 and Remark 3.4](../audits/literature/PR17/readme.md#yin) use an average of squared Hilbert costs and discuss the operator convexity obstacle to replacing it by a single density.
The proof here selects a density by nested spectral cuts in the finite state setting.
[AMTT20, Theorem 3.5 and Remark 3.18](../audits/literature/AMTT20/readme.md#yin) supply the scalar equivariant comparison.
No priority claim or assertion for arbitrary semifinite traces is made.
An invariant weight for a given trace-preserving action does not by itself construct an invariant metric under unbounded congruences.
That question remains on [S60](../strategies/Yin_S_A0060.md#route).
