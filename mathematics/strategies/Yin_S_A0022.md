---
author: Yin
---

# Central-extension cocycle permanence over sofic quotients and the hyperlinear or linear-sofic boundary

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Determine whether Lück's determinant bound $D(G)$ holds or fails on explicit hyperlinear nonsofic central extensions with finite or locally finite abelian center over residually finite or sofic quotients—in particular C467 and Burton–Juschenko's $S$-arithmetic and rational Jacobi quotients (BJ26)—and locate $D(G)$ along the hyperlinear, linearly sofic, and weakly sofic hierarchy. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Test all-power $p$-adic evaluation faithfulness and rational or division-closure determinant certification versus counterexample separation on the C467 finite-cover HNN double and BJ26 odd-prime central-extension families. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Pair with Yin_S_A0041 on finite-cover and congruence-kernel height constructions (D101 and D111) for the C751 single-projection-graph criterion on the dyadic hyperlinear nonsofic group C467 and BJ26 odd-prime central extensions (C685), with coloring-transfer child Yin_S_A0043 paused. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0018](Yin_S_A0018.md#route) | Separated from S_A0018 so that central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including BJ26 and Deligne central extensions) and intermediate linear or weak soficity interpolation are managed independently of positive-characteristic modular-defect base groups. |

## Current question and mechanism

Under the bidirectional contract of [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) and the intrinsic characterization contract of [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract), this strategy decides whether Lück's integral determinant bound \(D(G)\) holds or fails on explicit hyperlinear nonsofic central extensions by finite or locally finite abelian kernels over residually finite or sofic quotients.
The primary benchmark is the explicit hyperlinear nonsofic group \(P=\Gamma\rtimes F_2\) of [C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension), which is simultaneously a central extension by a locally finite dyadic group over a residually finite quotient and a split extension of a locally embeddable Kazhdan group \(\Gamma\) (where \(D(\Gamma)\) holds) by \(F_2\), alongside Burton and Juschenko's \(S\)-arithmetic \((1,3,3,1)\)-block and rational Jacobi quotients ([BJ26-U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001)).
A negative determinant witness \(\mathcal P_P(A)<0\) would immediately refute `hyperlinear => D(G)` in [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) (and separate all-power \(2\)-adic evaluation faithfulness from \(D(P)\) in [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract)), whereas establishing \(D(P)\) would prove real-logarithmic permanence across explicit hyperlinear central extensions beyond effective coloring families.

## Verified inputs and current obstructions

The group \(P\) in [C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) combines the dyadic algebra of [Bur26](../literature/pdf/Bur26.pdf#page=2) with the nonsoficity action criterion of [BJ26-U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001), complementing the \((1,3,3,1)\)-block quotients over \(\mathbb Z[1/\ell]\) for odd primes \(\ell\) and rational Jacobi groups of symplectic rank at least five (while finite central extensions of \(\operatorname{SL}_n(\mathbb Z)\) for \(n\ge 2\) remain residually finite by [CF26, Proposition 4.1](../audits/literature/CF26/Yin_U001.md#which-twists-and-which-covers)).
Full averages over conjugate monomial models cannot converge to the regular trace of a nonsofic group ([C467](../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace)), and selected character subfamilies can match the trace while exhibiting model logarithms tending to \(-\infty\) without producing a limiting violation on \(P\).
By [C470](../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection), testing \(D(P)\) reduces in every matrix size to the single negative central summand \(p=(1-j)/2\) for the dyadic involution \(j\), where the [finite-cover obstruction](../claims/Yin_C_A0470_v1.md#selection-on-finite-covers) rules out naive translation selection of whole coefficients.
The [finite-ball compression formula in C481](../claims/Yin_C_A0481_v1.md#decision-reviewed-finite-ball-test) further reduces the sign test on \(P\) to comparing two edge regularizations against three copies of the vertex regularization over the Kazhdan subgroup \(\Gamma\), retaining the limiting pencil nullity term because finite compressions can stay injective when the limit is singular.

## Scope after the determinant converse

Although [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) completed [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) negatively by an existential finite-presentation radical separation, that argument did not decide \(D(G)\) on explicit hyperlinear central extensions, which became a core target of [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract).
From the homomorphism side ([Yin_S_A0033](Yin_S_A0033.md#current-question-or-precise-target)), [C643](../claims/Yin_C_A0643_v1.md#decision-reviewed-central-lift) proves that every map from a source group \(H\) with \(H^2(H;\mathbb Q)=0\) into a central quotient of a \(D\)-positive group already factors through a \(D\)-positive group, and [C644](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines) restricts common-line incidence maps into rational covers and \(P\) (with unreviewed hypercentral-quotient and central-character-average extensions explored in [D098](../drafts/Yin_D_A0098.md#a-finitely-presented-example)).

Meanwhile, the coloring-transfer substrategy [Yin_S_A0043](Yin_S_A0043.md#route) is paused under this route (with no subroutes): [C696](../claims/Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family), [C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family), and [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks) constructed finitely presented hyperlinear (and two-generator torsion-free hyperlinear) nonsofic groups satisfying \(D^\infty\) and all-power integral complex ranks with an undetected central element, while [C708](../claims/Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) and [C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions) ([R670](../audits/reviews/Yin_R_A0670_v1.md#finding)) proved that maps into those coloring families cannot detect the distinguished central involution of \(P\) even up to vanishing column errors.
Deciding \(D(P)\) therefore requires intrinsic height comparisons on the normal subgroup \(\Gamma\) rather than homomorphic transfer into the coloring groups of [Yin_S_A0043](Yin_S_A0043.md#route).

## Heights on the normal subgroup

Coordinated with [Yin_S_A0041](Yin_S_A0041.md#current-question), [C677](../claims/Yin_C_A0677_v1.md#the-comparison-on-the-tree) reformulates the edge-minus-vertex subtraction of [C481](../claims/Yin_C_A0481_v1.md#statement) on the Bass–Serre tree via conditional subspace-height increments at a single site while retaining full-operator kernel dimensions across the entire free-quotient kernel \(\Gamma\) (including its dyadic central torsion).
In [C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) ([R630](../audits/reviews/Yin_R_A0630_v1.md#finding)), any rank or height functional on subspaces over the rational \(*\)-regular closure \(R_{\mathbb Q}(\Gamma)\subseteq L^0(\mathcal N(\Gamma))\) that is simultaneously invariant under both \(F_2\)-automorphisms passes directly to the free extension \(P\) and its negative central summand without requiring linear-representation models.

## What can be made invariant at the prime two

On 15 December 2026, [C681](../claims/Yin_C_A0681_v1.md#decision-reviewed-dyadic-evaluation) ([R632](../audits/reviews/Yin_R_A0632_v1.md#finding)) constructed a simultaneously \(F_2\)-invariant family of modular ranks on \(\Gamma\) using weighted sums of log-image sizes across central double covers, proving \(2\)-adic evaluation faithfulness \(\mathrm{EF}_2(P^r)\) and characteristic-two stable finiteness on every finite direct power \(P^r\) (\(r\ge 1\)).
Next, [C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers) ([R636](../audits/reviews/Yin_R_A0636_v1.md#finding)) generalized this weighted finite-cover monotonicity to arbitrary primes \(p\) whenever the actions agree modulo a finite central \(p\)-group cover, yielding single-prime evaluation faithfulness \(\mathrm{EF}_\ell\) on odd-prime central-extension families such as the `BJ26` \((1,3,3,1)\)-block quotients.
However, single-prime modular ranks control only \(p\)-adic rank losses and assign no real logarithmic sign to integral matrices whose mod-\(p\) reductions retain full rank ([C681](../claims/Yin_C_A0681_v1.md#one-choice-for-all-levels)).
Three unreviewed working drafts probe candidate real-valued height observables on the negative central summand: [D101](../drafts/Yin_D_A0101.md#a-bounded-comparison-at-each-edge) (discrete binary Shannon entropies and rational-subspace heights with radius-independent edge differences, including a cyclic-extension draft for \(\Gamma\rtimes\mathbb Z\)), [D111](../drafts/Yin_D_A0111.md#a-determinant-criterion-using-just-congruence-kernels) (lattice-Gaussian congruence-kernel masses, monotone on double covers at modulus \(2\) but losing single-step monotonicity [at modulus \(4\)](../drafts/Yin_D_A0111.md#what-changes-at-the-next-modulus)), and [D109](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers) (LEF tensor-twist semigroup means and central-cover oscillation criteria).

## A test on a single graph over the dyadic kernel

Writing \(\Delta\) for the dilation and \(Y\) for the shear generator of \(F_2\) in \(P=\Gamma\rtimes F_2\), the projection-graph theorem [C751 (3a)](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) ([R702](../audits/reviews/Yin_R_A0702_v1.md#finding)) proves that \(D(P)\) fails if and only if some single orthogonal-projection graph \(X\) over \(R_{\mathbb Q}(\Gamma)\) satisfies the uniform gap:
\[
   \sup_{h:\,\Delta h=h}\bigl(h(YX)-h(X)\bigr)<0.
\]
Here the supremum ranges over the compact convex set of all \(\Delta\)-invariant heights \(h\) on \(\Gamma\).
Furthermore, the [three-action reduction in C751](../claims/Yin_C_A0751_v1.md#three-actions-with-simultaneous-finite-models-for-every-pair) isolates two three-generator hyperlinear nonsofic subgroups of \(P\) in which every pair of designated generators with \(\Gamma\) is sofic: deciding \(D\) on one subgroup is equivalent to deciding \(D(P)\), while on the second it suffices to test a single shear against heights invariant under two linear actions, sharpening the boundary beyond finite-precision congruence data ([Yin_S_A0041](Yin_S_A0041.md#positive-height-outside-the-finite-precision-terms)).

## Next discriminating steps and decision conditions

1. **Two-coordinate projection-graph test against \(\Delta\)-invariant heights ([C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs), [Yin_S_A0041](Yin_S_A0041.md#route)).**
   Evaluate \(h(YX)-h(X)\) on rational-closure projection graphs \(X\) coupling both dilation coordinates of \(\Gamma\) in \(P=\Gamma\rtimes F_2\) and its three-generator subgroup, testing whether a genuine real-archimedean height ([D101](../drafts/Yin_D_A0101.md#a-bounded-comparison-at-each-edge)) or multi-level congruence-kernel sum ([D111](../drafts/Yin_D_A0111.md#a-determinant-criterion-using-just-congruence-kernels)) forces \(\sup_{\Delta h=h}(h(YX)-h(X))\ge 0\) or exhibits a uniform negative gap across all \(\Delta\)-invariant heights.
2. **Odd-prime archimedean height comparison on `BJ26` central extensions ([C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers)).**
   Compare integral row-space heights across intermediate finite \(p\)-covers on Burton–Juschenko \((1,3,3,1)\)-block quotients ([BJ26-U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001)) on matrices invertible modulo \(\ell\), summing intermediate cover losses before passing to the limit to test whether `BJ26` extensions separate \(\mathrm{EF}_\ell^\infty\) from \(D(G)\) under `A0008 v2` and `A0007 v4`.
3. **Decision gates.**
   A verified strict inequality \(\sup_{\Delta h=h}(h(YX)-h(X))<0\) in [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) resolves `A0007 v4` (`hyperlinear => D(G)`) negatively (and separates finite negative values from `A0006 v2` divergence), whereas constructing one simultaneously \((\Delta,Y)\)-invariant archimedean height on \(\Gamma\) proves \(D(P)\) via [C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension).
