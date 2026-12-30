---
author: Yin
---

# Independent review of the incidence rank comparison and disjoint dense subgraphs

## Finding

At 2026-12-30T01:48 UTC I found the full argument of [C2509 v1](../../claims/Yin_C_A2509_v1.md#decision-initial) valid for both stated conclusions.
I was an isolated reviewing agent with no role in developing the proof.
I read the proposal through its initial decision at Git blob `d4c23ad0ca0d304b4cde1310cb13a389c08cf3ea`, then the two accepted inputs below.
I received no development discussion, defense or earlier review of this proposal.

In the left regular representation, the steps from \(w\) through \(C\) to \(v\) prepend first \(u_{wC}^{-1}\) and then \(u_{vC}\).
The distinct incidence generators in one free group identify reduced paths from a fixed root uniquely.
Returning to a set cancels the last arrival letter, and returning also to the previous site cancels its departure letter.
Thus each block action stays in the indicated copy of the walk tree, which is reducing by self-adjointness.
Compression at the identity computes the group expectation on the root block.
The finite instance gives uniform bounds on the lifted rows and columns, and compression of polynomial approximants keeps the resolvent blocks in the coefficient algebra.

The shifts of the self-adjoint complements are invertible, so elimination beyond the other sites of a set gives the diagonal inverses \(m_{wC}^{-1}\) plus their mutual off-diagonal blocks.
The negative imaginary part of this matrix is \(D_{vC}\), yielding \(G_{vC}D_{vC}G_{vC}^*\) for the imaginary part of its inverse.
In (7), the term \(h_{vC}G_{vC}h_{vC}^*\xi_v\) from the child rows cancels the corresponding subtraction in the full root inverse.
In (8), the kernel equation cancels the omitted set's contribution against the added term in \(B_{vC_0}\).
The remaining row has product with its adjoint equal to \(A\) before left normalization, including the \(\epsilon I\) term.

By (6), the trace of \(I-P_{vC}^*P_{vC}\) equals that of \(Q_{vC}Q_{vC}^*\), so the total weight costs at most \(3n\).
By (7), the Gram matrix of each selected \(B\) row is bounded by its diagonal weight contribution plus \(2B_C^*Q_{vC}^*Q_{vC}B_C+2Z_v^*Z_v\).
For a start at a set, all sites through generation \(L\) lie on nonreversing paths from that set of length at most \(2L+1\).
A repeated site on one path or a collision of two distinct paths gives a cycle of length at most \(4L+2\).
The same bound covers a site start.
Each summand in \(S\) is therefore needed at most once across all generations, and the accumulated error to any one generation is at most \(\epsilon\|\xi\|^2\), even if some branches terminate.

Conjugating (9) by \(J_0^{1/2}\) controls the whole stack \(B_CJ_0B_C^*\le I\).
Thus \(W_C^{1/2}B_CJ_0B_C^*W_C^{1/2}\le W_C\), giving the trace bound even with off-diagonal blocks in \(W_C\).
The site start gives \((J_0)_{vv}\le M_vA_vM_v^*=\operatorname{Im} M_v\).
Tracing the inverse identity in the kernel corner now bounds the loss by \((2n+3n)/(L+1)\).
Normality passes the two diagonal inequalities and trace bound to a weak star limit using the decreasing spectral multipliers.
The specialization of all letters to one preserves the coefficient rank, so C1128 (1) gives the required order of the two nullities.
Adjoints reverse the incidence labels in the dilation, whose nullity difference is twice the rank difference.
For an affiliated row \(a\), \((1+aa^*)^{-1}a\) is bounded by polar decomposition and the multiplier remains invertible in the affiliated ring after tensoring.

A merge preserves connectivity after deletion because the \(j\) distinct connecting sites lose at most one connection, including when \(j=2\).
The same \(j\) overlaps and disjoint edges give a gain of at least one in \(e-h+1\), sufficient for the increment \((j-1)/(K-1)\) in (10).
Solving (10) gives the edge bound in (4), and the first crossing of \(R\) uses at most \(K\) parts of size below \(R\).
Adding all induced edges preserves both connectivity after deletion and the edge bound.
Restarting on the induced complement preserves disjointness.
At termination each remaining edge has a unique member by absence of incidence four-cycles.
C2508 (2) applies with the original coefficient list and subgroup, size bound \(\max(b,R)\) and error \(\gamma/4\), uniformly in the remaining graph.
The comparison loss uses \(n'+m'\le 2bN'\) for the remaining site dimensions.
Principal compression and (3) thus give \(b|W|\ge\gamma N-(\gamma/4+5b/(L+1))N'\ge\gamma N/2\), also immediate for an empty complement.

I checked the uses of C1128 (1) and the spatial form of C2508 (2) as accepted results, without reauditing their dependency chains.
The threshold for \(q\) may depend on \(R\).
This finding covers C2509 and leaves completion of A0006 outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2509 statement](../../claims/Yin_C_A2509_v1.md#statement) | Rank and kernel bounds, affiliated extension, quantifiers, connectivity, sizes, density and coverage. |
| [Finding](#finding) | [C2509 argument](../../claims/Yin_C_A2509_v1.md#argument) | Whole proof from the regular representation and simultaneous propagation through trace, dilation, merging and the residual rank comparison. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest spatial rank in (1) compared with the specialization of all incidence generators to one. |
| [Finding](#finding) | [C2508](../../claims/Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Spatial estimate (2) at fixed member bound with unrestricted incidence degrees and uniformity in the number of sites. |
