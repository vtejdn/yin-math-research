---
author: Yin
---

# Simultaneous rank comparison of normal tuples at all relative scales

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test whether bounded spectral measurements on graphs suffice for identification by similarities tending to unitaries with errors of vanishing relative rank. Allow coefficients of bounded degree to vary without any bound. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The same unrestricted relative coefficients in every fixed size of the original affine test characterize simultaneous identification for commuting normal matrices. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S75](Yin_S_A0075.md#route) | [C956](../claims/Yin_C_A0956_v1.md#decision-reviewed-normal-interpolation) uses matching on fixed algebraic pieces. [C957](../claims/Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) exposes the need for a metric comparison with varying relative coefficients. |
| feedback | [S50](Yin_S_A0050.md#route) | A two-entry column has an orthogonal image projection computed by a relative inverse. Its first diagonal entry combines a kernel convention with a bounded metric test. |
| feedback | [S71](Yin_S_A0071.md#route) | Compare intersections of projections before trying to invert a possibly ill-conditioned evaluation matrix. |

## Breakthrough Target and Mechanism

For polynomials \(p,q\) of bounded degree consider the first diagonal entry of the projection onto the column \((p,q)\).
The test vanishes at a common zero.
Changing the relative coefficients can detect how two entries approach zero together.
A complete comparison must choose a single matching for all columns and then a single similarity for all coordinates of the tuple.

## Central Obstruction and Key Open Points

Even close matched sites may have arbitrarily ill-conditioned polynomial evaluation matrices.
At a moving cluster there need be no useful uniform normalization of the monomial basis.
A similarity is allowed to change weights of evaluation vectors before interpolation.
The residual obstruction to controlling this change is measured by products around cycles of matrix entries.
Smallness for one test after another may fail when the test depends on the very sites being matched.

## Next Discriminating Step and Decision Conditions

[L138](../ledger/Yin_L_A0138_v1.md) gives the scalar comparison, a single matching, the interpolation estimate and the equivalences of [C961](../claims/Yin_C_A0961_v1.md#decision-reviewed-normal-classification).
The two weights needed in the interpolation do not affect the defect ranks of diagonal models.
The last consequence transfers norm conditions on perturbations only.
[S77](Yin_S_A0077.md#route) considers how much of this mechanism survives for noncommuting matrices.

## Evidence Pointers

[C837](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) fixes graph projections.
[C956](../claims/Yin_C_A0956_v1.md#interpolation-on-the-assigned-pieces) controls the dimension lost at the end of one degree filtration.
[C957](../claims/Yin_C_A0957_v1.md#fixed-expressions-at-all-scales) distinguishes simultaneous uniformity from a free choice of one output scale.
