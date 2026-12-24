---
author: Yin
---
# Arbitrary polynomial matrices in an ordered matrix or a diagonal product of small rank

The uniform bound zero for scalar polynomials of one ordered matrix through size three extends to all rectangular polynomial matrices.
There is also a version for matrices of arbitrary size with a small constant matrix rank between two diagonal factors.
It includes the sixteen translates of [C1552](Yin_C_A1552_v1.md#statement) through coefficient rank three, even after polynomial evaluations that introduce nontrivial kernels.

I obtained the results on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(G=\langle u,v\rangle\) be torsion-free with the marked quotient onto \(\mathbb Z\wr\mathbb Z\) taking \(u\) to the origin and \(v\) to the shift.
Call a matrix ordered here if its entries are finite sums on \(u^iv^j\), with integer exponents and Gaussian integer coefficients.
Use the summed regular trace, \(\rho\) for rank, \(\ell\) for the full logarithm and \(\mathcal P\) for the logarithmic integral off zero.

Consider either of the following square matrices \(X\).

1. An ordered matrix of size at most three.
2. A matrix \(X=E A D\) of any size \(n\), where \(E,D\) are diagonal with bounded entries in \(\mathcal N(G)\) of nonnegative full logarithm and \(A\) is a constant Gaussian integer matrix of rank \(h\le3\).
   Take a factorization \(A=L R\) through \(h\) coordinates over the Gaussian integers.
   Require that
   \[
                         B=R D E L
   \]
   be ordered and its commuting symbol at \((1,1)\) be nilpotent.
   The case \(h=0\) is allowed, with empty \(B\).

For every rectangular \(H\) over \(\mathbb Z[i][z]\) with primitive Smith factors \(d_i\) as in [C1566](Yin_C_A1566_v1.md#statement),
\[
                \rho(H(X))\in\mathbb Z,\qquad
                  \mathcal P(H(X))\ge\sum_i\mathcal P(d_i(X))\ge0.    \tag{1}
\]
In particular the bound holds for every \(H(I+A D)\) in the setting of C1552 with Gaussian integer \(A\) of rank at most three and the marked quotient above.
Here the determinant and row restrictions in those tests are unnecessary.

## Argument

In case 1 [C1564](Yin_C_A1564_v1.md#statement) gives the scalar sign.
Every eigenvalue of \(X\) is integral over \(\mathbb Z[i]\) since [C1559](Yin_C_A1559_v1.md#statement) makes it a root of the monic characteristic polynomial of the commuting symbol, which we can specialize at \((1,1)\).
The kernels of its shifted powers have integer dimensions by the same claim.
These dimensions agree at conjugate shifts over \(\mathbb Q(i)\) by [C1562](Yin_C_A1562_v1.md#statement) over a splitting field.
The hypotheses of C1566 now hold.
Its rank formula gives an integer by splitting the kernel of each \(d_i(X)\) at the distinct roots, and its comparison proves (1).

### The nonzero shifts and the ranks of powers

Take case 2 with \(h>0\), since for \(X=0\) the scalar sign and both kernel tests are immediate.
The factorization through \(h\) coordinates exists by the Gaussian integer row operations in [C1552](Yin_C_A1552_v1.md#compressing-the-coefficient-matrix).
Use the affiliated column modules.
The map \(S=EL\) is injective and \(T=RD\) is onto by the hypotheses on the diagonal factors, since each factor is invertible over the [logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
We have
\[
        X=ST,\qquad B=TS,\qquad
               X^m=S B^{m-1}T,\qquad
               \rho(X^m)=\rho(B^{m-1})\quad(m\ge1).                 \tag{2}
\]
Dimensions are preserved by the injective map between its supports by polar decomposition.
The right side is an integer by C1559, including \(m=1\).
Every nonzero scalar shift of \(B\) is injective by C1559 and the nilpotent specialization, since its characteristic polynomial at \((1,1)\) has only the root zero.
On the image of \(S\) the action of \(X\) is intertwined with \(B\) by \(S\), and on the quotient it is zero.
Thus \(X\) has no nonzero eigenvalue, so the kernel conditions hold for \(X\).

For every \(q\in\mathbb Z[i][z]\) with \(q(0)\ne0\),
\[
                \ell(q(X))=\ell(q(B))+(n-h)\log|q(0)|\ge0.          \tag{3}
\]
Indeed use the triangular decomposition along the image of \(S\), represented by its orthogonal range projection.
The scalar quotient block is invertible, so a shear removes the off-diagonal entry.
The first block has the full logarithm of \(q(B)\) by the [intertwiner comparison of C1504](Yin_C_A1504_v1.md#rectangular-intertwiners), and C1564 applies to this injective polynomial in \(B\).

### Keeping a power of small degree

For \(m\ge1\) put \(r=\rho(B^{m-1})\).
Suppose \(r>0\) and let \(s\) be the first exponent at which the kernels of \(B^j\) stabilize, allowing zero.
Put \(j=\min(m-1,s)\).
By strict integer drops of rank up to stabilization,
\[
                     \rho(B^j)=r,\qquad j\le h-r .
\]
Consider \(Y=L B^j R\).
It has rank \(r\), and there is a square submatrix of size \(r\) with nonnegative full logarithm.

* For \(j=0\) use any nonzero maximal minor of the constant matrix.
* For \(j=1\) the matrix is ordered, so use [C1557](Yin_C_A1557_v1.md#statement) for existence of the square and its sign.
* Otherwise \(j=2,\ h=3,\ r=1\).
  Each entry is a Gaussian integer sum on \(u^a v^b u^c v^d\) with variable integer exponents.
  Use any nonzero entry and [C1560](Yin_C_A1560_v1.md#statement).

The corresponding square in \(X^{j+1}=E Y D\) is obtained by multiplying by the selected diagonal entries on each side.
Multiplicativity preserves the nonnegative bound.
Since the rank of the whole matrix is \(r\), the [compression comparison of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) gives
\[
                               \mathcal P(X^{j+1})\ge0.              \tag{4}
\]

Write \(V=\operatorname{im}B^j\) and \(W=\operatorname{im}X^{j+1}=SV\).
For a polynomial \(q\) as in (3), \(q(B)\) is injective on \(V\).
If \(m-1>j\), then \(j=s\) and \(B\) is also invertible there in the affiliated corner by stabilization.
In either case
\[
                            f(z)=z^{m-1-j} q(z)
\]
acts injectively on \(V\) when evaluated at \(B\).
Use [C1563](Yin_C_A1563_v1.md#statement) with polynomial image given by \(z^j\) to conclude
\[
                    \ell_W(f(X)|_W)=\ell_V(f(B)|_V)\ge0
\]
by intertwining again with \(S|_V\).
Multiplying \(X^{j+1}\) on the left by \(f(X)\) adds this logarithm to (4), by the polar calculation in C1563 (2) on the image \(W\).
This gives the scalar sign for \(X^m q(X)\).
If \(r=0\) the product is zero by (2).
Together with (3) and the zero polynomial case this proves the required scalar sign.
C1566 now gives (1) as in case 1.

Finally take \(E=I\) and the diagonal of C1552.
Each entry has full logarithm zero by the circle formula for \(u-1,v-1\) at infinite order generators and multiplicativity.
Every entry is ordered and vanishes at \((1,1)\), so \(B\) has zero specialization.
Replacing \(H(z)\) by \(H(1+z)\) gives the asserted application.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-matrices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:40 |
| status | open |
| reason | The passage from the small ordered matrix to arbitrary size, including incomplete chains and the Smith comparison, awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform sign and integer rank for arbitrary polynomial matrices in an ordered matrix through size three and in the indicated products of any size with constant rank at most three. |
| argument | [Argument](#argument) | Check the scalar and arithmetic tests, using a low degree power and a submatrix of unchanged rank for the diagonal product. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-initial) | Rank and nonnegative cost of passing from primitive Smith factors to the rectangular evaluation. |
| dependency | [C1564](Yin_C_A1564_v1.md#decision-reviewed-all-polynomials) | Scalar polynomial sign in the ordered size range. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Integer kernel dimensions, stabilization and spectral constraint from the commuting symbol. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) | Equality of power nullities at conjugate shifts. |
| dependency | [C1552](Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Integral rank factorization and the specified diagonals. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity for the diagonal factors. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Transfer of full logarithms through the map onto its image. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Full submatrix and sign for the ordered matrix of rank at most two. |
| dependency | [C1560](Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Sign for a nonzero entry on four alternating powers. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Compression retaining the whole rank. |
| dependency | [C1563](Yin_C_A1563_v1.md#decision-reviewed-polynomial-images) | Nonnegative cost on a polynomial image and the polar product formula. |

### Decision reviewed-polynomial-matrices

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:44 |
| status | proved |
| reason | I accept the proof after checking the two intertwiners, the degree bound before stabilization and the compression in each rank against R1528. I use the proved Smith comparison at its reviewed decision. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform sign and integer rank for arbitrary polynomial matrices in an ordered matrix through size three and in the indicated products of any size with constant rank at most three. |
| argument | [Argument](#argument) | Check the scalar and arithmetic tests, using a low degree power and a submatrix of unchanged rank for the diagonal product. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Rank and nonnegative cost of passing from primitive Smith factors to the rectangular evaluation. |
| dependency | [C1564](Yin_C_A1564_v1.md#decision-reviewed-all-polynomials) | Scalar polynomial sign in the ordered size range. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Integer kernel dimensions, stabilization and spectral constraint from the commuting symbol. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) | Equality of power nullities at conjugate shifts. |
| dependency | [C1552](Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Integral rank factorization and the specified diagonals. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity for the diagonal factors. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Transfer of full logarithms through the map onto its image. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Full submatrix and sign for the ordered matrix of rank at most two. |
| dependency | [C1560](Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Sign for a nonzero entry on four alternating powers. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Compression retaining the whole rank. |
| dependency | [C1563](Yin_C_A1563_v1.md#decision-reviewed-polynomial-images) | Nonnegative cost on a polynomial image and the polar product formula. |
| review | [R1528](../audits/reviews/Yin_R_A1528_v1.md#finding) | Independent inspection of both alternatives, the sixteen translates and all cited interfaces. |
