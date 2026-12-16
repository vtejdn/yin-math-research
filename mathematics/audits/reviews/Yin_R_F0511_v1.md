---
author: Yin
---

# One projection for the inverse of a strict algebraic pencil

## Finding

At 2026-12-16T02:07 an isolated Codex reviewer outside proof development checked the entire candidate argument of [Yin_C_F0507_v1](../../claims/Yin_C_F0507_v1.md#decision-projection-candidate) dated 2026-12-16T02:05.
The initial inspection used the fixed mathematics, necessary inputs, Task scope and applicable rules, without prior review conclusions, strategy notes or proposer discussion.
I find the projection estimate valid in both orientations.
I checked the interfaces with the established project inputs and the complementary minor calculation itself.
This finding does not reassess the full proofs of those inputs or certify Task completion.

### Two different normalizations

The ordinary block of \(M^{-1}\) is \(\mathcal B\).
After permuting the selected indices, the determinant of a leading inverse block is the complementary determinant divided by the full determinant, by Schur elimination and then continuity if the complementary block is singular.
Undoing the permutations gives the sign and interchanges complementary row and column sets.
Thus every \((\det M)\det\mathcal B_{I,J}\) extends as one minor of \(M\), including across zeros of \(\det H\).
The height comparison through \(h+1\) costs \(O((1+h)n^{1-1/400}/w)=o(1)\) in area, since the maximum norm estimate is independent of the number of minors.
Eventually \(h+1\le N\) by the site bound.

The first height bounds each entry of \(Z\) by one and both residuals are the scalar \(e^{-v_1}\det M\) times the identity.
The score \(t=v_1-v_0\) thus gives an absolute residual bound \(e^{-t}\) without any gap assumption.
At a comparison point the inverse norm is at most \(N e^{t+w/20}\), sufficient below the score threshold.
Above it, \(w=o(g)\) and \(g=o(n/b^4)\) leave room for both the witness normalization and the recovery losses.
The separate order \(h\) choice supplies a denominator for column interpolation.
Submean for \(\log|f|\le0\) on the triple-radius disk gives relative bad area \(O(w/g)\) without comparing \(v_h\) with \(h v_1\).

### Conditional comparison and recovery

Given the candidate data and diagonals, revealing the marks on edges meeting the initial interval determines \(T\).
Revealing the remaining marks incident to \(T\) then freezes \(H\) and the correction.
The eligible cut bound guarantees the required degrees since \(0.4n/3>n/10\).
After the off-graph exposure the graph marks still have their product law with both weight bounds.
On the actual sample, the normalized transpose witness has residual at most \(e^{-t+w/10}<e^{-b^4}\).
Visibility tested with a normalized column of \(B\) gives unnormalized signal at least \(c e^{-b^3-w/10}>e^{-w}\) at all but fewer than \(n/100\) ordinary sites.
In particular the event has at least \(n/4-n/100>n/5\) positive centers per member.

Each alternative uses its own score and witness.
The reflected test concerns failure of an implication on the original conditional product law.
It allows every degree \(O(n)\) choice of \(2r\) columns at the base score, so a sample-dependent \(J\) and arbitrarily small columns cause no further conditioning.
Countable choices of points and minors and rational approximations of the finitely many observation spaces suffice after relaxation to \(e^{-t+23g}\), using the uniform bound \(N\) on the columns.
Minimizing over the compact coefficient sphere and integrating the resulting uncovered indicator gives a Borel test of the arrays alone.
Graph failures and the \(O(n^{1/100}n^{-20})\) per-size comparison costs are summable.
The implication therefore transfers under any coupling, with eventual visibility applied separately.

The correction has range in \(\mathcal J\otimes\mathbb C^q\) and its adjoint has the same range inclusion by Hermitian reflection.
The trace of the \(q\) copies formed with the rows of \(u\) is the observed scalar, with combined equation error at most \(e^{-t}\) modulo that range since \(\|u\|_{\rm HS}=1\).
The common exceptional sites are charged once per chart, and the remaining cost is \(O(n^{0.17}(1+h)^{2r})=o(n)\).
Normalizing a row of norm at least \(q^{-1/2}\) costs at most \(\sqrt q\) on top of \(e^{O(b^2)}\).
This yields the absolute bound \(e^{-t+24g}\) on a unit coefficient combination for each subset.
The squared moduli of the maximal minors of the leading right isometry sum to one, so contractivity gives the stated minimum stretch on some subset and hence (3), also in the rank-deficient case.

### Returning to the full inverse

The factor \(e^{v_1-F_0}\le e^{t+w/20}\) cancels the score in (3), leaving at most \(e^{25g}\).
The absolute denominator of every replacement or bordering ratio, multiplied by \(|\det M|\), is at least \(e^{v_h-g}\).
The corresponding numerator bounds are \(e^{v_h}\) and \(e^{v_{h+1}}\).
The correction is measurable from the allowed data for the tail bound, extending it by zero where \(H\) is singular.
Consequently \(v_{h+1}-v_h\le O(b^2)+w/4\) outside the combined exceptions.
Approximating the projected selected columns by rank at most \(2r-1\) and multiplying by \(R\) leaves error at most
\[
       N e^{26g}+N e^{g+w/4+O(b^2)}\le e^{28g}.
\]
Eventually \(28g<n/b^4\), and for \(r=1\) the indicated \(h-1\) positive logarithms sum to \(O(n/b^3)\).

The disk overlap is bounded and \((1+h)^{2r}n^{-\rho}+w/g=o(1)\).
Transposition preserves strict expansion and conjugates the arrays, preserving the site tests and the omitted set.
Summing the spaces over the finitely many sheets and charts and splitting the dimension budget between orientations gives the asserted simultaneous scope.
The finite exclusions are independent of the coordinate budget, so a countable regular exhaustion and successive pathwise thresholds give the stated \(o(n)\) version.
There is no estimate for the first \(2r-1\) singular values or for the exceptional area’s logarithmic integral.

### Source scope

The input statements and local calculations cover the substantive steps used here.
Only the elementary complementary minor identity is used from Yin_C_F0506_v1, independently checked above.
I found no outstanding source identification for the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Projected inverse](../../claims/Yin_C_F0507_v1.md#statement) | All quantifiers, both orientations, logarithmic consequence and exhaustion. |
| [Finding](#finding) | [Common normalization](../../claims/Yin_C_F0507_v1.md#scale) | Complete argument starting with the two height choices and the small-score case. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0507_v1.md#observation) | Conditional implication, transfer, common recovery, dimension and singular estimate. |
| [Finding](#finding) | [Column extension](../../claims/Yin_C_F0507_v1.md#columns) | Both minor ratios, tail, full inverse bound, transpose and pathwise formulation. |
| [Finding](#finding) | [Pencil and sites](../../claims/Yin_C_F0504_v1.md#statement) | Strict tuple, omissions, Schur complement and field-invertible sizes. |
| [Finding](#finding) | [Almost-sure problem](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Array and coupling scope only. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0504_v1.md#heights) | Charts, grids, enlarged index range, exterior and area comparisons. |
| [Finding](#finding) | [Complementary minor](../../claims/Yin_C_F0506_v1.md#inverse) | Direct check of the inverse identity only. |
| [Finding](#finding) | [Reflected test](../../claims/Yin_C_F0503_v1.md#statement) | Member-dependent scores and witnesses, uniform column test and error bounds. |
| [Finding](#finding) | [Visibility and tail](../../claims/Yin_C_F0502_v1.md#statement) | Transpose visibility and measurable correction at index \(h+1\). |
| [Finding](#finding) | [Mark construction](../../claims/Yin_C_F0504_v1.md#application) | Sequential exposure, graph and transfer to the prescribed law. |
| [Finding](#finding) | [Partial recovery](../../claims/Yin_C_F0495_v1.md#statement) | Uniform choices, trace observation, absolute residual and common exceptional sites. |
| [Finding](#finding) | [Dimension count](../../claims/Yin_C_F0504_v1.md#dimension) | Projecting the copies and adding the spaces over all families. |
