---
author: Yin
---

# Coset labels for a determinant bound across nonamenable edges

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin on the undetected edge test of [S42](../strategies/Yin_S_A0042.md#route).
I want a common lower bound zero for all sizes, including torsion-free doubles whose edge is killed by all sofic quotients.
The question in [D115](Yin_D_A0115.md#finitely-presented-groups-with-a-nonabelian-free-edge) suggests looking at the incidences before any finite quotient of the vertex group.
Use the conventions on the measured determinant condition and Bernoulli shift in [C2535](../claims/Yin_C_A2535_v1.md#statement) and the amalgamation in [C2536](../claims/Yin_C_A2536_v1.md#statement).

Let \(J\) act on a countable set \(E\).
Assume just the measured condition on the action on \([0,1]^E\times[0,1]^J\) with independent labels.
Color the sites independently with \(q\) colors.
Send the free group on these sites to permutations of a finite set \(S\) using one permutation for each color, separating all the words of interest on distinct colors.
At group position \(j\) use the colors at \(j^{-1}e\).
Then conjugating by group shifts permutes the sites exactly, while every fixed nonempty reduced word in the sites stays nontrivial with high probability.
The independent regular factor supplies the labels at the positions \(J\times S\) needed for any Bernoulli test.
Check the order of the table reads and the passage to integrals.
Try the same for commuting copies and free products of a sofic lamp.

A group acting without inversions on a tree with a homomorphism to \(J\) injective on vertex stabilizers embeds in such a semidirect product.
Use a path from a vertex to its translate, recording oriented edges in the graph modulo the kernel.
Consecutive distinct edges cannot cancel in projection since the kernel is free on vertices.
The resulting \(J\)-set, extended from the image if necessary, asks for independent colors on the left cosets of the edge images.
For a double take the fold.

To get the required measured condition, restrict the action along another splitting of \(J\) over amenable edges.
On every vertex try the Bernoulli condition with labels on sets having amenable stabilizers, or finite models of the cosets on a residually finite vertex.
For (11) in D115 split off the group on the \(w\)-line along \(\langle w\rangle\).
The diagonal free subgroup on two neighboring sites lies in the line.
For a separate test one can take subgroups of a free product of two invisible cyclic groups in two copies of a group as in C2535 (3).
These can be nonabelian even when they have only amenable intersections with conjugates of the vertex groups.

The nearby comparison at search-result level is Gao, Kunnawalkam Elayavalli and Patchell on [soficity for actions on sets](https://arxiv.org/abs/2401.04945) and generalized wreath products.
Here the acting group may be nonsofic.
No assertion of soficity is needed for it.

## Finite graphs and local tests

For a fixed finite graph of sofic groups choose a finite permutation model at each vertex.
Give each vertex a private coordinate and give each nonedge a coordinate shared only at the two ends.
Use a large common alphabet of size divisible by all model sizes.
Each vertex acts on its product of coordinates by a random conjugate of repeated copies of its model.
Adjacent vertices then commute exactly.
In a reduced word, each repeated vertex has an intervening noncommuting vertex, so at least one shared coordinate has changed since its last use.
Exposing the conjugations successively, ask that each output coordinate be new since the start of the path.
After a vertex's first use its private value can match only its most recent output.
The changed shared coordinate separates the input even from that output.
Thus each input is fresh for its vertex, and the next output is fresh in each coordinate with high probability by approximate freeness in the original model and uniform choice of the conjugation.
This gives a direct finite proof of the graph product input.

For infinite graphs seek random maps into finite graphs preserving each fixed induced subgraph with high probability, equivariantly under simultaneous translation of the randomness and the vertices.
These maps can depend on the test and only need approximate equivariance at the tested pairs.
In particular truncate a graph to finitely many edge orbits.
If every retained orbit can be oriented with finite outdegree, color by iid names and the finite list of names at the outgoing neighbors.
The same applies using nonedges.
For arbitrary graphs with amenable point stabilizers, lift finitely many point orbits to free orbits at random using a minimum among labels indexed by a Følner set in each stabilizer.
The lifts can be arranged approximately equivariantly on any finite test.
The resulting graph on the free orbits uses adjacency of projections and can use the preceding coloring.
All this randomness is available in the regular Bernoulli shift.
Compare the cost in [C2359](../claims/Yin_C_A2359_v1.md#statement) for general graphs and the [graph product construction](Yin_D_A0115.md#keeping-the-top-group-unchanged) over regular sites.
Check whether the same argument gives the measurable determinant condition for extra labels at other sites.

## Arbitrary edge twists and a prescribed edge

The preceding graph bound with amenable stabilizers in particular gives the Bernoulli bound for a regular wreath product of a finite group with a group satisfying that bound.
I can use this in the construction (10) of D115 without assuming anything about a cyclic wreath tower in advance.

At each vertex take the graph product over the regular sites of a countable group \(J\) satisfying \(\mathsf B\), with the same residually finite site group and an arbitrary invariant graph.
Form the semidirect product with \(J\).
Take any finite graph of such groups, with an edge group \(A_e\) finitely generated at each edge, mapped at both ends into a finite induced product and a retract there.
On each finite list of normal form tests first choose finite quotients of the induced graph products separating the required nonidentity elements and exclusions from the retracts.
Use the finite collection of finite targets so obtained throughout.
For each \(A_e\) use the intersection of kernels of all its maps into these targets.
It has finite index and there are only finitely many maps to include.
Extend every such map separately at each end via the retraction.
Take the diagonal of all the local tests and these extensions, and translate as in (10).
Every coordinate of every translate restricts on the given edge by a homomorphism to a group on the list.
The kernel on this edge is thus exactly the indicated intersection, since all its maps appear at the identity coordinate.
Consequently the images of the edges are finite and match simultaneously at both ends, even for loops and arbitrary edge isomorphisms.
Use [C2536](../claims/Yin_C_A2536_v1.md#statement) and pass to larger and larger tests.

An arbitrary finitely generated residually finite group \(A\) can be the invisible edge.
Take an infinite-order invisible word \(w\) in \(J\).
Make as many consecutive powers of \(w\) as needed into a clique by taking all the corresponding invariant edges.
Each homomorphism to a sofic group identifies the site copies on this clique, so the common image is abelian.
Let \(d\) annihilate the torsion of \(A_{\rm ab}\), let \(x_i\) lift its free generators and write \(l_i\) for the corresponding integer coordinate maps.
Embed \(A\) by using \(d\) identity copies, followed by \(a\mapsto x_i^{-d l_i(a)}\) in a separate copy for each \(i\).
The sum on the abelianization is zero and there is a retraction by the first coordinate.
This includes torsion-free nonamenable groups, finite groups of any order and the entire family of twists.
For finite presentation use a finitely presented site group.
Test also the case of arbitrary noncommensurable vertex stabilizers by a separate argument where appropriate.
