---
author: Yin
---

# Boundedly many cuts with little cancellation in a product of negative factors

I developed this project deduction on 29 December 2026 UTC for the repeated products in [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2480](Yin_C_A2480_v1.md#decision-reviewed-prefix-count) counts short prefixes.
A scalar integral change of the output coordinates can make a prefix short even when its original coefficients are huge.
I control the intervening factors in these coordinates and count cuts from both ends.
This gives a bound independent of the product length.

## Statement

Take a discrete group \(G\) and injective \(D_1,\ldots,D_n\in M_k(\mathbb ZG)\) under left convolution, with
\[
  \|D_i\|_{\ell^1}\le M,\qquad F_{k-\delta}(D_i)\le-b
              \quad (M\ge1,\ 0<\delta<k,\ b>0).                       \tag{1}
\]
Use the sum of absolute coefficients across all entries, the regular trace summed on matrix diagonals and the [leading log integral](Yin_C_A2480_v1.md#repeated-negative-factors) \(F_s=\int_0^s\log\mu\) of decreasing singular values.
This includes unrelated embedded copies of one fixed negative injective integral matrix by [C2480](Yin_C_A2480_v1.md#repeated-negative-factors).
Write at the cut \(i\) for \(0\le i\le n\)
\[
     X_i=D_i\cdots D_1,\qquad Y_i=D_n\cdots D_{i+1},\qquad X_n=Y_i X_i ,
\]
using identity matrices for empty products.
For an injective \(X=\sum_g A_g g\) put
\[
  L(X)=\min_{\substack{T\in M_k(\mathbb Z)\\ \det T\ne0}}\|TX\|_{\ell^1},
     \qquad V(X)=\det\!\left(\sum_g A_g A_g^*\right).
\]
Here \(V\) is the square of the Euclidean volume of the parallelepiped spanned by the coefficient rows.

For every integer \(H\ge1\) the following three numbers have a common bound
\[
                      \exp\exp(C H\log(2H)),                          \tag{2}
\]
where \(C\) depends only on \(k,M,\delta,b\).

1. The number of cuts with \(L(X_i),L(Y_i^*)\le H\).
2. The number with \(V(X_i),V(Y_i^*)\le H\).
3. Writing \(X_i=\sum_g A_g g\) and \(Y_i=\sum_h B_h h\) at each cut, the number with
   \[
                   \sum_{h,g}\|B_h A_g\|_{\mathrm F}^2\le H ,          \tag{3}
   \]
   using the ordinary Frobenius norm before collecting equal products \(hg\).

On the prefix side alone there are at most \(C_H(1+\log(n+1))^{a_H}\) cuts with \(L(X_i)\le H\) or \(V(X_i)\le H\), where the constants may also depend on \(H\).
The same holds for suffix adjoints.

If \(\|X_n\|_{\ell^1}\le K\), a cut at which the nonzero \(B_h A_g\) have distinct product labels satisfies (3) with \(H=K^2\) for integral \(K\).
The same holds if at each label and in each matrix entry all the contributions have the same weak sign.
More generally, for any fixed \(J\ge0\), only boundedly many cuts can have
\[
     \sum_{h,g}\|B_h A_g\|_{\ell^1}-\|X_n\|_{\ell^1}\le J,             \tag{4}
\]
since then (3) holds with \(H=\lceil(K+J)^2\rceil\).
In particular, at fixed \(K\) the loss to cancellation tends to infinity in probability at a uniformly chosen cut as \(n\) tends to infinity.
This still allows endpoints of bounded size if the required cancellations occur.

## Argument

### Recovering a short representative

The columns of all the \(A_g\) span \(\mathbb C^k\).
Indeed \(X\) has dense range by injectivity and finiteness, and a scalar row killing the columns kills \(X\).
Thus the minimum for integral \(X\) defining \(L\) exists and \(V\) is a positive integer.
If \(Z=TX\) has coefficient sum at most \(H\), choose any invertible submatrix \(W\) of \(k\) columns from the horizontal concatenation of the \(A_g\).
Then
\[
             1\le|\det T|\le|\det TW|\le k! H^k .                     \tag{5}
\]
Conversely take \(T=\operatorname{adj}(W)\).
On the chosen columns the result is \((\det W)I_k\).
On each other column the entries are determinants replacing one column of \(W\).
These replacements use different sets of column indices.
The sum of the squares of all maximal minors is \(V(X)\) by the determinant expansion of the row Gram matrix.
Since the minors are integers we obtain \(L(X)\le k V(X)\).

Under (3), take as \(T\) any \(k\) independent rows among the \(B_h\), which exist by the same span argument for \(Y_i^*\).
The integral entries in \(T A_g\) have sum of squares over all \(g\) at most \(H\), so their absolute values sum to at most \(H\).
Interchanging the sides and taking adjoints does the same for \(Y_i^*\).
Thus it suffices to prove the bounds for \(L\), allowing a fixed multiple of \(H\).

### Controlling the change between two representatives

Select any indices with \(Z_i=T_i X_i\) integral of coefficient sum at most \(H\), with \(T_i\) as in the minimum for \(L\).
For selected \(i<j\) put \(d=j-i\) and
\[
           D=D_j\cdots D_{i+1},\qquad E=T_j D T_i^{-1}.
\]
We have \(E Z_i=Z_j\).
I claim that there are nonsingular scalar rational matrices \(R,S\) with
\[
  E=R D S^{-1},\qquad
  \left|\frac{\det R}{\det S}\right|=\left|\frac{\det T_j}{\det T_i}\right|,
  \qquad
  \max\{\|R^{\pm1}\|,\|S^{\pm1}\|,\|E\|\}\le e^{C_0 d\log(2H)}          \tag{6}
\]
for a constant depending only on \(k,M\).
The original \(T_i\) need no norm bound.

First solve for a linear map \(\Phi:M_k(\mathbb Q)\to M_k(\mathbb Q)\) acting coefficient by coefficient, with
\[
                            \Phi(D) Z_i=Z_j .
\]
This linear system has \(k^4\) unknowns, even if the group supports grow.
It is consistent by the definition of \(E\).
Each scalar equation has integer coefficients and right side of magnitude at most \(H M^d\), by the convolution sum and \(\|D\|_{\ell^1}\le M^d\).
Choosing a maximal nonsingular minor and setting free variables to zero gives a solution with a common positive denominator and numerators bounded by \(\exp(C_1 d\log(2H))\).
All constants \(C_l\) in this step may depend on \(k,M\).
Since \(Z_i\) has dense range, necessarily \(\Phi(D)=E\).
Consequently \(E\) itself has a common denominator and numerators of this order with a possibly larger constant, and satisfies the norm bound in (6) by summing the fixed linear combinations of the entries of \(D\).

Now solve \(R D=E S\) as a homogeneous system in \(2k^2\) unknowns.
After clearing the common denominator its integer coefficients are bounded by \(\exp(C_2 d\log(2H))\).
The same minor argument with one free variable at a time gives an integral basis over \(\mathbb Q\) of the solution space, with entries bounded by \(\exp(C_3 d\log(2H))\).
Here one multiplies each rational basis vector by its denominator.
In the coordinates of this basis \(\det R\det S\) is a polynomial of degree at most \(2k\) nonzero at the solution \(T_j,T_i\).
It is nonzero somewhere on the grid with coordinates \(0,\ldots,2k\), by successive one-variable interpolation.
The resulting integral matrices and their inverses satisfy (6) by the adjugate formula.

For the determinant ratio observe
\[
                    (R^{-1}T_j)D=D(S^{-1}T_i).
\]
For any eigenvalue, \(D\) maps the kernel of the \(k\)-th power of the shifted matrix on the right injectively into the corresponding kernel on the left.
These scalar generalized eigenspaces tensored with \(\ell^2(G)\) have regular dimensions equal to the algebraic multiplicities.
By polar decomposition the left dimensions dominate the right ones.
Both totals are \(k\), so the multiplicities agree.
This proves the remaining assertion of (6), including when the full logarithm of \(D\) is \(-\infty\).

### Negative drift after changing coordinates

Use the [product inequality of C565 (8)](Yin_C_A0565_v1.md#singular-values-and-brown-projections).
For \(0<u\le\delta\), (1) gives \(F_{k-u}(D)\le-bd\) since the mean of a decreasing function cannot increase on extending the interval.
For \(R,S^{-1}\) dropping the last \(u\) raises each logarithm by at most \(u C_0 d\log(2H)\), by (6).
Applying the product inequality again gives
\[
       F_{k-u}(E)\le-bd+\log(k! H^k)+2u C_0 d\log(2H)                 \tag{7}
\]
by (5) and (6).
Take \(C_0\ge1\),
\[
       u=\min\{\delta,b/(8C_0\log(2H))\},\qquad
       d_1=\max\{1,\lceil 4\log(k! H^k)/b\rceil\}.
\]
Then \(F_{k-u}(E)\le-bd/2\) whenever \(d\ge d_1\).
Every selected pair has the norm bound of (6).

### Counting from the two ends

For clarity apply [the common subspace and selection argument of C2480 (8)–(10)](Yin_C_A2480_v1.md#a-common-small-subspace) to the selected points only.
Use its parameters (5) with
\[
   \delta'=u,\quad b'=b/2,\quad M'=e^{C_0\log(2H)},\quad
   h=k,\quad K=H,\quad L=1,
\]
enlarging its \(d_0\) to at least \(d_1\).
Write \(r\) for its integer \(R\) and \(a\) for its list length.
These satisfy
\[
         r,d_0\le C_4\log(2H),\qquad a\le\exp(C_4 H\log(2H)) .           \tag{8}
\]
As in [the count for integral prefixes](Yin_C_A2480_v1.md#counting-without-the-list), sort each \(Z_i\) by its column of at most \(H\) signed matrix units with repetitions.
There are at most \((H+1)^{2k^2}\) types.

For any one type there can be no list \(t_1<\cdots<t_a\) satisfying
\[
   t_{l+1}-t_l\ge d_0,\qquad
   t_a-t_{l+1}\le (t_{l+1}-t_l)/r\qquad(l<a).                         \tag{9}
\]
Indeed, after the selection of ratios there, for the first two retained points \(i,j\) the bound (7) supplies a spectral projection of \(|E|\) of trace at least \(u\) through \(e^{-b'd/(2k)}\).
Its inverse image under \(Z_i\) has dimension at least \(u\).
At every later retained point \(w\), the map carrying \(Z_j\) to \(Z_w\) has norm at most \((M')^{w-j}\) by (6), with identity at \(j\).
This gives exactly the estimate of C2480 (8) on all retained points after \(i\).
The compression contradiction there uses only these points and the fixed column.
No estimate on an unselected representative is needed.
The [interval count of C2480](Yin_C_A2480_v1.md#counting-without-the-list) now gives the claimed one-sided bound.

Reverse the order and take adjoints.
Condition (1) is unchanged since these square injective factors have dense range, and the new prefixes at times \(n-i\) are \(Y_i^*\).
For the two-sided count fix a pair of types.
Its cuts admit neither (9) nor the same pattern in the reversed time coordinate.

For any nonempty subset of these cuts let \(p,q\) be the longest lengths in the two directions with the gap conditions in (9), allowing length one.
If its diameter \(s\) is below \(4d_0\) the size is at most \(4d_0\).
Otherwise partition its spanning interval into \(4(r+1)\) intervals of equal length with disjoint endpoint conventions.
Every occupied interval lies at distance at least \(s/4\) from one of the two extremes.
That distance is at least \(d_0\) and at least \(r\) times the interval length.
If the distant extreme is on the left, prepend it to any forward list inside the interval to get a longer forward list.
With the extreme on the right, do this in reversed time.
Thus \(p+q\) decreases by at least one on each nonempty child.
Induction bounds the size by
\[
            4d_0[4(r+1)]^{p+q}\le 4d_0[4(r+1)]^{2a}.
\]
Multiplying by the number of type pairs and using (8) gives (2).

## Current assessment

[Selected decision](#decision-reviewed-two-ends)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:33 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform count at both ends for integral representatives, Gram determinants and the squared mass before collection, with a one-sided count and a consequence for cancellation. |
| argument | [Argument](#argument) | Bounded solutions for the scalar changes of coordinates, leading integrals on sparse times and two opposite list conditions. |
| dependency | [C2480](Yin_C_A2480_v1.md#decision-reviewed-prefix-count) | Embedded negative examples, finite selection of translated columns, common compression and the one-direction interval bound, used only at the retained times as detailed here. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product inequality (8) at a fixed leading trace. |

### Decision reviewed-two-ends

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:36 |
| status | proved |
| reason | R2454 verifies the two bounded linear systems, determinant comparison, use of sparse times and subdivision in both directions. The conclusion requires large cancellation for a short endpoint and leaves that possibility open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform count at both ends for integral representatives, Gram determinants and the squared mass before collection, with a one-sided count and a consequence for cancellation. |
| argument | [Argument](#argument) | Bounded solutions for the scalar changes of coordinates, leading integrals on sparse times and two opposite list conditions. |
| dependency | [C2480](Yin_C_A2480_v1.md#decision-reviewed-prefix-count) | Embedded negative examples, finite selection of translated columns, common compression and the one-direction interval bound, used only at the retained times as detailed here. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product inequality (8) at a fixed leading trace. |
| review | [R2454](../audits/reviews/Yin_R_A2454_v1.md#finding) | Independent inspection of the complete argument, its estimates and both input interfaces. |
