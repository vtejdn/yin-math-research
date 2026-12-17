---
author: Yin
---
# Free unitary liberation flows, free-Itô resolvent drift, and cross-corner comultiplication variational bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Establish microstate-free and order-free lower bounds and determinant-class criteria for omitted-zero logarithmic group-ring determinants by controlling the exact $M_k(\mathbb C)$-partial-trace free-Itô resolvent drift (C637) along left-multiplicative free unitary Brownian liberation paths from $F_r$ to $G$. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Probe near-zero singular-value accumulation and rank-one right-commutator kernel defects on arbitrary torsion-free groups without finite-dimensional approximations or group orderings via free-Itô partial-trace resolvents and cross-corner comultiplication pairings. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Apply microstate-free liberation drift and comultiplication resolvent bounds to finitely presented torsion-free groups admitting no nontrivial finite-dimensional linear representations ($V_*$) and to Chiodo's universal group $U$. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Execute positive-time circle Hilbert-transform integration by parts (Voi99-U004) on $[t_0,\infty)$ for $t_0>0$ and calibrate short-time $[0,t_0(\varepsilon)]$ arithmetic boundary behavior on the exact five-term $M_k(\mathbb C)$ partial-trace free-Itô drift (C637). |

## Breakthrough Target and Mechanism

This main strategy develops an unconditional, microstate-free, and order-free positive lower-bound mechanism on arbitrary discrete groups (including representation-trivial groups such as $V_*$ in [C561](../claims/Yin_C_A0561_v1.md#statement)) by interpolating left-multiplicatively from $G$ at $t=0$ to $F_r$ as $t\rightarrow\infty$ along freely independent unitary multiplicative free Brownian motions $\widetilde g_i(t)=U_i(t)\lambda_G(g_i)$.
Degree-one integral companion linearization reduces every integral word matrix $B_0\in M_{k_0}(\mathbb ZF_r)$ to $B=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb ZF_r)$ preserving $\nu_G$ and shifting $\mathcal P_G$ by at most an explicit group-independent constant ([C637](../claims/Yin_C_A0637_v1.md#positive-generator-degree-one-integral-companion-linearization)).
Along the liberation path, $\Psi_\varepsilon(t)=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log(B(t)^*B(t)+\varepsilon^2 I_k)$ satisfies the exact five-term $M_k(\mathbb C)$-partial-trace free-Itô differential equation [C637 (7)](../claims/Yin_C_A0637_v1.md#exact-partial-trace-free-itô-resolvent-drift-along-free-unitary-brownian-liberation) and converges as $t\rightarrow\infty$ above $\nu_{F_r}(B)\log\varepsilon+\mathcal P_{F_r}(B)$ with $\mathcal P_{F_r}(B)\ge 0$ ([C551](../claims/Yin_C_A0551_v1.md#statement)), reducing $\mathcal P_G(B(G))>-\infty$ (when $\nu_G(B(G))=\nu_{F_r}(B)$) to bounding $\sup_{\varepsilon\in(0,1]}\int_0^\infty\Psi_\varepsilon'(t)\,dt<\infty$.

## Central Obstruction and Key Open Points

Two exact analytic barriers shape any bound on $\int_0^\infty\Psi_\varepsilon'(t)\,dt$:
1. **Short-time arithmetic specificity ($t\in[0,t_0(\varepsilon)]$):** Because $\int_0^\infty\Psi_\varepsilon'(t)\,dt\rightarrow +\infty$ as $\varepsilon\downarrow 0^+$ for Baire-comeager transcendental size-two pencils on $(C_2^3)\wr\mathbb Z$ ([C634](../claims/Yin_C_A0634_v1.md#statement), [C635](../claims/Yin_C_A0635_v1.md#statement)) while Fack--Kosaki singular-number perturbation $|\mu_s(|B(t_0)|)-\mu_s(|B(0)|)|=O(\sqrt{t_0})$ is blind to scalar arithmetic, pure operator-norm bounds cannot hold down to $t=0$; integrality $A_0,A_i\in M_k(\mathbb Z)$ must enter the short-time boundary layer via static $t=0$ variational or arithmetic inputs coordinated in [Yin_S_A0049](Yin_S_A0049.md#route).
2. **Kernel-nullity matching:** Canceling the $\log\varepsilon$ kernel divergence between $t=0$ and $t=\infty$ in `C637` without external full-matrix localization requires $\nu_G(B(G))\ge\nu_{F_r}(B)$ (satisfied automatically on templates injective over $F_r$).

## Next Discriminating Step and Decision Conditions

1. **Positive-time circle Hilbert-transform integration by parts on $[t_0,\infty)$ ([Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), [Voi99-U004](../audits/literature/Voi99/Yin_U004.md#unitary-sign-check)).**
   Apply the smooth density $p_t$ of $U_i(t)$ and unitary derivation adjoint $d_{U_i(t):\mathbb C}^*(1\otimes 1)=-\mathrm i(Hp_t)(U_i(t))$ to test whether $\int_{t_0}^\infty\Psi_\varepsilon'(t)\,dt$ is bounded above independently of $\varepsilon\in(0,1]$ for each fixed $t_0>0$.
2. **Short-time calibration against [C462](../claims/Yin_C_A0462_v1.md#statement) and [C634](../claims/Yin_C_A0634_v1.md#statement).**
   Compare $\int_0^{t_0(\varepsilon)}\Psi_\varepsilon'(t)\,dt$ on the integral negative-logarithm family of `C462` versus the transcendental divergence pencil of `C634`.
3. **Decision gates.**
   Continue if $\int_{t_0}^\infty\Psi_\varepsilon'(t)\,dt$ is $\varepsilon$-uniformly bounded above (localizing the problem to the $t=0$ arithmetic layer shared with [Yin_S_A0049](Yin_S_A0049.md#route)); pause or redirect if the positive fourth term $\frac{\varepsilon^2}{2}\sum_i\operatorname{Tr}_k(A_i^*E_k(D_{*,\varepsilon}(t))A_i E_k(D_\varepsilon(t)))$ can blow up as $\varepsilon\downarrow 0^+$ even at fixed $t_0>0$.

## Evidence Pointers

- Companion linearization, exact five-term free-Itô drift, and lamplighter transcendental dichotomy: [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), [C462](../claims/Yin_C_A0462_v1.md#statement), [C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders), [C561](../claims/Yin_C_A0561_v1.md#statement), [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series), [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation), [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift), [L109](../ledger/Yin_L_A0109_v1.md#cross-corner-two-sided-linear-pencil-resolvents-and-group-comultiplication), [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), and [Voi99-U004](../audits/literature/Voi99/Yin_U004.md#unitary-sign-check).
