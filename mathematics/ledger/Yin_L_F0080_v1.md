---
author: Yin
---

# What the revised Wigner questions require beyond the fixed-law theorems

<a id="scope"></a>
## Scope of the 15 December 2026 exploration

For Yin, the lead agent and three contributing agents compared the revised [planar](../tasks/Yin_T_F0012_v4.md#contract), [affine](../tasks/Yin_T_F0013_v2.md#contract) and [prescribed scalar](../tasks/Yin_T_F0014_v2.md#contract) questions.
The starting results were [almost-sure scalar Brown convergence](../claims/Yin_C_F0186_v47.md#statement) and [fixed-law determinant upper limits](../claims/Yin_C_F0385_v15.md#statement).
The new contracts ask for classifications, so failure of a candidate sufficiency statement does not exhaust them.
The four Claim decisions and their separate independent reviews give the exact scope of the results.

<a id="split"></a>
## A fixed level, planar integration and the law of an inverse

* [Parity and moments](../claims/Yin_C_F0385_v16.md#statement) settle the probability dichotomy and the entire positive moment range for roots on the fixed-law good dimensions.
  A scalar shift different from the constant term precludes a structural odd skew factor because the linearization is invertible at zero.
  This still allows rare singular realizations.
  The earlier [subsequence argument](../claims/Yin_C_F0385_v15.md#coupling) selects a subsequence of powers of two.
  Its statement alone gives no convergence on the whole dyadic sequence.
* [Stars and their continuous perturbations](../claims/Yin_C_F0392_v1.md#isolated-stars) defeat even a dimension-limsup lower bound at \(3\) for \(P=x\).
  Entrywise Lindeberg tails at every fixed positive cutoff are eventually identically zero.
  A sharper rate on those tails alone cannot repair the fixed-level theorem.
  The mechanism survives fixed axis, zero diagonal, identical strict-upper distributions at each size and absolute continuity after smoothing.
  Using the stars on odd sizes and dense sign inputs on even sizes gives odd-only failure away from \(P(0)\), with the even probability conclusion supplied by the fixed-law theorem.
  The marginals impose this parity dependence.
* These examples have the correct planar limit for \(P=x\).
  For \(Q=3-x\) the exact inverse may fail to exist eventually, and the smoothed inverse can have the correct weak law together with exploding logarithmic statistics.
  Assigning values at singular matrices cannot repair the latter since the smoothed matrices are invertible almost surely.
  For \(Q=1-x\) or \(Q=x\), the free semicircle density gives a trivial kernel and an unbounded inverse.
  These examples belong to R3 even when finite singularities motivate the R2 question.
* The [prescribed-shift example](../claims/Yin_C_F0392_v1.md#a-prescribed-shift-where-the-tail-condition-is-unnecessary) shows that a nonzero coefficient alone cannot force necessity of (L-off) for one determinant value.
  The weak limit there is a point mass.
  A converse for the plane needs separate tests.
  Even the word “active” requires care for matrix coefficients, since \(I+E_{12}x\) has determinant one and spectrum \(\{1\}\) at every finite input.

<a id="scales"></a>
## Which parts require new small singular value estimates?

For fixed laws the [row product bound](../claims/Yin_C_F0385_v16.md#moments) controls each positive moment of the determinant root for all sufficiently large sizes.
With relaxed diagonals, a positive logarithmic shift in a rank-one perturbation can survive infinitely often even with a vanishing average expected log, and summable spike counts alone do not bound the root moments.
See the [diagonal tests](../claims/Yin_C_F0392_v1.md#diagonal-spikes).
For an ordinary limit to a deterministic value, the [coupling criterion](../claims/Yin_C_F0190_v1.md#statement) equates the independent-size requirement with the requirement for every coupling.
Apply it to the distance to the target in any metrizable topology.
A particular coupling can fare better.
A nested array additionally requires consistent raw laws on overlapping corners, which many dimension-dependent examples do not have.
The [dyadic construction](../claims/Yin_C_F0392_v1.md#a-nested-array) imposes that consistency directly.

In the [Gaussian skew calculation](../claims/Yin_C_F0392_v1.md#gaussian-skew-matrices-with-a-positive-diagonal-variance) the raw diagonal standard deviation can be positive at every size but exponentially small.
On odd sizes one factor of this scale remains in the determinant, shifting the normalized log by \(N^{-1}\log\epsilon_N\).
Oscillating exponential rates produce distinct finite subsequential limits with the correct even limit.
This threshold is model-specific.

For [polynomial tests and potentials](../claims/Yin_C_F0393_v1.md#statement), the remaining input is weak convergence.
A bound on a single positive power controls all positive log powers.
Mean tests benefit from averaging the second-power tails of the inputs.
Arbitrary couplings require control of individual large entries across infinitely many sizes, and even a single high eigenvalue can destroy a power test.
The [kernel calculation](../claims/Yin_C_F0393_v1.md#kernel) isolates the only missing scalar for a weakly convergent sequence, including rational evaluations with finite logarithmic moments.

<a id="operators"></a>
## How far the operator argument may extend

The [affine realization argument](../claims/Yin_C_F0394_v1.md#proof) yields probability limits on the admissible sizes.
For matrix polynomials the [mean estimates](../claims/Yin_C_F0393_v1.md#mean) only use the weak law for bounded continuous cutoffs.
Convergence in probability suffices for those by boundedness.
Likewise the uniform moment bounds in the [kernel proof](../claims/Yin_C_F0393_v1.md#kernel) apply to matrix polynomials before a pathwise limit is known.

The next pathwise test is to use a separate root coordinate for each output of a matrix polynomial.
The auxiliary word chains remain unit triangular.
The exceptional normalizing levels become the spectrum of \(P(0)\), and a finite evaluation in size \(n\) gives a characteristic polynomial of degree \(mn\) with leading coefficient of modulus one.
The [colored-cycle test](../claims/Yin_C_F0186_v46.md#separation) at different levels would still have a monic second equation after adjusting the sign.
A transpose reverses letters and transposes the matrix coefficients.
It remains to check the trace normalization, measurable choice of constituents and [planar return](../claims/Yin_C_F0186_v47.md#area) with \(mN\) eigenvalues.

For a realization with \(Q(0)\) invertible, normalization at zero is possible outside finitely many levels.
A monic constituent occurring up to equivalence on a positive-area set of levels invalidates automatic separation across distinct levels.
Under R1 such a constituent must be invertible at every finite Hermitian tuple.
Otherwise the whole block determinant at that tuple vanishes at infinitely many levels despite leading coefficient \(\pm\det Q(X)\ne0\).
This suggests removing such constituents with the [universal full-rank theorem](../claims/Yin_C_F0186_v37.md#statement).
The missing checks are generic multiplicities, separation among moving constituents including reflected levels and compatibility with the common original sample.
For R2 and R3 the zero-tuple pivot may itself be singular.
Dropping a level-independent random constant is legitimate in a distributional Laplacian but requires separate control for convergence of potentials.

<a id="source-scope"></a>
## Scope of comparison with the literature

The [BCH24 audit](../audits/literature/BCH24/Yin_U001.md#bch24-u001) concerns a circular-law observable with independent entries.
It gives no converse for a single determinant of a Hermitian input.
Chin's two semicircle papers (Chi19, Chi22) were located as one-color comparisons.
Chi19 and the rotation argument from DF10 supply attribution at [the six examples](../claims/Yin_C_F0392_v1.md#argument), which contain direct proofs.
No result from Chi22 is required.
The focused search for a matching arbitrary-coupling power endpoint found the [earlier small-power bound](../claims/Yin_C_F0186_v4.md#small-power-tightness) and no replacement for the tail calculation above.

In the text extraction of [DF10, arXiv v2, p. 4 immediately before (2.3)](https://arxiv.org/pdf/0904.2216#page=4) the reflector vector reads \(v=x+x_1 e_1\).
Taken literally this would fail for \(x=e_2\), where reflection in the hyperplane normal to \(v\) gives \(-e_2\).
This is a possible transcription or formula issue, without a finding about the published version.
For the map to the positive first coordinate one can take \(v=x-\|x\|e_1\) when nonzero and the identity otherwise.
Only existence of the orthogonal rotation and conditional Gaussian invariance enter the local argument.
