---
author: Yin
---

# Bernoulli determinant bounds from colorings of a graph with a group action

On 30 December 2026 UTC I studied the size of the possible loss in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route) for Yin.
The aim is the lower bound zero for all matrix orders, with an acting group which may itself fail soficity.
It suffices to add labels to one probability preserving action of this group.
For the free product of the site groups, no condition on the action on the sites is needed beyond the measured determinant assumption below.

## Statement

Take a countable group \(J\) acting on a countable simple undirected graph with vertex set \(E\).
Choose a countable sofic group at each vertex, the same \(H_i\) throughout each orbit \(i\).
The graph product \(K\) imposes commutation for every adjacent pair of groups in their free product.
The action of \(J\) transports each group element unchanged to the translated vertex.
Put \(G=K\rtimes J\).
Use the Bernoulli shift and measured determinant condition MDC of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) on standard probability spaces, with independent uniform labels and product measures.
Write \(B_U=[0,1]^U\) with the left shift on any countable set \(U\) acted on from the left.
Take any probability preserving \(J\)-action on \(W\), viewed also as a \(G\)-action by projection.

The following hypotheses each imply MDC of \(G\) on \(W\times B_G\).

1. The action of \(J\) on \(W\times B_J\) satisfies MDC, and every vertex stabilizer in \(J\) is amenable.
   There is no restriction on the graph.
2. The action of \(J\) on \(W\times B_E\times B_J\) satisfies MDC.
   For each orbit of unordered edges, one endpoint has finite orbit under the stabilizer of the other endpoint.
   Alternatively impose this last condition on the nonedges between distinct vertices instead of on the edges.
3. More generally, suppose \(J\) acts by probability preserving transformations on \(X\) with a factor map to \(W\).
   The action on \(X\times B_J\) satisfies MDC.
   For every finite \(P\subset E\), finite \(D\subset J\) and \(\epsilon>0\), there is a finite simple graph on \(A\) and a measurable assignment \(x\mapsto c_x\) of maps \(E\to A\) such that with probability at least \(1-\epsilon\)
   \[
   \begin{split}
        &c_x\text{ is injective on }P\text{ and identifies its induced graph with the graph on its image},\\
        &c_{jx}(jv)=c_x(v)\qquad(j\in D,\ v\in P).                    \tag{1}
   \end{split}
   \]
   The target graph may depend on the test and has no \(J\)-action.

In particular, for \(W\) a point the conclusion is \(\mathsf B(G)\).
By C2535 this gives
\[
           \mathcal P_G(T)=\int_{(0,\infty)}\log t\,d\mu_{|T|}(t)\ge0
\]
for every finite rectangular matrix over \(\mathbb ZG\), with left convolution, regular trace summed on matrix diagonals and zero omitted.
In part 1 it suffices then to assume \(\mathsf B(J)\) and amenable vertex stabilizers.
In part 2 both the graph with no edges and the complete graph are allowed for any action on \(E\).
These choices give free products and restricted direct products of the site groups respectively.

## Argument

### Finite permutation tests in a graph product

First we give the required case of the soficity theorem for graph products.
Use normalized Hamming distance on permutations.
By soficity we may model each fixed finite list of elements of one vertex group on a finite nonempty set, taking the identity to the identity, with prescribed products respected up to arbitrarily small distance and each tested nonidentity moving all but an arbitrarily small proportion.
One can request any finite list of word tests using these elements and inverses, by including their intermediate products and using the triangle inequality and invariance of the distance on both sides.
Inverses of model permutations approximate the models of the corresponding inverses by testing their product.

Consider a fixed nonempty finite graph of such groups.
We seek models for a finite list of words in vertex elements, with the identity words moving a negligible fraction and the others fixing a negligible fraction.
For the former choose finite derivations of the identities by vertex group relations and commutation between neighbors, as supplied by the presentation.
For each nonidentity word commute syllables past neighbors and merge two syllables in the same group whenever the intervening syllables all commute with that group by adjacency, deleting identities.
The process terminates, since each merger reduces length.
The result is nonempty and between consecutive uses of a vertex there is a syllable from a distinct nonneighbor.
Use sufficiently good vertex models for all the operations and remaining syllables in these finitely many calculations.

Give each vertex a private coordinate and give each unordered nonedge between distinct vertices a coordinate shared by exactly those two vertices.
Use one common alphabet of size \(m\) in each coordinate, with \(m\) an arbitrarily large common multiple of the sizes of the vertex models.
On the tuple of coordinates belonging to a vertex use repetitions of its model to fill the tuple space, conjugated by an independent uniform permutation of that space for each vertex.
Each such permutation of the tuple acts on the full product by leaving the other coordinates unchanged.
Neighboring groups commute exactly in this model.
The Hamming errors of vertex relations are unchanged.
Thus the derivations for identity words and reductions of nonidentity words cost arbitrarily small total error.

For a fixed reduced nonempty word start at any point and read the syllables in order of application.
At a vertex expose the random bijection from actual tuples to model points only as needed at the input and output.
Require at each step that every updated coordinate take a value not previously seen in that coordinate, including its initial value.
Given success through the previous steps, the input tuple is unexposed at this vertex.
On a first visit this is automatic.
On a later visit its private value can occur among previously exposed tuples there only at the most recent output.
Since that use an intervening nonneighbor has changed a shared coordinate, so this output too differs from the present input.

Conditional on the exact exposure history, the model point at the input is uniform among the remaining points.
There are at most \(2l\) previously exposed pairs at this vertex for a word of length \(l\).
With vertex fixed fractions bounded by \(\delta\), the probability of fixing this model point or mapping it to a previously exposed point is at most
\[
                  \frac{\delta M+2l}{M-2l}
\]
where \(M\ge m\) is the size of this tuple space.
Otherwise the actual tuple corresponding to the new model output is uniform on the unexposed tuples after the input is assigned.
If there are \(d\) coordinates in the tuple, at most \(d(l+1)M/m\) tuples use a forbidden value in some coordinate.
The conditional failure probability from this last choice is thus at most \(d(l+1)M/(m(M-2l-1))\).
Take first small \(\delta\) and then large \(m\).
Success ensures that the last private coordinate updated differs from its initial value.
Averaging over starting points, the expected fixed fraction tends to zero.
Sum over the finite list to choose one realization that works throughout.
The identity derivations and the reductions have the stated errors for every realization.
This proves the finite graph assertion, including simultaneous comparisons of two words by using their inverse products.
An empty graph on no vertices gives the trivial group.

### Modeling paths over the given action

Assume part 3.
We give details because the finite set of colors only has to compare vertices in a fixed calculation.
The group \(J\) will continue to act on the original probability space.

Write a finite test in \(G\) as finitely many words in \(J\) and vertex elements, keeping the inverse words for inverses.
Take also any prescribed finite list of concatenations needed in the test.
In a word, move all letters of \(J\) to the right.
A syllable from \(v\) has become a syllable from \(av\) if the product of the letters of \(J\) strictly to its left is \(a\).
Write the total element as \((k,j)\).
Only a finite list of vertex orbits and group elements arises.
We may separate colors by orbit among these orbits, replacing each color by one copy per orbit and retaining adjacency between copies precisely as for the original colors.
Take the graph product over this finite enlarged target with the indicated vertex groups.

For any map that is injective and preserves the induced graph on the sites of the moved syllables, the word in those sites gives the identity exactly when the corresponding word in their colors does.
Indeed each induced graph product embeds in the whole one by the retraction deleting the other sites, and the two induced products are isomorphic.
Use the finite graph assertion with error at most \(\delta>0\) on all these words for all good color choices, with the original vertex letters mapped to model permutations at the appropriate colors on one finite nonempty set \(S\).
Include inversion by actually using the inverse permutation for an inverse instruction.
The empty list of vertex letters needs only a singleton model.

Consider now
\[
             X\times[0,1]^{J\times S}
\]
over which \(J\) acts by the given action and the regular shift on the first label index.
It has MDC by part 3 and the splitting of a uniform coordinate in C2535.
On each free orbit, take coordinates \((j_0,s)\in J\times S\), using \(S\) as matrix indices.
Use the following permutations for the test letters at a base point \((x,\omega)\).

* A letter \(u\in J\) sends \((j_0,s)\) to \((uj_0,s)\).
* A vertex letter at \(v\) keeps \(j_0\) and acts on \(s\) by its model permutation at the color \(c_{j_0 x}(v)\), including the orbit index.

They are matrices over the integral ring of finite sums of translations with bounded integer coefficients.
The vertex operation is just a matrix of measurable indicators on the diagonal of the orbit relation.

Follow a tested word from \((1,s)\) in order of application.
At the syllable with left product \(a\), the current position in \(J\) is \(a^{-1}j\).
Consequently the colors it uses satisfy
\[
                 c_{a^{-1}jx}(v)=c_{jx}(av)                           \tag{2}
\]
except on a set of arbitrarily small measure.
In (1) include \(v\), \(av\) and \(a\) in the appropriate finite tests and use invariance of the law of \(x\).
Likewise the map at \(jx\) preserves the induced graph on the moved sites with arbitrarily high probability.
The number of these requirements is fixed before choosing the coloring.
Thus the permutation on \(s\) through the path is the model word on the moved colors, off the stated exceptions.
The final position in \(J\) is \(j\).
For \(j=1\), outside these exceptions, the fraction of \(s\) returning to the start differs from the identity indicator of \(k\) by at most \(\delta\).
For \(j\ne1\) there is no return.
Testing inverse products, we see that any given finite list of paths from \((1,s)\) has **exactly** the correct endpoint equalities off an arbitrarily small proportion in \(x,s\), with \(s\) uniform.
The exceptional set is independent of \(\omega\).

### Integer coefficients depending on labels

In the Bernoulli test for \(W\times B_G\) first take finite translation matrices with coefficients depending on \(w\) and finitely many bits at finitely many sites, with a uniform bound.
Such tests suffice by the finite translation and cylinder approximations of C2535, using finite unions of measurable rectangles with a cylinder in the second coordinate to approximate the level sets in measure.
Write \(w\) for the factor image of \(x\).
At group position \(g\) with image \(j\in J\), a coefficient table on \(W\times B_G\) can read \(jw\) and the labels
\[
                 \xi_{h^{-1}g}\qquad
                  \bigl(\xi_b=\omega'_{b^{-1}},\ \omega'\in B_G\bigr)
\]
for the prescribed addresses \(h\in G\).

Use the above permutations for each translation, and at \((j,s)\) use the same coefficient table with \(jw\) and with the labels \(\eta_{j',s'}=\omega_{((j')^{-1},s')}\) at the endpoints \((j',s')\) of the words for the corresponding \(h^{-1}\) starting there.
This defines a bounded measurable diagonal entry in our matrix ring.
In fact starting the address word at \((j,s)\) reads its colors in the same order as starting at \((1,s)\) over \(jx\).
If the latter path ends at \((b,s')\), the former ends at \((bj,s')\), whose label is the entry at \((b^{-1},s')\) of \(j\omega\).
Thus the read can be made from \((jx,j\omega)\) and \(s\) alone.

In a finite list of Gram moments include all translation paths, their prefixes, the additional paths for the table reads and all required comparisons between endpoints, including with the origin.
Adjoints just reverse the corresponding operations.
The preceding argument gives the correct return tests and all coincidences of the label positions outside an arbitrarily small exception in \(x,s\).
Given \(x,s\) off that exception the labels have exactly the required joint law.
The \(W\) positions agree because the \(J\) components are always exact.
The conditional expectations of the expanded terms thus agree there, and even on the exception the integrands in both calculations are bounded uniformly by the coefficient bounds.
Use the trace summed on the original matrix coordinates and **averaged** on \(S\), by dividing the measured sign by \(|S|\).
This proves moment approximation to arbitrary accuracy with the correct normalization.
The number of translation terms and their coefficient bounds give a common norm bound since the modeled translations are unitary.
The polynomial majorants of C2535 now give MDC on the stipulated action, including at a nonzero kernel.
This proves part 3.

### Finite outgoing lists

We verify (1) for part 2 with \(X=W\times B_E\).
First use the edge hypothesis.
Keep only the finitely many edge orbits occurring on \(P\).
For each such orbit choose an ordered representative \((v,u)\) with finite orbit of \(u\) under \(J_v\).
Use all translates of this ordered pair as directed edges.
An unoriented edge may occur both ways.
The number of outgoing neighbors at any site from this orbit is bounded by the chosen finite orbit size.
Thus the combined lists \(N^+(v)\) are uniformly finite and equivariant.
On \(P\) a pair is adjacent exactly when at least one endpoint is on the other list.

Give each site \(v\) an independent uniform name \(b_v\) in \(\{1,\ldots,q\}\) from its coordinate.
Use as color
\[
                        (b_v,\{b_u:u\in N^+(v)\}).
\]
On distinct colors put an edge if one first component occurs in the other list.
Equation (1) for the action holds exactly.
With probability tending to one as \(q\) increases, names are distinct throughout the finite union of \(P\) and its lists.
On this event the induced graph on \(P\) is preserved in both directions.
For the nonedge version use the construction on the complement, then complement the finite target.
This proves part 2.

### Amenable vertex stabilizers

Now suppose the hypotheses of part 1 hold.
For (1) restrict to the finitely many vertex orbits meeting \(P\), indexed by \(i\), with representatives \(v_i\) and stabilizers \(A_i\).
The empty test is immediate.
There is an equivariant projection
\[
                    \pi:\bigsqcup_i J\to E,\qquad
                       (g,i)\longmapsto g v_i .
\]
On this union put an edge just when the projections are adjacent.
All point stabilizers upstairs are trivial.
We shall use the preceding finite outgoing construction there on a finite set known in advance.

For each \(v\) of type \(i\) fix \(t_v\in J\) with \(t_v v_i=v\).
Choose a nonempty finite Følner set \(F_i\subset A_i\) making
\[
              |F_i\mathbin{\triangle}(t_{jv}^{-1}jt_v)F_i|
                             \le\alpha |F_i|
\]
for the prescribed \(j\in D,v\in P\) of that type, with \(\alpha>0\) arbitrarily small.
Use \(X=W\times B_J\), splitting the Bernoulli shift into independent coordinates per orbit and per use.
Lift \(v\) to \((g,i)\) by minimizing a regular uniform label over \(g\in t_v F_i\).
Use the same field of labels for all these minima in type \(i\).
The lifts have distinct projections for distinct sites.
The lift of \(jv\) for the translated labels equals \(j\) times the lift of \(v\) with probability at least \(1-\alpha\).
Indeed the minimum on the union of \(jt_vF_i\) and \(t_{jv}F_i\), evaluated with the translated labels, is uniform in location and agrees for the two sets when attained on their intersection.
Take a union bound over the test.

The possible lifts of \(P\) form a deterministic finite set.
Apply the finite outgoing construction there, using independent regular labels on each copy of \(J\).
Its coloring is equivariant everywhere and preserves this entire induced graph with high probability.
Compose with the chosen lifts, defining colors on untested orbits arbitrarily.
The projection rule for adjacency and the agreement of lifts prove (1).
The extra independent copy of \(B_J\) required in part 3 is available by splitting.
This proves part 1.

### Comparison with soficity results

I checked [Ciobanu, Holt and Rees, Theorem 1.1, p. 53](../literature/pdf/CHR14--published.pdf#page=2) and [Charlesworth, de Santiago, Hayes, Jekel, Kunnawalkam Elayavalli and Nelson, Proposition 1.2, p. 1235](../literature/pdf/CDH%2B25b--published.pdf#page=5).
These identify the known finite graph product input.
In particular the [proof of Proposition 1.2, p. 1260](../literature/pdf/CDH%2B25b--published.pdf#page=30) uses independent conjugations on overlapping sets of coordinates as in their [Theorem 1.1](../literature/pdf/CDH%2B25b--published.pdf#page=4).
We gave the elementary permutation calculation for this use above.

For the comparison on actions I checked Gao, Kunnawalkam Elayavalli and Patchell on [actions on sets](../literature/pdf/GKP25--arxiv-v3.pdf#page=2) and on [actions on graphs, arXiv v1](../literature/pdf/GKP26--arxiv-v1.pdf#page=1).
In the latter, [Theorem 2.20](../literature/pdf/GKP26--arxiv-v1.pdf#page=15) concerns a vertex-transitive action of a sofic group with amenable stabilizer.
[Theorem 2.35](../literature/pdf/GKP26--arxiv-v1.pdf#page=22) gives soficity for the graph wreath product of a sofic group by a sofic group with a sofic graph action.
The use of translated graph embeddings in (1) is related to the orbit tests in their [Definition 1.1](../literature/pdf/GKP26--arxiv-v1.pdf#page=1).
Here the base points are on the given probability space.
There is no approximation of \(J\) by finite permutations in this proof.

I used the local comparisons in [C460](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product), [C2359](Yin_C_A2359_v1.md#circuit-estimate) and [D115](../drafts/Yin_D_A0115.md#keeping-the-top-group-unchanged), the local literature records and the [public discovery check](Yin_C_A2516_v1.md#argument).
The further search on graph wreath products and random permutation models on 30 December 2026 UTC led to the above attributions.
We use C2535 for the measured ring tests and give the other arguments directly.

## Current assessment

[Selected decision](#decision-reviewed-graph-colors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The graph action with amenable stabilizers, the orbit condition on edges or nonedges, the measured coloring test and the sign in each case. |
| argument | [Argument](#argument) | Finite graph product permutations, path and coefficient comparisons over the action and both constructions of the colors. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder tests, moment limits and the group ring sign. |
| support | [CHR14](../literature/pdf/CHR14--published.pdf#page=2) | Theorem 1.1 on graph products, proved here at the required scope. |
| support | [CDH+25b](../literature/pdf/CDH%2B25b--published.pdf#page=30) | Attribution of the graph product permutation construction and comparison with Proposition 1.2. |
| support | [GKP26](../literature/pdf/GKP26--arxiv-v1.pdf#page=22) | Comparison of the assumptions with the graph action and graph wreath product bounds in v1. |
| support | [GKP25](../literature/pdf/GKP25--arxiv-v3.pdf#page=2) | Generalized wreath product comparison. |

### Decision reviewed-graph-colors

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:08 |
| status | proved |
| reason | R2564 verifies the finite permutation calculation, simultaneous paths and label reads, averaged trace and the two constructions of the coloring. The graph action and finite graph product references are attributions and comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The graph action with amenable stabilizers, the orbit condition on edges or nonedges, the measured coloring test and the sign in each case. |
| argument | [Argument](#argument) | Finite graph product permutations, path and coefficient comparisons over the action and both constructions of the colors. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions, finite translation and cylinder tests, moment limits and the group ring sign. |
| support | [CHR14](../literature/pdf/CHR14--published.pdf#page=2) | Theorem 1.1 on graph products, proved here at the required scope. |
| support | [CDH+25b](../literature/pdf/CDH%2B25b--published.pdf#page=30) | Attribution of the graph product permutation construction and comparison with Proposition 1.2. |
| support | [GKP26](../literature/pdf/GKP26--arxiv-v1.pdf#page=22) | Comparison of the assumptions with the graph action and graph wreath product bounds in v1. |
| support | [GKP25](../literature/pdf/GKP25--arxiv-v3.pdf#page=2) | Generalized wreath product comparison. |
| review | [R2564](../audits/reviews/Yin_R_A2564_v1.md#finding) | Independent review of the entire statement and proof, C2535 at the scopes used and the attribution passages. |
