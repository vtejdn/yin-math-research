---
author: Yin
---

# Edge groups separated by finite quotients, fixed points and pairs of homomorphisms

One can take arbitrary intersections of finite-index subgroups as the common subgroup in a double, or in extensions by stable letters commuting with that subgroup.
For determinant class with integral ranks we can do this simultaneously at all edges.
The edge identifications may use different automorphisms, with no invariant sequence of finite-index subgroups.
We also allow arbitrary equalizers of homomorphisms to specified target groups.
Locally indicable targets cost no further hypothesis.

I developed this construction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [C1314](Yin_C_A1314_v1.md#statement) with the [fixed subgroup argument of C1296](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed).
For the special case of a double over a separable subgroup, [C1313](Yin_C_A1313_v1.md#statement) already passes the result from finite index by a limit.
Here a single ambient group handles all the tests and all automorphisms at once.

## Statement

### Hypotheses on the groups

Use a conjugation-stable subfield \(k\subseteq\mathbb C\).
Choose one of these properties for a group \(J\).

* All finite matrices over \(kJ\) have integral rank in the regular representation.
* They have integral rank and the logarithmic integral over their positive singular values is finite.

The trace sums the group traces on matrix diagonals.
Let \(P,Y\) be groups and \(\mathcal Q\) a set of groups.
Assume the chosen property holds for
\[
             Y\times P\times Q_1\times\cdots\times Q_m,\qquad
                   Q_i\in\mathcal Q,\quad m\ge0 ,                   \tag{1}
\]
including repetitions.
If all targets in \(\mathcal Q\) are locally indicable, it suffices to assume (1) at \(m=0\).

Use a connected graph of discrete groups with injective edge maps and fundamental group \(G\).
Allow loops and infinite graphs.
Embed each vertex group \(J_v\) into \(P\) by \(\phi_v\).
For each unoriented edge choose an orientation \(e:v\to w\).
Assume there is an automorphism \(\alpha_e\) of \(P\) such that
\[
           \phi_v(\iota_v(a))=\alpha_e\phi_w(\iota_w(a))
\]
for each element of that edge group.
Write \(A\) for the common image at this edge and \(P_1=\phi_v(J_v),\ P_2=\alpha_e\phi_w(J_w)\).

### Tests at one edge

At each such edge allow the following choices, with no bound on the number of tests.

1. A group \(\Gamma\) of automorphisms of \(P\) fixing \(A\) pointwise.
2. Finite-index subgroups \(H\le P\) containing \(A\).
3. Pairs \(f,g:P\to Q\), \(Q\in\mathcal Q\), of homomorphisms agreeing on \(A\).

Let
\[
    E=\{p\in P:|\Gamma p|<\infty\}
           \ \cap\ \bigcap_H H
           \ \cap\ \bigcap_{(f,g)}\{p:f(p)=g(p)\}.                   \tag{2}
\]
Require that \(\Gamma\) fix \(E\) pointwise and that
\[
                              E\cap P_1=E\cap P_2=A .               \tag{3}
\]
One may take \(\Gamma\) trivial or either test list empty.
The finite-orbit set is a subgroup because the orbit of a product is contained in the product of the orbits.

Then \(Y\times G\) has the chosen property.
In test 3 one may also use any condition \(f(p)\in D\) for a homomorphism to a locally indicable group and **any** subgroup \(D\) there containing \(f(A)\), without imposing (1) on an additional target.
In particular, for a graph on full copies of \(P\), separable subgroups at the incidences suffice, meaning intersections of finite-index subgroups, with the indicated extensions of the edge identifications to automorphisms.
No conclusion on the sign of the logarithm is asserted.

### Iteration

In [C1296, operation 3](Yin_C_A1296_v1.md#operations) one may instead use this graph operation, taking \(P\) and all the target groups in the class already constructed.
In particular, under its mixed product hypothesis for a family \(\mathcal G\), the conclusion holds for all finite mixed products of the enlarged class with the fixed \(Y\).
This permits tests with \(Q=P\), so graph products, fixed subgroups of arbitrary automorphisms, retracts and centralizers may be used in the corresponding operations.
For example a free product of two groups amalgamated along a common retract has the property once the hypothesis holds for the finite mixed products of the two groups with \(Y\).

## Argument

### Making all homomorphisms available

Both properties pass to subgroups by the [coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and hence to directed unions by finite supports.
They pass to extensions with locally indicable quotient by [C513](Yin_C_A0513_v1.md#statement), using the equivalence between integral ranks and the division property recalled in [C1293](Yin_C_A1293_v1.md#the-two-row-matrices).
This proves the assertion about (1) for locally indicable targets by adding one direct factor at a time.

For every \(Q\in\mathcal Q\), every homomorphism \(f:P\to Q\) and every \(j\in\mathbb Z\), use one coordinate in \(Q\) labeled by \((Q,f,j)\).
Form a group \(L\) of tuples
\[
           (p,(x_{Q,f,j})),\qquad x_{Q,f,j}=f(p)
                             \quad\text{outside a finite set},
\]
with componentwise multiplication.
Denote by \(i(p)\) the tuple with no exceptions.
The group allowing exceptions only at prescribed finitely many coordinates is isomorphic to \(P\) times the corresponding finite product of targets, by retaining those coordinates and \(p\).
Thus \(Y\times L\) has the property by (1).
One does not need the property on an unrestricted infinite product.

Each automorphism \(\beta\) of \(P\) acts on \(L\) by sending \(p\) to \(\beta(p)\) and moving the coordinate at \(f\) to that at \(f\circ\beta^{-1}\), keeping \(Q,j\) unchanged.
This sends \(i(p)\) to \(i(\beta(p))\).
Also the simultaneous shift in \(j\) is an automorphism of \(L\).
Its only finite orbits are singletons on \(i(P)\), since a nonempty finite set of exceptional indices cannot be periodic.
For two homomorphisms to the same target we can interchange just their coordinates at \(j=0\).
This is an automorphism since it changes at most two positions.
It fixes \(i(p)\) exactly when those homomorphisms agree at \(p\).

### Keeping every finite-index test

For every finite-index subgroup \(U\le L\) adjoin letters \(t_{U,j}\), \(j\in\mathbb Z\), with just the relations
\[
                        [t_{U,j},u]=1\qquad(u\in U).
\]
Call the resulting group \(M\).
The product \(Y\times M\) has the graph presentation with one vertex \(Y\times L\) and a loop identifying \(Y\times U\) with itself for each such letter, since all the letters commute with \(Y\).
Each image has finite index in the vertex.
[C1314](Yin_C_A1314_v1.md#statement) therefore gives the property on \(Y\times M\), without a bound on the indices.

Every automorphism \(\gamma\) of \(L\) extends to \(M\) by \(t_{U,j}\mapsto t_{\gamma(U),j}\).
Also let the shift of the letter indices \(j\) fix \(L\).
An element of \(M\) outside \(L\) has infinite orbit under this shift.
Indeed represent it by a reduced expression with a nonempty sequence of letters.
For sufficiently distant translates these sequences use disjoint letters, so the inverse of one expression followed by the other is still reduced at the junction and cannot be the identity.
Also \(t_{U,0}\) commutes with an element of \(L\) exactly on \(U\), by the same [normal form](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).

### Arranging the exact fixed subgroup

Fix the tests at one edge.
Take the subgroup of automorphisms of \(M\) generated by the following maps.

* Use the shift of the letter indices and the extension of the shift on the target coordinates of \(L\).
* Include the extensions of the actions of \(\Gamma\) and of the single-coordinate interchanges for the chosen pairs.
* For every chosen \(H\) use conjugation by \(t_{U,0}\) where \(U\) is the inverse image of \(H\) under \(L\to P\).

This action fixes \(i(E)\) pointwise.
An element with finite orbit must belong to \(L\) by the first shift, and then to \(i(P)\) by the second.
Write it as \(i(p)\).
If \(p\notin H\), the indicated conjugation takes \(i(p)\) outside \(L\), which would give an infinite orbit.
Likewise if \(f(p)\ne g(p)\), the interchange takes it outside \(i(P)\).
Finally \(p\) must have finite \(\Gamma\)-orbit.
Thus all elements outside \(i(E)\) have infinite orbit.

At the other incidence use the inverse image of \(i(E)\) by the lifted \(\alpha_e\), conjugating the automorphism group by this lift in the same direction.
The two tests between them have exactly the required intersections with the embedded vertex groups by (3).
Use now the graph with **full** vertex groups \(M\), edge groups \(i(E)\) and incidence identifications by the lifted automorphisms.
By [the single graph comparison with fixed factor in C1296](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) its fundamental group times \(Y\) has the property.
That comparison only needs the property on \(Y\times M\).
It adjoins a free group of automorphisms and uses the resulting centralizers.

The original graph maps to this graph by \(i\phi_v\) on the vertices, preserving the crossing symbols for the same tree.
Every reduced path stays reduced by (3), which reflects membership at both possible immediate reversals.
This gives an injection of fundamental groups by [the reduced path theorem](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
For infinite graphs the normal form tests concern finite connected subgraphs at a time, as in [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection).
Pass to the subgroup \(Y\times G\).

### Subgroups in locally indicable images and iteration

For \(f:P\to Q\) with \(Q\) locally indicable and \(D\le Q\), use the group
\[
                       Q'=\mathbb Z^{(Q/D)}\rtimes Q
\]
where \(Q\) permutes the sites by left translation.
It is locally indicable, since a nontrivial finitely generated subgroup either has a nontrivial finitely generated image in \(Q\) or lies in a free abelian group.
Inside \(Q'\), use the inclusion of \(Q\) and its conjugate by the lamp at \(D\).
These agree at an element of \(Q\) precisely if it fixes \(D\), that is, belongs to \(D\).
Precomposing with \(f\) implements the desired condition.
Products with all these additional targets satisfy (1) by successive locally indicable extensions.

For iteration, apply [the induction of C1296](Yin_C_A1296_v1.md#iterating-the-comparisons).
Explicitly at each successor stage first consider a product with just one new graph factor, keeping \(Y\) times arbitrary old factors fixed.
All the hypotheses (1) for it follow from the previous stage.
For several new graph factors apply the same proof to one factor at a time, by induction on the number of new factors, since every use of (1) replaces that factor by finitely many old ones.
The other operations from C1296 use the same fixed-factor comparison, subgroup inheritance and finite supports.
At a limit stage a finite list occurs together at an earlier stage.
These arguments allow any set of test targets at the prior stage.

When \(P\) is itself an available target, the equalizer of the identity and an endomorphism includes the cases of a retract, a fixed subgroup of an automorphism and the centralizer of one element.
Use intersections for a family.
For the common retract assertion let \(R\) embed in \(B,C\) with retractions \(b:B\to R,\ c:C\to R\), identifying copies of \(R\) in the two groups.
In \(P=B\times C\) embed \(B\) by \(x\mapsto(x,b(x))\) and \(C\) by \(y\mapsto(c(y),y)\).
Take \(E\) the diagonal copy of \(R\), the image of the retraction \((x,y)\mapsto(b(x),b(x))\).
Use the identity transporter.
Condition (3) holds and all products needed for this target are among the assumed mixed products.

The statement concerns each group separately.
The infinite set of tests introduces no uniform bound on the number of auxiliary coordinates as the matrix or the group varies.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:30 |
| status | open |
| reason | The simultaneous realization of the three kinds of tests and its consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both properties, assumptions (1)–(3), locally indicable images, arbitrary graphs, iteration and examples. |
| argument | [Argument](#argument) | Finite modifications, commuting letters, action with the required fixed subgroup, embeddings and product induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inheritance. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Both properties under extensions by locally indicable groups. |
| dependency | [C1293](Yin_C_A1293_v1.md#the-two-row-matrices) | Equivalence of the division property and integral ranks. |
| dependency | [C1314](Yin_C_A1314_v1.md#statement) | Extensions by the letters commuting with finite-index subgroups, with the factor kept fixed. |
| dependency | [C1296 graph step](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | The single graph comparison with an arbitrary group of automorphisms having only infinite orbits off its fixed subgroup. |
| dependency | [C1296 iteration](Yin_C_A1296_v1.md#iterating-the-comparisons) | Closure operations, mixed products and induction with a fixed factor. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal forms for the letters and the graph injection. |
| dependency | [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection) | Finite path tests in an infinite graph and the separate special case of a double over an intersection. |

### Decision reviewed-simultaneous-edges

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:34 |
| status | proved |
| reason | Finite modifications, commuting letters and shifts realize all tests with the lifted transporters. Both intersections in (3) reflect reductions. The review covers the inheritance of both properties and the mixed product induction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both properties, assumptions (1)–(3), locally indicable images, arbitrary graphs, iteration and examples. |
| argument | [Argument](#argument) | Finite modifications, commuting letters, action with the required fixed subgroup, embeddings and product induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inheritance. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Both properties under extensions by locally indicable groups. |
| dependency | [C1293](Yin_C_A1293_v1.md#the-two-row-matrices) | Equivalence of the division property and integral ranks. |
| dependency | [C1314](Yin_C_A1314_v1.md#statement) | Extensions by the letters commuting with finite-index subgroups, with the factor kept fixed. |
| dependency | [C1296 graph step](Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | The single graph comparison with an arbitrary group of automorphisms having only infinite orbits off its fixed subgroup. |
| dependency | [C1296 iteration](Yin_C_A1296_v1.md#iterating-the-comparisons) | Closure operations, mixed products and induction with a fixed factor. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal forms for the letters and the graph injection. |
| dependency | [C1313](Yin_C_A1313_v1.md#passage-to-an-intersection) | Finite path tests in an infinite graph and the separate special case of a double over an intersection. |
| review | [R1268](../audits/reviews/Yin_R_A1268_v1.md#finding) | Independent review of the simultaneous construction, locally indicable images, arbitrary graphs, iteration and examples. |
