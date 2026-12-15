---
author: Yin
---

# Independent review of finite extensions of graphs of virtually free groups

## Finding

At 2026-12-15T17:01 UTC I reviewed the [statement](../../claims/Yin_C_A0657_v1.md#statement) and [entire argument](../../claims/Yin_C_A0657_v1.md#argument) of C657 v1 for Yin at Git blob `3159b048e714974eda2de28539701ccab67a56f1`.
I was a separate agent with no role in developing the proof.
I received the fixed mathematical inputs, the review scope and the applicable rules in isolation from development discussions, drafts and defenses.
I formed my initial findings before consulting prior review conclusions on the dependencies.
The [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) serve only to compare scope and trace conventions.

I find the argument valid with [C656 v1, (4)](../../claims/Yin_C_A0656_v1.md#statement) at Git blob `bb12f2ee3bd46478825372b9a14de7bf588a2343` as the input for the first map on projective classes.
After forming my initial findings I checked [R606](Yin_R_A0606_v1.md#finding), which independently covers the full C656 argument at that same blob, including arbitrary families, both hypotheses and the sufficient cyclic criterion.
I rely on that separate finding for C656 and find no outstanding mathematical dependency in this use.
The graph denominator for \(K\), semisimplicity, and the second map on projective classes are independent of this input.
The sharp conclusion for \(G\) uses the extra torsion-free or assembly hypothesis, the latter supplied in each geometric case.
The proof gives special cases of both contracts and supplies no completion finding for either.

### Quantifiers and the graph ring

For finite \(F\le G\), the coset injection of \(F/(F\cap K)\) into \(G/K\) bounds the orders by \([G:K]\ell(K)\) even for nonnormal \(K\).
The finite-index rewriting in [C441](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) applies to \(H\cap K\) for each finitely generated \(H\) in (1).
It contains \(L\) and commensurates it, so multiplication of the two finite indices proves (1) in \(G\).
For (2), \(N_G\cap K=N\) has finite index in the cyclic commensurator \(N_G\).
Commensurability is transitive, so these two groups have the same commensurator in \(G\).
Intersecting it with \(K\) and applying (2) gives the finite second index in \(G\), and the virtual rank is unchanged.
Conjugation and passing to a root preserve the tested cyclic commensurability class up to conjugacy.
This checks C656 (3) on all of \(\mathscr X\), the infinite-order elements having a positive power in a conjugate of one of the chosen free subgroups.

By the [tree presentation in C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction), the normal core acts with vertex groups given by intersections with \(K\)-conjugates of the original groups.
Intersecting their chosen free subgroups with the core retains freeness and finite index in the new vertex groups.
Any tested subgroup is conjugate into the original family, so the same alternative holds throughout.
The first alternative covers all nontrivial finitely generated subgroups since an abelian free group has rank at most one.
Trivial free subgroups contribute only matrices already invertible over the scalars.

For a vertex \(V\), its normal free core \(J^0\) acts on a point with stabilizer \(J^0\) and freely on its Cayley tree.
This meets [C640's first hypothesis](../../claims/Yin_C_A0640_v1.md#lifting-through-trees) with common bound one and its [assembly theorem](../../claims/Yin_C_A0640_v1.md#two-tree-assembly) for the overgroup \(V\), including rank zero and infinite rank.
Thus \(d(V)=\ell(V)\) divides \(\ell(K)\).
[The graph formula and hierarchy of C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) apply since free groups arise from trivial coefficients, finite extensions are allowed and the resulting vertex groups have finite denominators and agreement for every subgroup.
The edge groups are virtually free by intersecting with the chosen free subgroups.
Every finite subgroup fixes a vertex of the inversion-free Bass–Serre tree by the center of the finite orbit hull.
This gives \(d(K)=\ell(K)\) for the original group as well as for the core, before using finite-index transfer and the hierarchy for \(D_G=R_G\) semisimple Artinian.
There is no uniform bound needed on the indices of the chosen free subgroups.

For a map out of \(\mathbb CV\) inverting the list from \(J_v\), actual subgroup inclusion gives inversion of the list from \(J^0\).
For this free core the graph of trivial groups satisfies [C398 (H)](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports) with scalar coefficients.
[Its localization](../../claims/Yin_C_A0398_v1.md#conclusions) extends the map uniquely to \(D_{J^0}\).
Comparing the two extensions after conjugation gives the required covariance, and the coset multipliers already satisfy their relations in the image of \(V\).
The [finite-index expansion](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) now gives the extension to the actual \(D_V\).
Conversely \(D_V\) inverts the entire list from \(J_v\).
Since an ambient inverse in a matrix ring is the unique inner inverse of an invertible matrix, matrix regularity gives the same universal property for the full vertex list.

Two vertex extensions agreeing after conjugation on an edge group algebra agree on its division closure by successive ring operations and inversions.
This gives \(A=R_\Phi\), with scalar compatibility also imposed on the stable letters.
C399 v4 (3) supplies the expected support hypothesis for [C398's composite localization](../../claims/Yin_C_A0398_v1.md#applications) with the actual regular closures, yielding \(D=R_\Sigma\).
The [bimodule sequence (8)](../../claims/Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) splits on either side since the quotient is free there.
After tensoring, all terms preceding the resolved module are sums of inductions of modules over semisimple Artinian rings and hence projective, also for infinite graphs.

### Formal and actual crossed products

Successive inversion gives \(S\) from \(A\).
The [heredity argument in C424](../../claims/Yin_C_A0424_v1.md#application-to-the-crossed-product) uses the multiplication isomorphism and first Tor vanishing for universal localization, so it applies even if some new relations kill elements.
Invariance of the enlarged list makes conjugation extend to automorphisms of \(S\), with the original inner action of \(K\) by uniqueness.
The relation \(\mu_{q,r}\mu_{qr,s}=\alpha_q(\mu_{r,s})\mu_{q,rs}\) follows by multiplying three representatives in \(G\).
Together with the inner discrepancy of the automorphisms this verifies associativity in (6) without a splitting of \(G\to Q\).

A map from \(\Gamma\) inverting \(\Phi\) inverts every conjugate by conjugation with the corresponding diagonal unit.
The unique extension on \(R\) to \(S\) is therefore covariant and determines exactly the map from the formal crossed product.
For the actual crossed product the finite-index expansion and normality put the coefficients on either side, with the same multipliers.
A map on the formal product inverting the images of \(\Sigma\) extends on \(R\) uniquely to \(D\).
Conjugation preserves \(D\) and \(\Sigma\), so uniqueness gives covariance again and the resulting extension on \(D_G\) agrees on \(\Gamma_\Phi\) by agreement on \(\Gamma\).
This is the universal property of the second localization and uses no inclusion of \(S\) into \(D\).

Induction from \(S\) preserves the length-one projective resolution because the formal crossed product is free on the right.
In the averaging section, writing \(u_ru_q=u_{rq}s\) for a unit \(s\in S\) gives \(s u_q^{-1}=u_{rq}^{-1}u_r\), precisely the reindexing after balancing.
Covariance gives \(S\)-linearity, and \(|Q|\) is a unit over \(\mathbb C\).
Thus any module is a summand of the induced restriction and has projective dimension at most one.
[C424 (2)](../../claims/Yin_C_A0424_v1.md#a-localization-observation) gives the second surjection for this left hereditary ring.
The first surjection is exactly C656 (4) for the individual free vertex lists inside the ordinary \(\mathbb CG\).
Duality commutes with scalar extension on finite free modules and their summands, so the projective class conventions agree.

### Traces and source checks

I checked [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) in the September 24 preprint, pp. 3 and 30.
It identifies the unnormalized trace of each torsion-free group-ring matrix idempotent with its augmentation rank.
Similarity to a projection preserves the trace and the isomorphism class of the image.
Hence (3) gives integer dimension on \(K_0(D_G)\), and [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) identifies the group of projection traces with the group generated by all rectangular nullities.
The unit gives one, so \(d(G)=1\).
By [C399 v4 (6)](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences), \(D_G\) is then a division ring and its unit generates \(K_0(D_G)\).
No augmentation of \(D_G\) is needed.

I checked [BLR08, Theorem 1.5(i)](../literature/BLR08/Yin_U001.md#blr08-u001), pp. 60 and 75, with [LR05, Proposition 70 and the implication on pp. 749–750](../literature/LR05/Yin_U001.md#lr05-u001).
For \(gH\mapsto gg_0J\) the conjugation into \(J\) is \(h\mapsto g_0^{-1}hg_0\), as corrected in the source record.
The ordinary assembly hypothesis over the regular field \(\mathbb C\), with every finite order invertible, gives integral induction to \(K_0(\mathbb CG)\) since the direct sum surjects onto the colimit.
Composing with (3), the regular representation of each \(F\) gives dimensions in \(|F|^{-1}\mathbb Z\), preserved by the coset expansion.
Averaging idempotents realize the reciprocals, which generate \(\ell(G)^{-1}\mathbb Z\) by taking a finite list realizing the least common multiple.
Thus the two routes to (4) respect both contracts' unnormalized trace.

I checked [KLS17, Definition 1.2 and Theorem 3.7](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis), journal pp. 661 and 670–671.
Here \(\ell(G)<\infty\), the field is conjugation closed and condition (2) holds with the actual semisimple Artinian \(D_G\).
A rectangular matrix over it has split kernel and image, so extension to \(U_G\) preserves that kernel.
Its class from (4) gives the required center-valued trace since projectives over finite complex group algebras split into scalar minimal ideals.
This uses neither the disputed general \(G_0\) argument nor the incorrect printed formula for the kernel dimension.

### The geometric hypotheses

Subdivision multiplies the stabilizer bound by at most four by the actions on the two endpoint sets.
A leafless unbounded subtree contains both adjacent endpoints at every included midpoint, so suppression preserves the forbidden products and finite orbit condition.
Finite subgroups fix a pair after subdivision.
The [finite permutation construction of C640](../../claims/Yin_C_A0640_v1.md#coefficients-at-a-vertex) needs only a common multiple of the stabilizer orders and consistent identifications along finite paths from a root.
I checked Diekert and Weiß, arXiv v3, [Theorem 3.19 and Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) and [Lemma 3.23 and Theorem 3.24](../../literature/pdf/DW13--arxiv-v3.pdf#page=32).
The latter theorem treats finite graphs, and C640 supplies the construction for arbitrary quotients.
The free subgroup of each first stabilizer acts freely in every other chosen direction by torsion-freeness.
The assembly input of C640 covers finite-index overgroups for arbitrary trees since its locally finite square complexes have flag links and the path groups pass to the colimit with finite wreath products allowed.
It requires no action of \(G\) and uses no approximation of kernel dimensions.

For nontrivial finitely generated \(L\), the hull of its axes in any free direction lies in the connected union of translates of the finite generator paths.
It is leafless, has finite quotient and is locally finite by freeness at vertices.
Commensuration preserves it by the power argument of C441.
On a pair of preserved lines the kernel is finite.
After orienting and centralizing the kernel, commutators are central of bounded finite order, so common powers of lifts of a lattice basis commute and project to a finite-index sublattice.
They generate a free abelian subgroup of finite index of the asserted rank.

In three directions the maps between the two free hulls exist by freeness and have bounded edge lengths by cocompactness.
The displacement of \(fh\) is uniformly bounded there.
The connected invariant image under \(h\) of each second axis contains the corresponding first axis, giving the required estimate in the direction used.
For noncommuting elements a common end would make the commutator fix a vertex far enough along a ray.
Thus the two fixed-radius neighborhoods intersect in bounded diameter.
Applying the estimate to powers of the conjugates bounds the \(N_u\)-orbit of \(f(u)\) in the locally finite second hull.
The pair bound makes the stabilizer finite, and finitely many sets \(LnN_u\) give \([N:L]<\infty\).
For cyclic \(L\) the joint line stabilizer contains \(N\) with finite index because its finite-index abelian subgroup commutes with a power of the generator.
Every element commensurating \(N\) preserves both lines by uniqueness of the axes of a common power.
This gives (2) on all cyclic subgroups.

In two directions, infinite \(N_y\) supplies a translation \(t\) of the first tree by the same permutation construction.
For every finite choice of \(E\), \(H=\langle L,t,E\rangle\) acts on the orbit hull \(S\) with finitely many edge and vertex orbits.
For \(w\in[px,qx]\), \(L_w\) has finite index in \(L\) and fixes \(w\).
Its cocompactness on \(U\) and the finite fibers of \(H_w\to H_w y\) make \([H_w:L_w]\) finite.
Hence an edge stabilizer has finite index at both endpoints, giving local finiteness of \(S\) before any use of finite spheres there.
The slice stabilizers give finitely many pair orbits, and then local finiteness gives finitely many cell orbits.
The smaller hull of translation axes is invariant, unbounded and leafless, so its product still has finite quotient.

For the rank-two construction the original \(S\) retains \(x\).
Powers of \(l\) and \(t\) fix the required triples in the opposite directions because they preserve finite spheres about \(x\) and \(y\) inside the hulls.
The forward and backward segments for \(t^m l^n\) start in opposite directions on each tree, giving both translations without assuming that those powers commute.
At an orbit representative, the two displacements give finitely many possible images in the locally finite product and the pair stabilizer gives finitely many conjugates per image.
Equal conjugates at the same representative identify pairs by the centralizer.
Thus its translation lattice has finite index and the finite-kernel argument gives \(\mathbb Z^2\), excluding infinite \(N_y\) in the second case.

In the third case the forbidden product excludes infinite \(N_y\) for nonabelian \(L\), since \(U\) cannot be a line.
For cyclic \(L\), a free subgroup of rank two in \(N_y\) acting freely on the first tree would preclude a line as the leafless first hull after including its generators in \(E\).
Thus \(N_y\) is finite or virtually cyclic.
The kernel on \(U\) has the same alternatives.
A finite kernel gives virtual rank one and \(\operatorname{Comm}_K(N)=N\).
An infinite kernel has a characteristic cyclic subgroup of finite index by finite generation and the finite permutation count.
The square of a lift of a translation generator centralizes this subgroup and is independent of it by projection to the line, giving virtual rank two.
A generator of the characteristic subgroup translates on the first tree by the pair bound.
For each element commensurating \(N\), powers of that generator and its conjugate commute, and the same holds for the original generator of \(L\).
The commensurator therefore preserves the two axes and has virtual rank at most two, giving finite index over \(N\).
All uses of finite balls occur in hulls already shown to be locally finite.

### Comparisons and limits

The comparisons with [C440](../../claims/Yin_C_A0440_v1.md#statement), [C439](../../claims/Yin_C_A0439_v1.md#statement) and [C640](../../claims/Yin_C_A0640_v1.md#lifting-through-trees) concern the stated actions and stabilizer classes.
The three-sheeted quotient graph has the three independent loop generators and \(t^3\) after collapsing the spanning tree.
The extension is nonsplit by torsion-freeness, and the three induced tree stabilizers have pairwise trivial intersection across factors by the independent abelianization coordinates.
Conjugating by the corresponding translate of \(h\) separates each cyclic stabilizer from itself by free reduction.
Infinite valence precludes a finite cell quotient of any of these pairs with finite vertex stabilizers.
For \(F_2\times F_2\) the second factor has infinite index in its commensurator and the first factor lies in every indicated cyclic commensurator, so both tests fail as asserted.
The [cocompact result of C640](../../claims/Yin_C_A0640_v1.md#finite-extensions-of-cocompact-lattices-in-products-of-two-trees) applies separately.
The pair bound is strictly stronger than the triple bound since three independent copies of \(\mathbb Z\) translating on their three lines give trivial triple stabilizers and infinite pair stabilizers.

I found the source identifications adequate for these uses.
I reused the unchanged inputs at the scopes of [R340](Yin_R_A0340_v1.md#whole-finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R366](Yin_R_A0366_v1.md#formal-vertex-localization) and [R590](Yin_R_A0590_v1.md#finding), checking their applications here.
I accept the external statements at these scopes and checked their applicability without a new full audit of their proofs or a priority assessment.
The argument leaves open the unrestricted finite-extension question and the version assuming only a full triple stabilizer bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C657 v1 statement](../../claims/Yin_C_A0657_v1.md#statement) | Both alternatives and all rank, projective and center-valued assertions with their extra hypotheses, including all three geometric cases. |
| [Finding](#finding) | [C657 v1 argument](../../claims/Yin_C_A0657_v1.md#argument) | Whole argument including normal cores, both localizations, both projective maps, trace conventions, geometric constructions, examples and source applicability. |
| [Finding](#finding) | [C656 v1 statement](../../claims/Yin_C_A0656_v1.md#statement) | Hypotheses, criterion (3) and surjection in (4) as the separate input to the first projective map. |
| [Finding](#finding) | [Tree presentations](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Arbitrary actions without inversions, intersections with a normal core, free subgroups and quotient graphs. |
| [Finding](#finding) | [Regular closures and denominators](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Hierarchy, subgroup agreement, graph formula, finite-index expansions, trace group and the torsion-free matrix description. |
| [Finding](#finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Trivial and actual coefficient systems, condition (H), composite universal property and resolution (8). |
| [Finding](#finding) | [Formal localization](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Heredity and projective surjectivity without injectivity, and the axis and centralizer arguments adapted here. |
| [Finding](#finding) | [Two trees and assembly](../../claims/Yin_C_A0640_v1.md#decision-reviewed-tree-induction) | Point and Cayley tree, finite permutation construction, assembly for finite-index overgroups, induction, hulls and comparison cases. |
| [Finding](#finding) | [Finite generation and hulls](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Finite-index generation, preservation of axes and cocompactness for finitely generated free actions. |
| [Finding](#finding) | [Algebraic projective trace](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the original complex group algebra. |
| [Finding](#finding) | [Integral induction](../literature/BLR08/Yin_U001.md#blr08-u001) | Theorem 1.5(i) with ordinary assembly over the complex numbers. |
| [Finding](#finding) | [Orbit convention](../literature/LR05/Yin_U001.md#lr05-u001) | Proposition 70 and the integral colimit implication on pp. 749–750. |
| [Finding](#finding) | [Center-valued conclusion](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | Theorem 3.7 from the full semisimple projective condition to rectangular kernel traces. |
| [Finding](#finding) | [One class](../../claims/Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex) | Comparison only with the earlier torsion-free lifting hypotheses. |
| [Finding](#finding) | [Tree exchange](../../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | Comparison only with the earlier two-tree hypotheses. |
