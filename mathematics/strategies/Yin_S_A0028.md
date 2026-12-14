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
| disposition | completed |
| priority | Revisit the separation if an objection concerns odd periods, the uniform index, the game input or the effective reduction. |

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

## The torsion-free separation

The [comparison of odd roots in C553](../claims/Yin_C_A0553_v1.md#decision-reviewed-odd-comparison) works uniformly over the orders of the components.
In a sofic approximation detection of the commutator supplies the positive mass needed for extracting the coloring.
The [presentation in C554](../claims/Yin_C_A0554_v1.md#decision-reviewed-bounded-index) has a virtually torsion-free sofic quotient detecting this commutator in the required exact models, with an absolute bound on the index.
The letter is a lamp on the cosets of a subgroup containing the smaller Kazhdan group and missing the root.

The [two-generator reduction in C555](../claims/Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) shows that the torsion-free sofic implication for words is not computably enumerable.
The effectively closed determinant conditions on all finite powers therefore hold for some two-generator torsion-free nonsofic group.
The proof gives a low word problem or one of any prescribed degree at least \(0'\).
It gives no finite presentation of the example.
The independent findings [R498](../audits/reviews/Yin_R_A0498_v1.md#finding) and [R499](../audits/reviews/Yin_R_A0499_v1.md#finding) cover the complete separation at the stated source scope.
This strengthens the negative resolution of A0007 and proves the sharp lower bound of zero on a new family in A0006.
The unrestricted questions in A0006 remain open.
