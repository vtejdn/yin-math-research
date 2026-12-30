---
author: Yin
---

# Testing the small singular values by the part of an image in a prescribed interval

I obtained this criterion for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C2164](Yin_C_A2164_v1.md#statement) the relative inverse itself lies in a fixed closure of double cosets.
Here its approximation may leave an error with integrable positive logarithm.
More generally, at each scale one can choose any number of test columns.
Only the amount of the image of the original matrix that their outputs fill at intermediate singular values enters the estimate.

## Statement

### Supports and equations

Use left convolution on a discrete group \(G\), the regular von Neumann algebra \(M_H\) and its affiliated ring \(U_H\) for any subgroup \(H\), and regular trace \(\mathrm t\) summed over matrix diagonals.
For an affiliated matrix put
\[
 b_A(t)=\mathrm t\mathbf1_{(0,t]}(|A|),\qquad
 N_A(t)=\mathrm t\mathbf1_{(t,\infty)}(|A|),\qquad
 L_-(A)=\int_0^1 b_A(t)\,\frac{dt}{t}.
\]
Thus the logarithmic integral \(\mathcal P\) omits zero, the rank is \(N_A(0)\), and \(A^\dagger\) is the inverse between the supports extended by zero.

Take \(A\in M_{m,n}(\mathbb ZG)\) and finitely many \(M_v\in M_{n,l_v}(\mathbb ZG)\).
Use the absolute coefficient sum and write
\[
                    B=2+|A|_1+\sum_v |M_v|_1.
\]
Choose a common subgroup \(K\).
For each \(v\) take a subgroup \(H_v\) with a locally indicable subgroup of index at most \(j\), and a union \(\Omega_v\) of double cosets \(H_v x K\).
Locally indicable means that each nontrivial finitely generated subgroup maps onto the infinite cyclic group.
Denote by \(\mathcal V_v\) the closure in measure of finite complex sums on \(\Omega_v\).

Split
\[
    A M_v=\sum_i a_{vi}D_{vi}=L_v D_v,\qquad
    D_v=\operatorname{col}_i D_{vi},\quad L_v=[\,a_{vi} I_m\,]_i,
                                                                    \tag{1}
\]
over distinct left cosets \(a_{vi} H_v\), with \(D_{vi}\) over \(\mathbb ZH_v\).
Drop any \(v\) with \(A M_v=0\) in all tests, since it contributes nothing to the image.
For the entire list indexed by \((v,i)\), impose the hypotheses of [C2516](Yin_C_A2516_v1.md#statement) with
\[
        H_{vi}'=a_{vi}H_v a_{vi}^{-1},\qquad
        \Omega_{vi}'=a_{vi}\Omega_v
\]
and right subgroup \(K\).
In particular, each pair of distinct indices has at most \(b\) common left \(K\)-cosets, the colorings have bound \(d\), and the subgroup intersections specified there are finite.
Their orders are then at most \(j\), since a locally indicable group is torsion-free.
No assumption on the intersection with a conjugate of \(K\) is needed at a coset occurring just once.

Fix the sizes, the number of matrices, bounds on their numbers of occupied pairs of matrix position and label, and \(j,b,d\).
The constants below use only these bounds.

### A test at each scale

For \(u\ge 2\) take all finite column counts \(q\ge1\) and all matrices
\[
       X=\sum_v M_v Z_v,\qquad Z_v\in M_{l_v,q}(\mathcal V_v),
       \qquad E\in M_{n,q}(M_G),\quad\|E\|\le u.
\]
Define
\[
 \Delta(u)=\inf_{q,X,E}\left\{\operatorname{rk} A-
              \mathrm t\mathbf1_{(1,u]}(|A(X+E)|)\right\}.            \tag{2}
\]
This is nonnegative and nonincreasing.
There is an integral matrix \(C_0\) on \(K\) of bounded sizes and term count with \(|C_0|_1\le B^c\), chosen before the scale or the tests, such that for \(0<t\le1,\ u\ge2\)
\[
 \begin{split}
       &\Delta(u)\le b_A(2/u),\\
       & b_A(t^2/(B^c u))
             \le\sum_v b_{D_v}(t)+b_{C_0}(B^c t)+c\Delta(u).          \tag{3}
 \end{split}
\]
The coefficient sums of \(D_v\) are at most \(B^2\).
A zero block may stand for an empty system.

In particular
\[
  \int_2^\infty \Delta(u)\,\frac{du}{u}\le L_-(A)
       \le c\left(\log B+L_-(C_0)+
                     \int_2^\infty \Delta(u)\,\frac{du}{u}\right).    \tag{4}
\]
If \(K\) also has a locally indicable subgroup of bounded index, absorb \(L_-(C_0)\) into the logarithmic term with a constant depending also on that index.
For more general \(K\), individual finiteness or uniform bounds for integral matrices on \(K\) supply the corresponding control of this term.
When \(A^\dagger=X+Y\) with \(X\) as in (2) and \(Y\) affiliated, the last integral is at most \(2\mathrm t\log^+|Y|\), with \(\log^+0=0\).
The same bound holds if \(X\) belongs merely to the measure closure of that set of matrices at \(q=m\).

If all \(H_v\) and \(K\) are torsion-free abelian, there are \(c_1,\beta>0\) at the same fixed bounds such that
\[
                b_A(1/(B^{c_1}u^3))\le c_1 u^{-\beta}+c_1\Delta(u).
                                                                    \tag{5}
\]
Here one can even take the infimum in (2) over **different abelian data at each scale**, with common bounds including an upper bound \(B\) for the displayed complexity.
In particular (4) then holds with a different constant and no term for \(C_0\).
None of these bounds presumes a determinant estimate on the ambient group.

## Argument

### Width of the tests

In [C2516 (1)](Yin_C_A2516_v1.md#statement) the constant can be taken independently of the number of input columns.
Indeed in its proof the two places where their number is used to bound a trace can use the number of rows \(m\) instead.
For \(Q=I\) in (11), \(\|W_0\|_2^2\le m\|W_0\|^2\), so the bound for \(\rho\) is \(c(m\epsilon^2+a)\).
The trivial count for the unchanged splitting is at most \(hm\) for \(h\) summands.
The other estimates use the number of summands, rows and shared cosets, the orders and colorings, norms of contractions and the **summed** traces of projections.
The dimension in the fixed point argument and the local continuity bound for (4) there may depend on the input.
Neither enters the estimates (5)–(11) there or the passage to the closures.

### Removing small left projections

Here and below \(c\) can be increased in terms of the fixed bounds.
For any one \(v\) put \(P_v=I-D_v D_v^\dagger\).
In the coefficient equations of [C2162](Yin_C_A2162_v1.md#the-finite-equations) one chooses a basis among columns \(P_v w_a\) over \(H_v\), where \(w_a\) has a single group label in a single position.
The number of these columns will be bounded.
Independence is over the complex numbers in the trace Hilbert space.
For a nonempty selected basis of length \(l\) we claim that the scalar Gram matrix of
\[
                         (I-p)P_v w_a,\qquad 1\le a\le l,            \tag{6}
\]
has least eigenvalue at least \(B^{-c}\) for **every** projection \(p\) over \(M_{H_v}\) of sufficiently small fixed trace.
The trace threshold is independent of \(B\).

Use the argument of [C2164](Yin_C_A2164_v1.md#the-finite-intersection-case) with one additional discarded rank.
On \(H_v^l\) let \(w\) be the alternating tensor of the \(w_a\) and \(U\) the horizontal matrix of the \(l\) maps applying \(D_v\) in one slot.
Its range complement is \(Q=P_v^{\otimes l}\).
By independence \(Qw\ne0\), so \([U,w]\) has rank at least \(\operatorname{rk}U+j^{-l}\) by the direct power rank bound in [C2162](Yin_C_A2162_v1.md#bounding-the-coefficients-of-a-complex-linear-relation).
Put \(R=(I-p)^{\otimes l}\), and let \(a\) be the row count of \(D_v\).
Then
\[
           \operatorname{rk}(I-R)\le l a^{l-1}\mathrm t p.
\]
Choose the trace threshold so this is at most \(j^{-l}/4\).
The column \(w\) is the sum of \((I-Q)w,(I-R)Qw,RQw\).
The first is in the image module of \(U\), and the second costs at most the just estimated rank, with no commutation required between \(R\) and \(Q\).
If \(\delta=\|RQw\|_2\), the third has norm at most \(2j^{l/2}\delta\) after discarding rank at most \(j^{-l}/4\), by the squared norm estimate.
In particular \(\delta=0\) is impossible by rank.
Thus at least \(j^{-l}/2\) trace of positive singular values of \([U,w]\) lie below or at \(2j^{l/2}\delta\), by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).

The integral matrix \([U,w]\) has bounded size and term count and coefficient sum \(B^{O(1)}\).
Its group has a locally indicable subgroup of index at most \(j^l\).
By [C1271 (3)](Yin_C_A1271_v1.md#statement) and the norm bound, its negative logarithmic integral is \(O(\log B)\).
This forces \(\delta\ge B^{-c}\).
Expanding the alternating tensor gives \(\delta^2\) equal to \(l!\) times the determinant of the Gram matrix in (6).
Its eigenvalues are at most \(l\) by the column norms, proving the claim.

### Fixed equations and their outputs

In block row \(i\) of each \(D_v\), list all cosets \(xK\subset\Omega_v\) for which \(a_{vi}xK\) is shared with at least one other output block in (1), including those of other \(v\).
Let \(J_v\) insert the separate blocks \(xI_m\) in these rows.
The numbers of slots are bounded by the hypotheses.
For stacked column variables \(Y=\operatorname{col}_v Y_v\) over \(U_K\) consider the coefficient matrix \(C\) over \(\mathbb CK\) of the equations
\[
          \sum_v L_v J_v Y_v=0,\qquad P_v J_v Y_v=0\quad\text{for all }v.
                                                                    \tag{7}
\]
This notation means that \(CY=0\) is equivalent to (7), also with several columns.
The first equation is read on separate left \(K\)-cosets by the independence of finitely many cosets over \(U_K\).
For the others use the construction of [C2162](Yin_C_A2162_v1.md#the-finite-equations).
All labels used for a particular \(v\) are in the shared list, so
\(|H_v\cap xKx^{-1}|\le j\) for them and throughout their double cosets.

In detail, for \(W_v=P_v J_v Y_v\), write \(x=h_x g k_x\) on each separate double coset \(H_v g K\).
Each column of its contribution is a sum \(\sum_a P_v v_a g y_a\), where \(v_a\) is a coordinate vector times \(h_x\) and \(y_a\) is an entry multiplied on the left by \(k_x\).
With \(L_g=H_v\cap g K g^{-1}\), form
\[
          \sum_a\sum_{\ell\in L_g} P_v v_a\ell\otimes(g^{-1}\ell^{-1}g)y_a,
                                                                    \tag{8}
\]
summing over the full column list \(a\) and \(\ell\in L_g\) independently.
Resolve the first factors in a basis chosen among them.
The resulting second factors are the entries of the corresponding block \(C_{vg}Y_v\) of \(CY\).
The tensor formula in C2162 shows the equivalence in (7).
It uses no injectivity of \(D_v\), as in [C2164](Yin_C_A2164_v1.md#the-finite-intersection-case).
That same construction and [C2162 (5)](Yin_C_A2162_v1.md#bounding-the-coefficients-of-a-complex-linear-relation) give bounded degrees and heights \(B^{O(1)}\) for the finitely many scalar coordinates.
The integral realization in [C2162](Yin_C_A2162_v1.md#replacing-the-numbers-by-integral-matrices), with the singular case as in C2164, gives a matrix \(C_0\) of the asserted budgets satisfying
\[
                         b_C(t)\le b_{C_0}(B^c t).
\]
In particular the test matrices have no dependence on \(q,u,X,E\).

Here is the quantitative point needed for errors which need not have finite Hilbert norm.
For every \(Y_v\) over \(U_K\) and \(s>0\),
\[
            \sum_g N_{C_{vg}Y_v}(B^c s)\le c N_{W_v}(s).              \tag{9}
\]
First assume \(Y_v\) bounded.
The matrix \(W_v\) is then bounded with support in \(\Omega_v\).
The graph on this set inherits the coloring from \(\Omega_{vi}'\) by translating the first vertices by \(a_{vi}\).
The cuts in [C2159](Yin_C_A2159_v1.md#weights-at-all-thresholds) give projections \(p,f\) over \(H_v,K\), respectively, such that
\[
  \mathrm t p+\mathrm t f\le c N_{W_v}(s),\qquad
                   \|(I-p)W_v(I-f)\|\le c s.
\]
Use scale \(2s\) in (5) there.
These constants do not involve the number of columns.
If \(N_{W_v}(s)\) is at least a sufficiently small fixed positive constant, (9) holds by the bounded row counts.
Otherwise (6) applies to \(p\).

Test \((I-p)W_v(I-f)\) on any bounded column \(z\) over \(M_K\).
Its contributions on different double cosets are still orthogonal in the trace Hilbert space.
On one such coset formula (8) now has first factors multiplied by \(I-p\), with second factors multiplied on the right by \((I-f)z\) in matrix notation.
Each output coefficient is repeated \(|L_g|\) times in the tensor, once for each decomposition of its label.
Hence the squared norm of this tensor is at most \(|L_g|c^2s^2\|z\|_2^2\).
In the basis used to build \(C_{vg}\) the first factors become exactly (6).
Its Gram lower bound therefore gives
\[
                     \|C_{vg}Y_v(I-f)z\|_2\le B^c s\|z\|_2 .
\]
An empty basis requires no estimate.
Bounded columns are dense in the regular coefficient space, so the operator norm bound holds on the complement of \(f\), giving (9).
For unbounded \(Y_v\) first multiply on the right by its spectral projection through height \(R\).
The right side of (9) does not increase, and restoring \(Y_v\) changes each output by at most \(N_{Y_v}(R)\) in rank.
Let \(R\to\infty\).

### From a trial to small singular values

Fix one test in (2), and denote its deficit by \(a\).
Apply C2516 at threshold \((1+B)u\) to
\[
             F=A X=\sum_{v,i}a_{vi}D_{vi}Z_v .
\]
These summands belong to the prescribed measure closures by multiplication with finite sums on \(H_v\).
As \(\|A E\|\le Bu\), the count \(N_F((1+B)u)\) is at most \(N_{A(X+E)}(u)\le a\).
Undo the translations on the resulting summands and stack them for each \(v\).
With the signs of the changes chosen accordingly, this gives
\[
 \begin{split}
          D_v Z_v&=R_v+J_v Y_v,\qquad
                  \sum_v L_v J_v Y_v=0,\\
          \sum_v N_{R_v}(B^c u)&\le c a .
 \end{split}                                                         \tag{10}
\]
Indeed the total change on each shared coset vanishes, and stacking a bounded number of blocks costs only a bounded norm factor and the sum of the discarded ranks.
Now \(W_v=-P_v R_v\), so (9) gives \(N_{CY}(B^c u)\le c a\) by (10), increasing \(c\).
The first block of (7) contributes nothing.

Write \(M=[M_v]_v\), \(D=\operatorname{diag}_v D_v\), \(J=\operatorname{diag}_v J_v\), \(R=\operatorname{col}_v R_v\), \(Q_0=A^\dagger A\).
As \(A M=[L_v]_v D\), \(Q_0 M\) annihilates \(\ker D\).
Moreover for each column \(y\in\ker C\) over \(U_K\), \(D D^\dagger J y=J y\) by (7), so \(A M D^\dagger J y=0\) by its first equation.
The columns of \(Y-C^\dagger C Y\) are of this form.
Consequently in the affiliated ring
\[
              Q_0 X=Q_0 M D^\dagger ( R+J C^\dagger C Y).             \tag{11}
\]
Cut \(R,CY\) at \(B^c u\) as above and \(D^\dagger,C^\dagger\) at \(1/t\).
The total rank discarded in (11) is at most
\[
       c a+\sum_v b_{D_v}(t)+b_{C_0}(B^c t)
\]
by the reciprocal law and rank subadditivity, using the factorization \(D^\dagger [\,I,J\,]\operatorname{diag}(I,C^\dagger)\) so \(D^\dagger\) is cut just once.
The remaining norm is at most \(B^c u/t^2\) by the size and coefficient bounds, increasing \(c\) also to include \(Q_0 E\) of norm at most \(u\).
Let \(s=B^c u/t^2\) with this choice.
For \(V=Q_0(X+E)\) we have
\[
  \operatorname{rk} A-a\le N_{AV}(1)
                    \le N_A(1/s)+N_V(s).
\]
The second inequality follows by cutting the two factors separately at \(1/s,s\), leaving norm at most one.
The first uses \(A Q_0=A\).
This gives the second line of (3) after taking the infimum.
If there are no summands left in (1), the same proof uses \(V=Q_0 E\) alone.

For the other direction take \(X=0\) and use as \(E\) twice the relative inverse cut at \(u/2\) before doubling.
Its image under \(A\) is twice the projection for singular values of \(A^*\) at least \(2/u\).
The missed rank is at most \(b_A(2/u)\).
This proves (3) also at atoms.

### Integration and varying the supports

Set \(t=1/u\) and integrate (3) against \(du/u\) for \(u\ge2\).
The interval on the left gives one third of the negative logarithmic integral apart from a loss \(O(\log B)\), since the gap from \(1/(8 B^c)\) to one costs at most \(n\log(8B^c)\).
On the right the extra interval for \(C_0\) costs \(O(\log B)\) by its bounded sizes.
Apply C1271 (3) to each \(D_v\) and the norm bound to its positive logarithm.
This gives (4), with the same argument for \(C_0\) under the additional index hypothesis on \(K\).

Given \(A^\dagger=X+Y\), take the trial \(2X\) with \(E\) twice the cut of \(Y\) through \(u/2\).
The output differs from \(2AA^\dagger\) by rank at most \(N_Y(u/2)\).
Both endpoints of the window can lose at most this much, giving \(\Delta(u)\le 2N_Y(u/2)\).
For a measure limit use \(u>2\) and approximate \(2X\) in measure before applying \(A\).
With \(0<\epsilon<\min(1,u-2)\), the count of the additional error above \(\epsilon\) tends to zero.
Use the tighter window \((1+\epsilon,u-\epsilon]\) for the limit output, which still contains 2.
Taking the infimum proves the same estimate, enough for the asserted integral by layer integration.

In the abelian case, for any of the integral test matrices the smallest positive singular value almost everywhere dominates that of a square minor of full generic rank, by compression.
At rank zero there is nothing to bound.
Such a minor has a nonzero integral Laurent determinant with bounded term count, and its matrix norm is bounded by \(B^c\).
The torus can be taken on the finitely generated support subgroup.
By [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies), after normalizing the largest coefficient which has modulus at least one, the zero set is null.
In any fiber where the smallest singular value of the minor is at most \(s\), its determinant has modulus at most \(B^c s\) by multiplying the singular values and increasing \(c\).
Thus
\[
                    \sum_v b_{D_v}(t)+b_{C_0}(B^c t)
                               \le c'(B^{c'}t)^\beta
\]
for a fixed \(\beta>0\), enlarging \(c'\) to cover the norm factors in the determinant and the trivial large levels.
Taking \(t=B^{-c'}/u\) yields (5), uniformly before choosing the abelian data.
The left side can only decrease if \(B\) is replaced by a common upper bound there.
Thus one can take the infimum over these data in (5) and integrate directly.

The term with \(\Delta\) is necessary in this argument.
The choice \(X=0\) always allows the truncated relative inverse, so the existence of tests whose deficits merely tend to zero provides no integrability estimate.
The outstanding question is how much additional singular mass the structured columns can cover at large levels.

## Current assessment

[Selected decision](#decision-reviewed-interval-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Interval deficit over arbitrary finite column counts, fixed integral subgroup tests, estimates (3)–(5), varying abelian data and the inverse with a logarithmically integrable error. |
| argument | [Argument](#argument) | Width independence, the Gram matrix after a left cut, estimates of the coefficient equations including unbounded inputs, reconstruction, endpoint counts and integration. |
| dependency | [C2516](Yin_C_A2516_v1.md#decision-reviewed-threshold-splitting) | Threshold-dependent separation at fixed row count, with the column dependence removed here. |
| dependency | [C2164](Yin_C_A2164_v1.md#decision-reviewed-relative-inverses) | Alternating tensor Gram argument, equations at arbitrary rank and the singular version of the integral realization. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Rank gap on direct powers, algebraic coordinates (5), equations (7) and integral realization. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Two-sided cuts on a bounded supported input from (5). |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Bound (3) on integral matrices over groups with a locally indicable subgroup of bounded index. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank truncation comparisons and the reciprocal law on the two supports. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound (4) independent of the exponents. |

### Decision reviewed-interval-test

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:49 |
| status | proved |
| reason | Only the row count enters the separation argument. Even after a small left cut the alternating tensor retains a fixed rank increment, so the coefficient sum affects the test thresholds by a polynomial factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Interval deficit over arbitrary finite column counts, fixed integral subgroup tests, estimates (3)–(5), varying abelian data and the inverse with a logarithmically integrable error. |
| argument | [Argument](#argument) | Width independence, the Gram matrix after a left cut, estimates of the coefficient equations including unbounded inputs, reconstruction, endpoint counts and integration. |
| dependency | [C2516](Yin_C_A2516_v1.md#decision-reviewed-threshold-splitting) | Threshold-dependent separation at fixed row count, with the column dependence removed here. |
| dependency | [C2164](Yin_C_A2164_v1.md#decision-reviewed-relative-inverses) | Alternating tensor Gram argument, equations at arbitrary rank and the singular version of the integral realization. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Rank gap on direct powers, algebraic coordinates (5), equations (7) and integral realization. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Two-sided cuts on a bounded supported input from (5). |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Bound (3) on integral matrices over groups with a locally indicable subgroup of bounded index. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank truncation comparisons and the reciprocal law on the two supports. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound (4) independent of the exponents. |
| review | [R2490](../audits/reviews/Yin_R_A2490_v1.md#finding) | Independent review through (11), including uniformity in the number of columns, arbitrary rank, the error in measure and the variation of the abelian subgroups. |
