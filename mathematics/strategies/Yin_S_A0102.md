---
author: Yin
---
# Changes of rank over central characters and singular values near zero

## Task associations

| Task | Scope |
| --- | --- |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Test the obstruction to rationality of kernel projections in the presence of a central cyclic direction. |

## Route

| Field | Value |
| --- | --- |
| parent | [S13](Yin_S_A0013.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0013 (with no subroutes) after C1080–C1086 established all-order amenable central-character kernel lifts, C1115 and C1142 characterized vertical excess via positive-measure essential oscillation, C1168, C1172, and C1177 excluded positive-measure rank oscillation across zero-one-cocycle hyperbolic, virtually free-by-cyclic, and virtually compact special twists, and C1189 proved gap persistence under $O(m\log(2+m))$ central displacement; the surviving finite-support realization test for nonconstant affine central-arc branches (C1166) is consolidated in active roots Yin_S_A0036 and Yin_S_A0048, and this route reopens only if a torsion-free group without bounded scalar nilpotence exhibits positive-measure essential central rank oscillation. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S100](Yin_S_A0100.md#route) | Use finite-scale trace measurements to compare ranks at neighboring characters. |
| feedback | [S44](Yin_S_A0044.md#route) | Central projections on a cyclic subgroup also obstruct rational descent on that subgroup. |

## Breakthrough Target and Mechanism

Under bounded scalar nilpotence indices, failure of equality of the division and regular closures produces a central support that separates two nonempty parts of the center.
When the elements with finite conjugacy class form an infinite cyclic central subgroup, an appropriate bordered matrix has two distinct essential nullities over the circle.
Compare the kernel with the successive singular value scales of this very matrix near a boundary.
The aim is to exclude the separating support or determine which spectral degeneration it entails.

## Central Obstruction and Key Open Points

On 21 December 2026 UTC [C1080](../claims/Yin_C_A1080_v1.md#decision-reviewed-central-scales) proved a first-order obstruction for every undistorted central generator.
Under additional local hypotheses it resolves the mass between successive integer powers of the distance and forces a lower bound larger than every positive power at a two-level change.
One suitable realization per central support suffices in the resulting rationality criterion.
Neither the algebraic hypotheses on twisted fibers nor this choice of realization follows here from torsion-freeness.
The assumption on nilpotence indices is needed for the reduction to such a support, independently of the local singular-value calculation.

[C1083](../claims/Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) gives the full limiting graph at the first power of the angular distance for an undistorted generator, including the derivative of a zero relation through an unbounded pivot.
The local hypotheses in C1080 give all orders.
[C1086](../claims/Yin_C_A1086_v1.md#decision-reviewed-rectangular-lifts) replaces the inner inverses by exact solutions generating each kernel up to arbitrarily small dimension loss.
Its rectangular recursion retains the old output, giving an additive estimate for the total loss.
For an amenable quotient, even with a distorted generator, all orders and the limiting actual kernel follow from finite compressions with error independent of scale.
For an individual system one column nonzero at the boundary with zero output there after division by the required power already contradicts the corresponding power estimate on the side where the nullity is zero.

[C1115](../claims/Yin_C_A1115_v1.md#decision-reviewed-vertical-excess) identifies the largest vertical part of an inverse graph under central changes of density with the integral of the essential oscillation of the center-valued rank.
If this is positive, an entry of a kernel projection solves the unrestricted equation but attains only the threshold \(1/2\).
The logarithms to base two of the rational rank denominators on the \(n\)-fold powers are then at least \(2^{n-1}-O(n)\).
The example with a positive integral of oscillation uses a different trace on the two-dimensional integer lattice.

For a common central subgroup equal to the finite conjugacy subgroup of each vertex, [C1142](../claims/Yin_C_A1142_v1.md#decision-reviewed-central-products) tests oscillation by the essential boundaries of supports of sums of products of central functions.
The test is exact when the central coefficient algebra is in the regular closure.
A strict inclusion of primes in the support of the resulting measure can obstruct equality of the two closures even without a boundary of positive measure.
For one constant affiliated tuple with varying scalars [C1145](../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) and [C1146](../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) give all the logarithmic scales.
Applying this conclusion to changing twisted fibers would require the convergence test on fixed pencils in C1146.
For fixed coefficients the all-scale bounds of [C1157](../claims/Yin_C_A1157_v1.md#decision-reviewed-all-scales) give a constant multiplicative comparison at each allowed error.
The [curve criterion of C1158](../claims/Yin_C_A1158_v1.md#decision-reviewed-quantile-geometry) then gives powers for individual quantiles away from the closed set of trace levels.
Test whether twisted fibers admit approximations by polynomial families in fixed tracial algebras with vanishing rank errors uniformly in the angle.
The construction would need to go beyond the [measurable cocycle case](../claims/Yin_C_A0419_v1.md#families-of-representations).

For a torsion-free hyperbolic base, [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) reduces the rank at every central parameter to a choice from a finite list of integer-valued polynomials on a fundamental box.
The list is uniform in the matrix when rank and exponential decay are bounded as there.
Any level set of positive measure has integral value.
The remaining possibilities include a nonconstant polynomial on a ball and a switch between distinct integer values.
A projection with exponentially decaying entries can follow a local trace polynomial, so the finite support of the input needs a separate use.
The [shift construction of C1168](../claims/Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) gives constancy almost everywhere for a zero-one cocycle under its partition hypothesis.
This excludes a rank oscillation there even on the complement of the dense open set.
For the remaining case the natural ordered kernel can fail to be trace class, so interchanging the frame sums needs a separate estimate.
There is a separate exclusion for all bases in [C1177](../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists), including every virtually compact special group.
For any finite support one ordinary finite matrix computes all ranks for the integral central parameters by rounding.
The resulting sublevels are algebraic, so the exceptional fibers in one variable are finite even for expressions with relative inverses.
The [interval argument of C1172](../claims/Yin_C_A1172_v1.md#decision-reviewed-interval-twists) gives this last conclusion also for a virtually free-by-cyclic base with a possibly infinitely generated free kernel.
Any example based on essential oscillation must leave these classes.
[C1189](../claims/Yin_C_A1189_v1.md#decision-reviewed-central-displacement) controls positive singular values below a fixed cut at a point of rank continuity where the initial matrix has a gap at zero.
If central displacements of closed words of length \(m\) are \(O(m\log(2+m))\), a gap persists provided an interval about the cut stays free of spectrum.
For quadratic displacement the second moment below the cut is exponentially small in the reciprocal distance.
This leaves open changes of rank at points without a gap or without rank continuity.

## Next Discriminating Step and Decision Conditions

At a two-level change with zero on one side, test for a single column in [C1086 (4)](../claims/Yin_C_A1086_v1.md#an-individual-finite-system) at arbitrarily high orders.
For the reverse implication, compare the meet of the limiting horizontal projections with the actual nullity under a weaker assumption than a power estimate.
Determine whether the regular trace permits a central rank function whose essential oscillation is positive on a set of positive measure.
A jump at isolated boundary points alone gives zero in [C1115 (3)](../claims/Yin_C_A1115_v1.md#changing-the-trace).
In the presence of relations modulo their squares, test whether the derivative of [C1083 (7)](../claims/Yin_C_A1083_v1.md#a-derivative-of-vanishing-rational-expressions) allows a second lift.
A proof restricted to a direct product must improve the [existing direct-product result](../claims/Yin_C_A0132_v1.md#statement) to merit a further allocation.
Keep this substrategy paused under [S13](Yin_S_A0013.md#route) with no subroutes to avoid duplicate central-character rank-variation execution, consolidating finite-support realization tests for nonconstant affine central-arc branches (`C1166`) into active roots [Yin_S_A0036](Yin_S_A0036.md#route) and [Yin_S_A0048](Yin_S_A0048.md#route).
Reopen only when a torsion-free candidate outside bounded scalar nilpotence or `C1168`/`C1172`/`C1177` exhibits positive-measure essential central rank oscillation under the regular trace.

## Evidence Pointers

[Central support obstruction](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals), [successive powers of a central difference](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients), [first variation and higher scales](../claims/Yin_C_A1080_v1.md#statement) and [R1037](../audits/reviews/Yin_R_A1037_v1.md#finding).
[Graph convergence and the derivative](../claims/Yin_C_A1083_v1.md#statement) with [R1040](../audits/reviews/Yin_R_A1040_v1.md#finding) and [finite solution systems](../claims/Yin_C_A1086_v1.md#statement) with [R1044](../audits/reviews/Yin_R_A1044_v1.md#finding).
[R1140](../audits/reviews/Yin_R_A1140_v1.md#finding) checks the displacement estimates and the conditional lower bound for logarithmic tails.
