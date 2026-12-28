---
author: Yin
---

# Extreme ranks in Galois extensions and the change of denominators

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine the entire convex set of maximal rank extensions over an extreme rank, including its extreme boundary and the effect of changing the ground field. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Separate algebraic conjugation of field values from a possible new rank denominator. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Use the same scalar test on a single finitely presented group. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Keep track of the exact rank group when a denominator is present. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The maximal boundary is determined by the separable algebraic data. In the discrete case the contribution from averaging is computed exactly. |
| parent | [Yin_S_A0024](Yin_S_A0024.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0092](Yin_S_A0092.md#route) | Derived directly from completed parent step Yin_S_A0092 under umbrella root Yin_S_A0024. |
| feedback | [S83](Yin_S_A0083.md#route) | The convex decomposition of a tracial matrix rank is controlled by central projections of its completed regular ring. |
| feedback | [S66](Yin_S_A0066.md#route) | Compare with actual matrix sizes over division rings under a finite initial denominator. |

## Breakthrough Target and Mechanism

[C1028](../claims/Yin_C_A1028_v1.md#maximal-extensions) classifies maximal ranks by their restriction to the separable algebraic part.
For a finite normal separable extension, averaging over the Galois group gives the same answer for all lifts.
Apply [the vector lattice of Liu and Zhang](../audits/literature/LZ26/readme.md#yin) to the positive summands of this average.
Test whether they must all come from a single orbit if the initial rank is extreme.
Use finite chains of projected equations to recover the contribution of one conjugate in a discrete lattice.

## Central Obstruction and Key Open Points

Order by differences in the cone of Sylvester ranks and pointwise order on matrix ranks give different comparisons.
The field degree multiplying a numerical rank in [C1030](../claims/Yin_C_A1030_v1.md#ranks-and-nullities) need not be the number of different conjugate ranks.
Even if the orbit is completely understood, matrix splitting over an extension may still change the denominator.

## Next Discriminating Step and Decision Conditions

[L157](../ledger/Yin_L_A0157_v1.md) gives the finite orbit formula, its limit and the complete test of maximality for an ICC group.
The remaining denominator question concerns actual matrix splitting over the compositum, even when the conjugate rank is unique.
[S94](Yin_S_A0094.md#route) tests what survives for general commutative parameter algebras without imposing maximality.

## Evidence Pointers

[C1025](../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) gives the minimal field of the full complex rank.
[C991](../claims/Yin_C_A0991_v1.md#the-rank-interval) gives a tracial case of the cone interval computation over a complex star algebra.
