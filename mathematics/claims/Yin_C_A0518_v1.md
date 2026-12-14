---
author: Yin
---

# Exact triangular factorizations on finite sets of heights

The main agent for Yin developed this argument on 13 December 2026 UTC for the [lower bounds in A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#locally-indicable-groups).
For a matrix over a locally indicable group, [C514](Yin_C_A0514_v1.md#leading-terms-and-the-ordinary-logarithm) gives a logarithmic bound using the leading terms of the pivots.
These terms can have denominators in a division ring even when the matrix is integral.
Here we realize their logarithms by full integral submatrices over the kernel of the height.
The row and column intervals depend on the pivot position.
For a dense group of heights we also need different widths in the transverse directions.

## Statement

Let \(G\) be finitely generated and locally indicable, \(\chi:G\twoheadrightarrow\Lambda\) a nonzero homomorphism onto a subgroup of \((\mathbb R,+)\) with its usual order, and \(N=\ker\chi\).
Write \(D_H=D_{\mathbb C}(H)\) for the actual division closure in the affiliated algebra and use the ordinary logarithm \(\ell_H\) with the group trace summed on matrix diagonals as in [C513](Yin_C_A0513_v1.md#statement).
On full square group-ring matrices this equals the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract).
Full means invertible over \(D_H\).

Let \(A\) be a full \(d\)-square matrix over \(\mathbb CG\).
After permutations choose a factorization over \(D_G\)
\[
      A=LU,\qquad L\text{ lower triangular},\qquad
           U\text{ upper triangular with diagonal one}.
\]
It exists by Gaussian elimination.
Write \(b_i=L_{ii}\) and \(z_i\) for the least homogeneous term of \(b_i\) in height, including the group unit in that term.

1. There are full square matrices \(A_m\) over \(\mathbb CN\) obtained by restricting \(A\) to finite sets of input and output cosets in each coordinate.
   They preserve integrality when \(A\) is integral.
   There are positive integers \(q_m,n_{i,m}\) with \(q_m\to\infty\) and \(n_{i,m}/q_m\to1\) such that
   \[
      d_m=\operatorname{size} A_m=\sum_i n_{i,m},\qquad
      \ell_N(A_m)=\sum_i n_{i,m}\ell_G(z_i),\qquad
      \lim_m\frac{\ell_N(A_m)}{q_m}
             =\sum_i\ell_G(z_i)\le\ell_G(A).                      \tag{1}
   \]
   Each row, and separately each column, uses a subset of the individual group terms of its original row or column with their original scalar coefficients.
   In particular the maximum absolute row sum and maximum absolute column sum of coefficients do not increase.
2. Suppose \(G\) has a bi-order and \(\chi\) is nondecreasing for it.
   Use [the leading coefficient \(c\) of C517](Yin_C_A0517_v1.md#statement) for the given order and its restriction.
   Then
   \[
      |c(A_m)|=\prod_i |c(b_i)|^{n_{i,m}},\qquad
      \lim_m\frac{\log|c(A_m)|}{q_m}=\log|c(A)|.                    \tag{2}
   \]
   For integral \(A\) and each prime \(p\), write \(r_p\) for the ranks after reduction over the Malcev–Neumann division rings of the respective groups over \(\mathbb F_p\).
   The same sets give
   \[
                      \lim_m\frac{r_p(A_m)}{q_m}=r_p(A).            \tag{3}
   \]
3. Thus a strict failure of any of the following bounds descends to full matrices over \(N\) with the same two row and column bounds.
   The shortfall per matrix dimension can be kept above any strictly smaller positive number.
   \[
       \ell_G(A)\ge0,\qquad
       \ell_G(A)\ge\log|c(A)|,\qquad
       \ell_G(A)\ge\sum_p (d-r_p(A))\log p .                       \tag{4}
   \]
   The first and third tests here are for integral \(A\), the second allows complex \(A\), and the last two use the ordered assumptions of part 2.
   In all three tests a failure of the stronger bound with \(\sum_i\ell_G(z_i)\) on the left also suffices.

These assertions allow arbitrary choices of the triangular factorization.
For a nonzero rectangular or singular integral matrix, one may start the first test with a full square submatrix of the same regular rank, and the third with such a submatrix of size the regular rank in place of \(d\).
The second applies to the choice of submatrix in [C517, (4)](Yin_C_A0517_v1.md#group-ring-consequences).
In particular, for that comparison one gets a sufficient test on the kernel of a nondecreasing real character without a Fourier support condition on the actual inverses.
The procedure can be repeated on the finitely generated support subgroup of each new matrix.
We make no assertion that repeated cuts terminate.

## Argument

### Series with finitely many terms below each height

Choose representatives \(s_x\in G\) of the heights \(x\in\Lambda\), with \(s_0=e\).
The finite sums of terms in \(D_N s_x\) inside \(D_G\) form a graded domain and its left fractions are \(D_G\) by [C514](Yin_C_A0514_v1.md#orders-of-the-degrees).
Use formal sums \(X=\sum_x X_x\), with \(X_x\in D_N s_x\), having just finitely many nonzero terms below every real bound.
For nonzero \(X\) there is a least occupied height \(v(X)\).
Products at any fixed height have finite sums since both supports are bounded below and locally finite to the left.
Triple products have the same property, giving associativity.
Each nonzero series has an inverse by factoring off its least term and using the geometric series on a remainder whose nonempty support has strictly positive minimum.
This embeds the left fractions in this series division ring, since the finite sums embed and their nonzero denominators are invertible.
Write \(z_i=(b_i)_{v_i}\), \(v_i=v(b_i)\).
In particular these are actual homogeneous elements in \(D_G\).

Under the assumptions in part 2 there is also a compatible interpretation in \(\mathbb C((G))\).
Use [the identification in C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) on \(G\) and \(N\), which agree on the subring generated by \(\mathbb CN\) and its divisions.
The support of each term is well ordered inside its coset and every element of a lower coset precedes every element of a higher coset, by the character and the order.
Consequently the combined series is well ordered.
Products agree since each height has only finitely many contributing pairs, and within each pair the ordinary ordered series multiplication applies.
In particular \(c(b_i)=c(z_i)\).

### Finite sets in the quotient

Write \(\Lambda=\mathbb Z\oplus\mathbb Z^{a-1}\) in additive coordinates, choosing the sign of the first generator and scaling the real height by a positive constant so that this generator has height one.
This uses that a finitely generated subgroup of \(\mathbb R\) is free abelian.
We continue to denote elements of \(\Lambda\) by their real heights, and denote their last \(a-1\) coordinates by \(x'\).
For \(a=1\) the transverse norm is zero and all transverse counts below are one.

Choose an integer \(C\ge1\) exceeding the absolute values of all \(v_i\) and of the least heights of all nonzero entries of \(L,U\).
Fix an integer \(R>2C\).
For each integer \(m>2dR\) take an integer \(B_m\ge1\) exceeding \(\|x'\|_\infty\) for all occupied heights \(x\le m+2C\) in entries of \(U\).
This list is finite.
Put \(T_m=m(B_m+1)\) and define
\[
 \begin{split}
   I_i &=\{x\in\Lambda: iR\le x<m-iR,\quad
                               \|x'\|_\infty\le T_m-iB_m\},\\
   J_i &=v_i+I_i,\qquad
   q_m=m(2T_m+1)^{a-1}.
 \end{split}                                                       \tag{5}
\]
For each transverse coordinate, the first coordinate runs through exactly \(m-2iR\) integers because the height interval is half open and has that integer length.
Thus
\[
  |J_i|=|I_i|=n_{i,m}
    =(m-2iR)(2(T_m-iB_m)+1)^{a-1},\qquad n_{i,m}/q_m\to1 .
\]
All these sets and every fixed translate of them have symmetric difference \(o(q_m)\) with
\[
              F_m=\{x:0\le x<m,\ \|x'\|_\infty\le T_m\}.
\]
Indeed the transverse boundary of any fixed width has relative count tending to zero, and changing either height endpoint by a fixed amount changes the count on each transverse line by a bounded amount.
The loss from shrinking the transverse radii in (5) tends to zero since \(B_m/T_m\le1/m\).
In particular \(F_m\) is a Følner sequence, and finite intersections or unions of these translates have size \(q_m+o(q_m)\) when the list is fixed and nonempty.

### The exact multiplication

For any scalar entry \(X\) of a matrix use as its coordinate from \(y\) to \(x\) the element
\[
                          s_x^{-1}X_{x-y}s_y\in D_N .              \tag{6}
\]
For a group-ring matrix this is ordinary left convolution in the spaces \(s_y\ell^2(N)\), \(s_x\ell^2(N)\).
Let \(A_m\) have output sets \(J_i\) and input sets \(I_h\).
In a fixed row, each original term in column \(h\) can occur at only one input height \(y\), and distinct group elements there remain distinct under multiplication on either side by the representatives.
The same reasoning applies to columns.
This proves the coefficient assertions.

Use \(I_l\) for the intermediate sets in the product \(LU\).
Consider an output \(x\in J_i\) and an input \(y\in I_h\).
A nonzero contribution through index \(l\) and intermediate height \(w\) requires \(l\le i,h\) and
\[
              w\ge y+v(U_{lh}),\qquad
              w\le x-v(L_{il}).                                  \tag{7}
\]
If \(l=h\), then \(w=y\in I_l\) because \(U_{hh}=1\).
Otherwise \(h>l\) gives \(w\ge hR-C\ge lR\).
For \(l=i\) we have \(w\le x-v_i<m-iR\).
For \(l<i\) we have \(w<m-iR+2C<m-lR\).
Thus \(w-y<m+2C\), and since this is an occupied height of \(U_{lh}\),
\[
            \|w'\|_\infty\le\|y'\|_\infty+B_m
                                    \le T_m-l B_m.
\]
Every such \(w\) lies in \(I_l\).
The factors \(s_ws_w^{-1}\) cancel in (6), so the finite restrictions satisfy the exact product \(A_m=L_mU_m\) over \(D_N\).

Order the coordinates first by matrix index and then by increasing height in each set.
The diagonal blocks of the upper triangular factor are identity matrices.
For \(L_m\) the \(i\)-th diagonal block is lower triangular since every occupied height of \(b_i\) is at least \(v_i\).
Its diagonal elements are
\[
                       s_{y+v_i}^{-1}z_i s_y,\qquad y\in I_i.        \tag{8}
\]
All are nonzero.
Thus \(A_m\) is full.
By [C513 on the logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), triangular elimination gives the sum of the logarithms of (8).
Subgroup inclusion preserves logarithms and the two group multipliers are unitaries, proving the equality in (1).
In part 2 these multipliers have leading coefficient one.
The same elimination with the multiplicative map \(c\) proves (2), allowing permutations through the absolute value.

### Limits

For completeness the inequality in (1) follows directly from the restrictions.
For each fixed integer \(k\ge0\), the trace over \(N\) of \((A_m^* A_m)^k\) divided by \(q_m\) tends to the trace over \(G\) of \((A^* A)^k\).
Indeed an input height in coordinate \(h\) allows all walks of length \(2k\) in the full product except when one of the finitely many partial shifts leaves a required set.
The excluded heights in \(I_h\) have count \(o(q_m)\) by (5).
On all other heights the diagonal coefficient at the identity of \(N\) equals the original diagonal coefficient at the identity of \(G\), since conjugation preserves the identity test.
Each diagonal contribution is bounded by the common operator norm bound to the same power, as restriction is contractive.
Polynomial approximation on the common bounded spectral interval now gives convergence for the continuous function \(s\mapsto \tfrac12\log(s+\epsilon)\), \(\epsilon>0\).
The regularized logarithms dominate \(\ell_N(A_m)\).
Decreasing \(\epsilon\) to zero in the limit over \(G\) proves the inequality, using the finite logarithm for \(A\) in C513.

For (3) work inside \(\mathbb F_p((G))\) and put \(K=\mathbb F_p((N))\).
The graded ring of finite sums of elements in \(K s_x\) is a domain by the bi-order and disjointness of cosets, and has common nonzero right multiples by the right-handed box argument of [C514](Yin_C_A0514_v1.md#orders-of-the-degrees).
Indeed for any two nonzero elements, multiply each on the right by all sums in a box of side \(t\).
Their two right \(K\)-spaces each have dimension \(t^a\) and lie in a space of dimension at most \((t+C')^a\) for fixed \(C'\).
For large \(t\) they intersect nontrivially.
Right fractions in the ambient division ring therefore form a division ring, and ranks of matrices over it are unchanged on enlarging to the whole ordered series ring by elimination.

Write \(r=r_p(A)\).
Choose \(d-r\) independent right kernel columns over the fractions and clear the denominators of each column on the right, using common right multiples.
Similarly choose \(r\) distinct coordinate columns whose images are independent.
The columns in both tests have finite height support, as do the images in the second test.
Multiply each test column on the right by \(s_y\) for all \(y\) in the common subset of \(F_m\) keeping its support in the appropriate \(I_i\) and the image support in the appropriate \(J_i\).
The same set works for all tests, with size \(q_m+o(q_m)\) by the finite intersection assertion.
Within each test the translated columns are right \(K\)-independent, as are the images in the second test.
Indeed any relation groups by original column into a relation over the fractions, and then the distinct \(s_y\) are independent over \(K\) by disjoint cosets.
In the coordinates (6) the first test supplies \((d-r)(q_m+o(q_m))\) independent kernel columns and the second \(r(q_m+o(q_m))\) independent image columns for the reduced restriction.
The row and column dimensions are \(d q_m+o(q_m)\).
This proves (3), including the cases \(r=0,d\) by ignoring an empty test.

### Descent of a strict failure

Divide the first two differences between right and left in (4) for \(A_m\) by \(d_m\).
By (1) and (2) their limits are the corresponding differences for \(A\) divided by \(d\), with \(\ell_G(A)\) replaced by \(\sum_i\ell_G(z_i)\).
For the third use only the finite set of primes with \(r_p(A)<d\), finite by [C517, (2)](Yin_C_A0517_v1.md#reduction-of-coefficients).
The omitted contributions for \(A_m\) are nonnegative, so (3) gives the required lower limit.
For all sufficiently large \(m\) any specified strictly smaller positive shortfall per dimension is attained.

Finally [C509 on a submatrix of the same rank](Yin_C_A0509_v1.md#stabilization-and-iteration) compares the original omitted-zero logarithm from below with that of the full submatrix.
Such a submatrix exists by elimination over the actual division ring.
Its rank modulo any prime in part 2 cannot exceed the corresponding rank of the original matrix.
This proves the stated reductions, with rank zero immediate.
Restriction to the subgroup generated by a finite support keeps all these quantities, by the coset decomposition for the logarithm and the inclusions of ordered series division rings for the others.
On a nontrivial finitely generated bi-ordered group a nonzero nondecreasing real character always exists by [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank).
The passage to \(A_m\) can enlarge the dimension, so this existence by itself gives no induction on the original matrix size.

## Current assessment

[Selected decision](#decision-reviewed-height-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:51 |
| status | open |
| reason | The finite restrictions and all three consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact integral restrictions for real heights, the ordered coefficient and prime ranks, and quantitative descent of a strict failure. |
| argument | [Argument](#argument) | Whole proof including (5) for dense images, the intermediate heights in (7), the regularized limit and both rank estimates. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division closures, finite logarithms, triangular elimination and subgroup inclusion. |
| dependency | [C514](Yin_C_A0514_v1.md#orders-of-the-degrees) | Independence of homogeneous terms, finitely generated abelian degrees and the common multiple argument. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered series rings, leading coefficients, their comparison with actual ranks, and finiteness of the primes with rank loss. |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Comparison with full square submatrices of the same regular rank. |

### Decision reviewed-height-sections

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:36 |
| status | proved |
| reason | The intermediate height in each triangular product stays inside the chosen sets. This identifies the diagonal over the kernel and transfers the logarithm and the two ordered obstructions with asymptotically equal multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact integral restrictions for real heights, the ordered coefficient and prime ranks, and quantitative descent of a strict failure. |
| argument | [Argument](#argument) | Whole proof including (5) for dense images, the intermediate heights in (7), the regularized limit and both rank estimates. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division closures, finite logarithms, triangular elimination and subgroup inclusion. |
| dependency | [C514](Yin_C_A0514_v1.md#orders-of-the-degrees) | Independence of homogeneous terms, finitely generated abelian degrees and the common multiple argument. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered series rings, leading coefficients, their comparison with actual ranks, and finiteness of the primes with rank loss. |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Comparison with full square submatrices of the same regular rank. |
| review | [Independent finding R461](../audits/reviews/Yin_R_A0461_v1.md#finding) | All three parts, the restriction for dense height groups, ordered series and prime ranks, and the per-dimension conclusions. |
