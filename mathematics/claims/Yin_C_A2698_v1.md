---
author: Yin
---

# Identifying induced graph products and their position subgroups

For A0006 v2 on S42, [C2587](Yin_C_A2587_v1.md#passing-across-the-edges) uses finite images of the base groups at the ends of an edge.
Here we use the whole site groups in a presentation of the fundamental group.
The action on the resulting sites can have nontrivial transports even when each original action only shifts the sites.

## Statement

### Graphs at the vertices and edges

Use countable groups and graphs throughout.
Let \(Y\) be a connected graph, allowing loops and multiple edges.
At vertex \(v\) take a position group \(P_v\), a set \(I_v\) of types and a group \(A_c\) for each type \(c=(v,i)\), \(i\in I_v\).
Use the sites \((c,x)\) for \(x\in P_v\), with group \(A_c\) at each such site.
Choose any simple graph on these sites invariant under the left translations of \(P_v\) on \(x\).
Form its graph product \(K_v\), imposing commutation between the groups at adjacent sites.
Use vertex group \(K_v\rtimes P_v\) with the shifts transporting group elements unchanged.

For one direction \(e:v\to w\) of each edge take a group \(B_e\) with injections \(i_e:B_e\to P_v,\ j_e:B_e\to P_w\).
Use the following data.

* Take a subset of the sites at each end invariant under the corresponding \(B_e\)-action.
  Match these subsets by a \(B_e\)-equivariant isomorphism of their induced graphs.
  For each match \((c,x)\mapsto(d,y)\), choose an isomorphism \(\theta:A_c\to A_d\), constant on each \(B_e\)-orbit of matches.
* As edge group take the graph product on the initial subset extended by \(B_e\) acting by those shifts, using the semidirect product.
  The two injections use the chosen position maps and the initial site inclusions or their matched final inclusions via \(\theta\).
  These are injections because induced graph products embed by deleting all other sites, and the second map respects the action by equivariance.

Write \(G\) for the fundamental group, and \(P\) for the fundamental group of just the \(P_v\) with edges \(B_e\).
Use the same maximal tree and write \(t_e\) for the edge symbols with
\[
            t_e i_e(b)t_e^{-1}=j_e(b),\qquad
            t_{\bar e}=t_e^{-1},\qquad t_e=1\text{ on tree edges}.
\]
The graph \(\Delta\) has all the types \(c\) as vertices and **one edge per orbit of matches**.
For the above match its edge runs from \(c\) to \(d\) with label
\[
                        x^{-1}t_e^{-1}y\in P                           \tag{1}
\]
and isomorphism \(\theta\).
Reverse both on the opposite orientation.
The label is well defined since replacing \(x,y\) by \(i_e(b)x,j_e(b)y\) leaves (1) unchanged.

### Structure and determinant

The group \(G\) is a semidirect product of a graph product by \(P\) with transports as in [C2696](Yin_C_A2696_v1.md#graph-and-transport-data).
The orbits of the sites correspond to the components of \(\Delta\).
Choose a type \(c\) in such a component.
At a suitable representative the group is \(A_c\), and its stabilizer is the fundamental group of that component embedded in \(P\) by multiplying the labels (1) in path order.
For this identification the product of loops follows the first and then the second.
The stabilizer action is the **inverse** of the composite of the isomorphisms along the loop.
If all \(P_v,A_c\) are torsion-free then so is \(G\).

Suppose a class \(\mathcal C\) of countable groups satisfies [C2586 (1)](Yin_C_A2586_v1.md#statement) for all finite nonempty lists with repetitions.
This is MDC on products of the separate Bernoulli orbit relations.
Assume \(P\) and all the \(A_c\) are in the class, and each component of \(\Delta\) has at most one independent cycle, meaning at most one edge outside a spanning tree.
Then one can adjoin all the resulting \(G\) to the class preserving the same product condition.
In particular
\[
                      \mathcal P_G(T)\ge0                              \tag{2}
\]
for every finite integral group-ring matrix \(T\), with left convolution, regular trace summed on matrix diagonals and zero omitted.
This covers both lower bounds of A0006 on the stated groups.
There is no restriction on the orders of the isomorphisms around those cycles.

When the \(B_e\) are amenable it is enough to start with \(P_v,A_c\) in the class, by [C2695](Yin_C_A2695_v1.md#simultaneous-determinant-bound).
The full edge groups need not be amenable or residually finite.

## Argument

### Lifting the graph of types

Use the path and tree presentations and the reduced loop criterion in [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), with the edge letters inverted from its (G5) as in [C695](Yin_C_A0695_v1.md#argument).
The position groups and stable letters give a copy of \(P\) in \(G\), since killing all the site groups retracts onto this presentation.
Use the position tree with vertices the copies \(pP_v\), tagged by \(v\), and one edge for each \(g j_e(B_e)\) of type \(e\), from \(g t_e P_v\) to \(g P_w\).

Indeed the endpoints are independent of the coset representative by the edge relation.
The graph is connected since one may travel on the maximal tree without changing the representative and realize right multiplication by each vertex element there or by \(t_e^{-1}\) across an oriented edge.
A walk from a vertex \(pP_v\) successively multiplies \(p\) on the right by a vertex element and then by \(t_e^{-1}\) at each crossing.
At two consecutive opposite crossings the intervening vertex element belongs to the incident edge subgroup exactly when the same edge of this graph is retraced.
Thus a nonempty closed walk without backtracking would, after a final vertex correction, spell a reduced loop with positive crossing count for the identity.
This is excluded by the reduced loop criterion, also when the underlying graph is infinite since the word uses finite paths.

Lift \(\Delta\) to a graph with vertices \((c,p)\) for \(p\in P\).
For a label \(r\) on an edge from \(c\) to \(d\), use an edge from \((c,p)\) to \((d,p r)\) with the indicated isomorphism for every \(p\).
For (1) these are exactly the steps
\[
                 (c,g t_e x)\longrightarrow(d,g y)
                              \qquad(g\in P).                          \tag{3}
\]
Map \((c,p)\) to \(pP_v\) in the position tree for \(c=(v,i)\).
Map (3) to the edge of type \(e\) indexed by \(g j_e(B_e)\).
A different representative of the matched orbit changes \(g\) on the right by an element of \(j_e(B_e)\), giving the same tree edge.

At any lifted vertex, there is at most one incident step over any given incident tree edge.
Indeed fix \(g\) for the latter and the initial end in (3).
The site at that end is determined by \(c\) and \(x=(g t_e)^{-1}p\).
It has at most one match, which fixes the orbit and the step.
All representatives for the tree edge give the same answer by equivariance.
At the other end use \(y=g^{-1}p\) and injectivity of the matching.
This distinguishes both ends even over an original loop since the tree edge has distinct endpoints.

It follows that a path without backtracking projects to one without backtracking.
The lifted graph is a forest, and each component meets the sites above any fixed tree vertex at most once.
For the latter assertion, a path between distinct such sites could be shortened to a nonempty path without backtracking whose tree image is closed.

### The new sites

Take the components of this forest as sites.
At each such site identify the copies of the groups \(A_c\) at its vertices by the given edge isomorphisms.
There is one well-defined group there, isomorphic to any of those copies, since transport along the unique reduced path makes the identifications consistent.
For each \(v\) and \(p\in P\), transfer every adjacency of the original graph at \(v\) to the components of the corresponding vertices
\[
                            (c,p x)\quad(x\in P_v).
\]
Distinct original sites give distinct lifted vertices over the same \(pP_v\), hence distinct components.
The union of these adjacencies thus gives a simple graph, ignoring repeated edges.
Left multiplication on the second coordinate by \(P\) preserves the forest and these adjacencies.
It transports elements of the groups at forest vertices unchanged and respects the identifications, defining the required isomorphisms between site groups.
Write \(K\) for this graph product.

Send \(P\) identically into \(K\rtimes P\).
Send an original site element at \((c,x)\) to its copy represented by the forest vertex \((c,x)\).
The position actions, site products and commutations are respected by construction.
For a matched pair the relation in \(G\) is conjugation by \(t_e\) from its initial site to its final site using \(\theta\).
This holds by (3) at \(g=1\).
Together with the position relations these check all edge relations on generators of the edge groups.

Conversely, inside \(G\) represent \(a\in A_c\) at forest vertex \((c,p)\) by
\[
                          p\,a_{c,1}\,p^{-1},
\]
where \(a_{c,1}\) is the corresponding element at the original identity position.
The relation along (3) holds by conjugating the original matched relation by \(g\), since \(x,y\) act by translating the sites.
This defines homomorphisms on the component groups.
All adjacencies are respected by conjugating the original commutations.
The maps respect the \(P\)-action by the formula itself, giving a homomorphism on \(K\rtimes P\).
They are inverse homomorphisms as seen on \(P\), the original sites and their translates.
This proves the claimed presentation without assuming that any two different original graphs intersect in just one site.

### Stabilizers and transports

Components of the lift lie in the same \(P\)-orbit exactly when they project to the same component of \(\Delta\).
Indeed a path lifts from any given initial vertex by right multiplication by its successive labels, and \(P\) acts transitively on the vertices over a given type.
The stabilizer of the component through \((c,1)\) consists precisely of the elements \(p\) for which \((c,p)\) belongs to it.
Thus it is the image of the fundamental group by the stated path product.
The map is injective because a nonempty reduced loop in \(\Delta\) lifts to a nonbacktracking path in the forest and cannot return to its starting vertex.

An element \(p\) in the stabilizer sends an element at \((c,1)\) to the same element at \((c,p)\).
To express it back at \((c,1)\), apply the inverse of the composite along the lifted path.
This gives the claimed action and the correct multiplication convention, since the isomorphisms for a loop followed by another compose in reverse written order.

### Torsion and determinant

A finite-order element of a graph of groups is conjugate into a vertex group, since cyclic shortening otherwise leaves a positive length loop all of whose positive powers remain reduced.
A graph product of torsion-free groups is torsion-free.
Indeed it suffices to check finite induced products by retraction and finite supports.
Remove a site and amalgamate the remaining product with the direct product of the removed group and its link product, over the link product.
Here the link uses all sites adjacent to the removed one.
The presentations agree and the link inclusions are injective by retraction, so induction gives the assertion by the finite-order fact.
This proves torsion-freeness of \(K\) and \(P\) under the stated assumptions, and hence of \(G\) by projection.

For the determinant conclusion each stabilizer is trivial or infinite cyclic by the spanning tree description of a graph with at most one independent cycle.
Apply C2696 for amenable stabilizers and arbitrary transports.
The last case follows by applying C2695 to the position groups first.

## Current assessment

[Selected decision](#decision-reviewed-site-assembly)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Presentation over the position fundamental group, stabilizers with their actual automorphisms, torsion and the joint determinant bound. |
| argument | [Argument](#argument) | Tree and lifted sites, both directions of the presentation, loop products, finite-order elements and the amenable stabilizer case. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations, vertex inclusions and nonempty reduced loops for graphs of groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Right-to-left edge convention and application of the normal form to a general graph of groups. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Position groups joined along amenable subgroups. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Twisted graph products with amenable stabilizers and the determinant bound. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier setting with finite images of base groups. |

### Decision reviewed-site-assembly

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:43 |
| status | proved |
| reason | The lifted paths project without backtracking, so sites in any one vertex copy stay distinct. The two presentation maps are inverse and the stabilizers act by the inverse transports. Only the determinant application uses the bound on cycles. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Presentation over the position fundamental group, stabilizers with their actual automorphisms, torsion and the joint determinant bound. |
| argument | [Argument](#argument) | Tree and lifted sites, both directions of the presentation, loop products, finite-order elements and the amenable stabilizer case. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations, vertex inclusions and nonempty reduced loops for graphs of groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Right-to-left edge convention and application of the normal form to a general graph of groups. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Position groups joined along amenable subgroups. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Twisted graph products with amenable stabilizers and the determinant bound. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier setting with finite images of base groups. |
| review | [R2682](../audits/reviews/Yin_R_A2682_v1.md#finding) | Independent review of the entire structure and determinant statements and proof, including both coset orientations, the graph of types and the torsion-free case. |
