---
author: Yin
---

# Signed minors of a matrix with a large part of small rank

<a id="statement"></a>
## Comparing the least singular value with an odd isotropic graph

Let \(A\) be a complex square matrix of even size \(d\ge2\), and write
\[
                 A=P+H,\qquad \|P\|\le M,\quad \operatorname{rank}H\le k,
                      \qquad M\ge1,\quad 0\le k\le d .
\]
Here \(k\) is an integer.
There is no norm bound on \(H\).
For increasing index lists \(I,J\) of equal size \(r\), write \(a_{I,J}=\det A_{I,J}\), including the empty minor one.
Set
\[
 \begin{split}
       D&=\max_{r\le k,I,J}|a_{I,J}|,\\
       B&=\max_{r\le k+1,I,J}|a_{I,J}+(-1)^r a_{J,I}|,\qquad
                             \rho=B/D .                                \tag{1}
 \end{split}
\]
All orders are limited to \(d\).
Let \(\eta\) be the distance of the graph of \(A\) from the set of \(d\)-dimensional isotropic subspaces of \(\mathbb C^d\oplus\mathbb C^d\) of odd vertical dimension, for the bilinear form
\[
                  ((x,v),(y,u))\mapsto x^{\mathsf T}u+v^{\mathsf T}y .
\]
Here distance is the infimum of the operator norms of differences of orthogonal projections and vertical dimension is the dimension of the intersection with \(0\oplus\mathbb C^d\).
With \(s_1(A)\) the least singular value there is an absolute polynomial \(p(d,M)\ge1\) such that
\[
                \min(1,s_1(A))\le p(d,M)\rho,\qquad
                              \rho\le p(d,M)\eta .                      \tag{2}
\]
Consequently at \(d=O(N)\), \(\log M=o(N)\), the two bounds cost \(o(N)\) in logarithms, even for graphs approaching the odd component faster than exponentially.
Only minors through one order past the rank allowance occur in (1).

<a id="chart"></a>
## Coordinates selected by a minor

For any \(l\ge k\) the maximum absolute minor through order \(l\) is bounded by
\[
                              (d M)^{l-k}D .                            \tag{3}
\]
In fact a submatrix of order \(r>k\) has least singular value at most \(M\) by restricting the input to the kernel of the corresponding part of \(H\).
If invertible, use its inverse, whose norm is at least \(1/M\) and at most \(r\) times the largest absolute cofactor divided by the absolute determinant.
This proves the one-step bound and hence (3).

For a \(2d\)-by-\(d\) frame \(Z\) define \(v_{I,J}(Z)\) to be its determinant in the rows from the first copy indexed by \(J^c\) and the second copy indexed by \(I\), in that order, times the sign of the permutation \((J^c,J)\).
This convention gives
\[
                     v_{I,J}\binom{1_d}{A}=a_{I,J} .
\]
An invertible change of frame on the right multiplies all these quantities by its determinant.
Choose a pivot \((I_0,J_0)\) attaining \(D\) and multiply the graph frame \(\binom{1_d}{A}\) on the right by the inverse of its pivot row matrix.
Denote the result by \(Z\).
The new pivot rows are the identity.
Every other entry is, up to a fixed sign, a ratio of a minor through order \(k+1\) to \(a_{I_0,J_0}\), by replacing one pivot row.
In particular, with \(L=dM\),
\[
                         \max_{i,j}|Z_{ij}|\le L,\qquad
                                 \|Z\|\le 2d L .                        \tag{4}
\]
More generally any minor using all columns and at most \(k+h\) rows of the second copy is bounded in absolute value by \(L^h\) for \(h\ge0\), by (3).

<a id="lower"></a>
## The two charts give opposite output determinants

Suppose \(\rho\le1/4\).
Use the same pivot rows for the graph of \(-A^{\mathsf T}\), which has minors \(a'_{I,J}=(-1)^r a_{J,I}\).
The new pivot determinant before normalization is nonzero, since the two signed pivot values \(a=a_{I_0,J_0}\), \(a'=a'_{I_0,J_0}\) satisfy
\[
                        |a+a'|\le \rho D,\quad |a'|\ge(1-\rho)D .
\]
Let \(Z'\) be the corresponding normalized frame.
Every replaced row gives
\[
                |Z_{ij}-Z'_{ij}|\le \frac{(1+L)\rho}{1-\rho},
                    \qquad \|Z-Z'\|\le8d L\rho .
\]
Indeed for a replacement pair \(b,b'\) use \(b/a-b'/a'=(b(a'+a)-a(b'+b))/(aa')\).
Write \(Z=\binom{X}{Y}\) and \(Z'=\binom{X'}{Y'}\).
If \(A\) is invertible, then \(Y,Y'\) are invertible and
\[
                             \det(Y'Y^{-1})=a/a' ,
\]
since the two graph matrices have equal output determinants by even size and the pivot sign convention is common.
This ratio lies within \(1/3\) of \(-1\).
But if \(\|Y^{-1}\|\cdot 8d L\rho\le1/(4d)\), the determinant is within
\((1+1/(4d))^d-1<1/2\) of one, by the eigenvalues of the perturbation of the identity.
Thus \(s_1(Y)\le32d^2 L\rho\).
For a unit minimizing input \(u\), the identity rows give \(\|Zu\|\ge1\).
When \(s_1(Y)\le1/2\) this implies \(\|Xu\|\ge1/2\), so \(Y=AX\) gives \(s_1(A)\le2s_1(Y)\).
When \(s_1(Y)>1/2\), already \(64d^2 L\rho\ge1\).
This proves the first inequality of (2), also immediate for singular \(A\) or \(\rho>1/4\).

<a id="odd"></a>
## Cancellation on a vertical relation

For a \(d\)-dimensional isotropic space \(\mathcal I\) of vertical dimension \(h\), take an orthonormal frame \(U\) spanning the vertical outputs.
The possible inputs are exactly \(\ker U^{\mathsf T}\), by testing against the vertical directions and using dimension.
Write the relation as
\[
     x\in\ker U^{\mathsf T},\qquad v=Y_0 x+U t,\qquad t\in\mathbb C^h ,
\]
taking the component of the output perpendicular to \(U\) for \(Y_0 x\) and extending by zero on \(\operatorname{ran}\bar U\).
Then \(Y_0^{\mathsf T}=-Y_0\), by isotropy on the allowed inputs and vanishing of the other pairings.
Take a basis \(V\) of \(\ker U^{\mathsf T}\).
In the graph frame for \(Y_0+sUU^{\mathsf T}\), multiply on the right by \([V,s^{-1}\bar U]\).
As \(s\to+\infty\) these columns approach the frame with blocks \(\binom{V}{Y_0 V}\) and \(\binom{0}{U}\).
Consequently for a frame \(Z_0\) of the relation,
\[
                    (-1)^r v_{J,I}(Z_0)=(-1)^h v_{I,J}(Z_0).           \tag{5}
\]
Indeed the signed swapped minor of the unnormalized graph is the same minor with \(s\) replaced by \(-s\), and every such minor has degree at most \(h\) in \(s\) by rank.
The common normalization multiplies by \(s^{-h}\det[V,\bar U]\), giving (5) in the limit and hence on any frame.
In particular all the sums in (1) in frame coordinates vanish for odd \(h\).

<a id="upper"></a>
## Cost of changing the frame

Let \(\mathcal I\) have odd vertical dimension and distance \(\epsilon<1\) from the graph.
Project the frame \(Z\) in (4) onto \(\mathcal I\), giving a frame \(Z_0\) there.
The projection is injective on the graph by the strict distance bound.
Each entry of \(Z_0-Z\) is bounded by \(2d L\epsilon\).
In a determinant \(v_{I,J}\) with \(r\le k+1\), expand by the rows where the perturbation is used.
For \(j\ge1\) perturbed rows, expand each of them in the coordinate rows of the identity, which are among the pivot rows of \(Z\).
Every resulting determinant in rows of \(Z\) is zero or, up to sign, one of its full column minors with at most \(k+1+j\) rows of the second copy.
Its modulus is at most \(L^{1+j}\).
Consequently
\[
  |v_{I,J}(Z_0)-v_{I,J}(Z)|
        \le L\sum_{j=1}^d\binom dj (2d^2L^2\epsilon)^j
        \le 4d^3 L^3\epsilon
                  \qquad (2d^3L^2\epsilon\le1).
\]
The last inequality uses \(e^x-1\le2x\) for \(0\le x\le1\).
By (5) we obtain \(\rho\le8d^3L^3\epsilon\), since the coordinates for \(Z\) use a common denominator of modulus \(D\).
For larger distances use \(\rho\le2L\) from (3).
Taking the infimum proves (2), for instance with \(p(d,M)=64d^3(dM)^3\).

## Current assessment

[Selected decision](#decision-signed-reviewed)

## Assessment history

### Decision signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:45 |
| status | open |
| reason | A common chart detects the sign in the full output determinant. Replacement of rows bounds the perturbation of the needed minors without a product over the bulk singular values. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed minors](#statement) | Both inequalities with polynomial cost even for arbitrary size of the rank correction. |
| argument | [Pivot coordinates](#chart) | Full proof beginning with adjacent orders. |
| support | [Output determinant](#lower) | Even size and the least singular value. |
| support | [Vertical relation](#odd) | The parity of every signed coordinate. |
| support | [Perturbation](#upper) | Row expansion and distance bound. |
| support | [Earlier proposal](../ledger/Yin_L_F0080_v4.md#minors) | Motivation for selecting signed sums only. No estimate is taken from that proposal. |

### Decision signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:50 |
| status | proved |
| reason | The sign appears in the output determinant and in the leading coefficient of a vertical relation. Independent inspection confirms both polynomial estimates with the integer rank allowance. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed minors](#statement) | Both inequalities with polynomial cost even for arbitrary size of the rank correction. |
| argument | [Pivot coordinates](#chart) | Full proof beginning with adjacent orders. |
| support | [Output determinant](#lower) | Even size and the least singular value. |
| support | [Vertical relation](#odd) | The parity of every signed coordinate. |
| support | [Perturbation](#upper) | Row expansion and distance bound. |
| support | [Earlier proposal](../ledger/Yin_L_F0080_v4.md#minors) | Motivation for selecting signed sums only. No estimate is taken from that proposal. |
| review | [Independent review](../audits/reviews/Yin_R_F0426_v1.md#finding) | All finite matrix estimates and constants, including the explicit integer convention for the rank bound. |
