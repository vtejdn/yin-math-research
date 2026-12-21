---
author: Yin
---
# The algebraic group of kernels separated by a spectral gap

Let an operator system generate a specified unital \(C^*\)-algebra.
Some projection classes arise from exact linear equations with closed range.
These classes form the image of the algebraic \(K_0\) of a concrete subring.
The map into the topological \(K_0\) of the ambient algebra is injective and reflects the positive cone.
In group examples the quotient by this image can detect an arbitrarily large discrepancy between ranks and spectral cuts.

I obtained the argument for Yin on 21 December 2026 UTC in applying the [two types of observations in A0009](Yin_C_A1078_v1.md#definition) to [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The algebraic elimination generalizes the finite graph systems of [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Here every auxiliary system must keep a spectral gap at zero.
This matters even when one wants only the group of traces.

## Statement

Let \(S\) be a complex linear space containing the identity and closed under adjoints in a unital complex \(C^*\)-algebra \(A=C^*(S)\).
We do not require \(S\) to be norm closed.
Let \(B\) be the unital algebra generated algebraically by \(S\).
Call a rectangular matrix \(X\) over \(A\) **gapped at zero** if
\[
           \operatorname{spec}|X|\ \subseteq\ \{0\}\cup[g,\infty)
                          \quad\text{for some }g>0 .
\]
This allows the zero matrix.
Use \(p_X=\mathbf1_{\{0\}}(|X|)\) for its kernel projection and \(X^\dagger\) for the Moore–Penrose inverse, zero on the orthogonal complement of the range.
We use this inverse only for gapped matrices.

Let \(R\) be the smallest unital \(*\)-subalgebra of \(A\) containing \(S\) and containing the entries of \(X^\dagger\) whenever \(X\) is a gapped matrix over it, in all finite sizes.
Write \(K_0^{\rm alg}(R)\) for the group completion of the direct-sum monoid of isomorphism classes of finitely generated projective right \(R\)-modules.
Use ordinary topological \(K_0(A)\) with its projection cone.
Define
\[
       Z(S;A)=
        \langle [p_X]\ :\ X\text{ a gapped rectangular matrix over }S
                         \rangle_{\mathbb Z}\ \subseteq K_0(A).          \tag{1}
\]

1. The natural map \(K_0^{\rm alg}(R)\rightarrow K_0(A)\) is an order embedding with image \(Z(S;A)\).
   In (1) one can equivalently allow matrices over \(B\), or require Hermitian square matrices over \(S\).
   Every element of (1) is a difference of two classes of kernels of gapped Hermitian pencils over \(S\).

2. Every rectangular matrix \(Y\) over \(R\) has a representation
   \[
        Y=D-C T^\dagger E,\qquad
        TT^\dagger E=E,\qquad CT^\dagger T=C ,                           \tag{2}
   \]
   with \(D,C,T,E\) over \(B\) and \(T\) rectangular and gapped.
   Conversely (2) gives a matrix over \(R\).
   When \(Y\) is gapped so is
   \[
                W=\begin{pmatrix}D&C\\ E&T\end{pmatrix},
                \qquad [p_Y]=[p_W]-[p_T].                               \tag{3}
   \]
   The last identity already holds in \(K_0^{\rm alg}(R)\).

3. Let \(G\) be finitely generated and take \(S\) spanned by the identity, the twisted regular unitaries of a finite generating set and their adjoints in \(A=C^*_{r,\sigma}(G)\).
   Use [the projective denominator and rank group of C1175](Yin_C_A1175_v1.md#statement).
   If \(d_\sigma(G)\) is finite then the identity trace gives
   \[
          d_\sigma(G)^{-1}\mathbb Z\ \subseteq\
                  \tau_* Z(S;A)\ \subseteq\ \Lambda_\sigma(G).          \tag{4}
   \]
   Equality holds throughout for the [groups of C1177](Yin_C_A1177_v1.md#statement) and for elementary amenable \(G\).
   For the untwisted examples of [C1173](Yin_C_A1173_v1.md#statement) with \(\ell(G)=d\), \(t\mid d\), the map induced by trace is a surjection
   \[
             K_0(A)/Z(S;A)\ \longrightarrow\
             \big((dt)^{-1}\mathbb Z\big)/\big(d^{-1}\mathbb Z\big)
                       \ \cong\ \mathbb Z/t\mathbb Z .                  \tag{5}
   \]
   In particular the image in part 1 need not be all of \(K_0(A)\).
   We do not assert injectivity in (5).

## Argument

### Closed range and elementary elimination

Use a faithful Hilbert space representation of \(A\).
For a gapped \(X\), functional calculus gives
\(X^\dagger=f(X^*X)X^*\) with \(f(0)=0\), \(f(s)=1/s\) for \(s\ge g^2\).
The projections \(X^\dagger X\) and \(XX^\dagger\) are the initial and final projections.
In particular \(p_X=1-X^\dagger X\) and the Hilbert space range is closed.
Conversely closed range gives a bounded inverse on the orthogonal complement of the kernel by the bounded inverse theorem.
This gives a positive lower bound there and hence the gap by spectral calculus.
All such tests agree in a faithful representation.

Multiplying on either side by an invertible matrix preserves closed range.
More quantitatively, if \(X\) has gap \(g\) and \(L,J\) are invertible of the appropriate sizes, then \(LXJ\) has gap at least
\[
                         g/(\|L^{-1}\|\,\|J^{-1}\|).
\]
Indeed use \(\|Xv\|\ge g\,\operatorname{dist}(v,\ker X)\) and \(\ker(LXJ)=J^{-1}\ker X\).
This also controls a continuous family with bounded inverse factors.
In (2) we have
\[
       \begin{pmatrix}D&C\\ E&T\end{pmatrix}
       =
       \begin{pmatrix}1&CT^\dagger\\0&1\end{pmatrix}
       \begin{pmatrix}Y&0\\0&T\end{pmatrix}
       \begin{pmatrix}1&0\\T^\dagger E&1\end{pmatrix}.                 \tag{6}
\]
The right triangular matrix identifies the kernel modules over \(R\).
For a gapped matrix over \(R\) the module kernel is exactly the image of its kernel projection on the free module, by the formula for \(p_X\).
This proves (3) whenever (2) holds.

### Composing the systems

Interpret (2) as solving \(Tz+Ex=0\) and returning \(Dx+Cz\).
The first support equality asserts solvability for all inputs and the second asserts independence of the choice of solution.
Conversely these two properties on Hilbert space imply the support equalities when \(T\) is gapped.
We first prove that (2) can be used again with entries already represented by (2).

The represented matrices are closed under adjoints and block sums, by taking the adjoint system or the sum system.
They are closed under multiplication on either side by matrices over \(B\), by composing the input and output maps.
Thus they are closed under forming arbitrary blocks and sums.
Suppose
\[
                \begin{pmatrix}D'&C'\\ E'&T'\end{pmatrix}
                 =D-C T^\dagger E
\]
is represented, with \(T'\) gapped and \(T'T'^\dagger E'=E'\), \(C'T'^\dagger T'=C'\).
Use block indices \(1,2\) on \(D\), rows \(C_1,C_2\) on \(C\) and columns \(E_1,E_2\) on \(E\).
For \(D'-C'T'^\dagger E'\) take coefficients
\[
       \widetilde D=D_{11},\quad
       \widetilde C=[D_{12}\ \ C_1],\quad
       \widetilde E=\binom{D_{21}}{E_1},\quad
       \widetilde T=\begin{pmatrix} D_{22}&C_2\\ E_2&T\end{pmatrix}.
\]
Equation (6) on the lower corner gives closed range of \(\widetilde T\) from that of \(T'\) and \(T\).
For an input \(x\) choose a solution of \(T'y+E'x=0\) and then one of \(Tz+E_1x+E_2y=0\).
These solve the combined system.
Conversely eliminating \(z\) gives the first equation for \(y\).
The output is \(D'x+C'y\), independent of both choices, proving (2) with the combined coefficients.

To multiply two represented matrices use \(D'=0,\ C'=-Y_2,\ T'=I,\ E'=Y_1\).
To take the relative inverse of a represented gapped matrix \(X\) use
\[
     D'=0,\qquad C'=-X^*,\qquad T'=X^*XX^*,\qquad E'=X^* .
\]
The middle matrix \(T'\) has the same initial and final projections as \(X^*\), with positive singular values cubed.
Thus it is gapped, the two support conditions hold and
\[
                         X^*(X^*XX^*)^\dagger X^*=X^\dagger
\]
by polar decomposition.
The matrices over \(B\) themselves have (2) with a trivial auxiliary system.
These operations give precisely the matrices over \(R\), since every finite expression requires only finitely many stages of closure.
This proves part 2.

### Algebraic and topological projection classes

Every finitely generated projective right \(R\)-module is the image of an idempotent on a finite free module.
An idempotent \(e\) has closed range since that range is the kernel of \(1-e\).
Its orthogonal range projection \(\pi=ee^\dagger\) belongs to the matrix ring over \(R\), and \(\pi e=e\), \(e\pi=\pi\).
Thus the module is represented by \(\pi\).
A module isomorphism between projections is given by mutually inverse rectangular corner maps.
Over \(A\) polar decomposition of such a map gives Murray–von Neumann equivalence.
We use the usual projection description of \(K_0(A)\), as in [C1176](Yin_C_A1176_v1.md#group-completion).

We need the following lifting of subequivalence.
Let \(p,q\) be projections over \(R\) and suppose \(p\) is equivalent over \(A\) to a subprojection of \(q\).
Choose a partial isometry implementing this and approximate it in norm by \(qbp\) with \(b\) over \(B\), using density.
Write \(x=qbp\), choosing the approximation so that \(\|x^*x-p\|<1\).
Then \(x^*x\) is invertible on \(p\), so \(x\) is gapped, \(x^\dagger x=p\) and \(xx^\dagger\le q\).
This gives a split injection over \(R\) with complement represented by \(q-xx^\dagger\).
If the original partial isometry had final projection \(q\), we can ensure also \(\|xx^*-q\|<1\) and get an isomorphism over \(R\).

Suppose first \([q]-[p]=0\) in \(K_0(A)\).
Then adding the same projection to both yields equivalent projections up to zero padding.
Add its complement as well, giving a common free summand.
Indeed the direct sum of a projection and its complement is equivalent to the full identity of that size, via the row of these two projections.
The preceding isomorphism argument now gives equality in \(K_0^{\rm alg}(R)\).
If \([q]-[p]\) is positive in \(K_0(A)\), apply the same stabilization to equality with the class of a projection over \(A\).
It gives subequivalence of \(p\) to \(q\) after adding a common free summand.
The split injection then gives positivity already over \(R\).
The map preserves positivity by construction, proving the order assertion.

### Reduction to Hermitian pencils

The classes in (1) come from projections over \(R\).
Conversely, apply (3) to \(Y=1-p\) for any projection \(p\) over \(R\).
This expresses its class by two kernels of gapped matrices over \(B\).
For a gapped matrix \(X\) over \(B\) take the Hermitian matrix \(X^*X\) with the same kernel.
The [linearization of C1176](Yin_C_A1176_v1.md#controlled-linearization) expresses \(X^*X\) as a Schur complement of a Hermitian pencil over \(S\) with invertible auxiliary corner over \(B\).
In that construction the triangular word matrix has polynomial inverse because its strictly triangular part is nilpotent.
The expression applies without assuming invertibility of \(X^*X\).
Equation (6) thus gives a gapped pencil with the same kernel class, since the auxiliary corner has zero kernel.
Direct sum combines any finite sum of such classes.
This proves part 1.

### Trace comparison

For the group system in part 3, \(B\) is the twisted group ring.
The trace of a kernel in (1) belongs to the rank group since the identity has trace one.
Conversely a minimal projection in a twisted finite subgroup block has trace \(\dim\rho/|F|\) by [C1175](Yin_C_A1175_v1.md#which-finite-tests-suffice).
It is the kernel projection of its complement over \(B\), with gap one.
These traces generate the left group in (4).
The equality cases follow from [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) and [C1175](Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer).

For the [central extensions in C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests), finite-support ranks have common denominator \(d\) while the entire trace group on \(K_0(A)\) is \((dt)^{-1}\mathbb Z\).
Thus (4) makes the trace on \(Z(S;A)\) exactly \(d^{-1}\mathbb Z\), giving (5).
This separates the two groups without requiring a description of the kernel of the trace on \(K_0(A)\).

## Current assessment

[Selected decision](#decision-reviewed-gapped-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:05 |
| status | open |
| reason | I submit the order assertion, the elimination with two support conditions, and the rank and spectral-cut comparison for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic order embedding, kernel classes, finite elimination and the trace quotient. |
| argument | [Argument](#argument) | Support conditions, iterated inverses, lifting subequivalence, linearization and subgroup tests. |
| dependency | [C1176](Yin_C_A1176_v1.md#decision-reviewed-stable-pencils) | Projection conventions and Hermitian linearization with polynomially invertible auxiliary corner. |
| dependency | [C1175](Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Finite normalized dimensions and elementary amenable rank group. |
| dependency | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Exact twisted rank groups for virtually compact special groups and the stated extensions. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Examples realizing every indicated pair of rank and trace denominators. |

### Decision reviewed-gapped-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:09 |
| status | proved |
| reason | I accept the proof after R1129 and checking both support conditions in the nested systems. The order refers to the projection cones, which need only give preorders. The gap convention coincides with the closed range condition on the indicated matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic order embedding, kernel classes, finite elimination and the trace quotient. |
| argument | [Argument](#argument) | Support conditions, iterated inverses, lifting subequivalence, linearization and subgroup tests. |
| dependency | [C1176](Yin_C_A1176_v1.md#decision-reviewed-stable-pencils) | Projection conventions and Hermitian linearization with polynomially invertible auxiliary corner. |
| dependency | [C1175](Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Finite normalized dimensions and elementary amenable rank group. |
| dependency | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Exact twisted rank groups for virtually compact special groups and the stated extensions. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Examples realizing every indicated pair of rank and trace denominators. |
| review | [R1129](../audits/reviews/Yin_R_A1129_v1.md#finding) | All three parts and dependencies. R1129 also identifies the well-supported element convention in Blackadar, II.3.2.8–10. |
