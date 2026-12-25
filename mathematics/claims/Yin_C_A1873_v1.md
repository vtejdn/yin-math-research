---
author: Yin
---

# Differences of two inverse binomials with signed permutation matrices

On a torsion-free group the logarithmic integral of a difference of two inverse binomials is nonnegative, omitting all zero singular values, when the two steps are signed permutation matrices over the group with Haar laws.
The contribution from cycles of return \(+1\) combines with the kernel correction to give the logarithm of an integral Gram matrix \(R^*R\).
The matrix \(R\) has at most two terms per row.
A spanning tree and one additional row per component suffice to prove the lower bound.

I obtained the formula on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses the triangular calculation from [C1872](Yin_C_A1872_v1.md#the-correction-on-the-fixed-space) without the word condition or an ordering of the quotient.

## Statement

Let \(\Gamma\) be a discrete group.
A signed permutation matrix is a square matrix with one entry of the form \(\pm g\), \(g\in\Gamma\), in each row and column and zero elsewhere.
Use the summed trace \(\mathrm t\) on \(M_k(\mathcal N(\Gamma))\), left convolution and products in the affiliated algebra.
For a matrix with integrable positive logarithm write \(\mathcal P\) for the integral of the logarithm on strictly positive singular values in this trace and \(\ell\) for the integral including the kernel.
For tail estimates put
\[
                  f_T(h)= k^{-1}\mathrm t 1_{(0,h]}(|T|).
\]

Let \(U,V\) be signed permutation matrices of size \(k\) with all nonzero powers of trace zero.
Put
\[
  W=V U^*,\qquad e=1_{\{0\}}(|I-W|),\qquad
  J=I-U,\qquad X=(I-U)^{-1}-(I-V)^{-1}.
\]
Optionally take a signed permutation matrix \(Z\) of the same size commuting with \(U,V\), also with all nonzero powers of trace zero, and set \(T=(I-Z)X\).
The following statements hold over every discrete group.

* Both \(X,T\) have integrable positive logarithm, common nullity \(\mathrm t(e)\) and the same kernel projection, with entries in the division closure of \(\mathbb C\Gamma\) in the affiliated algebra.
* One has
\[
        f_X(h)\le 4h,\qquad f_T(h)\le 4\sqrt h
                     \quad(h\ge0),\qquad
        \mathcal P(T)=\mathcal P(X)>-\infty .                        \tag{1}
\]

Now assume \(\Gamma\) torsion-free.
Decompose the permutation of the \(k\) coordinates of \(W\) into cycles.
The return of a cycle of length \(m\) is the signed group element by which \(W^m\) acts at a chosen initial coordinate.
The classification as \(+1,-1\) or another return does not depend on that choice.
Write \(n_+,n_-\) for the numbers of cycles of returns \(+1,-1\) respectively.
On each cycle of return \(+1\), start with \(1\) in its initial coordinate and transport it around by \(W\), placing one signed group element at each coordinate of the cycle and zero elsewhere.
Form \(H\) of size \(k\times n_+\) with these columns, and put \(R=J^* H\).
Then \(R\) is injective and
\[
  \begin{split}
   \mathrm t(e)&=n_+,\qquad
   p_{\ker X}=R(R^*R)^{-1} R^*,\\
   \mathcal P(T)&=\mathcal P(X)=n_-\log2+\ell(R^*R)\ \ge\ n_-\log2 . \tag{2}
  \end{split}
\]
The Gram matrix uses the summed trace on \(n_+\) coordinates, and the empty Gram logarithm and projection are zero.
In particular whenever \(T\) is integral this gives the nonnegative lower bound in the convention of A0006.

## Argument

### Cycles and positive small singular values

A cycle of length \(m\) with return \(\epsilon g\) gives the Haar spectral law in the trace divided by \(m\) when \(g\) has infinite order.
Indeed a power has zero diagonal unless its exponent is a multiple of \(m\), and then the diagonal entries are conjugates of powers of the return.
If \(g\) has finite order \(d\), the same computation gives the uniform law on the \(md\) roots of \(\epsilon^d\), since the moments are exactly those of this law.
For the roots of \(1\) or \(-1\) of any prescribed degree \(b\), the fraction with distance to \(1\) in \((0,h]\) is at most \(h\).
For \(0<h\le2\) their absolute arguments are at most \(\pi h/2\) by the chord inequality.
For the roots of \(1\) count the positive multiples of \(2\pi/b\) in this interval and double.
For the roots of \(-1\) use the positive odd multiples of \(\pi/b\), at most \(bh/2\) in number.
The Haar bound is \(h/2\).
Consequently \(f_{I-W}(h)\le h\), and \(e\) is a matrix over the rational group ring by finite averaging on the finite return cycles and zero on all other cycles.

By the Haar laws of \(U,V,Z\), \(J,I-V,I-Z\) have full logarithm zero by the [circle integral of C1491](Yin_C_A1491_v2.md#extreme-products).
They are units in the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
In that ring
\[
       X=L(I-W)M,\qquad
           L=J^{-1},\qquad M=U(I-V)^{-1}.                           \tag{3}
\]
Indeed \( (I-W)U=U-V\).
Thus the nullities agree by invertible changes of variables on affiliated kernels, or by the triangular calculation below.
For \(T\) the left factor \(I-Z\) is injective.
Moreover \(I-W=J X(I-V)U^*\), with outer factors of norm at most two.
The [singular value comparison of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and equal nullities give \(f_X(h)\le f_{I-W}(4h)\).
Cutting where \(|I-Z|\ge s\) gives \(f_T(h)\le s/2+f_X(h/s)\), by the same comparison on that reducing cut with the inverse bounded by \(1/s\).
Use \(s=2\sqrt h\) for \(h>0\).
These estimates imply finiteness of both omitted integrals by integrating the negative tails.

### Correcting the kernel

Write \(C=eJJ^* e\) on the corner \(e\), with the restricted trace \(\mathrm t_e\).
It is injective there since \(J^*\) is injective.
The compression inequality of [C1872](Yin_C_A1872_v1.md#the-correction-on-the-fixed-space) gives
\[
                \mathrm t_e\log C\ge \mathrm t(e\log(JJ^*))>-\infty
\]
since \(\log(JJ^*)\) is integrable by the Haar law.
Let \(f\) be the range projection of \(J^* e\).
Extend the polar isometry \(J^*e C^{-1/2}\) on \(e\) to a unitary \(S\).
Indeed \((I-f)J^*(I-e)\) has dense range in the complementary space by density for \(J^*\) and the definition of \(f\).
Its polar isometry has full initial projection \(I-e\), since the two complementary projections have the same finite trace.

Now \(L^*J^* e=e\) and \(M J^* e=-e\), the latter by \(U^* e=V^* e\).
Thus \(S^* L\) is lower triangular and \(M S\) upper triangular for \(e,I-e\), with first diagonal blocks \(C^{-1/2}\) and \(-C^{-1/2}\).
These are logarithmic units by the compression estimate.
All operations take place in the logarithmic ring, so clearing off-diagonal entries by shears shows the other diagonal blocks are also logarithmic units.
Their total logarithm is \(\mathrm t_e\log C\) because \(L,M\) have full logarithm zero.
The product \(S^* X S\) vanishes on \(e\) in both directions and on \(I-e\) has these diagonal blocks on the two sides of the restriction of \(I-W\).
This gives
\[
           p_{\ker X}=f,\qquad
           \mathcal P(X)=\mathcal P(I-W)+\mathrm t_e\log C.          \tag{4}
\]
Zero corners are omitted.
Since
\[
          f=J^* e (C+I-e)^{-1}eJ ,
\]
the [Gram elimination of C132](Yin_C_A0132_v1.md#argument) gives entries in the division closure, using only the actual matrix inverse over affiliated operators.
The same reasoning applies to groups of any cardinality by restriction to the finitely generated subgroup of all entries.

### An optional commuting factor

The restrictions of \(Z\) to \(e,f\) are unitarily equivalent by the polar isometry of \(J^* e\), which commutes with \(Z\).
The spectral law on \(e\) is Haar of mass \(\mathrm t(e)\).
To see this, ignore the signs and let the signed permutations act on the coordinate and group basis.
Every orbit of \(Z\) is infinite by the cycle calculation and its Haar law.
The projection \(e\) is zero on infinite \(W\)-orbits and preserves each finite orbit.
For \(n\ge1\) the permutation of \(Z^n\) cannot send a basis index of a finite \(W\)-orbit into the same orbit.
Otherwise commutation would make \(Z^n\) permute that finite set, a contradiction.
Hence \(e Z^n\) has zero diagonal, proving the law.
The factor \(I-Z\) therefore has full logarithm zero on \(f\) and on its complement.
As \(X\) is zero in both directions on \(f\) by (4) and its proof, multiplicativity on the complement gives \(\mathcal P(T)=\mathcal P(X)\).

### Cancellation of the cycle lengths

In a torsion-free group every cycle other than those counted in \(n_+,n_-\) has Haar law.
In a cycle of length \(m\) with return \(+1\), the nonzero singular values of \(I-W\) contribute \(\log m\) in the summed trace by the derivative of \(w^m-1\) at one.
Return \(-1\) gives \(\log 2\) by evaluating \(w^m+1\) at one.
Each positive return \(+1\) has one fixed copy of the group space, described by its transported column.
Thus \(e=H D^{-1}H^*\) with \(D=H^*H\) the diagonal of the lengths of those cycles.
Via the isometry \(H D^{-1/2}\), the corner \(C\) is \(D^{-1/2}R^*R D^{-1/2}\).
Here \(R\) is injective by injectivity of \(H,J^*\).
The correction in (4) is therefore \(\ell(R^*R)-\ell(D)\).
This cancels the entire positive return contribution, proving the formula and projection in (2).

### A square selection of incidence rows

Each row of \(R=H-U^*H\) is the sum of at most two signed group labels, possibly at the same column.
Use the columns as vertices, every two-term row as an edge, allowing loops, and each single term as a constraint at one vertex.
Ignore zero rows.
In each component choose a spanning tree.
By multiplying columns and rows by signed group elements one may make each tree equation a difference of two variables.
Indeed fix the root variable and propagate the signed changes along the tree, using a row multiplier to normalize the first term of each equation.
Each other row on constant variables is then, up to left multiplication by a signed group element, either the identity or \(1-\epsilon g\) for a sign \(\epsilon\) and a group element \(g\).
Some such restriction is nonzero in each component since \(R\) has zero kernel.
Retain one such row and the tree rows.

The selected square matrix \(R_0\) has full logarithm at least zero.
Indeed use the root and successive differences as variables, a triangular change with diagonal one after ordering parents before children.
The tree rows are then individual coordinates, leaving just the nonzero restriction at the root by shears.
A nonzero \(1-\epsilon g\) has logarithm zero by Haar measure when \(g\ne1\) and logarithm \(\log2\) otherwise.
The signed changes all have logarithm zero.
Finally \(R^*R\ge R_0^*R_0\) for the corresponding original rows, so monotonicity on positive regularizations and decreasing limits give \(\ell(R^*R)\ge 2\ell(R_0)\ge0\).

## Current assessment

[Selected decision](#decision-reviewed-inverse-binomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:26 |
| status | open |
| reason | The unbounded triangular factors and the cancellation leading to the integral Gram matrix await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed permutation inverse differences, a commuting factor, rational kernel projections and a nonnegative omitted logarithm over torsion-free groups. |
| argument | [Argument](#argument) | Cycle decomposition, triangular factors over the logarithmic ring, cancellation of cycle lengths and a square incidence selection. |
| dependency | [C1872](Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) | The logarithm comparison under compression and triangular calculation, with the latter extended here to logarithmic units. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar logarithmic integral for Haar unitaries. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shear determinants and multiplicativity. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Products with contractions in the singular value comparison. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure. |

### Decision reviewed-inverse-binomials

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:29 |
| status | proved |
| reason | I accept both formulas after checking the cycle decomposition, the correction in the logarithmic ring, commutation on finite orbits and the square selection with the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed permutation inverse differences, a commuting factor, rational kernel projections and a nonnegative omitted logarithm over torsion-free groups. |
| argument | [Argument](#argument) | Cycle decomposition, triangular factors over the logarithmic ring, cancellation of cycle lengths and a square incidence selection. |
| dependency | [C1872](Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) | The logarithm comparison under compression and triangular calculation, with the latter extended here to logarithmic units. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar logarithmic integral for Haar unitaries. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shear determinants and multiplicativity. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Products with contractions in the singular value comparison. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure. |
| review | [R1836](../audits/reviews/Yin_R_A1836_v1.md#finding) | Independent inspection of the full statement and proof, including the two-term bound for the incidence rows. |
