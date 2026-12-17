---
author: Yin
---
# Finite witness compression and real algebraic Gaussian tubes

## Task associations

| Task | Scope |
| --- | --- |
| [F0012 contract](../tasks/Yin_T_F0012_v1.md#contract) | All fixed scalar polynomials in independent normalized GUE matrices, including nonnormal evaluations. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed general monic-pencil singular-value floor and Brown-measure convergence route resolving Yin_T_F0012_v1 via Yin_C_F0186_v1 (and affine extension Yin_C_F0186_v2). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0028](Yin_S_F0028.md#route) | Emerged from the unrestricted-minor obstruction on chi_R=0 pencils by replacing conditional Schur anti-concentration with real algebraic tube geometry in Hermitian GUE input space, superseding Yin_S_F0027–Yin_S_F0029. |

## Breakthrough Target and Mechanism

For any fixed-size monic pencil $T_N=I_m\otimes I_N+\sum_{j=1}^d R_j\otimes H_j^{(N)}$ in independent normalized GUE matrices, any near-kernel vector has $m$ physical components whose span together with its $H_1,\dots,H_d$-images has dimension bounded solely in terms of $(m,d)$, independently of $N$.
In [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#argument), applying a Łojasiewicz real algebraic distance inequality on this bounded-dimensional compressed subspace constructs Hermitian block repairs of Hilbert–Schmidt size $O(\varepsilon^\alpha)$ ($\alpha>0$ independent of $N$) reaching the degree-$\le 2mN$ singular locus in $\mathbb R^{dN^2}$, and combining a degree-controlled uniform-ball polynomial tube bound with the exact radial Gaussian ball mixture yields $\mathbb P\{s_{\min}(T_N)<\varepsilon\}\lesssim N^{5/2}\varepsilon^\alpha\exp(CN^{5/2}\varepsilon^\alpha)+e^{-cN^2}$ on bounded-norm events—establishing a polynomial singular-value floor and weak Brown-measure convergence in probability for every fixed scalar GUE polynomial without irreducibility or $\chi_R>0$ ([Yin_C_F0186_v2](../claims/Yin_C_F0186_v2.md#statement) extends the determinant limit to arbitrary singular constant drifts).

## Central Obstruction and Key Open Points

Free variational determinant formulas alone give no finite-$N$ GUE lower singular-value tail ([Yin_L_F0060](../ledger/Yin_L_F0060_v1.md#comparison)), and the Łojasiewicz exponent $\alpha>0$ can be very small and neither yields optimal quantitative rates nor extends directly to discrete/atomic Wigner product measures ([Yin_L_F0061](../ledger/Yin_L_F0061_v1.md#atomic-tube-obstruction)).
All probability-convergence obligations of [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#decision-full-polynomial-proof) are complete; full-sequence almost-sure and mean GUE upgrades were subsequently completed in [Yin_S_F0031](Yin_S_F0031.md#route), and finite-variance Wigner extensions in [Yin_S_F0032](Yin_S_F0032.md#route) and [Yin_S_F0035](Yin_S_F0035.md#route).

## Next Discriminating Step and Decision Conditions

No further proof obligation remains on this completed route.
Reopen only upon a concrete challenge to [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#current-assessment) or [Yin_C_F0186_v2](../claims/Yin_C_F0186_v2.md#statement).

## Evidence Pointers

- All-polynomial GUE probability convergence and affine extension: [Yin_C_F0186_v1](../claims/Yin_C_F0186_v1.md#current-assessment), [Yin_C_F0186_v2](../claims/Yin_C_F0186_v2.md#statement), [Yin_R_F0188](../audits/reviews/Yin_R_F0188_v1.md#geometry-finding), [Yin_R_F0190](../audits/reviews/Yin_R_F0190_v1.md#whole-chain-finding), [Yin_R_F0190 v2](../audits/reviews/Yin_R_F0190_v2.md#independent-affine-proof), and [Yin_T_F0012_v1](../tasks/Yin_T_F0012_v1.md#decision-full-polynomial-proof).
- Minor-conditioning and free-variational comparisons: [Yin_L_F0059](../ledger/Yin_L_F0059_v1.md#schur-findings), [Yin_L_F0060](../ledger/Yin_L_F0060_v1.md#comparison), and [Yin_C_F0186_v3](../claims/Yin_C_F0186_v3.md#statement).
