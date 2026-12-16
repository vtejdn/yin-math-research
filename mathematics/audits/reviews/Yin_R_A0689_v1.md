---
author: Yin
---

# Independent review of modular ranks bounded by integral lifts

## Finding

At 2026-12-16T03:33 UTC I independently reviewed for Yin the entire [C738 v1 proposal](../../claims/Yin_C_A0738_v1.md#decision-initial) at Git blob `78c3e85461dfce9884e6a9d96ad01a48718c9598`.
I worked in a separate agent context and took no part in proof development.
I formed my first findings from the fixed proposal, [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), the necessary upstream mathematics and the applicable rules before consulting earlier independent findings and checking the original sources below.
I had no development dialogue, drafts, strategy discussions or author defenses.

Both equivalences hold for a fixed prime under their respective single-group and all-power hypotheses, with no determinant sign assumption.
Under \(D^\infty(G)\) the additional assertions hold jointly for the constructed family, including the quotient, the support bounds and the stated comparison for scalar rational evaluations.
The proof gives adjoint invariance for the single rank in part 1 and makes no such assertion for the multiplicative family.
The bound in (10) alone leaves both directions of equality of rational relations under (1) open.
This finding addresses the Claim only and makes no Task completion assessment.

### Comparison on one group

Multiplying \(X\) on the left by a lift of \(\bar X^{-1}\) gives a matrix of the form \(I+pB\) whose regular rank is at most that of \(X\).
Conversely an invertible reduction has rank \(d\) for any Sylvester rank, so (2) forces (1).

In (5) repeating the comparison \(q\) times multiplies both \(b\) and the regular rank of \(T\) by \(q\).
This clears the denominator for positive \(b\), and nonpositive \(b\) requires no comparison.
In [C662 (5)](../../claims/Yin_C_A0662_v1.md#passing-to-an-additive-state) the same stabilizing summand survives every repetition, so its column bound \(l\) is independent of \(j\).
In [C662 (3)](../../claims/Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) an erasure at gap \(2q\) shifts one part back by \(q\), keeping the new diagonal and leaving a gap of at least \(q\).
Thus the excess \(e_j\) is fixed once the chain for \(j\) is chosen.
The lifted product is square with invertible block unitriangular reduction even for a rectangular middle factor.
By (1) its regular rank is \(mbaj\), so division by \(maj\) leaves the upper bound \((1+e_j/m)(\operatorname{rk}_G T+l/(aj))\).
Sending \(m\) to infinity first removes all dependence on \(e_j\).

The order unit gives trials for \(c\) and for \(x\ge-mu\) every trial has \(\operatorname{rk}_G T\ge l-am\).
For \(x=bu\) the same argument gives the lower bound \(b\), attained with \(ab+l\) a positive integer and the corresponding identity.
This also rules out \(u=0\).
Equalizing the denominators and adding trials gives subadditivity.
Multiplying the denominator by \(q\) to test \(x/q\) and repeating such a trial \(q\) times to test \(x\) give positive rational homogeneity.
In the [extension interval of C663](../../claims/Yin_C_A0663_v1.md#ranks-dominated-by-every-integral-lift), domination on the sum of two domain vectors orders the endpoints and zero bounds them by finite numbers.
Chain unions preserve domination.
The resulting functional is normalized, positive by the test on negatives of positive elements, and satisfies (2) by testing \([\bar T]\) with \(T\) itself.
The two generating comparisons give precisely the rank bounds for products and triangular matrices.
Adjoints reverse multiplication and interchange the diagonal blocks after row and column permutations, while polar decomposition equates the two regular ranks.
This justifies averaging.

### Conditioning on disjoint coordinates

The regular trace on a subgroup is unchanged by the decomposition into right cosets, including on spectral projections.
Consequently averaging at the greatest of finitely many degrees and restricting gives compatible trials.
Compactness uses closed bounded intervals for the individual matrix ranks and closed constraints, with no countability assumption.
Tensoring each comparison with a fixed rectangle preserves it by using the matching identities on the other factor and regrouping the rows and columns.
The identity summand in \(a\) gives \(f(a)\ge1\), so (6) normalizes these inequalities and preserves consistency and symmetry.
The maps commute because the two inserted coordinate lists can be interchanged.

For the initial \(f\) satisfying (2), put \(b_i=1+\operatorname{rk} B_i\).
The range closure of the lifted tensor product is the tensor product of the range closures by density of finite sums of elementary tensors.
The canonical trace with summed diagonals on its range projection is therefore \(\prod_i b_i^{j_i}\).
This bounds \(f(A_{\mathbf j})\), including value one at the empty product.
For \(Y\) with \(s\) columns, factor through \(A_{\mathbf j}\boxtimes I_s\) to bound the numerator term by \(s f(A_{\mathbf j})\).
Thus \(1\le Z\le\prod_i(1-b_i/\lambda_i)^{-1}\), and normalization of the finite partial sums gives convex combinations of iterates of (6) converging pointwise to \(g_\lambda\).

Shifting \(j_i\) forward gives \(\lambda_i\) times the series with the slice \(j_i=0\) omitted.
Every omitted term is nonnegative, so subtracting \(g_\lambda(Y)\) gives the coefficient \(\lambda_i-1\) on the right.
All \(Y\) are covered by the same family, and a cluster point gives (7) for this list even if \(Z\) diverges at an endpoint.
Finite intersection then gives (7) for all \(B\).
Taking \(a\boxtimes Y\) as test and dividing by \(g(a)\) preserves (7) under every conditioning.
This avoids assuming invariance of (2) itself.

The [C650 eigenvector proof](../../claims/Yin_C_A0650_v1.md#simultaneous-eigenvectors) uses no prescribed idempotent values in this step.
For each \(a\) the maxima of \(g(a^{\boxtimes j})\) are submultiplicative by invariance.
A uniform bound at the limiting root would force geometric decay of the normalized tails by applying the same bound after each conditioning, contradicting the lower bound one on the normalized maxima.
Choosing the normalizing sums to grow without bound removes the initial term after an index shift, giving the fixed-eigenvalue equation at a cluster point.
These equations are closed, affine for fixed eigenvalues and invariant under the other conditionings.
Compactness along chains gives a simultaneous choice.
Evaluation at the unit fixes each eigenvalue and subtraction of the identity summand gives (3).
Taking \(Y=1\) in (7) gives (2), and part 1 supplies the converse in each degree.

### Additional conditions under the determinant bounds

At each power \(P\) the quotient maps may be indexed by their kernels, using the images as targets.
A finite test in their product needs only finitely many coordinates separating the required distinct elements.
The product of the finite permutation models works by adding the finitely many multiplicativity errors and using one separating coordinate for each nonidentity element.
In each wreath factor a sufficiently large cyclic reduction preserves the finite lamp test, so [C587](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates) applies even at uncountable cardinality.
The product with \(P\) has the determinant bound by [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), since the permutation substitutions preserve the norm majorant and normalized polynomial traces converge.
One application of [C663 (2)](../../claims/Yin_C_A0663_v1.md#statement) on this ambient group gives both domination and rank equality at zero logarithm in precision one.

The kernel condition identifies \(H/L\) bijectively and equivariantly with \(\pi(H)/\pi(L)\).
The finitely many transport elements in the image stabilizer generate a finite subgroup by local finiteness.
In the corresponding factor the lamps on its distinct translated cosets commute and their pairwise ratios have infinite order.
The other factors commute with these lamps, so [C704 (5)–(7)](../../claims/Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements) apply with zero loss and the original coefficients.
The two choices of the Vandermonde height give both inequalities for every pair with the same rank.

For restriction extend each map by ignoring the extra coordinates.
For conditioning replace the pair by \(G^b\times L\le G^b\times H\) and ignore the first factor in the map.
The kernel inclusion and local finiteness of the image persist, and the same representatives with trivial first component give \(a\boxtimes A_{E,F}\) after permutations.
Thus division by \(f(a)\) gives both required comparisons.
For the other constraint, a full square right factor preserves rank since eliminating the identity in the block rows \((L,0),(I_k,M)\) gives \(r(LM)+k\ge r(L)+r(M)\).
Apply this to \(a\boxtimes I_d\) and the repeated full reduction.
These conditions are closed and convex, so the preceding selection retains both.

### Common kernel and quantitative faithfulness

The scalar kernel is an ideal by the product bound and subadditivity, and \(N\) is the group kernel on passing to the quotient by that ideal.
Consistency and coordinate symmetry kill every separate copy of the differences \(1-g\) for \(g\in N\).
They generate the kernel of the group algebra quotient since the difference of two representatives of a coset is a sum of translates of such differences.
Entrywise changes by this ideal have matrix rank zero and preserve rank by subadditivity in both directions.

For infinite order the cyclic operator \(1-g\) has zero kernel and logarithm zero, forcing rank one.
For order \(l>1\) prime to \(p\), the sum of powers has regular rank \(1/l\) by the trace of the averaging projection.
Division by \(l\) is a unit operation modulo \(p\), and \(1-e\) is divisible by \(1-g\), giving (8).
Taking powers excludes every finite order with a nontrivial prime-to-\(p\) part from \(N\).
For a finite-order element detected by a sofic homomorphism, the column at the identity coset has a unit in each of two distinct rows.
The upper coset comparison then gives positive rank for \(1-g\).

If a nontrivial finitely generated subgroup of \(N\) has no quotient of order \(p\), its integral augmentation ideal satisfies \(I=I^2+pI\) since \(g\mapsto 1-g\) surjects additively onto \(I/(I^2+pI)\).
Expanding in the left generators gives [C591 v2 (9)](../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates).
All entries of \(\bar V\) have rank zero, so \(I-\bar V\) has full rank.
The nonzero generator column killed by \(I-V\) has positive regular rank by faithfulness of the trace, contradicting (2).

Projection to the compulsory slots is a left inverse to each embedding.
It also extends the original map to a sofic group on the enlarged power, preserving the coset tests on the image pair.
Each embedding preserves regular spectral data and maps \(N^n\) into the enlarged product of copies of \(N\).
Independence of the bits on disjoint coordinate lists makes the average of the product of the two ranks equal to the product of their averages.
This preserves (3), and pointwise limits preserve this equality as well.

After freezing all other bits, the contribution of summand \(j\) in reserved slot \(i\) is the difference \(g_{j,t_i}-g_{i,t_i}\) in the alternating sum.
This kills every \(j>1\), also in characteristic two.
The remaining coefficient and the group element in the other slots are units.
Subadditivity and (3) give (9) after division by \(2^{s-1}\), including the singleton case.
For each fixed support with distinct quotient images the positive lower bound holds on a whole tail, so it survives a common cluster point even for uncountably many tests.
Lifting one representative per support point proves faithfulness on the quotient, and restriction to an entry detects any nonzero matrix.
Absence of elements of order \(p\) makes \(N\) trivial and gives factors at least \(1/2\), yielding \(4^{1-s}\).
Infinite-order distinguishing differences give factors one and the bound \(2^{1-s}\) on the indicated supports.

### Rational expressions

Full regular rank makes both support projections of a square pivot the identity by polar decomposition and faithfulness, so the affiliated relative inverse is a two-sided inverse.
In the completion both products with a lifted inverse reduce to the identity and admit geometric inverses.
Adding \(BA^{-1}\) times the top block row to the bottom row and then eliminating \(C\) gives the Schur complement \(BA^{-1}C\) with a plus sign.
The two shear operations preserve rank in each ring, giving (10) by (2) on the integral border.

For a lift \(F\) of \(\bar A^{-1}\), (1) applies to \(F\) as well.
Replacing \(A,B\) by \(AF,BF\) preserves the two evaluations and gives a pivot \(I-pZ\).
At a zero residue \(BC=pD_0\) in this normalization, and \(A^{-1}=I+pA^{-1}Z\) yields [C587 (6)](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) in both rings.
Block sums keep the next expression admissible.
For a nonzero completed value the minimum valuation drops by one at each division while the affiliated rank stays fixed.
The resulting nonzero residue has finite support, so (10) transfers the stated support bound without assuming a homomorphism on completed values.
[C602](../../claims/Yin_C_A0602_v1.md#statement) is a comparison under all direct-power signs.

### Independent coverage and source checks

Restoring the original selectors and omitting later assessments in memory reproduced the candidate blobs in [R601](Yin_R_A0601_v1.md#finding), [R614](Yin_R_A0614_v1.md#finding), [R655](Yin_R_A0655_v1.md#finding), [R538 v2](Yin_R_A0538_v2.md#finding), [R602](Yin_R_A0602_v1.md#finding) and [R533](Yin_R_A0533_v1.md#finding).
The C662 file matches the full revision checked in R614 against [R613](Yin_R_A0613_v1.md#finding), and the C559 product argument agrees with the candidate in [R503](Yin_R_A0503_v1.md#finding).
I reuse this independent coverage only for the unchanged inputs listed below.
I checked the new applications, in particular the replacement of the sign hypothesis, the joint selection and the compulsory coordinates, independently.

[Hung and Li, Definitions 2.7 and 3.1](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) give the rectangular axioms and the orientation of the Malcolmson comparison on pp. 7–8.
I accept [Hungerford's Zorn lemma, p. 13](../../literature/pdf/Hun74.pdf#page=39) for the nonempty partially ordered sets of extensions, filters and compatible eigenvalue assignments.
Compactness of the product of intervals and the dominated rational extension have direct proofs in C650 and C663.
For attribution I checked [Kehle, Theorem 1.22](../../literature/pdf/Keh25.pdf#page=8) in the compact product direction and [Theorem 2.22, Step 2](../../literature/pdf/Keh25.pdf#page=19) for the real extension argument with the inequalities imposed on the whole current domain.

I checked [Jaikin-Zapirain, pp. 476–478](../../literature/pdf/JZ19.pdf#page=13) and [Proposition 5.1(1)–(3)](../../literature/pdf/JZ19.pdf#page=19) against the [affiliated ring source unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The row convention corresponds to the column convention by adjoint, and each rational expression uses a finitely generated subgroup including the supports of the lifted inverse.
Coset decomposition transports the support projections and inverses to the original group.
I accept the affiliated ring and rank facts at this scope.
The scalar product bound there has the direct rectangular proof above.

For the cyclic difference I accept [Lück, (1.2) and Theorem 2.1](../../literature/pdf/Luc22.pdf#page=3) on \(1-z\), whose sole root lies on the unit circle.
[Milne, II, Lemma 2.6, pp. 76–77](../../literature/pdf/Mil96--v4.03.pdf#page=85) identifies the augmentation quotient with the abelianization up to the sign of the chosen generators.
[Arzhantseva and Păunescu, Theorem 7.4 and Claim 7.5, pp. 16–18](../../literature/pdf/AP17.pdf#page=16) give the tensor separation precedent for rank ultraproducts.
In (3) the last tensor needs middle factor \(\Theta(u_3)\) by the definition of the tensor cube, as recorded in C651.
The expanded sum above verifies the application to abstract ranks directly.
I found no unresolved source dependency or attribution at these uses.
I did not re-audit the general external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C738 v1 statement](../../claims/Yin_C_A0738_v1.md#statement) | Both equivalences, joint choices, torsion, quotient, coset and support assertions, and the scalar quantitative comparison. |
| [Finding](#finding) | [Single group](../../claims/Yin_C_A0738_v1.md#the-identity-comparison-on-one-group) | Identity test, shifts, both limits, rational domination, rank axioms and adjoints. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_A0738_v1.md#bounds-preserved-by-conditioning) | All degrees, general invariant compact convex sets, simultaneous bounds, convergence, conditioning and eigenvectors. |
| [Finding](#finding) | [Determinant hypotheses](../../claims/Yin_C_A0738_v1.md#adding-the-determinant-hypotheses) | All quotient maps, lamp and full rank comparisons, their invariance and restrictions on the common kernel. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_A0738_v1.md#making-the-ranks-faithful-on-the-quotient) | Embeddings, independent bits, alternation, cluster point and quantitative faithfulness. |
| [Finding](#finding) | [Border](../../claims/Yin_C_A0738_v1.md#the-bordered-matrix) | Both inverses and eliminations, division, first digit and rank bound. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#statement) | Axioms, order unit, (3), (5) and states. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | Extension in (6)–(8), precision one of (2) under the ambient determinant bound, and border elimination. |
| [Finding](#finding) | [C650 v1](../../claims/Yin_C_A0650_v1.md#simultaneous-eigenvectors) | Product compactness, external comparisons and (14) for the invariant subset. |
| [Finding](#finding) | [C704 v1](../../claims/Yin_C_A0704_v1.md#a-sofic-quotient) | Both coset bounds at precision one and the construction using infinite cyclic lamps. |
| [Finding](#finding) | [C559 v1](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | One determinant bound and one sofic factor. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | Cyclic difference and integral augmentation relation (9). |
| [Finding](#finding) | [C651 v1](../../claims/Yin_C_A0651_v1.md#faithfulness) | Alternation and averaging in (15)–(16). |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization, rational sums and division in (6). |
| [Finding](#finding) | [C587 wreath products](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Finite permutation models for the auxiliary factors. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, signs, rational evaluations and scope only. |
| [Finding](#finding) | [Hung and Li](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) | Definitions 2.7 and 3.1 for rank axioms and comparison. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for the maximal extensions. |
| [Finding](#finding) | [Kehle, product compactness](../../literature/pdf/Keh25.pdf#page=8) | Theorem 1.22 for nonempty compact intervals. |
| [Finding](#finding) | [Kehle, dominated extension](../../literature/pdf/Keh25.pdf#page=19) | Theorem 2.22, Step 2 as the real counterpart. |
| [Finding](#finding) | [Jaikin-Zapirain](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections, relative inverses and matrix regularity. |
| [Finding](#finding) | [Jaikin-Zapirain, Proposition 5.1](../../literature/pdf/JZ19.pdf#page=19) | Sum and entry bounds and the scalar case of the product lower bound. |
| [Finding](#finding) | [Lück](../../literature/pdf/Luc22.pdf#page=3) | Equation (1.2) and Theorem 2.1 for the cyclic difference. |
| [Finding](#finding) | [Milne](../../literature/pdf/Mil96--v4.03.pdf#page=85) | Chapter II, Lemma 2.6 on the augmentation ideal. |
| [Finding](#finding) | [Arzhantseva and Păunescu](../../literature/pdf/AP17.pdf#page=16) | Theorem 7.4 and Claim 7.5 as precedent for the tensor separation. |
