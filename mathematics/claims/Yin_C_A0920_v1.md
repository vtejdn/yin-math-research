---
author: Yin
---

# The graph of a derivation on the kernel of one representation

On an ideal annihilated by the right action, the Leibniz rule allows arbitrary left multipliers without differentiating them.
A polynomial in one positive column square then separates the inner part from all other directions.
This determines the entire closed graph on the ideal.
When the right action has finite-dimensional image it also determines the entire closed graph on the algebra.

## Statement

### Two actions and a projection

Let \(D\) be a unital star subalgebra norm dense in a unital \(C^*\)-algebra \(A\).
Let \(M\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\), and let
\[
           \pi:A\to M,\qquad \rho:A\to M_d(M)
\]
be unital star homomorphisms, with \(\pi(D)''=M\), \(d\ge1\).
Let \(b:D\to M_{1,d}(U)\) be complex linear with \(b(xy)=\pi(x)b(y)+b(x)\rho(y)\).
Use the norm topology on the source and convergence in measure on the target.
Put
\[
        I=D\cap\ker\rho,\qquad
        e=\bigwedge_{x\in I}\pi_{\ker\pi(x)},\qquad
        \mathcal V=M_{1,d}(U).
\]
Here \(I\) denotes the ideal, and identities below are written as \(\mathbf 1\).
The projection \(e\) is central in \(M\).

There is a largest projection \(\mathbf 1_d-q\in M_d(M)\) for which
\[
        b(x)(\mathbf 1_d-q)=\pi(x)T
                            \quad (x\in I),\qquad T\in\mathcal V .  \tag{1}
\]
It commutes with \(\rho(A)\).
Choose \(T\) supported on the left by \(\mathbf 1-e\) and on the right by \(\mathbf 1_d-q\).
Then
\[
     \overline{\{(x,b(x)):x\in I\}}
         =\{(x,\pi(x)T+Y): x\in\overline I^{\,A},\ Y\in\mathcal V q\}.
                                                                    \tag{2}
\]
In particular every \(Y\in\mathcal V q\) is a limit of derivatives of elements of \(I\) tending to zero in norm.
The closure of \(I\) need not be identified with the kernel of \(\rho\) on \(A\).

Suppose now that either \(\rho(A)\) is finite dimensional or \(e=0\).
There is \(T'\in\mathcal V(\mathbf 1_d-q)\) such that
\[
 \begin{split}
       b(x)(\mathbf 1_d-q)&=\pi(x)T'-T'\rho(x)\quad(x\in D),\\
       \overline{\{(x,b(x)):x\in D\}}
            &=\{(x,\pi(x)T'-T'\rho(x)+Y):x\in A,\ Y\in\mathcal V q\}.
                                                                    \tag{3}
 \end{split}
\]
Thus on \(D\), under this additional hypothesis, closability from norm to measure, continuity from norm to measure and innerness are equivalent.
In all these graph statements one may use any fixed rectangular matrix size entrywise.

### A polynomial with fixed column size

For any finite column \(L\) of elements of \(I\), set \(B=b(L)\), \(L_\pi=\pi(L)\), and let \(P_L\) be the complement of the output support of \(L_\pi\).
The projection \(q\) is the join of the input supports of \(P_L B\).
If the entries of a single \(L\) generate \(I\) as a left ideal in \(D\), that column alone suffices.
Such a finite column exists whenever \(D\) is finitely generated as a unital algebra and \(\rho(A)\) is finite dimensional.

Fix \(\lambda>0\) with \(\lambda\|L\|_A^2\le1\) and put
\[
         h=\mathbf 1-\lambda L^*L,\qquad
         J=\mathbf 1-\lambda L_\pi L_\pi^* .
\]
For \(n\ge0\), \(m=2n+1\), let \(f_n\) be the degree \(n\) polynomial given by
\[
             x f_n(1-x^2)=\frac{\sin(m\arcsin x)}{m},
                            \qquad -1\le x\le1 .
\]
It has \(f_n(1)=1\).
Then the column \(Z_n=L f_n(h)\) satisfies
\[
 \begin{split}
             \|Z_n\|_A&\le\frac{1}{m\sqrt\lambda},\\
             b(Z_n)&=f_n(J)B\longrightarrow P_L B
                                             \quad\text{in measure}. \tag{4}
 \end{split}
\]
If \(B\) is bounded the latter convergence holds in tracial \(L^2\).
The norm bound is optimal as a uniform bound over columns with \(\lambda\|L\|^2\le1\) among filters \(L f(h)\) with \(\deg f\le n\), \(f(1)=1\), even allowing complex coefficients.
An individual column can of course admit a smaller bound.

## Argument

### Polynomial differentiation and the uniform bound

For any polynomial \(f\) one has \(L f(h)= f(\mathbf 1-\lambda L L^*)L\).
Since \(\rho(L)=0\), entrywise differentiation gives
\[
                          b(L f(h))= f(J)B .                       \tag{5}
\]
The term involving derivatives of the left matrix is multiplied on the right by \(\rho(L)\).
All entries of the column belong to \(I\).

The multiple-angle formula for odd \(m\) makes \(\sin(m\arcsin x)/m\) an odd polynomial of degree \(m\) with derivative one at zero, giving the stated \(f_n\).
For \(0\le x\le1\), \(|\sin(m\arcsin x)|\le m x\) by the geometric sum of unit complex phases or by induction.
Thus \(|f_n(t)|\le1\) on \([0,1]\), and \(f_n(t)\to0\) for \(0\le t<1\).
Functional calculus on \(\sqrt\lambda|L|\) gives the norm estimate.
The spectral projection of \(J\) at one is \(P_L\), so \(f_n(J)\to P_L\) in \(L^2\) by bounded convergence.
This implies (4) by continuity of multiplication in measure, with the stronger statement for bounded \(B\).

For sharpness the scalar problem is to minimize the supremum of \(|x f(1-x^2)|\) on \([-1,1]\), since the absolute value is even.
Every \(x\in[0,1]\) occurs for columns of norm \(x/\sqrt\lambda\), even for a single entry in the kernel of the second coordinate of \(\mathbb C\oplus\mathbb C\).
If a smaller norm were possible, taking real parts would give a real odd polynomial of degree at most \(m\) with derivative one at zero and norm less than \(1/m\).
Its difference from \(\sin(m\arcsin x)/m\) changes sign at each consecutive pair of the \(m+1\) alternating extrema, including the endpoints.
It would have at least \(m\) distinct roots and also a multiple root at zero, since both derivatives there are one.
This is impossible for a nonzero polynomial of degree at most \(m\).

### All finite systems at once

The common kernel of \(\pi(I)\) is invariant under \(\pi(D)\) and its adjoints since \(I\) is a two-sided ideal.
Its projection is in \(M\), so \(e\) is central by generation.

Let \(q_L=s((P_L B)^*(P_L B))\).
For any affiliated column \(v\) of height \(d\),
\[
         q_L v=0
           \quad\Longleftrightarrow\quad
         Bv=L_\pi w\quad\text{for some }w\in U .                    \tag{6}
\]
This follows from the [affiliated inverse on the supports](Yin_C_A0837_v1.md#systems-on-affiliated-columns), first for \(P_L B\) then for \(L_\pi\).
In particular these \(q_L\) increase on enlarging the lists and their join \(q\) is necessary in (1).

For sufficiency let \(v\) be any affiliated column with \(qv=0\).
On each finite list use \(w_L=L_\pi^\dagger Bv\), supported on the left by \(e_L=s(L_\pi^*L_\pi)\).
For a larger list \(L'\), \(e_L w_{L'}=w_L\) by (6) and the uniqueness with that support.
Thus \(w_{L'}-w_L\) has rank at most \(\tau(e_{L'}-e_L)\).
The projections \(e_L\) increase to \(\mathbf 1-e\).
The solutions are Cauchy in measure by comparison with a common larger list and normality of the trace.
By [completeness](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) they have a limit \(w\) satisfying \(b(x)v=\pi(x)w\) for every \(x\in I\), since each fixed equation holds eventually.
Here the directed family can be treated by choosing an increasing sequence with traces tending to the supremum and comparing the whole family to its tail.
Applying this to the columns of \(\mathbf 1_d-q\) and multiplying the resulting row on the right by this projection proves (1).

For \(a\in D\) and \(x\in I\),
\[
      b(x)\rho(a)(\mathbf 1_d-q)
          =\pi(x)\big(\pi(a)T-b(a)(\mathbf 1_d-q)\big)
\]
by expanding \(b(xa)\).
Hence \(q\rho(a)(\mathbf 1_d-q)=0\) by (6).
Taking adjoints with \(a^*\) gives the other off-diagonal zero.
Norm density therefore gives commutation with \(\rho(A)\).

If a finite list generates the left ideal, the equations for that list imply all the others by \(b(ax)=\pi(a)b(x)\) for \(x\in I\), giving the assertion about one column.
For finite-dimensional \(\rho(A)\), \(\rho(D)=\rho(A)\) by density.
Choose a basis of this image including the identity and lifts \(d_j\in D\) with the identity lifted to itself.
For each algebra generator \(a_i\) take the differences
\[
          a_i d_j-\sum_h c_{ijh}d_h,\qquad
          \rho(a_i d_j)=\sum_h c_{ijh}\rho(d_h).
\]
They generate \(I\) as a left ideal.
Indeed starting at the right end of a word, successive multiplication on the left by the generators reduces it modulo this left ideal to a linear combination of the lifts.
For an element of \(I\) that combination vanishes by linear independence.
An empty generating family for the zero ideal may be replaced by a single zero.

### Every row on the remaining support

Write \(\mathcal S\) for the rows occurring over zero in the closure in (2).
It is a closed complex linear subspace of \(\mathcal V\).
If \(Y\in\mathcal S\) then \(\pi(a)Y\in\mathcal S\) for \(a\in D\), by left multiplication of an approximating sequence in \(I\) and the derivative rule.
It follows that \(\mathcal S\) is a left \(U\)-submodule.
In detail, \(\pi(D)\) approximates every bounded element of \(M\) in measure by [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) in the trace Hilbert space, and the bounded elements approximate every affiliated one by spectral truncation.
Multiplication by a fixed affiliated row is continuous in measure.
There is no need for a uniform bound on the norms of the lifts in \(D\) in this argument.

By (4) every row of \(P_L B\) belongs to \(\mathcal S\).
Multiply on the left by its affiliated partial inverse, taking row combinations.
This puts every row of \(q_L\) in \(\mathcal S\), so \(\mathcal V q_L\subseteq\mathcal S\).
The \(q_L\) increase to \(q\) and converge in measure, proving \(\mathcal V q\subseteq\mathcal S\).
The reverse inclusion follows from (1), since \(\pi(x)T\) tends to zero in measure for every sequence tending to zero in norm.

Every point \((x,b(x))\) with \(x\in I\) can now be changed in the closure to \((x,\pi(x)T)\) by subtracting the row \(b(x)q\) over zero.
Norm approximation and addition of arbitrary rows over zero give inclusion of the entire right side of (2) in the closure.
Conversely (1) passes to each limit, giving equality.

### Returning to the algebra

The map
\[
             b_0(a)=b(a)(\mathbf 1_d-q)-\pi(a)T+T\rho(a)
\]
is again a derivation between the two actions by the commutation already proved.
It vanishes on \(I\).
If \(e=0\), then \(\pi(x)b_0(a)=b_0(xa)=0\) for all \(x\in I,\ a\in D\), so \(b_0=0\) by the common kernel condition.
If \(\rho(A)\) is finite dimensional, \(b_0\) factors linearly through \(\rho(D)\), hence is continuous from norm to measure.
Indeed choose any basis and use continuity of the scalar coordinates and of finite linear combinations of the fixed affiliated rows.

In either case \(b(\cdot)(\mathbf 1_d-q)\) is continuous and is a derivation between the two actions.
It is inner by [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations), with the following rectangular interpretation.
In \(M_d(M)\) take the left representation \(\mathbf 1_d\otimes\pi\), the right one \(\rho\) and a derivative matrix having the given row first and zero elsewhere.
Use the first row of the resulting implementer and project on the right by \(\mathbf 1_d-q\).
This gives \(T'\).
The rows over zero from the ideal are still available and the complementary derivative is continuous.
The proof of (2) now gives (3).
The closure is single valued precisely when \(q=0\), which by (3) gives innerness.
The converse follows from continuity of multiplication in measure.

At each fixed rectangular size both convergence in the matrix norm of the source and convergence in measure of the target are equivalent to entrywise convergence.
For measure this follows by compression to entries and finite sums after inclusion of each entry.
The graph identities therefore pass entrywise, with the corresponding diagonal amplifications in the matrix products.

## Current assessment

[Selected decision](#decision-reviewed-ideal-graph)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:53 |
| status | open |
| reason | Identify exactly which rows over zero occur in the closed graph, including continuous parts for a finite-dimensional right action and the optimal bound for a single column polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary two-sided derivations as specified, the kernel ideal of the right action, the extra assumptions for the full graph, the finite generation condition, all fixed sizes and sharpness within the polynomial family. |
| argument | [Argument](#argument) | Differentiation on an annihilated right ideal, odd polynomial extremality, compatible finite systems, left density, passage to all supported rows and the finite-dimensional residual test. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated inverse and module equations on supports. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong density for the left represented star algebra on the trace Hilbert space. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuous products, including fixed matrix corners. |
| dependency | [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations) | Innerness of the remaining continuous derivation after the rectangular inclusion. |
| support | [C919](Yin_C_A0919_v1.md#decision-reviewed-input-energy) | Comparison with the walk operator on the cocycle space in the one-sided group case. |

### Decision reviewed-ideal-graph

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:57 |
| status | proved |
| reason | The polynomial column produces the exact complementary row space. Compatible finite systems and left multiplication give the closed graph on the ideal. On the full algebra either stated extra condition controls the remaining derivation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary two-sided derivations as specified, the kernel ideal of the right action, the extra assumptions for the full graph, the finite generation condition, all fixed sizes and sharpness within the polynomial family. |
| argument | [Argument](#argument) | Differentiation on an annihilated right ideal, odd polynomial extremality, compatible finite systems, left density, passage to all supported rows and the finite-dimensional residual test. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated inverse and module equations on supports. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong density for the left represented star algebra on the trace Hilbert space. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuous products, including fixed matrix corners. |
| dependency | [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations) | Innerness of the remaining continuous derivation after the rectangular inclusion. |
| support | [C919](Yin_C_A0919_v1.md#decision-reviewed-input-energy) | Comparison with the walk operator on the cocycle space in the one-sided group case. |
| support | [QZ19, Theorem 1.1](../audits/literature/QZ19/readme.md#yin) | The classical comparison flagged in R878 follows by applying Bernstein to the polynomial at the sine of the argument and differentiating at zero. The estimate in the proof is independent of this comparison. |
| review | [R878](../audits/reviews/Yin_R_A0878_v1.md#finding) | Independent check of every stated scope, finite column generation, the two graph identities, continuity and closability, and the alternation argument. |
