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
| disposition | paused |
| priority | Staged in reserve under Yin_S_A0050 for open milestone `(N3)` after C845, C846, C849, C851, C857, C858, and C874 v2 settled fixed-alphabet covariance non-identifiability, presentation limits, factorial resolution, and operator-coefficient free-sum variational minima; after C1222 refuted `-C'k` on boundedly invertible row/column-sum-$\le 3$ pencils over $V_*$ (C773), active Touchstone `T3` bounds on free extensions $G*\mathbb Z$ (C692 and C736) and fixed-size singular-tail costs proceed in Yin_S_A0042 and Yin_S_A0049 via L163 conditional submodularity. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Integrates the single-matrix Gaussian-covariance infimum (C461), submodular/amortized height dualities (C676 and C773), and unrestricted-pencil superlinear loss obstruction (C787) into variational duality on $\mathcal P(\mathcal A)$. |
| feedback | [Yin_S_A0003](Yin_S_A0003.md#route) | Connects marked presentation-limit rank jumps on $\mathcal S_{\mathrm{fa}}(G)$ word tuples (C814 and C815) and $\mathsf A\Longleftrightarrow(\mathsf A_{\mathrm{fp}}\wedge\mathsf R)$ (C447) to presentation-limit residue stability. |

## Breakthrough Target and Mechanism

This substrategy addresses the potential–rank duality, quantization, and presentation-limit coupling branch of `Yin_T_A0009_v1` (working milestones `(M3)`–`(M5)` in [flexible milestones](../tasks/Yin_T_A0009_v1.md#flexible-milestones)) on the Berkovich–Sylvester spectrum \(\mathcal P(\mathcal A)\) using [L110 v6 Proposition 1](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk) (\(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) and \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras), [L110 v6 Proposition 5(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings) (collapse of external skew-Laurent/semifir embeddings on \(V_*\in\mathcal S_{\mathrm{fa}}\) onto intrinsic Zariski-boundary membership), and \(\Pi_\tau^{(k)}(\Lambda)=\mathbb E_k(\pi_{\ker L_X(\Lambda)})\in M_k(\mathbb C)_+\):
1. **Legendre–Choquet and two-level covariance variational hierarchy ([C461](../claims/Yin_C_A0461_v1.md#statement), [C_F0126 v1](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [C_F0126 v2](../claims/Yin_C_F0126_v2.md#decision-isolated-review-v2-20261211), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)):**
   On any injective pencil \(L_X(\Lambda)\), strict concavity of \(\log\) gives the full von Neumann covariance infimum
   \[
    \mathcal P_\tau(\Lambda)=\frac{1}{2}\inf\Bigl\{-(\operatorname{Tr}_k\otimes\tau)(\log C):C\in M_k(\mathcal M)_+^\times,\ (\operatorname{Tr}_k\otimes\tau)\bigl(L_X(\Lambda)^*L_X(\Lambda)C\bigr)=k\Bigr\}.
   \]
   Restricting \(C\) to scalar-matrix covariances \(C_0\otimes 1\) (\(C_0\in M_k(\mathbb C)_+^\times\), matching the metric-transported gauge covariance of `(A1)`) yields the matrix-tower operator-scaling upper envelope \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)\ge\mathcal P_\tau(\Lambda)\), while testing affine/concave envelopes over rank functions \(\rho\in\mathcal P(\mathcal A)\) and affiliated subspace heights connects free-probability positive-matrix capacity ([C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126)) directly to discrete-group height dualities ([C676](../claims/Yin_C_A0676_v1.md#statement), [C773](../claims/Yin_C_A0773_v1.md#statement)).
2. **Zariski-boundary extremality and prime-matrix-ideal quantization:**
   In [L110 v6](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk) the prime matrix ideal test concerns the rank on the whole algebra.
   The earlier proposed use of only unstarred singular pencils needs a separate check that Schur linearization reaches that algebra.
   For a general star generating tuple, the adjoints may be missing from the unstarred algebra.
   Keep the algebraic alphabet explicit on every application.
   Test non-tautological analytic-differential conditions on \((\mathcal W_{\tau,\varepsilon},\Theta_{\tau,\varepsilon},\Omega^1(\mathcal A))\)—such as Choquet extremality of \(\operatorname{rk}_\tau\) coupled with vanishing KVV tangent rank-one commutator defects and uniform pencil-realization size thresholds \(\delta_n\) bridging the stalk rank-metric completion \(\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}\) ([C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation), with arbitrary-deficit subprojection propagation and fixed-size separation formulated in partially reviewed `open` [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review)) to exact division-ring stalks \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)=D_{\mathcal A}=R_{\mathcal A}\)—for sufficiency versus separation on \(\mathcal S_{\mathrm{fa}}(G)\), the universal group \(U\) of [C413](../claims/Yin_C_A0413_v1.md#statement), and \(V_*\).
3. **Presentation-limit residue exactness on \(\mathcal P(\mathbb CF_n)\) ([C447](../claims/Yin_C_A0447_v1.md#statement), [C815](../claims/Yin_C_A0815_v1.md#statement)):**
   Along increasing presentations with convergent marked traces, test a fixed matrix with its uniformly bounded norm.
   Upper semicontinuity of nullity gives only one bound.
   The original proposal that logarithmic tightness is necessary for rank convergence fails by [C845](../claims/Yin_C_A0845_v1.md#decision-reviewed-logarithm-limits).
   The radial correction itself tests convergence of ranks.
   Its integral against \(du/u\) tests convergence of logarithms when ranks converge and the limiting omitted logarithm is finite.

## Central Obstruction and Key Open Points

1. **Correlation deficit \(\mathcal P_\tau^{\mathrm{mat}}(\Lambda)-\mathcal P_\tau(\Lambda)\) under non-free relations:**
   On free semicircular or single-Haar-unitary models, operator-valued subordination collapses \(M_k(\mathcal M)_+^\times\) optimization onto finite-dimensional matrix cones \(M_k(\mathbb C)_+^\times\), whereas on universal discrete groups ([C561](../claims/Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity), [C787](../claims/Yin_C_A0787_v1.md#statement)) positive integral pencils with \(\mathbb E_k(L^*L)\ge I_k\) still suffer superlinear negative \(\mathcal P_\tau(\Lambda)\), proving that unamplified single-level \(M_k(\mathbb C)\) covariances cannot bound \(\mathcal P_\tau(\Lambda)\) from below.
2. **Distinguishing \(\partial_e\mathcal P(\mathcal A)\setminus\mathcal P_{\mathbb Z}(\mathcal A)\) from \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\):**
   While \(\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) always holds, general rings can possess non-integer extreme points in \(\partial_e\mathcal P(\mathcal A)\) (such as simple matrix rings \(M_d(\mathbb C)\) of rank granularity \(1/d\) or continuous simple regular completions) and abstract Zariski points \(\rho\in\mathfrak X_{\mathrm{Zar}}(\mathbb CG)\) can coexist with \(\operatorname{rk}_{\tau_G}\) ([FSP26-U001](../audits/literature/FSP26/Yin_U001.md#abstract-versus-regular-rank)), so any quantization criterion must specifically force the tracial point \(\operatorname{rk}_\tau\) into \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) via `(A4)`–`(A5)`.

## Next Discriminating Step and Decision Conditions

[C846](../claims/Yin_C_A0846_v1.md#decision-reviewed-covariance) settles the fixed-alphabet test.
The entire rank point and all expected scalar Gram matrices on a finite alphabet can agree while the logarithm varies down to minus infinity.
[C845](../claims/Yin_C_A0845_v1.md#decision-reviewed-logarithm-limits) separates the radial tests on increasing canonical presentations.
[C849](../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) and [C851](../claims/Yin_C_A0851_v1.md#decision-reviewed-free-center) show what is recovered by the trace decomposition and why it need not be continuous even at fixed division rank.
[C857](../claims/Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) supplies a scalar criterion for commuting arrays.
[C858](../claims/Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) rules out using unstarred primality alone for the full marked star algebra.

Resume the height question if a proposed family controls the small positive singular tail beyond the ranks and any fixed alphabet of scalar covariances.
The next test is the comparison in C846 for the same alphabet, followed by C855 if the proposal uses a continuous choice of logarithmic measure.
No subordinate strategy is on hold here.

## Evidence Pointers

- Berkovich–Sylvester spectrum \(\mathcal P(\mathcal A)\), Propositions 1, 4(2)–(3), and 5(3)–(4) (\(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\), \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras, SOT rank lower semicontinuity, rational rank-granularity invariance, equivalence of \(\operatorname{rk}_G\)-preserving division-ring embeddings with integer dimension, and \(\mathcal S_{\mathrm{fa}}\) collapse onto intrinsic Zariski-boundary quantization), kernel-shadow NC function \(\Pi_\tau^{(k)}(\Lambda)\), and `(A4)` radial integral formula: [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture).
- Free-probability matrix capacity versus discrete-group covariance and pencil bounds: [C_F0126 v1](../claims/Yin_C_F0126_v1.md#yin_c_f0126), [C_F0126 v2](../claims/Yin_C_F0126_v2.md#decision-isolated-review-v2-20261211), [C_F0127 v1](../claims/Yin_C_F0127_v1.md#yin_c_f0127), [C_F0127 v4](../claims/Yin_C_F0127_v4.md#decision-isolated-review-v4-20261211), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss), and [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths).
- Sylvester rank maximality, stalk rank-closure subprojections, coordinate-free conditional submodularity, and presentation-limit equivalence: [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation), [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review), [C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures), [C1058](../claims/Yin_C_A1058_v1.md#decision-reviewed-relative-product), [L163 v1](../ledger/Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities), [L163 v2](../ledger/Yin_L_A0163_v2.md#limits-and-the-scope-of-the-reductions), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
