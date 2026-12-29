---
author: Yin
---

# Independent review of concentration for sparse tensor selections

## Finding

At 2026-12-29T16:33 UTC I independently checked the full statement and argument of [C2382 through its initial decision](../../claims/Yin_C_A2382_v1.md#decision-initial), Git blob `d40b562ed918de52c334aa636fe38673f76a9a7e`, for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and then inspected the named inputs at the scopes below, without proposer discussions, defenses or prior review findings.
I found no gap in (1)–(4) or in the stated limits of the circuit comparison.

The constant change of coordinates gives \(B^{-1}=V(0)^{-1}D_0^{-1}V(0)^{-*}\) with zero first diagonal block, since the first block row of \(V(0)^{-1}\) is the coordinate projection and \(D_0\) swaps the first two blocks.
The upper shears preserve the selected subspace and the lower shears preserve the discarded subspace because the selection is increasing.
This justifies both the selected factorization and the compression of powers in the shear exponentials, including the inverse factors.
Every surviving diagonal word in the Hermitian part flips each used position an even number of times.
Pairing equal positions therefore bounds the moment by \(w M^{2j}(2j)!n^j/(2^j j!)\), with no factor \(1/f\).
For the corner Gram matrix \(G_t=Qe^{tZ^*}e^{tZ}Q\), the operator \(e^{tZ}QG_t^{-1}Qe^{tZ^*}\) is the range projection of trace \(d\).
The traced derivative and both scalar Jensen inequalities thus give (6) even when that projection does not commute with the Hermitian part.

For the diagonal factors, weighting by products from the other positions gives a faithful normal trace after normalization on the chosen copy.
The weight is positive, invertible and commutes with that copy, including when its factors are the tilted sums in (7).
The difference of the two normalized logarithmic means is \(\lambda_i/(mp(1-p))\), while their \(p,1-p\) average vanishes.
Uniform bounds on the pivots and inverses control the quadratic remainders for every such state.
The ratio estimate compares adjacent subsets with exactly the same weight on the other positions.
The decreasing tilted function has decreasing means at fixed cardinalities by the permutation coupling, and the sum estimate iterates on its unconditional mean.
Removing the tilt costs at most \(C_0ns^2\) beyond the linear term in (8).
This argument needs no independence of represented copies under the trace.

In the regular product trace the conditional mean of the sum of logarithms is \(-b(|S|-np)\).
The successive mass ratios give a bound \(\exp(-j(j-1)/(2(n+1)))\) on the conditional overshoot probability, sufficient also at the endpoint \(r=n\).
Combining it with the centered sum bound controls the inverse diagonal product.
The product comparison follows by restricting to the low spectral projections and charging lost trace by polar decomposition, with closed thresholds obtained from below.
The bounded inverses and the unitary polar decomposition then give both tails of (1).

The perturbation of the first pivot changes the full matrix by a shear after multiplication by \(B^{-1}\).
The circle bound \(\delta/3\) and the upper clipping by \(\delta\) on the changed spectral block hold simultaneously for both signs of the original spectrum.
The logarithmic bound survives each change of marginal trace because the same group unitaries still give a tracial representation.
The selected matrix is polynomial in the common variable.
Cyclicity gives \(2\partial_{\bar z}\partial_z F_y=\mathrm t(T^*T)\) with \(T=(I+WW^*)^{-1/2}W'(I+W^*W)^{-1/2}\).
The circle mean therefore applies without an inverse at the center.
For \(\sqrt n\le u\le C_4n\), the smoothing error below the split is bounded by \(e^{-u^2/(2C_4n)}\) per unit of trace.
Above the split the boundary tail controls the error, and division by \(u/2\) absorbs the integrated tail's \(\sqrt n\) factor.
The norm cutoff and trivial trace bound cover the other ranges, including any kernel at the center.
Integration gives the stated \(L_+\) bound.

In C1222 the two copies have separate pivot inputs and share one outer input of size \(d\).
Their Schur complement is the algebraic expression in (7) there, and the free letters give the regular lower bound \(2-\sqrt3\) for the real part before diagonal scaling.
The two pivot costs and \(d\log(4D_0\|C\|)\) are together \(o(d\log Q)\).
After fixing the parameter, undoing the shears on the polar extension with clipped modulus amplifies the norm error by a fixed constant in every representation.
The spectral comparison for a sum shifts each decreasing singular value by at most that error.
Hence the strictly negative upper bound persists for one common \(\delta>0\), including representations where the original matrix has a kernel.

For the least threshold, summing over an interval of length comparable to \(\sqrt n\) cancels the mode's \(n^{-1/2}\) scale in the lower estimate.
The upper deviation bound and the ratio at \(r-1\) give the remaining uniform estimates in (10).
Thus one can choose \(0<1/2-q<c c_7^2\) and then take \(\epsilon\) smaller than both \(1/2-q\) and \(c c_7^2-(1/2-q)\).
Signed group identities pass to each representation, so the positive logarithm in C2375 (8) alone cannot detect a cost of the order of the regular loss here.
The selector has its own Gram determinant bound in C2380 (3).
The separation concerns the constant construction and gives no upper bound on direct circuit size.

This review uses the fixed dependencies at their indicated interfaces and the retained FK52 evidence.
It does not re-audit the original literature, the upstream construction behind C1222 or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2382_v1.md#statement) | Both concentration conclusions, the uniform tracial quantifier, the fixed example, separation and circuit limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2382_v1.md#argument) | Full proof from compressed shears through weighted traces, regular inversion, analytic transfer, uniform clipping and threshold choice. |
| [Finding](#finding) | [C2372](../../claims/Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Constant construction, inverse block, two pivots and compression on increasing selections. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tails and the sum comparison under a norm perturbation in finite tracial algebras. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced differentiation in finite corners, unitary polar extension and multiplicativity for bounded invertibles. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth trace logarithm and the positive mixed derivative for the circle comparison. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Two-copy integral matrix, torsion-free finitely presented group, Schur identity, pivot cost and regular invertibility. |
| [Finding](#finding) | [C2375](../../claims/Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | The signed addition bound (8) applied to the direct output in tracial representations. |
| [Finding](#finding) | [C2380](../../claims/Yin_C_A2380_v1.md#decision-reviewed-cyclic-inputs) | The separate selector estimate (3), transfer of signed identities and the scope of the section bound. |
