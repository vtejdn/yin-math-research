---
author: Yin
---

# Random-matrix microstate anti-concentration, CM-field S-unitary bounds, and variational free-product permanence

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Derive omitted-zero determinant lower bounds and complexity bounds on hyperlinear and linearly sofic groups via positive-probability random-matrix microstate anti-concentration and CM-field or Galois-average S-unitary microstate bounds (C636, C641, C658), delegating variational free-product and amalgam permanence to child route Yin_S_A0042. |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Isolate the singular-value tail, algebraic-denominator, and Galois-conjugate proportion conditions separating Lück's integral determinant bound $D(G)$ from complexity-controlled negativity on hyperlinear unitary models, while child route Yin_S_A0042 treats group-operation permanence. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Verify the D099 minor-counting and vanishing-proportion Galois threshold $a(c)^2$ for simultaneous word-trace models, focus remaining arithmetic analysis on single-distribution models without simultaneous Galois control, and coordinate free-product and amalgam permanence through child route Yin_S_A0042. |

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

## Finite images and Galois averages

The [two-metric comparison of C658](../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) and [R609](../audits/reviews/Yin_R_A0609_v1.md#finding) extend the monomial characterization of [C467](../claims/Yin_C_A0467_v1.md#statement) to arbitrary finite unitary images.
A positive proportion of the embeddings suffices, even if the subset varies with the model.
Indeed the integral norm of one minus a nontrivial root of unity controls the proportion of nonidentity eigenvalues for any such selection.
The rank distance on a finite linear group can then be compared uniformly with a permutation action.
This excludes recovery of the regular trace on a nonsofic group by such averaging.
It leaves the case of a proportion tending to zero, and it does not prescribe a concentration estimate for a single chosen embedding.
The working [minor-counting and conjugate-clustering draft](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices) derives the candidate sharp vanishing-proportion threshold \(a(c)^2=(c/(1+\log(1+\log(1/c))))^2\) separating soficity from finite-unitary-model hyperlinearity, extends vanishing-proportion rank control to [infinite-image matrices over arbitrary number fields](../drafts/Yin_D_A0099.md#small-selections-over-arbitrary-number-fields) without unitarity or CM hypotheses, and treats [bounded-degree totally real or CM Galois-bounded microstates](../drafts/Yin_D_A0099.md#relation-to-galois-bounded-microstates).

## Free-product and amalgam permanence delegated to child route

Determinant-class permanence tests under [C515](../claims/Yin_C_A0515_v1.md#statement) and [C516](../claims/Yin_C_A0516_v1.md#statement) and variational capacity comparisons motivated by [C_F0126](../claims/Yin_C_F0126_v1.md#statement) and [BMS17](../audits/literature/BMS17/Yin_U001.md#finite-dimensional-base-atom-criterion) led on 15 December 2026 to the free-sum formula of [C691](../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) and the free-generator reduction of [C693](../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products).
A negative value produced from two hyperlinear factors under a hyperlinearity-preserving operation would already suffice for A0007 by [CF26](../audits/literature/CF26/Yin_U001.md#cf26-u001).
Child route [S42](Yin_S_A0042.md#question-and-criterion) now owns free-generator and finite-amalgam permanence of \(D(G)\) beyond [C695](../claims/Yin_C_A0695_v1.md#statement), while this parent route retains direct lower bounds and obstructions on the unitary microstate models themselves.

## Next step and decision conditions

1. **Review and close the vanishing-proportion Galois threshold.**
   Audit the minor-counting and conjugate-clustering threshold \(a(c)^2\) in [D099](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices) across finite-unitary and unbounded-degree number-field models, keeping explicit dependencies on field degree, word length, and denominator (since a word-length-dependent estimate does not by itself control arbitrary \(\ell^1\)-bounded elements on one group).
2. **Single-embedding microstate distributions without conjugate averaging.**
   Focus remaining arithmetic and random-matrix anti-concentration work on single-embedding unitary models lacking simultaneous Galois-conjugate trace control, coordinating group-operation permanence tests with child route [S42](Yin_S_A0042.md#route).
