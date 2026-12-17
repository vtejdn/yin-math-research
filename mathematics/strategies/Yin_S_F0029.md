---
author: Yin
---
# Planar logarithmic defects through structured GUE smoothing

## Task associations

| Task | Scope |
| --- | --- |
| [F0012 contract](../tasks/Yin_T_F0012_v1.md#contract) | An alternative full-class sufficient condition based on planar logarithmic tails rather than a pointwise minimum singular value. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded by completed route Yin_S_F0030 (Yin_C_F0186_v1); structured Ornstein-Uhlenbeck GUE refresh overlap estimates remain unproved and unnecessary for Yin_T_F0012_v1. |

## Breakthrough Target and Mechanism

Instead of bounding pointwise least singular values $s_{\min}(P(H)-zI)$, this route targeted vanishing planar logarithmic defects $\lim_{\varepsilon\downarrow 0}\limsup_{N\rightarrow\infty}\mathbb P\{\int_K\int_0^\varepsilon F_N^z(t)\,\frac{\mathrm dt}{t}\,\mathrm d^2z>\delta\}=0$ ([Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#averaged-route)), testing whether distribution-preserving Ornstein–Uhlenbeck GUE input refreshes $H_j(t)=e^{-t/2}H_j+\sqrt{1-e^{-t}}H_j'$ yield polynomial eigenvector condition numbers ($\le N^{C_P}$) analogous to `BKMS21`'s additive Ginibre overlap bounds.

## Central Obstruction and Key Open Points

Output noise induced by refreshing the GUE inputs of a nonlinear polynomial $P(H)$ is structured and state-dependent rather than independent additive Ginibre noise, lacking any proved eigenvector-overlap or pseudospectral-area nondegeneracy bound, while nilpotent-shift examples refute removing external output noise by vanishing norm or planar integration alone ([Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#failed-shortcuts)).
[Yin_S_F0030](Yin_S_F0030.md#route) ([Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement)) discharged [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#contract) directly via pointwise algebraic-tube singular-value floors without eigenvector-overlap bounds.

## Next Discriminating Step and Decision Conditions

Keep this route superseded by [Yin_S_F0030](Yin_S_F0030.md#route) and [Yin_S_F0031](Yin_S_F0031.md#route).
Reopen only under a separate future Task specifically targeting eigenvector Chalker–Mehlig overlaps of nonnormal GUE polynomials.

## Evidence Pointers

- Planar defect bridge and nilpotent-shift shortcut obstructions: [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#averaged-route), [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#failed-shortcuts), and [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#source-boundary).
- Superseding GUE Brown-measure proof: [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement) and [Yin_S_F0030](Yin_S_F0030.md#route).
