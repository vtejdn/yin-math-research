---
author: Yin
---
# Spectral weights for classical and free random sums

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test whether the same spectral weights govern classical and free mixtures in measure, at positive exponents and under group symmetries. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Classical and free sum tests, equivariant weights and the single-density estimate hold for finite tracial states. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0061](Yin_S_A0061.md#route) | Derived directly from completed parent step Yin_S_A0061 under umbrella root Yin_S_A0050. |
| feedback | [S60](Yin_S_A0060.md#route) | The conditional resolvent estimate supplies a way to remove the auxiliary probability space after a random compression. |
| feedback | [S55](Yin_S_A0055.md#route) | The commutative test is factorization of maps to measurable functions, including an invariant weight. |

## Breakthrough Target and Mechanism

Determine when all the random sums of a family, normalized by the sum of squared coefficients, are bounded in measure.
For independent Gaussian coefficients maximize the expected regularized logarithm over mixtures and differentiate the variances.
Compare the resulting conditional estimate with the minimum formula for free sums.
Test a linear map on the unit ball of a space of Rademacher type two.
At positive exponents below two, integrate over spectral scales before maximizing and seek a single density giving a Hilbert space factorization by the sum of left and right multiplications.

## Central Obstruction and Key Open Points

An optimal Gaussian projection depends on the sample and on the finite list.
Averaging a density need not respect the inverse power needed at exponents below one.
The required estimate must survive passage from every scale to a nested family and summation over all scales with the correct exponent.
The scalar invariant-weight argument uses commutation that a general tracial algebra lacks.

## Next Discriminating Step and Decision Conditions

[L117](../ledger/Yin_L_A0117_v1.md) relates the probability calculations, weight selection and the type two application.
[C876](../claims/Yin_C_A0876_v1.md#decision-reviewed-random-tests) gives the tests in measure and [C878](../claims/Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison) the comparison for each fixed list.
The [invariant projection bounds](../claims/Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) give [one faithful density for every list](../claims/Yin_C_A0879_v1.md#decision-reviewed-invariant-density).
[C880](../claims/Yin_C_A0880_v1.md#decision-reviewed-equivariant-factorization) gives the equivariant map statements including the Hilbert norm criterion.
The constants are independent of dimension and list length.
These results require a normalized finite trace and no assertion of sharp constants is used.

## Evidence Pointers

[C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) gives the regularized free logarithm.
[C875](../claims/Yin_C_A0875_v1.md#decision-reviewed-weight-descent) gives a conditional resolvent and transfer of finite tests.
[AMTT20](../audits/literature/AMTT20/readme.md#yin) treats equivariant factorization for scalar functions.
[PR17](../audits/literature/PR17/readme.md#yin) distinguishes an averaged inverse cost from selection of a density.
