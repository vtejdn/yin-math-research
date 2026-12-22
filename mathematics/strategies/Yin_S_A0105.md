---
author: Yin
---
# Face-specialization stalk sheaves, unbounded states, and bare-algebra duality across zero and unit scales

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v3](../tasks/Yin_T_A0009_v3.md#contract) | Settle the bare algebraic regime (`(WM1)`) across zero scale (\(s=0\)) and unit scale (\(s=1\)) for unital associative rings \(\mathcal{R}\), unital complex algebras \(\mathcal{A}\) without involution, and unital complex \(*\)-algebras \(\mathcal{A}\) without norm or topology. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary algebraic branch under [S104](Yin_S_A0104.md#route): classify global-section reconstruction \(\mathcal{R}\xrightarrow{\sim}\varprojlim U_\rho\) versus Cohn localizations \(\mathcal{R}_{\Sigma_\rho}\) and explicit separating counterexamples at \(s=0\), and determine how unbounded bilateral valuations and Positivstellensatz or growth data reconstruct bare complex algebras and bare complex \(*\)-algebras at \(s=1\). |
| parent | [Yin_S_A0104](Yin_S_A0104.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0050](Yin_S_A0050.md#route) | Supplies rational-closure division stalks \(U_\rho\) ([C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts)) and Noetherian primary Artinian rank decompositions ([C1036](../claims/Yin_C_A1036_v1.md#statement)). |
| feedback | [Yin_S_A0100](Yin_S_A0100.md#route) | Supplies the \(s=0\) partial-permutation bootstrap to \(\mathcal{P}(\mathcal{R})\), unbounded complementarity defects on \(\mathbb{C}[x]\), and monoid state duality ([C1258 v2](../claims/Yin_C_A1258_v2.md#statement)), together with complex-scalar contraction spaces \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{sc}},\preceq_{\mathrm{c}}^{\mathrm{sc}})\) ([L164 v2](../ledger/Yin_L_A0164_v2.md)). |

## Breakthrough Target and Mechanism

1. **Convex face-specialization presheaves at zero scale (\(s=0\)).**
   On any unital associative ring \(\mathcal{R}\), \(\operatorname{Spec}(\mathcal{R},0,\preceq_{\mathrm{r}}^{\mathrm{ex}},\preceq_{\mathrm{c}}^{\mathrm{ex}})\cong\operatorname{Spec}_{\mathrm{tr}}(\mathcal{R},0,\preceq_{\mathrm{r}}^{\mathrm{ex}},\preceq_{\mathrm{c}}^{\mathrm{ex}})\cong\mathcal{P}(\mathcal{R})\) is a compact convex set of normalized Sylvester matrix ranks ([C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), [C1258 v2](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality)).
   Whenever \(\sigma\trianglelefteq\rho\) in the intrinsic convex face preorder (\(\rho=t\sigma+(1-t)\tau\) for some \(t\in(0,1]\) and \(\tau\in\mathcal{P}(\mathcal{R})\)), nonnegativity of rank forces \(\Sigma_\rho:=\{M\in M_{n,n}(\mathcal{R}):\rho(M)=n\}\subseteq\Sigma_\sigma\) and \(\ker\rho\subseteq\ker\sigma\), inducing canonical specialization morphisms \(\widetilde{\pi}_{\rho\rightarrow\sigma}\colon\mathcal{R}_{\Sigma_\rho}\rightarrow\mathcal{R}_{\Sigma_\sigma}\) between unquotiented Cohn universal localizations and \(\pi_{\rho\rightarrow\sigma}\colon U_\rho\rightarrow U_\sigma\) between quotiented rational-closure stalks ([C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts)).
   Interior mixtures recover local integrity conditions that extreme points alone obliterate: on a commutative integral domain \(\mathcal{R}\), the midpoint \(\rho=\frac{1}{2}\rho_{\mathrm{gen}}+\frac{1}{2}\rho_{\mathfrak{m}}\) has \(\Sigma_\rho=\{M:\det M\notin\mathfrak{m}\}\) and \(U_\rho=\mathcal{R}_{\mathfrak{m}}\), while on a free algebra \(\mathbb{C}\langle x_1,\dots,x_g\rangle\) compatibility across \(\frac{1}{2}\rho_{\mathrm{free}}+\frac{1}{2}\rho_X\) (\(X\in M_{k,k}(\mathbb{C})^g\)) cuts out polynomials inside the free field \(U_{\rho_{\mathrm{free}}}\).
2. **Unbounded bilateral valuations on bare complex algebras and bare complex \(*\)-algebras at unit scale (\(s=1\)).**
   Equipping a bare unital complex \(*\)-algebra \(\mathcal{A}\) with \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{qu}},\preceq_{\mathrm{c}}^{\mathrm{qu}})\) or a bare unital complex algebra \(\mathcal{A}\) without involution with \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{sc}},\preceq_{\mathrm{c}}^{\mathrm{sc}})\) ([L164 v2](../ledger/Yin_L_A0164_v2.md#complex-scalar-contraction-preorders-and-restriction-from-the-universal-free-star-envelope)) admits unbounded bilateral valuations \(V=(V_{\mathrm{r}},V_{\mathrm{c}})\) whose zero-cost kernels detect one-sided left and right ideals invisible to every Sylvester rank—for example, the Fock-vacuum state on the Weyl/CCR \(*\)-algebra annihilates the left ideal \(\mathcal{A}a\) while \(aa^*-a^*a=1\), separating \(A_1(\mathbb{C})\) from its Ore division ring \(D_1(\mathbb{C})\).
   Combining unbounded GNS/quadratic valuations (including essential-selfadjointness complementarity defects in [C1258 v2](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality)) with polynomial-growth or Archimedean/Schmüdgen-Putinar Positivstellensatz structure on \(\operatorname{Spec}(\mathcal{A})\) tests how to cut out the bare algebra \(\mathcal{A}\) inside analytic completions, and tests universal free \(*\)-envelope extension \(\mathcal{A}\hookrightarrow\mathcal{A}_{\mathrm{u}}^*\) for bare complex algebras without involution.

## Central Obstruction and Key Open Points

1. **Three sharp \(s=0\) obstructions to bare-ring reconstruction:**
   - *Non-stably-finite collapse:* Rings violating stable finiteness can have \(\mathcal{P}(\mathcal{R})=\varnothing\) (for instance \(\operatorname{End}_k(V)\) for infinite-dimensional \(V\)), losing all \(s=0\) spectral data.
   - *Rank-zero nilpotent invisibility:* Although commutative Noetherian rings embed faithfully into \(\prod_\rho U_\rho\) via primary Artinian ranks ([C1036](../claims/Yin_C_A1036_v1.md#statement)), non-Noetherian rings with divisibly nilpotent radicals—such as \(R_1=\mathbb{C}[t^q:q\in\mathbb{Q}_{\ge 0}]/(t^q:q>1)\) versus \(R_2=R_1/(t^1)\), which are non-isomorphic via \(\operatorname{Ann}(\mathfrak{m})\)—share identical singleton \(\mathcal{P}\) and identical quotiented stalk \(U_\rho\cong\mathbb{C}\), whereas unquotiented Cohn localization \(\mathcal{R}_{\Sigma_\rho}\) retains \(t^1\ne 0\).
   - *One-sided pole blindness on simple domains:* On a simple left Noetherian domain such as the first Weyl algebra \(A_1(\mathbb{C})\subsetneq D_1(\mathbb{C})\), every nonzero finitely generated module is torsion-free of integral Goldie rank so \(\mathcal{P}(A_1(\mathbb{C}))=\mathcal{P}(D_1(\mathbb{C}))=\{\rho_{\mathrm{Ore}}\}\) is a singleton and even unquotiented Cohn localization gives \(D_1(\mathbb{C})\) for both rings.
2. **State-less and radical obstructions on bare \(*\)-algebras and \(\mathbb{C}\)-algebras at \(s=1\):**
   A bare unital complex \(*\)-algebra need not admit any positive state (for example \(\mathbb{C}\langle u,u^*\rangle/(1+u^*u)\) has \(\operatorname{Spec}=\varnothing\) at \(s=1\) while remaining nontrivial at \(s=0\)), and \(*\)-radicals vanishing in all positive-semidefinite GNS representations obstruct faithful reconstruction at \(s=1\) unless nilpotent bounded matrix representations or cross-scale \(s=0\) data intervene.
3. **Converse characterization of stalked convex rank spaces and unbounded \(s=1\) valuation spaces:**
   An abstract compact convex set equipped with ring-valued stalks over its face preorder needs intrinsic matrix-realizability and determinant-patching axioms to characterize when its global sections \(\varprojlim U_\rho\) realize the given rank space without extra phantom ranks, and the converse extension problem from \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{sc}},\preceq_{\mathrm{c}}^{\mathrm{sc}})\) to \(\mathcal{A}_{\mathrm{u}}^*\) ([L164 v2](../ledger/Yin_L_A0164_v2.md#valuations-on-the-scalar-contraction-space-and-matrix-level-injectivity)) remains open even for bounded tracial valuations.

## Next Discriminating Step and Decision Conditions

1. Prove the exact commutative and free-algebra baseline theorem at \(s=0\): determine whether \(\mathcal{R}\xrightarrow{\sim}\varprojlim_{(\mathcal{P}(\mathcal{R}),\trianglelefteq)} U_\rho\) holds for every commutative integrally closed (or Noetherian) ring and for free algebras \(\mathbb{C}\langle x_1,\dots,x_g\rangle\), while recording the explicit verified separating pairs \((R_1,R_2)\) (for \(U_\rho\) versus \(\mathcal{R}_{\Sigma_\rho}\)) and \((A_1(\mathbb{C}),D_1(\mathbb{C}))\) (for all \(s=0\) Sylvester-rank invariants).
2. At \(s=1\), test unbounded bilateral valuations on bare finitely generated complex \(*\)-algebras (starting with \(\mathbb{C}[x]\), universal unitary/polynomial \(*\)-algebras, and the CCR/Weyl \(*\)-algebra) to determine whether sections continuous and polynomially bounded across all GNS valuations reconstruct \(\mathcal{A}/\operatorname{rad}_*(\mathcal{A})\) and separate \(A_1(\mathbb{C})\) from \(D_1(\mathbb{C})\), and decide whether every bounded tracial valuation on \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{sc}},\preceq_{\mathrm{c}}^{\mathrm{sc}})\) extends to \(\mathcal{A}_{\mathrm{u}}^*\).
3. Compare \((s=0,s=1)\) jointly on \(\mathbb{C}\langle u,u^*\rangle/(1+u^*u)\) and \(A_1(\mathbb{C})\) to establish bidirectionally irreducible separation between zero-scale and unit-scale bare-algebra spectra.

## Evidence Pointers

- Zero-scale Sylvester rank spectrum, partial-permutation bootstrap, and rational-closure division stalks: [C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts), [C1186 v2](../claims/Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), and [C1258 v2](../claims/Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality).
- Primary Artinian rank decompositions on Noetherian algebras: [C1036](../claims/Yin_C_A1036_v1.md#statement).
- Unit-scale complex-scalar contraction preorders, universal free \(*\)-envelope restriction, and matrix-level mixed-moment injectivity on bare complex algebras: [L164 v2](../ledger/Yin_L_A0164_v2.md).
- Two-stage analysis of \(\mathcal{R}\)-index-free spectral targets across \(s=0\) and \(s=1\), collapse and blowup counterexamples on bare \(K(\mathcal{R})\) and Goodearl–Handelman monoids \(\mathcal{K}(\mathcal{R})\), and necessity of an index-free convex-face stalk presheaf \((K,\trianglelefteq,\mathcal{U})\) at zero scale: [L166](../ledger/Yin_L_A0166_v1.md).
