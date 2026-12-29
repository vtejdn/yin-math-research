---
author: Yin
---

# Factor approximation and isolated extreme ranks on the two tracial faces

## Finding

At 2026-12-29T19:26 UTC an isolated agent outside proof development independently reviewed the full statement and argument of C2424 v1 for Yin.
The input was the working file with Git blob identifier `eaeeaa0aca9ec2486186bed16c3e9a168a28fcd7` at checkout head `405f58241393154dd223ea3db653d1fc17f081b9`.
The reviewer received the fixed Claim, the Task scope and access to the necessary mathematical inputs, without development dialogue, author defenses or prior findings on the Claim.

**Verdict.** The proof establishes all three conclusions for both model classes and every indicated coefficient field.
The review covers the tracial comparison on \(kF_d\) for \(2\le d<\infty\).
The other reconstruction and completion requirements of A0009 v6 remain outside its scope.

### Factors and finite modules

For a factorial law the real and imaginary parts are self-adjoint contractions with the same generated algebra, and their moments recover the unitary law.
Thus C849 forces both trace coordinates in a decomposition of the actual pair to agree.
By C2422 both ranks then dominate \(r_\tau\) coordinatewise, hence equal it by averaging.
Lifting from the entire rank space proves extremality there as well.

The generators and inverses give the two finite presentations required by C990.
For the system defining \(\operatorname{Hom}_A(M,-)\), the identity on \(M\) gives normalized kernel dimension at least \(1/\dim_k M\).
If \(w_M>0\), subtracting \(w_M\rho_M\) leaves a nonnegative kernel dimension for the remainder.
The original tracial kernel would therefore have positive summed trace.
A nonzero solution in the trace Hilbert space spans, through its finitely many coordinates, a nonzero complex subspace stable under every generator and adjoint.
Compression to an irreducible part is normal and yields a matrix summand by C2419, impossible for a diffuse algebra.
The nonnegative continuous weights cut out closed faces, also after pullback to \(K\).

### Specialization and multiplicities

Conjugation invariance puts \(k\) inside \(L(\mathrm i)\), algebraic over \(k\cap\mathbb R\).
Conjugating an algebraic number over \(k\) preserves algebraicity, giving the converse test on its two real coordinates.
The finite separable extension over \(L(t)\) admits a primitive element, and monic division embeds the localized polynomial quotient in that extension.
The nonzero denominator and simple root give a real \(C^1\) branch near the chosen parameters.
All word traces use polynomials in the real data since inverses are adjoints.
Consequently one rational specialization fixes all real and imaginary trace coordinates already in \(L\) simultaneously, even for infinitely many words.
An empty basis already gives algebraic entries.
A nonzero determinant of a word basis persists nearby, and equality of word Gram matrices identifies the two full matrix algebras by a unital star isomorphism.
Restriction of scalars multiplies ordinary ranks and normalizing dimensions by the same extension degree, so extremality forces each indecomposable summand to give the original rank.

For a transcendental trace coordinate, translation of the first basis element by a rational number preserves algebraic independence and transports the minimal polynomial to an irreducible one.
The chosen real root thus gives a field embedding which fixes \(k\) after extending by \(\mathrm i\).
The complex minors of every evaluated matrix over \(A\) retain their vanishing or nonvanishing, while the changing trace distinguishes the copies.
Equality with a finite module rank would identify the kernels on scalar elements of \(A\), making the image finite dimensional over \(k\) and every word trace algebraic.
This also checks the stated change from \(\mathbb Q\) to \(\mathbb C\) for a transcendental character.
For example, the characters with first values \(\mathrm i,-\mathrm i\) and other values one have the same rank over \(\mathbb Q\) by conjugation.

### Simultaneous approximation

At each selection only finitely many weights are constrained by the sum bound, and each weight can exceed the threshold in at most one selected model.
The average bound \(1/l+\epsilon/4\) therefore holds uniformly over all modules.
Direct sums with a common multiple of the sizes realize the average exactly for matrices.
Every algebraic atom contributes its full central trace to a module weight.
The finitely many atoms heavier than \(\epsilon\) can be split by translating trace coordinates, avoiding all earlier new copies and changing the prescribed moments arbitrarily little.
Each new piece has mass at most \(\epsilon\), and at most one unchanged equivalence class can coincide with it.
Finite repetition clears all splitting denominators in the matrix case.
For unrestricted models the scaled supremum in C2419 is at most \(2\epsilon\), so total cost below \(3\epsilon\) suffices without attainment of the infimum.

In the dyadic tracial representation, finite stage expectations of a central element are scalar and converge in \(L^2\).
The shifts and their adjoints are Cauchy there by the rank bound and uniform norm bound, hence converge strongly on the dense algebra and then everywhere.
Their limits are mutual inverses.
On the initial zero cylinder of length \(m\), powers \(0\) through \(2^m-1\) agree with the finite shift powers because no step carries past position \(m\).
The resulting partial isometries and their adjoints give all matrix units at that stage.
The omitted tail of the diagonal has trace \(2^{-m}\).
Countable Borel spectral projections separate the amplified copies and the old block even when eigenvalues accumulate.
The cyclic steps and full cycle recover the amplified factor, including when \(r=1\).

The two positive invertible diagonal factors in the rotation recover \(X_2,S'\) by polar decomposition, and the upper right block then recovers \(H\).
Each multiplicity space is reached separately by the corresponding component of \(H\).
Left multiplication separates the summands and fills each defining factor, while right matrix units place any resulting column in any position.
Products through the added corner therefore generate the entire amplification.
The added block has weight \(r/(N+r)\) and the rotation costs at most \(2r/(N+r)\), with \(r/N\le2\epsilon\).
Telescoping bounds each word's rank error by its length times total cost and its moment error by twice that bound.
Summing over the words in a matrix controls its rank error, also under finite stage substitution.
Thus the new factor pair lies in the matrix closure and approaches the target on any prescribed finite set of observations, sufficient even for uncountable \(k\).

### Boundary and simplex assertions

An extreme rank of \(F\) with positive weight is the isolated module rank by faciality and C990.
Continuity detects this weight on an actual approximant, where the finite affine formula passes through the countable sum of central summands.
The diffuse part contributes zero, so an algebraic irreducible summand realizes that rank.
The remaining extreme ranks are those of \(F_0\) by faciality.

The free and rational function ranks differ on the second generator minus one, and neither kills a nonzero polynomial in the first generator.
Both are extreme by C2422 and C2393 v2, so both have zero finite weights.
For the rational function rank each matrix has only finitely many exceptional nonzero scalars by its Laurent minors.
Thus both scalar trace limits occur over both ranks, producing four extreme pairs.
Their equal opposite sums preclude a simplex even without metrizability, since distinct extreme rays in a lattice cone are disjoint.
For \(F_0\) the hereditary cone argument retains the lattice property of Liu and Zhang.
Any neighborhood of an extreme rank contains another point on a nonconstant segment starting there, hence a smaller open set missing the endpoint and meeting the dense extreme boundary.
For countable \(k\) the matrix coordinates are countable, and Theorem 2.3 of Lindenstrauss, Olsen and Sternfeld applies using singleton extreme faces.

**Source coverage.** I checked the cited project arguments at their uses and verified the external statements and hypotheses below.
The dyadic tracial construction also agrees with [Anantharaman and Popa, §1.6, pp. 22–23](../../literature/pdf/AP18.pdf#page=28).
I found no unresolved source input for these deductions.
I accepted the cited theorems at this scope without a fresh audit of their complete proofs or the entire earlier Claim chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2424_v1.md#statement) | Both classes, all stated fields, the closures, the isolated extreme ranks and both convex geometries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2424_v1.md#argument) | Full proof from trace extremality and module weights through field specialization, both approximations and the boundary and simplex arguments. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison on \(kF_d\) for \(2\le d<\infty\) only. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Extreme laws of the real and imaginary parts. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Kernel formulas, extraction, continuity, finite sums of weights and isolation. |
| [Finding](#finding) | [C2393 v2](../../claims/Yin_C_A2393_v2.md#decision-reviewed-division-face) | Extremality of the integer rank from \(k(t)\). |
| [Finding](#finding) | [C2419](../../claims/Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Matrix summands, normal compression, total cost infimum and rank estimates for unitary laws. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, rank lifting and lower bound, faciality and the free rank fiber. |
| [Finding](#finding) | [LZ26](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C for the full cone of ranks on an associative unital ring and its normalized base. |
| [Finding](#finding) | [LOS78](../../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 on p. 95 and the Poulsen characterization on p. 91. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Lemma 9.19.1 for a finite separable extension. |
| [Finding](#finding) | [dO14 U001](../literature/dO14/Yin_U001.md#do14-u001) | Theorem 5 for the simple real root away from the denominator zeros. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for finite stage expectations in the tracial representation. |
