---
author: Yin
---

# Matching at common positions and excluding retractions

For A0006 v2 on S42, C2698 gives the structure after matching site groups on a graph of groups.
C2697 treats stabilizers in a free factor of the position group.
Take trivial edge position groups and suppose all matched sites at each incidence share one position \(x\) on the initial side and \(y\) on the final side.
After replacing the path generator \(e\) by \(y^{-1}e x\), the position of every matched site is the identity.
This is an isomorphism of path groupoids, before imposing tree relations.
Every stabilizer from C2698 now lies in the free factor on the residual edge letters.

Allow any number of independent cycles of the type graph.
For each component suppose its group is finitely generated residually finite, or its group belongs to the same class and the automorphisms given by all loops generate an amenable group.
For each finite restriction of the matched pairs the stabilizers are finitely generated, and the hypotheses persist since groups can be identified along a path and loop images can only shrink up to conjugacy.
Keep the whole base graph and all vertex groups while imposing the finitely many matched pairs of site groups.
The word tests for the full group use only finitely many relations.
The product condition therefore passes by the finite word criterion.
In particular finitely generated residually finite lamps and arbitrary lamps with amenable loop images can coexist.

For a finite or countable connected graph with prescribed countable edge groups in a common class including a nonhalting group \(H\) of C2588, take one universal vertex for that graph using all end types.
Even in a loop use two separate types.
At each vertex keep a copy of every type, so one can realize the same decorated group at every vertex.
Each incidence uses just its designated site, and the type graph of the resulting assembly is a matching plus isolated vertices.
Hence all independent twists work.
One may take the site graph connected, with nonempty commutations and noncommutations, and with finitely many position orbits of edges when the input graph is finite.
For the full graph choose cliques at each position and complete bipartite links between successive positions of a Cayley graph of \(H\).
Use \(H\) for the shift.
For a double or a single HNN extension one can instead use the very same marked copy of the subgroup, with at most one independent cycle, so arbitrary automorphisms still work.

To eliminate a retraction when a designated edge group has an infinite order element with no square root, first identify its cyclic group with the index two subgroup of a fresh infinite cyclic group at that vertex.
Use one such extension per designated type and then take the envelope C2589.
These are free products and cyclic edge attachments which can all be made after the whole original graph of groups.
The joint condition is therefore retained.
All maps from each enlarged vertex to a sofic group are trivial.
For any graph the remaining stable letters give exactly the maximal sofic quotient, the free group of the base graph.
Choose edge group \(H*H\), and a product of nonidentity elements in its two factors.
This element has no square root, by the alternating reduced length of cyclic powers.
Both the edge and the enlarged vertices are torsion-free finitely presented and have trivial images under all homomorphisms to sofic groups.
No retraction from the enlarged vertex or from the resulting group to the edge exists.

## Uniform generator bound for finitely presented vertices

When the three-generator construction of D279 applies to the whole graph, attach any desired cyclic roots at the original vertices first.
The graph of the resulting vertices is obtained by adding the same cyclic edges to the original graph group.
Apply the three-generator change and then C2589 using two copies per attached group of a fixed two-generator invisible torsion-free finitely presented group from C2704 on the trivial input.
The resulting vertex needs only \(4+4\cdot4=20\) generators.
This observation applies to arbitrary original graphs with the product hypothesis, and does not require the vertex group to be a direct sum.
For countably many prescribed edge groups take one direct sum with a coordinate for every incidence at every vertex.
For a double or a self-identification at the very same subgroup, start from the regular connected graph product with one type above, using C2698 for a tree or a single cycle.
All finite index subgroups of the final group contain every vertex group by the finite permutation action on cosets.
Thus the square root obstruction at an edge of type \(H*H\) rules out a virtual retraction too.
The full graph group has a finite presentation in the finite graph case with finitely presented edge groups and the finitely presented starting vertices used here.
