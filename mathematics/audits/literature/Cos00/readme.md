---
author: Yin
---

# Coste’s An Introduction to Semialgebraic Geometry

Coste lists the Pisa publication in 2000 in his [bibliography, entry B00a](https://perso.univ-rennes1.fr/michel.coste/articles.html).
The [Rennes text](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf) is dated October 2002 on the cover.
The [local copy of that edition](../../../literature/pdf/Cos00--october-2002.pdf) comes from a [public teaching mirror](http://nicolas.patrois.free.fr/maths/agr%C3%A9gation/documents/semialgebraic-geometry-Coste.pdf).
It has 78 PDF pages, with its [supplied contents](../../../literature/contents/Cos00--october-2002.md) on PDF pp. 2–3.

<a id="ordered-real-field"></a>
## First-order formulas over the reals

Theorem 2.6 on printed p. 28 (PDF p. 29) allows parameters in the ordered field of real numbers.
It makes the set defined by any first-order formula in real variables semialgebraic.
The proof uses the projection theorem for existential quantifiers and complementation for universal quantifiers.
These are the operations used to select the resolvent branch and the maximum over a compact semialgebraic family in the [uniform singular-value count](../../../claims/Yin_C_F0195_v2.md#argument).

<a id="dimension-under-projection"></a>
## Dimension of a semialgebraic projection

On printed p. 56 (PDF p. 57), Lemma 3.17 bounds the dimension of a coordinate projection by the dimension of its source and gives equality when the projection is injective there.
Theorem 3.18 on the same page gives the corresponding bound for a semialgebraic map, without a continuity assumption.
For the [free exceptional centers](../../../claims/Yin_C_F0380_v5.md#curve), projection from the triple set to its amplitude coordinate is injective; projection to the two spectral coordinates then has dimension at most one.

<a id="components-of-a-semialgebraic-set"></a>
## Finiteness of connected components

On 23 December 2026 UTC I checked [Theorem 2.23 on printed p. 40](../../../literature/pdf/Cos00--october-2002.pdf#page=41) for Yin.
It gives a finite number of connected components for any semialgebraic subset of real affine space.
I read the argument by adjacency of finitely many connected cells and accept the theorem for the polynomial zero patterns in [C1348](../../../claims/Yin_C_A1348_v1.md#continuity-within-a-zero-pattern).
The underlying cylindrical decomposition theorem was not re-audited.
The algebraic field of definition of the complex rank loci is established separately in C1348.

## Resultant and discriminant for an arbitrary leading coefficient

On 23 December 2026 UTC I checked the [Newton sums on printed p. 17](../../../literature/pdf/Cos00--october-2002.pdf#page=18) and the [Sylvester determinant and Proposition 1.20 on pp. 21–22](../../../literature/pdf/Cos00--october-2002.pdf#page=22) for Yin.
For a real polynomial of degree \(d\ge2\) with leading coefficient \(a_0\ne0\), the proposition at \(j=d\) identifies the resultant with its derivative, in the author's row order, as \(a_0^{2d-1}\det H(P)\).
The Newton sums give \(H(P)=VV^{\mathsf T}\), where the columns of \(V\) are the powers from zero through \(d-1\) of each complex root, with multiplicity.
Thus division by \(a_0\) gives \(a_0^{2d-2}\prod_{i<j}(\alpha_i-\alpha_j)^2\).
For integer coefficients the top-degree column of the Sylvester matrix is divisible by \(a_0\), proving integrality in this normalization.
This identifies the classical identity proved directly in [C1375](../../../claims/Yin_C_A1375_v1.md#roots-of-one-irreducible-factor).
The sign under reordering plays no role there and degree one is immediate.
I checked the statement and its specialization without relying on the general proof for smaller principal minors.

## Elimination with rational coefficients

On 24 December 2026 UTC I read [Theorem 1.9 and the following remark, printed pp. 11–12](../../../literature/pdf/Cos00--october-2002.pdf#page=12), the parameter branching in Lemma 1.10 on pp. 12–13, the reduction of general systems on pp. 16–17 and [Theorem 2.6, p. 28](../../../literature/pdf/Cos00--october-2002.pdf#page=29) for Yin.
The first form eliminates one existentially quantified real variable from a system by a finite disjunction and preserves rational coefficients.
The leading coefficient cases are separated before using polynomial division.
The reduction for strict inequalities tests the two tails and the derivative of the product on bounded intervals between roots.
Applying the first form to each disjunct and using complements gives elimination for arbitrary first-order formulas with rational coefficients.
I accept this algorithmic statement for the parameter tests on the free group.
I have not re-audited the underlying Sturm counting procedure.
