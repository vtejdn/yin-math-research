---
author: Yin
---

# Enlarging an incidence group within the same class of presentations

The [connected affine examples](Yin_C_A0653_v1.md#statement) for A0008 require special choices of the geometry and the edge injections.
On 15 December 2026 UTC the main researcher for Yin asked instead which parts of an arbitrary starting example could be kept.
Here all the original relations, local groups and matrices are retained in embedded copies.
We lose the requirement of an affine realization.
This construction for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) uses the [explicit finite power comparison](Yin_C_A0652_v1.md#statement).

## Statement

Take any finite incidence presentation \(N\) with groups \(K_v=C_\ell^2\), line groups \(L_f=C_\ell\), degree \(\ell+1\) at each \(v\) and matrices \(W_v\) satisfying [C644](Yin_C_A0644_v1.md#statement).
Thus \(\ell\) is an odd prime distinct from the characteristic \(p\) of the field of size \(p^h\) used for the matrices.
Their sum is \(I_m\), each line sum is zero, and
\[
           T=\sum_v r_v,\quad r_v=\operatorname{rank}W_v,\qquad
           \gamma=m-T/\ell^2>0 .
\]
Let \(s=|F|\) be the number of lines.
Assume the bipartite graph has girth at least an even integer \(g\ge14\).

For every sufficiently large \(L\) one can choose \(J_0\) copies of the input, using disjoint copies of \(V\) and relabeling \(F\) within each copy by an injection to \([L]=\{1,\ldots,L\}\).
Identify all lines bearing a common new label, using their prescribed generators and otherwise keeping the original edge injections.
There are no further relations.
The number \(J_0\) is asymptotic to \(L^{1+1/(g+2)}\).
The resulting graph is connected, has all \(L\) labels and has girth at least \(g\).

The new incidence group \(G\) is word-hyperbolic.
Each copy of \(N\) maps injectively to \(G\).
In every nontrivial homomorphic image of \(G\), at least half the copies retain injective maps on all their local groups.
More precisely, for a homomorphism \(\psi:G\to B\) of nontrivial image,
\[
           J_0m-\sum_{i=1}^{J_0}\sum_v\frac{r_v}{|\psi(K_{i,v})|}
                              \ \ge\ J_0\gamma/2,                           \tag{1}
\]
where \(K_{i,v}\) is the copy at \(v\) in block \(i\).

For any \(k\ge1\) with \(p^k\equiv1\bmod\ell^2\), there are integral matrices \(A,S\) on \(G\) of sizes \(hJ_0(m+T)\) and \(hJ_0m\) respectively with \(A\) invertible over \(\mathbb QG\), \(S\equiv I\bmod p\) and
\[
        \mathcal P_B(\psi(A))\le -khJ_0(\gamma/2)\log p,\qquad
        \dim_{\mathcal N(B)}\ker\lambda_B(\psi(S))\ge hJ_0\gamma/2          \tag{2}
\]
simultaneously for all such maps, with [the A0008 convention](../tasks/Yin_T_A0008_v2.md#contract).
The group \(G\) has the pair and defect ideal of [C652 (3)](Yin_C_A0652_v1.md#statement) on the power given there with \(M=2^{2g+4}\), using the new data.
In particular that power fails stable finiteness over \(\mathbb F_p\).
This does not show failure on the same power of \(N\), or decide whether hyperlinear images of \(N\) extend.

## Argument

### Choosing the incidence pattern

Fix one input vertex and three distinct labels \(f_1,f_2,f_3\) at that vertex.
Fix \(\delta\) with \(0<\delta<\gamma/(8sT)\).
Since \(m\le T\), we have \(\delta<1/2\).
Set
\[
           e_0=\frac1{g+2},\qquad \kappa=e_0/2,\qquad
           J=\lceil L^{1+e_0}\rceil .
\]
Take \(J\) independent uniformly distributed injections of \(F\) into \([L]\).
Form a bipartite graph with these blocks on one side and the labels on the other, joining a block to its image.
We retain whole blocks only.

With probability tending to one the following hold.

1. No two distinct simple cycles of length less than \(g\) meet or have block vertices adjacent to a common label.
2. Each label occurs in at most \(2sJ/L\) blocks.
3. For every nonempty \(U\subseteq[L]\) of size \(u\le(1-\delta)L\) and every \(U'\subseteq U\) of size \(u'\ge L^{-\kappa}u\), more than \(g u'\) blocks send the first two specified labels outside \(U\) and the third into \(U'\).

For the first assertion consider the two cycles together with the joining path of length two through a label when needed.
There are finitely many combinatorial types depending on \(g\).
Such a connected graph with \(b\) blocks, \(l\) labels and \(e\) edges has \(b\le g-2\) and \(e\ge b+l+1\), since a spanning tree with just one additional edge has a unique simple cycle.
For a block required to contain \(j\) specified labels the probability is zero for \(j>s\) and otherwise
\(\prod_{i=0}^{j-1}(s-i)/(L-i)=O(L^{-j})\).
Summing over embeddings, the expected number for each type is
\[
               O(J^b L^{l-e})=O(L^{b e_0-1})=o(1).
\]
Here the expectation is for distinct cycles as subgraphs, ignoring traversal direction and starting edge.

For the second assertion the degree \(X\) of one label has mean \(\mu=sJ/L\).
Since \(\mathbb E 2^X\le\exp(\mu)\), the probability of exceeding \(2\mu\) is at most \(\exp(-(2\log 2-1)\mu)\).
This remains negligible after multiplication by \(L\).

For the third assertion the number \(Y\) of successful blocks for fixed \(U,U'\) has mean
\[
       \nu= J\,\frac{u'}{L}\frac{L-u}{L-1}\frac{L-u-1}{L-2}
                 \ \ge\ (\delta^2/2)L^{e_0}u'
\]
for large \(L\).
The bound \(\mathbb E 2^{-Y}\le\exp(-\nu/2)\) gives probability at most \(\exp(-(1-\log 2)\nu/2)\) for \(Y\le\nu/2\).
For large \(L\) this covers \(Y\le gu'\).
There are at most \((2L)^u\) choices for the two sets at a given \(u\).
Since \(\nu\ge(\delta^2/2)L^\kappa u\), the sum of these failure probabilities tends to zero by the geometric series.
All probability estimates use the fixed input, \(g\) and \(\delta\) as constants.

Delete all blocks lying on simple cycles of length less than \(g\).
By the first property at most \(g/2\) deleted blocks are incident to any one label, since they must belong to a single such cycle.
At most \(gL/2\) blocks are lost, so \(J_0/J\to1\).
The remaining graph has girth at least \(g\).
For each pair \(U,U'\) above at most \(gu'/2\) successful blocks were deleted.
In particular there is still a successful block for every pair.
Taking \(U=U'\) a singleton shows that all labels remain.

### Replacing the blocks

Replace each block by the full input incidence graph with the indicated labels.
A simple cycle within one copy has length at least \(g\).
For any other simple cycle consider its maximal runs of edges in the same copy, cyclically.
At a change of copy the common vertex is a label.
The two labels at the ends of each run are distinct by simplicity, and the run has length at least two.
Replacing each run by two edges through its block gives a closed walk of no greater length in the remaining block graph, with no immediate reversal, including at the join.
It contains a simple cycle, proving the girth bound.
This construction introduces no repeated incidence at an input vertex.
Labels even have different sets of neighbors since each is used by many blocks, by the singleton estimate, and two shared neighbors would give a four-cycle.

If there were different connected components, some component would have a nonempty label set \(U\) of size at most \(L/2\), since every vertex has positive degree.
The successful block for \(U'=U\) puts the distinguished third label in \(U\) and the other two labels at the same vertex outside \(U\).
This is a contradiction.

### Embedding the individual groups

Apply [JZ26, Proposition 3.1, pp. 8–10](../literature/pdf/JZ26.pdf#page=8) to the original and the new incidence graphs.
At each vertex the incident lines still have pairwise trivial intersection as prescribed subgroups.
The proposition gives the embeddings of the finite local groups and word-hyperbolicity.
For the embedding of a whole copy use the Euclidean developments in that same proof.
They are locally finite complete \(\mathrm{CAT}(0)\) complexes.
Use the angles \(\pi/3,\pi/2,\pi/6\) at a point vertex, a line vertex and the cone vertex respectively.

For a fixed copy the maps of generators give a homomorphism \(\phi:N\to G\).
There is an equivariant triangle map from the old development to the new one.
In the coset description a simplex with label \(n\) and simplex group \(H\) goes to the corresponding simplex with label \(\phi(n)\) modulo its new simplex group.
This is well defined since \(\phi\) respects each of the local groups, inclusions and trivial twists.
Each closed triangle maps isometrically.
The following check uses the links described on [p. 9](../literature/pdf/JZ26.pdf#page=9).

* At a point vertex the map on links is an isomorphism, since no new incidence is attached at that point and all finite groups and maps there are unchanged.
* At a line vertex the old complete bipartite graph is included in the new one with the part indexed by the elements of the cyclic group unchanged.
  Every excursion outside the smaller graph joining two distinct old directions has length at least \(2(\pi/2)=\pi\).
* At a cone vertex the map is the inclusion of the incidence graph of the block.
  A path of length less than \(\pi\) shortening a distance by leaving that graph must contain an excursion between two distinct labels of the block with no intervening old edge.
  In edge counts this excursion would use fewer than six edges.
  Closing it through the old block vertex of the block graph and compressing its other runs as above gives a cyclically reduced closed walk of length less than eight in a graph of girth at least \(g\), impossible.
  Here the excursion can be taken simple, since the finite metric graph admits shortest paths.
* At interior points of edges the incident triangles give arcs of length \(\pi\) between the two edge directions.
  An added arc cannot give a shortcut of length less than \(\pi\).
  The link of an interior point of a triangle is unchanged.

Consequently any two directions at distance at least \(\pi\) in an old link still have distance at least \(\pi\) in the new link, including pairs in different components of the old link.
An excursion with identical endpoints can just be deleted.
The same reasoning applies to arbitrary points of the links since each link edge of the old subgraph is retained in full.

A geodesic between two cone vertices in the old development is piecewise straight in finitely many triangles.
Its compact image meets only finitely many closed cells by local finiteness.
Each Euclidean simplex is convex, since a straight segment in it is locally geodesic in the development away from its endpoints, also when the segment lies on an edge.
For the last assertion one can use the Euclidean half-planes glued along the edge in a small neighborhood.
The local geodesic criterion and angle comparison here are [Osajda and Przytycki, Theorem 2.2 and the following discussion, pp. 3–4](../literature/pdf/OP22.pdf#page=3), using barycentric subdivision if necessary.
The link distances are unchanged by subdivision.
At the breakpoints the angle of the image is still \(\pi\).
The image is therefore a geodesic of the same length.
The cone group is trivial, so different elements of \(N\) give different translates of the cone vertex.
If they had equal \(\phi\)-images the geodesic between their translates would map to a positive length geodesic with identical endpoints.
This proves injectivity.

### Closing up a set of lines

Select at least \(\delta L\) labels, and repeatedly adjoin all the labels at a vertex as soon as two of them have been selected.
Use simultaneous rounds.
If \(U\) is the current set of unselected labels and \(U'\) is the set remaining unselected after one round, then for nonempty \(U\)
\[
                               |U'|<L^{-\kappa}|U|.
\]
Otherwise a successful block for these two sets has two labels selected and its third label unselected even after the round, contrary to the rule at their common vertex.
Thus all labels are selected after at most \(2g+4\) rounds, since the original size is at most \(L\) and \((2g+4)\kappa=1\).
This conclusion gives the word length bound in [C652](Yin_C_A0652_v1.md#word-length-and-the-incidence-inequality) for any such initial set.

In a nontrivial image the set of killed labels is closed under the rule and cannot be all labels.
Hence it has size less than \(\delta L\).
More generally any set \(Z\) of fewer than \(\delta L\) labels meets fewer than \(2\delta sJ\) blocks by the upper degree estimate.
The fraction of blocks it meets is at most \(4\delta s\) for large \(L\).
In particular for the killed set more than half of all blocks have no killed labels.
Every vertex group in such a block maps injectively since its nonidentity elements are covered by its lines of prime order.

### The deficit and the uniform witnesses

Use the original \(W_v\) on a separate coordinate summand of size \(m\) for each block, zero on the other summands.
Their sum is the identity of size \(J_0m\).
The sum on any label is zero in each summand separately.
The ranks remain \(r_v\) at the corresponding vertices.
In a block with no killed labels the difference between \(m\) and the sum of the ratios in (1) is exactly \(\gamma\).
In any other block it is at least \(m-T\ge\gamma-T\).
This proves (1), since \(4\delta sT<\gamma/2\).

For the word bound of C652 one must also test arbitrary sets of labels of weight at least the threshold.
For any \(Z\) of size less than \(\delta L\), at a point \(v\) in a block \(i\) let \(c_{i,v}\) count its incident labels in \(Z\).
In each untouched block the sum over \(v\) of \(r_v(1+(\ell-1)c_{i,v})/\ell^2\) is \(T/\ell^2\).
In every touched block it is at most \(T\), since \(c_{i,v}\le\ell+1\).
The same estimate places the total strictly below \(J_0m\).
Thus the weight threshold of C652 implies \(|Z|\ge\delta L\), as needed.

Finally use the [integral elimination of C464](Yin_C_A0464_v1.md#integral-elimination) over \(G\) with the direct sum of the vertex averages in their stated multiplicities and the identity as the two projections, and the [integral pivot of C644 (3)](Yin_C_A0644_v1.md#reduction-to-a-finite-family-of-cyclic-subgroups).
All rational inverse and projection identities persist under every group map.
Only the trace bound on the vertex averages changes, with each average sent to the average of its image.
The Schur complement calculation of C464 and the image estimate of C644 therefore give (2) for the original matrices in every nontrivial image, using (1).
The claim about one pair on a direct power is now [C652](Yin_C_A0652_v1.md#decision-reviewed-split-inclusions).

### Sources and limits

For the random construction compare [Kun, arXiv v2, Section 4, Lemma 10, pp. 8–9](../literature/pdf/Kun13--arxiv-v2.pdf#page=8).
The comparison on 15 December 2026 UTC concerns the method of independently selecting tuples and deleting short cycles in high girth relational structures.
The survival estimate for sets down to singletons, the upper bound on losses at each label and the embedding of the old groups have been argued separately here.
The Euclidean developments and the corresponding hyperbolic version are used at the [inspected scope of JZ26](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters).
No additional developability assertion for complexes of infinite groups is needed.

## Current assessment

[Selected decision](#decision-reviewed-enlargement)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:00 |
| status | open |
| reason | The expansion property survives deleting entire blocks on short cycles. The embedding of each old development and the resulting comparisons for all images await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All input systems with the stated girth, the simultaneous embeddings, connectedness, quantitative image bounds and one pair on the indicated power. |
| argument | [Argument](#argument) | Selection of the labels, cycle control, comparison of links, propagation from a positive fraction of labels and the three witnesses. |
| dependency | [JZ26, Proposition 3.1](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Complete Euclidean developments, the links of the local groups and the word-hyperbolic conclusion. |
| dependency | [Osajda and Przytycki, Theorem 2.2](../literature/pdf/OP22.pdf#page=3) | Local geodesics and the comparison of the link distance with the Alexandrov angle on pp. 3–4. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | Integral matrix with rational inverse and the logarithm computed from both projection corners. |
| dependency | [C644](Yin_C_A0644_v1.md#statement) | Incidence identity and regular dimension test, including the fixed matrix congruent to the identity. |
| dependency | [C652](Yin_C_A0652_v1.md#statement) | Split inclusion on the finite power, exact defect ideal and persistence for the specified maps. |
| support | [Kun, Section 4](../literature/pdf/Kun13--arxiv-v2.pdf#page=8) | Comparison with construction of high girth relational expanders by sampling and deletion. |

### Decision reviewed-enlargement

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:07 |
| status | proved |
| reason | The review verifies simultaneous embeddings of all input copies by the comparison of links. The deficit and the three witnesses apply to the enlargement. They give no failure of stable finiteness of the original group by restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All input systems with the stated girth, the simultaneous embeddings, connectedness, quantitative image bounds and one pair on the indicated power. |
| argument | [Argument](#argument) | Selection of the labels, cycle control, comparison of links, propagation from a positive fraction of labels and the three witnesses. |
| dependency | [JZ26, Proposition 3.1](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Complete Euclidean developments, the links of the local groups and the word-hyperbolic conclusion. |
| dependency | [Osajda and Przytycki, Theorem 2.2](../literature/pdf/OP22.pdf#page=3) | Local geodesics and the comparison of the link distance with the Alexandrov angle on pp. 3–4. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | Integral matrix with rational inverse and the logarithm computed from both projection corners. |
| dependency | [C644](Yin_C_A0644_v1.md#statement) | Incidence identity and regular dimension test, including the fixed matrix congruent to the identity. |
| dependency | [C652](Yin_C_A0652_v1.md#statement) | Split inclusion on the finite power, exact defect ideal and persistence for the specified maps. |
| support | [Kun, Section 4](../literature/pdf/Kun13--arxiv-v2.pdf#page=8) | Comparison with construction of high girth relational expanders by sampling and deletion. |
| support | [Osajda and Przytycki, p. 1](../literature/pdf/OP22.pdf#page=1) | Completeness of the complexes with finitely many triangle shapes. |
| review | [R608](../audits/reviews/Yin_R_A0608_v1.md#finding) | Independent assessment of the whole statement and proof, including all images, word lengths and the distinction between the new and old groups. |
