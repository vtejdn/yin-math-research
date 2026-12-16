---
author: Yin
---
# Finite extensions through analytic crossed products

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer the complex-coefficient conjecture from a normal finite-index subgroup to its torsion-free overgroup under explicit sufficient hypotheses. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Retain the completed two-way finite-index transfer of complete deletion and compare crossed-product rational norm equations with subgroup regularity. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Compare both projective maps and finite-subgroup induction for finite overgroups of groups acting on trees, including groups with torsion. |

## Route

| Field | Value |
| --- | --- |
| parent | [Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization](Yin_S_A0002.md#route) |
| disposition | active |
| priority | Compare the transported tree actions of an infinite commensurator when the inducing group has nontrivial stabilizers on the second tree. |

## Current allocation

This substrategy of [Yin_S_A0002](Yin_S_A0002.md#route) handles finite-index normal extensions via division-ring crossed products, complementing infinite-edge amalgam and HNN extensions in the parent strategy.
For A0003, two-way transfer of complete deletion across finite-index inclusions is already proved in [L73](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer).
The crossed-product comparison and the index-two calibration for A0001 are retained results, not a current independent investigation.

The [projective class theorem](../claims/Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex) and its [independent review](../audits/reviews/Yin_R_A0382_v1.md#commensurated-vertex) remove the second tree whenever the finite extension commensurates the free vertex group.
For a smaller subgroup commensurated throughout the extension, all projective classes still lift from the complex group algebra after adjoining that subgroup's division closure.
Use the latter result on the intersection of two conjugate stabilizers when the extension interchanges the classes.
One still needs to compare the two remaining localizations over the enlarged coefficient ring.
For actual products of locally finite trees with trivial pair stabilizers, the [geometric argument](../claims/Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) and [R383](../audits/reviews/Yin_R_A0383_v1.md#tree-geometry) already cover arbitrary torsion-free finite extensions under cocompactness, finite generation of one vertex group or condition (1) there.

The [denominator comparison for abelian kernels](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients), independently checked in [R375](../audits/reviews/Yin_R_A0375_v1.md#virtual-tree-quotients), applies to all extensions of the arithmetic exchange groups by torsion-free abelian groups with finite action image.
It permits a deformation on the simultaneous vertex localization without carrying the full division ring into the deformation.
If the quotient has denominator one then the extension does too.
The argument for the quotient itself is now supplied by the two-tree result below.

The [central root and conjugation theorem](../claims/Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections), independently checked in [R67 v2](../audits/reviews/Yin_R_A0067_v2.md#whole-finding), gives an exact test of the full finite-extension question.
It suffices and is necessary to exclude \(x^p=h\) in \(D_H\) for each prime \(p\) and each central element \(h\) of infinite order in a torsion-free group \(H\) with integer ranks and torsion-free \(H/\langle h\rangle\).
The root itself is allowed to be noncentral.
When subgroup filtrations agree, a root would have to be noncentral, and (9) of that result requires pairwise minimal intersections for the specified conjugates even after an arbitrary rational change of basis.
At a prime step with the subgroup intersection hypothesis, the sole remaining algebraic alternative to a division ring is one matrix algebra of size \(p\).
In the wider [iteration with finite rank denominators](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), the [independently reviewed calculation](../audits/reviews/Yin_R_A0341_v4.md#regular-graph-filtrations) identifies the matrix size with the exact denominator for torsion-free groups.

The [reflection calculation](../claims/Yin_C_A0036_v3.md#decision-reviewed-reflection-denominators), independently inspected in [R67 v3](../audits/reviews/Yin_R_A0067_v3.md#reflection-denominators), conjugates any index-two involution over a reversing character to a monomial at a reflection.
Two separate relaxations make normalization at any single denominator coefficient arbitrarily expensive.
Neither example bounds the complexity after allowing all conjugations.
The [two-coset analysis](../claims/Yin_C_A0036_v4.md#decision-reviewed-two-coset-tensors), independently checked in [R67 v4](../audits/reviews/Yin_R_A0067_v4.md#two-coset-tensors), gives an inner-rank obstruction when the witness is a group-ring scalar and a further tensor obstruction for a finite annihilator.
The latter step does not apply to a general homogeneous involution in the affiliated algebra.

The [trace estimate](../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) and its [independent review](../audits/reviews/Yin_R_A0342_v1.md#controlled-trace) exclude approximations to a homogeneous unitary of prime order with a fixed number of group labels, bounded norm and vanishing unnormalized trace-norm error at matrix sizes prime to the order.
Allowing the support to grow removes that conclusion even for the circle control.

The [simultaneous localization](../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization), independently checked in [R349](../audits/reviews/Yin_R_A0349_v1.md#simultaneous-localization), gives an invariant hereditary subring \(S\) using all conjugate vertex denominators at one coordinate of the product.
The finite crossed product \(B\) surjects on projective classes onto \(D_G\).
In index two the decisive equation over \(S\) is \(\alpha(X)X=h I_n\) in odd size.
One finite list of vertex denominators suffices for the divisibility test on graded representations, with a finite list of group elements sufficient for ordinary homomorphisms at bounded target denominator.

The [arithmetic family](../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family), independently checked in [R352](../audits/reviews/Yin_R_A0352_v1.md#tree-exchange-family), is torsion-free and exchanges two trees of degree \(q+1\) for each prime power \(q\equiv3\bmod4\).
Every subgroup of odd finite index requires group-level faithfulness for any graded representation of odd degree and odd target denominator.
No finite-index subgroup has a character onto the integers.
The [formal localization argument](../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization), independently checked in [R366](../audits/reviews/Yin_R_A0366_v1.md#formal-vertex-localization), puts the same odd-size criterion in the formal ring even without injectivity into the affiliated algebra.
For this family, inverting matrices from each individual cyclic vertex subgroup creates no such odd solution.
The cones of these denominators generate a category with vanishing first negative \(K\)-group, by grouping them according to their maximal abelian centralizers in \(K\) and the normalizers in \(G\).
A direct endomorphism algebra calculation on the smaller individual modules fails the required flatness test on both sides.

The [two-tree theorem](../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) and its [independent whole-chain review](../audits/reviews/Yin_R_A0381_v1.md#tree-exchange) give denominator one even with exchange for two locally finite trees and a torsion-free group with finite vertex pair stabilizers.
In particular this settles all the arithmetic examples of C410 and gives denominator one for the abelian extensions above.
In the [relation basis calculation](../claims/Yin_C_A0436_v1.md#decision-reviewed-two-factors), one application of each localization suffices in the linear span of products.
The [strict presentation on a free tree](../claims/Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) and the [comparison of neighboring images](../claims/Yin_C_A0437_v1.md#decision-reviewed-neighboring-maps) give a finite generation theorem on each layer of the [fraction quotient](../claims/Yin_C_A0438_v1.md#decision-reviewed-vertex-fractions).
The quotient by any fixed number of layers embeds after extension in the other direction.
This forces a finite final layer and gives the equivariant finite projective resolution needed to apply the integral trace theorem.

The finite-index version allows all conjugates of one vertex class to stay in that class, or both classes to be permuted.
Test whether the same argument works with just one tree and a commensurated free vertex group.
If two distinct classes occur with nontrivial intersection, first identify a coefficient ring using their common subgroup and check which relative projectives have integral trace.
Any further descent must control the map on projective classes in the extension itself.
Surjectivity for either graph before the extension is insufficient.
Further examples already covered by Linnell's class do not receive a separate allocation.

## Mechanism and missing bridge

Assume \(H\triangleleft G\), \(G/H\) finite, \(G\) torsion-free and the conjecture known for \(H\).
Set \(D=D_{\mathbb C}(H)\subseteq\mathcal U(H)\).
The [completed index-two investigation](../ledger/Yin_L_A0003_v1.md#division-and-rational-closure-comparison) proves the actual crossed-product embedding and its equality with both division and rational closures, by specializing Lin93's Artinian finite-extension argument.
Its [complete criterion](../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness) identifies division precisely with absence of a solution to \(\alpha(b)b=h\) in \(D\), and gives a finite group-ring matrix with kernel dimension \(1/2\) from any actual solution.
The [earlier survey probe](../ledger/Yin_L_A0001_v1.md#finite-extension-probe) retains the initial conditional formulation; its embedding and complete-criterion obligations are now resolved at the new fixed home.
The known transfer theorem with finite-classifying-space, cohomological-completeness and torsion-free-quotient assumptions is the comparison benchmark, as recorded in the [permanence discussion](../ledger/Yin_L_A0001_v1.md#coefficients-and-permanence).
The [route-four reassessment](Yin_S_A0004.md#strategic-reassessment) retains this probe as a reserve because its explicit extension relations may constrain rational elements, whereas the completed general finite-tracial lemmas supply no such constraint.
This is cross-route reuse of the same finite-extension mechanism, not a claim that the general torsion-free problem has reduced to index two.

The [KLS17 projective criterion](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) supplies a precise alternative interface: for an actual semisimple Artinian closure, finite-subgroup K_0 generation controls the sizes and number of its simple blocks.
In a torsion-free group the required source is only K_0 of the coefficient field, so the missing surjectivity forces the crossed product to have a single division block.
The criterion does not require its coefficient skew field to be finite-dimensional over its center, but it does require independent generation in the actual crossed product.
Projectives associated with a finite quotient are not automatically induced from finite subgroups of the torsion-free overgroup; their relation to the actual action and cocycle must be proved.
KLS17 Proposition 4.3 does not establish arbitrary finite-extension permanence: its hypothesis for the whole finite quotient already assumes the conclusion for G.
The [audit's unresolved G-theory interface](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared) is not used to remove these obligations.

In the index-two case the actual closure \(A=D\oplus Dt\) has right dimension two over the known subgroup division ring \(D\), with basis \(1,t\).
Restriction of scalars is exact and every finitely generated right \(A\)-module has finite right \(D\)-dimension.
Consequently \(\chi_H([M])=\dim_D M\) defines a homomorphism \(G_0(A)\to\mathbb Z\) with \(\chi_H([A])=2\).
For a finite group-ring matrix \(T\), its restricted matrix over \(D\) represents its action on the free right \(D\)-coordinates of the same domain and target.
Gaussian elimination over \(D\) preserves that matrix rank in \(\mathcal U(H)\), and the [two-coset trace comparison](../ledger/Yin_L_A0003_v1.md#actual-affiliated-embedding) therefore gives \(\chi_H([\operatorname{coker}T_A])=2\dim_G\operatorname{coker} T_{\mathcal U(G)}\).
Hence for \(C=\operatorname{coker}T_A\), a single equality \([C]=k[A]\) proves \(\dim_{\mathcal U(G)}(C\otimes_A\mathcal U(G))=k\) by right exactness, without preserving an arbitrary injection under coefficient extension.
For a [solution of the rational norm equation](../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness), the restricted matrix of \(t+b\) has \(D\)-rank one.
The class of \(A/(t+b)A\) therefore maps to \(1\) under the induced homomorphism \(G_0(A)/\mathbb Z[A]\to\mathbb Z/2\).
Such a solution would violate condition (3) itself, and the restriction calculation leaves the existence of a solution open.
Thus, under the stated subgroup hypothesis, (3), division of the actual crossed product and the absence of a rational norm solution are equivalent.
The forward direction uses the restriction character, and division gives the converse since a division ring has \(G_0\) freely generated by its regular module.

## Current test and coverage boundary

The [selected extension](../ledger/Yin_L_A0003_v1.md#concrete-group-and-existing-coverage) is \(G=\langle x,y,z\mid x^2y^2z^2=1\rangle\), with \(H\) the kernel sending each generator to \(1\in C_2\).
Its orientation character cannot lift to \(\mathbb Z\), excluding the simple invariant odd-valuation obstruction.
The [leading-coefficient calculation](../ledger/Yin_L_A0003_v1.md#a-leading-coefficient-constraint-on-every-rational-solution) uses a different cyclic quotient and forces any rational norm solution to give a solution in a free subgroup's actual division ring, where it is impossible.
This treats every rational element, but both \(G\) and \(H\) already belong to Linnell's class \(\mathcal C\).
Because that class is closed under elementary amenable quotients, every torsion-free finite extension of an \(H\in\mathcal C\) is already covered.
This leading-coefficient calculation completes the index-two calibration without establishing a new permanence theorem.
The [independent whole-argument review](../audits/reviews/Yin_R_A0005_v1.md#whole-argument-finding) found no remaining mathematical or source-applicability gap in the stated scope.

## First discriminating step

The [prime-index descent](../claims/Yin_C_A0036_v1.md#statement) identifies a finite-order element in one homogeneous coset of the actual division-ring crossed product as an exact obstruction.
It would give a finite matrix of nullity \(1/p\); at odd index \(p\) the rank denominator bound already rules out \(1/2\) for every matrix at that step.
In screening an extension, first test the [abelianized norm class](../claims/Yin_C_A0036_v1.md#an-abelianized-norm-obstruction-and-the-limit-of-integer-valuations).
An invariant integer valuation detecting the class exists precisely when the quotient character lifts integrally up to changing the quotient generator.
For finite abelianization, invest in the division-ring unit class or a residue of the ordered norm only after identifying a group outside established transfer results.

Require any general descent to work with infinitely generated intermediate kernels even when the initial witness uses only a finite set.
For a distinct mechanism test, the retained [Promislow pair](../ledger/Yin_L_A0003_v1.md#retained-candidate-beyond-the-ambient-cyclic-quotient-test) has no nonzero ambient homomorphism to \(\mathbb Z\), so the successful cyclic reduction cannot be repeated directly.
Its torsion-free virtually abelian status is already known; investigating its rational norm equation would test an additional invariant, not new group coverage.
Do not repeat the completed crossed-product comparison or expand more cyclic examples unless a concrete new use requires them.

## Localization at many free subgroups

On 15 December 2026 the [restriction theorem of C655](../claims/Yin_C_A0655_v1.md#decision-reviewed-simple-restrictions) gave one inducing subgroup \(L\) for each simple torsion module over a free group.
Every restriction of the inducing module to an infinite-index subgroup of \(L\) embeds in a vector space over the corresponding division ring.
This rules out contributions of all double cosets except those identifying commensurable supports, by [C656](../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute).
When the necessary commensurators have the stated finiteness property, the maps in each class split after passing to a finite-index free subgroup and averaging.
The [variant for the cyclic classes](../claims/Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) handles the indicated virtually free abelian stabilizers.
[R605](../audits/reviews/Yin_R_A0605_v1.md#finding) and [R606](../audits/reviews/Yin_R_A0606_v1.md#finding) cover the restriction and the formal localization separately.

The resulting [finite-extension theorem](../claims/Yin_C_A0657_v1.md#decision-reviewed-graph-extensions) applies to a graph of virtually free groups with the stated tests made entirely in the original group.
The finite-index subgroup need not be normal.
The overgroup need not act on the graph or preserve its vertex classes.
The projective comparison reaches the actual division closure even if the intermediate formal ring has no known embedding.
In the torsion-free case integrality then follows from the trace theorem for projectives over the ordinary group algebra.
The [independent review](../audits/reviews/Yin_R_A0607_v1.md#finding) includes the step from formal to actual rings.

[C665](../claims/Yin_C_A0665_v1.md#decision-reviewed-commensurator-heart) and [R616](../audits/reviews/Yin_R_A0616_v1.md#finding) allow infinite index in the commensurator.
For each support they use a category of finitely presented modules over the commensurator with projective generators.
The two tests there suffice for closure under ordinary truncations and hold for a single tree of virtually free groups with the prescribed bound on torsion.
When a finite extension exchanges two trees, [the arithmetic example](../claims/Yin_C_A0665_v1.md#failure-of-ordinary-truncations-for-a-tree-exchange) shows that the larger category generated by both lists can fail this closure even with integral ranks.

[C671](../claims/Yin_C_A0671_v1.md#decision-reviewed-nonabelian-condition) and [R622](../audits/reviews/Yin_R_A0622_v1.md#finding) show that for one tree it suffices to check the condition on elements for nonabelian supports.
For the cyclic supports partition by the structure of the commensurator.
A translation that becomes elliptic under conjugation in the finite extension has virtually free abelian commensurator of rank at most two under that nonabelian condition.
At all other cyclic supports where this conclusion fails one can use the original condition on elements.
The comparison covers virtually cyclic edge groups and some larger groups.
It is enough that each relevant axis contain a finite segment with virtually cyclic pointwise stabilizer.
The [example for entire axes](../claims/Yin_C_A0671_v1.md#finite-segments-and-entire-axes) shows the purpose of the finite segment restriction.

## A quotient for several pairs of trees

The [calculation in C669](../claims/Yin_C_A0669_v1.md#decision-reviewed-common-kernel) and [R620](../audits/reviews/Yin_R_A0620_v1.md#finding) first remove the intersection of the two categories over the normal subgroup.
The remaining generators in the quotient have split maps within either side after extension to the opposite graph ring.
For a finite extension the essential question is how to compare different transports of a pair.
[C670](../claims/Yin_C_A0670_v1.md#decision-reviewed-finite-extensions-of-two-tree-actions) proves that the removed category is independent of the pair.
It also obtains the vanishing of degree-zero maps between noncommensurable supports from different pairs.
In the case of an invariant line, polynomials in a translation can clear the denominators of these maps.
For a branching product, [C668](../claims/Yin_C_A0668_v1.md#decision-reviewed-tree-matching) and [R619](../audits/reviews/Yin_R_A0619_v1.md#finding) match the two directions on the relevant cocompact subgroup.
The matching may differ from one support to another.

Thus the sharp denominator and the center-valued conclusion hold on every finite overgroup of a group acting componentwise on two trees with uniformly bounded finite pair stabilizers, without an action of the overgroup or any common coloring.
[R621](../audits/reviews/Yin_R_A0621_v1.md#finding) includes the case of a nonnormal subgroup and the coefficient calculation for a nonunitary character.
For one tree with virtually free vertex stabilizers, the [comparison of free supports](Yin_S_A0002.md#comparing-supports-after-localization) still needs an extension when the second tree is a conjugate and supports have nontrivial stabilizers there.
Test a finitely generated nonabelian free support \(L\) whose commensurator contains an element translating on the original tree and elliptic on the conjugate tree.
In particular separate the case in which \(L\) acts on the latter by a homomorphism to the translations of a line.

## A chain fixed up to commensurability

In [C689](../claims/Yin_C_A0689_v1.md#decision-reviewed-commensurability-chains) one can pass through several trees before reaching the terminal pair.
At each preceding step require the vertex stabilizers to form one commensurability class, represented by the next group, and require the finite overgroup to preserve each such class.
In the branching case the overgroup acts transitively on the vertices of a bounded-valence coset graph quasi-isometric to a tree.
[Recovery of an action](../claims/Yin_C_A0689_v1.md#recovering-one-tree-in-a-finitely-generated-group) uses this graph only on finitely generated subgroups and handles a line separately.
The [review](../audits/reviews/Yin_R_A0640_v1.md#finding) covers a terminal pair of trees of arbitrary valence.

If conjugation permutes several such chains the index can remain in the denominator.
For three trees with mutually commensurable stabilizers in each factor, test a cyclic permutation of three different classes.
The [index comparison in S36](Yin_S_A0036.md#the-index-of-a-stabilizer-of-classes) locates the remaining prime.
The unreviewed [prime-index compatible-matrix and outer-fraction-removal calculation](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices) formulates this three-direction cyclic test under bounded vertex-tuple stabilizers and computes candidate middle-ring intersections in [the locally finite tree case](../drafts/Yin_D_A0088.md#removing-outer-fractions-from-a-middle-vertex-ring).
A different action or a preserved class must retain the finite stabilizers at the end of the chain.

## A product transfer with a free factor

For countable \(P,Y\) assume \(P\times Y\) has integral complex ranks and every nonidentity element of \(P\) with finite conjugacy class survives in a finite quotient.
The [transfer in C702](../claims/Yin_C_A0702_v1.md#the-intermediate-hnn-extensions) then gives the same conclusion for \((P*F_m)\times Y\) and for \(W(P)\times Y\), with no determinant assumptions.
It permits passage through the intermediate groups of [S43](Yin_S_A0043.md#integral-ranks-and-a-limit-on-transfer).
In the product problem the condition concerns \(P\) alone.
To remove it one would have to recover the needed coefficient comparison even when an element of finite conjugacy class dies in every finite quotient.

## Vertices with a determinant bound and new edge groups

Under \(D(V)\), every abelian subgroup of \(V\) has [equality of complex filtrations](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion).
The [finite-index argument of C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges) then gives complex strong Atiyah for a graph of torsion-free vertex groups satisfying both integrality and \(D(V)\) whenever each edge is virtually abelian.
The graph itself is not required to satisfy the determinant bound.
One may also test the intersection of each incident subgroup with a normal subgroup at that vertex when the quotient is in the indicated hierarchy.
The [review](../audits/reviews/Yin_R_A0667_v1.md#finding) checks the finite-index equivalence and each of the two graph coefficient choices.

Apply this to the [finitely presented groups of C702](../claims/Yin_C_A0702_v1.md#statement).
In particular even a cyclic subgroup generated by an infinite-order element killed by every sofic image can now be used at an incidence.
The determinant theorem of C695 does not supply detection of this subgroup.
For more general amenable edges the optimizing projection may no longer commute with the subgroup, so we use the [reduction inside the vertex](Yin_S_A0045.md#the-remaining-subgroup-question).

## Arbitrary amenable edges on the torsion-free family

The reduction to [the common kernel of all sofic images](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) applies to any amenable subgroup of a finite product of the selected groups in [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks).
That kernel lies in a finite product of free groups.
An amenable subgroup projects to a cyclic or trivial subgroup in each factor and hence is abelian.
Consequently any graph with these products at the vertices and arbitrary amenable edges has integral complex ranks, without a common embedding of the edge images into a sofic group.
The [independent review](../audits/reviews/Yin_R_A0679_v1.md#finding) also covers the reduction within one vertex.
No conclusion on the determinant sign of the whole graph follows here.

## The graph alternative within torsion-free groups

By [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent), if a graph of torsion-free groups with integral complex ranks at the vertices and locally virtually abelian edges fails integrality, then some finitely generated torsion-free group has a positive injective integral Gram matrix of determinant zero.
In particular the conditional transfer here needs no determinant hypothesis on any group with torsion.
It uses the [two possible outcomes of strong Atiyah](Yin_S_A0013.md#removing-the-hypothesis-on-groups-with-torsion) and gives no assertion of the individual determinant hypothesis itself.

## Integral ranks through the cyclic embeddings

The [embedding in C745](../claims/Yin_C_A0745_v1.md#decision-reviewed-all-moduli) preserves integral complex ranks on all powers for a finitely generated group.
It also preserves them for a countable restricted product of finitely generated groups when the corresponding mixed products with repetitions have integral ranks.
For a general countable group the argument additionally requires the determinant bound on every power, to pass to the marked limits.
The [review](../audits/reviews/Yin_R_A0696_v1.md#finding) includes the different uses of finiteness in these three cases.
This does not treat the integrality of a new mixed product.
A more useful test would preserve the entire rank subgroup and its restrictions when passing from one recursively presented group to a finitely presented group.

## Graph products under mixed integral ranks

The [comparison of C749](../claims/Yin_C_A0749_v1.md#decision-reviewed-mixed-ranks) removes the finite quotient separation condition of C702 when we impose integral ranks on \(G^r\times Y\) for **all** \(r\ge0\).
It yields integral ranks on \((G*F_m)\times Y\) and on the cyclic extension considered there.
More generally, assuming the mixed product tests with repetitions for an initial family, one can take graph products, subgroups, directed unions and extensions with free quotient repeatedly, keeping the same extra factor.
The [method in S47](Yin_S_A0047.md#mixed-products-and-changes-of-the-coefficient-group) uses no determinant hypothesis.
It also eliminates the additional sign assumption in the general countable embedding assertion above when only integral ranks on powers are to be preserved.
The new embedding does not supply the other comparisons with hyperlinearity and determinant bounds.

The sharper question under the single product hypothesis of C702 is still open without the finite quotient condition.
For a projection over \(Y\), check whether a maximizing projection on \(G\times Y\) must be supported on \(Y\) even if some central elements in a finite-index subgroup of \(G\) are invisible in all finite images.

## Decision conditions and contribution

Continue if the probe produces a division criterion under weaker hypotheses than known transfer theorems, or an explicit rational obstruction in the actual analytic closure.
A verified obstruction would require extraction and review of a finite group-ring matrix before supporting a counterexample.
Pause the current formulation if it only assumes division of the crossed product without a testable way to prove or disprove it.
A positive finite-extension result would enlarge known cases; it would not show that every torsion-free group arises from such a subgroup.
