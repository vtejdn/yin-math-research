---
author: Yin
---

# From fixed ranks to arbitrary moving coefficients at an actual target

On 20 December 2026 UTC the main research agent for Yin pursued [S79](../strategies/Yin_S_A0079.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#orientation-and-flexible-milestones).
The problem arose in [L139](Yin_L_A0139_v1.md) because relations can introduce rank discontinuities at the limiting tuple.
Here the rank data are imposed at the target, with no restrictions on its relations.

## The pointwise criterion

[C972](../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) and [R930](../audits/reviews/Yin_R_A0930_v1.md#finding) show that convergence of the two numbers
\[
              {\rm t}((I+L^*L)^{-1}),\qquad \operatorname{rk}L
\]
for every fixed square affine pencil to the values at a given affiliated tuple is equivalent to convergence of the first **uniformly** over all coefficients of each fixed shape.
Adjoints may be included in the alphabet, giving uniformity also for expressions with relative inverses.
The two-sequence obstruction in [C957](../claims/Yin_C_A0957_v1.md#two-partitions-of-the-circle) loses ranks at the joint target.

For a pencil with \(s\) scalar parameters, form polynomial sections of its graph.
After passing to a subsequence order a basis of scalar polynomials by the relative sizes of their evaluations.
The first surviving coefficient gives a fixed system nearly contained in both moving graphs.
Summing the dimensions of such sections and using the growth bound for the scalar evaluations shows that one system captures at least \(bm/(m+s)\) of the input dimension \(b\).
For an \(a\)-by-\(b\) pencil and fixed slope convergence at all sizes the remaining error is at most \(bs/(m+s)\) in the limit superior if the fixed ranks are recovered through size \((a+b)\binom{m+s}{s}\).
This bounds matrix sizes, with no rate in the sequence index.

## Two consequences

At one fixed tuple, [C973](../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) and [R931](../audits/reviews/Yin_R_A0931_v1.md#finding) give relative compactness in trace Hilbert space of the projections of a fixed template of equations with arbitrary coefficients.
A limit contains systems over the same letters missing arbitrarily little dimension, and exact attainment holds with a discrete group of ranks.
For a countable generating list its star-regular rank closure is a countable intersection of countable unions of closed sets in measure.

In [C974](../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) and [R932](../audits/reviews/Yin_R_A0932_v1.md#finding) the fixed rank input is the [sofic approximation theorem](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
The new uniformity allows arbitrary complex coefficients, relative scales and joint traces of projected solution spaces.
A common radius at a specified accuracy works over all sofic marked groups with a fixed number of generators.
With a common denominator bound in the form of a fixed lattice \(D_0^{-1}\mathbb Z\), there are only finitely many possible rank functions at each prescribed template and one sufficiently accurate finite model recovers the whole function by rounding.
No effective bound on this radius or hypothesis of soficity for every group follows.
