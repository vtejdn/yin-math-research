---
author: Yin
---

# From bounded tests to sharp growth conditions

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Determine the diagonal conditions separating weak convergence from ordinary potentials, and the sharp guarantees for continuous unbounded tests in Axes A and C, retaining the operator and domain distinctions in Axis B. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether a single diagonal entry can prescribe a growing set of eigenvalues at the second logarithmic moment. For higher moments seek a sharp integral condition on the maximum of a test over expanding disks. |
| parent | [Planar convergence and the prescribed-level obstruction](Yin_S_F0039.md#structural-separation-of-planar-and-prescribed-level-problems) |

## Mechanism and scope

The [probability limit](../claims/Yin_C_F0418_v6.md#statement) and each applicable [almost-sure weak limit](../claims/Yin_C_F0571_v1.md#assembly) already control the centered potential.
For polynomials the remaining scalar has a [sharp diagonal upper bound](../claims/Yin_C_F0573_v1.md#statement), independently checked in [Yin_R_F0576_v1](../audits/reviews/Yin_R_F0576_v1.md#finding).
Its [vanishing criteria](../claims/Yin_C_F0573_v1.md#criteria) quantify over all admissible upper laws with the diagonal laws fixed.
The [interval of offsets](../claims/Yin_C_F0573_v1.md#example) precludes imposing the corresponding equality on each array.
Keep the almost-sure weak premise explicit whenever a tail implication uses it.

The [logarithmic powers](../claims/Yin_C_F0575_v1.md#statement), independently checked in [Yin_R_F0578_v1](../audits/reviews/Yin_R_F0578_v1.md#finding), distinguish one large eigenvalue from a growing collection produced by a single spike.
The [visible-direction trace argument](../claims/Yin_C_F0575_v1.md#spike) works for each matrix polynomial whose finite characteristic polynomial depends on the inputs.
The [reflection cycle](../claims/Yin_C_F0575_v1.md#cycle) gives a stronger obstruction for nonnormal products but loses a factor growing with size per step.

## Next discriminating steps

For the [remaining second moment range](../claims/Yin_C_F0575_v1.md#remaining), test interpolation on distinct bounded diagonal values with extremely small connections to a single center.
Check the full characteristic polynomial, independence and variance at the original normalization, and almost-sure weak convergence along the same exceptional sizes.
If this permits arbitrary repeated roots, test the exact growth class for individual functions, including the conjugation symmetry of a product of two Hermitian matrices.

For higher moments compare a necessary summability condition from one large eigenvalue with the cost of a convex majorant of the test as a function of log radius.
Determine whether the majorant can be chosen without changing that condition.
For rational functions keep the [reachable pole test](../claims/Yin_C_F0466_v1.md#statement) in view before transferring any upper growth argument.
For power growth distinguish the [degree bounds](../claims/Yin_C_F0393_v1.md#statement) from the [characteristic exponent of one affine form](../claims/Yin_C_F0467_v1.md#statement).
