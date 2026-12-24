---
author: Yin
---

# Singular cycles and the remaining rank in a torsion-free group pencil

## Finding

At 2026-12-24T16:46 UTC I independently checked the full [C1714 proposal](../../claims/Yin_C_A1714_v1.md#decision-initial) for Yin in an isolated agent context.
I took no part in developing the proof and received the fixed proposal and its mathematical inputs without development discussions, defenses or prior findings on the proposal.
The statement and proof pass, including the single-cycle case and the empty matrices.
The introductory size bound \(h-1\) presupposes \(h\ge1\), as the precise statement makes clear by taking size zero when \(h=0\).

The rational flag in C1712 applies to the normalized coefficients by the word count hypothesis.
In each cycle of C1713, substituting along the \(p_j-1\) identity pivots puts each successive transition on the left of the preceding product, leaving \(I-H_j u_j\) even if this return block is singular.
For \(p_j=1\) the block already has that form.
These operations act within diagonal blocks, and their norms and inverse norms are bounded since labels act unitarily and the decomposition is fixed.
The rational reductions for \(u_j=e\) can be chosen once for each return.
For every other return the powers of \(u_j\) have vanishing trace off exponent zero, giving Haar law.
The adjugate uses only the commuting entries in \(\mathbb Q[u_j]\) and the affiliated inverse of \(\det(I-H_j u_j)\), whose polynomial has constant term one and only finitely many circle zeros.

In the original block order a nonzero term in the \((a,b)\) block of \(VQ^{-1}U\) requires \(a<i\le k<b\), where \(a,b\) index zero blocks and \(i,k\) index the row and column blocks of the inverse.
Thus each entire diagonal zero block stays zero, and one such block alone gives \(J=0\) regardless of its dimension.
The first column and last row of \(J\) vanish, so separate row and column permutations give \(D\oplus0\) for \(h\ge1\).
In particular \(h=1\) leaves the empty matrix.
The two displayed shears are invertible by changing the off-diagonal signs.
Their product with the pencil in the stated order clears both cross terms, giving rank \(r+\operatorname{rk}D\) by invariance under invertible affiliated multiplication.

For \(r\ge1\) the inverse of each scalar pivot has tail \(O(t^{-1})\) by arc length or a fixed spectral gap.
For a path with \(1\le k\le r\) inverse factors, allocating a threshold proportional to \(t^{1/k}\) to each gives \(O(t^{-1/k})\) by C1710 (3).
The intervening factors are uniformly bounded, and the number of paths and identity patterns is bounded in terms of the fixed data.
This proves C1714 (3) and gives the same upper tail order for \(J\), the shears and their inverses.
Integration against \(dt/t\) from one gives uniform positive logarithmic bounds, and polar decomposition transfers the inverse bounds to negative logarithms for the shears and \(Q\).
The bounded changes and their inverses have the same required logarithmic integrability.
C1192 (3) therefore compares the two size-\(n\) rearrangements at bounded integral cost even if a kernel occurs.
With zero assigned to the kernel and finite positive parts, the negative parts then differ by an integrable function, so negative divergence is simultaneous.
The \(Q\) contribution is uniformly bounded in absolute value.

Compression and multiplication by the bounded changes give the claimed upper tail comparison at \(cs\) with the summed trace.
Subtracting from the rank leaves \(\operatorname{rk}D+N_Q^+(cs)\).
The inverse tail at \(1/(2cs)\) includes the endpoint \(cs\) under inversion, and the bound by \(r\) suffices when \(2cs>1\).
If \(r=0\), \(J=W\) is bounded and the rank and logarithm comparisons use only bounded changes.
In that case \(D=0\) forces \(T=0\) by faithfulness, so the positive count vanishes.

The cited interfaces suffice for the source uses here.
I checked the required elimination directly, independently of any assessment of the determinant and injectivity results in C1713.
I found no missing source input in this reduction.
This review covers neither a general lower bound for nonzero \(D\) nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1714 statement](../../claims/Yin_C_A1714_v1.md#statement) | Coefficient and group hypotheses, ring and size of the residual matrix, uniform rank, logarithm and count conclusions, and degenerate cases. |
| [Finding](#finding) | [C1714 argument](../../claims/Yin_C_A1714_v1.md#argument) | Full elimination, inverse tails, affiliated coordinate changes, logarithmic comparison and positive count. |
| [Finding](#finding) | [C1713 cycle data](../../claims/Yin_C_A1713_v1.md#statement) | Normalized coefficients, growth assumption, cycle conventions and order of labels. |
| [Finding](#finding) | [C1713 elimination](../../claims/Yin_C_A1713_v1.md#eliminating-a-cycle) | Uniform bounded changes through the return blocks with singular returns allowed. |
| [Finding](#finding) | [C1712 classification](../../claims/Yin_C_A1712_v1.md#statement) | Application of condition 1 implying condition 2 to the rational normalized matrices. |
| [Finding](#finding) | [C1710 tail comparisons](../../claims/Yin_C_A1710_v1.md#elementary-tail-comparisons) | Sum and product inequalities (3) for the finite affiliated paths and compression. |
| [Finding](#finding) | [C1192 coordinate bound](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Estimate (3) with a kernel, integrable costs for invertible multipliers and possible negative divergence of the pencil logarithm. |
