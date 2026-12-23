---
author: Yin
---

# Rank denominators from finite subtrees above a graph of hyperbolic groups

A stable letter can send an infinite cyclic subgroup onto a proper subgroup of itself.
This prevents a direct appeal to hyperbolicity of the whole group.
The denominators can instead be tested over finite subtrees of the ordinary universal cover of the underlying graph.
The required bound on segment stabilizers can depend on the subtree.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It combines the finite abelianization test with a geometric condition on the lifts of the incidences.

## Statement

### Two trees and a sufficient condition

Let \(J\) be the fundamental group of a connected graph of discrete groups over a graph \(X\) with injective edge maps, in the [convention of C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
Write \(p:J\to\pi_1(X)\) for the map killing all vertex groups.
Let \(Y\to X\) be the ordinary universal covering tree of graphs.
Use the pulled back groups and incidence maps on \(Y\).
For a nonempty finite subtree \(T\subseteq Y\), let \(J_T\) be the fundamental group of this tree of groups.
Regard the \(J_T\) as subgroups of \(\ker p\) using one simultaneous choice as below.

Assume that all vertex groups are word-hyperbolic and the incident edge images are quasiconvex.
Here in a Cayley graph for a finite generating set all geodesics joining points of the subgroup must lie in a fixed finite neighborhood of the subgroup.
Require that for every such \(T\) the action of \(J_T\) on **its Bass–Serre tree** be acylindrical in the following sense.
For some \(k_T\ge1\) every segment of \(k_T\) edges has finite pointwise stabilizer.
This is the convention of [Dahmani, p. 935](../audits/literature/Dah03/readme.md#yin), applied only to the tree of groups on \(T\).

A sufficient condition is that each \(T\) admit a choice of root for which every edge image at its end farther from the root is [almost malnormal](Yin_C_A0036_v2.md#statement) in that vertex group.
In particular it suffices to have almost malnormality separately at every incidence of \(X\).
Two different incidences at a vertex can have identical images.

### Conclusions for all subgroups

Take **any** subgroup \(K\le J\), and put \(K_T=K\cap J_T\).
Use the [complex rank denominator \(d\)](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) with the unnormalized matrix trace, and let \(\ell\) be the least common multiple of the orders of the finite subgroups.
Use \(\infty\) for the absence of a common denominator or finite common multiple.

1. Each \(J_T\) embeds in a word-hyperbolic group and
   \[
        d(K)=\operatorname{lcm}_{T}d(K_T),\qquad
        \ell(K)=\operatorname{lcm}_{T}\ell(K_T).                      \tag{1}
   \]
   In particular the complex strong Atiyah assertion on subgroups of word-hyperbolic groups with their own finite torsion bounds would give it throughout this class.

2. If \(K\) is torsion-free then \(d(K)=1\).
   The complex group algebra is a domain and the division and regular closures in the affiliated algebra agree.
   For finitely generated \(K\) the [unrestricted finite-rank equation](Yin_C_A0131_v1.md#statement) detects the division closure on every finite marking.
   In this torsion-free case write \(\mathrm{DC}(V)\) for finiteness of the integral of the logarithm on the positive singular values of each finite matrix over \(\mathbb CV\), with the kernel omitted.
   Then
   \[
                 \mathrm{DC}(K)\quad\Longleftrightarrow\quad
                      \mathrm{DC}(K_T)\text{ for every }T .         \tag{2}
   \]
   This comparison does not supply a uniform lower bound or decide determinant class for word-hyperbolic groups.

3. Suppose \(a=\ell(K)<\infty\) and there is a \(K\)-CW model \(P\) of dimension at most three for the classifying space for proper actions.
   Write \(q\) for the least common multiple of the stabilizer orders of the open two-cells, using \(1\) for the empty list.
   Then
   \[
          a\mid d(K)\mid a\operatorname{lcm}\big(\gcd(2,a),q\big).
                                                                    \tag{3}
   \]
   In particular this gives the sharp denominator if \(a\) is odd and the two-cells are free.
   The same estimate works when just the groups \(K_T\) have such models and their two-cell orders divide a common divisor \(q\) of \(a\).

### A scaling relation

Let \(A\) be a torsion-free word-hyperbolic group with an infinite cyclic malnormal quasiconvex subgroup \(\langle z\rangle\).
For every nonzero integer \(m\), part 2 applies to the whole group
\[
           J=\langle A,t\mid tzt^{-1}=z^m\rangle .
\]
This allows an arbitrary such \(A\), without an assumption about finite quotients or filtrations on its subgroups.
For \(|m|>1\) the lengths of \(z^{m^n}\) in \(J\) are at most \(2n+1\) with \(t,z\) among the generators.
The estimate uses the actual powers of the injected \(z\).
No assertion about a relation identifying two proper powers follows from this example.

## Argument

### Passage to the ordinary cover

Use the [tree presentation, cosets and normal forms in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
On the Bass–Serre tree of \(J\) the stabilizers of vertices and edges are contained in \(N=\ker p\).
The graph of \(N\)-orbits therefore has one copy of \(\pi_1(X)\) over each vertex and over each edge of \(X\).
With a spanning tree of \(X\) chosen, the endpoint rule on these copies is translation by the corresponding free letter or the identity for a spanning tree edge.
This is \(Y\), since a reduced closed path there would read a trivial element of the free fundamental group of \(X\), contrary to reducedness of its projection under a graph covering.

Lift \(Y\) to the Bass–Serre tree by starting at one vertex and lifting edges successively away from it.
At a vertex reached by a product of the chosen edge letters, use that product as conjugator for its group.
Extending the product by the next letter identifies the edge group by the original incidence maps at both ends.
Thus \(N\) is the group of the pulled back tree of groups.
Every connected subtree injects by reduced normal forms.
Every word uses only finitely many vertex groups and the finite paths connecting them, whence
\[
                    N=\bigcup_T J_T,\qquad K\cap N=\bigcup_T K_T
\]
as directed unions.

### The finite subtrees

Suppose first that a root exists as in the sufficient condition.
A segment in the Bass–Serre tree projects to a walk in \(T\).
If distance to the root first increases and then decreases in two consecutive steps, the two edges at the turn project to the same edge of \(T\), since the vertex at the turn has just one predecessor.
The two distinct lifts there correspond to different cosets of the same incident subgroup.
Their stabilizers thus have finite intersection by almost malnormality at the farther end.
Without such a turn the distances first decrease and then increase, allowing an empty part.
The walk then has length at most \(2\operatorname{diam}T\).
This gives \(k_T=2\operatorname{diam}T+1\).

Under the stated acylindricity condition use [Dahmani, Theorem 0.1(1), the specialization on p. 935 and Proposition 1.11](../audits/literature/Dah03/readme.md#yin).
A finite acylindrical graph of word-hyperbolic groups with quasiconvex edge images gives a word-hyperbolic group.
We give details to allow even elementary vertex groups and surjective edge maps while using the version for proper quasiconvex subgroups in nonelementary vertices.

Replace each vertex \(V\) of the tree of groups on \(T\) by \(V*F_2\), keeping the edge maps into \(V\).
Reduced normal forms give an embedding of \(J_T\).
For the union of generating sets the Cayley graph of the free product consists of translates of the two Cayley graphs attached along single vertices in the pattern of a tree.
Each factor is convex and triangles split along the attachment points into triangles or bigons in the pieces and common paths.
Thus the free product is hyperbolic and the old incident groups stay quasiconvex.
They are proper and the vertices are nonelementary.

In the enlarged Bass–Serre tree, consider a segment of length \(k_T\).
At an internal vertex, write the adjacent lifted edges as cosets of the prescribed edge images in \(V*F_2\), in coordinates at the vertex.
If their representatives lie in different left cosets of \(V\), their stabilizers intersect trivially by the free product normal form.
Otherwise the two edges belong locally to the same translate of the original tree.
Indeed at any vertex of the embedded original tree the edges in that tree are exactly those with representatives in \(V\), for each incidence.
Translate the first edge into the original tree and apply this observation successively.
Unless the stabilizer was already trivial the whole segment is now there.
Its pointwise stabilizer lies in the stabilizer of its first edge, which is unchanged, so is finite by assumption.
The enlarged graph thus satisfies the theorem with empty peripheral families.
I accept this external theorem at the indicated statement and hypothesis check, without a new audit of its proof.

### Rank and logarithm tests

For any finitely generated \(D\le K\) with finite abelianization, \(p(D)\) is free since it acts freely on \(Y\).
A nontrivial free group maps onto \(\mathbb Z\), so \(D\le K\cap N\) and finite generation puts \(D\) in some \(K_T\).
The [finite abelianization formula of C821 v2](Yin_C_A0821_v2.md#statement) gives the upper divisibility in (1) whenever the right side is finite.
For the reverse divisibility use subgroup rank preservation by right cosets, which also handles infinite least common multiple.
Every finite subgroup is among these \(D\), giving the assertion on \(\ell\).

A subgroup of a word-hyperbolic group acts freely on the vertices of a connected bounded-valence hyperbolic Cayley graph by restricting translations.
For torsion-free \(K\) the [ordinary rank assertion of C1165](Yin_C_A1165_v1.md#statement) applies to each \(K_T\), giving \(d(K_T)=1\) and hence \(d(K)=1\).
Thus the division closure is a division ring by the [division-ring criterion in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
It is closed under the involution since the generating ring is, and every nonzero element has its inverse in it, giving equality with the regular closure.
Apply [C131](Yin_C_A0131_v1.md#statement) for the finite-rank equation.

The quotient \(K/(K\cap N)\) is free and therefore locally indicable.
Apply the [extension theorem of C1346](Yin_C_A1346_v1.md#transfer) with the integral ranks just proved.
It reduces \(\mathrm{DC}(K)\) to \(\mathrm{DC}(K\cap N)\).
Finite matrix support puts each such test in one \(K_T\), and the right coset decomposition preserves the entire trace spectral measure, proving (2).

Restriction of \(P\) to \(K_T\) preserves the model property by the fixed sets of finite subgroups and intersects cell stabilizers with \(K_T\).
In particular its two-cell orders divide \(q\).
Each \(K_T\) is countable by the embedding above.
Apply [C1173, part 2](Yin_C_A1173_v1.md#statement) to it with its own \(\ell(K_T)\mid a\) and the graph just used.
The bound for exponentially summable ranks covers finite support and divides the right side of (3).
Use (1) and the averaging projections of trace \(1/|F|\) for finite \(F\le K\) to conclude.
The proof also works with the separate models in part 3.

Finally, in the scaling example \(Y\) is a line and the two incidences are quasiconvex since a finite-index subgroup of a quasiconvex subgroup stays within bounded distance of the latter.
Orient the line so the image at the forward end is \(\langle z\rangle\).
Each finite interval can be rooted at its initial vertex.
The whole group is torsion-free since each finite subgroup fixes a vertex of its Bass–Serre tree, by taking the center of the finite subtree spanned by an orbit and using the absence of inversions.
The word \(t^nzt^{-n}\) gives the claimed length bound.

## Current assessment

[Selected decision](#decision-reviewed-finite-subtrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T05:27 |
| status | open |
| reason | The two tree actions, the enlargement of vertex groups, the denominator and logarithm comparisons and the scaling example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Root criterion, all subgroup assertions and the scaling example. |
| argument | [Argument](#argument) | Whole proof including the cover, segment bound and separate models. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre presentations and normal forms, subgroup ranks and the division-ring criterion. |
| dependency | [Dah03](../audits/literature/Dah03/readme.md#yin) | Published Theorem 0.1(1) and Proposition 1.11 for the enlarged finite tree, with empty peripheral families. |
| dependency | [C821 v2](Yin_C_A0821_v2.md#decision-reviewed-common-denominator) | The common denominator formula for all finitely generated subgroups with finite abelianization. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Integer ranks in the torsion-free subgroups of the finite stages. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank test on a finite marking. |
| dependency | [C1346](Yin_C_A1346_v1.md#decision-reviewed-logarithmic-extensions) | Determinant class for an extension with free quotient and integral ranks. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | The bound from two-cell stabilizers on countable subgroups with proper models of dimension at most three. |

### Decision reviewed-finite-subtrees

| Field | Value |
| --- | --- |
| date | 2026-12-23T05:31 |
| status | proved |
| reason | I accept the proof after independent inspection of the tree and rank arguments, including separate bounds at the finite stages and the precise determinant class comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Root criterion, all subgroup assertions and the scaling example. |
| argument | [Argument](#argument) | Whole proof including the cover, segment bound and separate models. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre presentations and normal forms, subgroup ranks and the division-ring criterion. |
| dependency | [Dah03](../audits/literature/Dah03/readme.md#yin) | Published Theorem 0.1(1) and Proposition 1.11 for the enlarged finite tree, with empty peripheral families. |
| dependency | [C821 v2](Yin_C_A0821_v2.md#decision-reviewed-common-denominator) | The common denominator formula for all finitely generated subgroups with finite abelianization. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Integer ranks in the torsion-free subgroups of the finite stages. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank test on a finite marking. |
| dependency | [C1346](Yin_C_A1346_v1.md#decision-reviewed-logarithmic-extensions) | Determinant class for an extension with free quotient and integral ranks. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | The bound from two-cell stabilizers on countable subgroups with proper models of dimension at most three. |
| review | [R1311](../audits/reviews/Yin_R_A1311_v1.md#finding) | Independent review of every assertion and the applications of the cited inputs, including the scaling relation. |
