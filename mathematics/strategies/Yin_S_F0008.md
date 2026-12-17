---
author: Yin
---
# q-Gaussian Rational Boundedness

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0006_v1](../tasks/Yin_T_F0006_v1.md#yin_t_f0006) | Separate multivariable rational L2 boundedness and bounded scalar reconstruction targets for canonical q-Gaussian tuples (-1<q<1, d>=2); all-q bounded normalized duals and one-variable marginals already proved. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary model route under Yin_T_F0006_v1 (Q5/Q6), exploiting q-specific D-invariant minimal-pencil state spaces and signed-charge dual orbits after Yin_C_F0103 excluded raw-Wick recognizability. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0007](Yin_S_F0007.md#route) | Focused q-Gaussian branch split from the structural regularity programme under Yin_T_F0001_v1#authorized-regularity-follow-up and assigned to Yin_T_F0006_v1. |

<a id="s_f0008"></a>
## Breakthrough Target and Mechanism

For canonical selfadjoint $q$-Gaussian tuples $X=(X_1,\dots,X_d)$ ($-1<q<1$, $d<\infty$, $M=W^*(X)$) with embedded free field $F_X=\operatorname{Div}_{U(M)}\mathbb C\langle X\rangle$, this route investigates separately $F_X\cap L^2(M,\tau)\subseteq M$ (`Q5`) and $F_X\cap M=\operatorname{Div}_M\mathbb C\langle X\rangle$ (`Q6`).
Bounded normalized duals $D_1,\dots,D_d$ hold for all $-1<q<1$ and finite $d$ via degree-weighted crossing-series summability ([Yin_C_F0023](../claims/Yin_C_F0023_v1.md#yin_c_f0023), [MS23](../audits/literature/MS23/readme.md#ms23-q-gaussian-dual-source-audit), [Dab10-U002](../audits/literature/Dab10/Yin_U002.md#dab10-u002)), both scalar targets hold on every nonzero real linear marginal by square-root endpoint density ([Yin_C_F0020](../claims/Yin_C_F0020_v1.md#yin_c_f0020)), and recognizable $L^2$ coefficient series satisfy exponential $q$-state energy decay and bounded holomorphic $q$-circular reconstruction ([Yin_C_F0101](../claims/Yin_C_F0101_v1.md#yin_c_f0101), [Yin_C_F0015](../claims/Yin_C_F0015_v1.md#yin_c_f0015)).
For arbitrary rational outputs $f\in F_X\cap L^2(M,\tau)$, [Yin_C_F0107](../claims/Yin_C_F0107_v1.md#yin_c_f0107) and [Yin_C_F0108](../claims/Yin_C_F0108_v1.md#yin_c_f0108) place the entire minimal affine inverse in $L^2(M,\tau)$ and prove that its row spans form finite-dimensional actual-$D$ invariant subspaces, while [Yin_C_F0109](../claims/Yin_C_F0109_v1.md#yin_c_f0109) and [Yin_C_F0111](../claims/Yin_C_F0111_v1.md#yin_c_f0111) construct an explicit small-$q$ joint inverse on the vacuum complement and force finite-charge positive rational $L^2$ states under the certified small-$q$ joint-kernel threshold $Lr^2<\kappa$ to be polynomials.

## Central Obstruction and Key Open Points

[Yin_C_F0103](../claims/Yin_C_F0103_v1.md#yin_c_f0103) ([Yin_R_F0113](../audits/reviews/Yin_R_F0113_v1.md#original-f0058-account)) proves that even a bounded one-variable $q$-Gaussian scalar resolvent fails to have recognizable raw Wick coefficients whenever $q\ne 0$, permanently retiring the universal rational-to-recognizable-Wick implication, while trace obstructions exclude any bounded semicircular polynomial-substitution transfer for $q\ne 0$, $d\ge 2$ ([Yin_C_F0108](../claims/Yin_C_F0108_v1.md#yin_c_f0108)).
Crucially, finite $D$-invariance of minimal inverse-pencil row spans cannot yield $M$-boundedness without $q$-specific dual structure: in the non-$q$ $\mathrm{Beta}(4,4)$ model ([Yin_C_F0016](../claims/Yin_C_F0016_v1.md#part-b-a-bounded-lipschitz-conjugate-still-permits-an-l2-pole)), the generator $h$ has a bounded normalized dual ($D1=0$) and bounded conjugate ($D^*P\subseteq M$) meeting [Yin_C_F0107](../claims/Yin_C_F0107_v1.md#yin_c_f0107), yet $f=h^{-1}\in L^2(M,\tau)\setminus M$ satisfies $Df=-\tau(f)f=-\frac{7}{3}f$ and spans a one-dimensional $D$-invariant subspace outside $M\Omega$.
On the signed-kernel holomorphic route, simple degree-two common-kernel and automatic adjoint-vacuum cyclicity principles fail for $q\ne 0$ ([Yin_C_F0118](../claims/Yin_C_F0118_v1.md#statement), [Yin_C_F0109](../claims/Yin_C_F0109_v1.md#yin_c_f0109)), leaving signed negative-adjoint-range totality and infinite-charge rational state decay open.

## Next Discriminating Step and Decision Conditions

Test $q$-specific particle-decay or spectral-exclusion estimates on finite $D$-invariant affine inverse-pencil row spans ([Yin_C_F0108](../claims/Yin_C_F0108_v1.md#yin_c_f0108)), starting at $d=2,q=\tfrac12$ via the exact $q$-Wick insertion/crossing recurrence rather than raw-Wick Hankel rank, and in parallel test infinite-charge tail decay or signed negative-adjoint-range density for [Yin_C_F0111](../claims/Yin_C_F0111_v1.md#yin_c_f0111) at small $|q|$.
For `Q6` ($F_X\cap M=\operatorname{Div}_M\mathbb C\langle X\rangle$), maintain a separate scalar-elimination obligation beyond operator-norm convergence.
Continue when an estimate exploits the explicit $q$-crossing kernel of $D_i$ to exclude $L^2\setminus M$ eigenstates; pause any subbranch that relies only on bounded normalized duals plus Lipschitz conjugates without $q$-specific kernel structure.

## Evidence Pointers

- All-$q$ bounded duals, scalar marginals, and MS23 crossing audit: [Yin_C_F0020](../claims/Yin_C_F0020_v1.md#yin_c_f0020), [Yin_C_F0022](../claims/Yin_C_F0022_v1.md#yin_c_f0022), [Yin_C_F0023](../claims/Yin_C_F0023_v1.md#yin_c_f0023), [Dab10-U002](../audits/literature/Dab10/Yin_U002.md#dab10-u002), [MS23](../audits/literature/MS23/readme.md#ms23-q-gaussian-dual-source-audit), and [Yin_T_F0001_v1](../tasks/Yin_T_F0001_v1.md#authorized-regularity-follow-up).
- Recognizable $q$-state energy decay versus raw-Wick non-recognizability: [Yin_C_F0015](../claims/Yin_C_F0015_v1.md#yin_c_f0015), [Yin_C_F0101](../claims/Yin_C_F0101_v1.md#yin_c_f0101), [Yin_C_F0103](../claims/Yin_C_F0103_v1.md#yin_c_f0103), and [Yin_R_F0113](../audits/reviews/Yin_R_F0113_v1.md#original-f0058-account).
- Finite $D$-invariant $L^2$ pencil states, $\mathrm{Beta}(4,4)$ scope check, and small-$q$ signed-charge orbits: [Yin_C_F0016](../claims/Yin_C_F0016_v1.md#part-b-a-bounded-lipschitz-conjugate-still-permits-an-l2-pole), [Yin_C_F0107](../claims/Yin_C_F0107_v1.md#yin_c_f0107), [Yin_C_F0108](../claims/Yin_C_F0108_v1.md#yin_c_f0108), [Yin_C_F0109](../claims/Yin_C_F0109_v1.md#yin_c_f0109), [Yin_C_F0111](../claims/Yin_C_F0111_v1.md#yin_c_f0111), and [Yin_C_F0118](../claims/Yin_C_F0118_v1.md#statement).
