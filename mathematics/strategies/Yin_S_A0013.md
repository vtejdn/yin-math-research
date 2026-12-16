---
author: Yin
---

# Finite-rank commutators, kernel projections, and division-closure regularity

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Prove triviality of scalar rational kernel projections and exclude rank-one right-commutator sums on a fixed finite marking, establishing that the affiliated division closure is a division ring. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Decide how far the local commutation condition can be removed for finitely generated torsion-free groups via rational kernel-projection membership and rank-one commutator range separation. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test division-closure regularity, recursive word-problem trace constraints, and conjugacy-orbit rank stability on finitely presented torsion-free groups and the single universal group $U$. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Detect a single integral matrix with divergent negative logarithmic integral from failure of abelian-subgroup descent or failure of local-commutation deletion. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | With bounded nilpotence, test maximality in C788 first on finitely generated groups with finite abelianization by C822. Use C789 to seek an integral obstruction on direct powers or rule it out. Continue C763 without the bound on nilpotence. |

## Current allocation

For any discrete group \(J\), write \(U_J=L^0(\mathcal N(J))\) for the \(*\)-regular algebra of closed densely defined operators affiliated with \(\mathcal N(J)\).
Write \(D_J,R_J,E_J\subseteq U_J\) for the complex division closure, \(*\)-regular closure, and rank-metric closure of \(\mathbb CJ\), and write \(D_{\mathbb Q}(J),R_{\mathbb Q}(J),E_{\mathbb Q}(J)\) for their rational counterparts.
This main strategy governs intrinsic affiliated-operator, rational kernel-projection, and finite-rank right-commutator analysis inside \(U_G\) on a fixed finitely generated torsion-free group \(G\), without assuming a graph-of-groups decomposition ([Yin_S_A0002](Yin_S_A0002.md#route)) or amenability ([Yin_S_A0010](Yin_S_A0010.md#route)).
Bounded-torsion Artinian regular closures and \(K_0\)-induction belong to [Yin_S_A0036](Yin_S_A0036.md#route).
Omitted-zero determinant lower bounds, scalar-field rank transfers, multi-prime circuit compression, free unitary liberation, and direct-power \(p\)-adic evaluation permanence proceed in [Yin_S_A0023](Yin_S_A0023.md#route), [Yin_S_A0024](Yin_S_A0024.md#route), [Yin_S_A0025](Yin_S_A0025.md#route), [Yin_S_A0035](Yin_S_A0035.md#route), and [Yin_S_A0037](Yin_S_A0037.md#route).
This route coordinates two direct substrategies:
- Paused child [Yin_S_A0004](Yin_S_A0004.md#route) holds inductive inverse-layer Brown-measure atomlessness ([C347 v7](../claims/Yin_C_A0347_v7.md#statement)), its bounded diffuse-unitary linearization ([L94 v1](../ledger/Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer)), and the size-two traceless pencil ([C250](../claims/Yin_C_A0250_v1.md#statement)), paused after the finite row-elimination obstruction [L81 v2](../ledger/Yin_L_A0081_v2.md#scope-and-conclusion).
- Active child [Yin_S_A0044](Yin_S_A0044.md#route) tests cyclic and abelian subgroup intersection descent inside ambient rank closures.

By [C131 v1](../claims/Yin_C_A0131_v1.md#which-rationality-is-detected), [C131 v4](../claims/Yin_C_A0131_v4.md#statement), and [L74](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil), deleting the local commutation test on a fixed finite marking \(S\) of \(G\) (`A0003`) is equivalent to membership in \(D_G\) of every scalar rational kernel projection (equivalently one diagonal kernel corner of a bounded affine pencil).
This deletion property passes in both directions across finite-index inclusions ([L73](../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections)).
By [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) and the amenable assembly comparison ([L94 v1](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness), corrected to countable support subgroups in [L94 v2](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction)), `A0003` (\(D_G=R_G\)) is equivalent to separating the ranges of every rank-one right-commutator sum \(\partial_S T=\sum_{g\in S}[\rho_g,T_g]\) (\(T_g\in\mathcal F(\ell^2(G))\)) and its adjoint by a projection in \(D_G\).
Excluding rank-one outputs altogether (\(\operatorname{im}\partial_S\cap\mathcal R_1(\ell^2(G))=\varnothing\)) is equivalent to `A0001` (\(D_G\) a division ring).
By [L96](../ledger/Yin_L_A0096_v1.md#standing-setup-and-output-rank-spectrum), output rank one is the sole gap in the finite-rank output spectrum \(\{0\}\cup\mathbb Z_{\ge 2}\).
Relaxing witness tuples from \(\mathcal F(\ell^2(G))\) even to \(\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\) already permits rank-one smoothing of nonrational projections ([L96](../ledger/Yin_L_A0096_v1.md#schatten-and-compact-relaxations)).
By [L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers), the Kac dual-coaction unitary lifts \(\partial_S K=bP_e a\) isometrically to a finite-rank \(C^*_r(G)\)-module commutator equation decoupled across right-orbit fibers.
Trace-class \(\mathbb Z\) witnesses and torsion \(\mathbb Z*C_2\) witnesses there confirm that exclusion requires simultaneous cross-fiber finite rank and torsion-freeness.

Starting from the cross-corner rank-one witness \(\partial_S K=c(1-p)P_e pc\in\mathcal R_1(\ell^2(G))\) of [C157 v2](../claims/Yin_C_A0157_v2.md#statement) ([R278](../audits/reviews/Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds)) for a hypothetical nontrivial kernel projection \(0<p<1\), three coupled obstructions confront any global proof.
First, matching the canonical trace on finite balls together with scalar injectivity and exact coordinate subgroup traces still admits nonrational kernel projections in faithful noncanonical tracial representations ([C140](../claims/Yin_C_A0140_v1.md#statement), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control), [R325](../audits/reviews/Yin_R_A0325_v1.md#whole-finding)).
Positive Fourier-multiplier coproduct slices can likewise move rational kernel entries outside \(D_G\) ([L80](../ledger/Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus)), so any global proof must use invariants specific to the canonical group basis of \(\mathcal N(G)\).
Second, the constructed cross-corner witness has external rank at least four ([C157 v2](../claims/Yin_C_A0157_v2.md#statement)), escaping the total-rank-three endpoint regime ([C189](../claims/Yin_C_A0189_v1.md#statement)).
Clearing unbounded denominators by the contraction \(c\in\mathcal N(G)\) with \(0\in\sigma(c)\) destroys finite subgroup-coset support ([C373 v3](../claims/Yin_C_A0373_v3.md#statement)) and prevents finite scalar row elimination ([L81 v2](../ledger/Yin_L_A0081_v2.md#scope-and-conclusion)).
Third, nontrivial group relations generate an infinite-dimensional relator-cycle kernel \(\ker\partial_S\) ([C131 v1](../claims/Yin_C_A0131_v1.md#the-cycle-of-a-relator)), blocking coordinate dual systems on \(\mathbb CG\delta_e\).

Completed low-rank, controller, free-factor, and graph campaigns record what closes algebraically and where the unrestricted gap remains.
In the subgroup-fraction test over \(H=\langle h\rangle\) with \(B=\mathbb C(h)\) and external rank at most three, [C193 v8](../claims/Yin_C_A0193_v8.md#statement) ([R268](../audits/reviews/Yin_R_A0268_v1.md#three-term-mechanism-and-index-two-recovery)) recovers repeated-label witnesses when a character separates the external generator and a cyclic-field index is at most two, while four three-dimensional spans exhaust that coordinate orbit.
On mixed lists \((g,g,k)\), [C193 v10](../claims/Yin_C_A0193_v10.md#statement) ([R291](../audits/reviews/Yin_R_A0291_v1.md#one-sided-invariant-kernel-recovery)) proves recovery under one-sided common-kernel invariance, but [L84 v3](../ledger/Yin_L_A0084_v3.md#actual-input-and-the-equivalent-conditions) ([R292](../audits/reviews/Yin_R_A0292_v1.md#equivalent-conditions-and-the-unchanged-residual-obligation)) proves that this invariance reduces to centrality of the complement projection rather than a weaker local criterion.
At arbitrary finite rank, [C373 v3](../claims/Yin_C_A0373_v3.md#statement) ([R275](../audits/reviews/Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring)) characterizes \(D_H\mathbb CG\) via one-sided normalized certificates whenever \(D_H\) is a division ring.
Endpoint spectral radius at least one holds for every rank-one commutator sum ([C396](../claims/Yin_C_A0396_v1.md#decision-reviewed-column-ranks), [R338](../audits/reviews/Yin_R_A0338_v1.md#whole-finding)), and [C394 v5](../claims/Yin_C_A0394_v5.md#decision-reviewed-borel-bands) ([R336 v5](../audits/reviews/Yin_R_A0336_v5.md#whole-proof-finding)) classifies Borel spectral-band annihilators on \(H*\mathbb Z\) without reducing general affiliated operators to intertwiners.
In the decorated lamplighter calibration, the weighted finite-state controller of [C379 v2](../claims/Yin_C_A0379_v2.md#decision-reviewed-weighted-controller) and local block theorem [C379 v3](../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks) ([R312 v2](../audits/reviews/Yin_R_A0312_v2.md#local-block-recovery)) recover the balanced-run target inside the full matrix-lamp closure (explaining why trace equality in [L85 v2](../ledger/Yin_L_A0085_v2.md) gave no exclusion).
The strict division-closure enlargements in [C177 v2](../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) ([R176 v2](../audits/reviews/Yin_R_A0176_v2.md#decorated-lamps)) require torsion seeds and supply no torsion-free counterexample.

On free products \(G=K*H\) with \(H=F(a,b)\), [C381 v3](../claims/Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent) ([R320](../audits/reviews/Yin_R_A0320_v1.md#whole-finding)), assembled through [C384](../claims/Yin_C_A0384_v1.md#decision-reviewed-mixed-closure) and [C385](../claims/Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit), proves \(D_G\cap U_H=D_H\) and excludes nonzero annihilators of \(\mathcal N(H)\)-projections inside \(\operatorname{Div}_{U_G}(\operatorname{alg}(U_K,D_H))\) without regularity on \(D_K\).
Complementarily, [C388](../claims/Yin_C_A0388_v1.md#decision-reviewed-interior-annihilator) ([R324](../audits/reviews/Yin_R_A0324_v1.md#whole-finding)) descends strict upper-half-plane interior annihilators to \(D_K\).
Across locally indicable quotients \(G/N\) over torsion-free \(N\) satisfying `A0001`, [C158 v3](../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) ([R172 v3](../audits/reviews/Yin_R_A0172_v3.md#locally-indicable-quotients)) proves \(D_G\cap U_H=D_H\Longleftrightarrow D_N\cap U_{H\cap N}=D_{H\cap N}\) and injectivity of \(D_G\otimes_{D_N}U_N\rightarrow U_G\).
On connected graphs of congruence vertices with rationally conjugate virtually solvable or separable edge representations, [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges) ([R304 v12](../audits/reviews/Yin_R_A0304_v12.md#finding)) and [C382 v9](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) ([R316 v2](../audits/reviews/Yin_R_A0316_v2.md#separable-graph-kernel-finding)) settle `A0001` and `A0003` unconditionally (closing the scaling-HNN test).
Likewise, [C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) ([R341 v4](../audits/reviews/Yin_R_A0341_v4.md#regular-graph-filtrations)) proves `A0003` on graphs of virtually locally indicable groups and finite tree-product actions with unbounded vertex denominators.
Filtration equality holds on subgroups of abelian permutational-wreath bases ([C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling), [C505](../claims/Yin_C_A0505_v1.md#decision-reviewed-abelian-lamps)).
Any failure of `A0001` localizes to finitely generated subgroups with finite abelianization ([C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms)), and logarithmic tails transfer across finite-edge and regular-closure graph cuts ([C515](../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms), [C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms)).
On finite free bases the two rooted-tree fraction defects coincide ([C404](../claims/Yin_C_A0404_v1.md#decision-reviewed-one-tree-defect), [R346](../audits/reviews/Yin_R_A0346_v1.md#one-tree-defect), [Lin00-U004](../audits/literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size)), while inner invertibility of \(x\in D_G\) reduces to pure-tensor vanishing in \(M_2(D_G[z^{\pm 1}])\) ([C401](../claims/Yin_C_A0401_v1.md#decision-reviewed-laurent-ideals), [R343](../audits/reviews/Yin_R_A0343_v1.md#whole-finding)).

Overgroup recovery and recursion-theoretic complexity remain strictly distinct from descent to \(D_G\).
By [C124 v2](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) ([R162 v2](../audits/reviews/Yin_R_A0162_v2.md#one-free-product)), one two-generator torsion-free factor \(H\) yields \(D_{G*H}\cap U_G=R_G\) simultaneously for any countable family of countable torsion-free groups \(G\).
Similarly, [C429](../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) ([R371](../audits/reviews/Yin_R_A0371_v1.md#recovery-in-overgroups)), [C502](../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list), and [C503](../claims/Yin_C_A0503_v1.md#decision-reviewed-word-problem-recovery) show that recovery in a torsion-free overgroup of the same word-problem degree is equivalent to word-problem computability of the nullities (automatic for sofic inputs or under torsion-free determinant class), without descending inverses back to \(D_G\).
Conversely, projection traces in \(D_G\) are computable from the word problem ([C446](../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces), [R388](../audits/reviews/Yin_R_A0388_v1.md#computable-traces)), and universal deletion would force any integrality failure onto finitely many word tests while making fixed complex nullities continuous on torsion-free markings ([C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), [R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps)).
Conditional Turing-degree jumps appear in [C395](../claims/Yin_C_A0395_v1.md#decision-reviewed-powers) ([R337](../audits/reviews/Yin_R_A0337_v1.md#powers)) and [C414](../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) ([R356](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem)) without deciding whether integrality holds.
Likewise, [C248 v2](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) ([R201 v2](../audits/reviews/Yin_R_A0201_v2.md#all-real-nullities)) reduces any real or irrational rank failure algebraically to excluding a unital rational \(M_2(\mathbb Q)\) in a scalar rational division closure.
In turn, [C248 v4](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) ([R201 v4](../audits/reviews/Yin_R_A0201_v4.md#fixed-nilpotent-kernel)) reduces all-power integrality for a lamp group \(H\) to countability of nullities on fixed templates over cyclic actions on one fixed two-step nilpotent factor.
What simplifies in [C248 v2](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) and [C248 v4](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) is the target value set and template family.
What survives undiminished is the analytic difficulty of descending rank-limit projections to the normal-subgroup regular closure and excluding small nonzero singular-value accumulation on the base group.

## Rational coefficients and subgroup cosets

The polar decomposition in [C581](../claims/Yin_C_A0581_v1.md#affiliated-sums) controls sums of affiliated coefficients across cosets of subgroups with pairwise finite intersection and forces finite support for [cyclic Schur expressions](../claims/Yin_C_A0581_v1.md#consequence-for-cyclic-schur-expressions) under outer separation.
Without separation, [C582](../claims/Yin_C_A0582_v1.md#finite-support-in-a-rank-closure) recovers the field of a finite group polynomial inside the rank closure of an algebraic regular closure under \(D(G)\).
Under \(D\) on finite direct powers, [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) (managed in [Yin_S_A0037](Yin_S_A0037.md#route)) discharges the prime modular hypothesis [C582 (3)](../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) at every prime, while [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap) needs only a label-count bound on normalized bordered systems.
Conversely, a fixed-size lower bound of order \(-\|Y\|_{\ell^1}^{\alpha}\) with one fixed \(0\le\alpha<1/22\) across two-generator torsion-free groups would settle `A0001` by [C608 (4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups).

With no determinant hypothesis on the ambient group, the overlapping-coset elimination theorem [C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) ([R715](../audits/reviews/Yin_R_A0715_v1.md#finding)) deletes the local commutation test for a specified tuple whenever the Fourier supports of all ranges of \(T_j\) (or all adjoint ranges) lie in finitely many right cosets of virtually abelian subgroups, allowing infinite intersections of infinite index on both sides.
The same elimination holds under the [finite column property](../claims/Yin_C_A0763_v1.md#statement) or an ordered [one-way conditional-expectation support comparison](../claims/Yin_C_A0763_v1.md#using-the-support-of-a-conditional-expectation-in-place-of-denominators), with [R715](../audits/reviews/Yin_R_A0715_v1.md#finding) verifying solution lifting after intersection supports are lost.
The remaining obstacle is obtaining exact finite-coset supports for kernel-projection rows, because small Hilbert-norm errors destroy homogeneous relations.

## Divergence from a nonconstant cyclic trace

Nonconstant center-valued projection dimension in a torsion-free rank closure blocks universal descent ([C541](../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent)).
Earlier central and cyclic comparisons tied nonzero Fourier pairings of projections to displacement bounds, relative property (T), two-copy amalgams, measurable masks, and Hankel crossed-product reconstructions ([C406 v2](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction), [C408](../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks), [C409](../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index), [C419](../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences), [C420](../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests), [C543](../claims/Yin_C_A0543_v1.md#statement)–[C548](../claims/Yin_C_A0548_v1.md#decision-reviewed-rotated-descent), [C552](../claims/Yin_C_A0552_v1.md#decision-reviewed-abelian-characters)).
Without any determinant-sign assumption, [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) ([R645](../audits/reviews/Yin_R_A0645_v1.md#finding)) converts either a single failure of `A0003` on a finite-denominator torsion-free group or any nonzero pairing of a rank-closure projection with a commuting infinite-order element into a finitely generated torsion-free group carrying an injective positive integral Gram matrix with at least \(c/j\) of positive singular mass in \((0,2^{-j}]\) for every \(j\ge 1\).
Absent that short-interval singular-mass accumulation, any failure of `A0003` forces unbounded nilpotence indices in \(R_G\), leaving constant nonintegral dimensions and rank-one commutator boundaries open.
Active child [Yin_S_A0044](Yin_S_A0044.md#question-and-criterion) pairs absolute-phase windows from [Yin_S_A0039](Yin_S_A0039.md#absolute-phases-and-individual-divergence) with three-copy amalgam recovery to test arbitrary measurable functions of an infinite-order element in \(E_G\).
On central infinite-cyclic extensions lacking \(D(G)\) ([Yin_S_A0048](Yin_S_A0048.md#the-central-quotients)), nonconstant central-character fiber traces of an integral-matrix kernel projection feed directly into [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence).
For a central generator, a single transcendental eigenvalue in a finite-dimensional unitary representation of a finitely generated group gives rationality of the subgroup intersection by [C808](../claims/Yin_C_A0808_v1.md#statement).
The more general [interpolation test](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) needs a moving eigenspace of positive trace in a finite tracial algebra.

## Closure equality from the sign on one group

Earlier Fourier-support and Haar-distribution theorems required either soficity ([C451](../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center), [C452](../claims/Yin_C_A0452_v1.md#decision-reviewed-haar-on-commuting-projections), [C454](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent)) or direct-power intertwiner and denominator-growth bounds ([C450](../claims/Yin_C_A0450_v1.md#decision-reviewed-trace-pairing), [C453](../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences), [C455](../claims/Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections)).
The single-group polynomial-weight estimate [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) establishes Haar spectral distribution on commuting projections over \(E_G\) and finite-order FC support of center-valued projection traces from Lück's integral determinant bound \(D(G)\) on the single group \(G\) alone, needing neither direct powers nor amalgams.
Consequently, \(D(G)\) and finite rank denominator \(d(G)<\infty\) immediately yield rational \(D_{\mathbb Q}(G)=R_{\mathbb Q}(G)\) and complex \(D_G=R_G=E_G\), and on torsion-free \(G\) with \(D(G)\) the denominator \(d(G)\) equals the supremum of scalar nilpotence indices in \(R_G\) (including \(\infty\)).
What genuinely simplifies in [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) is the complete elimination of auxiliary overgroup, direct-power, and soficity hypotheses from finite-denominator closure equality.
What survives unchanged is the analytic spectral problem of establishing \(D(G)\) (excluding small nonzero singular-value excess on \(\mathbb ZG\)-matrices) or bounding scalar nilpotence indices in \(R_G\), together with the gap from \(1<d(G)<\infty\) (where deletion holds) to `A0001` (\(d(G)=1\)).

Building on [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope), [C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges) proves `A0003` on finitely generated torsion-free graphs of groups whose vertices individually satisfy \(D\) and have finite rank denominators (with no global least common multiple required) over virtually abelian edges.
Next, [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion) extends abelian-subgroup filtration agreement under single-group \(D(G)\) to groups with arbitrary torsion, and [C728 (3)](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) extends graph deletion to amenable edges whose intersection with the sofic radical \(S(G_v)\) of each incident vertex \(G_v\) is virtually abelian (interfacing with locally virtually abelian tests inside \(S(G)\) in [Yin_S_A0045](Yin_S_A0045.md#route)).

## Removing the hypothesis on groups with torsion

Under individual determinant class across all discrete groups (`A0006` without sign), [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) proves \(E_G\cap U_A=\operatorname{Frac}(\mathbb CA)\) for every torsion-free abelian subgroup \(A\le G\), and [C734](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions) upgrades edge permanence to locally virtually abelian subgroups by directed-union locality, proving `A0003` on finitely generated torsion-free graph groups whose vertices individually have finite rank denominators even when vertex denominators are unbounded.
In [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) (developed in [Yin_S_A0044](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate)), the determinant-class hypothesis on auxiliary groups with torsion is removed altogether for [graph deletion](../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis).
Assuming individual determinant class only on torsion-free groups, either `A0001` holds across all torsion-free groups (making \(D_\Gamma\) a division ring) or torsion-free failure supplies a rational half-trace projection driving locally virtually abelian edge comparison while [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) forces vertex closure equalities at finite vertex denominators.
This removes all torsion-group determinant hypotheses from the graph theorem while keeping the conditional baseline explicit: without an unconditional proof of torsion-free determinant class (`A0006`), a failure of `A0003` on such a graph group refutes torsion-free determinant class via an injective Gram matrix rather than closing `A0003` unconditionally.

## Testing the smaller division closure

For any countable torsion-free group \(G\) with \(d(G)<\infty\), [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) and [R697](../audits/reviews/Yin_R_A0697_v1.md#finding) give a finitely generated torsion-free overgroup \(P\) with all nonidentity conjugacy classes infinite.
For a recursively presented input the overgroup can be taken finitely presented.
The comparison in [S47](Yin_S_A0047.md#the-comparison-on-the-original-subgroup) uses the identities
\[
   D_P=R_P,\qquad D_P\cap U_G=R_G.
\]
Consequently, for \(u\in U_G\) the unrestricted finite-rank equations over \(G\) and over \(P\) are equivalent, and `A0003` on \(G\) reduces to whether \(P\)-rational expressions lying in \(U_G\) descend to \(G\)-rational expressions in \(D_G\).
By the block-rank comparison criterion [C412](../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) ([R354](../audits/reviews/Yin_R_A0354_v1.md#comparison-of-block-ranks)), any finite-denominator torsion-free failure of `A0003` passes to a finite-index subgroup carrying an infinite-order central element invisible in all finite-dimensional unitary representations, so formal-support descent from \(D_P\cap U_G\) to \(D_G\) must already decide central block projections.

## The radical and the smaller center

Suppose the additive rank group is \(d^{-1}\mathbb Z\) for a positive integer \(d\).
On the simple blocks of \(R_G\) normalize each rank to be one on the identity.
Let \(q_G\) be the sum of those block identities where some group-ring matrix has strict minimum rank, and put \(c_G=1-q_G\).
By [C775](../claims/Yin_C_A0775_v1.md#decision-reviewed-radical) and [R727](../audits/reviews/Yin_R_A0727_v1.md#finding),
\[
      q_GD_G=q_GR_G,\qquad \operatorname{Jac}(D_G)=D_G\cap c_GU_G.
\]
A single positive element of the radical has support \(c_G\).
Thus the local condition can be deleted exactly when the radical vanishes.
If \(c_G\ne0\), the input \(q_G\) satisfies the unrestricted equation and has optimal upper limiting contraction probability \(1/2\).
For a commensurated coamenable subgroup \(H\), one has \(c_H=c_G\).
For an arbitrary coamenable subgroup, \(c_G\) is bounded above by the central support of \(c_H\) in the larger von Neumann algebra.

When the rational division closure equals the rational regular closure \(R_{\mathbb Q}\), take the actual scalar span \(T=\mathbb C Z(R_{\mathbb Q})\).
By [C778](../claims/Yin_C_A0778_v1.md#decision-reviewed-central-comparison) and [R728](../audits/reviews/Yin_R_A0728_v1.md#finding), the blocks contributing to \(q_G\) have exactly the maximal vanishing ideals among the block evaluations of \(T\).
Equivalently, deletion holds if and only if each \(z\in T\) has a \(w\in T\) with \(zw=0\) and \(z+w\) an affiliated unit.
For torsion-free \(G\), failure with scalar center-valued dimensions for integral kernels would therefore require a central rational element transcendental over the invariant fraction field of the subgroup of finite conjugacy classes.
Neither this alternative nor a nonconstant center-valued trace by itself gives a counterexample.

## Extension from algebraic coefficients

Now suppose only that the matrix ranks over \(k=\overline{\mathbb Q}\) have a finite denominator.
By [C783](../claims/Yin_C_A0783_v1.md#decision-reviewed-scalar-extension) and [R735](../audits/reviews/Yin_R_A0735_v1.md#finding), the equivalence \(D_{\mathbb C}=R_{\mathbb C}\iff D_k=R_k\) holds if both the central test (2) there and a bound on scalar nilpotence indices in \(R_{\mathbb C}\) hold.
If the central test holds and the two closure equalities differ in truth value, a single finitely generated coefficient extension of \(k\) already gives infinitely many pairwise orthogonal projections with a nonzero common part of their central supports.
It remains to decide whether the group action rules out that configuration.
The [specialization criterion in S24](Yin_S_A0024.md#specializing-from-a-finite-denominator) uses the same tests for matrix ranks.

## Maximal ideals and approximation in rank

For a finitely generated group with bounded nilpotence indices in \(R_G\), one may still use a central test when there is no common rank denominator.
Write \(X\) for the space of Boolean evaluations of the central projections of \(R_G\), with the probability measure \(\mu\) induced by the trace.
At \(x\in X\) take \(P_x\) to be the ideal of \(D_G\) consisting of the elements whose central supports evaluate to zero.
Let \(Y\subseteq X\) consist of those \(x\) for which \(P_x\) is maximal among proper two-sided ideals.
By [C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) and [R740](../audits/reviews/Yin_R_A0740_v1.md#finding), these ideals for \(x\in Y\) are all the maximal two-sided ideals and their intersection is the Jacobson radical \(J\).
Three different questions now have precise tests.
\[
 \begin{aligned}
 D_G/J \text{ is regular}&\iff Y\text{ is closed},\\
 \overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}&\iff \mu(Y)=1,\\
 D_G=R_G&\iff Y=X .
 \end{aligned}
\]
Failure of deletion gives a central kernel projection outside \(D_G\).
A positive answer to the approximation question therefore leaves the possibility of an exceptional null set of nonmaximal ideals.
The atomic example in C788 illustrates the distinction for a changed trace on the infinite cyclic group.
The unresolved point is to exclude it for the canonical trace of a torsion-free group.

## Detecting central variation by integral matrices

Under the same nilpotence bound, a nontrivial central projection of \(R_G\) forces one in the rational regular closure on some finite power \(G^m\).
In [C789](../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection) and [R741](../audits/reviews/Yin_R_A0741_v1.md#finding), a determinant of coordinate copies detects the zero set of a nonzero complex linear combination of central elements of the rational ring.
The finite join of translates in C420 then suffices to compare the actual complex scalar extension on every central cut.
Thus scalar center-valued dimensions for all **integral** kernels on the powers imply \(D_G=R_G\), a simple Artinian ring of size \(\iota(R_G)\).
This disposes of the transcendental alternative in C778 under the tests on powers, without any assertion that the center is algebraic.

A necessary condition for a failure under bounded nilpotence is
\[
         \liminf_{j\to\infty} j^{-2}\log_2 d_{\mathbb Q}(G^j)\ge 1 .
\]
Here \(d_{\mathbb Q}\) uses only integral matrices.
In [C799](../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance) and [R751](../audits/reviews/Yin_R_A0751_v1.md#finding), conditioning on an essential boundary point of a binary function gives at least the real resonance chamber count \(R_n\) of positive-measure patterns on \(n\) inputs.
The coefficient one is optimal for arbitrary binary functions by the arc example.
For complex coefficients \(d(G^n)<R_n\) for a single \(n\) suffices for deletion.
The separate two-coordinate test \(d(G^2)<8\) in C789 can be stronger at that size.
Neither test rules out every torsion-free group as a source of failure.

## Which maximal ideals can be missed

Keep \(B=\iota(R_G)<\infty\) and \(G\) torsion-free.
Let \(A\) be generated by the Fourier supports of projections in \(R_G\) carried by the subgroup of elements with finite conjugacy classes.
Pass to the common finite-index subgroup fixing these projections.
By [C790](../claims/Yin_C_A0790_v1.md#decision-reviewed-detection) and [R742](../audits/reviews/Yin_R_A0742_v1.md#finding), if finite-dimensional unitary representations of \(G\) separate \(A\), the maximal points have full measure, the rank closures coincide and the Jacobson radical of \(D_G\) vanishes.
Failure of either algebraic conclusion thus forces an infinite-order central element invisible to all finite-dimensional unitary representations of a finite-index subgroup.

Under separation, one maximal two-sided ideal of \(D_G\) finitely generated as a two-sided ideal suffices for \(d(G)<\infty\) and hence equality.
For central supports given by finitely many arcs in one circle coordinate, the test in C790 (5) instead uses the traces of supports in that coordinate.
A proof by approximation still has to exclude exceptional points.
The [circle example](../claims/Yin_C_A0790_v1.md#a-circle-algebra-with-exceptional-points) shows why translation invariance and rational ranks alone do not justify that step for an arbitrary algebra.
Test whether finite-dimensional weights determine both endpoints for supports defined by canonical matrix kernels, or whether the failure of closedness forces a nonconstant integral kernel trace as in C789.

## Rank tests in finite tracial extensions

For the canonical representation of a countable group, [C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap) and [R749](../audits/reviews/Yin_R_A0749_v1.md#finding) identify precisely when every affiliated operator preserves asymptotic commutation in rank with projections in arbitrary finite tracial extensions.
This happens exactly for groups with property (T).
In that case the estimate is uniform and linear in the largest generator defect, even for affiliated intertwiners between two copies.
The proof uses a change of coordinates on the graph in the commutant and a bound on the trace logarithm of two columns.
Already for a torsion-free congruence subgroup with a division ring, the half-circle projection at a central generator passes all these tests and fails the finite complex rank equation.

Thus an argument for deletion must still use information such as the actual finite-rank witness in (1).
For a subgroup, preservation for all absolutely summable elements implies relative property (T).
The proof of sufficiency for the whole group uses changes of coordinates commuting with every marked generator.
For the relative question it remains to control the rank defects if the changes commute only with the subgroup.
The same distinction applies to the use of [C547](../claims/Yin_C_A0547_v1.md#statement) to detect nonconstant central traces.

## The formal kernel seen in nearby tuples

By [C810](../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit), equality of the actual closures together with a nil kernel of formal evaluation implies continuity of all matrix ranks at that group.
Any discontinuity with equal closures gives a selfadjoint element of the formal kernel whose powers persist in ranks on nearby tuples of a single finitely presented torsion-free group.
This separates the formal radical from the actual radical studied above.
A radical obstruction in the localization alone does not witness failure of the lift criterion.
For the independent transfer from stabilizers see [S3](Yin_S_A0003.md#approximation-from-presentations).

## The same projection in a subgroup

Suppose the scalar nilpotence index of \(R_G\) is finite.
For \(N\triangleleft G\) with locally indicable quotient, [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) and [R776](../audits/reviews/Yin_R_A0776_v1.md#finding) put **every** central projection of \(R_G\) in \(R_N\).
The proof first identifies the matrix blocks of the regular image for a central rank.
Comparing two points at once separates the one set and zero set of a central projection by projections in \(R_N\).
Finite meets and joins give the original projection.
Thus \(D_N=R_N\) implies \(D_G=R_G\), without any hypothesis of a division ring or an amenable quotient.

Use for \(N\) the union of all finitely generated subgroups with finite abelianization.
For finitely generated \(G\), if deletion fails then some central projection missing from \(D_G\) already belongs to \(R_P\) for one such \(P\).
The same projection witnesses failure on every intermediate finitely generated group and attains the upper angular probability \(1/2\), with no strict improvement possible.
This permits the search under bounded nilpotence to concentrate on groups with finite abelianization.
It leaves open whether that index is bounded and whether a missing projection ever occurs for a torsion-free group.

## Rank approximation and exact membership

For a normal subgroup \(N\), assume the division and regular closures of \(\mathbb CN\) have the same closure in rank distance.
In [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) and [R784](../audits/reviews/Yin_R_A0784_v1.md#finding) this passes to \(G\) for an ordered amenable quotient or an elementary amenable quotient.
Finite-index extensions and directed unions preserve the property.
A leading coordinate of the finite coset image gives a square unit and a relative inverse on a large part of the image.
Thus every solution of the unrestricted equation agrees with a rational element on a projection of arbitrarily small trace deficit.
The estimate does not give one finite image attaining the entire dimension.

[C831](../claims/Yin_C_A0831_v1.md#decision-partial-review) asks when the projection can be rational and what strict angular probability on that projection implies.
The [partial review R785](../audits/reviews/Yin_R_A0785_v1.md#finding) leaves source and dependency checks open.
The candidate separates agreement on large projections from agreement at a bounded size of affine realization.
It uses a descending chain of rank sublevels just above the rank of a square pivot to obtain separation at fixed size.
No uniform bound on the sizes follows from C830.

A related open test uses the relation matrix \(K\) in [C131 v4](../claims/Yin_C_A0131_v4.md#statement).
For fixed \(u\), compare witnesses with \(\dim V_0=n\) and \(\dim_G\ker K^*\) approaching zero to witnesses allowing \(n\) to increase.
In the first case, write the normalized row as \(w=s^{-1}v\) and choose an affine column \(F\) for the output, so that \(wK=\epsilon\) and \(wF=u\).
The matrix with rows \([K,F]\) and last row \([\epsilon,u]\) then has rank at most \(n\).
Test whether the generic rank on this closed parameter set gives a full row rank \(K\) by [C128](../claims/Yin_C_A0128_v1.md#statement), after clearing \(u\) by a fixed denominator.
For growing \(n\), the proposed comparison is to impose \(v_i b_{ij}\in D_G\) with a row of multipliers \(b_{ij}\in D_G\) of rank close to one for each of finitely many entries \(v_i\in R_G\).
The graph equations of [C399 v4](../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) and the kernel columns of [C134](../claims/Yin_C_A0134_v1.md#statement) suggest these multipliers over a coamenable subgroup with regular division closure.
The outstanding checks are to bound the full space of local maps after adjoining the rational realizations and to realize those spaces with the prescribed ranges using the relator construction of C131 v4.

## Next discriminating steps

1. **Directed subtree generation for single-family range-coset elimination ([C763](../claims/Yin_C_A0763_v1.md#amenable-subgroups-and-comparison-at-an-incidence)).**
   Test whether kernel-projection coefficient rows on groups acting on trees or complexes admit exact finite generating families supported on finite subtrees with child-to-parent conditional-expectation support containment (contrasting the two-sided incidence hypotheses of [Yin_S_A0002](Yin_S_A0002.md#comparing-the-incidences-on-the-original-vertex)), discharging `A0003` on those families with no determinant hypothesis.
2. **Sign-free abelian-subgroup intersection descent ([Yin_S_A0044](Yin_S_A0044.md#route)) and central-character trace variation ([Yin_S_A0048](Yin_S_A0048.md#the-central-quotients)).**
   Test whether fixed-group rank constraints give the same abelian intersection as [C808](../claims/Yin_C_A0808_v1.md#statement) without a moving character or a universal determinant-class hypothesis.
   For infinite rank distinguish the scalar field conclusion from full rationality, as in [S44](Yin_S_A0044.md#question-and-criterion).
   In parallel, test on the central infinite-cyclic extensions of [Yin_S_A0048](Yin_S_A0048.md#the-central-quotients) whether an integral-matrix kernel projection has nonconstant fiber trace along the central generator, which would produce a single divergent torsion-free Gram matrix via [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence).
3. **Canonical comultiplication and free-liberation resolvent bounds ([L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers), [Yin_S_A0035](Yin_S_A0035.md#route), [Yin_S_A0047](Yin_S_A0047.md#route)).**
   Couple the cross-corner rank-one equation \(\partial_S K=c(1-p)P_e pc\) ([C157 v2](../claims/Yin_C_A0157_v2.md#statement)) with canonical group comultiplication \(\Delta_G(\lambda_g)=\lambda_g\otimes\lambda_g\) and the five-term \(M_k(\mathbb C)\)-partial-trace free-Itô resolvent drift of [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) ([Yin_S_A0035](Yin_S_A0035.md#route)), and test whether canonical-basis invariants separate \(D_G\) from \(D_P\cap U_G=R_G\) in [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding).
   Redirect toward countermodel localization if two-leg comultiplication identities factor solely through finite-moment windows already obstructed by [C140](../claims/Yin_C_A0140_v1.md#statement) and [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control).
