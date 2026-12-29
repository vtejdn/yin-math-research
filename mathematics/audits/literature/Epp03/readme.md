# Eppstein on generators of embedded graphs

## Unaudited discovery overview

A tree-cotree decomposition partitions the edges of a graph on a surface between a spanning tree, a disjoint spanning tree of the dual and the remaining edges.
In the [arXiv version](../../../literature/pdf/Epp03.pdf), Section 3, Lemma 1 and the following paragraph explain how to retain a prescribed spanning tree by choosing the weights.
Lemma 2 associates generators of the surface fundamental group to the remaining edges.
Its proof contracts the first tree and joins the face polygons along the dual tree, leaving one boundary relation.
Theorems 1–4 in Section 4 concern maintaining the decomposition or testing orientability during updates.
Sections 5 and 6 apply the method to separators and to tree decompositions for graphs of small genus and diameter.

## Yin

On 29 December 2026 UTC I checked the [author's publication list](https://ics.uci.edu/~eppstein/pubs/graph-dyn.html) for the conference record and read [arXiv cs/0207082v1](https://arxiv.org/abs/cs/0207082v1), dated 24 July 2002.
The local PDF has 13 pages with matching printed numbers.
The search concerned a tree disjoint from a dual spanning tree for the periodic automorphism problem in [S49](../../../strategies/Yin_S_A0049.md#route).
I searched for tree-cotree decompositions and dynamic generators of embedded graphs.
The relevant passages are [Lemma 1 and its consequence on p. 4](../../../literature/pdf/Epp03.pdf#page=4) and [the boundary relation in the proof of Lemma 2 on p. 5](../../../literature/pdf/Epp03.pdf#page=5).
These identify the standard decomposition used also in [C1173](../../../claims/Yin_C_A1173_v1.md#all-divisors-occur).
The new application verifies its permutation version directly and requires a separate assignment of noncommuting labels.
I inspected the introductory account and later theorem statements for orientation and did not verify the dynamic algorithms or the conference pagination of individual lemmas.
