---
author: Yin
---
# Relation pencils, kernel metrics and weighted cycles

## Finding

At 2026-12-20T01:57 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0838_v1.md#statement) and [argument](../../claims/Yin_C_A0838_v1.md#argument) of C838 v1 for Yin, including the comparison after (10).
I was a separate agent uninvolved in developing the proof.
I received the [open revision](../../claims/Yin_C_A0838_v1.md#decision-initial) dated 2026-12-20T01:53, its inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
During the check I received the additional Lyons source locator and reread the argument with that comparison.
I used no development discussions, author defenses or prior findings on this claim.

**Mathematical conclusion.**
I find (1)–(10) proved under their stated hypotheses.
The Sylvester identities hold at every normalized point on the specified algebra.
The analytic identities use the given trace, summed over matrix indices, and (6) uses positive window lengths and the canonical height trace.
These tests of the coupled rank, potential and differential do not settle the wider construction or the strong Atiyah criterion in A0009.

**Bouquets.**
For a step before the last one, \(f_t=(a_e^{-1}b_e)^{-1}f_s\) makes the transformed ratio the identity.
On the closing edge it gives the ordered product \(w_i\).
The gauges and the nonzero scalar row factors are invertible already over the coefficient algebra, so eliminating the internal columns gives (1) without requiring any relation between the Sylvester point and the trace.
In the transformed coordinates the tracial kernel consists of \(N\) copies of the same vector in \(\ker Y\), with a single free input there.

I checked the [positive Schur splitting](../../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) directly at the regularized Gram matrix.
The strictly positive path of triangular congruences has zero trace logarithm derivative by cyclicity and the vanishing trace of the off-diagonal factor.
For an internal pivot of size \(m-1\), the determinant recurrence gives \(\kappa_i\).
The endpoint diagonal cofactors are the size \(m-2\) determinants and the opposite cofactor is one.
Thus the cross term is \(-(w_i+w_i^*)/\kappa_i\), including the single coupling \(-I_k-w_i\) when \(m=2\).
A loop has no pivot and contributes \(|I_k-w_i|^2\).
The hyperbolic identity for \(\eta_i^2/\kappa_i\) bounds it below by its value \(\epsilon^2\) at \(m_i=1\).
Its ratio to \(\epsilon^2\) tends to \(m_i\), so \(\lambda/\epsilon^2\to N\).

On \(P\) subtracting \(\nu\log\epsilon\) therefore leaves \(\nu\log N/2\).
On its complement the finite set of ratios \(m_i/\kappa_i\) tends uniformly to one.
The positive Schur operator there is bounded above and below by \(1+o(1)\) times \(\lambda I+Y^*Y\), with respective upper and lower factors tending to one.
The resulting trace logarithm errors tend to zero by monotonicity of the logarithm and finiteness of the trace.
The [positive spectrum limit](../../claims/Yin_C_A0836_v1.md#inclusions) permits \(P(Y)=-\infty\).
Factoring out \(1/\kappa\) on the \(k\)-wide input gives the equal-length term.
For one cycle scaling the residual by \(1/\sqrt m\) subtracts \((k-\nu)\log m/2\) from its omitted logarithm, yielding (3).

The internal adjoint equations force equality of edge coordinates along each cycle.
The root equation on the normalized repeats is exactly \(Y^*y=0\).
The two outside gauge derivatives vanish after projection because \(LDV_0P=0\) and \(QW_0^*RL=0\).
The closing rows contribute \(-\dot w_i/\sqrt{Nm_i}\), giving (4) with the projected domain and range of [C832, (2)](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale).
The [Hessian computation](../../claims/Yin_C_A0832_v1.md#relative-logarithms) uses both regularized kernel factors, which converge in \(L^2\) to their respective kernel projections by spectral calculus.
Only the algebraic projection identities and the inverse rule enter the bimodule version of (4), (7) and (9).
They use fixed base projections and do not require a trace on the bimodule.

**Scaling.**
Multiplying the four edge ratios gives \((uwu^{-1}-I)b^2u=ub-b^2u\).
The sign and the exterior unitaries preserve the singular law, and \(2\sinh(2\theta)=\epsilon(\epsilon^2+2)\sqrt{\epsilon^2+4}\), proving (5).
For \(ub=b^2u\) the indicated column factors give opposite entries in each row since \(u^{-1}b^2=bu^{-1}\).
The resulting scalar cycle has squared singular values \(0,2,2,4\).

In the [height representation of C836](../../claims/Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows) translating both indices applies a common trace-preserving automorphism to the coefficients.
After the diagonal changes of coordinates the first two input columns and first output row shift up one height.
The full-output window keeps both endpoint column pairs, each with Gram diagonal \(2,2\) and off-diagonal \(-1\).
The same-height window loses only a zero row at the lower end and retains a single difference row at the upper end.
The endpoint ranks are consequently \(2+2\) and \(2+1\), and their products of positive singular values are \(3\) and \(\sqrt6\), respectively.
Adding \(n-1\) full copies proves (6), also for \(n=1\).
The hypotheses can hold together, for instance in the canonical ascending extension of the Haar Laurent algebra by \(b\mapsto b^2\), which preserves the constant coefficient.

**Schur metrics.**
For fixed positive \(\epsilon\), cyclic differentiation of the regularized logarithm gives the displayed derivative since \(X_s'=X_sJ\).
Its absolute value is at most the input width times \(\|J\|\) because the spectral factor is a positive contraction.
The trace of \(J\) vanishes, and the complementary resolvent factor converges to the kernel projection.
The metric \(H_s\) is bounded below by \(\|R_s\|^{-2}\) on the original kernel.
The isometry \(U_sH_s^{-1/2}\) preserves the kernel dimension and identifies the range projection in the trace derivative of \(\log H_s\).
The integrated regularized derivative therefore tends to the integrated metric derivative, with \(H_0\) the corner identity.
The regularized difference has a finite limit before removing the common kernel term, so a divergent omitted logarithm stays divergent without subtracting two infinities.

Right multiplication by the first shear leaves the left kernel unchanged, and the inverse shear takes the right kernel coordinates to \(VP\).
The inverse adjoint of the second shear takes the left kernel coordinates to \(WQ\).
Polar decomposition gives the same positive singular measure for each rectangle and its adjoint, so the two corrections add with the signs in (7).
Direct multiplication gives \(W^*\dot L V=\dot A+\dot B D^{-1}C-BD^{-1}\dot D D^{-1}C+BD^{-1}\dot C\), with both corner normalizations as stated.
This also covers zero corners and makes no claim for a pivot having only an unbounded affiliated inverse.

**Weighted graphs.**
The tree pivot has one diagonal factor of modulus \(\sqrt{c_e/\mu_{\mathrm{child}(e)}}\) per edge and per matrix coordinate.
The tree equations give the lift \(\sqrt{\mu_v/\mu_o}\) at \(v\), producing the residual, input metric and determinant in (8).
At trivial holonomy the adjoint equations for a unit chord flow cancel at each vertex because each traversed edge contributes the same magnitude \(\sqrt{c_e/\mu_v}\) there.
Invertibility of the tree pivot gives uniqueness.
The Gram matrix of these flows is therefore \(K\), and the root mass cancels in \(-\sqrt{c_e/\mu_o}\,\dot h_e H^{-1/2}\), yielding (9) after output normalization.
Different trees give isometric coordinates of the same compression.

For (10) the scalar incidence matrix has rank \(n-1\), so its exterior power of that degree has exactly one positive singular value, the product of the positive singular values.
The squared minors sum to its squared Hilbert–Schmidt norm.
A tree with deleted vertex column \(v\) contributes \((\prod_{e\in\mathcal T'} c_e)\mu_v/\prod_w\mu_w\), and cycle rows are dependent.
This accounts for the mass factor and the multiplier \(k/2\) after taking the logarithm.
Parallel edges can form a cycle and a loop has a zero incidence row at trivial holonomy.
A tree has no chord space and the empty minor for \(n=1\) contributes one.

**Source check.**
I verified the scaling pencil in [L110 v6, Realization III](../../ledger/Yin_L_A0110_v6.md#candidate-definitions) with \(t=u\).
[BSS13, arXiv v2, Section 1.3, p. 4](../../literature/pdf/BSS13--arxiv-v2.pdf#page=4) gives the orthogonal difference energy and degree normalization.
[Lyo03, arXiv v4, (2.1), p. 7](../../literature/pdf/Lyo03--arxiv-v4.pdf#page=7) and the [graph example on p. 8](../../literature/pdf/Lyo03--arxiv-v4.pdf#page=8) identify the squared incidence minors for trees.
[Remark 5.6 on p. 17](../../literature/pdf/Lyo03--arxiv-v4.pdf#page=17) gives the product of conductances under square-root weighting.
These comparisons agree with the uses in C838.
The proof handles independent vertex masses and operator labels locally.
I found no missing source input at the reviewed scope and did not audit unrelated results of those papers.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0838_v1.md#statement) | All three parts, including the algebraic and tracial quantifiers, fixed weights and formal variations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0838_v1.md#argument) | Complete proof of (1)–(10), including the two window conventions, both metric corrections, divergent logarithms, degenerate graphs and source comparisons. |
