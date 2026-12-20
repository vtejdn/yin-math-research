---
author: Yin
---

# Ranks at all incidences of a tracial graph and under restricted perturbations

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Compute the joint rank of a system on a tracial graph directly on the original vertices and edges. Determine when a prescribed subalgebra realizes the ranks of the corresponding free letters subject to commutation relations. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine when a prescribed subalgebra realizes all ranks of free letters commuting with its relative commutant. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S80](Yin_S_A0080.md#route) | The first variation in [C976](../claims/Yin_C_A0976_v1.md#a-first-variation) works for kernels without a gap and only needs equality of ranks. |
| feedback | [S71](Yin_S_A0071.md#route) | The [two rows](../claims/Yin_C_A0007_v13.md#statement) and [C933](../claims/Yin_C_A0933_v1.md#a-graph-and-its-incidences) use one cut at a time. A formula on the original vertices could exhibit the precise descent required for the conditional projections. |
| feedback | [S50](Yin_S_A0050.md#route) | [C839](../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) fixes the reduced trace on a tracial graph. Only closed paths contribute to the trace of the powers used to recover the rank. |

## Breakthrough Target and Mechanism

Represent every incidence by a column with a contribution at each of its ends.
Minimize the sum of the vertex image dimensions and the dimensions discarded at the edges.
Restrict the original columns to the smallest edge subspaces containing the kernel, then vary just one edge by a unitary commuting with the incident copy of the edge algebra.
Use the same argument on the adjoint restricted to the vertex supports of its kernel.

## Central Obstruction and Key Open Points

Changing a tree edge does not give a new representation with tree letters equal to the identity.
It suffices to preserve traces on closed paths with the actual coefficients at the vertices.
Even an optimum over all von Neumann edge projections need not exhibit an optimum in a given smaller ring.
For a perturbation restricted to a subalgebra, the polynomial identities with ambient coefficients may impose more than commutation with the relative commutant.

## Next Discriminating Step and Decision Conditions

[L144](../ledger/Yin_L_A0144_v1.md) gives both extreme projection families and the greatest compatible rank over arbitrary rings.
[L145](../ledger/Yin_L_A0145_v1.md#why-this-matters-for-the-graph-rank) compares the two optimization domains.
For loops with identical edge embeddings, test whether the same maximum is attained by unitary perturbations inside a prescribed subalgebra.
Check necessity by looking for a matrix identity contributed by a corner embedding into its relative commutant.
For sufficiency distinguish a supremum over the internal unitaries from simultaneous realization over an entire coefficient algebra.

## Evidence Pointers

[C398](../claims/Yin_C_A0398_v1.md#conclusions) proves a factorization and localization theorem for group graphs under a support hypothesis.
[C932](../claims/Yin_C_A0932_v1.md#conditional-dimensions) compares projections under rank-preserving embeddings by their intersection dimensions.
