---
author: Yin
---

# Which scalars can change a group-ring rank?

On 20 December 2026 UTC the main research agent for Yin used the [field extension theorem](Yin_L_A0154_v1.md) on [S90](../strategies/Yin_S_A0090.md#route).
This develops the coefficient question in [S24](../strategies/Yin_S_A0024.md#route) and the distinction between actual and completed closures in [S13](../strategies/Yin_S_A0013.md#route).
The starting problem in [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) concerns the information in all matrix spectra of a fixed tracial representation.
The advance for the group questions is that a **single group** has an exact field even if no integer bounds its rank denominators.

## An individual tracial representation

[C1024](../claims/Yin_C_A1024_v1.md#decision-reviewed-factor-field) and [R983](../audits/reviews/Yin_R_A0983_v1.md#finding) treat a star subring generating a factor, and more generally one whose completed regular closure has scalar center.
The intersection of this completion with the scalars is the smallest simultaneous field of definition of all polynomial rank sublevels.
A scalar in the intersection has a finite regular expression within rank distance less than half.
That expression is close to no other scalar in this sense.
The equations of its graph therefore give a pencil with a singleton rank sublevel at the required scalar.
This is also an exact one-variable test for the obstruction to invariance over an algebraically closed field, with no passage to tensor powers.

## Removing the factor assumption for groups

[C1025](../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) and [R984](../audits/reviews/Yin_R_A0984_v1.md#finding) identify the missing field for every discrete \(G\) as
\[
                        F(G)=R_{\mathbb Q}(G*\mathbb F_2)\cap\mathbb C .
\]
Here \(R\) allows finitely many relative inversions in the affiliated ring.
It gives exactly the same scalars as the rank completion on this group.
The proof first preserves the full group of rank-preserving coefficient changes when adding free generators.
For a good approximation to a scalar, compare the approximation with a free conjugate.
Their errors have disjoint ranges.
Equality of their outputs thus recovers the scalar on a projection of trace greater than half, and a second free conjugate supplies the rest.
In a free product with at least two nontrivial factors one can perform the recovery inside the original group.
For an ICC group the completed ring of the group itself suffices.

The comparison removes the integer rank assumption of [C496](../claims/Yin_C_A0496_v1.md#statement) for identifying the automorphisms and avoids the varying groups of [C497](../claims/Yin_C_A0497_v1.md#statement).
It does not replace relative inversions by inversions of units.
That distinction matters in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
For an algebraically closed field containing \(F(G)\), any fixed finite list of complex ranks can be approximated simultaneously on \(G\) over that field.
A closed rank lattice over the smaller field suffices on the same group, including those of [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The algebraicity of \(F(G)\) and the smaller lattice assertion remain separate.

## A free letter in the analytic and algebraic questions

[C1026](../claims/Yin_C_A1026_v1.md#decision-reviewed-graph-fields) and [R985](../audits/reviews/Yin_R_A0985_v1.md#finding) give the exact field cost of adding a free infinite cyclic group.
For the additive group of ranks and for individual determinant class one has
\[
 \Lambda_{\mathbb Q}(G*\mathbb Z)=\Lambda_{F(G)}(G),\qquad
 \mathrm{DC}_{\mathbb Z}(G*\mathbb Z)
                  \ \Longleftrightarrow\ \mathrm{DC}_{F(G)}(G).
\]
The graph calculation keeps the largest optimizing ranges.
Their uniqueness forces descent over the field of definition, even when it is not algebraically closed.
The logarithmic proof instead uses actual scalar expressions and the finite-edge theorem over the algebraic closure.
It removes integrality and torsion assumptions in the free product criterion of [C516](../claims/Yin_C_A0516_v1.md#applications-to-graphs-and-free-products).
For [A0006](../tasks/Yin_T_A0006_v2.md#contract) it identifies the exact extra scalar test on the original group.
Neither finiteness of the individual logarithms nor a uniform lower bound follows without further input.

[C1027](../claims/Yin_C_A1027_v1.md#decision-reviewed-free-letter-field) and [R986](../audits/reviews/Yin_R_A0986_v1.md#finding) give a converse at the level of the ranks themselves.
Over a field \(k\) the canonical rank on \(G*\mathbb Z\) is the greatest rank with the prescribed restrictions to the factors exactly when \(F(G)\subseteq k\).
Otherwise two copies of a missing scalar agree in the regular representation, while the algebraic coproduct puts full rank on their difference.
Finite graph equations and a periodic shift give one integral matrix on four conjugates of \(G\) with rank difference exactly one for a competitor.
The difference for the greatest rank is at least one.
A difference between ranks does not give a noninteger value of the canonical rank.

[S92](../strategies/Yin_S_A0092.md#route) tests the need for the auxiliary group in spectral limits and in numerical recovery.
