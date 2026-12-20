---
author: Yin
---

# From a stationary mean to a comparison of factorial measures

On 20 December 2026 UTC the main research agent for Yin developed [S60](../strategies/Yin_S_A0060.md#route) and [S65](../strategies/Yin_S_A0065.md#route) for the [classical tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
Separate agents checked each of [C894](../claims/Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) through [C897](../claims/Yin_C_A0897_v1.md#decision-reviewed-factorial-comparison) independently, as linked in their decisions.

## Why stationarity suffices

The [earlier criterion](Yin_L_A0116_v1.md) controlled all the group elements on a common large projection.
The [free circular test](Yin_L_A0117_v1.md) recovered that projection by optimizing over mixtures.
An individual upper tail bound looks weaker than either test.
Taking arbitrary arithmetic averages can destroy boundedness in measure.
For a group admitting an invariant mean, [C872](../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) instead averages the relative resolvents of the positive orbit and makes that average half the identity.
An arbitrary group already similar to unitaries has a unique normalized metric satisfying the corresponding convex hull condition by [C873](../claims/Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization).
In unitary coordinates the condition can be read by taking a conditional expectation onto the commutant.
The same proof descends the metric from tracial ultrapowers and treats directed unions.

I first considered clipping each \(A=g^*g\) at \(1/m,m\), using a center of least maximal divergence
\[
        \tau\log((A+H)/2)-\tfrac12\tau\log A-\tfrac12\tau\log H .
\]
For a bounded change of coordinates with bounded inverse the order preserving function \((x+1/m)/(1+x/m)\) suggests a comparison of clipping before and after congruence.
For an unbounded change a rank error tending to zero need not remain small after multiplication by a logarithmic range growing with \(m\).
This attempt did not give a comparison independent of the clipping interval.

[C894](../claims/Yin_C_A0894_v1.md#a-single-equation-at-the-starting-point) uses a right stationary mean and a walk growing on the left.
At each fixed proposed metric, the averaged resolvent is a bounded Hilbert space martingale.
A single path supplies simultaneous convergence and equality of the limits for neighboring translates at every metric in a countable dense set.
The limit mean has a center \(K\).
The translated centers need no compactness in measure.
Congruence by the inverse of each selected word brings \(K\) back to the **same original equation** with vanishing residual.
Both neighboring sequences have the same limit by stability.
Since they differ by a fixed generator congruence, the center of the stationary mean is invariant.
This proves the individual tail test for arbitrary groups, including the tail and moment bounds of C873.

In [C895](../claims/Yin_C_A0895_v1.md#decision-reviewed-walk-test) even the initial bound on the whole group is removed.
Tightness of a Cesàro subsequence in the averaged upper and inverse tails supplies frequent visits to a set bounded in measure.
Only words at those visits are used to return the center.
Under symmetry, canceling the same suffix of two words gives all even lengths from a separate lower limit at each threshold.
The lower bound for failure concerns an expectation under one fixed walk.

## Consequences for spectral integration

In the [test on a noncommuting family](../claims/Yin_C_A0870_v1.md#families-without-commutation) of bounded elements, replace the common compression requirement by uniform upper singular tails tending to zero on all finite products of spectral signs.
Indeed these products form a group, so C894 and [C868](../claims/Yin_C_A0868_v1.md#a-group-criterion) give exactly the old requirement.
The individual commutant tests remain necessary to identify the first moments with the original elements.
For a countable list of elements take just the countable Boolean algebras of continuity cuts from C870 in each coordinate.
An orthogonalization on these cuts extends to the rest by convergence in measure of the idempotents and closure of the projections under that convergence.
C895 then permits one symmetric walk with positive probability on every listed sign.
The countability qualification is needed only for this sampling prescription.

[C896](../claims/Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) applies the group theorem to all unitaries after extending a continuous algebra map.
The norm completion gives a bounded star homomorphism after one affiliated similarity.
The tracial measure completion gives a normal one and identifies the kernel and the trace for rank calculations.
The diagonal average of a matrix projection is a single positive contraction.
This gives a common absolute continuity estimate with normalized matrix traces even at increasing sizes.
For the isomorphism consequence on algebras of type \(\mathrm{II}_1\), [Ayupov and Kudaybergenov](../audits/literature/AK21/readme.md#yin) require neither assumed continuity nor complex linearity.
Here the continuous homomorphisms may be far from surjective.

## A scalar formula for two laws

For normal coordinates, polynomial approximation in measure recovers each adjoint separately even though the coordinates need not commute.
As a result a single sequence of polynomials without adjoints approximates a central spectral projection of the two representations together.
The [heat iteration of C849](../claims/Yin_C_A0849_v1.md#central-coordinates) ensures that the two components of this projection select the same Borel set of factorial laws.
This gives the lower bound in [C897](../claims/Yin_C_A0897_v1.md#exact-comparison).
The upper bound follows from disintegration, since a normalized singular tail at each factorial law lies between zero and one.
The same formula holds for the bounded derivative test \(Q\).
When either normal realization requires an unbounded similarity, separating the two regularization scales absorbs the two tail errors.

This recovers the classical total variation distance for normal commuting tuples.
For arbitrary normal coordinates it recovers the whole family of positive masses of \(\mu_Y-c\mu_X\).
The limit as \(c\) increases is the singular mass by [Lebesgue decomposition](../audits/literature/Sha25--notes/readme.md#yin).
Unweighted null sequences alone distinguish measure classes if used in both directions.
For a factorial source the one-sided continuity assertion already forces the same marked law after a normal realization.
For mixtures different densities can give exactly the same null sequences.
The problem of measuring individual nonnormal parts when such a realization does not exist remains separate.
