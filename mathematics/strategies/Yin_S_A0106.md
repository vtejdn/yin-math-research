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
| disposition | superseded |
| priority | Superseded on 23 December 2026 under superseded parent [S104](Yin_S_A0104.md#route) by [S110](Yin_S_A0110.md#route) and [S111](Yin_S_A0111.md#route) under [S109](Yin_S_A0109.md#route) ([A0009 v4](../tasks/Yin_T_A0009_v4.md#contract)): after [C1281 v2](../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) settled the \(\mathcal{A}\)-index-free Bloch-ball \(C^*\) noncommutative Gelfand equivalence, standalone operator-algebra section-duality extensions are retired while non-selfadjoint shift/Fredholm asymmetry proceeds in [S110](Yin_S_A0110.md#route) and \(p=2\) versus \(p\neq 2\) symmetry-breaking mechanisms proceed via diagonal intertwining in [S111](Yin_S_A0111.md#route). |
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

1. **Converse axiomatization of \(\operatorname{Spec}(\mathcal{A})\) without pre-given \(\mathcal{A}\) (resolved for unital \(C^*\)-algebras; one axiom-independence question open):**
   In [C1281 v2](../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) (reviewed in [R1235 v2](../audits/reviews/Yin_R_A1235_v2.md#finding); see also [L166](../ledger/Yin_L_A0166_v1.md)), equipping a compact convex space \(K\) with an \(\mathcal{A}\)-index-free Bloch-ball probe bundle \(\mathcal{G}\subseteq\operatorname{Aff}(B^3,K)\) satisfying `(G1)–(G3b)` yields an isometric \(*\)-isomorphism \(\mathcal{A}\xrightarrow{\sim}(\operatorname{Aff}(S(\mathcal{A})),+,\star,*,\lVert\cdot\rVert_{\mathcal{G}(\mathcal{A})})\) and a contravariant categorical equivalence with unital \(C^*\)-algebras, while an elementary tensor-norm bound rules out uniformly bounded bilinear-kernel or complex Borel measure products on \(C(X)\); whether `(G1)+(G2)` alone implies associativity `(G3a)` outside the minimal-probe Bauer-simplex regime remains open.
2. **Converse recognition of valuations on stabilized multiplier-norm spaces:**
   On a general matrix-normed algebra \((\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) lacking an involution, every completely contractive Hilbert-space representation yields a bilateral valuation, but deciding whether *every* bilateral valuation arises from a completely contractive Hilbert-space representation—and whether \(\operatorname{Spec}(\mathcal{A},1,\preceq_{\mathrm{r}}^{\mathrm{nm}},\preceq_{\mathrm{c}}^{\mathrm{nm}})\) recovers all rectangular norms \(\|\cdot\|_{M_{p,n}(\mathcal{A})}\) precisely when \(\mathcal{A}\) satisfies the Blecher–Ruan–Sinclair operator-algebra axioms—is open.
3. **Hilbertian threshold and rectangular operator-space boundary:**
   By [C1268](../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity)–[C1270](../claims/Yin_C_A1270_v1.md#decision-reviewed-cyclic-extension), homogeneous scalar power gauges yield non-empty tracial spectra only at \(p=q=2\), empty stabilized \(\ell^p\) spectra for \(p\ne 2\), and non-unique cyclic extensions at \(p=q\ne 2\); for Ruan operator spaces embedded off-diagonally inside a unital matrix-normed algebra, it remains to classify which rectangular norms survive valuation reconstruction and which collapse under symmetrization.

## Next Discriminating Step and Decision Conditions

Superseded on 23 December 2026 in the redirection from [A0009 v3](../tasks/Yin_T_A0009_v3.md#contract) to [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract): the \(\mathcal{A}\)-index-free Bloch-ball \(C^*\)-duality stands fixed and independently reviewed in [C1281 v2](../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) ([R1235 v2](../audits/reviews/Yin_R_A1235_v2.md#finding)), standalone BRS/operator-space section-duality is dropped, non-stably-finite contraction/Fredholm index enrichments are carried in [S110](Yin_S_A0110.md#route), and Hilbertian \(U(N)\)-to-\(\operatorname{Sym}(N)\) symmetry breaking is carried in [S111](Yin_S_A0111.md#route).

## Evidence Pointers

- Noncommutative Gelfand theorem \(\mathcal{A}\xrightarrow{\sim}\operatorname{Aff}(\operatorname{Spec}(\mathcal{A}))\) and matrix-affine, operator-field, and Gelfand–Naimark companions: [L165](../ledger/Yin_L_A0165_v1.md).
- \(\mathcal{A}\)-index-free Bloch-ball noncommutative Gelfand theorem, tensor-norm obstruction to bilinear-kernel products on \(C(X)\), contravariant categorical equivalence under `(G1)–(G3b)`, Bauer-simplex automatic associativity at \(\mathcal{G}_{\min}(K)\), and \(2\times 2\) sharpness examples: [C1281 v2](../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand), reviewed in [R1235 v2](../audits/reviews/Yin_R_A1235_v2.md#finding), and [L166](../ledger/Yin_L_A0166_v1.md).
- Stabilized multiplier-norm preorders, unstabilized counterexamples, and matrix-level mixed-moment isolation: [C1258 v2](../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) and [L164 v2](../ledger/Yin_L_A0164_v2.md).
- Haagerup \(L^p\) partial-isometry coordinates, power-gauge rigidity, and non-Hilbertian cyclic extension non-uniqueness: [C1259](../claims/Yin_C_A1259_v1.md#decision-reviewed-partial-isometries), [C1268](../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity), [C1269](../claims/Yin_C_A1269_v1.md#decision-reviewed-matrix-powers), and [C1270](../claims/Yin_C_A1270_v1.md#decision-reviewed-cyclic-extension).
