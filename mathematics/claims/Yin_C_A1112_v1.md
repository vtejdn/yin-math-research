---
author: Yin
---

# Exact rank bounds and graph approximation on the unit sphere

A unitary action makes its twisted polynomials into affiliated operators on the sphere.
The trace of a projection evaluated from one polynomial space is its matrix trace divided by the dimension of that space.
This gives finite-degree bounds in both directions for analytic rank.
The same evaluation recovers graphs, including those of expressions using relative inverses.

I developed this argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route), using the graph observations of [A0009](../tasks/Yin_T_A0009_v2.md#contract).
The main researcher and I both proposed using a single homogeneous degree on the sphere.
The [generic rank comparison of C426](Yin_C_A0426_v1.md#from-generic-rank-to-the-hilbert-function) concerns ordinary polynomial matrices in finite models.
Here the analytic rank belongs to a tracial crossed product, and there is no assumption of soficity.

## Statement

### Polynomials with affiliated coefficients

Let \(Q\) be any discrete group with group von Neumann algebra \(M=\mathcal N(Q)\) and let \(V\) be a unitary representation of dimension \(r\ge1\).
Let \(\Omega\) be the unit sphere in the complex linear dual of \(V\) with uniform probability measure.
The action is \(g\ell=\ell\circ\rho(g^{-1})\).
Use the tracial crossed product
\[
           N=L^\infty(\Omega)\rtimes Q .
\]
We use the group trace on \(M\), the crossed product trace on \(N\) and their sums on matrix diagonals, denoted by \(\mathrm t\).
Write \(\operatorname{rk}\) for the corresponding trace of the range projection.
For matrices over either affiliated algebra \(L^0(M),L^0(N)\), all sums and products use affiliated closures.

Identify \(v\in V\) with \(\ell\mapsto\ell(v)\).
The algebra of holomorphic polynomials with coefficients in \(L^0(M)\) on the right embeds in \(L^0(N)\), with
\[
                         gv=\rho(g)(v)g.
\]
It has underlying right module \(\operatorname{Sym}(V)\otimes_{\mathbb C} L^0(M)\).
One can also take all polynomials in the coordinates and their conjugates, modulo the unit sphere equation, using the same right coefficient convention.
This gives a \(*\)-algebra.
In both cases the twists on finite-dimensional polynomial spaces give the rule for moving coefficients across those spaces.

If the division closure \(D\) of \(\mathbb C Q\) in \(L^0(M)\) is a division ring, both constructions restrict to coefficients in \(D\).
In particular the first algebra then contains the [twisted polynomial algebra \(S_D(V)\) of C1102](Yin_C_A1102_v1.md#statement).
On matrices over \(D\), the summed rank over \(M\) equals dimension of the image over \(D\) by elimination, since the elementary operations and their inverses remain invertible in the affiliated algebra.

### A bound in each degree

Take one of the following families of scalar polynomial spaces \(H_n\) on \(\Omega\), with \(d_n=\dim_{\mathbb C} H_n\).

* For holomorphic homogeneous polynomials of degree \(n\), \(d_n=\binom{n+r-1}{r-1}\).
* For holomorphic polynomials of degree at most \(n\), \(d_n=\binom{n+r}{r}\).
* For all polynomials in coordinates and conjugates of total degree at most \(n\),
  \[
               d_n=\binom{n+2r}{2r}-\binom{n+2r-2}{2r},
  \]
  with the second term zero for \(n<2\).

Let \(X\) be a rectangular matrix of polynomials in \(H_m\) with affiliated right coefficients as above.
Write \(X_n\) for the matrix over \(L^0(M)\) of multiplication from \(H_n\) to \(H_{n+m}\) with the appropriate numbers of copies, in orthonormal scalar bases for sphere measure.
Write \(\alpha(X)=\operatorname{rk}_N X\).
Then
\[
          d_n\alpha(X)\ \le\ \operatorname{rk}_M X_n\
                       \le\ d_{n+m}\alpha(X).                         \tag{1}
\]
In each case \(\operatorname{rk}_M X_n/d_n\rightarrow\alpha(X)\).
Thus in the homogeneous case the left multiplication ranks for \(X\) and its reversed adjoint on the conjugate representation have the same normalized limit.

With division ring coefficients, \(X\) has a nonzero polynomial right kernel exactly when \(\alpha(X)\) is less than the number of columns.
For a homogeneous \(X\), this is equivalent to having a nonzero homogeneous kernel vector.
There is a corresponding left criterion with the number of rows.
In particular \(S_D(V)\) is a domain if and only if every nonzero homogeneous scalar has analytic rank one.

### Recovery of projections

Use the row \(W_n\) of the orthonormal basis of \(H_n\) divided by \(\sqrt{d_n}\), and its diagonal copies as needed.
It is a coisometry over \(N\).
In the homogeneous case write \(P_n,R_n\) for the kernel and range projections of \(X_n\) and \(P,R\) for those of \(X\).
Then
\[
     W_n P_n W_n^*\ \uparrow\ P,\qquad
     W_{n+m}R_n W_{n+m}^*\ \uparrow\ R .                            \tag{2}
\]
These are increasing positive contractions, with trace norm errors at most
\(\alpha(X)(d_{n+m}/d_n-1)\).
The graph projection also has such a monotone approximation with trace norm error at most \(p(1-d_n/d_{n+m})\), where \(p\) is the number of columns.
It uses the graph of \(\sqrt{d_{n+m}/d_n}\,X_n\) and the two coisometries of (2) on the respective rows.

For the third family, including conjugates, use the square sections \(T_n(X)\) in the degree coordinate, truncating the output of multiplication orthogonally to \(H_n\).
Rectangular outer matrix sizes are unchanged.
Take any fixed finite list of expressions in polynomial matrices using sums, products, adjoints, matrix formation and relative inverses \(Y^\dagger\).
The relative inverse acts by the inverse from the range back to the initial space and by zero on the range complement, in the affiliated algebra.
Evaluate the expressions on the sections in \(L^0(M)\), and on the original matrices in \(L^0(N)\).

* The ranks of the section expressions divided by \(d_n\) converge to the ranks of the corresponding expressions over \(N\).
* Take the kernel, range and graph projections of all the expressions.
  Every joint \(*\)-moment with fixed scalar matrices inserted converges to the corresponding observation over \(N\), using the factor \(1/d_n\) on the section traces.
  Here the scalar matrices on sections act identically in the degree coordinate.
  The projections onto graphs refer to the closed operators, including those whose norms are unbounded.
* For each fixed expression and moment the error is \(O((n+1)^{-1})\).

If an inverse exists over \(N\), the statement includes approximation of that inverse by relative inverses on the sections.
Individual square sections may be singular.
No norm bound on the inverses is required.

## Argument

### Polynomial evaluation

We recall the [crossed product realization used in C540](Yin_C_A0540_v1.md#crossing-an-event-boundary).
On finite sums \(\sum_g f_g g\) the trace integrates \(f_1\), and the squared trace Hilbert norm is \(\sum_g\|f_g\|_2^2\).
Invariance gives traciality.
The commuting left and right regular actions on the trace Hilbert space give the faithful normal trace on the left von Neumann algebra, with \(M\) included normally and with its trace.
In particular
\[
                 \mathrm t(fa)=\left(\int_\Omega f\right)\mathrm t(a)
                 \qquad(f\in L^\infty(\Omega),\ a\in M)
\]
by normality and the formula on group elements.
Normal inclusions preserve polar and spectral calculus and act on affiliated elements by bounded fractions, as in [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).

The sphere measure has full support.
Holomorphic polynomials restrict injectively, by separating homogeneous parts under scalar rotations and then using homogeneity.
For the mixed polynomials the real and imaginary parts are \(2r\) real variables.
Division by the sphere equation, monic quadratic in the last variable, gives a remainder of degree at most one in that variable.
If the polynomial vanishes on the sphere the remainder vanishes at both roots over each point inside the open ball in the other variables.
Thus its two coefficients vanish identically.
This gives the mixed dimension formula by subtracting the dimension through degree \(n-2\).

For any of the spaces \(H_n\), write \(U_n\) for the row of its orthonormal basis before dividing by \(\sqrt{d_n}\).
All unitary transformations of \(V\) preserve the space and its inner product.
The sum of the squared absolute values of basis elements is therefore constant by transitivity, and has integral \(d_n\).
Consequently \(W_n=U_n/\sqrt{d_n}\) satisfies \(W_nW_n^*=1\).
For \(a\in L^0(M)\) one has
\[
                     aU_n=U_n\Phi_{H_n}(a),                         \tag{3}
\]
where \(\Phi_{H_n}\) denotes twisting by the induced unitary representation on the polynomial space.
For group elements this is the action on functions.
The bounded case follows by normality and the affiliated case by taking a bounded fraction with full denominator support.
This gives the asserted polynomial rule.
For division ring coefficients the twist has entries in \(D\) by [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column), using elimination after twisting each denominator.

For a column \(c\) of bounded coefficients in \(M\) one has \(\|U_n c\|_2^2=\sum_i\|c_i\|_2^2\) by orthonormality and the trace identity.
For finitely many affiliated coefficients take a common right denominator \(b\in M\) of full support making all \(c_i b\) bounded, for instance \(b=(1+\sum c_i^*c_i)^{-1/2}\).
Thus \(U_n c=0\) implies \(c=0\).
Using the spaces through each degree proves the claimed embeddings.
For a bounded matrix \(B\) over \(M\) of compatible size, orthonormality and cyclicity likewise give
\[
            \mathrm t(W_n B W_n^*)=\mathrm t(B)/d_n .                \tag{4}
\]
This holds with diagonal copies of the row in every outer matrix size.

### Ranks by two projections

For \(X_n\) as in (1), the multiplication equation is
\[
                             X U_n=U_{n+m}X_n                         \tag{5}
\]
over \(L^0(N)\).
In each family let \(P_n,R_n,P,R\) have the meanings in (2), and write \(\operatorname{rk}_M X_n=\mathrm t(R_n)\).
It follows that
\[
         P U_n P_n=U_n P_n,\qquad
         R U_{n+m}R_n=U_{n+m}R_n .
\]
Indeed \(X U_n P_n=0\), and for the second equality multiply (5) by \(X_n^\dagger\) on the right.
These calculations in the affiliated algebra imply bounded identities with the displayed projections.
We use relative inverses and support identities as in [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary).
We have
\[
            0\le W_nP_nW_n^*\le P,\qquad
            0\le W_{n+m}R_n W_{n+m}^*\le R .
\]
Taking traces by (4) proves (1), including the two trace norm bounds in (2).
The limits follow from the dimension formulas.

The anti-isomorphism to polynomials on the conjugate representation in [C1102 (2)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) acts here by taking adjoints, since on the conjugate sphere the coordinate functions correspond to the complex conjugates of the original coordinates.
For matrices use the transpose as well.
This preserves analytic rank by polar decomposition.
In general the polynomial algebras with affiliated coefficients obey the same rule by (3) and the invariant pairing of a unitary representation with its conjugate, first for group coefficients and then by normality and bounded fractions.

For division ring coefficients, if \(X\) has \(p\) columns and \(\alpha(X)<p\), then \(d_{n+m}\alpha(X)<p d_n\) for all sufficiently large \(n\).
The upper bound in (1) gives a nonzero kernel vector over \(D\).
Conversely an algebraic kernel vector gives a nonzero affiliated column in the kernel by injectivity of polynomial evaluation.
The left criterion follows by adjoints.
Any product of nonzero polynomials equal to zero gives the same assertion for their top homogeneous parts.
This proves the domain criterion.

### Monotonicity in homogeneous degree

For an affiliated matrix \(Y\) the range projection of \(\binom{I}{Y}\) is the graph projection.
Indeed right multiplication by \((I+Y^*Y)^{-1/2}\) gives a bounded isometry onto the graph by spectral calculus, with the same range projection.
In the homogeneous case put \(Y_n=\sqrt{d_{n+m}/d_n}\,X_n\), so that
\[
             XW_n=W_{n+m}Y_n .
\]
Thus \(W_n\oplus W_{n+m}\), with the corresponding outer copies, sends the graph into the graph of \(X\) in the sense of the support calculation after (5).
The evaluated projection is a positive contraction below the graph projection.
By (4) its trace is at least \(p d_n/d_{n+m}\), as the graph of \(Y_n\) has trace \(p d_n\).
This gives the stated trace norm bound.

The row \(W_n\) is an orthonormal basis row for the symmetric tensor metric.
In fact the diagonal identity \(\sum_i |(W_n)_i(\ell)|^2=\|\ell\|^{2n}\) follows by homogeneity off the sphere.
Comparing coefficients of monomials in the coordinates and their conjugates gives the same Gram matrix as for the monomials \(\sqrt{n!/\alpha!}\,\ell^\alpha\) with \(|\alpha|=n\).
These form the basis coming from orthonormal symmetric tensors.
In this metric multiplication by an added letter is the coisometry
\[
                  L_n:\operatorname{Sym}^n V\otimes V
                                  \rightarrow\operatorname{Sym}^{n+1}V
\]
of symmetrization.
In these bases \(Y_n\) is the multiplication matrix.
Associativity, including the rule (3) for coefficients, gives
\[
                    Y_{n+1}L_n=L_{n+m}\Phi_V(Y_n).
\]
Here and below use the required diagonal copies, and apply the twist entrywise.

For the kernel, range or graph projection \(B_n\) of \(Y_n\), take \(L\) to be \(L_n,L_{n+m}\) or their direct sum, respectively.
The last identity gives
\[
                  \operatorname{lp}(L\Phi_V(B_n))\le B_{n+1}.
\]
For the kernel multiply on the right by its twisted projection.
For the range use \(\Phi_V(Y_n^\dagger)\), and for the graph apply \(L\) to the twisted column \(\binom{I}{Y_n}\).
Consequently \(L\Phi_V(B_n)L^*\le B_{n+1}\).
If \(W\) is the corresponding evaluation at level \(n\), and \(W'\) that at level \(n+1\), one has
\[
             W'L=W(I\otimes W_1),\qquad
             (I\otimes W_1)\Phi_V(B_n)=B_n(I\otimes W_1).
\]
The first formula multiplies the basis functions by the last letter and the second is (3).
Thus \(W B_n W^*\le W' B_{n+1}(W')^*\).
The trace norm bounds and faithfulness of the trace identify the increasing limits, proving (2) and the graph assertion.

### Sections with conjugates

For the rest use the third family \(H_n\) of the statement.
For a fixed matrix \(A\) of degree at most \(m\), let \(T_n(A)\) be its multiplication matrix followed by the coordinate projection from \(H_{n+m}\) onto \(H_n\).
This definition is independent of \(m\) above the degree.
We have exact adjoints
\[
                         T_n(A^*)=T_n(A)^*.                          \tag{6}
\]
To see this first take bounded coefficients in \(M\).
The trace Hilbert inner product on polynomial columns with coefficients in \(M\) is the ordinary column inner product from the trace, by the calculation before (4).
The action of the section and its proposed adjoint on these columns are therefore paired by the trace identity for multiplication by \(A\) and \(A^*\).
This proves (6) by density of such coefficient columns in their trace Hilbert space.
For general \(A\), choose a common denominator \(b\in M\) on the right so that \(A b\) has bounded coefficients.
The scalar space \(H_n\) and its orthogonal complement inside each larger \(H_j\) are invariant under \(Q\).
Thus the associated projections intertwine the twists, also for affiliated coefficients.
In particular
\[
    T_n(A b)=T_n(A)\Phi_{H_n}(b),\qquad
    T_n(b^* A^*)=\Phi_{H_n}(b)^* T_n(A^*).
\]
Apply (6) for \(A b\) and cancel the full-support factor.

### Projections from equations

We give a common approximation argument for the expressions of the statement.
Use affiliated columns throughout the equations.
For a matrix \(Y\), its graph relation consists of pairs \(x,y\) with \(y=Yx\), and its kernel and range are given by setting \(y=0\) or taking the output coordinates.
The associated projections are obtained by taking the ranges of the corresponding solution matrices.
This uses the graph description above and the identity that the image of an affiliated matrix on affiliated columns equals the image of its range projection, by its relative inverse.

Every relation needed here has the form
\[
                     \pi(\ker L)                                    \tag{7}
\]
with \(\pi\) selecting a list of coordinates and \(L\) one matrix of linear equations whose entries are formed by scalar linear combinations of the original polynomial entries, their adjoints and constants.
In particular no product of two original entries is necessary in an equation.
For sums, products and matrix formation introduce variables for the intermediate columns and use the defining equalities.
Push adjoints to the original entries using \((Y^\dagger)^*=(Y^*)^\dagger\).
For \(y=Y^\dagger x\) impose
\[
                    y=Y^*z,\qquad Y^*(Yy-x)=0
\]
with an auxiliary \(z\), expanding each operation with intermediate columns.
These equations say that \(y\) lies in the initial space of \(Y\) and \(Yy\) is the projection of \(x\) on its range, which uniquely determine \(y\).
This verifies (7) for the actual expression and also for the section expressions, the latter with \(T_n(L)\) in place of \(L\) by (6).
The equations use only relative inverses in interpreting the expressions.

Write \(P\) for the projection of (7).
Take \(m\) at least the degree of \(L\), and first use all output rows through \(n+m\) in \(L_n\).
Let \(Q_n\) be the projection onto \(\pi(\ker L_n)\), selecting whole degree blocks.
For \(L'=\binom{L}{\pi}\), elementary rank additivity on projecting the range of \(L'\) onto its first coordinates gives
\[
  \mathrm t(P)=\operatorname{rk}L'-\operatorname{rk}L,\qquad
  \mathrm t(Q_n)=\operatorname{rk}L'_n-\operatorname{rk}L_n.
\]
Indeed the kernel of this projection in the range is the selected image on the kernel of \(L\).
The fixed scalar coordinates for \(L'_n\) enter \(H_{n+m}\) by the isometric inclusion of \(H_n\), which does not change this dimension.
The same argument is also obtained by subtracting the two nullities.
By (5), \(W_n\) takes the selected coordinates into (7) since it intertwines coordinate selection.
Taking the range projection after selection therefore gives
\[
       D_n=W_n Q_n W_n^*\le P,\qquad
       0\le \mathrm t(P-D_n)\le
             \operatorname{rk}_N(L)\epsilon_n,\qquad
       \epsilon_n=d_{n+m}/d_n-1.                                    \tag{8}
\]
Here the trace estimate uses (4) and (1) on \(L,L'\).

Now remove the rows above degree \(n\) to obtain the projection \(Q_n'\) from \(T_n(L)\).
The solution space and its selected image can only increase.
If \(L\) has \(b\) rows, the dimension gained on selection is at most that gained in the kernel, hence
\[
          Q_n\le Q_n',\qquad \mathrm t(Q_n'-Q_n)/d_n\le b\epsilon_n .
                                                                    \tag{9}
\]
The dimension formula gives \(\epsilon_n=O((n+1)^{-1})\) for each fixed \(m,r\).
This proves convergence of the normalized ranks, using the range relation.

### Joint moments

Fix a word in the projections from finitely many relations and fixed scalar matrices.
Pad by zeros in common outer sizes, or multiply different sizes using the indicated scalar matrices.
Choose \(m\) large enough for all the systems.
Replacing \(Q_n'\) by \(Q_n\) for each relation costs \(O(\epsilon_n)\) in normalized trace by (9), telescoping against uniformly bounded factors.
Write \(W=W_n\) with the appropriate outer copies.
By (4) we may compute the normalized trace by placing \(W\) and \(W^*\) at the ends of the product.
The inserted scalar matrices intertwine these rows exactly, and also intertwine the copies of \(W^*W\).

Insert \(I=W^*W+(I-W^*W)\) between successive projection factors, and expand.
The term with only \(W^*W\) gives the product of the compressed operators \(D_n\) and the scalar matrices.
Its trace differs from the desired one by \(O(\epsilon_n)\) by (8) and telescoping.
In each remaining term take the first and last occurrences of \(I-W^*W\).
They yield factors \(WQ_n(I-W^*W)\) and \((I-W^*W)\widetilde Q_n W^*\) for two of the projections.
If the occurrences coincide, split this projection into its square.
These two factors have squared trace Hilbert norms bounded by \(O(\epsilon_n)\), since for each relation
\[
                \|WQ_n(I-W^*W)\|_2^2
                      =\mathrm t(D_n-D_n^2)\le\mathrm t(P-D_n).
\]
This uses \(0\le D_n\le P\).
All intervening factors are uniformly bounded, so Cauchy–Schwarz bounds the trace of the term by \(O(\epsilon_n)\).
There are only finitely many terms for a fixed word.
This proves the joint estimates for the actual projection observations, with no passage through continuity of taking a kernel.

## Current assessment

[Selected decision](#decision-reviewed-sphere-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:11 |
| status | open |
| reason | The sphere evaluation, monotone projection recovery and joint rational approximation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete groups, unitary representations, the three degree conventions, division ring consequences, projection limits and rates for the section expressions. |
| argument | [Evaluation and ranks](#polynomial-evaluation) | Injectivity on affiliated columns, constant diagonal, intertwining, both bounds in (1), reversal and the domain criterion. |
| argument | [Monotonicity](#monotonicity-in-homogeneous-degree) | The metric change, compatibility of multiplication, three projection comparisons and trace norm errors. |
| argument | [Mixed sections](#sections-with-conjugates) | Exact adjoints, linear presentations for relative inverses, two nullities, boundary ranks and all joint moments. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Tracial crossed product realization, normal inclusion of the group algebra and support identities for relative inverses. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Unitary twists on the affiliated and division algebras, clearing denominators and reversal. |
| dependency | [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra, polar data and spectral calculus in a finite tracial algebra. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Comparison to generic rank bounds in ordinary polynomial models. |
| support | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph observations for affiliated families and the role of inverse graphs. |

### Decision reviewed-sphere-sections

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:33 |
| status | proved |
| reason | The coisometric evaluation bounds both supports, symmetrization gives monotonicity and the degree boundary in a fixed projected system has relative size of order one over the degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete groups, unitary representations, the three degree conventions, division ring consequences, projection limits and rates for the section expressions. |
| argument | [Evaluation and ranks](#polynomial-evaluation) | Injectivity on affiliated columns, constant diagonal, intertwining, both bounds in (1), reversal and the domain criterion. |
| argument | [Monotonicity](#monotonicity-in-homogeneous-degree) | The metric change, compatibility of multiplication, three projection comparisons and trace norm errors. |
| argument | [Mixed sections](#sections-with-conjugates) | Exact adjoints, linear presentations for relative inverses, two nullities, boundary ranks and all joint moments. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Tracial crossed product realization, normal inclusion of the group algebra and support identities for relative inverses. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Unitary twists on the affiliated and division algebras, clearing denominators and reversal. |
| dependency | [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra, polar data and spectral calculus in a finite tracial algebra. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Comparison to generic rank bounds in ordinary polynomial models. |
| support | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph observations for affiliated families and the role of inverse graphs. |
| review | [R1069](../audits/reviews/Yin_R_A1069_v1.md#finding) | All three sphere comparisons, homogeneous monotone graph limits, formal domain criterion and mixed section estimates for systems with relative inverses. |
