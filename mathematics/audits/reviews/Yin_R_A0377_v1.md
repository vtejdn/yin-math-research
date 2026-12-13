---
author: Yin
---

# Independent review of intrinsic edge spaces and strict expansion

## Intrinsic edges

At 2026-12-13T05:17 UTC I reviewed the [working candidate dated 2026-12-13T05:12](../../claims/Yin_C_A0435_v1.md#decision-intrinsic-edges) for Yin as a separate agent outside proof development.
I received the fixed claim, the research objective and the scope of review, with no draft, development discussion or defense of the argument.
I reconstructed the proof and reported my initial findings before consulting the prior reviews of its inputs.
I also checked the clarified wording on maps after restriction to a common subgroup of finite index, the scope used in my initial inspection.
I find the entire [statement](../../claims/Yin_C_A0435_v1.md#statement) proved by the [argument](../../claims/Yin_C_A0435_v1.md#argument) under the stated assumptions.

### The action and the two rings

The quotient map is a covering because each incidence has a unique lift at a specified lift of its vertex.
Freeness gives uniqueness and the absence of inversions separates the two ends even for a loop in the quotient.
I used the [tree action check in R341 v2](Yin_R_A0341_v2.md#stage-zero-and-the-stabilizer-implication) for Diekert and Weiß, arXiv v3, Theorem 3.19 and Corollary 3.20, including infinite quotient graphs.
The quotient graph has trivial vertex and edge groups, hence \(F\) is free.

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) against [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
The trivial groups have denominator one, identical filtrations at every incidence and both closures equal to \(\mathbb C\).
The graph has denominator one by (2), and the torsion-free case gives the actual division ring \(D_F=R_F\).
In [C398 v1](../../claims/Yin_C_A0398_v1.md#conclusions) the graph ring here has just the free invertible letters outside a spanning tree over \(\mathbb C\), so it is \(P\).
Taking both modules equal to \(D_F\) in (5) gives the required first self-Tor vanishing.
I checked the [homology argument in R340](Yin_R_A0340_v1.md#projective-modules-and-homology) and the [Neeman–Ranicki source inspection](../literature/NR01/Yin_U001.md#first-tor-vanishing) for Corollary 3.27 applied to this universal matrix localization.
This reasoning needs no flatness of \(D_F\) over \(P\).

### Presentation, reduction and recovery

Each labeled parent variable records the sum of the given terms below it, by induction from the leaves.
The root equation imposes the original relation, also for a single vertex, and a zero relation can be discarded.
Each labeled occurrence has at most one translate at any specified vertex or edge.
Thus finitely many prototypes give finite local spaces and finitely many nonzero orbits even when the action is not cocompact.
The map on quotients induced by passage to the images is surjective and has the evaluation into \(M\) as a left inverse after identifying the old quotient with \(M\).
The two edge inclusions are then injective.

At a leaf of a nonempty finite support forest a nonzero edge term has nonzero boundary.
Adjoining a vertex to a connected subtree quotients the direct sum by the pairs \((u,-u)\) from the connecting edge.
Each summand embeds and their intersection is that edge image.
Iteration gives the finite dimension formula, and finite support permits passage to unions and to the two whole components of a cut.
Transport of bases makes each orbit sum free.

A complement to the incident span would give a free summand surviving extension, contrary to (1).
One orbit of selected incidences meets each vertex at most once.
At a selected end write \(S\) for the sum of the other images and choose \(B\) complementary to \(S\cap M_e\) in \(M_e\).
Then \(M_p=S\oplus B\).
The other end retains the full image of \(M_e\), even if it is itself selected for a different edge, because its incidence with \(e\) is unselected.
Thus eliminating \(B\) uses only retained vertex vectors and creates no further relations.
The finite edge dimension sum drops, so the procedure terminates.

For a map between finitely generated modules, finite expressions for the generator images give a displacement bound \(b\) valid for every translate.
Depth at least \(r+b+1\) on a given side of the cut therefore maps into the span at depth at least \(r\) on that side.
Applying this to both directions of the identity gives independence of placements and lists.
In a reduced system moving outward repeatedly gives a finite expression at every prescribed depth, with a leaf contributing zero.
This identifies the intersection of deep spans with the entire component span, hence recovers the edge by intersection across the cut and each vertex by summing incident images.
It proves uniqueness and functoriality, including transport by isomorphisms of actions.

For \(H\le F\) of finite index, [coset expansion](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) identifies \(P\otimes_{\mathbb CH}D_H\) with \(D_F\) by multiplication as a left \(P\), right \(D_H\) bimodule.
Indeed the same left coset representatives are right bases on both sides.
Restricting the free resolution therefore preserves both vanishings in (1), with no normality assumption.
The diagram remains reduced and each orbit splits into \([F:H]\) orbits.
This also gives the map assertion after common finite-index restriction on the same tree.
Tensoring the resolution over \(P\) gives equal finite ranks by (1), proving (2).
The vertex spaces generate \(M\), so the sum is positive for \(M\ne0\).
Direct sums preserve reduction and give split additivity.

### The transpose

Any map to \(P\) vanishes by composing into \(D_F\) and using adjunction.
The dual differential is therefore injective, and it becomes invertible over \(D_F\) since conjugation in the group basis and adjoint preserve the division closure and compose to the indicated linear anti-involution.
Its cokernel again satisfies (1).
The length-one resolution kills the second Ext, giving exactness of the contravariant functor on the stated sequences, and evaluation on finite free terms identifies the double dual.

If an edge representative contributes the signed block \(A g\) at a translated vertex, its transpose at the vertex representative contributes \(A^{\mathsf T}g^{-1}\) at the corresponding translated edge.
Thus identifying the two endpoint copies first leaves precisely the transpose relations.
The signed restrictions of a vertex functional are injective as a tuple by spanning.
If supported in one incidence they vanish by spanning with that incidence omitted, proving injectivity of the new edge maps.
Extension of any functional from one old edge makes its new coordinate redundant modulo the vertex relations.
The new diagram is reduced and has the same edge dimensions, proving dual invariance.

### The weak inequality

Orbitwise complements split the source and target assignments, so injectivity implies the dimension inequality.
Conversely a division ring kernel vector has finite basis support in the algebraic direct sum.
Local finiteness allows retention of all individual incidence images of these basis elements in finite target blocks.
No other orbit can contribute to the boundary of an assignment supported in this restriction.

Write \(p_v\) for the path word to the chosen lift and \(a_e\) for the black-to-white letter.
For right translation the path to the root translated by \(gh\) reads the path to its translate by \(h\) followed by the \(h\)-translate of the path for \(g\), up to backtracking.
Inversion gives a homomorphism, injective since a nonempty reduced loop has a nonempty reduced word.
An incidence from \(y\) to \(xg\) consequently gives \(g\mapsto p_xa_e^{-1}p_y^{-1}\).
Left row multiplication by \(p_x^{-1}\) and right column multiplication by \(p_y\) leave distinct inverse letters even for parallel edges.

Right cosets preserve the regular kernel trace, and elimination over the actual division ring reduces a finite matrix to an identity and zeros by units in the affiliated algebra.
These units preserve rank since multiplication cannot increase rank and the inverse gives the reverse inequality.
I checked [C397 v1, (1)](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) and [R339](Yin_R_A0339_v1.md#strict-free-rank) with trivial coefficient group, zero constant matrix and just the finite set of active inverse letters.
Its unnormalized trace gives ordinary complex dimension for the sum of coefficient images.
Replacing a deficient subspace by the direct sum of its block projections preserves every coefficient image and can only increase the input dimension.
The images sum separately at the white blocks, giving precisely the required deficient assignment.
With no active letter a nonzero input line suffices, and a zero source has no kernel to test.

### The augmented system and the converse

Choose each new labeled coordinate at its own position in the finite lift as a free basis element.
The auxiliary matrix then has constant coefficients, even for overlapping translates.
With \(b\) black vertices it has \(b-1\) rows by the edge count of the tree.
Connectedness makes its kernel exactly the common diagonal, including \(b=1\).
Complex changes of basis split this matrix over both \(P\) and \(D_F\).
The diagonal contributes \(z\) in the old target, so an extended preimage of \(z\) gives an augmented kernel vector with diagonal parameter one by negating the old input.

For the deficient assignment supplied by the weak criterion the auxiliary projection of its boundary contains the image of the difference map on the projected inputs \(L\) after extension.
Indeed each projected input lifts locally to the assignment and all its old input terms have zero auxiliary output.
The restricted difference map loses at most one dimension, and the projection kernel contains the old boundary of \(U^0\).
The deficit hence forces \(|\partial_{\rm old}U^0|<|U^0|+1\), impossible for \(U^0\ne0\) by integrality and strict expansion.
The restricted augmented map has a nonzero extended kernel by the deficit.
Old injectivity makes the diagonal parameter nonzero.
Right multiplication by its inverse restores the diagonal entries to group elements in orbit coordinates.
The local graph maps from \(L\) are complex linear and extend on complements, so they take this finite vector back into the old \(P\)-module.
Its image is \(-z\), establishing the natural cokernel injection by right exactness.

For the converse, tensoring the augmented tree chain sequence over \(\mathbb C\) preserves exactness.
At one representative of each orbit choose a complex basis of the coefficient module.
All diagonal translates of these vectors form a complex basis because stabilizers are trivial, so the chosen vectors form a \(P\)-basis.
This gives projective dimension at most one on either side.
For \(M\subseteq V\) with \(V\) a right \(D_F\)-space, the second Tor of \(V/M\) vanishes and the first Tor of \(V\) vanishes by taking a direct sum of copies of the self-Tor calculation.
Thus the first Tor of \(M\) vanishes.
The given embedding factors through the natural map into \(M\otimes_P D_F\), so that map is injective.
Equality for a nonzero assignment would make the restricted map onto its boundary after extension, killing a nonzero individual vertex vector in \(M\), contrary to the initial diagram.
For total black dimension \(n>0\) the integer surplus of at least one gives (4) with \(\epsilon=1/n\).
For \(n=0\) every positive choice works.

### Sources and limits

For attribution I checked [Cohn, 2006 NetLibrary edition, Corollary 7.11.8, p. 507](../../literature/pdf/Coh06.pdf#page=531) and the conventions on [pp. 107–108](../../literature/pdf/Coh06.pdf#page=131) and [p. 110](../../literature/pdf/Coh06.pdf#page=134).
The group algebra of a free group on any set over a field is a free ideal ring on both sides, which implies heredity here.
The tree calculation proves the required bound directly.
I used the earlier independent findings only for the unchanged inputs indicated above and did not re-audit the full external proofs.
I found no unresolved source or mathematical dependency for the stated result.
The count refers to the given tree, the strict criterion tests every nonzero assignment of finite total dimension, and the converse supplies a particular presentation.
This finding gives no completion of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) for general torsion-free groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Intrinsic edges](#intrinsic-edges) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Intrinsic edges](#intrinsic-edges) | [Statement](../../claims/Yin_C_A0435_v1.md#statement) | All hypotheses and conclusions, including (1)–(4), common finite-index restriction, duality and arbitrary local coefficient dimensions in (3). |
| [Intrinsic edges](#intrinsic-edges) | [Argument](../../claims/Yin_C_A0435_v1.md#argument) | Whole proof for arbitrary stated free actions, including reduction, transpose, letter embedding, finite augmentation, descent and the converse. |
| [Intrinsic edges](#intrinsic-edges) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Trivial stabilizers, division closure, graph localization, first self-Tor and finite-index expansion. |
| [Intrinsic edges](#intrinsic-edges) | [C397 v1](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Formula (1) for finitely many free letters with complex matrix coefficients and zero constant term. |
| [Intrinsic edges](#intrinsic-edges) | [C398 v1](../../claims/Yin_C_A0398_v1.md#conclusions) | Graph ring with scalar vertex and edge rings and both modules equal to the actual division ring in (5). |
| [Intrinsic edges](#intrinsic-edges) | [Cohn](../../literature/pdf/Coh06.pdf#page=531) | Corollary 7.11.8 for attribution of heredity over the free group algebra. |
