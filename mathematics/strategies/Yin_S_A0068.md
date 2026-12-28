---
author: Yin
---
# Measuring first cohomology by the singular laws of long words

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Compare a projection from the Fox complex with the singular law of a random sum and the high spectral mass of the derivative on rectangular contractions. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Both partial traces, the actual ranks and the operator of harmonic inner products are recovered. A polynomial column gives a simultaneous fixed-size test. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0065](Yin_S_A0065.md#route) | Derived directly from completed parent step Yin_S_A0065 under umbrella root Yin_S_A0050. |
| feedback | [S52](Yin_S_A0052.md#route) | The regular two-sided Fox map is the diagonal copy of the one-sided cocycle map after unitary changes of variables. Test a whole quotient by inner directions. |
| feedback | [S61](Yin_S_A0061.md#route) | Pairing the first free letter gives two covariance recursions. Use the distribution of word lengths and the harmonic representative to compute both. |

## Breakthrough Target and Mechanism

For a fixed family of group cocycles, replace the values on the generators by the harmonic parts and normalize their common initial support.
The resulting projection measures their dimension modulo inner cocycles.
Sample the normalized cocycle at the endpoint of a long random walk.
The covariance of a free circular combination is the sum of the covariances of the individual increments.
Conjugation on the left should average to the center.
Use both rectangular sizes to detect the part of the dimension that a single output row cannot carry.

## Central Obstruction and Key Open Points

The derivative is evaluated with the left regular action and the augmentation on the right.
The scalar star derivation theorem does not apply to these two different actions.
The spectrum at zero need not follow from convergence of moments.
Free inputs are also different from contractions in a matrix algebra over the original group ring, where the full group norm must be controlled.

## Next Discriminating Step and Decision Conditions

[L125](../ledger/Yin_L_A0125_v1.md) gives the walk normalization, the convergence of actual ranks, the universal matrices and inversion of the resolvents, including the canonical trace condition for the group Betti number.
[L126](../ledger/Yin_L_A0126_v1.md) gives the graph closure, a fixed column with an exact formula for the derivative and a choice of left multipliers for each rectangular size.
These are tests of the cohomology space.
They do not give integrality of its dimension on all torsion-free groups.
Passing from the augmentation on the right to two regular actions requires a separate argument.

## Evidence Pointers

[C841](../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) fixes the two Fox actions.
[C914](../claims/Yin_C_A0914_v1.md#decision-reviewed-cocycle-splitting) detects an inner cocycle by boundedness in measure.
[C915](../claims/Yin_C_A0915_v1.md#decision-reviewed-central-escape) computes the central cut for star derivations with the same generating representation on both sides.
[C874 v2](../claims/Yin_C_A0874_v2.md#the-two-resolvents) gives the pairing recursions.
