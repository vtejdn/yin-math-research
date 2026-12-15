---
author: Yin
---

# Random-matrix microstate anti-concentration, CM-field S-unitary bounds, and variational free-product permanence

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Derive omitted-zero determinant lower bounds and complexity bounds on hyperlinear and linearly sofic groups via positive-probability random-matrix microstate anti-concentration, CM-field S-unitary microstate bounds (C636), and signed-Schur positive-matrix variational capacity permanence across free products and finite-subgroup amalgams (C_F0126 and BMS17). |
| [Yin_T_A0007_v3](../tasks/Yin_T_A0007_v3.md#contract) | Determine which hyperlinearity-preserving group operations (amalgams and HNN extensions over finite subgroups) preserve Lück's integral determinant bound \(D(G)\), and isolate the exact singular-value tail and algebraic-denominator conditions separating \(D(G)\) from complexity-controlled negativity on hyperlinear groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Active random-matrix microstate and variational-capacity route for Yin_T_A0006_v2 and Yin_T_A0007_v3; extend C636 from fixed-denominator CM-field S-unitary microstates to random unitary ensembles and test signed-Schur variational capacity recursion (C_F0126 and BMS17) on free products and finite-subgroup extensions. |

## Current question and mechanism

1. **Upper-semicontinuity reversal, random microstate anti-concentration, and CM-field S-unitary bounds ([C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds)).**
   On injective matrices (\(\nu_G(X)=0\), which suffices classwide for [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) (1) by [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities)), [C636](../claims/Yin_C_A0636_v1.md#zero-atom-upper-semicontinuity-and-omitted-zero-microstate-bounds) proves that weak singular-value convergence automatically forces \(\lim_{j\rightarrow\infty}N_j^{-1}\dim_{\mathbb C}\ker X_j=0\) and reverses the Brown-measure proof burden: any positive-probability small-singular-value anti-concentration estimate \(\mathbb P_j\bigl(\frac{1}{2N_j}\log\det^*(\mathbf X_j^*\mathbf X_j)\ge -C\bigr)\ge\delta_0>0\) along a subsequence of random unitary microstates immediately implies \(\mathcal P_G(X)\ge -C>-\infty\) without any sofic rank-metric hypothesis.
   Furthermore, whenever an \(r\)-marked group \(G\) admits unitary microstates in \(U(N_j)\cap M_{N_j}(q^{-1}\mathcal O_K)\) over a totally real or CM number field \(K\) with \(d_+=[K^+:\mathbb Q]\) (including every cyclotomic field \(\mathbb Q(\zeta_n)\)), every field embedding of \(K\) commutes with complex conjugation and preserves unitarity without Galois-averaging the trace, yielding the explicit lower bound ([C636](../claims/Yin_C_A0636_v1.md#cm-field-and-cyclotomic-s-unitary-microstate-complexity-lower-bounds) display (7))
   \[
    \mathcal P_G\bigl(\lambda_G(B(G))\bigr)
     \ge -\operatorname{rk}_G\bigl(\lambda_G(B(G))\bigr)\Bigl(d_+\,L(B)\log q+(d_+ - 1)\log^+\|B\|_{\ell^1}\Bigr)
     >-\infty
   \]
   for every integral matrix \(B\in M_{m,k}(\mathbb ZF_r)\) with \(\nu_G(\lambda_G(B(G)))=0\) (recovering \(\mathcal P_G\ge 0\) and monomial root-of-unity microstates at \(q=1,d_+=1\), and matching the logarithmic \(\ell^1\)-norm scaling of [C462](../claims/Yin_C_A0462_v1.md#statement) when \(d_+>1\) or \(L(B)=O(\log(\|B\|_{\ell^1}+1))\)).
2. **Signed-Schur positive-matrix variational capacity and finite-subgroup graph-of-groups permanence.**
   By `Oza04` Proposition 7.3 and [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001) Corollary 5.17, hyperlinearity is closed under amalgamated free products \(G_1*_K G_2\) and HNN extensions over finite subgroups \(K\) (compare [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001) Proposition 2.1).
   While individual determinant-class finiteness \(\mathcal P_G>-\infty\) transfers across finite-edge graphs of groups by [C515](../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) and [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms), both **quantitative complexity-bound recursion** \(F_{G_1*_K G_2}(k,\|B\|_{\ell^1})\) for [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) (2) and **nonnegativity permanence** \(D(G_1*_K G_2)\) on non-sofic factors remain open.
   Because the amalgamated base \(M_{2k}(\mathbb CK)\) is finite-dimensional, [BMS17/Yin_U001](../audits/literature/BMS17/Yin_U001.md#finite-dimensional-base-atom-criterion) Proposition 2.4 enforces strict imaginary-part expansion \(\operatorname{Im}F_y(w)>\operatorname{Im}w\) away from centralizing projections, allowing adaptation of the unregularized signed-Schur positive-matrix variational capacity formula ([Yin_C_F0126_v1](../claims/Yin_C_F0126_v1.md#statement) displays (A)–(C) from [Yin_S_F0022](Yin_S_F0022.md#route)) from semicircular pencils to two free summands \(\mathcal H_1+\mathcal H_2\) over \(M_{2k}(\mathbb CK)\).

## Inputs and obstruction

- **Verified local inputs:** [C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C515](../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms), [C_F0126](../claims/Yin_C_F0126_v1.md#statement), [ES05/Yin_U001](../audits/literature/ES05/Yin_U001.md#es05-u001), [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001), [BMS17/Yin_U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), and [C467](../claims/Yin_C_A0467_v1.md#statement).
- **Remaining obstructions:**
  1. As tested against the transcendental lamplighter divergence of [C635](../claims/Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness), small-amplitude continuous GUE smoothing \(\exp(\mathrm i\sigma_N W^{(N)})\rho_N(g_i)\) with \(\sigma_N\rightarrow 0\) regularizes singular values only below \(\sigma_N\) and cannot control \(\int_{(\sigma_N,1]}\log t\,dn_X(t)\) without an arithmetic structure on \(\rho_N(g_i)\) (such as the CM-field denominator structure of [C636](../claims/Yin_C_A0636_v1.md#statement) or macroscopic random-cover delocalization).
  2. In [C636](../claims/Yin_C_A0636_v1.md#cm-field-and-cyclotomic-s-unitary-microstate-complexity-lower-bounds) display (7), algebraic-integer unitary microstates (\(q=1,d_+>1\)) yield a word-length-independent complexity bound \(-\operatorname{rk}_G(B(G))(d_+-1)\log^+\|B\|_{\ell^1}\), whereas \(q>1\) introduces the linear word-length term \(-d_+\operatorname{rk}_G(B(G))L(B)\log q\) (leaving bounded-\(\ell^1\)-norm sequences of unbounded word length \(L(B_m)\rightarrow\infty\) open), and extending (7) directly to singular matrices on a fixed group without changing groups via [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) requires either rank-approximating microstates or closure of \((K,q)\)-unitary microstates under the C461 supplement overgroups.

## Next step and decision conditions

1. **Closure of CM-field S-unitary microstates and singular-matrix transfer:**
   Test whether the class of groups admitting unitary microstates in \(U(N_j)\cap M_{N_j}(q^{-1}\mathcal O_K)\) is closed under direct products with sofic groups and free products with free groups (via random signed-permutation / Walsh-delocalized models with asymptotically constant diagonals), which by [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) and [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) would upgrade [C636](../claims/Yin_C_A0636_v1.md#statement) unconditionally from injective matrices to full \(\mathrm{DC}_{\overline{\mathbb Q}}(G)\) on every \((K,q)\)-approximable group.
2. **Signed-Schur variational capacity inequality on \(G_1*G_2\) and finite-edge amalgams:**
   Formulate and test a two-summand finite-matrix variational lower bound for \(\mathcal P_{G_1*G_2}(A_1+A_2)\) adapting [C_F0126](../claims/Yin_C_F0126_v1.md#statement) and [BMS17/Yin_U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001) Theorem 2.2 on non-sofic \(D\)-positive factors ([C590](../claims/Yin_C_A0590_v1.md#statement)):
   - if free-product and finite-HNN permanence of \(D(-)\) (and quantitative lower bounds \(F(k,\|B\|_{\ell^1})\)) hold, descend any violation \(\mathcal P_G(A)<0\) in [Yin_S_A0033](Yin_S_A0033.md#route) directly to the 2-complex \(N\);
   - if free-product permanence of \(D(-)\) fails on two hyperlinear \(D\)-positive factors, construct an explicit free-product counterexample to \(\text{hyperlinear}\Longrightarrow D(G)\).
