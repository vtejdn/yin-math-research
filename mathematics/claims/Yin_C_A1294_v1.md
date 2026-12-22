---
author: Yin
---

# Determinant class on graph products from direct products

Let a simple graph specify which groups in a free product must commute.
If the vertex groups are ICC, determinant class and the division property together pass from their direct product to this graph product.
More generally it suffices to have infinite automorphism orbits away from the identity.
For arbitrary groups one can use direct products with repetitions.
We also give a uniform comparison for bounded numbers of vertex letters.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The [earlier rank result in C749](Yin_C_A0749_v1.md#statement) allows a general common denominator on products with repetitions.
Here we need division rings and also compare the omitted-zero logarithms.
The idea is to add an action by a free group that makes the subgroup on the neighbors of a vertex into an exact centralizer.

## Statement

### Individual groups

For a discrete group \(J\) and a conjugation-stable subfield \(k\subseteq\mathbb C\), use the division property and determinant class of [C1293](Yin_C_A1293_v1.md#compatible-embeddings).
These mean respectively integral ranks and finite logarithmic determinants omitting zero on all finite matrices over \(kJ\), in the regular representation with the group trace summed on matrix diagonals.
Use graph products over simple graphs, meaning the free product of the vertex groups with the added relations that groups at adjacent vertices commute.

1. Let \(G_i\) be groups indexed by the vertices of any simple graph, and suppose every nonidentity element of each \(G_i\) has infinite orbit under a subgroup \(\mathcal A_i\le\operatorname{Aut}(G_i)\).
   For example one can take inner automorphisms if all nonidentity conjugacy classes are infinite.
   If each direct product on a finite subset of vertices has the division property over \(k\), then the graph product has it.
   If these direct products also have determinant class, so does the graph product.
   In particular for a finite graph the full direct product, with just one factor per vertex, suffices.

2. Without any automorphism hypothesis, take a family of groups.
   If every finite direct product of members **allowing repetitions** has the division property over \(k\), every graph product of members allowing repetitions has it.
   If the direct products also have determinant class, so do all the graph products.
   Both implications for the whole family are equivalences, by using complete graphs.

### A finite list for all the graphs

Use \(k=\mathbb Q\) or \(\mathbb C\), and assume the direct product division hypothesis in the respective case above.
Fix a matrix \(X\) over the integral polynomials in a finite tuple \(z\) and words in \(d\) marked letters.
Each letter is evaluated at a single vertex element of a graph product \(G\).
In case 1 we may specify a set of allowed elements \(\Sigma_i\) in each group, containing the identity, closed under inverses and invariant under \(\mathcal A_i\).
Use these sets for the original marks and the returned marks, with all elements allowed if no set is specified.
Take \(z\) in \(k\).
Write
\[
  L_J(A)=\max(0,-\mathcal P_J(A)),\qquad
  H_{\mathcal E}(z)=1+\log\max(1,\|z\|_\infty)
          +\sum_{b\in\mathcal E,\ b(z)\ne0}|\log|b(z)|| ,
\]
using zero norm for an empty tuple.

There is a computable finite list of word matrices \(Y_j\) with coefficients in the same polynomial ring, a finite set \(\mathcal E\) of nonzero integral polynomials and a constant \(C\), depending only on \(X\), with the following bound.
For each evaluation one can choose a direct product \(P\) of the stated kind and a marking \(p_*\) by individual factor elements for the list such that
\[
              \boxed{\quad L_G(X)\le C\left(H_{\mathcal E}(z)
                         +\sum_j L_P(Y_j(z,p_*))\right).\quad}       \tag{1}
\]
In case 1 only vertices of the marked letters are needed, without extra copies, and the marking in each such factor uses elements of \(\Sigma_i\).
In case 2 the number of copies in \(P\) has a computable bound depending only on \(X\).
The factors are from the marked vertices.
The choice of matrices in the list does not depend on the groups.

Thus in case 2 uniform lower bounds for each fixed integral word matrix on direct products with arbitrary markings suffice for the same bounds on graph products with each letter in a single vertex group.
One can also allow words of any fixed bounded lengths in vertex elements as letters by substitution.
The converse holds with the same restriction on the markings of the direct products.
In fact marks in a finite direct product with unbounded numbers of nonidentity coordinates are not tested by the converse.
In either case logarithmic lower estimates at fixed shape and bounded numbers of terms on the corresponding direct products transfer for bounded vertex lengths, with the coefficient sum taken on these terms before collection.

## Argument

### Making the subgroup of neighbors into a centralizer

Every induced subgraph embeds by the retraction killing the other groups.
Thus it suffices to work on a finite graph.
Use induction in case 1 on the number of missing edges.
For a complete graph the assertion is the hypothesis, and (1) can use \(X\) itself.
Otherwise choose a vertex \(v\) with at least one nonneighbor.
Use \(D\) for the graph product after deleting \(v\), and \(K\le D\) for the graph product on the neighbors of \(v\).
By the defining relations, as in [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex),
\[
                       G=D *_K (K\times G_v).
\]
Both factors embed compatibly into \(P_0=D\times G_v\).
This is a graph product on the original list of groups with \(v\) made adjacent to all others.
Thus it has fewer missing edges.

Choose a nonabelian free group \(F\) acting on \(P_0\) as follows.
On \(G_v\) and on the groups at the nonneighbors of \(v\) allow the respective automorphism groups \(\mathcal A_i\), independently.
On the neighbor groups act trivially.
Use a free generator for each of the separate automorphisms, with two extra generators acting trivially.
The assignments extend to automorphisms by the defining commuting relations and the same check for their inverses.
Take
\[
                            P=P_0\rtimes F.
\]
We claim that the set of elements with finite conjugacy orbit under \(F\) is exactly \(K=C_P(F)\).
Indeed a finite orbit projects to a finite conjugacy class in \(F\), hence trivially, since a nonidentity free word has infinitely many conjugates.
The \(G_v\) coordinate must now be trivial by the orbit assumption.

To check the other coordinates, take a nonneighbor \(i\) of \(v\).
In \(D\), write \(D'\) for the graph product omitting \(i\), and \(K_i\le D'\) for the subgroup on its neighbors there.
Then
\[
               D\cong\left(*_{D'/K_i}G_i\right)\rtimes D'
\]
with \(D'\) permuting the copies by left multiplication on cosets.
Indeed put \(G_i\) at the identity coset, where \(K_i\) commutes with it.
For the inverse map send the copy at \(aK_i\) to \(aG_i a^{-1}\) by conjugation by \(a\).
This is well defined by commutation, respects the action and gives inverse maps on all generators.
The separate action of \(\mathcal A_i\) fixes \(D'\) and acts on each copy by the same automorphism.
An element outside \(D'\) has a nonempty reduced word in the free product component.
The sequence of its cosets stays reduced and any one specified syllable takes infinitely many values under the action.
Uniqueness of the reduced word gives an infinite orbit.
This argument uses only the ordinary free product normal form, as in [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).

Thus a finite orbit element in \(D\) is fixed by the deletion retraction at every nonneighbor.
These retractions commute and their product retracts onto \(K\).
Conversely \(F\) fixes \(K\) pointwise.
This proves the claim.

By induction \(P_0\) has the division property, and also determinant class under the corresponding assumption.
These pass to \(P\) by [C513](Yin_C_A0513_v1.md#statement), since \(F\) is locally indicable.
In the amalgam for \(G\) use the two vertex embeddings into \(P_0\le P\), the identity transporter and the subgroup \(F\) just tested.
[C1293](Yin_C_A1293_v1.md#compatible-embeddings) gives case 1 for the individual properties.

### The two reductions of the label list

For the uniform assertion in case 1, use the same induction.
Restrict at the outset to the induced graph on the marked vertices.
If there are no marks, take the trivial group directly.
Otherwise the number of vertices is at most \(d\), so all the graphs and assignments of marks to vertices can be covered by finitely many choices.

Base the loops for the amalgam at the \(D\) vertex.
Each letter at \(v\) can be written by traversing the edge, using the given letter at \(K\times G_v\) and returning.
All other letters are at the base vertex.
Multiplying the loops therefore uses at most two traversals per vertex letter.
The intervening vertex elements can be kept as words by substitution, with lengths bounded by the original word lengths.
Apply [C1293 (4)](Yin_C_A1293_v1.md#uniform-comparison).
It uses tests on \(P\) with the original vertex labels and extra labels only from \(F\), since the transporter is the identity.

For each of those tests apply [C1271 (1)](Yin_C_A1271_v1.md#statement) on \(P\).
The words in each retained test generate a subgroup with finite abelianization.
Its projection to \(F\) is trivial, so they represent elements in \(P_0\).
To write such a word in \(P_0\), move all free group elements to the right using the action.
Each occurrence of a vertex element is then acted on by the free group prefix preceding that occurrence.
It remains an allowed single element of the same vertex group.
The final free group word represents the identity.
This costs no extra vertex occurrences, even if an extra free group label was an arbitrarily long word in \(F\).

Use a separate variable for each transformed vertex occurrence in the finite tests.
After this rewrite we can include every test with its rewritten word even when it was not retained, by nonnegativity of the losses.
For a discarded test the final free word need not be trivial, so we use only nonnegativity of the replacement, with no identity asserted.
Apply the inductive estimate on \(P_0\) for the resulting fixed lists.
Subgroup inclusions preserve all logarithms by coset decomposition, so one can enlarge the direct products in that estimate to the product on the original marked vertices and combine the finite markings.
Take the union of the polynomial lists and increase the constant to absorb the finite sums and products of constants.
There are only finitely many descriptions at every step and the number of missing edges decreases, proving the computable assertion.

### Arbitrary groups and repeated factors

For case 2 replace each vertex group \(G_i\) by the group \(G_i^{(\mathbb Z)}\) of finitely supported sequences.
Use the translations of \(\mathbb Z\) as \(\mathcal A_i\).
Every nontrivial orbit is infinite since the nonempty support is finite.
For the allowed set take the elements supported at at most one position.
The original graph product embeds by using position zero at each vertex.
The retractions to position zero give a left inverse by the graph product relations.
Each finite direct product of the enlarged groups has the required individual properties by restriction of finite matrices to finite sets of positions and the direct product hypothesis with repetitions.
Apply case 1 to get the individual assertions.

In its uniform estimate each marked element of the enlarged direct product is supported at at most one position of one factor.
Thus all elements in the finite returned marking are in a finite direct product with at most as many factors as there are marks.
Apply subgroup inclusion again.
This proves (1) with the required bound on repetitions.

Finally for a fixed integral word matrix one uses (1) without parameters.
For the logarithmic assertion use separate integer parameters for the scalar entries of the terms.
Each finite polynomial list is bounded in absolute value by a fixed polynomial in the maximum coefficient size plus one, and nonzero integer evaluations have modulus at least one.
The coefficient sums of the resulting direct product tests have the same polynomial control.
This proves the claimed transfer.

## Current assessment

[Selected decision](#decision-reviewed-graph-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:17 |
| status | open |
| reason | The graph induction and its uniform direct product tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both individual implications and the equivalences with repetitions, uniform tests, coefficient growth and scope of the converse. |
| argument | [Argument](#argument) | Vertex deletion, automorphisms and centralizers, finite test reduction and permitted markings after adjoining copies. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex) | Deletion retractions and the two-factor amalgam. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced word test for free products. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and determinant class under free quotients. |
| dependency | [C1293](Yin_C_A1293_v1.md#statement) | Both individual transfers for the amalgam, and (4) with labels from the specified subgroup. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Elimination of the free quotient while retaining bounded lists and polynomial estimates. |

### Decision reviewed-graph-products

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:21 |
| status | proved |
| reason | The review checks the induction on missing edges and the free quotient words before their final letters are discarded. The statement now repeats the use of the allowed sets for both markings. The computable repetition bound counts occupied positions across all returned marks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both individual implications and the equivalences with repetitions, uniform tests, coefficient growth and scope of the converse. |
| argument | [Argument](#argument) | Vertex deletion, automorphisms and centralizers, finite test reduction and permitted markings after adjoining copies. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex) | Deletion retractions and the two-factor amalgam. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced word test for free products. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and determinant class under free quotients. |
| dependency | [C1293](Yin_C_A1293_v1.md#statement) | Both individual transfers for the amalgam, and (4) with labels from the specified subgroup. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Elimination of the free quotient while retaining bounded lists and polynomial estimates. |
| review | [R1245](../audits/reviews/Yin_R_A1245_v1.md#finding) | All statement and argument clauses, including both choices of multiplicities and the two uniform conclusions at bounded vertex lengths. |
