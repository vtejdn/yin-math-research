---
author: Yin
---

# Lower bounds on nonsofic torsion-free groups via finite coloring models

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Produce torsion-free nonsofic groups with a uniform lower bound of zero on all integral logarithms, including on all their finite powers. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Force an even order on expanding components without requiring a finite-order group element and control the index of the torsion-free subgroup in the finite-model construction. |

## Mechanism

The [separation in C495](../claims/Yin_C_A0495_v1.md#statement) for the completed [A0007](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) can use a detected involution killed by every finite quotient.
That particular detection cannot occur in a virtually torsion-free quotient.
For the torsion-free part of A0006, examine a central element whose square belongs to a smaller Kazhdan subgroup.
Adjoin a letter centralizing the smaller subgroup and require the commutator with the original element to be detected.
The central element can have infinite order in the exact model.

For the converse direction compare repaired centralizer actions on the expanding components for the two nested subgroups.
If the large component gives odd order, test whether the small components inherit the unique odd root of the square.
The local coloring rule only needs a set of positive relative size on which the orders are even, provided the color shifts preserve that set up to small error.

For the exact model keep the middle diagonal block over a free algebra.
Use finite permutation matrices only in the action on the off-diagonal modules.
Seek a sofic extension with torsion-free subgroup of bounded index independent of the model size.
The bound is needed for the effective closedness step.
The arithmetic lower bound sought here does not settle the existence of divergence on other torsion-free groups.
