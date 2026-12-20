---
author: Yin
---

# Independent review of the Kneser inequality for the regular representation

## Finding

At 2026-12-20T11:39 UTC I completed an initial independent review of the full [statement](../../claims/Yin_C_A0935_v1.md#statement) and [argument](../../claims/Yin_C_A0935_v1.md#argument) of C935 v1 under its [open decision](../../claims/Yin_C_A0935_v1.md#decision-initial) of 2026-12-20T11:34 UTC.
I worked in a separate agent context without participation in developing the proof.
I read the claim, its indicated inputs and the relevant contract scopes without prior findings on this claim, development dialogue or author defenses.
After my initial source check I reread the rendering that makes the subgroup coefficient identity explicit and limits the C836 attribution to tracial inclusion and affiliated operations.

**Mathematical conclusion.**
The argument establishes (1)–(3) with the stated multiplier assertions, examples and support threshold for the specified nonzero subspaces.
I found no unresolved implication in (4)–(8) or the remaining proof.
This conclusion concerns scalar subspaces of the regular representation.
It gives no integrality conclusion for arbitrary group-ring matrices and supplies no Task completion assessment.

### Products and projections

The product bound \(\|ab\|_2\le\|a\|_2\|b\|_2\) and density of algebraic tensors identify \(R\) with the closure of the range of \(D_0^*(P\otimes Q)\).
Multiplying by the adjoint gives the operator in (1), with no conjugation of the second factor.
Its identity diagonal \(\tau(P)\tau(Q)>0\) rules out \(L=0\).
The edges of \(L\) join \(h\) to \(s h\) for \(s\) in the support of \(L\delta_e\), so connected components are exactly \(Hh\), even for nonnormal \(H\).
Commutation of a diagonal operator with \(L\) is constancy along these edges.
For an invariant subspace with projection \(E\), the normal Hilbert–Schmidt diagonal \(Z\) has \(\|EZ\|_{\rm HS}=\|ZE\|_{\rm HS}=\|EZE\|_{\rm HS}\).
The orthogonal right blocks of \(EZ\) therefore force \(EZ(I-E)=0\), which validates the use of level sets also for complex multipliers.

Testing the subgroup expectation against \(\lambda_s^*\) for \(s\in H\) retains precisely the coefficients on \(H\).
Its blocks are the compressions to \(Hg\), and their supports are the range projections of \(1_{Hg}P\).
The closed sum of these ranges contains \(A\) by finite coset truncation and is invariant under right translations.
Since each \(1_{Hg}\) commutes with \(L\), the products on a common block lie in \(R\), while products across distinct blocks vanish.
Continuity gives \(A_H\cdot B_H=R\), so (4) applies again with the same \(H\).

### Covariant fields and unbounded products

For countable \(G\), the squared row norms of \(P,Q\) are the constant diagonals of \(PP^*,QQ^*\).
The independent circular coordinates therefore give the stipulated covariances by square mean convergence.
Reindexing the sums by \(k\mapsto kg\) gives the claimed covariance under the measure-preserving sample action, simultaneously up to a null set.
The weakly closed field algebra of [C930](../../claims/Yin_C_A0930_v1.md#the-integral-error) applies to this probability space and to the doubled one.
The identity diagonal gives a normal state, faithful by positivity and covariance.
For each \(h\), the expected squared entry at \((h,e)\) equals that at \((e,h^{-1})\), proving the row and column trace equality after summation.
The amplified trace sums both input components.

The diagonal cutoffs of \(M_x,M_y\) converge in tracial \(L^2\) by the finite site variances.
I checked the affiliated operations and support identifications in [C836](../../claims/Yin_C_A0836_v1.md#inclusions) and [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), with the finite-trace closed product convention of [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface).
The derivative in C935 is used only as a first variation at each site.
The argument needs no everywhere defined sample map on \(A\oplus B\).
Since \(F(P\oplus Q)=F\), its right support is dominated by \(P\oplus Q\).
Subtracting the right support from \(P\oplus Q\) gives \(K\), and polar decomposition equates the traces of the right support and \(T\), proving (5).

For bounded approximants, tracial \(L^2\) convergence gives square mean convergence of every fixed column by covariance and of every fixed row by adjunction.
Their entry limits agree, and the column norm formula detects equality in tracial \(L^2\).
A bounded field on the left acts continuously on columns and one on the right acts continuously on rows.
In particular for a bounded compatible \(W\) the entries of \(M_y P W\) are \(y_h(PW)(h,j)\), even if \(W\) depends on \(y\).
This verifies the column substitutions without a domain assumption on an arbitrary random vector.
Finite spans of the sample columns have measurable projections and their increasing limit is covariant because translations permute the columns and translate their values.
By the column formula this projection is the least one fixing \(F\) on the left.
It equals \(T\).
For \(a=P\delta_j\), the squared norms of \(a(Q\delta_k)\) sum to \(\tau(Q)\|a\|_2^2\), so the Gaussian sum converges in square mean with values in \(R\).
The exchanged calculation covers the other columns and proves \(T\le L\) almost surely.

### Rotation, cut and deterministic stabilizer

Ignoring the primed coordinates preserves the trace and supports.
Rotation on the doubled space commutes with the action and preserves the Gaussian law.
Continuity on cylinder functions extends to scalar \(L^2\), then to the identity columns of \(K\) by the invariant tail bound.
For bounded approximants \(B\) of \(F'\),
\[
 \|F'(K_t-K)\|_2\le 2\|F'-B\|_2+\|B\|_\infty\|K_t-K\|_2 .
\]
Thus cancelling \(\sin t\) in \((I-T)F_tK_t=0\) for small nonzero \(t\) and taking the limit proves (6).
A sequence of angles suffices.

For \(D=J_\epsilon\oplus J_\epsilon\), the right support of \((I-D)K\) is \(K-K_\epsilon\) and the left support lies under \(I-D\).
This gives the stated factor two without assuming commutation.
The discarded trace tends to zero because the site variances are positive.
For a column \((a,b)\) of the unprimed meet, (7) follows by the checked right and left multiplication rules from \(FK_\epsilon=0\) and (6).
Conditioning on the unprimed sample fixes \(T,a,b\) and gives
\[
  \mathbb E'\|y'a+x'b\|_2^2=\tau(Q)\|a\|_2^2+\tau(P)\|b\|_2^2 .
\]
Testing against \(\overline{\eta'_j}\) and \(\overline{\xi'_j}\) is integrable by Cauchy–Schwarz and recovers exactly (8) in the fixed closed range.
Fubini and the countable tests for \(\epsilon=1/n\) suffice.

On the retained sites the kernel of the scalar row \((y,x)\) is spanned by \((x,-y)\), whose norm is at least \(\epsilon\).
Thus the coefficient \(h\) is square summable, and its multiplication sends the two column families to \(-b(P\delta_j)\) and \(a(Q\delta_j)\).
The Hilbert–Schmidt argument applies to \(T_\omega\) and every nonzero level is finite.
For a fixed finite set \(S\) the preservation event is measurable by the entries of \((I-T)1_ST\).
On that event, \(T\le L\) forces \((I-L)1_S y(P\delta_j)=0\) up to a null set.
If the event has positive probability then each scalar coordinate, a finite Gaussian linear combination, vanishes almost surely on the whole space.
This uses the unconditional Gaussian law and requires no independence from the event.
Testing against \(\overline{\eta_k}\) and using density gives \(1_SR\subseteq R\).
Countability of the finite subsets removes the exceptional events simultaneously, so the implication applies to every sample-selected finite level.

For infinite \(H\) no nonempty finite level can be a union of right cosets, forcing \(K_\epsilon=0\).
For finite \(H\) all columns lie in the closed sum of the lines spanned by the restrictions of \((x,-y)\).
These lines are nonzero almost surely on every block and define a measurable covariant projection by normalization on each block.
The sum of its two diagonal entries over the sites of \(H\) is one, with equal expectations at each site by right translation.
Its trace is therefore \(1/|H|\).
Taking the cut limit and using (5) and \(T\le L\) proves (4).

### Scope and source checks

For arbitrary \(G\), the countable supports of the two identity columns generate a countable subgroup on whose right cosets both operators act by identical blocks.
The positive compression in (1) and its support inherit this decomposition, preserving all three traces and the subgroup generated by \(L\delta_e\).
The finite subgroup equality case has coset indicators spanning the product and normalized trace \(1/|H|\).
In the torsion-free case finite \(H\) makes \(L\) a nonzero scalar projection, hence \(I\).
Infinite \(H\) gives (3) directly.
Iteration uses continuity of multiplication through the successive closures and diagonal compression of \(P^{\otimes k}\).
At \(k\tau(P)=1\) faithfulness forces full support, with no bound on the inverse.
For the arc example the [Fourier trace convention](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) gives Haar measure for the support projection.
Convolution is supported on the circular sum, of measure \(\min(1,\dim_G A+\dim_G B)\) including at equality of the sum with one.

The named inputs match their uses in the reviewed rendering.
I checked [Mirandola and Zémor, arXiv v2](../literature/MZ15/readme.md#yin), pp. 5–8, directly for the stabilizer and Theorem 3.3.
In the finite complex case the stabilizer dimension divided by \(|G|\) is the number of blocks divided by \(|G|\), giving \(1/|H|\).
The [earlier tensor bound](../../claims/Yin_C_A0912_v1.md#all-sites-at-once) gives an eventual lower bound through \(D\rho^{k-2}<1\) in its [scalar scope](../../claims/Yin_C_A0912_v1.md#scalar-bounds).
Both are comparisons only.
I did not re-audit the external proofs or make a priority claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C935 statement](../../claims/Yin_C_A0935_v1.md#statement) | All discrete groups, nonzero invariant inputs, support and multiplier descriptions, both bounds, equality examples and torsion-free powers. |
| [Finding](#finding) | [C935 argument](../../claims/Yin_C_A0935_v1.md#argument) | Whole argument through (1)–(8), the cut, the deterministic stabilizer, all cardinalities and endpoint consequences. |
| [Finding](#finding) | [C930](../../claims/Yin_C_A0930_v1.md#the-integral-error) | Covariant field algebra and trace for a countable probability-preserving action. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#inclusions) | Tracial inclusions, affiliated operations and preservation of supports. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated matrix supports and dimensions at the kernel and cut. |
| [Finding](#finding) | [MZ15](../literature/MZ15/readme.md#yin) | Statement and stabilizer comparison for finite-dimensional spaces. |
| [Finding](#finding) | [C912](../../claims/Yin_C_A0912_v1.md#all-sites-at-once) | Comparison with eventual uniform control of high powers. |
