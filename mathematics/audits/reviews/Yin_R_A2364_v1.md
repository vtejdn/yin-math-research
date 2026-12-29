---
author: Yin
---

# Matrix coefficients on colored paths and sharp singular value bounds

## Finding

On 2026-12-29T17:29 UTC an isolated agent outside proof development independently checked [C2394](../../claims/Yin_C_A2394_v1.md#decision-initial) through the initial decision, Git blob `6ce06cd288d6b33252fdce4e71c6eb4664a39995`.
The reviewer received the proposal and its named mathematical support without proposer discussion, defenses or prior findings.
The full claim follows, including the two sharp exponents.

### Construction on a subspace

Condition (1) holds on every nonzero remaining space \(V'\).
The penalty and the previous forms increase together, and the identity costs on the free variables bound the minimizers whenever the minimum stays bounded.
In the bounded case the residual tends to zero, while testing any exact solution gives the reverse inequality for the limiting minimum.
Finite dimensionality gives norm convergence of the bounded increasing forms.
Thus each transformed kernel coordinate is onto, and including the prescribed coordinate in the cost gives \(S[x_i]\).
The least norm right inverse of \(T_i\) therefore gives
\[
 (T_iT_i^*)^{-1}=H_i^{-1/2}S H_i^{-1/2}.
\]
Taking traces of the complementary projection now gives the rank \(\dim V'-\operatorname{Tr} S^{-1}\), impossible by (1).
This argument needs no commutativity of the forms.

Consequently the normalizing norm diverges.
Testing exact tuples and increasing the previous forms to the current ones before division gives (4) simultaneously for all tuples in the kernel.
The limiting sum has norm one and kernel equal to the intersection of the individual kernels.
After the change by \(J\), (4) applied to differences makes the map in (5) single valued and contractive even for singular \(h_b\).
Its extension leaves a difference factoring through the row, and testing a single component in \(N\) gives \(B_i A_b N=0\) for every \(i,b\).

### Paths and traces

The paths are walks with no immediate reversal of the same edge, allowing later revisits.
By proper coloring, two consecutive traversals repeat a color exactly when they reverse the same edge.
Each column has every color, and a row has at most one edge of each color.
For transport along \(p\) followed by \(i\), the pullback of a term of color \(b\) has unitary factor \(U(p)^*U_i^*U_b\).
This gives cancellation for \(b=i\) and precisely the extensions \(wib\) otherwise, including distinct parallel edges.
Each longer word splits uniquely at its last two letters.
Thus the row contraction acts on each matrix column once, and the sum of the allowed \(Q_i\) gives the preceding squared norm.
The empty word gives a positive matrix of trace one, hence of Hilbert-Schmidt norm at least \(r^{-1/2}\).

For each transported block the tracial Cauchy-Schwarz estimate sums over its entries without a dimension factor.
For \(P_{vu}\), using the two corresponding columns of \(P^{1/2}\) bounds each squared entry after partial trace by the product of traced diagonal entries, giving \(p_u p_v\) after summation.
In the ordinary representation the blocks of \(P\) and \(XP\) are outer products, so the sum of squared inner products is bounded by the product of squared vector norms even in infinite dimension.
Counting at most \(n\) starts per word and at most \(b\) occurrences per ordered pair across all lengths gives the first two sum bounds.
Using \(m_j\) in place of \(n\) for the weighted sum leaves at most \(b(\sum p_u)^2=b\).
For paths through length \(2L\), girth greater than \(4L\) excludes a repeated vertex or two distinct paths with common endpoints, counting parallel edges as a cycle of length two.
In this \(b=1\) example, uniqueness of the prescribed prefix persists by deterministic continuation and supplies at least \(2k\) unit reciprocal terms.

### Quantitative conclusions

Some \(F_j\le(2k)^{-1/2}\le(2r)^{-1/2}\), so the accumulated error yields (7) with \((1-2^{-1/2})^2>1/24\).
Testing unit vectors gives the operator bound.
For the normalized spectral projection, the initial segment through \(\delta/(24rb s^2)\) lies within \(L\) and contributes at least \(\delta/(96r^2b s^2)\) to the squared sum bounded by \(b/\delta\).
This gives (8) since \(\sqrt{96}<10\).

The successive dimensions sum to \(k\), and each color gives an isometry, so all earlier terms in the triangular equations have graph-independent norm bounds.
Substitution costs at most one factor \(u^{-1}\) per stage.
Polar decomposition preserves the good subspace dimension under the fixed input change.
For \(u^q=2C_0s\le1\) the estimate on this subspace excludes every nonzero vector with spectral support in \([0,s]\) for \(|Y|\).
Projection onto the orthogonal complement of the good subspace is therefore injective on the small spectral subspace, and polar decomposition gives the trace bound even for a nonclosed projected range.
Thus \(C=10kb(2C_0)^{1/q}\) works also above the cutoff by the total dimension bound.
Taking \(u=(24kbLn)^{-1/2}\) retains every vector, and integrating the small spectral mass at \(e^{-t}\) bounds \(\mathrm t((\log|Y|)_-)\) by \(qCn\).

For the cosets, injectivity on \(E\otimes\ell^2(G)\) forces (1) by polar decomposition over the group von Neumann algebra, and the representatives yield the stated \(H\)-unitaries with one injection per color.
On the line each alternating word of length \(2j\) has \(\max(0,n-j)\) starts.
With \(L=n\) the reciprocal sum diverges as \(n\) grows.
The test vector is supported away from both ends for fixed \(k\), and the shift cancels every component except the last difference.
Its norm ratio is \(O(n^{-k})\), giving normalized mass at least \(1/n\) at that scale and excluding any stronger power in either estimate since \(Ln=n^2\).

The [scalar predecessor](../../claims/Yin_C_A1735_v1.md#correlations-at-the-endpoints) supplies the indicated method.
The matrix proof establishes its own estimates.
This review covers that attribution and the full local proof, with no separate assessment of the predecessor's other conclusions or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2394_v1.md#statement) | All graph and coefficient hypotheses, counting, operator and logarithmic bounds, stage exponents, examples and coset application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2394_v1.md#argument) | Whole proof from the increasing quadratic forms through both trace estimates, triangular combination and sharpness. |
| [Finding](#finding) | [C1735](../../claims/Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar endpoint correlation and propagation method, including path conventions and spectral projection test. |
