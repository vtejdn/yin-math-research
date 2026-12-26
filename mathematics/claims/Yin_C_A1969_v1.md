---
author: Yin
---

# Which projections contain a nonzero kernel of a rational matrix?

For an arbitrary projection over a normal coamenable subgroup, the existence of even one such kernel is unchanged in the larger group.
Under bounded nilpotence in the regular closure, this test on a projection in that ring is determined by the maximal ideals of the division closure.
It then passes both ways for commensurated coamenable subgroups.
The ideal in the regular closure vanishing at all those maximal points transfers as a whole, without a closedness hypothesis on that set.

I obtained the results for Yin on 26 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
They apply to the actual regular representation and allow torsion.
They use [C788](Yin_C_A0788_v1.md#statement) and the two uses of cosets in [C1968](Yin_C_A1968_v1.md#statement).

## Statement

For a countable discrete group \(J\), write \(M_J\) for its left group von Neumann algebra, \(U_J\) for the affiliated algebra, \(D_J\) for the division closure and \(R_J\) for the star-regular closure of \(\mathbb CJ\) there.
Use the group trace summed on matrix diagonals.
For a projection \(p\in M_n(M_J)\) consider the test
\[
  \mathcal K_J(p):\quad
      \text{there is a matrix }C\text{ over }D_J\text{ with }n
      \text{ columns and }0\ne \pi_{\ker C}\le p .                    \tag{1}
\]
We use the kernel on affiliated columns, equivalently its projection on the regular Hilbert space.
One may take \(C\) square by replacing it with \(C^*C\).

For countable groups \(H\le G\) use the actual subgroup inclusions.
The test always passes from \(H\) to \(G\).
If \(H\) is **normal and coamenable** then
\[
                    \mathcal K_H(p)\iff\mathcal K_G(p)
                  \qquad(p\in M_n(M_H)\text{ a projection}).          \tag{2}
\]
No hypothesis on nilpotence or on the rank denominators is needed in (2).

### Maximal points

For the rest of the statement take finitely generated groups \(J\) with \(\iota(R_J)<\infty\), meaning one bound on the indices of all scalar nilpotents of \(R_J\).
Recall the compact space \(X_J\) of points of the central projections of \(R_J\) in [C788](Yin_C_A0788_v1.md#statement).
At \(x\in X_J\) let \(Q_x\) be the ideal of \(R_J\) vanishing on a clopen neighborhood of \(x\) and put \(P_x=D_J\cap Q_x\).
Write
\[
      Y_J=\{x:P_x\text{ maximal two-sided in }D_J\},\qquad
      N_J=\bigcap_{y\in Y_J}Q_y\ \subseteq R_J .
\]
Thus \(N_J\cap D_J=\operatorname{Jac}(D_J)\) and \(N_J=0\) exactly when \(Y_J\) is dense in \(X_J\), by the clopen support of each element and the central projections of clopen sets.
Then for every projection \(p\in M_n(R_J)\),
\[
                  \boxed{\quad\mathcal K_J(p)
                     \iff p\notin M_n(N_J).\quad}                    \tag{3}
\]

Take \(H\le G\) both finitely generated with \(\iota(R_G)<\infty\).
This bound passes to \(H\).
For a coamenable \(H\), even without commensuration,
\[
                 N_G\subseteq R_G N_H R_G .                         \tag{4}
\]
Products of ideals with rings denote finite sums of products.
If \(H\) is also commensurated, then
\[
               N_G\cap R_H=N_H,\qquad N_G=R_G N_H R_G .              \tag{5}
\]
In particular (2) holds for every projection over \(R_H\) in this case.
For a finite-index subgroup and any left coset representatives \(g_i\), one has more precisely
\[
                            N_G=\bigoplus_i g_i N_H.                  \tag{6}
\]

Consequently density of the maximal points passes up from any such coamenable subgroup and passes down as well for a commensurated one.
This gives a sufficient condition for zero Jacobson radical upstairs using density alone, without requiring the full-measure hypothesis for equality of rank closures in C788.
We do not infer density solely from a vanishing Jacobson radical.
In general (5) controls the ideal \(N_G\) in \(R_G\), and gives no expression for each element of its intersection with \(D_G\) as a sum of products through \(\operatorname{Jac}(D_H)\).

## Argument

### Coordinate elimination

We use preservation of kernel projections and of relative inverses by subgroup inclusion, as in [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
This proves ascent of (1).
Two facts about (1) use ordinary Gram elimination over \(D_J\).

Suppose a rational matrix \([A,B]\) has nonzero affiliated kernel and the projection to the first block of coordinates is injective there.
Then \(B\) has zero kernel.
If the second block is nonempty,
\[
                             L=(B^*B)^{-1}B^*
\]
is rational by [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
The actual image of the kernel on the first coordinates is \(\ker((I-BL)A)\).
Indeed a solution must have second block \(-LAx\), and substitution gives precisely this condition.
The case of empty second block is immediate.

It follows that a finite direct sum of projections passes (1) if and only if one summand does.
One direction pads with identity equations.
For the other take two summands and a witnessing matrix \([A,B]\).
If \(B\) has nonzero kernel it witnesses (1) for the second summand.
Otherwise elimination witnesses (1) for the first.
Iterate for any finite list.

### Finite sets of cosets

Suppose \(H\) is coamenable and \(\mathcal K_G(p)\) holds for \(p\) over \(M_H\).
Choose a rational witness and an affine realization \(C=\alpha T^{-1}\beta\) with \(T\) an injective square matrix over \(\mathbb CG\) and constant outside matrices by [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), using only the finite marking of the expression and direct sums for its entries.
The group-ring system
\[
                    Tz=\beta x,\qquad \alpha z=0                     \tag{7}
\]
has nonzero kernel, and its projection to \(x\) is injective with image \(\ker C\).
Its Hilbert kernel also projects into \(p\), by the affiliated column identity on its kernel projection.

Take a finite set \(S\) of group labels containing the identity and the labels of (7).
By [the trace comparison in C1968](Yin_C_A1968_v1.md#the-finite-orbit-calculation-and-the-radical-test), some finite \(F\subset G/H\) admits a nonzero kernel with inputs on \(F\) and outputs on all of \(SF\).
Here each coset is a copy of \(\ell^2(H)\), and the matrix of the restriction has entries in \(\mathbb CH\).
Projection to \(x_F\) is still injective since extension by zero gives a global solution and \(T\) is injective.
This Hilbert injectivity on the kernel is equivalent to zero kernel of the block of \(z_F\) columns, so the elimination above applies.
The resulting nonzero rational kernel on the \(x_F\) coordinates, on extension by zero, is contained in the range of \(p\).
For this last assertion the image of the Hilbert kernel under the coordinate map is dense in the range of the projection of the affiliated image.
Indeed this projection is the left support of the selector times the Hilbert kernel projection, by equality of the images on affiliated columns.
The global range condition is closed.

If \(H\) is normal the action of \(p\) on the coset represented by \(g\) is \(g^{-1}pg\) over \(H\), using entrywise conjugation.
Thus the direct sum of these conjugated projections over \(F\) passes (1) in \(H\).
One summand passes it and the automorphism of \(H\) preserves the test.
This proves (2).

### A rational kernel at a maximal point

Suppose now that \(J\) is finitely generated with the nilpotence bound.
By [C420](Yin_C_A0420_v1.md#central-ranks-and-points) and [C788](Yin_C_A0788_v1.md#statement) each matrix over \(R_J\) has clopen support in the sense of the locus of nonzero image in \(R_J/Q_x\).
We write \([e]\) for the clopen set of a central projection \(e\).
Relative inverses and kernel projections of matrices in \(R_J\) lie in the same ring.
Their algebraic support identities pass to the quotients, whose normalized ranks at the points are faithful.

For any rectangular rational matrix \(C\) with nonzero kernel there is \(y\in Y_J\) where its kernel projection remains nonzero.
Indeed \(C^*C\) is a nonunit in the corresponding matrix ring over \(D_J\).
We detail the matrix unit test.
If a square rational matrix is invertible at all maximal points, apply the [minimum argument of C788](Yin_C_A0788_v1.md#detecting-units-and-the-radical) to that matrix.
A direct sum clears the pointwise denominators, and [C420 (3)](Yin_C_A0420_v1.md#central-ranks-and-points) takes linear combinations of rows attaining the minimum number of independent rows everywhere.
Projecting onto these rows by the inverse of their Gram matrix gives a rational projection because the rows have full rank.
The original amplified matrix multiplied on the right by the complementary projection vanishes at a minimizer \(x\), hence at some \(y\in Y_J\) with \(P_x\subseteq P_y\).
If the minimum is zero take the row projection zero.
Since the row projection has constant rank equal to the minimum, invertibility at \(y\) then forces full minimum rank.
Thus the original matrix is invertible over \(U_J\) and hence over \(D_J\).
Applying this to \(C^*C\) gives the claimed point, since a vanishing kernel projection there would give an inverse by the relative inverse identities.
This proves necessity in (3).

Conversely, let \(p(y)\ne0\) for some \(y\in Y_J\).
By the surjectivity of \(D_J\to R_J/Q_y\) in C788 choose a rational matrix \(B\) agreeing with \(p\) at \(y\), hence on a clopen neighborhood \(O\).
By the [separation in C1954](Yin_C_A1954_v1.md#recovering-a-projection-on-a-set-of-minima) there is a positive \(t\in D_J\) with both supports the same central projection, zero at \(y\) and invertible on \(X_J\setminus O\).
Indeed \(P_y\) is contained in no \(P_x\) there by maximality and uniqueness of the point for a maximal ideal.
The construction uses only C420 and C788 and has no torsion restriction.
Write \(q=1-\pi_{\mathrm{ran}}t\), a central projection in \(R_J\).
Then \(y\in[q]\subseteq O\).
The positive rational matrix
\[
                    (I-B)^*(I-B)+t I_n
\]
has kernel projection \(p(q I_n)\).
This follows by intersecting the two kernels and using \(B=p\) on \(q\).
The projection is nonzero at \(y\) and lies under \(p\), proving (3).

### Finite index

The ideal \(N_J\) is closed under the involution.
An element belongs to it exactly when its range projection does, since the range projection is the product with the relative inverse and the element is the product with its projection on the left.
A projection belongs to \(N_J\) exactly when its central support does, by the finite join of conjugates in [C420 (2)](Yin_C_A0420_v1.md#central-ranks-and-points), or by evaluation at the points.
These tests and (3) give \(N_G\cap R_H\subseteq N_H\) for any such subgroup by ascent of (1).

Suppose first \([G:H]=k<\infty\), and identify the first coset by the identity.
Use the finite coset matrix map \(R_G\to M_k(R_H)\) from [C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index).
We show that this map takes \(N_G\) into \(M_k(N_H)\).
It suffices to do so for a central projection \(p\in N_G\), since every element of the ideal has such a supporting projection.
Suppose the matrix of \(p\) remains nonzero at \(y\in Y_H\).
In
\[
                            p=\sum_i g_i a_i,\qquad a_i\in R_H ,
\]
the entries \(a_i\) are the first column of that matrix.
At least one \(a_i\) is nonzero at \(y\).
Indeed if the entire first column vanished, every other column would vanish there too, since \(p g_j=g_j p\) and left multiplication by \(g_j\) has matrix over \(\mathbb CH\).

Lift the \(a_i\) at \(y\) to \(b_i\in D_H\).
As above take a positive \(t\in D_H\) with both supports \(1-q\) central over \(H\), \(y\in[q]\), and \(a_i q=b_i q\) for every \(i\).
For \(B=\sum_i g_i b_i\in D_G\), we have \(Bq=pq\).
Also \(pq\ne0\) by the first column, and \(p\) commutes with \(q\) since it is central over \(G\).
Thus the rational scalar
\[
                         (1-B)^*(1-B)+t
\]
has kernel projection \(pq\) in \(G\), contradicting (3).
No centrality of \(q\) over \(G\) is needed.
This proves the matrix inclusion.

For a normal subgroup of finite index, (2) and (3) give \(N_G\cap R_H=N_H\).
For arbitrary finite index take the normal core \(H_0\) of \(H\) in \(G\), normal of finite index in both groups.
It is finitely generated by the usual coset rewriting, as in [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
The matrix inclusion for \(H_0\le H\) writes every element of \(N_H\) as a sum of translates of elements of \(N_{H_0}\).
The normal case for \(H_0\le G\) puts it in \(N_G\).
Together with the matrix inclusion for \(H\le G\), taking the first column proves (6).

### Coamenability with and without commensuration

Let \(H\) be coamenable and \(p\) a central projection in \(N_G\).
By [C1968 (1)](Yin_C_A1968_v1.md#descent-and-deletion) there is an intermediate subgroup \(L\) of finite index over \(H\) with \(p\in R_L\).
It is finitely generated by adjoining coset representatives to a finite generating set of \(H\).
Hence \(p\in N_L\) by the general inclusion at the start of the preceding section.
By (6) it belongs to \(R_G N_H R_G\).
Taking central supports proves (4).

Suppose also that \(H\) is commensurated.
Take a projection \(p\in N_H\).
If \(p\notin N_G\), (3) gives a rational kernel in \(G\) under \(p\).
Use the finite set \(F\) from the argument with (7) and enlarge it to the union \(E=HF\) of its \(H\)-orbits.
These orbits are finite by commensuration.
The rational kernel on the \(x_F\) coordinates extends to a rational kernel on the \(x_E\) coordinates by adding zero constraints.
The range condition gives a nonzero such kernel under the matrix of \(p\) on \(E\), since the subspace on \(E\) reduces \(M_H\).

Each orbit matrix of \(p\) has entries in \(N_H\).
Indeed at \(gH\) take \(H_1=H\cap gHg^{-1}\), of finite index in \(H\), and representatives \(h_i\) of \(H/H_1\).
Use \(h_i g\) for that orbit.
The entries of \(p\) on \(H/H_1\) are in \(N_{H_1}\) by the finite-index matrix inclusion.
In the orbit matrix each is conjugated by \(g^{-1}\) and included in \(R_H\), by the [coset calculation of C1968](Yin_C_A1968_v1.md#the-finite-orbit-calculation-and-the-radical-test).
The calculation also applies to regular expressions since the actual coset representation preserves relative inverses.
The ideal is preserved by group isomorphisms by its definition.
Thus the entries belong to \(N_{g^{-1}H_1 g}\subseteq N_H\) by (6) and the second finite index in commensuration.
Representatives can be changed by group elements of \(H\), which preserves this conclusion.
This contradicts (3) for the matrix over \(E\).
It follows that \(N_H\subseteq N_G\), first for projections and then for all elements by range support.
Combined with (4) and the general inclusion this proves (5).

## Current assessment

[Selected decision](#decision-reviewed-kernel-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:10 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Detection by a rational kernel, the test on arbitrary projections for a normal coamenable subgroup, the ideal at maximal points, and the two transfer scopes. |
| argument | [Argument](#argument) | Gram elimination, finite coset kernels, a rational scalar or matrix on a clopen neighborhood, the first column and all orbits of a commensurated subgroup. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Affiliated matrix operations and preservation of kernel projections by subgroup inclusion. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite pencils for rational expressions and Gram elimination for arbitrary rectangular matrices with zero kernel. |
| dependency | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Coamenable restriction with all outputs, finite subgroup extension for a central projection, finite orbit action formula and the hypotheses of each. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central ranks with bounded denominators on each cut, finite joins and rank truncation by rows. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Compact point space, maximal quotient maps, detection of units and the radical, and clopen supports. |
| dependency | [C1954](Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | The elementary separation argument for two compact sets of points, used over complex group algebras with torsion allowed. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset matrix inclusions and recovery by the first column for a finite-index subgroup. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite generation of a finite-index subgroup by coset rewriting. |

### Decision reviewed-kernel-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:15 |
| status | proved |
| reason | I accept the proof after R1936. The test on arbitrary subgroup projections holds for a normal coamenable subgroup. For commensurated subgroups the ideal and projection transfer uses the finite generation, nilpotence and regular closure hypotheses in the statement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Detection by a rational kernel, the test on arbitrary projections for a normal coamenable subgroup, the ideal at maximal points, and the two transfer scopes. |
| argument | [Argument](#argument) | Gram elimination, finite coset kernels, a rational scalar or matrix on a clopen neighborhood, the first column and all orbits of a commensurated subgroup. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Affiliated matrix operations and preservation of kernel projections by subgroup inclusion. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite pencils for rational expressions and Gram elimination for arbitrary rectangular matrices with zero kernel. |
| dependency | [C1968](Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Coamenable restriction with all outputs, finite subgroup extension for a central projection, finite orbit action formula and the hypotheses of each. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central ranks with bounded denominators on each cut, finite joins and rank truncation by rows. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Compact point space, maximal quotient maps, detection of units and the radical, and clopen supports. |
| dependency | [C1954](Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | The elementary separation argument for two compact sets of points, used over complex group algebras with torsion allowed. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset matrix inclusions and recovery by the first column for a finite-index subgroup. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite generation of a finite-index subgroup by coset rewriting. |
| review | [R1936](../audits/reviews/Yin_R_A1936_v1.md#finding) | Independent verification of the full statement and argument including direct sums, quotient detection, the orbit matrices and all subgroup scopes. |
