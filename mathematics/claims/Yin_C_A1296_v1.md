---
author: Yin
---

# Determinant class under iteration and passage to one finitely presented group

The [overgroup of C749](Yin_C_A0749_v1.md#a-group-working-for-every-direct-factor) compares rank denominators simultaneously for all direct factors.
In the division ring case we obtain a simultaneous comparison of determinant class as well.
We include a rule for iterating the new graph construction while keeping an arbitrary additional direct factor fixed.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1293](Yin_C_A1293_v1.md#statement) for graphs of groups and [C1294](Yin_C_A1294_v1.md#statement) for graph products.

## Statement

### Operations

Use a conjugation-stable subfield \(k\subseteq\mathbb C\).
For a group \(J\) consider the following two properties separately.

* The actual division closure of \(kJ\) in the affiliated algebra is a division ring.
* It is a division ring and all finite matrices over \(kJ\) have finite logarithmic integral over their positive singular values in the group trace summed on matrix diagonals.

Fix a group \(Y\) and a family of groups \(\mathcal G\).
Assume the chosen property holds for
\[
                       Y\times G_1\times\cdots\times G_m
                 \qquad(m\ge0,\quad G_i\in\mathcal G),              \tag{1}
\]
allowing repetitions.
Then it still holds on replacing \(\mathcal G\) by its closure under the following operations, up to isomorphism.

1. Subgroups, directed unions and graph products on arbitrary simple graphs.
2. Extensions with normal subgroup already in the class and locally indicable quotient.
3. The graph of groups operation below.

In operation 3 take one \(P\) already in the class.
Embed each vertex group in \(P\).
For every incidence image \(A\) in \(P\) assume a group of automorphisms of \(P\) fixes \(A\) pointwise and has only infinite orbits off \(A\).
Require the two embeddings of each edge group in \(P\) to differ by an automorphism of \(P\), which can be different at each edge.
The resulting fundamental group is allowed.
No hypothesis about the actions generating an amenable group is needed.
In particular one can double \(P\) over such a fixed subgroup, or adjoin stable letters identifying pairs of such subgroups by restrictions of automorphisms.

### One group for countably many inputs

For a countable family of countable groups there is a **single two-generated group** \(V\) with the following equivalence for every \(Y,k\) and either property, with the same \(V\) throughout.
\[
 \boxed{\quad \text{The property holds in (1)}
         \ \Longleftrightarrow\
         \text{it holds on }Y\times V
         \ \Longleftrightarrow\
         \text{it holds on every }Y\times V^j,\ j\ge1 .\quad}        \tag{2}
\]
It contains the restricted direct product of countably many copies of each input.
If the restricted direct product of the given family has a countably generated recursive presentation, \(V\) can be taken finitely presented.
The construction preserves torsion-freeness, diffuseness and left orderability of the input groups separately.
In particular, under the division hypothesis on (1), a divergent logarithm occurs on some matrix in (1) exactly when one occurs on \(Y\times V\).
This concerns individual finiteness.
There is no assertion of a uniform bound for arbitrary markings through the embedding, or of preservation of the sign.

## Argument

### Keeping a direct factor fixed

We give two comparisons that do not require powers of the additional factor \(Z\).

First, assume (1) with \(Y=Z\).
For a graph product \(H\) of members of \(\mathcal G\), the property passes to \(Z\times H\).
To check this, run [the induction of C1294](Yin_C_A1294_v1.md#making-the-subgroup-of-neighbors-into-a-centralizer) with one additional vertex \(Z\) adjacent to every other vertex, so the resulting group is \(Z\times H\).
As in [the repeated-factor step there](Yin_C_A1294_v1.md#arbitrary-groups-and-repeated-factors), first replace all **other** vertex groups by their restricted direct sums over the integer line.
Only these use the translation automorphisms.
Induct on missing edges in the finite graph, using (1) and finite supports for the complete graph.
The removed vertex \(v\) can never be the additional vertex, since \(v\) must have a nonneighbor.
The additional vertex is always in the neighbor subgroup \(K\), fixed pointwise by the acting free group in that argument.
Thus the same centralizer calculation and transfer apply with this one copy of \(Z\).
Use the retractions and finite supports as in C1294 for the original graph and arbitrary numbers of vertices.
The same reasoning applies to a finite direct product of graph products by putting all edges between the different graphs.

Second, assume the property for \(Z\times P\), and take \(H\) as in operation 3 for \(P\).
We prove it for \(Z\times H\).
This direct product has the graph presentation with vertices and edges each multiplied by \(Z\), using identity inclusions on that factor.
Indeed on a spanning tree the copies of \(Z\) become identified, and all remaining letters commute with that copy.
The vertex and edge relations on the old factors are precisely the old presentation.

Choose a free group \(F\) acting on \(P\) by using separate generators for all the automorphisms in the incidence actions and for the transporters from the terminal to the initial embeddings, one transporter per unoriented edge.
Use inverses for the reversed directions.
Add two free generators acting trivially.
The group
\[
                            Z\times (P\rtimes F)
\]
has the chosen property by [C513](Yin_C_A0513_v1.md#statement), since the normal subgroup \(Z\times P\) has it and the quotient is free.
It supplies compatible embeddings by the chosen transporters.
At the incidence with image \(Z\times A\), let \(S\le F\) be generated by that incidence's action generators together with the two extra ones.
An element with finite \(S\)-conjugacy orbit projects trivially to \(F\).
Indeed for a nonidentity free word, at least one of the two extra generators does not generate a cyclic subgroup containing it.
Removing initial and final powers of that generator leaves a nonempty middle word, so the conjugates by successive powers are distinct.
Within \(Z\times P\) a finite orbit forces membership in \(Z\times A\) by assumption, and this whole subgroup is fixed.
Thus [C1293 (2)](Yin_C_A1293_v1.md#compatible-embeddings) holds at each incidence.
Its individual conclusions give the desired comparison.

### Iterating the comparisons

Prove (1) at each stage of the closure, keeping \(Y\) fixed.
Start with the given groups and the trivial group.
At a successor stage allow a single operation on groups in the preceding stage, retaining the old groups, and take unions at limit stages.

For a finite product of new groups, first handle subgroups by passing to the larger factors and directed unions by taking arbitrary stages of the directed systems.
Restriction to subgroups preserves singular measures and ranks by the [right coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Every finite matrix on the union has its coefficients in such a stage, and the division property is equivalent to integral ranks by [C1293](Yin_C_A1293_v1.md#the-two-row-matrices).
For an extension factor reduce to the normal subgroup with all other factors fixed by C513, since the quotient is unchanged.
For each factor from operation 3 use the second comparison, taking \(Z\) to consist of \(Y\) and all the remaining factors.
It suffices to replace this factor by its one group \(P\).
We are left with old factors and graph products of old groups.
The first comparison applies to the graph products together, taking the old factors and \(Y\) as \(Z\), by the induction hypothesis with repetitions.
This proves the assertion at the successor stage.
A finite list at a limit already lies in a common stage.
Each allowed operation uses only a set of groups, hence the supremum of their stages exists and the induction exhausts the closure.

### The embedding

Use exactly the [group of C749, part 3](Yin_C_A0749_v1.md#a-group-working-for-every-direct-factor).
For clarity its starting group is the restricted product of countably many copies of each input.
This belongs to the closure by taking a complete graph.
Each of the [HNN constructions of C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) uses a free product of copies followed by a finite series of free quotients.
The final extra generators of that step also use a free product.
The [two-generator construction in the finitely generated case](Yin_C_A0745_v1.md#finite-presentation) uses subgroups, finite powers and extensions by the integers.
Hence \(V\) belongs to the closure just treated, independently of any rank or logarithm assumptions.
The presentation and group properties, including the embedding of the initial restricted product, are the ones proved in C749, using those constructions.
For an empty family one can use the trivial group with a repeated identity marking.

The forward conclusion for every \(j\) in (2) follows by iteration.
Conversely each finite product in (1) embeds by the designated copies into \(Y\times V\).
This gives both equivalences.
Under the first property, the only way the second can fail is a matrix with logarithm \(-\infty\), since every tested matrix is bounded.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-mixed-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:26 |
| status | open |
| reason | The two comparisons with a fixed factor, iteration and simultaneous equivalences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both properties, all operations, fixed factor, repetitions, the single group (2), and scope of the logarithm conclusion. |
| argument | [Argument](#argument) | Vertex and incidence actions, iteration over all stages, embedding and passage between groups. |
| dependency | [C1294](Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Individual induction with the additional untouched vertex and the replacement by restricted products. |
| dependency | [C1293](Yin_C_A1293_v1.md#decision-reviewed-centralizer-edges) | Compatible placements of the enlarged vertices and both individual conclusions. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Passage to a locally indicable quotient. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup restriction and the trace. |
| dependency | [C749](Yin_C_A0749_v1.md#a-group-working-for-every-direct-factor) | The actual two-generator group, its construction steps, finite presentation and inherited group properties. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Free product and free quotient steps used in C749. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | The final construction for a finitely generated group in C749. |

### Decision reviewed-mixed-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:30 |
| status | proved |
| reason | The review checks the untouched direct factor, automorphism actions, iteration at each stage and the same two-generator group in all tests. The equivalence for divergence assumes the division property throughout (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both properties, all operations, fixed factor, repetitions, the single group (2), and scope of the logarithm conclusion. |
| argument | [Argument](#argument) | Vertex and incidence actions, iteration over all stages, embedding and passage between groups. |
| dependency | [C1294](Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Individual induction with the additional untouched vertex and the replacement by restricted products. |
| dependency | [C1293](Yin_C_A1293_v1.md#decision-reviewed-centralizer-edges) | Compatible placements of the enlarged vertices and both individual conclusions. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Passage to a locally indicable quotient. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup restriction and the trace. |
| dependency | [C749](Yin_C_A0749_v1.md#a-group-working-for-every-direct-factor) | The actual two-generator group, its construction steps, finite presentation and inherited group properties. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Free product and free quotient steps used in C749. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | The final construction for a finitely generated group in C749. |
| review | [R1247](../audits/reviews/Yin_R_A1247_v1.md#finding) | All operations, both individual properties, simultaneous equivalences, recursive presentation hypothesis and source interfaces. |
