---
author: Yin
---

# Tree presentations over the division rings of the stabilizers

This is an unfinished argument for Yin on 13 December 2026 UTC, without independent review.
The statements below are targets.
In particular the strict expansion and duality assertions and the changes of rings in the last sections have not been established here.
The [two-tree theorem](../claims/Yin_C_A0439_v1.md#statement) with trivial stabilizers of vertex pairs and the [projective lifting theorem](../claims/Yin_C_A0440_v1.md#statement) with a commensurated free subgroup keep their own scopes.

The [free action calculation](../claims/Yin_C_A0435_v1.md#statement) used complex dimensions at the vertices and a rank formula with independent free generators.
For an action with stabilizers one can use the actual division rings at the vertices.
The proposed rank test would use a decomposition of submodules according to the radius of their support.
This is useful for [A0001](../tasks/Yin_T_A0001_v1.md#contract) when two conjugates of a free vertex group meet nontrivially.

## Proposed statement

Let a free group \(F\) act without inversions on a locally finite tree \(T\) with at least one edge.
Use \(F_p,F_e\) for vertex and edge stabilizers and \(D_U\) for the actual division closure of \(\mathbb CU\) in the affiliated algebra of \(U\le F\).
Write \(D_p=D_{F_p}\), \(D_e=D_{F_e}\).
Let
\[
                 P_F=\langle\mathbb CF,D_p:p\in T\rangle_{\rm ring}
                                    \subseteq D_F .
\]
For a subgroup \(J\le F\) acting on this tree define \(P_J\) by its own stabilizers.
These rings are hereditary.
The extension \(P_F\to D_F\) is a universal localization at the square matrices invertible in \(D_F\), and rank over \(D_F\) equals inner rank over \(P_F\).
Here inner rank is the smallest width in a matrix factorization.

For a right \(P_F\)-module \(M\) consider
\[
         M\otimes_{P_F} D_F=0,\qquad
                   \operatorname{Tor}^{P_F}_1(M,D_F)=0.              \tag{1}
\]
The finitely presented members form a length category \(\mathcal E(F,T)\).
Finite-index restriction and induction preserve the two conditions and finite presentation, preserve semisimplicity in these categories and commute with the duality specified below.

Each \(M\in\mathcal E(F,T)\) has unique subspaces \(M_p,M_e\subseteq M\) with the following properties.

1. They are right vector spaces of finite dimension over \(D_p,D_e\), respectively, transported by \(F\) and supported on finitely many orbits.
   The right translation convention sends the space at \(p\) to that at \(g^{-1}p\) on multiplying by \(g\).
2. Each edge space is included at both ends, and the incident spaces at a vertex span it by addition, even omitting any one of them.
3. As an additive group the module is the direct sum of the vertex spaces modulo the differences of the two inclusions from each edge.

The construction is preserved by module maps, finite direct sums, finite-index restriction and transport of the action.
The size
\[
        \nu_F(M)=\sum_{p\bmod F}\dim_{D_p} M_p
                       =\sum_{e\bmod F}\dim_{D_e} M_e               \tag{2}
\]
is positive on nonzero objects and additive on split sequences.
It is multiplied by the index on restriction.
It is preserved by the duality \(M^\vee=\operatorname{Ext}^1_{P_F}(M,P_F)\), using the linear anti-involution extending \(g\mapsto g^{-1}\) to return to right modules.

Here is the rank test.
Suppose \(T\) is bipartite and \(F\) preserves its colors.
Use equivariant assignments of right \(D_y\)-spaces \(E_y\) at black vertices and right \(D_x\)-spaces \(W_x\) at white vertices.
Equivariance uses a right action of \(F\) transporting the spaces with their scalars by conjugation, restricting at a vertex to the given right action of its stabilizer.
Consider a map supported on incidences,
\[
        C:\bigoplus_y E_y\longrightarrow\bigoplus_x W_x,\qquad
                  (Cu)_x=\sum_{y\sim x} C_{xy}u_y .
\]
Assume equivariance and right \(D_{xy}\)-linearity of each component, with \(D_{xy}=D_{F_x\cap F_y}\).
The sums are right \(P_F\)-modules and the map is \(P_F\)-linear.
For an equivariant assignment of right \(D_y\)-subspaces \(U_y\subseteq E_y\), put
\[
   (\partial U)_x=\sum_{y\sim x} C_{xy}U_y,\qquad
   |U|=\sum_{y\bmod F}\dim_{D_y} U_y,\qquad
   |\partial U|=\sum_{x\bmod F}\dim_{D_x}(\partial U)_x.
\]
In particular the displayed sum of neighboring images is a \(D_x\)-space.
The tests below allow infinite dimensional spaces and infinitely many orbits.
\[
 \begin{split}
 C\otimes_{P_F}D_F\ \text{injective}
     &\quad\Longleftrightarrow\quad
                 |\partial U|\ge |U|\quad(0<|U|<\infty),\\
 |\partial U|>|U|\quad(0<|U|<\infty)
     &\quad\Longrightarrow\quad C\otimes_{P_F}D_F\ \text{injective},
        \quad\operatorname{coker}C\hookrightarrow
                         (\operatorname{coker}C)\otimes_{P_F}D_F .
 \end{split}                                                         \tag{3}
\]
For any \(T\) as at the start, every finitely presented \(P_F\)-module embedded in a right \(D_F\)-vector space has such an injective presentation on the barycentric subdivision with the midpoints black.
The data have finite total dimensions over the orbit representatives, and there is one \(\epsilon>0\) with
\[
                         |\partial U|\ge(1+\epsilon)|U|             \tag{4}
\]
for every assignment in that presentation.

## Partial argument

### Coefficients and finite-index functors

All the stabilizers are commensurable, by local finiteness and the edge convention.
By [C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) their actual closures are division rings and the support and agreement conditions hold for this graph of free groups.
The [tree presentation](../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) identifies the group, so the [graph ring theorem](../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) applies.
It gives the stated universal localization, rank equality and zero positive self-Tor.
The split tree resolution over the vertex and edge division rings gives heredity as in [C407](../claims/Yin_C_A0407_v1.md#the-graph-ring-before-adjoining-the-other-denominators).
Subdivision does not change \(P_F\), since midpoint stabilizers are contained in old vertex groups.
As in [C440, (3)](../claims/Yin_C_A0440_v1.md#one-tree-and-its-stabilizers) we have
\[
       P_F=\bigoplus_{F_p g} D_p g=\bigoplus_{g F_p}gD_p              \tag{5}
\]
by multiplication, and the same with an edge or any subgroup commensurable with a stabilizer in place of \(F_p\).
The inclusion \(\mathbb CF\to P_F\) is a ring epimorphism.
Indeed agreement on the group ring implies agreement on each \(D_p\) since that division ring is generated by the subgroup algebra and successive inversions.
Thus a group-ring map between \(P_F\)-modules is \(P_F\)-linear.
One can also check this directly by intertwining the successive inversions.
The same facts hold with any subgroup \(J\) acting on \(T\), since its stabilizers are the intersections with \(J\).

For \(J\) of finite index the left and right coset expansions
\[
   P_F=\bigoplus_{gJ} g P_J=\bigoplus_{Jg}P_J g,\qquad
   D_F=\bigoplus_{gJ} g D_J=\bigoplus_{Jg}D_J g                      \tag{6}
\]
follow from (5) and finite-index expansion.
Indeed use \(J\cap F_p\) in (5) and group the summands by the indicated cosets.
There is no normality assumption.
The projection \(\pi_J:P_F\to P_J\) onto the identity coset is the same in both decompositions.
Both agree with the restriction of the projection for \(D_F\) by the direct sums there.
This projection is \(P_J\)-bilinear, commutes with the anti-involution and composes along towers, by the coset decompositions.
The anti-involution exists by composing adjoint and coefficient conjugation.

Use (6) to compute (1) after restriction by restricting a free resolution, since \(P_F\otimes_{P_J}D_J=D_F\).
This proves preservation and reflection.
Induction preserves (1) by freeness of \(D_F\) over \(D_J\).
The proof in [C436](../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) of closure under kernels, images, cokernels and extensions, and of the finite presentation of submodules with zero tensor inside finitely presented modules, applies to the present hereditary rings.
Thus Schofield's [Theorem 2.4, arXiv v1, p. 4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4) gives finite length.
Indeed the finitely presented objects satisfying (1) form a full exact abelian extension-closed category as required on p. 2, and nonzero members have projective dimension one since a nonzero projective embeds as a summand of a free module and survives scalar extension.

For a normal subgroup \(J\) of finite index, (6) is a crossed product on \(F/J\).
A finite presentation descends from \(P_J\) by adjoining the actions of the finitely many coset representatives on the given generators, since every element is a sum on the cosets.
The sum of the translates of a simple subobject on restriction of a simple is the whole module, and averaging any splitting on restriction descends it.
The normal core therefore gives semisimplicity under arbitrary finite-index restriction and induction, just as in C436.
The same averaging argument for a nonnormal subgroup uses a right coset sum for right modules, since translating a restricted splitting conjugates its equivariance and permutes the summands in the average.
For clarity, the operations in (1) without finite presentation also respect arbitrary direct sums.
Inside such a sum of simple objects, subobjects satisfying (1) are split sums of simples, by intersection with the finite partial sums and the finite presentation observation just recalled.

Duality at finite presentation is exact and involutive by transposing finite projective resolutions of length one invertible over \(D_F\).
There are no maps to \(P_F\) by tensor adjunction with \(D_F\).
For (6), the two identities
\[
           q=\sum_{gJ}g\pi_J(g^{-1}q)
                   =\sum_{gJ}\pi_J(qg)g^{-1}
\]
identify restricted duals by projecting the values of functionals, first on finite free modules and then on summands.
Duals of finite projectives commute with induction by the finite free calculation.
Passing to resolutions proves the two asserted compatibilities.
These identities apply in particular to the finite-index division extensions \(D_e\subseteq D_p\).

### The module structure on the tree

For a transported family \(S_p\) of vertex spaces, the sum on the orbit of \(p\) is exactly \(S_p\otimes_{D_p}P_F\) as a right \(\mathbb CF\)-module by (5).
The same holds with edges, or for any one color.
It gives a free right \(P_F\)-module, and the structure is forced by the ring epimorphism.
This proves the module assertions for the incidence maps.
Subassignments of vector spaces split in the sum by taking complements over the respective division rings and transporting them.

We will repeatedly use a consequence of local finiteness.
Inside a \(P_F\)-module, a sum of subspaces stable under the appropriate division rings at finitely many vertices or edges is stable under the division ring of their common stabilizer, meaning the intersection of the individual stabilizers.
If the sum is invariant under \(F_p\) and that intersection has finite index in \(F_p\) after intersecting with \(F_p\), it is stable under \(D_p\) by expansion on cosets of this intersection in \(F_p\).
This applies to a finite ball about \(p\) and to the sum of all neighboring images at \(p\).
For the sum from all incidences other than a specified edge \(e\) at \(p\), it gives stability under \(D_e\).
In particular all the dimensions used in (3) are defined, and a finite source assignment gives a finite boundary since extension or restriction over a finite-index incidence changes finite dimension by at most a finite factor.

Conversely, prescribing the image of a basis element of a vertex space in the sum of the spaces at its neighbors gives an incidence-supported \(P_F\)-linear map on the induced copy of \(P_F\).
Indeed extension of the prescription over \(D_p\) still has support in those neighbors by the preceding observation, and transport gives the map at every translate.
Each incidence component is linear over the edge division ring, since that ring preserves the individual spaces at the two ends and the complementary neighboring sum.
To check the last assertion apply the preceding observation to the other incidences, with the subspace at the other end of each such incidence restricted to its edge ring.


## Remaining arguments on one tree

### Finite presentations and the dual diagram

The intended extension of [the reduction for a free action](../claims/Yin_C_A0435_v1.md#reduction-and-uniqueness) uses the following prescriptions.
A finite presentation over \(P_F\) uses only finitely many elements of its coset sums in (5).
Split the words into paths on the tree with an auxiliary variable at each occurrence and with copies at the successive endpoints.
Place one free generator at a chosen lift for each such occurrence and transport it equivariantly.
At a vertex use relations over \(D_p\), and on each traversed edge identify the endpoint variables over \(D_e\).
The resulting images in the presented module are the proposed vertex and edge spaces.
The necessary verification is that replacing all the presented spaces by these images preserves the colimit and a length-one resolution with induced terms.

If an incidence at \(p\) has image not contained in the sum of the others, split off the complement of the intersection over \(D_e\).
Remove it from the edge and the near endpoint, keeping its image at the other endpoint.
The simultaneous removals in a stabilizer orbit should be independent modulo the retained summands, since each chosen complement meets the sum of all the others trivially.
There are no inversions, so this procedure does not designate both ends of a given edge as the near endpoint in one orbit of incidences.
One needs to check that these simultaneous operations preserve the quotient, decrease the total orbit dimension and leave the new vertex space stable under \(D_p\).
For uniqueness the intended argument compares spans in the deep components cut off by an edge, formed from any finite list of \(P_F\)-generators.
Changing a generator introduces a finite collection of translates and coefficients from stabilizers.
Stability of ball sums under the central vertex division ring is relevant to obtaining a uniform comparison after shrinking the chosen components.

The proposed dual has at the edge the \(D_e\)-dual of \(M_e\).
At \(p\) its candidate space is the quotient of the sum of those edge duals by the image of the \(D_p\)-dual of \(M_p\).
Restriction to an edge uses the incidence sign and the coefficient projection \(D_p\to D_e\) from (6).
Restricting to the common stabilizer of the finite star and composing the coefficient projections should reduce the injectivity and omission checks to ordinary duality over one division ring.
A transposed resolution still has to identify this reduced diagram with the actual Ext module.
If the resolution and uniqueness hold, (2) should follow by extending it to \(D_F\), and the scaling in (2) by counting the split orbits with the dimension change at each stabilizer.

### The rank and strict inequalities

For the forward inequality in (3) one can restrict the input to an induced submodule with fibers \(U_y\).
For a proposed converse at finite input and output dimension, failure of injectivity over \(D_F\) gives a factorization through a width \(r<|E|\) by the inner rank formula.
Use the submodule \(L\) of the output generated by the \(r\) columns of the left factor.
The [decomposition by radius](../claims/Yin_C_A0437_v1.md#decomposition-by-support-on-the-second-tree) suggests extracting a free summand for each radius-zero fiber \(L_x\), followed by complements in the radius-one pieces at \(y\) modulo the sums of \(L_x\) at its neighbors.
Then the inverse image \(E'_y=C_y^{-1}(\bigoplus_{x\sim y}L_x)\) would satisfy
\[
                  |E/E'|+\sum_{x\bmod F}\dim_{D_x}L_x
                              \le r<|E|.
\]
This would give a shrinking assignment since the boundary of \(E'\) lies in the radius-zero pieces.
The splitting and induction through larger balls still need verification with division rings of different centers at the different vertices.
Finite support and equivariant complements should suffice to pass to infinite dimensions.

For the strict case compare [removal of denominators in C435](../claims/Yin_C_A0435_v1.md#removing-division-ring-coefficients-from-a-solution).
One would append a finite subtree supporting a proposed right hand side, with auxiliary variables at the black vertices and differences at the white vertices, placed in free copies of \(P_F\) at the chosen lifts.
The parameter at a root is to be normalized to one.
The aim is to show that a shrinking enlarged assignment has zero intersection with the old inputs by strict expansion, and then to read the old coordinates as the graph of maps over the respective \(D_y\).
A new issue is that multiplying a variable by its stabilizer coefficients also moves the adjacent positions.
The unit-coordinate solution along the tree and the comparison with the original presentation must be checked with these extra coordinates.
The reverse construction for an embedded module would use [the barycentric presentation](../claims/Yin_C_A0435_v1.md#finding-strict-presentations).

## The intended application to two classes

Let \(K\trianglelefteq G\) have finite index with \(G\) torsion-free.
Suppose \(K\) acts without inversions on a tree with commensurable free vertex groups and the orbit of their commensurability class under \(G\) has size two.
Use the original and a conjugate action of \(K\), on \(\mathcal X,\mathcal Y\), with representative vertex stabilizers \(H,V\) respectively.
The problem left by C439 is \(L=H\cap V\ne1\).
Then \(L\) is commensurated by \(G\) because conjugation permutes the two classes.
In a finitely generated reduction the invariant subtree spanned by the orbit of a vertex has finitely many edge orbits, by taking paths for a finite generating set.
At a fixed vertex each incident edge orbit under its stabilizer is finite by commensurability.
One must retain both conjugate actions in the reduction.
If the two classes coincide after restriction, [C440](../claims/Yin_C_A0440_v1.md#statement) is the relevant one-class result.

Write \(R=\langle\mathbb CK,D_L\rangle\), \(\Gamma=\langle\mathbb CG,D_L\rangle\), \(A=\langle\mathbb CK,D_H\rangle\), \(B=\langle\mathbb CK,D_V\rangle\), \(D=D_K\).
For a stabilizer \(U\) of one tree let \(P_U\) be the ring generated by \(\mathbb CU\) and \(D_{U\cap L}\).
The action of \(U\) on the other tree has stabilizers commensurable with \(L\).
The aim is to use these rings in place of \(\mathbb CU\) in the two-tree argument.

### Multiplication of the two systems of coefficients

One needs the left and right module identifications \(R\simeq\mathbb CK\otimes_{\mathbb CU}P_U\) and its opposite-side version by multiplication.
They should follow by grouping the cosets of \(U\cap L\).
The ring epimorphism \(\mathbb CK\to R\) is useful for retaining linearity of the tree resolution.
The description \(A\simeq R\otimes_{P_H}D_H\) and its version for \(B\) would compute the corresponding tensor products and Tor by restriction.
For the opposite restrictions of induced modules one expects a direct sum over double cosets induced over division rings \(D_T\), \(T=H\cap kVk^{-1}\).
In particular the intended multiplication map is
\[
     A\otimes_R B
        \simeq\bigoplus_{HkV}D_H\otimes_{D_T} kD_V
                              \ \longrightarrow\ D .
\]
One approach to injectivity is to first clear unbounded coefficients by common affiliated units on the two sides.
In one summand take right \(D_T\)-independent bounded columns \(a_i\) in \(D_H\) and bounded coefficients \(b_i\) in \(D_V\).
The aim is to show the matrix \((\mathbb E_T(a_i^*a_j))_{ij}\) has full support by the already available inclusion \(D_H\otimes_{D_T}U_T\to U_H\) for subgroups of a free group.
A kernel column over \(U_T\) would give a relation by clearing a common right multiplier and using faithfulness.
The expectation to \(V\) of the square of the norm of the sum then uses the conjugate of this matrix compressed by \(b\).
Different double cosets have orthogonal Fourier supports.
The module identifications, permissible common multipliers and independence after clearing have to be established together.

### Expansion over the other tree

For the relative form of [C437](../claims/Yin_C_A0437_v1.md#maximizing-an-intersection-function), use \(\mathcal E(V_z,\mathcal X)\) over the stabilizer \(V_z\) in the second tree.
In the comparison at \(J\le V_z\) of finite index, the tentative intersection function counts dimensions over \(D_{H_b\cap J}\) of the intersections of the finite assignments at \(b,z\) with the proposed subobject, summed over \(J\)-orbits of \(b\) in an orbit of the first tree.
Here \(H_b\) denotes the stabilizer of \(b\) in \(K\).
The expected scaling by \([V_z:J]\) on restriction must incorporate both orbit splitting and scalar restriction, as for \(\nu_J\) in (2).
It is needed for the comparison across an edge, the reversed incidence, and the bound on generators in the decomposition by support.

For [C438](../claims/Yin_C_A0438_v1.md#decomposition-indexed-by-vertices), the successive layers \(M_i\) of \(B/R\) should come from the corresponding semisimple layers of \(D_V/P_V\).
Given a scalar presentation over \(P_H\) on the second tree, put \(H_y=H\cap V_y\).
For an input \(E_y\) over \(D_{H_y}\) the induced tensor at \(y\) has the form \(E_y\otimes_{D_{H_y}}M_i\).
At an actual vertex \(b\) and \(J\le V_b\) of finite index, the labels in the decomposition should be
\[
                        H_y kJ,\qquad kb=y .
\]
The coefficient space of such a label uses \(E_y\) restricted to \(D_{H_y\cap kJk^{-1}}\) tensored with \(kM_i(J)\) over this last division ring, with the indicated conjugation of the left action.
Using just the labels \(kJ\) would lose the left \(H_y\)-action.
At an incidence \(b,w\) take \(J=V_b\cap V_w\) and pass to \(H_x h kJ\), with \(h\in H\) sending \(kw\) to its white representative \(x\).
The ambiguity in \(h\) is left multiplication by \(H_x\).
The component \(C_{kw,y}\) transported by \(h\) should then act on the first factor, with the identity on the common layer after restriction.
The required proof must handle the zero spaces as well, show the indicated orbit bijections, and verify that the stabilizer-invariant choices in the maximizing argument return to \(D_{H_y}\)-spaces.
Only then would the [layer estimate](../claims/Yin_C_A0438_v1.md#transfer-of-the-expansion-estimate) and the finite generation argument apply.

### What the lifting theorem supplies

For the last passage in [C439](../claims/Yin_C_A0439_v1.md#the-index-divides-the-size), C440 supplies integrality of traces of projectives over \(\Gamma\).
One still needs the two-localization intersection and finite generation statements with this \(R\), the action of the finite extension on the chosen module, and a finite projective resolution that computes its size in \(D\).
The proposed global dimension bound of two over \(R\) uses the tree resolution with the hereditary stabilizer rings \(P_H\).
The finite-index computation for \(\Gamma\) would have to work on actual affiliated idempotents and preserve the factor \([G:K]\).
Without those steps the projective trace result alone gives no denominator-one conclusion when the two classes are exchanged and meet nontrivially.
