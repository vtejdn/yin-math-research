---
author: Yin
---
# Ordered Minimax, Scalarization and Stability

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0008_v1](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) | Restricted Yin_C_F0125 is proved; the raw unrestricted U/V candidate is refuted; Yin_C_F0126 supplies the general extremum through different variables |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded for the unrestricted general variational target by Yin_S_F0022 (Yin_C_F0126) after Yin_C_F0125 proved the strictly Hilbert-Schmidt-positive covariance minimax and refuted its raw unrestricted U/V extension. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0017](Yin_S_F0017.md#route) | Ordered real/imaginary minimax subroute extending Yin_C_F0122's isotropic maximization-then-minimization mechanism to matrix covariances. |

<a id="s_f0021"></a>
## Breakthrough Target and Mechanism

Motivated by [Yin_C_F0122](../claims/Yin_C_F0122_v1.md) (where maximizing an imaginary-part variable first produces a strictly convex real-part objective across both sides of spectral edges for isotropic covariance), this route tested an ordered $\min_U\max_{V\ge 0}$ matrix variational principle for selfadjoint affine semicircular pencils.
[Yin_C_F0125](../claims/Yin_C_F0125_v1.md#yin_c_f0125) ([Yin_R_F0125](../audits/reviews/Yin_R_F0125_v1.md#positive-covariance-minimax-finding)) establishes the attained Hermitian-over-positive minimax for arbitrary noncommuting selfadjoint drift and noise coefficients whenever the completely positive covariance is strictly positive as a Hilbert–Schmidt operator.

## Central Obstruction and Key Open Points

[Yin_C_F0125](../claims/Yin_C_F0125_v1.md#negative-hs-minimax-obstruction) also proves an explicit Pauli-conjugation covariance and off-diagonal Pauli drift counterexample where the unchanged $\min_U\max_{V\ge 0}$ value falls strictly below the true Fuglede–Kadison determinant once Hilbert–Schmidt positivity fails, while raw covariance-signature saddle repairs fail in [Yin_L_F0030](../ledger/Yin_L_F0030_v1.md).
The unrestricted general variational obligation was instead absorbed and discharged through signed Schur variables in [Yin_S_F0022](Yin_S_F0022.md#route) ([Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126)), leaving a hypothetical reordered balanced-signature $U/V$ variant unproved and unneeded.

## Next Discriminating Step and Decision Conditions

Keep this route superseded by [Yin_S_F0022](Yin_S_F0022.md#route) with [Yin_C_F0125](../claims/Yin_C_F0125_v1.md#yin_c_f0125) retained at its strictly Hilbert–Schmidt-positive scope.
Reopen only under a deliberate new allocation that modifies the $U/V$ variables to bypass the Pauli negative-direction counterexample and reconciles scope with [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126).

## Evidence Pointers

- Isotropic minimax, positive-gap supersolutions, and Hilbert–Schmidt-positive minimax plus Pauli counterexample: [Yin_C_F0121](../claims/Yin_C_F0121_v1.md), [Yin_C_F0122](../claims/Yin_C_F0122_v1.md), [Yin_C_F0123](../claims/Yin_C_F0123_v1.md#scalar-tests-that-preserve-the-missing-covariance), [Yin_C_F0125](../claims/Yin_C_F0125_v1.md#yin_c_f0125) ([Yin_R_F0125](../audits/reviews/Yin_R_F0125_v1.md#positive-covariance-minimax-finding)), and [Yin_L_F0030](../ledger/Yin_L_F0030_v1.md).
- Superseding signed-Schur general formula: [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) and [Yin_L_F0033](../ledger/Yin_L_F0033_v1.md).
