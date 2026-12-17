---
author: Yin
---
# Fully matricial resolvent–kernel packages, shifted GNS matrix towers, and symmetric cotangent-rank unification

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Coordinate the construction and verification of a generator-symmetric noncommutative spectral package satisfying Axioms `(A1)`–`(A6)` and resolve Milestones `(M1)`–`(M5)` through proofs or sharp obstruction/separation theorems across presented tracial *-algebras. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary coordinating route for Yin_T_A0009_v1 after L110 ruled out naive pointwise matrix-tower homomorphisms; execute substrategy Yin_S_A0051 first on `(M1)` scaling-HNN realizations and boundary-damped GNS matrix towers, while staging Yin_S_A0052 for `(M2)` cotangent-bimodule elimination and Yin_S_A0053 for `(M3)`–`(M5)` covariance duality and prime-matrix-ideal quantization. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Supplies the finite-rank right-commutator criterion (C131 v4) and rank-closure versus exact division-closure boundary informing Axiom `(A5)` and Milestone `(M2)`. |
| feedback | [Yin_S_A0035](Yin_S_A0035.md#route) | Supplies microstate-free partial-trace resolvent identities on $M_k(\mathbb C)\otimes\mathcal M$ complementing static boundary-residue limits `(A4)`. |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Supplies the Gaussian-covariance variational representation (C461), bounded-row-sum linear-pencil equivalence (C773), and unrestricted-pencil superlinear loss counterexample (C787) constraining Milestone `(M3)`. |

## Breakthrough Target and Mechanism

This main strategy builds a microstate-free, generator-symmetric noncommutative spectral framework for `Yin_T_A0009_v1` after the preliminary probe in [L110](../ledger/Yin_L_A0110_v1.md#matrix-tower-homomorphism-probe) proved that direct algebra homomorphisms from \(\mathcal A\) into any pointwise-multiplied complex matrix tower \(\mathcal T\subseteq\prod_i M_{d_i}(\mathbb C)\) or algebraic direct limit \(\varinjlim_k M_{d_k}(\mathbb C)\) fail globally (\(*\)-homomorphisms already kill \([tbt^{-1},b]-1\) on \(\mathrm{BS}(2,3)\), arbitrary homomorphisms kill \([x,j]-1\) on \(P\), and every homomorphism on \(\mathbb CV_*\) collapses to \(\epsilon(a)\Phi(1)\) by [C561](../claims/Yin_C_A0561_v1.md#statement)).
Instead of treating finite-dimensional complex matrix towers as quotient targets of \(\mathcal A\), the route couples three universally faithful symmetric realizations ([L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions)):
1. **The fully matricial resolvent–potential–kernel NC package on \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\):**
   Via \(\mathbb E_k=\mathrm{id}_{M_k(\mathbb C)}\otimes\tau:M_k(\mathcal M)\rightarrow M_k(\mathbb C)\), the regularized weight \(\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)=\varepsilon^2\mathbb E_k((L_X(\Lambda)^*L_X(\Lambda)+\varepsilon^2 I)^{-1})\in M_k(\mathbb C)_+\) and Maurer–Cartan \(1\)-form \(\Theta_{\tau,\varepsilon}^{(k)}(\Lambda)[\dot\Lambda]\in M_k(\mathbb C)\) couple differential variations of \(\mathcal P_{\tau,\varepsilon}(\Lambda)\) to the singular boundary limit \(\Pi_\tau^{(k)}(\Lambda)=\lim_{\varepsilon\downarrow 0}\mathcal W_{\tau,\varepsilon}^{(k)}(\Lambda)=\mathbb E_k(\pi_{\ker L_X(\Lambda)})\in M_k(\mathbb C)_+\), inducing the nested three-tier spectrum \(\Sigma_{\mathrm{aff}}(X;\tau)\subseteq\Sigma_{\mathrm{pot}}(X;\tau)\subseteq\Sigma_{\mathrm{op}}(X;\mathcal M)\).
2. **The filtered level-shifting GNS endomorphism tower and Hankel curvature:**
   Filtering \(\mathcal A\Omega=\bigcup_{r\ge 0}H_r\) by symmetric \(*\)-word degree yields an exact injective filtered algebra homomorphism \(\Upsilon_X:\mathcal A\hookrightarrow\mathcal E_\bullet(H_\bullet)\) into rectangular complex matrix blocks \(M_{d_{r+s},d_r}(\mathbb C)\), whose diagonal compressions \(\Phi_r(a)=P_r a P_r|_{H_r}\in\mathrm{UCP}(\mathcal A,M_{d_r}(\mathbb C))\) carry explicit boundary-shell Hankel curvature \(\mathcal K_r(a,b)\in M_{d_r}(\mathbb C)_+\).
3. **Kernel-corner CP evaluations and conormal-cotangent syzygies:**
   Each singular pencil \(\Lambda\in\Sigma_{\mathrm{aff},k}(X;\tau)\) produces a completely positive evaluation \(\Psi_{\Lambda,0}^{(k)}:\mathcal A\rightarrow M_k(\mathbb C)_+\) and moment-annihilation map \(M_\Lambda^{(k)}:\mathcal A\rightarrow M_k(\mathbb C)\) satisfying \(A_0 M_\Lambda^{(k)}(a)+\sum_{j=1}^n A_j M_\Lambda^{(k)}(ax_j)=0\), paired with the conormal-cotangent bimodule sequence of Axiom `(A5)`.

The three child substrategies represent **jointly needed structural components** that can be tested and resolved independently: [Yin_S_A0051](Yin_S_A0051.md#route) owns axiomatic consistency and `(M1)` on \(\mathrm{BS}(1,2)\), \(G_{\mathrm{sc}}\), and GNS matrix towers; [Yin_S_A0052](Yin_S_A0052.md#route) owns `(M2)` bimodule Fox–Sylvester elimination across unit-circle poles; and [Yin_S_A0053](Yin_S_A0053.md#route) owns `(M3)`–`(M5)` covariance Legendre duality, prime-matrix-ideal quantization, and presentation-limit stability.

## Central Obstruction and Key Open Points

1. **Nonamenable boundary pollution in finite GNS truncations (`Yin_S_A0051`):**
   On nonamenable algebras such as \(\mathbb CF_2\), \(\mathbb CG_{\mathrm{sc}}\), and \(\mathbb CV_*\), \(\dim(H_{r+1}\ominus H_r)/\dim H_r\) does not vanish, so naive Dirichlet truncations \(P_r L_X(\Lambda)P_r\) in \(M_{d_r}(\mathbb C)\) acquire spurious boundary small singular values unless dressed by an exact or convergent boundary Schur impedance.
2. **Unit-circle adjoint poles between affiliated Fox cocycles and finite-rank commutators (`Yin_S_A0052`):**
   While \(1-g\) is invertible in \(L^0(\mathcal N(G))\) for infinite-order \(g\in G\) ([PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001)), \(\mathrm{id}-\mathrm{Ad}_{\rho_g}\) fails to invert within \(\mathcal F(\ell^2(G))\) due to continuous spectrum at \(1\in\mathbb T\).
3. **Scalar-matrix versus full von Neumann covariance gap and prime-matrix-ideal quantization (`Yin_S_A0053`):**
   Restricting covariance test matrices in [C461](../claims/Yin_C_A0461_v1.md#statement) from \(M_k(\mathcal M)_+^\times\) to \(M_k(\mathbb C)_+^\times\otimes 1\) gives an operator-scaling upper bound \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)\ge\mathcal P_\tau(\Lambda)\) with a non-freeness gap across relations, and deciding when \(\Sigma_{\mathrm{aff}}(X;\tau)\) forms a Cohn prime matrix ideal (\(\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))\in\mathbb Z\)) confronts the \(V_*\) compression of [C561](../claims/Yin_C_A0561_v1.md#statement).

## Next Discriminating Step and Decision Conditions

1. **Execute [Yin_S_A0051](Yin_S_A0051.md#route) first (`(A1)`–`(A6)` and `(M1)`):**
   Extend the \(4\times 4\) kernel-shadow verification \(\Pi_{\tau_G}^{(4)}(\Lambda_{\mathrm{BS}})=\frac{1}{4}I_4\) of [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions) to iterated dyadic-root and skew-Laurent bordered pencils on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\), and run the boundary-impedance falsification probe on \(\Phi_r(L_X(\Lambda))\) for \(F_2\) and \(G_{\mathrm{sc}}\).
2. **Stage [Yin_S_A0052](Yin_S_A0052.md#route) (`(M2)`) and [Yin_S_A0053](Yin_S_A0053.md#route) (`(M3)`–`(M5)`):**
   Activate `Yin_S_A0052` to test Abel-damped adjoint inversion \((1-(1-\eta)\mathrm{Ad}_{\rho_g})^{-1}\) on the two-sided Fox syzygy of \(tbt^{-1}=b^2\), and activate `Yin_S_A0053` to compare operator-scaling matrix covariances against affiliated subspace heights once `(M1)` settles the symmetric scaling-HNN model.
3. **Redirection rule:**
   If finite-dimensional GNS matrix truncations cannot recover \(\Pi_\tau^{(k)}(\Lambda)\) on \(F_2\) even with self-consistent boundary Schur impedances, drop Candidate I's square diagonal recovery claim and retain Candidate II's direct partial-trace NC package \((\mathcal W_{\tau,\varepsilon},\Theta_{\tau,\varepsilon},\Pi_\tau,\mathcal P_\tau)\) as the primary axiomatic object.

## Evidence Pointers

- Literature synthesis, matrix-tower homomorphism collapse proofs, candidate definitions, and explicit \(4\times 4\) \(\mathrm{BS}(1,2)/G_{\mathrm{sc}}\) kernel projection: [L110](../ledger/Yin_L_A0110_v1.md#literature-search-synthesis).
- Universal representation-trivial two-generator compression and Sylvester rank comparison: [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
- Matricial linearizations, free-probability variational capacities, and difference-differential/Fox interfaces: [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [KV12-U001](../audits/literature/KV12/Yin_U001.md#kv12-u001), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), [C131 v4](../claims/Yin_C_A0131_v4.md#decision-prescribed-space), and [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126).
