---
author: Yin
---

# Separate the lower tail at one spectral level from the integrated loss

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Distinguish the integrated estimates needed for matrix polynomials and rational evaluations from those for a single determinant. |
| [F0013](../tasks/Yin_T_F0013_v2.md#contract) | Identify summable lower tails in each admissible affine block and test which entry conditions can support them. |
| [F0014](../tasks/Yin_T_F0014_v2.md#contract) | Transfer fixed-level estimates through the actual word chains and test failures on scalar shifts. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek summable lower tails for a single fixed-law block. Then test the triangular-array planar limit and the remaining rational domains. |

## Why split the estimates?

The [isolated-star examples](../claims/Yin_C_F0392_v1.md#statement) have correct planar limits for the original scalar matrix and wrong determinants at a point beyond the free spectrum.
They also separate exact inverses, weak convergence and convergence of logarithmic moments.
The [first comparison](../ledger/Yin_L_F0080_v1.md#split) rules out a recovery based only on faster decay at each fixed Lindeberg cutoff.
A new general fixed-level hypothesis must address concentration near singular configurations, including those surviving continuous smoothing.

## Next discriminating checks

For fixed laws the [trace ranks](../claims/Yin_C_F0394_v2.md#rank) separate the moving classes when the denominator is invertible at zero.
This gives [almost-sure weak convergence](../claims/Yin_C_F0394_v2.md#statement) along every exact size and the ordinary local potential limits for matrix polynomials and R1.
The remaining level-independent constant is a finite combination of fixed determinant errors.
Summable estimates for those errors would remove the constant and also give eventual exact evaluation in this case.
For triangular arrays, isolate where the proof needs a common supported entry law after conditioning on a principal part.
A typical-level estimate without summability could still supply a probability conclusion.
Use the [tail and kernel estimates](../claims/Yin_C_F0393_v1.md#statement) at their precise weak-limit hypotheses.

For a fixed level, use the [parity decomposition](../claims/Yin_C_F0385_v16.md#argument) and inspect lower-deviation probabilities block by block.
The [coupling criterion](../claims/Yin_C_F0190_v1.md#statement) requires summability over all good dimensions.
A dyadic argument or a bound merely tending to zero leaves this step open.
Determine which losses arise from the typical smallest singular value and which concern exponentially small values capable of affecting the normalized logarithm.
For a scalar transfer retain only obstructions realized on the [word-chain subclass](../claims/Yin_C_F0385_v16.md#transfer).
The root moment range needs no extra lower-tail analysis once probability convergence and the stated row bound hold.
