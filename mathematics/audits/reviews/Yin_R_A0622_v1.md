---
author: Yin
---

# Independent review of the nonabelian condition for one tree

## Finding

At 2026-12-15T18:59 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0671_v1.md#statement), [argument](../../claims/Yin_C_A0671_v1.md#argument) and [examples](../../claims/Yin_C_A0671_v1.md#examples-and-scope) of C671 v1 at Git blob `25ca64e5900c40679e13d96dc37eb77791fe90a0`.
I worked in a separate context and took no part in development or repair.
I received the fixed input, scope, research objective and governing rules without drafts, development discussion, author defenses or a prior review verdict.
I reconstructed the argument and reported my initial finding before consulting earlier independent findings on its inputs.
For [R606](Yin_R_A0606_v1.md#finding), [R607](Yin_R_A0607_v1.md#finding) and [R616](Yin_R_A0616_v1.md#finding) I reproduced the recorded C656, C657 and C665 blob hashes in memory by omitting the later decision and restoring the initial selection in each file.
I checked the relationships, bindings and applicability of the findings used below.

Condition (1) suffices for closure under ordinary truncations and both assertions of (2) without a torsion bound.
The bounded-order hypothesis gives (3) and the ring conclusions, and the respective additional hypotheses give (4) and the center-valued conclusion.
Both distinctions in the examples hold.
These conclusions establish the [A0005 assertion](../../tasks/Yin_T_A0005_v1.md#contract) for the groups covered by (4), leaving the general question open.
This review makes no Task completion finding.

### The geometric test and the two cyclic cases

Passing to further powers accounts for every finite-index intersection, even for nonnormal subgroups.
Thus the elliptic description of \(\mathscr X\) is equivalent to the definition, and the set is invariant under conjugation, positive powers and passage to commensurable infinite cyclic subgroups.
Let \(L\) fix \(x\) and let \(p\) be its projection onto the axis of a translation \(h\) commensurating \(L\).
Move the test segment by a power of \(h\) into \([p,h^np]\) for a sufficiently large \(n>0\).
Its pointwise stabilizer is conjugate to the original one and contains \(L\cap h^n Lh^{-n}\), which fixes the path from \(x\) to \(h^nx\).
If \(L\) is nonabelian, every finite-index subgroup of \(L\) contains powers of two distinct free generators, so cannot be cyclic or virtually cyclic.
This also covers the single-edge test.

I checked the [hull calculation of C665](../../claims/Yin_C_A0665_v1.md#the-graph-case) with [R616](Yin_R_A0616_v1.md#graphs-of-virtually-free-groups).
For \(N=\operatorname{Comm}_K(L)\) each vertex of the hull of \(Nx\) is fixed by the intersection of \(L\) with two translates by conjugation in \(N\).
This intersection has finite index in \(L\), and its intersection with a free finite-index vertex subgroup is still nontrivial and finitely generated.
In the free Cayley tree the hull of its axes is preserved by its commensurator and has finite quotient by the subgroup, using the paths of a finite generating set.
Freeness on one vertex orbit then bounds the index in the commensurator.
This gives the other finite index for the stabilizer in \(N\), without a uniform bound or a local finiteness assumption.
Projection of a fixed vertex onto the hull and persistence of translations under powers give (5).
Since \(N\) has finite index in \(\operatorname{Comm}_G(L)\), (1) gives precisely the condition on elements there for nonabelian \(L\).
The hull itself supplies the tree hypothesis for each nontrivial support.

For \(h\in K\cap\mathscr X\) translating, every element of the pointwise kernel on its axis inside \(N(h)\cap K\) centralizes some nonzero power of \(h\).
Indeed the two commensurating exponents are equal by their signed shifts.
If this kernel were not virtually cyclic, it would meet a conjugate of a chosen free subgroup in a free group of rank at least two.
A common multiple for two free generators gives a translating power of \(h\) centralizing their subgroup, contradicting (1) after transport by \(K\).
The [line calculation of C657](../../claims/Yin_C_A0657_v1.md#allowing-products-of-two-lines) now gives \(h\in\mathscr X_1\).
A finite kernel gives virtual rank one.
For an infinite virtually cyclic kernel there are only finitely many subgroups of a fixed finite index by finite generation and the permutation actions of that degree.
Intersecting those of the index of a cyclic subgroup gives a characteristic infinite cyclic subgroup, centralized by the square of a lift of a generator of the translation image.
This square has nonzero shift, so it and a generator of the characteristic subgroup generate a direct product of finite index.

For (7) the same conjugator puts a power of \(b\) into a vertex stabilizer and a power of \(a\) into \(K\).
The conjugated power of \(a\) still belongs to \(\mathscr X_2\) and must therefore also be elliptic.
The conjugated power of \(b\) commensurates the cyclic subgroup generated by that of \(a\), so (5) gives (7).
Commuting powers between the parts would now force commensurability and equal membership.

For (6) virtual rank one gives equality by commensurability.
In rank two the lattice \(B\) in \(K\) cannot fix a vertex, since its intersection with a free finite-index vertex subgroup would be abelian of rank two.
If every element were elliptic the finite generating set and its pairwise products would force a common fixed point.
Thus \(B\) preserves the axis \(S\) of a translation, acts on it by shifts and has infinite cyclic kernel \(C\).
Every element of \(Q=\operatorname{Comm}_K(B)\) preserves \(S\) by taking a power of the conjugate translation in \(B\).
For its pointwise kernel \(P\) and \(k\in P\), intersecting \(B\cap kBk^{-1}\) with \(P\) gives \(C\cap kCk^{-1}\) of finite index in both cyclic groups.
Hence \(C\le P\) and \(P\) commensurates \(C\) in a single virtually free vertex stabilizer.
The same commensurator calculation gives \([P:C]<\infty\).
The line calculation gives virtual rank two for \(Q\), so the intersection of \(B\) with a free abelian finite-index subgroup has full rank there.
This yields \([Q:B]<\infty\), and \(Q=\operatorname{Comm}_G(N(a))\cap K\) gives (6).

### Combining the categories

I checked [C656 (5)–(7)](../../claims/Yin_C_A0656_v1.md#generators-of-the-thick-subcategory) with [R606](Yin_R_A0606_v1.md#free-subgroups-and-generation).
Finite support and elimination in the smaller division ring reduce each matrix to a finitely generated free group.
The length filtration and the induced simple descriptions supply exactly the thick generators, with characters at cyclic supports.
Trivial free subgroups give only invertible scalar matrices, including the case of a zero cone category.

For nonabelian supports and those from \(\mathscr X_2\) the [presentations of C665](../../claims/Yin_C_A0665_v1.md#projectives-and-finite-presentations) apply by the two conditions just verified.
As checked in [R616](Yin_R_A0616_v1.md#projectives-inside-the-commensurator), every object is covered by a finite sum of C665 (3) and has a finite resolution by summands of such sums.
Induction is exact by the coset basis, so the resulting objects are perfect and lie in \(\mathcal T_\Phi\).
Averaging through the intersection of commensurable supports recovers the required generators for any choice of representatives.
In the [comparison of C665](../../claims/Yin_C_A0665_v1.md#comparison-between-the-enlarged-categories) a map out of a simple lifts through induction from a finitely generated \(B\le L\cap H_A\) by finite presentation, with \(A\) the transported target support.
The target condition on elements gives \([B:B\cap A]<\infty\) by the fixed point argument.
The two tests of C665 (2) then exclude both possible infinite indices, leaving only the identity orbit for the same representative.
This comparison requires no hypothesis on other cyclic classes.

For \(\mathscr X_1\), powers in a finite-index abelian subgroup of \(N(b)\) prove transitivity of commuting powers through \(b\).
For related elements their cyclic commensurators are commensurable, since a finite-index abelian subgroup of either contains a power of the other element.
Thus \(N(a)\le B_a\le\operatorname{Comm}_G(N(a))\), and (6) gives the needed rank bound.
The [cyclic construction in C656](../../claims/Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) and [its Hom calculation](Yin_R_A0606_v1.md#hom-groups-for-the-additional-hearts) use only this restricted invariant set.
Every factor \(c-\lambda\) of the central products has \(c\) in that set, and splitting \(t^n-\lambda^n\) for \(\lambda\ne0\) gives the two cone inclusions by taking powers into the original family or into the normal abelian subgroup.
A finite orbit for the group element of a factor in a different double coset would give an element of this same set with commuting powers with both representatives after transport.
Transitivity forces the identity double coset of the same class, so induction gives exactly the original maps.

Between a nonabelian component and such a cyclic class I checked [C665's separate comparison](../../claims/Yin_C_A0665_v1.md#the-separate-cyclic-alternative) with [R616](Yin_R_A0616_v1.md#maps-and-ordinary-truncations).
The intersection with the cyclic class stabilizer is trivial or cyclic of infinite index on the nonabelian side, so the coefficient torsion and torsion-free quotient give zero Hom from the cover.
In reverse a supported eigenvector gives an eigenvector for a power in the nonabelian support, excluded by restriction to its infinite-index cyclic subgroup.

For \(L=\langle a\rangle\) from \(\mathscr X_2\), a nonzero eigenvector of \(c\in\mathscr X_1\) on an induction from \(H_L=N(a)\) would have finite nonempty invariant coset support.
It would put a conjugate of a positive power of \(c\) in \(N(a)\), contradicting (7).
Thus the factors of every cyclic class annihilator act injectively, and adjunction kills maps out of that class.
Conversely an eigenvector for \(a\) on an induction from \(B_b\) would put a conjugate of a power of \(a\) in \(B_b\).
Since \(b\in B_b\) and \(B_b\) is virtually abelian this contradicts separation by commuting powers.
The character cover from \(L\) and adjunction therefore give zero Hom in the remaining direction.
This argument needs no extension group comparison.

The finite sums consequently have componentwise kernels and cokernels.
In the [filtration argument of C665](../../claims/Yin_C_A0665_v1.md#ordinary-truncations), projecting to the final target layer handles a one-layer source, and quotienting by the image of the penultimate source term handles longer sources.
The two inductions bound the kernel and cokernel filtration lengths by those of source and target respectively.
Splicing extensions and taking cohomology of cones thus give a thick category, equal to \(\mathcal T_\Phi\) by the generators and ordinary truncation triangles.
Its bounded ordinary structure and the identity functor give \(K_{-1}=0\).
I checked the [cokernel injection of C424](../../claims/Yin_C_A0424_v1.md#a-localization-observation) with [R366](Yin_R_A0366_v1.md#the-map-out-of-the-cokernel).
Splitting idempotents of sums of the quotient generator gives a section on projective classes of scalar extension to the universal localization.
Exactness for the completed quotient therefore gives the surjection in (2) without assuming stable flatness.

### The ring and trace conclusions

I checked [C657](../../claims/Yin_C_A0657_v1.md#inverting-all-the-conjugate-lists) with [R607](Yin_R_A0607_v1.md#finding).
For every finite \(F\le G\), \([F:F\cap K]\le [G:K]\), so bounded orders in \(K\) give bounded orders in \(G\).
The graph calculation gives \(d(K)=\ell(K)\) before restricting to the normal core, and finite-index transfer gives the semisimple Artinian equality \(D_G=R_G\).
Each intersection of a conjugate free subgroup with the core has finite index in that free subgroup and in the corresponding core stabilizer.
Every original vertex orbit is represented in the restricted action, so taking further powers preserves \(\mathscr X\) in both directions.
Conjugation by \(K\) preserves ellipticity, hence (1) passes to all the new subgroups.
Apply (2) to this new family for the first projective map.
No identification of the two formal localizations is needed.
The graph ring has a length-one bimodule resolution split on each side with terms induced from semisimple coefficients.
Localization at the remaining conjugates preserves heredity, and the finite crossed product does so by averaging.
Since \(\Gamma_\Phi\to D_G\) is a universal localization of this hereditary crossed product, C424 (2) gives surjectivity of the second map on \(K_0\) and hence (3).

I checked the [trace argument of C657](../../claims/Yin_C_A0657_v1.md#obtaining-the-trace-assertion) against [R607](Yin_R_A0607_v1.md#traces-and-source-checks) and its source records.
In the torsion-free case [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) gives integer trace on matrix idempotents over the original group algebra.
By (3) and the dimension group identity this gives \(d(G)=1\), making \(D_G\) a division ring with projective classes generated by the unit.
Under the ordinary assembly assumption [BLR08, Theorem 1.5(i)](../literature/BLR08/Yin_U001.md#blr08-u001) with the [LR05 convention and implication](../literature/LR05/Yin_U001.md#lr05-u001) gives integral induction to \(K_0(\mathbb CG)\) since \(\mathbb C\) is regular and all finite orders are units.
Composition gives (4) on classes.
Each finite subgroup contributes traces in the reciprocal lattice of its order and realizes the reciprocal by averaging.
The reciprocals generate \(\ell(G)^{-1}\mathbb Z\) by choosing orders realizing the maximal prime powers and applying Bézout's identity, with the trivial group supplying one.
The dimension group uses every finite rectangular matrix and the unnormalized matrix trace in A0005.
Both cases give the full semisimple projective hypothesis of [KLS17, Theorem 3.7(2)](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis).
The kernel over \(D_G\) splits, so extension to affiliated operators preserves it and the finite-subgroup projectives give the claimed center-valued traces without using the unresolved general \(G_0\) implication.

### The examples

The HNN vertex group in \(B\) embeds and is torsion-free, while \(P\) has unique coordinates in the two cyclic factors by the inversion action.
Finite subgroups fix a vertex by the center of the finite orbit hull and absence of inversions, giving torsion-freeness of \(B\) and of \(G\).
The two parity representatives generate the displayed decomposition of \(K\) by rewriting.
In its reduced words \(u^{-i}pu^j\) between successive \(B\)-letters is nontrivial by parity when \(i\ne j\), and otherwise by \(p\ne1\).
This gives injectivity.
The change from \(u^2,v\) to \(b,v\) is unimodular, so the proposed loop presents \(P_0\).
The edge test applies throughout.
The ratio \(3^n/2^n\) rules out commuting positive powers of \(a,t\).
Both elements belong to \(N(a)\), which would be contained in the class stabilizer if the whole relation were an equivalence.
This excludes the uniform class alternative.
The conjugate \(bv^{-2}\) belongs to \(\mathscr X\) and centralizes \(b\), but its \(v\)-coordinate excludes every positive power from \(\langle b\rangle\).
This excludes the uniform condition on elements.
The original free product also has free vertex groups by using the cyclic HNN presentation of \(P\), so the graph calculation applies directly to \(G\).
In the amalgam example, distinct incident edge cosets give conjugates of the common free factor with trivial intersection by free product normal form.

For the arithmetic example I checked [C410](../../claims/Yin_C_A0410_v1.md#conclusions) with [R352](Yin_R_A0352_v1.md#tree-exchange-family) and [C665 (10)](../../claims/Yin_C_A0665_v1.md#an-ordinary-image-which-survives-division-closure) with [R616](Yin_R_A0616_v1.md#the-obstruction-for-the-arithmetic-exchanges).
The same whole vertex stabilizers are used on the subdivided first tree.
Local finiteness makes same-direction stabilizers commensurable, so a finite segment retains a finite-index nonabelian subgroup.
A nontrivial element of an original second-tree stabilizer translates on the first tree by pair freeness and belongs to \(\mathscr X\) by exchange.
It commensurates the first-tree stabilizer and violates (1).

Conversely any translation \(h\) under consideration fixes a vertex \(y\) on the subdivided second tree, since only an exchange can make a conjugate power elliptic on the first.
If \(k\) fixes its first axis pointwise, then \(h^jkh^{-j}\) sends a fixed pair \((x,y)\), with \(x\) on that axis, into \(\{x\}\) times a fixed finite sphere.
Pair stabilizers remain finite on subdivision by the endpoint permutation actions.
Two conjugates coincide, so \(k\) centralizes some positive power of \(h\).
By [C424](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) and [R366](Yin_R_A0366_v1.md#cyclic-denominators), the eigenvalue ratio has infinite order, so every such power has the same two eigenlines and the same diagonal centralizer in \(K\).
The pointwise stabilizer is consequently abelian inside a free vertex group, hence cyclic or trivial.
Nevertheless the ordinary cokernel of C665 (10), the degree-zero cohomology of its cone, has derived Euler characteristic \((d-2)^2/2>0\) over \(D_G\) for tree degree \(d=q+1\ge4\), whereas all the defining cones die there.
This disproves the proposed relaxation for ordinary truncations alone.

### Sources and limits

I checked the [tree presentation of C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) with [R341 v2](Yin_R_A0341_v2.md#whole-finding) and [DW13, arXiv v3, pp. 24–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=24).
Examples 3.11–3.12, Remark 3.13(ii), the coset model, Lemma 3.17, Theorem 3.19 and Corollary 3.20 give the graph presentations, normal forms and free subgroup criterion, allowing infinite quotient graphs.
I checked the attribution to Serre of the axis and finite generating set criteria in [Kat16, Proposition 2.4, p. 84](../../literature/pdf/Kat16--rims.pdf#page=3).
The local proofs use inversion-free simplicial actions.

For the commensurator calculation I checked [Kapovich and Myasnikov, KM02, arXiv v1, Definition 8.6 and Proposition 8.9, pp. 21–22](https://arxiv.org/pdf/math/0202285v1#page=22) with the [finite alphabet convention on p. 2](https://arxiv.org/pdf/math/0202285v1#page=2).
This identifies the result for a nontrivial finitely generated subgroup of a finite-rank free group.
The hull proof in C665 covers arbitrary rank directly.
I also checked [de la Harpe and Weber, dlHW14, Proposition 2(vi), p. 66](https://www.numdam.org/item/10.5802/cml.13.pdf#page=3) for malnormality of either factor in a free product.
This covers the two-edge example and also explains the rank reduction for KM02, since a finite generating set lies in a finite-rank free factor and any element commensurating the resulting infinite subgroup must lie in that factor.
These two references supply attribution for locally proved steps.

I checked [Web16, author text, Lemma 4.3.7(1),(3), p. 58](../../literature/pdf/Web16--author.pdf#page=65) for adjunction and transitivity along unital ring maps, with no group finiteness requirement.
I checked and accept [BL23, arXiv v1, Theorem 1.3, p. 2](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) with the conventions on pp. 4 and 8.
The identity of the essentially small idempotent-complete stable category generates its target and is fully faithful on its heart.
I reused the earlier source checks at their indicated scopes and found no unresolved mathematical dependency or outstanding identification for these uses.
I did not conduct a fresh full audit of external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0671_v1.md#statement) | All tree and subgroup quantifiers, the geometric criterion, ordinary truncations, (2)–(4) and the conditional center-valued assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0671_v1.md#argument) | Whole proof including (5)–(7), both classes, all maps between induced modules, the core, both localizations and trace hypotheses. |
| [Finding](#finding) | [Examples and scope](../../claims/Yin_C_A0671_v1.md#examples-and-scope) | The two uniform alternatives, the amalgam and the failure of ordinary truncations under the entire-axis test. |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre presentation for arbitrary trees without inversions, subgroups and free actions. |
| [Finding](#finding) | [C665](../../claims/Yin_C_A0665_v1.md#the-graph-case) | Hull stabilizers, component presentations, maps, fixed points, finite filtrations and bounded ordinary structure. |
| [Finding](#finding) | [C656](../../claims/Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) | Generators (5)–(7), criterion (3) on the restricted set, class stabilizers, central products and mixed maps. |
| [Finding](#finding) | [C657](../../claims/Yin_C_A0657_v1.md#allowing-products-of-two-lines) | The line calculation, graph denominators, core, formal and actual crossed products, heredity, projective classes and trace consequences. |
| [Finding](#finding) | [C410](../../claims/Yin_C_A0410_v1.md#conclusions) | All arithmetic parameters, the two actions, exchange, pair stabilizers and torsion-freeness. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) | Eigenlines and unchanged abelian centralizers of nonzero powers in the componentwise subgroup. |
| [Finding](#finding) | [C665 (10)](../../claims/Yin_C_A0665_v1.md#an-ordinary-image-which-survives-division-closure) | The specified vertex family and the ordinary cokernel obstruction for each arithmetic exchange. |
| [Finding](#finding) | [C424 (2)](../../claims/Yin_C_A0424_v1.md#a-localization-observation) | Cokernel injection and the hereditary case without assuming stable flatness. |
| [Finding](#finding) | [BL23](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3 for the identity with the bounded ordinary structure. |
