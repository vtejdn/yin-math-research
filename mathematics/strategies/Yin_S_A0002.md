---
author: Yin
---
# Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Establish strong-Atiyah integer matrix-rank permanence across infinite-edge amalgams, HNN extensions (including the scaling HNN test group), and subgroup extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish division-closure regularity and complete deletion of the local commutation condition across graphs of groups, cyclic edges, HNN extensions, and finite-index extensions. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Establish strong-Atiyah permanence across finite HNN and amalgamated towers building finitely presented torsion-free groups, including Chiodo's universal finitely presented torsion-free group \(U\). |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Study vertex localization, regular closure and the sharp rank denominator on groups with bounded torsion acting on products of trees and their finite extensions. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Compare induced modules after vertex localization when the subgroup acts on another tree with nontrivial point stabilizers. |

## Current allocation

This main strategy governs torsion-free subgroup-to-overgroup decompositions and Bass--Serre extensions (\(A*_C B\), HNN extensions \(A*_{C,\theta}\), and finite-index extensions \(H\triangleleft G\)), keeping a clear boundary from intrinsic single-group commutator and layer analysis ([Yin_S_A0013](Yin_S_A0013.md#route)), from scalar zero-divisor normality and amenable \(C^*\)-assembly pinching ([Yin_S_A0010](Yin_S_A0010.md#route)), and from bounded-torsion Artinian \(K_0\)-induction and virtual-torsion splitting ([Yin_S_A0036](Yin_S_A0036.md#route)).

The [amenable subgroup theorem](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent), independently checked in [R396](../audits/reviews/Yin_R_A0396_v1.md#sofic-descent), gives equality of the filtrations in the rank closures at every amenable subgroup of every sofic group.
In particular arbitrary graphs of torsion-free sofic groups satisfying complex strong Atiyah inherit it when the edges are amenable.
No subgroup separation by finite quotients is required.
The proof forces approximate invariance in rank under every permutation of the blocks of each fixed shape by comparing two approximations to a double.
The repeated subspaces can then be read in an amenable finite-lamp wreath product.
The [coefficient version of the argument](../claims/Yin_C_A0459_v1.md#decision-reviewed-coefficient-descent), independently checked in [R401](../audits/reviews/Yin_R_A0401_v1.md#coefficient-descent), also treats nonamenable subgroups when the permutation models carry a fixed group of coefficients as in (4)–(5) there.
For arbitrary sofic groups \(B,K\) and an amenable subgroup \(A\le K\) it gives equality for \(B\times A\le B\times K\), including the direct factor \(B\).
One compares two model sizes inside a disjoint union before choosing the repeated projections.
This avoids assuming compactness over \(B\).
It does not imply integer ranks for \(B\times K\) from the respective integer ranks of \(B,K\).

The [limit tests](../claims/Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) and [R402](../audits/reviews/Yin_R_A0402_v1.md#filtration-limits) address both increasing subgroups and a fixed subgroup in varying ambient groups.
The mixed free products control rank distances between near maximizers at different indices.
The [permutational wreath product](../claims/Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) gives models for the coefficient criterion when the countable lamp and acting groups are sofic and the action on the countable set is sofic.
For the general subgroup problem one must still obtain either suitable models or convergence on the requisite amalgams with a source of equality at the approximating stages.
A failure of either transfer under the group and filtration hypotheses would yield a [marked jump](Yin_S_A0003.md#current-allocation).

The [localization theorem](../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization), independently checked in [R340](../audits/reviews/Yin_R_A0340_v1.md#whole-finding), proves injectivity of the graph of regular coefficient rings, universal localization at the actual invertible matrices and vanishing of every positive Tor group in (5) under the edge support hypothesis (H).
It always applies with all affiliated coefficients.
The smaller vertex and edge closures require their own support argument.

The [subgroup intersection theorem](../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients), independently checked in [R172 v3](../audits/reviews/Yin_R_A0172_v3.md#locally-indicable-quotients), descends intersection through a locally indicable quotient with torsion-free kernel satisfying complex strong Atiyah.
In particular \(D_G\cap U_H=D_H\) for any subgroup \(H\) of a locally indicable \(G\).
The [filtration theorem](../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations), independently checked in [R341 v1](../audits/reviews/Yin_R_A0341_v1.md#whole-finding), transfers agreement from the two incidences of a cut to the included vertices.
It proves integrality, the domain assertion and complete deletion for arbitrary graphs of locally indicable groups, including the actual localization with their canonical division rings.
The key point is that one can use the same maximizing projections on both sides for almost every parameter before integrating.

The [iteration theorem](../claims/Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations), independently checked in [R341 v2](../audits/reviews/Yin_R_A0341_v2.md#whole-finding), proves agreement for every subgroup of the resulting groups by extending a derivation on an amalgam of copies through two tree actions.
It covers arbitrary iterations from locally indicable groups by graphs, directed unions and extensions by locally indicable quotients.
This includes torsion-free groups acting factor by factor on a finite product of trees with finite vertex tuple stabilizers.
A finite extension in construction 4 still requires the integer rank property of the ambient group.

The [relative extension theorem](../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients), independently checked in [R341 v3](../audits/reviews/Yin_R_A0341_v3.md#whole-finding), needs only integer ranks and torsion-freeness of the kernel for the rank assertion with quotient in \(\mathcal Q^+\).
This quotient class starts with locally indicable and torsion-free elementary amenable groups, using graphs, directed unions and extensions.
For the larger quotient class \(\mathcal R\), when the full group already has integer ranks and is torsion-free, agreement for one inclusion reduces exactly to agreement inside the kernel.

The [regular closure theorem](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), independently checked in [R341 v4](../audits/reviews/Yin_R_A0341_v4.md#regular-graph-filtrations), proves the finite-index equivalence for agreement under a common denominator.
It also computes the full additive group of graph ranks from the vertex rank groups when the individual denominators are finite and the incidences have agreement.
This gives complete deletion for arbitrary graphs of virtually locally indicable groups and for the specified actions on a finite product of trees even with permutations of the factors.
For a finite-index subgroup of index \(m\) with denominator one, the proof gives a denominator dividing \(m\) for the overgroup.

The [amenable action theorem](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions), independently checked in [R353](../audits/reviews/Yin_R_A0353_v1.md#amenable-actions), transfers agreement from all point stabilizers at finite ambient denominator.
Its relative version combines these actions with arbitrary graphs and extensions in the quotient.
It gives (6) there for vertices of finite denominator in the stated classes even without one common denominator.
For graphs of torsion-free amenable and locally indicable groups, and the operations in (7) there, any failure of integer ranks already produces a scalar zero product of nonzero elements in an amenable subgroup.
This implication requires no denominator assumption.
The remaining amenable problem belongs to [the scalar investigation](Yin_S_A0010.md#route).

The [rank closure comparison](../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations), independently checked in [R359](../audits/reviews/Yin_R_A0359_v1.md#rank-filtrations), removes denominator hypotheses from the filtration arguments for graphs, amenable actions and the relative class \(\mathcal A\).
The expectation of the intersection of two copies gives a closest projection for the rank distance.
This replaces a continuity hypothesis on expected supports.
Rank closedness at each edge suffices to obtain the original localization and the exact sum of rank groups, including vertices with no finite denominator.
For an amenable action the [exact window theorem](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows) and [R360](../audits/reviews/Yin_R_A0360_v1.md#exact-windows) allow a separate return to the original regular closure if each finitely generated subgroup has bounded nilpotence index.

The [operator coefficient comparison](../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations), independently checked in [R363](../audits/reviews/Yin_R_A0363_v1.md#crossed-product-filtrations), extends the two graph arguments to tracial crossed products.
A measurable cocycle to a countable member of \(\mathcal A\) that restricts to a fixed injection on an edge group suffices for equality of filtrations at that incidence.
This allows nonabelian targets and in particular measure free factors in the stated class.
For virtually finitely generated abelian edges the [divided difference test](../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences) and [R361](../audits/reviews/Yin_R_A0361_v1.md#divided-differences) also allow the tracial representation families in (2) there.
These tests impose conditions on each embedding of the edge group.

The [random partition theorem](../claims/Yin_C_A0422_v1.md#decision-reviewed-invariant-partitions), independently checked in [R364](../audits/reviews/Yin_R_A0364_v1.md#invariant-partitions), permits a finite-measure set in place of a finite coset window.
Arbitrarily small relative boundary and almost surely finite returns under the subgroup give equality of filtrations.
For a cyclic center, passing to the space of orbits and working in finite corners gives vanishing of the nonidentity coefficient of every center-valued rank.
Summability of the exponential of the negative scaled squared displacement for every positive scale suffices.
Decay of the pair probabilities alone does not give the summability used here.
At an infinite subgroup, relative property (T) excludes both this finite-return condition and the nonzero phase tests.
For this remaining case investigate a method using algebraic specializations of the subgroup coefficients.
The unreviewed [transcendental-eigenvalue arc deformation](../drafts/Yin_D_A0133.md#statement) tests one such specialization in finite-dimensional unitary representations without a determinant assumption, pending verification of [its branch-selection and subgroup-return steps](../drafts/Yin_D_A0133.md#reading-one-branch-of-the-twisted-graph).

For a free quotient the [simultaneous optimizer](../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks), independently reviewed in [R350](../audits/reviews/Yin_R_A0350_v1.md#simultaneous-ranks), gives the exact expected kernel support over the normal subgroup when its dimensions in the fixed center have a common grid.
The [nilpotence theorem](../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) and [R351](../audits/reviews/Yin_R_A0351_v1.md#nilpotence-index) identify the optimal bound on the individual denominators with the supremal nilpotence index upstairs.
The [finite reconstruction theorem](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction), independently reviewed in [R348 v2](../audits/reviews/Yin_R_A0348_v2.md#finite-reconstruction), proves descent of the crossing realization under the fixed central gap when the individual coefficients lie in the designated ring.
A group-ring kernel has no prescribed finite support in the quotient, so finite polynomial inputs alone do not settle the question.

The [finite-extension investigation](Yin_S_A0001.md#route) is active after the [central root reduction](../claims/Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections).
The two paused substrategies are [Yin_S_A0005](Yin_S_A0005.md#route) on amalgamated subordination and [Yin_S_A0012](Yin_S_A0012.md#route) on unitary corner deformations.
[C377 v7](../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient), independently reviewed in [R304 v7](../audits/reviews/Yin_R_A0304_v7.md#whole-finding), settled complex strong Atiyah, the domain assertion and complete deletion for \(G_{\mathrm{sc}}=\langle V,t\mid t^{-1}bt=b^2\rangle\) over \(V=\Gamma(3)\).
This goes beyond [the abstract division embedding](../ledger/Yin_L_A0088_v2.md#abstract-division).
The [finite residual word](../ledger/Yin_L_A0088_v1.md#every-finite-image-kills-the-same-word) still rules out separating the whole group by residually finite images.

The [abelian adjunction theorem](../claims/Yin_C_A0377_v9.md#decision-reviewed-abelian-adjunctions), independently reviewed in [R304 v9](../audits/reviews/Yin_R_A0304_v9.md#whole-finding), removes the common-target requirement for one abelian vertex under its separability and finite-quotient conditions.
At the level-three vertex one can adjoin a root of \(b\) of every positive order, or attach \(\mathbb Q^2\) along the indicated commuting lattice.
The finite-index kernel consists of folded copies of the original vertex.
The new step uses character roots to exclude idempotents in a finite commutative extension of the field recovered on the edge.
It does not give the same conclusion for nonabelian finite-dimensional algebras, where even a simple algebra can have proper idempotents.

The [transvection theorem](../claims/Yin_C_A0377_v10.md#decision-reviewed-transvection-graphs), independently reviewed in [R304 v10](../audits/reviews/Yin_R_A0304_v10.md#finding), now covers all signed nonzero scaling pairs, including unequal three-adic valuations, and simultaneous extensions on separate stable letters.
In each finite graph one may vary the vertex dimension and congruence prime, as well as the transvection directions at a single vertex.
The proof first passes to the kernel of a positive rational character.
On each finite connected subgraph there it suffices to separate the incidences and to embed a finite-index subgroup and each original vertex compatibly into a group with integral ranks.
The auxiliary overgroup and the finite-index subgroup can depend on the vertex.
The [cover construction](Yin_S_A0003.md#current-allocation) supplies those embeddings without requiring a single conjugation for the original graph.
The [higher-rank theorem](../claims/Yin_C_A0377_v11.md#decision-reviewed-square-zero-graphs), independently reviewed in [R304 v11](../audits/reviews/Yin_R_A0304_v11.md#finding), also permits different ranks on opposite ends of a cyclic edge.
It uses square-zero differences whose primitive parts retain rank at all chosen primes.
The free quotient now lets the proof use a finite subtree at a time, independently of any ratio around a cycle.

The [rational conjugacy theorem](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges), independently checked in [R304 v12](../audits/reviews/Yin_R_A0304_v12.md#finding), removes rank preservation for all square-zero differences.
It also covers virtually solvable edges satisfying the simultaneous conjugacy hypothesis after block sums on a finite-index subgroup of the edge.
Neither the prime nor the rational conjugating matrix need be shared between different edges.

The [exact support criterion](../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports), independently checked in [R172 v2](../audits/reviews/Yin_R_A0172_v2.md#whole-finding), now identifies recovery over a specified regular coefficient ring with injectivity of multiplication after tensoring with the subgroup affiliated ring.
At a separable subgroup of a group with semisimple Artinian regular closure it applies over the intersection with the ambient regular closure.
For the graph cuts with the C145 action conditions it applies over the actual regular closure of the retained subgraph, with no vertex regularity assumption.
In the free product the [complementary rank construction](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) makes descent from the division closure to a free factor equivalent to complete deletion when quantified over all two-generator torsion-free complements.
The [intersection-ring theorem](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel), independently reviewed in [R316 v2](../audits/reviews/Yin_R_A0316_v2.md#separable-graph-kernel-finding), gives agreement at a separable incidence with the ring obtained by intersection.
It computes the kernel of evaluation over the canonical rings when the intersection rings match, and proves injectivity and full rank comparison over those larger rings.
In particular arbitrary doubles along separable subgroups of a torsion-free group with integral ranks have integral ranks without a soficity assumption.
The [cyclic question (7) for the scaling extensions](../claims/Yin_C_A0382_v9.md#scaling) is now settled affirmatively by (1) of C454.
Indeed the congruence vertex is residually finite by reduction of matrix entries and thus sofic, and its integer ranks make its division, regular and rank closures equal.
The edge field in each case is exactly the rational function field in the indicated power of \(b\).
All five conditions in C382 v9 therefore hold for every nonzero signed scaling pair, including equality of the actual rank and the inner rank in the original presentation.
For general nonsofic vertices the intersection with the affiliated algebra of a cyclic group may still require an additional argument.

The [semifir comparison](../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure) constructs the canonical unital \(*\)-homomorphism \(\Phi:\mathcal S=D_V*_{F,\theta}t^{\pm 1}\to D_{G_{\mathrm{sc}}}\subseteq U_{G_{\mathrm{sc}}}\) satisfying \(\operatorname{rk}_{G_{\mathrm{sc}}}(\Phi(A))\le\rho_{\mathcal S}(A)\) and isolates the exact two analytical gaps separating `FSP26`'s universal division ring \(E_{\mathrm{univ}}=\mathcal S_{\Sigma_{\mathrm{full}}}\) from \(D_{G_{\mathrm{sc}}}\): injectivity \(\ker\Phi=0\) (starting with cyclic intersection \(D_V\cap U_{\langle b\rangle}=\mathbb C(b)\) paired with the unrestricted commutator equation of [C131](../claims/Yin_C_A0131_v1.md#statement) and the cyclic Hardy defect of [C120](../claims/Yin_C_A0120_v1.md#statement)), and full-matrix regular invertibility \(\Sigma_{\mathrm{reg}}=\Sigma_{\mathrm{full}}\).
The [untwisted restriction theorem](../audits/literature/PT11/Yin_U001.md#applicability-boundary-for-scaling-hnn) and [singular covariance](../audits/literature/Shl00/Yin_U001.md#relative-free-entropy-and-applicability-boundaries) remain limitations of the earlier derivation proposal.
By C382 v9 the two gaps for the original presentation, for every signed scaling pair, are now equivalent to the one equality \(D_V\cap U_{\langle b\rangle}=\mathbb C(b)\).
The comparison is now relevant to a wider class of graphs because a commensuration may identify the two intersection fields even before their rationality is known.

The [single-stable-letter theorem](../claims/Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface), independently checked in [R316](../audits/reviews/Yin_R_A0316_v1.md#single-letter-finding), supplies a new actual interface outside the covered analytic-double class.
For the scaling HNN group over \(V=\Gamma(3)\), it proves injectivity of \(a\otimes d\mapsto atd\) on a precise rational family whose denominators lie in the Heisenberg centralizer of the edge generator.
Two explicit bounded rational vertex coefficients nevertheless have no common nonzero scalar group-ring denominator, so merely enlarging scalar-clearing searches cannot give arbitrary tensor injectivity.
The first possible two-term failure is exactly the unresolved equality
\[
D(V)\cap tD(V)t^{-1}
=\{f(b):f(b),f(b^2)\in D(V)\}
\stackrel{?}{=}\mathbb C(b).
\]
The functions here are actual measurable cyclic affiliates.
Every such function admitting even one scalar group-ring denominator on either side is already rational, so a useful next probe must use genuine matrix denominators or a separately verified subgroup-intersection theorem.
Kie20 Proposition 4.6 supplies subgroup inclusion only; the inspected statement and proof do not settle this intersection.
A positive answer removes all two-term cancellations, while a negative answer gives an explicit actual tensor kernel; neither alone decides all tensor lengths or canonical matrix rank.
This bounded intersection investigation resumes the route without adopting global division, unrestricted Tor vanishing or an abstract-to-canonical rank equality.
The [finite-index and tower boundaries](../claims/Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries), independently checked in [R322](../audits/reviews/Yin_R_A0322_v1.md#whole-finding), now rule out two shortcuts.
For every finite-index subgroup with actual division closure a division ring, descent holds even without normality; the chosen congruence chain consequently identifies the cyclic affiliated intersection with the decreasing intersection of its finite-index division rings.
It does not interchange division closure with that infinite intersection.
The actual cyclic subgroup is not a retract of any finite-index subgroup containing it, by an explicit Heisenberg commutator, so the finite-cover free-factor argument is unavailable here.
The fixed input \((2-u)^{-1}\) has finite-index expectations of unbounded cyclic pole degree despite scalar denominators and two support labels; their limit is rational, and the obstruction concerns only fixed cyclic coefficient realizations.
Further tower enumeration or virtual-retraction searches are deferred.
The next matrix test is whether a nonzero \(a-b_0d^{-1}c_0\) with coefficients in \(\mathbb CV\) and \(d\ne0\), when it lies in \(U(\langle b\rangle)\), must lie in \(\mathbb C(b)\).
This goes beyond the single scalar-fraction class; either outcome still leaves the separate simultaneous-squaring and higher-rank requirements visible.
The [opposite-root theorem](../claims/Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent), independently checked in [R326](../audits/reviews/Yin_R_A0326_v1.md#whole-opposite-root-finding), proves polynomial descent for every bounded coefficient in the cyclic algebra of \(u=I+3E_{21}\), with arbitrary finite V coefficients on both sides.
The actual opposite cyclic roots have trivial intersection after every vertex conjugation, which also gives an affiliated tensor injection with one fixed right subgroup algebra.
For unbounded coefficients, moving the right group labels can create several different subgroup algebras; the same cutoff argument does not eliminate them.
A fixed scalar Poisson pencil tends to zero in measure while its H-expectation stays one, so fixed size and coefficient space do not justify passing expectation through this limit.
The [common-subgroup theorem](../claims/Yin_C_A0382_v4.md#decision-reviewed-common-subgroup-descent), independently checked in [R327](../audits/reviews/Yin_R_A0327_v1.md#whole-common-subgroup-finding), resolves the normalizer case and a larger explicit non-Ore subgroup class for arbitrary affiliated cyclic coefficients.
The [two-root outer-algebra theorem](../claims/Yin_C_A0382_v5.md#decision-reviewed-two-root-outer) and the [arbitrary two-label theorem](../claims/Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent), independently checked in [R328](../audits/reviews/Yin_R_A0328_v1.md#whole-two-transvection-finding), go beyond that entry test.
Every subgroup generated by two actual conjugates of the opposite transvection has trivial intersection with every vertex conjugate of the target cyclic subgroup, by an exhaustive commuting, nilpotent or free-pair calculation.
Consequently either outer coefficient may have any two support labels in V, while the other outer support is unrestricted; cyclic r may be unbounded, nonrational or a zero divisor.
If the output lies in U(H), it is a finite H polynomial.
The separate v5 result also permits an arbitrary outer coefficient in the actual two-root free subgroup.
The [three-transvection boundary](../claims/Yin_C_A0382_v7.md#decision-reviewed-three-transvection-boundary), independently checked in [R329](../audits/reviews/Yin_R_A0329_v1.md#whole-three-transvection-finding), resolves that structural test negatively at its first possible size.
For the three labels \(c=I+3E_{13},z=I+3E_{32},b\), the subgroup generated by their conjugates of u contains the explicit nonzero power \(b^{3^{15}}\).
Thus no containing subgroup can satisfy the extraction theorem's conjugate-intersection hypothesis; removing any one label returns to the proved pair case.
The fixed triple is irreducible on its complex three-dimensional matrix space, but neither this fact nor the nonzero intersection supplies a nonrational Schur output.
The [finite quotient argument](../claims/Yin_C_A0382_v8.md#statement), independently checked in [R333](../audits/reviews/Yin_R_A0333_v1.md#whole-finding), resolves this test with both supports arbitrary, even for an unbounded measurable function of \(u\).
Individual translates have finite intersections in the congruence tower, regardless of the subgroup they generate.
Finite sums of rational functions on arbitrary translated cyclic subgroups also descend to \(\mathbb C(b)\) when the sum belongs to \(U(\langle b\rangle)\).
For general matrix denominators no such support bound is available.
The [rank argument](../claims/Yin_C_A0377_v7.md#what-follows-inside-the-actual-affiliated-algebras) instead places all such edge coefficients together with each individual vertex in a group with integral ranks.
The [sofic ambient theorem](../claims/Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) obtains the required embeddings without an analytic group by the [finite permutation theorem](../claims/Yin_C_A0393_v1.md#statement).
It still assumes a common homomorphism and a single finite auxiliary image.
For a new amalgam, test whether the same vertex calculation follows from compatible maps on finite-index subgroups separately for each vertex and their extensions across the added copies.

The [finite cyclic-coset theorem](../claims/Yin_C_A0370_v1.md#statement), independently checked in [R270](../audits/reviews/Yin_R_A0270_v1.md#exact-intersection-with-finite-cyclic-coset-legs), proves the exact vertex intersection when every primitive in both vertex decompositions has the specified finite-coset legs.
Its right and left modules are \(X=\ell^2(C)\otimes_{\mathbb C[C]}\mathbb CG\) and \(Y=\mathbb CG\otimes_{\mathbb C[C]}\ell^2(C)\), respectively.
Flatness and the actual Bass--Serre bimodule sequence apply to every discrete amalgam with an infinite cyclic edge.
The resulting finite-rank edge primitive is unique even among all finite-rank operators.

The same fixed result shows why cyclic coefficient cancellations and Hilbert--Schmidt approximation cannot supply this primitive in general.
Its rank-two cyclic operator has zero translated coefficient sums but no Hilbert--Schmidt edge primitive.
The edge augmentation image is not closed, and the central-edge calibration puts that operator in neither vertex augmentation subspace.
The full Hilbert module is not flat over the actual congruence-double group ring; that statement is distinct from the Tor assertion in the [SP25 v2 original](../literature/pdf/SP25--arxiv-v2.pdf#page=28).

The [Ore comparison](../claims/Yin_C_A0370_v2.md#statement), independently checked in [R272](../audits/reviews/Yin_R_A0272_v1.md#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target), now proves both the Hilbert and affiliated vertex tensor injections when the vertex group ring is Ore and every nonzero scalar is regularly injective.
The two vertex primitives may then be arbitrary finite-rank operators, while the target operator still needs finite-coset legs.
Its actual free-group ideal shows why flatness of a module and division of the target alone do not provide the missing multiplication injection without Ore.
The central-edge calibration is already covered by known Atiyah results and supplies no new group class.

The [double-coset theorem](../claims/Yin_C_A0370_v3.md#statement), independently checked in [R276](../audits/reviews/Yin_R_A0276_v1.md#double-coset-equivalence-and-its-conditional-comparison), now reduces the full localized-leg multiplication injection exactly to the single cyclic-leg maps for the nontrivial intersections.
Trivial intersections impose no extra condition.
The centralizer certificate works in an actual non-Ore free-group calibration.
It is false at the identity component of the original congruence vertex, where an independent commuting group element lies outside the cyclic rational field.
That failure does not refute the actual multiplication map, but the strong-centralizer branch is complete and deferred for that calibration.

The [unrestricted calibration](../claims/Yin_C_A0370_v4.md#statement), independently checked in [R281](../audits/reviews/Yin_R_A0281_v1.md#full-finite-rank-intersection-in-the-actual-free-calibration), completes the full finite-rank target for \(G=F(b,a,c)\), with vertices \(F(b,a),F(b,c)\) and edge \(\langle b\rangle\).
The actual universal localizations give first self-Tor vanishing, the split coproduct sequence identifies the affiliated diagonal, and cyclic PID flatness reflects its injectivity to the whole Hilbert tensor.
Both the target and the vertex primitives are unrestricted finite-rank operators, and the edge primitive is unique.
This settles the calibration without adding a group to known Atiyah coverage.

For an unknown amalgam, identifying the actual global division closure as a division ring and the required universal localization remains unsupported.
Vertex information alone does not provide that input, and the [SP25 selected original](../literature/pdf/SP25--arxiv-v2.pdf#page=12) assumes the relevant Tor vanishing in Theorem 2.17.
Further enlargement of the known free calibration remains deferred.
The [source application to the congruence vertices](../ledger/Yin_L_A0001_v2.md#remaining-double-obstruction), independently checked in [R293](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability), now makes the actual vertex division input explicit.
It does not supply the vertex universal-localization identifications or the global comparison and Tor vanishing.
The subsequent [analytic-double theorem](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), independently checked in [R304](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding), proves complex strong Atiyah for the entire actual congruence double by a different argument.
The standard torsion-free strong-Atiyah interface therefore supplies its actual global division property.
The graph of vertex division rings over the actual intersection field now has the localization and Tor conclusions of C398 by C382 v9.
For the presentation over the cyclic rational field one must still determine the intersection.
Further localization work on this already covered group is deferred unless it supplies a transferable input for groups outside that class.
The [completed endpoint comparison](Yin_S_A0012.md#current-allocation) remains deferred for the same coverage reason.

## Mechanism and missing bridge

For \(G=A*_C B\) with known torsion-free Atiyah vertex groups, investigate the \(*\)-regular closure amalgam and its \(\operatorname{Tor}_1\) obstruction from [SP25, Conjecture 7.1](https://arxiv.org/html/2409.12268v2#S7).
The [survey's infinite-edge probe](../ledger/Yin_L_A0001_v1.md#infinite-edge-probe) fixes the ring, coefficient field and unresolved implication.
The published finite-edge theorem supplies a baseline; in a torsion-free graph of groups those edges are trivial.
The [complete selected graph-support calibration](../claims/Yin_C_A0121_v4.md#statement) now resolves its original row family but leaves the unknown-rank saturation step open.
For graphs with the required agreement the filtration argument now supplies the hypothesis of the localization theorem, including for all pairs of modules in (5).
For arbitrary vertices satisfying the integer rank condition, agreement at their incidences is still missing, as is a general proof of the required Tor vanishing over the smaller rings.

A complete-pencil refutation still needs the actual finite coefficients, all three constant identities and both original rank increments of [C358](../claims/Yin_C_A0358_v1.md#statement).
The [free-by-cyclic calibration](../claims/Yin_C_A0367_v1.md#statement) retains nonzero off-diagonal compressions and an already covered ambient group.
The canonical half-circle edge projection in the congruence double has no supplied finite pencil meeting those requirements, and the complete C121 row family excludes its proposed rank-two support case.
These comparisons supply no new complete-pencil candidate, and the completed tensor comparison does not provide one.

The [KLS17 audit](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared) reinforces the need to verify this exactness interface: an equality in G_0 is not an available stable module isomorphism, and induction to the affiliated algebra needs its own justification on the relevant exact sequences.
Finite-subgroup projective generation with a separately known semisimple target is usable, but supplies no replacement for the infinite-edge Tor or dimension-flatness argument.

## First discriminating step

The [two-tree theorem](../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange), with [independent review](../audits/reviews/Yin_R_A0381_v1.md#tree-exchange), excludes odd solutions in the factor exchange for locally finite trees with finite pair stabilizers and a torsion-free group.
The corresponding denominator is one, even with infinite quotient graph.
The [bounded-torsion extension in S36](../claims/Yin_C_A0640_v1.md#decision-reviewed-tree-induction) shows what persists for the same action without torsion-freeness.
The lifting argument now keeps equivariant projective summands over the original group algebra.
Finite-subgroup induction then gives the full center-valued conclusion when the orders of the pair stabilizers are uniformly bounded.
The finite generation step uses the second tree through stabilizers with finite intersection.
A third permuted tree would require an argument for larger intersections even when the stabilizers of triples are finite.
For a finite extension exchanging two classes of free vertex groups with nontrivial intersection, the [working argument](../drafts/Yin_D_A0083.md#the-intended-application-to-two-classes) proposes using the intersection as coefficient subgroup.
The [projective lifting result](../claims/Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex) supplies integrality on projectives over that intermediate ring.
The expansion and finite generation arguments with division rings of stabilizers are unfinished, so there is no extension of the two-tree theorem to this case here.
For subgroup agreement, test whether the unique maximizing projection is forced into the subgroup algebra by the action of automorphisms fixing the subgroup pointwise.
At a cyclic arithmetic subgroup, separate this support question from rationality of the resulting coefficients.
State separately whether the target is exact Tor vanishing or only vanishing of its von Neumann dimension, and verify which conclusion would imply the required rank property.
Screen proposed examples against locally indicable, class \(\mathcal C\), virtually special and other applicable published cases.

## Finite extensions without preservation of the action

The [graph criterion in S1](Yin_S_A0001.md#localization-at-many-free-subgroups) now works with all conjugates of all the vertex denominator lists.
The [geometric cases of C657](../claims/Yin_C_A0657_v1.md#geometric-consequences) use bounded finite stabilizers of pairs of vertices.
The ambient trees may have infinite valence.
In three directions any two of the trees suffice for the stabilizer bound needed in each local calculation, and the bound is required for every pair.
For two trees the same argument applies when the group acting on the trees has no subgroup isomorphic to \(\mathbb Z^2\), or under the stated exclusion of a cocompact action on a product of two leafless subtrees with branching.
The [verification](../audits/reviews/Yin_R_A0607_v1.md#finding) includes the passage to locally finite invariant subtrees and the use of the two-tree assembly result.
A bounded finite stabilizer only for triples of vertices allows infinite two-coordinate stabilizers and does not give the required free action of each free vertex subgroup on the second tree.
This is the case left for the comparison with nontrivial coefficient rings.

## Multiplication for several vertex localizations

On 15 December 2026 [C664](../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products) gave stable flatness of each graph localization and of the formal simultaneous localization when the stabilizers of full tuples have uniformly bounded finite orders.
For arbitrary trees the tensor kernel for two directions is the second Tor of the two quotients of \(D\) by the respective graph rings.
For two trees all the positive Tor groups of the rings themselves already vanish.
Neither assertion establishes multiplication injectivity.

For locally finite trees the stabilizers are commensurated.
A double coset calculation and conditional expectation identify the two-ring intersection and give injection for products of any number of vertex rings.
The [review](../audits/reviews/Yin_R_A0615_v1.md#finding) includes the identification of the formal and actual simultaneous rings in this case.

[C666](../claims/Yin_C_A0666_v1.md#decision-reviewed-graph-induction) removes local finiteness.
In the presentation over a graph ring, the initial vertex spaces embed in the presented module.
For induction from a subgroup, the initial spaces remain embedded because the different labels at a vertex belong to distinct double cosets.
This gives faithful flatness for the graph ring of every subgroup and then injectivity for the multiplication by its division closure.
The second Tor vanishes by applying this to the vertex and edge terms of the other tree.
[R617](../audits/reviews/Yin_R_A0617_v1.md#finding) verifies the argument including infinite stabilizer indices.

## Comparing supports after localization

[C667](../claims/Yin_C_A0667_v1.md#decision-reviewed-free-supports) and [R618](../audits/reviews/Yin_R_A0618_v1.md#finding) compare the generators attached to free subgroups on the whole tree.
After extension to the graph ring the induced simple modules split as finite sums of simples.
A common summand forces commensurability up to conjugacy.
The Fourier calculation gives a square summable family of intertwiners on the intersection.
Taking a spectral projection above a positive threshold forces a finite quotient of the entire axis hull by that intersection.
This step uses freeness of the inducing groups on the chosen tree, and permits arbitrary valence of the ambient tree.

Together with the [common category for several pairs](Yin_S_A0001.md#a-quotient-for-several-pairs-of-trees) this gives the first projective surjection and sharp denominator for every finite overgroup in the two-tree setting with the stated bound.
For three or more trees, vertex tuple stabilizers can be finite while all the pair stabilizers are infinite.
For a graph of virtually free groups and one conjugated tree action, the free inducing groups need not act freely on that tree.
Test whether an induced module from a free subgroup \(L\) still splits when the scalar presentation of the simple has to be replaced by a presentation over the graph ring for the action of \(L\).
The presentation can have nontrivial stabilizer coefficients at both edges and vertices.
The cancellation of the off-diagonal traces in [C667 (29)](../claims/Yin_C_A0667_v1.md#orthogonal-complements) must then be checked after stabilizer induction.
The working [strict Gurvits scaling note](../drafts/Yin_D_A0097.md#an-alternative-for-a-freely-acting-subgroup) records an alternative strict inequality in the freely acting case, while the unreviewed [neighboring-map rank formula with stabilizers](../drafts/Yin_D_A0088.md#a-rank-formula-for-neighboring-maps-with-stabilizers) supplies a candidate Hall-expansion presentation criterion on locally finite trees without resolving noncommutative stabilizer scaling at arbitrary valence.

## Taking more than two successive trees

For a fixed class of commensurable vertex groups the [tree recovered in S1](Yin_S_A0001.md#a-chain-fixed-up-to-commensurability) lets the next step use the whole stabilizer of that class in the overgroup.
This avoids assuming that each original action extends.
[C689](../claims/Yin_C_A0689_v1.md#permutations-of-trees) gives the conclusion for a product of three trees whenever one direction is fixed and its stabilizers satisfy the comparison, allowing arbitrary valence in the other two.
For an action transitive on all three directions test simultaneous induction from the three localizations.
Check whether the modules supported over one pair which survive the third localization can contribute a nonzero class after cyclic induction.
A calculation only after restriction to the subgroup preserving each tree could lose the factor of three at issue.
In the unreviewed [three-localization dual-relation-module draft](../drafts/Yin_D_A0088.md#duals-of-the-actual-relation-modules), intersecting the full localized duals is infinitely generated with noninjective tensor multiplication even on [a torsion-free transitive order-three extension](../drafts/Yin_D_A0088.md#a-torsion-free-transitive-action) of denominator one, showing that three-direction descent must select a smaller compatible finite subcomplex.
The same draft records unverified [multi-ring word intersections](../drafts/Yin_D_A0088.md#intersections-for-arbitrary-words-with-a-common-vertex-ring) for the tuple-stabilizer case.

## Separation before restoring the scaling

The [edge calculation in C702](../claims/Yin_C_A0702_v1.md#the-centralizing-loop-and-the-auxiliary-loops) uses an edge subgroup that is not separable in the entire vertex.
In the vertex without the scaling action, bound the denominators of the rows and columns by \(2^m\) and those of their pairings by \(2^{2m}\).
Restoring integral coordinates makes the central parity test a congruence modulo \(2^{2m+1}\).
Apply the intersection ring criterion on these increasing groups, then restore the scaling where its action is used.
The [review](../audits/reviews/Yin_R_A0653_v1.md#finding) distinguishes the two auxiliary loops with finite-index edge maps from the centralizing loop and the original loops.

For a new occurrence of this issue first check that the intersection computed in a smaller group still gives the needed coefficient ring when scaling is restored.
A compatible family of finite quotients of the whole graph would ask for more.
The result on [the selected groups in S43](Yin_S_A0043.md#integral-ranks-and-a-limit-on-transfer) uses the determinant tests separately when passing to mixed products.

## Comparing the incidences on the original vertex

The [height calculation of S45](Yin_S_A0045.md#arbitrary-torsion-under-one-determinant-bound) removes the amalgam and all centralizer hypotheses in the comparison at an abelian subgroup, assuming \(D\) at its vertex.
The [finite-index compression and graph transfer](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges) give the expected supports, projective generation and the exact sum of rank groups for virtually abelian edges of individually bounded torsion.
For unbounded edge torsion retain the comparison at the rank closures.
For the original regular rings it remains necessary in this argument to have the edge rings rank closed.

This also applies before passing to any of the tree hierarchies with finite extension tests in [S36](Yin_S_A0036.md#route).
In a new decomposition first ask if the incident subgroup intersects an appropriate normal subgroup in a virtually abelian group.
This permits nonamenable incident subgroups and different quotients at the two ends of the edge.
The conclusion does not identify a common finite cover or a splitting of a finite extension.

## Directed unions inside a fixed vertex

[The parameter identity in C734](../claims/Yin_C_A0734_v1.md#realizing-the-parameter-in-an-amalgam) realizes the maximum over subgroup projections at a dyadic parameter as an actual meet in a two-vertex amalgam.
The projection in the extra factor has trace one minus the parameter.
For a fixed regular input, rank continuity in the class then gives a uniform radius for approximating that maximum by restricting the subgroup to the short words in the input labels.
[Interchanging the two lattices](../claims/Yin_C_A0725_v1.md#interchanging-the-lattices) permits the input to stay over the fixed vertex group.
This proves comparison on the directed union if it holds at every stage.
The [review](../audits/reviews/Yin_R_A0685_v1.md#finding) covers both classes, including the half projection hypothesis when no torsion is allowed.

Under individual determinant class throughout all groups, [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) therefore extends to comparison at all locally virtually abelian edges.
For an unconditional result under signs just on the vertices, [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) allows arbitrary amenable edges whose intersections with the common kernels of the sofic images are virtually abelian.
The [selected nonsofic vertices](Yin_S_A0001.md#arbitrary-amenable-edges-on-the-torsion-free-family) give one application.
For the determinant question use [the separate path bound in S42](Yin_S_A0042.md#scalar-minima-and-the-cost-of-a-path) when the edge meets that kernel trivially.

## Torsion-free graph tests

For a graph of torsion-free vertex groups with finite rank denominators individually and locally virtually abelian edge groups, [C737](../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis) only requires individual determinant class on torsion-free groups.
The conclusion includes the sum formula for the groups of nullities and equality of the two actual closures.
This uses the [separate selector of S44](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate) if strong Atiyah fails.
[The review](../audits/reviews/Yin_R_A0688_v1.md#finding) distinguishes this graph statement from the intersection assertion that still uses failure of strong Atiyah.

## Decision conditions and contribution

Continue when a verifiable condition on the edge embeddings removes the identified obstruction.
A proof for an already covered example is a mechanism test; a new permanence statement needs an example or scope comparison showing what it adds.
Pause a formulation that merely restates the Tor conjecture without an approach to its vanishing or the subsequent analytic-closure comparison.
Even a successful cyclic-edge theorem would leave arbitrary torsion-free groups outside the demonstrated construction.
