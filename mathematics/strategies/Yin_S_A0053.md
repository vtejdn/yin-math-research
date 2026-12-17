---
author: Yin
---
# Matrix-covariance Legendre duality and prime-matrix-ideal quantization of the kernel-shadow NC function

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Resolve Milestones `(M3)`–`(M5)` symmetrically by testing dual variational representations of $\{\mathcal P_\tau(\Lambda)\}_{\Lambda\in\mathbf M(n)}$ over $\mathcal P(\mathcal A)$ or matrix-operator covariances, formulating and testing non-tautological prime-matrix-ideal quantization criteria for $\Pi_\tau^{(k)}(\Lambda)$, and characterizing presentation-limit residue stability. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Staged under Yin_S_A0050 for Milestones `(M3)`–`(M5)`; activate after Yin_S_A0051 establishes the `(M1)` scaling-HNN baseline to compare $M_k(\mathbb C)$-restricted operator-scaling capacities against full $M_k(\mathcal M)$ covariance infima and test prime-matrix-ideal quantization on $\mathcal S_{\mathrm{fa}}(G)$ and $V_*$. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Integrates the single-matrix Gaussian-covariance infimum (C461), bounded-row-sum pencil equivalence (C773), and unrestricted-pencil superlinear loss obstruction (C787) into Milestone `(M3)`. |
| feedback | [Yin_S_A0003](Yin_S_A0003.md#route) | Connects marked presentation-limit rank jumps on $\mathcal S_{\mathrm{fa}}(G)$ word tuples (C814 and C815) and $\mathsf A\Longleftrightarrow(\mathsf A_{\mathrm{fp}}\wedge\mathsf R)$ (C447) to Milestone `(M5)`. |

## Breakthrough Target and Mechanism

This substrategy addresses Milestones `(M3)`, `(M4)`, and `(M5)` of `Yin_T_A0009_v1` using the kernel-shadow NC function \(\Pi_\tau^{(k)}(\Lambda)=\mathbb E_k(\pi_{\ker L_X(\Lambda)})\in M_k(\mathbb C)_+\) and potential family \(\mathcal P_\tau(\Lambda)\) of [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions):
1. **Two-level covariance variational hierarchy for `(M3)` ([C461](../claims/Yin_C_A0461_v1.md#statement), [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)):**
   On any injective pencil \(L_X(\Lambda)\), strict concavity of \(\log\) yields the full von Neumann covariance infimum
   \[
    \mathcal P_\tau(\Lambda)=\frac{1}{2}\inf\Bigl\{-(\operatorname{Tr}_k\otimes\tau)(\log C):C\in M_k(\mathcal M)_+^\times,\ (\operatorname{Tr}_k\otimes\tau)\bigl(L_X(\Lambda)^*L_X(\Lambda)C\bigr)=k\Bigr\}.
   \]
   Restricting \(C\) to scalar-matrix covariances \(C_0\otimes 1\) (\(C_0\in M_k(\mathbb C)_+^\times\)) gives the universal matrix-tower operator-scaling upper bound \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)\ge\mathcal P_\tau(\Lambda)\), while allowing block-subordinated covariances over subalgebras \(B\subseteq\mathcal M\) interpolates continuously between free-probability positive-matrix capacity ([C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126)) and discrete-group submodular/amortized heights ([C676](../claims/Yin_C_A0676_v1.md#statement), [C773](../claims/Yin_C_A0773_v1.md#statement)).
2. **Prime-matrix-ideal quantization of \(\Sigma_{\mathrm{aff}}(X;\tau)\) for `(M4)`:**
   By Cohn–Malcolmson–Schofield localization ([Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001), [C814](../claims/Yin_C_A0814_v1.md#statement)), \(\operatorname{rk}_\tau\in\operatorname{epi\text{-}Spec}(\mathcal A)\) holds if and only if \(\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))\in\mathbb Z\) for all \(k\ge 1\) and \(\Lambda\in M_k(\mathbb C)^{n+1}\), which is equivalent to the kernel locus \(\Sigma_{\mathrm{aff}}(X;\tau)=\{\Lambda:\Pi_\tau^{(k)}(\Lambda)\ne 0\}\) being closed under Cohn determinantal sums of non-full matrices (a prime matrix ideal).
   Test whether analytic-differential extremality of \((\mathcal W_{\tau,\varepsilon},\Theta_{\tau,\varepsilon},\Omega^1(\mathcal A))\)—such as vanishing cross-block resolvent leakage between determinantal summands or rank-one cotangent commutator exclusion—characterizes primality of \(\Sigma_{\mathrm{aff}}(X;\tau)\) without presupposing integer trace.
3. **Presentation-limit residue exactness for `(M5)` ([C447](../claims/Yin_C_A0447_v1.md#statement), [C815](../claims/Yin_C_A0815_v1.md#statement)):**
   Along presentation quotients \(\mathcal A_i=\mathbb CF_n/\mathcal I_i\rightarrow\mathcal A=\mathbb CF_n/\mathcal I\), upper semicontinuity gives \(\limsup_{i\rightarrow\infty}\operatorname{Tr}_k(\Pi_{\tau_i}^{(k)}(\Lambda))\le\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))\); exact residue preservation \(\Pi_{\tau_i}^{(k)}(\Lambda)\rightarrow\Pi_\tau^{(k)}(\Lambda)\) holds precisely when the subtracted radial integral \(\int_0^1 u^{-1}\operatorname{Tr}_k(\mathcal W_{\tau_i,u}^{(k)}(\Lambda)-\Pi_{\tau_i}^{(k)}(\Lambda))\,\mathrm du\) is uniformly tight near \(u=0\).

## Central Obstruction and Key Open Points

1. **Correlation deficit \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)-\mathcal P_\tau(\Lambda)\) under non-free relations:**
   On free semicircular or single-Haar models, operator-valued subordination collapses \(M_k(\mathcal M)_+^\times\) optimization onto finite-dimensional matrix cones \(M_k(\mathbb C)_+^\times\), whereas on universal discrete groups ([C561](../claims/Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity), [C787](../claims/Yin_C_A0787_v1.md#statement)) positive integral pencils with \(\mathbb E_k(L^*L)\ge I_k\) still suffer superlinear negative \(\mathcal P_\tau(\Lambda)\), proving that single-level \(M_k(\mathbb C)\) covariances alone cannot bound \(\mathcal P_\tau(\Lambda)\) from below without higher-level Schur lifts.
2. **Separation versus sufficiency on \(\mathcal S_{\mathrm{fa}}(G)\) and \(V_*\):**
   Abstract epic division-ring points \(\operatorname{rk}\in\operatorname{epi\text{-}Spec}(\mathbb CG)\) can coexist with fractional Sylvester ranks inside \(\mathcal P(\mathbb CG)\) ([FSP26-U001](../audits/literature/FSP26/Yin_U001.md#abstract-versus-regular-rank)), so any non-tautological quantization criterion must specifically single out the tracial point \(\operatorname{rk}_\tau\) via its analytic coupling `(A4)` to \(\mathcal P_{\tau,\varepsilon}\) rather than purely algebraic properties of \(\mathcal A\).

## Next Discriminating Step and Decision Conditions

1. **Quantify the lifted matrix-covariance infimum across Schur amplifications:**
   Test whether optimizing scalar-matrix covariances \(C_0\in M_N(\mathbb C)_+^\times\) across bordered Schur amplifications \(N\ge k\) of a fixed pencil \(L_X(\Lambda)\) decreases \(\mathcal P_\tau^{\mathrm{mat}}\) monotonically toward \(\mathcal P_\tau(\Lambda)\) (giving a genuine matrix-tower dual representation for `(M3)`), or remains bounded below by free-field capacity (\(\mathcal P_{\tau_{F_n}}(\Lambda)\)) and therefore separates from \(\mathcal P_\tau(\Lambda)\) on \(\mathrm{BS}(1,2)\) and \(V_*\).
2. **Decision rule:**
   - If Schur-amplified \(M_N(\mathbb C)\) covariances remain locked to free-algebra capacity even after adjoining relation blocks \(L_{\mathrm{rel}}\) of zero rank, record that exact separation theorem for `(M3)` and restrict dual variational representations to Sylvester-rank / affiliated-subspace cones over \(\mathcal P(\mathcal A)\).
   - If adjoining zero-rank relation blocks pulls the Schur-amplified matrix-covariance infimum down to \(\mathcal P_\tau(\Lambda)\) on \(\mathbb Z^2\) and \(\mathrm{BS}(1,2)\), test whether exact attainment characterizes \(\Sigma_{\mathrm{pot}}=\Sigma_{\mathrm{aff}}\) and feeds `(M4)`–`(M5)`.

## Evidence Pointers

- Kernel-shadow NC function \(\Pi_\tau^{(k)}(\Lambda)\), three-tier spectrum, and `(A4)` radial integral formula: [L110](../ledger/Yin_L_A0110_v1.md#candidate-definitions).
- Free-probability matrix capacity versus discrete-group covariance and pencil bounds: [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit), and [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss).
- Sylvester rank maximality and presentation-limit equivalence: [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
