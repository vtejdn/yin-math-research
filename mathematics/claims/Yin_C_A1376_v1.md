---
author: Yin
---
# A rank formula for matrices with infinite cyclic lamps on a regular orbit

Replacing a finite cyclic lamp by an infinite one can destroy the kernel of a group-ring matrix.
We determine the resulting rank when each lamp variable occurs between one column and one row over the acting group.
The answer is the least of finitely many ranks over that group.
Several functions of the **same** lamp are allowed, with a necessary and sufficient condition on their joint law for the formula to hold for all coefficients.
For larger blocks we identify a necessary obstruction using the rational dependence of finite-dimensional observations of the kernel on finitely many lamps.

I obtained this project deduction as a delegated researcher for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The question is whether a rank defect from finite lamps can survive in a torsion-free wreath product.
The [specialization comparison of C468](Yin_C_A0468_v1.md#group-ring-consequences) gives one direction.
Here changing a single lamp affects only a finite-dimensional part of the operator.
An alternative between a row and a column at one position then holds simultaneously on the whole orbit.
This replaces the variation of free letters in [C976](Yin_C_A0976_v1.md#variation-of-free-generators).
With trivial \(\Gamma\) and zero constant term, the minimum below becomes the [rank-one matroid intersection formula recalled by Gurvits](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property).

## Statement

### A single column and row for each function

Let \(\Gamma\) be a countable discrete group and
\[
       W=K\rtimes\Gamma,\qquad K=\bigoplus_{g\in\Gamma}\mathbb Z^d,
                  \qquad d\ge1 ,
\]
where \(\Gamma\) acts by left translation on the sites.
Write \(u=(u_1,\ldots,u_d)\) for the commuting generators at the identity site.
We use left convolution and the trace at the identity, summed over matrix diagonals.
Rank is the trace of the projection onto the closure of the range.
Allow coefficients in the group von Neumann algebra \(\mathcal N(\Gamma)\).

Take \(k\ge1\) bounded Borel functions \(f_i\) on \(\mathbb T^d\) and set \(D_i=f_i(u)\) by joint spectral calculus.
For \(A\) of size \(m\times n\), columns \(B_i\) of height \(m\) and rows \(C_i\) of length \(n\), all over \(\mathcal N(\Gamma)\), put
\[
                    T=A+\sum_{i=1}^k B_i D_i C_i .
\]
For \(S\subseteq\{1,\ldots,k\}\) concatenate the \(B_i\) for \(i\in S\) horizontally into \(B_S\) and the \(C_i\) for \(i\notin S\) vertically into \(C_{S^c}\).
Use empty blocks when appropriate.

The following two assertions are equivalent for any fixed \(\Gamma\).

1. For all sizes and coefficients,
   \[
        \operatorname{rk}_W T
          =\min_S \operatorname{rk}_\Gamma
                    \begin{pmatrix} A&B_S\\ C_{S^c}&0 \end{pmatrix}.       \tag{1}
   \]
2. For every \(\lambda\in\mathbb C^k\) and \(H\in M_k(\mathbb C)\),
   \[
        \det\!\left(I_k+\operatorname{diag}(f_i(x)-\lambda_i)H\right)
                  \ne0 \quad\text{for Haar-almost every }x\in\mathbb T^d .
                                                                         \tag{2}
   \]
   The exceptional set can depend on \(\lambda,H\).

The minimum always bounds the rank from above.
Necessity of (2) already holds if one requires (1) only for numerical coefficients.
A sufficient condition for rational functions \(f_i\) is linear independence over \(\mathbb C\) of the \(2^k\) rational functions
\[
                          \prod_{i\in S} f_i .
\]
In particular one can take the coordinate functions of independent lamps or the monomials \(x^{v_i}\) of one torus variable \(x\) when the subset sums of the \(v_i\in\mathbb Z^d\) are distinct.
For \(d=1\) this includes \(x,x^2,x^4,\ldots,x^{2^{k-1}}\).

There is a group-ring version for rational functions even with poles.
Let \(f_i=a_i/b_i\) for Laurent polynomials with \(b_i\ne0\), and assume (2) on their common domain of definition up to null sets.
With \(B\) the matrix of all columns and \(C\) the matrix of all rows,
\[
       \operatorname{rk}_W
       \begin{pmatrix}
           A&B\operatorname{diag}(a_i(u))\\
           C&-\operatorname{diag}(b_i(u))
       \end{pmatrix}
       = k+\min_S \operatorname{rk}_\Gamma
                  \begin{pmatrix} A&B_S\\ C_{S^c}&0\end{pmatrix}.          \tag{3}
\]
In (1) for Laurent polynomials and in (3), coefficients over \(\mathbb C\Gamma\) give matrices over \(\mathbb CW\).
Thus if the matrix has nonintegral rank or nullity, a matrix on the **acting group** already has nonintegral rank and nullity.
For torsion-free \(\Gamma\) this applies to A0001.
For recursively presentable torsion-free \(\Gamma\), both groups embed in the finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group), so this obstruction persists in that test for A0004.

### Finite-dimensional images of the kernel

In Fourier coordinates on \(K\), write \(\omega=(x_g)_{g\in\Gamma}\) for independent Haar variables on \(\mathbb T^d\), with the indexing chosen so that \(D_i\) acts on \(\ell^2(\Gamma)\) by multiplying at \(g\) by \(f_i(x_g)\).
Let \(Y\) be any finite matrix over the unital algebra generated by \(\mathcal N(\Gamma)\) and the bounded rational functions of \(u\).
Bounded here allows changes on Haar-null sets.
This includes all finite group-ring matrices over \(W\) and allows arbitrary repetitions of the lamps.
Use \(Y(\omega)\) for its operator on the Fourier fiber with \(n\) inputs.
For every fixed bounded linear map \(F:\ell^2(\Gamma)^n\to\mathbb C^s\), the orthogonal projection onto
\[
                       V(\omega)=F\ker Y(\omega)                         \tag{4}
\]
is almost everywhere a matrix of rational functions of finitely many coordinates \(x_g\).
The finite set may depend on \(Y,F\).
In particular \(\dim_{\mathbb C} V(\omega)\) is almost surely constant.

For group-ring matrices and finitely supported observations one can also use [C505 (2)](Yin_C_A0505_v1.md#statement) on the support of a conditional expectation.
Indeed \(F\) then reads the identity coordinate after a group-ring matrix \(L\) on \(\Gamma\).
Apply that result to the projection onto the closure of \(L\ker Y\), which is the range projection of \(L\pi_{\ker Y}\) in the regular closure.
Its expected support over the abelian base reads precisely the image in (4), since this image is finite-dimensional and hence closed.
The assertion here allows bounded convolution coefficients of infinite support and arbitrary bounded observations into a fixed finite-dimensional space.

### Repeated occurrences of a lamp

Suppose \(k\le d\), \(D_i=u_i\), and now allow \(B_i\) to have \(r_i\) columns and \(C_i\) to have \(r_i\) rows.
Use \(D_i I_{r_i}\) between them in \(T\).
For subspaces \(U_i\subseteq\mathbb C^{r_i}\), let \(B_U\) concatenate the restrictions \(B_i|_{U_i}\), and let \(C_{U^\perp}\) stack the rows of the maps \(P_{U_i^\perp} C_i\) with codomain \(U_i^\perp\), using orthonormal bases.
Here \(P_L\) is orthogonal projection onto \(L\).
Then
\[
              \operatorname{rk}_W T\le
                     \min_U\operatorname{rk}_\Gamma
                          \begin{pmatrix} A&B_U\\ C_{U^\perp}&0\end{pmatrix}.
                                                                         \tag{5}
\]
If the rank is strictly below this minimum there are \(U_i\) such that
\[
 \begin{aligned}
      Y_U&=\left[\,A+\sum_i B_i D_i P_{U_i^\perp} C_i\ \ \ B_U\,\right],
               &\operatorname{rk}_W Y_U&=\operatorname{rk}_W T,\\
      V_i(\omega)&=\{(P_{U_i^\perp} C_i\xi)(e):
                            (\xi,\eta)\in\ker Y_U(\omega)\}.
 \end{aligned}                                                         \tag{6}
\]
At least one \(V_i\) has positive dimension almost surely, yet for every \(i\) the only deterministic vector belonging to \(V_i\) almost surely is zero.
The projections onto these subspaces satisfy (4).
Strict inequality is possible in (5), even with numerical coefficients.
Thus variation of these subspaces alone does not imply nonintegral rank.

## Argument

### Fourier coordinates and rank comparisons

In the [lamp coordinates of C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site), write group elements as \(g b\) with \(b\in K\).
An origin lamp acting on the left adds the corresponding lamp at \(g^{-1}\) to \(b\).
Index that character by \(x_g\).
Group elements of \(\Gamma\) act by ordinary left translation on \(g\), so every coefficient from \(\mathcal N(\Gamma)\) acts by the same operator in every fiber.
The identity vector becomes the constant field \(\delta_e\).
Kernel and closed range projections act fiberwise by bounded spectral limits.
For example \((I+jY^*Y)^{-1}\) tends strongly to the kernel projection as \(j\rightarrow\infty\).
Ranks of constant convolution matrices are therefore unchanged.
Ranks of the other matrices use the expected identity diagonal.
Right translations on the indices \(g\) preserve the joint law of the field and commute with the constant convolution matrices.

Products have rank at most that of either factor, by inclusion of closed ranges and the polar decomposition for the adjoint comparison.
Adjoining columns in the closed range leaves rank unchanged, as does adjoining rows annihilating the kernel.
For these adjunctions the required inclusions can be checked on almost every fiber.
An invertible row or column operation preserves rank by the product inequalities.
For any \(S\) the upper bound in (1) follows from the factorization
\[
       T=[\,I_m\ \ B_{S^c}\operatorname{diag}(D_i)_{i\notin S}\,]
                \begin{pmatrix} A&B_S\\ C_{S^c}&0\end{pmatrix}
                \binom{I_n}{\operatorname{diag}(D_i)_{i\in S} C_S}.
\]
Here the notation \(C_S\) means the rows indexed by \(S\).
The corresponding factorization after splitting each \(\mathbb C^{r_i}=U_i\oplus U_i^\perp\) gives (5) since \(D_i I_{r_i}\) commutes with the two coordinate projections.
One can compute its right side with \(B_iP_{U_i}\) and \(P_{U_i^\perp}C_i\) in the full coordinate spaces, since this only adds zero columns and rows after unitary basis changes.
The tuples of orthogonal projections form a compact set.
Rank is lower semicontinuous in operator norm by the spectral limit above, as it is the supremum of the traces of \(I-(I+jY^*Y)^{-1}\).
Thus the minimum is attained.

If (2) fails, take \(m=n=k\), \(A=I_k-\operatorname{diag}(\lambda)H\), \(B=I_k\), \(C=H\).
Substituting the numbers \(\lambda_i\) for the \(D_i\) gives the identity, so each upper bound is at least \(k\).
The actual operator has rank less than \(k\) since it acts pointwise by a singular numerical matrix on a set of positive probability at \(e\).
This proves necessity.

### Finite changes of an infinite matrix

Fix a finite set of sites and freeze the others.
In the situations below the operator has the form
\[
                         L=L_0+\sum_{j=1}^a h_j b_j c_j               \tag{7}
\]
between Hilbert spaces, with \(b_j\) fixed vectors, \(c_j\) fixed bounded scalar rows and \(h_j\) functions of the unfrozen coordinates.
All fixed data may depend on the outside.
For any fixed finite-dimensional observation \(F\), every kernel vector belongs to
\[
              E=L_0^{-1}(J),\qquad J=\operatorname{span}\{b_1,\ldots,b_a\},
\]
where inverse image has its set-theoretic meaning.
On \(E\) the operator \(L\) maps to \(J\).
Take the quotient of \(E\) by
\[
              N=\ker L_0\cap\ker F\cap\bigcap_j\ker c_j .
\]
This quotient is finite-dimensional since \(L_0,F,c_j\) on \(E\) have finite-dimensional images and common kernel \(N\).
Choose representatives by a fixed linear section.
The matrix of \(L:E/N\to J\) still has form (7), and \(F\ker L\) is exactly the image under the induced \(F\) of its finite-dimensional kernel.
For any \(b\in J\), membership in the actual image of the original \(L\) is also equivalent to membership in this finite-dimensional image of \(L\).
No assertion of closed range of the original operator is required.
The actual image test is measurable for measurable bounded operator fields and fixed \(b\).
Indeed \(b\in\operatorname{ran}L\) exactly when \(\sup_{j\ge1}\langle(LL^*+I/j)^{-1}b,b\rangle<\infty\), by spectral calculus for \((LL^*)^{1/2}\) and polar decomposition.

For \(T\) each varied pair \(i,g\) contributes one term, with
\[
        h_j=f_i(x_g),\qquad b_j=B_i\delta_g,\qquad c_j\xi=(C_i\xi)(g).
\]
Under (2), any minor of the resulting finite matrix has the same almost sure vanishing or nonvanishing as with formal independent variables \(h_j\).
This also holds for minors after adjoining fixed rows or columns.
Indeed each such square matrix is constant plus terms of rank at most one with each variable appearing in just one term.
For one site, if its formal determinant is nonzero, choose numerical values \(\lambda_i\) making the matrix \(M\) invertible.
Its determinant at other values divided by \(\det M\) is
\[
                \det(I_k+\operatorname{diag}(h_i-\lambda_i)C' M^{-1} B'),
\]
where \(B',C'\) collect the restricted columns and rows, padded by zeros if needed.
This follows by eliminating either identity block in the block determinant identity \(\det(I+PQ)=\det(I+QP)\).
Condition (2) applies.
For several sites, first fix all but one at numerical values witnessing a nonzero determinant.
Almost every substitution at the first site leaves a formally nonzero polynomial in the remaining sites, witnessed by the same numerical values.
Continue by induction and Fubini using independence of the sites.
Identically zero minors stay zero throughout.

For rational functions the stated sufficient condition follows by expanding the determinant in (2), which has degree at most one in each formal variable and equals one at the formal substitution \(\lambda\).
A nonzero rational function on a torus is defined and nonzero almost everywhere, by clearing denominators and applying the one-variable polynomial root bound and Fubini successively.
For monomials, distinct exponent vectors give linearly independent characters.

### A choice between a row and a column on all translates

Fix \(i\) and use the scalar observation \(c\xi=(C_i\xi)(e)\).
The event \(c\ker T(\omega)=0\) is measurable by the kernel projection formula.
When any finite set of sites varies it is almost surely constant conditional on the outside.
Indeed it compares the finite rank in (7) with the rank after appending \(c\).
It is therefore independent of the variables in every finite set, hence of the entire product sigma algebra by generation by cylinders.
Its probability is zero or one.

If the probability is one, right translation and countability give \(C_i\ker T(\omega)=0\) almost surely.
Otherwise vary just the site \(e\), writing \(b=B_i\delta_e\).
For almost every outside, the finite matrix with formal variables has a kernel on which \(c\) is nonzero, by the minor comparisons.
Over the field of rational functions of the formal variables take a kernel vector \(v\) with \(cv=1\).
Differentiating its equation with respect to the formal variable for \(i\) gives
\[
                             L\,\partial_i v=-b .
\]
Thus adjoining \(b\) as a column does not increase the formal rank.
Using the minor comparisons **again**, now with the column appended, shows that \(b\) lies in the actual image almost surely.
This last step does not specialize any denominators of \(v\).
The argument uses the finite quotient including \(c\) as observation and \(b\) in \(J\).
Right translation gives the same conclusion for each \(B_i\delta_g\), so the entire image of \(B_i\) lies in the closed range almost surely.

Whenever a row fails to kill the kernel, append the corresponding column \(B_i\) at zero rank cost.
Subtract its product by \(D_i C_i\) from the original columns, removing that term of \(T\).
The remaining rows are extended by zeros on all appended columns.
Repeat the alternative for this new matrix, whose other coefficients still act by constant convolution.
The proof of (2) for the remaining variables just uses zero padding in the determinant test.
After at most \(k\) such steps all remaining rows kill the kernel.
Append them at zero cost and use row operations to subtract the remaining variable terms.
The result is the block matrix of (1) for the set \(S\) of appended columns.
This proves equality.

### Clearing denominators

If the quotients \(f_i\) in (3) are bounded, add \(B\operatorname{diag}(f_i(u))\) times the bottom rows to the top rows.
The resulting top blocks are \(T,0\).
The bottom right block has full rank \(k\) since the denominators are nonzero almost everywhere.
Its closed image fills the bottom output, so the total rank is \(k+\operatorname{rk}_W T\).

In general choose a nonempty open patch where all denominators are nonzero and the quotients are bounded by a fixed constant.
For each larger bound \(M\) leave a torus point unchanged wherever all quotients are defined and bounded by \(M\).
Elsewhere send it into that patch by the first possible translation in a countable dense list of torus translations.
This Borel map pulls null sets back to null sets since it uses countably many translations.
Composing all quotients with the same map preserves (2) and gives bounded functions \(f_{i,M}\).
Replace \(a_i\) in (3) by \(b_i f_{i,M}\).
The bounded calculation applies and gives the same right side for every \(M\).
The rank of the difference from the original matrix is at most \(k\) times the Haar measure of the changed set by the diagonal factorization.
This tends to zero, proving (3) by subadditivity of rank.

If \(\Gamma\) is torsion-free, projection to \(\Gamma\) and then torsion-freeness of \(K\) show that \(W\) is torsion-free.
Given a recursive presentation of \(\Gamma\), adjoin the \(d\) generators at \(e\) and require all their conjugates by words in the old generators to commute pairwise.
This presents \(W\), since the conjugate indexed by \(g\) is well defined by the old relations and these commuting generators give the inverse map from the semidirect product.
The relations can be enumerated.
Apply [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) and use the decomposition into right cosets to preserve ranks under inclusion.

### Only finitely many lamps affect a fixed observation

For \(Y\) in (4), varying a finite set of sites still gives (7) with rational \(h_j\).
Indeed each diagonal generator changes by a finite sum of scalar rational functions times single-coordinate projections.
Expand each product about fixed values at the varied sites.
Every term containing a changed factor is a rational scalar times a fixed finite-rank operator.
The rank of changing just one site is bounded by an integer \(a_0\) independent of the site and the outside, by telescoping the finitely many products.
The other factors need only be bounded.
All statements about the rational functions here ignore their null exceptional sets.

Use the finite reduction for (4).
Gaussian elimination with a nonzero maximal minor gives a rational basis of the finite kernel off a null set.
The image under \(F\) thus has a rational basis after selecting independent columns.
Its orthogonal projection is rational as well, by the inverse Gram matrix formula and complex conjugation on the torus.
This includes the zero projection.
Consequently the dimension is almost surely constant when finitely many sites vary with the others fixed.
As before it is almost surely constant without conditioning.
The projection is measurable since it is the range projection of \(F P(\omega)F^*\) for \(P(\omega)\) the projection onto \(\ker Y(\omega)\).

Write \(R_g\delta_h=\delta_{hg}\), extended to all input copies, and set \(F_g=F R_g^*\).
Let \(\omega'\) differ from \(\omega\) by independent resampling of \(x_e\).
For each \(g\) the event
\[
                  F_g\ker Y(\omega)\ne F_g\ker Y(\omega')             \tag{8}
\]
has probability zero or one.
Indeed varying any finite set on this enlarged product, including both copies at \(e\) if needed, gives two rational projections.
Equality almost everywhere or disagreement almost everywhere follows by their entries.
The same independence of finite cylinders proves the assertion.

Only finitely many \(g\) can have probability one in (8).
Suppose otherwise and put \(l=a_0+1\).
The marginal laws of \(F_g P(\omega)F_g^*\) are identical by covariance.
Their ranks are almost surely a common integer \(r>0\), since the resampled kernel has the same law.
Choose \(\epsilon>0\) so that each has all positive eigenvalues above \(2\epsilon\) with probability greater than \(1-1/(4l)\).
For fixed \(g\),
\[
                       \|F_g P(\omega) F_h^*\|\longrightarrow0
                             \qquad(h\text{ leaving finite sets})
\]
pointwise, since translates of each fixed square-summable vector tend weakly to zero, first for finite supports and then by approximation.
The two observation spaces are finite-dimensional.
Choose \(l\) distinct indices having probability one in (8), successively so far out that with positive probability all these diagonal lower bounds hold and all off-diagonal norms are below \(\epsilon/l\).
Indeed at each choice one can make each new pair's failure probability less than \(1/(4l^2)\).

On that event the joint map of the kernel onto the direct sum of its \(l\) individual observed images is surjective.
The Gram operator of the map has blocks \(F_g P F_h^*\), and on this direct sum its diagonal dominates \(2\epsilon I\) while the off-diagonal part has norm at most \(\epsilon\) by the block row and column sums.
Each resampled image also has dimension \(r\) and differs from the original one.
Thus the intersection of the two kernels maps into a subspace of codimension at least \(l\) in the direct sum.
But it has codimension at most \(a_0\) inside the first kernel by restricting \(Y(\omega')-Y(\omega)\) to that kernel.
This is a contradiction.

By right translation only finitely many sites can affect (4) with positive probability under individual resampling.
Let their set be \(J_0\).
Resampling any finite set outside \(J_0\) leaves the projection unchanged almost surely, by successive replacements.
For each entry, its conditional expectation given \(J_0\) and such a finite set therefore equals its conditional expectation given \(J_0\) alone, using the independent replacements.
Density of cylinder functions in \(L^2\) now gives dependence on \(J_0\) alone.
Freezing a typical outside in the rational calculation on \(J_0\) proves (4).

### Deterministic subspaces in a repeated block

Start (6) with all \(U_i=0\).
Suppose a deterministic unit vector \(v\) belongs to \(V_i(\omega)\) almost surely.
Vary only the \(i\)-th coordinate \(t\) at site \(e\).
In (7) for this variation the added part is \(t b c\), where \(b w=B_i(w\delta_e)\) on \(U_i^\perp\) and \(c(\xi,\eta)=(P_{U_i^\perp} C_i\xi)(e)\).
Use \(J=\operatorname{ran} b\) and \(F=c\).
With the outside fixed almost surely, the finite equations \(L(t)y=0,\ cy=v\) are consistent for almost all \(t\), hence over \(\mathbb C(t)\) by comparison of minors.
Differentiate to get \(L(t)y'=-b v\).
It follows that \(b v\) belongs to the image almost surely.
Translate to every site, append the convolution column \(B_i v\) at zero rank cost, and eliminate its term as in (1).
This enlarges \(U_i\) by \(\mathbb C v\) and retains (6).

After at most \(\sum_i r_i\) enlargements no such vector remains.
If all \(V_i\) were zero almost surely, translation would allow appending every remaining row of \(C_{U^\perp}\) at zero cost and then eliminating the remaining terms, giving equality at that \(U\) in (5).
Thus under strict inequality at least one observation has positive dimension by (4), as asserted.

Use the coefficient matrices of [Gurvits, Example 2.9](../audits/literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem) to form
\[
             T=\begin{pmatrix}
                     0&D_1&D_2\\ -D_1&0&D_3\\ -D_2&-D_3&0
                \end{pmatrix}.
\]
Each numerical coefficient has rank two, giving a factorization \(B_i C_i\) through \(r_i=2\).
The commuting lamps give rank two by the determinant and a two-row minor.
Every bound in (5) is at least three.
Indeed the same factorization giving the bound is valid with arbitrary two-by-two matrices substituted for the \(D_i\) and the numerical coefficients tensored with \(I_2\), dividing ranks by two.
Take \(D_1=I_2\), \(D_2=\operatorname{diag}(1,-1)\) and \(D_3\) the matrix interchanging the two coordinates.
The first two equations express the second and first inputs as \(-D_2\) and \(D_3\) times the third input, respectively.
The last then kills the third input since \(D_3D_2-D_2D_3\) is invertible.
This proves strict inequality.

The condition on common-site functions is also substantive even for distinct monomials.
For \(x,x^2,x^3\) the pencil with rows \((x,x^3)\) and \((1,x^2)\) has rank one everywhere on the circle, while independent scalar substitutions can give rank two.
Each of the three named monomials occurs just once.
Neither example decides integrality for general repeated lamp matrices or for an arbitrary torsion-free acting group.

## Current assessment

[Selected decision](#decision-reviewed-regular-lamp-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:20 |
| status | open |
| reason | The rank formula, common-site criterion, finite dependence of the kernel observations and repeated-block obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of (1) and (2), rational functions including (3), the torsion-free consequences, finite observations in (4) and the repeated blocks in (5)–(6). |
| argument | [Argument](#argument) | Finite variations, comparison of minors, elimination along the orbit, clearing denominators, finite dependence, repeated blocks and both examples. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented torsion-free group for the embedding consequence only. |
| support | [C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Fourier convention and variation at a site, here spelled out on a regular orbit. |
| support | [C505](Yin_C_A0505_v1.md#decision-reviewed-abelian-lamps) | Earlier support calculation for the abelian base, compared with (4) for finitely supported data. |
| support | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Comparison with successive compression of pencils in free letters. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Finite-dimensional comparison and the skew-symmetric example, with the strict bound proved here. |

### Decision reviewed-regular-lamp-rank

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:29 |
| status | proved |
| reason | The finite-dimensional image comparison survives substitution under (2). The alternative between a row and a column then eliminates the independent occurrences, and finite-rank resampling bounds the number of sites governing an observation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of (1) and (2), rational functions including (3), the torsion-free consequences, finite observations in (4) and the repeated blocks in (5)–(6). |
| argument | [Argument](#argument) | Finite variations, comparison of minors, elimination along the orbit, clearing denominators, finite dependence, repeated blocks and both examples. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented torsion-free group for the embedding consequence only. |
| support | [C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Fourier convention and variation at a site, here spelled out on a regular orbit. |
| support | [C505](Yin_C_A0505_v1.md#decision-reviewed-abelian-lamps) | Earlier support calculation for the abelian base, compared with (4) for finitely supported data. |
| support | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Comparison with successive compression of pencils in free letters. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Finite-dimensional comparison and the skew-symmetric example, with the strict bound proved here. |
| review | [R1332](../audits/reviews/Yin_R_A1332_v1.md#finding) | Independent review of the entire proof, examples and source interfaces, including the repeated-block limitation. |
