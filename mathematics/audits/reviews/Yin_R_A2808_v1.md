---
author: Yin
---

# Independent review of triangular presentations detected by products of triangle groups

## Finding

At 2026-12-31T21:20 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2819 v1 for Yin.
The initial inputs were the fixed mathematics identified below, the specified comparison passage and the applicable rules.
The reviewer saw no earlier assessments, development discussion or author defense.
I find the rank equality and the stated consequences valid on the given inputs.
This is a check of the Claim and its interfaces.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) asks about determinant lower bounds for general matrices, which this obstruction to a particular triangular construction does not decide.

### Reduction and specialization

In [C1108 (13)](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) the Schur complement has the ordered form \((1-\zeta)D/Q\).
After eliminating the pivot by block shears, one can therefore remove the scalar multiplier and multiply on the right by \(QD^{-1}\).
The weights are nonzero, explicitly so for the [choices in C2801](../../claims/Yin_C_A2801_v1.md#statement) with its [modified diagonal](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division).
A zero weight would also contradict injectivity of the original \(X\) used in [C2814](../../claims/Yin_C_A2814_v1.md#the-two-normalizations), since it would give a zero Schur column.
The gate pivot there contributes only identities.
These equivalences give precisely \(n\) differences per full copy and remain invertible changes under specialization.
No commutation with elements outside the image of the input group is needed.

The [first criterion](../../claims/Yin_C_A2818_v1.md#statement) applies to the evaluated triangular matrix with repetitions.
For the second, taking one detecting map per copy gives a single finite product where each image has infinite order by [C787](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
This also works for an embedding into an infinite product by choosing one coordinate per image.
The original data group case uses its given realization by the triangle construction.
I take the arithmetic construction as input and do not rederive its incidence data.
Both specializations preserve augmentation of the whole matrix and each square diagonal block, so the rational rank identity transfers without any descent of module splittings.

### The local condition in the finite product

For each factor the quotient in C787 uses the ordinary fundamental group together with the free generators from the tree paths.
Adding a three-edge circle for each such generator realizes this free product as a fundamental group, since two edges per circle enter the enlarged tree and the third occurs in no face.
The added directions are isolated in the old link and the new links have no circuits.
Thus C787 gives a contractible \(\mathrm{CAT}(0)\) cover, and [C2806](../../claims/Yin_C_A2806_v1.md#lengths-in-the-fundamental-group) applies also on the added edges because the subdivision still has finitely many shapes and preserves vertex types under deck transformations.
Its displacement bound applies to each nonidentity deck element and gives a positive stable length.

Tensoring the free cellular complexes in nonnegative degrees over \(\mathbb Q\) and augmenting the product gives a finite length resolution for \(Q'\).
For an extension with finitely generated abelian kernel \(B\), the [line resolutions and finite-index averaging](../../claims/Yin_C_A2818_v1.md#recovering-the-commensurator-action) give finite rational cohomological dimension for \(B\), including when it has torsion.
Induction from \(B\) resolves the inflated regular module of \(Q'\) because the extension ring is free over the kernel ring and the cosets are precisely \(Q'\).
The same dimension bound passes to inflated projectives by direct sums and [summands](../../claims/Yin_C_A2816_v1.md#projective-dimension-at-one-cyclic-subgroup).
In the cone argument injectivity on degree-zero homology kills degree one, so successive cokernels have finite projective dimension.
This proves the assertion for \(G'\) and also for \(G'/\langle w^p\rangle\) when \(1\ne w\in A\), even for nonprimitive powers.
In this case one can take \(K=G'\) in the [local condition](../../claims/Yin_C_A2816_v1.md#statement).

For \(w\notin A\) one quotient coordinate suffices.
Conjugate nonzero powers have equal absolute exponents by positivity and homogeneity of stable length in that coordinate.
Taking a common multiple with the prescribed integer ensures that every listed element normalizes \(\langle a\rangle\), where \(a=w^p\).
The sign action gives index at most two for \(K_0\).
It is finitely generated since rewriting words with right coset representatives gives generators \(rs\overline{rs}^{-1}\) for representatives \(r\) and generators or inverse generators \(s\) of \(K\).

Commuting \(g\) with \(a^j\) gives exactly the signed four-distance difference in C2819.
The midpoint comparison bounds the sum of squared diagonals by the sum of squared sides.
Applying it in orders \(x,y,v,t\) and \(x,y,t,v\) bounds both signs by \(d(x,y)^2+d(v,t)^2\).
The normalized defect is therefore at most \((d(o,go)^2+d(o,ho)^2)/N\).
Pointwise boundedness and countability give one subsequence for all elements, and telescoping gives the square of the positive stable length on \(a\).
The image is abstractly finitely generated free abelian even if dense in \(\mathbb R\).
With \(\phi(a)\ne0\), every element of \(\phi^{-1}(\phi(a)\mathbb Z)\) has a unique decomposition as a kernel element times a power of the central \(a\).
Consequently \(K/\langle a\rangle\) contains \(\ker\phi\) up to isomorphism at finite index.
Restriction from \(G'\) followed by induction and averaging proves finite rational cohomological dimension, as required for every finite list and prescribed multiple.

### Comparison and prime bounds

I checked the statement and proof of [Bridson and Haefliger, II.6.12, p. 234](../../literature/pdf/BH99.pdf#page=257).
It uses the translation action on the line factor of the minimum set for a hyperbolic element.
The comparison is accurate and the local calculation supplies the character directly without assuming that a minimum is attained.
I did not audit the book's antecedent results or the proofs behind the supplied Claim inputs.

With zero excess, [C2815 (2)–(4)](../../claims/Yin_C_A2815_v1.md#triangular-transformations) gives the displayed exponent using \(n=l n_0\).
For rational changes the prime set still requires integral augmentations of the changes and their inverses, and (3) requires integral retained blocks.
For integral equivalence all table primes qualify.
A common bound \(M\) per retained block bounds the absolute value of a nonzero maximal augmented minor by \(\exp(M/\mathrm e)\), including the empty minor for rank zero.
Eventually no table prime divides any such chosen minor, regardless of the number of blocks.
Together with the zero drops of the omitted blocks this contradicts (2), since \(ul\Delta>0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2819_v1.md#statement) | Both detection hypotheses, rank equality, prime restrictions and integral block bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2819_v1.md#argument) | Whole argument on the identified inputs, including the product, centralizer character, dimension and specialization steps. |
