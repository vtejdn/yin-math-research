---
author: Yin
---
# Projection traces for actions on hyperbolic graphs and for central twists

## Task associations

| Task | Scope |
| --- | --- |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Obtain integral complex ranks from a free action on the vertices of a hyperbolic graph, and test which extensions and limits preserve them. |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Test the central variation of rank which obstructs rationality of the kernel projection. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Track finite presentations in geometric approximations and in central extensions of hyperbolic groups. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Bound the denominator at finite stabilizers and decide which nonintegral twisted traces occur as finite group-ring ranks. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Decide whether a finite group-ring matrix can follow a nonconstant trace polynomial on a central arc. Use proper actions and finite portions of cube complexes as independent sources of sharp denominators. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S100](Yin_S_A0100.md#route) | Compare exact support rank with finite-scale tests in a fixed tracial representation. |
| feedback | [S36](Yin_S_A0036.md#route) | An individual nonintegral twisted rank at a rational character would disprove the sharp denominator by central compression. |
| feedback | [S102](Yin_S_A0102.md#route) | Changes of rank with the central character can give obstructions to rationality. |
| feedback | [S92](Yin_S_A0092.md#route) | Marked limits permit transfer of integral tests with a fixed denominator even when the complex coefficients must move. |

## Breakthrough Target and Mechanism

Represent the rank of an input matrix by the trace of a spectral projection separated by a uniform gap.
The construction can forget the support and width of the input.
Summing geodesic estimates over the center orbits in [C1162](../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) removes cocompactness in this step.
[C1163](../claims/Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) supplies a metric for assembly without that assumption.
Together they prove integrality for torsion-free groups in \(\mathcal P_0\).
For torsion, compare the image of the real assembly map with the more restrictive problem of realizing ranks by finite group-ring matrices.

In a central extension over a torsion-free hyperbolic group, the rank at every parameter on a box comes from a finite list of integer-valued polynomials at any fixed rank bound.
The proof of [C1166](../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) uses the cup product formula along integral directions.
It turns a rational denominator estimate at grid points into a degree bound.
For a two-dimensional base the alternatives are affine.
For a nonconstant affine alternative on an interval, every sufficiently large prime \(p\) admits an interior point \(m/p\) with nonintegral value.
The matrix compressed to that character in the cyclic quotient would have rank outside \(p^{-1}\mathbb Z\).

## Central Obstruction and Key Open Points

A gapped projection on a central arc itself has exponentially decaying coefficients.
Thus a proof of integrality for all finite support inputs has to distinguish them from such local projections whenever the trace polynomial is nonconstant.
The comparison of the rank with its rounded projection trace is pointwise.
Lower semicontinuity permits both a switch of branches and exceptional sets of positive measure.
In particular, local polynomiality on a dense open set alone does not bound essential oscillation everywhere.

For a general hyperbolic graph action there may be infinitely many vertex orbits and no common finite list on the whole group.
The assembly argument controls primes, and [C1165](../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) controls exponents for certain stabilizers in dimensions at most three, leaving a possible extra factor of two for even orders.
The stabilizer condition can fail on the whole two-skeleton of a cyclic central quotient.

## Next Discriminating Step and Decision Conditions

[C1168](../claims/Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) carries the degree bound to the range by factoring the matrix on a Hardy space.
When the section cocycle takes only zero and one, the ordered projections there give constant dimension under the invariant probability or countable partition tests.
For a diffuse measure with ergodic diagonal action the required kernel cannot have the specified Hilbert space factorization.
Use finite support to test whether a diffuse part can remain after splitting off all the induced pieces.
Uniform approximation on group elements alone fails even for two different multiplicities of the free group's regular representation.
A positive result must still address residual sets missed by the open arcs.
A negative example with coefficients of exponential decay only will identify the obstruction for this larger class.
Continue toward a counterexample to the group-ring statement only if the construction preserves finite support or gives an exact finite presentation by auxiliary equations.
[C1167](../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) gives sharp denominators on products for actions on CAT(0) square complexes with finite vertex stabilizers when no plane lies in finitely many cube orbits.
This settles the even branching prime for the group-ring ranks in the branched covers of Kropholler and Vankov.
The construction passes to groups of lifts of finite portions and uses virtual specialness on each approximation.
Check the obstruction to the same procedure in higher dimensions at links with unfilled simplices.

## Evidence Pointers

[BMM26](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) gives the projection construction for subgroups of a hyperbolic group.
[R1114](../audits/reviews/Yin_R_A1114_v1.md#finding) inspects the two graph arguments and [R1116](../audits/reviews/Yin_R_A1116_v1.md#finding) the rank and assembly applications.
[R1117](../audits/reviews/Yin_R_A1117_v1.md#finding) checks the finite list, the cyclic bound and the local converse.
The [examples of C1164](../claims/Yin_C_A1164_v1.md#one-group-for-all-primes) show that integrality can persist at marked limits where the normalized logarithms on integral matrices are unbounded below.
