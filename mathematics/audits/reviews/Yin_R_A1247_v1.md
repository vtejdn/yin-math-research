---
author: Yin
---

# Division and determinant class with one fixed factor and one two-generator overgroup

## Finding

At 2026-12-22T18:30 UTC I independently reviewed for Yin the full [C1296 v1 candidate](../../claims/Yin_C_A1296_v1.md#decision-initial) registered at 2026-12-22T18:26 UTC.
I worked in a separate agent context and took no part in developing the proof.
For this initial review I received the candidate locator and requested scope without development discussion, author defenses or prior findings on the candidate.
I formed my findings from the statement, argument, relevant mathematical inputs, applicable rules and [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) before consulting reviews of the supporting claims.

The argument proves the closure assertion for each of the two properties, the simultaneous equivalences (2) and the stated consequences for the embedding and individual divergence.
I found no unresolved mathematical step in this scope.
This review makes no Task completion assessment.

### The two comparisons

On restriction to a subgroup the operator is a copy of the subgroup operator on every right coset.
The identity vector reads the trace on the identity coset, so both the singular measure with the diagonal sum and the rank agree, even for rectangular matrices.
In [C1191 (7)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) the two matrices testing a scalar division expression stay over the group ring because \(k\) is conjugation-stable.
Integral ranks force a nonzero such scalar to have rank one, hence full initial and final support and an affiliated inverse.
Conversely elimination over the actual division ring gives integral ranks.
Thus both properties can be tested one finite matrix at a time.

Joining \(Z\) to every vertex gives exactly the direct product by the defining commutations.
No pair missing an edge involves this vertex.
When the graph is complete, finite supports in the enlarged groups require just one copy of \(Z\) and a finite list of the original groups with repetitions, possibly empty.
In the induction of [C1294](../../claims/Yin_C_A1294_v1.md#making-the-subgroup-of-neighbors-into-a-centralizer), making the removed vertex \(v\) adjacent to all others strictly decreases the number of missing edges.
The acting free group fixes the full neighbor subgroup \(K\), including \(Z\).
A nontrivial coordinate at \(v\) has infinite orbit by translation of its nonempty finite support.
For each nonneighbor the same translation changes a chosen syllable of any nonempty word in its free product of conjugate copies through infinitely many values, leaving the reduced sequence of cosets unchanged.
Finite orbit therefore forces membership in the image of each nonneighbor deletion, whose commuting retractions have common image \(K\).
Both vertex embeddings agree on this subgroup.
The complete graph and every later step require no translation on \(Z\).
Coordinate-zero retractions and finite induced subgraphs give the original groups and arbitrary graphs.
Joining different graphs by all cross edges realizes their finite direct product with the same single additional vertex.

For operation 3 use the connected graph convention and injective incidence maps of C1293.
Multiplying each vertex and edge by \(Z\) identifies the copies along the spanning tree.
The remaining stable letters commute with that copy, and projecting away \(Z\) leaves precisely the original graph presentation.
This works for loops and infinite graphs as well.
In \(Z\times(P\rtimes F)\) a transporter generator conjugates the terminal embedding to the initial one on the entire enlarged edge group, acting trivially on \(Z\).
The inverse implements the reverse orientation.
The two extra generators belong to every testing subgroup \(S\).
A nontrivial projected word in \(F\) lies outside the cyclic subgroup on at least one of those letters.
Stripping its initial and final powers of that letter leaves a nonempty reduced middle, so conjugation by successive powers gives distinct projections.
In the kernel \(Z\times P\) the action of \(S\) has exactly the prescribed orbits in the second coordinate.
Consequently the finite-orbit set and the centralizer both equal \(Z\times A\), including when \(A=P\).

In both constructions the free quotient is locally indicable, since its nontrivial subgroups act freely on the Cayley tree and hence are free by the [tree criterion](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Every finitely generated subgroup with finite abelianization projects trivially to a locally indicable quotient.
Part 1 of C513 therefore suffices for division alone, and part 2 supplies determinant class with the additional hypothesis on the kernel.
This verifies the ambient hypotheses of C1293 for both comparisons with the original field \(k\).
Its individual conclusions need neither amenability of the action nor the field restrictions of its uniform estimate.

### Iteration and the single group

At a successor stage take one finite list, choosing one construction for each new entry.
For subgroup entries it suffices to treat the larger factors.
For directed unions each tested matrix uses one stage per such factor by directedness and finite support.
Each extension can then be reduced to its kernel with the other factors unchanged because the quotient of the product by their product with the kernel is the same locally indicable group.
For each graph of groups the second comparison reduces that entry to its old \(P\), with all the other entries absorbed in \(Z\).
These reductions give sufficient hypotheses for the original list, so no permanence assumption on an untreated entry is needed.
The remaining graph products are handled together with \(Y\) and all remaining old factors as \(Z\).
The preceding stage gives exactly the required products with repetitions.
Finite lists at a limit lie in a common stage, and the stages of a set of inputs to any operation have an ordinal upper bound.
This checks the closure quantifier including the case \(m=0\).

Write \(G=\bigoplus_i G_i\) for the restricted product of the given countable family.
Then \(G^{(\mathbb N)}\) is countable and has the required disjoint copies after reindexing.
It is a complete graph product.
A recursive presentation of \(G\) gives one of this new group by enumerating the copies and the cross commutations.
In [C746 (4)–(5)](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) the kernel acts with trivial edge stabilizers, vertex stabilizers conjugate to the old group and quotient a tree.
It is therefore a free product of copies.
The quotient \(F(D/A)\rtimes D\) has a finite series of free quotients at either HNN step, including the second where \(D\) has a free normal subgroup with quotient a product of two free groups.
Pulling the series back uses only allowed extensions.
The last free factor of rank two is allowed as well.
The first step expresses all original generators in three letters and retains a recursive presentation when given one.
In the second step the two conjugation formulas in the amalgam force the omitted relators on its common subgroup, giving finite presentation on recursive input.

The input to C745 is now finitely generated.
Its corrected diagonal has zero sum in the abelianization after repetition by the order of the torsion subgroup, embedding it in the derived group of an infinite cyclic extension of a finite power.
The finite cyclic positions with distinct ordered differences isolate the generator commutators at one site.
The translates project onto that factor, so their subgroup contains the normal closure of those commutators there.
The two placements of each generator also give surjections onto every pair of sites, as at most one placement meets the other site.
Thus the finite presentation result used in C745 applies when the factors are finitely presented.
The shift has infinite order even though it permutes a finite set.
This step uses only subgroups, finite powers and infinite cyclic extensions.
The general countable construction of C745 and any determinant assumption for its rank comparison are unnecessary here.
Torsion-freeness, diffuseness and left orderability pass separately to the initial restricted product by finite supports and the product properties, and through these two embeddings as in C749.

The construction uses none of \(Y,k,j\) or the choice of property.
Iteration gives every \(Y\times V^j\) in (2), and \(j=1\) gives the middle assertion.
Distinct copies in the embedded restricted product realize every finite list with its repetitions inside \(Y\times V\), including \(Y\) alone.
For the empty family the trivial group with the indicated marking works.
Under division throughout (1) the first equivalence also gives division on \(Y\times V\).
Failure of the second property on either side is then exactly the existence of an omitted-zero logarithm equal to \(-\infty\), since a bounded matrix has integrable positive logarithm in finite trace.
This yields no sign or uniform estimate for arbitrary markings.

### Source coverage

I found the source coverage sufficient for these uses.
I checked the cited arguments at the interfaces above and reused [R1245](Yin_R_A1245_v1.md#finding), [R1244](Yin_R_A1244_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding) for the unchanged graph and extension results.
For the group construction I used [R700](Yin_R_A0700_v1.md#finding), [R697](Yin_R_A0697_v1.md#finding) and [R696](Yin_R_A0696_v1.md#finding) at their embedding and presentation scopes.
In particular I relied on their recorded checks of the tree and normal form results of Diekert and Weiß, Chiodo's Theorem 2.2 on the recursive input and Bridson, Howie, Miller and Short's Theorem 3.7 on pair projections of index one.
I did not re-audit the original source proofs or the full analytic inductions underlying the reviewed transfers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1296_v1.md#statement) | Both choices of property, (1) with all operations, (2) with the same group, presentation, inherited properties and individual divergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1296_v1.md#argument) | Whole argument including both fixed-factor comparisons, closure on finite lists at every stage and both directions of the embedding comparison. |
| [Finding](#finding) | [C1294](../../claims/Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Individual graph induction, retractions and translations with the added vertex left unchanged. |
| [Finding](#finding) | [C1293](../../claims/Yin_C_A1293_v1.md#decision-reviewed-centralizer-edges) | Compatible embeddings, condition (2), integral rank criterion and the two individual implications. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Parts 1 and 2 for arbitrary locally indicable quotients, including free quotients. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup restriction of spectral measures and ranks with the summed matrix trace. |
| [Finding](#finding) | [C749](../../claims/Yin_C_A0749_v1.md#a-group-working-for-every-direct-factor) | Part 3 construction, reindexing, simultaneous embedding and the three group properties. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Free product decomposition of the kernel and series of free quotients at both HNN steps. |
| [Finding](#finding) | [C746 presentation](../../claims/Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | Countable and recursive cases before the terminal free product. |
| [Finding](#finding) | [C745](../../claims/Yin_C_A0745_v1.md#finite-presentation) | Finitely generated input, finite powers, cyclic actions, two-generator subgroup and paired projections. |
