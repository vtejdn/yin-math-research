---
author: Yin
---

# Restricting simple torsion modules over free groups to subgroups of infinite index

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for the [finite-extension strategy](../strategies/Yin_S_A0001.md#route) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
To compare denominators from two free subgroups one must restrict their modules to intersections that can have infinite index.
The intrinsic spaces of [C435](Yin_C_A0435_v1.md#statement) permit a choice of an inducing subgroup on which every such restriction embeds in a vector space over the corresponding division ring.
The argument combines these spaces with [Gurvits's exact scaling theorem](../audits/literature/Gur04/Yin_U003.md#exact-statement).

## Statement

Let \(J\) act freely without inversions on a locally finite tree \(X\) with at least one edge.
For \(F\le J\) put \(P_F=\mathbb CF\) and let \(D_F\) be its division closure in \(L^0(\mathcal N(F))\).
These groups are free and the closures are division rings.
Use left modules.
Write \(\mathcal E_F\) for the full category of finitely presented \(P_F\)-modules \(E\) satisfying
\[
           D_F\otimes_{P_F}E=0,\qquad
           \operatorname{Tor}^{P_F}_1(D_F,E)=0 .                      \tag{1}
\]
It is an abelian length category with exact inclusion.
For \(B\le F\) write \(\operatorname{Ind}_B^F W=P_F\otimes_{P_B}W\).

Let \(M\) be simple in \(\mathcal E_J\).
There are a nontrivial finitely generated subgroup \(L\le J\) and a simple \(N\in\mathcal E_L\) such that
\[
                      M\simeq\operatorname{Ind}_L^J N .             \tag{2}
\]
For every \(B\le L\) of infinite index and \(W\in\mathcal E_B\) one has
\[
 \operatorname{Hom}_{P_L}(N,\operatorname{Ind}_B^L W)=
 \operatorname{Hom}_{P_L}(\operatorname{Ind}_B^L W,N)=0 .             \tag{3}
\]
The canonical map
\[
                 N|_B\longrightarrow D_B\otimes_{P_B}N|_B          \tag{4}
\]
is injective for every such \(B\), with no finite generation hypothesis on \(B\).

The subgroup \(L\) in (2) is cyclic precisely when \(M\) is induced from a one-dimensional complex representation of a nontrivial cyclic subgroup of \(J\).
In that case \(N\) itself is one-dimensional.
For noncyclic \(L\), the two Hom groups between \(M\) and the induction of any finite-dimensional representation of any nontrivial cyclic subgroup of \(J\) are zero.

The use of (2) is important.
For example, induction of a character from a cyclic subgroup can give a module with a nonzero eigenvector on restriction to that very subgroup, even when it has infinite index in \(J\).

## Argument

### The free group inputs

By the [graph presentation for a tree action](Yin_C_A0399_v2.md#inputs-and-the-induction), a free action gives a free group with basis indexed by the edges outside a spanning tree of the quotient.
By [C399 v4](Yin_C_A0399_v4.md#the-two-operations) and [C398](Yin_C_A0398_v1.md#conclusions) on a graph of trivial groups, \(D_F\) is a division ring, \(P_F\to D_F\) is a ring epimorphism and all positive self-Tor groups vanish.
Indeed the graph of scalar coefficient rings is \(P_F\) and its universal matrix localization is \(D_F\), with [multiplication on the self-tensor product an isomorphism](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing).
For \(B\le F\) we use the compatible inclusions \(D_B\subseteq D_F\) and the injective multiplication maps
\[
       D_B\otimes_{P_B}P_F\longrightarrow D_F,\qquad
       P_F\otimes_{P_B}D_B\longrightarrow D_F .                    \tag{5}
\]
For example, in the first map the finite list of left coefficients over distinct cosets \(Bg\) can be multiplied on the left by a [common multiplier](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) in \(\mathcal N(B)\) invertible in its affiliated ring so that they all become bounded.
The resulting Fourier supports are disjoint.
Use adjoints for the second map, as in the [coset calculation of C436](Yin_C_A0436_v1.md#the-two-rings-as-modules).
For finite index the maps are bijective by [finite-index expansion](Yin_C_A0399_v4.md#coset-matrices-and-finite-index).

We recall the [length and finiteness argument of C436](Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) in the scope needed here.
Each \(P_F\) is hereditary on both sides by tensoring the augmented tree sequence over \(\mathbb C\) with a module and using the free action.
The modules satisfying (1) are closed under extensions and kernels, images and cokernels of maps between them.
Indeed the image has zero tensor as a quotient and zero first Tor as a submodule, and one then uses the two exact sequences.
Finite presentation is preserved in these operations over a hereditary ring.
For instance one computes a kernel by lifting to finite projective presentations, taking the kernel of the difference from the target relation map and quotienting by the source relation module.
The intermediate kernel is a summand of a finite projective since the image is projective.
Every nonzero member of \(\mathcal E_F\) has projective dimension one because nonzero projectives have nonzero tensor under \(P_F\hookrightarrow D_F\).
Thus the [category condition of Schofield](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [his Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4), on the opposite ring if necessary, give finite length.

Induction is exact and faithful by the coset basis.
It preserves finite presentation and (1) by inducing a projective resolution and extending first to \(D_B\).
For finite index, restriction preserves finite presentation and both preserves and reflects (1) by (5) and restriction of resolutions.
We will also use this finiteness consequence of heredity.
If \(Q\) is a submodule of a finitely presented \(P_F\)-module \(P_F^a/Q_0\) with \(D_F\otimes_{P_F}Q=0\), then \(Q\) is finitely presented.
Indeed its preimage \(Q_1\) in \(P_F^a\) is projective.
Embed it as a summand in a free module.
The finitely generated \(Q_0\) uses only finitely many coordinates there.
Every other coordinate on \(Q_1\) factors through \(Q\) and hence vanishes by tensor adjunction and \(P_F\hookrightarrow D_F\).
Thus \(Q_1\) is a summand of a finite free module and \(Q=Q_1/Q_0\) is finitely presented.

### Scaling a simple presentation

Use [C435](Yin_C_A0435_v1.md#statement) for any such \(F\) and free action on a locally finite tree with at least one edge.
Its right module convention passes to left modules by the complex linear anti-involution taking \(g\) to \(g^{-1}\).
This extends to the affiliated ring by the adjoint followed by complex conjugation in the group basis and preserves \(D_F\).
It transports resolutions and (1) to the opposite conventions.

Call the old vertices white and the edge midpoints black.
A module in \(\mathcal E_F\) has a reduced diagram with black spaces \(V_y\), white spaces \(W_x\) and signed incidence maps \(C_{xy}:V_y\to W_x\) for \(x\sim y\).
At a midpoint these maps are inclusions with opposite signs.
Fix the signs by an equivariant choice of orientations.
The spaces are finite-dimensional with finitely many nonzero orbits.
At a white vertex the images span even after any one is omitted.
The map from the sum of black spaces into the sum of white spaces is injective with the given module as cokernel, and all vertex spaces embed in the cokernel.
These spaces are intrinsic and are preserved by module maps.
We use the [reduction in C435](Yin_C_A0435_v1.md#reduction-and-uniqueness), which only decreases the individual spaces inside the module.
The total dimensions over orbit representatives for the two colors are equal by (1).

Suppose the module is simple and the common dimension is \(n>0\).
For any equivariant family \(U_y\subseteq V_y\) put
\[
      (\partial U)_x=\sum_{y\sim x}C_{xy}U_y,\qquad
      |U|=\sum_{y\bmod F}\dim U_y,\qquad
      |\partial U|=\sum_{x\bmod F}\dim(\partial U)_x .
\]
Then \(|\partial U|>|U|\) if \(0<|U|<n\).
The full differential extends to an isomorphism over \(D_F\), and the chosen subspaces on both colors are summands of the respective free modules by freeness of the action.
Thus \(|\partial U|\ge |U|\).
In case of equality the restricted and quotient differentials both extend to isomorphisms.
They are already injective over \(P_F\) by embedding their free sources after extension.
The sequence of cokernels is therefore exact and all three terms satisfy (1).
The restricted cokernel is nonzero since the two maps from every black space are still injective, so each nonzero vertex space survives by the [finite subtree argument](Yin_C_A0435_v1.md#a-presentation-on-a-tree).
If it surjected onto the original module, reducing that smaller diagram would recover the original spaces by uniqueness.
This is impossible with strictly smaller total black dimension.

Represent each incidence orbit by a separate scalar matrix \(C_e\) from the sum of the black representative spaces to the sum of the white ones, supported on its own two blocks.
Transport to the chosen representatives by the action.
For any subspace of the full black sum, replacing it by the sum of its block projections does not change the span of the images under all \(C_e\).
Thus this span has dimension strictly greater than the input dimension on every proper nonzero subspace, even if the projections fill the full sum.
The full input spans the full output.
For \(n\ge2\) it follows that the positive map
\[
                       T(Z)=\sum_e C_e Z C_e^*
\]
is indecomposable by applying the strict inequality to the range of each nonzero singular positive semidefinite input.
Use [Gurvits, Theorem 4.7 with the checked normalization](../audits/literature/Gur04/Yin_U003.md#exact-statement).
The unique positive definite determinant-one minimizer \(H\) of \(\det T(Z)\) is block diagonal, since conjugation by independent scalar phases on the black blocks leaves \(T(Z)\) unchanged.
The matrix \(T(H)\) is block diagonal and positive definite by the support of the \(C_e\) and the full output.
Hence the scaling \(T(H)^{-1/2}C_eH^{1/2}\) is a change of bases at individual vertices.
For \(n=1\) normalize by the square root of the positive sum of squares.
Transporting the new bases gives
\[
       \sum_{x\sim y} C_{xy}^* C_{xy}=I_{V_y},\qquad
       \sum_{y\sim x} C_{xy} C_{xy}^*=I_{W_x} .                    \tag{6}
\]
Here the notation denotes the new matrices.
Freeness identifies the neighbors at a lift with the incident orbit labels, and the transported action is unitary in these coordinates.

### Intertwining the adjoints

Conversely a reduced equivariant diagram with finite orbit data satisfying (6) presents an object of \(\mathcal E_F\).
The total dimensions agree by taking traces and summing over incidence orbits.
For subspaces as above let \(p_y,q_x\) be the orthogonal projections onto \(U_y,(\partial U)_x\), respectively.
Then \(q_x C_{xy}p_y=C_{xy}p_y\) and
\[
 \begin{aligned}
   |\partial U|-|U|
     &=\sum_{(y,x)\bmod F}
        \big(\operatorname{tr}(q_x C_{xy} C_{xy}^*)
              -\operatorname{tr}(p_y C_{xy}^* C_{xy})\big)\\
     &=\sum_{(y,x)\bmod F}\|q_x C_{xy}(I-p_y)\|_{\rm HS}^2\ge0 ,
 \end{aligned}                                                       \tag{7}
\]
where \(\|\cdot\|_{\rm HS}\) is the Hilbert–Schmidt norm.
The [free action rank test of C435, (3)](Yin_C_A0435_v1.md#statement) gives injectivity over \(D_F\), hence bijectivity by equal dimensions.
This proves (1).

The same calculation holds for any equivariant subdiagram, taking \(q_x\) onto its chosen white spaces, with their total dimension in place of \(|\partial U|\).
For two reduced diagrams satisfying (6), the graph of any module map is a subdiagram of their direct sum by the intrinsic description.
Its black and white dimensions equal those of the source and hence are equal to one another.
Each summand in (7) vanishes, so the orthogonal projections onto the graph satisfy
\[
                        q_x C_{xy}=C_{xy}p_y
\]
for the direct sum incidence maps.
Taking adjoints gives the opposite relation.
A nonzero module map thus yields a nonzero family of maps from the first fibers to the second intertwining both incidences and adjoints.
Indeed take the off-diagonal blocks of the graph projections in that direction.
If they all vanished, all the graph projections would be block diagonal by self-adjointness.
Such a graph must be the graph of zero, and the vertex spaces generate the module.

### Subtrees of the presentation

Apply (6) to \(M\) on \(X\).
For a moment ignore equivariance and call a family of subspaces reducing if it is preserved by the incidences and their adjoints.
A nonzero reducing family is irreducible if its only reducing subfamilies are zero and itself.

There is an orthogonal decomposition into irreducible reducing families.
Inside a nonzero reducing family choose a vertex \(v\) with nonzero fiber.
On this fiber the span of the operators along walks from \(v\) back to \(v\), using incidences and adjoints and allowing the empty walk, is a unital finite-dimensional star algebra.
Choose a minimal nonzero invariant subspace there.
At every vertex take the span of the images of this subspace under walks from \(v\).
This gives a reducing family having the chosen space at \(v\).
Any nonzero reducing subfamily must have nonzero space at \(v\), since a nonzero vector in it pairs nontrivially with some walk image and the adjoint walk takes that vector to a nonzero vector at \(v\).
By minimality and generation the constructed family is irreducible.
Split off such families in orthogonal complements, exhausting each vertex in turn.
This is possible since the tree is countable by local finiteness and each fiber is finite-dimensional.
All sums at a given vertex have only finitely many nonzero terms.

A map intertwining both incidences and adjoints between irreducible families is zero or an isomorphism, since its kernel and image are reducing.
A nonzero map thus forces identical supports, meaning the sets of vertices with nonzero fiber.
For two choices of decomposition the projections of a summand of the first onto summands of the second intertwine the incidences and adjoints.
It follows by taking the inclusions in both directions that the sum of all summands with a given support is independent of the decomposition for these fixed inner products.
Only finitely many supports pass through any vertex.

Each support is connected, since separate connected components would give a reducing decomposition.
It has no leaves.
Each supported midpoint has both endpoints in the support by injectivity.
The omission property holds on a reducing family by projecting the spanning identities for the full diagram, so a supported old vertex has at least two supported neighbors.
Hence the support is an infinite subtree.
The \(J\)-action permutes the supports transitively.
Otherwise the sums over one orbit and the remaining orbits are nonzero equivariant reducing diagrams.
Both are reduced, have finite orbit data and satisfy (6).
They give nonzero objects by (7) and the embedding of their vertex spaces, contradicting simplicity of \(M\) since their cokernels sum directly to \(M\).

Choose one support \(U\) and let \(L=\operatorname{Stab}_J U\).
It acts freely and cocompactly on \(U\).
Indeed each of the finitely many active \(J\)-orbits meets \(U\) in only finitely many \(L\)-orbits.
For \(kv\in U\), \(k\in J\), the supports \(k^{-1}U\) through \(v\) form a finite list, and equal choices differ by an element of \(L\) on the left.
Consequently \(L\) is finitely generated free by the quotient graph, and infinite since \(U\) is infinite.

Take the sum of the families supported on \(U\).
Its diagram on \(U\) is reduced and satisfies (6), with finite \(L\)-orbit data.
Let \(N\) be its cokernel.
It belongs to \(\mathcal E_L\) by (7).
All the irreducible families used for this diagram have support \(U\).
They remain irreducible on \(U\), since any reducing subfamily there extends by zero to one on the original tree.
The full presentation for \(M\) is a direct sum over the translates indexed by \(J/L\), with the original presentation on \(U\) transported by \(J\).
This proves (2).
By exact and faithful induction preserving (1), a proper nonzero subobject of \(N\) would give one of \(M\).
Thus \(N\) is simple.

### Restrictions of the inducing module

Let \(B\le L\) have infinite index.
To prove (3) we can suppose \(W\) simple by finite length, exact induction and the two Hom sequences.
Use the free action of \(B\) on \(U\) and scale its diagram for \(W\) by (6).
The induction to \(L\) gives the orthogonal sum of its translates over the cosets in \(L/B\).
There are finitely many active orbits with finite fibers.
Indeed for each of the finitely many active \(B\)-representatives \(y\) there is at most one element of \(L\) carrying \(y\) to any given vertex by freeness.
The translated diagrams give a reduced diagram satisfying (6), using the same orientations throughout.

The graph projection calculation after (7) turns a nonzero morphism in either direction into a nonzero intertwiner of incidences and adjoints.
It has a nonzero component between irreducible families in the indicated orthogonal decompositions, using the separate translates for the induced diagram.
Their supports must agree.
Since the first diagram has only support \(U\) and all the translating elements belong to \(L\), the original diagram for \(W\) must then have a family with support \(U\).
This would give finitely many \(B\)-orbits on \(U\), contradicting \([L:B]=\infty\) since the orbit of one vertex under \(L\) is a free \(L\)-set.
This proves (3).
In particular adjunction gives
\[
             \operatorname{Hom}_{P_B}(W,N|_B)=0
                        \qquad(W\in\mathcal E_B).                  \tag{8}
\]

Restrict the two-term finite free resolution of \(N\) to \(B\), with resulting free differential \(F_1\rightarrow F_0\).
It remains injective after extension to \(D_B\), by the first embedding in (5) for \(F=L\) and invertibility of the differential over \(D_L\).
Suppose \(z\) lies in the kernel of (4) and lift it to a vector \(v\in F_0\).
Then \(1\otimes v\) has a preimage using finitely many basis vectors of \(F_1\) over \(D_B\).
Restrict the differential to the finite free summand on these vectors and take a finite free coordinate summand in the target containing their images and \(v\).
Call the cokernel of this finite differential \(W_0\).
It has zero first Tor with \(D_B\) by the injectivity just proved.

Let \(W_1\) be the kernel of \(W_0\rightarrow D_B\otimes_{P_B}W_0\).
It inherits the first Tor vanishing by heredity.
The quotient \(W_0/W_1\) embeds in a \(D_B\)-module, so also has zero first Tor by heredity and the self-Tor calculation for \(D_B\).
After extension the map from \(W_0\) to \(D_B\otimes_{P_B}W_0\) is an isomorphism by the ring epimorphism property.
Thus the extended map from \(W_0\) to \(W_0/W_1\) is both injective and surjective.
The Tor sequence gives \(D_B\otimes_{P_B}W_1=0\).
Finite presentation follows by the finiteness observation above, so \(W_1\in\mathcal E_B\).
The class of \(v\) in \(W_0\) belongs to \(W_1\), and the natural map \(W_0\to N|_B\) sends it to \(z\).
Equation (8) gives \(z=0\), proving (4).

### Detecting cyclic induction

If \(L\) is cyclic then \(P_L\) is a one-variable Laurent polynomial ring and \(D_L\) is its field of fractions.
A finitely generated module with zero tensor over this field is finite-dimensional over \(\mathbb C\), by annihilating the finitely many generators by one nonzero Laurent polynomial.
Conversely all finite-dimensional modules over \(P_L\) belong to \(\mathcal E_L\).
Indeed they are finitely presented by the matrix of the generator, are annihilated by its characteristic polynomial and localization at nonzero elements is exact.
The action of a generator on \(N\) has an eigenvector, so simplicity in \(\mathcal E_L\) implies \(\dim_{\mathbb C}N=1\).

Now let \(L\) be noncyclic.
Every cyclic subgroup of \(L\) has infinite index.
For example a finite-index subgroup acts on \(U\) with quotient a finite covering of \(L\backslash U\), so its free rank minus one is the index times the free rank of \(L\) minus one by counting edges and vertices.

Take \(A=\langle a\rangle\le J\) infinite cyclic and a finite-dimensional representation \(W\) of \(A\).
By adjunction and the coset decomposition of \(P_J\), a map from \(M\) to \(\operatorname{Ind}_A^J W\) has components from \(N\) to
\[
           \operatorname{Ind}_{L\cap gAg^{-1}}^L
                       ({}^g W|_{L\cap gAg^{-1}}),\qquad g\in L\backslash J/A .
\]
Here and below use representatives for the double cosets and transport the module by conjugation.
If the intersection is trivial this target is free and admits no nonzero map from \(N\) by (1) and \(P_L\subseteq D_L\).
Otherwise it is induced from a finite-dimensional module on an infinite cyclic subgroup, so (3) gives the same vanishing.

In the opposite direction a nonzero map would give a nonzero finite-dimensional \(A\)-submodule of \(M|_A\) and thus an eigenvector of \(a\) with nonzero eigenvalue.
In (2) this vector has nonempty finite support on \(J/L\), invariant under \(a\).
For a coset \(gL\) in its support some \(a^m\) with \(m>0\) fixes \(gL\).
The corresponding nonzero coefficient in \(N\) is an eigenvector of \(g^{-1}a^m g\in L\).
This is impossible by (4) applied to the cyclic subgroup it generates, since any nonzero Laurent polynomial acts injectively after extension to its field of fractions.
This proves both Hom vanishings, in particular excluding induction of a character in the noncyclic case.

## Current assessment

[Selected decision](#decision-reviewed-simple-restrictions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:41 |
| status | open |
| reason | The argument gives a candidate inducing subgroup by splitting the normalized presentations. The restriction embedding and cyclic criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Induction (2), both Hom vanishings (3), the unrestricted infinite-index embedding (4) and cyclic induction. |
| argument | [Argument](#argument) | Exact scaling, the graph projections, support decomposition, finite-coordinate argument and cyclic test. |
| dependency | [Tree actions](Yin_C_A0399_v2.md#inputs-and-the-induction) | The graph of groups of a free action and the free presentation from its quotient graph. |
| dependency | [Subgroup and graph results](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Actual free group division closures, subgroup inclusions and finite-index expansion. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization and self-Tor for the graph of scalar rings. |
| dependency | [Free presentations](Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | Intrinsic diagrams, reduction, preservation under maps, finite subtree injectivity and the free action rank test, transported to left modules. |
| dependency | [Cosets and finite presentation](Yin_C_A0436_v1.md#decision-reviewed-two-factors) | The one-sided coset arguments for (5) and the free subgroup category arguments for (1) before using any second direction. |
| dependency | [Common multipliers](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Clearing the finite list of affiliated coefficients in the proof of (5). |
| dependency | [Neeman and Ranicki, Corollary 3.27](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Multiplication for the universal localization and the first self-Tor calculation. |
| dependency | [Schofield, p. 2](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | The category hypothesis for the length theorem. |
| dependency | [Schofield, Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Finite length over the hereditary ring on both sides. |
| dependency | [Gurvits, Theorem 4.7](../audits/literature/Gur04/Yin_U003.md#exact-statement) | Uniqueness and exact scaling for the indecomposable positive map in dimension at least two with the checked normalization. |

### Decision reviewed-simple-restrictions

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:55 |
| status | proved |
| reason | The independent review verifies the simultaneous restriction assertion for a single inducing subgroup and all its subgroups of infinite index. This includes both directions of the cyclic criterion. The use of double cosets does not require finite ambient groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Induction (2), both Hom vanishings (3), the unrestricted infinite-index embedding (4) and cyclic induction. |
| argument | [Argument](#argument) | Exact scaling, the graph projections, support decomposition, finite-coordinate argument and cyclic test. |
| dependency | [Tree actions](Yin_C_A0399_v2.md#inputs-and-the-induction) | The graph of groups of a free action and the free presentation from its quotient graph. |
| dependency | [Subgroup and graph results](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Actual free group division closures, subgroup inclusions and finite-index expansion. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization and self-Tor for the graph of scalar rings. |
| dependency | [Free presentations](Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | Intrinsic diagrams, reduction, preservation under maps, finite subtree injectivity and the free action rank test, transported to left modules. |
| dependency | [Cosets and finite presentation](Yin_C_A0436_v1.md#decision-reviewed-two-factors) | The one-sided coset arguments for (5) and the free subgroup category arguments for (1) before using any second direction. |
| dependency | [Common multipliers](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Clearing the finite list of affiliated coefficients in the proof of (5). |
| dependency | [Neeman and Ranicki, Corollary 3.27](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Multiplication for the universal localization and the first self-Tor calculation. |
| dependency | [Schofield, p. 2](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | The category hypothesis for the length theorem. |
| dependency | [Schofield, Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Finite length over the hereditary ring on both sides. |
| dependency | [Gurvits, Theorem 4.7](../audits/literature/Gur04/Yin_U003.md#exact-statement) | Uniqueness and exact scaling for the indecomposable positive map in dimension at least two with the checked normalization. |
| support | [Diekert and Weiß, Proposition 3.5](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Free group from a quotient graph with trivial stabilizers. |
| support | [Diekert and Weiß, Corollary 3.21](../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Schreier's finite index rank formula. |
| support | [Webb, Lemma 4.3.7(1)](../literature/pdf/Web16--author.pdf#page=65) | Induction as the left adjoint of restriction for unital rings. |
| support | [Webb, Propositions 4.3.1–2](../literature/pdf/Web16--author.pdf#page=61) | Description by cosets in the finite group setting. |
| support | [Webb, Theorem 5.2.1](../literature/pdf/Web16--author.pdf#page=84) | Finite group Mackey formula, with the direct orbit argument for arbitrary groups checked in R605. |
| support | [Webb, Theorem 2.1.1](../literature/pdf/Web16--author.pdf#page=21) | Kernel and image argument in Schur's lemma. |
| support | [Eisenbud, Lemma 2.4 and Proposition 2.5](../literature/pdf/Eis95.pdf#page=76) | Commutative localization and exactness, printed p. 66 of the inspected scan. |
| support | [Eisenbud, §4.1](../literature/pdf/Eis95.pdf#page=128) | Cayley–Hamilton in the cyclic case, printed pp. 119–120. |
| support | [Schofield, Theorem 2.6](../literature/pdf/Sch07--arxiv-v1.pdf#page=5) | Comparison for the finite generation of the kernel, verified directly. |
| review | [R605](../audits/reviews/Yin_R_A0605_v1.md#finding) | Independent assessment of the whole statement and argument, including all infinite index subgroups and the scope of each input. |
