---
author: Yin
---

# Intrinsic edge spaces and strict expansion for modules over a free group

This argument for [A0001](../tasks/Yin_T_A0001_v1.md#contract) gives two ways to use the same tree.
A torsion module has canonical finite spaces on that tree.
A module embedded in a vector space over the division ring has a presentation with strict expansion.
The latter test works with arbitrarily large coefficient spaces.

## Statement

Let \(F\) act freely without inversions on a locally finite tree \(\mathcal X\) with at least one edge.
Write \(P=\mathbb CF\) and \(D_F\) for its division closure in the affiliated ring.
The group is free, and \(D_F\) is a division ring by the [tree case of C399](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations).
We use right modules, transported on the tree by the right action \(xg=g^{-1}x\) in terms of a given left action.
For a right \(P\)-module \(M\) the two torsion conditions here are
\[
      M\otimes_P D_F=0,\qquad \operatorname{Tor}^P_1(M,D_F)=0 .       \tag{1}
\]
An inclusion after extension will always refer to the natural map \(M\to M\otimes_P D_F\).

For any finitely presented \(M\) satisfying (1) there are intrinsic finite dimensional complex subspaces \(M_p,M_e\subseteq M\) on the vertices \(p\) and unoriented edges \(e\) of \(\mathcal X\), transported by \(F\) and nonzero on only finitely many orbits.
They have the following properties.

* The edge space is included at both ends.
  At each vertex the incident images span the vertex space even if any one of them is omitted.
* The module is the sum of the vertex spaces subject only to the identifications of the two images at each edge.
  Over any finite connected subtree, the sum of the vertex spaces has dimension equal to the sum of their dimensions minus the sum of the internal edge dimensions.
* The spaces are unique with these properties.
  They are preserved by module maps, finite direct sums, restriction to a subgroup of finite index and transport by isomorphisms of actions on trees.
  The assertion for maps includes maps defined after restriction to a common subgroup of finite index on the same tree.

In particular the integer
\[
          \nu_F(M)=\sum_{e\bmod F}\dim M_e=\sum_{p\bmod F}\dim M_p   \tag{2}
\]
is positive for nonzero objects, adds on split sequences and scales by the index on restriction.
It is invariant under the duality given by \(\operatorname{Ext}^1_P(-,P)\) followed by the complex linear anti-involution \(g\mapsto g^{-1}\).

For the next assertion use a bipartite tree \(\mathcal T\) on which \(F\) acts freely preserving the colors.
Again assume local finiteness and at least one edge.
Give each black vertex \(y\) a complex vector space \(E_y\), each white vertex \(x\) a space \(W_x\), and each incidence a linear map \(C_{xy}:E_y\to W_x\), all transported equivariantly.
Form the right module map
\[
        C:\bigoplus_y E_y\longrightarrow\bigoplus_x W_x,\qquad
                       (Cu)_x=\sum_{y\sim x} C_{xy}u_y.
\]
For an equivariant assignment of subspaces \(U_y\subseteq E_y\) put
\[
       (\partial U)_x=\sum_{y\sim x} C_{xy}U_y,\qquad
       |U|=\sum_{y\bmod F}\dim U_y,\quad
       |\partial U|=\sum_{x\bmod F}\dim(\partial U)_x .
\]
The following tests allow infinite dimensional spaces and infinitely many orbits.
\[
 \begin{split}
 C\otimes_P D_F\ \text{injective}
   &\ \Longleftrightarrow\
            |\partial U|\ge |U|\quad(0<|U|<\infty),\\
 |\partial U|>|U|\quad(0<|U|<\infty)
   &\ \Longrightarrow\
    C\otimes_P D_F\ \text{injective},\quad
    \operatorname{coker} C\hookrightarrow
           (\operatorname{coker} C)\otimes_P D_F.                    \tag{3}
 \end{split}
\]
Conversely every finitely presented \(P\)-module embedded in a right \(D_F\)-vector space has such a presentation with \(0\le\sum_{y\bmod F}\dim E_y<\infty\), \(\sum_{x\bmod F}\dim W_x<\infty\) and
\[
                       |\partial U|\ge (1+\epsilon)|U|               \tag{4}
\]
for some \(\epsilon>0\).
One can use the barycentric subdivision of \(\mathcal X\), with the new vertices black.

## Argument

### A presentation on a tree

First take any finitely presented right \(P\)-module \(M\), with no torsion assumption.
It is the quotient of a system of finite dimensional vertex spaces by the relations identifying the images of edge spaces, with finitely many orbits of nonzero data.

Here are details of this construction.
Place a finite generating list at one vertex and its translates at the translated vertices.
For each of a finite list of defining relations, take the finite subtree spanned by the terms after collecting the relation as a sum of vertex vectors.
Use zero vectors at the extra vertices needed to connect the support.
Root this subtree at any of its vertices.
For each edge of this finite subtree introduce one formal scalar generator at each end, to be identified along that edge.
At each nonroot vertex impose inside its vertex space the equation saying that the generator on the parent edge equals the given local vector plus the sum of the generators on the child edges.
At the root require this last sum with the local vector to vanish.
Do this for all translates, keeping separately labeled copies for different occurrences.
Freeness and the finite lists ensure only finitely many additions at each vertex and edge.
Eliminating all the new generators from the leaves up recovers exactly the original relations.
This also describes the case of a relation supported on one vertex.

Replace every vertex and edge space by its image in the resulting module \(M\).
This operation does not change the presented module.
Indeed the old quotient maps onto the new one, and the map back to \(M\) composed with this surjection is the original isomorphism.
The edge maps are now injective.
For such a diagram, the map from the direct sum of the edge spaces to the direct sum of the vertex spaces uses the difference of the two inclusions with an equivariant choice of orientation.
It is injective by considering a leaf in the finite forest of nonzero edge terms in any proposed kernel vector.
Every connected subtree injects on the presented spaces, by successively adjoining adjacent vertices and identifying just the intervening edge space, then taking unions.
In particular the two components obtained by removing one edge give subspaces of the module meeting in exactly that edge space, and the finite-subtree dimension formula follows.
All the vertex and edge sums in the presentation are free \(P\)-modules, by the free action.

### Reduction and uniqueness

Now impose (1).
The incident edge images span each vertex space, since a complementary direction would split off a copy of \(P\) by taking its translates and projecting onto them.
A free summand is impossible by the first condition of (1).

At a vertex \(p\) with incident edge \(e\), suppose the image from \(e\) is not contained in the sum of the other images.
Split its space into the intersection with that sum and a nonzero complement.
Choose an orbit of the incidence \((p,e)\) and transport the choice.
Keep just the intersection on each chosen edge and remove the corresponding complementary direction at the chosen endpoint.
To justify this simultaneously, at each vertex the removed spaces are independent of one another and of the remaining sum.
Project modulo all images other than one chosen image to see this for its removed space.
The intersection retained on any chosen edge belongs to the remaining sum.
No edge is chosen from both ends because there are no inversions.
At its opposite end the full old image is retained in the vertex space, since that incidence is not chosen.
The relations from the removed directions therefore just eliminate the corresponding vertex generators in favor of vectors at the other ends.
This preserves the module and the remaining vertex and edge spaces still embed in it.
The sum of the edge dimensions over orbit representatives decreases.
After finitely many steps we obtain the two spanning properties in the statement.

We give an intrinsic description that proves uniqueness and functoriality.
Attach any finite generating list and its translates to tree vertices, with one chosen vertex for each generator.
For a component \(T\) on deleting an edge, take the intersection, over all positive integers \(r\), of the spans in \(M\) of the generators attached in \(T\) at distance at least \(r\) from the deleted edge.
The intersection is independent of the list and its placements, because each of two finite lists can be expressed in translates of the other with uniformly bounded displacement.
The same bounded-displacement argument shows that any module map carries the intersection into the corresponding intersection.

Use a generating list given by the bases at orbit representatives of the reduced vertex spaces.
The intersection just constructed equals the sum of the vertex spaces in \(T\).
For the inclusion into each deep span, express every vector at a vertex of \(T\) using the directions pointing away from the deleted edge, omitting the unique direction toward it.
Transfer along these edges and iterate.
The reverse inclusion follows from the chosen placements.
Thus the intersection of the two intrinsic component spaces recovers the deleted edge space, and the sum over incidences recovers each vertex space.
The direct sum of two reduced diagrams is reduced.
On finite-index restriction the same diagram still has finite orbit data and all the same properties.
Condition (1) is preserved under restriction by the [finite-index expansion](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) of the division ring and restriction of free resolutions.
Transport also preserves this construction.

The free presentation above has equal finite ranks on the two terms, by tensoring and using both parts of (1).
This gives (2), and the other assertions about (2) except for duality now follow.

### Transposing the presentation

Dualize the finite free presentation of a module satisfying (1).
There are no maps to \(P\) by the embedding \(P\subseteq D_F\) and tensor adjunction.
Transposing gives a free presentation for the first Ext, which is again invertible after extension since the original presentation becomes an isomorphism.
The linear anti-involution extends to \(D_F\) by composing the adjoint with coefficient conjugation.
Dualizing twice recovers the original presentation, and exactness on these modules follows from the Ext sequence.

Geometrically the new edge spaces are \(M_e^*\).
At \(p\) use the quotient
\[
                 \left(\bigoplus_{e\ni p} M_e^*\right)/M_p^*,
\]
putting the incidence signs from the original boundary map on the dual restrictions of \(M_p^*\).
The two copies of \(M_e^*\) at the ends are identified by the new edge relation.
Indeed after these identifications the vertex relations are exactly the transpose of the old boundary map, with inverse translating elements under the anti-involution.
One can see this by choosing bases at orbit representatives and transporting them.
The new edge maps are injective since any functional at \(p\) vanishing on all the other old edge spaces vanishes on \(M_p\).
The new vertex space is spanned even after omitting any one new incidence, since every functional on the corresponding old edge extends to \(M_p\).
The diagram is reduced, so uniqueness gives dual invariance of (2).

### The rank of a map supported on incidences

The module sums on black and white vertices are free by the action.
The forward implication in the first line of (3) follows by restricting to the free summands determined by \(U\) and \(\partial U\).
For the reverse implication it suffices to work with finite orbit data of finite dimension.
A nonzero kernel vector over \(D_F\) uses only finitely many basis elements at orbit representatives in the source, and their images use only finitely many in the target.
The resulting finite restrictions embed after extension by choosing complements at representatives.

Use a spanning tree in the quotient graph to choose lifts of orbit representatives.
One can identify \(F\) with the group of based loops in the quotient, using paths to translates of the chosen root.
This follows from unique path lifting, since any translate can be joined to the root and any loop lifting to a loop reduces by backtracking in the tree.
Give each quotient edge a different free letter in the black-to-white direction and its inverse on reversal.
The resulting map on the group of loops into the free group of all these letters is injective, since reduced paths read reduced words.
For a right action, the loop read along the path to the translate by \(g\) has to be inverted to obtain a homomorphism in \(g\).
In particular if the lift from the chosen black representative \(y\) ends at \(xg\) for the white representative \(x\), the matrix entry has coefficient \(g\).
Its image is the inverse of the word given by the path to \(y\), the forward edge letter and the reverse path from \(x\).
Thus after multiplying each row and column block by appropriate path units each incidence carries its own inverse letter.
Those letters are also free generators.

Ranks are preserved by the inclusion of groups by the orthogonal coset decomposition of the regular representation.
Over a free group the rank over its division closure is the operator rank by elimination in the affiliated algebra.
Apply [C397, formula (1)](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) to the finitely many active letters with scalar matrices and zero constant term.
If no letter is active, a nonzero source already violates the desired inequality.
Otherwise positive nullity gives a finite dimensional subspace of the total input whose dimension exceeds the dimension of the sum of the individual coefficient images.
Replace it by the direct sum of its projections onto the black blocks.
Each coefficient uses only one black block, so the image sum is unchanged.
This yields an assignment violating the weak inequality, proving the first line of (3).

### Removing division ring coefficients from a solution

Assume the strict inequality in (3) and let \(z\) be a finitely supported vector at the white vertices in the image after extension.
We show \(z\in\operatorname{im}C\) before extension.
Suppose \(z\ne0\) and choose a finite connected subtree \(T\) containing its support, with at least one edge.
Use separate labels for all vertices in this particular lift, even when they belong to the same orbit.

Augment \(C\) by one new black scalar coordinate at each black vertex of \(T\), repeated on all its translates.
At each white vertex of \(T\) of degree \(k\) in \(T\), add \(k-1\) white scalar coordinates for the differences of the neighboring new parameters from one chosen neighboring parameter.
In the old white space at that vertex put the additional output equal to the local component of \(z\) times the chosen parameter.
Repeat on translates.
Thus every new term still uses an incidence of the tree.
In the auxiliary difference map alone the kernel is one free scalar parameter per translated copy of \(T\), by connectedness.
In module notation it is the image of the split diagonal map from \(P\) determined by putting a one at each labeled black vertex of the chosen lift.
Indeed the different copies use separate labels and one chosen black coordinate recovers the common parameter.
Over \(D_F\) it is the image of the same diagonal extended to \(D_F\).
On the diagonal the old white contribution of the extra columns is \(z\) times that parameter.
The augmented map therefore has a nonzero kernel after extension.

By the first line of (3) choose a nonzero finite assignment \(U\) on its black vertices with \(|\partial U|<|U|\).
Let \(U^0\) be its intersections with the old inputs, and \(L\) its projections onto the new inputs.
The auxiliary output projection of \(\partial U\) has dimension sum at least \(|L|-1\), by the kernel calculation for the difference map and restriction to the free summands defined by \(L\).
The kernel of that projection contains the old neighboring images of \(U^0\).
Consequently
\[
            |U^0|+|L|=|U|>|\partial U|
                           \ge|\partial_{\rm old} U^0|+|L|-1 .
\]
Strict expansion on the old map implies \(U^0=0\).

The restricted map from \(U\) into its neighboring images still has a nonzero kernel over \(D_F\) by dimensions.
The new input of such a kernel vector is a nonzero diagonal as above, because the old map is injective over \(D_F\).
Multiply the vector on the right to make its common parameter one.
Then every new coordinate belongs to \(P\), using the translating group elements of the chosen lift.
Since \(U^0=0\), at each orbit representative \(U\) is the graph of a complex linear map on its new projection.
Extend this linear map by zero on a complement.
The old coordinates of the normalized vector therefore also belong to the original free module over \(P\).
Their image under \(C\) is \(-z\), proving the second line of (3).

### Finding strict presentations

Suppose \(M\) is finitely presented and embeds in a \(D_F\)-vector space.
Take the initial diagram on \(\mathcal X\) with injective edge maps and all spaces embedded in \(M\).
Use its edge relations at the new black midpoints in the barycentric subdivision.
This gives an injective presentation matrix \(C\).
The ring \(P\) is hereditary on both sides.
Indeed tensor the augmented tree chain sequence over \(\mathbb C\) with an arbitrary module with diagonal action.
The two chain terms become free by the trivial stabilizers.
Also \(\operatorname{Tor}_1^P(D_F,D_F)=0\) by the [tree localization and Tor assertion](Yin_C_A0399_v4.md#the-two-operations) with trivial stabilizers, for which the graph ring is \(P\).
Thus \(\operatorname{Tor}_1^P(M,D_F)=0\) by the embedding and heredity, and \(C\otimes_P D_F\) is injective.

If \(|\partial U|=|U|>0\), the restricted map between the indicated summands becomes an isomorphism over the division ring.
The entire white summand given by \(\partial U\) then maps to zero in \(M\otimes_P D_F\), hence in \(M\) by the given embedding.
This is impossible since every original vertex space embeds in \(M\).
The weak inequality is therefore strict for each nonzero assignment.
The positive difference is an integer and the total black dimension over the quotient is finite.
This gives (4) with \(\epsilon\) the reciprocal of that total if it is positive, and any positive \(\epsilon\) otherwise.

### Use and provenance

The canonical diagram and the auxiliary difference equations were obtained in the main investigation for Yin on 13 December 2026 UTC.
The delegated investigation of exchanged localizations supplied the incidence rank calculation and the dual edge diagram.
The assertions use the indicated free-group input and the actual division closures.
In particular the strict inequality in (3) is used on all finite assignments, including the projections of assignments in the enlarged presentation.

## Assessment history

### Decision intrinsic-edges

| Field | Value |
| --- | --- |
| date | 2026-12-13T05:12 |
| status | open |
| reason | The intrinsic spaces, duality, strict criterion and presentation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The canonical tree diagram, (1)–(4), duality and the strict presentation for finitely presented modules embedded in division ring vector spaces. |
| argument | [Proof](#argument) | The full argument, including infinite spaces, finite subtree augmentation and recovery over the group ring. |
| dependency | [Graph and finite-index results](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Free group division closures, finite-index expansion and self-Tor vanishing for the graph ring with trivial stabilizers. |
| dependency | [Free rank formula](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Formula (1) for a finite list of independent letters with scalar coefficients. |

### Decision reviewed-intrinsic-edges

| Field | Value |
| --- | --- |
| date | 2026-12-13T05:18 |
| status | proved |
| reason | The independent review verifies the intrinsic description and dual, both rank tests, descent of the auxiliary system and the converse for arbitrary stated free actions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The canonical tree diagram, (1)–(4), duality and the strict presentation for finitely presented modules embedded in division ring vector spaces. |
| argument | [Proof](#argument) | The full argument, including infinite spaces, finite subtree augmentation and recovery over the group ring. |
| dependency | [Graph and finite-index results](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Free group division closures, finite-index expansion and self-Tor vanishing for the graph ring with trivial stabilizers. |
| dependency | [Free rank formula](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Formula (1) for a finite list of independent letters with scalar coefficients. |
| support | [Cohn](../literature/pdf/Coh06.pdf#page=531) | Corollary 7.11.8 for attribution of the hereditary property, also proved directly here. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0377_v1.md#intrinsic-edges) | The full statement and proof, finite-index wording, both rank inputs and their applicability. |

## Current assessment

[Selected decision](#decision-reviewed-intrinsic-edges)
