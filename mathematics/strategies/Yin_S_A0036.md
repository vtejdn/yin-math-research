---
author: Yin
---
# Ultraproduct singular-value tail control and graph-of-groups permanence of Lück's integral determinant bound

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v3](../tasks/Yin_T_A0007_v3.md#contract) | Positive-direction and structural-localization route: determine which hyperlinearity-preserving group operations (amenable quotients, amalgamated free products over finite subgroups, HNN extensions over finite subgroups) preserve \(D(G)\), and isolate the exact singular-value tail condition on unitary microstates needed for \(\mathcal P_G(A)\ge 0\). |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Complementary positive/structural route alongside Yin_S_A0035 and Yin_S_A0022: localizes where any hyperlinear violation of D(G) can arise and tests whether finite-amalgam / HNN permanence or microstate determinant bounds hold on subclasses of hyperlinear groups. |

## Current Question or Precise Target

1. **Microstate singular-value tail dichotomy:**
   Let \(G\) be a finitely generated hyperlinear group, \(A\in M_n(\mathbb ZG)\), and \(\rho_k:G\rightarrow U(d_k)\) a sequence of unitary microstates converging in normalized trace and Hilbert--Schmidt multiplication defect on \(\operatorname{supp}(A^*A)\).
   By upper semicontinuity of logarithmic spectral integrals (`Sni02`; [Den09/Yin_U001](../audits/literature/Den09/Yin_U001.md)), for every \(\varepsilon>0\),
   \[
      \frac{1}{2}(\operatorname{Tr}_n\otimes\tau_G)\bigl(\log(\lambda_G(A)^*\lambda_G(A)+\varepsilon^2 I)\bigr)
      =\lim_{k\rightarrow\omega}\frac{1}{2}\bigl(\operatorname{Tr}_n\otimes\operatorname{tr}_{d_k}\bigr)\bigl(\log(\rho_k(A)^*\rho_k(A)+\varepsilon^2 I)\bigr),
   \]
   whereas at \(\varepsilon=0\) the finite-dimensional determinant \(\det(\rho_k(A))\in\mathbb C\) need not be an integer (unlike permutation matrices in [ES05/Yin_U001](../audits/literature/ES05/Yin_U001.md#es05-u001), where \(\rho_k(g)\in O(d_k)\cap M_{d_k}(\mathbb Z)\) forces every nonzero integer eigenvalue product on the orthogonal complement of \(\ker\rho_k(A)\) to have modulus \(\ge 1\)!).
   Determine whether any sub-class of hyperlinear microstates—specifically **linearly sofic** representations over \(\mathbb Q\) or number fields with Galois-invariant character approximations—enforces an algebraic-integer norm lower bound rescuing \(D(G)\), and pinpoint the exact failure of Galois invariance on general hyperlinear groups (extending [C467](../claims/Yin_C_A0467_v1.md#statement)).
2. **Graph-of-groups permanence of \(D(G)\) over finite subgroups:**
   By `Oza04` Proposition 7.3 and [CF26/Yin_U001](../audits/literature/CF26/Yin_U001.md#cf26-u001) Corollary 5.17, the class of hyperlinear groups is closed under amalgamated free products \(G_1*_K G_2\) and HNN extensions \(\operatorname{HNN}(H,K_1,K_2,\theta)\) over **finite** subgroups \(K\), and soficity is likewise closed under amalgamated free products and HNN extensions over finite subgroups (`ES11`, `Pau11`, compare [CD11/Yin_U001](../audits/literature/CD11/Yin_U001.md#cd11-u001) and [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001)).
   In particular, because \(G\) in [Yin_S_A0035](Yin_S_A0035.md#route) violates \(D(G)\) and is therefore non-sofic, the underlying 2-dimensional CAT(-1) polygon complex \(N\) is automatically **non-sofic** as well.
   Determine whether \(D(-)\) itself is closed under amalgamated free products \(G_1*_K G_2\) and HNN extensions over **finite** subgroups without assuming soficity of the factors (using Ueda's amplified free-product model [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001) Proposition 2.1 and operator-valued Brown-measure subordination [BMS17/Yin_U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001)).

## Inputs and Obstruction

- **Verified local inputs:** [ES05/Yin_U001](../audits/literature/ES05/Yin_U001.md#es05-u001), [BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001), [WWY26/Yin_U001](../audits/literature/WWY26/Yin_U001.md#wwy26-u001), [Ued08/Yin_U001](../audits/literature/Ued08/Yin_U001.md#ued08-u001), [BMS17/Yin_U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), and [C467](../claims/Yin_C_A0467_v1.md#statement).
- **Obstruction:**
  1. For Galois-symmetric linear-sofic microstates over \(\overline{\mathbb Q}\): averaging over \(\operatorname{Gal}(K/\mathbb Q)\) restores rational/integral determinants on full tensor products only at the cost of replacing the microstate trace by the Galois-averaged trace; whenever a central torsion element \(z\in G\) must take a primitive \(m\)-th root of unity \(\zeta_m\) (as in [C467](../claims/Yin_C_A0467_v1.md#statement)), Galois conjugation moves \(\zeta_m\) across all primitive \(m\)-th roots, changing the group quotient!
     However, for **rational linearly sofic** groups (`\rho_k: G \rightarrow \operatorname{GL}_{d_k}(\mathbb Z[1/M])` or `\operatorname{GL}_{d_k}(\mathbb Q)` with controlled denominator growth), test whether \(p\)-adic valuation control on \(\det(\rho_k(A))\) yields a sub-sofic determinant bound.
  2. For finite-subgroup amalgamated free products \(G_1*_K G_2\) and HNN extensions: unlike a 1-dimensional graph of finite groups (which is virtually free and residually finite), the 2-dimensional polygon complex \(N\) of [Yin_S_A0035](Yin_S_A0035.md#route) is not an iterated 1-dimensional amalgamated product over finite subgroups.
     Nevertheless, finite-amalgam and finite-HNN permanence of \(D(-)\) would immediately force \(\mathcal P_N(A_0)<0\) on \(N\) itself whenever \(\mathcal P_G(A)<0\), stripping away even the central-\(C_3\) HNN layer of `JZ26`.

## Next Step and Decision Conditions

1. **First discriminating probe:** Test whether \(D(G_1*_K G_2)\) follows from \(D(G_1)\) and \(D(G_2)\) for \(K=\{1\}\) (plain free product \(G_1*G_2\)) first!
   Even for a plain free product \(G_1*G_2\) of two non-sofic groups satisfying \(D(G_1)\) and \(D(G_2)\) (such as the non-sofic determinant-positive witnesses of [C590](../claims/Yin_C_A0590_v1.md#statement)), free-product permanence of \(D(-)\) is nontrivial because free convolution of non-integer matrices has no obvious finite-permutation lifting!
2. **Decision branch:**
   - If free-product / finite-HNN permanence of \(D(-)\) holds, apply it to descend \(\mathcal P_G(A)<0\) in [Yin_S_A0035](Yin_S_A0035.md#route) directly to \(\mathcal P_N(A_0)<0\) on the 2-complex \(N\).
   - If free-product permanence of \(D(-)\) fails on two hyperlinear (or \(D\)-positive) factors, construct an explicit free-product counterexample to \(\text{hyperlinear}\Longrightarrow D(G)\) directly!
