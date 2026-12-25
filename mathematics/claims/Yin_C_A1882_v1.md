---
author: Yin
---

# Determinant corrections for quotients of signed incidence matrices

For two signed partial permutations with paths and cycles, the difference of the two inverse binomials has a nonnegative omitted logarithm when both binomials are injective with full logarithm zero.
The result holds for every discrete group.
It follows from a more general statement about dividing a matrix with at most two signed terms per row by another such matrix.
One can also divide on the left when the corresponding column bounds hold.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1881](Yin_C_A1881_v1.md#statement) for the two kernel corrections, extending [C1873](Yin_C_A1873_v1.md#statement) to endpoints and finite stabilizers.

## Statement

Let \(\Gamma\) be a discrete group.
Count signed terms \(\pm g\) with multiplicity in integral group-ring matrices, allowing terms that cancel.
Use the summed regular trace \(\mathrm t\), \(\nu\) for kernel dimension, \(\mathcal P\) for the logarithmic integral omitting zero, and \(\ell\) for the integral including the kernel.
Take products and inverses in the affiliated algebra.

Let \(B,E\) be square matrices of size \(N\ge1\) with at most two signed terms in each row, and assume \(E\) injective.
Either take \(D=I\) or require also that \(B,D\) have at most two signed terms in each column, with \(D\) square of size \(N\) and injective.
Put \(X=D^{-1} B E^{-1}\).
All logarithms in the following formulas are finite.
One has
\[
 \begin{split}
 \nu(X)&=\nu(B),\qquad \mathrm t1_{(0,h]}(|X|)
               \le4N\|D\|\|E\|h\quad(h\ge0),\\
 \mathcal P(X)+\ell(D)+\ell(E)&\ge0 .                                 \tag{1}
 \end{split}
\]
The right kernel projection of \(X\) has entries in the division closure of \(\mathbb C\Gamma\) in the affiliated algebra, and \(\nu(X)\) is a sum of reciprocals of finite subgroup orders, hence integral on torsion-free groups.

When \(B\) satisfies both bounds of two terms, the factor \(4\) can be replaced by \(1\), and the same projection assertion holds on the left.
In the bipartite graph of the terms of \(B\), vertices are rows and columns.
On each cycle normalize one perfect matching by signed row permutations so the block is \(I-W\) with \(W\) a signed permutation on the cycle's columns.
For a return \(\sigma g\) of \(W\) with \(g\) of finite order \(d\) and \(\sigma^d=-1\), the lower bound zero in (1) increases by \((\log 2)/d\), additively over these cycles.

In particular let \(P,Q\) be signed partial permutations with \(I-P,I-Q\) injective.
Take \(D=I-P,\ E=I-Q,\ B=P-Q\).
Then
\[
                X=(I-P)^{-1}-(I-Q)^{-1},\qquad
                   \mathrm t1_{(0,h]}(|X|)\le4Nh.                    \tag{2}
\]
If each component of each step is a path or a cycle with group return of infinite order, then \(\mathcal P(X)\ge0\).
This includes arbitrary nilpotent pairs, with \(X\) itself integral in that case.

## Argument

### The two changes of coordinates

By [C1881 (1)](Yin_C_A1881_v1.md#statement) with trivial stabilizers, the omitted integrals of \(B,E,D^*\) are finite.
Thus \(E,D\) are units of the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), and \(X\) has integrable positive logarithm.
Use \(p=p_{\ker B}\), \(q=p_{\ker B^*}\).
The exact identity is
\[
 \mathcal P(X)+\ell(D)+\ell(E)
   =\mathcal P(B)+\tfrac12\mathrm t_p\log(pE^*E p)
                   +\tfrac12\mathrm t_q\log(qD D^* q),              \tag{3}
\]
with restricted traces and zero terms for empty corners.

Here are details covering unbounded inverses.
Write \(C=pE^*E p\) on \(p\) and \(A=qD D^*q\) on \(q\).
They are injective, and their logarithms are integrable by [the compression estimate in C1872](Yin_C_A1872_v1.md#the-correction-on-the-fixed-space) applied to \(E^*E,D D^*\).
Let \(f,g\) be the range projections of \(E p,D^*q\), respectively.
Extend the polar isometries of these two maps to unitaries \(S,U\) by using the polar parts of \((I-f)E(I-p)\), \((I-g)D^*(I-q)\).
For instance the first compression has dense range in \(I-f\) by density of the range of \(E\), and \(\mathrm t(f)=\mathrm t(p)\) gives full initial projection \(I-p\).
Now \(E^{-1}S\) is upper triangular relative to \(p,I-p\) with first diagonal \(C^{-1/2}\).
Likewise \(U^*D^{-1}\) is lower triangular relative to \(q,I-q\) with first diagonal \(A^{-1/2}\).
Clearing the two off-diagonal entries by shears in the logarithmic ring shows that the complementary diagonal blocks are logarithmic units.
The product \(U^* X S\) has only the complementary block from \(I-p\) to \(I-q\), with the corresponding restriction of \(B\) between these two units.
That restriction is injective with dense range.
To apply multiplicativity identify the two complementary spaces by its polar isometry.
Thus \(f,g\) are the kernel projections of \(X,X^*\), and subtracting the first diagonal logarithms gives (3) as in [C1873](Yin_C_A1873_v1.md#correcting-the-kernel).
In particular all omitted logarithms are finite.
The equality of nullities and \(B=DXE\) now imply the first line of (1) by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and [C1881](Yin_C_A1881_v1.md#statement).

### The volume of a row kernel

For a matrix \(B\) with the row bound, take the columns as vertices.
Every two-term equation is a transport \(x_v=\epsilon g x_w\) after multiplication by a signed group element.
A single-term equation forces one variable to be zero.
Use a tree on each connected component to express the entries as signed translates of a root variable.
An anchored component with a single-term equation has zero kernel.
On any other component the additional equations require the root variable to be fixed by a finitely generated group of signed translations.
If a negative identity occurs, the variable vanishes.
It also vanishes when the underlying subgroup is infinite, since its modulus is constant on every orbit in the regular basis.
In the remaining components, indexed by \(i\), the subgroup \(H_i\) is finite of order \(d_i\) and its signs define a character.
The root variable runs through the range of its signed average \(p_i\) as in C1881.
If there are \(l_i\) columns in this component, let \(H\) have a column of the signed tree transports there and zero elsewhere.
With \(p_0=\operatorname{diag}(p_i)\) and \(L=\operatorname{diag}(l_i)\), the map \(H p_0 L^{-1/2}\) identifies \(p_0\) isometrically with \(p\).
In particular \(\nu(B)=\sum_i1/d_i\), and \(p\) has entries in \(\mathbb Q\Gamma\).
Since
\[
             f=E p(C+I-p)^{-1}pE^*
\]
with \(C\) extended by zero, [Gram elimination in C132](Yin_C_A0132_v1.md#argument) gives the projection assertion, also for the adjoint under the column bound.
All calculations may be made on the countable subgroup generated by the entries and transferred by right cosets.

Set
\[
                     V(B)=\sum_i \frac{\log(l_i d_i)}{d_i}.
\]
In the coordinates on \(p_0\), \(C\) is the Gram matrix of \(R L^{-1/2}\) with \(R=E H p_0\).
The matrix \(E H\) has at most two signed terms per row since each row of \(H\) has at most one.
Also \(R\) is injective on \(p_0\).
Hence [C1881 (2)](Yin_C_A1881_v1.md#statement) and multiplicativity give
\[
                      \mathrm t_p\log C\ge -V(B).                    \tag{4}
\]

In fact \(2\mathcal P(B)\ge V(B)\).
Components with no kernel contribute nonnegatively by C1881.
For each remaining component use the signed tree transports as a change of variables, normalizing each row on the left as well.
Tree rows become ordinary differences and every additional row is a difference twisted by a signed element of \(H_i\).
The trace is therefore \(1/d_i\) times the ordinary matrix trace on the finite regular representation of \(H_i\).
On its \(l_i d_i\) sites the underlying graph is connected, since tree edges join all the column types and the remaining labels generate \(H_i\).
Changing the signs by the character makes all differences ordinary.
Keep a spanning tree.
Its Gram matrix has the same constant kernel as the full one, and its product of positive eigenvalues is \(l_i d_i\).
Indeed the nonzero product is the determinant of the row Gram matrix, and deleting any one column from the incidence gives determinant of modulus one by leaf elimination, so Cauchy–Binet gives that value.
For one site use the empty product.
Monotonicity on the common complement proves the bound.
Together with (3) and (4) this proves (1) when \(D=I\).

### Both term bounds

When \(B\) has at most two terms per row and per column, the bipartite graph consists of paths and cycles, counting isolated vertices as paths.
Now
\[
           \mathcal P(B)=\tfrac12 V(B)+\tfrac12 V(B^*)
                         +\sum_{\sigma^d=-1}\frac{\log2}{d},        \tag{5}
\]
where the sum has the cycle convention in the statement.
Moreover \(\mathrm t1_{(0,h]}(|B|)\le Nh\).

On a path clear all labels and choose signs by unitaries at the row and column sites.
Equal side counts give a triangular difference with unit diagonal, contributing zero, with count bounded by the number of columns times \(h\) by [C1875](Yin_C_A1875_v1.md#paths-and-cycles).
With side counts \(l,l-1\) the matrix or its adjoint is incidence on a path of \(l\) vertices.
The contribution is \(\tfrac12\log l\) as above, and just the larger side supplies a kernel column with \(d=1\).
The positive singular values are \(2\sin(j\pi/(2l))\) for \(1\le j<l\), by the sine vectors on the row Gram matrix with diagonal two and adjacent entries minus one.
They are at least \(2j/l\) by the chord inequality.
For \(l\ge2\) the count is therefore at most \(lh/2\le(l-1)h\), and for \(l=1\) it vanishes.

On a cycle the normalized block \(I-W\) has the count and logarithm of [C1875](Yin_C_A1875_v1.md#paths-and-cycles).
An infinite order return gives zero logarithm and no kernel on either side.
With \(l\) columns and finite order \(d\), return sign satisfying \(\sigma^d=1\) gives \(\log(ld)/d\) and a single transported column on each side with the cyclic subgroup of order \(d\).
The other sign case gives exactly the last term of (5) for this cycle.
These calculations also cover parallel edges.
This proves (5) and the stated count.

Apply (4) to \(B^*,D^*\) for the other correction in (3).
Equation (5) now gives the improved sign, and the count transfers as before.
Finally the identity in (2) follows by multiplication, the norms of the two denominators are at most two, and paths and infinite order cycles give full logarithm zero by C1875.

## Current assessment

[Selected decision](#decision-reviewed-incidence-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:01 |
| status | open |
| reason | The two kernel corrections and the resulting lower bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Determinant and kernel formulas for one-sided and two-sided quotients, including inverse binomials with endpoints. |
| argument | [Argument](#argument) | Triangular calculation with two kernel metrics, incidence estimates on finite stabilizer spaces and the exact path and cycle volumes. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Nonnegative omitted logarithm, linear count and the scaled Gram estimate. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, triangular factors and multiplicativity. |
| dependency | [C1872](Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) | Integrability under compression to the kernel. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Triangular method for removing the kernel. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after bounded multiplication. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Signed path and cycle spectra. |

### Decision reviewed-incidence-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:05 |
| status | proved |
| reason | I accept the proof after R1845 verified the two triangular decompositions, the stabilizer scales and cancellation of the kernel volumes in (5). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Determinant and kernel formulas for one-sided and two-sided quotients, including inverse binomials with endpoints. |
| argument | [Argument](#argument) | Triangular calculation with two kernel metrics, incidence estimates on finite stabilizer spaces and the exact path and cycle volumes. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Nonnegative omitted logarithm, linear count and the scaled Gram estimate. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, triangular factors and multiplicativity. |
| dependency | [C1872](Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) | Integrability under compression to the kernel. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Triangular method for removing the kernel. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after bounded multiplication. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Signed path and cycle spectra. |
| review | [R1845](../audits/reviews/Yin_R_A1845_v1.md#finding) | Independent inspection of both quotient statements, the kernel projections and the application to inverse binomials. |
