---
author: Yin
---

# Independent review of the intersection, product and inverse tests for signed Gram strings

## Finding

At 2026-12-27T18:36 UTC I completed an independent review for Yin of the [initial decision of C2113 v1](../../claims/Yin_C_A2113_v1.md#decision-initial), dated 2026-12-27T18:34 UTC.
I worked in a separate context and took no part in developing the proof.
I read the fixed statement and argument, the relevant Task contract and the necessary mathematical inputs without the development discussion or any previous verdict on this proposal.
I formed my mathematical findings before checking the selected decisions and review coverage of the inputs.

The argument establishes the full statement under the infinite string hypothesis.
The intersection in (1) can be chosen to satisfy (2) at the same time, separately for each depth and each chain.
The product estimates use the uniform comparison for the recursively defined chain.
The inverse test uses the full matrices.
The construction at the end supplies a choice of negative factor with the required support property.
Existence of a string with that factor or any other allowed factor remains open, as do the torsion-free questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Lifting and compressing

The two signs give equal kernel dimensions, and the two eigenspaces on the kernel of \(I-T_j^2\) split by the complementary idempotents \((I\pm T_j)/2\).
Consequently the kernel dimensions of \(A_j\) double at successive levels and vanish since they are bounded by \(k\).
The positive Gram comparison and the uniform singular mass bounds in C2074 apply at every starting index.
In C2075 the decomposition into left cosets for \(A_j\) has at most \(1+K\) terms, with \(I-X_j\) at the identity coset.
This gives the lower comparison and the last bound of (3).
The upper comparison iterates by \(c\mapsto (Ld/a)\sqrt c\) for the recursive chain.
For the least subgroups the definition gives a finite constant at each fixed level, which suffices through (9).

Projection onto \(H_j\) removes exactly the terms of \(T_j\) outside \(H_j\) on an input supported in \(H_{j+1}\).
Oddness gives the exact recovery on \(H_{j+1}\).
Since the projection commutes with \(B_j^{1/2}\), dropping it after applying that square root and then using \(B_j\le c_jP_j\) gives the middle estimate of (5).
The two orders of \(C_j\) and its Gram expression justify both bounds in (4).
Starting with \(\|A_m v\|\le\sqrt{1+K}e^{-t}\|v\|\), (5) propagates the exponent unchanged down to \(i\).
Applying (4) to the same \(v_i\) at every subsequent level halves the exponent at each step, with \(\|v_i\|\le L^{m-i}\|v\|\).
Finally
\[
 L\|X_i v_{i+1}\|
 \ge \|v_{i+1}\|-\|(I-X_i^2)v_{i+1}\|
 \ge (1-\Gamma_m e^{-t})\|v\|.
\]
This proves the needed uniformity on all vectors in each chosen space.

The quadratic form of the compression on \(FJ\) is exactly \(\|B_m^{1/2}v\|^2\).
This gives injectivity and permits using (6) on the spectral range in (7).
In the odd part, all supported labels belong to the displayed list times \(J\), and every selected double coset is left \(H\)-invariant and right \(J\)-invariant.
Its projection therefore commutes with \(B_m\) and preserves right equivariance of the lifted map.
If all \(s\) adjoint squares on a common nonzero vector were spectrally below \(1/(9L^2s)\), their sum on that vector would contradict the lower bound \(1/(4L^2)\).
The join of the upper projections is the input projection, so subadditivity of the summed trace gives one of dimension at least \(\delta/s\).
The lower bound gives closed image, and the right \(J\)-equivariant polar isometry preserves that dimension.

One can fix the double coset and its entire finite list of occupied left cosets along a subsequence.
The equality \(h_1zJ=h_2zJ\) is equivalent to \(h_2^{-1}h_1\in H\cap zJz^{-1}\).
Conjugating the retained coefficients by \(z^{-1}\) embeds this last subgroup into \(J\).
The regular trace sees the identity copy in the decomposition into right cosets, with no index factor.
By (9) the image intersects the strictly higher spectral subspace of the compression trivially.
Thus its dimension bounds the lower spectral trace from below.
The new logarithmic parameter divided by \(t\) tends to \(2^{i-m}>0\), preserving (7) for each of the finitely many iterations.

### The same intersection in both conclusions

Appending \(z^{-1}\) on the right of every old representative and adjoining \(e\) gives precisely \(H\cap zJz^{-1}\).
Cancellation of the common suffix leaves a product with just one factor odd at its least index, since every higher level lies in the corresponding kernel.
All representatives lie in \(H_0\).
The first step uses \(F=\{e\}\) and \(i=m-1\), so its pair is the required translate even when \(m=1\).
The multiplicities \(2^i\) give the exponents \(2^m-1\) and \(2^m-m-1\) in \(N_m\).
For a fixed input coset and fixed original label, left multiplication hits at most one listed output coset.
This proves the integral coefficient bound after multiplication by \(q^2\).
With \(u=2t-2\log q\) the trace through \(e^{-u}\) is at least \(c/t\) along a sequence.
Each disjoint interval \([u/2,u]\) then contributes a positive constant to the integral of the decreasing tail.
There is no zero atom, and the positive logarithm is bounded on the spectrum away from infinity.
The resulting divergence contradicts the integral determinant inequality proved in C451 for sofic groups.

For the rectangular \(V\), moving the block rows to disjoint cosets preserves the squared trace norm \(\delta\).
The columns at the identity lie in the compressed spectral space.
Recovery on \(H\) gives \(\mathrm t(V^*Y)=\delta\), while the complement of \(p(t/2)\) costs at most \(e^{t/2}\|A_0Y\|_2\) in norm.
Consequently \(\|p(t/2)V\|_2\ge\sqrt\delta/(2L^m)\) for large \(t\).
One fixed block along a subsequence retains at least \(1/|F|\) of this lower bound.
Its product with its adjoint is a conjugate of a diagonal block of a projection, hence a positive contraction of trace at most \(\delta\).
Trace pairing gives \(\|E_{fJf^{-1}}p(t/2)\|_2^2\gtrsim\delta\).
The ratio in (2) is bounded below along that sequence by C2074 and \(\delta\ge c/t\).
Right translation by \(f^{-1}\) keeps \(H\) and the translated pair in the family and changes the compression list to \(Ff^{-1}\), conjugating its entries by \(f\).
Finally C2076 (8) applies to any subgroup with positive relative mass.
After diagonal extraction the selected left cosets have a common positive lower bound on their limiting masses, so only finitely many are distinct.
Apart from finitely many last occurrences a later repetition gives \(x_lx_{l'}^{-1}\in J\cap H_l\) of sign \(-1\).

### Arbitrary products and cancellation

Starting at \(b\), the iteration in (4) on unit vectors of the small spectral space gives the prefactor \((L/a)^{1-2^{-(j-b)}}\) for \(\|A_jp\|\).
The comparison for \(I-X_j\) costs at most \(\sqrt M\).
The telescoping estimate is therefore uniform in the order and in \(b\).
For \(D_0\ge1\) the bound
\[
 sL^{s-1}\sqrt M(L/a)e^{-c(s+1+\log D_0)}\le (2D_0)^{-1}
\]
holds with one sufficiently large \(c\), which can also ensure the uniform lower bound on \(\delta\) from C2074.
For \(D_0=1\), pairing with \(p\) gives real part at least \(\delta/2\) for every nonempty word.
Each entry of a coefficient of \(p\) is bounded by \(\delta\) by positivity and pairing with a contraction.
Parseval bounds the number above the Hilbert–Schmidt cutoff by \(16L^{2s}/\delta\), and the omitted pairing costs at most \(\delta/4\) by the coefficient sum of the word.
This proves (10) and the count by distributing the \(m!\) orders over the same finite set.

In the affine combination the coefficients sum to one, so the error on the range of \(p\) is at most \(1/2\), including empty words.
The squared trace norm is at least \(\delta/4\), giving (10a).
For the uniform average the upper bound from Cauchy–Schwarz at each collected label is \(h\sum_W\|W\|_2^2/(m!)^2\), giving exactly (10b).

### Affiliated inverses and sources

The products in (14) are valid in the matrix affiliated algebra by injectivity and finiteness.
Right multiplication by \(A_i\) verifies the first identity, and multiplication by \(C_i\) reduces the second to \(A_i+A_i'=2I\).
For a list of right cosets \(Ny\), adjoints give left cosets \(y^{-1}N\).
Against the one coset \(U\), C1931 (2) has \(D=N\cap U\) and index one for every nonempty intersection.
Disjoint lists give zero as in C583.
The first restriction uses \(U_i\), whose character acts on the restricted subgroup coefficients and on each representative separately.
The second restriction uses \(V_i\le U_i\), so the final subgroup is exactly \(L_i\).
This proves the asserted representation on \(S_i\) by induction from \(S_0=V_0\).
The list is nonempty since \(C_i^{-1}\ne0\).
A whole coset \(L_i y\) generates a subgroup containing \(L_i\) and \(y\).
Inverting in the smaller affiliated algebra therefore gives \(V_i\le\langle S_i\rangle\), with the reverse inclusion by construction.

In \(A_{i+1} C_i^{-1} A_{i+1}^*\) the sets \(x L_i y f^{-1}\) are right cosets of \(xL_i x^{-1}\).
Rewriting them as left cosets permits the commuting maps of C583 (5) to annihilate the affiliated sum.
Only the bounded total inverse needs a square-summable Fourier expansion.
Outside the union, the two lamps in each difference are distinct and each difference uses its own index, so the monomials cannot cancel.
This proves the support inclusion.
Intersecting each right coset with \(W\) gives either the empty set or a right coset of \(W\cap xL_i x^{-1}\) in \(W\).
Neumann's lemma as proved in C1129 yields (12), hence (13) with one \(x\) when the embedded group has no proper subgroup of finite index.

C1222 (2)–(4) with \(f=\mathbf1_{(0,1)}\) gives a negative logarithm for a sufficiently large fixed scale on the indicated torsion-free group.
A proper subgroup of finite index would produce a nontrivial permutation representation.
The norm bound for the symmetric sum gives \(I\le R\le (2|E|+1)I\).
The norm-convergent inverse square series has positive weights proportional to \(r+1\) in degree \(r\), and every label occurs in some degree.
The repeated negative block dominates the bounded logarithm of \(R\).
This proves the asserted choice of factor and leaves its occurrence in an infinite string conditional.

I found no missing source input at these interfaces.
I checked the selected decisions and the coverage of [R2041](Yin_R_A2041_v1.md#finding), [R2042](Yin_R_A2042_v1.md#finding), [R2043](Yin_R_A2043_v1.md#finding), [R393](Yin_R_A0393_v1.md#determinants-and-center), [R1897](Yin_R_A1897_v1.md#finding), [R529](Yin_R_A0529_v1.md#finding), [R1081](Yin_R_A1081_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding) and [R2050](Yin_R_A2050_v1.md#finding) at the uses below.
The attribution of the covering lemma uses the recorded check of Lettl and Sun, Theorem 1.1, in R1081.
I relied on the reviewed input theorems at their stated scopes without repeating their full upstream proofs or auditing external papers afresh.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2113_v1.md#decision-initial) | Fixed version dated 2026-12-27T18:34 UTC and its declared uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2113_v1.md#statement) | All quantifiers, (1)–(2) for both chains, (10)–(10b), (11)–(13) and the choice of factor. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2113_v1.md#argument) | Whole proof through (14), including successive changes of subgroup, positivity, dimension, tail integration, cancellation, affiliated supports and the final example. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Exact infinite string assumptions, injectivity and uniform two-sided singular mass estimates. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Both chains, sign restrictions, form comparisons with the appropriate constants and initial integral compression. |
| [Finding](#finding) | [C2076](../../claims/Yin_C_A2076_v1.md#decision-reviewed-conjugate-intersections) | Least-index argument and repeated left cosets from positive relative mass for the final subgroup. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant inequality on a sofic group with the zero atom omitted. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Affiliated intersection formula (2) after adjoints with common subgroup of index one. |
| [Finding](#finding) | [C583](../../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations) | Disjoint sums and commuting differences (5) applied before Fourier expansion of the bounded sum. |
| [Finding](#finding) | [C1129](../../claims/Yin_C_A1129_v1.md#decision-reviewed-triangular-tests) | The finite coset covering lemma inside the subgroup in (12). |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | A fixed boundedly invertible negative integral matrix on a finitely generated torsion-free group without nontrivial finite-dimensional representations. |
| [Finding](#finding) | [C2083](../../claims/Yin_C_A2083_v1.md#propagation-and-the-constant-splittings) | Support for forward propagation in (6) of C2083, derived directly in (4) here. |
