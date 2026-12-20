---
author: Yin
---

# Splitting the finite indecomposable components inside the original regular ring

The weights of the finite-dimensional representations in [C997](Yin_C_A0997_v1.md#the-normalization-and-the-missing-mass) give actual summands of the diagram over a star-regular ring.
Each multiplicity is a projective module.
After all the summands are removed, the residual diagram is unique up to isomorphism as well.
The splittings can be unbounded and need not be orthogonal.

## Statement

### Multiplicity modules

Let \(E\subseteq L^0(M)\) be a unital complex star-regular subalgebra for a von Neumann algebra with a faithful normal tracial state.
Use finitely generated projective right \(E\)-modules, represented by projections on finite columns, with dimensions from the summed trace.
An idempotent image is represented by its orthogonal range projection.
For a finite quiver \(Q\), let \(X\) be a diagram in these modules with arrows given by module maps.
Include loops and allow relations between paths.

For each nonzero finite-dimensional indecomposable complex representation \(C\) of the quiver put
\[
  H_C(X)=\operatorname{im}\big(\ker\delta_{X,C}\longrightarrow
                                      V_{X,C}/\operatorname{im}\partial_{X,C}\big), \tag{1}
\]
using the two systems of [C997, (1)](Yin_C_A0997_v1.md#two-representations) with second input \(C\).
Explicitly \(V_{X,C}=\bigoplus_i\operatorname{Hom}_{\mathbb C}(C_i,X_i)\), with \(X_i\) the module at vertex \(i\).
The kernel consists of diagram maps, and the relations are the arrow terms \(S_a C_a\) at the source and \(-X_aS_a\) at the target, with \(S_a:C_j\to X_i\) for \(a:i\to j\).
Everything is computed over \(E\).
This gives a finitely generated projective right module and an additive functor on the diagrams.

1. For any finite set \(\mathcal F\) of pairwise nonisomorphic labels \(C\) there is a diagram isomorphism over \(E\)
   \[
             X\simeq \bigoplus_{C\in\mathcal F} C\otimes_{\mathbb C} H_C(X)
                               \ \oplus\ X_{\mathcal F},\qquad
                   H_C(X_{\mathcal F})=0\quad(C\in\mathcal F).       \tag{2}
   \]
   Here the arrow action on each displayed term is on \(C\) alone.
   The residual diagram is determined up to isomorphism.
   If a label has nonzero multiplicity it satisfies all the imposed complex path relations of \(X\).
2. At most countably many isomorphism classes have nonzero multiplicity, and
   \[
                  \sum_{[C]} d_C\dim H_C(X)\le \sum_i\dim X_i,
                           \qquad d_C=\sum_i\dim_{\mathbb C} C_i .   \tag{3}
   \]
   If \(E\) is closed in rank, (2) holds for the entire family with the direct sum completed in rank.
   The resulting \(X_{\rm res}\) is again determined up to isomorphism.
   It contains no nonzero direct summand \(C\otimes P\) with \(P\) finitely generated projective.
   More precisely any two splittings as in (2), finite for the same list or complete for the whole family, are carried to each other summand by summand by an automorphism of \(X\).
3. When the vertices are free as in C997, \(\dim H_C(X)=m_C(X)\).
   The same identity holds for all bounded central weights of the ambient algebra.
   If \(E=L^0(M)\), the dimensions of the \(H_C\) on every central cut classify diagrams with zero residual up to isomorphism.
   In particular the ordinary dimensions suffice when \(M\) is a factor.

The rank completion in 2 is the completion of the algebraic direct sum with distance given by the trace of the right support of a difference of columns in a finite partial sum.
It identifies with a projective summand of \(X\) as proved below.
It does not mean an arbitrary Hilbert space direct sum with uniformly bounded changes of basis.

## Argument

### Obtaining a summand from one quotient

By [the matrix operations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), matrices over \(E\) have relative inverses over \(E\).
The same is true on projections by extending the matrix by zero.
Kernels, images and cokernels on projective columns are therefore projective and all the corresponding quotient and inclusion maps split as module maps.
This proves the projectivity assertion in (1), and the diagram identities give functoriality by postcomposition.
A morphism \(f:X\to Y\) induces a map satisfying
\[
        \operatorname{rk} H_C(f)
              \le\sum_i(\dim_{\mathbb C} C_i)\operatorname{rk} f_i . \tag{4}
\]
Indeed it is induced by the direct sum of those copies of the vertex maps on the array spaces, restricted to kernels and passed to quotients.

For a second finite indecomposable \(D\) and a projective module \(P\) we have natural isomorphisms
\[
          H_C(D\otimes P)\simeq
             \begin{cases}
                P& D=C,\\
                0& D\not\simeq C .
             \end{cases}                                           \tag{5}
\]
Here and below identify isomorphic labels with one chosen representative.
For \(P=\mathbb C\) as a calculation over scalars, the annihilator of the relation space in (1) is the space of maps \(D\to C\) by trace duality.
Indeed pairing with each \(S_a\) gives the reversed intertwiner equation.
Consequently (1) measures the pairing of the two Hom spaces by the trace of the composition.
For \(D\not\simeq C\) every composition on \(C\) is singular, since otherwise \(C\) would split off \(D\).
Its trace is zero since an endomorphism of an indecomposable has just one eigenvalue on all vertices together.
For \(D=C\) the quotient is the scalar residue of the endomorphism ring, with identity giving a generator, by [C997](Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns).
Tensoring these finite systems over the field with \(P\) proves (5).
Under the identification for \(D=C\) a map \(C\otimes P\to C\otimes P'\) induces its matrix of maps on the multiplicity spaces reduced by the scalar residue on \(C\).
In fact the morphism space is \(\operatorname{End}(C)\otimes_{\mathbb C}\operatorname{Hom}_E(P,P')\), by solving the scalar intertwiner equations with entries in the vector space of module maps.

Write \(H=H_C(X)\).
Choose a module section \(u:H\to\ker\delta_{X,C}\) of the map to \(H\), and a module map \(v:V_{X,C}\to H\) extending that quotient map on the kernel and vanishing on \(\operatorname{im}\partial_{X,C}\).
The second map is obtained by retracting the full quotient onto its summand \(H\).
Evaluation gives
\[
              i:C\otimes H\to X,\qquad i(c\otimes x)=u(x)c .
\]
This is a diagram map since \(u(x)\) intertwines the arrows.
Choose vertex bases of \(C\).
Writing \(v\) as a row of maps from the individual coordinates \(X_i\) to \(H\), use those same component maps as the rows of \(p:X\to C\otimes H\).
Vanishing of \(v\) on each pair \(S_a C_a,-X_a S_a\) says exactly \(C_a p_i=p_j X_a\) with the identity action on \(H\), so \(p\) intertwines as well.
The sum of the diagonal entries of \(pi\) over all basis vectors of \(C\) is \(v u=I_H\).
Its scalar residue on \(C\) is therefore \(I_H/d_C\).

The ideal \(J\) of nonunits of \(\operatorname{End}(C)\) is nilpotent.
For this finite-dimensional radical theorem and Nakayama’s lemma see [Webb, Proposition 6.3.2(3)(c) and Theorem 7.3.1](../audits/literature/Web16/readme.md#yin).
For completeness, it is an ideal by [C990](Yin_C_A0990_v1.md#a-finite-pair-of-formulas).
The powers stabilize since the ring is finite dimensional.
If the stable left ideal \(L=JL\) were nonzero, take a shortest generating list as a left module.
Writing the last generator as a combination of the list with coefficients in \(J\) eliminates it, since the identity minus its coefficient is a unit.
Thus \(L=0\).
It follows that \(pi\) is invertible, since \(J\otimes\operatorname{End}_E(H)\) is nilpotent.
Replace \(p\) by \((pi)^{-1}p\) to obtain a retraction.
By (5) and the equality of dimensions, \(H_C(i)\) identifies \(H\) with the entire multiplicity module in \(X\).
The complementary idempotent therefore has zero \(C\)-multiplicity on its image.
Formula (5) leaves all other multiplicities unchanged.

This proves (2) by finite iteration, including (3) for each finite list.
A path relation restricts to the corresponding relation on every summand, and a nonzero complex matrix cannot act as zero after tensoring by a nonzero complex vector space.
Thus the occurring labels satisfy the relations.
Faithfulness of the trace on nonzero projective modules and (3) give countability.

### Rank completion and uniqueness

When \(E\) is closed in rank it is complete in rank, also on finite columns, by [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor).
In particular all projective summands are complete.
Apply the finite construction successively on the complements, obtaining idempotents \(e_C\) on \(X\) annihilating each other in both orders.
Their sum converges in rank to an idempotent \(e\) by (3), subadditivity of rank and [continuity of the ring operations](Yin_C_A0417_v1.md#operations-and-limits).
The equations with the arrows persist as well.
By (4), \(H_C(e)\) is the identity for every label.
Thus the image of \(I-e\) has all multiplicities zero and by (5) has no summand of the indicated form.

The partial direct sums embed in \(X\) preserving the rank distance of columns.
Indeed any matrix multiplication on columns is nonexpanding for that distance, and each finite inclusion has a left inverse.
Here one can represent a projective module by any of its projection models since the isomorphism and its inverse are matrix maps.
For every \(x\) in \(eX\) the partial sums applied to \(x\) converge to \(x\) in rank by the product bound.
The image \(eX\) is complete, proving the description as a completed direct sum.

For uniqueness, first consider a map of two **finite** sums of the displayed blocks inducing isomorphisms on the indicated \(H_C\)'s.
It is an isomorphism.
Indeed each diagonal block is invertible by (5), using the given multiplicity isomorphism to identify the two multiplicity modules and then the nilpotent ideal argument above.
Eliminate one such block by row and column shears of diagram maps.
The remaining map still induces the required isomorphisms, since a correction through the deleted block acts by zero on every other multiplicity.
Induction finishes the argument.

For two splittings let \(e,e'\) be the idempotents onto the two sums.
Projection by \(e'\) maps \(eX\) to \(e'X\).
On any common finite list the map from the first partial sum to the second by the second partial projection is an isomorphism, since on the multiplicities of the list both the first inclusion and the second projection are isomorphisms.
In the completed case the partial projections here extend from the algebraic direct sum by continuity, or equivalently by the isomorphisms to the indicated summands.
Both the norms of columns in rank distance and the dimensions of the tails are controlled by the finite sums of dimensions in (3).
In particular at every vertex the rank of the full map is at least the dimension of each finite partial sum there, by factoring the partial map through the full one.
These dimensions increase to the common dimension of the two sums.
For a splitting expressed as a completion this also follows from density, since the finite partial ranges have a supremum given by the rank limit of their increasing range projections.
Thus the full map is injective and onto by support dimensions, faithfulness and matrix regularity.
Its inverse is automatically a diagram map.

Consequently \(X=eX\oplus (I-e')X\), since projection onto \(e'X\) along the second complement is invertible on \(eX\).
The two residuals are therefore both isomorphic to \(X/eX\).
On the block sums choose the labelwise isomorphisms furnished by (5).
Their direct sum and its inverse extend to the completions since they preserve rank distances on finite sums.
The extensions are module maps by continuity of addition and right multiplication.
On projective modules they are again matrices.
Combining them with the isomorphism of the two residuals proves the automorphism assertion.
The same proof in the finite case uses no rank completeness.

### Which data determine a diagram

For free vertices the finite systems (1) compute exactly the multiplicities of C997.
Indeed all their kernels and images use the relative inverses in \(E\), which remain the same in \(L^0(M)\).
Thus the image module has the same representing projection after extension, with equality on every central cut.
This also gives the equality with any bounded central weight by step approximation.
For arbitrary projective vertices the same proof applies with the additional projection equations for the coordinates.

Over \(L^0(M)\) two such modules are isomorphic if and only if their dimensions agree on every central cut, by the [comparison of C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) applied to the full ring.
Indeed the unmatched projections after a maximal family of matches have disjoint central supports, so equal dimensions on all cuts force both to vanish.
This and (2) give the classification when the residuals vanish.

To see the remaining freedom in the residual part, let a single loop act by a Haar unitary \(u\) or by \(2u\), for example the coordinate and twice the coordinate on the circle with Haar measure.
Both have all finite weights zero by the [one-loop calculation of C997](Yin_C_A0997_v1.md#the-diagonal-of-two-scalar-spectral-measures).
On that circle algebra their polynomial matrix ranks agree since a nonzero polynomial minor has only finitely many zeros and the generic rank is unchanged by rescaling.
The two diagrams are not isomorphic even after trace-preserving inclusion in a larger finite tracial algebra.
Indeed an invertible affiliated \(v\) satisfying \(vu=2uv\) would have the same singular value distribution as \(2v\) by unitary invariance.
Then every positive tail equals its value at arbitrarily large arguments and hence is zero, a contradiction.

## Current assessment

[Selected decision](#decision-reviewed-finite-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:54 |
| status | open |
| reason | Determine whether the finite components of the rank lift to summands over the original star-regular algebra and how much of the remaining representation is determined. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projective multiplicities, simultaneous splitting, preservation of relations, uniqueness including the residual, and classification with no residual over the full affiliated ring. |
| argument | [Argument](#argument) | The two splittings of the quotient calculation, scalar residue and nilpotence, control of the completed sum, isomorphisms detected on multiplicities and the residual example. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The two algebraic systems, finite-label trace pairing, weighted multiplicities and scalar loop example. |
| dependency | [C990](Yin_C_A0990_v1.md#a-finite-pair-of-formulas) | The ideal of nonunits of a finite indecomposable endomorphism ring. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Closure under relative inverses of rectangular matrices and projective images. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of operations and supports. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness in finite trace. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison for the full affiliated ring using central cuts. |

### Decision reviewed-finite-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:58 |
| status | proved |
| reason | The two splittings of the quotient recover an invertible map modulo the nilpotent ideal. Every finite partial comparison survives in the completed sum and forces the full identification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projective multiplicities, simultaneous splitting, preservation of relations, uniqueness including the residual, and classification with no residual over the full affiliated ring. |
| argument | [Argument](#argument) | The two splittings of the quotient calculation, scalar residue and nilpotence, control of the completed sum, isomorphisms detected on multiplicities and the residual example. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The two algebraic systems, finite-label trace pairing, weighted multiplicities and scalar loop example. |
| dependency | [C990](Yin_C_A0990_v1.md#a-finite-pair-of-formulas) | The ideal of nonunits of a finite indecomposable endomorphism ring. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Closure under relative inverses of rectangular matrices and projective images. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of operations and supports. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness in finite trace. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison for the full affiliated ring using central cuts. |
| support | [Web16](../audits/literature/Web16/readme.md#yin) | Radical nilpotence and Nakayama’s lemma, proved here at the needed scope. |
| review | [R957](../audits/reviews/Yin_R_A0957_v1.md#finding) | Whole statement and argument, including projective vertices, arbitrary splittings, the rank completion and the residual example. The additional radical attribution was checked separately. |
