---
author: Yin
---
# Continuous-spectrum Galois conjugation rigidity and Diophantine spectral obstructions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Obtain the arithmetic and rank consequences of the integral determinant bound on one fixed group, and test which of them persist for weaker lower bounds. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume the tests below if a separate objective calls for further arithmetic restrictions on a specified group. |

## Current question and mechanism

The algebraic case of rank invariance is already proved in [C352](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) for every group satisfying the determinant bound.
It covers arbitrary operator norms and allows continuous spectrum at zero.
The [kernel power argument in C469](../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) provides another proof and forces algebraic integrality of all eigenvalues of integral matrices.
The present question is whether the group hypothesis in the [complex base change theorem for sofic groups](../audits/literature/JZ19/Yin_U001.md#base-change-proof) can be replaced by the integral determinant bound.

## Verified inputs and current obstructions

An embedding need not preserve complex conjugation.
Adjoining all conjugates before taking an adjoint can increase the degree in estimates needed uniformly for approximation.
The [metric formula in C347](../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) bounds a fixed change of basis, but the cost cannot simply be treated as uniform over all number fields.
On the distinct central extension problem [C467](../claims/Yin_C_A0467_v1.md#selected-characters) uses monomial unitary models.
Loss from taking only selected characters can occur with integral entries in a cyclotomic field.

## Next discriminating steps and decision conditions

The [variable adjoint calculation](../claims/Yin_C_A0471_v1.md#decision-reviewed-height-bound) and the [approximation over all embeddings](../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) resolve the two uniformity issues.
The [complex coefficient theorem](../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) now proves embedding invariance under the integral determinant bound, including rational expressions at the expanded coefficients.
It also proves complex rank convergence under marked limits for a common lower bound.
This does not reconstruct finite permutation models.
Next test a positive-characteristic obstruction to rank invariance by comparing ranks after scalar extension on the [nonsofic extension](Yin_S_A0022.md#route).
A violation of field invariance there would disprove its determinant bound.
The search for a sufficient condition under weaker hypotheses belongs to [S24](Yin_S_A0024.md#route).

## Scope after the determinant converse

The [decision on A0007](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) completes the original objective by [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
Arithmetic conclusions of the bound can hold on a nonsofic group.
Work on the weaker individual determinant hypothesis continues in [S24](Yin_S_A0024.md#route).
