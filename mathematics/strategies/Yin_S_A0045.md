---
author: Yin
---

# Lattice bounds for functions and subspaces on an abelian subgroup

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Recover actual rational functions from operations on graphs. Compare the rank closure and the division closure, including the effect of replacing the group by a free amalgam. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Test the equality of the two coefficient filtrations at abelian edge groups to obtain projective induction and the sharp rank lattice. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Identify the part of the proof requiring a sign and the cost of the same polynomial test under individual determinant class. |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Look for a nonrational intersection in a hyperlinear example as an obstruction to the integral determinant bound. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Derive the restrictions from the bound on one specified group without using its square. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0041](Yin_S_A0041.md#route) |
| disposition | active |
| priority | Remove the double and the separate projection condition from the comparison with complex coefficients. Identify the minimum hypothesis needed to recover an expected matrix support. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S44](Yin_S_A0044.md#concentration-and-the-cost-of-the-last-row) | On 15 December 2026 the singular directions for a rectangular array of monomials suggested an integer polynomial of very small logarithmic integral. S44 keeps the question under individual determinant class. |
| feedback | [S2](Yin_S_A0002.md#separation-before-restoring-the-scaling) | Testing the actual subgroup intersection in the ambient closure can matter even for an edge not separated by finite quotients. |
| feedback | [S13](Yin_S_A0013.md#divergence-from-a-nonconstant-cyclic-trace) | Vanishing at infinite-order elements is a separate issue from equality with a field of rational functions. |

## What a single determinant bound gives

Let \(D(G)\) denote nonnegativity of the omitted-zero logarithm on all square integral group matrices.
The [height inequality](../claims/Yin_C_A0676_v1.md#statement) bounds the loss of applying any integral matrix to \(d\) copies of one rational regular graph by \(d\) times its height.
Use the first \(d-1\) rows for a recurrence.
The last row can have as many terms and as large coefficients as needed.
For a function \(f\) on a torsion-free abelian subgroup \(A\), the determinant on the graph measures the logarithm of a polynomial in \(f\).
Its coefficients are Laurent polynomials on \(A\).

The [volume argument of C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) localizes on subsets where \(f\) takes values in a prescribed small disk.
One can put a small weight on the excess of each open neighborhood over the compact set inside it.
The volume gain is exponential in \(d\) per coordinate, with any desired rate on a transcendental graph.
The frequency box can grow quadratically in \(d\) in each of finitely many directions.
Its dimension is then only polynomial in \(d\), so the loss from passing to the Euclidean norm is affordable.
For algebraic irrational functions use the same argument with linear polynomials in \(f\) and local exponential approximation of an algebraic branch.

Thus for every conjugation-stable subfield \(K\) of the algebraic numbers the actual regular closure over \(K\) intersects the affiliated operators on \(A\) in exactly \(\operatorname{Frac}(KA)\).
For complex coefficients the proof uses \(D(G*_{A}G)\) to transport the support of a graph when changing coefficients.
[R661](../audits/reviews/Yin_R_A0661_v1.md#finding) also verifies the comparison for rank limits under the stated extra conditions on a countable amalgam.

## Next tests

1. Under a single \(D(G)\), test projections over the complex rank closure commuting with an infinite-order element.
   In the approach by a number field, approximate prescribed log bounds separately at each complex place.
   On specializing a complex projection to algebraic coefficients, control its rank displacement under **all** Laurent polynomials at once.
2. A function on \(A\) commutes with the sums of all finite orbits of conjugation by \(A\).
   These equations survive changes of the coefficient field on the original group.
   Test whether the center of the resulting relative commutant supplies enough finite sets of frequencies for the lattice estimate, including when there are finite central components.
3. For an element in the rank closure, applying the recurrence of length \(d\) to one approximation can lose \(d\) times the initial error.
   Try to choose an invariant subspace of finite height inside a prescribed graph instead.
   For a general subspace test first whether the support of its expectation has entries in the smaller field.
   The scalar argument alone does not imply this, since the support of a conditional expectation need not be continuous in rank.

## Decision conditions

Derive the complex comparison under weaker hypotheses or find the obstruction for a specified group.
A failure of the actual algebraic-coefficient comparison in (1) of C710 on a hyperlinear group would disprove the proposed implication in A0007.
A failure of the rank-closure comparison in the presence of the extra projection hypothesis would first test the determinant bound on the countable amalgam.
For A0006, the obstacle is paying for the large integer row under a bound that depends on coefficient size.
For A0003, a subgroup comparison by itself still leaves the kernel projections on the original group to be recovered.
