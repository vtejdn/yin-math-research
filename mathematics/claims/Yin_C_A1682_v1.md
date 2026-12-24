---
author: Yin
---
# Making the relative logarithm almost scalar with geometrically spaced singular values

A triangular matrix with constant positive diagonal can be multiplied on the right by a geometric diagonal to make its relative logarithm uniformly close to a scalar.
The error bound does not depend on the matrix size.
The logarithmic spacing needs to control the common diagonal and the desired tolerance, even when some singular values of the original matrix are much smaller.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The initial triangularization is the square invertible case of [Jiang, Hager and Li, Theorem 2](../audits/literature/JHL05/readme.md#unaudited-discovery-overview).
I include a direct proof of that step.

## Statement

Let \(X\) be an invertible complex \(n\times n\) contraction, \(a=-n^{-1}\log|\det X|\).
Use \(L(Z)=\log|Z|\).
There are a unitary \(V\) and an absolute constant \(C\) such that for every \(l\ge a+6\), with
\[
           D=\operatorname{diag}(1,e^{-l},\ldots,e^{-(n-1)l}),
                         \qquad Y=V D V^*,
\]
one has
\[
              \|L(XY)-L(Y)+a I\|
                    \le C(1+l)\min(1,a)e^{a-l}.                    \tag{1}
\]
In particular for \(0<\delta<1/2\) one can make the error at most \(\delta a\) using \(l=C_1(1+a+\log(1/\delta))\) with an absolute constant \(C_1\).
The same bound on the error holds for each larger spacing.
All norms in (1) are operator norms.

## Argument

### Equal diagonal and a small upper triangular perturbation

Write \(g=e^{-a}\).
The largest and smallest singular values of \(X\) bracket \(g\), so a unit input vector can be chosen with image of norm \(g\) by continuous interpolation.
Use it and its normalized image as the first vectors of orthonormal bases.
The trailing square block has absolute determinant \(g^{n-1}\).
Continuing in that block gives unitaries \(U,V\) with \(R=U^*XV\) upper triangular and diagonal \(g\).

Each strictly upper entry satisfies \(|R_{ij}|\le1-g^2\).
Indeed the compression to its two coordinates is a contraction with diagonal \(g\), and positivity of the identity minus its Gram matrix gives the claim by the two by two determinant.
Write
\[
           R D=g D W,\qquad W=I+N,\qquad
           |N_{ij}|\le 2\min(1,a)e^a e^{-l(j-i)}\quad(j>i),
\]
with zero entries otherwise.
By unitary conjugation (1) reduces to bounding
\(\|\log(W^*D^2W)-\log D^2\|\) with an extra factor of one half.

For any matrix \(B\) put
\[
 \|B\|_w=\max\left\{
       \max_i\sum_j (1+|i-j|)|B_{ij}|,\
       \max_j\sum_i (1+|i-j|)|B_{ij}|\right\}.
\]
It dominates the operator norm by Cauchy-Schwarz, is unchanged by taking adjoints, and is submultiplicative by the triangle inequality for the index distance.
Let \(b=\|N\|_w\), \(E=W W^*-I\) and \(d=\|E\|_w\).
Summing the geometric series gives
\[
 b\le 6\min(1,a)e^{a-l}\le 6e^{-6},\qquad d\le 2b+b^2<1/2.
\]

### Integrating the series after cancellation

For \(u>0\) put \(P=P(u)=D^2(D^2+uI)^{-1}\), with diagonal \(p_i(u)\).
The multiplier \(v\mapsto v/(v+u)\) at \(W^*D^2W\) has the expansion
\[
  W^*D(D W W^*D+uI)^{-1}D W
                =\sum_{m=0}^\infty (-1)^m W^*P(E P)^m W .           \tag{2}
\]
Factor out \(D^2+uI\) symmetrically and use the Neumann series.
Subtract \(P\) by using
\[
                      P=\sum_{m=0}^\infty(-1)^m P W^* E^m W ,
\]
since \(W^*(I+E)^{-1}W=I\).
The integral of the difference against \(du/u\) is \(\log(W^*D^2W)-\log D^2\) by scalar integration and functional calculus.

For an entry with row \(i\) and column \(j\), a term of degree \(m\) in the difference has coefficient
\[
              (W^*)_{i k_0} E_{k_0 k_1}\cdots E_{k_{m-1} k_m}
                                         W_{k_m j}
\]
up to sign, multiplied by \(\prod_{r=0}^m p_{k_r}(u)-p_i(u)\).
The integral of the absolute value of this scalar multiplier is bounded by
\[
                    2l\sum_{r=0}^m |k_r-i|+m .                       \tag{3}
\]
Indeed replace one factor at a time by \(p_i\).
The integral of \(|p_k-p_i|\) is the absolute difference of the logarithms of the respective squared diagonal entries of \(D\), since the sign is constant.
Finally \(0\le p_i-p_i^{m+1}\le m p_i(1-p_i)\) and the last product integrates to one.

Let the index list be \(i,k_0,\ldots,k_m,j\).
Every distance \(|k_r-i|\) is at most the sum of the consecutive distances in the list, which is at most the product of one plus each consecutive distance.
For \(m\ge1\), multiplying the coefficients by (3) and summing absolute values over all intermediate indices and over the final index of any row therefore costs at most
\[
             (2l(m+1)+m)(1+b)^2 d^m.
\]
The same bound holds for every column.
At \(m=0\) the bound is \(2l b(1+b)\) because the factor \(|k_0-i|\) kills the identity part of \(W^*\).
These bounds are summable with sum at most \(C(1+l)b\).
Thus the series can be integrated term by term after the subtraction.
The absolute row and column sums of the resulting matrix bound its norm by the same quantity.
This proves (1).

Finally for \(l=C_1(1+a+\log(1/\delta))\), \(C(1+l)e^{a-l}\le\delta\) for large enough absolute \(C_1\), using \((1+l)e^{-l/2}\le2\).
The bound decreases for larger \(l\), which gives the last assertion including \(a=0\).

## Current assessment

[Selected decision](#decision-reviewed-geometric-spacing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:13 |
| status | open |
| reason | The scaling, the cancellation in the series and the dimension independent bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation of the relative logarithm by the mean logarithmic singular value, with operator norm error uniform in matrix size and a prescribed geometric progression on the right. |
| argument | [Argument](#argument) | Choose equal pivots, expand the regularized product after diagonal scaling and cancel the constant term before integrating, using weighted absolute sums of rows and columns. |

### Decision reviewed-geometric-spacing

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:17 |
| status | proved |
| reason | I accept the proof after independent inspection of the equal diagonal construction, the cancellation of the two series and the weighted estimates uniform in matrix size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation of the relative logarithm by the mean logarithmic singular value, with operator norm error uniform in matrix size and a prescribed geometric progression on the right. |
| argument | [Argument](#argument) | Choose equal pivots, expand the regularized product after diagonal scaling and cancel the constant term before integrating, using weighted absolute sums of rows and columns. |
| review | [R1642](../audits/reviews/Yin_R_A1642_v1.md#finding) | Whole proof, triangularization and its source comparison, spacing and the small mean regime. |
