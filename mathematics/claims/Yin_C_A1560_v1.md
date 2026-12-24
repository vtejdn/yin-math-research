---
author: Yin
---
# Four alternating powers and the square of a nilpotent matrix

Each entry of a product of two ordered matrices is supported on words \(u^i v^j u^k v^l\).
In the presence of the shifted abelian quotient of [C1556](Yin_C_A1556_v1.md#statement), even an arbitrary scalar sum on this support admits a logarithmic lower bound from a single coefficient.
This settles the square of an ordered matrix of size three satisfying \(X^3=0\).

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(\langle u,v\rangle\) map onto \(\Lambda=\mathbb Z\wr\mathbb Z\) with \(u\) at the origin and \(v\) the shift, so \(u_j=v^{-j}uv^j\) maps to coordinate \(j\).
Use the regular trace summed on matrix diagonals.
Write \(\ell\) for the full logarithmic determinant, \(\mathcal P\) for the logarithmic integral off zero and \(\rho\) for rank.
Let
\[
                        T=\sum c_{ijkl}u^i v^j u^k v^l
\]
be a finite sum over integer exponents with complex coefficients.
Form the image in \(\mathbb C\Lambda\) by collecting equal group elements there.
If this image is zero, \(T=0\).
Otherwise there is a nonzero collected coefficient \(c\) such that
\[
                             \ell(T)\ge\log|c|.                      \tag{1}
\]
In particular a nonzero \(T\) is injective with finite full logarithm, nonnegative for Gaussian integer data.

For a matrix with entries on this support of rank one, the same lower bound on \(\mathcal P\) holds from any chosen nonzero entry with the coefficient selected as in (1).
Now also suppose the group is torsion-free.
If \(X\) is three by three on the ordered products \(u^i v^j\) and \(X^3=0\), then \(\mathcal P(X^2)>-\infty\), nonnegative for Gaussian integer \(X\).

## Argument

In the character given by the shift, the part of height \(d=j+l\) is
\[
                        v^d\sum_{j+l=d} c_{ijkl}\,u_d^i u_l^k .
\]
Use commuting indeterminates \(X_h\) at the coordinates of the quotient.
The coefficient of \(v^d\) there is the Laurent polynomial
\[
                               H_d=\sum_{j+l=d}c_{ijkl} X_d^i X_l^k .
\]
Give the variables an order with \(X_d\) first, using only the finite list that occurs and including \(X_d\).
When \(l=d\) the two powers combine and for all other terms this order already agrees with the displayed operator expression.
It follows that the group coefficient in the shift kernel is the ordered evaluation of \(H_d\), so any vanishing \(H_d\) contributes zero even before passing to the quotient.

Take the smallest \(d\) with \(H_d\ne0\).
The \(u_h\) have independent heights in the shift kernel by the quotient.
An integer linear combination of these heights separates the exponent vectors of \(H_d\), for instance by using successive powers of an integer larger than twice the maximum absolute exponent plus one.
Translate the ordered evaluation of \(H_d\) by the inverse of its lowest group element.
It has a single nonzero scalar coefficient \(c\) at height zero, and all other heights are positive.
The [height zero bound of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives at least \(\log|c|\), after restricting to the image of the character and dividing by its positive generator if necessary.
This makes the coefficient a logarithmic unit.
Apply the same bound to \(v^{-d}T\) in the shift height to get (1).

A nonzero entry now has rank one, so for a matrix of rank one its positive singular values in decreasing order dominate those of that entry by [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
This proves the matrix assertion.
If \(X^3=0\) in size three, \(X\) is noninjective and [C1556](Yin_C_A1556_v1.md#statement) gives integer rank at most two.
For rank at most one the rank of the square is at most one.
For rank two, the image of the square lies in the kernel of \(X\), of dimension one.
If the square is nonzero, a nonzero entry on the given support forces rank at least one.
This proves the conclusion, including the zero case by the empty integral.

## Current assessment

[Selected decision](#decision-reviewed-four-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:12 |
| status | open |
| reason | Collection at equal heights, the rank restriction and both logarithmic conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity and a collected coefficient lower bound on words with four alternating powers, rank one matrices and squares of ordered nilpotents of size three. |
| argument | [Argument](#argument) | At one shift height all terms use a common first coordinate and at most one more coordinate, so collection is exact and two height estimates suffice. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units and the height zero inequality. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparison under both coordinate contractions. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Integer rank for the nilpotent input. |

### Decision reviewed-four-powers

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:14 |
| status | proved |
| reason | I accept the proof after checking collection at a fixed shift and the rank one compression. The introductory sentence now states the cube-zero hypothesis as suggested by R1519, with the statement and argument unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity and a collected coefficient lower bound on words with four alternating powers, rank one matrices and squares of ordered nilpotents of size three. |
| argument | [Argument](#argument) | At one shift height all terms use a common first coordinate and at most one more coordinate, so collection is exact and two height estimates suffice. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units and the height zero inequality. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparison under both coordinate contractions. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Integer rank for the nilpotent input. |
| review | [R1519](../audits/reviews/Yin_R_A1519_v1.md#finding) | Independent review of the coefficient choice, both height arguments, the rank one estimate and the cube-zero application. |
