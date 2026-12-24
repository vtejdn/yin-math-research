---
author: Yin
---

# Independent review of uniform kernel tests for series with residually acting factors

## Finding

At 2026-12-24T05:20 UTC I found the full statement and argument of [C1584 v1](../../claims/Yin_C_A1584_v1.md#decision-initial) correct, including the examples.
I reviewed the proposal through its initial decision as an isolated agent with no role in its development.
I formed the finding from the fixed proposal, mathematical prerequisites, applicable rules and standard references, without development dialogue, defenses or prior findings on this proposal.
I checked the established inputs at their uses and consulted the corresponding prerequisite reviews at those interfaces.

### Group inclusions

The trace condition forces injectivity since \(2\) belongs to every valuation ring.
It gives positive translation length for each nonidentity element, so the finite marking suffices for Guirardel's reduction.
For a finite orbit of diameter \(D\), every orbit point lies within \(D/2\) of the midpoint of a diametral segment by the tripod identity.
The endpoints force uniqueness of this center, excluding torsion.
Every nontrivial finitely generated subgroup thus has positive first Betti number by the cyclic case or Corollary 7.3.
In a binary free splitting each factor is a retract and inherits the free action, so additivity strictly reduces this positive integer along each branch.
For an indecomposable noncyclic factor Theorem 7.1 lowers the tree dimension even when the splitting is trivial.
In dimension one the indicated boundary products are nonempty reduced words of infinite order, including both squares for the Klein bottle.
The resulting amalgams and free products therefore use injective edge maps.

The stabilizer calculations in [R341 v3](Yin_R_A0341_v3.md#whole-finding) and [R1540](Yin_R_A1540_v1.md#finding) apply to the trivial base as well.
Projection onto a factor gives product stabilizers, and pullback along a quotient gives stabilizers with the same kernel and lower-stage quotient.
Preimages preserve directed unions.
This proves precisely the extension closure needed at adjacent steps of the series.
For local indicability a nontrivial finitely generated image suffices, since its epimorphism onto \(\mathbb Z\) pulls back to one on the subgroup.

### Finite products and effective compactness

All entry polynomials belong to a single integer polynomial ring even across characteristics, since inversion uses the adjugate.
For each nonempty part killing a witness word, some entry of its difference from the identity vanishes on that part but survives in the parent family.
Thus each child ideal strictly contains the parent ideal, and the finite cover gives exactly the parent kernel by intersection.
The leading coefficient argument proves the ascending chain condition needed for this induction.
At a simultaneous separation step each word outside the common kernel has trace outside the valuation ring on a cofinite set of indices.
The ultraproduct consequently yields the required representation of the quotient itself.
Neither argument needs a computable bound on the number of factors.

Expanding commutators of products and using conjugation invariance shows inductively that the derived word values generate the required derived subgroup.
At depth zero the law forces the base group to be trivial.
In each active table the ring axioms and inverses give a field.
Mutual divisibility in \(O\) identifies exactly the same unit coset, and comparability and closure under addition give the stated valuation.
The determinant and multiplication requirements give a homomorphism killing the preceding subgroup, and the trace alternative puts its image in \(\mathcal B\).
Conversely separate witnesses for each required coset fill the tables by evaluation.
Every constraint uses finitely many bits and the schemas are uniform in all three integer inputs.
Compactness gives a finite inconsistent subsystem for each disjoint cylinder and a separating cylinder for each exterior point.
This justifies enumeration by finite truth tables, including \(h=0\) and empty markings.

### Consequences and examples

The enumeration and the inclusion in \(\mathcal H\) supply the hypotheses on the compact family in C1582 and C1583, as checked in [R1542](Yin_R_A1542_v1.md#finding) and [R1543](Yin_R_A1543_v1.md#finding).
The actual quotient must still be locally indicable, even inside the family when \(s>0\).
Only positive differences on used designated pairs require the rank gap.
For (3) the finite kernel grid and logarithmic hypotheses remain in force, and taking \(\delta=1/d\) and finitely many signed placements leaves only \(n,m,d,s,h\) in the choice of \(F\).

A surviving coordinate and retraction onto finitely many letters suffice for free group products.
Deleting a color produces exactly the loop relations with equal edge maps.
The retraction kernel has trivial vertex stabilizers, hence is free even for infinitely many loops.
Pulling back the remaining series and adjoining this kernel adds one level, starting from the trivial group for zero colors.
After padding and intersection, each successive quotient injects into the product of the corresponding free quotients by the coordinate maps.

### Sources and limits

I verified the cited statements and proof passages of Guirardel in arXiv v5, pp. 1438–1439, 1464 and 1466.
The attribution to Hermiller and Šunić matches Theorem A since a finite coloring also bounds clique size.
For the polynomial ring argument I checked the standard [Hilbert basis theorem specialization](https://stacks.math.columbia.edu/tag/00FO) in the Stacks Project, Lemma 10.31.3.
For the solvable base I verified [Bartholdi, arXiv v1, Proposition 7.1 and Example 7.3](../../literature/pdf/Bar17.pdf#page=51), which require no finite generation.
I found no unresolved source issue at these interfaces.
This review accepts the stated prerequisite results without reauditing their full proofs and covers neither an implementation nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1584_v1.md#statement) | All parameters, compact families, class inclusions, local indicability, tests and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1584_v1.md#argument) | Whole proof including the tree reduction, finite product induction, table projection, uniformity and arbitrary products. |
| [Finding](#finding) | [Guirardel](../literature/Gui04/Yin_U001.md#gui04-u001) | Trace criterion, Theorem 3.3, free group example, Theorem 7.1 and the Betti bound and base case in Corollary 7.3. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Graph presentations and stabilizers for actions without inversions, including infinite graphs. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Hierarchy, subgroup and finite product arguments, and their use with trivial base. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Compact family input, actual quotient, rank gaps and effective finite selection. |
| [Finding](#finding) | [C1583](../../claims/Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Joint logarithmic and rational tests, hypotheses and parameter dependence of (3). |
| [Finding](#finding) | [Hermiller and Šunić](../../literature/pdf/HS07b--arxiv-v1.pdf#page=2) | Theorem A on the color bound, used for attribution of the locally proved example. |
