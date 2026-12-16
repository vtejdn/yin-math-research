---
author: Yin
---

# Free unitary liberation flows, free-Itô resolvent drift, and cross-corner comultiplication variational bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Establish microstate-free and order-free lower bounds and determinant-class criteria for omitted-zero logarithmic group-ring determinants by controlling the exact $M_k(\mathbb C)$-partial-trace free-Itô resolvent drift (C637) along left-multiplicative free unitary Brownian liberation paths from $F_r$ to $G$. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Probe near-zero singular-value accumulation and rank-one right-commutator kernel defects on arbitrary torsion-free groups without finite-dimensional approximations or group orderings via free-Itô partial-trace resolvents and cross-corner two-sided pencil resolvents coupled to group comultiplication. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Apply microstate-free liberation drift and comultiplication resolvent bounds to finitely presented torsion-free groups admitting no nontrivial finite-dimensional linear representations and to the universal finitely presented torsion-free group $U$. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Third-priority unconditional operator-analytic counterbalance for A0006, A0001, and A0004 (complementing the conditional determinant-class descent of S44 and C737); execute positive-time circle Hilbert-transform integration by parts (Voi99-U004) for $t \ge t_0 > 0$ and short-time arithmetic boundary calibration on the proved five-term $M_k(\mathbb C)$ partial-trace free-Itô drift (C637). |

## Current question and mechanism

Existing positive lower-bound mechanisms for \(\mathcal P_G(B)\) rely either on finite-dimensional permutation or CM-field \(S\)-unitary microstates ([ES05-U001](../audits/literature/ES05/Yin_U001.md#es05-u001), [C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds), [Yin_S_A0034](Yin_S_A0034.md#route)) or on group and quotient bi-orderings ([C551](../claims/Yin_C_A0551_v1.md#statement), [Yin_S_A0031](Yin_S_A0031.md#route)), leaving finitely presented non-sofic, potentially non-hyperlinear, non-orderable test groups ([C561](../claims/Yin_C_A0561_v1.md#statement)) inaccessible from the positive side.

1. **Degree-one integral companion linearization and exact five-term \(M_k(\mathbb C)\)-partial-trace free-Itô drift ([C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift)).**
   By [C637](../claims/Yin_C_A0637_v1.md#positive-generator-degree-one-integral-companion-linearization) displays (1)–(4), every square integral word matrix \(B_0\in M_{k_0}(\mathbb ZF_r)\) reduces to a positive-generator degree-one affine integral pencil \(B=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb ZF_r)\) (\(k\le k_0+2L(B_0)\|B_0\|_{\ell^1}\)) preserving \(\nu_G\) identically and shifting \(\mathcal P_G\) by at most an explicit group-independent constant.
   Replacing the linear-phase arc path of [C635](../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) by freely independent unitary multiplicative free Brownian motions \(U_1(t),\ldots,U_r(t)\) ([Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion)) with \(\widetilde g_i(t)=U_i(t)\lambda_G(g_i)\), \(D_\varepsilon(t)=(B(t)^*B(t)+\varepsilon^2 I_k)^{-1}\), \(D_{*,\varepsilon}(t)=(B(t)B(t)^*+\varepsilon^2 I_k)^{-1}\), and \(E_k=\operatorname{id}_{M_k}\otimes\tau:M_k(\mathcal M)\rightarrow M_k(\mathbb C)\), [C637](../claims/Yin_C_A0637_v1.md#exact-partial-trace-free-itô-resolvent-drift-along-free-unitary-brownian-liberation) display (7) proves that \(\Psi_\varepsilon(t)=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log(B(t)^*B(t)+\varepsilon^2 I_k)\in C^1([0,\infty))\) satisfies
   \[
    \begin{aligned}
     \Psi_\varepsilon'(t)
      &=-\frac{k}{2}+\frac{\varepsilon^2}{2}\operatorname{Tr}_k\Bigl(E_k\bigl(D_\varepsilon(t)\bigr)\Bigr)
        +\frac{1}{2}\operatorname{Re}\operatorname{Tr}_k\Bigl(E_k\bigl(D_\varepsilon(t)B(t)^*\bigr)A_0\Bigr)\\
      &\quad+\frac{\varepsilon^2}{2}\sum_{i=1}^r\operatorname{Tr}_k\Bigl(A_i^* E_k\bigl(D_{*,\varepsilon}(t)\bigr)A_i\,E_k\bigl(D_\varepsilon(t)\bigr)\Bigr)
        +\frac{1}{2}\sum_{i=1}^r\operatorname{Re}\operatorname{Tr}_k\!\left(\Bigl[E_k\bigl((I_k\otimes\widetilde g_i(t))B(t)^*D_{*,\varepsilon}(t)\bigr)A_i\Bigr]^2\right),
    \end{aligned}
   \]
   converges as \(t\rightarrow\infty\) to \(\Psi_{\varepsilon,\infty}\ge\nu_{F_r}(B)\log\varepsilon+\mathcal P_{F_r}(B)\) with \(\mathcal P_{F_r}(B)\ge 0\) ([C551](../claims/Yin_C_A0551_v1.md#statement)), and reduces \(\mathcal P_G(\lambda_G(B(G)))>-\infty\) (whenever \(\nu_G(B(G))=\nu_{F_r}(B)\)) equivalently to \(\sup_{\varepsilon\in(0,1]}\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt<\infty\).
2. **Cross-corner two-sided pencil resolvents and group comultiplication ([L109](../ledger/Yin_L_A0109_v1.md#cross-corner-two-sided-linear-pencil-resolvents-and-group-comultiplication)).**
   The selfadjoint doubling \(\mathcal H(B)=\left(\begin{smallmatrix}0&\lambda_G(B)\\ \lambda_G(B)^*&0\end{smallmatrix}\right)\in M_{2k}(\mathcal N(G))\) couples \(\Psi_1(0)-\Psi_\varepsilon(0)\) directly to the canonical group comultiplication \(\Delta_G(\lambda_G(g))=\lambda_G(g)\otimes\lambda_G(g)\) ([L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers)) and the cross-corner rationality defect ([C157 v2](../claims/Yin_C_A0157_v2.md#statement), [C574](../claims/Yin_C_A0574_v1.md#statement)).

## Inputs and obstruction

Verified project inputs are [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift), [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation), [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series), [C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders), [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), and [Voi99-U004](../audits/literature/Voi99/Yin_U004.md#unitary-sign-check).
Two concrete obstructions constrain any \(\varepsilon\)-uniform upper bound on \(\int_0^\infty\Psi_\varepsilon'(t)\,dt\):

- First, by [C634](../claims/Yin_C_A0634_v1.md#statement) and [C635](../claims/Yin_C_A0635_v1.md#statement), the integral of \(\Psi_\varepsilon'(t)\) genuinely diverges to \(+\infty\) as \(\varepsilon\downarrow 0^+\) for Baire-comeager transcendental pencils \(A+\lambda B\in M_2(\mathbb CH)\) on \(H=(C_2^3)\wr\mathbb Z\), so no purely operator-norm inequality on the indefinite third and fifth terms of [C637](../claims/Yin_C_A0637_v1.md#statement) display (7) can hold uniformly down to \(t=0\) for arbitrary complex coefficients; indeed, Fack--Kosaki generalized singular-number Lipschitz perturbation \(|\mu_s(|B(t_0)|)-\mu_s(|B(0)|)|\le\|B(t_0)-B(0)\|=O(\sqrt{t_0})\) holds identically for transcendental and integral coefficients alike, so arithmetic integrality \(A_0,A_1,\ldots,A_r\in M_k(\mathbb Z)\) must enter the short-time boundary layer \(t\in[0,t_0(\varepsilon)]\) via non-perturbative \(t=0\) lattice, subharmonic, or variational duality bounds coordinated in [Yin_S_A0049](Yin_S_A0049.md#route).
- Second, canceling the \(\log\varepsilon\) kernel term in [C637](../claims/Yin_C_A0637_v1.md#statement) display (9) without external full-matrix localization requires \(\nu_G(\lambda_G(B(G)))\ge\nu_{F_r}(\lambda_{F_r}(B))\); verifying \(\rho_{\mathbb CF_r}(B)=\operatorname{rk}_{F_r}(B)\) locally (or restricting first to templates injective over \(F_r\)) is required before applying (10) to arbitrary injective templates on \(G\).

## Next step and decision conditions

1. **Positive-time circle Hilbert-transform integration by parts on \([t_0,\infty)\).**
   For \(t>0\), \(\nu_t\) has bounded smooth density \(p_t\) on \(\mathbb T\) with \(F(U_i(t))=\frac{1}{3}(\int_{\mathbb T}p_t^3-1)=O(t^{-1})\) near \(0\) and exponential decay as \(t\rightarrow\infty\) ([Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) Proposition 1.6, [Voi99-U004](../audits/literature/Voi99/Yin_U004.md#unitary-sign-check) Section 8.10).
   Use the unitary derivation adjoint \(d_{U_i(t):\mathbb C}^*(1\otimes 1)=-\mathrm i(Hp_t)(U_i(t))\) to test whether the \(M_k(\mathbb C)\) expectations \(E_k(D_\varepsilon(t)B(t)^*)\) and \(E_k((I_k\otimes\widetilde g_i(t))B(t)^*D_{*,\varepsilon}(t))\) in [C637](../claims/Yin_C_A0637_v1.md#statement) display (7) are bounded in \(L^1([t_0,\infty))\) independently of \(\varepsilon\in(0,1]\) for each fixed \(t_0>0\).
2. **Short-time calibration against [C462](../claims/Yin_C_A0462_v1.md#statement) and [C634](../claims/Yin_C_A0634_v1.md#statement).**
   Evaluate \(\Psi_\varepsilon'(t)\) on \([0,t_0(\varepsilon)]\) for the negative-logarithm witnesses \(A_m\in M_{2d+1}(\mathbb Z[G_D])\) of [C462](../claims/Yin_C_A0462_v1.md#statement) and the transcendental pencil of [C634](../claims/Yin_C_A0634_v1.md#statement) to isolate how \(m\log 2\asymp\log(\|A_m\|_{\ell^1}+1)\) enters the short-time boundary integral.
3. **Continuation and redirection gates.**
   Continue if \(\int_{t_0}^\infty\Psi_\varepsilon'(t)\,dt\) is bounded above independently of \(\varepsilon\in(0,1]\) (localizing \(\mathcal P_G(B(G))\) to a short-time perturbation around \(t=0\) handed off to the \(t=0\) arithmetic and subharmonic mechanisms of [Yin_S_A0049](Yin_S_A0049.md#route)), or if the cross-corner comultiplication resolvent difference yields a nontrivial lower bound on non-sofic test groups.
   Pause or redirect if even on \([t_0,\infty)\) with \(t_0>0\) fixed, \(\Psi_\varepsilon'(t)\) can diverge at order \(\varepsilon^{-1/2}\) or \(\varepsilon^{-1}\) due to fourth-term imaginary Cauchy-transform blow-up \(\varepsilon^2\operatorname{Tr}_k(A_i^* E_k(D_{*,\varepsilon}(t))A_i E_k(D_\varepsilon(t)))\).
