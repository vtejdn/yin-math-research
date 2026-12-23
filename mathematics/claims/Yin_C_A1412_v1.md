---
author: Yin
---
# Simultaneous coefficients on cyclic and malnormal quasiconvex subgroups

Take a torsion-free group acting freely on the vertices of a connected hyperbolic graph of bounded valence.
There is one division ring in the affiliated algebra that gives the correct comparison of subspaces at every cyclic subgroup and at every malnormal subgroup with a quasiconvex orbit.
The coefficient ring on each of the latter subgroups depends only on the abstract group.
It can therefore be used on other sides of an amalgam or in an extension by automorphisms.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) on [S2](../strategies/Yin_S_A0002.md#route).
[C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) makes it possible to attach auxiliary groups and then repeat the construction on countably many copies.
The two steps have different roles.
The first realizes a finite list of coefficients, and permuting the copies in the second confines an optimal subspace to the specified subgroup.

## Statement

### Rings and comparison

For a discrete group \(G\) write \(M_G=\mathcal N(G)\), \(U_G=L^0(M_G)\), with the regular trace summed on matrix diagonals.
Use actual star-regular closure inside the affiliated algebra, denoted by \(\mathcal R_G\), including adjoints and relative inverses.
A coefficient ring on \(G\) here is a unital star-closed division subring of \(U_G\) containing \(\mathbb CG\).
Such a ring is rank closed and has integral matrix ranks, by elimination over a division ring.

For \(H\le G\) and nested coefficient rings on \(H,G\), agreement means that for every finite matrix projection \(p\) over \(M_H\) and every \(0<s<1\), the largest projection maximizing
\[
                        \dim(p\wedge Q)-s\dim Q                     \tag{1}
\]
over projections \(Q\) of the same size in the larger ring is already over the smaller ring.
Here dimension is the summed trace and the meet projects onto the intersection.
By [C1126](Yin_C_A1126_v1.md#passing-between-lattices) this is equivalent to equality of the maxima for all such inputs and implies that the smaller ring is the intersection of the larger one with \(U_H\).

Let \(G\) be torsion-free in \(\mathcal P_0\) with an action on \(X\) as in [C1411](Yin_C_A1411_v1.md#a-single-amalgam).
For a subgroup to have a quasiconvex orbit always refers to the given action unless another graph is specified.

1. For each infinite cyclic \(C\) there is a field \(B_C\subset U_C\), natural under isomorphisms, containing \(\mathbb CC\) and closed under adjoints and rotations by roots of unity.
   For \(C'\le C\) of finite index,
   \[
        B_{C'}=B_C\cap U_{C'},\qquad B_C=\bigoplus_{r\in C/C'}r B_{C'}.
                                                                    \tag{2}
   \]
   The ring
   \[
           E^0(G)=\mathcal R_G\Big(\mathbb CG\cup
                      \bigcup_{C\le G\ {\rm infinite\ cyclic}} B_C\Big)
                                                                    \tag{3}
   \]
   is a coefficient ring with agreement at all such \(C\) for \(B_C\).
   Formula (3) is independent of \(X\) and is increasing under embeddings of groups in this class.

2. Suppose \(H\) is a torsion-free group admitting a free vertex action as above with a quasiconvex orbit of \(H\) itself.
   This includes every torsion-free word-hyperbolic group by its Cayley graph.
   In \(U_H\) set
   \[
           B_H=\bigcup_{H\hookrightarrow A}
                       \left(E^0(A)\cap U_H\right),                 \tag{4}
   \]
   pulling back by the specified embedding.
   Here \(A\) runs through torsion-free groups in \(\mathcal P_0\) with a chosen action in which the image of \(H\) is malnormal with a quasiconvex orbit.
   The identity embedding with an action as in the hypothesis is allowed.
   This is a directed union and a coefficient ring depending only on \(H\), naturally under all isomorphisms.
   It agrees with the previous notation for infinite cyclic groups and is \(\mathbb C\) for the trivial group.

3. For the original action put
   \[
                  B(G,X)=\mathcal R_G\Big(E^0(G)\cup
                 \bigcup_{H\le G\ {\rm with\ quasiconvex\ orbit}}B_H\Big).
                                                                    \tag{5}
   \]
   The subgroups in this union need not be malnormal.
   This is a coefficient ring.
   It has agreement with \(B_H\) whenever \(H\) is cyclic or malnormal with a quasiconvex orbit.
   If \(G\) has a quasiconvex orbit in \(X\), then \(B(G,X)=B_G\), in particular it is invariant under every automorphism of \(G\).

Consequently every graph of groups with these vertex actions and injective edge maps has integral complex ranks if each incident image is cyclic or malnormal with a quasiconvex orbit.
The two tests can be mixed at the same vertex with no joint malnormality requirement.
The graph may be infinite and the cyclic images may be proper powers on both sides.
On the resulting group and every subgroup, the division and star-regular closures of the complex group algebra coincide and are division rings.
The [unrestricted test of C131](Yin_C_A0131_v1.md#statement) holds on all finitely generated subgroups.

## Argument

### The rotation construction on the larger class

Use the construction of [C1367](Yin_C_A1367_v1.md#allowed-coefficients) with **all** torsion-free groups in \(\mathcal P_0\) as ordinary vertices, including in the definition of the functions at each stage.
In particular its field will be constructed afresh for this larger family.
We check the inputs on which this change could affect the induction.

First take the finite auxiliary trees of [C1366](Yin_C_A1366_v1.md#two-types-of-vertices) with these ordinary vertices.
On the ordinary side use pairwise nonconjugate maximal infinite cyclic groups.
On the other side use \(W=F\rtimes\langle t\rangle\) with finite \(F\), and edge generators of nonzero height \(b\) having class \(b[t]\) in \(W_{\rm ab}\).
The ordinary incidences form malnormal families by uniqueness and malnormality from C1411.
The auxiliary groups have hyperbolic bounded-valence Cayley graphs by the height map with finite kernel, and their incident images have finite index.
Thus the second tree case of [C1411](Yin_C_A1411_v1.md#trees-and-integer-ranks) gives an action of the whole group \(P\) in \(\mathcal P_0\).

For \(L=\operatorname{lcm}_W |F|\), taking one for an empty list, the regular closure of \(\mathbb CP\) has all ranks in \(L^{-1}\mathbb Z\).
Indeed the [free and proper space comparison of C1366](Yin_C_A1366_v1.md#free-and-proper-spaces) uses contractible free spaces at the ordinary vertices in both models.
These are still torsion-free groups and the maps for the two models there are identical.
The edge boundary kernels still agree by the abelianization condition and the infinite order of the height loop in the proper model at \(W\).
The [trace calculation](Yin_C_A1366_v1.md#the-trace) through the bound on the assembly image therefore applies unchanged.
For surjectivity and representation of ranks by projection traces use the new action and [C1165](Yin_C_A1165_v1.md#assembly-and-ranks).
The passage to regular closure is [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).

In the notation of C1367, start \(E_0(P)\) with this regular closure.
Take \(\mathscr F_{j+1}\) to consist of measurable functions \(f\) modulo Haar null sets with \(f(a)\in E_j(A)\) for a generator \(a\) of a maximal cyclic group in some single ordinary vertex \(A\).
Adjoin \(f(\omega u)\) and take regular closure to form \(E_{j+1}(P)\), for roots of unity \(\omega\) and the allowed \(u\) of C1367, namely nonidentity ordinary elements, admissible auxiliary elements and their conjugates.

The [two inductions of C1367](Yin_C_A1367_v1.md#the-induction-and-the-one-coefficient-to-be-inserted) apply with this base.
For the reduction to an auxiliary vertex every nonidentity ordinary element is a power of a primitive one by C1411.
A required maximal cyclic subgroup either is conjugate to an incident group or permits adding the cyclic leaf there with the family property preserved.
A new ordinary copy realizing \(f\) always has just its one primitive attaching subgroup.
The changes of \(W\) in the two finite extensions keep all old admissible elements admissible and do not change any ordinary group.
The concave rank comparison, the two finite character restrictions and the [endpoint argument](Yin_C_A1367_v1.md#the-endpoint-and-the-field) use only those embeddings, the admissibility conditions and the initial rank bound on all trees.
Hence each \(E_j(P)\) has ranks in \(L^{-1}\mathbb Z\).
For a single ordinary \(A\) their union \(E(A)\) is a division ring, since every nonzero scalar has rank one and its relative inverse belongs to the ring.
As in C1367, the union of the function sets is the field \(\mathscr F=E(\mathbb Z)\), closed under conjugating values and substituting \(\omega z^b\) for \(z\) whenever \(b\ne0\) is integral.
One has \(E(A)\cap U_{\langle a\rangle}=\mathscr F(a)\) at each primitive \(a\) directly by the definition and the allowed insertions.

### Simultaneous cyclic fields

Apply the [rational line construction of C1368](Yin_C_A1368_v1.md#one-field-on-the-rational-line) to this \(\mathscr F\).
In the multiplicative copy \(T=\{x^r:r\in\mathbb Q\}\) of the rationals take the union of \(\mathscr F(x^{1/j!})\) and intersect it with \(U_C\) for any embedding of \(C\) in \(T\).
The resulting \(B_C\) is natural by rational scaling and has (2) by the finite rotation projections there.
The larger field on \(T\) has agreement with \(B_C\), since a character of \(T\) with kernel \(C\) preserves the field and forces the largest optimizer into \(U_C\).

For any **finite** list of cyclic subgroups of \(G\) repeat [the root construction in C1368](Yin_C_A1368_v1.md#enlarging-a-hyperbolic-vertex).
Use representatives of the conjugacy classes of the corresponding maximal cyclic groups.
Starting at \(G_1=G\), attach one cyclic leaf for each representative at stage \(j+1\), making its new generator a \((j+1)\)-st root of the current representative generator.
By C1411 each resulting group is in \(\mathcal P_0\).
It is torsion-free since finite subgroups fix a vertex in the tree.
The new generator fixes just the vertex of its leaf because all adjacent edges there have stabilizer generated by its \((j+1)\)-st power.
Any root of the generator must then belong to that cyclic vertex group, so the generator is primitive.
Different leaves are in different vertex orbits and hence their new groups are pairwise nonconjugate.
This supplies every stage of the construction.

In the increasing union the corresponding rational lines \(T_i\) have intersection with each \(G_j\) exactly the cyclic group of the current generator.
Indeed any element in that intersection commutes with the generator in \(G_j\), whose centralizer is its own cyclic group by C1411.
The increasing union of \(E(G_j)\) therefore has intersection with \(U_{T_i}\) exactly the field on the rational line.
Here monotonicity follows by induction from the inclusion of all nonidentity elements among the allowed ones.
The intersection assertion uses the primitive formula and the affiliated intersection identity of C1368.
The largest optimizer in the union for an input on a listed cyclic subgroup is supported on that rational line, after conjugating to the chosen representative.
As in C1368 it commutes with the original generator of the input subgroup, so its square-summable coefficients are supported on elements commuting with a nonzero power of that generator.
Each such element belongs to a stage where the centralizer is the current cyclic group.
This proves agreement with the listed fields by the rational line comparison.

Every finite expression from (3) uses only a finite list, hence lies in one of these larger division rings and all ranks are integral.
The empty list uses \(E(G)\) itself.
Regularity then gives a division ring.
For a trial projection in (3) include the subgroup of the input in the finite list.
The maximum over its field bounds this trial from above by the preceding argument, and the field itself is included in (3).
This proves agreement and all of part 1.

### Realizing finitely many overgroups

We use the following observation.
If \(L\le G\) has a quasiconvex orbit and \(L\) embeds with malnormal quasiconvex image in a torsion-free \(A\) in \(\mathcal P_0\), then the amalgam \(G*_L A\) is torsion-free in \(\mathcal P_0\), preserving the indicated quasiconvex orbits, and \(G\) is malnormal in the result.
The geometric and torsion assertions follow as before.
For malnormality, the path between the vertex of \(G\) and a distinct translate turns through a vertex of type \(A\).
The two adjacent edge stabilizers at that turn have trivial intersection.
The assertion also holds if there are no distinct translates.
Malnormality is transitive, by first considering conjugation by elements outside the intermediate group and then elements inside it.

For (4), combine any two realizations by amalgamating them over \(H\).
Both embed, \(H\) remains malnormal by the observation and transitivity, and its orbit stays quasiconvex.
The increasing property of (3) gives directedness.
The union is therefore a division ring closed under adjoints and is natural by precomposing the embeddings with isomorphisms.
For cyclic groups the intersection in every realization is already the field of part 1 by agreement.
For the trivial group the assertion follows from \(U_1=\mathbb C\).

Every finite subset of (5) lies in the ring \(E^0(P)\) for some torsion-free \(P\) in \(\mathcal P_0\) containing \(G\) malnormally and preserving the quasiconvex orbits of \(G\) and its subgroups whenever they were quasiconvex in \(X\).
Indeed each expression uses finitely many coefficients realized in (4).
Attach their respective overgroups one at a time by the observation.
At each step the old group stays malnormal and the next orbit stays quasiconvex.
The images of the required coefficients agree because the two maps from the amalgamating subgroup coincide on its affiliated algebra.
Equation (3) is increasing and \(E^0(P)\) contains the resulting expressions including their relative inverses.
This proves integrality and the division property in (5).
It also proves agreement on cyclic groups by testing each trial in such a \(P\) and using part 1.
When \(G\) itself has a quasiconvex orbit, this realization gives \(B(G,X)\subseteq B_G\), and (5) contains the term \(B_G\).

### Permuting copies

Let \(H\le G\) be malnormal with a quasiconvex orbit.
For a trial over (5), take \(P\) as just constructed containing its entries in \(E^0(P)\).
Then \(H\) is malnormal in \(P\) and has a quasiconvex orbit.
Form the amalgam of countably many copies of \(P\) over the common \(H\).
For a nonempty finite set \(I\) of copies let \(P_I\) be their amalgam.
All \(P_I\) are torsion-free groups in \(\mathcal P_0\) in which \(H\) is malnormal with quasiconvex orbit, by successive applications of the observation.
Inside the affiliated algebra of the countable amalgam put
\[
                          D=\bigcup_I E^0(P_I).
\]
This directed union is a rank-closed coefficient ring invariant under all permutations of the copies.
No action of the countable amalgam on a hyperbolic graph is needed.

For \(p\) over \(M_H\) the largest optimizer in (1) over \(D\) is fixed by all these permutations, by uniqueness.
Each element outside \(H\) has infinite orbit by reduced words, since permutations can move all the letters outside \(H\) to disjoint lists of copies.
The entries of a projection are bounded with square-summable Fourier coefficients and so are supported on \(H\).
They belong to one finite stage and therefore to \(B_H\) by (4).
Thus the original trial in the first copy has value bounded by the maximum over \(B_H\).
This holds for every trial, and \(B_H\subseteq B(G,X)\), proving agreement.

### The graph

At an incidence use (5) at the vertex and \(B_H\) at the edge, using for its definition the action restricted to the subgroup or the cyclic field.
Both definitions agree on a cyclic group.
The two edge rings match by naturality under the edge isomorphism, and the two comparisons hold by part 3.
Apply [C1126 on matching coefficients](Yin_C_A1126_v1.md#matching-the-coefficients) and [C398, (2)](Yin_C_A0398_v1.md#conclusions).
Up to an integer, each group-ring matrix rank is a sum of traces of projections over vertex coefficient rings, all integers.
For arbitrary graph size one can restrict to finite connected subgraphs containing all letters and the required spanning tree paths as in [C1368](Yin_C_A1368_v1.md#the-graph-and-its-subgroups).
Right cosets preserve ranks in every subgroup.
The [division criterion of C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) gives the conclusions about the closures, and [C131](Yin_C_A0131_v1.md#statement) gives the test.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:48 |
| status | open |
| reason | The use of the larger class in the cyclic constructions, the two realizations and the agreement argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The natural fields, the two types of larger division rings and their simultaneous agreement, and the conclusions for all subgroups of the graph group. |
| argument | [Argument](#argument) | The rotation and root constructions with the new vertex actions, realizations by successive amalgams, permutation of copies and graph localization. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvex orbits, cyclic structure, the auxiliary trees and one-sided malnormal gluing. |
| dependency | [C1366](Yin_C_A1366_v1.md#decision-reviewed-edge-boundary) | Free-to-proper edge comparison and trace through the assembly image. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Projection representatives and assembly surjectivity on the new trees. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups under regular closure. |
| dependency | [C1367](Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Rotation inductions and field argument with the indicated new base. |
| dependency | [C1368](Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Rational line, primitive roots, affiliated intersection, cyclic optimization and finite subgraphs. |
| dependency | [C1126](Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) | Largest optimizers, intersections and the matching of enlarged coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Vertex trace formula (2). |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Normal forms, subgroup ranks and the division criterion. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finitely generated subgroup test. |

### Decision reviewed-simultaneous-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:53 |
| status | proved |
| reason | I accept the proof after R1368 verified the changed geometric hypotheses in both coefficient constructions, the directed realizations, the permutation argument and all graph consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The natural fields, the two types of larger division rings and their simultaneous agreement, and the conclusions for all subgroups of the graph group. |
| argument | [Argument](#argument) | The rotation and root constructions with the new vertex actions, realizations by successive amalgams, permutation of copies and graph localization. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvex orbits, cyclic structure, the auxiliary trees and one-sided malnormal gluing. |
| dependency | [C1366](Yin_C_A1366_v1.md#decision-reviewed-edge-boundary) | Free-to-proper edge comparison and trace through the assembly image. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Projection representatives and assembly surjectivity on the new trees. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups under regular closure. |
| dependency | [C1367](Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Rotation inductions and field argument with the indicated new base. |
| dependency | [C1368](Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Rational line, primitive roots, affiliated intersection, cyclic optimization and finite subgraphs. |
| dependency | [C1126](Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) | Largest optimizers, intersections and the matching of enlarged coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Vertex trace formula (2). |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Normal forms, subgroup ranks and the division criterion. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finitely generated subgroup test. |
| review | [R1368](../audits/reviews/Yin_R_A1368_v1.md#finding) | Independent inspection of the three coefficient statements, the proof and the graph and subgroup consequences at the ten cited interfaces. |
