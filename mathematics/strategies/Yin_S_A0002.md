---
author: Yin
---
# Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Establish strong-Atiyah integer matrix-rank permanence across infinite-edge amalgams, HNN extensions (including the scaling HNN test group), and subgroup extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish division-closure regularity and complete deletion of the local commutation condition across graphs of groups, cyclic edges, HNN extensions, and finite-index extensions. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Resolve the canonical HNN semifir localization bridge on the scaling HNN group via direct three-label cyclic coefficient extraction and the joint Bass--Serre bimodule-derivation spectral-cutoff test on the cross-corner rank-one commutator equation (coordinated with S_A0013); coordinate the paused finite-extension, amalgamated-subordination, and corner-twisting subroutes. |

## Current allocation

This main strategy governs subgroup-to-overgroup decompositions and Bass--Serre extensions (\(A*_C B\), HNN extensions \(A*_{C,\theta}\), and finite-index extensions \(H\triangleleft G\)), keeping a clear boundary from intrinsic single-group commutator and layer analysis ([Yin_S_A0013](Yin_S_A0013.md#route)) and from scalar zero-divisor normality and amenable \(C^*\)-assembly pinching ([Yin_S_A0010](Yin_S_A0010.md#route)).
It coordinates three paused substrategies: [Yin_S_A0001](Yin_S_A0001.md#route) (finite-index normal crossed products, where two-way transfer of complete deletion for A0003 is already proved in [L73](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer)), [Yin_S_A0005](Yin_S_A0005.md#route) (operator-valued amalgamated subordination and expected cyclic-edge kernel support), and [Yin_S_A0012](Yin_S_A0012.md#route) (unitary corner-deformation rank bounds for mixed amalgam pencils).
On the primary non-amenable frontier \(G_{\mathrm{sc}}=\langle V,t\mid t^{-1}bt=b^2\rangle\) over \(V=\Gamma(3)\), the scalar zero-divisor question A0002 is already positively settled by `FSP26` ([L88 v2](../ledger/Yin_L_A0088_v2.md#abstract-division)) while residually finite quotient separation is proved impossible ([L88 v1](../ledger/Yin_L_A0088_v1.md), pausing [Yin_S_A0003](Yin_S_A0003.md#route)), making \(G_{\mathrm{sc}}\) the decisive open test group for both A0001 and A0003.
The [semifir comparison](../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure) constructs the canonical unital \(*\)-homomorphism \(\Phi:\mathcal S=D_V*_{F,\theta}t^{\pm 1}\to D_{G_{\mathrm{sc}}}\subseteq U_{G_{\mathrm{sc}}}\) satisfying \(\operatorname{rk}_{G_{\mathrm{sc}}}(\Phi(A))\le\rho_{\mathcal S}(A)\) and isolates the exact two analytical gaps separating `FSP26`'s universal division ring \(E_{\mathrm{univ}}=\mathcal S_{\Sigma_{\mathrm{full}}}\) from \(D_{G_{\mathrm{sc}}}\): injectivity \(\ker\Phi=0\) (starting with cyclic intersection \(D_V\cap U_{\langle b\rangle}=\mathbb C(b)\) paired with the unrestricted commutator equation of [C131](../claims/Yin_C_A0131_v1.md#statement) and the cyclic Hardy defect of [C120](../claims/Yin_C_A0120_v1.md#statement)), and full-matrix regular invertibility \(\Sigma_{\mathrm{reg}}=\Sigma_{\mathrm{full}}\).
By [PT11-U001](../audits/literature/PT11/Yin_U001.md#applicability-boundary-for-scaling-hnn), \(V\subset G_{\mathrm{sc}}\) is \(q\)-normal so untwisted affiliated cohomology restriction \(\mathrm{res}^{G_{\mathrm{sc}}}_V:H^1(G_{\mathrm{sc}},U_{G_{\mathrm{sc}}})\to H^1(V,U_{G_{\mathrm{sc}}})\) is injective; differentiating with respect to the stable letter \(t\) therefore requires the Bass--Serre amalgamated bimodule derivation into \(U_{G_{\mathrm{sc}}}\otimes_{U_{\langle b\rangle}}U_{G_{\mathrm{sc}}}\), while [Shl00-U001](../audits/literature/Shl00/Yin_U001.md#relative-free-entropy-and-applicability-boundaries) shows that \(X=t+t^*\) has singular covariance against both \(\tau\) and \(\mathrm{id}\) on \(\mathcal N(\langle b\rangle)\).
In coordination with [Yin_S_A0013](Yin_S_A0013.md#current-allocation), the full-matrix invertibility gap \(\Sigma_{\mathrm{reg}}=\Sigma_{\mathrm{full}}\) on \(G_{\mathrm{sc}}\) is therefore paired directly with the cross-corner rank-one right-commutator equation \(\partial_S K=cqP_e pc\) of [C157 v2](../claims/Yin_C_A0157_v2.md#statement): applying the Bass--Serre amalgamated bimodule derivation annihilates the scaling relator cycles \(t^{-1}bt=b^2\) inside \(\ker\partial_S\) and isolates a concrete spectral-cutoff test \(\mathbf1_{[\varepsilon,1]}(c)\) on the zero-gap outer regularizer \(c\in\mathcal N(G_{\mathrm{sc}})\) alongside direct three-label cyclic extraction ([C382 v7](../claims/Yin_C_A0382_v7.md#decision-reviewed-three-transvection-boundary)).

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
The next question is direct coefficient extraction for this fixed three-label support, beginning with \(r=(1-u)^{-1}\), without replacing its finite linear expression by the whole affiliated ring of the generated subgroup.
Further attempts to prove the same universal subgroup-separation property are deferred; an alternate extraction could still succeed, while general denominators and the original canonical matrix-rank conclusion remain open.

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
The scaling-HNN allocation above tests a different actual ring interface without assuming the desired global division conclusion.
The [source application to the congruence vertices](../ledger/Yin_L_A0001_v2.md#remaining-double-obstruction), independently checked in [R293](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability), now makes the actual vertex division input explicit.
It does not supply the vertex universal-localization identifications or the global comparison and Tor vanishing.
The subsequent [analytic-double theorem](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), independently checked in [R304](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding), proves complex strong Atiyah for the entire actual congruence double by a different argument.
The standard torsion-free strong-Atiyah interface therefore supplies its actual global division property.
This removes that premise as an unknown for this example, while the abstract universal-localization identification and exact Tor equation remain separate.
Further localization work on this already covered group is deferred unless it supplies a transferable input for groups outside that class.
The [completed endpoint comparison](Yin_S_A0012.md#current-allocation) remains deferred for the same coverage reason.

## Mechanism and missing bridge

For \(G=A*_C B\) with known torsion-free Atiyah vertex groups, investigate the \(*\)-regular closure amalgam and its \(\operatorname{Tor}_1\) obstruction from [SP25, Conjecture 7.1](https://arxiv.org/html/2409.12268v2#S7).
The [survey's infinite-edge probe](../ledger/Yin_L_A0001_v1.md#infinite-edge-probe) fixes the ring, coefficient field and unresolved implication.
The published finite-edge theorem supplies a baseline; in a torsion-free graph of groups those edges are trivial.
The [complete selected graph-support calibration](../claims/Yin_C_A0121_v4.md#statement) now resolves its original row family but leaves the unknown-rank saturation step open.
The present bounded module test examines a different exactness interface.
It does not close general Tor vanishing or the analytic-closure comparison, and merely restating those obligations would not justify extending this allocation.

A complete-pencil refutation still needs the actual finite coefficients, all three constant identities and both original rank increments of [C358](../claims/Yin_C_A0358_v1.md#statement).
The [free-by-cyclic calibration](../claims/Yin_C_A0367_v1.md#statement) retains nonzero off-diagonal compressions and an already covered ambient group.
The canonical half-circle edge projection in the congruence double has no supplied finite pencil meeting those requirements, and the complete C121 row family excludes its proposed rank-two support case.
These comparisons supply no new complete-pencil candidate, and the completed tensor comparison does not provide one.

The [KLS17 audit](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared) reinforces the need to verify this exactness interface: an equality in G_0 is not an available stable module isomorphism, and induction to the affiliated algebra needs its own justification on the relevant exact sequences.
Finite-subgroup projective generation with a separately known semisimple target is usable, but supplies no replacement for the infinite-edge Tor or dimension-flatness argument.

## First discriminating step

Start with \(C\cong\mathbb Z\) and concrete embeddings into the vertex groups.
Inspect the finite-edge proof of SP25, Lemma 3.2, to isolate the argument that uses finite-dimensional edge spaces.
Compare a flatness or universal-localization replacement with a rank-metric analytic replacement.
State separately whether the target is exact Tor vanishing or only vanishing of its von Neumann dimension, and verify which conclusion would imply the required rank property.
Screen proposed examples against locally indicable, class \(\mathcal C\), virtually special and other applicable published cases.

## Decision conditions and contribution

Continue when a verifiable condition on the edge embeddings removes the identified obstruction.
A proof for an already covered example is a mechanism test; a new permanence statement needs an example or scope comparison showing what it adds.
Pause a formulation that merely restates the Tor conjecture without an approach to its vanishing or the subsequent analytic-closure comparison.
Even a successful cyclic-edge theorem would leave arbitrary torsion-free groups outside the demonstrated construction.
