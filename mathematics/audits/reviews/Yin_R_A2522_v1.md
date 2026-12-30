---
author: Yin
---

# Quadratic excess, exchange laws and the remaining logarithm

## Finding

At 2026-12-30T12:23 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2543_v1.md#statement) and [argument](../../claims/Yin_C_A2543_v1.md#argument) of C2543 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified dependency passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings on the proof or development discussions.
The argument establishes (1)–(7) and the stated consequences within their respective hypotheses.

The trace convention matters.
As in [C2540 (4)–(5)](../../claims/Yin_C_A2540_v1.md#comparison-with-independent-free-letters), the quadratic hypothesis means \(\mathrm t\big((|Z|-I)^2\big)\le b\).
The alternative scalar square \((\mathrm t(|Z|-I))^2\) would vanish for the single coefficient \(\operatorname{diag}(2,0)\), whose squared distance to any unitary is at least two.
In (2) and in the trace calculation for (7) the given group labels are distinct.
The uniform norm approximation in (7) allows arbitrary unitary substitutions.

### Coefficient estimates

The polar extension in the finite matrix algebra is available by [C1065](../../claims/Yin_C_A1065_v1.md#finite-projections-and-central-cuts).
Its squared error on the input basis at the group identity sums to the quadratic trace, and the adjoint has the same error.
Comparing norms on singular vectors bounds the squared clipping costs for the column and the row by \(b\) each.
Right clipping decreases the row Gram matrix, and left clipping preserves the column bound.
Thus the total coefficient distance is at most \(2\sqrt b\), and the free sum after clipping is within \(3\sqrt b\) of the polar extension.
In C2540's splitting, disjoint initial spaces bound the cancelling part by the row norm and disjoint final spaces bound the remainder by the column norm.
Both bounds are one.
The Gram errors are consequently at most \(9\sqrt b\) in \(\|\cdot\|_2\), and orthogonality of the ordered off-diagonal words gives (3) with \(b'=81b\).

Since \(0\le D_0\le I\), the displayed estimate for \(x\) uses \(\|D_0\|_2\le\sqrt x\) and gives \(x\le4b'\), also at \(b'=0\).
Each retained cross pairing has weight at least \(1/16\) in the corresponding squared product norm.
The resulting Gram bounds imply \(q-m\le16b'\), while \(\|I-WS^2W^*\|_2^2\le9b'\) gives \(m-q\le9b'\).
The trace identity comparing the two rectangular Grams therefore bounds \(\sum(1-s_{ia})^2\) on the retained list by \(25b'\).
Deleting pairs takes principal submatrices of both Grams.
Padding adds at most \(9b'\) to each squared error.
The modified polar distances are thus at most \(5\sqrt{b'}\) each.
Label by label the unchanged vectors form contractions, including zero columns, so replacing either family costs at most its polar distance in the direct sum of Hilbert-Schmidt spaces.
The initial clipping, deletions, singular value replacement and two polar changes together cost at most
\[
  2\sqrt b+(\sqrt{20}+5+5+5)\sqrt{b'}\le180\sqrt b .
\]
This covers empty retained lists and gives \(C=180^2\) in (1).
Orthogonality alone transfers the same choices to every system in (2).

### Scaling and limiting measures

With trivial coefficient group and zero constant term, [C397 (1)](../../claims/Yin_C_A0397_v1.md#statement) gives the maximum of \(\dim V-\dim\sum A_iV\).
Restriction of the actual substitution to \(V\) bounds this deficit by \(h\) for each \(V\).
The integral free-group sign used in C2540 applies also with kernel.
Indeed the separating finite groups there give convergence of all moments on a common bounded interval.
For each resulting integral Gram matrix the product of its positive eigenvalues is a positive integer by the characteristic polynomial, using the empty product for rank zero.
The upper semicontinuous truncated logarithm with value zero at zero and value \(\log\max(t,\epsilon)\) for \(t>0\), \(0<\epsilon<1\), transfers the sign on singular measures before decreasing to the omitted-zero logarithm.
In the injective case [C2540 (2)](../../claims/Yin_C_A2540_v1.md#statement) gives infimal excess \(m(\exp((\log c)/m)-1)\), so approximate minimizers suffice when \(\log c=o(m)\).

For a scalar change the complementary diagonal map is a compression of trace size \(h_0\).
By [C2423 (5)](../../claims/Yin_C_A2423_v1.md#singular-counts) its count above \(s\ge1\) is at most the minimum of \(h\) and the full count.
Integration against \(ds/s\) gives exactly the asserted upper bound with fractional endpoint.
Apply this to \(S\) and then to \(T^*\) on the adjoint side.
The diagonal maps of each change have bounded inverses between their spaces.
Polar identification on supports and cancellation of the two scalar log determinants give the lower bound on \(\mathcal P(Z)\).
Integrating \(s-1\ge\log s\) over mass \(m-h_0\) gives the correction \(2h_0\) in (4), including rank zero.

Compression and amplification cost at most \(kCb/m\) in squared norm for the divided trace.
The two shifted count inequalities then transfer weak limits at positive continuity thresholds, and the fixed total mass accounts for zero.
The two scalar unitaries act on the copy index alone, giving an empirical mixture with the same labels for every fixed finite list of tests.
Rational mixtures are realized by diagonal translations with repeated labels collected in a single coefficient and excess zero.
On the compact closure of single-translation laws, a convergent subsequence of mixing probabilities represents every limit as a barycenter.
If the barycenter gives zero mass to zero, almost every constituent does too.
Monotone convergence for truncated negative logarithms gives the infimum comparison even for an infinite integral.
The reverse inclusion uses sequences of single translations repeated at each size.
This comparison concerns the limiting laws, including the empty feasible class convention, and supplies no convergence of the original logarithms.

### The exchange and its kernels

Under \(D(G)\), the spaces for both applications of [C676 (1)](../../claims/Yin_C_A0676_v1.md#statement) have projections over the actual regular closure.
The maps are the integral first-coordinate projection on the graph and the row \([A_g,I]\) on the coordinate sum.
The graph projection has singular value \(1/\sqrt2\) on mass \(p_g\), while the row on \(K\oplus A_gK\) has positive singular value \(\sqrt2\) on that mass.
Indeed \(A_gK\subset E^\perp\), and the rest of the row has image orthogonal to \(A_gK\) by unitarity.
The orthogonal complement of the full image is \(K'\).
Thus [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) applies to the remaining triangular map on supports.
The terms \(p_g(\log 2)/2\) cancel, and complement symmetry gives (6) without splitting a height inside one ambient space.

The metric condition gives the stated congruence, so \(C\) sends \(K,K'\) onto the respective kernels of the middle compression and its adjoint.
Their traces agree by the polar decomposition in the corner.
Writing \(r_K,r_{K'}\) for the logarithms of these restrictions of \(C\), the two quotient maps contribute \(\ell_E(D)-r_K-r_{K'}\).
Each restriction has inverse norm at most \(\|D^{-1}\|^{1/2}\).
Nonnegativity of the two kernel heights in (6) therefore gives exactly the correction \(p_g\log^+\|D^{-1}\|\).
For a mixture assigning mass \(p\) to the origin, the correction for the negative truncated logarithm is bounded by \(p(\log^+\|D^{-1}\|+|\log\epsilon|)\).
Here \(p\to0\) by the closed-set inequality, before \(\epsilon\downarrow0\).
This proves (5).
For [C692](../../claims/Yin_C_A0692_v1.md#the-interchange-of-two-coordinate-indices), the swap exchanges the two square roots of inverse metrics, and diagonalizing the second metric gives the shift \(-d(P)\log\det B\) on top of \(n\ell_P(B)\).
Coordinate permutation and direct-sum additivity give \(h_G(E)=n h_G(P)\).

### Simultaneous words and the actual logarithm

For any polar extension the divided \(L^2\) error from \(V\) is at most \(2\sqrt{Cb/m}\) by trace maximization.
Telescoping each fixed word and cancelling the scalar factors gives the fraction of labels killing that word up to \(o(1)\).
If all moments match in the limit, the sum of those fractions for a finite family of nonidentity free words tends to zero, so some label avoids them all.
Infinite order of \(a\) ensures that the distinct conjugates \(x^j\langle a\rangle x^{-j}\) with \(j>0\) and the original \(G\) generate their free product by normal form.
The second substitution \(x\mapsto uau^{-1}\) is injective on the one-variable free product for the same reason.
This detects any mixed identity in the two-copy tests.
Conversely countability permits an exhaustion by finite tests, and [C238](../../claims/Yin_C_A0238_v1.md#transferring-the-moment-by-finitely-many-word-tests) explains the simultaneous avoidance consequence used for the zero-excess diagonal sequence.

For (7), the identity \(V^*X=I+B\) gives \(2\operatorname{Re}\mathrm t B=\delta-\|B\|_2^2\) by orthogonality at the given labels.
For every unitary substitution the squared norm of \(FQ\) is bounded by \(d\|Q(\sum_i F_i^*F_i)Q\|\le1/4\).
The rank of \(P\) is at most \(4Cd\delta\).
The second factor fixes \(Q\), so any vector in the kernel of \(Y\) could be completed by the negative of the \(Q\)-component of its image under that factor to give a kernel vector of \(V^*X\).
Thus the triangular determinant formula applies with both diagonal blocks injective.
The factors \(S,T\) contribute zero in total, so the equality holds also for determinant zero, with the empty block contributing logarithm zero.
The geometric remainder is at most \(\sqrt{Cd\delta}\,2^{-l}\), and each occurrence of \(B\) has degree at most two.

Along \(D(t)=I+tBQ\) the Gram is bounded below by \(I/4\).
The [C2144 derivative](../../claims/Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows) and cyclicity give the real trace in the argument.
The terms past first order are bounded in sum by \(2\|BQ\|_2^2\) using two \(L^2\) factors and the remaining operator norms.
Since \(|\mathrm t(BP)|\le2C\sqrt d\,\delta\), one may take \(C_1=5C\) for all three bounds.
Fixed \(d\) and \(\delta=o(m)\) give sublinear size and error, with no bound on the smaller logarithm.
The [bounded-capacity comparison in C2541](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) concerns integral blocks.
The analytic reduction leaves the individual and uniform lower bounds in the original contract unresolved.

### Source coverage

The supplied source evidence suffices for the external uses.
[HS07, Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) gives multiplicativity after normalizing a nonzero finite corner and scaling its logarithm back by the trace mass.
The identifications between supports use actual polar isometries.
[HS07, equation (2.60)](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) allows vanishing determinants in (7).
[Hull and Osin, Definition 5.2 and Proposition 5.3](../literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) provide the mixed identity convention and simultaneous substitution for countable groups.
The review checked these recorded passages and the cited project interfaces at their uses.
It did not re-audit the original source proofs, the internal claims in full or the search history.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2543 v1 statement](../../claims/Yin_C_A2543_v1.md#statement) | All hypotheses and conclusions, with the summed trace of the square and the stated substitution and limit quantifiers. |
| [Finding](#finding) | [C2543 v1 argument](../../claims/Yin_C_A2543_v1.md#argument) | Whole proof of (1)–(7), constants, limiting laws, simultaneous words, kernel corrections, analytic reduction and direct input applications. |
