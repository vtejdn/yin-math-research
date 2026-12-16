---
author: Yin
---

# Finite-rank commutators, kernel projections, and division-closure regularity

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Prove triviality of scalar rational kernel projections and exclude rank-one right-commutator sums on a fixed finite marking, establishing that the affiliated division closure is a division ring. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Decide how far the local commutation condition can be removed for finitely generated torsion-free groups via rational kernel-projection membership and rank-one commutator range separation. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Test division-closure regularity, recursive word-problem trace constraints, and conjugacy-orbit rank stability on finitely presented torsion-free groups and the single universal group \(U\). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Detect a single integral matrix with divergent negative logarithmic integral from failure of descent or of deletion. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether finite-word nonintegral ranks or exact finite-coset range supports (C763, including directed subtree generation without determinant hypotheses) decide deletion of the local commutation test, while separating overgroup recovery from recovery in the original group. |

## Current allocation

This main strategy governs intrinsic affiliated-operator, rational kernel-projection, and finite-rank right-commutator analysis inside \(U_G=L^0(\mathcal N(G))\) on a fixed finitely generated torsion-free group \(G\), without assuming a graph-of-groups decomposition ([Yin_S_A0002](Yin_S_A0002.md#route)) or amenability ([Yin_S_A0010](Yin_S_A0010.md#route)).
Bounded-torsion Artinian regular closures and \(K_0\)-induction are managed separately in [Yin_S_A0036](Yin_S_A0036.md#route), while omitted-zero determinant lower bounds, algebraic-to-complex rank-lattice comparisons, multi-prime circuit compression, free unitary liberation, and direct-power \(p\)-adic evaluation permanence proceed in the independent root routes [Yin_S_A0023](Yin_S_A0023.md#route), [Yin_S_A0024](Yin_S_A0024.md#route), [Yin_S_A0025](Yin_S_A0025.md#route), [Yin_S_A0035](Yin_S_A0035.md#route), and [Yin_S_A0037](Yin_S_A0037.md#route).

For A0003 the [integral list of C502](../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list) and [the common free factor in C503](../claims/Yin_C_A0503_v1.md#decision-reviewed-word-problem-recovery) address the order of the quantifiers in the recovery question.
A single factor can handle all the affiliated elements of a group without increasing the degree of its word problem, provided the individual integral nullities are computable in the respective word problems throughout the torsion-free class.
Individual determinant class on that class suffices for this hypothesis.
For a torsion-free sofic input no such hypothesis is needed.
In each case the remaining question is descent of the complex division closure from this one free product, even when the kernel dimension is a computable noninteger.
The tower in C503 gives a regular countable overgroup of the same word problem degree for an individual group under the universal computability assumption.
It does not give a new relation descending an inverse from that tower.

The [two independent runs of C541](../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent) rule out universal descent if one matrix projection over a torsion-free rank closure has nonconstant center-valued dimension.
The needed projection can then be made exactly zero and exactly one on two sets of central characters of positive measure.
This does not require that the rank denominator be finite.
A constant fractional dimension does not give this obstruction.
Test how the [event commutators of C540](../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) restrict these sets when the central generator can act by small nonzero rotations.

The [central test of C544](../claims/Yin_C_A0544_v1.md#decision-reviewed-central-test) gives an explicit lower bound on displacement by the matrix labels if a central Fourier coefficient is nonzero.
The [conditional Gaussian estimate of C547](../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) removes centrality in the qualitative implication.
A non-Haar spectral measure on a commuting projection requires relative property (T) for the cyclic subgroup inside a finitely generated subgroup.
The [two-copy amalgam in C545](../claims/Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) gives the converse reduction to a central coefficient on another group.
It also characterizes the universal assertion by scalar cuts in the rank closure.
Test when the resulting field on the cyclic subgroup is exactly the rational function field.
The [finite rotation criterion of C548](../claims/Yin_C_A0548_v1.md#decision-reviewed-rotated-descent) now proves exactly that equality and the full comparison of filtrations under the stated estimates at a sequence of phases.
The [character tests in C552](../claims/Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) extend this comparison to abelian subgroups, with separate tests for arbitrary torsion-free abelian groups and free abelian groups.
Test whether the directions and periods used for these comparisons are available in groups without relative property (T) at the individual elements.

The [integral and measurable formulations in C546](../claims/Yin_C_A0546_v1.md#decision-reviewed-integral-masks) turn one such coefficient into all symmetric measurable cuts in a rational rank closure.
They allow the operator in [C543](../claims/Yin_C_A0543_v1.md#statement) to be realized in the same kind of closure.
The remaining step for A0006 is to control the size of finite expressions or replace the rank limit by an actual regular expression.

The [sparse resampling of C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) and [rationality on one site of C505](../claims/Yin_C_A0505_v1.md#decision-reviewed-abelian-lamps) give equality of filtrations for every subgroup of the abelian base of a permutational wreath product.
The acting group is arbitrary.
The more general version of C505 specifies the finite orbit condition on each stabilizer.
The resulting graph theorem gives transfer of integral ranks and regularity of division closures with torsion-free edges inside these bases.
It still requires the respective conclusion on the vertices.
Test whether one can control the rank in the semidirect product itself from the acting group.

The [reduction of C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) locates any failure of the division ring property inside a finitely generated subgroup with finite abelianization.
When the division closure is a division ring, the same subgroup test suffices for individual determinant class.
In particular the cyclic quotient of a finitely generated subgroup can be used without assuming the whole kernel already has the desired logarithms.
The [regular closure test of C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) compares both logarithmic tails on actual graph systems, without any integer rank hypothesis.
For finite edges [C515](../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) transfers complex determinant class across both kinds of graph cuts.
The finite dimension of the edge algebra enters the choice of a critical subspace and the finite covering of the remaining directions.
For infinite edges test whether the same estimates require uniformity in the edge projections.
The [eigenvalue of C465](../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) studied under [Yin_S_A0023](Yin_S_A0023.md#route) has integer multiplicity and gives no violation of A0001 on its own, whereas a bounded-coefficient example with persistent loss of rank would connect directly to the marked convergence and kernel questions below.

The [Fourier support theorem](../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) and [R393](../audits/reviews/Yin_R_A0393_v1.md#determinants-and-center) show that for every sofic group with finite rank denominator the division and regular closures coincide.
For a torsion-free sofic group all center-valued ranks are constant even without a denominator bound.
The [commuting projection theorem](../claims/Yin_C_A0452_v1.md#decision-reviewed-haar-on-commuting-projections) and [R394](../audits/reviews/Yin_R_A0394_v1.md#haar-measure-on-commuting-projections) also give Haar spectral distribution on every projection over the rank closure commuting with an infinite-order element.
The [subgroup proof](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) subsequently identifies the whole intersection with the affiliated algebra of a torsion-free abelian subgroup.

For nonsofic groups distinguish the needed analytic bounds on direct powers from the transfer of coefficients.
The [trace pairing of intertwiners](../claims/Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) and [R392](../audits/reviews/Yin_R_A0392_v1.md#trace-pairing) transfer the central Fourier test using a quotient by the radical.
The [tensor difference formula](../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) and [R395](../audits/reviews/Yin_R_A0395_v1.md#tensor-differences) give a second transfer using the full kernel, including unbounded operators.
They do not require field embeddings to preserve ranks.
If the determinant hypotheses are unavailable, the [growth obstruction](../claims/Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) and [R397](../audits/reviews/Yin_R_A0397_v1.md#diagonal-projections) require the logarithm of the rank denominator to grow at least quadratically on the powers of a torsion-free group with a nontrivial projection supported on an abelian subgroup.
The obstruction also applies if the first such projection occurs on a higher power.
A positive argument along these lines would need a separate upper bound, or an exclusion of central projections without growth assumptions.
Even a proof of constancy would still leave the scalar value to be determined.

For a projection in a complex division closure, [the trace theorem](../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) and [R388](../audits/reviews/Yin_R_A0388_v1.md#computable-traces) give computability of its trace from the word problem, allowing arbitrary complex constants in the expression.
The conclusion is individual and requires no uniform procedure for choosing the defining algebraic set.
With the [rank jump theorem](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) and [R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps), universal deletion would force a failure of integrality to persist on a finite set of word tests and would force continuity of every fixed complex matrix nullity on the whole torsion-free marked space in that case.
This isolates the case where word problem complexity alone may fail to detect a projection outside the division closure.
An argument with the actual group letters must still explain why a projection recoverable after extending the group descends, or exhibit a failure of descent.

The [recovery theorem](../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups), independently checked in [R371](../audits/reviews/Yin_R_A0371_v1.md#recovery-in-overgroups), distinguishes two questions about access to a kernel projection.
For a rational-coefficient input, recovery in some finitely generated torsion-free overgroup of no higher word-problem degree is equivalent to computability of the nullity from the original word problem.
This criterion gives no descent back to the original group.
For a single positive input with no nonzero atoms and only its copies exposed, the order of the direct and free products matters even for algebraic masses.
When there is a nonintegral marked limit of integral approximants and integrality holds for finitely presented groups, C447 gives a rational matrix with nullity of strictly higher degree after joining with the word problem.
An undecidable zero set for a sequence with uniformly computable values does not suffice.

The [comparison of block ranks](../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks), independently checked in [R354](../audits/reviews/Yin_R_A0354_v1.md#comparison-of-block-ranks), gives an exact criterion for complete deletion at finite denominator.
A failure forces a single block rank to dominate a convex combination of the other block ranks on every group-ring matrix.
Pairwise comparisons alone have not been proved sufficient for detecting failure.
In a torsion-free failure with finite denominator, some subgroup of finite index has the same failure and has an infinite-order central element invisible in every finite-dimensional unitary representation.
This excludes residually finite groups and groups with all nonidentity conjugacy classes infinite under the denominator hypothesis.
For an amenable quotient, failure at a normal subgroup of finite denominator persists even if the overgroup has no common denominator.
Test the remaining comparison on two copies using the diagonal inclusion, keeping track of which central projections an actual rank estimate can detect.

The [central spectral projections and separation criterion](../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests), independently checked in [R362](../audits/reviews/Yin_R_A0362_v1.md#central-rank-tests), now require only bounded nilpotence index in the regular closure for a finitely generated group.
If that bound is \(B\), a multiplier supported on the ball of radius \(B-1\) achieves the maximal allowed rank simultaneously on every central cut.
An obstruction is a pair of different points in the space of central projections with the inequalities (5) there for every finite list.
A limiting probability measure could lose the positive mass at the second point.
Test whether this comparison can persist for two twists of the same central extension after passing to a common quotient.

The [divided difference test](../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences) and [R361](../audits/reviews/Yin_R_A0361_v1.md#divided-differences) give a separate obstruction at an infinite-order element of finite conjugacy class.
A nonzero coefficient of a center-valued rank there rules out any unitary family in its centralizer satisfying (2) with a nonzero exponent.
An integer cocycle in a probability-preserving action that restricts to that exponent suffices, even without moment estimates.
For a finitely generated free abelian subgroup, enough such characters force the actual intersection in the rank closure to be its ordinary rational function field.
For the remaining central cases the existence of the families is the missing hypothesis.

The [tree defect theorem](../claims/Yin_C_A0404_v1.md#decision-reviewed-one-tree-defect), independently checked in [R346](../audits/reviews/Yin_R_A0346_v1.md#one-tree-defect), proves that the two bounded fraction defects have the same rank for the rooted tree of any free basis.
Checking one suffices for a finite free basis.
For a countably infinite basis a Haar unitary outside the reduced algebra already gives both ranks one.
This disproves the two specified converses in Linnell's English statements under the reading allowing infinite bases, with the exact [source boundary](../audits/literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size).
The graph projection test is restored by requiring either reduced-algebra entries or finite first length moment of their squared Fourier masses.
The original finitely generated contract does not allow this counterexample.

The [crossed-product criterion](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings), independently checked in [R348](../audits/reviews/Yin_R_A0348_v1.md#hankel-crossings), recovers a twisted matrix realization from the finite module ranks of the terminal crossing blocks.
It characterizes the two coincident closures starting from all bounded kernel coefficients.
For coefficients from the group regular closure a common denominator of kernel matrix ranks allows descent.
For a countable group with infinite nonidentity conjugacy classes, this denominator condition is already equivalent to descent on the indicated positive-power partial isometries.
For a wreath product with an infinite cyclic shift, this last test detects integrality on all direct powers of the lamp group.
The [simultaneous rank formula](../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) and [nilpotence criterion](../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) now give expected support descent and equality of rank groups over any free quotient under the indicated invariant central gap.
The [finite reconstruction theorem](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction), independently checked in [R348 v2](../audits/reviews/Yin_R_A0348_v2.md#finite-reconstruction), gives a uniform length \(2J\) for the stated global center and coefficient hypotheses.
On a countable kernel, actual descent on the original group is controlled by bounded nilpotence index downstairs and absence of the disjoint translates in (4) there.
For one central letter this needs only the nilpotence bound downstairs.
For countable amenable kernels the condition for any given action is equivalent to the bound upstairs.
The unrestricted-cardinality equivalence using the auxiliary central group is a test on an enlarged group.

The [fixed unitary construction](../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) and [R356](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem) specify one three-generator group inside the rational division closure of a fixed two-generator group.
Its word problem undergoes the indicated jump in (2) there exactly in the branch of failure of integer ranks.
The eventual value in the construction is rational with no supplied computable stopping time.
This does not decide which branch holds.

For a single \(x\in D_G\), the [one-variable calculation](../claims/Yin_C_A0401_v1.md#decision-reviewed-laurent-ideals), independently checked in [R343](../audits/reviews/Yin_R_A0343_v1.md#whole-finding), replaces the kernel-projection test by a pure tensor in two principal ideals of \(M_2(D_G[z^{\pm1}])\).
This tensor vanishes exactly when the right ideal is projective, equivalently flat.
The coefficient of \(z-1\) in a splitting gives an inner inverse of \(x\).
Passing to the division closure of the product with \(\mathbb Z\) inverts \(z-1\) and loses this coefficient test.
The scalar test with two Laurent variables in the same result detects a different obstruction, already present in rings with matrix units even when they are regular.

The [range dichotomy](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), independently checked in [R201 v2](../audits/reviews/Yin_R_A0201_v2.md#all-real-nullities), removes the rationality restriction on the half-dimensional test.
An initial failure of any rank gives a single finitely generated torsion-free group realizing any prescribed countable set of nonnegative nullities by positive integral matrices.
The group can depend on that set.
It can also supply projections of all prescribed traces in \([0,1]\) from a countable list in the rational-coefficient division closure and unital algebraic matrix units of every size there.
It now suffices to exclude a unital rational two-by-two matrix algebra in those scalar closures, even for an exclusively irrational initial obstruction.
The mechanism counts four free auxiliary coordinates per finite interval and selects an additional dimension by a commutator in a torsion-free solvable direct factor.
The [fixed-kernel theorem](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel), independently checked in [R201 v4](../audits/reviews/Yin_R_A0201_v4.md#fixed-nilpotent-kernel), makes a much smaller family sufficient.
For one lamp group \(H\), the conjecture on all its finite direct powers is equivalent to countability of the nullities in (3) for every fixed template.
Only the cyclic action on a fixed two-step nilpotent factor varies.
After dividing that extension by the central copy of \(\mathbb Z\), the quotient stays fixed as well.
At the universal level it suffices to descend the projections in (5) to the complex regular closure of the normal subgroup.
If the conjecture fails, these projections can lie outside that ring while being rank limits of projections over the original wreath product.
The offset in (4) must be retained for an arbitrary seed from a regular closure.
Try first to control the coefficient of height zero when all other heights vanish in an actual rational expression.
The element may be supported entirely in the original direct factor.
This supplies exact complementary ranks in independent free factors.

The [power and oracle theorem](../claims/Yin_C_A0395_v1.md#decision-reviewed-powers), independently checked in [R337](../audits/reviews/Yin_R_A0337_v1.md#powers), develops the proposed word problem and height tests.
If integrality fails, one fixed positive integral matrix template can realize any ordered sequence in \([0,1]\) using only powers \(s^k\) in a single two-generator torsion-free marked group chosen for the sequence.
For one such group a solvable group of rational unitaries has word problem of strictly higher Turing degree.
The projections used in the test have uniformly approximable traces relative to the ambient word problem, even though their zero indices need not be enumerable with this oracle.
Test whether rational identities can be enumerated completely for these commutators.
The second test requires finite support in height for a rational unitary with orthogonal coefficients, equivalently boundedness of the integer-spectrum compression in (7).
The exact first moment bound and attainment in all finite windows still permit an unbounded example with torsion.
Any argument here must use the torsion-free hypothesis.

For a rank-one commutator sum the [matrix inequalities](../claims/Yin_C_A0396_v1.md#decision-reviewed-column-ranks) require spectral radius at least one on one of the two endpoint systems, even at unbounded total rank.
The [independent review](../audits/reviews/Yin_R_A0338_v1.md#whole-finding) also checks the distinction between occurrence graphs and actual group products.
For another restricted test the [free product classification](../claims/Yin_C_A0394_v4.md#decision-reviewed-rational-intertwiners), independently checked in [R336 v4](../audits/reviews/Yin_R_A0336_v4.md#whole-proof-finding), settles deletion for the specified intertwiners when all entries are tested together.
In particular it applies without a further entrywise qualification to the scalar centralizer.
An arbitrary affiliated element need not intertwine the two operators, and this calculation gives no such reduction.

The [subgroup support theorem](../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports), independently reviewed in [R172 v2](../audits/reviews/Yin_R_A0172_v2.md#whole-finding), proves exact descent of the regular closure from a free product, even with torsion.
The [simultaneous realization theorem](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product), independently reviewed in [R162 v2](../audits/reviews/Yin_R_A0162_v2.md#one-free-product), now gives \(D_{G*H}\cap U_G=R_G\) in a single free product for any countable torsion-free \(G\).
One can use a two-generator torsion-free \(H\), even simultaneously for a countable family of \(G\)'s.
The single Gram inverse uses a complementary integral matrix and just enough free cyclic rows.
The remaining descent to \(D_G\) is equivalent to A0003 for the original group.
The [rank denominator theorem](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), independently checked in [R341 v4](../audits/reviews/Yin_R_A0341_v4.md#regular-graph-filtrations), gives complete deletion for arbitrary graphs of virtually locally indicable groups and for the stated actions on a finite product of trees even with factor permutations.
For the graph conclusion each vertex needs a finite denominator, but the denominators can be unbounded across the graph.
The bounded-denominator hypothesis in the all-subgroup induction must be checked separately.
At the universal level it suffices to pass regularity from a countable torsion-free free product to a free factor, even assuming regularity for the complementary factor.
Test first whether this descent can be forced by actual canonical coefficients, since the argument below excludes replacing them by an arbitrary represented tracial algebra.
By [C157](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) and [L94](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness), on any single fixed finite marking \(S\) of \(G\), separating the ranges of each rank-one commutator sum \(\partial_S T=\sum_{g\in S}[\rho_g,T_g]\) and its adjoint by right multiplication by a projection in \(D_G\) is equivalent to complete deletion of the local condition (`A0003`, von Neumann regularity of \(D_G\)), whereas excluding rank-one outputs altogether (\(\operatorname{im}\partial_S\cap\mathcal R_1(\ell^2(G))=\varnothing\)) is equivalent to complex strong Atiyah (`A0001`, \(D_G\) a division ring, which in turn implies `A0002`).
It coordinates the paused substrategy [Yin_S_A0004](Yin_S_A0004.md#route), which holds the inductive scalar inverse-layer Brown-measure criterion ([C347 v7](../claims/Yin_C_A0347_v7.md#statement)), its bounded diffuse-unitary additive matrix linearization \(\widetilde H_Y\) ([L94](../ledger/Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer)), and the size-two traceless pencil system ([C250](../claims/Yin_C_A0250_v1.md#statement), paused after the finite row-elimination obstruction [L81 v2](../ledger/Yin_L_A0081_v2.md#scope-and-conclusion)).

Starting from the cross-corner rank-one right-commutator formulation \(\partial_S K=cqP_e pc\in\mathcal R_1(\ell^2(G))\) of [C157 v2](../claims/Yin_C_A0157_v2.md#statement) for a hypothetical nontrivial kernel projection \(0<p<1\) (\(q=1-p\)), current evidence isolates three coupled obstructions that any global exclusion or separator proof must overcome simultaneously.
First, by [C140](../claims/Yin_C_A0140_v1.md#statement) and [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control), matching the canonical trace on arbitrary finite balls together with scalar injectivity and exact coordinate subgroup traces still admits nonrational kernel projections in noncanonical tracial representations, so the argument must use a global structure specific to the canonical group basis of \(\mathcal N(G)\).
Second, in \(\partial_S K=cqP_e pc\), the expression-dependent witness rank \(\sum_{g\in S}\kappa_g\ge2\) (paired total rank at least four in [C157 v2](../claims/Yin_C_A0157_v2.md#statement)) escapes the three-term endpoint-intersection regime of [C189](../claims/Yin_C_A0189_v1.md#statement) and [C193 v8](../claims/Yin_C_A0193_v8.md#statement), while clearing unbounded corners by the positive injective contraction \(c\in\mathcal N(G)\) with \(0\in\sigma(c)\) destroys finite group-ring coset support ([C373 v2](../claims/Yin_C_A0373_v2.md#statement)), forfeits the identity endpoint \(1\), and prevents finite scalar row elimination ([L81 v2](../ledger/Yin_L_A0081_v2.md#scope-and-conclusion)).
Third, nontrivial group relations create an infinite-dimensional relator-cycle kernel \(\ker\partial_S\) ([C131](../claims/Yin_C_A0131_v1.md#the-cycle-of-a-relator)), ruling out coordinate dual systems \([X_j,D_i]=\delta_{ij}P_e\) on \(\mathbb CG\delta_e\) and absorbing finite-window trace pairings modulo \(\ker\partial_S\).

The [integral rank theorem for the scaling HNN group](../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) and [unrestricted cyclic extraction](../claims/Yin_C_A0382_v8.md#statement) resolve the two targets of the earlier Bass--Serre test on that group.
There is no nontrivial kernel projection of a scalar in its division closure on which to test the proposed cutoff.
This branch is deferred until an uncovered group is supplied.
The [restriction](../audits/literature/PT11/Yin_U001.md#applicability-boundary-for-scaling-hnn) and [covariance](../audits/literature/Shl00/Yin_U001.md#relative-free-entropy-and-applicability-boundaries) calculations retain their original scope.

The remaining direct test uses canonical group comultiplication and near-zero spectral decay.
On general or sofic finitely generated torsion-free groups, couple \(\partial_S K=cqP_e pc\) with canonical-basis invariants absent in [C140](../claims/Yin_C_A0140_v1.md#statement)---specifically the canonical comultiplication \(\Delta_G:\mathcal N(G)\to\mathcal N(G)\bar\otimes\mathcal N(G)\), \(\Delta_G(\lambda_g)=\lambda_g\otimes\lambda_g\), used as a two-leg structural constraint on the rank-one commutator output rather than a positive Fourier-multiplier slice obstructed by [L80](../ledger/Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus),
combined with punctured logarithmic Fuglede--Kadison determinant control ([C347 v7](../claims/Yin_C_A0347_v7.md#statement)) on the near-zero spectral tail of \(c=(1+\sum_{g,j}(e_{gj}e_{gj}^*+f_{gj}^*f_{gj}))^{-1/2}\)---to test whether near-zero spectral decay precludes \(q\otimes_{D_G}p=0\) for \(0<p<1\).

Continue this investigation if pairing \(\Delta_G\) with logarithmic-determinant tail decay constrains the orthogonal support corners \(p,q\) beyond single-leg multiplier slices.
Pause and reassess toward countermodel localization if the two-leg identity factors solely through already obstructed finite-moment windows.
By [L96](../ledger/Yin_L_A0096_v1.md#standing-setup-and-output-rank-spectrum), output rank one is the sole gap in the finite-rank output spectrum \(\{0\}\cup\mathbb Z_{\ge 2}\) separating division rings from zero-divisor splitting, whereas relaxing witness tuples from \(\mathcal F(\ell^2(G))\) even to \(\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\subset\mathcal S_1(\ell^2(G))\) allows the zero-gap outer regularizer \(c\) to smooth nonrational measurable projections into rank-one outputs ([L96](../ledger/Yin_L_A0096_v1.md#schatten-and-compact-relaxations), which also classifies \(P_e\in\partial_S(\mathcal S_p^d)\) and the \(\Delta-1\) harmonic \(\mathcal S_2\)-cycle excess).
By [L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers), the vacuum-translate resolution \(\sum_{x\in G}\lambda(x)P_e\lambda(x)^*=I_{\ell^2(G)}\) lifts \(\partial_S K=bP_e a\) isometrically via the adjoint Kac dual-coaction unitary to a finite-rank \(C^*_r(G)\)-module commutator equation against \(\rho_g\otimes\lambda(g)^*\) and decouples it across right-orbit fibers \(z=xy^{-1}\in G\) into \(\ell^1(G)\)-divergences and conjugacy-class commutators in \([\ell^1(G),\mathbb CG]\), while trace-class \(\mathbb Z\) witnesses and torsion \(\mathbb Z*C_2\) witnesses show that exclusion requires simultaneous cross-fiber finite rank together with torsion-freeness; [L97](../ledger/Yin_L_A0097_v1.md#coset-multiplicative-unitaries-and-unbounded-affiliation) also fixes the coset multiplicative-unitary graph-reduction criterion for unbounded subgroup affiliation \(U_{H_0}\subseteq U_G\), unconditional \(\mathcal S_1\)-commutator projection integrality for normal tree Fredholm modules on \(\mathcal N(G)\), and the bounded-torsion comparison between external \(M_\ell(\mathcal D)\) normalized inner ranks and internal affiliated Artinian blocks.
Any such test must preserve the finite algebraic tensor condition.

The completed finite-rank criterion and the [finite complex rank test](../claims/Yin_C_A0171_v1.md#statement) remain established tools.
The subgroup-fraction investigation starts from [C193 v1](../claims/Yin_C_A0193_v1.md#statement); its latest module-condition comparison identifies the same unresolved common-kernel obstruction.
Fix a torsion-free group, a nontrivial cyclic subgroup \(H=\langle h\rangle\), and \(B=\mathbb C(h)\).
Allow arbitrary finite witness rank on the subgroup generator and total rank at most three on the remaining labels.
For each occupied external label \(g\), retain the explicit hypothesis that every nonzero element of \(B+gB\) and \(B+Bg\) is an affiliated unit.
The question is whether these assumptions force the element detected by the original finite-rank equation to belong to \(D_G\).
The one- and two-external-rank conclusions are already proved; the three-term extension is provisional.

The [three-boundary reduction](../claims/Yin_C_A0193_v2.md#statement) now shows that a failure must have two four-dimensional endpoint spaces, each consisting of three pairwise complementary planes.
Simultaneous bases give three subgroup fractions outside \(B\) whose pairwise differences must all be nonunits, including the possibility of a zero difference.
The conditional recovery needs the stated additional division and intersection hypotheses; the original binomial assumptions do not establish them.
An actual rational solution over \(\mathbb Z^4\) realizes the complementary-plane pattern, so dimension and incidence alone cannot force an intersection.

The [rational label-recovery theorem](../claims/Yin_C_A0193_v3.md#statement) now recovers the external group element from every nontrivial binomial fraction with its actual unit denominator.
Thus its generated division closure determines the one-generator overgroup of the cyclic subgroup, and equal simultaneous fractions force equal overgroups.
The same result reuses the one-external-rank theorem to remove the intersection assumption from the pair-subgroup sufficient condition: any pair whose generated subgroup has division closure a division ring already gives recovery.
Torsion-freeness and the original binomial assumptions still do not supply that division property.

The [legal coefficient-change theorem](../claims/Yin_C_A0193_v4.md#statement), independently reviewed in [R_A0257](../audits/reviews/Yin_R_A0257_v1.md#legal-change-conditional-elimination-and-exact-model), now supplies a valid original-witness operation.
Its coefficient lies in \(C_g=B\cap gBg^{-1}\), with the second coefficient transformed by actual conjugation; finite subgroup-boundary corrections preserve the external complex rank budget.
The constrained graph-matrix determinant gives a sufficient elimination criterion, but no root is known for every admissible witness.
The accompanying model excludes a uniform fixed finite moment window only; it is noncanonical, its expression depends on the window, and its short difference is zero or an affiliated unit in every actual torsion-free regular representation.

The [actual-field and one-step obstruction](../claims/Yin_C_A0193_v5.md#statement), independently checked in [R_A0262](../audits/reviews/Yin_R_A0262_v1.md#actual-coefficients-and-the-canonical-one-step-obstruction), identifies \(C_g\) as \(\mathbb C\) or \(\mathbb C(h^m)\) with the actual exponent substitution.
It also supplies a bounded canonical \(\mathbb Z^2\) witness of external rank exactly three for which every single original-pair shear fails on both sides.
Two successive constant shears succeed on that same witness.
Thus an immediately successful shear is not forced by the binomial assumptions and complementary planes, while eventual success remains possible.
The displayed element is rational and supplies no failure under the additional assumption \(u\notin D_G\).

The [local scalar recovery theorem](../claims/Yin_C_A0193_v6.md#statement), independently checked in [R_A0264](../audits/reviews/Yin_R_A0264_v1.md#actual-character-and-local-scalar-recovery), now recovers repeated-label witnesses under two precise local hypotheses.
An actual character of \(K=\langle h,g\rangle\) is zero on \(h\) and nonzero on \(g\), and every nonzero scalar of \(\mathbb C\langle h,ghg^{-1}\rangle\) is regularly injective.
The latter is an analytic scalar condition, not merely absence of finite annihilators.
The proof forces the two simultaneous fractions either to differ by a unit or to have the exact allowed conjugation coefficient that yields an original-plane intersection.
It does not assume division of the larger subgroup.

Ascending and reverse-ascending intersections are already covered: the actual \(K\) is abelian-by-cyclic, so the accepted elementary amenable theorem and pair-subgroup criterion apply.
They no longer need an orbit search.
For \(h^m=gh^ng^{-1}\) with \(m\ne|n|\), an actual prime valuation of the commensuration ratio supplies the required character.
The theorem does not establish scalar injectivity for every remaining two-cyclic subgroup or identify a strictly new named group class.

The [central cyclic scalar theorem](../claims/Yin_C_A0193_v7.md#statement), independently checked in [R_A0267](../audits/reviews/Yin_R_A0267_v1.md#central-scalar-cases-and-the-exact-fixed-pair-obstruction), removes that local scalar hypothesis for central coefficients, single central-cyclic terms and their common defined fractional-linear images.
The zero-or-unit proof takes place in an actual torsion-free abelian subgroup, and the resulting coefficient returns to the original simultaneous witness.
The actual character remains required for the preceding matrix reduction.

The same theorem identifies all changes involving only the repeated pair, with the third plane fixed, as one common \(\operatorname{PGL}_2\) action over the intersection field.
A common right basis change of the third plane does not alter the multipliers.
A degree-four conjugate cross-ratio shows why arbitrary mixed cyclic coefficients cannot always be reduced to the single-term case by that entire fixed-pair action.
This is not a realized nonmember witness and does not exclude moves mixing in the third plane.

The [full three-term theorem](../claims/Yin_C_A0193_v8.md#statement), independently checked in [R268](../audits/reviews/Yin_R_A0268_v1.md#three-term-mechanism-and-index-two-recovery), completes that coefficient-orbit test.
For all three external labels equal to \(g\), the actual character and either cyclic-field index at most two force original-witness recovery, without the local scalar-injectivity hypothesis.
In general, a legal coupled change removes a factor or creates an endpoint intersection exactly when one of the four specified coefficient-span dimensions is at most two.
If all four dimensions are three, this entire coordinate mechanism cannot produce that outcome; it does not exhibit a nonmember or establish the simultaneous nonunit constraints.
Further arbitrary searches within that same orbit are deferred.

The [finite-coset recovery theorem](../claims/Yin_C_A0373_v1.md#statement) and its [one-sided strengthening](../claims/Yin_C_A0373_v2.md#statement) are independently checked in [R273](../audits/reviews/Yin_R_A0273_v1.md#one-sided-strengthening).
At arbitrary finite witness rank, it suffices that every restored tensor leg on one selected side is a finite sum of affiliated cyclic coefficients times group elements; the other side is unrestricted.
The detected element then has a finite rational cyclic-coset expression and belongs to \(D_G\).
Original legs with finite cyclic-coset support satisfy this condition when the outer denominator on that side is cyclic.
A positive, boundedly invertible noncyclic denominator in the actual two-torus destroys the condition, so it cannot be inferred from arbitrary original group-ring legs.
The condition is not necessary for all rational elements at a fixed cyclic subgroup.

The [general subgroup criterion](../claims/Yin_C_A0373_v3.md#statement), independently checked in [R275](../audits/reviews/Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), removes the cyclic and Ore restrictions when the actual subgroup division closure is a division ring.
Its particular tensor injection uses division-ring vector spaces; the free-subgroup example explicitly rules out replacing it by group-ring flatness.
The converse shows that this normalized one-sided certificate characterizes exactly \(D_H\mathbb CG\), with rank allowed to increase when labels are changed to a prescribed marking.
The completed criterion therefore does not justify further attempts to make finite subgroup-coset expressions necessary for every rational element at a fixed subgroup.

The [projection rank calculation](../claims/Yin_C_A0157_v2.md#statement), independently checked in [R278](../audits/reviews/Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds), completes the direct cross-corner and adjoint probe.
The positive denominator preserves the corners and the constructed ranks add exactly.
Under the stated binomial hypotheses a nontrivial kernel projection has constructed external rank at least four, while isolating one corner loses the unit endpoint used by the low-rank recovery argument.
The only rational separator in that construction is the original kernel projection.
This does not bound every possible witness, but the bare cross-corner proposal supplies no new rank-three reduction and is deferred.

The [common-kernel strengthening](../claims/Yin_C_A0193_v9.md#statement), independently checked in [R283](../audits/reviews/Yin_R_A0283_v1.md#common-kernels-and-isolated-characters), now uses the original identity endpoint to show that a nonmember requires a nonzero common kernel of the two simultaneous differences.
For the mixed list \((g,g,k)\), the shared third-fraction coefficients transform that common kernel by one actual unit, not by independent normalizations.
With an actual character to \(C_2\) killing \(h,g\), the resulting stack has the additional row \(C_1-C_2\), exact index-two nullity and a relative bound by the same-label difference kernel.
The actual adjoint-flipped endpoint data give a corresponding necessary stack on the other side.
If an actual integer character instead kills \(h,g\) and is nonzero at \(k\), the same fixed result proves recovery; no lift of a finite character is assumed.

The bounded cross-side calculation is fixed in [L84](../ledger/Yin_L_A0084_v1.md#bounded-outcome-and-stopping-point) and independently checked in [R285](../audits/reviews/Yin_R_A0285_v1.md#actual-blocks-and-the-missing-transport).
It retains the finite-character mixed list, original ranks at most two on \(g\), at most one on \(k\), arbitrary finite rank on \(h\), and the original binomial-unit assumptions.
The four-by-four coefficient matrix and its three actual two-by-two blocks express the tensor rank as an equivalent inverse-block identity, rather than a new operator-kernel exclusion.
The attempted substitution into the second fractions leaves commutators with left \(B\)-multiplication on the first common kernel.
A right affiliated module is not thereby invariant under that left action.
The [cyclic-invariance continuation](../ledger/Yin_L_A0084_v2.md), independently checked in [R289](../audits/reviews/Yin_R_A0289_v1.md#conditional-transport-and-compressed-residuals), closes only the coefficient-commutator step.
Its exact inverse transports and actual label compressions still require additional module and group-action control; it proves neither sufficiency nor a counterexample to cyclic invariance alone.

The [one-sided recovery theorem](../claims/Yin_C_A0193_v10.md#statement), independently checked in [R291](../audits/reviews/Yin_R_A0291_v1.md#one-sided-invariant-kernel-recovery), supplies an explicitly stronger sufficient condition.
The first common-kernel module must be invariant under left \(B\) and left \(F_3\), and the actual separating character must vanish on the finite-conjugacy elements of \(K\).
Finite trace preserves the necessary unit inverses; actual label recovery then makes the kernel projection central, and the character gives a contradiction to its nonzero value.
No second-side invariance is required, but the original two-sided binomial hypotheses and rank class remain unchanged.
The new assumptions are not automatic and are not the original full local criterion.

The [generator comparison](../ledger/Yin_L_A0084_v3.md#actual-input-and-the-equivalent-conditions), independently checked in [R292](../audits/reviews/Yin_R_A0292_v1.md#equivalent-conditions-and-the-unchanged-residual-obligation), proves that the two module-invariance assumptions are equivalent to commutation of \(q\) with \(h,g\), and to centrality of \(q\).
Under the retained character and finite-conjugacy hypotheses they are also equivalent to \(Q=0\), so this is not a weaker recovery condition.
The [original tensor assembly](../ledger/Yin_L_A0084_v3.md#assembly-from-the-original-tensor-and-the-first-missing-step) leaves the precise residuals \([P,h]q,[P,g]q\); the existing endpoint row only annihilates those residuals and cannot be cancelled.
The branch of further rewriting these same conditions is paused.
The next strategy assessment must test an additional consequence of the full original tensor, a genuinely weaker sufficient input, or a mechanism that avoids this common-kernel condition.
The [rank-approximation and enlarged-lamp comparison](../ledger/Yin_L_A0085_v1.md), independently checked in [R297](../audits/reviews/Yin_R_A0297_v1.md#two-failure-comparisons-at-their-exact-scope), excludes two specific attempted bridges.
Exponentially accurate group-ring projection approximants can erase all long equal-run tests when their supports grow; this does not refute fixed-expression or uniformly controlled alternatives.
A separate fixed six-site unit relation prevents extension of the original two-run word evaluations to the specified full-matrix lamp coefficients, including every positive finite amplification retaining those observations.
This obstruction occurs before the determinant-array argument has legal evaluated inputs.
A different valid representation or an actual restriction on how enlarged coefficients enter the rational expression is needed; neither full-ambient nonmembership nor an actual torsion-free seed is supplied.
The [trace comparison](../ledger/Yin_L_A0085_v2.md), independently checked in [R301](../audits/reviews/Yin_R_A0301_v1.md#whole-argument), now rules out a further proposed obstruction.
Two fixed affiliated inverse gates already give a rational projection of trace \(1/12\) in the intrinsic binary algebra and hence in the enlarged actual closure.
Its trace agrees with the target's, but the two projections differ.
Consequently neither dyadic traces nor generation of the enlarged \(K_0\) by the finite tensor base can exclude this target; the latter generation is explicitly false.
Trace alone did not decide the target's membership; the controller result below now gives positive recovery by another mechanism.

The [endpoint and internal-control theorem](../claims/Yin_C_A0379_v1.md#decision-reviewed-recovery-and-control), independently checked in [R309](../audits/reviews/Yin_R_A0309_v1.md#whole-argument), now makes the positive-recovery question concrete.
An actual affiliated unit and two Gram formulas identify rationality of the target \(p\) with rationality of the balanced-cell start projection \(c\).
Explicit finite-site partial isometries transport the known rational odd-run endpoint projection to \(c\) at each length.
The theorem excludes \(c\) from the precise height-free closure generated by all finite lamp coefficients and all translates of that known endpoint projection.
This rules out every finite expression in those specified inputs; it does not exclude height-dependent inverse expressions in the full algebra.

The same theorem realizes independent finite control by a local SWAP and a shifted copy of the algebra.
Its actual matrix-closure equality gives rational-membership descent for every affiliated copied element, so a construction with fixed power-of-two control can return to the original target.
The [fixed weighted controller](../claims/Yin_C_A0379_v2.md#decision-reviewed-weighted-controller), independently checked in [R312](../audits/reviews/Yin_R_A0312_v1.md#whole-controller-chain), now supplies the transition and the actual inverse.
Its 39 states and 111 local rules transform every selected even run into the balanced target and restore the exterior tape.
Scaling by \(1/256\) gives one bounded inverse on the entire ambient space, regardless of nonseed cycles.
Its selected entry has nonzero length-dependent weights and the exact rational source support, so a further actual Gram inverse recovers \(c\), and the earlier endpoint formula recovers the original \(p\).
The [native inputs and two verifiers](../computations/programs/Yin_J_A0014/readme.md) retain finite exact corroboration separately from the all-length proof.

This controller construction settles the previously posed matrix-lamp alternative positively.
The specified full matrix-lamp model cannot serve as the proposed nonmembership witness, and its intersection with the binary affiliated algebra strictly exceeds the intrinsic binary division closure.
The earlier intrinsic nonmembership and the precise height-free exclusion remain valid at their original smaller-ring scopes.
The decisive new mechanism is finite control followed by a globally valid inverse and recovery from known source support; it does not prove regularity of the entire enlarged closure or supply a torsion-free group example.
Further attempts to exclude this same target from the full model are closed.

The [local block theorem](../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks), independently checked in [R312 v2](../audits/reviews/Yin_R_A0312_v2.md#local-block-recovery), covers the signed vertex kernel and every interior rational atom for unequal as well as equal bit probabilities.
A finite partition of each symbol into pieces with left-invertible maps into the opposite symbol suffices.
With regular lamp division closure the condition means both projections are full, and one free cyclic supplement to a group with a rational seed always suffices for it.
The [independent decoration theorem](../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps), independently checked in [R176 v2](../audits/reviews/Yin_R_A0176_v2.md#decorated-lamps), gives nonmembership even with arbitrary local commutative decorations.
It uses repeated bits and fresh independent data on the repeated sites.
For arbitrary rational seeds, one fixed torsion-free solvable direct factor suffices to recover the projections.
The two examples of strict enlargement of the division closure in that theorem start with groups containing torsion.
In seeking a torsion-free counterexample, exclude the locally recoverable class before trying a determinant obstruction.
A mere failure to extend the original periodic specializations no longer identifies the decisive boundary.
The ensuing free-factor test is now complete.
Let \(G=K*H\), where \(K\) is any nontrivial finitely generated torsion-free group and \(H=F(a,b)\), with actual subgroup affiliated inclusions.
The [free-factor descent theorem](../claims/Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent), independently checked in [R320](../audits/reviews/Yin_R_A0320_v1.md#whole-finding), proves
\[
R\cap U_H=D_H,\qquad D_G\cap U_H=D_H,
\qquad R=\operatorname{Div}_{U_G}(\operatorname{alg}(U_K,D_H)).
\]
More strongly, no nonzero \(x\in R\) annihilates a nonzero projection from \(N_H\).
Thus the original \(A-B(1-t)^{-1}C\) test has the zero-or-unit kernel conclusion whenever that kernel lies in \(N_H\), for arbitrary finite group-ring \(A,B,C\), with no support restriction on \(B\) and no regularity assumption on \(D_K\).

The decisive assembly uses the [regular intermediate ring](../claims/Yin_C_A0384_v1.md#decision-reviewed-mixed-closure), the [fixed finite-pencil limit theorem](../claims/Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit), and the actual interior matrix subordination identity.
A bounded selfadjoint descriptor has one uniformly bounded resolvent entry even as its auxiliary inverse becomes unbounded.
Its measure limit is therefore an \(L^2\) limit, and bounded conditional expectation passes to that limit.
The resulting inverse matrices have fixed group-ring coefficient space and size, although their complex subordination parameters need not converge.
C385 recovers the limit in \(D_H\); the exact projection-resolvent formula and faithful trace then give relative annihilator exclusion.
This supplies the previously missing grouped and singular-limit interfaces without applying the LS23 individual-variable system to an internally dependent coefficient tuple.

The [single-coset argument and Abel/spectral controls](../claims/Yin_C_A0381_v1.md#decision-reviewed-single-coset-descent) remain valid, as does the [finite-word normalization obstruction](../claims/Yin_C_A0381_v2.md#decision-reviewed-finite-word-obstruction).
The new proof uses genuine mixed matrix inverses and constructs none of the excluded scalar or finite-column normalizers.
Further enlargement of that completed normalization or free-factor calibration is deferred.

The original gap remains recovery of arbitrary kernel projections in \(D_G\), rather than in the enlarged ring \(R\).
The proof does not identify these two rings, and an arbitrary nonzero kernel projection need not be known to dominate a nonzero projection from \(N_H\).
There is no new actual torsion-free nonmembership seed from the controller comparison.
The [interior annihilator theorem and mechanism comparison](../claims/Yin_C_A0388_v1.md#decision-reviewed-interior-annihilator), independently checked in [R324](../audits/reviews/Yin_R_A0324_v1.md#whole-finding), select a different bounded follow-up on the unknown factor.
For a strict upper-half-plane resolvent with selfadjoint group-ring factor matrices and fixed complex borders, a doubled subordination derivative puts the expected positive square in \(D_K\), without assuming \(D_K\) regular or a division ring.
An exact nonzero mixed annihilator in that class therefore produces a nonzero positive annihilator in \(D_K\), including for an unbounded original element.
The explicit rational torus kernel projection has no continuous diagonal representative, so not every bounded rational expression can be replaced by this strict interior form with group-ring or continuous coefficient data.
The next test keeps one general actual-unit descriptor and asks whether its exact nonzero annihilation relation yields a nonzero rational annihilator in the original factor.
Regularized interior outputs are not assumed to retain that exact relation, and one nonzero piece does not imply full kernel coverage or finite attainment.
The [faithful noncanonical control](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control), independently checked in [R325](../audits/reviews/Yin_R_A0325_v1.md#whole-finding), completes that first calibration.
Its base scalar division closure is an inverse-closed local domain with a nonzero element whose base annihilator is zero, while one actual scalar Gram inverse in the larger represented closure recovers its nonzero kernel projection.
The represented free-group algebra is faithful, but its trace is noncanonical and the new generator is outside the ambient canonical free-group division ring.
Thus faithful tracial freeness and unitary generators alone cannot supply the desired singular descent.
The same fixed result recovers a conditional canonical half-trace kernel in a free extension, without producing such a kernel or descending it to the original factor.
The earlier [free cyclic-extension theorem](../claims/Yin_C_A0124_v1.md#decision-free-cyclic-kernel), independently checked in [R162](../audits/reviews/Yin_R_A0162_v1.md#whole-finding), already recovers every rational-trace kernel in a free extension and provides rank-metric approximants at irrational trace.
Extending the half-trace membership conclusion alone is therefore not a new investigation.
The [single-Gram comparison](../ledger/Yin_L_A0091_v1.md#comparison-of-depth-size-and-the-remaining-boundary) completes the bounded follow-up without an improvement of the known inverse-depth bound or an original-factor descent input.
Its new matrix-support calculation remains unreviewed exploration, and scalar dimension balance alone does not establish the needed matrix position.
Further enlargement of that already covered rational-trace calibration is deferred.
The [new complementary-rank calculation](../claims/Yin_C_A0248_v2.md#exact-projections-and-matrix-units) removes the restriction to rational traces when the free supplement can vary.
The remaining issue is descent to the original canonical factor or a proof that a specified smaller extension suffices.
The free-group retraction cannot be substituted into all affiliated inverses, and the represented control supplies no such descent.
The [canonical coefficient comparison](../ledger/Yin_L_A0093_v1.md#other-inspected-inputs-and-the-next-selection-criterion) found no usable new universal mechanism in its bounded scope.
It excludes constant unitary matrix substitution for the actual C124 pivots, and gives a canonical torsion-free wreath-product projection whose finite conjugate intersections all remain nonzero.
The same comparison uses C158 to exclude that projection as the kernel of an actual rational scalar, preserving the distinction between projection geometry and rational input structure.
Its new deductions remain unreviewed exploration rather than adopted Claim inputs.
Further constant-matrix specialization and free Gram calibration are deferred; the next route selection must supply a concrete condition on a fixed rational realization's group-ring coefficients, without assuming its kernel is already rational.
Finite trace windows, general positive Fourier slices and rank approximation alone have the stated retained obstructions and supply no such condition.
The same fixed comparison rules out treating a general version of C385 as an independent solution, capturing arbitrary original-factor projections in the good factor, or transporting a free-factor source of integer rank onto an arbitrary scalar target.
No broader universal route emerged from that bounded comparison, and no new strategy identifier is needed for this boundary test.
The general two-equal-label case, the no-character cases, unrestricted original witnesses and complete removal of the local condition remain open.
Neither subgroup division nor shortened-list integer ranks may be inserted as a premise, and the two sets of fractions cannot be chosen independently.

The amalgamated expected-support and Hardy-defect subroute resides under [Yin_S_A0005](Yin_S_A0005.md#current-allocation) within [Yin_S_A0002](Yin_S_A0002.md#route).
The [layer-linearization and size-two pencil subroute](Yin_S_A0004.md#current-allocation) is coordinated under this strategy; excluding a complete traceless system establishes full division (`A0001`), whereas rational kernel-projection recovery (`A0003`) allows nontrivial projections inside \(D_G\).
Further constant-term, moment or angular reformulations are deferred unless they construct an object missing from this argument.
A main counterexample investigation requires an actual torsion-free candidate and a nonmembership test for its whole division closure; the retained torsion examples and conditional lamp constructions supply neither.

## Mechanism and current evidence

The unrestricted equation detects rationality exactly for groups whose division closure contains its scalar kernel projections. [Unrestricted criterion](../claims/Yin_C_A0131_v1.md#which-rationality-is-detected)
It suffices to work with a bounded affine pencil with injective leading block and constant border and to recover one diagonal coefficient of its kernel projection.
The coefficient and the kernel projection of the original scalar rational element determine one another by explicit rational operations. [Corner reduction](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil)
Complete deletion passes in both directions across a finite-index inclusion, which supplies a positive answer for virtually locally indicable groups. [Finite-index transfer](../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections)

The sharpened finite-rank criterion constructs its test matrix from the fraction and the solution tuple. [Prescribed witness space](../claims/Yin_C_A0131_v4.md#statement)
On the original freely chosen subspace, any sublinear cutoff on the ranks of test operators can be satisfied by adjoining translates along one infinite cyclic subgroup.
An arbitrary tuple can fail the full local condition even for a rational element of the two-torus. [Rank cutoffs and the torus example](../ledger/Yin_L_A0074_v1.md#restricting-the-rank-of-local-test-operators)

## Next investigation

For a bordered pencil \(B\) with last coordinate inclusion \(J\), consider \(J^*\varepsilon(B^*B+\varepsilon I)^{-1}J\) for \(\varepsilon>0\).
Each such compression is rational by scalar Gram elimination and spectral calculus gives strong convergence to the desired coefficient as \(\varepsilon\) decreases to zero.
The unresolved step is an algebraic formula for this particular limit using inverses of affiliated units.
If a nonzero scalar polynomial \(q\) satisfies \(q(B^*B)J=0\), the spectral measure on the range of \(J\) is supported on the finite set of nonnegative roots of \(q\).
Polynomial interpolation gives a scalar polynomial equal to one at zero and zero at every positive root, so applying it to \(B^*B\) and compressing by \(J\) gives the required kernel coefficient in the group algebra.
Group-algebra coefficients can recover the kernel corner for some pencils of infinite spectral support, but a pencil over the free group \(F_2\) has rational kernel corner and admits no such relation of any degree. [Formula and obstruction](../ledger/Yin_L_A0075_v1.md#a-free-group-pencil-with-no-right-polynomial-relation)
For a specified pencil the remaining analytic question is whether its compressed resolvent has a rational expression all of whose inverses are defined at zero. [Regular specialization](../ledger/Yin_L_A0075_v1.md#regular-specialization-of-the-compressed-resolvent)
A single maximal-rank fiber suffices for matrices over a central free abelian direct factor, with the rank loss giving the exact error at every other fiber having a rational kernel projection. [Fiber formula](../claims/Yin_C_A0132_v1.md#argument)
For amenable groups, target finite generation of the right annihilator of a scalar rational element. [Exact algebraic criterion](../claims/Yin_C_A0133_v1.md#the-amenable-case)
Right coherence of the original group algebra suffices, whereas a free-group pencil shows why finitely supported solutions need not span the required kernel outside the amenable case. [Kernel generators](../ledger/Yin_L_A0076_v1.md#amenable-groups-with-a-right-coherent-complex-group-algebra)
For a coamenable subgroup with regular division closure, [finite coset matrices](../claims/Yin_C_A0134_v1.md#lifting-kernel-columns) give positive rational annihilators with ranks approaching the full kernel dimension.
The remaining step is attainment of that rank by one rational annihilator, equivalently the exact finite membership \(p_{\ker x}\in \operatorname{ann}_{D_G}(x)U_G\). [Principal-ideal obstruction](../ledger/Yin_L_A0077_v1.md#the-obstruction-for-one-principal-right-ideal)
In a cyclic quotient the exact rank captured at interval length \(n\) is the increment of its subgroup kernel dimension.
Demanding finite stabilization even on all torsion-free examples of full row rank is equivalent to the universal complex strong Atiyah conjecture. [Exact ranks and obstruction](../claims/Yin_C_A0136_v1.md#statement)
An odd-run scalar in the lamplighter group has a rational kernel projection given by one inverse across all run lengths, and every bounded Laurent width omits positive trace. [Rational odd-run formula](../ledger/Yin_L_A0078_v1.md#a-rational-formula-on-all-odd-runs)
Seek rational inverses that operate across arbitrarily long intervals, taking the finite-dimensional vanishing formulation as a separate route to the full group question.
In that formulation one distinguished value must vanish for solutions of (1), whereas division-closure membership is equivalent to finding a space on which the whole map vanishes.
For every \(k\ge1\), promotion of the distinguished value to rational membership with at most \(k\) auxiliary vectors is equivalent, across finite markings, to rationality of kernel projections of group-ring matrices with \(k\) input columns. [Exact matrix-size comparison](../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors)
For two columns \(B,w\), use finite group-ring relations \(Z\) with \(\ker Z=\overline{\operatorname{ran}B}\) when available: the remaining scalar to test is \(w^*Z^*Zw\).
For the presentation gradient a positive first \(L^2\)-Betti number precludes such a finite family. [Block reduction](../claims/Yin_C_A0139_v1.md#statement)
Agreement with the regular trace on finite balls, even together with scalar injectivity and exact coordinate subgroup traces, can coexist with a nonrational two-column kernel projection in another representation. [Tracial obstruction](../claims/Yin_C_A0140_v1.md#statement)
In the regular representation a coproduct slice with a positive rational density can already take a rational two-column kernel entry outside the division closure. [Fourier multiplier obstruction](../ledger/Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus)
The remaining intrinsic test admits a formal variable: for \(T=X^*X\), each entry of \(z(T+zI)^{-1}\) is a power series in the scalar division closure over \(\mathbb CG[z]\), with constant term the corresponding kernel entry.
Investigate whether those particular constant terms can be represented by constant series in the same closure, starting with two columns where finite elimination is unavailable. [Constant terms and constant series](../claims/Yin_C_A0141_v1.md#statement)
The [lamplighter encoding](../claims/Yin_C_A0138_v1.md#encoding-the-input-columns) supplies a scalar test for the same kernels at every width, with torsion in the auxiliary factor.
For an additive matrix on an amalgam, use operator-valued free additive convolution to obtain a maximizing edge projection.
When that projection is rational over the edge and both vertex division closures are regular, one Gram inverse recovers the entire kernel and gives an expression for its scaled resolvent defined at zero. [Recovery of the zero atom](../claims/Yin_C_A0142_v1.md#statement)
The central series admit asymptotic evaluation in measure to every order, even in examples where their pointwise sums diverge.
For a pencil \(zI-X\), test stabilization of \(\ker X^m\) to determine whether its analytic inverse at the central shift comes from the formal ring. [Laurent asymptotics](../claims/Yin_C_A0143_v1.md#statement)
In the sofic case a single parameter escaping finite exceptional sets makes two ordinary matrix ranks in the same finite permutation models sufficient for the kernel projection test. [Finite-model witnesses](../claims/Yin_C_A0144_v1.md#statement)
For each \(x\in D_G\), seek approximate idempotents with residue \(p_{\ker x}\) in a single finite group support, realization size and polynomial degree.
At fixed bounds the rank gap for a polynomial family makes a sufficiently deep approximation exact, and a compression recovers the constant projection. [Finite determination](../claims/Yin_C_A0149_v1.md#statement) and [recovery](../claims/Yin_C_A0147_v1.md#statement)
Aim for sublinear degree at fixed support and size, since degree \(N\) at order \(N\) is always attainable. [Linear threshold](../claims/Yin_C_A0151_v1.md#statement)
With varying support, compare ordinary evaluations in the rank metric using the product of degree and matrix size divided by jet order. [Rank error](../claims/Yin_C_A0155_v1.md#statement)
Bounding just the number of group elements in a support fails for the zero test in a single elementary amenable group with torsion. [Support-cardinality obstruction](../claims/Yin_C_A0153_v1.md#statement)
When restricting to commuting auxiliary observables, test whether the zero part of their joint law gives mass to the algebraic closure of the positive part. [Exact separation condition](../claims/Yin_C_A0154_v1.md#statement)
For graph groups, rationality of the expected edge support gives the kernel from two vertex rows. [Graph kernels](../claims/Yin_C_A0145_v1.md#statement)
For cyclic edges in virtually locally indicable groups the shift on an amalgam of copies recovers this support after finitely many steps. [Cyclic intersection](../claims/Yin_C_A0148_v1.md#statement)
For other edge algebras test the finite-copy inequality on every edge subprojection, then establish rational descent to the edge division closure. [Exact finite-copy test](../claims/Yin_C_A0150_v1.md#statement)
Test whether the scalar case can be lifted by one column over a torsion-free group, analyzing the relative inverse on the kernel left by the preceding columns.
On the original finite-rank witnesses a single positive denominator suffices, while fixing it spectrally or choosing a least-norm solution fails already for the two-torus. [Single denominator](../claims/Yin_C_A0135_v1.md#statement) and [least-norm obstruction](../ledger/Yin_L_A0079_v1.md)
A negative resolution requires proving nonmembership of the actual coefficient for a specified torsion-free group.
On a fixed marking, seek a projection of the division closure separating the ranges of a rank-one commutator sum and its adjoint.
When their left translates together span the Hilbert space, they determine the only possible separator. [Rank-one commutator sums](../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking)
For amenable targets, look for approximate inner inverses of fixed size and word support in finite models, where growing cyclic quotients already rule out these bounds for exact model inverses. [Uniform finite-window estimates](../claims/Yin_C_A0156_v1.md#statement)
In torsion-free amenable groups a counterexample must avoid the affiliated rings of all subgroups with semisimple Artinian division closure. [Subgroup intersections](../claims/Yin_C_A0158_v1.md#exact-agreement-on-subgroup-projections)
For a fixed sofic group one can restrict the matrix search to integer coefficients by allowing finitely many additional central variables in the rational witnesses. [Coefficient descent](../claims/Yin_C_A0159_v1.md#finite-matrices-in-the-countable-test)
The finite-index result excludes proposed counterexamples commensurable with groups already known to admit complete deletion.
For the formal residue of a positive resolvent, use Christoffel minima as upper bounds for the kernel trace and bounded positive rational annihilators as lower certificates.
It suffices to keep the group support and matrix size of the annihilator realizations fixed while the two bounds converge to each other.
For amenable groups the coset construction gives annihilators with ranks tending to the required value.
The remaining issue is a uniform bound on their realization complexity, allowing the coefficients to change with the moment order. [Moment criterion](../claims/Yin_C_A0160_v1.md#maximal-rank-with-fixed-group-support-and-size) and [coset construction](../claims/Yin_C_A0134_v1.md#statement)
The graph row of a single Ore fraction shows exactly when group-ring columns can replace a rational witness.
Making this replacement throughout the torsion-free amenable class already requires the complex strong Atiyah conjecture. [One shift denominator](../claims/Yin_C_A0161_v1.md#torsion-free-amenable-groups)
In a fixed example the trace upper bound can be exponentially close while all polynomial columns on the corresponding number of sites still give zero. [Exact tree-ball minimum](../claims/Yin_C_A0163_v1.md#exact-moment-bounds-on-the-tree-balls)
For coefficient descent, look for an admissible specialization of a pivot chosen for the particular inner inverse.
Universal algebraic maximal-rank attainment even for one-variable integer pencils over torsion-free amenable groups is equivalent to strong Atiyah integrality in that class. [Individual pivot descent](../claims/Yin_C_A0162_v1.md#rational-attainment-and-descent-of-an-inner-inverse) and [the universal obstruction](../claims/Yin_C_A0164_v1.md#statement)
The contractive graph lift supplied by (1) works on a half-plane.
For complete deletion in the torsion-free case, seek a lift whose contraction probability exceeds one half on circles tending to zero, or a proof that no such lift exists for a specified input. [Angular criterion](../claims/Yin_C_A0174_v1.md#statement)
For the two-run binary lamplighter input, a rational realization would imply a uniform rank bound on the array of bordered determinants across the two run lengths. [Determinant argument](../claims/Yin_C_A0173_v1.md#a-finite-sum-of-products-for-every-rational-numerator)
To use that obstruction with torsion-free lamps, one needs a way to control coefficients from the entire group algebra at the chosen configurations.
No fixed finite-dimensional specialization can preserve the full division closure, and a single full matrix can fail on every one-mark period even with arbitrary repeated circle labels. [Dimension obstruction](../claims/Yin_C_A0175_v1.md#characters-of-the-lamp-subgroup) and [decorated periods](../claims/Yin_C_A0176_v1.md#statement)
For witnesses concentrated on a subgroup, balance the tensor equation over its division closure when it is a division ring and count the ranks of the remaining terms. [Subgroup fractions](../claims/Yin_C_A0193_v1.md#statement)
For three rank-one terms over the scalars, a possible counterexample requires a singular four-site scalar for each pair of labels, with each pair subgroup having finite abelianization. [Pair obstruction](../claims/Yin_C_A0189_v1.md#the-obstruction-at-total-rank-three)
For arbitrary ranks, the next obstruction to the subgroup argument is the case of at least three remaining simple boundaries whose first and second factor spaces have no forced pairwise intersection.

## Rational coefficients and subgroup cosets

The [polar decomposition in C581](../claims/Yin_C_A0581_v1.md#affiliated-sums) controls sums of affiliated coefficients on cosets of subgroups with pairwise finite intersection.
It gives finite support for the [cyclic Schur expression](../claims/Yin_C_A0581_v1.md#consequence-for-cyclic-schur-expressions) with any two outer supports under the indicated separation.
Without separation, [C582](../claims/Yin_C_A0582_v1.md#finite-support-in-a-rank-closure) recovers the field of a finite group polynomial in the rank closure of a regular closure over algebraic coefficients under the original determinant bound.
The translated kernel projections give injectivity after scalar extension for groups with infinite nonidentity conjugacy classes.
The prime comparison in [C582 (3)](../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) requires a separate argument.

The [prime comparison of C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations), pursued under [Yin_S_A0037](Yin_S_A0037.md#route), establishes C582 (3) at every prime under the original determinant bound on finite direct powers, including groups with torsion.
The [finite-power test of C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap) needs only a bound on the number of labels for its normalized bordered systems.
In the reverse direction, a lower bound of order \(-\|Y\|_{\ell^1}^{\alpha}\) at every fixed size on every two-generator torsion-free group with one fixed \(0\le\alpha<1/22\) would prove complex strong Atiyah by [C608 (4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups).

## Divergence from a nonconstant cyclic trace

The [new conditional obstruction in C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) has a consequence for deletion without the determinant sign hypothesis.
A single failure of deletion on a finite-denominator torsion-free group produces a finitely generated torsion-free group admitting an injective positive integral Gram matrix with at least \(c/j\) of positive singular mass below or at \(2^{-j}\) for every \(j\ge1\).
The group can change.
The same spectral obstruction follows from any nonzero pairing of a projection in the rank closure with a commuting nonidentity group element.
[R645](../audits/reviews/Yin_R_A0645_v1.md#finding) checks the conditional construction and the rank denominator calculation.

In the absence of that spectral behavior, a failure of deletion requires elements of unbounded nilpotence index in the regular closure.
This statement leaves open constant nonintegral dimensions and does not exclude rank-one commutator boundaries.
The [parallel investigation in S44](Yin_S_A0044.md#question-and-criterion) asks what can actually occur on the cyclic subgroup itself.
It uses [absolute phases from S39](Yin_S_A0039.md#absolute-phases-and-individual-divergence), together with the two-copy formula for subgroup subspaces.
Recovery of an element in a free extension has to be distinguished from recovery in the original group.

## Closure equality from the sign on one group

The [single-group Fourier estimate of C711](../claims/Yin_C_A0711_v1.md#decision-reviewed-single-group-traces) requires neither a square nor an amalgam for its center-valued trace conclusion.
Thus \(D(G)\) and finite \(d(G)\) give \(D_G=R_G=E_G\).
If \(G\) is torsion-free with \(D(G)\), \(d(G)\) equals the supremum of the nilpotence indices of scalar elements of \(R_G\), including infinity.
A negative instance of deletion here would have to exhibit unbounded indices.
Having a finite index greater than one can still defeat integrality while leaving deletion affirmative.

The [graph consequence of C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges) proves deletion for a finitely generated torsion-free graph group with virtually abelian edges and vertices satisfying the determinant bound and finite rank denominators individually.
The proof uses the vertex hypotheses before taking a least common multiple.
A group outside this graph argument with all the expected supports in [C724](../claims/Yin_C_A0724_v1.md#statement) still presents a different question about the division closure on that group.

## Closure equality on further graphs

For a finitely generated torsion-free graph group whose vertices have finite denominators and satisfy the determinant sign, deletion holds when each amenable edge intersects the common kernel of the sofic images of the incident vertex in a virtually abelian group.
Use [C728 (3)](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) and the [criterion of C131 v1](../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
Under individual determinant class throughout all groups, [C734](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions) allows locally virtually abelian edges with just the individual vertex denominator hypothesis.
The least common multiple of the vertex denominators may be infinite in either argument.
This shows why unbounded nilpotence indices, necessary for failure of deletion under the latter hypothesis, do not suffice to decide deletion in this approach.

## Removing the hypothesis on groups with torsion

In [C737](../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis) the graph consequence now needs individual determinant class only on torsion-free groups.
If strong Atiyah holds there, the actual division closure on the graph group is a division ring.
If it fails, [the torsion-free construction in S44](Yin_S_A0044.md#torsion-free-descent-by-keeping-a-single-iterate) gives comparison on the locally virtually abelian edges and C694 gives the actual vertex closure equalities under finite denominators individually.
Thus the unrestricted finite-rank criterion holds on finitely generated graph groups under these hypotheses in either case.
A failure under the group and graph hypotheses alone would disprove individual determinant class in the torsion-free class by an injective Gram matrix.

## Testing the smaller division closure

Let \(G\) be finitely generated torsion-free with \(d(G)<\infty\).
In the [embedding of S47](Yin_S_A0047.md#the-comparison-on-the-original-subgroup) the larger group \(P\) has all nontrivial conjugacy classes infinite, and
\[
              D_P=R_P,\qquad D_P\cap U_G=R_G .
\]
Thus for \(u\in U_G\) the unrestricted equations on the two groups are equivalent, with separate witnesses allowed.
The test for \(P\) detects its own division closure.
Complete deletion for \(G\) is precisely the issue of whether rational expressions over \(P\) lying in \(U_G\) can be replaced by rational expressions over \(G\).
The [review of C746](../audits/reviews/Yin_R_A0697_v1.md#finding) makes explicit why subgroup restriction here gives only the regular closure.
An approach using the formal supports of rational inverses has to work even on central block projections, since a single such projection outside \(D_G\) suffices for failure by [C412](../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring).

## A cyclic coefficient without a sign assumption

The [central test in S48](Yin_S_A0048.md#the-central-quotients) is designed to retain a negative logarithm on the original extension with an infinite cyclic kernel.
For such an extension the determinant hypothesis of [the closure comparison](#closure-equality-from-the-sign-on-one-group) is unavailable.
Test the coefficient of a nonzero power of the central generator against the kernel projection of an integral matrix.
A nonconstant trace in the character variable would give some nonzero coefficient, for which the [single divergent matrix construction](#divergence-from-a-nonconstant-cyclic-trace) applies at its stated coefficient and group scope.
When a finite-dimensional unitary representation gives a transcendental eigenvalue on each nonidentity element of a torsion-free abelian subgroup, the unreviewed [algebraic-arc argument](../drafts/Yin_D_A0133.md#statement) (using the [amenable-quotient finite-coset graph step](../drafts/Yin_D_A0132.md#returning-the-coefficients-to-the-kernel-group)) proposes a sign-free proof of rational descent.
Finite quotients alone give only roots of unity and do not supply that hypothesis on the central extensions of S48.

## A support test on just one family of ranges

The [overlapping coset calculation of C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) gives a sufficient condition for deleting the local test on a specified tuple.
In particular it suffices to cover the Fourier support of the ranges of all \(T_j\) by finitely many right cosets of virtually abelian groups.
One can instead cover all the adjoint ranges.
The subgroups may have infinite intersections of infinite index on both sides.
The proof also works with the [finite column property](../claims/Yin_C_A0763_v1.md#statement) or, in an ordered list, with a [one-way comparison of supports of expectations](../claims/Yin_C_A0763_v1.md#using-the-support-of-a-conditional-expectation-in-place-of-denominators) under the stated incidence conditions.
For rationality one must keep track of the coefficient ring produced at the end of the elimination.
There is no determinant hypothesis on the ambient group.

[R715](../audits/reviews/Yin_R_A0715_v1.md#finding) checks the lifting of solutions after the variables have lost their supports in the intersections.
This removes the need to impose those intersection restrictions on **every** solution of the reduced equations.
The unresolved issue is the existence of exact supports for the original coefficient rows.
A small error in Hilbert space norm does not preserve a homogeneous relation.
For a group acting on a tree, test whether the coefficient rows from a kernel projection admit a finite generating family on a finite subtree, with the comparison directed from each child to its parent as in [C763](../claims/Yin_C_A0763_v1.md#amenable-subgroups-and-comparison-at-an-incidence).
The [full graph argument in S2](Yin_S_A0002.md#comparing-the-incidences-on-the-original-vertex) has a different hypothesis at the two ends of an edge.
