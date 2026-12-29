---
author: Yin
---

# The division face, its section ring and the rational stalk at a measure

A probability on division points has two natural rings of fractions.
One can invert a matrix separately near each point, or require it to be invertible on the entire support.
On 29 December 2026 UTC I compared these operations for [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
For background on strongly regular rings and sheaves of division rings see [Szeto, p. 727](../audits/literature/Sze75/readme.md#yin).
We construct the space directly from integer matrix values.

## Statement

### A reflection and its duality

Use unital associative rings and unital maps, allowing the zero ring.
Write \(X(R)\) for the space of integer-valued normalized Sylvester ranks and \(F(R)\subseteq P(R)\) for their closed convex hull as in [C2393 v2](Yin_C_A2393_v2.md#the-division-face).
The topology on ranks is pointwise.
At \(x\in X(R)\) use the division ring \(D_x=U_x(R)\) of [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts), obtained by inverting all full matrices and removing rank zero.
Give the disjoint union of these division rings the topology with charts the values of
\[
                        a+b L^{-1}c
 \tag{1}
\]
over \(R\) on the clopen domain where the square \(L\) is full, allowing restriction to open subsets.
Here \(a\) is a scalar, \(b\) a row and \(c\) a column.
Write \(\mathcal D_R\) for the resulting space over \(X(R)\) and
\[
                         H(R)=\Gamma(X(R),\mathcal D_R)
\]
for its ring of continuous sections.

1. This is a Hausdorff étale space of division rings over a Stone space.
   By this we mean a local homeomorphism with continuous zero and unit, addition, negation, multiplication in common fibers and inversion of nonzero elements, with Hausdorff total space over a compact Hausdorff space with clopen basis.
   The natural map \(R\to H(R)\) is universal for maps into strongly regular rings.
   Our convention for strong regularity is that for every \(a\) there is \(b\) with \(a=a^2 b\).
2. Strongly regular rings are contravariantly equivalent by this construction to all such spaces.
   A map from a space over \(Y\) to one over \(X\) is a continuous \(f:Y\to X\) and a continuous map from the pullback of the division rings over \(X\) to the division rings over \(Y\), consisting of unital embeddings in the fibers.
   Global sections are inverse to the construction up to natural isomorphism.
   The empty base gives the zero ring.
3. Restriction gives a natural affine homeomorphism
   \[
                         P(H(R))\ \simeq\ F(R).
   \tag{2}
   \]
   The integer ranks on \(H(R)\) are evaluation followed by ordinary division ring rank.
   The map on the other ranks is the corresponding passage to probability measures.
   In particular the entire rank space for a strongly regular ring consists of these mixtures, and the space with its division rings may be specified intrinsically as above.

### At an arbitrary point of the face

Let \(\rho\in F(R)\) correspond to the regular probability \(\mu\) with closed support \(Y\subseteq X(R)\), and let \(\widehat\rho\) be the corresponding rank on \(H(R)\).
Then
\[
          U_\rho(R)\ \hookrightarrow\
          U_{\widehat\rho}(H(R))\ \simeq\
                            \Gamma(Y,\mathcal D_R|_Y).
 \tag{3}
\]
The left side consists precisely of the single expressions (1) with \(L\) full everywhere on \(Y\).
The right side allows a finite clopen partition of \(Y\) and a separate such expression on each piece, requiring fullness there only.
On each side compute matrix ranks by integration on \(Y\).

The following are equivalent.

* The inclusion in (3) is onto.
* The idempotents of \(U_\rho(R)\), evaluated on \(Y\), separate its points.
* The ring \(U_\rho(R)\) is strongly regular.

In general all three can fail even with two points.
For \(R=\mathbb Z\) with positive masses on its generic rank and its rank modulo two, (3) is
\[
                    \mathbb Z_{(2)}\hookrightarrow\mathbb Q\times\mathbb F_2.
\]
Thus knowing the division fibers and their étale topology together with the division face need not determine the mixed rational stalks of a general ring.

## Argument

### Charts and the clopens they detect

The base is Stone by C2393 v2, since the rank of each fixed matrix takes only finitely many integer values there.
By C844 the division ring at a point is generated as a division ring by the image of \(R\).
Every element has form (1) with pivot full at that point.
The sum, negation and product of such expressions again have that form on the common domain, by block diagonal and block triangular denominators.
For example in a product of two inverse terms \(bL^{-1}c\) and \(dM^{-1}e\), use the off-diagonal entry of the inverse of
\[
                    \begin{pmatrix}L&-cd\\0&M\end{pmatrix}.
\]
A scalar expression in (1) is nonzero precisely when the border
\[
                    \begin{pmatrix}L&c\\-b&a\end{pmatrix}
\]
is full, and its inverse is the bottom right entry of the inverse border.
All these tests are clopen on the respective domains.
In particular two charts agree on a relatively clopen set of their common domain.
This proves the basis property and the local homeomorphism assertion.
It also separates distinct elements over a common base point, and the operations are continuous by the same formulas.
Write \(z^\#\) for the inverse of a nonzero element and set \(0^\#=0\).
Equality to zero being clopen on charts, this operation also acts on sections.

Every global section is obtainable from the image of \(R\) using only the ring operations and \(\#\).
First, for every matrix over \(R\), pivot elimination over division rings reads its rank by a finite branching test.
Each branch tests a scalar for zero, and each next scalar is a term using the preceding pivots, ring operations and \(\#\).
On any branch nonzero is tested by the central indicator \(z z^\#\), and zero by its complement.
Products test paths and sums of disjoint path indicators give each rank indicator.
Thus we obtain indicators of every basic clopen in \(X(R)\), and hence of every clopen by compactness, Boolean operations and the basis property.
On a clopen where \(L\) is full, finite elimination likewise gives the entries of \(L^{-1}\) on clopen pieces using the same operations.
A section agrees locally with (1).
Cover by finitely many such clopens and refine to a partition.
Multiplying the corresponding terms by their indicators and summing proves the assertion.

### Strongly regular targets

The section ring is strongly regular by taking \(b=a^\#\) pointwise.
We record the converse separation property directly.
Let \(S\) be strongly regular.
It has no nonzero square-zero element, and \(cd=0\) implies \(dc=0\) since its square vanishes.
All idempotents are central, as both off-diagonal corners relative to an idempotent have square zero.
For \(a=a^2 b\), the identity \(a(1-ab)=0\) gives \(aba=a\).
Thus \(ab,ba\) are central idempotents.
They coincide, since each acts as one on \(a\), hence on the other idempotent.
Put \(e=ab\).
The element \(a\) is invertible in \(eS\) with inverse \(eb\).
The idempotent \(e\) is uniquely determined by \(aS=eS\).
Set \(a^\#=eb\) in \(S\).
Both \(e\) and this inverse on its support are preserved by homomorphisms between strongly regular rings, by applying the same identities to the images.

For each ultrafilter \(\omega\) of the Boolean algebra of central idempotents use the ideal
\[
           I_\omega=\{a:fa=0\text{ for some idempotent }f\in\omega\}.
\]
It is proper, and in the quotient every nonzero class has support equal to one, since the support or its complement belongs to the ultrafilter.
Thus \(S/I_\omega\) is a division ring.
These quotients separate points, since every nonzero support belongs to some ultrafilter.
For example extend the generated filter to a maximal proper filter by Zorn's lemma.
This includes the conclusion for the zero ring using the empty product.

Given \(R\to S\), evaluate terms from the preceding section in \(S\).
If two terms agree in \(H(R)\), they agree after every map from \(R\) into any division ring.
Indeed the induced integer rank has fiber the division subring generated by the image, by C844.
Thus the terms agree in each of the separating quotients of \(S\) and hence in \(S\).
Evaluation gives a well-defined extension \(H(R)\to S\), unique by preservation of \(\#\).
This proves universality.
In particular \(S\to H(S)\) is an isomorphism for every strongly regular \(S\), by extending the identity and applying uniqueness twice.

### Recovering the space and all its arrows

Conversely take any of the stated spaces over a Stone base \(X\) and its section ring \(S\).
Sections equal on a fiber agree nearby by the local homeomorphism property.
Equality sets are closed by Hausdorffness, so they are clopen.
In particular \(\#\) acts on sections and \(S\) is strongly regular.
Every element of every fiber is attained by a global section, by restricting a local section to a clopen neighborhood and extending by zero.
Idempotents are just indicators of clopens.

Every integer rank on \(S\) is induced by a map to a division ring by C844.
This map sends each clopen indicator to zero or one and selects a point of \(X\).
Indeed the selected clopens have the finite intersection property and their intersection has exactly one point by compactness and separation by clopens.
The map vanishes on sections zero there, since they vanish on a selected neighborhood.
Thus it factors through evaluation there, followed by a division ring embedding.
Evaluation gives distinct ranks at distinct points by the same indicators.
Matrix ranks vary locally constantly by finite elimination with clopen tests.
Consequently \(X\to X(S)\) is a continuous bijection between compact Hausdorff spaces, hence a homeomorphism.
Each original fiber agrees with \(U_x(S)\) under this identification, since evaluation is onto, and the topology agrees since the sections give charts in both spaces.
For the latter assertion, global sections cover the original space and give the same charts as their scalar expressions in the recovered space.

For any ring map \(R\to R'\), the map \(X(R')\to X(R)\) is continuous restriction of ranks.
Over \(x'\in X(R')\), the map from the fiber over its restriction to \(D_{x'}\) is the embedding onto the division subring generated by the image of \(R\).
These maps vary continuously since (1) passes to (1) with the substituted coefficients and its domain pulls back exactly.
The induced map of sections is the universal extension into \(H(R')\).
Conversely an arrow of the stated spaces acts on sections by pullback and the fiber embeddings.
It is recovered from this map since the base points are determined by indicators and every fiber element is attained by a section.
Composition is respected by restriction and by the unique embeddings on generated division subrings.
This proves the equivalence.

### All ranks on sections

On a clopen partition one may reduce any matrix of sections to a rectangular diagonal of zeros and ones by invertible operations over each piece.
This is the same finite branching elimination, using local inverses on clopens.
The finitely many local left and right invertible matrices glue to global invertibles.
Hence the matrix is equivalent globally to a rectangular diagonal of clopen indicators.
For a normalized Sylvester rank, its values on indicators give a finitely additive probability.
Indeed for disjoint supports the diagonal pair of their indicators is equivalent to their sum in the first position and zero in the second, by swapping on one of the supports.
The associated positive functional on locally constant functions is bounded in the uniform norm and extends uniquely by density to the continuous functions.
Density follows by refining finite clopen covers of small oscillation.
By [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures) this gives a unique regular probability.
The diagonal calculation now gives the rank of every matrix as the integral of the fiber ranks.
Conversely all such integrals are ranks and vary continuously with the probability.
Their parameter space is compact, so this is an affine homeomorphism.
The empty space has no probability and the zero ring has no normalized rank.
Applying the result to \(H(R)\) and restricting to \(R\) gives (2) by C2393 v2, including naturality by pushforward.

### Common denominators on the support

The support of \(\mu\) has full measure.
Indeed compact subsets of its open complement have finite covers by null open sets, and the measure is regular.
The rank of a matrix of sections is locally constant on the base in each fiber calculation.
Thus its integrated rank is full for a square matrix exactly when the matrix is invertible in every fiber over \(Y\).
Its inverse then gives a continuous matrix on \(Y\) by local elimination.
Zero integrated rank likewise means vanishing everywhere on \(Y\).
Every section over \(Y\) extends to the entire base.
For each point choose a chart agreeing there and hence nearby on \(Y\), restrict it to a clopen neighborhood in the base and use compactness to get finitely many such neighborhoods.
Refine to disjoint clopens and extend by zero on the complement.

Now apply the border identity of C844 to the localization of \(H(R)\) at full matrices for \(\widehat\rho\).
The map to sections on \(Y\) is onto by extension, and the rank of any matrix of fractions equals the integral of its fiber ranks by the same identity.
Thus its kernel is exactly the ideal of rank zero, proving the second identification in (3).
For \(R\) itself the same border argument applies and gives exactly the image described by common full denominators.
Right-hand sections are piecewise of form (1) by the chart description and compactness.

If (3) is onto, the smaller ring is strongly regular.
Conversely if it is strongly regular, its inclusion preserves \(\#\).
The right side is generated from \(R\) using \(\#\) and ring operations by the extension of sections and the term description of \(H(R)\).
Hence the inclusion is onto.

Surjectivity also implies separation by idempotents.
If idempotents of the smaller ring separate points, they are characteristic functions of clopens, and their Boolean algebra gives every clopen of \(Y\).
Indeed a point can be separated from a complementary compact set by finitely many of the separating clopens, then one uses compactness again on the desired clopen.
For a clopen indicator \(e\) and a pivot \(L\) full on its piece, the matrix
\[
                               e L+(1-e)I
\]
is full in the smaller ranked ring by integration.
It is invertible there by the full-matrix property of \(U_\rho(R)\) in C844.
This gives the required local expression multiplied by \(e\) in the smaller ring.
Summing proves surjectivity.

Finally the two points in the example have division rings \(\mathbb Q,\mathbb F_2\).
A square integer pivot is full on both precisely for odd determinant.
The common fractions are therefore exactly the integers localized at the prime two, mapped to the two fields by inclusion and reduction.
This is a domain and cannot contain the nontrivial idempotent splitting the two points.
Comparing \(\mathbb Z\) with \(H(\mathbb Z)\) now gives the asserted loss of mixed stalk information, since they share the same space of division rings and division face by the first part.

## Current assessment

[Selected decision](#decision-reviewed-division-stalks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:21 |
| status | open |
| reason | The duality, universal construction and comparison at supported measures await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal section ring, duality and rank space, common full denominators, gluing test and the example on two points. |
| argument | [Argument](#argument) | Clopen elimination and total inversion, separating quotients, reconstruction of spaces and arrows, integration and restriction to support. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks, border calculus, inversion of full matrices and division rings generated at integral ranks. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Integer points, compactness, natural division face and probability identification. |
| support | [Sze75](../audits/literature/Sze75/readme.md#yin) | Historical comparison with the representation of strongly regular rings by sheaves of division rings. |
| support | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of positive normalized functionals on compact Hausdorff spaces. |

### Decision reviewed-division-stalks

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:26 |
| status | proved |
| reason | I accept the proof of the strongly regular reflection, its duality and rank identification and the comparison of the two kinds of rational stalk, including the exact test for gluing on the support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal section ring, duality and rank space, common full denominators, gluing test and the example on two points. |
| argument | [Argument](#argument) | Clopen elimination and total inversion, separating quotients, reconstruction of spaces and arrows, integration and restriction to support. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks, border calculus, inversion of full matrices and division rings generated at integral ranks. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Integer points, compactness, natural division face and probability identification. |
| support | [Sze75](../audits/literature/Sze75/readme.md#yin) | Historical comparison with the representation of strongly regular rings by sheaves of division rings. |
| support | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of positive normalized functionals on compact Hausdorff spaces. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products in the rank and measure identifications. |
| review | [R2377](../audits/reviews/Yin_R_A2377_v1.md#finding) | Independent full review of the construction and all stated consequences at their hypotheses. |
