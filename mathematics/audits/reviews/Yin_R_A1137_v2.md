---
author: Yin
---

# Independent targeted recheck of symmetric noncommutative spaces, bilateral valuations and tracial valuations

## Finding

At 2026-12-22T00:07 UTC I found that the [argument of C1186 v2](../../claims/Yin_C_A1186_v2.md#argument) establishes its full [statement](../../claims/Yin_C_A1186_v2.md#statement).
I checked `mathematics/claims/Yin_C_A1186_v2.md` at Git blob `fb407917de0061a412cbbfc796797f6c056aba8d` against [C1186 v1](../../claims/Yin_C_A1186_v1.md#statement) at Git blob `aa1906cae0055844ced839044d3d28ffd8fc329d` and the prior independent review [R1137 v1](Yin_R_A1137_v1.md#finding).
All defects and omissions identified in R1137 v1 are completely resolved in C1186 v2, and no new gaps or boundary exceptions arise.
This finding concerns C1186 v2 alone and makes no completion claim for any Task.

I performed this targeted gap-repair recheck for Yin in the same isolated independent reviewer context that produced R1137 v1, having taken no part in developing C1186 v1 or authoring the repair in C1186 v2.
Following the targeted recheck arrangement, I compared the full diff between C1186 v1 and C1186 v2 against the findings of [R1137 v1](Yin_R_A1137_v1.md#order-preservation-failure-in-item-1-and-missing-converse-step-in-item-4), inspected every modified passage of `## Statement` and `## Argument` and its interfaces with [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) and [C1068](../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems), and skipped automatic loading of profile guidance, terminology and shared coordination lists.
Direct byte-level comparison confirmed that all other passages of `## Statement` and `## Argument` in C1186 v2 are unchanged from C1186 v1, so the independent verification of those unchanged sections and of all six declared dependencies in [R1137 v1](Yin_R_A1137_v1.md#finding) continues to apply at its recorded scope and combines with the checks below to provide whole-argument independent coverage of C1186 v2.

### Verification of the repaired statement and argument passages

1. **Affine homeomorphism, empty-fitting order and discrete full pointwise order in Example A (Statement Item 1 and end of first proof subsection).**
   Item 1 now states that \(\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) is in affine homeomorphism (with the pointwise topologies) with the normalized Sylvester matrix ranks \(r\) on \(A\) via (14) and \(r(M)=V_{\mathrm{L}}(\varnothing,M)=V_{\mathrm{R}}(\varnothing,M)\), that the pointwise partial order \(r_1\le r_2\) on normalized Sylvester ranks corresponds under this bijection to pointwise comparison \(V_{\mathrm{L}}^{(1)}(\varnothing,M)\le V_{\mathrm{L}}^{(2)}(\varnothing,M)\) (equivalently \(V_{\mathrm{R}}^{(1)}(\varnothing,M)\le V_{\mathrm{R}}^{(2)}(\varnothing,M)\)) on empty-fitting evaluations, and that the full pointwise partial order on \(\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) is discrete.
   Each coordinate in (14) is a difference of two rank evaluations and each rank evaluation is a single empty-fitting coordinate of \(V\), establishing affineness and bicontinuity in the pointwise topologies as well as the empty-fitting order equivalence.
   For every \(p,n\ge 0\) and every \(M\in M_{p,n}(A)\) (including empty dimensions \(p=0\) or \(n=0\), where \(I_0=\varnothing_{0,0}\) has \(r(I_0)=0\)), the factorizations \(I_p=(M\ \,I_p)\binom{0_{n,p}}{I_p}\) and \((M\ \,I_p)=I_p(M\ \,I_p)\) over \(A\) give \(r(M\ \,I_p)=r(I_p)=p\) and hence \(V_{\mathrm{L}}(M,I_p)=p-r(M)\).
   Consequently, \(V^{(1)}\le V^{(2)}\) pointwise on \(\mathcal D_{\mathrm{L}}(A)\sqcup\mathcal D_{\mathrm{R}}(A)\) forces both \(r_1(M)\le r_2(M)\) at \((\varnothing,M)\) and \(p-r_1(M)\le p-r_2(M)\) at \((M,I_p)\) for every \(M\in\operatorname{Mat}(A)\), yielding \(r_1=r_2\) and \(V^{(1)}=V^{(2)}\) (with the zero ring \(1_A=0_A\) vacuous since both spaces are empty).
2. **Explicit scalar-bound quantifiers and adjoint bound translation in Item 3 (Statement Item 3 and third proof subsection).**
   The first Example B bullet of Item 3 now specifies explicitly that the left bound \(V(ab)\le V(R_a b)\) (\(b\in A\)) holds for each \(a\in A\) and some \(R_a>0\), and that the right bound \(V(ba)\le V(R'_a b)\) (\(b\in A\)) holds for each \(a\in A\) and some \(R'_a>0\), matching [C1059 (3)](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems).
   In the proof, for \(V^*(M):=V(M^*)\) and real \(R'_a>0\), the identities \(V(ba)=V((a^*b^*)^*)=V^*(a^*b^*)\) and \(V(R'_a b)=V((R'_a b^*)^*)=V^*(R'_a b^*)\) translate \(V(ba)\le V(R'_a b)\) (\(b\in A\)) exactly into \(V^*(a^*b^*)\le V^*(R'_a b^*)\) with \(R_{a^*}=R'_a>0\) as \(b^*\) ranges over \(A\) and \(a^*\) ranges over \(A\).
3. **Bounded tracial integration criterion and small-scale differentiation converse for (17) (Statement Item 4 and fourth proof subsection).**
   Item 4 now specifies in parentheses that a bounded tracial valuation \(V_{\mathrm{tr}}\) in Example B means a tracial valuation satisfying \(V_{\mathrm{tr}}(ab)\le V_{\mathrm{tr}}(R_a b)\) for each \(a\in A\) and some \(R_a>0\), aligning the terminology of Item 4 unambiguously with Item 3 and [C1059](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems).
   In the forward ("only if") direction, when \(V\) is bounded and \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) on \(A\), \(\varphi\) is a bounded-GNS tracial state, and [C1068 (5)](../../claims/Yin_C_A1068_v1.md#when-a-single-potential-suffices) identifies the first integral in (17) with \(V_{\mathrm{tr}}(C)=\mathrm t_p\log(I_p+CC^*)/\log 2=\mathrm t_n\log(I_n+C^*C)/\log 2\), which satisfies \(V_{\mathrm{tr}}(ab)\le V_{\mathrm{tr}}(\|\pi_\varphi(a)\|b)\) (and hence \(V_{\mathrm{tr}}(ab)\le V_{\mathrm{tr}}(R_a b)\) for any \(R_a>0\) with \(R_a\ge\|\pi_\varphi(a)\|\), including when \(\pi_\varphi(a)=0\)), recovers \(V_{\mathrm{L}}\) by differentiation at zero, and equals the second integral via \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\) and \(V_{\mathrm{tr}}(C^*)=V_{\mathrm{tr}}(C)\).
   In the newly added converse ("if") direction, assuming \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) is a bounded valuation with bounded-GNS state \(\varphi\) and \(V_{\mathrm{tr}}\) in (17) is a bounded tracial valuation with bounded-GNS tracial state \(\tau\) from [C1059 (4)](../../claims/Yin_C_A1059_v1.md#recognition), evaluating (16) on \((\sqrt{th}\,x,\sqrt h\,x)\) for \(x\in A\) and \(h>0\) gives
   \[
    \frac{\log 2}{h}\,V_{\mathrm{tr}}(\sqrt h\,x)
    =\int_0^1\bigl\langle\pi_\varphi(x)\Omega_\varphi,(I+th\,\pi_\varphi(x)\pi_\varphi(x)^*)^{-1}\pi_\varphi(x)\Omega_\varphi\bigr\rangle\,dt.
   \]
   Since \(\pi_\varphi(x)\in\mathcal B(H_\varphi)\) is bounded, \(\|(I+th\,\pi_\varphi(x)\pi_\varphi(x)^*)^{-1}-I\|\le th\|\pi_\varphi(x)\|^2\rightarrow 0\) uniformly on \(t\in[0,1]\) as \(h\downarrow 0\), so the integral converges to \(\varphi(x^*x)\) while the left-hand side converges to \(\tau(x^*x)\) by [C1059 (4)](../../claims/Yin_C_A1059_v1.md#recognition) (and the second integral in (17) likewise differentiates to \(\varphi(xx^*)\)), forcing \(\varphi(x^*x)=\tau(x^*x)=\varphi(xx^*)\), \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\), and \(\varphi=\tau\).
   Both the domain of bounded valuations satisfying \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) and the codomain of bounded tracial valuations are convex (taking pairwise maxima of elementwise bounds \(K_a\) or \(R_a\)), and (17) is linear in \(V\), establishing the stated affine bijection (vacuously on the zero algebra).
4. **Positive-scale order and topology notes in Item 5 (fifth proof subsection).**
   At \(e_0>0\) in Example B, the added parenthetical and concluding clause record explicitly that \(\alpha=\log 2/\log(1+e_0^{-2})>0\) together with the bijection \(M\mapsto e_0^{-1}M\) on \(\operatorname{Mat}(A)\) makes \(V\mapsto W(M)=\alpha V(e_0^{-1}M)\) preserve the pointwise partial order and topology in both directions, and that rescaling the fitting block by \(e_0^{-1}\) makes \((V_{\mathrm{L}},V_{\mathrm{R}})\mapsto\bigl(V_{\mathrm{L}}(e_0^{-1}\cdot,\cdot),V_{\mathrm{R}}(e_0^{-1}\cdot,\cdot)\bigr)\) preserve the pointwise partial order and topology in both directions as well.

### Reused unchanged independent coverage and dependencies

All remaining parts of C1186 v2—Definitions 1–3 and their block dimensions and zero-ring/empty-matrix boundary cases, the exact bilateral necessity and sufficiency calculations over arbitrary unital associative rings, the entire second subsection on quadratic bilateral valuations and central contractions \(U\in M_{\ell,k}(Z(A))\) for arbitrary states via the commutative \(C^*\)-algebra \(\mathcal Z\subseteq\mathcal B(H_\varphi)\) and binomial-series transpose factorization (21), the graph-idempotent proof of \(V(C^*)=V(C)\) and affiliated representation bijection in Item 3, the polarization proof of the scalar traciality test and non-tracial obstruction in Item 4, and the pairing-rigidity proofs at \((e=1,\preceq^{\mathrm{ex}})\), \((e=0,\preceq^{\mathrm{qu}})\) and \(e_0>0\) in Item 5—are unchanged from C1186 v1 and retain their verification in [R1137 v1](Yin_R_A1137_v1.md#definitions-matrix-conventions-and-boundary-cases).
The six declared dependencies [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures), [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) (now also invoked via (4) for small-scale trace recovery in Item 4, already covered by [R1018](Yin_R_A1018_v1.md#finding)), [C1060](../../claims/Yin_C_A1060_v1.md#decision-reviewed-affine-cost), [C1062](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition), [C1064](../../claims/Yin_C_A1064_v1.md#decision-reviewed-extension) and [C1068](../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems) apply at their checked scopes with unchanged external-source boundaries.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1186_v2.md#statement) | Full statement of Definitions 1–3 and Items 1–5 verified, including the repaired affine homeomorphism and discrete pointwise order in Item 1, explicit scalar-bound quantifiers in Item 3, and bounded tracial integration equivalence in Item 4. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1186_v2.md#argument) | Whole argument at blob `fb407917de0061a412cbbfc796797f6c056aba8d` verified by targeted recheck of all changed passages combined with unchanged independent coverage from R1137 v1. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized rectangular Sylvester matrix rank on a unital ring in Section 2.4. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) | Exact and bounded quadratic unmarked recognition, positive-form scaling, and trace recovery at scale zero in (4). |
| [Finding](#finding) | [C1060](../../claims/Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery on the cone of Hermitian squares without boundedness and bounded single-column GNS least squares. |
| [Finding](#finding) | [C1062](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Bounded subalgebra, graph-idempotent trace derivative at positive scale, and generated affiliated tracial recognition. |
| [Finding](#finding) | [C1064](../../claims/Yin_C_A1064_v1.md#decision-reviewed-extension) | Arbitrary-normalization positive-form scaling and unique zero-scale-continuous extension to \(A_\infty\). |
| [Finding](#finding) | [C1068](../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Exact block elimination, quadratic single-mark reduction, bounded recognition and fixed-bound topology, and tracial integration. |
