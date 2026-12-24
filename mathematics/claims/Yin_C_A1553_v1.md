---
author: Yin
---
# Computing ranks by removing one row variable or column variable at a time

Consider matrices whose entries are sums of words in group elements.
Suppose one can remove a generator by collecting its powers on the left of just one row or on the right of just one column, and repeat until only one generator remains.
A height for each removal gives the exact commuting rank, even if the group elements do not commute.
It also gives a lower bound from a single coefficient of any maximal nonvanishing commuting minor.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It will be used when shifting several rows in [the ordered matrix setting](Yin_C_A1550_v1.md#statement).
Unlike the [tensor variable argument of C1512](Yin_C_A1512_v1.md#statement), the calculation uses heights in successively smaller subgroups.

## Statement

Let \(g_1,\ldots,g_s,z\) be group elements with \(z\) of infinite order.
For every \(i\) require an integer character of \(\langle g_i,\ldots,g_s,z\rangle\) sending \(g_i\) to one and the later generators, including \(z\), to zero.
Use the regular trace summed on matrix diagonals, rank \(\rho\) given by the trace of the range projection, full logarithmic determinant \(\ell\) for square matrices and logarithmic integral \(\mathcal P\) omitting zero.

Take a rectangular matrix \(M\) with entries finite complex sums of words.
At step \(i\), after deleting all earlier generators in each word, require one of the following conditions.
* All occurrences of \(g_i^{\pm1}\) are in a single row, with each word there of the form \(g_i^k w\) for \(w\) in the later letters.
* All occurrences are in a single column, with each word there of the form \(w g_i^k\).

Here \(k\) may vary and includes zero.
A missing generator is allowed.
Use \(M_{\rm c}\) for the matrix of Laurent polynomials obtained by replacing the generators by independent commuting indeterminates \(x_1,\ldots,x_s,t\).
Then
\[
             \rho(M)=r:=\operatorname{rank}_{\mathbb C(x_1,\ldots,x_s,t)}
                                             M_{\rm c}.
\]
For \(r>0\) take any nonzero \(r\)-rowed minor \(\Delta\) of \(M_{\rm c}\).
Take the first nonzero coefficient \(c\) of this minor in lexicographic order of the exponents in \(x_1,\ldots,x_s,t\), allowing either increasing or decreasing order separately in each coordinate.
Then
\[
                             \mathcal P(M)\ge\log|c|.                \tag{1}
\]
In particular Gaussian integer input gives \(\mathcal P(M)\ge0\), including the zero matrix by convention.
The result applies in particular when each row has its own single generator with independent heights, allowing one generator to be shared by arbitrarily many rows at the last step.

## Argument

Use [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for logarithmic units, the height zero inequality, block shears and subgroup traces.
We induct on \(s\) for all sizes.
When \(s=0\) use the Haar law of \(z\).
The rank equals the generic rank since a nonzero Laurent minor is nonzero almost everywhere.
On the chosen square submatrix the full logarithm is the circle integral of its log absolute determinant, at least \(\log|c|\) by the [circle mean](Yin_C_A1519_v1.md#circular-means), using either endpoint.
The positive singular logarithms are bounded, so the determinant integral also controls the negative parts.
In this and all later cases, once the rank and the bound on the chosen square are proved, (1) follows by [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
Row and column contractions decrease positive singular values in decreasing order, and the rank intervals agree.

### An upper bound before the logarithm

Suppose \(g=g_1\) occurs only in a row
\[
                               R=\sum_k g^k R_k .
\]
The remaining matrix \(B\) and each matrix obtained by replacing \(R\) by a single \(R_k\) satisfy the shorter list of conditions.
Write \(r_B\) for the generic rank without the row.
The induction hypothesis gives \(\rho(B)=r_B\).
If \(r=r_B+1\), adding a row gives at most that rank.

Otherwise the commuting row lies in the span of the other rows over the rational function field.
Each of its coefficients in \(x_1\) belongs to that span over the later field alone.
Indeed quotient by the row span over the later field and use independence of the Laurent monomials in \(x_1\).
Thus the induction hypothesis gives rank \(r_B\) also with each single \(R_k\) added.
The inclusion of the new kernel in the kernel of \(B\) is equality since their trace dimensions agree.
Every \(R_k\) therefore annihilates that kernel, as does \(R\).
This gives the upper bound.
For a column use the same argument with column spans and the kernels of the adjoints, as the coefficients are multiplied on the right.

### The first nonzero coefficient row

Restrict to the chosen square submatrix of size \(r>0\).
If the generator is absent use the shorter list.
Otherwise in the row case put the selected row first by a permutation.
Write \(M_k\) for this square with the first row replaced by \(R_k\), always restricting to the chosen columns.
Its commuting determinant is the coefficient of \(x_1^k\) in the commuting determinant after permutation.
Choose the first exponent \(l\) with nonzero coefficient in the specified order.
Induction makes \(M_l\) a unit in the logarithmic ring of the later subgroup and gives \(\ell(M_l)\ge\log|c|\).

Multiply the square on the right by \(M_l^{-1}\).
All but its first row are now the corresponding identity rows.
Let \(b_k\) be the first entry of \(R_k M_l^{-1}\).
For \(k\) earlier than \(l\), the rank of \(M_k\) is less than \(r\) by induction.
The other rows have rank \(r-1\), so \(\rho(M_k)=r-1\).
Consequently \(b_k=0\), by eliminating the upper right block of \(M_k M_l^{-1}\) and using faithfulness.
Here multiplication by affiliated units preserves ranks by the kernel module calculation in [C1548](Yin_C_A1548_v1.md#eliminating-a-column-and-a-row).
Also \(b_l=1\).

The remaining scalar after the same elimination on the original square is
\[
                              \sum_k g^k b_k .
\]
Its full logarithm is nonnegative by the height zero inequality, multiplying on the left by \(g^{-l}\) and reversing the height for decreasing order.
Conjugating coefficients across powers of \(g\) keeps them in the logarithmic ring of the character kernel.
This proves the full logarithm bound on the chosen square.
For a column put it first, multiply on the left by the inverse of the selected matrix and obtain \(\sum_k b_k g^k\), now translating on the right.
The identical rank comparison makes all earlier \(b_k\) vanish.

The chosen square has rank \(r\), proving the lower rank bound and hence (1).
If \(r=0\), the upper bound already gives the zero operator.

## Current assessment

[Selected decision](#decision-reviewed-successive-variables)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:47 |
| status | open |
| reason | The rank induction and the costs of both orders of the logarithmic calculation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact commuting rank and lower bounds from maximal minors when each successive generator occurs on one row or column with its own subgroup height. |
| argument | [Argument](#argument) | Compare the ranks with a single coefficient row or column inserted, then invert the first full one and use the height zero inequality. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, subgroup traces and the height zero inequality. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | End coefficients in the circle mean. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparisons for the chosen square. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated invariance of ranks. |
| support | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Comparison with the commuting tensor setting. |
| support | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Ordered rows after shifts of the second height. |

### Decision reviewed-successive-variables

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:50 |
| status | proved |
| reason | I accept the proof after checking the common kernel argument, the row and column multiplication orders and the comparison on the common rank interval against R1512. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact commuting rank and lower bounds from maximal minors when each successive generator occurs on one row or column with its own subgroup height. |
| argument | [Argument](#argument) | Compare the ranks with a single coefficient row or column inserted, then invert the first full one and use the height zero inequality. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, subgroup traces and the height zero inequality. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | End coefficients in the circle mean. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value comparisons for the chosen square. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated invariance of ranks. |
| support | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Comparison with the commuting tensor setting. |
| support | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Ordered rows after shifts of the second height. |
| review | [R1512](../audits/reviews/Yin_R_A1512_v1.md#finding) | Independent review of the induction, all coefficient directions, the bounds on minors and the applied interfaces. |
