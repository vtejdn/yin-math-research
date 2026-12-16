---
author: Yin
---

# Comparing complex ranks by the center of a smaller regular closure

On 16 December 2026 UTC I considered [A0003](../tasks/Yin_T_A0003_v3.md#contract) at finite rank denominator.
The [block test of C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) compares ranks of matrices of all sizes.
If the division closure over the smaller field is regular, it suffices to compare vanishing of scalar linear combinations of its central elements.
The argument works with noncommutative division rings of arbitrary dimension over their centers.

## Statement

Let \(G\) be a discrete group, \(U=U_G\) the affiliated algebra of its left group von Neumann algebra and \(k\subseteq\mathbb C\) a conjugation-stable subfield.
Write \(D_k,R_k\) for the actual division and \(*\)-regular closures of \(kG\) in \(U\), and \(D,R\) for the corresponding complex closures.
Assume the additive group of complex matrix ranks, using the sum of the canonical traces, is \(d^{-1}\mathbb Z\) for a positive integer \(d\).
Use the [rank and module conventions of C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).

Both regular closures are semisimple Artinian.
Let \(e_i\) be the central block identities of \(R\), and use the normalized ranks
\[
                r_i(X)=\operatorname{tr}(e_i\operatorname{lp}(X))/\tau(e_i)
\]
where \(\operatorname{lp}\) is the left support and \(\tau\) is the scalar trace.
The commutative ring
\[
            T=\mathbb C\, Z(R_k)\subseteq Z(R)
\]
consists of finite complex linear combinations in the given representation.
For each \(i\) put
\[
            \mathfrak p_i=\{z\in T:e_i z=0\}.                       \tag{1}
\]
These are prime ideals.

1. The ideals in (1) are pairwise distinct.
   For any two blocks,
   \[
     \mathfrak p_i\subseteq\mathfrak p_j
       \quad\Longleftrightarrow\quad
        r_i(X)\ge r_j(X)\quad
         \text{for every finite matrix }X\text{ over }\mathbb C R_k .   \tag{2}
   \]
   Here \(\mathbb C R_k\) again means the actual linear span.
   A strict inclusion obstructs \(D=R\) even if \(D_k=R_k\) is unknown.
2. Suppose \(D_k=R_k\).
   Then (2) holds with just matrices over \(\mathbb CG\).
   A block is the strict minimum of the ranks of some such matrix precisely when its ideal is maximal **among the ideals in (1)**.
   The following are equivalent.
   * \(D=R\).
   * No ideal in (1) properly contains another.
   * For every \(z\in T\) there exists \(w\in T\) with
     \[
                     zw=0,\qquad z+w\in U^\times .                    \tag{3}
     \]
   Thus (3) asks for another linear combination which is nonzero exactly on the zero blocks of the first.
3. For \(k=\mathbb Q\) or \(k=\overline{\mathbb Q}\), the assumption in part 2 holds in particular when every matrix over \(kG\) has scalar center-valued kernel dimension.
   For \(k=\mathbb Q\) it suffices to test integral matrices.
   If \(G\) is torsion-free, put \(\Delta=\{g\in G: |g^G|<\infty\}\) and \(F_0=\operatorname{Frac}(k\Delta)^G\), with invariants under conjugation.
   On every block of \(R_k\) this field embeds in its center.
   If all these centers are algebraic over \(F_0\), there is no proper inclusion in (1).
   In particular, a torsion-free failure of \(D=R\) at finite denominator forces at least one of the following on the original group.
   * Some integral matrix has nonscalar center-valued kernel dimension.
   * The rational regular closure is simple, equals \(D_{\mathbb Q}\), and its center contains an element transcendental over \(\operatorname{Frac}(\mathbb Q\Delta)^G\).

The hypotheses do not include determinant bounds on \(G\) or its powers.
There is no assertion that the alternative obstructions in part 3 are sufficient for failure.

## Argument

### The two regular closures

All projections over \(R_k\subseteq R\) have traces in \(d^{-1}\mathbb Z\).
Splitting off minimal principal right ideals as in [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) gives both decompositions.
Central idempotents are projections by the [support argument of C412](Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers).
A central affiliated element of \(R_k\) commutes with every group unitary, so its spectral data are central in the group von Neumann algebra.
Indeed its closed operator is unchanged by conjugation by these unitaries, as are its polar part and spectral projections of its modulus.
Thus it commutes with the whole affiliated algebra.
This proves the asserted central inclusion, and evaluation at \(e_i\) has values in the center field of the simple block, proving primality.

Each \(e_i\) lies under exactly one block identity \(f\) of \(R_k\).
Comparable ideals must have the same \(f\), by testing these identities.
Fix such an \(f\), write \(S=fR_k=M_n(L)\) with \(L\) a division ring and \(F=Z(S)=Z(L)\).
On a block under \(f\), the simple ring \(S\) acts faithfully and unitally by compression to \(e_i\).
We use the field
\[
                         K_i=\operatorname{Frac}(T/\mathfrak p_i)
                                  \ \subseteq Z(e_iR).
\]
It contains \(F\) via this compression.

### Central variables and common denominators

Here is the rank computation used on each \(e_i\).
For a field \(K\) between \(F\) and \(K_i\), finitely generated over \(F\), the natural map
\[
                            S\otimes_F K\longrightarrow e_i R          \tag{4}
\]
is injective.
Indeed \(L\otimes_F K\) is simple.
In a nonzero ideal choose a nonzero tensor of shortest length, with \(F\)-independent second factors.
Normalize the first coefficient to one and commute with elements of \(L\).
The shorter commutators vanish, so all coefficients are central and the ideal contains a unit.
This [argument used in C104](Yin_C_A0104_v1.md#scalar-extension-at-the-first-coordinate) works also for infinite field extensions, and passing to matrices gives the assertion.

Choose a finite transcendence basis \(t=(t_1,\ldots,t_a)\) of \(K/F\).
The central polynomial ring \(L[t]\) is a domain with common left and right multiples of any two nonzero elements.
For the domain assertion use leading monomials.
For common left multiples of \(p,q\) of degrees at most \(b\), consider \(up-vq\) with the degrees of \(u,v\) at most \(m\).
This is a left \(L\)-linear map, and
\[
                        2\binom{m+a}{a}>\binom{m+b+a}{a}
\]
for all sufficiently large \(m\).
A nonzero kernel pair has both terms nonzero.
The right-sided argument is the same with right vector spaces.
We can thus form the division ring \(L(t)\) of fractions.
For instance one may work in the iterated Laurent series division ring over \(L\), inverting a series by taking out its initial term and using the geometric series for the rest.
Common multiples make the left fractions closed under sums and products and identify them with the right fractions.

If \(P\in S[t]\) is invertible over \(M_n(L(t))\), then its image in (4) is invertible on \(e_i\).
To see this, let \(p\) be its kernel projection there.
If \(p\ne0\), take the join of the left supports of \(g p\), \(g\in G\), inside \(e_i\).
This join is attained by a finite list \(g_1,\ldots,g_h\), since the finite joins are projections in \(R\) and a strict increase raises trace by at least \(1/d\).
It is invariant under all group unitaries, hence central, and simplicity makes it \(e_i\).
Choose a nonzero common left denominator \(u\in L[t]\) for the entries of all \((fg_b)P^{-1}\) in \(M_n(L(t))\).
Writing \(B\) for the diagonal matrix with entries \(u\) gives
\[
                   B(fg_b)=C_bP,\qquad C_b\in S[t].
\]
Thus the image of \(B\) kills all \(g_b p\) on this block.
It vanishes on \(e_i\), contradicting (4).
This proves the assertion by finite length of the block.
In particular the diagonal copies of nonzero elements of \(L[t]\) become units.
The left fractions therefore embed \(M_n(L(t))\) in \(e_iR\), as can also be checked by clearing a common denominator.

The central extension
\[
                  B_K=M_n(L(t))\otimes_{F(t)}K                       \tag{5}
\]
is simple Artinian and maps injectively into \(e_iR\).
In fact \(K/F(t)\) is finite, so (5) has finite length as a module over \(M_n(L(t))\).
It contains \(S\otimes_F K\), since the scalar extension of \(S[t]\) to \(F(t)\) embeds in \(M_n(L(t))\), and further tensoring with the field \(K\) preserves that inclusion.
Multiplying a nonzero element of (5) on the left by a suitable diagonal denominator, invertible in (5), gives a nonzero element of \(S\otimes_F K\).
Hence every nonzero two-sided ideal meets that simple unital ring and is the whole ring.
This proves both simplicity and injectivity.
One may likewise clear denominators on the right.

Consequently on matrices over \(S\otimes_F K\), the normalized rank at \(e_i\) is the matrix rank in (5) divided by the size of its simple matrix algebra over a division ring.
Indeed invertible row and column operations remain invertible in \(e_i R\), and the diagonal primitive idempotents have equal ranks, measured by the traces of their left supports.
Their images form an internal direct sum equal to the whole block.
In particular a square matrix has full rank precisely when its action on columns over \(S\otimes_F K\) is injective.
If it has a nonzero kernel column over (5), clear a common right denominator on that column.
All these computations involve only the field and the chosen embedding of \(F\) in it.

### Specialization and comparison

Suppose \(\mathfrak p_i\subseteq\mathfrak p_j\).
Put \(A=T/\mathfrak p_i\), with fraction field \(K_i\), and let \(A'\) be its quotient \(T/\mathfrak p_j\), with fraction field \(K_j\).
All maps preserve \(F\).
A matrix over \(\mathbb C R_k\) on these blocks comes from a matrix over \(S\otimes_F A\), by writing its entries as scalar linear combinations and using the summand \(f\).

First take a square matrix \(Y\) over \(S\otimes_F A\) with full rank at \(j\).
Its image acts injectively on columns over \(S\otimes_F K_j\), by (5) applied to each finitely generated subfield containing the needed coefficients.
If its rank at \(i\) were deficient, (5) would give a nonzero kernel column over \(S\otimes_F K_i\).
Choose a finite-dimensional \(F\)-subspace \(V\) of the column space over \(S\) containing the finitely many first factors of this column.
On \(V\) the outputs of \(Y\) lie after scalar extension in a finite-dimensional \(F\)-space \(W\), obtained by taking products with the finitely many first factors of its entries.
In bases of \(V,W\) this is an ordinary rectangular matrix over \(A\).
It has full column rank over \(K_j\), so some maximal column minor has nonzero image in \(A'\).
That minor is already nonzero in \(A\).
Injectivity on \(V\otimes_F K_i\) contradicts the chosen column.

For a rectangular \(X\) compute its rank at \(j\) using a finitely generated subfield of \(K_j\) in (5).
If the simple matrix size in (5) is \(b\), then \(m=b\, r_j(X)\) is an integer.
For \(m>0\) there are multipliers on the left and right of \(X^{\oplus b}\) giving \(I_m\), by linear algebra in that matrix ring.
Clear common left denominators of the left multiplier and common right denominators of the right multiplier as above.
This multiplies \(I_m\) on the two sides by invertible matrices.
Clear also the finitely many scalar denominators in \(K_j=\operatorname{Frac}(A')\), again without losing rank.
The multipliers now have entries in \(S\otimes_F A'\).
Lift them to \(S\otimes_F A\) and apply the square test to the resulting product.
It has rank \(m\) at \(i\), so \(b\,r_i(X)\ge m\).
For \(m=0\) the inequality holds directly.

Conversely the rank comparison on all matrices includes the scalar tests \(z\in T\), of rank zero or one on each block.
They imply the inclusion in (2).
If two ideals agree, the ranks agree on all complex group-ring matrices, which is impossible for different blocks by the [rank-vector spanning argument of C412](Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers).
Strict inclusion prevents the smaller ideal's block from being a strict minimum even on \(\mathbb CG\), so [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) rules out \(D=R\).

### Isolating the blocks by scalars

If \(D_k=R_k\), then \(\mathbb C R_k\subseteq D\).
By the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations), the rank vector of a matrix over \(D\) is that of a group-ring matrix minus a constant vector, since the pivot is an affiliated unit on every block.
Hence the comparison on group-ring matrices suffices in (2).

For a maximal ideal in the finite list, say \(\mathfrak p_i\), choose \(z_j\in\mathfrak p_i\setminus\mathfrak p_j\) for each \(j\ne i\).
The sum \(\sum_{j\ne i}z_j^*z_j\) lies in \(T\) and vanishes just at \(i\), with the empty sum allowed.
Its Schur realization exhibits the strict minimum.
The converse follows from (2).
The strict-minimum criterion of C412 proves the first equivalence in part 2.

If all the ideals are incomparable, for each \(i\) take the product of one element of \(\mathfrak p_j\setminus\mathfrak p_i\) for every \(j\ne i\).
This product has support \(e_i\), by primality.
Adding such products on precisely the blocks where \(z\) vanishes gives \(w\) in (3).
If \(\mathfrak p_i\subsetneq\mathfrak p_j\), an element of \(\mathfrak p_j\setminus\mathfrak p_i\) cannot have a complement in (3), since every such complement must vanish at \(i\) and therefore at \(j\).

### Smaller fields and finite conjugacy classes

Assume first the scalar center-valued kernel hypothesis of part 3.
By [C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) on each central cut, all projections over \(R_k\) have scalar center-valued trace.
Indeed the finite-system formula on a central cut is the difference of the corresponding two cut nullities.
In particular every central block identity of \(R_k\) is scalar, so \(R_k\) is simple.
For rational coefficients, clearing integer denominators leaves kernels unchanged.

We detail the passage to \(D_k=R_k\) because the smaller field need not be dense in \(\mathbb C\).
In the [compression argument of C412 (6)](Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers) for this single block, first take the multiplier over \(R_k\) and its bounded polar partial isometry.
For \(k=\overline{\mathbb Q}\) this is approximable in trace \(L^2\) by matrices over \(kG\).
For \(k=\mathbb Q\), entrywise complex conjugation with respect to the group basis fixes \(R_k\) pointwise, since it fixes \(\mathbb QG\) and preserves relative inversion.
It also fixes the polar partial isometry by uniqueness.
Thus its Fourier coefficients are real and the same approximation works over \(\mathbb QG\).
The intersection estimate in C412 makes the loss of rank tend to zero, and the trace gap forces exact attainment.
For \(x\in D_k\) take enough copies to give integral rank, use this multiplier to obtain exactly that many independent columns spanning its range, and take the projection by the inverse Gram matrix.
The Gram inverse is over \(D_k\) by [scalar elimination](Yin_C_A0132_v1.md#argument).
As in [C412](Yin_C_A0412_v1.md#isolating-the-summands-and-recovering-kernels), applying this also to \(x^*\) recovers the relative inverse, including the trivial zero case.
This proves regularity.

Finally for torsion-free \(G\), the subgroup \(\Delta\) is abelian by [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
Every nonzero complex group polynomial on \(\Delta\) is an affiliated unit.
Indeed its support generates a free abelian group of finite rank, and its nonzero Laurent polynomial vanishes on a Haar null set, by induction on the variables.
Use the actual subgroup inclusion and Fourier transform on that subgroup.
Consequently \(F_0\subseteq Z(R_k)\), and every nonzero element of the span \(\mathbb C F_0\) is already an affiliated unit, by a common group polynomial denominator.
On a fixed \(f\), the domain \(f\,\mathbb C F_0\) is therefore contained faithfully in every \(K_i\) under \(f\).

If \(F\) is algebraic over \(F_0\) on this block, localize \(fT\) at the nonzero elements of \(f\,\mathbb C F_0\).
The resulting ring is algebraic over the fraction field of that domain, since it is generated over the field by algebraic elements.
All its prime quotients are fields, since a domain algebraic over a field is a field.
The primes in (1) on \(f\) are disjoint from the denominators, and can be recovered from their localizations by contraction.
Thus none properly contains another.
Applying part 2 if the integral tests are scalar proves the last alternative.

## Scope and provenance

The single-block question arose from a delegated proposal to combine a rational regular closure with [C489](Yin_C_A0489_v1.md#statement) on direct powers.
The present proof uses the trace gap on \(G\) itself to make a finite family of translates span a full central block.
The comparison needs no scalar transcendence hypothesis.
The use of central polynomial denominators and the finite-dimensional specialization argument above are project deductions.
For a finitely generated torsion-free \(G\) the equality tested here is the deletion problem of [A0003](../tasks/Yin_T_A0003_v3.md#contract).
Finite denominator and the assumption in part 2 remain additional conditions.

## Current assessment

[Selected decision](#decision-reviewed-central-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:23 |
| status | open |
| reason | The scalar comparison, specialization and consequences for the original group await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including the exact directions of the two order comparisons. |
| argument | [Two closures](#the-two-regular-closures) | Centers, components and prime ideals in the actual algebra. |
| argument | [Denominators](#central-variables-and-common-denominators) | Faithfulness, finite translates, fraction embeddings and normalized ranks. |
| argument | [Specialization](#specialization-and-comparison) | Finite subspaces, lifting a full compression and distinguishing the ideals. |
| argument | [Scalar tests](#isolating-the-blocks-by-scalars) | The two criteria when the smaller division closure is regular. |
| argument | [Smaller fields](#smaller-fields-and-finite-conjugacy-classes) | Real approximation, scalar center-valued ranks and algebraicity over the invariant field. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual subgroup inclusions, regular modules, the cut form of (8), simple blocks and trace gaps. |
| dependency | [Finite conjugacy classes](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Commutativity of the finite-conjugacy subgroup for torsion-free groups. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Normalizations, spanning, strict minima, multiplier approximation and recovering relative inverses. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Schur realization with an actual invertible pivot. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Closure under matrix inverses over the smaller division closure. |
| support | [C104](Yin_C_A0104_v1.md#scalar-extension-at-the-first-coordinate) | Minimal tensor length for simplicity, verified here for arbitrary field extensions. |
| support | [C489](Yin_C_A0489_v1.md#statement) | Comparison with the previous approach using direct powers. |

### Decision reviewed-central-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:36 |
| status | proved |
| reason | Finite joins of translates enforce the fraction embeddings. Injectivity after specialization is detected on finite-dimensional coefficient spaces. The order on the resulting ideals gives the exact scalar criterion under regularity over the smaller field. The local wording after (5) spells out the support-rank convention checked in R728. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including the exact directions of the two order comparisons. |
| argument | [Two closures](#the-two-regular-closures) | Centers, components and prime ideals in the actual algebra. |
| argument | [Denominators](#central-variables-and-common-denominators) | Faithfulness, finite translates, fraction embeddings and normalized ranks. |
| argument | [Specialization](#specialization-and-comparison) | Finite subspaces, lifting a full compression and distinguishing the ideals. |
| argument | [Scalar tests](#isolating-the-blocks-by-scalars) | The two criteria when the smaller division closure is regular. |
| argument | [Smaller fields](#smaller-fields-and-finite-conjugacy-classes) | Real approximation, scalar center-valued ranks and algebraicity over the invariant field. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual subgroup inclusions, regular modules, the cut form of (8), simple blocks and trace gaps. |
| dependency | [Finite conjugacy classes](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Commutativity of the finite-conjugacy subgroup for torsion-free groups. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Normalizations, spanning, strict minima, multiplier approximation and recovering relative inverses. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Schur realization with an actual invertible pivot. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Closure under matrix inverses over the smaller division closure. |
| support | [C104](Yin_C_A0104_v1.md#scalar-extension-at-the-first-coordinate) | Minimal tensor length for simplicity, verified here for arbitrary field extensions. |
| support | [C489](Yin_C_A0489_v1.md#statement) | Comparison with the previous approach using direct powers. |
| review | [R728](../audits/reviews/Yin_R_A0728_v1.md#finding) | Independent review of both implications of (2), the smaller-field criteria, (3), the denominator argument, and the scope of the torsion-free alternative. |
