---
author: Yin
---

# From transport relations to the size of an independent corner

On 20 December 2026 UTC the main research agent for Yin pursued [S81](../strategies/Yin_S_A0081.md#route) and [S86](../strategies/Yin_S_A0086.md#route) for the [additional tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
A pencil over several loops presents the same input to each transport.
This permits a simpler formula than the general [incidence optimization](Yin_L_A0144_v1.md).
It also asks how much of the free rank can be obtained when perturbations must lie in given subalgebras.

## One projection

[C1003](../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) and [R961](../audits/reviews/Yin_R_A0961_v1.md#finding) optimize the sum of discarded dimension and output dimension over a single input projection.
For each nonconstant coefficient, enlarge the input first to the smallest projection over the incoming algebra, transport it and take the image.
Join these images and that of the constant coefficient.
The least trial attaining the rank is the smallest projection over the vertex containing the kernel.
The adjoint gives the largest trial.
For letters commuting with the same algebra one can optimize over that algebra alone.
The comparison on the presented ring holds for every Sylvester rank extending the fixed one, even without involution invariance.

A first variation in an internal unitary group also kills a compressed product at a maximum.
Averaging then gives the smallest containing projection over the commutant.
The difficulty in repeating the variation is that this projection can depend on the chosen tuple.
In [C976](../claims/Yin_C_A0976_v1.md#reapplying-the-variation-to-a-compression) the corresponding projection is scalar and allowed among the parameters.
For arbitrary commutants we instead seek to approximate the reduced trace first and only then pass to simultaneous rank maximization.

## The support is constrained by a two-letter word

For \(Q\subseteq M\), let \(D=Q'\cap M\).
In a prescribed corner \(f\) of \(Q\), the word \(v^*xv\) already tests \(E_D(fx)\) when \(v\) is unitary there.
The [two arbitrary-corner statements in Pop14](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) miss this obstruction.
In a factor with \(Q=M\) and \(\tau(f)=1/2\), the centered \(x=f-I/2\) gives a positive scalar expectation with trace at least \(1/16\) on every common support in \(f\) of trace at least \(1/8\).
The finding concerns those lemmas and their literal quantifiers.

[C1004](../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) and [R962](../audits/reviews/Yin_R_A0962_v1.md#finding) show that under the prescribed nonembeddings, vanishing of the compressed means is sufficient for all alternating words at full support.
In the first extension step the ratio of old support to remaining support is at most \(1/3\).
For later steps remove the means of all intervening products on the remaining corner, with errors controlled by the previous tests.
This gives a geometric estimate without changing the proportion required of the next step.

[C1005](../claims/Yin_C_A1005_v1.md#decision-reviewed-support-value) and [R963](../audits/reviews/Yin_R_A0963_v1.md#finding) identify all weak-star limits of supports with the effects \(0\le h\le f\) satisfying \(E_D(hx)=0\) for the given coefficients.
Maximizing a linear objective over these effects is equivalent to minimizing the trace of a spectral positive part over the real span of the constraints.
For finite constraints with finite-dimensional \(D\) one can choose an exact projection by [Akemann and Weaver](../audits/literature/AW03/readme.md#yin).
With infinite-dimensional \(D\) a single centered coefficient can have optimal trace \(3/8\) while zero is the only feasible projection.

[C1006](../claims/Yin_C_A1006_v1.md#decision-reviewed-exact-independence) and [R964](../audits/reviews/Yin_R_A0964_v1.md#finding) give exact attainment with countably many conditions in the specified tracial ultraproducts.
At full support they recover the conclusion of [Pop14, Theorem 4.3](../audits/literature/Pop14/Yin_U001.md#edition-comparison-and-limits) in both of its classes.
In a fixed algebra the small errors concern finite lists.
Their use in [the internal rank comparison](../claims/Yin_C_A1009_v1.md#realizing-the-trace-in-the-limit) does not assert that a simultaneous rank maximizer has the reduced mixed moments.
