---
author: Yin
---

# Central rank tests with a bounded index of nilpotence

## Statement

### Central ranks and points

Let \(G\) be a finitely generated discrete group, with a fixed finite symmetric generating set.
Write \(W_j\) for the word ball of radius \(j\), including the identity.
Use \(M=\mathcal N(G)\) with group trace \(\tau\), \(U=L^0(M)\) and the division and \(*\)-regular closures \(D=D_G,\ R=R_G\) of \(\mathbb CG\) in \(U\).
Assume
\[
                         B=\iota(R)<\infty                         \tag{1}
\]
for the [scalar nilpotence index of C409](Yin_C_A0409_v1.md#statement), counting zero with index one.
There is no bound assumed on orders of finite subgroups or on the scalar denominator \(d(G)\).
Write \(T\) for trace-preserving expectation onto \(Z(M)\), summed on the diagonal of matrices.
For a finite matrix \(A\) over \(R\) set
\[
                      r(A)=T(\operatorname{lp}(A)),
\]
using range support \(\operatorname{lp}\), and write \(\operatorname{rp}\) for initial support.
The scalar rank is \(\tau(r(A))\).

Let \(\mathscr P\) be the Boolean algebra of central projections of \(R\).
These lie in \(Z(M)\) since they commute with the group.
Let \(X\) consist of all Boolean homomorphisms \(x:\mathscr P\to\{0,1\}\) preserving zero and one, with the product topology.
For \(e\in\mathscr P\) write \([e]=\{x:x(e)=1\}\).
The following statements hold.

1. Every \(r(A)\) has finite spectrum and **all** its spectral projections belong to \(\mathscr P\).
   Thus it defines a locally constant function \(x\mapsto r_x(A)\) by evaluation on that partition.
   Its values are rational with reduced denominators at most \(B\).
   For every scalar projection \(p\in R\) the central support in \(M\) is
   \[
                         s(T(p))=\bigvee_{g\in W_{B-1}} g p g^{-1}.
                                                                    \tag{2}
   \]
2. For every \(m\)-by-\(n\) matrix \(A\) over \(R\) and every \(k\ge1\) one can choose an \(n\)-by-\(k\) matrix \(V\) over \(\mathbb CG\), **supported on \(W_{B-1}\)**, with
   \[
                  r(AV)=\min(r(A),k).                              \tag{3}
   \]
   The minimum is pointwise.
   Taking adjoints gives the same assertion for left multiplication with \(k\) rows.

### Equality of the closures

Under (1) the following are equivalent.

* \(D=R\).
* Every member of \(\mathscr P\) belongs to \(D\).
* For every ordered pair \(x\ne y\) in \(X\), some finite matrix \(A\) over \(\mathbb CG\) satisfies
  \[
                 r_x(A)=\min_{z\in X} r_z(A)<r_y(A).                \tag{4}
  \]
* There is no ordered pair \(x\ne y\) with the following property.
  For each **finite** list \(A_1,\ldots,A_l\) of matrices over \(\mathbb CG\) there is a finitely supported probability measure \(\mu\) on \(X\) with \(\mu(\{y\})>0\) and
  \[
                     \int_X r_z(A_i)\,d\mu(z)\le r_x(A_i)
                                                   \quad(1\le i\le l).
                                                                    \tag{5}
  \]

If equality holds then in (4) one can achieve a square matrix of size \(j\) with ranks \(j-1\) at \(x\) and \(j\) at \(y\), taking only these two values throughout.
If it fails the mass at \(y\) in (5) may depend on the list.
We require no lower bound for it independent of the list.

This extends the [finite block criterion](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) in the finitely generated case to a possibly infinite space of points.
For [A0003](../tasks/Yin_T_A0003_v3.md#contract) it tests the unrestricted equation under (1) on the indicated torsion-free groups.
It neither establishes (1) for every such group nor excludes (5).

## Argument

### Word balls and central projections

By the [central gap theorem of C409](Yin_C_A0409_v1.md#the-gap-on-a-central-cut), applied with both groups equal to \(G\), every matrix projection over \(R\) has center-valued dimension taking nonnegative rational values with denominators at most \(B\).
In particular these dimensions have finite spectrum, and on the support of a nonzero such dimension it is at least \(1/B\).
We use the same gap on subprojections obtained by orthogonal subtraction.
The central support of a projection \(p\) is \(s(T(p))\) by trace faithfulness on cuts.

For a scalar projection \(p\in R\) let \(p_j\) denote the join on the right of (2) with \(j\) in place of \(B-1\).
Finite joins are in \(R\) by taking range supports of rows.
On the central cut where \(T(p_{j+1}-p_j)=0\), these two projections agree.
There \(p_j\) dominates every conjugate of itself by a generator by the ball construction.
Since the generating set is symmetric it is invariant under every such conjugation on this cut.
It is therefore central there and equals the central support of \(p\) there.
For this argument the cut itself may just be in \(Z(M)\).
At a point of the spectrum of \(Z(M)\) where \(T(p)>0\), the starting value is at least \(1/B\), and before saturation each increase is at least \(1/B\).
Indeed the zero sets of these finite-spectrum increments are exactly the cuts just considered.
After \(B-1\) steps the value must be one.
Off the support all values are zero.
This proves (2).

To compare two matrix projections \(P,Q\) over \(R\), possibly in different sizes, we first record a consequence of (2).
For \(P\) of size \(m\) let \(E_i\) be the \(i\)-th coordinate row.
The join of the scalar range supports \(\operatorname{lp}(E_iP)\) has the same central support as \(P\), since a central projection kills every coordinate image precisely when it kills \(P\).
For \(Q\) use the rows \(F_j\).
On any central cut on which
\[
                 P E_i^* g F_j Q=0
                       \quad\text{for all }i,j,\quad g\in W_{B-1},   \tag{6}
\]
the two central supports are disjoint.
Indeed all the first coordinate images are orthogonal to the translates of all the second ones, and these translates span the central support of \(Q\) by (2).
This also holds for a cut outside \(R\) by restricting that identity.

Run through the finite list of products (6).
At each step take the product \(Y\) with the current remainders in place of \(P,Q\) and remove \(\operatorname{lp}(Y)\) from the first and \(\operatorname{rp}(Y)\) from the second.
These two projections have equal center-valued dimension, by polar decomposition on every central cut.
All remainders stay over \(R\) by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The tested product is now zero, and this vanishing persists when the remainders are further decreased.
Consequently after just one pass the remainders \(P',Q'\) have disjoint central supports.
Their dimensions have unchanged difference, so
\[
                 \mathbf 1_{\{T(P)>T(Q)\}}=s(T(P'))\in\mathscr P.
                                                                    \tag{7}
\]
Here membership follows by taking coordinate images and (2).
Taking direct sums of copies and comparing with identity matrices gives all rational threshold projections of \(T(P)\).
Finite spectrum now gives all its spectral projections, proving part 1.

For later use the space \(X\) is compact as a closed subset of a product of two-element spaces.
Every nonzero member \(e\) of \(\mathscr P\) has nonempty \([e]\), since a proper filter containing \(e\) extends to a maximal one by taking unions of chains, and a maximal filter chooses exactly one of a projection and its complement.
Finite intersections and complements of the basic sets are again of the indicated form.
It follows by compactness that every clopen set is one of these sets and that equalities and inequalities of finite linear combinations of projections in \(\mathscr P\) are detected on \(X\), by refining into a finite partition.
In particular pointwise computations with \(r_x\) faithfully express computations with the central dimensions.

### A multiplier of bounded word length

Replace \(A\) by \(E=\operatorname{rp}(A)\).
Indeed \(A V\) and \(E V\) have exactly the same affiliated kernel for every \(V\), so their center-valued ranks agree.
Choose a matrix \(V\) supported on \(W_{B-1}\) maximizing the scalar rank of \(EV\) among such matrices.
There is a maximizer by [generic rank for bounded Laurent matrices](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices).
To see this explicitly, for every allowed coefficient of every entry use the sum of two independent circle variables.
These sums cover the closed disk of radius two and common nonzero scaling puts any finite coefficient list in that disk without changing rank.
Thus the maximum on the resulting finite torus, attained almost everywhere by the cited theorem, suffices.

Put \(C=E V,\ P=\operatorname{lp}(C),\ Q=\operatorname{rp}(C)\).
For any direction \(Y\) supported on the same word ball consider
\[
          (C+t E Y)\big(Q+t^{-1}(I-Q)\big)
                   = C+t E Y Q + E Y(I-Q) \qquad(t\ne0).
\]
Its rank is at most that of \(C\), since the second factor is invertible.
The right side is a bounded matrix polynomial in \(t\), and its scalar rank at zero cannot exceed this bound by the same generic rank theorem with \(t=1+z,\ |z|=1\).
But at zero the two summands act on separate domain projections \(Q,I-Q\), so the image contains the image of \(C\) and has extra dimension equal to the rank of
\[
                          (E-P) Y(I-Q).
\]
Indeed the projection onto the span of both images is the sum of \(P\) and the range projection of this last matrix.
Consequently the displayed product vanishes for all such \(Y\).
Taking single group entries in \(Y\) gives (6) for \(E-P,\ I-Q\).
Hence \(r(A)-r(C)\) and \(k-r(C)\) have disjoint supports.
Both are nonnegative, giving (3).

### Separating points by ranks

Suppose first every member of \(\mathscr P\) belongs to \(D\).
For \(x\ne y\) choose a central projection \(e\in R\) with \(x(e)=0,\ y(e)=1\).
Over \(D\) use the [group-ring Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations)
\[
                     e=a-b C^{-1}c
\]
with \(C\) of size \(j-1\) invertible in the affiliated algebra.
The bordered matrix with blocks \(a,b,c,C\) has center-valued rank \(j-1+e\) by triangular elimination, since invertible operations preserve rank on every central cut.
This proves (4) and the additional assertion.

Conversely assume (4).
For each witnessing matrix \(A\), let
\[
                        O_A=\{z:r_z(A)>\min_X r_\cdot(A)\}.
\]
We construct \(t_A\in D\) with both supports equal to the central projection for \(O_A\).
This adapts [the Gram argument of C412](Yin_C_A0412_v1.md#isolating-the-summands-and-recovering-kernels).
Take enough diagonal copies of \(A\) to make all pointwise ranks integers, obtaining a matrix \(L\) with minimum rank \(a\).
If \(a>0\), use (3) on the left to get \(C=V L\) with \(a\) rows and \(r(C)=a\) everywhere.
Then \(CC^*\) has full support, and
\[
                     P=C^*(CC^*)^{-1}C\le\operatorname{rp}(L)
\]
is over \(D\).
Indeed matrix inversion of a positive affiliated unit over \(D\) uses [positive pivots](Yin_C_A0132_v1.md#argument), since the top diagonal pivot has zero kernel and the remaining Schur complement is again a positive affiliated unit.
For \(a=0\) put \(P=0\).
The matrix \(L(I-P)\) now has rank \(r(L)-a\), zero outside \(O_A\) and at least one on \(O_A\).
This follows from the kernel of the restriction of \(L\) to \(I-P\), since \(P\le\operatorname{rp}(L)\).
Use (3) once on each side at \(k=1\) to get \(t_A\) with the desired scalar dimension function \(\mathbf 1_{O_A}\).
Both supports equal this central projection by faithfulness on the cut and on its complement.

The clopen sets represented by elements of \(D\) with both supports equal to the corresponding central projection are closed under finite unions and intersections.
For an intersection take products, since each element is an affiliated unit on its own support and zero on its complement.
For a union use a sum of the elements times their adjoints, whose range support is the join.
The empty and full sets are represented by zero and the identity.
Here \(D\) is closed under adjoints by its definition.

For any clopen \(U_0\subseteq X\), each \(y\in U_0\) and each \(x\notin U_0\), (4) supplies an \(O_A\) containing \(y\) and excluding \(x\).
Compactness of the complement gives a finite intersection containing \(y\) inside \(U_0\).
By compactness of \(U_0\) finitely many of the resulting sets cover it.
Hence both \(U_0\) and its complement are represented.
For representing elements \(u,v\) in this order, \(u u^*+v v^*\) is an affiliated unit and
\[
                      u u^*(u u^*+v v^*)^{-1}
\]
is the projection for \(U_0\).
Thus all of \(\mathscr P\) lies in \(D\).

To deduce \(D=R\), take any \(b\in D\).
On each member \(e\) of the finite central partition of \(r(b)\) where its value is positive, write the value as \(p/q\) with \(p,q\) positive integers.
For the direct sum \(L\) of \(q\) copies of \(eb\), (3) gives \(W=L V\) with \(p\) columns and \(r(W)=p e\).
Then \(\operatorname{lp}(W)=\operatorname{lp}(L)\) by inclusion and equality of traces, and \(\operatorname{rp}(W)=e I_p\).
Therefore
\[
               \operatorname{lp}(L)=W(W^*W+(1-e)I_p)^{-1}W^*
\]
is over \(D\).
Take the first diagonal entry and sum over the positive levels to obtain \(\operatorname{lp}(b)\in D\).
The formula \(b^\dagger=b^*(b b^*+1-\operatorname{lp}(b))^{-1}\) proves regularity.
This proves \(D=R\), whose converse implication for central projections is immediate.

### The finite lists of inequalities

A witness for (4) excludes (5) for its one-element list.
Conversely suppose (4) fails at \(x\ne y\).
For a finite nonempty list \(A_1,\ldots,A_l\) write
\[
               v(z)=(r_z(A_i)-r_x(A_i))_{1\le i\le l}.
\]
These vectors take only finitely many rational values.
Consider their nonnegative cone plus the nonnegative orthant.
It is closed because it is generated by a finite list.
Indeed in a representation by nonnegative coefficients one can remove dependent generators by moving the coefficients along a linear relation until a positive coefficient becomes zero, after choosing the sign.
Each independent sublist gives a closed cone in its span.

If \(-v(y)\) belongs to this cone, then
\(v(y)+\sum_j\lambda_j v(z_j)\le0\) coordinatewise for some finite list with \(\lambda_j\ge0\).
Normalize these weights including weight one at \(y\) to get (5).
Otherwise separation gives a vector \(w\) nonnegative on the cone with \(w\cdot v(y)>0\).
For example subtract \(-v(y)\) from its closest point in the cone and test line segments to other points, including zero and twice the closest point.
Since there are only finitely many rational inequalities, \(w\) may be taken rational.
Indeed restrict to the rational linear subspace defined by the equalities at \(w\) and approximate there closely enough to keep all strict inequalities.
Clearing denominators gives nonnegative integers \(w_i\).
The diagonal sum with \(w_i\) copies of \(A_i\) witnesses (4), a contradiction.
This proves the last equivalence, the empty list being automatic.

### Scope

The index bound supplies the uniform gap and the finite word ball.
Finite generation makes the list in (6) finite, which is essential to this proof of (7) inside the original regular closure.
When \(d(G)\) is finite the space \(X\) is the finite set of blocks and [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) also gives an obstruction using a single fixed convex combination.
No passage to a limit retaining positive mass at \(y\) in (5) is assumed here.
The Task application uses [the unrestricted criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) for arbitrary affiliated inputs.

## Assessment history

### Decision central-rank-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:48 |
| status | open |
| reason | The word ball bound and separation criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All central spectral projections, (2)–(5), the multiplier support bound, the square witnesses and every quantifier on the varying measures. |
| argument | [Proof](#argument) | Whole argument including the finite pass, the perturbation at maximal scalar rank, both uses of compactness, Gram formulas and finite cone. |
| dependency | [Central gap](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Full-center gap and grids on all matrix projections at finite nilpotence index, with both groups equal to the group under study. |
| dependency | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Finite matrices, supports and inherited relative inverses. |
| dependency | [Generic rank](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Attainment of the maximum for bounded Laurent matrices and the specialization at zero of the perturbed family. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Border over the group ring for a central projection in the division closure. |
| dependency | [Positive pivots](Yin_C_A0132_v1.md#argument) | Affiliated inversion over the division closure in finite size. |
| dependency | [Finite blocks](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Gram construction and comparison at finite denominator, with the point separation and multiplier argument given here. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality and the Task implication for all affiliated inputs. |

### Decision reviewed-central-rank-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:56 |
| status | proved |
| reason | The independent review verifies the finite word bound, simultaneous compression, the exact separation criterion on the full Boolean space and the alternative for every finite list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All central spectral projections, (2)–(5), the multiplier support bound, the square witnesses and every quantifier on the varying measures. |
| argument | [Proof](#argument) | Whole argument including the finite pass, the perturbation at maximal scalar rank, both uses of compactness, Gram formulas and finite cone. |
| dependency | [Central gap](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Full-center gap and grids on all matrix projections at finite nilpotence index, with both groups equal to the group under study. |
| dependency | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Finite matrices, supports and inherited relative inverses. |
| dependency | [Generic rank](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Attainment of the maximum for bounded Laurent matrices and the specialization at zero of the perturbed family. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Border over the group ring for a central projection in the division closure. |
| dependency | [Positive pivots](Yin_C_A0132_v1.md#argument) | Affiliated inversion over the division closure in finite size. |
| dependency | [Finite blocks](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Gram construction and comparison at finite denominator, with the point separation and multiplier argument given here. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality and the Task implication for all affiliated inputs. |
| support | [Boyd and Vandenberghe, §5.8, p. 263](../literature/pdf/BV04.pdf#page=277) | The cone alternative is Farkas' lemma (5.87)–(5.88) with the distinct \(v(z)\) and the coordinate vectors as rows, \(c=v(y)\) and the variable \(-w\). The proof here uses the closest point of the closed cone. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0362_v1.md#central-rank-tests) | All assertions, proof and inputs, including the nilpotence hypothesis, support radii, finite lists and scope of the Task implication. |

## Current assessment

[Selected decision](#decision-reviewed-central-rank-tests)
