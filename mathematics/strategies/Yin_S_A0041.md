---
author: Yin
---
# Heights of subspaces and actions on a group with the determinant bound

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Decide the determinant bound on a hyperlinear central extension with a free quotient by detecting or excluding a finite obstruction on its normal subgroup. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Compare heights under direct products, conditional restriction and changes of coefficients, beginning with a free second factor. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test whether a negative total logarithm on several subspaces can be repeated at controlled integral cost, and distinguish that question from the sign of a single sum. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Second-priority discriminating route for A0007 and A0008; decide the C751 single-projection-graph and single-shear height inequality on the dyadic hyperlinear nonsofic group $P$ and its three-generator subgroup $P_1$ by testing subspaces coupling the two dilation coordinates and the height missed by fixed finite precisions. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S22](Yin_S_A0022.md#scope-after-the-determinant-converse) | The subtraction of vertex terms from edge terms suggests preserving the contribution of the same subspace at each appearance. |
| feedback | [S37](Yin_S_A0037.md#summing-over-the-precisions) | The prime contributions and the full logarithm both require comparisons between restrictions with a common rank. |
| feedback | [S25](Yin_S_A0025.md#current-question) | A bound for the cost of representing a sequence of restrictions is needed to pass from a finite violation to a divergent determinant. |

## Current question

Suppose \(\Gamma\) satisfies \(D(\Gamma)\).
Can one choose a single height \(h\) on the subspaces over its actual rational \(*\)-regular closure which is fixed by all automorphisms in a specified family?
The height inequality for an integral map \(T\) on a subspace \(W\) is
\[
      h(\ker(T|_W))+h(TW)-h(W)\le \mathcal P_\Gamma(TP_W).
\]
The remaining axioms and the closure convention are in [C676](../claims/Yin_C_A0676_v1.md#statement).
For the trivial action every height already qualifies.
For a family generating a nonamenable group of automorphisms, compactness and convexity alone cannot supply the conclusion.

## Inputs and tests

On 15 December 2026 the [formal powers in C675](../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) gave nonnegativity for any finite list whose inputs, taken together, agree with its images and kernels up to the stated stabilization.
The repeated integral product separates successive kernel terms by degree.
The [construction in C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) uses these comparisons to solve the simultaneous height inequalities.
It also gives an increasing submodular function at each scale.
The independent checks cover [the boundary terms](../audits/reviews/Yin_R_A0626_v1.md#finding) and [the extension to all subspaces](../audits/reviews/Yin_R_A0627_v1.md#finding).

For a free quotient, [C677](../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient) introduces the individual automorphism relations on the summands in this test.
The [review](../audits/reviews/Yin_R_A0628_v1.md#finding) includes the sufficiency argument and its restriction to a free second factor for the direct product question.
Test first the action in [C467](../claims/Yin_C_A0467_v1.md#statement).
A finite obstruction must match summands using several actions while keeping all the costs in the same trace on the kernel, whereas concrete finite-cover, congruence-kernel, and odd-prime central-extension height realizations on \(P\) and related groups are coordinated in [S22](Yin_S_A0022.md#heights-on-the-normal-subgroup).
One possible source of a common height is the logarithmic covolume in finite models.
Another is the restriction of heights from direct powers through tensoring with a fixed auxiliary subspace.
The latter must respect all the transports simultaneously even when the factors used for different summands are permuted.
Working drafts analyze both sources: [finite-table rational-subspace heights and invertible-row limits](../drafts/Yin_D_A0101.md#a-test-using-heights-of-rational-subspaces) together with [lattice-Gaussian kernel masses](../drafts/Yin_D_A0111.md#a-function-of-integral-observations) on the negative central summand, and [typical-word tensor-power conditioning](../drafts/Yin_D_A0109.md#a-strict-comparison-and-its-powers) paired with [a tree-end linear-drift counterexample](../drafts/Yin_D_A0109.md#a-stationary-family-without-a-fixed-point-in-that-family) showing that factor-symmetrized stationarity on one height orbit fails without prior twist pinning or [iterated-mean interchange on the LEF tensor semigroup](../drafts/Yin_D_A0109.md#tensor-twists-on-an-exhaustion-of-finite-tables).

## Extra lower bounds on the same height

In the [free product problem](Yin_S_A0042.md#question-and-criterion), a height on the coefficient group must satisfy the entropy bound for every admissible subspace and every positive definite real metric.
By [C692](../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound), any height restricted from the free extension satisfies it.
Requiring invariance under a family of actions on the coefficient group is justified for an extension with those actions by [C677](../claims/Yin_C_A0677_v1.md#statement), whereas requiring the entropy bound simultaneously needs a free extension of that group or a separate proof.
A contradiction obtained only with both requirements would have to be transferred to that precise extension.

## Using the height to test rationality on a subgroup

On 15 December 2026 the [volume argument in C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) gave a second application of the same height.
A recurrence on \(d\) copies of the graph of a function measures the value of a degree \(d\) polynomial on the function, even though its coefficients can use an arbitrarily large set of frequencies on the abelian subgroup.
This is enough to force rationality for every actual regular expression over algebraic coefficients supported on a torsion-free abelian subgroup.
Child route [S45](Yin_S_A0045.md#next-tests), now paused after [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion) and [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) extended single-group \(D(G)\) rationality to all abelian subgroups and amenable quotients modulo \(S(G)\), records the single-group rank-limit extensions, while the extension problem here still requires simultaneous automorphism invariance on one common height.

## A height on the kernel of a recurrence

The [lower semicontinuous extension in C712](../claims/Yin_C_A0712_v1.md#decision-reviewed-measurable-lines) permits invariant approximations of a graph over the rank closure.
In [C722](../claims/Yin_C_A0722_v1.md#decision-reviewed-large-kernel), taking \(d\) copies of the approximating graph and imposing the first \(d-1\) recurrence rows gives a subspace of dimension one and height at most \(C d\).
On one common part of codimension at most the initial rank error, the whole sequence agrees with the exact recurrence, even for an approximant that does not commute with the coefficients in the last row.
The field change in this row affects only one output and a support of correspondingly small dimension.

In [C721](../claims/Yin_C_A0721_v1.md#decision-reviewed-root-weights), the analogous integral test uses the column of the first powers of an algebraic function.
At a root its value is a left eigenvector for the matrix of multiplication by the variable.
The logarithmic volume of a finite matrix exponential then forces equality of the weights on all simple roots.
Together these inequalities supply the [change of level in S45](Yin_S_A0045.md#arbitrary-torsion-under-one-determinant-bound).
For a nonabelian subgroup the common part for all powers need not persist, even for a normal function of one operator, if the error projection fails to commute with it.

## A height with all the scalar lattice minima

In [C730](../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) a common fixed height for all twists by signed permutations exists under \(D(G)\).
A minimizing projection for a scalar metric at a differentiability parameter must be central and must have Fourier support in the kernel of all finite quotients.
This intersection with the group of elements of finite conjugacy class is abelian.
The [conditional height argument in C731](../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) treats it even when its torsion is unbounded.
A polynomial in the ideal generated by two powers controls the contribution of the content ideal in a test on the last row of a recurrence.
The reviews of [twists](../audits/reviews/Yin_R_A0681_v1.md#finding) and [abelian limits](../audits/reviews/Yin_R_A0682_v1.md#finding) separate the fixed height on the group from the abelian lower bound valid for the relaxation of any height.

This gives the scalar lattice minimum simultaneously for every size, real positive definite metric and linear penalty on the dimension.
The [free extension question](Yin_S_A0042.md#scalar-minima-and-the-cost-of-a-path) now concerns the additional entropy term.
In trying to recover that term one must exploit the specific subspaces inside the lattice, since knowing only the values of these minima loses the required difference.

## Positive height outside the finite precision terms

The [height in C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) has compatible dyadic contributions for every integral map restricted to a subspace, even with a kernel.
It is invariant under the indicated actions on graphs with entries in the ring generated using the full matrices whose logarithm is exhausted by the dyadic term.
This includes the inverses of all full integral matrices of logarithm zero.

For a group element \(g\) of infinite order the graph of \(1+g\) has height at least \((\log 5)/4\).
The [finite image calculation](../claims/Yin_C_A0751_v1.md#what-the-prime-contributions-can-miss) gives zero for every fixed prime and precision in the lower bound obtained by adding that graph to its perpendicular.
The kernel of the resulting recurrence modulo \(p^a\) has length at most \(2a\) per cycle of length tending to infinity.
The height in this example is invariant, so this is a limitation of recovery, without providing the [strict loss needed in S22](Yin_S_A0022.md#a-test-on-a-single-graph-over-the-dyadic-kernel).
Moreover, [C751](../claims/Yin_C_A0751_v1.md#three-actions-with-simultaneous-finite-models-for-every-pair) isolates two three-generator hyperlinear nonsofic subgroups \(P_0,P_1\le P=\Gamma\rtimes F_2\) extending \(\Gamma\) by triples of automorphisms whose pairwise subgroups with \(\Gamma\) are sofic, with \(D(P_0)\Longleftrightarrow D(P)\) and \(D(P)\Longrightarrow D(P_1)\).
Passing to \(P_1\) simplifies the automorphism defect to a single shear inequality on one projection graph, while the core global difficulty survives because the full three-generator action on \(\Gamma\) remains nonamenable and fixed prime-power congruence terms can vanish on subspaces of positive height.
In [the working central-cover oscillation test](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers), any negative determinant forces linear total variation along alternating central two-group cover towers on which every fixed modular image rank from [C681](../claims/Yin_C_A0681_v1.md#statement) has vanishing mean change.

## Next step and decision conditions

1. **Single-projection-graph and single-shear height test on \(P\) and \(P_1\).**
   Test the non-congruence height component missed by fixed prime precisions in [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) on subspaces coupling both dilated coordinates \((2,3)\) of \(\Gamma\), either constructing a \(\Delta\)- and \(Y\)-invariant height across all rational regular subspaces of \(\Gamma\) (proving \(D(P)\)) or exhibiting one projection graph \(X=\operatorname{graph}(\pi_W)\) with strictly negative shear or \(Y\)-transport across the compact convex set \(\mathscr H_\Delta\) (refuting \(D(P_1)\) and \(D(P)\) for A0007).
2. **Boundary with concrete cover heights and individual determinant class.**
   Coordinate concrete central-cover covolume and Gaussian-mass probes ([D101](../drafts/Yin_D_A0101.md#a-test-using-heights-of-rational-subspaces), [D109](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers), [D111](../drafts/Yin_D_A0111.md#a-function-of-integral-observations)) with [S22](Yin_S_A0022.md#heights-on-the-normal-subgroup), and track section-degree growth across formal-power repetitions ([C675](../claims/Yin_C_A0675_v1.md#statement)) separately whenever testing unbounded fixed-complexity losses for A0006.
