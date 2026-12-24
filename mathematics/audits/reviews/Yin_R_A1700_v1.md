---
author: Yin
---

# Sharp singular mass exponents for free group matrices

## Finding

At 2026-12-24T18:40 UTC an independent agent reviewed the entire [C1740 proposal](../../claims/Yin_C_A1740_v1.md#decision-initial) of 2026-12-24T18:38 UTC for Yin.
The reviewer had no part in developing the proof and received the fixed proposal, its mathematical prerequisites at the invoked scope and the applicable rules in isolation from development discussions, defenses and prior findings on the proposal.
The argument passes subject to separate acceptance of the two block counts in [C1739](../../claims/Yin_C_A1739_v1.md#statement).
This review checks their applicability only.

### Rank and compression

The finite alphabet may include all letters used in the chosen row and column translations.
Restriction to the subgroup on that alphabet preserves the law because the regular action splits over right cosets and the trace vector lies in the identity coset.
The constant case follows from finite-dimensional singular values.
For a nonempty alphabet, the [C833 realization](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) includes inverse letters in the same affiliated division closure.
Padding by zeros preserves the summed trace rank, so diagonal reduction over that division ring counts precisely the positive singular mass.
Choosing independent columns and then independent rows in those columns yields a full square of that size.

Projection to the spectral subspace above \(s\) is injective on any right invariant subspace satisfying the strict lower bound, since the complementary spectral subspace satisfies the opposite weak bound.
Polar decomposition therefore gives the dimension comparison even if the image is not closed.
Input inclusion and output compression transfer the strict lower bound from \(Q\) to \(P\) on the included subspace.
Subtracting both high masses from the same rank gives (3), including atoms at \(s\) and excluding the kernel of \(P\).
The two diagonal translations are unitary.

### Linearization and counting

The word equations evaluate the factors from right to left, with triangular auxiliary pivot having diagonal entries \(1\) or \(x_i\).
Its inverse belongs to the group algebra and, for positive words, to the positive algebra since all pivots then equal \(1\).
Elimination leaves \(Q\) as Schur complement.
The pencil is thus injective, so restriction to \(W\) cannot decrease the joint image dimension below \(\dim W\).
If \(W\) has minimum positive dimension among equality subspaces, every proper nonzero subspace of \(W\) satisfies strict inequality.
Writing \(R(V)=\sum_i A_i V\), the joint image of \(V/W\) for \(V\supseteq W\) is \(R(V)/R(W)\), so subtracting equal dimensions preserves the required weak inequality.
Iteration gives the strict square diagonal tuples, including one-dimensional blocks.

Part 2 of C1737 gives the positive definite sum required for one block in C1738.
Adjoining \(x_0\) and multiplying on the right replaces the constant and generators by a free basis, since \(x_i=(x_i x_0)x_0^{-1}\).
The trace law is unchanged by subgroup inclusion and unitary conjugation of the absolute value.
The free estimate of C1738 with one block uses the interval \([0,s]\) and a trace divided by the input dimension.
It gives injectivity and (4) upon restoring that fixed factor.
The additional generator serves only for this estimate.
The triangularization itself uses complex basis changes in the original algebra, so the two counts of C1739 apply to the same stabilization of the translated full square.
Taking both row and column bounds gives \(h\le 2B\), or \(h\le B\) for the positive algebra.

### Transfer and sharpness

For \(0<t\le1\) the discarded dimension is \(O(t)\) by injectivity and (4).
In the triangular system \(y=Lx\), each retained component satisfies
\[
 \|x_j\|\le C_j t^{-\epsilon_j}
 \left(\|y\|+\sum_{k>j}\|L_{jk}\|\,\|x_k\|\right),
\]
where \(\epsilon_j=1\) on a counted block and \(0\) otherwise.
Backward substitution costs at most \(t^{-\sum_j\epsilon_j}=t^{-h}\) times a fixed constant.
Bounded invertible changes preserve dimension and alter this constant by fixed factors.
Consequently \(b_Q(ct^h/2)\le b_{Q\oplus I}(ct^h/2)\le Ct\) for some \(c>0\).
If \(h=0\) the whole input is bounded below, covering \(B=0\).
Otherwise substitution gives exponent \(1/h\), and before translations \(B\le rD\).
For any resulting exponent \(\beta\), the logarithmic lower bound follows by division by \(\log s<0\), and the negative moment integral near zero is controlled by \(\int_0^1 s^{\beta-\alpha-1}\,ds\) for \(0<\alpha<\beta\).

Both cyclic examples have integral coefficients and maximal length \(D\).
The determinant vanishes only at angle zero, so the regular rank is \(r\).
At that angle the first \(r-1\) singular values equal one, with empty product for \(r=1\).
Continuity and the determinant then give the least singular value comparable to \(|\theta|^{2Dr}\) or \(|\theta|^{Dr}\) near zero.
Compactness bounds all singular values away from zero off that neighborhood.
Haar measure gives the claimed matching powers, with no coefficient uniformity required.

### Sources and limits

The cited interfaces cover the substantive inputs.
For the rank convention and inverse letters I checked C833 against the retained MSY23 units on [free Haar generators](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign), [full pencils](../literature/MSY23/Yin_U002.md#setting-delta-and-the-three-conditions) and [rational matrix ranks](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences).
I found no missing source at the reviewed scope.
This finding uses the established source checks and gives no new audit of the original publication or of the proof of C1739.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1740 statement](../../claims/Yin_C_A1740_v1.md#statement) | Rectangular rank, both optimal exponents, translated length sums, gap and moment conclusions. |
| [Finding](#finding) | [C1740 argument](../../claims/Yin_C_A1740_v1.md#argument) | Whole argument including strict blocks, spectral transfer and both sharpness examples, conditional on the stated C1739 counts. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free-field rank for regular generators and the affine word equations with inverse letters. |
| [Finding](#finding) | [C1737](../../claims/Yin_C_A1737_v1.md#decision-reviewed-deficiency-test) | Existence of weights with positive definite sum on each strict square tuple. |
| [Finding](#finding) | [C1738](../../claims/Yin_C_A1738_v1.md#decision-reviewed-matrix-paths) | One-block free estimate, including injectivity, the constant slot and trace normalization. |
| [Finding](#finding) | [C1739](../../claims/Yin_C_A1739_v1.md#decision-initial) | Statement only, for both row and column counts after stabilization over the respective algebra. |
