---
author: Yin
---
# A dimension bound for intersections with many distinct translates

For two finite-dimensional complex spaces of affiliated columns, take intersections after right translation by pairwise trace-orthogonal unitaries.
The sum of their dimensions is at most the product of the original dimensions if each nonzero column in an intersection has rank one.
There is a corresponding bound with the actual lower ranks as weights.
The module version uses a complex division ring closed under the involution or more general discrete-rank regular coefficients, with translations normalizing the coefficients and orthogonal over the coefficient algebra.

I obtained the argument on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [block balancing](Yin_C_A1570_v1.md#statement) with the trace comparison of [C1569](Yin_C_A1569_v1.md#an-intersection-after-translation).
The count of shifts on an ordered group suggested by a delegated researcher led to the question without an order and with multiplicities.

## Statement

Let \(M\subseteq A\) be finite von Neumann algebras with the same unit, with a faithful normal tracial state \(\tau\) on \(A\).
Use the summed trace \(\mathrm t\) and range dimension \(r\).
Work in the affiliated algebra \(L^0(A)\).
Let \(E\subseteq L^0(M)\) be a unital complex star-regular subalgebra with matrix ranks in \(d^{-1}\mathbb Z\) for some positive integer \(d\).
Use the corresponding trace dimension \(\dim_E\) on finitely generated right \(E\)-modules, so that \(e E^n\) for a projection \(e\in M_n(E)\) has dimension \(\mathrm t(e)\).

Suppose the unitaries \(u_i\in A\) normalize \(M\) and \(E\), and
\[
           \tau(a u_i b u_j^*)=0
                       \qquad(a,b\in M,\ i\ne j).
\]
Take finitely generated right \(E\)-submodules \(X,Y\subseteq L^0(A)^k\) of columns.
For each \(i\) take any right \(E\)-module
\[
               Z_i\subseteq X\cap (Y u_i^*).
\]
Let \(\delta_i\ge0\) be a lower bound for \(r(z)\) on nonzero columns \(z\in Z_i\).
Then
\[
                \boxed{\displaystyle
                  \sum_i \delta_i\dim_E Z_i
                             \ \le\ \dim_E X\ \dim_E Y .}          \tag{1}
\]
Arbitrary index sets are allowed, taking the supremum of finite subsums.

In particular let \(G\) be any discrete group and take finite-dimensional complex subspaces of \(\mathbb C[G]^k\).
If all nonzero columns in the translated intersections have rank one, then
\[
        \sum_{g\in G}\dim_{\mathbb C}(X\cap Yg)
                    \ \le\ \dim_{\mathbb C}X\ \dim_{\mathbb C}Y.    \tag{2}
\]
This holds in particular if all complex matrices over \(G\) have integer regular rank.
Violation of (2) forces a nonzero scalar element of the group algebra of rank strictly below one.
The bound is attained in the scalar case for spaces spanned by finite subsets of the infinite cyclic group.
For a group admitting a left Følner net, (2) for every scalar pair is equivalent to absence of nonzero zero divisors in \(\mathbb C[G]\).

## Argument

### Submodules and coordinates

Every right submodule of \(E^n\) is the range of a projection over \(E\).
Indeed the ranges of finite lists of columns are projection ranges by matrix regularity with proper involution, and a maximal dimension is attained among those lists by the rank grid.
Adjoining one more column cannot enlarge that projection range since rank is faithful.
Equivalently one can form each finite projection by adding one column at a time, projecting the new column orthogonally to the previous range and using the relative inverse of its squared length in \(E\).
The resulting projection and its algebraic image agree with the column range over \(E\), by the formula for the projection onto that single orthogonal column.
Consequently any image of \(E^n\) is represented by the complement of the kernel projection.
The dimension is independent of this presentation because mutually inverse module isomorphisms between projection ranges are given by matrices over \(E\) with the two products equal to the respective projections.
These observations also show that submodules of such images are finitely generated.

Consider a finite family with \(Z_i\ne0,\ \delta_i>0\).
Use coordinate presentations \(X=x e_X E^m\) and \(Y=y e_Y E^n\), with matrices of affiliated columns acting injectively on the indicated coefficient modules.
Choose analogous presentations \(Z_i=z_i E^{n_i}\), where \(z_i=z_i e_i\) acts injectively on \(e_i E^{n_i}\).
Write
\[
             z_i=x A_i=y B_i (u_i^* I_{n_i})
                \quad\text{with } A_i=e_X A_i e_i,\quad
                       B_i=e_Y B_i
\]
using matrices over \(E\).
The last expression follows by taking coordinates of the columns of \(z_i u_i\) in \(Y\).
Put \(P\) and \(Q\) equal to the respective range projections of the stacks of \(A_i^*, B_i^*\).
They are over \(E\) and have trace at most \(\dim_E X,\dim_E Y\), respectively.
Let \(D\) have blocks \(u_i I_{n_i}\).
The stack of \(z_i^*\) has image projection \(K\le P\wedge DQD^*\).

### Selecting and balancing blocks

Among nonzero \(f=\bigoplus f_i\) with \(f_i\le e_i\) projections over \(E\), maximize
\[
                     L=\frac{\sum_i\delta_i\mathrm t(f_i)}{r(fP)}.
\]
Only finitely many values are possible by the rank grid.
The denominator is positive since \(f_i\ne0\) implies \(z_i f_i\ne0\).
Indeed the range projection of \(f K\) has trace at least \(\delta_*=\max_{i:f_i\ne0}\delta_i\), using one nonzero column of \(z_i f_i\) at each such \(i\) and taking adjoints.
Write \(P'=[fP]\), where brackets denote the image projection.
Delete zero blocks.
For \(c_i=\delta_i/L\) maximality gives
\[
          \sum_i c_i\mathrm t(f_i)=\mathrm t(P'),\qquad
          \sum_i c_i\mathrm t(g_i)\le r(g P')
                    \quad(g=\bigoplus_i g_i,\ g_i\le f_i
                              \text{ projections over }E).        \tag{3}
\]
Here \(r(g P')=r(gP)\).
In particular \(c_i\le1\) by using a single whole block.

Apply [C1570](Yin_C_A1570_v1.md#statement) on the corners \(f_i\) to obtain positive invertibles \(W=\bigoplus_i W_i\) there with the diagonal blocks of \([W P']\) tending to \(c_i f_i\) in trace \(L^2\).
We detail the corner modification because these projections may have different traces.
In (3) of C1570 use \(J_i f_i\) and restrict each input copy to \(f_i\).
For a projection in the ambient input, the complement of the sum of those copies contributes a fixed kernel.
The kernel test of C883 applies on the full input, and when its maximizing projection is over \(E\) so is the image of that projection on the sum of the copies.
The coefficient images depend only on this latter image.
The trace of the original projection exceeds that of the image by at most the trace of the fixed kernel.
On the copies, the proof by spanning the coordinate images uses precisely (3) above.
Hence the restricted test is injective.
In the volume comparison of C1570 use the sum \(\sum_i m_i\mathrm t(f_i)\) as the target dimension \(b\), using inverses and logarithms in the corresponding corners.
The intertwining identity still holds since the free generators commute with the \(f_i\).
The same derivative with increments \(c_i f_i-[W P']_{ii}\) gives the asserted convergence.

### Trace comparison

Put \(R=[W P']\) and \(V=[(D^* W f D) Q]\), viewing \(W f\) as zero on the complementary blocks.
The range of \(W f K\) lies in both \(R\) and \(D V D^*\), with trace at least \(\delta_*\).
Since \(V\) has entries in \(M\), the off-diagonal blocks do not contribute to the trace comparison.
As in C1569 we get
\[
           \delta_*\le\mathrm t(R D V D^*)
              =\sum_i \mathrm t(R_{ii}u_i V_{ii}u_i^*)
              \le \frac{\delta_*}{L}\,\mathrm t(Q)+o(1).
\]
Here the index on a diagonal entry denotes a whole block.
Thus \(L\le\mathrm t(Q)\).
Taking all \(f_i=e_i\) in the comparison defining \(L\) gives (1).

### Group algebras

Use \(E=M=\mathbb C\), \(A=\mathcal N(G)\) and \(u_g=g^{-1}\).
This gives (2) under the stated rank assumption.
For finite support spaces only finitely many translates can meet, by taking differences of the two finite supports.
If a column of rank below one is nonzero, any of its nonzero entries has rank below one.
For bases of distinct group elements in the infinite cyclic group the sum counts all ordered pairs of basis elements exactly once.

For the last equivalence suppose first that \(xy=0\) with both factors nonzero in \(\mathbb C[G]\).
Put \(F=\operatorname{supp}y\), \(Y=\mathbb C x\) and \(X=\operatorname{span}_{\mathbb C}\{xg:g\in F\}\).
The sum in (2) is at least \(|F|\) while \(\dim X<|F|\).
For the converse we include the compression argument for the analytic zero divisor implication of [Elek, Theorem 1](../audits/literature/Ele03/Yin_U001.md#the-theorems-actual-hypotheses), stated there for finitely generated amenable groups.
In a domain, left multiplication by any nonzero \(x\) on the space with basis a finite set \(F\) gives \(|F|\) independent vectors supported on \((\operatorname{supp}x)F\).
The range projection of left convolution by \(x\), compressed to that support, therefore has trace at least \(|F|\).
Its diagonal entries are \(r(x)\), so a left Følner net gives \(r(x)=1\).
This proves (2) in the asserted case.

## Current assessment

[Selected decision](#decision-reviewed-translated-intersections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:06 |
| status | open |
| reason | The extension to module intersections and the use of corner tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted intersections with multiplicities, the group algebra estimate, sharpness and the Følner equivalence. |
| argument | [Argument](#argument) | Module presentations, balancing in corners, trace comparison and the domain test. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Full input projection and discrete ring restriction for the free unitary test. |
| dependency | [C1569](Yin_C_A1569_v1.md#decision-initial) | Trace comparison for the common image. |
| dependency | [C1570](Yin_C_A1570_v1.md#decision-initial) | Block balancing, with the corner modifications in this proof. |

### Decision reviewed-translated-intersections

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:18 |
| status | proved |
| reason | I accept the weighted bound with multiplicities, including the corner restriction. The summary now specifies the orthogonality and coefficient hypotheses, with attribution of the amenable implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted intersections with multiplicities, the group algebra estimate, sharpness and the Følner equivalence. |
| argument | [Argument](#argument) | Module presentations, balancing in corners, trace comparison and the domain test. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Full input projection and discrete ring restriction for the free unitary test. |
| dependency | [C1569](Yin_C_A1569_v1.md#decision-reviewed-common-coordinates) | Trace comparison for the common image. |
| dependency | [C1570](Yin_C_A1570_v1.md#decision-reviewed-block-balancing) | Block balancing, with the corner modifications in this proof. |
| review | [R1531](../audits/reviews/Yin_R_A1531_v1.md#finding) | Independent check of the module presentations, corner tests, trace comparison and group consequences. |
