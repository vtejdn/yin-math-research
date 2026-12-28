---
author: Yin
---

# Rescaling free rational functions along varying coefficients

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test the uniform slope comparison on limits admitting the full free field of rational functions. Relate the algebraic rank of a pencil to convergence at arbitrarily small singular scales. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Scalar normalization and compactness of rational projections characterize continuity of the unrestricted comparison at full free field realizations. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0077](Yin_S_A0077.md#route) | Derived directly from completed parent step Yin_S_A0077 under umbrella root Yin_S_A0050. |
| feedback | [S76](Yin_S_A0076.md#route) | For normal matrices moving coefficients can find hidden algebraic sets. A free field admits no nonzero scalar of intermediate rank. |
| feedback | [S50](Yin_S_A0050.md#route) | [C851](../claims/Yin_C_A0851_v1.md#uniform-control-on-rank-strata) uses a compact family of fixed free rank for logarithmic control. Approaching lower rank can require unbounded coefficient rescaling. |

## Breakthrough Target and Mechanism

Linearize scalar rational expressions and choose a finite matrix point where the limiting denominator is invertible.
Expand around that point in free entries of matrix increments.
Use a bounded list of coefficient words to select a scale and a basis for the realization.
Conjugation of the state matrices preserves the determinant at every finite substitution, including the repeated substitutions that recover the original variables.

## Central Obstruction and Key Open Points

Cancellation of the entire leading expression can recur under summation, and a formal expansion in the enlarged variables need not visibly reduce to a nonzero expression on repeated letters.
It is necessary to control the coefficient limit at all finite matrix sizes and the rank defects on the actual possibly singular approximants.
The target can be universal in rank while its approximations admit very few exact intertwiners.

## Next Discriminating Step and Decision Conditions

[L139](../ledger/Yin_L_A0139_v1.md) records the matrix-center normalization and the common elimination in two rank quotients.
[C966](../claims/Yin_C_A0966_v1.md#decision-reviewed-continuity-points) identifies the continuity points and the sharp error for one row or column.
[C967](../claims/Yin_C_A0967_v1.md#decision-reviewed-intertwining-gap) tests the predicted gap for arbitrary changes of basis.
The separate comparison within a fixed presentation requires perturbations respecting all its relations.

## Evidence Pointers

[C844](../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) supplies the free semicircular calibration.
[C958](../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) compares affine tests with a fixed set of input letters and unbounded coefficients.
