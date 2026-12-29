---
author: Yin
---
# A Variational Formula for a Signed Schur Pencil

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0008_v1](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) | Yin_C_F0126 resolves the structured indefinite Schur extremum for every complex pencil; Yin_C_F0127 gives exact unique attainment and spectrum |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed signed-Schur variational route establishing the independent unrestricted complex-coefficient formula Yin_C_F0126 and exact attainment criterion Yin_C_F0127. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0021](Yin_S_F0021.md#route) | Absorbs the unrestricted general-formula target by replacing raw U/V real-imaginary variables with signed Schur variables and positive Stein branch selection. |

<a id="s_f0022"></a>
## Breakthrough Target and Mechanism

Factoring every regularized affine determinant $\Delta_\varepsilon(S)$ as the determinant of the $2m\times 2m$ signed Schur selfadjoint pencil $\bigl(\begin{smallmatrix}\varepsilon^2 I & S \\ S^* & -I\end{smallmatrix}\bigr)$ ([Yin_L_F0033](../ledger/Yin_L_F0033_v1.md#signed-schur-linearization)), this route sought an independent ordered matrix variational principle valid for arbitrary complex affine semicircular coefficients without Hilbert–Schmidt covariance positivity.
In [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126), maximizing over a free complex off-diagonal block variable inside an outer minimization over positive Schur blocks yields a positive Stein equation forcing every critical point onto the physical Dyson signs, and rescaling removes $\varepsilon\downarrow 0$ to produce a direct infimum over positive definite $m\times m$ matrices whose zero-mean specialization recovers full `MS24` capacity (simultaneously fulfilling [Yin_S_F0024](Yin_S_F0024.md#route)).
[Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127) further proves that a finite critical point, infimum attainment, and bounded invertibility of $S$ are equivalent, with a unique minimizer off $\sigma(S)$.

## Central Obstruction and Key Open Points

Because the signed Schur pencil has indefinite $(+m,-m)$ inertia, positive-pencil supersolution inequalities ([Yin_C_F0121](../claims/Yin_C_F0121_v1.md#yin_c_f0121)) do not apply unchanged, and raw $U/V$ minimax fails without Hilbert–Schmidt positivity ([Yin_C_F0125](../claims/Yin_C_F0125_v1.md#negative-hs-minimax-obstruction)).
Both obstacles are fully overcome in [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) and [Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127).
For selfadjoint coefficients, [E8](../claims/Yin_C_E0008_v1.md#two-orders-and-the-global-assertion) derives the signed-Schur objective and the Hilbert–Schmidt objective of [Yin_C_F0124](../claims/Yin_C_F0124_v1.md#yin_c_f0124) from a single action, as required by [F0018](../tasks/Yin_T_F0018_v2.md#decision-reviewed-common-parent).

## Next Discriminating Step and Decision Conditions

No proof obligation remains on this completed route.
Reopen only upon a concrete challenge to [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) or [Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127).

## Evidence Pointers

- Signed-Schur general variational theorem and attainment criterion: [Yin_C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126) ([Yin_R_F0128](../audits/reviews/Yin_R_F0128_v1.md#general-signed-schur-finding), [Yin_R_F0174](../audits/reviews/Yin_R_F0174_v1.md#determinant-presentation-finding)) and [Yin_C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127) ([Yin_R_F0180](../audits/reviews/Yin_R_F0180_v1.md#current-affine-attainment)).
- Circular precursor and signed-Schur synthesis: [Yin_L_F0032](../ledger/Yin_L_F0032_v1.md), [Yin_L_F0033](../ledger/Yin_L_F0033_v1.md#signed-schur-linearization), and [Yin_R_F0126](../audits/reviews/Yin_R_F0126_v1.md).
