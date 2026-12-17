---
author: Yin
---
# Selfadjoint Affine Dyson Reduction

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0008_v1](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) | Yin_C_F0121-Yin_C_F0122/Yin_C_F0125 retain smaller scoped formulas; Yin_C_F0126 resolves the structured indefinite extension to all complex coefficients |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed selfadjoint affine Dyson reduction and structured indefinite interface for Yin_T_F0008_v1 milestone 2 via Yin_C_F0121, Yin_C_F0122, Yin_C_F0125, Yin_C_F0126, and Yin_C_F0127. |

<a id="s_f0018"></a>
## Breakthrough Target and Mechanism

Working directly at the original $m\times m$ matrix size for selfadjoint affine semicircular pencils (where drift and covariance determine the operator-valued law without [Yin_C_F0119](../claims/Yin_C_F0119_v1.md#basic-checks-and-simpler-cases)'s complex phase-loss obstruction), this route established scoped variational principles across three selfadjoint regimes and connected them to arbitrary complex coefficients.
[Yin_C_F0121](../claims/Yin_C_F0121_v1.md#yin_c_f0121) proves a matrix-supersolution minimum on strictly positive (and by sign reversal strictly negative) pencils with optimizer $E(S^{-1})$, [Yin_C_F0122](../claims/Yin_C_F0122_v1.md#isotropic-covariance-minimax) proves an ordered minimax at all real spectral parameters for isotropic covariance, and [Yin_C_F0125](../claims/Yin_C_F0125_v1.md#yin_c_f0125) proves an attained Hermitian-over-positive minimax whenever the covariance is strictly positive on Hilbert–Schmidt space.
Finally, [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) and [Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127) resolve indefinite selfadjoint and general complex pencils at the original matrix size $m$ via signed-Schur elimination (with optimizer $E(S^{-2})\ne E(S^{-1})^2$ on positive pencils).

## Central Obstruction and Key Open Points

Removing strict Hilbert–Schmidt covariance positivity from the raw $U/V$ minimax of [Yin_C_F0125](../claims/Yin_C_F0125_v1.md#negative-hs-minimax-obstruction) is false by an explicit Pauli-matrix covariance and off-diagonal drift counterexample, and positive-pencil supersolution inequalities cannot cross spectral edges into the indefinite bulk without branch selection.
All second-milestone deliverables under [Yin_T_F0008_v1](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) are complete, with exact optimizer comparisons recorded in [Yin_L_F0033](../ledger/Yin_L_F0033_v1.md#comparison-of-formulas-and-proof-inputs).

## Next Discriminating Step and Decision Conditions

No further step remains for this completed route.
Reopen only if a defect is found in one of the scoped selfadjoint regimes or the signed-Schur indefinite connection.

## Evidence Pointers

- Scoped selfadjoint variational formulas and Pauli minimax counterexample: [Yin_C_F0119](../claims/Yin_C_F0119_v1.md#basic-checks-and-simpler-cases), [Yin_C_F0121](../claims/Yin_C_F0121_v1.md#yin_c_f0121), [Yin_C_F0122](../claims/Yin_C_F0122_v1.md#isotropic-covariance-minimax), and [Yin_C_F0125](../claims/Yin_C_F0125_v1.md#yin_c_f0125) ([Yin_R_F0125](../audits/reviews/Yin_R_F0125_v1.md)).
- Indefinite/general signed-Schur completion, attainment, and formula comparison: [Yin_C_F0124](../claims/Yin_C_F0124_v1.md#yin_c_f0124), [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) ([Yin_R_F0128](../audits/reviews/Yin_R_F0128_v1.md#general-signed-schur-finding), [Yin_R_F0174](../audits/reviews/Yin_R_F0174_v1.md#determinant-presentation-finding)), [Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127) ([Yin_R_F0180](../audits/reviews/Yin_R_F0180_v1.md#current-affine-attainment)), [Yin_L_F0033](../ledger/Yin_L_F0033_v1.md#comparison-of-formulas-and-proof-inputs), and [Yin_R_F0126](../audits/reviews/Yin_R_F0126_v1.md).
