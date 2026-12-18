---
author: Yin
---
# Legendre–Choquet potential duality on the Berkovich–Sylvester spectrum and Zariski-boundary quantization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Test the `Yin_T_A0004` real-problem touchstone on the Berkovich–Sylvester spectrum $\mathcal P(\mathcal A)$ via potential–rank variational duality, non-tautological Zariski-boundary rank quantization $\operatorname{rk}_\tau\in\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)$ on finitely presented $\mathcal S_{\mathrm{fa}}(G)$ groups and $V_*$, and presentation-limit boundary-residue stability. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Staged under Yin_S_A0050 (tracking flexible milestones `(M3)`–`(M5)`); activate after Yin_S_A0051 establishes the scaling-HNN baseline to test Schur-amplified $M_N(\mathbb C)$ covariance infima against height functionals over $\mathcal P(\mathcal A)$ and test Zariski-boundary primality of $\Sigma_{\mathrm{aff}}(X;\tau)=\mathcal Z_{\operatorname{rk}_\tau}(X)$ on $\mathcal S_{\mathrm{fa}}(G)$ and $V_*$. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Integrates the single-matrix Gaussian-covariance infimum (C461), submodular/amortized height dualities (C676 and C773), and unrestricted-pencil superlinear loss obstruction (C787) into variational duality on $\mathcal P(\mathcal A)$. |
| feedback | [Yin_S_A0003](Yin_S_A0003.md#route) | Connects marked presentation-limit rank jumps on $\mathcal S_{\mathrm{fa}}(G)$ word tuples (C814 and C815) and $\mathsf A\Longleftrightarrow(\mathsf A_{\mathrm{fp}}\wedge\mathsf R)$ (C447) to presentation-limit residue stability. |

## Breakthrough Target and Mechanism

This substrategy addresses the potential–rank duality, quantization, and presentation-limit coupling branch of `Yin_T_A0009_v1` (working milestones `(M3)`–`(M5)` in [flexible milestones](../tasks/Yin_T_A0009_v1.md#flexible-milestones)) on the Berkovich–Sylvester spectrum \(\mathcal P(\mathcal A)\) using [L110 v6 Proposition 1](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk) (\(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) and \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras), [L110 v6 Proposition 5(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings) (collapse of external skew-Laurent/semifir embeddings on \(V_*\in\mathcal S_{\mathrm{fa}}\) onto intrinsic Zariski-boundary membership), and \(\Pi_\tau^{(k)}(\Lambda)=\mathbb E_k(\pi_{\ker L_X(\Lambda)})\in M_k(\mathbb C)_+\):
1. **Legendre–Choquet and two-level covariance variational hierarchy ([C461](../claims/Yin_C_A0461_v1.md#statement), [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)):**
   On any injective pencil \(L_X(\Lambda)\), strict concavity of \(\log\) gives the full von Neumann covariance infimum
   \[
    \mathcal P_\tau(\Lambda)=\frac{1}{2}\inf\Bigl\{-(\operatorname{Tr}_k\otimes\tau)(\log C):C\in M_k(\mathcal M)_+^\times,\ (\operatorname{Tr}_k\otimes\tau)\bigl(L_X(\Lambda)^*L_X(\Lambda)C\bigr)=k\Bigr\}.
   \]
   Restricting \(C\) to scalar-matrix covariances \(C_0\otimes 1\) (\(C_0\in M_k(\mathbb C)_+^\times\), matching the metric-transported gauge covariance of `(A1)`) yields the matrix-tower operator-scaling upper envelope \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)\ge\mathcal P_\tau(\Lambda)\), while testing affine/concave envelopes over rank functions \(\rho\in\mathcal P(\mathcal A)\) and affiliated subspace heights connects free-probability positive-matrix capacity ([C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126)) directly to discrete-group height dualities ([C676](../claims/Yin_C_A0676_v1.md#statement), [C773](../claims/Yin_C_A0773_v1.md#statement)).
2. **Zariski-boundary extremality and prime-matrix-ideal quantization:**
   By [L110 v6 Proposition 1](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk) (reinforced by the rational rank-granularity invariance \(\operatorname{rk}_\tau(\mathcal M(\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)))\subseteq\operatorname{rk}_\tau(\mathcal M(\mathcal A))+\mathbb Z\) of [L110 v6 Proposition 4(3)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation) and the \(\mathrm{Hom}(V_*,\mathbb Z)=0\) external-embedding collapse of [L110 v6 Proposition 5(3)–(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings)), \(\operatorname{rk}_\tau\in\operatorname{epi\text{-}Spec}(\mathcal A)\) holds if and only if the analytically marked point \(\operatorname{rk}_\tau\in\mathcal P(\mathcal A)\) lies in the NC Zariski subset \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\), equivalently if and only if its KVV free locus \(\Sigma_{\mathrm{aff}}(X;\tau)=\mathcal Z_{\operatorname{rk}_\tau}(X)=\{\Lambda:\Pi_\tau^{(k)}(\Lambda)\ne 0\}\) is closed under Cohn determinantal sums \(\nabla\) of non-full matrices (making \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\) a division ring equal to \(D_{\mathcal A}=R_{\mathcal A}\)).
   Test non-tautological analytic-differential conditions on \((\mathcal W_{\tau,\varepsilon},\Theta_{\tau,\varepsilon},\Omega^1(\mathcal A))\)—such as Choquet extremality of \(\operatorname{rk}_\tau\) coupled with vanishing KVV tangent rank-one commutator defects—for sufficiency versus separation on \(\mathcal S_{\mathrm{fa}}(G)\) and \(V_*\).
3. **Presentation-limit residue exactness on \(\mathcal P(\mathbb CF_n)\) ([C447](../claims/Yin_C_A0447_v1.md#statement), [C815](../claims/Yin_C_A0815_v1.md#statement)):**
   Along presentation quotients \(\mathcal A_i=\mathbb CF_n/\mathcal I_i\rightarrow\mathcal A=\mathbb CF_n/\mathcal I\) cutting out nested compact convex subsets \(\mathcal P(\mathcal A)\subseteq\mathcal P(\mathcal A_i)\subseteq\mathcal P(\mathbb CF_n)\), upper semicontinuity gives \(\limsup_{i\rightarrow\infty}\operatorname{Tr}_k(\Pi_{\tau_i}^{(k)}(\Lambda))\le\operatorname{Tr}_k(\Pi_\tau^{(k)}(\Lambda))\), and exact convergence \(\operatorname{rk}_{\tau_i}\rightarrow\operatorname{rk}_\tau\) in \(\mathcal P(\mathbb CF_n)\) holds precisely when the `(A4)` radial integrals \(\int_0^1 u^{-1}\operatorname{Tr}_k(\mathcal W_{\tau_i,u}^{(k)}(\Lambda)-\Pi_{\tau_i}^{(k)}(\Lambda))\,\mathrm du\) are uniformly tight near \(u=0\).

## Central Obstruction and Key Open Points

1. **Correlation deficit \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)-\mathcal P_\tau(\Lambda)\) under non-free relations:**
   On free semicircular or single-Haar-unitary models, operator-valued subordination collapses \(M_k(\mathcal M)_+^\times\) optimization onto finite-dimensional matrix cones \(M_k(\mathbb C)_+^\times\), whereas on universal discrete groups ([C561](../claims/Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity), [C787](../claims/Yin_C_A0787_v1.md#statement)) positive integral pencils with \(\mathbb E_k(L^*L)\ge I_k\) still suffer superlinear negative \(\mathcal P_\tau(\Lambda)\), proving that unamplified single-level \(M_k(\mathbb C)\) covariances cannot bound \(\mathcal P_\tau(\Lambda)\) from below.
2. **Distinguishing \(\partial_e\mathcal P(\mathcal A)\setminus\mathcal P_{\mathbb Z}(\mathcal A)\) from \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\):**
   While \(\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) always holds, general rings can possess non-integer extreme points in \(\partial_e\mathcal P(\mathcal A)\) (such as simple matrix rings \(M_d(\mathbb C)\) of rank granularity \(1/d\) or continuous simple regular completions) and abstract Zariski points \(\rho\in\mathfrak X_{\mathrm{Zar}}(\mathbb CG)\) can coexist with \(\operatorname{rk}_{\tau_G}\) ([FSP26-U001](../audits/literature/FSP26/Yin_U001.md#abstract-versus-regular-rank)), so any quantization criterion must specifically force the tracial point \(\operatorname{rk}_\tau\) into \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) via `(A4)`–`(A5)`.

## Next Discriminating Step and Decision Conditions

1. **Test Schur-amplified matrix covariances with adjoined zero-rank relation blocks:**
   Determine whether optimizing scalar-matrix covariances \(C_0\in M_N(\mathbb C)_+^\times\) across bordered Schur amplifications \(L_X(\Lambda)\oplus\bigoplus_q L_{\mathrm{rel},q}\) (adjoining presentation relation pencils such as \(L_{\mathrm{BS}}^{(4)}(b,t)\)) pulls \(\mathcal P_\tau^{\mathrm{mat}}\) down to \(\mathcal P_\tau(\Lambda)\) on \(\mathbb Z^2\) and \(\mathrm{BS}(1,2)\), or remains locked above free-algebra capacity and separates on \(\mathrm{BS}(1,2)\) and \(V_*\).
2. **Decision rule:**
   - If Schur-amplified \(M_N(\mathbb C)\) covariances remain bounded below by free-algebra capacity even when zero-rank relation blocks are adjoined, prove that exact separation theorem and refine working milestone `(M3)` in [flexible milestones](../tasks/Yin_T_A0009_v1.md#flexible-milestones) strictly around rank/height functionals on \(\mathcal P(\mathcal A)\).
   - If adjoining relation blocks recovers \(\mathcal P_\tau(\Lambda)\) on \(\mathbb Z^2\) and \(\mathrm{BS}(1,2)\), test whether exact attainment characterizes \(\Sigma_{\mathrm{pot}}=\Sigma_{\mathrm{aff}}\) and feeds Zariski-boundary quantization.

## Evidence Pointers

- Berkovich–Sylvester spectrum \(\mathcal P(\mathcal A)\), Propositions 1, 4(2)–(3), and 5(3)–(4) (\(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\), \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras, SOT rank lower semicontinuity, rational rank-granularity invariance, equivalence of \(\operatorname{rk}_G\)-preserving division-ring embeddings with integer dimension, and \(\mathcal S_{\mathrm{fa}}\) collapse onto intrinsic Zariski-boundary quantization), kernel-shadow NC function \(\Pi_\tau^{(k)}(\Lambda)\), and `(A4)` radial integral formula: [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture).
- Free-probability matrix capacity versus discrete-group covariance and pencil bounds: [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [C_F0127](../claims/Yin_C_F0127_v1.md#yin_c_f0127), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit), and [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss).
- Sylvester rank maximality and presentation-limit equivalence: [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
