---
author: Yin
---
# Scalar gauges and the two valuation spectra

## Finding

At 2026-12-22T09:55 UTC I independently checked the full statement and argument of [C1268 v1](../../claims/Yin_C_A1268_v1.md#statement) at Git blob `fd27b4c8b4287e3cc536f713c75d6de0e0848d29`.
As an isolated agent outside proof development, I formed initial findings from the proof, definitions and relevant inputs before reading the assessment tables, without proposer discussion or prior review conclusions.
All four items hold in the stated scalar setting.
This review makes no Task completion judgment.

**Compatibility.**
Single columns compare by their sizes even at length zero.
Both directions of block replacement survive multiplication by the column of ones, so (4) applies to unequal lengths.
Singleton comparisons remove phases and give coordinatewise monotonicity.
Partial permutations give projections and zero padding, hence \(h(n)\ge1\).
Multiplicativity and the bounds by powers of two determine \(h\) uniquely.
The rational squeeze uses monotonicity alone, including at a zero coordinate, and the constant case gives the maximum.
The converse follows by summing powers or taking maxima in each block, with transposition for rows.
The finite Hölder bound, the endpoints and the two coordinate vectors give the stated triangle inequality range.

**Marked valuations.**
I checked the zero and unit consequences in C1258 v2, Item 1, including the empty central matrices, and the change of pencil conventions from C1186 v2.
Negation preserves both comparisons.
Projection and inclusion of the extra variables in (11) at \(e=1\) give the two inequalities needed for ordinary addition of marks.
In size one the complex unit circle makes the difference of the radial costs constant on \([0,2]\), and positive real translates cover the rest.
For the triangular square, setting either diagonal entry to \(-1/2\) cancels the corresponding difference.
This gives additivity separately for both gauges, excludes the maximum and fixes the same finite power by monotonicity and normalization.
The upper substitution and the lower comparison with \(d t\) hold for every mark scalar \(t\), including zero.
For existence, the coordinate tests in (9) bound each fitted column, while the transposed mark contraction bounds each row of the full residual matrix.
The infimum of the finite sum separates over independent columns even for \(p<1\).
Transposition gives (10), and the identical sums of entry powers at empty fitting give coupling.

**Tracial valuations.**
The two-sided zero normalization follows from C1258 v2 and is an explicit hypothesis of the one-sided assertion.
In C1258 v2, (13), the row \(b/\lambda\) for \(\lambda>0\) and a maximizing column of graph size one give opposite increment bounds, since only the absolute scalar output matters.
The zero row permits the zero map and width zero is already covered by vanishing.
The two scalar rows exclude infinity and yield the normalized logarithm for finite \(p\).
I checked the order reversal for the two rows of width two.
For \(p>1\) the displayed second derivative vanishes identically only at \(s=1\).
For \(0<p\le1\) the coordinate maximum gives a change of slope at \(2^p>1\).
At \(p=2\) the rank-one determinant ratio forces the potential.
The graph contraction gives \(XG_A^{-1}X^*\le G_C^{-1}\), which together with \(B^*B\le X^*D^*DX\) verifies the determinant inequalities also for rectangular maps.
Transpose invariance gives the row test and the same necessity for \(q\).

**Stabilization and scalar fits.**
One-column multipliers recover the pointwise test, and adjoining an identity preserves it on all inputs.
Finite-dimensional duality with the bilinear pairing gives the transpose exponent \(p'\), including \(1\) and \(\infty\).
For matching finite gauges the scalar minimum is \(1\) at \(p=1\) and \(2^{1-p}\) above one.
Doubling it gives one only at \(p=2\).

**Sources.**
I checked the real sequence convention and Theorem 1.1 in [Aubrun and Nechita, arXiv v1](https://arxiv.org/abs/1102.2618v1), pp. 1–2.
Their permutation and tensor conditions concern norms on real \(c_{00}\).
The citation serves only as a comparison.
The proof under review derives grouping directly, and no part of the source proof was required or audited.
I found no outstanding source or dependency issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1268_v1.md#statement) | All four items, including one-sided rigidity and the scalar complementary values. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1268_v1.md#argument) | Whole proof, both directions, degenerate dimensions, endpoint exponents and source comparison. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Definitions 1–3, stabilized tests and Item 1 reasoning for normalization, zero values, transposition and equivalence at scale one. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral and tracial conventions, including signs, combined substitutions, splitting and increment comparisons. |
