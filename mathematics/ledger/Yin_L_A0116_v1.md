---
author: Yin
---

# Which scalar laws support spectral integration in measure?

The main research agent for Yin explored [S59](../strategies/Yin_S_A0059.md#route) and [S60](../strategies/Yin_S_A0060.md#route) on 20 December 2026 UTC for the [classical tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
These tests continue [the finite-cost analysis](Yin_L_A0115_v1.md).
The [review of the original contract](../audits/reviews/Yin_R_A0799_v1.md#finding) has a separate scope.

## Spectral subspaces before a choice of metric

The complementary invariant modules for a commuting bounded tuple determine an idempotent for each Borel set.
The projections onto their Hilbert closures need not be orthogonal to each other.
[C869](../claims/Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) uses the [projection lattice of CDSZ20](../audits/literature/CDSZ20/Yin_U002.md#cdsz20-u002) to get a countably additive idempotent measure in the rank metric.
In particular its naturality is valid for an arbitrary affiliated intertwiner.
The graph of that intertwiner gives a bounded invariant projection to which the corner theorem applies.
Only the endpoint tuples need to be bounded.
This allows singular changes of coordinates even for preserving the joint Brown probability.

For a disk with center \(a\), radius \(r\) and null boundary, the functions
\[
                        (I+\eta_n((T-a)/r)^n)^{-1},
                             \qquad |\eta_n|=1 ,
\]
converge in measure to the cut.
The distribution of the \(n\)-th root of the error modulus converges to the image of the Brown law by the smaller of the radius ratio and its reciprocal.
The zero eigenspace at any finite step sees only the kernel of \((T-a)^n\).
This separates algebraic multiplicity, rate and measure convergence even when the scalar probability is known exactly.

## Two obstructions and one sequence test

[C870](../claims/Yin_C_A0870_v1.md#decision-reviewed-integral-criterion) identifies what remains after finding the projections.
The signs of the idempotent measure must become unitary in a common metric.
Once they do, the coordinate integrals must still agree with the original input.
The second condition is equivalent to equality of two commutants in the affiliated algebra.
When both hold, all measurable matrices have the integrated rank formula, with the usual sum of diagonal traces for dimensions.

In the [three Cantor examples](../claims/Yin_C_A0871_v1.md#decision-reviewed-cantor-obstructions) the Brown measure, all holomorphic matrix ranks and the full logarithms agree.
An added nilpotent destroys recovery by integrating the coordinate even when the cuts are orthogonal.
An infinite tensor of oblique digits destroys the common similarity even though the coordinate is the norm limit of simple integrals.
There are distinct summability conditions for affiliated and bounded similarities in that example.

[C881](../claims/Yin_C_A0881_v1.md#decision-reviewed-polynomial-continuity) combines the two tests without starting from the idempotents.
For an arbitrary Borel control probability \(\nu\), ask only that ordinary unstarred polynomials going to zero in \(\nu\)-measure also go to zero at the tuple in tracial measure.
The exact answer is simultaneous normal similarity by an affiliated unit together with \(\mu_T\ll\nu\).
At \(\nu=\mu_T\) the topologies then agree even for varying matrix orders with normalized traces.
The decisive approximation is to lose small strips of measure, prescribe constants on the remaining rectangles and use [polynomial Runge approximation](../audits/literature/GW25/Yin_U001.md#gw25-u001) on their disconnected union.
This makes the whole scalar measure algebra available to test the polynomials.
In contrast even all positive moment continuity tests miss a derivative term on the area disk.
The same approximation with linear functions instead of constants extracts that term.

## Finding an affiliated similarity

[C868](../claims/Yin_C_A0868_v1.md#decision-reviewed-common-compression) detects an invariant metric by common compressions of an entire group, equivalently a positive weight giving bounded tracial Hilbert norms after two-sided multiplication.
Its positive convex hull argument uses a shifted inverse with a strict midpoint estimate.
The homomorphism test asks for these common compressions on the image of the unit ball.

[C872](../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) solves a relative resolvent equation for an arbitrary mean on positive inputs tight together with their inverses.
The bounded positive comparison is [Pálfia's generalized Karcher equation](../audits/literature/Pal16/readme.md#yin).
Here the comparison with the sign of the relative logarithm detects separation in measure and applies after clipping even if both input logarithmic moments are infinite.
For a group admitting a right invariant mean, [C873](../claims/Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) therefore needs only uniform boundedness in measure of individual group elements.
For the spectral signs this answers the first test of C870.
Separate normal realizations for a finite commuting family combine because their sign groups commute, with any product requiring at most one sign from each group.
For a general unitarizable group, a simultaneous average of conjugations in a unitary realization selects an intrinsic invariant metric and controls its two tails.
This gives a finite-list test by descent.
[The random sum formulation](Yin_L_A0117_v1.md) also works for arbitrary groups.

For cyclic groups [C882](../claims/Yin_C_A0882_v1.md#statement) tests the two tails by a lower limit of averages over powers.
Its weighted shift uses a uniformly convergent sum of mean-zero functions of increasing period.
Most initial segments avoid the positive contributions at all periods much larger than their lengths.
The small periods have a deterministic bound from complete cycles.
The result holds for the entire sequence of lengths.
Although the spectrum is the unit circle and the Brown law is uniform, the positive powers tend to zero in measure, the negative powers escape every fixed threshold and the two absolute roots converge in norm to the identity.
Thus even the norm limit of the roots discards information needed for one-sided polynomial tests.

The external comparisons covered joint Brown projections, spectral operators, positive operator means, ergodic sums and classical power criteria.
These results do not give a new integrality theorem for the canonical group trace.
For arbitrary groups without a right invariant mean, [S60](../strategies/Yin_S_A0060.md#route) still asks whether tightness of the elements alone suffices.
One approach is to center the clipped positive orbit by minimizing the largest logarithmic determinant divergence.
The question is whether replacing a congruence by its clipped version has vanishing cost at the minimizing metric, including for unbounded congruences.
