---
author: Yin
---
# Coset subtractions for a minimal failure of a logarithmic bound

## Finding

At 2026-12-22T20:54 UTC I independently checked the full [statement](../../claims/Yin_C_A1311_v1.md#statement) and [argument](../../claims/Yin_C_A1311_v1.md#argument) of C1311 v1 as registered at 2026-12-22T20:51 UTC.
I find the proof sufficient for both conditional conclusions and the rank assertions.
I was a separate agent for Yin with no role in developing the proof.
I read the claim first, then its mathematical dependencies and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no prior finding on C1311 or discussion of its development.
After forming my findings I checked [R1263](Yin_R_A1263_v1.md#finding) for its coverage of C1310 v2.
This review does not decide the existence of either failure or the completion of A0006.

### Minimality and uniformity

On the support of \(|B|\), polar decomposition transfers the singular values to their reciprocals for \(B^\dagger\).
Integrating the tails therefore counts \(\min\{(-\log t)_+,R\}\) at \(t>0\), with no contribution from the kernel or zero padding.
The positive logarithmic integral for \(B\) is bounded by the source dimension times \(\log^+\|B\|_{\ell^1}\) for nonzero \(B\).
Thus the uniform failure tested here means unbounded loss at bounded sizes and coefficient norms.

In the uniform problem the least pair is taken over all such bounded families in the class.
Integrality bounds the edge count by the coefficient norm and leaves finitely many possible patterns and coefficient lists at fixed bounds.
An unbounded sum over components would force one component to be unbounded on a subsequence.
Every component in a disconnected pattern without isolated vertices has a smaller pair, even when the first coordinate ties.
The same reasoning applies to infinite loss for one matrix.
The tree multipliers are diagonal unitaries and are bijective on the labels within each entry.
By [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and the [right coset decomposition](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors), restriction to the generated subgroup and inclusion in an overgroup preserve spectral cuts, their sum traces and the generalized inverse.
Only the generated subgroup needs to stay in the class.
Every deletion and every genuine split uses bounded sizes and norms, with at most one new row per edge in the split matrix.
Hence a failure of a common bound for these smaller pairs would contradict minimality at one of finitely many pairs.
For a single matrix only finitely many deletions and edge partitions occur.

### Deletion with a kernel

The low right cuts in (4) cost the sum of the discarded traces.
For products the additional cost is the trace of the right support of the part mapping into the discarded target, bounded by the trace of that target by polar decomposition.
The sum estimate shifts the integration interval by \(\log 2\) and the product estimate gives twice the integral up to \(R/2\).
These bounds are uniform at the indicated sizes and apply also to coordinate compressions.

In (5), \(q\le p\) gives \(qpX=qX=0\), hence \(X B pX=pX\).
The factor \(B pX\) has only row \(k\) possibly nonzero.
The complementary part \(B_0^\dagger(B_0X)\) has bounded logarithmic integral because \(B_0X\) is a restriction of the projection \(BX\).
This also covers deletion of the sole row, when \(1-p=0\).
Thus (6) holds without injectivity or surjectivity.
If the rank did not drop, faithfulness would give \(p=q\) and the complementary part would equal \(X\).
Its uniform bound excludes such deletions eventually along the sequence tending to infinity.
Passing to \(B^*\) gives the column assertion.
With integrality for all the row submatrices, a row acting nontrivially on the current kernel increases rank by a positive integer at most one.
Reaching the full row space before exhausting the rows would permit deletion.
The same argument for columns forces full square rank, which gives the affiliated inverse.

### Recovery on cosets

In (7) the rows of the cut polar part have entries over \(H\).
The translates have disjoint Fourier supports in each column, precisely the orthogonality in [C581 (7)](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
Summing over columns gives \(\|W\|_2^2=\operatorname{Tr}(p)\).
Its right support lies under \(p\), and the row of translating unitaries has norm \(\sqrt l\).
Thus \(3\operatorname{Tr}(p)/4\le l F_W(1/2)\le l F_V(t)\), which suffices for (7).
Integrating after the factor two shift costs only the fixed trace times \(\log 2\).

A split increases the number of nonempty vertices at fixed edge count and lowers the first coordinate of (1).
The translated coefficients in each original row of \(Bc\) obey (7), even when their representatives are outside \(G\).
Stacking the recovered entries costs a bounded number of coordinate maps and sums in (4).
Since \(Bx\) is bounded, this proves (8).
Adding the split rows back gives \(\tilde q\le q\), so \(\tilde q x=0\) and the reconstruction of \(x\) uses only \(x-c\) and \(\widetilde B^\dagger(\widetilde Bc)\).

Without a split the identity tree edges propagate one coset \(dH\).
The other labels stabilize it, placing \(G\) inside \(L=dHd^{-1}\).
The failure of containment in a chosen coset implies \(d\notin H\), equivalently \(d\notin L\).
The adjoints of the two terms in each entry therefore have disjoint cosets \(L\) and \(d^{-1}L\).
Equation (7) recovers the first term after a coordinate compression.
Taking adjoints of the whole matrix preserves the tree and exchanges left and right cosets, including the noncontainment hypothesis.

### Common intersection and sources

For [C1310 v2 (3)](../../claims/Yin_C_A1310_v2.md#statement) there are \(r+1\) summands, including \(x\) over \(G\).
All pairwise intersections equal \(K\), so Fourier orthogonality off \(K\) gives its hypothesis (1) entrywise after square padding.
The sum trace preserves all positive singular tails under padding.
Compressing the first corrected matrix to the chosen column cannot increase those tails and leaves a correction over \(K\).
The two scalar comparisons of truncated logarithms cost at most an additive \(\log 2\) per unit of trace and a factor two for \(R\ge1\).
Below one the integral is bounded by the source dimension.
Now (2) applies since \(K\lneq G\).
The conjugation example uses one subgroup and the row version follows by adjoints.
No family estimate under arbitrary changes of trace is needed.

I checked the [argument of C1310 v2](../../claims/Yin_C_A1310_v2.md#argument) through the simultaneous corrections and integration and confirmed the independent coverage of that version in R1263.
In particular [C1302 (4)](../../claims/Yin_C_A1302_v1.md#statement) handles zero sum under exactly the same orthogonality hypothesis.
For nonzero sum the geometric bound on the traces of the tail joins permits the corrections to converge in measure in the common algebra.
The integrated estimate scales homogeneously with the finite trace.
I found the source coverage adequate at these uses.
I accepted the recorded [AP18 spectral and affiliated calculus](../literature/AP18/readme.md#central-spectral-variables), [tracial expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) and [FK86 measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) for the finite tracial algebras and their matrix amplifications without re-auditing the original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1311_v1.md#statement) | Both choices of minimal pair, normalization, uniformity in (2) and (3), row and column conclusions, conjugation, rank loss and conditional invertibility. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1311_v1.md#argument) | Entire proof including the tail estimates, deletion with nonzero kernels, coset recovery, both partition cases, the common intersection and all named inputs at their uses. |
