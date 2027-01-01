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
| disposition | paused |
| priority | Paused (with no subroutes; positive-time liberation drift on $[t_0,\infty)$ and short-time free-rank calibrations completed via C885, C907, and Yin_S_A0063) while static $t=0$ arithmetic, Gaussian-covariance, and resolvent singular-tail control proceeds in independent root routes Yin_S_A0049 and Yin_S_A0110 (with multi-prime circuit compression paused in Yin_S_A0025); reopen only if an arithmetic discrete-group identity directly couples $t\downarrow 0^+$ free-Itô drift terms across excess initial nullities. |

## Breakthrough Target and Mechanism

This main strategy develops an unconditional, microstate-free, and order-free positive lower-bound mechanism on arbitrary discrete groups (including representation-trivial groups such as $V_*$ in [C561](../claims/Yin_C_A0561_v1.md#statement)) by interpolating left-multiplicatively from $G$ at $t=0$ to $F_r$ as $t\rightarrow\infty$ along freely independent unitary multiplicative free Brownian motions $\widetilde g_i(t)=U_i(t)\lambda_G(g_i)$.
Degree-one integral companion linearization reduces every integral word matrix $B_0\in M_{k_0}(\mathbb ZF_r)$ to $B=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb ZF_r)$ preserving $\nu_G$ and shifting $\mathcal P_G$ by at most an explicit group-independent constant ([C637](../claims/Yin_C_A0637_v1.md#positive-generator-degree-one-integral-companion-linearization)).
Along the liberation path, $\Psi_\varepsilon(t)=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log(B(t)^*B(t)+\varepsilon^2 I_k)$ satisfies the exact five-term $M_k(\mathbb C)$-partial-trace free-Itô differential equation [C637 (7)](../claims/Yin_C_A0637_v1.md#exact-partial-trace-free-itô-resolvent-drift-along-free-unitary-brownian-liberation) and converges as $t\rightarrow\infty$ above $\nu_{F_r}(B)\log\varepsilon+\mathcal P_{F_r}(B)$ with $\mathcal P_{F_r}(B)\ge 0$ ([C551](../claims/Yin_C_A0551_v1.md#statement)), reducing $\mathcal P_G(B(G))>-\infty$ (when $\nu_G(B(G))=\nu_{F_r}(B)$) to bounding $\sup_{\varepsilon\in(0,1]}\int_0^\infty\Psi_\varepsilon'(t)\,dt<\infty$.

## Central Obstruction and Key Open Points

For the total integral in [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift), the group nullity is at least the free nullity by [C883](../claims/Yin_C_A0883_v1.md#dimension-difference).
Cancellation of the logarithmic kernel terms requires equality.
Otherwise their contribution to the signed integral is the excess nullity times \(|\log\epsilon|\) for \(0<\epsilon<1\).
Even with equality, transcendental lamplighter evaluations can have a divergent initial logarithm, so norm bounds alone cannot give the integral assertion.
The argument must use the additional information available at integral coefficients.

## Next Discriminating Step and Decision Conditions

[C885](../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) proves the uniform upper bound, and also the lower bound, for the integral from each fixed positive time to infinity.
The fourth term separately is bounded by a constant times \(1+1/t\).
For a fixed initial kernel of the free dimension, [C907](../claims/Yin_C_A0907_v1.md#decision-reviewed-short-time) characterizes smallness of the entire initial signed integral and gives both requested calibrations.
See [S63](Yin_S_A0063.md#route) and [L118](../ledger/Yin_L_A0118_v1.md#calibrations-at-zero) for the calculation and its limits.
These results concern the positive-time and calibration questions taken up under A0009.

Keep this route paused (with no subroutes) now that the positive-time liberation estimates and short-time free-rank calibrations are established (`C885`, `C907`, and completed [S63](Yin_S_A0063.md#route)), and consolidate all static $t=0$ arithmetic singular-tail, integral-frame, Gaussian-covariance, and subordination-collapsed resolvent obligations in independent active root routes [Yin_S_A0049](Yin_S_A0049.md#route) and [Yin_S_A0110](Yin_S_A0110.md#route) (while multi-prime circuit compression remains paused in [Yin_S_A0025](Yin_S_A0025.md#route)).
Reopen only if a specifically arithmetic group-ring identity directly controls the $t\downarrow 0^+$ free-Itô drift integral after subtracting excess initial nullity beyond `C883` and `C907`.

## Evidence Pointers

- Companion linearization, exact five-term free-Itô drift, and lamplighter transcendental dichotomy: [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), [C462](../claims/Yin_C_A0462_v1.md#statement), [C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders), [C561](../claims/Yin_C_A0561_v1.md#statement), [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series), [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation), [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift), [L109](../ledger/Yin_L_A0109_v1.md#cross-corner-two-sided-linear-pencil-resolvents-and-group-comultiplication), [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), and [Voi99-U004](../audits/literature/Voi99/Yin_U004.md#unitary-sign-check).
