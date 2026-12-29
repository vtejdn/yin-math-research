---
author: Yin
---
# Finite-order local freeness, Brown-measure singularities, and noncommutative tensor-scaling capacity

## Contract

### Original question

Let \((\mathcal{M},\tau)\) be a finite von Neumann algebra with faithful normal tracial state \(\tau\) containing unital von Neumann subalgebras \(\mathcal{M}_1,\dots,\mathcal{M}_m\) (\(m\ge 2\)) over a common unital base subalgebra \(\mathcal{B}\) with trace-preserving conditional expectation \(\mathbb{E}_{\mathcal{B}}\), equipped with distinguished finite-support algebraic or polynomial generating subalgebras \(\mathcal{A}_i\subseteq\mathcal{M}_i\) over \(\mathcal{A}_{\mathcal{B}}\subseteq\mathcal{B}\), and assume **finite-order (\(2L\)-order) amalgamated freeness**
\[
  \mathbb{E}_{\mathcal{B}}(a_1\cdots a_j)=0
  \qquad\bigl(1\le j\le 2L,\ a_k\in\mathcal{M}_{i_k},\ \mathbb{E}_{\mathcal{B}}(a_k)=0,\ i_k\ne i_{k+1}\bigr)
\]
relative to an exact amalgamated free comparison model \((\widehat{\mathcal{M}},\tau)\).
Under single-copy block linearizations of complexity \(K\), [C2263](../claims/Yin_C_A2263_v1.md#statement) and [C2264](../claims/Yin_C_A2264_v1.md#statement) prove universal bounds \(0\le\nu-\hat{\nu}\le O(K/L)\) on kernel-dimension excess and localize the regularized logarithmic-determinant defect \(D_s=\ell(T+s1)-\ell(\hat{T}+s1)\) up to \(O(K/L)\) to the near-unit Brown-measure logarithmic integral \(\int_{\lvert 1-z\rvert\le 1/N}\log(N\lvert 1-z\rvert)\,d\mu_U(z)\) (\(N=\lfloor L/2\rfloor\)) of one centered alternating contraction \(U\); yet two sharp obstructions separate general \(W^*\)-tuples from finite-support torsion-free algebraic pencils:
1. **At fixed format \(K=O(1)\) as \(L\to\infty\) ([C2266](../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations)–[C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales)):** even on torsion-free virtually nilpotent \(2L\)-free pairs \(G_{L,D_L}\), allowing an unstructured measurable half-trace projection \(e\in\mathcal{B}=\mathcal{N}(\mathbb{Z}\wr\mathbb{Z})\) produces an injective operator (\(\nu=\hat{\nu}=0\)) whose omitted-zero logarithm loses a fixed \(\Theta(1)\) constant at doubly exponential singular scales \(s\sim\exp(-c 2^{L/2})\), while for finite-support group-ring inputs over \(Q\times G_{L,D_L}\) improving \(\nu-\hat{\nu}=O(1/L)\) to \(o(1/L)\) or eliminating \(\Theta(1)\) omitted-zero logarithmic jumps is equivalent to [Yin_T_A0004](Yin_T_A0004_v2.md#contract), [Yin_T_A0002](Yin_T_A0002_v2.md#contract), and [Yin_T_A0001](Yin_T_A0001_v1.md#contract); and
2. **Under growing-word re-encodings \(K\asymp L\) ([C2261](../claims/Yin_C_A2261_v1.md#statement)):** re-encoding fixed generators via recovery words \(W_{i,j}(X_j,Y_j)=q_i\) of length \(K\asymp m_j\asymp L\) legitimately permits **integer** nullity jumps \(\nu-\hat{\nu}\in\mathbb{Z}_{>0}\) (already \(1-0=1\) for \([W_{1,j},W_{2,j}]-1\) on \(\mathbb{Z}^2\)), leaving open whether nonlinear tensor blowups or operator-scaling capacities can bound **fractional nullity distance** \(\operatorname{dist}(\nu,\mathbb{Z})\) or **omitted-zero logarithmic determinants** \(\mathcal{P}(P_j)\) past the single-copy \(K\asymp L\) tie.
Can one combine signed-Schur and single-Haar variational capacities ([Yin_T_F0008](Yin_T_F0008_v1.md#contract), [Yin_T_F0010](Yin_T_F0010_v1.md#contract), and [Yin_T_F0018](Yin_T_F0018_v2.md#contract)), nonnormal rational Brown-measure regularity ([Yin_T_F0012](Yin_T_F0012_v4.md#contract)), noncommutative operator-scaling capacities ([GGOW20 U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)), and nonlinear tensor blowups into a **quantitative local-freeness capacity and Brown-measure singularity repulsion theory** that either breaks the \(O(1/L)\) and \(s\downarrow 0\) barriers on finite-support torsion-free algebraic pencils or establishes a parent/rational capacity law across nonnormal and \(2L\)-free perturbations?

### Scope and exclusions

1. **Unified free-probabilistic, variational-capacity, and group-ring scope.**
   Develop the local-freeness variational capacity and local Brown-measure singularity theory across tracial von Neumann algebras and finite-support polynomial or matrix-rational pencils (requiring no integral lattice \(\mathbb{Z}\) in the foundational variational and rank-integrality axioms, while coupling with arithmetic coefficients when targeting omitted-zero group-ring determinant lower bounds in [Yin_T_A0006](Yin_T_A0006_v2.md#contract)), uniting open common-parent semicircular capacity ([Yin_T_F0018](Yin_T_F0018_v2.md#contract), building on completed [Yin_T_F0008](Yin_T_F0008_v1.md#contract) and [Yin_T_F0010](Yin_T_F0010_v1.md#contract)) and matrix-rational / stronger-potential Brown-measure convergence across tiers `(R2)`–`(R3)` ([Yin_T_F0012](Yin_T_F0012_v4.md#contract)) with finite-order local-freeness approximations of torsion-free group rings ([Yin_T_A0006](Yin_T_A0006_v2.md#contract), [Yin_T_A0004](Yin_T_A0004_v2.md#contract), [Yin_T_A0003](Yin_T_A0003_v3.md#contract), [Yin_T_A0002](Yin_T_A0002_v2.md#contract), and [Yin_T_A0001](Yin_T_A0001_v1.md#contract)).
2. **Mandatory sharpness and countermodel discrimination gate.**
   Any general theorem on \(2L\)-free tracial tuples must respect the sharp \(O(K/L)\) and \(\frac{K}{L}\log(1/s)\) bounds of [C2263](../claims/Yin_C_A2263_v1.md#statement) and [C2264](../claims/Yin_C_A2264_v1.md#statement) on general \(W^*\)-inputs and legitimate integer rank jumps \(\nu-\hat{\nu}\in\mathbb{Z}_{>0}\) at \(K\asymp L\) on commuting torsion-free pairs (\(\mathbb{Z}^2\)).
   Furthermore, any strengthened tensor-capacity or Brown-disk repulsion theorem claiming \(o(1/L)\) rank decay, sublinear effective complexity for \(\operatorname{dist}(\nu,\mathbb{Z})\), or uniform \(s\downarrow 0\) omitted-zero determinant control on finite-support algebraic inputs must explicitly use both torsion-freeness and finite-support algebraic base generation, and must **strictly fail** on:
   - the \(2\)-torsion and arbitrary-prime-\(p\) elementary-abelian divergent families of [C1114](../claims/Yin_C_A1114_v1.md#statement) and [C2179](../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) (as well as the basis-blind infinite-order unitary subalgebra of [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions));
   - the unconditional measurable half-trace semicircle-projection construction on torsion-free \((\mathbb{Z}\wr\mathbb{Z})\times G_{L,D_L}\) of [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales), where \(\nu=\hat{\nu}=0\) and \(K=O(1)\) yet \(\lim_{s\downarrow 0}\lvert D_s\rvert\ge\log 2\) due to mass \(\beta\asymp 2^{-L/2}\) at doubly exponential scales \(\exp(-\Theta(2^{L/2}))\); and
   - the \(2\times 2\) zero-scale `GGOW20`-full subprojection-inheritance model \(P^{(p)}=\chi_E(t)\pi_{\ker T}\) over \(F_2\times\mathbb{Z}\) of [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) whenever relative-inverse kernel maximality is omitted.
3. **Non-collapse and anti-reformulation gate.**
   Constructions are inadmissible if they factor solely through single-operator scalar spectral moments via free \(S\)-transforms ([C2260](../claims/Yin_C_A2260_v1.md#statement)), collapse under operator-valued free subordination to single-copy resolvents ([L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g)), factor through class-\(\mathcal{X}\) quotients ([C1359 v2](../claims/Yin_C_A1359_v2.md#statement)), or merely restate the established local-freeness rank and omitted-zero determinant equivalences of [C2261](../claims/Yin_C_A2261_v1.md#statement), [C2263](../claims/Yin_C_A2263_v1.md#statement), [C2264](../claims/Yin_C_A2264_v1.md#statement), [C2267](../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability), and [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) without unconditionally proving the required decay or resolving an open variational/Brown-measure regime.

### Completion criteria

Resolve this contract symmetrically, with an independent full-chain review `R` covering all variational and capacity identities, Brown-measure estimates, countermodel breaks, and downstream deductions, by establishing either:
1. a nonlinear tensor-scaling capacity or local-freeness Brown-measure singularity theorem passing all gates above that achieves at least one of the following **unconditional quantitative breakthroughs**:
   - `(a)` on finite-support torsion-free polynomial or group-ring pencils strictly outside class \(\mathcal{X}\) and pre-assumed \(D(G)\), either improving fixed-format \(2L\)-free rank stability across virtually nilpotent test pairs \(Q\times G_{L,D_L}\) from \(O(1/L)\) to \(o(1/L)\) ([C2267](../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability)), proving uniform \(s\downarrow 0\) omitted-zero Brown-disk control \(\int_{\lvert 1-z\rvert\le 1/N}\log(N\lvert 1-z\rvert)\,d\mu_U(z)\to 0\) (or boundedness away from \(-\infty\)) across exponential and doubly exponential scales ([C2264](../claims/Yin_C_A2264_v1.md#statement) and [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales)), or forcing \(\operatorname{dist}(\nu_G(P_j),\mathbb{Z})\to 0\) under \(K\asymp L\) [C2261](../claims/Yin_C_A2261_v1.md#statement) re-encodings on an open non-class-\(\mathcal{X}\) torsion-free benchmark (`A0006`, `A0004`, `A0003`, `A0002`, or `A0001`); or
   - `(b)` establishing a non-tautological positive-cone / tensor-scaling parent variational capacity theorem or nonnormal rational Brown-measure singularity bound under finite-order or random-matrix approximate freeness that resolves an open bounded `(R2)` / unbounded affiliated `(R3)` rational denominator or \(L^q_{\mathrm{loc}}\) expectation-potential regime of [Yin_T_F0012](Yin_T_F0012_v4.md#contract) or settles the common-parent extremum problem of [Yin_T_F0018](Yin_T_F0018_v2.md#contract) while delivering a strictly sharper quantitative capacity bound on \(2L\)-free operator perturbations; or
2. either
   - `(a)` an explicit audited **finite-support torsion-free** counterexample refuting fixed-format \(o(1/L)\) rank stability or omitted-zero logarithmic-determinant convergence across \(Q\times G_{L,D}\) in [C2267](../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability) or [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) (equivalently refuting `A0004`, `A0002`, `A0001`, or torsion-free `A0006`), or an audited counterexample / parent no-go theorem resolving an open rational-tier or common-parent branch of [Yin_T_F0012](Yin_T_F0012_v4.md#contract) or [Yin_T_F0018](Yin_T_F0018_v2.md#contract); or
   - `(b)` a sharp saturation and impossibility theorem across a substantively broad, precisely defined natural class \(\mathfrak{S}\) of arbitrary-order finite tensor-blowup, Kronecker/Schur operator-scaling, and positive-cone variational capacity functionals over \(2L\)-free tracial tuples **restricted to genuine finite-support torsion-free polynomial or group-ring inputs and equipped with relative-inverse kernel maximality** (explicitly discounting legitimate integer commutator rank jumps \(\nu-\hat{\nu}\in\mathbb{Z}\), torsion models, and unstructured measurable base projections \(e\notin\mathcal{A}_{\mathcal{B}}\) as in [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales)), proving that within \(\mathfrak{S}\) neither the \(O(1/L)\) fractional-rank uncertainty window nor the post-\(\exp(-cL)\) omitted-zero Brown-disk logarithmic deficit can be improved, certified by explicit finite-support torsion-free-compatible saturating models strictly advancing beyond [C1114](../claims/Yin_C_A1114_v1.md#statement), [C2261](../claims/Yin_C_A2261_v1.md#statement)–[C2264](../claims/Yin_C_A2264_v1.md#statement), [C2266](../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations)–[C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales), and [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance).

## Starting evidence and structural boundaries

- Fibonacci-automorphism \(2L\)-free generating pairs \((X_j,Y_j)\) (\(L\asymp m_j\)) becoming exactly free on every fixed finitely generated infinite-index subgroup \(K\le F_2\) while reproducing arbitrary torsion-free evaluations via length-\(O(m_j)\) recovery words: [C2261](../claims/Yin_C_A2261_v1.md#statement).
- Universal \(O(K/L)\) kernel-dimension and affiliated rational-rank bounds under \(2L\)-order amalgamated freeness, localization of regularized logarithmic-determinant loss \(D_s=\ell(1-U)\) to the \(\lvert 1-z\rvert\le 1/N\) Brown-measure disk, torsion-free virtually nilpotent \(2L\)-free pairs \(G_{L,D}\) with prescribed distant commutations, \(2^{L+1}\)-valued \(O(1/L)\) rank-stability equivalences, and unconditional measurable-projection \(\Theta(1)\) omitted-zero logarithmic jumps at exponential and doubly exponential scales: [C2263](../claims/Yin_C_A2263_v1.md#statement), [C2264](../claims/Yin_C_A2264_v1.md#statement), [C2266](../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations), [C2267](../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability), and [C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales).
- Signed-Schur and single-Haar variational capacity formulas, Pauli-fiber elimination versus the \(16/45\) auxiliary-metric gap for common-parent semicircular actions, matrix-rational Brown-measure tiers `(R1)`–`(R3)`, free change-of-basis matrices, operator-scaling capacity, and free-subordination collapse baselines: [Yin_T_F0008](Yin_T_F0008_v1.md#contract), [Yin_T_F0010](Yin_T_F0010_v1.md#contract), [Yin_T_F0012](Yin_T_F0012_v4.md#contract), [Yin_T_F0018](Yin_T_F0018_v2.md#contract), [C_F0389](../claims/Yin_C_F0389_v1.md#statement), [C_F0390](../claims/Yin_C_F0390_v1.md#statement), [C1693](../claims/Yin_C_A1693_v1.md#statement), [C2260](../claims/Yin_C_A2260_v1.md#statement), [GGOW20 U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance), and [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g).

## Current decision

[Selected decision](#decision-reviewed-parent-and-response)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:10 |
| status | proposed |
| authority | On 29 December 2026 UTC Yin instructed sequentially auditing and refining the unexecuted Yin_T_E0003_v1 and Yin_T_E0004_v1 contracts following the refinement of Yin_T_E0001_v1. |
| reason | Tighten the unexecuted Yin_T_E0004_v1 contract in place by separating fixed-format 2L-free decay (C2267 and C2270) from legitimate integer commutator jumps at K asymp L, adding C2270's torsion-free measurable-projection doubly-exponential scale barrier, aligning open F0012 and F0018 interfaces, and closing trivial saturation loopholes in Criterion 2 while keeping lifecycle status proposed. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Finite-order amalgamated freeness perturbation capacity, near-unit Brown-measure singularity control across exponential and doubly-exponential scales, fractional-rank versus integer-jump separation at \(K\asymp L\), finite-support versus measurable-base countermodel gates, and symmetric completion criteria. |

### Decision assigned

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:51 |
| status | active |
| authority | Yin assigned the main researcher to complete E0001, E0004 and E0003 in this order on 29 December 2026 UTC. |
| reason | The finite-order freeness and Brown-measure question is assigned for research after completion of E0001. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Finite-order amalgamated freeness perturbation capacity, near-unit Brown-measure singularity control across exponential and doubly-exponential scales, fractional-rank versus integer-jump separation at \(K\asymp L\), finite-support versus measurable-base countermodel gates, and symmetric completion criteria. |

### Decision reviewed-parent-and-response

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:02 |
| status | completed |
| authority | Yin assigned the main researcher to complete E0001, E0004 and E0003 in this order on 29 December 2026 UTC. |
| reason | Criterion 1(b) holds. The adjoint choice gives both exact partial optimizations for every selfadjoint coefficient list and the same global value. The minimizing matrix controls perturbations with finitely many free moments. With fixed format and the stated comparison response bound the lower error at \(s\asymp L^{-2}\) improves from \(O(\log L/L)\) to \(O(1/L)\). No improved rank or uniform omitted-zero determinant estimate is asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Entire question, exclusions and completion through the common parent and quantitative perturbation alternative 1(b). |
| support | [E8 statement](../claims/Yin_C_E0008_v1.md#statement) | One parent for the two exact orders on the whole selfadjoint domain. |
| support | [E8 argument](../claims/Yin_C_E0008_v1.md#argument) | Positive coordinates, two eliminations, common extremum, limiting infima and derivative of the positive-scale value. |
| support | [E9 statement](../claims/Yin_C_E0009_v1.md#statement) | Quantitative conditional comparison and improved positive-scale estimates, including nonnormal shifts. |
| support | [E9 argument](../claims/Yin_C_E0009_v1.md#argument) | Exact matrix response, logarithmic bounds, sharp examples, genuine finite freeness and countermodel limits. |
| review | [R9](../audits/reviews/Yin_R_E0009_v1.md#finding) | Independent full-chain review of the original contract, both statements and proofs and their dependencies. |
