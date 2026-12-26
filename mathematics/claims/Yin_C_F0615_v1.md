---
author: Yin
---

# Spectral growth on all rank strata of Moore–Penrose expressions

For deterministic estimates about [rational spectra](../tasks/Yin_T_F0012_v4.md#axis-b-operators) it matters how a formula is evaluated at a singular denominator.
Here every inverse symbol is interpreted as the Moore–Penrose inverse, at every matrix size.
The formula itself is fixed, including the placement of these symbols.

<a id="statement"></a>
## Finite tests and a bound on the eigenvalue tails

Let \(T\) be a matrix expression in \(g\ge1\) Hermitian letters built from constant complex matrices, the letters, adjoints, sums, products and Moore–Penrose inverses of compatible rectangular expressions.
At size \(n\), a constant acts by its tensor product with the identity on the site space \(\mathbb C^n\).
The letters themselves are one-channel matrices and the output has square channel order \(m\ge1\).
Block matrices are included by using constant inclusions and projections.
No free invertibility assumption is needed.

For a subexpression \(P\) of channel size \(a\times b\) define the cost \(d(P)\) as \(a+b\) plus the costs of its immediate subexpressions, counted with repetition and counting the child of a Moore–Penrose symbol three times.
Set \(d=d(T)\), \(\|X\|=\max_j\|X_j\|\) using operator norms, and let \(\rho\) be spectral radius.
The function
\[
      F(t)=\sup\big(\{1\}\cup\{\rho(T(X)):\ \|X\|<t\}\big),\quad t>0, \tag{1}
\]
over all finite Hermitian tuples is **unchanged** if the sizes are restricted to \(1,\ldots,d\).
If \(F(t)=\infty\) for some finite \(t\), a sequence at one such size witnesses it.
Otherwise there is a least exponent \(\gamma\ge0\) such that at every size
\[
                   \rho(T(X))\le C(1+\|X\|)^\gamma.                   \tag{2}
\]
It is rational, the bound is attained at that exponent, and \(F(t)\) is comparable to \(t^\gamma\) on \(t\ge1\).
The alternatives and exponent have finite real polynomial tests with the original coefficients as parameters.

In the second case there are constants \(C_1,C_2>0\) such that at every size and \(u\ge1\)
\[
 \sum_{\lambda\in\operatorname{spec}T(X)}
            \log^+\frac{|\lambda|}{C_1 u^\gamma}
        \le C_2 \sum_{j,l}\log^+\frac{s_l(X_j)}u .                   \tag{3}
\]
Eigenvalues are counted with algebraic multiplicity, singular values with multiplicity and \(\log^+0=0\).
For (3) the constants are independent of all intermediate ranks and nonzero singular values.

There is also a finite test with a commuting part.
Let \(\mathcal A\subset\mathbb R^g\) be semialgebraic with \(0\in\mathcal A\), let \(A\) range over commuting Hermitian tuples with joint values in \(\mathcal A\), and put \(X=A+Y\).
In (1) use \(\|Y\|<t\) and in (2) use \(\|Y\|\) on the right.
The assertions about (1) and (2) hold with size bound \(((2g+1)d)^2\).
The [bounded comparison](#comparison) holds for this test as well.
We assert (3) here for the original norm test.

<a id="argument"></a>
## Actions on finitely many vectors

Call a channel vector a list of site vectors, one per channel.
For any subexpression \(P\) and either one of the equations
\[
                           P(X)v=w,\qquad P(X)^*v=w,                 \tag{4}
\]
holding in the original space, there is a list of at most \(d(P)\) site vectors, including the components of \(v,w\), with the following property.
Compressing the letters orthogonally to any subspace containing the list preserves the chosen equation exactly.
More generally, on the span \(U\) of the list and the spaces \(X_j U\) use a common isometry \(J\) to another site space.
If \(X'_j Jv_0=JX_jv_0\) for every \(v_0\in U\), then the corresponding equation holds with \(J\) applied to all its site components.
Orthogonal compression needs only the list itself since the equations used at the leaves may simply be projected.

For constants and letters record the two vectors.
For an adjoint exchange the choices in (4), for a sum record the two separate results and for a product record the intermediate vector, recursively recording the corresponding child equations.
For a Moore–Penrose symbol with child \(L\) the required assertion for \(w=L^\dagger v\) is equivalent to existence of \(r,b_0\) with
\[
                      Lw=v-r,\qquad L^*r=0,\qquad L^*b_0=w.         \tag{5}
\]
Indeed \(Lw\) must be the orthogonal projection of \(v\) onto the range of \(L\), and \(w\) the unique solution in \((\ker L)^\perp\).
For the adjoint choice use \(L^*\) in place of \(L\), by the singular bases.
Each of the three displayed equations uses the same child.
Recording those three equations recursively and adding the original pair \(v,w\) uses at most the stated cost.
This proves both preservation assertions by induction, including zero vectors and singular rank strata.

Apply this construction to \(T(X)v=\lambda v,\ v\ne0\).
Orthogonal compression preserves the eigenvalue and does not increase any input norm, proving the bound for (1).
For the commuting variant take \(E=U+\sum_j(A_j U+Y_j U)\).
The [weighted row selection](Yin_C_F0611_v1.md#weighted) on \(E\) gives the isometry \(J\) and a tuple \(X'=A'+Y'\) on at most \((\dim E)^2\) sites with \(A'\) retaining selected joint values, \(\|Y'\|\le\|Y\|\), and both actions preserved on \(U\).
This gives the second size bound.
All the equations, including (5), are polynomial in real and imaginary parts.
For the commuting test use diagonal \(A\) and test its site values separately.
The strict input bounds are real polynomial tests by positive definiteness.
Thus [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) gives the finite tests of finiteness for all \(t>0\) and the semialgebraic graph of each finite supremum, using the least upper bound property.
The [two leading monomial argument](Yin_C_F0591_v2.md#growth) applies to these nondecreasing functions bounded below by one.
In brief, on the graph some nonzero polynomial in its sign description vanishes.
The largest term must be comparable to a different term, forcing comparability of \(F(t)\) with one of finitely many rational powers for large \(t\).
Each comparison set is semialgebraic, so one contains a final interval.
The bound at this power follows by taking \(t\) one more than the input norm being tested, and the lower comparison gives minimality.
All tests can be made with [real parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) by branching on vanishing coefficients.

<a id="difference"></a>
## Preserving the determinant ratio for a change of small rank

Let \(X,Y\) be two Hermitian tuples of the same size, with \(X_j-Y_j\) supported on a common site subspace \(H\) of dimension \(k\ge1\).
Thus with inclusion \(J_H\) we have \(X_j-Y_j=J_H Z_j J_H^*\).
For \(T_X=T(X), T_Y=T(Y)\) one has
\[
           T_X-T_Y=\sum_{i=1}^{b} L_i\Delta_i R_i=U_0 V_0,           \tag{6}
\]
where \(b\) is fixed, each \(\Delta_i\) is one letter difference, and \(L_i,R_i\) are fixed expressions in the two tuples.
An empty sum may use a zero coefficient.
In the last product concatenate the blocks \(L_i J_H\) horizontally and stack the blocks \(Z_{j(i)}J_H^*R_i\) vertically, with \(j(i)\) the changed letter.
This uses \(bk\) intermediate coordinates.
To prove the expansion, telescope sums and products and take adjoints.
At an inverse node use, with \(\Delta=P-Q\) for two matrices of the same rectangular shape,
\[
   P^\dagger-Q^\dagger
       =-P^\dagger\Delta Q^\dagger
       +P^\dagger(P^\dagger)^*\Delta^*(I-QQ^\dagger)
       +(I-P^\dagger P)\Delta^*(Q^\dagger)^* Q^\dagger .               \tag{7}
\]
Indeed the second term is \(P^\dagger(I-QQ^\dagger)\) by the two range projections, and the third is \(-(I-P^\dagger P)Q^\dagger\).
Adding the expanded first term gives the identity.
Use the child expansion for \(\Delta\) and its adjoint and absorb signs into the exterior expressions.
This proves (6) on every pair of rank strata.

Set \(f_X(z)=\det(I-zT_X)\).
Fix one \(z\) with \(f_Y(z)\ne0\).
There is a compression to at most \(c k\) sites, with \(c\) depending only on the expression, such that
\[
             \frac{f_X(z)}{f_Y(z)}
                      =\frac{f_{X'}(z)}{f_{Y'}(z)}
                    \quad\text{provided }f_{Y'}(z)\ne0,              \tag{8}
\]
where \(X',Y'\) are the simultaneous orthogonal compressions.
Indeed keep a basis of \(H\) and use (4) with both tuples to retain \(L_i J_H\) and \(R_i^*J_H\) on this basis.
Also keep the components of each column of
\(W=(I-zT_Y)^{-1}U_0\) and use (4) for \(T_Y\) on each such column.
This takes \(O(k)\) site vectors in total.
In the compression, \(X'_j-Y'_j\) is still supported on \(H\) with the same \(Z_j\).
Hence the columns of \(U_0\) and of \(V_0^*\) are unchanged in the smaller space by (6).
The system for \(W\) is preserved, and when \(f_{Y'}(z)\ne0\) it determines the same solution.
Now both ratios are \(\det(I_{bk}-zV_0 W)\) by the [rectangular determinant identity](Yin_C_F0591_v2.md#ratio).
For \(z=0\) the construction also applies.

In the commuting version with the same \(A\) on both sides, the same ratio can be preserved on at most \(c' k^2\) sites by weighted row selection.
In detail, if \(X=A+D,\ Y=A+E_0\), use the selected span \(U\) of the lists and enlarge it by the images under all \(A_j,D_j,E_{0,j}\).
Compress both perturbations to this enlarged space and then transport by its isometry, retaining the selected joint values for the commuting part.
The new difference is supported on the isometric image of \(H\) with the same coefficients, since the isometry is common.
The factor actions and the equation for \(W\) are transported by (4), proving (8) again.
Neither perturbation norm increases.

<a id="comparison"></a>
## Comparison inside a bounded perturbation ball

Assume (2) for the commuting test and let \(X=A+D,\ Y=A+E_0\) with \(\|D\|,\|E_0\|\le t\).
Write \(\ell=\sum_j\operatorname{rank}(X_j-Y_j)\).
For a constant \(C_3\) depending only on the expression we have
\[
    \left|\log|f_X(z)|-\log|f_Y(z)|\right|\le C_3\ell
            \qquad\left(|z|\le [2C(1+3t)^\gamma]^{-1}\right).         \tag{9}
\]
Replace the difference one letter at a time and within each letter one nonzero rank-one term at a time in its spectral decomposition.
Every partial difference has norm at most \(2t\) per letter, so all these tuples have perturbation norm at most \(3t\).
For each consecutive pair use (8) with \(k=1\) and the common commuting part.
The two original and two reduced characteristic determinants are nonzero by (2).
Each of the reduced determinants is a product of at most \(mc'\) factors with moduli in \([1/2,3/2]\).
Thus the absolute log difference for this step is at most \(mc'\log 3\).
Summation proves (9), without requiring continuity of any inverse at a change of rank.

<a id="iteration"></a>
## The original norm test

Return to (2) for the original norm.
Apply the [iteration of the determinant bound](Yin_C_F0591_v2.md#iteration) using (8) without a completion error.
Here are the details.
Put \(A=2C\,3^\gamma\) with \(C\ge1\) and
\[
       M_X(u)=\sum_\lambda\log^+\frac{|\lambda|}{Au^\gamma},\qquad
       H_X(u)=\sum_{j,l}\log^+\frac{2s_l(X_j)}u,\qquad
       k_X(u)=\sum_j\#\{l:s_l(X_j)>u\}.
\]
Induct on the least nonnegative integer \(d_0\) with \(\|X\|\le 2^{d_0}u\), to prove \(M_X(u)\le C_4 H_X(u)\).
The base \(d_0=0\) follows from (2).
Otherwise set the eigenvalues of each input of modulus greater than \(u\) to zero to obtain \(Y\).
The differences are supported on the sum of their deleted subspaces of dimension \(k\le k_X(u)\).
On \(|z|=(Au^\gamma)^{-1}\) both \(Y\) and its compressions have output spectral radii at most \(Au^\gamma/2\).
Use (8) at each such \(z\) with its own subspace.
The lower bound on \(|f_{Y'}(z)|\) is \(2^{-mck}\), and
\[
        \log|f_{X'}(z)|\le mck\log(1+2^\gamma)+M_{X'}(2u)
\]
by \(1+2^\gamma v\le(1+2^\gamma)\max(1,v)\).
Since \(\|X'\|\le\|X\|\), induction applies to the last term.
Each singular value of a compression is at most the corresponding original one by compressing a rank approximation.
Thus \(H_{X'}(2u)\le H_X(2u)\).
The pointwise bound on the log ratio is now independent of the compression.
The [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) gives
\[
             M_X(u)\le mc\log(2(1+2^\gamma))k_X(u)+C_4 H_X(2u),
\]
since the circular average for \(Y\) vanishes.
An isolated zero of the numerator on the circle causes no problem for this integral.
Every deleted direction contributes \(\log 2\) to \(H_X(u)-H_X(2u)\), with all other contributions nonnegative.
Choosing \(C_4\ge mc\log(2(1+2^\gamma))/\log2\) closes induction.
Replacing \(u\) by \(2u\) proves (3).

## Current assessment

[Selected decision](#decision-compression-reviewed)

## Assessment history

### Decision compression-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:59 |
| status | open |
| reason | The vector equations and one-level ratios on arbitrary rank strata, and the resulting spectral bounds, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounds](#statement) | Both finite tests for expressions with nested Moore–Penrose inverses, and the tail inequality for the original norm. |
| argument | [Preserving actions](#argument) | Whole argument beginning with the cost for simultaneous vector equations. |
| support | [Difference](#difference) | Exact ratio on two rank strata with no rank constraints on the compressed pencils. |
| support | [Bounded comparison](#comparison) | The logarithmic comparison (9) on bounded perturbations of a common commuting tuple. |
| support | [Iteration](#iteration) | The spectral tails in (3). |
| support | [rational spectra](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for fixing the realization and rank convention. |
| dependency | [weighted row selection](Yin_C_F0611_v1.md#weighted) | An isometry preserving the indicated actions with commuting components selected from the original tuple. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order definability of finiteness and of the supremum graph using real coordinates. |
| dependency | [two leading monomial argument](Yin_C_F0591_v2.md#growth) | Finite list of rational powers, eventual comparison and attainment of the least one. |
| dependency | [real parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real coefficient tests including all degenerate specializations. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | The identity for products of compatible rectangular maps. |
| dependency | [iteration of the determinant bound](Yin_C_F0591_v2.md#iteration) | Iteration at a single spectral level and the logarithmic cutoff functions. |
| dependency | [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) | Jensen average of each characteristic factor including a zero on the circle. |

### Decision compression-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:06 |
| status | proved |
| reason | The independent review verifies the action count, the ratio on different rank strata, the rank-one comparison and the tail iteration. I also checked the cited formula in Li for the attribution requested by the reviewer. The direct calculation in (7) remains the proof used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounds](#statement) | Both finite tests for expressions with nested Moore–Penrose inverses, and the tail inequality for the original norm. |
| argument | [Preserving actions](#argument) | Whole argument beginning with the cost for simultaneous vector equations. |
| support | [Difference](#difference) | Exact ratio on two rank strata with no rank constraints on the compressed pencils. |
| support | [Li, Lemma 13, p. 196](../literature/pdf/Li09.pdf#page=8) | Attribution for (7), proved directly here. Take \(b=P,\ a=Q\) and exchange the last two summands. For rectangular matrices embed both as the upper right block of a square matrix with all other blocks zero. Each Moore–Penrose inverse then has just the opposite block, and the lower left block of the identity gives (7). No rank equality is imposed. Li credits the matrix version to Wedin. |
| support | [Bounded comparison](#comparison) | The logarithmic comparison (9) on bounded perturbations of a common commuting tuple. |
| support | [Iteration](#iteration) | The spectral tails in (3). |
| support | [rational spectra](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for fixing the realization and rank convention. |
| dependency | [weighted row selection](Yin_C_F0611_v1.md#weighted) | An isometry preserving the indicated actions with commuting components selected from the original tuple. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order definability of finiteness and of the supremum graph using real coordinates. |
| dependency | [two leading monomial argument](Yin_C_F0591_v2.md#growth) | Finite list of rational powers, eventual comparison and attainment of the least one. |
| dependency | [real parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real coefficient tests including all degenerate specializations. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | The identity for products of compatible rectangular maps. |
| dependency | [iteration of the determinant bound](Yin_C_F0591_v2.md#iteration) | Iteration at a single spectral level and the logarithmic cutoff functions. |
| dependency | [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) | Jensen average of each characteristic factor including a zero on the circle. |
| review | [Independent review](../audits/reviews/Yin_R_F0617_v1.md#finding) | Independent review of the finite spectral tests and tails for nested Moore–Penrose expressions. |
