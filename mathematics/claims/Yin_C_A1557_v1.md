---
author: Yin
---
# Three rows or columns and the remaining tests in higher rank

The quotient hypothesis in [C1556](Yin_C_A1556_v1.md#statement) is compatible with the full torsion-free rank and logarithm problems.
Within that setting the regular rank of an ordered matrix cannot lie strictly between two and three.
The low ranks also give rational kernel projections.

I obtained the conclusions on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).

## Statement

Assume the torsion-free pair \(u,v\) and quotient onto \(\Lambda\) of C1556.
Write \(G=\langle u,v\rangle\), \(U\) for the affiliated algebra and \(D_G\) for the division closure of \(\mathbb CG\) in \(U\).
Use the regular trace summed on matrix diagonals, \(\rho\) for rank and \(\mathcal P\) for the positive-spectrum logarithmic integral.

1. For a rectangular matrix \(Z=\sum Q_{ij} u^i v^j\) with commuting symbol \(Q(a,b)=\sum Q_{ij}a^i b^j\),
   \[
            \rho(Z)\ge\min(3,\operatorname{rank}_{\mathbb C(a,b)}Q).
   \]
   If \(\rho(Z)\le3\), then the rank is an integer and there is a square submatrix of that size invertible over \(U\).
   The orthogonal kernel and range projections and the Moore-Penrose inverse have entries in \(D_G\) with integrable positive logarithm.
   Also \(\mathcal P(Z)>-\infty\), and \(\mathcal P(Z)\ge0\) for Gaussian integer data.
   All these conclusions for rank at most three apply when either dimension or either coefficient rank of C1550 is at most three.
2. Allow entries which are finite sums of \(f(u)g(v)\) for single-variable complex rational functions.
   For a square of size \(n\le3\), put \(d=n-\rho(Z)\).
   If \(d>0\), there are invertible row and column changes over \(\mathbb C(a)\) and \(\mathbb C(b)\), respectively, giving a zero rectangle of size \(p\times q\) with
   \[
                                    p+q=n+d.                          \tag{1}
   \]
   No larger sum is possible.
   For these rational entries the rank, submatrix and rationality conclusions of part 1 still hold, as does finiteness of the integral.
3. In the [sixteen translate tests of C1552](Yin_C_A1552_v1.md#statement) one can require the group to have the indicated quotient onto \(\Lambda\) and the coefficient rank \(h=\operatorname{rank}A\) to be at least four.
   This holds for both rank questions and both logarithm questions with the same presentation and uniformity distinctions.
   For any size with this quotient, \(P=I+A D\) in that claim has
   \[
                  \dim\ker P\le\max(0,h-3).
   \]
   If \(h\le3\), its full logarithm is finite, and nonnegative for Gaussian integer \(A\).

## Argument

### Submatrices and inverses

An ordinary nonzero minor of size at most three yields an injective ordered submatrix by [C1550](Yin_C_A1550_v1.md#statement) and C1556, including the scalar case by separation of powers.
This proves the displayed lower bound.
Take a largest invertible submatrix of size at most three in the actual evaluation, counting the empty matrix if necessary.
If its size is less than three, eliminate it by affiliated row and column additions.
Any nonzero remaining entry extends the chosen square by one row and column to an invertible square.
Indeed that square has rank strictly above the chosen size by eliminating the same pivot, and its rank is integral by the results through size three.
Thus the remaining block is zero.
If the chosen size is three and \(\rho(Z)\le3\), the remaining block is again zero by additivity.
The upper bounds by the coefficient ranks are in C1550.
In particular the ranks strictly below three are integers.

For rational entries multiply by common denominators on the left in \(u\) and on the right in \(v\).
This gives an ordered Laurent polynomial matrix and does the same on every submatrix, with no change in rank, since each denominator gives a unit of the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The commuting symbol is intrinsic by the separate clearing, or [C1555 (2)](Yin_C_A1555_v1.md#statement) on the two generators.
All the preceding rank arguments therefore carry over.
For an invertible chosen square \(B\), both \(B\) and \(B^{-1}\) lie in the logarithmic ring by finiteness of the full logarithm of the cleared square and multiplication by the known units.
They have entries in \(D_G\) by [scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), which applies unchanged to rational entries as in [C1538](Yin_C_A1538_v1.md#rationality-at-a-stabilized-shift).

Write \(\mathscr R\) for the intersection of \(D_G\) with the logarithmic ring.
For positive rank at most three, put the chosen square at the upper left and use the zero Schur complement to write
\[
           Z=V B W,\qquad V=\binom{I}{C},\qquad W=(I\quad E)
\]
with all entries in \(\mathscr R\).
The inverses of \(V^*V=I+C^*C\) and \(WW^*=I+EE^*\) are bounded and rational by Gram elimination.
Thus
\[
              Z^\dagger=W^*(WW^*)^{-1}B^{-1}(V^*V)^{-1}V^*
\]
lies over \(\mathscr R\), as do the orthogonal projections \(ZZ^\dagger,I-Z^\dagger Z\).
Indeed the two products simplify to the selfadjoint projections onto the column and row modules, and the two reflexive inverse identities follow by multiplication.
Inversion of the positive singular values gives finiteness of \(\mathcal P(Z)\).
For Gaussian integer polynomial data the chosen square has nonnegative full logarithm and the same rank, so comparison by [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) gives the sign.
The zero matrix has zero integral and zero inverse.

### The size of a zero rectangle

First clear denominators as above.
The coefficient ranks bound the actual rank from above and give its exact value when the smaller is at most two.
If the smaller equals \(n-d\), eliminate the corresponding dependent rows over \(\mathbb C(a)\) or columns over \(\mathbb C(b)\).
This gives \(d\) entire zero rows or columns.
Otherwise \(n=3\), both coefficient ranks are three, and C1556 gives \(d=1\) and a two by two zero rectangle.
A zero rectangle of size \(p\times q\) forces \(\rho(Z)\le(n-p)+(n-q)\) by the remaining rows and columns.
The changes used to obtain it are invertible in \(U\), by their single-variable determinants.
This proves part 2.

### Keeping the quotient in the tests

In [the HNN construction of C1551](Yin_C_A1551_v1.md#bounded-coordinate-ranges) send \(u\) to \(X_0\), \(v\) to the shift, \(c\) to \(X_0^{-1}v X_0\) and kill the input group \(H\).
The image of \(f=c^{-1}v\) has shift height zero and hence commutes with \(X_0\).
It follows that
\[
           X_0^{-1} f^{-i}v f^i X_0
                       = f^{-i}(X_0^{-1}v X_0) f^i
\]
in the quotient, so every relation is respected.
The images generate \(\Lambda\).
Thus the pair groups used in C1552 already have the required quotient.

Use [the coefficient compression of C1552](Yin_C_A1552_v1.md#compressing-the-coefficient-matrix).
For \(h>0\) it gives an ordered square of size \(h\) with commuting determinant one and the same nullity and full logarithm, preserving Gaussian integer coefficients.
Part 1 gives rank at least \(\min(h,3)\), and yields both logarithmic conclusions for \(h\le3\).
For \(h=0\) the matrix is the identity.
Neither the rank nor the logarithm tests can fail in the removed ranks, as claimed.

## Current assessment

[Selected decision](#decision-reviewed-three-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:00 |
| status | open |
| reason | The rectangular extension, rational ring calculations, zero rectangle sizes and application to both universal tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and rational projections through rank three, maximal zero rectangles for rational ordered products in sizes at most three, and removal of the first three coefficient ranks from the universal tests. |
| argument | [Argument](#argument) | Extend a full submatrix by a Schur entry, recover the Moore-Penrose inverse in the logarithmic ring, and keep the shifted abelian quotient in the universal embedding. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | The three by three theorem, including the zero block criterion and both logarithmic conclusions. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Size two and both coefficient rank bounds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and integral logarithms of inverse units. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Ordered rational evaluation and separate denominators. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram elimination. |
| dependency | [C1538](Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Inverses of rational matrices over the affiliated ring. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Rectangular contraction comparison for singular values. |
| dependency | [C1551](Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | The HNN lists and pair construction. |
| dependency | [C1552](Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Coefficient compression and the universal tests. |

### Decision reviewed-three-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:03 |
| status | proved |
| reason | I accept the proof after checking the border argument, the two Gram inverses and the quotient map for every HNN list against R1516. The test still includes unbounded coefficient ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and rational projections through rank three, maximal zero rectangles for rational ordered products in sizes at most three, and removal of the first three coefficient ranks from the universal tests. |
| argument | [Argument](#argument) | Extend a full submatrix by a Schur entry, recover the Moore-Penrose inverse in the logarithmic ring, and keep the shifted abelian quotient in the universal embedding. |
| dependency | [C1556](Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | The three by three theorem, including the zero block criterion and both logarithmic conclusions. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Size two and both coefficient rank bounds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and integral logarithms of inverse units. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Ordered rational evaluation and separate denominators. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram elimination. |
| dependency | [C1538](Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Inverses of rational matrices over the affiliated ring. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Rectangular contraction comparison for singular values. |
| dependency | [C1551](Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | The HNN lists and pair construction. |
| dependency | [C1552](Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Coefficient compression and the universal tests. |
| review | [R1516](../audits/reviews/Yin_R_A1516_v1.md#finding) | Independent review of the rectangular conclusions, the rational operations, the zero rectangle size and all universal testing implications. |
