---
author: Yin
---

# Recovering rank and logarithmic volume after keeping only the terms of weight zero

I obtained this comparison for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 29 December 2026 UTC.
The deletion in [C2450](Yin_C_A2450_v1.md#statement) can lower rank.
Here the weights are nonnegative integers and we bring back the higher terms in order.
At each step a map on the original input space measures only the new directions.
An exact logarithmic correction comes from projecting a kernel onto its first coordinate.
This also gives a test using only a single row of coefficients, with no price for the length of the triangular system used to compute its domain.

## Statement

### Truncated products

Use a von Neumann algebra with a faithful normal finite trace, summed on all matrix diagonals.
Use \(r\) for the trace rank, \(\mathcal P\) for the logarithmic determinant with zero omitted and \(\Phi_A(t)=\mathrm t\log(I+tA^*A)\), \(t>0\).
Use the original trace on subspaces, and closed images.
Let \(B(z)=\sum_{l\ge0}B_l z^l\) be a bounded norm analytic rectangular matrix on the open unit disk with input \(U\) and output \(V\).
Assume radial limits in trace \(L^2\) almost everywhere with the same singular distribution as a fixed bounded matrix \(A\) of this shape.
Polynomials with that boundary property suffice for the finite degree case.

Let \(W_j\) be multiplication by \(B\) modulo \(z^j\), acting on the coefficients in degrees zero through \(j-1\).
Set \(K_j=\ker W_j\), \(K_0=0\) in the empty space.
Write \(z\) for placing a zero in front of a tuple.
Define
\[
 \begin{split}
   J_j&=K_j\oplus U,\qquad T_j=[B_j\ B_{j-1}\ \cdots\ B_0],\\
   C_j&=T_j|_{J_j},\qquad R_j=\overline{C_j J_j},\qquad
   r_j=\dim R_j,\qquad R_{-1}=0,\quad r_{-1}=0.
 \end{split}                                                         \tag{1}
\]
Thus on \(J_j\) all earlier outputs vanish, \(C_j\) gives the coefficient at degree \(j\), and \(\ker C_j=K_{j+1}\).
In particular \(C_0=B_0\).

Then \(R_{j-1}\subseteq R_j\) and
\[
 \boxed{\quad
     \Phi_A(t)\ge\Phi_{C_j}(t),\qquad
     r(W_n)=\sum_{j=0}^{n-1}r_j,\qquad
     r_j\uparrow r(A).
 \quad}                                                               \tag{2}
\]
For a polynomial of degree at most \(d\),
\[
 \sum_{j\ge0}j(r_j-r_{j-1})
     =\sum_{j\ge0}(r(A)-r_j)
     \le d\min(\dim U,\dim V).                                         \tag{3}
\]

### The maps on the new directions

For \(j\ge1\) let
\[
      V_j=K_j\ominus zK_{j-1},\qquad
      P_j:V_j\longrightarrow E_j
\]
be the projection to the first coordinate, with target its closed image in \(U\).
Take \(V_0=E_0=U,\ P_0=I\).
Use \(V_j\) in \(J_j\) by appending a final zero for \(j\ge1\).
The \(P_j\) are isomorphisms in the affiliated algebra.
For \(x\in E_j\), solve the earlier zero equations with first coefficient \(x\), then project the new output away from the earlier output space.
Precisely put
\[
     M_j=(I-P_{R_{j-1}})\,C_j|_{V_j}\, P_j^{-1}
                  :E_j\longrightarrow R_j\ominus R_{j-1},             \tag{4}
\]
where \(P_{R_{j-1}}\) is the orthogonal projection.
Inverses between supports and products here are affiliated.
This is independent of the chosen solution.
We have \(\ker M_j=E_{j+1}\) and \(r(M_j)=r_j-r_{j-1}\).

Fix \(k\ge0\).
If all \(M_0,\ldots,M_k\) have both logarithmic tails finite, then the same holds for \(C_j,P_{j+1}\) through \(j=k\), and
\[
 \boxed{\quad
      \mathcal P(C_j)+\mathcal P(P_{j+1})
         =\sum_{i=0}^j\mathcal P(M_i),\qquad
      \mathcal P(P_{j+1})\le0 .\quad}                                \tag{5}
\]
Conversely finiteness of both tails of these \(C_j,P_{j+1}\) implies the same for the \(M_i\) and (5).
Thus if \(r_k=r(A)\),
\[
    \mathcal P(A)\ge\mathcal P(C_k)
                 \ge\sum_{j=0}^k\mathcal P(M_j).                       \tag{6}
\]
The first inequality needs no tail assumptions.
With finiteness at all stages, the limsup of the partial sums in (6) is a lower bound for \(\mathcal P(A)\).

In particular for a polynomial it is enough to have both tails finite at each stage and
\(\mathcal P(M_j)\ge-c(1+j)r(M_j)\) with one finite \(c\ge0\).
This gives
\[
             \mathcal P(A)\ge-c\big(r(A)+d\min(\dim U,\dim V)\big).
\]
Thus divergence requires a failure at a finite stage or partial sums tending to \(-\infty\), in the latter case with unbounded loss per unit of \((1+j)r(M_j)\) on the nonzero maps.

### Prices on an initial list

Suppose \(B_0,\ldots,B_k\) are integral over a discrete group \(H\), realized with its regular trace, and \(p\) is a price satisfying [C2356 (1)](Yin_C_A2356_v1.md#statement) there.
Later coefficients need not be over \(H\).
Then (5) holds through \(k\) and for \(j\le k\)
\[
 \boxed{\quad
     \sum_{i=0}^j\mathcal P(M_i)
        \ge h(R_j)+h(E_{j+1})-p(T_j)\ge-p(T_j) .\quad}              \tag{7}
\]
Here \(h\) is any height with cost \(p\) from [C2356 (4)](Yin_C_A2356_v1.md#subspace-inequalities-with-the-same-cost).
In particular if \(r_k=r(A)\), the only charge needed is \(p(T_k)\).
It is zero if \(H\) satisfies the determinant sign on integral matrices and we take \(p=0\).
No assumption on rank denominators is used.

### Weights on group matrices

For a finite rectangular group-ring matrix \(A\) on a countable group, give its edges from columns to rows jointly stationary nonnegative integer weights \(b_e\).
Require the alternating sum on every finite closed walk to vanish almost surely, as in [C2447](Yin_C_A2447_v1.md#argument).
Multiply each entry on edge \(e\) by \(z^{b_e}\) to form \(B(z)\), using expected summed root traces.
Then (2) holds and the right side of (3) can be replaced by
\[
                        \mathbb E\sum_{e} b_e ,                       \tag{8}
\]
where the sum uses the edges at the input sites over the identity.
This applies to a deleted graph when its retained edges have weight zero and its deleted edges have positive weight satisfying these hypotheses.
The price assertion (7) needs its own assumption on the initial coefficients.
General stationary edge selections need not give group-ring elements.

For example, take any homomorphism to \(\mathbb Z\), with an element \(u\) of image one.
Use the homomorphism as weight on the labels, all of nonnegative image.
For an integer \(a\), set
\[
 A=\begin{pmatrix}1&a\\a&a^2\end{pmatrix}
       +u\begin{pmatrix}0&0\\0&1\end{pmatrix}+D
\]
where all labels of the arbitrary finite complex matrix \(D\) have weight at least two.
The first coefficient has rank one and positive singular value \(1+a^2\).
The second map in (4) on the remaining line spanned by \((-a,1)\) is multiplication by \(u/(1+a^2)\).
Thus \(r_1=2\), so \(A\) is injective by (2), and (6) gives \(\mathcal P(A)\ge0\).
The second map alone need not have the sign.

## Argument

### Delaying the kernel

This uses the delay removal of [C1514](Yin_C_A1514_v1.md#removing-delays-at-zero) on the input side.
Let \(Q\) be the kernel projection of \(B_0\).
Replace \(B\) by
\[
                B'(z)=B(z)(I-Q+z^{-1}Q).
\]
Here the prime denotes a new function.
The apparent pole is removable by \(B_0Q=0\).
The result is bounded analytic by the bound away from zero and norm continuity near zero.
Its radial boundary values still have the singular law of \(A\) by unitarity.
The same is true after any finite iteration.

For \(j\ge1\) every input tuple \(x\) in \(J_j\) has \(x_0\in Q U\).
It can be written uniquely in polynomial notation as
\[
              x(z)=(Q+z(I-Q))y(z)+z^j v,\qquad
              \deg y<j,\qquad v\in Q U .
\]
This change of variables is isometric since it just rearranges orthogonal coordinates.
The output through degree \(j\) is that of \(zB'(z)y(z)\), the term with \(v\) contributing nothing there.
Hence \(y\in J_{j-1}(B')\), with arbitrary \(v\), and \(C_j(B)\) has the positive singular values of \(C_{j-1}(B')\).
Iterating gives the constant coefficient of a bounded analytic matrix with the original boundary law, up to zero summands.
The subharmonicity of the regularized log trace and continuity on norm bounded sets for trace \(L^2\) convergence in [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) give the first inequality of (2) by circular means and dominated convergence.
Dividing by \(\log t\) and taking \(t\to\infty\) gives \(r_j\le r(A)\).

The subspace \(zJ_{j-1}\) in \(J_j\) has output \(R_{j-1}\) after closure.
Also
\[
             r_j=\dim K_j+\dim U-\dim K_{j+1} .
\]
This proves nesting and the sum formula in (2).

### Rank at the boundary

Fix \(0<s<1\).
The sections for \(B(sz)\) have the same ranks as those for \(B(z)\), by scaling degree \(i\) by \(s^i\) on both sides.
With traces divided by section length, their singular laws converge weakly to the circular average for \(B(su)\), \(|u|=1\).
For a polynomial this follows by replacing the truncated shift by the cyclic shift, changing rank by at most the degree times \(\min(\dim U,\dim V)\).
Indeed only the last inputs and first outputs within that width meet the wrap.
The cyclic shift gives the average over roots of unity by finite Fourier transformation.
A change of rank \(a\) alters each singular counting function by at most \(a\), by restricting to the kernel of the difference.
For fixed \(s\) the Taylor coefficients of \(B(sz)\) are absolutely summable in norm, so polynomial truncation gives uniform norm approximation both on the circle and in all sections.
This proves the asserted convergence.

Positive mass on the open half-line in the limit is at most \(\liminf_n r(W_n)/n\).
The circular averages converge weakly to the law of \(A\) as \(s\uparrow1\) by the boundary hypothesis and uniform norm bound, first for moments in the squared singular value and then by approximation.
So \(r(A)\le\liminf_n r(W_n)/n\).
Together with the rank sum and monotonicity this finishes (2).
For the polynomial at \(s=1\) the cyclic rank is exactly \(n r(A)\), since the boundary law then holds everywhere by continuity of the moments.
Thus
\[
        \sum_{j=0}^{n-1}(r(A)-r_j)\le d\min(\dim U,\dim V).
\]
Summing by nonnegativity proves (3).

### The volume lost in the first projection

We work with maps between the indicated orthogonal subspaces in the affiliated algebra.
A map of zero kernel and full range support between its source and target is an isomorphism there.
We use the logarithmic ring and multiplicativity in [HS07, Propositions 2.5 and 2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with the [corner argument of C675](Yin_C_A0675_v1.md#maps-between-subspaces).
In particular isomorphisms with finite logarithmic tails and their inverses have finite positive logarithmic tail.
Products and sums of maps with that positive tail finite retain the property.
For isomorphisms with both tails finite the logarithms add, also on the diagonal of an invertible block triangular system with such diagonal blocks and off-diagonal entries of finite positive logarithmic tail.
Indeed after factoring out the diagonal the remaining shear is conjugate to its inverse by a sign and has logarithm zero.
The argument uses only the finite trace and the stated tail assumptions.

The first coordinate on \(K_j\) has kernel \(zK_{j-1}\), which gives the claimed isomorphism \(P_j\).
Solving in the affiliated algebra and taking range projections gives the same subspaces as closed images of the bounded maps.
Two solutions of the earlier equations with the same first coordinate differ by \(zJ_{j-1}\) for \(j\ge1\).
Their outputs therefore agree modulo \(R_{j-1}\), proving the independence in (4).

Take \(j\ge1\).
Remove \(zK_j\) from \(J_j\) by orthogonal complement.
The remaining space is
\[
             L_j=z(J_{j-1}\ominus K_j)\oplus V_j.
\]
Use the map \(F_j:L_j\to R_{j-1}\oplus E_j\) given by
\[
            x\longmapsto(P_{R_{j-1}}C_j x,x_0).
\]
It is triangular with diagonal \(C_{j-1}\) between its supports and \(P_j\).
Using \(R_j=R_{j-1}\oplus(R_j\ominus R_{j-1})\),
\[
                  C_j|_{L_j}=(I\oplus M_j)F_j.                       \tag{9}
\]
As \(F_j\) is an isomorphism, \(M_j\) has full range support in its target.
The kernel \(V_{j+1}\) of the left side maps by \(F_j\) onto \(0\oplus\ker M_j\) in the affiliated sense.
On that kernel \(F_j\) is just first projection into the second summand.
This identifies \(\ker M_j=E_{j+1}\) and the restriction with \(P_{j+1}\).
The corresponding conclusions for \(j=0\) follow directly from \(C_0=M_0=B_0\) and \(P_1\) being the identity on \(K_1\).

Assume inductively that \(C_{j-1},P_j\) have both tails finite.
Then \(F_j,F_j^{-1}\) have finite positive logarithmic tail by triangularity.
Use the orthogonal splittings at \(V_{j+1}\) and \(0\oplus E_{j+1}\).
In this second triangular form of \(F_j\), denote the block between orthogonal complements by \(D_j\).
Both it and \(P_{j+1}\) are isomorphisms with finite tails since their inverses are the diagonal compressions of \(F_j^{-1}\).
Thus
\[
  \mathcal P(C_{j-1})+\mathcal P(P_j)
         =\mathcal P(F_j)=\mathcal P(P_{j+1})+\mathcal P(D_j).
\]
On the remaining supports (9) is the isomorphism \(D_j\) followed by the identity and the active part of \(M_j\) in direct sum.
Consequently \(C_j\) has finite tails exactly when \(M_j\) does, and then
\[
  \mathcal P(C_j)=\mathcal P(D_j)+\mathcal P(M_j).
\]
This proves (5) by induction.
The correction has the stated sign since first projection is contractive.

For \(t>1\), (2) gives
\[
           \Phi_A(t)\ge r_j\log t+2\mathcal P(C_j).
\]
At equal ranks subtract \(r(A)\log t\) and use decreasing convergence of \(\log(x^2+1/t)\) on the positive singular values of \(A\), bounded above uniformly in \(t>1\).
This gives (6).
Taking a limsup first in \(j\) gives the infinite version by the same subtraction, without exchanging two limits.
Now (3) proves the stated sufficient bound and the alternative for divergence.

### Cancellation in the height inequality

For \(j\le k\), the regular closure over \(H\) contains the projections used in (1), the kernel projections and the supports of the first projections.
These are obtained by taking kernels and images, which use relative inverses in this closure.
We use the height inequality of [C2356](Yin_C_A2356_v1.md#subspace-inequalities-with-the-same-cost).
For the integral row \(T_j\) on \(J_j=K_j\oplus U\) it gives
\[
      \mathcal P(C_j)\ge h(K_{j+1})+h(R_j)-h(K_j)-p(T_j).
\]
For first projection on \(K_{j+1}\) its kernel is \(zK_j\), and the underlying coordinate operation is free.
It gives
\[
       \mathcal P(P_{j+1})\ge h(K_j)+h(E_{j+1})-h(K_{j+1}).
\]
In these formulas adding full or zero spaces in separate coordinates costs no height.
All the bounded maps on the left consequently have finite logarithms.
Apply (5) and add the two inequalities to obtain (7).

### Integral weights on the edges

Use the stationary algebra of [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison), with the weight marks part of the background.
For each fixed term the weight multipliers on a given displacement are diagonal in the site variable.
The matrices are bounded by the sum of absolute coefficients, norm analytic in the disk and radially continuous in trace \(L^2\) by dominated convergence at the root.
Norm analyticity follows also by grouping by integer weight, since each coefficient has the same uniform norm bound.
On the circle the phases cancel around every closed walk in a diagonal Gram moment, giving the required singular law.

Compare \(W_n\) with the operator using each shift by \(b_e\) cyclically on \(n\) copies.
Fourier transformation gives rank \(n r(A)\) for the latter.
For an edge at a given input coordinate the cyclic shift differs from the truncated one on at most \(\min(n,b_e)\) positions.
For each fixed term the rank difference is bounded by the trace of the projection to those positions, and ranks of differences are subadditive under summation.
This gives
\[
        n r(A)-r(W_n)\le \mathbb E\sum_e\min(n,b_e).
\]
Now (2) and monotone convergence give (8).

## Current assessment

[Selected decision](#decision-reviewed-successive-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:22 |
| status | open |
| reason | Independent verification is pending for the recovery of ranks, projection formula and consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All disk, polynomial and group cases, exact volume formula, prices and example. |
| argument | [Argument](#argument) | Delay removal, rank limits, two triangular forms, both directions of finiteness, height cancellation and cyclic edge comparison. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Stationary algebra, regularized subharmonicity and continuity of trace logarithms. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Corner identification and triangular logarithms with the stated integrability. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring and multiplicativity. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Prices, existence and inequalities of the height with cost. |
| support | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Output delays and the rank of polynomial sections in the full square case. The input construction and boundary argument here are proved directly. |

### Decision reviewed-successive-weights

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:25 |
| status | proved |
| reason | I accept the rank and volume comparisons, including the two height inequalities and the group application. Solving in (4) uses affiliated maps throughout, with dense range allowed on Hilbert space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All disk, polynomial and group cases, exact volume formula, prices and example. |
| argument | [Argument](#argument) | Delay removal, rank limits, two triangular forms, both directions of finiteness, height cancellation and cyclic edge comparison. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Stationary algebra, regularized subharmonicity and continuity of trace logarithms. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Corner identification and triangular logarithms with the stated integrability. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring and multiplicativity. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Prices, existence and inequalities of the height with cost. |
| support | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Output delays and the rank of polynomial sections in the full square case. The input construction and boundary argument here are proved directly. |
| review | [R2432](../audits/reviews/Yin_R_A2432_v1.md#finding) | Whole proof with boundary limits, both triangular decompositions, explicit integrability conditions, costs and the example. |
