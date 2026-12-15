---
author: Yin
---

# Independent review of the common kernel of two families of vertex localizations

## Finding

At 2026-12-15T18:48 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0669_v1.md#statement) and [entire argument](../../claims/Yin_C_A0669_v1.md#argument) of C669 v1 at Git blob `f74765e77200e27bf7ddd9853f8e6676006b0b0e`.
I worked in a separate context and took no part in development or repair.
I received the fixed input, scope and applicable rules without drafts, development discussions, author defenses or earlier verdicts on the candidate.
I checked the argument and its necessary mathematical inputs, including the geometric deductions from C668, and reported my initial finding before consulting independent findings on those inputs.
I then checked their relationships, bindings and applicability.

The proof gives (14)–(22) and the splitting in degree zero over \(K\) under hypotheses 1 and 3, with either alternative in hypothesis 3.
With hypothesis 2 it gives the projective, scalar and center-valued conclusions for \(G\), including (13).
The connected graph applications follow with their stated assumptions, including the case where the two parts are exchanged.
I found no unresolved mathematical premise.
The [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) uses the same canonical group trace and unnormalized matrix trace for all finite rectangular matrices over the complex group algebra.
The result covers the specified groups and leaves the general bounded-torsion question open.

### Rings and generators

One pair from hypothesis 1 bounds the stabilizers of tuples of the whole list and the orders of all finite subgroups of \(K\), since a finite subgroup fixes vertices after subdivision.
An order bound for \(G\) follows by multiplying by the index.
The opposite tree for each chosen vertex group gives its free subgroup of finite index by [C640](../../claims/Yin_C_A0640_v1.md#coefficients-at-a-vertex) and [R590](Yin_R_A0590_v1.md#finding).
The augmented tree sequence gives global dimension at most two on both sides over \(R\).
I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the actual semisimple Artinian closures, subgroup inclusions and finite extension.
The sublist assertion of [C666](../../claims/Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) reviewed in [R617](Yin_R_A0617_v1.md#finding) gives (14), stable flatness and heredity even when a sublist itself has infinite stabilizers of vertex tuples.
Here \(AB\) is used as an \((A,B)\)-bimodule inside \(D\).
The [vertex calculation of C657](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) with [R607](Yin_R_A0607_v1.md#finding) applies to any choice of finite-index free subgroup by passing to its normal core.
This identifies the lists and makes localization to \(D\) a further universal localization.

I checked the [generators and double cosets of C656](../../claims/Yin_C_A0656_v1.md#generators-of-the-thick-subcategory) against [R606](Yin_R_A0606_v1.md#finding) and the [ordinary hearts in C665](../../claims/Yin_C_A0665_v1.md#ordinary-truncations) against [R616](Yin_R_A0616_v1.md#finding).
Each defining matrix has finite support, so only finitely generated free groups are needed to obtain the simple generators.
Trivial subgroups add only invertible scalar matrices.
For a single tree the commensurator orbit hull gives the first test, and projection to that hull puts a power of every elliptic commensurator element in the support.
For a single pair the opposite conjugate intersections of free supports are finite and hence trivial.
In the separate cyclic alternative, a root set for one family is invariant under \(K\), so a conjugate of one of its elements lies in the restricted class precisely when it lies in the original class.
The class stabilizer and the choice of its normal free abelian subgroup consequently agree wherever needed.

A commensurator component has a finite cover by (3) of C665.
In a separate cyclic component the product of the injective right multiplications gives a filtration of its cokernel by the individual cokernels.
After induction each is a summand of a listed cyclic induction by factoring the polynomial for a positive power into distinct linear factors over \(\mathbb C\).
To combine covers in an extension, the pulled-back extension class lifts because the cover of the quotient has projective dimension at most one, killing the second Ext with the kernel of the other cover.
The induced map of extensions is surjective at both ends and hence in the middle.
This proves the finite cover assertion for the entire heart.

### Acyclic modules and the dual test

In (15) the cone attachments split on graded modules, and each map from a shifted finite cone to the union occurs at a finite stage.
Its null homotopy at the next stage makes the Hom complex out of each cone acyclic.
The induced precomposition acts on columns of cohomology by the original matrix, as required for a left action on a complex vector space.
The entries of the inverse column operators thus extend this action to \(A\).
Following attaching differentials uses finitely many basis vectors at strictly earlier stages, giving a directed union of finite cell complexes modulo \(X\).
Each such complex belongs to \(\mathcal T_A\) and its cohomology belongs to \(\mathcal F_A\).
Exactness of filtered colimits and a bounded right resolution of \(A\) give acyclicity after extension both for the quotient and for its individual cohomology modules.

Stable flatness splits the augmented resolution after tensoring it with \(A\) on the right, which proves the unit isomorphism on every \(A\)-module.
The filtration by the degrees of the right resolution has finite width even on \(X_\infty\), so taking cohomology first in the \(X_\infty\) direction gives the unit isomorphism there too.
Thus \(X_\infty\) computes the extension of \(X\).
Below degree \(-1\) its cohomology is at once local and acyclic, and for acyclic \(X\) the connecting map identifies \(H^{-1}(X_\infty/X)\) with \(X\).
These give both assertions of (15).
Images between acyclic modules inherit zero tensor from the source and zero first Tor from the target since second Tor vanishes.
The two exact sequences give kernels and cokernels, and finite presentation makes the identity factor through a finite heart object.
For the unit of a module with zero first Tor, its image has zero first Tor and the tensor of the unit is an isomorphism.
Factoring through the image gives acyclicity of the kernel and cokernel by the same sequences.

The differential for \(Y\) is injective over \(B\) by its invertibility over \(D\).
For a shared support, restriction to the finite-index intersection and averaging put \(Y\) in both thick categories.
Otherwise the double coset test excludes nonzero maps from \(\mathcal P_B\) to \(Y\), hence also from \(\mathcal M_B\) by the covers and (15).
This makes the unit injective.
The [transpose duality in C435](../../claims/Yin_C_A0435_v1.md#transposing-the-presentation) checked in [R377](Yin_R_A0377_v1.md#intrinsic-edges) preserves simplicity and recovers the original module on dualizing twice.
Duality commutes with induction on the two finite free terms.
If the dual were induced from an infinite-index subgroup by C655, dualizing back would contradict the Hom test for the original simple.
Finite-index induction preserves both tests by C665.
Inversion of group elements exchanges sides and preserves \(B\), so the right unit on \(Y^\vee\) is injective too.
This unit is the Ext comparison by the dual presentation, and \(\operatorname{Hom}_R(Y,B)=0\) by inclusion in \(D\).
The exact sequence gives (16) without any equality \(A\cap B=R\).

### Finiteness in the intersection

For (17) an image in a single component from a finite heart object is again in that component.
One takes successive cokernels from the filtration factors and then the kernel of the resulting quotient map, using C665 (6) and the two cyclic comparisons.
Full faithfulness identifies the directed inclusions with actual inclusions in the corresponding component.
On restriction to \(L\) the systems are sums of the selected simples with maps on multiplicity spaces over their endomorphism division rings.
Colimits on those spaces give the union and the quotient in the ambient category \(\mathcal B\) of C665.
At finite commensurator index the ambient restriction has finite length, so a maximal length stage exhausts the union.
Noetherianity over the class stabilizer gives the same conclusion for separately treated cyclic objects.

In a component treated by C665 (2) with \([H_L:L]=\infty\), induction of the union is covered by sums from \(\mathcal P_A^\infty\), and hypothesis 3 excludes shared support there.
This proves the needed vanishing into \(B/R\) for these subobjects by (16).
For a single generator the pullback argument following C665 (4) makes the union projective in \(\mathcal B\), so its induction splits off such a sum.
Finitely many elements suffice to generate its extended module and involve only finitely many summands of the split inclusion.
Every other coordinate map vanishes after extension, and the injective unit on its target forces it to vanish already over \(R\).
For a filtration of \(P\), the intersections \(Z_i\) are kernels in \(\mathcal M_A\).
The inclusion \(Z/Z_i\subseteq P/P_i\) and (15) give zero first Tor with \(B\), so \(B\otimes_R Z_i\) embeds in \(B\otimes_R Z\).
It has zero tensor with \(D\), so the [hereditary finiteness observation](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) applies on the left over \(B\).
The successive extended quotients are finitely presented by right exactness, reducing (17) to the single factors.

For (18) the resolution extending to \(B\) stays acyclic upon further extension to \(D\) because it can instead be extended through \(A\).
By (14) extension of a right resolution of \(A\) to \(B\) resolves \(AB\).
Heredity of \(B\) makes the first Tor map for \(AB\subseteq D\) injective.
This kills the first Tor with \(A\) of \(U\), hence of the image of \(Z\) in \(U\), which also has zero tensor with \(A\).
The kernel therefore lies in \(\mathcal M_A\) and the unit calculation places it in \(\mathcal M_B\).

For (19) the difference map onto \(A+B\) has kernel the diagonal \(S=A\cap B\).
The two extended projective resolutions of \(Z\) split by acyclicity, and \(A+B\subseteq D\) kills Hom from \(Z\).
The resulting Hom and first Ext vanishings for \(S^{(I)}\) identify the first Ext into \(R^{(I)}\) with Hom into \((S/R)^{(I)}\).
On the intersections with the component filtration of \(C\), the successive subobjects either are finitely generated or have zero Hom to \(B/R\) as proved above.
Deleting the finitely many coordinates used on a submodule lets the remaining map descend to the quotient.
Induction thus gives finite support for each such Hom and first Ext class.
Perfection of \(C\) and vanishing of third Ext give the same support conclusion for second Ext by restriction from \(C\).
Inclusions of coordinate subsums split, so the resulting comparisons with the filtered colimits on free terms are also injective in every degree.
The finite degree filtration extends these comparisons to the finite based subcomplexes of the enlarged resolution by the long exact sequences.
The inclusion of \(Z\) as a derived summand consequently factors through one finite free complex, proving perfection.

In (20) the finite covers make the images \(I\) directed under sums and exhaustive.
Each image has zero first Tor with \(B\) by its inclusion in \(X\), so its presentation kernel has finitely presented extension by the hereditary observation.
Now (17) puts the kernel and then \(I\) in \(\mathcal F_A\).
Each listed element dies in the extended module at a later stage since the colimit tensor is zero.
One common stage suffices for the finite list, and (18) and (19) give the required perfect submodule.

### Fractions and splitting

Ordinary truncations preserve the intersection, and its heart is the perfect part of \(\mathcal M_0\) by (15) and finite presentation of perfect modules.
I checked [Blumberg, Gepner and Tabuada, arXiv v4, Proposition 5.14](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35) at \(\kappa=\omega\) for the fully faithful exact inclusion of small stable categories.
The [Stacks Project, Lemma 13.6.6](../../literature/pdf/The26b/05RA--20261215.html#05RG) and [Definition 13.6.7](../../literature/pdf/The26b/05RA--20261215.html#05RI) give the denominators with cone in the full triangulated subcategory.
The construction preceding [Lemma 4.27.2](../../literature/pdf/The26b/04VB--20261215.html#04VD) gives exactly \(X\to Y'[i]\leftarrow Y[i]\), and idempotent completion preserves these Hom groups.

After discarding the zero generators, the unit embedding of \(Y\) kills the connecting map from \(H^{-1}(C)\), giving (22).
The negative truncation belongs to the common kernel, and the nonnegative truncation shifted by \(i<0\) receives no nonzero map from a module.
For \(i=0\) both arrows factor through \(Z\) by ordinary truncation, and \(Y\to Z\) already has cone in \(\mathcal C\).
The kernel of the opposite unit on \(Z\) is perfect and killed by both derived extensions by (18) and (19).
Mixed numerators and numerators giving zero after extension factor through this kernel.
For surjectivity the first Tor of \(Q_Y\) with \(A\) reduces by (14) and the extended resolution to the kernel of the differential on \(AB\), zero by inclusion in \(D\).
Modulo \(Y\) the given adjoint map thus lands in the common acyclic kernel of (18).
By (20) its finite generating images lie in a perfect common acyclic submodule.
Taking the preimage supplies the denominator, whose inverse after extension is induced by inclusion and multiplication.
The resulting comparison in (21) therefore preserves composition within each side.

For each positive generator its support acts freely on its chosen negative tree, by torsion-freeness and finiteness of the pair stabilizers.
This is the hypothesis of [C667 (23)](../../claims/Yin_C_A0667_v1.md#statement) checked in [R618](Yin_R_A0618_v1.md#finding).
Over \(B_j\), every \(D\)-acyclic module has zero first Tor with \(B\) by heredity and \(B\subseteq D\).
For a simple \(M\) the kernel and cokernel of the unit are \(B\)-acyclic, hence \(D\)-acyclic, and the kernel is finitely presented by the hereditary observation.
If the extension survives, the unit embeds \(M\).
For a subobject \(U\) of the extension in \(\mathcal E_B\), restriction is \(D\)-acyclic by stable flatness and \(U\cap M\) is the kernel of its map to the unit cokernel.
This intersection is finitely presented over \(B_j\), so simplicity in \(\mathcal E_{B_j}\) makes it zero or \(M\).
In the zero case the quotient of the unit cokernel by \(U\) remains \(D\)-acyclic, so tensoring embeds \(U\) into zero.
In the other case \(M\) generates the extension.
This proves preservation of finite semisimplicity, and the same proof with the families exchanged gives the reverse maps on both blocks.

### Descent, boundedness and projective classes

Hypothesis 2 makes each transported free subgroup commensurable with a listed one on the indicated side.
Intersecting the transported support with that listed group gives finite index in the support, so restriction and averaging recover the transported generator as a summand of a finite sum of listed generators.
Thus restriction and induction preserve the relevant pairs of thick categories.
Truncations in \(\mathcal C_G\) are summands of the inductions of the restricted truncations, proving their perfection and membership.
The unit, counit and averaging section are natural for the inverted arrows and their inverses, and the adjunction identities persist on the quotients and their retracts.
Adjunction gives negative Hom vanishing.
For the reverse map, naturality gives \(fbf=\epsilon_Y\operatorname{Ind}((\operatorname{Res} f)b_0(\operatorname{Res} f))\sigma_X=f\).

The shift inequalities give orthogonality also after extensions and retracts.
Associativity of extensions permits sorting successive factors.
The only boundary that can survive has \(j=-1\) and \(i=0\).
For that boundary \(u\) and reverse \(b\), the idempotents \(bu,ub\) split off isomorphic summands and the complementary boundary vanishes.
The remaining two factors can be put in order, reducing the number of inversions.
For the resulting triangle \(P\to E\to N\to P[1]\), both \(\operatorname{Hom}(P,N)\) and \(\operatorname{Hom}(P[1],N)\) vanish.
Hence an idempotent on \(E\) induces unique compatible idempotents on \(P,N\).
Splitting the first arrow and taking the direct sum of its two cones realizes the resulting retract triangles.
This gives boundedness by the finite shift ranges without requiring ordinary truncations of \(\mathcal T_G\).

I checked [Burklund and Levy, arXiv v1, Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) for the identities on the two small idempotent-complete stable categories.
They generate and are fully faithful on the hearts, giving both first negative vanishings.
I checked [BGT13, Propositions 5.13–5.15](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35), [Definition 8.1 and pp. 52–53](../../literature/pdf/BGT13--arxiv-v4.pdf#page=52) and [Theorem 9.8](../../literature/pdf/BGT13--arxiv-v4.pdf#page=58) for localization with the completed quotient.
Exactness gives \(K_{-1}(\mathcal T_G)=0\).
The [cokernel injection of C424](../../claims/Yin_C_A0424_v1.md#a-localization-observation) with [R366](Yin_R_A0366_v1.md#formal-vertex-localization) applies to the combined list over \(\Gamma\).
The localization at all its conjugates over \(R\) is a further localization of a hereditary graph ring.
The [crossed product calculation of C657](../../claims/Yin_C_A0657_v1.md#inverting-all-the-conjugate-lists) therefore gives heredity by finite-index averaging and the final universal localization to \(D_G\).
Only the second projective surjection of that calculation is needed here.
By [two-tree assembly](../../claims/Yin_C_A0640_v1.md#two-tree-assembly) and the [induction and trace checks in R590](Yin_R_A0590_v1.md#ordinary-induction-assembly-and-trace), finite subgroup classes generate, and the actual semisimple closure gives the center-valued assertion.
Their traces have denominators dividing the subgroup orders, and the averaging projections realize the reciprocals, giving exactly \(\ell(G)^{-1}\mathbb Z\).
Taking the overgroup to be \(K\) gives the assertions there.

### Geometric applications and source limits

I checked [C668 v1](../../claims/Yin_C_A0668_v1.md#argument) at Git blob `d01493f14c83c39351f01d4b26fa763a45a6ff51` and subsequently verified the same input in [R619](Yin_R_A0619_v1.md#finding).
For (11) I checked [Monod and Shalom, author version, Theorem 4.1](../../literature/pdf/MS04--author.pdf#page=22) and the conventions on pp. 1–2 and 26.
The finite kernel is removed on its fixed subtree, and the product of projection closures has compact open stabilizers, dense individual projections of the discrete image and compact quotient with the invariant probability constructed there.
Two elementary target actions would make a nontrivial free commutator elliptic on both trees after passage to finite index.
Extension of a non-elementary action through one factor makes the associated slice stabilizer elliptic, forcing its nonabelian free subgroup to act freely on the other tree.
This forces the other direction, and the locally finite axis hull and finite-index count in a virtually free stabilizer give the reverse elliptic inclusions.

For a nonabelian support with \([H_L:L]=\infty\), the opposite axis hull has finite quotient by \(L\), so its vertex stabilizer in \(H_L\) is infinite and supplies a translation \(t\) on the original tree.
The product construction works for any \(a\) in the commensurator since every first hull stabilizer contains a finite-index intersection of conjugates of \(L\) acting cocompactly on the opposite hull.
A first hull reduced to a line would give the forbidden direct product already in \(\langle L,t,a\rangle\) by the finite conjugacy count of C668.
The two branching directions therefore propagate along every edge by (11), with the original colors fixed by projection.
If \(a\) is elliptic on a positive tree, a positive power belongs to \(L\).
Every nonidentity element of \(L\) translates on every negative tree, excluding opposite commensurability.
For finite commensurator index the power condition is immediate.
For cyclic supports the axis vertex stabilizer is finite or virtually cyclic since two free generators preserving orientation would centralize a common power and give the forbidden product.
The virtual rank and second index calculation of C657 applies to each such subgroup, and conjugation and passage to roots leave the tests valid throughout the union.
This verifies the second option of hypothesis 3.
A tested branching product would give a bipartition of the graph of conjugate actions, so the case of C668 with no tested subgroup applies whenever this graph is nonbipartite.
For a connected bipartite graph the coset action preserves or exchanges the parts, and transport of stabilizers by conjugation gives hypothesis 2.

For C640, C656, C657, C665, C666 and C667 I reproduced the candidate hashes in the respective findings by restoring the initial selections and omitting the later decisions in memory.
This did not reproduce the C655 hash in [R605](Yin_R_A0605_v1.md#finding).
I compared the mathematics recorded in R605 with [C655 v1](../../claims/Yin_C_A0655_v1.md#statement) at Git blob `24538b9ac507faad6fa8df07a9b32f96b7d11cb9` and rechecked the inducing pair and both restriction tests directly.
The normalized diagram splits by irreducible supports, and simplicity forces one orbit with cocompact stabilizer on the selected support.
A nonzero map to or from a further induction would identify that support with one having finitely many orbits under the smaller subgroup by the graph projections, impossible at infinite index.
The finite coordinate restriction of the resolution then detects any unit kernel element in an object of the smaller length category, excluded by adjunction.
I found no discrepancy affecting these uses.

I used the [Neeman and Ranicki source inspection](../literature/NR01/Yin_U001.md#first-tor-vanishing) for multiplication and first self-Tor, with higher vanishing justified separately by heredity or C666.
The [coset and adjunction checks in R618](Yin_R_A0618_v1.md#source-coverage-and-limits) apply with arbitrary ambient groups and finite index for the averaging section.
I accept the stated external inputs at their checked scopes and found no outstanding attribution issue for these applications.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C669 v1 statement](../../claims/Yin_C_A0669_v1.md#statement) | Both alternatives, all group and tree hypotheses, (13)–(22), the splitting and the connected graph applications. |
| [Finding](#finding) | [C669 v1 argument](../../claims/Yin_C_A0669_v1.md#argument) | Whole proof including arbitrary modules, finite support, both bounded structures, the quotient comparison, finite extension and the geometric criteria. |
| [Finding](#finding) | [C665 v1](../../claims/Yin_C_A0665_v1.md#statement) | Both tests, finite-index changes, projectivity in the commensurator category, induced maps, ordinary hearts and the limitation of (10). |
| [Finding](#finding) | [C666 v1](../../claims/Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) | Both products of sublists, inclusions, heredity and stable flatness without valence bounds. |
| [Finding](#finding) | [C667 v1](../../claims/Yin_C_A0667_v1.md#statement) | Semisimplicity (23) on one opposite tree for each induced simple. |
| [Finding](#finding) | [C668 v1](../../claims/Yin_C_A0668_v1.md#statement) | Elliptic set matching, the orbit count, exclusion of a line, cyclic tests and the case with no tested branching product. |
| [Finding](#finding) | [C656 v1](../../claims/Yin_C_A0656_v1.md#statement) | Generation, double cosets, commuting powers, the cyclic hearts and power splitting. |
| [Finding](#finding) | [C655 v1](../../claims/Yin_C_A0655_v1.md#statement) | The inducing pair and both tests for every infinite-index subgroup, square presentations and length. |
| [Finding](#finding) | [C435 v1](../../claims/Yin_C_A0435_v1.md#transposing-the-presentation) | Exact first Ext duality and the linear anti-involution. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimple actual closures, subgroup properties, finite extension and rank conventions. |
| [Finding](#finding) | [C640 v1](../../claims/Yin_C_A0640_v1.md#coefficients-at-a-vertex) | Finite permutation construction and the two-sided global dimension bound. |
| [Finding](#finding) | [C640 v1 finiteness](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | Hereditary finiteness and exact abelian subcategories for embedded rings. |
| [Finding](#finding) | [C640 v1 assembly](../../claims/Yin_C_A0640_v1.md#two-tree-assembly) | Ordinary assembly for the pair and finite-index overgroup, finite subgroup induction and both trace conclusions. |
| [Finding](#finding) | [C657 v1](../../claims/Yin_C_A0657_v1.md#vertex-and-graph-localizations) | Free subgroup lists, composite localization, crossed products, final hereditary surjection and cyclic commensurators. |
| [Finding](#finding) | [Neeman and Ranicki](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the multiplication isomorphism and first self-Tor. |
| [Finding](#finding) | [Blumberg, Gepner and Tabuada](../../literature/pdf/BGT13--arxiv-v4.pdf#page=35) | Propositions 5.13–5.15, Definition 8.1 and Theorem 9.8 for the quotient and nonconnective localization. |
| [Finding](#finding) | [Stacks, 05RG](../../literature/pdf/The26b/05RA--20261215.html#05RG) | The multiplicative system of maps whose cones belong to the full triangulated subcategory. |
| [Finding](#finding) | [Stacks, 05RI](../../literature/pdf/The26b/05RA--20261215.html#05RI) | Quotient by that multiplicative system. |
| [Finding](#finding) | [Stacks, 04VD](../../literature/pdf/The26b/04VB--20261215.html#04VD) | Left fractions and their description preceding the lemma. |
| [Finding](#finding) | [Burklund and Levy](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3 for both identity functors with bounded structures. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#a-localization-observation) | Cokernel injection, exact sequence and hereditary consequence for universal localization. |
| [Finding](#finding) | [Monod and Shalom](../../literature/pdf/MS04--author.pdf#page=22) | Theorem 4.1 and conventions on pp. 1–2 and 26 for the matching used from C668. |
