---
author: Yin
---

# Conditional dimensions, maximal inequalities and projection descent

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test the conditioning of subspaces on ordinary conditional expectations, sharp maximal inequalities and convergence for increasing and decreasing families of algebras. Use the resulting comparison on graph matrices. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The gain of conditional second moments controls the integrated rank distance of spectral projections and the graph rank defect. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S71](Yin_S_A0071.md#route) | [C932](../claims/Yin_C_A0932_v1.md#conditional-dimensions) singles out the conditional law of a projection and proves qualitative rigidity at equality of second moments. |
| feedback | [S81](Yin_S_A0081.md#route) | [C981](../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) and [C983](../claims/Yin_C_A0983_v1.md#incidence-formula) now have the same objective with different sets of trials. |

## Breakthrough Target and Mechanism

Integrate the intersection dimensions of a trial projection with the upper spectral projections of a positive element.
Maximize this integral minus the level times the trial dimension.
For a chain of smaller algebras compare their maximizing projections using intersections and joins, keeping all dimensions in the original trace.
A common refinement of two finite flags gives nonnegative weights by the modular dimension identity.

## Central Obstruction and Key Open Points

These conditional operators need not be ordinary conditional expectations in the noncommutative case.
A tower identity for nested algebras therefore needs a separate test.
Control in trace Hilbert space alone does not bound the dimension of a lost intersection.
The order of choices on an edge must be the same at both ends.

## Next Discriminating Step and Decision Conditions

[L145](../ledger/Yin_L_A0145_v1.md) establishes the sharp maximal inequalities, both monotone convergence results and the second moment bound despite failure of the tower identity.
A single analytic optimizer suffices to bound the rank difference.
[C987](../claims/Yin_C_A0987_v1.md#group-consequence) gives equality and integrality at width one on every edge if the group vertex ranks are integral.
The width-two example of [S83](Yin_S_A0083.md#route) attains both bounds under a different trace.

## Evidence Pointers

[C417](../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) gives the underlying maximization.
[C932](../claims/Yin_C_A0932_v1.md#descent-of-subspaces) transports inclusions under maps in the coefficient algebra.
