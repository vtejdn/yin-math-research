---
author: Yin
---
# Integer-rank approximation by covered quotient groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer integer kernel dimensions along specified marked-group approximations, separating existing convergence theorems from genuinely missing inputs. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Test rational kernel-projection membership via finite-model rank convergence in sofic and amenable marked limits (C144 and C156). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Separate a failure forced by finite word tests from one appearing only in marked limits, and try to exclude the latter using injective operators. |

## Current allocation

This main strategy owns external marked-group and covered-quotient rank approximation \(G_i\to G\), including the two-rank finite-model criteria for A0003 ([C144](../claims/Yin_C_A0144_v1.md#statement) and [C156](../claims/Yin_C_A0156_v1.md#statement)).

The [coefficient transfer by products with the limit](../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit), independently checked in [R391](../audits/reviews/Yin_R_A0391_v1.md#products-with-the-limit), shows that for all torsion-free groups continuity for integral matrices is equivalent to continuity for all complex matrices.
A discontinuity at a complex specialization is detected on a product of the varying group with fixed copies of its limit and a free abelian group.
This leaves the original question of continuity for integral matrices.
The computability conclusion is individual and likewise changes the group.

The [rank jump dichotomy](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), independently checked in [R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps), separates the two obligations for all torsion-free groups.
A failure either persists under finitely many word tests or yields a kernel dimension that computes a jump relative to the word problem.
In particular integer ranks on finitely presented torsion-free groups and complete deletion on finitely generated torsion-free groups together are equivalent to universal integer ranks.
The [injective construction](../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) and [R390](../audits/reviews/Yin_R_A0390_v1.md#injective-determinants) turn a failure confined to marked limits into one injective positive integral matrix of determinant zero.
Thus even individual positivity on injective inputs at word problem degree \(0'\) would suffice to pass from the finitely presented case to the general case.
Each closed edge supplies one equation to each of its adjacent intervals, so the construction introduces no independent kernel coordinates.
Neither the finite word obstruction nor the vanishing determinant on an injective input is currently excluded.
Give priority to arguments that remove an obstruction on one entire branch.
Changing the marking size or normalizing the target nullity alone leaves these two obligations intact.

The [Taylor rank formula](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) and [R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks) now treat rational affine actions by comparing a fixed prime and varying truncation order, then letting the prime grow.
The [polynomial action strategy](Yin_S_A0015.md#current-allocation) handles the additional integrality argument and the separate nonsplit case.

The [single-orbit theorem](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit), independently checked in [R355](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit), gives an exact universal test on two fixed elements of one finitely presented torsion-free group.
Use the decreasing moments in (2) there for the conjugates at odd distances.
If the group itself has integral ranks and the conjecture nevertheless fails, one fixed integral pencil has injective samples with unnormalized logarithmic determinant tending to minus infinity and with every prescribed limiting zero mass strictly between zero and one available along subsequences.
Thus checking actual kernels in the universal finitely presented group alone still leaves a second possibility.
The observation that an integer rank dominates the regular rank in that case gives no equality for arbitrary subgroups.

A uniform positive lower bound for determinants of integral matrices over this fixed group already fails in size two.
Under the prime-field existence theorem used in [C434](../claims/Yin_C_A0434_v1.md#decision-reviewed-rational-determinants), every positive rational number occurs, even with inverse in \(\ell^1\).
The [independent review](../audits/reviews/Yin_R_A0376_v1.md#rational-determinants) covers the transfer to the restricted pencils of C415.
Their coefficient triples vary with the prescribed determinant.
For each individual template the homomorphic images of the chosen marked pair inherit a common bound on the inverse.
Testing the second alternative of C413 directly with determinants would require one fixed triple and estimates across its marked samples.
The alternative argument in C448 instead changes both the operator and the ambient group.

The [fixed word problem theorem](../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) and [R356](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem) give an exact single-group test on a different group, of word problem degree \(0'\).
Every nonempty effectively closed class of marked groups has a representative in it when the class requires torsion-freeness.
The four-letter example excludes a general argument replacing such a representative by one with enumerable relations.
Seek an additional property of the spectral classes in (3) there that would allow this replacement, or test directly whether the uniform moment implications of C413 have finite certificates.
The [single-direction theorem](../claims/Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) and [R357](../audits/reviews/Yin_R_A0357_v1.md#one-dimensional-edge) allow the narrower orbit and integer coefficient restrictions in (9) there.
On 2026-12-12 the [scaling HNN theorem](../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient), independently checked in [R304 v7](../audits/reviews/Yin_R_A0304_v7.md#whole-finding), reopened this route jointly with [S_A0002](Yin_S_A0002.md#current-allocation).
It establishes complex strong Atiyah for every scaling pair of nonzero exponents with equal three-adic valuations, including \(1,2\), and gives complete deletion there.
A finite permutation representation can preserve the edge exclusions lost by the analytic coordinate on each interval.
Only the auxiliary finite-index kernel needs a separating family with a prescribed agreement on one vertex.
The [whole-group obstruction](../ledger/Yin_L_A0088_v1.md#every-finite-image-kills-the-same-word) remains in force.

The [transvection theorem](../claims/Yin_C_A0377_v10.md#decision-reviewed-transvection-graphs), independently checked in [R304 v10](../audits/reviews/Yin_R_A0304_v10.md#finding), removes the restriction on the two valuations.
After passing to the character kernel, the finite subgraphs admit covers with matched cyclic actions.
Choose a prime for one original vertex, then average the other embeddings over changes of basis and different powers of this prime.
A triangular system matches the probability laws of the valuations, and the final finite changes of basis match the two primitive directions at each valuation.
Only the component containing the prescribed original embedding is needed.

The [square-zero result](../claims/Yin_C_A0377_v11.md#decision-reviewed-square-zero-graphs), independently reviewed in [R304 v11](../audits/reviews/Yin_R_A0304_v11.md#finding), allows arbitrary ranks when the primitive differences retain their ranks at all the chosen primes.
Pass to the normal subgroup given by the covering tree and use the extension theorem with locally indicable quotient.
On each finite subtree repeated blocks first align the rational ranks along each edge.
The lattice estimate (5) controls the total change of elementary divisors, and the two sums in (9) force termination of the matching construction even when ranks differ at a vertex.
The [intersection-ring theorem](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) and [rational conjugacy result](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges) now remove the rank condition for square-zero differences.
The respective independent reviews are [R316 v2](../audits/reviews/Yin_R_A0316_v2.md#separable-graph-kernel-finding) and [R304 v12](../audits/reviews/Yin_R_A0304_v12.md#finding).
Enlarge the vertices on each finite subtree to full principal congruence groups, retaining the actual edge images.
Rational conjugacy then identifies finite-index subgroups even at different primes.
The example with elementary divisors one and three is covered.
A further approximation needs a pair beyond the simultaneous conjugacy assumption or a new argument about the rank of the ambient extension.

The [finite permutation theorem](../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products), independently reviewed in [R334](../audits/reviews/Yin_R_A0334_v1.md#finding), provides integral ranks for a finite set of free group coordinates permuted by a torsion-free sofic group with integral ranks.
The [sofic ambient theorem](../claims/Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient), independently reviewed in [R304 v8](../audits/reviews/Yin_R_A0304_v8.md#whole-finding), applies this to arbitrary finite quotients separating incidences together with a fixed auxiliary image.
Residual finiteness of the ambient group is unnecessary.
For any separable subgroup of a finitely generated torsion-free sofic group with complex strong Atiyah, the double and the extension centralizing the subgroup now have the same properties.
The restricted wreath result allows an infinite set with separable stabilizers by a marked limit.

The [analytic-double theorem](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), independently checked in [R304](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding), proves complex strong Atiyah for every double \(V*_H V\) with \(V\) a finitely generated subgroup of one torsion-free compact three-adic analytic pro-three group \(P\) and \(V\cap\overline H^{\,P}=H\).
It includes the original \(\Gamma(3)*_{\langle I+3E_{12}\rangle}\Gamma(3)\) and all its finite complex matrices.
Finite coset quotients preserve each finite reduced free-kernel word.
Equivariant embeddings place the resulting whole-group images in torsion-free analytic pro-three groups, and the precise JZ19 marked-rank theorem makes their integer regular ranks eventually equal to the original rank.
This closes the previous all-word separation gap for the stated class, without a universal-localization or Tor premise.

The [free-word theorem](../claims/Yin_C_A0376_v1.md#decision-reviewed-free-word-separation), independently checked in [R299](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness), now separates every nonidentity word in \(\langle a_1,a_2\rangle\) by a word-dependent whole-double map to a covered image group.
It also gives one block product for every finite selected set, a nilpotence-class bound for every centralizer twist at each fixed symmetric-power degree, and the sharp degree-five witness for the specified higher commutator.
The diagonal family nevertheless kills \(s_1s_2^{-1}\) for \(s=I+3E_{21}\), in every degree and finite block product.
It therefore cannot furnish the required approximants for the entire double.

The [combined-twist and short-word probes](../drafts/Yin_D_A0034.md#a-combined-twist-detects-a-mixed-commutator) retain separate useful diagnostics, including a fixed three-twist family that detects all words of syllable length at most three but kills a nonidentity four-syllable word.
They are not inputs to C377, and further twist searches on the now covered double are deferred.
The [selected recent linearity-source comparison](../drafts/Yin_D_A0034.md#a-related-linearity-theorem-and-its-present-scope) remains confined to its actual statement-level findings.

The [compatible-amalgam extension](../claims/Yin_C_A0377_v2.md#decision-reviewed-compatible-amalgams), independently checked in [R304 v2](../audits/reviews/Yin_R_A0304_v2.md#compatible-amalgam-finding), now covers different finitely generated vertices in the same ambient group with the same edge relatively closed in both.
It enlarges the intermediate edge to the closure intersection in the generated overgroup and preserves every original reduced syllable.
The [compatible-HNN theorem](../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn), independently checked in [R304 v3](../audits/reviews/Yin_R_A0304_v3.md#compatible-hnn-finding), also covers one associated isomorphism implemented by a specified ambient conjugator, with both associated subgroups relatively closed.
Its two Britton orientations and embedding through a centralizer extension are proved; iteration alone gives no common analytic ambient realization for a larger graph.

The [finite-graph theorem](../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs), independently checked in [R304 v4](../audits/reviews/Yin_R_A0304_v4.md#finite-graph-finding), resolves the simultaneous construction from one actual whole-group map into \(P\), injective on every vertex, with every incident edge relatively closed there.
The quotient-edge kernels agree, every finite reduced loop survives on a tail, and the specified finite-image kernel is free of finite rank.
Its normalized wreath embedding and pullback give the required whole analytic image groups.
The [general-prime theorem](../claims/Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs), independently checked in [R304 v5](../audits/reviews/Yin_R_A0304_v5.md#general-prime-finding), proves the same statement for every fixed prime, including two using the deeper auxiliary congruence subgroup.
This covers all finite graphs under the stated map and incidence assumptions, without finite generation of the edges, and yields eventual equality of each fixed complex matrix rank.
The result closes the anticipated quotient, free-kernel and prime restrictions; further word-length or graph-size tests within this class would not address the remaining all-group gap.
The [Klein-bottle calibration](../drafts/Yin_D_A0034.md#failure-of-the-three-adic-coset-construction-without-relative-closedness) shows why the specific three-adic coset construction can lose a nonidentity word when relative closedness is dropped, although that group itself has strong Atiyah.
Compatibility and relative closedness are still not supplied for arbitrary torsion-free groups.

The [ambient-automorphism HNN theorem](../claims/Yin_C_A0377_v6.md#decision-reviewed-ambient-automorphism-hnn), independently checked in [R304 v6](../audits/reviews/Yin_R_A0304_v6.md#ambient-automorphism-hnn-finding), now gives a different extension mechanism.
Finite intervals in the stable-exponent kernel satisfy the finite-graph theorem after the vertex maps are transported by powers of the ambient automorphism.
Their directed union gives the actual normal kernel, and the corrected Sch00 theorem passes all complex integer ranks through its cyclic quotient.
The congruence inversion example satisfies strong Atiyah even though every pro-three whole-group map kills its nonidentity edge generator.
Thus integer-rank coverage has advanced beyond the previous same-prime separation mechanism; several stable letters and a nonabelian free quotient are not covered by this argument.

The [scaling HNN comparison](../ledger/Yin_L_A0088_v1.md), independently checked in [R313](../audits/reviews/Yin_R_A0313_v1.md#separation-obstruction-finding), gives a sharper remaining boundary.
For the relation \(t^{-1}bt=b^2\) over the congruence vertex, one explicit nonidentity mixed word dies under every homomorphism to a residually finite target.
Every pro-prime target already kills the edge generator, and the displayed torsion-free linear image loses the second incidence condition.
Consequently increasing word length, changing primes or choosing another residually finite image family cannot separate this group.
The [published HNN soficity theorem](../audits/literature/CD11/Yin_U001.md#hnn-soficity) applies to its cyclic edge, but its approximately multiplicative finite models supply no integer-rank assertion.
The [positive source and subgroup comparison](../ledger/Yin_L_A0088_v2.md), independently checked in [R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding), further limits the remaining investigation.
FSP26 gives an abstract division-ring embedding of the entire complex group algebra, so this group is already a positive A0002 case.
The actual subgroup generated by the residual-word labels is free-by-cyclic and has full canonical integer-rank coverage; the same holds for the original arithmetic vertex.
The [finite-interval proof](../claims/Yin_C_A0377_v7.md#the-scaling-hnn-extensions) now covers arbitrary finite matrices over this entire HNN group.
The unresolved comparison is between canonical regular rank and the abstract division rank; the cited theorem does not identify its target with the actual affiliated division closure.
The [single-letter investigation](Yin_S_A0002.md#current-allocation) concerns this stronger comparison.

## Mechanism and known inputs

For a marked-group approximation \(G_i\to G\), transport one finite word matrix with fixed complex coefficients to matrices \(A_i\).
If the \(G_i\) are torsion-free Atiyah groups and their kernel dimensions converge, integrality passes to \(G\).
The [survey's approximation probe](../ledger/Yin_L_A0001_v1.md#approximation-probe) records this finite-lattice argument, a sufficient small-spectrum estimate and the two main failure modes.

Reuse JZ19 when the approximating groups are sofic, and JZLA20 when the target is virtually locally indicable.
The [amenable subgroup descent](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) now uses the freedom to choose two simultaneous matchings of finite models, as explained in [the graph strategy](Yin_S_A0002.md#current-allocation).
In the former setting, the main remaining question may be the existence of suitable integer-rank approximants rather than analytic convergence.
The sofic \(\overline{\mathbb Q}\)-to-\(\mathbb C\) coefficient upgrade is already known.
The [completed JZ19 tensor step](../claims/Yin_C_A0002_v1.md#statement) supplies its centralizer lower bound, not integer-rank approximants or the algebraic-coefficient Atiyah premise.
Further coverage requires suitable separating approximants or a proved embedding into the covered class before additional general spectral estimates are useful.

The [KLS17 quotient approximation](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) uses a descending normal chain, determinant bounds, algebraic coefficients and isomorphic lifts of every finite quotient subgroup.
For a torsion-free target its lifting condition forces the quotients to be torsion free, so finite quotients with growing denominators do not enter this theorem.
The finite normal core and a fixed trace lattice then control the limiting coefficients.
An application to A0001 still needs an independently supplied quotient family and, when applicable, an explicitly justified coefficient upgrade to all complex numbers.

## First discriminating step

For another candidate, check whether a compatible finite-graph realization or the new normal-cyclic mechanism already covers it before further construction.
For incidences that still need infinitely many additional finite quotient coordinates, the outstanding issue is a denominator bound for the enlarged graph groups.
Test first whether the proof ever needs to control the number of copies before enlarging the graph.
Require each approximation to preserve integer rank, or prove the additional divisibility needed to recover integers from a finer denominator lattice.

## Decision conditions and contribution

Continue only with an explicit family and an input whose verification would extend the available theorem.
Finite quotients with growing denominators, or weak spectral convergence alone, do not close the route.
A successful result covers the demonstrated approximation class; a universal proof still requires showing that arbitrary torsion-free groups admit the needed models.
