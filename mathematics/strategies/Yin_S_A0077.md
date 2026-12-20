---
author: Yin
---

# Uniform tests and intertwining of noncommuting matrix tuples

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine when the entire joint comparison of projected solution spaces classifies matrix models in relative rank. Distinguish the role of commutation and the constraints of the canonical group trace. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Tightness of the dimension distributions is exactly the condition guaranteeing identification for all realizations of prescribed irreducible partitions. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S76](Yin_S_A0076.md#route) | Monomial spaces give the interpolation subspaces for normal matrices. Exponential dimension growth removes that argument. |
| feedback | [S64](Yin_S_A0064.md#route) | Canonical trace is tested on all group elements. Distinguish that limit from equivalence of the models before taking limits. |
| feedback | [S78](Yin_S_A0078.md#route) | A change of scale in a free rational function may account for uniformity of the tests even for models with very different algebraic intertwiners. |

## Breakthrough Target and Mechanism

Disjoint finite representations of a Kazhdan group admit no nonzero almost invariant operators in Hilbert–Schmidt norm after normalization.
To compare the uniform tracial slopes, seek many disjoint representations of the same size, all tending to the regular trace.
Divide this family into two equal parts with nearly equal average slope for every affine test using the polynomial bound on sign patterns.
The tuple size remains fixed although the number of characters of a finite field grows.

## Central Obstruction and Key Open Points

Each fixed test can see the marked representation.
An estimate after balancing a fixed finite collection does not allow the affine coefficients to vary arbitrarily.
The number of patterns must stay small compared with the exponential number of choices of signs.
A Hilbert space gap alone excludes well-conditioned similarities.
The rank condition by itself would permit highly singular changes of basis.

## Next Discriminating Step and Decision Conditions

[L140](../ledger/Yin_L_A0140_v1.md) gives the two obstructions.
The canonical group trace permits disjoint models with a Hilbert space gap, while free limits even allow rank obstructions for arbitrary changes of basis.
[S78](Yin_S_A0078.md#route) explains why all the tracial tests remain close in the latter example.

[L141](../ledger/Yin_L_A0141_v1.md) resolves the partition question.
Separate the dimensions algebraically, integrate over orthonormal bases and apply the commuting comparison to the scalar entry lists.
This works for every tight pair of dimension distributions.
Every prescribed sequence of partitions violating tightness admits counterexamples, even for one contraction with its adjoint.
No obstruction is claimed for a particular pair from its dimensions alone.

## Evidence Pointers

[C121](../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) gives the torsion-free Kazhdan group.
[C958](../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) identifies the full projected solution data.
[The polynomial sign count](../claims/Yin_C_F0409_v2.md#signs) works with arbitrary real parameter values.
