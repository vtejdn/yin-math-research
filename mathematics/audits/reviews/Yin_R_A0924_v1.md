---
author: Yin
---

# Rank recovery and continuity of affine spectral comparisons

## Finding

At 2026-12-20T14:40 UTC an isolated agent for Yin independently checked the entire statement and argument of [C966 v1](../../claims/Yin_C_A0966_v1.md#decision-initial) registered at 2026-12-20T14:37 UTC.
The reviewer had no part in proof development and received the open claim, its mathematical inputs, the applicable rules and the human requirements for the [A0009 scope](../../tasks/Yin_T_A0009_v1.md#contract).
No proposer discussion or prior finding on C966 was consulted.
The reviewer checked the uniform comparison argument of C965 directly and then confirmed its [selected decision](../../claims/Yin_C_A0965_v1.md#decision-reviewed-free-uniformity).
The argument of C966 establishes all the stated conclusions.
This finding covers the listed letters and unrestricted affine coefficients, with no requirement that perturbations preserve other relations of the original tuple.

### Rank and paths

The polynomial inner rank in [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) bounds the evaluated rank even for affiliated substitutions because an intermediate space of width \(h\) has dimension \(h\).
If \(h=0\) the rank stays zero.
For positive \(h\), independent columns followed by independent rows on those columns give the required invertible square submatrix over the division ring.
An invertible finite substitution for that submatrix fixes one amplification size for this pencil.
The normalized amplification trace preserves the original measurements and leaves the outer diagonal trace summed.
The size need not work for all pencils at once.

At that size the determinant polynomial cannot vanish on a Hermitian real form, or on all unitary tuples by the cleared Cayley substitution with dense complex image.
These are separate choices.
On the linear path, with the displayed weight \(W\), each \((WQ_l)(WQ_l)^*\) is bounded by \(I-W^2\), and \(W\) has an affiliated inverse.
Thus [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) applies without a boundedness hypothesis on the original letters.
On the unitary path the square root avoids \(-1\) even if \(X_i^*A_i\) has that eigenvalue.
The skew-adjoint transform gives invertible real-parameter pivots, and at \(t=1\) the product is \(X_i C_i^2=A_i\) in that order.
The negative output blocks and stacked identities in the border restore the plus signs of the affine pencil after elimination.
For either polynomial matrix of size \(d\), full rank at \(1\) makes each sublevel at \(d-1/n\) finite on the complex line.
Avoiding their countable union near zero gives full rank at every chosen index.
The norm and rank estimates of [C964](../../claims/Yin_C_A0964_v1.md#perturbations-of-graphs) apply to the two parts of a measure-small difference, so the resulting sequences pass every fixed test.

### Quantifiers and the modulus

At each index the comparison supremum bounds the difference for every common scaling \(sL\), hence the absolute rank difference by taking \(s\) to infinity there.
Choosing the sequence separately for each \(L\) gives the lower bound on \(\omega\) even with the stated restrictions.
It also forces a full square pencil to retain full rank if fixed ranks are continuous.
The kernel contribution and the input width bound \(r\) between \(b-\min(a,b)\) and \(b\).

Conversely [C965](../../claims/Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) assumes fullness only at the limit.
The [normalization of C963](../../claims/Yin_C_A0963_v1.md#a-regular-limiting-representation) preserves the scalar identities in both quotients by sequences of vanishing rank, since the changes of coordinates are invertible there regardless of their norms.
Choosing a largest scale keeps the pivot ratios bounded.
The resulting common graph has a full limiting denominator, exactly the case of [C964, equation (4)](../../claims/Yin_C_A0964_v1.md#an-affine-denominator).
Its two input traces have the same subsequential limit, excluding any fixed positive discrepancy along moving pencils.
For uniformly bounded tuples C964 recovers joint star moments using the common positive lower bound on the input blocks of the individual graphs.
Norm-convergent witnesses for bounded \(X\) are themselves uniformly bounded.

In one row or column a nonzero entry bounds the defect from above and padding a scalar realizes its defect.
To test the inner supremum one may choose pencils within \(1/j\) of it.
A bounded subsequence of coefficients gives zero limiting discrepancy after extraction by C964.
For diverging norms, the limiting direction \(Q\) has free rank one.
Monotonicity at each fixed scale followed by the large-scale limit confines both values to the same limiting interval of length \(1-\operatorname{rk}Q(X)\).
For commuting normal inputs joint spectral calculus gives the hyperplane masses.
The maximum is justified by compactness of the unit sphere of scalar coefficients and upper semicontinuity of the kernel trace in [C964, equation (2)](../../claims/Yin_C_A0964_v1.md#pointwise-tests-and-graphs).
A positive maximum excludes constant forms, and if it is zero every hyperplane has zero mass.

### Source scope

The source identifications and applicability checks suffice for these uses.
[MSY23, Theorem 4.1](../literature/MSY23/Yin_U003.md#conventions-and-dependency-boundary) supplies polynomial inner-rank preservation, and [GGOW20, Theorem 1.4](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) supplies finite substitutions after homogenization and normalization of the invertible constant slot as in C833.
[MSY23, Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) uses the [finite-rank cycles](../literature/MSY23/Yin_U002.md#delta-finite-rank-cycles) for the bounded listed tuple without a generation or selfadjointness assumption.
Faithfulness and equality of support traces convert injectivity into affiliated invertibility, with no bound on the inverse.
The external results are accepted at the recorded source inspection depths.
This review makes no fresh audit of their original proofs or completion assessment of A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0966_v1.md#statement) | All shapes, the amplification and separate path restrictions, continuity equivalences, bounded maximal Delta test and sharp row and column modulus. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0966_v1.md#argument) | Whole argument including the weighted polynomial and unitary border, order of limits, uniformity at full tuples, moving coefficients and the hyperplane interpretation. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner-rank factorization and finite invertibility for full affine matrices. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Bounded polynomial rank sublevels on one complex line. |
| [Finding](#finding) | [C964](../../claims/Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Graph perturbations, varying coefficients, kernel upper bound, graph convergence and uniformly bounded joint moments. |
| [Finding](#finding) | [C965](../../claims/Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) | Implication of (3) from (1) and (2) for arbitrary affiliated approximants and fixed rectangular shapes. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) | Maximal Delta and zero kernels of full affine matrices for bounded tuples in a finite tracial algebra. |
