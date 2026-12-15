---
author: Yin
---

# Independent review of the inverse bound from two planar variations

## Finding

On 2026-12-15T13:43 UTC an isolated agent outside proof development reviewed the statement and whole argument of [Yin C F0400 v1](../../claims/Yin_C_F0400_v1.md#statement), in the candidate revision dated 2026-12-15T13:39.
The initial inputs were the candidate, the applicable rules and Task scope, and the mathematical inputs identified below.
The reviewer formed the finding without development discussions, proposer defenses or earlier verdicts on this argument.

The proof establishes (3) for every fixed pencil and array family satisfying the stated assumptions, including \(q=1\), and the eventual simultaneous bound on the finitely many nonconstant strict diagonal blocks under each coupling.
The bound is blockwise for a triangular pencil.
It gives no estimate here for the inverse of the entire triangular matrix with its upper blocks, or for the total negative logarithmic tail.
This finding does not assess completion of F0012, F0013 or F0014.

### From the coefficient tuple to the panel test

Strict expansion on lines rules out a common noise kernel when \(q>1\), and taking orthogonal complements gives the dual expansion and hence the dual kernel condition.
For \(q=1\) a single nonzero coefficient suffices.
There is no shrunk subspace, so applying the matrix substitution criterion to the tuple including the drift and normalizing an invertible drift variable gives a regular affine base.
Such a base also rules out any factorization through a smaller free module.
Fullness and semicircular evaluation therefore give an affiliated inverse.
In particular this step needs no determinant asymptotics for the heterogeneous arrays.

For a minimal nonzero invariant space \(W\) of the derivative algebra at the base, the common kernel condition makes the sum of the images under the generators nonzero.
This sum equals \(M_0^{-1}((\sum_i B_i U)\otimes\mathbb C^b)\), where \(U\) is the span of the slices of \(W\).
It is invariant and hence equals \(W\), giving \(DU\subseteq\sum_i B_i U\) and \(b\dim(\sum_i B_i U)=\dim W\le b\dim U\).
Strict expansion and full image force \(W=\mathbb C^{qb}\).
Burnside's theorem applies over \(\mathbb C\), and the nonempty words span a nonzero ideal of the full matrix algebra.
This argument uses all active colors even when the prescribed sets concern a smaller family.

If every test were scalar, injectivity of the free-field evaluation would make each scalar difference zero over the free field.
For a border with denominator of size \(h\), Schur elimination gives rank \(h\) over that field, so polynomial inner rank gives a factorization through \(h\) columns.
At a regular substitution of size \(d\) the denominator already accounts for rank \(hd\), leaving zero rank for the Schur complement.
Truncated word shifts preserve regularity by triangularity and separate ordered coefficients.
By cyclicity of the ordinary matrix trace, each \(Z\) in the word span pairs to zero with \(M_0^{-1}(B_k C B_j\otimes I_b)\).
Nondegeneracy gives \(B_k C B_j=0\) for all selected pairs.
The selected \(B_j\) have ranges spanning all channels and the selected \(B_k\) have trivial common kernel, forcing \(C=0\).

For a nonscalar test, vanishing of the corner between two distinct projections in the equal-trace partition would, by permutations, imply commutation with every projection in that partition.
Freeness makes the centered alternating trace vanish, whereas commutation makes it the product of the positive label variance and the variance of the bounded transform.
Variance zero would give a scalar transform and hence a scalar affiliated operator by functional calculus.
The resulting positive singular mass persists at a smaller cut in a neighborhood by continuity in measure, so a finite cover gives common mass and size margins on the complex unit sphere.

### Uniform comparison with the finite inverse

After excluding the endpoints and the first panel there remain at least \(pn-2-\lfloor n/r\rfloor\) eligible sites for the second panel.
This suffices also when the endpoints coincide.
Different color pairs can use different partitions since each individual limiting test sees the same pair of label proportions.
Only finitely many colors and \(O(n^2)\) endpoint choices occur.

In the centered truncation the absolute contribution of an edge of multiplicity \(l\ge2\) is bounded by \((2\eta_n)^{l-2}/n\).
Only oppositely traversed tree pairs survive, so no common pseudovariance is needed.
With a given edge fixed, the other tree vertices and variance bounds leave the error bounded by the sum of that edge's variance deficits over both endpoints divided by \(n\).
Imposing deterministic labels only reduces this bound.
Distinct vertices have asymptotically product label frequencies, giving exactly the free label recursion, uniformly for these partitions.
The truncated expected moments of the Hermitian dilation control polynomial approximation at fixed positive height.
For an interval of radius \(R\) larger than the limiting support radius \(K\), the limiting upper bound for the squared tail error of a fixed polynomial is at most a fixed constant times \((K/R)^{2m}\) by using \(2m\) extra powers.

Small norm and small rank errors transfer separately through the dilation resolvents, including for the removed diagonals.
Changing one independent upper row group costs bounded rank, also after the channel trace, so fixed bounded-variation tests have exponentially small failure at fixed accuracy.
The polynomial number of panels preserves summability.
Choose the allowed fraction of low singular values so its product with the fixed rank factors stays below the free count margin.
The absence of a free kernel then permits a fixed cutoff \(\epsilon>0\).
The shift is smaller than \(\epsilon\) eventually.
Above that cutoff for the shifted matrix the inverse error is at most \(u^2/\epsilon^3\), and the regularized shift error is \(O_u(|\lambda|)\).
Taking \(u\) small and then a fixed mesh works because the regularized inverse has norm at most \(1/(2u)\), and the rank loss on the omitted space is uniform in the coefficient.
Thus (5) holds simultaneously for all \(C\) before any sample block is substituted.

### Conditional derivatives and summability

The independent scalar shift makes the determinant nonzero almost surely and preserves the conditional interval bounds.
With the other data fixed, each coordinate changes the matrix by rank at most \(2q\).
Differentiating in any coordinate does not increase the degree in the tested coordinate.
Excluding the real projections of the root neighborhoods therefore costs at most \(2qn^{-6}\) for each polynomial test, including tests on a first derivative.
An identically zero derivative polynomial satisfies its inequality directly.
The union over \(O(n^4)\) tests costs \(O(n^{-2})\), with no independence needed between tests.

The matrix is affine in the real coordinates, so the mixed logarithmic derivative is \(-\operatorname{Tr}(GH_aGH_b)\) wherever the determinant is nonzero.
The two direction columns have determinant of modulus \(2|\Im(\bar\gamma_1\gamma_2)|\).
Complex bilinearity costs at most two additional factors of order \(\delta_n^{-1}\) to isolate the directed units.
Their product under the trace selects precisely \(\operatorname{Tr}_q(G_{wv}B_jG_{il}B_k)\), including \(v=w\).
Bounding the panel norm by \(n\) times its largest entry and using (5) at \(C=G_{wv}\) bounds each block by \(O(n\delta_n^{-4})\) in Hilbert--Schmidt norm.
Summing squares over \(n^2\) blocks gives \(\|G\|=O(n^2\delta_n^{-4})\), so \(\lambda\|G\|=O(\delta_n^2/n)\).
Removing the shift loses at most a factor of two eventually, and the original failure event is intrinsic to the arrays.
Restriction and quotient by a tight subspace both preserve nonshrinking, so a finite union and first Borel--Cantelli give the stated block conclusion.

### Source scope

The identified inputs suffice for the uses above.
The [matrix substitution criterion](../literature/GGOW20/Yin_U001.md#ggow20-u001) applies to the homogeneous tuple including the drift.
For the affine border, [MSY23, Theorem 4.1](../literature/MSY23/Yin_U003.md#msy23-u003) supplies polynomial inner-rank preservation directly.
The Fock-space commutator calculation in the visibility argument verifies maximality for [MSY23, Theorem 3.1](../literature/MSY23/Yin_U002.md#msy23-u002), which supplies the full-linear-matrix hypothesis of Theorem 5.6.
The reviewer checked the statement of Burnside's theorem in [CKMYZ26 v2, Lemma 5.3, p. 43](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) against the original page.
The [bounded differences source](../../claims/Yin_C_F0186_v4.md#source-scope) applies to the independent row groups with influences \(O(1/n)\).
The review reused the recorded source checks at these interfaces and did not re-audit the foundational publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0400_v1.md#statement) | Conditions (1) and (2), summability (3), scalar case and simultaneous strict-block conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0400_v1.md#proof) | Entire argument, including nonscalarity, affiliated evaluation and the two-label test. |
| [Finding](#finding) | [Finite panels](../../claims/Yin_C_F0400_v1.md#finite) | Uniform labeled comparison, low singular counts, shift and regularization in (5). |
| [Finding](#finding) | [Mixed derivatives](../../claims/Yin_C_F0400_v1.md#mixed) | Conditional tests, directed factors and block isolation in (6) and (7). |
| [Finding](#finding) | [Operator norm](../../claims/Yin_C_F0400_v1.md#operator) | Block summation, removal of the shift and passage to strict factors. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within each size, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0385_v12.md#low) | Joint kernels for the noise and its adjoints. |
| [Finding](#finding) | [Matrix base](../../claims/Yin_C_F0385_v12.md#blowup) | Regular affine substitution and the full algebra spanned by nonempty words. |
| [Finding](#finding) | [Free fullness](../../claims/Yin_C_F0385_v15.md#argument) | Nonshrinking and absence of a free kernel, also checked directly by fullness. |
| [Finding](#finding) | [Free-field evaluation](../literature/MSY23/Yin_U004.md#msy23-u004) | Theorem 5.6 and affiliated invertibility for the semicircular tuple. |
| [Finding](#finding) | [Inner rank](../../claims/Yin_C_F0396_v1.md#visibility) | Fock-space maximality, evaluation of a zero border and extraction by word shifts. |
| [Finding](#finding) | [Off-diagonal panels](../../claims/Yin_C_F0385_v1.md#panels) | Label permutation, commutation and scalarity of the bounded transform. |
| [Finding](#finding) | [Array comparison](../../claims/Yin_C_F0397_v1.md#weak) | Truncation, total variance deficit, paired trees and rank and norm transfer. |
| [Finding](#finding) | [Fixed height](../../claims/Yin_C_F0396_v1.md#finite) | Dilation, polynomial approximation, rank loss and uniform coefficient mesh. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Bounded differences for fixed-accuracy singular tests under independent row changes. |
| [Finding](#finding) | [Triangular factors](../../claims/Yin_C_F0385_v12.md#factors) | Inheritance of nonshrinking and the finite strict-block decomposition. |
