---
author: Yin
---

# Finite coset support and the correction terms for the kernel projection

## Finding

At 2026-12-29T18:44 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2412 v1 as proposed](../../claims/Yin_C_A2412_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed proposal and its mathematical inputs without development discussion, author defenses or prior findings on this proposal.
I find no gap in (1) or (2), including the examples and the application to C2410.
Both conclusions retain the standing assumption that \(G\) is torsion-free.

For the geometric test, an intersection containing \(g\) is \((H_i\cap gH_jg^{-1})g\).
The only possible nonsingleton intersections lie on a diagonal block inside its subgroup.
This first gives finite support of \(B\), then finite overlap of \(DB\) and \(BD\) outside these parts.
Bimodularity forces the Fourier coefficients of both products to vanish on the exceptional parts.
Thus (3) controls each product separately even if coefficients cancel.
The complementary projection in C2410 adds at most the identity coset to the row supports.

For the maximal subgroup projection, compressing \(I-P\) by \(f\) gives the same trace as compressing \(I-D_i\).
Faithfulness and positivity identify their vanishing conditions.
In the kernel case the terms \(x A_x f\) are orthogonal in the trace Hilbert space, so the stacked matrix gives exactly \(p_i\), including the full block for a zero column block.
In the regular closure case \(p_i\) is obtained by taking the kernel of \(1-D_i\).
These two arguments justify the trace assertions independently of the correction calculation.

In (4) distinct right cosets eliminate the mixed products after expectation and also separate the coefficients \(D_i W_{ix}\) in \(DB\).
The image of \(W_i\) on affiliated columns is the module of \(e_i\), including the zero module for an empty row expansion.
Equation (4) yields both invariance of \(L_i\) and commutation of \(D_i\) with \(e_i\).
The row expansions and selfadjointness give \(eB=B=Be\), leaving precisely the eigenvalue-one projections of \(D_i\) in \(P(I-e)\).

Induction preserves the embeddings and resolutions by left freeness of \(R\) over \(R_i\).
The summand argument in C2178 applies to both summands before evaluation.
The integer trace input in C2041 and Ope26g applies to the algebraic matrix idempotents of the resolution terms with the summed trace.
Taking their alternating sum for \(PL\) gives (6) because the comparison homotopies survive tensoring and boundaries split over \(U_G\).
This argument requires no flatness of \(U_G\) over \(R\).

In positive degree the map through \(R^n\) induces zero on homology.
In degree zero the same map vanishes on \(K=\ker j_U\), and \(j_U\) sends \(\operatorname{im}P_0\) onto \(PeU_G^n\) with kernel \(P_0K\) by idempotence.
Thus (7) retains the whole defect of injectivity relevant to the dimension.
On each correction space the action comes from the lifts over \(R_i\), even if \(D_i\) lies outside the regular closure.
In particular \(K\) is computed blockwise from the maps to the free modules in degree zero.
Representing homology by cycles orthogonal to boundaries and compressing the lifts uses only matrix operations in the subgroup regular closures.
C399 v4 (8) and preservation under inclusion give the claimed trace groups.
Subtracting the corrections leaves \(\mathrm t(Pe)\) in their sum, and passing from nullity to rank uses \(1\in\Lambda(H_i)\).

The tree resolution in C2077 works for arbitrary free bases and the involution exchanges sides.
Each finite matrix uses only finitely many basis elements, so C1165 (1) applies on a bounded-valence Cayley tree and inclusion preserves the rank.
For virtually polycyclic groups the two bounds in C2178 apply to finitely generated submodules by successive finite free covers.
This review checks the cited inputs at their uses and does not re-audit the underlying source proofs or establish a Task-wide conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2412_v1.md#statement) | Both conclusions, hypotheses, maximal subgroup projections, examples and application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2412_v1.md#argument) | Whole proof including (3)–(7), the evaluation defects and the subgroup examples. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Projection traces in (8) and preservation of matrix operations and ranks under inclusion. |
| [Finding](#finding) | [C2178](../../claims/Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Finite projective resolutions of summands and the virtually polycyclic bounds. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Evaluated dimension of algebraic projective classes. |
| [Finding](#finding) | [Ope26g](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Recorded Corollary 1.2(i) for matrix idempotents over a torsion-free group. |
| [Finding](#finding) | [C2077](../../claims/Yin_C_A2077_v1.md#decision-reviewed-crossing-directions) | Heredity from the free group tree resolution. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part (1) for finite matrices over finite-rank free groups. |
| [Finding](#finding) | [C2410](../../claims/Yin_C_A2410_v1.md#decision-reviewed-subgroup-inverse) | Row supports of the complement of the initial support in (2). |
