---
author: Yin
---
# Normalized Schur-complement anti-concentration for GUE linearizations

## Task associations

| Task | Scope |
| --- | --- |
| [F0012 contract](../tasks/Yin_T_F0012_v1.md#contract) | The full fixed-degree scalar-polynomial class through a least-singular-value estimate for its GUE linearizations. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded by completed route Yin_S_F0030 (Yin_C_F0186_v1), which establishes the general monic GUE-pencil floor via finite-dimensional real algebraic geometric repair rather than conditional Schur anti-concentration. |

## Breakthrough Target and Mechanism

Using the exact word-chain linearization ([Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#exact-linearization)) to transfer any fixed scalar polynomial $P(H)-zI$ in independent GUE matrices to a monic $m\times m$ matrix pencil $T_N=I_m\otimes I_N+\sum_j R_j\otimes H_j^{(N)}$ ([Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#monic-target)), this route deleted a physical block row and column $T_N=\bigl(\begin{smallmatrix}D&B\\C&Q\end{smallmatrix}\bigr)$ and sought a subexponential lower-tail bound on the normalized block-distance matrix $F=(I+BQ^{-1}Q^{-*}B^*)^{-1/2}(D-BQ^{-1}C)$ conditional on the minor $Q$ ([Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#schur-route)).

## Central Obstruction and Key Open Points

Unlike i.i.d. non-Hermitian `Han26` columns, GUE symmetry makes $D-BQ^{-1}C$ a quadratic Gaussian polynomial in the exposed border conditional on $Q$, where irreducibility of $(R_1,\dots,R_d)$ fails to imply `Nie22`'s bilinear nondegeneracy whenever the finite-dimensional covariance invariant vanishes ($\chi_R=0$, [Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#covariance-boundary)).
On irreducible $\chi_R=0$ three-cycle pencils, conditional estimates uniform over arbitrary bounded invertible minors $Q$ are false ([Yin_L_F0059](../ledger/Yin_L_F0059_v1.md#schur-findings)), motivating the shift to actual Hermitian singular-locus tube geometry in [Yin_S_F0030](Yin_S_F0030.md#route) ([Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement)), which resolves [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#decision-full-polynomial-proof) without needing a universal conditional Schur bound.

## Next Discriminating Step and Decision Conditions

Keep this route superseded by [Yin_S_F0030](Yin_S_F0030.md#route).
Revisit conditional normalized Schur anti-concentration on actual GUE minors only if a future Task seeks sharper polynomial singular-value exponents beyond [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement)'s algebraic-repair rate.

## Evidence Pointers

- Exact GUE word-chain linearization, $\chi_R=0$ covariance boundary, and unrestricted-minor Schur counterexample: [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#schur-route), [Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#exact-linearization), [Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#covariance-boundary), and [Yin_L_F0059](../ledger/Yin_L_F0059_v1.md#schur-findings).
- Superseding real algebraic tube proof: [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement) and [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#decision-full-polynomial-proof).
