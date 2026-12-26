---
author: Yin
---

# Completing every one-column deletion and recovering the divergent part of an inverse from any two directions

A smallest failure measured by the number of group translations gives two square matrices on one list of occurrences.
In **both** matrices every column can be replaced by **any** nonzero constant column over the coefficient field to obtain a unit.
For a first failure of logarithmic control the resulting inverses have bounded positive logarithmic integral.
The entire divergent part of the original inverse then factors through a scalar read in arbitrary directions on both sides.
The left and right multipliers can omit independently chosen occurrences.

I obtained the result on 26 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I use the column form of [C167 v2](Yin_C_A0167_v2.md#statement), the reduction in [C266 v1](Yin_C_A0266_v1.md#reducing-a-support-component-to-a-list-of-rank-one-coefficients) and the tail comparisons in [C1312](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
The choice of minimum differs from C1312 and from the [sparse minimum in C1917](Yin_C_A1917_v1.md#statement).
It permits arbitrary changes of the constant equations at no cost in the list length.

## Statement

Use a torsion-free discrete group \(G\), left convolution, its affiliated algebra \(U_G\) and its group trace summed on matrix diagonals, denoted by \(\mathrm t\).
Write
\[
  N_T(s)=\mathrm t\mathbf1_{(e^s,\infty)}(|T|),\qquad
  J(T)=\int_0^\infty N_T(s)\,ds,\qquad
  L(T,T')=\int_0^\infty |N_T(s)-N_{T'}(s)|\,ds.
\]
Use these definitions for rectangular affiliated matrices, writing \(T^\dagger\) for the inverse between the supports extended by zero.
For bounded \(T\), \(J(T^\dagger)\) is exactly the negative logarithmic integral off zero.
A controlled matrix has finite \(J\), with a common bound in a sequence assertion.
A controlled unit is invertible over \(U_G\) with both it and its inverse controlled.
We allow a finite initial segment to be discarded for each fixed test in a sequence assertion.

### The minimum

Take a list of \(d\) elements \(g_1,\dots,g_d\) of \(G\), allowing repetition, and put
\[
      D=\operatorname{diag}(g_i),\quad
      V=\binom{I}{D},\quad W=\binom{-D^*}{I},\quad X=M V ,
\]
where \(M\) is any constant \(m\)-by-\(2d\) matrix over the specified field \(F\).
Minimize \(d\) in one of the following problems, provided there is a failure.

* Use \(F=\mathbb C\) or \(\mathbb Q\) and test nonintegral rank alone, on a fixed group or throughout a class of torsion-free groups.
* Use \(F=\mathbb Q\) and test the union of nonintegral rank and \(J(X^\dagger)=\infty\), on a fixed group or throughout such a class.
* Use \(F=\mathbb Q\) and test the union of nonintegral rank and failure of a common bound for \(J(X^\dagger)\) for fixed \(M\), allowing all lists in the chosen group or class.

At that length use a nonintegral rank example if there is one.
Call this the rank case.
Otherwise in a logarithmic problem use the divergent example, or a sequence for one fixed \(M\) along which \(J(X^\dagger)\to\infty\).
Call these the loss cases.
Remove dependent scalar rows of \(M\) first.

Every matrix failure of the corresponding type gives a failure in these tests.
In particular for the loss problems we minimize over the union, with no assertion that a fractional rank at shorter length would itself have infinite loss at that length.
The rank-only problem with \(F=\mathbb C\) covers A0001 on the original group.
The loss tests use rational coefficients, equivalent to integral coefficients for individual finiteness and for bounds at fixed sizes and coefficient sum.

### Two constant spaces

Then \(m=d\ge2\).
In the rank case \(d-1<\operatorname{rk}X<d\), and in the loss cases \(X\) is an affiliated unit.
Take any constant \(d\)-by-\(2d\) matrix \(N\) over \(F\) whose adjoint columns form a basis for \(\ker M\).
Put \(Y=N W\).
It has the same rank as \(X\) and in the loss cases \(J(Y^{-1})\) diverges as well.

For \(Z=X,Y\) write \(Z_j(c)\) for replacement of column \(j\) by \(0\ne c\in F^d\).
Then
\[
             \boxed{\quad Z_j(c)\text{ is an affiliated unit.}\quad}       \tag{1}
\]
It is a controlled unit in the loss cases.
The bounds and eventual conclusions can depend on \(c\), the two constant matrices and the fixed list length.
There is no uniformity over unbounded rational heights.

For either \(M\) or \(N\), group its constant columns into pairs in positions \(i,d+i\).
The \(2|I|\) columns from any nonempty proper subset \(I\) of the pairs span dimension at least \(|I|+1\).
In particular each pair spans a plane.
On the lines through the constant columns, put one edge for each pair between its two lines.
Each of the two graphs is a forest, including exclusion of parallel edges.

For the rank case these further maps are injective on the indicated Hilbert spaces, for every \(b,z\in F^{2d}\) with \(Mb\ne0,\ Nz\ne0\).
\[
           (Mb)^*:\ker X^*\longrightarrow\ell^2(G),\qquad
           z^*V:\ker X\longrightarrow\ell^2(G).                         \tag{2}
\]
Both domains have trace dimension \(d-\operatorname{rk} X\).
All scalar directions in (2) refer to the displayed coefficient field.

### Independent choices on the two sides

In the loss cases let
\[
        T=VX^{-1}M,\qquad t=z^*T b,\qquad Mb\ne0,\quad Nz\ne0
                     \quad (b,z\in\mathbb Q^{2d}).
\]
For **every** \(i,j\) there is a column \(\ell_i\) over the affiliated algebra of \(\langle g_h:h\ne i\rangle\) and a row \(r_j\) over that of \(\langle g_h:h\ne j\rangle\) such that
\[
             T=\ell_i\,t\, r_j+Z_{ij},\qquad
             z^*\ell_i=r_j b=1,\qquad
             L(t,X^{-1})\le C_{b,z}.                                  \tag{3}
\]
Here \(\ell_i,r_j,Z_{ij}\) are controlled.
The column depends on \(z,i\) and the row on \(b,j\), once \(M,N\) and the labeled pencil are given.
For every fixed \(b',z'\in\mathbb Q^{2d}\) with \(Mb'\ne0,\ Nz'\ne0\), both \(r_j b'\) and \(z'^*\ell_i\) are controlled units.
For \(Mb'=0\) or \(Nz'=0\) the corresponding factor vanishes.
In particular taking \(z=e_i\) gives \(t=(X^{-1}Mb)_i\), an affiliated unit with controlled inverse.
For arbitrary \(z\) we assert the large tail comparison without requiring \(t\) to be a unit.

There is also a simultaneous assertion on the two low spectral spaces.
Fix finitely many of the tests in (2) and \(0<\epsilon<1\).
For \(s\) sufficiently large take the spectral spaces of \(|X|\) and \(|X^*|\) on \((0,e^{-s}]\).
One can restrict them to closed invariant subspaces, losing a sum of trace dimensions with bounded integral in \(ds\), so that on their respective restricted spaces **all** the tests bound the output norm below by \(e^{-\epsilon s}\) times the input norm.
Here invariance is under right translations.
The bound for this integral is uniform in the sequence case at fixed tests.

## Argument

### Length and the complementary list

Use [C1312 (4)–(5)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
In particular sums, products and adjoints of controlled matrices are controlled.
If \(A=B T C+E\) with \(B,C,E\) controlled, then
\[
            \int_0^\infty(N_A(s)-N_T(s))_+\,ds
                 \le J(B)+J(C)+J(E)+C_0                                  \tag{4}
\]
with \(C_0\) depending only on the sizes.
Two such representations in opposite directions bound \(L(A,T)\) even when both positive integrals are infinite.

Elementary bounded invertible row and column operations with bounded inverses change the positive singular thresholds by at most fixed factors as in [C1910](Yin_C_A1910_v1.md#elementary-changes-of-the-matrix).
Thus their cost in \(J\) of the relative inverse is bounded at fixed sizes and bounds on the operations and inverses.
Adding or removing zero blocks or scalar identity summands preserves this control.

Write a given group-ring matrix as \(A_0+P D Q\), using one occurrence for each nonconstant term, where \(A_0,P,Q\) are constant over \(F\).
One can instead use one occurrence per rank in each nonconstant coefficient by rank factorization.
Use the block matrix
\[
                     \begin{pmatrix}A_0&P D\\-Q&I\end{pmatrix}.
\]
Eliminating \(I\) gives the original matrix with an identity summand.
Alternatively reduce the first block of columns, which is constant, to an identity and zeros.
Subtract multiples of the pivots to clear their rows in the remaining columns.
The surviving columns are constant linear images of \(\binom{PD}{I}\), of the prescribed form.
The resulting rank shifts are integers.
All operations and inverses have bounded norms for any fixed coefficient pattern.
At fixed size and bounded integral coefficient sum there are only finitely many patterns upon using one formal letter per occurrence.
Conversely rational pencils with a fixed constant matrix can be cleared with a fixed common denominator, at bounded cost for the logarithmic tests.
This proves the reduction, including rectangular tests since zero padding to a square does not affect the positive law.
It also shows that constant replacements of individual columns can be treated by eliminating them at no cost in the number of remaining occurrences.

Lengths zero and one do not fail.
Indeed a single column has entries \(a+b g\).
A nonzero such entry at \(g=1\) is a fixed scalar.
For \(g\ne1\) its law is given by the unit circle with uniform measure, by Fourier expansion on the infinite cyclic subgroup and decomposition over right cosets.
An isolated zero of a nonconstant affine function on that circle is simple, giving a finite integral of the negative logarithm by comparison with the integral of \(-\log t\) near zero.
Thus any nonzero entry is an affiliated unit with controlled inverse and bounds the singular values of the column below in decreasing order.
All coefficients here are fixed in the uniform test.

Every sublist of fewer than \(d\) columns has integral rank, including all its prefixes.
Successive increments are at most one by the dimension formula.
Whenever the increment is zero, the closed image is unchanged by inclusion and faithfulness.
Thus one can retain a full column rank sublist spanning the same closed image.
If \(X\) has noninteger rank \(p+\theta\), \(0<\theta<1\), the first \(d-1\) columns have rank \(p\).
Retaining \(p\) of them and appending the last column proves \(p=d-1\) by minimality.
In the loss cases an integral rank \(p<d\) would give \(p\) columns with the same closed image.
Their output Gram matrix is bounded above by \(XX^*\), with the same support.
The ordered positive singular values of \(X\) are therefore at least those of this sublist, by intersection of the upper and lower spectral spaces and comparison of traces.
This bounds the loss by that of a shorter list.
There are only finitely many sublists, so such ranks occur at most finitely often on a sequence of diverging loss.
In both cases \(m\ge d\).

Take \(M\) with independent constant rows as permitted above, and temporarily take \(N\) with \(2d-m\) rows spanning the complementary row space.
The matrix with block rows \(M,W^*\) gives two calculations, using \(V^*W=0\) and \(V^*V=W^*W=2I\).
\[
 \binom M{W^*}[V\ W]=
     \begin{pmatrix}X&MW\\0&2I\end{pmatrix},\qquad
 \binom MN[M^*\ W]=
     \begin{pmatrix}MM^*&MW\\0&Y\end{pmatrix}.                        \tag{5}
\]
The two matrices being changed are adjoints.
The changing matrices have bounded inverses, and both off-diagonal blocks can be cleared at bounded cost using the indicated invertible diagonal blocks.
Consequently
\[
           d+\operatorname{rk}X=m+\operatorname{rk}Y,\qquad
           J(X^\dagger)\text{ and }J(Y^\dagger)
                 \text{ are bounded each by the other plus a constant}.
\]
Here \(Y\) has the prescribed column form using inverse labels with the two coefficient columns exchanged and one negated.
It therefore requires \(2d-m\ge d\) as well.
This gives \(m=d\), the rank equality and the two assertions on divergence.

### Completion by any nonzero constant

Write \(Z=X\) or \(Y\).
Its \(d-1\) columns off position \(j\) have full column rank.
Adjoining \(c\) gives a matrix of integral rank by the constant pivot reduction.
In the loss cases \(J(Z_j(c)^\dagger)\) is bounded by the same reduction, for each fixed nonzero \(c\).

Suppose first \(Z\) has rank \(d-\theta\), \(0<\theta<1\).
If \(Z_j(c)\) has rank \(d-1\), the scalar column \(c\) belongs to the closed module generated by the other columns.
The quotient of the output by \(F c\), implemented by a constant map of rank \(d-1\) with that kernel and extended to the Hilbert spaces, reduces the rank of \(Z\) by exactly one.
Indeed its kernel on the closed image is precisely the entire module on that line, of trace one.
This gives a fractional pencil with \(d-1\) rows on the same list, impossible by the first size bound.
Thus (1) holds.

In the loss cases \(Z\) is invertible.
If \(Z_j(c)\) has rank \(d-1\), then \(Z^{-1}c\) has zero entry at \(j\) and its other entries are the relative inverse of the shorter column list applied to \(c\).
These assertions hold in the affiliated algebra since equality of closed ranges gives equality of the corresponding range modules there.
Thus \(Z^{-1}c\) is controlled.
Choose \(l\) where \(Z^{-1}c\) is nonzero.
The matrix \(Z_l(c)\) has rank \(d\), since rank \(d-1\) would force that entry to be zero.
Put \(E_l=e_l e_l^*\).
Then
\[
  Z^{-1}=(I-E_l) Z_l(c)^{-1}
                  +(Z^{-1}c)\,e_l^* Z_l(c)^{-1}.                    \tag{6}
\]
Indeed multiplying on the left by \(Z\) restores \(Z_l(c)Z_l(c)^{-1}\).
This bounds \(J(Z^{-1})\) by (4).
The bound is uniform over the finitely many choices of \(j,l\) at fixed \(c\), proving (1) with its sequence quantifier.

Every proper subset of the columns of \(Z\) has full column rank by extension to \(d-1\) columns.
If the coefficient span for \(I\) had dimension exactly \(|I|\), the columns indexed by \(I\) would generate its entire Hilbert module by equality of the dimensions.
A nonzero constant in that span could then replace a column outside \(I\) only at a loss of rank.
This contradicts (1).
Smaller span is impossible already by full column rank.
These constant tests can be fixed in advance from the two coefficient matrices.

For (2), a vector in \(\ker X^*\) killed by \((Mb)^*\) is killed by \(X_j(Mb)^*\) and hence vanishes.
If \(Xv=0\) then \(Vv=N^*u\) for a unique vector \(u\) since \(MVv=0\) and \(N^*\) is an isomorphism onto the constant kernel.
We have \(Y^*u=W^*Vv=0\).
Thus \(z^*Vv=0\) gives \((Nz)^*u=0\), forcing \(u=0\) by the same reasoning for \(Y\), hence \(v=0\).

### The two factorizations

For either \(Z\) in the loss cases fix \(c\) and use (6) at any index \(j\).
The row \(f_j^c=e_j^*Z_j(c)^{-1}\) is controlled and \(f_j^c c=1\).
It uses only the other labels, since the inverse of an affiliated unit over their subgroup is its inverse over the full group.
This follows by spectral calculus on right cosets.
For \(c'\ne0\) in \(F^d\), \(f_j^c c'\) is a controlled unit with inverse \(f_j^{c'} c\).
Indeed \(f_j^c\) annihilates all other columns, so multiplying it by \(Z_j(c')\) and then by the inverse gives \(f_j^c=(f_j^c c') f_j^{c'}\).
Exchange the two constants for the reverse identity.
The same multiplication by \(Z\) gives
\[
             ((Z^{-1}c)_j)^{-1}= f_j^c Z e_j.                       \tag{7}
\]
For example \(Z_j(c)^{-1}Z\) is the identity with column \(j\) replaced.
Its inverse has diagonal entry \(j\) equal to the inverse of the scalar pivot there, as is also seen directly from both matrix products.

Use \(r_j=f_j^{Mb}M\) for \(Z=X\) and \(\ell_i=(f_i^{Nz}N)^*\) for \(Z=Y\).
Their values on the asserted directions have the required properties.
Equation (6) on \(X\) now gives
\[
                T=T b\, r_j+E,\qquad J(E)\le C .                     \tag{8}
\]
On the complementary side we have
\[
                      I-T^*=W Y^{-1}N .                              \tag{9}
\]
Both sides vanish on \(M^*\) and act as the identity on \(W\) since \(V^*W=0\) and \(NW=Y\).
The block columns \([M^*\ W]\) form an affiliated unit by (5), which proves the equality.
Apply (6) on \(Y\) to (9) and take adjoints.
This gives \(I-T=\ell_i z^*(I-T)+E'\) with controlled \(E'\), so
\[
                     T=\ell_i z^*T+E'',\qquad J(E'')\le C .           \tag{10}
\]
Putting (10) into (8) proves the factorization (3).
The expression \(t=z^*VX^{-1}Mb\) gives one direction of (4).
Since
\[
                    X^{-1}=\tfrac12 V^*T M^*(MM^*)^{-1},
\]
the factorization gives the reverse direction, proving the bound on \(L\).
Equations (7) and the independence of each pair give the coordinate assertion.

### Why there are no cycles of coefficient lines

Use either of the two paired pencils.
A proper subset cannot form a cycle since the dimension of its coefficient span on a simple cycle is at most the number of edges.
Suppose there is a cycle using all \(d\) pairs.
Its \(d\) vertices give a basis of \(F^d\), by the full row rank of the constant matrix.
Put the basis in cyclic order and multiply each column on the right by a nonzero constant times a group element.
The columns then read \(e_i-e_{i+1}u_i\) cyclically with \(u_i\) a group element times a fixed nonzero constant.
This also covers the two-edge cycle.
Using coordinate one as the starting vertex and eliminating coordinates two through \(d\) by their identity pivots leaves \(1-u_d\cdots u_1\).
The elementary changes and their inverses are bounded at these fixed coefficients.
By the length-one argument this scalar has integral rank and controlled relative inverse, including when it vanishes.
Both failures are impossible.

### Simultaneous restrictions on the low spaces

For the left test put \(c=Mb\).
The stack of \(X^*,c^*\) has a controlled left inverse since one can select the rows of \(X_j(c)^*\) and invert that matrix.
For the right test multiply (10) on the right by \(M^*(MM^*)^{-1}X\).
This gives
\[
           V=\ell_i z^*V+E'' M^*(MM^*)^{-1}X.
\]
Multiplication by \(V^*/2\) now gives a controlled left inverse of the stack of \(X,z^*V\).

Thus for each side, writing \(A=X^*\) or \(X\) respectively and \(H\) for a test row, we have
\[
                       I=C A+B H
\]
with \(C,B\) controlled.
Inside the low space of \(|A|\) impose on \(A v,H v\) membership in the spectral spaces of \(|C|,|B|\) through \(e^{\epsilon s/2}\).
These are closed subspace constraints since \(A,H\) are bounded.
They cost in dimension at most \(N_C(\epsilon s/2)+N_B(\epsilon s/2)\) by polar decomposition after projection onto the two high spaces.
The integral of this bound is \(2(J(C)+J(B))/\epsilon\).
On the resulting space,
\[
              \|v\|\le e^{\epsilon s/2}
                           \big(e^{-s}\|v\|+\|H v\|\big).
\]
Indeed on this common domain the bounded restrictions realize the affiliated identity.
Thus \(\|Hv\|\ge(e^{-\epsilon s/2}-e^{-s})\|v\|\), which suffices for all large \(s\).
Intersect the constraints for the finitely many tests and sum the losses.
All dimensions are measurable since the projections are obtained from spectral projections and kernels of bounded strongly measurable matrices.
For example one may restrict to the countable subgroup generated by the labels, use strong limits of continuous functions of bounded positive matrices for the kernel projections, and then decompose over right cosets.

The estimate retains the divergent part on both sides in arbitrary fixed directions.
It does not control that common part or supply a simultaneous estimate over rational tests of growing height.

## Current assessment

[Selected decision](#decision-reviewed-completions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:37 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three choices of minimum, simultaneous completions of the two matrices, (1)–(3), both forests and the bounds on the restricted low spaces. |
| argument | [Argument](#argument) | Reduction and duality, rank and logarithmic alternatives, deletion, two independent factorizations with subgroup restrictions and the integrated low-space estimates. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | The directed comparison in (4)–(5) for arbitrary affiliated matrices, including in the case of two infinite positive logarithmic integrals. |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | Only the singular threshold comparison for bounded invertible elementary changes, on the subgroup generated by the labels. |

### Decision reviewed-completions

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:43 |
| status | proved |
| reason | I accept the joint reduction and both types of necessary conditions. The two deletion choices in (3) are independent. In the loss cases each prescribed finite set of rational directions can be used after discarding a bounded integrated dimension, with no bound uniform in their heights. The common divergent part remains uncontrolled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three choices of minimum, simultaneous completions of the two matrices, (1)–(3), both forests and the bounds on the restricted low spaces. |
| argument | [Argument](#argument) | Reduction and duality, rank and logarithmic alternatives, deletion, two independent factorizations with subgroup restrictions and the integrated low-space estimates. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | The directed comparison in (4)–(5) for arbitrary affiliated matrices, including in the case of two infinite positive logarithmic integrals. |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | Only the singular threshold comparison for bounded invertible elementary changes, on the subgroup generated by the labels. |
| review | [R1885](../audits/reviews/Yin_R_A1885_v1.md#finding) | Independent review of the minimum, both complementary pencils and all conclusions including the stated sequence quantifiers. |
