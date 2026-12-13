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
| disposition | active |
| priority | Test rank invariance under arbitrary field embeddings by estimating the sum of omitted-zero logarithms over conjugate algebraic tuples. |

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

First replace an adjoint by a polynomial matrix in independent circle variables, and retain the rank of every fixed power by specialization.
Estimate the denominator cost by the index of a common denominator ideal and remove the fixed archimedean change of basis by increasing the power before varying the field.
Independently test whether an algebraically independent complex tuple admits approximating algebraic orbits with the required total logarithmic proximity outside every fixed hypersurface.
If both estimates hold, use polynomial interpolation to exclude a rank drop and restriction of scalars to handle a finite extension.
A separate specialization or multiplicity argument will be needed to draw conclusions where the determinant hypothesis has already failed.
