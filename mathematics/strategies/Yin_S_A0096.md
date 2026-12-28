---
author: Yin
---

# Detecting maximality by differentiating the coefficients

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Relate the first variation at singular matrices and higher orders to the greatest extension of a given rank through a field. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Identify any rank loss on passing from algebraic to complex group-ring matrices by an operator between two kernels. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Keep the original finite presentation in this comparison. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Determine how rank denominators change along finite truncations. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | A single coefficient derivation gives the maximality criterion on all matrices. Its tracial defect identifies the entire space spanned by differentials of the rank field. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0095](Yin_S_A0095.md#route) | Derived directly from completed parent step Yin_S_A0095 under umbrella root Yin_S_A0050. |
| feedback | [S92](Yin_S_A0092.md#route) | The greatest lift fixing the algebraic part has a formula by specialization. |
| feedback | [S94](Yin_S_A0094.md#route) | A high order neighborhood at a fixed point can approach a more general rank. |
| feedback | [S50](Yin_S_A0050.md#route) | The first singular variation measures the actual map from the kernel to the cokernel. |

## Breakthrough Target and Mechanism

Lift the scalar field into its own formal power series by the Taylor morphism of a derivation.
Apply the given rank after acting on the truncated polynomials.
Test whether the limiting rank of these matrices gives the maximal lift of the restriction to the constant field.
Use substitutions of the variable in Laurent series to descend the closed matrix rank sublevels.

## Central Obstruction and Key Open Points

A Taylor substitution is a change in scalar relations.
The group elements and the other original operators remain fixed.
There is no reason to extend the derivation to the bounded operators of a tracial representation by continuity.
Even when the first variation vanishes on an individual matrix, a later order may increase its rank.
The test on all matrices must also apply to the matrices encoding earlier variations.

## Next Discriminating Step and Decision Conditions

[L160](../ledger/Yin_L_A0160_v1.md) gives both increasing limits and the exact denominator dichotomy for the extreme lifts.
[S97](Yin_S_A0097.md#route) takes up the multiplicities of rank losses on regular curves.
The field of an arbitrary group is not known here to be algebraic, nor does the test decide the canonical rank lattice over the algebraic numbers.

## Evidence Pointers

[C832](../claims/Yin_C_A0832_v1.md#all-finite-orders) gives the finite orders for a polynomial with operator coefficients.
[C1028](../claims/Yin_C_A1028_v1.md#maximal-extensions) identifies all maximal scalar extensions.
[L159](../ledger/Yin_L_A0159_v1.md) compares them with the minimal ranks and tracial realizations.
