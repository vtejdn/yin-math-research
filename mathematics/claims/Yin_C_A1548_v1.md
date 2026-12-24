---
author: Yin
---
# A block determinant with one off-diagonal range of dimension one

A matrix with one set of columns depending on \(t\) and the other on \(s\) has an ordinary determinant in commuting variables.
If the upper right entries have their joint column space in one fixed line, this determinant also computes the full logarithm at two noncommuting substitutions.
The order of evaluation of its monomials matters.

I obtained the formula on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It is intended for the two conjugate positions in [C1544](Yin_C_A1544_v1.md#two-bounded-fractions).

## Statement

Let \(\ell\) denote the full logarithm of the absolute value in a finite von Neumann algebra with a faithful normal tracial state, using the summed trace on matrices and allowing \(-\infty\).
Let \(\nu\) denote kernel dimension.
Take bounded operators \(S,T\) and one-variable polynomial matrices in the indicated slots.
Put
\[
  W(S,T)=\begin{pmatrix} C(T)&q r(S)\\D(T)&E(S)\end{pmatrix},\qquad
  p(s,t)=\det\begin{pmatrix} C(t)&q r(s)\\D(t)&E(s)\end{pmatrix}.
\]
Here \(C,E\) are square of positive sizes, \(q\) is a constant complex column and \(r\) a polynomial row.
Write \(p(S,T)_{\rm ord}=\sum_{i,j}p_{ij}S^iT^j\) for the evaluation of \(p(s,t)=\sum p_{ij}s^it^j\).
Assume \(C(T),E(S)\) and the scalar evaluations \((\det C)(T),(\det E)(S)\) have finite full logarithms and
\[
             \ell(C(T))=\ell((\det C)(T)),\qquad
             \ell(E(S))=\ell((\det E)(S)).
\]
Then
\[
              \ell(W(S,T))=\ell(p(S,T)_{\rm ord}),\qquad
              \nu(W(S,T))=\nu(p(S,T)_{\rm ord}).                    \tag{1}
\]
If instead the lower left block is a constant column times a polynomial row, use the reverse monomial order, by interchanging the two block positions.

In particular take group elements \(\zeta,\delta\) whose generated subgroup maps to \(\mathbb Z^2\) by sending them to its standard basis.
Use the regular trace and put
\[
                S=h(\zeta),\quad T=h(\delta),\qquad
                        h(z)=\frac{1+z}{1+2z}.
\]
Suppose \(\det C,\det E\) are nonzero polynomials.
If \(p=0\), the nullity is one.
If \(p\ne0\), the matrix is injective with finite full logarithm.
In this latter case if \(p\) has Gaussian integer coefficients then
\[
                   \ell(W(S,T))\ge
                          -(\deg_s p+\deg_t p)\log2.                 \tag{2}
\]
The same group conclusions hold for the scalar ordered evaluation alone for any polynomial \(p\), without a block representation.

## Argument

### Eliminating a column and a row

Use the [logarithmic ring and block shears of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The four finite logarithm hypotheses allow inversion in that ring, even if a bounded inverse is unavailable.
Eliminate \(C(T)\) and then factor \(E(S)\) from the remaining block on the left.
After those two logarithms the remaining contribution is from
\[
     I-v r(S),\qquad v=E(S)^{-1} D(T) C(T)^{-1}q .
\]
This square matrix has the same full logarithm and nullity as \(1-r(S)v\) by the two eliminations of the block matrix with identity diagonal blocks and off-diagonal blocks \(v,r(S)\).
All invertible changes preserve kernel dimension since they identify affiliated kernel modules.
These dimensions are support traces by inversion on supports, and a module isomorphism between such finite projections identifies them by its polar part.

The commutative determinant is
\[
    p(s,t)=\det E(s)\det C(t)
                 -r(s)\operatorname{adj}E(s)\,D(t)\operatorname{adj}C(t)\,q .
\]
This follows from the same two eliminations over the field of rational functions.
The placement of the constant column on the far right now gives
\[
         p(S,T)_{\rm ord}=(\det E)(S)\big(1-r(S)v\big)(\det C)(T).
\]
In fact each adjugate identity uses only its own variable, and no operator in \(T\) needs to pass an operator in \(S\).
Logarithmic multiplicativity, the two assumed equalities and invariance of nullity give (1).

### Two independent integer heights

For the group pair each single generator has Haar law by infinite order, and the rational function \(h\) is bounded on the circle and nonconstant.
Thus a nonzero polynomial evaluated at \(h\) has finite logarithmic integral by factoring its numerator and denominator and using the [circle mean](Yin_C_A1519_v1.md#circular-means).
The logarithm equalities and finiteness for \(C,E\) follow by integrating the finite-dimensional determinants in the corresponding cyclic subgroups.
The positive singular logarithms are bounded, so the finite determinant integral suffices for integrability of the negative parts.

For \(p\ne0\) put \(a=\deg_s p,\ b=\deg_t p\).
The ordinary polynomial
\[
           g(z,w)=(1+2z)^a(1+2w)^b p(h(z),h(w))
\]
is nonzero since each fractional linear change is invertible as a rational function.
It has Gaussian integer coefficients if \(p\) does.
The ordered operator is
\[
             g(\zeta,\delta)_{\rm ord}
                  =(1+2\zeta)^a p(S,T)_{\rm ord}(1+2\delta)^b .
\]
Choose an integral linear functional on \(\mathbb Z^2\) taking distinct values on all exponent pairs in \(g\), for instance \((i,j)\mapsto i+(a+1)j\).
Composing with the given epimorphism gives a height character.
Translate the ordered group polynomial by the inverse of its unique term of lowest height, meaning the inverse of that group element.
The result has nonnegative heights with nonzero scalar constant term.
By the [height zero bound of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) its full logarithm is at least the logarithm of the modulus of that coefficient.
This is finite and is nonnegative for a Gaussian integer.
Each removed factor \(1+2\zeta\) or \(1+2\delta\) contributes \(\log2\).
This proves (2) and the finite full logarithm in general.
A zero polynomial gives the zero scalar with nullity one, completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-ordered-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:24 |
| status | open |
| reason | The noncommuting order, affiliated eliminations and integral lower bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact ordered evaluation for the logarithm and nullity of a two-variable block matrix, and the degree bound at two generators with independent heights. |
| argument | [Argument](#argument) | Eliminate the one-dimensional connection and clear the two determinants on opposite sides, then separate the ordered group monomials by height. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the height zero bound. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circular means of scalar affine terms. |
| support | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The two conjugate cyclic positions and fractional linear change. |

### Decision reviewed-ordered-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:28 |
| status | proved |
| reason | I accept the proof after checking the order of the adjacent adjugates and the separating height in the generated subgroup against R1507. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact ordered evaluation for the logarithm and nullity of a two-variable block matrix, and the degree bound at two generators with independent heights. |
| argument | [Argument](#argument) | Eliminate the one-dimensional connection and clear the two determinants on opposite sides, then separate the ordered group monomials by height. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the height zero bound. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circular means of scalar affine terms. |
| support | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The two conjugate cyclic positions and fractional linear change. |
| review | [R1507](../audits/reviews/Yin_R_A1507_v1.md#finding) | Independent check of both block orientations, the scalar specialization, the degree estimate and the invoked interfaces. |
