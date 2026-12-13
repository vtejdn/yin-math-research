---
author: Yin
---

# Independent review of finite extensions and the geometry of two tree actions

## Tree geometry

At 2026-12-13T05:49 UTC I independently reviewed for Yin the [candidate of 2026-12-13T05:45](../../claims/Yin_C_A0441_v1.md#decision-tree-geometry).
As a separate agent outside proof development and repair, I received the fixed candidate, review scope and human research objective.
I saw no drafts, development discussion or proposer defenses.
I reconstructed the argument and reported my initial findings before reading the earlier independent reviews of the inputs.
I then checked the cited originals and the applicability of the prior findings at their actual bindings.

The [argument](../../claims/Yin_C_A0441_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0441_v1.md#statement).
I found no unresolved dependency affecting these conclusions.

### Reduction to a normal subgroup and rank conventions

A pair stabilizer after subdivision maps into the product of the permutation groups of the old endpoint sets, taking a singleton for each old vertex.
Its kernel fixes an old vertex pair and is trivial.
The image is finite, so torsion-freeness makes the new stabilizer trivial too.
There are no inversions since the two types of endpoint of each new edge are preserved.
In a locally finite tree, the stabilizer of \(x\) has finite orbit on \(y\) by the distance to \(x\), and conversely.
These orbit sizes give both indices for commensurability.

Write \(K_0\) for the kernel of the action of \(G\) on \(G/K\).
It is normal of finite index in \(G\) and contained in \(K\).
Each \(K\)-orbit splits into finitely many \(K_0\)-orbits, and restriction intersects every stabilizer with \(K_0\) in finite index.
The right coset calculation in the candidate works since successive prefixes have representatives \(r_j\) with \(r_{j-1}s_jr_j^{-1}\) in the subgroup, and both endpoint representatives are the identity for a subgroup word.
This proves the finite generation assertion in both directions after adjoining the representatives for the converse.
In (1) choose \(q>0\) with \(a^q\in K_0\).
It is nonidentity and \([(a^q)^m,h^n]=1\) for the same \(m,n\) that work for \(a,h\) in the original group.
The exponents may depend on \(h\).
The assertions about automorphisms of \(K\) are checked directly on \(K\) without assuming its automorphisms preserve \(K_0\).

I used [C439](../../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) with [R381](Yin_R_A0381_v1.md#tree-exchange) for its unchanged two rank assertions.
The first allows a permutation in a genuine action of the whole group with finite vertex pair stabilizers.
For a normal subgroup of finite index acting componentwise and freely on vertex pairs, the second applies when conjugation fixes one class or preserves the unordered pair.
Both allow singleton trees.
With the [rank group of C399 v4](../../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) the integer assertion on all rectangular kernel traces is equivalent to \(d(G)=1\), since a zero scalar matrix contributes one.
For any subgroup \(G_0\) containing all supports, left convolution on each \(\ell^2(G_0t)\) is a copy of the subgroup operator in every coordinate.
The kernel projection splits accordingly, and the sum of its diagonal coefficients at the identity uses only the \(G_0\) copy.
Thus [the trace in A0001](../../tasks/Yin_T_A0001_v1.md#reduction-to-finitely-generated-groups) is unchanged even at infinite index.

### Cocompact actions and the bushy factors

I checked the minimum displacement argument in [C424](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) and [R366](Yin_R_A0366_v1.md#cyclic-denominators).
A shortest positive displacement path for a fixed-point-free element concatenates with its translates without cancellation, since cancellation shortens displacement or inverts an edge.
Off the resulting line displacement increases by twice the distance to it.
Each nonzero power translates on the same unique line.
This applies without local finiteness.
In the locally finite case an elliptic element has a finite orbit on \(x_i\), and no translation has a periodic point.
This proves (2), and trivial pair stabilizers give \(E_1\cap E_2=\{1\}\).

Cocompactness gives finitely many vertex pair orbits by local finiteness, and the converse follows by taking closed stars of representatives.
The slice at \(x_i\) meets each such orbit in at most one \(H_i\)-orbit.
On the other tree this gives a free cocompact action.
For an \(R\)-dense orbit the elements moving its base vertex at most \(2R+1\) form a finite generating set by successive approximation along paths.
A finite factor gives a finite-index stabilizer, and each opposite stabilizer injects as a set into a finite orbit there, hence is trivial.
Both classes are preserved, also when both factors are finite.
On each infinite factor the opposite stabilizer is infinite and supplies a translation.
Thus there are at least two ends.
With two ends the unique line is invariant and the distance to it is bounded on finitely many orbit representatives.
With at least three ends the orbit of the branching vertex of three ends is coarsely dense.
Finitely many vertex orbits give bounded valence.

For an isomorphism between the two acting groups, the map between their chosen orbits is well defined by pair freeness.
Extending by nearby orbit points gives bounded displacement of images of unit steps because the possible group increments form a finite set.
Subdivision of geodesics gives a coarse Lipschitz bound, and the construction using the inverse isomorphism has composites at bounded distance from the identities.
This verifies the quasi-isometry required by [KKL98, Theorem B and Remark 1.4](../../literature/pdf/KKL98--author.pdf#page=2), pp. 2–3 of the author version of 3 October 1996.

I checked [Definitions 3.3 and 3.5](../../literature/pdf/KKL98--author.pdf#page=9) and the tree example on pp. 8–9.
A cone of a bushy tree is a geodesic tree, by passage of the tripod condition to rescaled limits, and has a single leaf in the source decomposition.
Every cone point can be represented by branching vertices at uniformly bounded original distance from the given representatives.
On each of three infinite branches, rays parametrized at the rescaling lengths give rays with pairwise distance equal to the sum of their parameters.
Hence the cone branches everywhere, and any segment extends at either endpoint along such a ray in a different direction.
This verifies coarse type I for every choice of cone.
Bounded factors contribute points and the two-ended factors contribute lines to every cone, giving exactly the Euclidean part for the product metric.

Theorem B supplies (3) after permuting the bushy factors.
Remark 1.4 leaves open shearing in a Euclidean direction, which is immaterial here.
For \(g\) fixing \(x_i\), the two projected images of \(x,gx\) are at distance at most \(2D\).
Conversely, if \(\theta(g)\) fixes the corresponding target vertex, then \(f_i(x_i),f_i(gx_i)\) are at distance at most \(2D\).
The lower quasi-isometry bound controls \(d(x_i,gx_i)\).
The two finite orbits give both indices for the intersection of the compared stabilizers.
Thus automorphisms preserve the unique bushy class or permute both, and for normal \(K\) this applies to conjugation by \(G\).

If both factors have two ends, the orientation kernel has index at most four in \(K\) and embeds into \(\mathbb Z^2\) by shifts, since zero shifts fix a vertex pair.
Its normal core in \(G\) is abelian of finite index, making \(G\) elementary amenable.
I used [C399 v3, conclusion 1](../../claims/Yin_C_A0399_v3.md#conclusions) with [R341 v3](Yin_R_A0341_v3.md#whole-finding) for the trivial normal kernel and torsion-free elementary amenable quotient \(G\).
In the [Klein bottle example](../../claims/Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators), projection to the exponent of \(v\) has infinite cyclic kernel, proving torsion-freeness.
The even-exponent subgroup is \(\mathbb Z^2\).
The columns \((1,1),(1,2)\) form a unimodular basis in the coordinates \((v^2,u)\).
The two stabilizers are the two basis subgroups in opposite coordinate order.
Conjugation by \(v\) negates each slope, leaving neither original rational line in the pair.
This verifies the exception even for a cocompact action.

### Finite generation and automorphisms

For a nontrivial free action on vertices without inversions, every nonempty invariant subtree contains every translation axis by taking paths between opposite iterates.
The axis hull is unchanged on passing to a finite-index subgroup because every translation has a positive power there.
This implies invariance under the commensurator.
For a finitely generated group, the translates of the finitely many generator paths connect all orbit points and form an invariant subtree with finite quotient.
Its invariant axis hull therefore has finite quotient too.
If a larger group preserves the hull and acts freely, its orbit of one vertex identifies with the group itself.
The smaller group's finitely many orbits there count its index.

A trivial stabilizer gives a fixed class.
Otherwise let \(H_1\) be finitely generated and \(U_2=U(H_1)\) in \(T_2\).
Every finitely generated \(L\le K\) containing \(H_1\) acts on \(U_2\) by commensuration.
On the generator subtree in \(T_1\) based at \(x_1\), every vertex stabilizer in \(L\) is commensurable with \(H_1\), hence acts cocompactly on \(U_2\) by passage through their common finite-index subgroup.
Taking orbit representatives in the first factor and then on each slice proves cocompactness on the product.
For the rank application take \(G_0\) generated by \(H_1\) and all matrix supports after the normal reduction.
Then \(L=G_0\cap K\) is finitely generated and normal of finite index in \(G_0\), so the preceding cocompact result and coset calculation apply.
With both stabilizers nontrivial and finitely generated one may use the two invariant axis hulls for \(K\) itself.
The tree types in that application refer to the hulls, whose vertex stabilizers represent the original classes.

For the assertion about exactly one finitely generated stabilizer, work with the original \(K\).
Moving \(x_2\) into \(U_2\) preserves commensurability and infinite generation of \(H_2\).
If \(H_2\) were abelian it would embed in the shifts of one axis in \(T_1\) by commutativity and freeness and hence be cyclic.
We can therefore choose noncommuting \(b,c\in H_2\).
The subgroup \(L\) generated by \(H_1,b,c\) and their inverse images under \(\theta\) is finitely generated.
Both it and its image contain \(H_1,b,c\), so each acts on a cocompact product as above.
The first subtree on either side cannot be finite or two-ended, since \(b,c\) act freely there and preserving a line would embed their subgroup into its integer shifts.
Reflections are excluded by vertex freeness and absence of inversions.
Thus (3) compares \(\theta(H_1)\) with \(H_1\) or with \(\theta(L)\cap H_2\).
In the latter case \(J=\theta(H_1)\cap H_2\) has finite index in the infinite finitely generated group \(\theta(H_1)\).
Both groups defining \(J\) are commensurated by \(K\), and intersecting their two finite-index comparisons shows the same for \(J\).
Hence \(H_2\) preserves \(U(J)\) in \(T_1\) and acts freely on it.
The orbit argument gives \([H_2:J]<\infty\), contradicting infinite generation.
This proves invariance under every automorphism.

### Commuting powers, elliptic subgroups and kernels

If both stabilizers are infinitely generated, each is nonabelian and acts freely on the opposite tree.
An invariant end there would give an injective homomorphism to \(\mathbb Z\) on this subgroup, since eventual shifts on a ray add under composition and zero shift fixes vertices.
An invariant line is excluded by the preceding shift argument.

Assume (1) for \(H_1\).
By (2), every \(e\in E_1\) has \(e^k\in H_1\) for some \(k\ge1\), so applying (1) to \(e^k\) gives \([a^m,e^{kn}]=1\).
Conjugation invariance of \(E_1\) gives the same conclusion for each conjugate of \(a\).
For a conjugation automorphism \(\gamma\) of the normal \(K\), the conjugates of \(\gamma(a)\) thus commute up to powers with each element of \(\gamma(E_1)\).
On a coordinate where \(\gamma(a)\) translates, a translation in \(\gamma(E_1)\) would share its axis with every one of those conjugates.
Indeed commuting powers preserve each other's axes, which coincide with those of the original translations.
This would produce an invariant line.
It follows that \(\gamma(E_1)\) is elliptic on that coordinate.
Since it is nontrivial and the two elliptic sets intersect trivially, exactly one coordinate admits translation by \(\gamma(a)\).
In particular \(a\in E_2\).

An inclusion \(\gamma(E_1)\subseteq E_1\) is equality by iteration until a power is inner.
Otherwise \(\gamma(E_1)\subseteq E_2\) and \(\gamma(a)\in E_1\).
The inverse also fails to preserve \(E_1\), so \(a\in\gamma(E_1)\).
Any two such images therefore intersect nontrivially.
Pulling their intersection back by one inverse forces equality by the same dichotomy.
This controls the number of images without asserting that the second image exhausts \(E_2\).

Let \(B\) be a \(K\)-commensurated subgroup consisting of elliptic elements on one tree.
For \(b,c\in B\), the product \(bc\) fixes some \(p\).
The nearest fixed point of \(b^{-1}\) to \(p\) bisects \([p,b^{-1}p]\), since a shared first edge towards both endpoints would give a closer fixed point.
As \(b^{-1}p=cp\), this midpoint is also fixed by \(c\).
The fixed subtrees thus meet pairwise, so projections from one root are ordered on nested paths to the projections.
Each farther projection lies in the nearer element's fixed subtree by convexity along a path to a common fixed point.
Bounded integer distances give a common fixed vertex.
Unbounded distances give a ray with a tail fixed by each element and a unique fixed end, since fixing two ends individually would give a common fixed line pointwise.
A finite-index subgroup cannot acquire a fixed vertex in this case, by the center of the hull of a finite orbit and absence of inversions.
Intersecting with each conjugate therefore makes the unique end \(K\)-invariant, a contradiction.
This verifies the fixed vertex assertion without any finite generation assumption.

Applying it to \(\gamma(H_1)\) when \(\gamma(E_1)=E_1\) gives the first finite index by local finiteness, and applying it to \(\gamma^{-1}(H_1)\) gives the reverse index.
Thus the map from the orbit of \(E_1\) to the orbit of \([H_1]\) is well defined and equivariant.
In the two-image case the action twisted by \(\delta^{-1}\) has stabilizer \(\delta(H_1)\) at \(x_1\) and elliptic set \(\delta(E_1)\).
Its intersection with the first elliptic set is trivial, giving the required pair freeness on two copies of \(T_1\).
C439 applies in both cases without identifying the second class with \([H_2]\).

For the nontrivial pointwise kernel \(N\) on a nonempty invariant subtree of \(T_2\), take \(1\ne a\in N\) and \(h\in H_1\).
Normality keeps \(h^rah^{-r}\) in \(N\).
Evaluation at \(x_1\) is injective on \(N\) by pair freeness.
The images lie in the finite orbit \(H_1 a x_1\), so repetition gives a positive power of \(h\) commuting with \(a\) itself.
In the example, after collecting powers of \(s\), a nonempty reduced word in the conjugates of \(t\) has nonzero \(t\)-blocks separated by nonzero powers of \(s\).
Thus the kernel has infinite free rank.
The diagonal generator translates the index on both copies, which proves generation by the stated triple.
The coordinate kernels \(\{1\}\times\ker\chi\) and \(\ker\chi\times\{1\}\) are exactly the corresponding vertex stabilizers.
Their intersection is trivial, and the difference of the two integer characters distinguishes infinitely many orbits.

### Arbitrary simplicial trees

With finitely many edge orbits there are finitely many oriented edge orbits.
Any two members of one such orbit issuing from \(v\) are related by an element fixing \(v\).
The size of that orbit at \(v\) is \([L_v:L_v\cap L_w]\) for a representative \(vw\).
Commensurability of the endpoint stabilizers makes this index finite.
Thus the local finiteness test needs no original bound on valences and includes the singleton subtree.

In the first extension intersect \(B\) with the normal core.
This preserves commensuration, finite generation and nontriviality because \(B\) is infinite and the intersection has finite index.
After this replacement \(B\) acts freely on the second tree.
Its nonempty invariant axis hull \(U\) has finite edge and vertex quotients by the generator paths, and trivial stabilizers make it locally finite by the test.
In \(G_0=\langle F,B\rangle\) with \(F\) finite, \(L=K\cap G_0\) is finitely generated and contains \(B\).
The hull of \(Lx\) equals the union of the generator paths and their translates, by connectivity and inclusion of the endpoints in the orbit.
For \(v\in[lx,rx]\), the group \(B_v=B\cap lBl^{-1}\cap rBr^{-1}\) has finite index in \(B\) and fixes that whole segment.
It acts cocompactly on \(U\), whereas \(L_v\) acts freely there by pair freeness and preserves \(U\) by commensuration of \(B\).
Counting \(B_v\)-orbits in one \(L_v\)-orbit gives the other finite index, even when \(v=x\).
All first hull stabilizers are therefore commensurable with \(B\), and the test supplies local finiteness on this side as well.
The finite slice argument gives cocompactness and the normal finite-index application in \(G_0\) proves the required rank statement for supports in \(F\).

In the second extension subdivision preserves commensurability since the subgroup fixing both old endpoints has index at most two in the midpoint stabilizer.
Restriction to \(L\) preserves the two finite-index comparisons by intersection.
Adding generators of the specified stabilizer after the core reduction ensures that this stabilizer survives in \(L\), including the trivial case.
Alternatively adding the chosen power of \(a\) preserves (1) on the smaller stabilizer.
Each of the two orbit hulls now has finite edge quotient and is locally finite by the test.
In the kernel subcase the orbit \(H_1 a x_1\) above is still finite by commensurability of the stabilizers at \(x_1\) and \(a x_1\), even if the whole sphere is infinite.
Thus all these applications of the locally finite result are justified.

### Quasi-isometry and the scope of the sources

I checked [KL09, arXiv:0801.3093v1, pp. 1–2](../../literature/pdf/KL09--arxiv-v1.pdf#page=1), Definition 1.1 and Theorem 1.2, and [pp. 3–4](../../literature/pdf/KL09--arxiv-v1.pdf#page=3), Theorem 1.6, its reduction to transitive orbits and Corollary 1.7.
Both factors are bushy trees of bounded valence in the source sense and hence unbounded as metric spaces.
The cone argument above applies even without periodicity, and Theorem B has a uniform error for fixed quasi-isometry constants.
Here both factors are bushy, so their two projection estimates give the product estimate.
Unboundedness makes the permutation unique and composition of the quasi-action gives an action on the two indices.

For the quasi-action \(z\mapsto q(gp(z))\), the quasi-inverse identities give uniform composition error since left translations are isometries.
For fixed \(z\), the orbit of a factor stabilizer \(P\) is coarsely dense because \(P\) has finite index and \(Pp(z)\) lies at finite Hausdorff distance from \(P\) in the word metric.
Projection and the uniform product estimate give coboundedness on the stabilized factor as required for each tree.
The realization theorem allows replacement of both trees by bounded-valence bushy trees.
In an orbit of factors the isometries labeled by \(r_{gs}^{-1}gr_s\in P\) compose exactly since the intermediate representatives cancel.
This realizes the induced action with individual factor isometries and permutations.
Taking the product over the orbits covers also the case of two fixed factors.

If \(g\) fixes \(y\) on the realized product, the quasi-conjugacy bound gives
\[
 d(F(q(gp(z))),F(z))\le C+2d(F(z),y)
\]
for fixed \(z\) and a uniform \(C\).
The lower bounds for \(F\) and \(q\), together with bounded \(d(z,q(p(z)))\), put \(gp(z)\) in a fixed finite word ball about \(p(z)\).
This gives a finite stabilizer independently of the terminology for discreteness.
On each realized tree all chains with interior valence two end in both directions, by bushiness and the simplicial metric.
Keeping all points of valence different from two and joining successive ones produces a locally finite simplicial tree respected by the factor isometries, including exchanges.
New vertex pairs are actual points of the realized product, so the first assertion of C439 applies.

I accept the stated KKL98 and KL09 inputs at the checked statements and applications.
I did not re-audit the splitting proof, the full induction theorem or the individual factor rigidity theorems.
I also checked [LBW19, arXiv:1604.04162v3, p. 14](../../literature/pdf/LBW19--arxiv-v3.pdf#page=14), Proposition 4.2 and its opening argument.
Its minimal ambient action of general type and its vertex or edge alternative agree with the comparison in the candidate.
The direct elliptic argument above uses absence of an invariant end and requires no invocation of that proposition.
The prior independent findings supply only their unchanged project inputs, especially the algebraic rank proofs, which I did not repeat.
The present result leaves open the unrestricted finite-extension problem and the [full Atiyah contract](../../tasks/Yin_T_A0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tree geometry](#tree-geometry) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tree geometry](#tree-geometry) | [Statement](../../claims/Yin_C_A0441_v1.md#statement) | All three locally finite cases, kernel assertions, two extensions to arbitrary trees, automorphism claims, exception and quasi-isometric groups. |
| [Tree geometry](#tree-geometry) | [Argument](../../claims/Yin_C_A0441_v1.md#argument) | Whole proof including (1)–(3), normal core, degenerate factors, both examples, replacement actions, arbitrary hulls, external inputs and limits. |
| [Tree geometry](#tree-geometry) | [Two trees](../../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | Genuine actions allowing permutations and the normal finite-index criterion for a fixed class or preserved pair. |
| [Tree geometry](#tree-geometry) | [Product splitting](../../literature/pdf/KKL98--author.pdf#page=2) | Author version of 3 October 1996, Theorem B, Remark 1.4 and coarse type I on pp. 2–3 and 8–9. |
| [Tree geometry](#tree-geometry) | [Quasi-actions](../../literature/pdf/KL09--arxiv-v1.pdf#page=3) | ArXiv v1, pp. 1–4, Definition 1.1, Theorems 1.2 and 1.6, Corollary 1.7, permutation, induction and coboundedness. |
| [Tree geometry](#tree-geometry) | [Axes](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) | Minimum displacement, uniqueness of the line and passage to powers without inversions. |
| [Tree geometry](#tree-geometry) | [Elementary amenable groups](../../claims/Yin_C_A0399_v3.md#conclusions) | Conclusion 1 with trivial kernel and torsion-free virtually abelian quotient. |
| [Tree geometry](#tree-geometry) | [Commensurated subgroups](../../literature/pdf/LBW19--arxiv-v3.pdf#page=14) | ArXiv v3, Proposition 4.2 and comparison only. |
| [Tree geometry](#tree-geometry) | [Line example](../../claims/Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators) | Klein bottle presentation and torsion-freeness, with the separate basis and slopes verified here. |
| [Tree geometry](#tree-geometry) | [Trace](../../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) | Unnormalized trace and denominator one for the full rectangular range. |
| [Tree geometry](#tree-geometry) | [Subgroup restriction](../../tasks/Yin_T_A0001_v1.md#reduction-to-finitely-generated-groups) | Equality of kernel dimensions for any subgroup containing all matrix supports. |
