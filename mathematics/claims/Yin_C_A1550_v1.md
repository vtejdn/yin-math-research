---
author: Yin
---
# Rank and logarithm of ordered matrices with two independent rows or columns

A matrix supported on products \(u^i v^j\) has two elementary rank bounds, by grouping coefficients on the left or on the right.
When nonzero powers of the two generators never commute and the generators have independent heights, the smaller bound is attained whenever it is at most two.
For Gaussian integer coefficients the logarithm omitting zero is then nonnegative, with no restriction on the exponents or on the size of the entries.
This includes two by two matrices whose determinant at commuting variables vanishes identically.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It addresses the next matrix size after the ordered scalar calculation in [C1548](Yin_C_A1548_v1.md#statement).

## Statement

Let \(\langle u,v\rangle\) be torsion-free and map onto \(\mathbb Z^2\) by sending \(u,v\) to its standard basis.
Suppose
\[
                        u^k v^j\ne v^j u^k\qquad (kj\ne0).           \tag{1}
\]
Use the regular trace summed on matrix diagonals.
Write \(\rho\) for the trace of the range projection, \(\ell\) for the full logarithm of the absolute value of a square matrix and \(\mathcal P\) for the logarithmic integral over positive singular values.

Take any rectangular matrix of Laurent polynomials
\[
              Q(a,b)=\sum_{i,j}Q_{ij}a^i b^j
                  =\sum_j A_j(a)b^j=\sum_i a^i B_i(b)
\]
with constant complex matrix coefficients.
Define
\[
  Z=\sum_{i,j}Q_{ij}u^i v^j,\qquad
  r=\min\left\{
       \operatorname{rank}_{\mathbb C(a)}[A_j(a)]_{j\ {\rm horizontal}},
       \operatorname{rank}_{\mathbb C(b)}[B_i(b)]_{i\ {\rm vertical}}
       \right\}.
\]
Thus we concatenate the \(A_j\) side by side and stack the \(B_i\) vertically, using all nonzero coefficient blocks.
Then
\[
                         \min(r,2)\le\rho(Z)\le r .                  \tag{2}
\]
If \(r\le2\), then \(\mathcal P(Z)>-\infty\), and for Gaussian integer coefficients
\[
                                  \mathcal P(Z)\ge0.                  \tag{3}
\]
For \(r\ge2\) there is a two by two submatrix with finite full logarithm, nonnegative for Gaussian integer coefficients.
In particular for a two by two matrix, a nonzero commuting determinant suffices for injectivity and the full logarithm conclusion.

## Argument

We use the logarithmic ring, block shears and the height zero inequality of [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
A nonzero Laurent polynomial in an infinite order generator has finite full logarithm by the [circle mean](Yin_C_A1519_v1.md#circular-means), nonnegative for Gaussian integer coefficients.
The same is true of a single nonzero ordered entry, by translating its unique lowest term to height zero for an integer character separating its exponent pairs.
Here and below the arithmetic conclusion is asserted when the input coefficients are Gaussian integers.

### Two rows at different powers

For \(j>0\) put \(w=v^{-j}uv^j\).
Consider the matrix with first row \(p(u)\) and second row \(q(w)\), for nonzero Laurent polynomial rows \(p,q\) of length two.
Suppose the coefficient rows of \(p\) span \(\mathbb C^2\).
This matrix has finite full logarithm, nonnegative in the arithmetic case.

Indeed work in the kernel of the \(v\)-height, using the \(u\)-height there.
By unitary left multiplication on the two rows separately, make their lowest powers zero.
If the two constant rows are independent, the height zero inequality gives the assertion from their ordinary determinant.
If they are dependent, use a constant invertible column change to put both along the first coordinate.
This can be unimodular over \(\mathbb Z[i]\) in the arithmetic case by the Euclidean algorithm applied to the first constant row.
In the complex case the cost of the basis change is finite.
The second column is nonzero by the span condition on \(p\).
Let \(k>0\) be its least exponent in either row, and multiply that column on the right by \(u^{-k}\).
All heights remain nonnegative with height zero matrix
\[
                        \begin{pmatrix}
                           \alpha&c\\ \beta&d\,w^k u^{-k}
                        \end{pmatrix},
                \qquad \alpha\beta\ne0,\qquad (c,d)\ne(0,0).
\]
Its entries belong to the algebra of the single element \(w^k u^{-k}\), nonidentity by (1) and of infinite order.
The full logarithm is the circle mean of \(\log|\alpha d z-\beta c|\), finite and nonnegative for Gaussian integers.
Indeed the determinant is nonzero almost everywhere with integrable logarithm, and the positive singular logarithms of the matrix are bounded.
The height zero inequality gives the claim.

### Two by two matrices

Suppose now both concatenated ranks are two.
Multiplication on the right by a common power of \(v\) first makes \(Q\) polynomial in \(b\).
All column changes in the following preparation are either constant invertible matrices or division of a column by \(b\) when the column has zero constant coefficient in \(b\).
They act on the right at evaluation and preserve the order of every monomial.
Choose the constant changes unimodular in the arithmetic case.
These operations preserve the vertical rank by invertibility over \(\mathbb C(b)\), and the horizontal rank since a row relation with coefficients in \(\mathbb C(a)\) is preserved in both directions.

Whenever \(A_0(a)\) has a constant nonzero vector in its kernel, choose the last column in that direction and divide it by \(b\).
In the arithmetic case the common kernel is computed on the ordinary coefficient rows of \(A_0\).
If all vanish, either column works.
Otherwise use the Euclidean algorithm on one nonzero row as above.
The process terminates since a fixed nonzero two-row minor of the vertical stack is multiplied at each step by a nonzero constant times \(b^{-1}\), decreasing its order at zero while it remains polynomial.
All costs are zero for Gaussian integers, and finite otherwise.

If the resulting \(A_0(a)\) has rank two over \(\mathbb C(a)\), the \(v\)-height zero inequality suffices, using the circle integral of its determinant.
Otherwise it has rank one and factors as \(s(a)p(a)\) with a column \(s\) and a row \(p\) of Laurent polynomials.
This factorization can be taken over the original Laurent polynomial ring, either \(\mathbb C[a^{\pm1}]\) or \(\mathbb Z[i][a^{\pm1}]\).
Indeed divide a nonzero column by the gcd of its entries to obtain \(s\).
Any scalar fraction multiplying \(s\) to another column over the ring has no prime in its reduced denominator in this unique factorization domain.
For the latter ring, unique factorization follows by Gauss's lemma over the Euclidean ring \(\mathbb Z[i]\) and inverting \(a\).
The coefficient rows of \(p\) span \(\mathbb C^2\), since a constant kernel has been excluded.

After a row permutation assume \(s_1\ne0\).
Multiply on the left by
\[
                        \begin{pmatrix}
                              1&0\\-s_2(u)&s_1(u)
                        \end{pmatrix}.
\]
This adds \(\ell(s_1(u))\) to the logarithm.
The lower row has zero coefficient at \(v^0\) and is nonzero by horizontal rank two.
Let \(q(u)v^j\) be its first nonzero term in the \(v\)-height.
Multiplying this row on the left by \(v^{-j}\) leaves only nonnegative heights with height zero rows
\[
                         s_1(u)p(u),\qquad q(v^{-j}uv^j).
\]
Their matrix has finite full logarithm by the preceding calculation, factoring \(s_1(u)\) on the left of the first row.
Applying the height zero inequality cancels exactly the cost of the previous row change.
This proves the two by two assertion.

### Selecting rows and columns

Horizontal rank bounds \(\rho(Z)\) from above, by writing each row using a fixed basis among the rows with left coefficients in \(\mathbb C(u)\).
The relations hold for affiliated matrices, since one-variable denominators are invertible there.
The analogous column relations on the right give the vertical bound.
Here rank cannot increase under an affiliated factorization, by the identification of support traces with dimensions of image modules as in [C1548](Yin_C_A1548_v1.md#eliminating-a-column-and-a-row).

If \(r\ge2\), choose two horizontally independent rows.
If their vertical stack has rank one over \(\mathbb C(b)\), all their coefficient rows in powers of \(a\) lie in one line over that field.
There is another row with a coefficient outside the line.
It is horizontally independent of either chosen nonzero row, since multiplication by a rational function of \(a\) preserves the line condition.
Indeed after clearing denominators the condition can be checked by annihilation on the right by every constant-in-\(a\) column annihilating the line.
Thus we can choose two rows with both ranks two or larger.
Within those rows choose two vertically independent columns.
If the resulting horizontal rank is one, the same argument with rows and columns exchanged replaces one column to give both ranks two.
The two by two assertion gives an injective submatrix.
When \(r=1\) any nonzero entry suffices in its place, and \(r=0\) gives the zero matrix.

The chosen submatrix has rank \(\min(r,2)\) for \(r>0\), proving (2).
For \(0<r\le2\) it has precisely the rank of \(Z\), and its positive singular values in decreasing order are bounded above by those of \(Z\) by [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) applied to the row and column contractions.
Integration of the logarithm on this common rank interval proves (3) and the finiteness assertion.
The zero matrix has empty positive integral.
Finally a nonzero commuting determinant at size two excludes any row or column dependence of the indicated kinds.

## Current assessment

[Selected decision](#decision-reviewed-ordered-rank-two)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:33 |
| status | open |
| reason | The arithmetic cancellation, selection of rows and columns and two height arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two coefficient ranks determine regular rank up to rank two, with finite positive-spectrum logarithm and nonnegative sign for Gaussian integers over ordered products of the two generators. |
| argument | [Argument](#argument) | Prepare the lowest coefficient by column changes and primitive factorization, use the two successive heights and an infinite order commutator, then select a submatrix. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the height zero inequality. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means of linear factors and their Laurent polynomial consequence. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparison under rectangular contractions. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated projection ranks and the ordered scalar setting. |

### Decision reviewed-ordered-rank-two

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:37 |
| status | proved |
| reason | I accept the proof after checking the primitive column, the exact cancellation of its first component, the arithmetic column operations and the two independent rank selections. I checked the algebra references in the retained printing at the pages specified in R1509. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two coefficient ranks determine regular rank up to rank two, with finite positive-spectrum logarithm and nonnegative sign for Gaussian integers over ordered products of the two generators. |
| argument | [Argument](#argument) | Prepare the lowest coefficient by column changes and primitive factorization, use the two successive heights and an infinite order commutator, then select a submatrix. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the height zero inequality. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means of linear factors and their Laurent polynomial consequence. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparison under rectangular contractions. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated projection ranks and the ordered scalar setting. |
| dependency | [Hungerford III.3](../literature/pdf/Hun74.pdf#page=165) | Gaussian example, Theorems III.3.9 and III.3.11 on pp. 139–140, with Gaussian division by rounding as checked in R1509. |
| dependency | [Hungerford III.6](../literature/pdf/Hun74.pdf#page=188) | Gauss's lemma III.6.11 and Theorem III.6.14, pp. 162–164 on unique factorization over a polynomial ring. |
| review | [R1509](../audits/reviews/Yin_R_A1509_v1.md#finding) | Independent review of the entire statement and argument, including the zero commuting determinant case and the precise algebra references. |
