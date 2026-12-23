---
author: Yin
---

# Adjoining adjoints by one similarity and comparing singular tails

## Finding

At 2026-12-23T00:40 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1337_v1.md#statement) and [argument](../../claims/Yin_C_A1337_v1.md#argument) of C1337 v1 for Yin as registered in the [open decision of 2026-12-23T00:36](../../claims/Yin_C_A1337_v1.md#decision-initial).
I was a separate agent with no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I inspected the claim and followed its inputs at the uses below without proposer discussion, author defenses or prior findings on this claim.
I find the argument valid throughout the stated scope.

### Affiliated changes and rational operations

With the summed trace the two support projections of an affiliated rectangle have equal trace by polar decomposition.
Its inverse on the supports is affiliated by reciprocal spectral calculus.
Thus the column calculation in C398 works in the ambient finite algebra regardless of whether a coefficient ring contains supports or adjoints.
Product rank is bounded by each factor rank, and applying this also to the inverse changes gives rank invariance.
In C1192 (5) the high subspace can be cut at a finite upper threshold before intersecting it with the other low subspace and the kernel of the difference.
Both operators are defined on that intersection, so the estimate holds for unbounded matrices as well.

Polar truncation at \(e^{R/2}\) in each of two factors leaves a product, or for large \(R\) a sum, of norm at most \(e^R\).
The rank of the change is bounded by the sum of the two discarded masses.
For (2), truncating the inverse multipliers and the middle \(UZV\) at \(e^R,e^R,e^{-3R}\), respectively, recovers \(Z\) up to rank at most
\[
 d_{U^{-1}}(e^R)+d_{V^{-1}}(e^R)+d_{UZV}(e^{-3R})
\]
with truncated norm at most \(e^{-R}\).
Subtracting the resulting upper bound for \(d_Z(e^{-R})\) from the common rank gives (2) with the indicated closed endpoint for \(b\).
Applying the same argument to the inverse changes justifies both directions.
Finite unions of lists, decreasing the common positive scale and increasing the constant preserve (1) by monotonicity.
This also absorbs the fixed dilations and additive shifts of \(R\) in (5).

The block product in C1330 has inverse upper block \(A_1^{-1}c_1 b_2 A_2^{-1}\), and the border in (3) has Schur complement \(bA^{-1}c\).
The sum, product and inverse representations therefore work without adjoints.
The border rank difference is integral and lies in \([0,1]\) for a scalar.
Rank zero means zero, and rank one gives two full supports by faithfulness, hence an affiliated unit.
Testing nonzero denominators recursively and differences at the end proves equality of domains and of all relations under the marking.
For the estimates, \(d_{A^{-1}}(e^R)\le b_A(e^{-R})\), so both elimination shears and their inverses have controlled upper tails.
The small tail of the Schur complement is bounded by that of the resulting direct sum.
Finite elimination over a division ring uses only such controlled operations, permutations and nonzero pivots with their inverses.
This covers rectangular matrices, including rank zero.

### Critical projections

In the matrix amplification entrywise centering gives freeness over \(M_n(\mathbb C)\).
The meet of the \(i\)-th kernel with \(W\) has trace \(\operatorname{Tr}W-r(L_iW)\), so C515 (2) gives exactly the defect used here.
Writing \(K\) for the kernel projection of the stack, at any maximizer
\[
 \operatorname{Tr}W-\mathrm t(K)
 \le r(LW)=\operatorname{Tr}W-\mathrm t(K\wedge W)
 \le \sum_i r(L_iW)=\operatorname{Tr}W-\mathrm t(K).
\]
Faithfulness gives \(K\le W\) and equality of the closed image with the entire direct sum of the coordinate closed images, since one is contained in the other with equal trace.
The positive low subspace on \(W-K\) meets the original high subspace trivially inside the initial support.
The dimension formula bounds its trace by \(b_L(t)\).
The same reasoning applies to \((LW)^*\) on each coordinate image precisely because the full direct sum is its initial support.
This verifies (4) even for positive nullity.
Nested coordinate ranges give the displayed identity for \(D_{ij}\), and restricting the adjoint to their orthogonal difference gives the asserted small-mass bound.

C1274 applies to a constant pair of bounded rows over the scalar base.
Minimal trace gives strict negative defect on nonzero proper subprojections of each balanced increment and the corresponding strict inequality for the complementary projections on a first increment of positive nullity.
Its triangular estimate costs \(t^2\) per increment in the lower norm bound and at most \(Ct\) apart from the individual diagonal tails.
The terminal strictly deficient block adds no factor tail.
Thus (5) covers also \(h=0\), a final critical identity and a zero map.
Width zero is vacuous.

### Free factors and the two substitutions

The word splitting and the stack in C398 add identity blocks and clear by shears over the affiliated algebra.
All entries needed in those shears have controlled upper tails by finite sums and products.
For \(L_i^0\) the bounding multiplier is a contraction, and its inverse has singular values \(\sqrt{1+s^2}\) on the positive part with only ones on the remaining output.
Its high mass at \(e^R\) is at most \(d_{L_i^0}(e^{R/2})\) for large \(R\).
The bounded row belongs to its own von Neumann algebra.
Elimination for \(L_i^0W\) uses the original division ring because it contains the scalars.
Its integral rank and comparison pass to the bounded row on every fixed \(W\).
Maximization gives integral nullity, and only finitely many \(W\)'s enter the tail bound.
Undoing the elementary changes and composing the finite comparisons justifies iteration over free factors.

In the two substitutions the first normalized row is identical.
Mixed coefficients there need only upper bounds before the comparison.
For a fixed \(W\), a nonzero maximal Laurent minor stays nonzero as a rational function under either circle substitution since both functions have infinite image and avoid zero.
Larger minors vanish identically.
Off the finite zero set, the chosen minor of maximal size \(r>0\) is bounded by the product of the first \(r\) singular values, hence by a fixed constant times the smallest positive one.
Finite orders of vanishing give a power bound in arc length even at the extrema of \(5+4\cos\theta\).
Rank zero contributes no positive tail.
Equality of the defect functions permits exactly the same minimal flag.
The reverse inequality of (5) transfers control to the unchanged first row at that flag, and the forward inequality recovers it for the other stack.
This works in either direction without uniformity in \(W\).

Alternating products of centered elements from \(M\) and \(u^{-1}Mu\) expand into alternating centered letters in the original free product.
The second division ring has the same positive singular laws on corresponding elements by adjunction and unitary conjugation.
Restricting the substitutions to \(z^{-1}D^*z\) therefore supplies integral ranks and (1) before taking rational expressions.
Since \(1\le H\le9\), both changes by \(w\) are bounded, and \(wH^{-1}=(w^*)^{-1}\), \(Hw^{-1}=w^*\) give the stated adjoints.
Adjunction now exchanges the two generating sets and respects inversion.
The marked comparison after undoing the similarity concerns complex ring operations with no new adjoints and asserts no equality of singular laws.
The group realization follows from reduced words.

The bounds transfer for each fixed exponent, allowing test-dependent constants and power exponents as stated.
Integration with weight \(\gamma R^{\gamma-1}\) counts the absolute logarithmic moment on the nonzero singular values, since changing a single endpoint per singular value has zero integral.
Finite trace handles bounded intervals for every \(\gamma>0\).
The reverse implications use the bounded inverse similarity on each original element.

### Sources and limits

I checked the cited interfaces against the local arguments and source records.
C1299 uses [GY19, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) and [AP18, §9.1](../literature/AP18/readme.md#expectation-as-orthogonal-projection) for the tracial realizations, without separability.
The [normal inclusions](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) preserve affiliated operations by spectral truncation.
For C515 the [projection calculation](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) uses the [BBL21 boundary theorem](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) with invertible expected kernel after adjoining the complementary support in the finite-dimensional base.
The C1274 inverse estimates instead use the [interior identity (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) through C515 at positive regularization and the [bounded traced logarithm calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
No determinant identity for unbounded multipliers is needed.
I found no unresolved source use at these interfaces.
I relied on the recorded external statements at their checked scopes without reauditing the primary proofs.
This finding gives no group-wide determinant bound or Task completion judgment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1337_v1.md#statement) | All ranks, definedness, the complex marking, involution, two-tail comparison and decay consequences in both directions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1337_v1.md#argument) | Whole argument including (2)–(5), unbounded factors, common critical flag, substitutions, similarity and moment estimates. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Rank perturbation of strict upper tails in (5). |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Affiliated support ranks, word splitting and stacking. |
| [Finding](#finding) | [C1330](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Algebraic block representations and the border rank difference. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Nullity formula (2) for the bounded matrix amplification. |
| [Finding](#finding) | [C1274](../../claims/Yin_C_A1274_v1.md#statement) | Minimal flag and (3) for the constant sequence, including the terminal block. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Tracial free products and inclusions over the scalars. |
