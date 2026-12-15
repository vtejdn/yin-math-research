---
author: Yin
---

# Independent review of projective generators over a commensurator and the failure of ordinary truncations

## Finding

At 2026-12-15T18:23 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0665_v1.md#statement) and [argument](../../claims/Yin_C_A0665_v1.md#argument) of C665 v1 at Git blob `455368a2bb9f4ad73c46eae0291c19a5ac977a5e`.
I worked in a separate context with no role in development or repair.
I received the fixed input, scope, research objective and governing rules without drafts, development discussion, author defenses or a previous verdict on this candidate.
I reconstructed the argument and reported my initial finding before reading earlier independent findings on its inputs.
I checked those findings against their actual relationships, bindings and mathematical uses.

Both alternatives give (1) and closure under ordinary truncations.
The graph application and the obstruction for every specified arithmetic exchange also follow.
The obstruction concerns the ordinary truncations for two particular thick subcategories.
It gives no failure of projective surjectivity or of the rank assertion.
The [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) concerns all bounded-torsion groups and every finite rectangular matrix, with unnormalized matrix trace.
The graph application gives that conclusion under the stated extra hypotheses and leaves the general contract open.

### The free subgroup categories

I checked [C655](../../claims/Yin_C_A0655_v1.md#statement) against [R605](Yin_R_A0605_v1.md#finding) and the [generation argument of C656](../../claims/Yin_C_A0656_v1.md#generators-of-the-thick-subcategory) against [R606](Yin_R_A0606_v1.md#finding).
In particular the same inducing pair works for both tests in (2) at every infinite-index subgroup.
Every defining matrix uses a finitely generated free group, and elimination over its actual division ring reflects invertibility in the larger division ring.
The empty family and families consisting of trivial groups give just the zero thick subcategory.
For nontrivial finitely generated free groups the Cayley tree in a finite basis has the local finiteness needed by C655, including the cyclic case.
The injective matrices give cokernels with both vanishings, and the reduced resolutions of the simples have equal finite ranks and become invertible.
Exact induction and finite length give both directions of generation.

The kernel and image of a morphism between simples in the full exact abelian category \(\mathcal E_L\) are the ordinary ones.
Thus each nonzero such map is an isomorphism.
On copies of one simple, maps of arbitrary sums are column-finite matrices over its endomorphism division ring by finite generation.
They act on free right vector spaces over that ring, where a basis change and its inverse both have finite support in each column.
Transporting the resulting splittings back proves all the closure assertions about \(\mathcal S_L\).

I checked the normal-core argument of [C436](../../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) with [R378](Yin_R_A0378_v1.md#two-factors).
Restriction preserves and reflects the two vanishings by finite-index expansion.
The orbit sum of a simple subobject on the core descends by the finite coset action relations, so simplicity upstairs forces exhaustion.
Splittings over the core average upstairs, and induction restricts there to a finite sum of conjugate restrictions.
For (2) on restriction, the displayed transfer is balanced, and projection to the identity coset recovers the original map.
On induction, \(B\cap tAt^{-1}\) has finite index in \(B\) and infinite index in \(tAt^{-1}\).
The embedding from (2) survives induction by the coset injection of C655 on each division-ring coordinate.
Any embedding into a \(D_B\)-module factors through the canonical map, proving its injectivity.
For the other test \(A\cap tBt^{-1}\) instead has finite index in \(tBt^{-1}\) and infinite index in \(A\), precisely the direction needed to restrict the coefficient in the length category and apply the Hom vanishing.
Both tests pass to summands.

### Projectives inside the commensurator

The double cosets in \(H=H_L\) only involve finite-index changes of \(L\), so (3) belongs to \(\mathcal B\).
Exactness and splitting after restriction give projectivity by adjunction, and the counit from the induced restriction is surjective.
For \(A\) commensurable with \(L\), the section through \(A\cap L\) is independent of coset representatives by balancing and equivariant by permutation of the cosets.
Division by the index is valid over \(\mathbb C\).
Induction through \(L\) gives the promised projective summand, allowing infinite sums and torsion in \(A\).

In (4) edge stabilizers equal intersections of endpoint stabilizers by absence of inversions.
The finite support of a chain in a tree gives injectivity of its boundary in degree one by taking a leaf, and paths span the kernel of augmentation.
Tensoring over the field and identifying each orbit term give the exact sequence with coefficients as in [C640](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) and [R590](Yin_R_A0590_v1.md#finding).
Induction is exact at any index, and the last term lies in \(\mathcal B\) by cokernels and contains \(M\) by finite-index averaging.
The two pullback splittings identify \(T_1\oplus Q\oplus Q'\) with \(T_0\oplus Z\oplus\ker(Q'\to M')\).
This proves projectivity of \(Z\) for subobjects in \(\mathcal B\), the exact scope needed.

For a finitely generated projective the section into a sum uses finitely many coordinates.
An image between finite projective summands is therefore a finite projective summand and splitting off that image gives the same conclusion for the kernel.
For the lifted map between presentations, an element \(x\in Q_0\) represents a class in the desired kernel precisely when \(ux\in\operatorname{im} i'\).
Thus projection of \(\ker(u,-i')\) to \(M\) surjects onto that kernel.
Its kernel consists precisely of \((ix,i'^{-1}uix)\).
The cokernel of \((u,-i')\) gives the other required presentation.
Adding a complementary target summand with the identity relation and extending the source by zero permits presentations by finite sums.
This proves exact abelian closure of \(\mathcal A_L\) and its asserted resolutions.
Induction of the finite resolutions over \(P_L\), retracts and cones prove perfectness over the ambient rings.
Conjugating a commensurable support into this calculation and averaging through its intersection with \(L\) recovers each required generator.

### Maps and ordinary truncations

Both tests on the group \(L\) are invariant under commensurability and conjugacy since one may take further positive powers and the commensurator is unchanged under commensurability.
For a finitely generated \(B\le L\cap H_A\) the subgroup \(B\cap N'\) has finite index and is finitely generated.
Each nonidentity member has infinite order, belongs to \(\mathscr X\) and has a power in \(A\), hence a further power in any chosen vertex stabilizer.
It therefore fixes a vertex, since a translation retains nonzero displacement length on taking powers.
For two generators the midpoint of the segment from a fixed point of their product to its image by the second is fixed by both.
The farthest projection of a root to the finitely many fixed subtrees lies in all of them by convexity along paths to pairwise common points.
This also permits a singleton tree, and the trivial group fixes every vertex.
Intersecting the resulting stabilizer with \(A\) gives \([B:B\cap A]<\infty\).
I checked these steps and the finite-index rewriting against [C441](../../claims/Yin_C_A0441_v1.md#from-elliptic-elements-to-vertex-stabilizers) and [R383](Yin_R_A0383_v1.md#tree-geometry).

For (5) the map from induction over \(B\) to induction over \(E\) imposes the remaining balancing relations.
The images of the finite presentation generators lift as finite tensor expressions, and each relation vanishes using only finitely many balancing relations over \(E\).
Their group elements generate one \(B\) working simultaneously for every defining relation.
Thus no global finite-index assertion about \(E\) is used.
The averaging section through \(C=B\cap A\) now applies.
Infinite index in \(A\) gives an embedding of the induced target into a \(D_L\)-module and hence zero Hom by tensor adjunction.
At finite index in \(A\), infinite index in \(L\) gives zero Hom by (2) on each coefficient summand.
If both indices are finite, commensurability forces the same representative and \(g\in H_L\).
Projection to the \(L\)-orbits detects maps into each \(H_L\)-orbit, and precomposition with the presentation cover detects maps out of \(M\).
The identity orbit recovers exactly the map before induction by the adjunction unit, proving (6).

Under the separate cyclic hypothesis I checked the [cyclic calculations in C656](../../claims/Yin_C_A0656_v1.md#maps-involving-the-cyclic-classes) with [R606](Yin_R_A0606_v1.md#finding).
Their comparison uses the equivalence relation and the class stabilizers alone.
For a map from the induction of (3) to a cyclic heart module after induction, the relevant intersection is trivial or cyclic of infinite index in the nonabelian free group.
For trivial intersection the target term is free and the tensor vanishing excludes a nonzero map.
The finitely generated coefficient module over the cyclic Laurent ring has a torsion-free quotient embedding after extension and a finite-dimensional torsion submodule, so (2) kills the remaining map.
For the reverse direction a nonzero eigenvector on a supported coset yields one for a power in \(L\) after conjugation and a further power.
This generates an infinite cyclic subgroup of infinite index, where (2) rules out any such vector by the Laurent fraction field.
Every factor of the source annihilator is therefore injective on the induced target.

The componentwise Hom descriptions and exact induction give closure of the finite sums under ordinary kernels and cokernels.
For one source layer and a map \(f:X\to Y\), let \(p:Y\to Y/Y'\) project to the final target layer and let \(h:\ker(pf)\to Y'\) be the restriction of \(f\).
Then \(\ker h=\ker f\) and \(0\to\operatorname{coker} h\to\operatorname{coker} f\to\operatorname{coker}(pf)\to0\) is exact since \(Y'\cap f(X)=h(\ker(pf))\).
For several source layers, quotient by the image of the penultimate source term and use the one-layer case on the induced map.
Its kernel is the original kernel modulo the kernel on that penultimate term.
These two inductions give the bounds \(m,n\), including zero lengths, and the filtration class is also closed under extensions and summands.
The long exact sequence of a cone now gives thickness for bounded cohomology in this class.
Conversely the finite filtrations and truncation triangles place every such object in \(\mathcal T_\Phi\).

This thick subcategory of perfect complexes is essentially small, stable and idempotent complete.
Its identity is exact, generates the target and is fully faithful on the heart of the bounded ordinary \(t\)-structure just verified.
I checked and accept [Burklund and Levy, arXiv v1, Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) with the [conventions on p. 4](../../literature/pdf/BL23--arxiv-v1.pdf#page=4) and [Definition 3.4 and Remark 3.7](../../literature/pdf/BL23--arxiv-v1.pdf#page=8).
This gives precisely the needed vanishing of \(K_{-1}\).
I checked [C424 (2)](../../claims/Yin_C_A0424_v1.md#a-localization-observation) with [R366](Yin_R_A0366_v1.md#formal-vertex-localization) and [R606](Yin_R_A0606_v1.md#the-stable-categories-and-the-localization-map).
For left rows the opposite endomorphism ring of the quotient generator receives the universal localization.
Splitting idempotents gives a section on projective classes of the map back by scalar extension, agreeing on the original projectives with the quotient functor.
Exactness for the idempotent-completed quotient therefore gives the cokernel injection without stable flatness.

### Graphs of virtually free groups

In the hull of \(Nx\), the subgroup \(L_y\) fixes each point of the indicated path and has finite index in \(L\).
Its intersection \(B\) with the free finite-index subgroup of \(K_y\) remains infinite and finitely generated.
The axis hull of \(B\) in the free Cayley tree is invariant under \(F\cap N_y\) since powers preserve axes.
It has finite quotient by \(B\) using translates of the finite generating paths, and an orbit of \(F\cap N_y\) there is free.
Counting \(B\)-orbits gives the other finite index, even for an infinite-rank \(F\).
Projection onto the invariant hull therefore detects ellipticity by powers in \(L\).
The test holds when the normal subgroup's elliptic set is preserved and also follows from C657 (1) by adjoining the indicated power.
For \(F_2\times F_2\) the full group commensurates its first factor with infinite index, while conjugation preserves ellipticity for the given tree.

I checked [C657](../../claims/Yin_C_A0657_v1.md#inverting-all-the-conjugate-lists) against [R607](Yin_R_A0607_v1.md#finding).
The free subgroups for the normal core lie in conjugates of the original ones with finite index there.
Taking powers preserves the root set in both directions, so the chosen alternative still applies.
Only the first projective map needs replacement.
The bimodule resolution splits separately on each side, so tensoring gives a projective resolution of length at most one by induction from the semisimple coefficients.
Inversion of the conjugate lists followed by averaging over the finite quotient preserves heredity.
The second localization to the actual \(D_G\) thus retains its surjection.
The vertex denominators, the equality \(d(K)=\ell(K)\) and semisimplicity of \(D_G=R_G\) use the original graph and finite-index calculation independently of the first map.
The [trace checks in R607](Yin_R_A0607_v1.md#traces-and-source-checks) apply unchanged.
For torsion-free \(G\) integral projective traces over the group algebra pass to \(D_G\), giving denominator one and a division ring.
Under the specified assembly hypothesis the finite-subgroup projectives generate, and the traces lie in the stated lattice with all reciprocals of finite orders attained.
Their additive span is \(\ell(G)^{-1}\mathbb Z\), using unnormalized matrix traces throughout.
In both cases semisimplicity and the full projective induction assertion give the center-valued conclusion.

### The obstruction for the arithmetic exchanges

The adjacency relation in (8) gives a nonzero scalar over the free group ring, invertible over \(D_F\), and augmentation kills that relation.
I checked [C435](../../claims/Yin_C_A0435_v1.md#statement) against [R377](Yin_R_A0377_v1.md#intrinsic-edges) with the side reversal of C655.
The star spaces glue precisely by identifying copies of a label along the edges incident to it.
Every endpoint map is injective, and the omitted neighbor is recovered by the one relation.
Thus the spaces are reduced and intrinsic.
In (9), if \(x_0\in W\), the \(k\) distinct neighbor labels available modulo it are independent for \(k<d\).
Otherwise only lines with both coefficients nonzero contribute, and their projections span \(\min(2k,d-1)>k\) dimensions since \(1\le k\le d/2\) and \(d\ge4\).
This includes \(d=4\) and \(k=2\).
By equality of the two intrinsic dimensions a nonzero subobject must exhaust every edge space, hence all vertex spaces and the module.
For the pair given by C655 the translated diagrams have finite support at each vertex by freeness and finitely many active orbits.
Their direct sum is reduced, so the common line of incident images at every vertex splits over cosets and lies in exactly one summand.
Projecting the unique relation with all coefficients nonzero rules out different summands for adjacent labels.
Connectivity and equivariance give a fixed coset, forcing \(A=F\) and both tests in (2).

I checked [C410](../../claims/Yin_C_A0410_v1.md#construction) with [R352](Yin_R_A0352_v1.md#tree-exchange-family).
Choosing one label per inverse pair gives a free basis by the reduced path calculation.
The pair stabilizer is trivial, so simple transitivity on the first slice identifies \(F\) with the second-coordinate stabilizer in the group denoted by \(\Gamma\) in C410.
The nontrivial coset of \(\Gamma_0\) in \(K\) changes both colors, giving \(L=F\cap\Gamma_0\) of index two in \(F\).
The two pair orbits of \(K\) have distinct total parities and each projects onto either tree.
This gives transitivity on each set of original vertices.
The endpoint permutation argument preserves trivial pair stabilizers on subdivision, and finite spheres give commensurability within each direction.
Exchanging directions gives trivial intersection with the opposite stabilizer, so \(H_L=K\).

The second tree now supplies (4) with finitely many orbits.
Restriction of \(M\) to \(L\) is a finite sum of selected simples, and averaging through each stabilizer's intersection with \(L\) gives finite projective summands in \(\mathcal B\).
The presentation puts \(\operatorname{Ind}_K^G M\) in the category generated by (7) using only the tree hypothesis.
Each \(U_e\) is nonabelian free of finite rank by finite index, and each edge difference is fixed by \(U_e\).
The maps through the trivial quotients thus have precisely the augmentation kernel as their combined image over \(K\), by connectivity and equivariance, with reversal of orientation only changing sign.
Exact induction gives (10), and the same fixed vectors give the stated maps from cyclic characters.

Cell stabilizers inject into permutations of finitely many vertex pairs, hence are trivial by torsion-freeness.
Counting incidences from two vertex orbits and dividing by two for edges and four for squares gives ranks \(2,2d,d^2/2\).
Tensoring the two tree resolutions over the field resolves the trivial module, and induction preserves these ranks.
By [C439](../../claims/Yin_C_A0439_v1.md#statement) with [R381](Yin_R_A0381_v1.md#tree-exchange) and [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), this torsion-free exchange has \(d(G)=1\) and actual division ring \(D_G\).
The derived extension of the cokernel has Euler characteristic \((d-2)^2/2>0\), hence is nonzero.
Every defining cone dies under the same extension by actual subgroup inclusion.
The cokernel therefore lies outside both thick subcategories, and the exact sequence with target and image also excludes the image.
The cone of (10) lies in both and its degree-zero truncation from below is this cokernel.

Finally the [eigenline calculation](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) checked in [R366](Yin_R_A0366_v1.md#cyclic-denominators) gives the same centralizer for every nonzero power.
The normalizer cannot interchange eigenlines because such a projective element has order two.
Thus the cyclic commensurator equals the centralizer, and any commensurator of the latter yields a nontrivial intersection forcing equality.
The two axis shifts give free abelian rank at most two.
The finite-index and root argument of C657 therefore verifies the cyclic alternative in \(G\).
The element condition really fails since an infinite-order element fixing an original vertex of the opposite direction belongs to \(K\cap\mathscr X\) and no nonzero power lies in \(L\).

### Source identifications and limits

In [Webb's author text of 23 February 2016, Theorem 2.1.1](../../literature/pdf/Web16--author.pdf#page=21) I checked the kernel and image proof of Schur's lemma.
Here simplicity is internal to the full abelian category and gives only a division endomorphism ring.
[Lemma 4.3.7(1),(3)](../../literature/pdf/Web16--author.pdf#page=65) gives the left adjunction and transitivity for unital ring maps.
[Mackey's formula](../../literature/pdf/Web16--author.pdf#page=84) and [weak Clifford theory](../../literature/pdf/Web16--author.pdf#page=86) give finite group comparisons.
The map \(\ell\otimes v\mapsto\ell g\otimes v\) identifies the term induced from the intersection with the orbit sum by the coset basis for arbitrary groups, and the translate argument above needs only the finite quotient.
For the tree fixed point argument I checked the attribution to Serre in [Kato, RIMS Kôkyûroku 1991 (2016), Proposition 2.4, p. 84](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1991-06.pdf#page=3).
It includes the simplicial action without inversions, the translation case and the finite generating set with elliptic elements and pair products.
The local argument supplies the proof, and I did not verify an original edition of Serre's book.
[Cohn, Lemma B.5, p. 533](../../literature/pdf/Coh06.pdf#page=557) gives Schanuel's comparison for two projective presentations over a ring.
The two splittings here prove the corresponding assertion inside \(\mathcal B\).
The proof of [Burklund and Levy, Proposition 2.4, pp. 5–6](../../literature/pdf/BL23--arxiv-v1.pdf#page=5) uses the related finite filtration argument in a heart at condition \((**)\).
C665 gives its own two inductions and length bounds for ordinary modules.
I found no unresolved mathematical dependency or outstanding identification for these uses.
I relied on the earlier findings at their checked scopes and assessed external statements and applicability without a full review of the external proofs or a claim of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0665_v1.md#statement) | Both alternatives, all group and family quantifiers, graph consequences, examples and both ordinary truncation failures. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0665_v1.md#argument) | Whole proof (1)–(10), including finite-index and infinite-index tests, projectivity, filtration bounds, graph reduction and the obstruction after derived extension. |
| [Finding](#finding) | [C655](../../claims/Yin_C_A0655_v1.md#statement) | Length, the same inducing pair for both tests, intrinsic induction, coset injections and arbitrary subgroup restrictions. |
| [Finding](#finding) | [C656](../../claims/Yin_C_A0656_v1.md#generators-of-the-thick-subcategory) | Exact generators, free presentations, cyclic classes, their hearts, the class criterion and the applicable mixed Hom direction. |
| [Finding](#finding) | [C657](../../claims/Yin_C_A0657_v1.md#inverting-all-the-conjugate-lists) | Core and cyclic tests, graph and crossed product localizations, second surjection and conditional trace and center-valued consequences. |
| [Finding](#finding) | [C441](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Finite-index generation, preservation and finite quotient of the hull of axes. |
| [Finding](#finding) | [Fixed points](../../claims/Yin_C_A0441_v1.md#from-elliptic-elements-to-vertex-stabilizers) | Midpoints and projections for finitely many generators. |
| [Finding](#finding) | [C436](../../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) | Normal-core calculation preserving semisimplicity in both directions. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#a-localization-observation) | Cokernel injection for ordinary universal localization without stable flatness. |
| [Finding](#finding) | [Burklund and Levy](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3 for the identity on the small idempotent-complete stable category with bounded ordinary structure. |
| [Finding](#finding) | [C410](../../claims/Yin_C_A0410_v1.md#construction) | All parameters, free slices, pair actions, parity and torsion-freeness. |
| [Finding](#finding) | [C435](../../claims/Yin_C_A0435_v1.md#statement) | Intrinsic diagrams under reversal of sides, functoriality, vertex injections and (2). |
| [Finding](#finding) | [C439](../../claims/Yin_C_A0439_v1.md#statement) | Integer kernel dimensions for the torsion-free arithmetic exchanges. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Hierarchy, subgroup inclusions, denominator one, division ring and the product comparison. |
| [Finding](#finding) | [Centralizers](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) | Eigenlines, normalizers and axis shifts for the arithmetic groups. |
| [Finding](#finding) | [C640](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | Tree sequence with restricted coefficients and finite-index averaging. |
| [Finding](#finding) | [R606](Yin_R_A0606_v1.md#the-stable-categories-and-the-localization-map) | Stable categories, generation and the nonconnective localization sequence for the unchanged inputs. |
