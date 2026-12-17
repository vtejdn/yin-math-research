---
author: Yin
---
# Symmetric Sylvester–KVV stalk and pencil-resolvent realization on scaling HNN relations and GNS matrix towers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Verify Axioms `(A1)`–`(A6)` for the four-layer Sylvester–KVV spectral architecture $\mathfrak D_4$ across commutative, free-probability, and free-group baselines, establish Milestone `(M1)` on $\mathrm{BS}(1,2)$ and $G_{\mathrm{sc}}=\langle V,t\mid tbt^{-1}=b^2\rangle$, and test boundary-damped GNS matrix-tower recovery of $\Pi_\tau^{(k)}(\Lambda)$. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | First-priority execution branch under Yin_S_A0050; establish complete `(A1)`–`(A6)` verification for $\mathfrak D_4$ and `(M1)` symmetric derivation of $\mathfrak X_{\mathrm{Zar}}/\mathcal P(\mathbb CG)$ stalks, dyadic root towers, skew-Laurent degrees, integer matrix ranks, and determinant-class finiteness on $\mathrm{BS}(1,2)$ and $G_{\mathrm{sc}}$, alongside the $F_2$ GNS boundary-impedance falsification test. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0002](Yin_S_A0002.md#route) | Reuses audited normal-form and cyclic-edge HNN structure on $G_{\mathrm{sc}}$ (C377 v12, C382 v9, and L88 v2) while replacing generator-asymmetric edge diagonalization by symmetric Sylvester–KVV stalks and pencil resolvents. |

## Breakthrough Target and Mechanism

This substrategy discharges the mandatory foundation (item 1 and Milestone `(M1)`) of `Yin_T_A0009_v1` using the four-layer Sylvester–KVV architecture \(\mathfrak D_4\) and Realizations I–III of [L110 v2](../ledger/Yin_L_A0110_v2.md#intrinsic-sylvester-kvv-architecture):
1. **Symmetric Zariski/Sylvester cutout and stalk structure on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\):**
   Cut out \(\mathcal P(\mathbb C[\mathrm{BS}(1,2)])=\{\rho\in\mathcal P(\mathbb CF_2):\rho(L_{\mathrm{BS}}^{(4)}(b,t))=3\}\) and \(\mathfrak X_{\mathrm{Zar}}(\mathbb C[\mathrm{BS}(1,2)])=\mathcal P_{\mathbb Z}(\mathbb C[\mathrm{BS}(1,2)])\) directly via the degree-\(1\) pencil \(L_{\mathrm{BS}}^{(4)}(b,t)\in M_4(\mathbb CG)\) of [L110 v2](../ledger/Yin_L_A0110_v2.md#candidate-definitions) (whose kernel projection \(\pi_{\ker L_{\mathrm{BS}}^{(4)}}=\frac{1}{4}\xi\xi^*\in M_4(\mathbb CG)\) yields \(\Pi_{\tau_G}^{(4)}(\Lambda_{\mathrm{BS}})=\frac{1}{4}I_4\)), chaining \(m\) coupled \(4\times 4\) blocks \(L_{\mathrm{dyad}}^{(4m)}(b,t)\) to realize both the dyadic root filtration \(y_m=t^{-m}bt^m\) (\(y_m^2=y_{m-1}\)) in the generic stalk \(\mathcal U_{\operatorname{rk}_{\tau_G}}(\mathbb CG)\cong\operatorname{Rat}_{L^0(\mathcal N(G))}(\mathbb CG)\) and Toeplitz skew-Laurent degrees along \(t\) without privileging \(W^*(b)\) over \(W^*(t)\).
2. **Axiomatic baseline `(A1)`–`(A6)` and `(M1)` rank/potential verification:**
   Verify Axioms `(A1)`–`(A6)` for \(\mathfrak D_4\) across commutative, semicircular/finite-Fisher, and free-group baselines, formulate `(A6)` for injective-endomorphism ascending HNN extensions \(\bigcup_{m\ge 0}t^{-m}\mathcal B t^m\) and amalgamated products \(G_{\mathrm{sc}}=V*_{\langle b\rangle}\mathrm{BS}(1,2)\), and derive \(\operatorname{rk}_{\tau_G}\in\mathfrak X_{\mathrm{Zar}}(\mathbb CG)\) (\(\operatorname{Tr}_k(\Pi_{\tau_G}^{(k)}(\Lambda))\in\mathbb Z\)) together with \(\Sigma_{\mathrm{pot}}\cap\mathbf M_{\overline{\mathbb Q}}=\Sigma_{\mathrm{aff}}\cap\mathbf M_{\overline{\mathbb Q}}\) on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\).
3. **Boundary-damped GNS matrix-tower test:**
   In the level-shifting GNS endomorphism tower \(\Upsilon_X:\mathcal A\hookrightarrow\mathcal E_\bullet(H_\bullet)\) ([L110 v2](../ledger/Yin_L_A0110_v2.md#candidate-definitions)), decompose \(H=H_r\oplus H_r^\perp\) and write the exact upper-left inverse block of \(L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I\) on \(H_r^{\oplus k}\) as \((P_r L^*LP_r+\varepsilon^2 I-\Sigma_{r,\varepsilon}(\Lambda))^{-1}\) with boundary self-energy \(\Sigma_{r,\varepsilon}(\Lambda)=P_r L^*LP_r^\perp(P_r^\perp L^*LP_r^\perp+\varepsilon^2 I)^{-1}P_r^\perp L^*LP_r\), testing whether finitely computable operator-valued subordination approximations to \(\Sigma_{r,\varepsilon}\) on \(H_r\) recover \(\Pi_\tau^{(k)}(\Lambda)\) as \(r\rightarrow\infty\) then \(\varepsilon\downarrow 0\).

## Central Obstruction and Key Open Points

1. **Order of limits \(\varepsilon\downarrow 0\) versus \(r\rightarrow\infty\) on nonamenable GNS towers:**
   At fixed \(\varepsilon>0\), SOT convergence \(P_r\rightarrow I\) guarantees \((P_r(L^*L+\varepsilon^2 I)P_r)^{-1}P_r\rightarrow(L^*L+\varepsilon^2 I)^{-1}\) on the vacuum corner \(P_0=P_\Omega\), whereas exchanging \(r\rightarrow\infty\) with \(\varepsilon\downarrow 0\) or replacing \(\langle\cdot\Omega,\Omega\rangle\) by the uniform matrix trace \(\operatorname{tr}_{d_r}\) fails on \(F_2\) unless the boundary self-energy \(\Sigma_{r,\varepsilon}\) is retained.
2. **Endomorphism versus automorphism Toeplitz asymmetry in \(\mathrm{BS}(1,2)\):**
   Because \(\alpha(x)=txt^{-1}\) maps \(\langle b\rangle\) isomorphically onto the index-\(2\) subgroup \(\langle b^2\rangle\) rather than onto all of \(\langle b\rangle\), Axiom `(A6)`'s cyclic/Ore twist clause must cover injective-endomorphism ascending HNN extensions \(\bigcup_{m\ge 0}t^{-m}\mathcal B t^m\) so that \(\mathrm{BS}(1,2)\) is treated directly on \((b,t)\) before taking stalks \(\mathcal U_\rho\).

## Next Discriminating Step and Decision Conditions

1. **Direct falsification check on \(F_2\) GNS truncations:**
   Compute \(\Phi_r(L_X(\Lambda))\) on \(F_2=\langle x_1,x_2\rangle\) for the scalar Kesten pencil \(L=2-x_1-x_1^{-1}-x_2-x_2^{-1}\) on balls \(H_r\) to compare vacuum-corner convergence \(\mathbb E_k(P_0(\cdots)^{-1}P_0)\) at \(\varepsilon>0\) against uniform-trace \(\operatorname{tr}_{d_r}\) boundary distortion.
2. **Complete symmetric `(M1)` derivation on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\):**
   Verify that ascending-HNN Toeplitz natural extension of \(\mathcal P(\mathbb CG)\) under \(\rho(L_{\mathrm{BS}}^{(4)}(b,t))=3\) plus amalgamated tree compatibility over \(\langle b\rangle\le V\) uniquely places \(\operatorname{rk}_{\tau_G}\) in \(\mathfrak X_{\mathrm{Zar}}(\mathbb CG)\) with \(\mathcal U_{\operatorname{rk}_{\tau_G}}(\mathbb CG)=D_{\mathbb C}(G)=R_{\mathbb C}(G)\).
3. **Decision rule:**
   Once the ascending-HNN `(A6)` verification and `(M1)` proof on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\) are complete, register the foundational axiomatic and `(M1)` Claim under `Yin_T_A0009_v1` and advance primary effort to [Yin_S_A0052](Yin_S_A0052.md#route) and [Yin_S_A0053](Yin_S_A0053.md#route).

## Evidence Pointers

- Four-layer Sylvester–KVV definitions \(\mathfrak D_1\)–\(\mathfrak D_4\), Proposition 1 (\(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\)), explicit \(4\times 4\) pencil \(L_{\mathrm{BS}}^{(4)}(b,t)\), and filtered GNS tower \(\mathcal E_\bullet(H_\bullet)\): [L110 v2](../ledger/Yin_L_A0110_v2.md#intrinsic-sylvester-kvv-architecture).
- Audited scaling-HNN rank and division-embedding background: [L88 v2](../ledger/Yin_L_A0088_v2.md), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001), and [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison).
