---
author: Yin
---
# Small singular values of free perturbations and the initial time

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Quantify the projection and commutator test at positive scales and determine how algebraic multiplicity controls the logarithm under a free perturbation. |
| [A0006](../tasks/Yin_T_A0006_v2.md#contract) | Apply the estimate to the positive-time and initial-time questions of S35, distinguishing the open integral determinant assertion at the original group. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Positive time, the finite order calculation, the uniform scale comparison and the two calibrations have independent checks. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0061](Yin_S_A0061.md#route) | Derived directly from completed parent step Yin_S_A0061 under umbrella root Yin_S_A0050. |
| feedback | [S35](Yin_S_A0035.md#route) | On 20 December 2026 the new two-kernel calculation of A0009 suggested a group-independent estimate for the entire positive-time part of the free unitary Brownian interpolation. Yin authorized taking over corresponding strategies on a possible substantial advance. The current scope is this estimate and its implications for the initial-time limit. |
| feedback | [S56](Yin_S_A0056.md#route) | Quantitative decay of the small singular mass should bound the order at which the dimensions of initial vectors stabilize. |

## Breakthrough Target and Mechanism

Treat a small singular subspace as an approximate kernel.
Restrict the pencil to a large part of the support of the partial trace of that subspace.
If two successive eigenvalues of the partial trace have a large enough gap, the bounded dual equations should force a pair of finite-dimensional subspaces whose dimensions violate the coefficient rank bound.
Iterate over the finite coefficient dimension.
Test the quantitative statement on unitaries freely multiplied on the left by independent Brownian increments, using a bounded dual from a circle density.

## Central Obstruction and Key Open Points

A projection of small trace in the coefficient average can still have operator norm one on part of the original kernel.
The restriction must account for the lost dimension and control the error before inverting any small averages.
The dual norms may diverge at initial time.
A finite logarithm for every positive time is compatible with a divergent logarithm of the unperturbed pencil, even with no rank loss.

## Next Discriminating Step and Decision Conditions

[L118](../ledger/Yin_L_A0118_v1.md) collects the [power bound](../claims/Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate), the [uniform estimate for the signed positive-time drift](../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) and the [short-time test](../claims/Yin_C_A0907_v1.md#decision-reviewed-short-time).
[C889](../claims/Yin_C_A0889_v1.md#decision-reviewed-flag-formula) bounds the required order by the free rank for affine pencils.
[C906](../claims/Yin_C_A0906_v1.md#decision-reviewed-quantile-profiles) gives the distribution at each order and the exact logarithmic integrability test.
The remaining arithmetic problem at zero belongs to [S35](Yin_S_A0035.md#route).
[S64](Yin_S_A0064.md#route) studies the first derivative for a minimal loss of rank.

## Evidence Pointers

[C883](../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) supplies the qualitative tensor rank and the two-kernel method.
[C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) gives the interpolation and its five terms.
[C832](../claims/Yin_C_A0832_v1.md#all-finite-orders) gives the jet slopes at a bounded expansion.
[Voi99](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) supplies a positive-time circle density and norm increments.
