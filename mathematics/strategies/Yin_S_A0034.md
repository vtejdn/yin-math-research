---
author: Yin
---

# Random-matrix microstate anti-concentration, CM-field S-unitary bounds, and variational free-product permanence

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Derive omitted-zero determinant lower bounds and complexity bounds on hyperlinear and linearly sofic groups via positive-probability random-matrix microstate anti-concentration, CM-field S-unitary microstate bounds (C636), and signed-Schur positive-matrix variational capacity permanence across free products and finite-subgroup amalgams (C_F0126 and BMS17). |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Determine which hyperlinearity-preserving group operations (amalgams and HNN extensions over finite subgroups) preserve Lück's integral determinant bound \(D(G)\), and isolate the exact singular-value tail and algebraic-denominator conditions separating \(D(G)\) from complexity-controlled negativity on hyperlinear groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Verify the D99 minor-counting and vanishing-proportion Galois threshold a(c)^2 for simultaneous word-trace models, focus remaining arithmetic analysis on single-distribution models without simultaneous Galois control, and coordinate free-product permanence in S42. |

## Current question and mechanism

A unitary model has to control the negative part of the logarithm.
Convergence of moments alone leaves that term uncontrolled.
The [positive probability test and fixed-field estimate in C636](../claims/Yin_C_A0636_v1.md#statement) use two possible inputs, a direct estimate on the finite matrices or a bound on algebraic denominators.
For singular inputs, [C641 (a)](../claims/Yin_C_A0641_v1.md#singular-limits) points out that the omitted-zero logarithm itself is upper semicontinuous and bounded above on the common compact interval.
A lower bound on the model logarithms also forces convergence of their zero masses.
Thus the earlier proposal to use closure under auxiliary free products just to handle a singular input can be put aside.

For a marked group with integral word matrix \(B\) put \(r=\operatorname{rk}_G B(G)\) and let \(L(B)\) be the largest word length in its support.
Use a totally real or CM field in each dimension and a fixed denominator \(q\) on the generators.
The [conjugate trace tests of C641](../claims/Yin_C_A0641_v1.md#denominators-and-traces) distinguish two requirements on the embeddings.

* If a fraction at least \(c>0\) gives the regular trace on average, the bound is
  \[
       \mathcal P_G(B(G))\ge
          -r\big(c^{-1}L(B)\log q+(c^{-1}-1)\log^+\|B\|_{\ell^1}\big).
  \]
  The fixed-field case uses \(c=1/[K^+:\mathbb Q]\).
* If only the relators are controlled at a positive fraction of embeddings for each relator, the rank errors at the given embedding must be negligible.
  Under this condition estimate (d) controls the conjugate traces by the stable word length.
  In particular it applies when the kernel of a sofic quotient consists of elements with zero stable word length.
  The example on \(\mathbb Z\) at denominator two shows why averaging all embeddings can still give a different character.

## Inputs and obstruction

The [complex lamplighter example](../claims/Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) illustrates why a perturbation controlling only a shrinking neighborhood of zero can miss arbitrarily much of the negative logarithm.
It does not settle the integral question.
The [single-prime construction of C642](../claims/Yin_C_A0642_v1.md#two-torsion-free-groups) tests the other direction.
For its specified prime \(p\), a fixed denominator prime to \(p\) forces a positive fraction of rank error on at least one relator of the finite presentation.
Compare the independent restrictions on relator values in [S33](Yin_S_A0033.md#inputs-and-obstruction).
The independent reviews of [C641](../audits/reviews/Yin_R_A0592_v1.md#finding) and [C642](../audits/reviews/Yin_R_A0593_v1.md#finding) on 15 December 2026 check the arithmetic estimates including the need for the rank condition in the varying-degree case.

## Next step and decision conditions

1. Test whether one can use the arithmetic estimate with a vanishing fraction of good embeddings by controlling the logarithms on the other embeddings.
   Keep the growth in field degree, word length and denominator explicit.
   A bound depending on word length does not control arbitrary bounded coefficient norms in one group.
2. Keep the question of \(D\) under free products and amalgamation over finite groups separate.
   [C515](../claims/Yin_C_A0515_v1.md#statement) and [C516](../claims/Yin_C_A0516_v1.md#statement) supply determinant-class tests under their hypotheses.
   The initial test for nonnegativity was a variational determinant inequality for two free summands over the finite dimensional base using [C_F0126](../claims/Yin_C_F0126_v1.md#statement) and [BMS17](../audits/literature/BMS17/Yin_U001.md#finite-dimensional-base-atom-criterion).
   This called for a proof beyond the semicircular case.
   A negative value from two hyperlinear factors under a hyperlinearity-preserving operation would already suffice for A0007 by [CF26](../audits/literature/CF26/Yin_U001.md#cf26-u001).

## Finite images and Galois averages

The [two-metric comparison of C658](../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) and [R609](../audits/reviews/Yin_R_A0609_v1.md#finding) extend the monomial characterization of C467 to arbitrary finite unitary images.
A positive proportion of the embeddings suffices, even if the subset varies with the model.
Indeed the integral norm of one minus a nontrivial root of unity controls the proportion of nonidentity eigenvalues for any such selection.
The rank distance on a finite linear group can then be compared uniformly with a permutation action.
This excludes recovery of the regular trace on a nonsofic group by such averaging.
It leaves the case of a proportion tending to zero, and it does not prescribe a concentration estimate for a single chosen embedding.
The unreviewed [minor-counting and conjugate-clustering draft](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices) derives the candidate sharp vanishing-proportion threshold \(a(c)^2=(c/(1+\log(1+\log(1/c))))^2\) separating soficity from finite-unitary-model hyperlinearity, extends vanishing-proportion rank control to [infinite-image matrices over arbitrary number fields](../drafts/Yin_D_A0099.md#small-selections-over-arbitrary-number-fields) without unitarity or CM hypotheses, and treats [bounded-degree totally real or CM Galois-bounded microstates](../drafts/Yin_D_A0099.md#relation-to-galois-bounded-microstates).
Verify this threshold and focus any further arithmetic lower-bound work on single-embedding distributions lacking simultaneous conjugate control.

## The remaining free product question

The variational calculation in item 2 led on 15 December 2026 to [C691](../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula).
For group matrices the [exact criterion in C693](../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products) reduces ordinary free products to adjoining a single free generator to each factor.
The [new branch S42](Yin_S_A0042.md#question-and-criterion) takes responsibility for this implication, the entropy test on one group and the case of an amalgam not covered by [C695](../claims/Yin_C_A0695_v1.md#statement).
These are alternatives to a lower bound obtained directly from the unitary models.
This route retains the latter question, in particular when only a vanishing fraction of embeddings realizes the regular trace.
