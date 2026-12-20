---
author: Yin
---

# Extreme ranks after adjoining a free generator

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine the convex geometry of the rank spectrum under free adjoining and whether extremality restricts the discrepancy between algebraic and tracial ranks. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | A free unit forces an extreme greatest extension, and the rank gap at width two is sharp even for an extreme competitor. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S81](Yin_S_A0081.md#route) | The greatest rank in [C983](../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) exists for arbitrary input ranks. Its values are infima of affine expressions. |
| feedback | [S82](Yin_S_A0082.md#route) | [C987](../claims/Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) compares the two ranks by conditioning each edge projection. Test the constants with a two-column example. |
| feedback | [S80](Yin_S_A0080.md#route) | The free product evaluation of [C977](../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) has the greatest rank with the old coefficients fixed. |
| feedback | [S50](Yin_S_A0050.md#route) | [C834](../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) tested extreme fractional competitors with the same vertex traces and only finitely many alternating conditions. Reverse the roles of the vertex trace and the reduced path condition. |

## Breakthrough Target and Mechanism

Adjoin a single free unit.
Use a rectangular matrix of powers of this unit to test the rank defect of arbitrarily many copies of an old matrix against any integer.
Saturation on one side or the other of every rational bound would force every convex component to agree on the coefficient algebra.
Then the greatest extension property would give equality everywhere.

## Central Obstruction and Key Open Points

Order maximality in a fiber of the restriction map gives no immediate facial property in the full convex space.
An extreme tracial state need not induce an extreme Sylvester rank.
Finite scalar tests on the edge may fail to identify spectral projections even when ordinary matrix ranks agree on both vertices.

## Next Discriminating Step and Decision Conditions

[L146](../ledger/Yin_L_A0146_v1.md) gives the free extensions, the isolated finite modules, the full cone under a tracial matrix rank and the sharp width-two example.
The latter preserves all the vertex ranks and changes the vertex traces.
[S84](Yin_S_A0084.md#route) uses the tracial cone to test the canonical rank.
[S85](Yin_S_A0085.md#route) examines the finite-dimensional part of the spectrum without requiring an enumeration of its points.

## Evidence Pointers

[Liu and Zhang](../audits/literature/LZ26/readme.md#yin) use valuations on projected equations to identify the simplex structure of the normalized rank space.
The geometry of the greatest extension requires a separate calculation.
