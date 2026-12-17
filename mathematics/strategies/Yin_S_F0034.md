---
author: Yin
---
# Negative inertia and the remaining determinant at a nonreal shift

## Task associations

| Task | Scope |
| --- | --- |
| [Finite-variance Brown convergence](../tasks/Yin_T_F0012_v3.md#contract) | Count exactly real eigenvalues of a polynomial with a free positive symmetrizer. |
| [Matrix pencil determinants](../tasks/Yin_T_F0013_v1.md#contract) | Transfer the ordinary scalar logarithm to the associated affine pencil at the same prescribed shift. |
| [Scalar polynomial determinants](../tasks/Yin_T_F0014_v1.md#contract) | Determine the logarithmic contribution of the exceptional nonreal roots. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded for the prescribed-shift determinant targets by Yin_S_F0032 (Yin_C_F0385_v15) after Yin_C_F0373_v24 closed the critical heavy-tail product (2+X)(XY+YX+ZYZ) at every complex shift; exact finite real-root counts remain scoped to free-symmetrizer models. |

<a id="real-roots-of-an-indefinite-finite-model"></a>
<a id="the-remaining-probability-question"></a>
<a id="atomic-input-at-the-positivity-threshold"></a>
## Breakthrough Target and Mechanism

For polynomials satisfying $PG=GP^*$ with a Hermitian free-positive symmetrizer $G=G^*$ (such as $P_N=A_NB_N$ with $A_N=2I+X_N$ and $B_N=X_NY_N+Y_NX_N+Z_NY_NZ_N$, where $2+s_x\ge 0$ touches $0$), endpoint Sylvester inertia bounds the total count of nonreal eigenvalues of $P_N$ by $2n_-(G_N)+\dim\ker G_N=o(N)$ almost surely ([Yin_C_F0358_v1](../claims/Yin_C_F0358_v1.md#argument), [Yin_C_F0358_v2](../claims/Yin_C_F0358_v2.md#argument)).
Compressing the Cayley unitary $(C_N+\mathrm iI)(C_N-\mathrm iI)^{-1}$ ($C_N=|A_N|^{1/2}B_N|A_N|^{1/2}$) to the $o(N)$-dimensional negative spectral subspace $\operatorname{ran}1_{(-\infty,0)}(A_N)$ isolates the entire prescribed-shift determinant discrepancy at $z=\mathrm i$ ([Yin_C_F0358_v3](../claims/Yin_C_F0358_v3.md#argument)), and resonant-band deletion, polylogarithmic shell reduction ($C\log^{20}(N+3)$), and six-channel sign matching resolved the critical power-law atomic threshold ($\Pr(|\xi|>t)\asymp t^{-3}$) across all nonreal and real complex shifts ([Yin_C_F0373_v20](../claims/Yin_C_F0373_v20.md#decision-true-imaginary-reviewed)–[Yin_C_F0373_v24](../claims/Yin_C_F0373_v24.md#decision-all-real-reviewed), [Yin_C_F0380_v1](../claims/Yin_C_F0380_v1.md#decision-pulse-certificate-reviewed)).

## Central Obstruction and Key Open Points

Rank-$o(N)$ negative inertia alone does not prevent macroscopic logarithmic loss at $z=\mathrm i$ (a deterministic rank-one negative block already places exact eigenvalues at $\pm\mathrm i$ while heavy-tailed two-moment $X_N$ makes $\|X_N\|$ and $\operatorname{Tr}(2I+X_N)_-$ diverge), and the symmetrizer mechanism applies only when $P$ admits a free-positive factor or symmetrizer rather than two-dimensional bulk Brown support.
Because [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar) in [Yin_S_F0032](Yin_S_F0032.md#route) subsequently established the general prescribed-shift determinant upper-limit equality without requiring a positive free symmetrizer, this route is superseded for `F0012`–`F0014`.

## Next Discriminating Step and Decision Conditions

Keep this route superseded by [Yin_S_F0032](Yin_S_F0032.md#route) (and [Yin_S_F0039](Yin_S_F0039.md#route) for triangular arrays).
Reuse the endpoint-inertia nonreal root bound $2n_-(G_N)+\dim\ker G_N$ ([Yin_C_F0358_v2](../claims/Yin_C_F0358_v2.md#argument)) only if a future Task specifically studies real-eigenvalue counts of indefinite $G$-selfadjoint random-matrix products.

## Evidence Pointers

- Indefinite-symmetrizer nonreal root bounds and Cayley negative-subspace reduction: [Yin_C_F0186_v25](../claims/Yin_C_F0186_v25.md#statement), [Yin_C_F0190_v1](../claims/Yin_C_F0190_v1.md#coupling-criterion), [Yin_C_F0358_v1](../claims/Yin_C_F0358_v1.md#argument)–[Yin_C_F0358_v5](../claims/Yin_C_F0358_v5.md#statement), [Yin_C_F0360_v1](../claims/Yin_C_F0360_v1.md#statement)–[Yin_C_F0361_v1](../claims/Yin_C_F0361_v1.md#statement), and [Yin_C_F0365_v1](../claims/Yin_C_F0365_v1.md#dilation)–[Yin_C_F0365_v3](../claims/Yin_C_F0365_v3.md#decision-entry-law-arc-reviewed).
- Critical heavy-tail product resolution across all complex shifts and superseding general determinant theorem: [Yin_C_F0373_v1](../claims/Yin_C_F0373_v1.md#decision-original-sign-reviewed)–[Yin_C_F0373_v24](../claims/Yin_C_F0373_v24.md#decision-all-real-reviewed), [Yin_C_F0380_v1](../claims/Yin_C_F0380_v1.md#decision-pulse-certificate-reviewed), [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar), and [Yin_D_F0047](../drafts/Yin_D_F0047.md#growing-cluster-loss).
