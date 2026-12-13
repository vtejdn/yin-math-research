---
author: Yin
---
# Algebraic dynamical entropy on Pontryagin duals and crossed-product determinant transfer

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Reinterpret \(\mathcal P_G(A)\ge 0\) as nonnegativity of intrinsic algebraic entropy on the compact abelian Pontryagin dual actions \(G\curvearrowright X_A\), testing microstate-free Rokhlin entropy lower bounds in the refutation direction against Bernoulli microstate reconstruction and crossed-product determinant permanence in the positive direction. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume the tests below if a separate objective calls for the entropy and permanence questions for a specified action. |

## Current question and mechanism

A general lower bound by a nonnegative entropy cannot hold for all expansive algebraic actions.
Indeed the [invertible integral matrix of C463](../claims/Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) already has logarithmic determinant \(\log(2/3)\) on a torsion-free group.
The remaining dynamical question asks which determinant tests can pass between actions of one group and its integral group ring.
Any route to finite permutation models must justify the approximation and separation of the group elements.

## Verified inputs and current obstructions

The [Bernoulli comparison in C468](../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) permits arbitrary countable transitive actions on the lamp indices.
For independent uniform \(q\)-th roots the logarithmic error is at most \(D_A\log(2)/q\) in the indicated direction.
The bound at each regularization parameter is useful for singular matrices.
One cannot subtract different kernel terms at zero without estimating the rank difference.

## Next discriminating steps and decision conditions

If all the finite cyclic lamp reductions satisfy the determinant bound, determine whether the bound on the integer lamps follows even in the presence of a kernel.
Test the reverse direction using Fourier projections of a finite cyclic lamp, keeping separate the denominator of a projection and the matrix size.
A converse for this comparison could transport a failure of the determinant bound.
The [individual finiteness problem](Yin_S_A0023.md#route) requires control of an infinite logarithmic deficit.
Defer estimation via Rokhlin entropy until a condition excluding the C463 example is available.

## Scope after the determinant converse

The [decision on A0007](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) completes the original objective by [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
The general determinant converse has a negative answer.
The separate comparison for the selected actions remains open.
