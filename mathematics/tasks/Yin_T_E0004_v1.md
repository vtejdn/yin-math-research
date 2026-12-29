---
author: Yin
---
# Finite-order local freeness, Brown-measure singularities, and noncommutative tensor-scaling capacity

## Contract

### Original question

Let \((\mathcal{M},\tau)\) be a finite von Neumann algebra with faithful normal tracial state \(\tau\) containing unital von Neumann subalgebras \(\mathcal{M}_1,\dots,\mathcal{M}_m\) (\(m\ge 2\)) over a common unital base subalgebra \(\mathcal{B}\) with trace-preserving conditional expectation \(\mathbb{E}_{\mathcal{B}}\), and assume **finite-order (\(2L\)-order) amalgamated freeness**
\[
  \mathbb{E}_{\mathcal{B}}(a_1\cdots a_j)=0
  \qquad\bigl(1\le j\le 2L,\ a_k\in\mathcal{M}_{i_k},\ \mathbb{E}_{\mathcal{B}}(a_k)=0,\ i_k\ne i_{k+1}\bigr)
\]
relative to an exact amalgamated free comparison model \((\widehat{\mathcal{M}},\tau)\).
By [C2263](../claims/Yin_C_A2263_v1.md#statement) and [C2264](../claims/Yin_C_A2264_v1.md#statement), under single-copy block linearizations of complexity \(K\), the kernel-dimension excess satisfies \(0\le\nu-\hat{\nu}\le O(K/L)\) and the regularized logarithmic-determinant defect \(D_s=\ell(T+s1)-\ell(\hat{T}+s1)\) localizes up to \(O(K/L)\) to the Brown-measure logarithmic integral \(\int_{\lvert 1-z\rvert\le 1/N}\log(N\lvert 1-z\rvert)\,d\mu_U(z)\) (\(N=\lfloor L/2\rfloor\)) of a single centered alternating contraction \(U\); however, re-encoding fixed generators into \(2L\)-free pairs via free-basis automorphisms ([C2261](../claims/Yin_C_A2261_v1.md#statement)) inflates single-copy linear complexity to \(K\asymp L\) (creating an exact \(K/L=O(1)\) tie) and incurs a \(\frac{K}{L}\log(1/s)\) barrier as \(s\downarrow 0\).
Can one combine positive-cone Dyson/Schur variational capacities ([Yin_T_F0008](Yin_T_F0008_v1.md#contract), [Yin_T_F0010](Yin_T_F0010_v1.md#contract)), noncommutative operator-scaling capacities ([GGOW20 U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)), and nonlinear tensor blowups into a **quantitative local-freeness capacity and Brown-measure singularity repulsion theory** that breaks the single-copy \(O(K/L)\) complexity-to-freeness ratio or controls the \(\lvert 1-z\rvert\le 1/N\) Brown-measure logarithmic singularity uniformly as \(s\downarrow 0\)?

### Scope and exclusions

1. **Unified operator-algebraic, free-probabilistic, and group-ring scope.**
   Develop the local-freeness variational capacity and local Brown-measure perturbation theory over general tracial von Neumann algebras and arbitrary complex matrix coefficients (requiring neither an integral lattice \(\mathbb{Z}\) nor a group structure in the base axioms), uniting affine variational capacity ([Yin_T_F0008](Yin_T_F0008_v1.md#contract), [Yin_T_F0010](Yin_T_F0010_v1.md#contract), [Yin_T_F0018](Yin_T_F0018_v2.md#contract)) and nonnormal rational Brown-measure convergence ([Yin_T_F0012](Yin_T_F0012_v4.md#contract)) with finite-order local-freeness approximations of group rings ([Yin_T_A0006](Yin_T_A0006_v2.md#contract), [Yin_T_A0004](Yin_T_A0004_v2.md#contract), [Yin_T_A0003](Yin_T_A0003_v3.md#contract), and [Yin_T_A0001](Yin_T_A0001_v1.md#contract)).
2. **Mandatory sharpness and countermodel discrimination gate.**
   Any general theorem on \(2L\)-free tracial tuples must respect the sharp \(O(1/L)\) and \(\frac{\log(1/s)}{L}\) torsion saturation witnesses of [C2263](../claims/Yin_C_A2263_v1.md#statement) and [C2264](../claims/Yin_C_A2264_v1.md#statement).
   Furthermore, any strengthened tensor-capacity or Brown-disk repulsion bound claiming uniform control as \(s\downarrow 0\) or effective complexity \(K_{\mathrm{eff}}=o(L)\) under generator re-encoding must explicitly identify the structural hypothesis excluding long-cycle torsion resonances and **strictly fail** on both the \(2\)-torsion divergent group of [C1114](../claims/Yin_C_A1114_v1.md#statement) and the \(2\times 2\) zero-scale `GGOW20`-full subprojection model on \(F_2\times\mathbb{Z}\) of [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance).
3. **Non-collapse and anti-reformulation gate.**
   Constructions whose outputs factor through single-operator scalar spectral moments via free \(S\)-transforms ([C2260](../claims/Yin_C_A2260_v1.md#statement)), collapse under operator-valued free subordination to single-copy resolvents ([L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g)), or repackage `C2263`–`C2264` into equivalent unproved Brown-measure tails without strictly improving the \(K/L\) scaling ratio or establishing a new variational/capacity bound do not satisfy this contract.

### Completion criteria

Resolve this contract symmetrically, with an independent full-chain review `R` covering all variational/capacity identities, Brown-measure estimates, countermodel breaks, and downstream deductions, by establishing either:
1. a nonlinear tensor-scaling capacity or local-freeness Brown-measure singularity theorem passing all gates above that achieves at least one of the following **unconditional quantitative breakthroughs**:
   - strictly breaks the single-copy \(K\asymp L\) linearization barrier (\(K_{\mathrm{eff}}/L\rightarrow 0\) as \(L\rightarrow\infty\), or uniform \(s\downarrow 0\) control of \(\int_{\lvert 1-z\rvert\le 1/N}\log(N\lvert 1-z\rvert)\,d\mu_U(z)\) under coupled torsion-free structure) for a nontrivial class of re-encoded non-free algebraic or group-ring pencils beyond fixed-pattern [C2261](../claims/Yin_C_A2261_v1.md#statement) evaluations (`A0006`, `A0004`, or `A0003`); or
   - establishes a general positive-cone / tensor-scaling variational capacity formula for nonnormal products or rational evaluations under finite-order or approximate freeness that resolves an open unbounded-potential or singular-denominator regime across [Yin_T_F0012](Yin_T_F0012_v4.md#contract) / [Yin_T_F0018](Yin_T_F0018_v2.md#contract) while delivering a strictly sharper quantitative bound on \(2L\)-free operator perturbations; or
2. a sharp saturation and impossibility theorem across a precisely defined natural class \(\mathfrak{S}\) of finite tensor-blowup, Kronecker-scaling, and positive-cone variational capacity functionals over \(2L\)-free tracial tuples, proving that \(K_{\mathrm{eff}}/L\ge c_0>0\) and the \(\frac{K}{L}\log(1/s)\) Brown-disk loss cannot be asymptotically improved within \(\mathfrak{S}\) under automorphism re-encodings, paired with explicit saturating constructions.

## Starting evidence and structural boundaries

- Fibonacci-automorphism generating pairs \((X_j,Y_j)\) on universal finitely presented torsion-free groups achieving \(2L\)-order freeness (\(L\asymp m_j\)) and exact freeness on every fixed finitely generated infinite-index subgroup \(K\le F_2\): [C2261](../claims/Yin_C_A2261_v1.md#statement).
- Universal \(O(K/L)\) kernel-dimension and affiliated rational-expression rank bounds under \(2L\)-order amalgamated freeness, and localization of regularized logarithmic-determinant loss \(D_s=\ell(1-U)\) to the \(\lvert 1-z\rvert\le 1/N\) Brown-measure disk: [C2263](../claims/Yin_C_A2263_v1.md#statement) and [C2264](../claims/Yin_C_A2264_v1.md#statement).
- Unrestricted signed-Schur affine variational capacity formulas, free change-of-basis matrices, operator-scaling capacity, and free-subordination collapse baselines: [Yin_T_F0008](Yin_T_F0008_v1.md#contract), [C1693](../claims/Yin_C_A1693_v1.md#statement), [GGOW20 U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance), and [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g).

## Current decision

[Selected decision](#decision-initial)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:05 |
| status | proposed |
| authority | On 29 December 2026 UTC Yin instructed registering the four overarching unified amplification and dimension-lifting theoretical Tasks in the E series while requesting priority and activation recommendations. |
| reason | Register the unified finite-order local-freeness, Brown-measure singularity, and noncommutative tensor-scaling capacity Task bridging F-series variational/Brown-measure theory and A-series local-freeness bounds, awaiting priority and activation selection. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Finite-order amalgamated freeness perturbation capacity, near-unit Brown-measure singularity control, \(K/L\) scaling barrier versus tensor blowups, countermodel/non-collapse gates, and symmetric completion criteria. |
