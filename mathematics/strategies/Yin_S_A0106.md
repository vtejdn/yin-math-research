---
author: Yin
---
# Intrinsic multiplication on affine spectral functions and matrix-normed operator-algebra duality at unit scale

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v3](../tasks/Yin_T_A0009_v3.md#contract) | Settle the unit-scale analytic regime (`(WM2)` at \(s=1\)) for unital \(C^*\)-algebras, stabilized matrix-normed algebras, non-selfadjoint operator algebras, and Banach or operator-space geometries. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary analytic branch under [S104](Yin_S_A0104.md#route): recover the associative noncommutative product and all rectangular matrix norms on \(\operatorname{Aff}(\operatorname{Spec}(\mathcal{A}))\) intrinsically from \((V_{\mathrm{r}},V_{\mathrm{c}})\) with a converse characterization of \(C^*\)-spectra, then classify complete isometric reconstruction on stabilized matrix-normed operator algebras and rectangular norm recovery on operator spaces. |
| parent | [Yin_S_A0104](Yin_S_A0104.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0100](Yin_S_A0100.md#route) | Supplies stabilized multiplier-norm spaces \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) and unstabilized counterexamples ([C1258 v2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations), [L164 v2](../ledger/Yin_L_A0164_v2.md)), scalar affine and companion \(C^*\) noncommutative Gelfand representations ([L165](../ledger/Yin_L_A0165_v1.md)), and \(L^p\) gauge-rigidity and cyclic-extension obstructions ([C1259](../claims/Yin_C_A1259_v1.md#decision-reviewed-partial-isometries), [C1268](../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity)–[C1270](../claims/Yin_C_A1270_v1.md#decision-reviewed-cyclic-extension)). |

## Breakthrough Target and Mechanism

1. **Intrinsic noncommutative \(C^*\)-product and rectangular matrix-norm recovery from bilateral resolvent valuations.**
   In [L165](../ledger/Yin_L_A0165_v1.md#scalar-affine-function-representation-and-commutative-specialization), the noncommutative Gelfand map \(\Gamma\colon\mathcal{A}\xrightarrow{\sim}\operatorname{Aff}(\operatorname{Spec}(\mathcal{A}))\) recovers the underlying complex vector space, involution, unit, positive cone, selfadjoint norm, and Jordan product \(a\circ b=\frac{1}{2}(ab+ba)\) (since \(V_{\mathrm{c}}(\varnothing,a)=\Gamma(a^*a)(V)\) and \(V_{\mathrm{r}}(\varnothing,a)=\Gamma(aa^*)(V)\) agree on \(\Gamma(a\circ b)\) by polarization, whereas \(\Gamma([a,b])\) distinguishes left from right order only at higher matrix Pencil evaluations).
   Crucially, unlike the bare compact convex state space \(S(\mathcal{A})\)—where \(\mathcal{A}\) and \(\mathcal{A}^{\mathrm{op}}\) have affinely homeomorphic state spaces and thus require an external Alfsen–Shultz orientation to separate \(ab\) from \(ba\)—each point \(V=(V_{\mathrm{r}},V_{\mathrm{c}})\in\operatorname{Spec}(\mathcal{A})\) carries evaluations on all finite rectangular matrix pairs \((A,B)\).
   Applying the bi-degree Taylor isolation on \(2\times 2\) and \((m+1)\times(m+1)\) block matrices from [L164 v2](../ledger/Yin_L_A0164_v2.md#valuations-on-the-scalar-contraction-space-and-matrix-level-injectivity) directly to \(V_{\mathrm{c}}(zP+wQ,C)\) and \(V_{\mathrm{r}}(A',B')\) extracts \(\varphi(c^*ab)=\Gamma(c^*ab)(V)\) for all \(a,b,c\in\mathcal{A}\), determining \(\Gamma(ab)\in\operatorname{Aff}(\operatorname{Spec}(\mathcal{A}))\) uniquely by taking \(c=1\) (or testing against all \(c\)) and recovering \(\|A\|_{M_{p,n}(\mathcal{A})}\) from matrix-amplified supremal quadratic costs without introducing external matrix state spaces \(\mathbf{S}(\mathcal{A})\) or Hilbert spaces \(\mathcal{H}_\varphi\).
2. **Duality for stabilized matrix-normed algebras and non-selfadjoint operator algebras.**
   For a matrix-normed unital complex algebra \(\mathcal{A}\) satisfying \(\|\Pi\|\le 1\) on partial permutation matrices, the stabilized multiplier-norm space \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) is compatible and agrees with \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{qu}},\preceq_{\mathrm{c}}^{\mathrm{qu}})\) whenever \(\mathcal{A}\) is a \(C^*\)-algebra ([L164 v2](../ledger/Yin_L_A0164_v2.md#compatible-matrix-normed-algebras-two-unstabilized-counterexamples-c-coincidence-and-shilov-localization)).
   When \(\mathcal{A}\) is a concrete or Blecher–Ruan–Sinclair unital operator algebra, completely contractive representations into \(\mathcal{B}(\mathcal{H})\) induce bilateral valuations on \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) whose extremal Shilov-boundary points localize inside \(\operatorname{Spec}(C^*_{\mathrm{env}}(\mathcal{A}))\), providing a candidate complete isometric section characterization of \(\mathcal{A}\subseteq\operatorname{Aff}_{\mathrm{cb}}(\operatorname{Spec}(\mathcal{A}))\) alongside sharp counterexamples for non-operator matrix-normed algebras.

## Central Obstruction and Key Open Points

1. **Converse axiomatization of \(\operatorname{Spec}(\mathcal{A})\) without pre-given \(\mathcal{A}\):**
   In the forward direction \(\operatorname{Spec}(\mathcal{A})\subseteq\mathbb{R}^{\mathcal{D}_{\mathrm{r}}(\mathcal{A})\sqcup\mathcal{D}_{\mathrm{c}}(\mathcal{A})}\) is indexed by matrices over \(\mathcal{A}\); a genuine non-tautological converse theorem must formulate an abstract compact convex space \(K\) equipped with an intrinsic matrix-resolvent calculus on \(\operatorname{Aff}(K)\) (replacing \(\mathcal{A}\)-indexed coordinates by resolvent operations on matrices over \(\operatorname{Aff}(K)\)) and prove that its axioms characterize unital \(C^*\)-algebras up to \(*\)-isometry, comparing directly with Alfsen–Shultz state-space axioms.
2. **Converse recognition of valuations on stabilized multiplier-norm spaces:**
   On a general matrix-normed algebra \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) lacking an involution, every completely contractive Hilbert-space representation yields a bilateral valuation, but deciding whether *every* bilateral valuation arises from a completely contractive Hilbert-space representation—and whether \(\operatorname{Spec}(\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) recovers all rectangular norms \(\|\cdot\|_{M_{p,n}(\mathcal{A})}\) precisely when \(\mathcal{A}\) satisfies the Blecher–Ruan–Sinclair operator-algebra axioms—is open.
3. **Hilbertian threshold and rectangular operator-space boundary:**
   By [C1268](../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity)–[C1270](../claims/Yin_C_A1270_v1.md#decision-reviewed-cyclic-extension), homogeneous scalar power gauges yield non-empty tracial spectra only at \(p=q=2\), empty stabilized \(\ell^p\) spectra for \(p\ne 2\), and non-unique cyclic extensions at \(p=q\ne 2\); for Ruan operator spaces embedded off-diagonally inside a unital matrix-normed algebra, it remains to classify which rectangular norms survive valuation reconstruction and which collapse under symmetrization.

## Next Discriminating Step and Decision Conditions

1. Write down the explicit \(2\times 2\) pencil formula extracting \(\Gamma(ab)(V)\) for \(a,b\in\mathcal{A}\) directly from \((V_{\mathrm{r}},V_{\mathrm{c}})\) on \(\operatorname{Spec}(\mathcal{A})\), verify on \(M_{2,2}(\mathbb{C})\) versus \(M_{2,2}(\mathbb{C})^{\mathrm{op}}\) that the valuation data reverse orientation automatically without external labels, and formulate and prove the intrinsic converse theorem on compact convex spaces equipped with a matrix-resolvent map on \(\operatorname{Aff}(K)\).
2. Test \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) on the upper-triangular matrix algebra \(\mathcal{T}_2(\mathbb{C})\), the disc algebra \(A(\mathbb{D})\), and a non-operator Banach algebra (such as \(\ell^1(\mathbb{Z}_3)\) or a Pisier/blecher-fail finite-dimensional matrix-normed algebra) to determine whether supremal valuation bounds recover all rectangular matrix norms if and only if \(\mathcal{A}\) is completely isometric to a unital operator algebra.

## Evidence Pointers

- Noncommutative Gelfand theorem \(\mathcal{A}\xrightarrow{\sim}\operatorname{Aff}(\operatorname{Spec}(\mathcal{A}))\) and matrix-affine, operator-field, and Gelfand–Naimark companions: [L165](../ledger/Yin_L_A0165_v1.md).
- Stabilized multiplier-norm preorders, unstabilized counterexamples, and matrix-level mixed-moment isolation: [C1258 v2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) and [L164 v2](../ledger/Yin_L_A0164_v2.md).
- Haagerup \(L^p\) partial-isometry coordinates, power-gauge rigidity, and non-Hilbertian cyclic extension non-uniqueness: [C1259](../claims/Yin_C_A1259_v1.md#decision-reviewed-partial-isometries), [C1268](../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity), [C1269](../claims/Yin_C_A1269_v1.md#decision-reviewed-matrix-powers), and [C1270](../claims/Yin_C_A1270_v1.md#decision-reviewed-cyclic-extension).
