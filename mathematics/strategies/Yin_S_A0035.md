---
author: Yin
---

# Free unitary liberation flows, free-Itô resolvent drift, and cross-corner comultiplication variational bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Establish microstate-free and order-free lower bounds and determinant-class criteria for omitted-zero logarithmic group-ring determinants by controlling the regularized Duhamel score integral along left-multiplicative free unitary liberation paths from \(F_r\) to \(G\). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Probe near-zero singular-value accumulation and rank-one right-commutator kernel defects on arbitrary torsion-free groups without finite-dimensional approximations or group orderings via cross-corner two-sided pencil resolvents coupled to group comultiplication. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Apply microstate-free liberation and comultiplication resolvent bounds to finitely presented torsion-free groups admitting no nontrivial finite-dimensional linear representations and to the universal finitely presented torsion-free group \(U\). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary microstate-free and order-free analytic route for non-sofic, non-orderable discrete groups; replace the arc-bounded linear phase in C635 by smooth-density free unitary Brownian liberation on the circle to test score integration by parts and quadratic Dyson–Schwinger drift bounds. |

## Current question and mechanism

Existing positive lower-bound mechanisms for \(\mathcal P_G(B)\) rely either on finite-dimensional permutation or matrix microstates ([ES05-U001](../audits/literature/ES05/Yin_U001.md#es05-u001), [Yin_S_A0034](Yin_S_A0034.md#route)) or on group and quotient bi-orderings ([C551](../claims/Yin_C_A0551_v1.md#statement), [Yin_S_A0031](Yin_S_A0031.md#route)), leaving finitely presented non-sofic, non-orderable test groups ([C561](../claims/Yin_C_A0561_v1.md#statement)) inaccessible from the positive side.
By [C635](../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit), for any \(r\)-marked discrete group \((G;g_1,\ldots,g_r)\) and any \(B\in M_k(\mathbb ZF_r)\), the smooth left-multiplicative unitary path \(\widetilde g_i(\theta)=\exp(\mathrm i\theta H_i)\lambda_{G*F_r}(g_i)\) inside \((\mathcal M,\tau)=(\mathcal N(G*F_r),\tau_{G*F_r})\) connects \(\lambda_G(B(G))\) at \(\theta=0\) to an exact tracial copy of \(\lambda_{F_r}(B)\) at \(\theta=1\), where [C551](../claims/Yin_C_A0551_v1.md#statement) guarantees \(\mathcal P_{F_r}(B)\ge 0\) without any assumption on \(G\).
Whenever \(\nu_G(B(G))=\nu_{F_r}(B)\)—in particular on every injective positive integral Gram matrix, which suffices classwide by [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero)—individual determinant-class finiteness \(\mathcal P_G(B(G))>-\infty\) is equivalent to uniform upper boundedness as \(\varepsilon\downarrow 0^+\) of the Duhamel integral
\[
 \Phi_\varepsilon(1)-\Phi_\varepsilon(0)=\int_0^1\operatorname{Re}(\operatorname{Tr}_k\otimes\tau)\Bigl(\bigl(B(\theta)^*B(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*B'(\theta)\Bigr)\,d\theta.
\]

Two complementary operator-analytic mechanisms recorded in [L109](../ledger/Yin_L_A0109_v1.md#operator-evolution-cross-corner-resolvent-and-two-mesh-equations) target the naive \(O(\varepsilon^{-1/2})\) resolvent norm blow-up in [C635](../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) display (4):

1. **Smooth-density free unitary Brownian liberation and quadratic Dyson–Schwinger drift.**
   Along the linear phase \(U_i(\theta)=\exp(\mathrm i\theta H_i)\), the spectral density of \(U_i(\theta)\) on \(\mathbb T\) is uniform on the arc \(|\varphi|\le\pi\theta\) with hard boundary jumps at \(\pm\pi\theta\).
   Replacing \(U_i(\theta)\) by free unitary Brownian motion \(U_i(t)\) (\(t\in[0,\infty]\), \(U_i(0)=I\), \(U_i(\infty)=u_i\)) free from \(\mathcal N(G)\) produces a strictly positive smooth density on \(\mathbb T\) for every \(t>0\) and converts the first-order score insertion into a second-order free-Itô resolvent drift quadratic in \((B(t)^*B(t)+\varepsilon I_k)^{-1}\), allowing free conjugate-variable integration by parts away from \(t=0\).
2. **Cross-corner two-sided pencil resolvents and group comultiplication.**
   Linearizing \(B\in M_k(\mathbb CG)\) via the selfadjoint block pencil \(\mathcal H(B)=\left(\begin{smallmatrix}0&\lambda_G(B)\\ \lambda_G(B)^*&0\end{smallmatrix}\right)\in M_{2k}(\mathcal N(G))\) expresses \(\Phi_1(0)-\Phi_\varepsilon(0)\) through \(\int_\varepsilon^1\operatorname{tr}_G([(\varepsilon' I_{2k}+\mathcal H(B)^2)^{-1}]_{11})\,d\varepsilon'\) and couples directly to the canonical group comultiplication \(\Delta_G(\lambda_G(g))=\lambda_G(g)\otimes\lambda_G(g)\) ([L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers)) and the cross-corner rationality defect \(\partial_S K=cqP_e pc\) ([C157 v2](../claims/Yin_C_A0157_v2.md#statement), [C574](../claims/Yin_C_A0574_v1.md#statement)).

## Inputs and obstruction

Verified project inputs are [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) (and its lamplighter Diophantine counterpart [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series)), [C551](../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders), [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms), and [C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier).
Two concrete obstructions constrain any upper bound on \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\):

- First, by [C634](../claims/Yin_C_A0634_v1.md#statement) and [C635](../claims/Yin_C_A0635_v1.md#statement), \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\) genuinely diverges to \(+\infty\) as \(\varepsilon\downarrow 0^+\) for Baire-comeager transcendental matrices \(A+\lambda B\in M_2(\mathbb CH)\) on \(H=(C_2^3)\wr\mathbb Z\), so no purely operator-norm or arbitrary-\(\mathbb CG\) free-Itô inequality can bound the drift uniformly down to \(t=0\); arithmetic integrality of \(B\in M_k(\mathbb ZF_r)\) must enter the initial boundary layer \(t\in[0,t_0(\varepsilon)]\).
- Second, in the general unconditional reduction of [C635](../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) display (6), canceling the \(\log\varepsilon\) kernel term without external full-matrix localization requires \(\nu_G(B(G))\ge\nu_{F_r}(B)\); verifying \(\rho_{\mathbb CF_r}(B)=\operatorname{rk}_{F_r}(B)\) locally (or restricting first to templates already known to be injective over \(F_r\)) is required before applying the deficit bound to arbitrary injective templates on \(G\).

## Next step and decision conditions

1. **Derive the exact free-Itô drift identity on \(\mathcal N(G)*\mathcal N(F_\infty)\).**
   Compute \(\frac{d}{dt}\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log(B(t)^*B(t)+\varepsilon I_k)\) explicitly for \(B(t)=A_0+\sum_{i=1}^r A_i U_i(t)\lambda_G(g_i)\) (linearized to degree one in the liberation unitaries via [C131 v2](../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) / integer companion blocks), separating its signed quadratic resolvent terms on \([t_0,1]\) from the short-time boundary integral on \([0,t_0]\).
2. **Calibrate against [C462](../claims/Yin_C_A0462_v1.md#statement) and [C634](../claims/Yin_C_A0634_v1.md#statement).**
   Evaluate the free-Itô drift on the audited negative-logarithm witnesses \(A_m\in M_{2d+1}(\mathbb Z[G_D])\) of [C462](../claims/Yin_C_A0462_v1.md#statement) and on the transcendental pencil of [C634](../claims/Yin_C_A0634_v1.md#statement) to pinpoint where \(m\log 2\asymp\log(\|A_m\|_{\ell^1}+1)\) enters the short-time layer \([0,t_0]\).
3. **Continuation and redirection gates.**
   Continue if the drift on \([t_0,\infty)\) is bounded above independently of \(\varepsilon\in(0,1]\) (reducing \(\mathcal P_G(B(G))\) to a short-time perturbation around \(t=0\)), or if the cross-corner comultiplication resolvent difference yields a nontrivial lower bound on non-sofic test groups.
   Pause or redirect if the free-Itô drift on \([t_0,\infty)\) still requires an \(\varepsilon^{-1/2}\) boundary term equivalent to assuming a spectral density bound on \(\lambda_G(B(G))\) itself.
