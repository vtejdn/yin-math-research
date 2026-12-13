---
author: Yin
---
# The complex-coefficient strong Atiyah conjecture for finitely presented torsion-free groups

## Contract

### Original question

Let \(G=\langle S\mid R\rangle\) (\(|S|<\infty\), \(|R|<\infty\)) range over all finitely presented torsion-free discrete groups.
Let \(\lambda_G\) be the left regular representation of \(G\) on \(\ell^2(G)\), and equip \(\mathcal N(G)=\lambda_G(G)''\) with its group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
For integers \(m,n\ge 1\) and \(A\in M_{m,n}(\mathbb CG)\), let \(\lambda_G(A):\ell^2(G)^n\to\ell^2(G)^m\) act by entrywise left convolution, and let \(p_A\in M_n(\mathcal N(G))\) denote the orthogonal projection onto \(\ker\lambda_G(A)\).
Determine whether every finitely presented torsion-free group \(G\) and every matrix \(A\in M_{m,n}(\mathbb CG)\) satisfy
\[
 \dim_{\mathcal N(G)}\ker\lambda_G(A)
   =(\operatorname{Tr}_n\otimes\tau_G)(p_A)\in\mathbb Z_{\ge 0},
\]
where \(\operatorname{Tr}_n\) is the usual trace on \(M_n(\mathbb C)\) (\(\operatorname{Tr}_n(I_n)=n\)).

### Scope boundaries and relation to the full torsion-free conjecture

Geometrically, because every finitely presented group is the fundamental group of a finite two-dimensional CW complex (and of a closed smooth four-manifold), this contract (\(\mathsf A_{\mathrm{fp}}\)) coincides with integrality of \(L^2\)-Betti numbers and cellular \(L^2\)-cochain kernel dimensions on universal covers of closed manifolds and finite CW complexes with torsion-free fundamental group.
Algebraically, for each fixed finitely presented torsion-free group \(G\), integrality of \(\dim_{\mathcal N(G)}\ker\lambda_G(A)\) for all finite matrices \(A\) over \(\mathbb CG\) is equivalent to the affiliated division closure \(D_G=\operatorname{Div}_{L^0(\mathcal N(G))}(\mathbb CG)\) being a division ring.

Unlike the full torsion-free strong Atiyah Task [Yin_T_A0001](Yin_T_A0001_v1.md#contract) (\(\mathsf A\)), finite generation of the support subgroup of \(A\) does not by itself supply a finite presentation: infinitely presented finitely generated torsion-free groups need not embed into any finitely presented torsion-free group (for instance when their word problem is non-computable).
Separating \(\mathsf A_{\mathrm{fp}}\) as its own contract isolates the recursive-enumerability and universal-embedding mechanisms available exclusively on finitely presented torsion-free groups while clarifying the exact passage from \(\mathsf A_{\mathrm{fp}}\) to [Yin_T_A0001](Yin_T_A0001_v1.md#contract) and [Yin_T_A0003](Yin_T_A0003_v3.md#contract).

### Completion criteria

Either prove \(\dim_{\mathcal N(G)}\ker\lambda_G(A)\in\mathbb Z_{\ge 0}\) for every finitely presented torsion-free group \(G\) and every finite complex group-ring matrix \(A\in M_{m,n}(\mathbb CG)\), or exhibit an explicit finitely presented torsion-free group \(G\) and a matrix \(A\in M_{m,n}(\mathbb CG)\) whose kernel has provably nonintegral von Neumann dimension.
Completion requires a full proof or fully verified counterexample chain with no unresolved mathematical dependencies, together with an independent full-chain review covering the exact contract.

## Starting evidence

1. **Single-group universality and the conjugacy-orbit test ([C413](../claims/Yin_C_A0413_v1.md#statement), reviewed in [R355](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit)).**
   By Chiodo's universal finitely presented torsion-free construction, every countable recursively presented torsion-free group (hence every finitely presented torsion-free group) embeds into one fixed finitely presented torsion-free group \(U\).
   Because von Neumann kernel dimensions are invariant under subgroup inclusion, this entire Task \(\mathsf A_{\mathrm{fp}}\) is equivalent to the strong Atiyah conjecture on the single fixed group \(U\).
   Moreover, [C413](../claims/Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) reduces any failure on a countable subgroup of \(U\) to a three-coefficient conjugacy-orbit pencil \(M_i=A_0+bA_1+s^{-i}bs^iA_2\) over \(U\) exhibiting either rank discontinuity along the marked limit or omitted-zero logarithmic determinant collapse \(\inf_i\mathcal P_U(M_i)=-\infty\) (tracked under [Yin_T_A0006](Yin_T_A0006_v2.md#contract)).
2. **Exact decomposition of full torsion-free Atiyah into \(\mathsf A_{\mathrm{fp}}\) plus marked continuity ([C447](../claims/Yin_C_A0447_v1.md#statement), reviewed in [R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps); [C446](../claims/Yin_C_A0446_v1.md#statement), reviewed in [R388](../audits/reviews/Yin_R_A0388_v1.md#computable-traces)).**
   Across all marked torsion-free groups, the full torsion-free conjecture [Yin_T_A0001](Yin_T_A0001_v1.md#contract) factors strictly as
   \[
    \mathsf A
    \iff \mathsf A_{\mathrm{fp}}\wedge\mathsf C
    \iff \mathsf A_{\mathrm{fp}}\wedge\mathsf R,
   \]
   where \(\mathsf C\) is continuity of fixed-matrix von Neumann nullity on the compact space \(\mathcal T_d\) of marked \(d\)-generated torsion-free groups and \(\mathsf R\) is complete deletion of the local commutation condition in [Yin_T_A0003](Yin_T_A0003_v3.md#contract).
   Furthermore, on torsion-free groups of word-problem Turing degree at most \(0'\), \(\mathsf A_{\mathrm{fp}}\) combined with individual determinant-class finiteness \(\mathcal P_G(T)>-\infty\) already implies integrality of all complex group-ring matrix nullities ([C447](../claims/Yin_C_A0447_v1.md#statement) eq. (9)).

## Current decision

[Selected decision](#decision-initial)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:07 |
| status | active |
| authority | Yin assigned the complex-coefficient strong Atiyah conjecture for finitely presented torsion-free groups as an independent A-series Task (allocated at fresh A-series identifier Yin_T_A0007 because Yin_T_A0004 is a retired issued identifier under ACME task-numbering rules). |
| reason | Finite presentation reduces the entire conjecture to one universal finitely presented torsion-free group U and cleanly separates recursive-presentation / closed-manifold integrality from marked-space rank continuity and division-closure regularity on infinitely presented groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Integer von Neumann kernel dimension for all finite complex group-ring matrices over finitely presented torsion-free discrete groups. |
