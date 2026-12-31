---
author: Yin
---

# First visits in a free group and square summable reduced coefficients

## Finding

At 2026-12-31T13:04 UTC I independently checked the full [statement](../../claims/Yin_C_A2743_v1.md#statement) and [argument](../../claims/Yin_C_A2743_v1.md#argument) of C2743 v1 and found both conclusions valid.
I worked in a separate agent context and took no part in developing the proof.
I read the mathematical text and the [contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, then checked the specified dependencies and comparison statements without consulting earlier assessments or development discussions.
This finding concerns only C2743.

For the first conclusion, distinguish parallel edges by their letters, including each one-step stay.
Each complete excursion from the common vertex contributes exactly one letter weight, and each interior vertex determines the unfinished letter and the position in it.
For \(r=|z|\) with \(r\sum_{a\in T}\|M_a\|<1\), the sum of operator norms of the weighted products for complete words of length \(k\) is at most \((r\sum_a\|M_a\|)^k\).
The partial walks have the same summable bound up to finite factors, since only a prefix on the left or a suffix on the right can be incomplete.
In particular no unweighted cycle arises from a stay or an interior split.

When \(pq\) is reduced, the tree forces a visit to \(p\) even if some individual steps backtrack.
At the first such visit, the earlier part accounts for the entire avoidance condition and the remaining group displacement is \(q\).
Translation by \(p^{-1}\) leaves the allowed graph continuations and their weights unchanged.
Thus matching the vertex and the matrix coordinate gives a factorization through \(nd\) coordinates, with no restriction on later visits.
The split is at time zero for empty \(p\), and empty \(q\) permits every continuation of trivial displacement back to the common vertex.
Absolute convergence justifies the factorization near zero.
Each minor of order \(nd+1\) on a reduced rectangle is a polynomial in finitely many entries, so its vanishing continues throughout the common connected domain and survives the common pointwise limit.
This also covers the disk with radial limits and the case of polynomial entries from finite support in each fiber.

For the reduced columns beginning with \(s\), the reduced rows not ending in \(s^{-1}\) form the required rectangle and all other rows vanish on those columns.
The separate empty column costs at most one dimension and every nonreduced column vanishes.
The resulting bound \(1+|S|nd\) holds on every finite submatrix.
Finite coordinate evaluations separate each finite span of rows, and prepending a letter to the argument of a row appends it to the row index.
This gives the stated matrix order and recovers each coefficient by evaluation at the empty word, as in the residual construction of C2138.
Only this algebraic construction is used.
The zero series has a one-dimensional zero realization, and when \(X\) is empty there is only the empty column.

For (3) and \(X\ne\varnothing\), the trivial coefficient group in C406 gives \(D_H=R_H=\mathbb C\) and \(b_G(H)=1\) by the orthogonal projection criterion.
The graph projection of an affiliated operator is bounded over the group von Neumann algebra, with scalar Fourier entries here.
The necessary direction of C406 therefore bounds the ordinary ranks of all finite blocks of \((I-Q')PQ'\), since the trace on their range projections is unnormalized.
Independent columns would be distinguished on finitely many coordinates, so the bound holds on the coordinate span and hence by boundedness on its closure.
The adjoint gives the opposite crossing, and \((I-P)Q'P=(I-P)(Q'P-PQ')P\) has finite rank.

The trace integral of \(|y|^2\) is the second spectral moment of \(|y|\) at \(\delta_e\), so \(\delta_e\) is in the domain.
Right translations preserve this domain by affiliation.
For a finitely supported \(\xi=Q\xi\), applying \(I-P\) to \(Q'(\xi,y\xi)-(\xi,y\xi)\) gives the claimed negative vertical term.
The vertical space meets the graph only at zero, so its projection by \(I-P\) preserves linear independence even without a bounded inverse on the image.
Taking \(\xi=\delta_{q^{-1}}\) gives exactly \(y_{pq}\) at every allowed reduced row \(p\) by left convolution.
This proves the finite column rank for each initial letter without assuming boundedness of \(y\).

Conversely the bijection with reduced words preserves the square norm and supplies the reduced support required by DR97.
Lemma 10 gives a bounded operator in \(C_r^*(F)\) with trace vector \(y\), identifying the same \(L^2\) element, and Proposition 9 places it in the scalar inverse closure.
Every inverse used there remains an inverse in \(U_F\), giving inclusion in \(D_F\).
The trivial group reduces to scalar identities.

I checked the cited inputs at their stated uses, taking C406 and the two DR97 results as given without a fresh audit of their proofs or the DR97 original.
The statements of [LR13, Theorem 3.1](../../literature/pdf/LR13--arxiv-v1.pdf#page=6) and [Theorem 4.2](../../literature/pdf/LR13--arxiv-v1.pdf#page=11) in arXiv v1 support the comparison with the finite-rank commutator criterion and removal of simplifications for a well-defined star-rational expression.
Neither comparison supplies a step in the limit argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2743 v1 statement](../../claims/Yin_C_A2743_v1.md#statement) | All hypotheses, both limit regimes, dimension bound, equivalence and bounded scalar inverse closure conclusion. |
| [Finding](#finding) | [C2743 v1 argument](../../claims/Yin_C_A2743_v1.md#argument) | Whole proof, including partial walks, finite determinants, residuals, affiliated domains and both implications of (3). |
| [Finding](#finding) | [C406 v2](../../claims/Yin_C_A0406_v2.md#the-group-and-the-uniform-length-bound) | Necessity of (2) for the graph projection with trivial coefficient group. |
| [Finding](#finding) | [C2138 v1](../../claims/Yin_C_A2138_v1.md#recovering-all-entries-of-the-linear-system) | Finite row span and ordered letter action only. |
| [Finding](#finding) | [DR97-U004](../literature/DR97/Yin_U004.md#statements-and-conventions) | Lemma 10 and Proposition 9 as stated for square summable recognizable reduced coefficients. |
