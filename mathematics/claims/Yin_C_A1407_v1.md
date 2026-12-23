---
author: Yin
---
# Prescribing the stabilizers and link coverings of a cubical complex

A finite flag complex gives a cubical complex with that link at every vertex.
One can prescribe a finite group and a principal covering of the link separately at each vertex.
The resulting proper action can be constructed one coordinate at a time.
The same decomposition determines the rank denominator for all subgroups, also in finite products.

I developed this construction for Yin on 23 December 2026 UTC along [S2](../strategies/Yin_S_A0002.md#route) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), with consequences for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The intended comparison is between finite-support ranks and the obstruction at a single nonfree vertex in [C1406](Yin_C_A1406_v1.md#statement).

## Statement

Let \(L\) be a finite flag simplicial complex on its vertex set \(I\).
Thus every set of pairwise adjacent vertices is a simplex.
Use the real moment-angle complex
\[
             Y_L=\{x\in[-1,1]^I:\{i:-1<x_i<1\}\in L\},
\]
including the empty simplex.
It has its usual cubes, vertices \(v\in\{\pm1\}^I\) and vertex links \(L\).
With no coordinates the space is a point.
With at least one coordinate its dimension is \(1+\dim L\).

At each \(v\) prescribe a finite group \(F_v\) and a principal \(F_v\)-covering
\(\widetilde L_v\to L\), permitting disconnected total spaces.
Use the lifted triangulation.
We allow trivial groups and the empty covering over the empty link.

There is a finitely presented group \(G\) with a contractible proper cubical \(G\)-CW complex \(X\) of quotient \(Y_L\) and the following properties.

* The cubes project isomorphically on their interiors and the quotient map preserves the coordinate labels.
  All positive-dimensional open cells have trivial stabilizers.
  Over \(v\) a chosen vertex has stabilizer \(F_v\) and the map of links is the prescribed covering with its action.
* The complex models \(\underline EG\).
  Each nontrivial finite subgroup fixes just one vertex.
  In particular \(\ell(G)=\operatorname{lcm}_v |F_v|\).
* For any subgroup \(H\) of any finite product of groups constructed here, the least denominator of all complex group-ring ranks is \(\ell(H)\), the least common multiple of its own finite subgroup orders.
  The division closure of \(\mathbb CH\) in the affiliated algebra equals its star-regular closure and is semisimple Artinian.
  In particular the [unrestricted criterion](Yin_C_A0131_v1.md#statement) detects the division closure on every finite marking, and the ring is a division ring if \(H\) is torsion-free.
  Every finite complex group-ring matrix over \(H\) has finite integral of the logarithm on its positive singular values with zero omitted.

Here the regular trace is summed over matrix entries on the diagonal.
The logarithmic assertion is individual finiteness and makes no sign or uniformity assertion.

## Argument

### Coordinate sections

We construct the action by induction on \(|I|\).
The complex will be locally finite and the map off the vertices will be a principal \(G\)-cover there.
Around a chosen lift of a vertex the map is a cone on the prescribed covering, using sufficiently small neighborhoods.
For the empty coordinate set take the prescribed group acting on one point.

Choose \(i\in I\), let \(L_0\) be the deletion of \(i\), and \(D\) its link.
Since \(L\) is flag, \(D\) is the full subcomplex on the neighbors of \(i\).
The two ends \(x_i=\pm1\) are copies \(Y_\pm\) of \(Y_{L_0}\).
Between them there is one cylinder \(Y_D\times[-1,1]\) for each sign assignment on the other non-neighbors of \(i\).
Here \(Y_D\) uses only the neighbors as coordinates.
At each end the map of \(Y_D\) is the inclusion fixing those signs.
It has a retraction by coordinate projection because \(D\) is full.
In particular it induces an injection of fundamental groups.
All of these spaces are connected since they contain the edges of their coordinate cubes.

Apply the induction hypothesis to the two ends with the prescribed groups and coverings restricted to \(L_0\).
Write the results as \(X_\pm\to Y_\pm\) with groups \(G_\pm\).
Applying the same hypothesis with trivial stabilizers to \(D\) gives a contractible universal cover \(\widehat Y_D\to Y_D\) with deck group \(B=\pi_1(Y_D)\).

### Lifting an attachment

Fix an end, denoting its group by \(A\), its complex by \(Z\), and a cylinder inclusion by \(j:Y_D\hookrightarrow Z/A\).
We need an equivariant lift from \(\widehat Y_D\) to \(Z\), recording how each new edge in direction \(i\) meets the old link.
First pull the principal \(A\)-cover of the complement of the vertices back along \(j\) off the vertices of \(Y_D\).

At a vertex \(v\) of the copy of \(Y_D\) use the fiber consisting of a lift \(z\) in \(Z\) and a lift of the direction \(i\) in the full prescribed link covering there.
More precisely over one representative \(z\) choose the specified identification of its old link with the restriction to \(L_0\), and use the induced \(A\)-set from the \(F_v\)-set of lifts of \(i\).
Thus over all lifts of \(v\) the pairs form a free transitive \(A\)-set.
Each such new direction prescribes a section of the old link covering over \(D\).
Indeed the closed star of \(i\) is a cone on \(D\), so over it a lift of \(i\) selects a whole copy of that star.
The resulting sections, over the \(|F_v|\) lifts of \(i\) at any one \(z\), exhaust the old covering over \(D\) without overlap.

Use the cones on these sections to define the local sheets at \(v\), keeping their centers separate even when they map to the same \(z\).
This completes the pullback to a principal \(A\)-cover of \(Y_D\), with an equivariant map to \(Z\).
If \(D\) is empty only the prescribed fiber is needed.
The covering property follows on the punctured neighborhood from the partition by the sections, and at its center from the construction by disjoint copies of the neighborhood.
We use disjoint small neighborhoods of the different vertices.

Lift the universal cover into this principal cover, choosing one point in a fiber.
Translation of the lift by deck transformations gives a homomorphism \(B\to A\) by uniqueness of lifts.
Composing into \(Z\) gives the desired equivariant attachment.
The homomorphism is injective.
In fact the image in \(Z\) of a lifted loop with trivial translation is a loop in a contractible space, so \(j\) takes the original loop to a nullhomotopic loop downstairs.
The coordinate retraction proves triviality in \(B\).
The map on cubes is a lift of the coordinate inclusion, preserving their labels.
In particular each closed cube maps isomorphically onto a cube, as one sees away from the vertices and then by the chosen local sheets.

### Joining the ends

Take the graph of groups with the two vertex groups \(G_\pm\) and one edge group \(B\) for each cylinder, with the embeddings just constructed.
Let \(G\) be its fundamental group in the [convention of C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
It is finitely presented by induction, since the graph is finite and \(B\) is finitely generated.
Over the Bass–Serre tree put copies of the vertex complexes and attach the lifted cylinders by the equivariant maps.
Equivalently use induced spaces \(G\times_{G_\pm} X_\pm\) and \(G\times_B(\widehat Y_D\times[-1,1])\), translating the end maps by the corresponding edge letters.
The quotient has precisely the stated cylinders and ends.

At each end the family of incident copies of \(\widehat Y_D\) over one cylinder is the induced space \(A\times_B\widehat Y_D\).
It is exactly the principal cover used for that attachment, since the map to it is an equivariant bijection on each fiber.
Thus away from vertices the incident sheets match the lifts of the end without branching.
At each vertex the incident directions are exactly all the lifts of \(i\), with their attached cones on the sections of \(D\).
Together with the old link this recovers \(\widetilde L_v\), since \(L\) is the union of \(L_0\) and the closed star of \(i\) along \(D\).
This gives the required local cone description and local finiteness.
The lifted cubes are glued by faces with the prescribed incidence, with no folding inside any cube since their projections retain all varying coordinates.

The resulting \(X\) is contractible.
Over each finite subtree the double mapping cylinders join contractible spaces along contractible spaces, giving contractibility by removing leaves.
Every sphere map has image over a finite subtree by compactness, so the CW criterion applies.
The action is proper by local finiteness and finite stabilizers, since a compact subset meets finitely many cells and a cell can be taken to any other by at most finitely many group elements.
The edge groups have no torsion by the induction hypothesis with trivial stabilizers.
Every nontrivial finite subgroup of \(G\) fixes a vertex of the tree and hence just one, as the edge stabilizers have no torsion.
Within its vertex complex it fixes exactly one vertex by induction.
The stabilizer and model assertions follow.

### Ranks and logarithms

Use induction on the sum of the numbers of coordinates for a finite product, allowing the subgroup \(H\) at each step.
Its finite subgroup orders divide the product of the least common multiples for the factors by projection to the factors.
When the sum is zero the group is finite, with denominator its order by ordinary finite-dimensional rank and the averaging projection.

All subgroups in the induction belong to the hierarchy \(\mathcal B\) of [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences).
Indeed finite groups occur as finite extensions of the trivial group.
At a positive step let the subgroup act on the Bass–Serre tree in one factor with a coordinate.
The vertex stabilizers are subgroups of products with a strictly smaller sum, so the assertion follows by taking a graph of groups.
For a common stage bound one can take one successor step per coordinate after the finite groups.

By the same induction the vertices have finite denominators equal to their own finite subgroup order bounds.
All their subgroup filtrations agree by C399 v4, part 3.
Thus [its graph formula (2)](Yin_C_A0399_v4.md#the-two-operations) gives the least common multiple of the vertex denominators.
This is \(\ell(H)\) since every finite subgroup fixes a tree vertex.
Part 3 now gives equality of the two closures and semisimplicity, and gives a division ring in the torsion-free case.
The unrestricted criterion follows there and for groups with torsion by the same part.
Finally [C1347 v2, part 1](Yin_C_A1347_v2.md#decision-reviewed-tree-products) gives the stated logarithmic conclusion.

## Current assessment

[Selected decision](#decision-reviewed-link-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:08 |
| status | open |
| reason | The local lifting rule, the induction and the scope of the applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cubical proper actions with prescribed stabilizers and link coverings, sharp finite-support denominators, equality of closures and individual logarithmic finiteness for subgroups of finite products. |
| argument | [Argument](#argument) | Coordinate retractions, coverings of attachment spaces, induction over Bass–Serre trees and the graph hierarchy. |
| dependency | [C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Graph of groups and Bass–Serre conventions. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Graph rank formula, hierarchy, closure properties and unrestricted finite-rank criterion. |
| dependency | [C1347 v2](Yin_C_A1347_v2.md#decision-reviewed-tree-products) | Individual logarithmic finiteness at finite denominator. |

### Decision reviewed-link-covers

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:15 |
| status | proved |
| reason | I accept the proof and R1363. The direction at a new edge chooses a section of the whole adjoining link, and the coordinate retraction proves injectivity even at disconnected link coverings. The graph hierarchy applies to each subgroup of each indicated finite product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cubical proper actions with prescribed stabilizers and link coverings, sharp finite-support denominators, equality of closures and individual logarithmic finiteness for subgroups of finite products. |
| argument | [Argument](#argument) | Coordinate retractions, coverings of attachment spaces, induction over Bass–Serre trees and the graph hierarchy. |
| dependency | [C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Graph of groups and Bass–Serre conventions. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Graph rank formula, hierarchy, closure properties and unrestricted finite-rank criterion. |
| dependency | [C1347 v2](Yin_C_A1347_v2.md#decision-reviewed-tree-products) | Individual logarithmic finiteness at finite denominator. |
| review | [R1363](../audits/reviews/Yin_R_A1363_v1.md#finding) | Independent inspection of the local coverings, injectivity, the contractible action, products, ranks and logarithmic assertions. |
