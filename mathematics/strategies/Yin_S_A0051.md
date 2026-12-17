---
author: Yin
---
# Symmetric pencil-resolvent realization on scaling HNN relations and boundary-damped GNS matrix towers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Verify Axioms `(A1)`–`(A6)` for the fully matricial resolvent–kernel package across commutative, free-probability, and free-group baselines, establish Milestone `(M1)` on $\mathrm{BS}(1,2)$ and $G_{\mathrm{sc}}=\langle V,t\mid tbt^{-1}=b^2\rangle$, and test boundary-damped GNS matrix-tower recovery of $\Pi_\tau^{(k)}(\Lambda)$. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | First-priority execution branch under Yin_S_A0050; establish complete `(A1)`–`(A6)` verification and `(M1)` symmetric derivation of dyadic root towers, skew-Laurent degrees, integer matrix ranks, and determinant-class finiteness on $\mathrm{BS}(1,2)$ and $G_{\mathrm{sc}}$, while running a direct falsification test on GNS boundary impedances for $F_2$. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0002](Yin_S_A0002.md#route) | Reuses audited normal-form and cyclic-edge HNN structure on $G_{\mathrm{sc}}$ (C377 v12, C382 v9, and L88 v2) while replacing generator-asymmetric edge diagonalization by symmetric pencil resolvents. |

## Breakthrough Target and Mechanism

This substrategy discharges the mandatory foundation (item 1 and Milestone `(M1)`) of `Yin_T_A0009_v1` using Candidates I–III of [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions):
1. **Symmetric bordered-pencil encoding of coupled scaling relations:**
   Starting from the degree-\(1\) relation pencil \(L_{\mathrm{BS}}^{(4)}(b,t)\in M_4(\mathbb CG)\) of [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions) whose kernel projection \(\pi_{\ker L_{\mathrm{BS}}^{(4)}}=\frac{1}{4}\xi\xi^*\in M_4(\mathbb CG)\) yields \(\Pi_{\tau_G}^{(4)}(\Lambda_{\mathrm{BS}})=\frac{1}{4}I_4\), chain \(m\) coupled \(4\times 4\) blocks to form symmetric affine pencils \(L_{\mathrm{dyad}}^{(4m)}(b,t)\) encoding the dyadic root filtration \(y_m:=t^{-m}bt^m\) (\(y_m^2=y_{m-1}\)) simultaneously with Toeplitz shift pencils along \(t\), without privileging \(W^*(b)\) over \(W^*(t)\).
2. **Axiomatic baseline and `(M1)` rank/potential extraction:**
   Verify Axioms `(A1)`–`(A6)` directly for \(\mathfrak S(\mathcal A,X,\tau)=(\mathcal W_{\tau,\varepsilon},\Theta_{\tau,\varepsilon},\Pi_\tau,\mathcal P_\tau;\Omega^1(\mathcal A))\), including exact Cohn–Schützenberger Schur invariance of \(\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))\), Toeplitz natural-extension limit laws across \(\mathcal B[t^{\pm 1};\alpha]\), and amalgamated compatibility across \(G_{\mathrm{sc}}=V*_{\langle b\rangle}\mathrm{BS}(1,2)\), deriving \(\operatorname{Tr}_k(\Pi_{\tau_G}^{(k)}(\Lambda))\in\mathbb Z\) and \(\Sigma_{\mathrm{pot}}\cap\mathbf M_{\overline{\mathbb Q}}=\Sigma_{\mathrm{aff}}\cap\mathbf M_{\overline{\mathbb Q}}\) on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\).
3. **Boundary-damped GNS matrix-tower test:**
   In the level-shifting GNS endomorphism tower \(\Upsilon_X:\mathcal A\hookrightarrow\mathcal E_\bullet(H_\bullet)\) ([L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions)), decompose \(H=H_r\oplus H_r^\perp\) and write the exact upper-left inverse block of \(L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I\) on \(H_r^{\oplus k}\) as \((P_r L^*LP_r+\varepsilon^2 I-\Sigma_{r,\varepsilon}(\Lambda))^{-1}\) with boundary self-energy \(\Sigma_{r,\varepsilon}(\Lambda)=P_r L^*LP_r^\perp(P_r^\perp L^*LP_r^\perp+\varepsilon^2 I)^{-1}P_r^\perp L^*LP_r\), testing whether finitely computable operator-valued subordination approximations to \(\Sigma_{r,\varepsilon}\) on \(H_r\) recover \(\Pi_\tau^{(k)}(\Lambda)\) as \(r\rightarrow\infty\) then \(\varepsilon\downarrow 0\).

## Central Obstruction and Key Open Points

1. **Order of limits \(\varepsilon\downarrow 0\) versus \(r\rightarrow\infty\) on nonamenable GNS towers:**
   At fixed \(\varepsilon>0\), SOT convergence \(P_r\rightarrow I\) guarantees \((P_r(L^*L+\varepsilon^2 I)P_r)^{-1}P_r\rightarrow(L^*L+\varepsilon^2 I)^{-1}\) on the vacuum corner \(P_0=P_\Omega\), whereas exchanging \(r\rightarrow\infty\) with \(\varepsilon\downarrow 0\) or replacing \(\langle\cdot\Omega,\Omega\rangle\) by the uniform matrix trace \(\operatorname{tr}_{d_r}\) fails on \(F_2\) unless the boundary self-energy \(\Sigma_{r,\varepsilon}\) is retained.
2. **Endomorphism versus automorphism Toeplitz asymmetry in \(\mathrm{BS}(1,2)\):**
   Because \(\alpha(x)=txt^{-1}\) maps \(\langle b\rangle\) isomorphically onto the index-\(2\) subgroup \(\langle b^2\rangle\) rather than onto all of \(\langle b\rangle\), Axiom `(A6)`'s cyclic/Ore twist clause must be formulated for **injective corner/endomorphism Ore extensions** (ascending HNN extensions \(\bigcup_{m\ge 0}t^{-m}\mathcal B t^m\)) so that \(\mathrm{BS}(1,2)\) is covered without first passing to the dyadic inductive closure.

## Next Discriminating Step and Decision Conditions

1. **Direct falsification check on \(F_2\) GNS truncations:**
   Compute \(\Phi_r(L_X(\Lambda))\) on \(F_2=\langle x_1,x_2\rangle\) for the scalar Kesten pencil \(L=2-x_1-x_1^{-1}-x_2-x_2^{-1}\) (or \(1-\frac{1}{2}(x_1+x_2)\)) on balls \(H_r\) to compare vacuum-corner convergence \(\mathbb E_k(P_0(\cdots)^{-1}P_0)\) at \(\varepsilon>0\) against uniform-trace \(\operatorname{tr}_{d_r}\) boundary distortion.
2. **Complete symmetric `(M1)` derivation on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\):**
   Check that ascending-HNN localization of \(\mathcal P(\mathbb CG)\) via the \(4\times 4\) relation cutout \(\operatorname{rk}(L_{\mathrm{BS}}^{(4)}(b,t))=3\) plus amalgamated tree compatibility over \(\langle b\rangle\le V\) uniquely forces \(\operatorname{rk}_{\tau_G}\in\operatorname{epi\text{-}Spec}(\mathbb CG)\) symmetrically.
3. **Decision rule:**
   Once the ascending-HNN formulation of `(A6)` and the `(M1)` proof on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\) are verified, register the foundational axiomatic and `(M1)` Claim under `Yin_T_A0009_v1` and advance primary effort to [Yin_S_A0052](Yin_S_A0052.md#route) and [Yin_S_A0053](Yin_S_A0053.md#route).

## Evidence Pointers

- Explicit \(4\times 4\) affine linearization \(L_{\mathrm{BS}}^{(4)}(b,t)\), kernel projection \(\frac{1}{4}\xi\xi^*\), and filtered GNS tower \(\mathcal E_\bullet(H_\bullet)\): [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions).
- Audited scaling-HNN rank and division-embedding background: [L88 v2](../ledger/Yin_L_A0088_v2.md), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001), and [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison).
