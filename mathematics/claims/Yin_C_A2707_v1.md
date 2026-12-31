---
author: Yin
---

# Finitely presented vertices and a nonamenable edge with no virtual retraction

For A0006 v2 on S42, [C2587](Yin_C_A2587_v1.md#choosing-the-invisible-edges) realizes finitely generated residually finite groups as edge groups undetected by maps on the incident vertices.
Here even the edge group can have only trivial images in sofic groups.
We also prevent a retraction from any finite index subgroup of the resulting group.

## Statement

Let \(\mathcal C\) be a class of countable groups containing a fixed nonhalting group \(H_*\) from [C2588](Yin_C_A2588_v1.md#statement).
Require [C2586 (1)](Yin_C_A2586_v1.md#statement) on every finite nonempty list of members with repetitions, namely MDC for the product of the separate Bernoulli orbit relations on independent uniform labels.
This includes the class obtained by taking that family and all countable sofic groups, by [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions).

### Prescribed edges

Given a countable connected graph with at least one edge, allowing loops and multiple edges, prescribe an arbitrary \(A_e\in\mathcal C\) at each edge.
There is one common group \(W\) for the vertices with a specified embedding of \(A_e\) at each incidence.
Use these embeddings with arbitrary independent precompositions by automorphisms of the edge groups.
The following hold simultaneously for all choices.

* \(W\) is nontrivial, has at most twenty generators and admits only trivial homomorphisms to sofic groups.
  Every homomorphism of the resulting fundamental group \(G\) to a sofic group factors through the natural projection to the free group of the underlying graph.
* Every finite index subgroup of \(G\) contains all conjugates of all vertex images.
  Whenever \(A_e\) has an infinite order element without a square root in \(A_e\), the construction can ensure that **no finite index subgroup** of \(G\) retracts onto the given edge subgroup.
  This can be imposed on any or all such edges at once, and holds for conjugate edge images as well.
* For torsion-free \(A_e\) the groups \(W,G\) are torsion-free.
  For finite graphs with all \(A_e\) finitely presented, both \(W,G\) are finitely presented.
* All the groups \(G,W\) so obtained may be adjoined to \(\mathcal C\) preserving the product condition on all finite lists.
  In particular for every finite matrix \(T\) over the integral group ring of any such group \(J\),
  \[
                          \mathcal P_J(T)\ge0 ,                        \tag{1}
  \]
  with left convolution, regular trace summed on matrix diagonals and zero omitted.
  This gives both lower bounds of A0006 on these groups.

### One fixed embedding

For a single \(A\in\mathcal C\) one may instead take one common \(W\) with **one** marked embedding \(A\to W\).
Use this very embedding at both ends of a double and at both incidences of an HNN extension, allowing arbitrary twists.
All the conclusions above still hold, simultaneously with the preceding construction.
One may use the same embedding on every incidence of any tree or connected graph with one independent cycle, with \(W\) finitely presented for finitely presented \(A\).

In particular take \(A=H_* * H_*\).
Then the edge is nonamenable, torsion-free and finitely presented and every homomorphism from it to a sofic group is trivial.
Both the double and the HNN extension can be taken torsion-free and finitely presented with no virtual retraction onto that edge.
The double itself admits only trivial homomorphisms to sofic groups.

## Argument

### The initial vertex groups

For prescribed edge groups use the same direct sum \(Q\) at each vertex.
Give it one coordinate for **each incidence in the entire graph**, a copy of the corresponding edge group.
For a loop this uses two distinct coordinates.
Assign each incidence the inclusion at its own coordinate.
After the independent twists, use each chosen map as the identification of that coordinate with its model.
No single coordinate at a given vertex has conflicting choices.
Thus [C2699](Yin_C_A2699_v1.md#statement) applies to all these graphs, with the indicated product conclusion.
The initial \(Q\) itself is a countable graph product from the class.
For finite data it is a finite direct product, finitely presented if each input is.

For the version with one embedding, choose a fixed finite symmetric generating set of \(H_*\) without the identity.
Use its simple Cayley graph with edges from \(p\) to \(p s\) for those generators \(s\).
At each position put \(A\) and take the graph product extended by the left shifts of \(H_*\).
Use this group as \(Q\), with the copy of \(A\) at the identity marked.
It is allowed by C2694.
If \(A\) is finitely presented then so is \(Q\).
Take the presentations of \(A,H_*\) and, for each \(s\), make the generators of \(A\) commute with the conjugates by \(s\) of those generators.
Conjugating by every \(p\) imposes all the required commutations.
Conversely these translated copies give a homomorphism from the graph product respecting the shifts and hence an inverse on the generators of the semidirect product.

At every edge match the one marked site, with its given isomorphism taking account of the twists at the two ends.
Use trivial edge position groups.
In [C2698](Yin_C_A2698_v1.md#structure-and-determinant) the graph of types is the original graph since there is just one type per vertex and one match per edge.
Thus on a tree or a connected graph with one independent cycle its determinant assertion applies without a condition on the twists.
The fundamental group of the positions is a free product of the vertex position groups and a free group, as allowed by C2694.
For torsion-free inputs both versions give torsion-free initial groups, by the graph product and extension argument of C2698.

### Adding roots

At each required coordinate choose \(c\in A_e\) of infinite order with no square root in \(A_e\).
Attach to \(Q\) a fresh infinite cyclic group with generator \(z\) by identifying \(z^2\) with the coordinate copy of \(c\).
Do this in the common vertex group for every such chosen coordinate, including just once for a single marked subgroup in the second construction.
Use the untwisted coordinate element for this choice.
Every precomposition at the incidence still has the same subgroup image.
Both cyclic edge maps are injective, so these operations preserve all original inclusions.
Call the enlarged group \(Q'\), also allowing no attachments.

The graphs with \(Q'\) at the vertices can be presented by first forming their original fundamental groups and then making these cyclic attachments separately at every vertex.
The old vertices embed by the graph normal form of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), so the maps to the original graph group are still injective.
The presentations agree by extending the old maximal tree by all the new leaf edges.
By [C2695](Yin_C_A2695_v1.md#simultaneous-determinant-bound) this preserves the product hypothesis, also for the individual \(Q'\).
It preserves torsion-freeness by cyclic reduction, and the number of additions is finite in the finite presentation cases.

### Keeping a fixed number of generators

Choose one generating list for \(Q'\), finite in the finite presentation cases.
Use the same codes at all vertices.
Apply the three-generator construction of [C2706](Yin_C_A2706_v1.md#three-generators-and-graphs) to these vertices with the injections already specified in \(Q'\), giving the same group \(P\) at each vertex.
The graph assertion there preserves the product condition on all the resulting fundamental groups.
It also gives this condition for the groups \(P\) by using graphs with one vertex.
This application is independent of the number of cyclic roots and of the twists.

Use [C2704](Yin_C_A2704_v1.md#statement) on the trivial group with one trivial mark and seed \(H_*\).
It supplies a fixed nontrivial torsion-free finitely presented group \(J_0\) generated by two elements with no nontrivial homomorphisms to sofic groups.
We can include this group in the same class from the beginning, by the product assertion of C2704 and C2694.

At \(P\), with its three generators \(a,b,t\), follow the cyclic attachments of [C2589](Yin_C_A2589_v1.md#attaching-the-groups-and-checking-word-lengths).
Take \(P*\langle r\rangle\) with \(r\) infinite cyclic and attach four separate copies of \(J_0*J_0\) along the elements
\[
                             r,\quad a r,\quad b r,\quad t r .
\]
Identify each with a product of one nonidentity syllable in each of the two factors, of infinite order by reduced form.
At the other end the exponent of \(r\) is one, so the cyclic maps are injections.
The resulting common vertex \(W\) has at most \(4+4\cdot4=20\) generators.
All maps to sofic groups kill each \(J_0\), hence the four displayed words and thus every generator.
Again the new letters and attachments can be added after the graph on the groups \(P\), by the same maximal tree argument.
Only free products and cyclic edges enter these additions, so the joint determinant conclusion follows from C2695, including the individual \(W\).
Constant coefficients give (1).

The three-generator construction and subsequent attachments preserve torsion-freeness by C2706 and the graph normal form.
They also preserve finite presentation under the stated finite data.
For the final group of a finite graph, finitely many relations per edge suffice because the edge group has a finite generating set and all vertex relations are retained.

### Finite index subgroups

Killing the vertex groups leaves exactly the free group on the edges outside a maximal tree.
This proves the factorization assertion.
For a finite index subgroup use the action of \(G\) on its finite coset set.
Every vertex group acts trivially since finite groups are sofic.
Its conjugates are therefore in the kernel of that action, hence contained in the subgroup.
If the root at \(c\) was attached, the finite index subgroup contains its square root as well as the entire edge image.
A retraction onto the image would give a square root of that very element in the image.
This contradicts the choice of \(c\), by injectivity.
The same reasoning applies to every conjugate.

Finally \(H_* * H_*\) belongs to the enlarged class by C2694.
It is finitely presented and torsion-free, and a homomorphism to a sofic group kills both factors.
Since every countable amenable group is sofic by the Følner permutation test of [C2697](Yin_C_A2697_v1.md#keeping-the-other-factor-unchanged), this nontrivial group is nonamenable.
A product of one nonidentity syllable from each factor has infinite order and no square root.
Indeed its positive \(k\)-th powers have reduced syllable length \(2k\).
For a proposed square root, cyclically shorten it by conjugation.
Its powers either have bounded syllable length up to the fixed conjugation or grow with slope an even integer at least two by alternation.
Conjugation changes length by a bounded amount.
The even powers would have to have length \(2k\) at exponent \(2k\), which would require slope one.
This proves the example.

## Current assessment

[Selected decision](#decision-reviewed-nonretract-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common vertex with at most twenty generators for prescribed edges, arbitrary twists, the fixed subgroup cases and nonexistence of virtual retractions. |
| argument | [Argument](#argument) | Direct sums or shifts on a Cayley graph, adding square roots, changing all vertices at once, cyclic attachments and finite index subgroups. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph presentations, vertex inclusions and torsion. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Choice of a torsion-free finitely presented group without nontrivial sofic images. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by sofic groups, graph products and regular shifts. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Graph constructions over amenable edges and regular sign. |
| dependency | [C2697](Yin_C_A2697_v1.md#decision-reviewed-free-factor) | Følner permutation argument for amenable groups. |
| dependency | [C2698](Yin_C_A2698_v1.md#decision-reviewed-site-assembly) | Single type with at most one independent cycle and arbitrary loop transport. |
| dependency | [C2699](Yin_C_A2699_v1.md#decision-reviewed-cycle-matches) | Coordinate identifications for the arbitrary graph case. |
| dependency | [C2704](Yin_C_A2704_v1.md#decision-reviewed-two-generator-metric) | Fixed group on two generators without nontrivial sofic images. |
| dependency | [C2706](Yin_C_A2706_v1.md#decision-reviewed-log-lengths) | Three-generator vertex change with prescribed graph inclusions. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier examples with residually finite edge groups. |
| support | [C2589](Yin_C_A2589_v1.md#decision-reviewed-isometric) | Pattern of attachments used here with a different pair of fixed groups. |

### Decision reviewed-nonretract-edges

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:38 |
| status | proved |
| reason | The graph change keeps the old incidences before the cyclic attachments. The four final attachments give the uniform generator bound, and the roots obstruct every retraction since the finite coset actions kill the vertices. Both choices of starting vertex allow the stated twists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common vertex with at most twenty generators for prescribed edges, arbitrary twists, the fixed subgroup cases and nonexistence of virtual retractions. |
| argument | [Argument](#argument) | Direct sums or shifts on a Cayley graph, adding square roots, changing all vertices at once, cyclic attachments and finite index subgroups. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph presentations, vertex inclusions and torsion. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Choice of a torsion-free finitely presented group without nontrivial sofic images. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by sofic groups, graph products and regular shifts. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Graph constructions over amenable edges and regular sign. |
| dependency | [C2697](Yin_C_A2697_v1.md#decision-reviewed-free-factor) | Følner permutation argument for amenable groups. |
| dependency | [C2698](Yin_C_A2698_v1.md#decision-reviewed-site-assembly) | Single type with at most one independent cycle and arbitrary loop transport. |
| dependency | [C2699](Yin_C_A2699_v1.md#decision-reviewed-cycle-matches) | Coordinate identifications for the arbitrary graph case. |
| dependency | [C2704](Yin_C_A2704_v1.md#decision-reviewed-two-generator-metric) | Fixed group on two generators without nontrivial sofic images. |
| dependency | [C2706](Yin_C_A2706_v1.md#decision-reviewed-log-lengths) | Three-generator vertex change with prescribed graph inclusions. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier examples with residually finite edge groups. |
| support | [C2589](Yin_C_A2589_v1.md#decision-reviewed-isometric) | Pattern of attachments used here with a different pair of fixed groups. |
| review | [R2691](../audits/reviews/Yin_R_A2691_v1.md#finding) | Independent review of both constructions, the mixed product conclusion, generator bound, finite presentations, torsion, conjugate edge images and the example. |
