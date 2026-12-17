---
author: Yin
---
# Conditional Gaussian anti-concentration after diagonalizing one GUE input

## Task associations

| Task | Scope |
| --- | --- |
| [F0012 contract](../tasks/Yin_T_F0012_v1.md#contract) | A concrete nonnormal subclass of the unperturbed GUE problem; success is partial progress, not completion of the all-polynomial contract. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded by the completed all-polynomial geometric-tube route Yin_S_F0030 (Yin_C_F0186_v1); direct conditional GUE calculation retained as development evidence. |

## Breakthrough Target and Mechanism

Targeting the nonnormal linear-in-$y$ subclass $P(x,y)=q(x)+\sum_r f_r(x)y g_r(x)$ (such as $xy+2yx$) in two independent normalized GUE matrices under [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#contract) when the top homogeneous part $K_m$ of $K(u,v)=\sum_r f_r(u)g_r(v)$ satisfies $K_m(1,1)\ne 0$, this route conditions on $H_1$ and conjugates into its eigenbasis so $P(H_1,H_2)-zI$ remains jointly Gaussian in $H_2$.
Applying `Nie22` Theorem 1.6 directly to that dense conditional Gaussian matrix rather than a sparse linearization ([Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#conditional-gaussian)) yields a candidate polynomial least-singular-value floor feeding the common logarithmic-potential bridge ([Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#common-bridge)).

## Central Obstruction and Key Open Points

Diagonalizing one GUE input neither covers kernels with vanishing diagonal weights (such as the commutator $K(u,v)=u-v$) nor supports degree induction, because eliminating one variable leaves repeated nonlinear occurrences of the remaining GUE matrices and destroys joint Gaussianity ([Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#covariance-boundary)).
The unrestricted all-polynomial convergence deliverable of [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#contract) was subsequently established by [Yin_S_F0030](Yin_S_F0030.md#route) ([Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement)) without adopting this route's unreviewed quantitative exponents.

## Next Discriminating Step and Decision Conditions

Keep this subclass route superseded by [Yin_S_F0030](Yin_S_F0030.md#route) and [Yin_S_F0031](Yin_S_F0031.md#route).
Revisit conditional eigenbasis Gaussian anti-concentration only if a future Task explicitly seeks sharp quantitative singular-value exponents on the linear-in-$H_2$ GUE subclass.

## Evidence Pointers

- Conditional Gaussian calculation, covariance boundary, and logarithmic bridge: [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#conditional-gaussian), [Yin_L_F0058](../ledger/Yin_L_F0058_v1.md#common-bridge), and [Yin_L_F0058 v2](../ledger/Yin_L_F0058_v2.md#covariance-boundary).
- Superseding all-polynomial GUE proof: [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#statement) and [Yin_S_F0030](Yin_S_F0030.md#route).
