---
author: Yin
---

# Four-point experiments for Brown convergence and the Lindeberg converse

## Finding

At 2026-12-26T03:48 UTC an isolated agent for Yin independently checked the entire statement and argument of [F0543 v1](../../claims/Yin_C_F0543_v1.md#statement), including the [summability criterion](../../claims/Yin_C_F0543_v1.md#summability).
The reviewer took no part in development and received the fixed candidate, the task scope and the necessary mathematical inputs without development discussion or prior findings.
I find the stated equivalences, constructions and probability limit valid.
This review covers each fixed polynomial or admissible realization separately.
It leaves the actual summability question for general weak convergence open.

### The two errors

With ordinary channel trace, the free Schur identity gives the constant \(h\,l(Q(s))/m\) in the target formula, where \(l\) is the normalized log determinant.
It is finite under free injectivity and absent for a polynomial.
For fixed \(j\) the trace of the increasing logarithm sum in (5) tends to
\[
  (m+h)\log C_j-2m\big(U_\mu(z)+c\big).
\]
Its integral on the disk is finite by the positive log moment and the integrable planar logarithmic singularity.
Hence convergence holds in area \(L^1\) even with kernel atoms, before multiplication by the bounded signed Laplacian.
The zero integral of that Laplacian and the factor \(2\pi\) in the Brown formula give the prefactor \(-1/(4\pi m)\) in (5).

Rational translates of the normalized bumps approximate convolutions uniformly by finite sums, and shrinking radii recover compactly supported continuous tests.
The limit has full planar mass, so this also detects escape to infinity in the projective case.
Clipping preserves each limiting integral and the geometric tail is uniform.
These facts identify vanishing weak error along any subsequence of successful sizes.
For a polynomial the exterior trace expansion follows from cyclic differentiation along the uniformly invertible path and gives harmonicity outside the operator norm.
Consequently the log of the geometric mean in (6) is the excess over the bounded test \(\min(\log^+|x|,\log R)\), which already captures the entire limiting positive log moment.
This excess is nonnegative.
The bounded centered kernel and the distributional Laplacian give both directions for local potentials, including the scalar correction for ordinary ones.
Integer disks and exponents suffice for the simultaneous finite norms, and the subsequence criterion transfers the equivalences to convergence in probability.

The displayed coefficient bounds dominate the norms term by term.
Free semicircular pairings and centered disk moments cancel the factor \(\pi\) in (5).
Polynomial constraints encode clipping, nonnegative roots, actual degrees down to zero and the event conventions, including an identically zero numerator.
The finite product weights therefore give Borel statistics and first-order real formulas.
A strict lower test on the supremum uses a witness, and a strict upper test can quantify a nonnegative upper bound below its threshold, respecting zero for the empty class.
The countable criterion in (1) retains its unbounded size quantifier.

### The reduction and the converse

The tail comparisons use the raw second moment one on each upper entry.
In normalized diagonal units \(D_2\) is the sum over colors of the average raw second moments, and \(D\le D_2/n\).
Integrating one bounded Borel test over all other current marginals gives a bounded Borel observation.
The constant, two real coordinates, squared modulus and loss are integrable, since the loss is at most the squared modulus.
Finite integration thus preserves the total test expectation at each successive replacement.
When more than four weights are positive, the corresponding columns admit a nonzero real dependence with both signs because of the constant row.
Splitting to the two endpoints preserves the mass, mean and second moment in every component and terminates on strictly shorter supports.
Independence of the choices, including the sampled diagonal constants, restores the full replaced product law upon averaging.
This proves (7) for the chosen test and preserves the losses in mean.

Each component loss is at most one.
The exponential bounds apply to averages over \(n(n-1)/2\) upper positions per color and to \(dn\) bounded diagonal terms divided by \(n\), with \(d\) fixed.
Thus on a subsequence with \(L_{j_*}\ge 2e\) the admissible choices have probability bounded away from zero even after the Markov restriction to one common integer \(B\) for \(D_2\).
A vanishing mean of the nonnegative bounded error then yields (1) for every fixed \(a\).
In reverse, choosing \(a_l\) beyond the preceding size with \(a_l\ge 2^l\) makes the selected errors summable in expectation under every coupling.
The intervening sign laws meet the fixed-law hypotheses, and the unit triangular realization has no exceptional dimensions.
This supplies one full sequence of finite experiments in the specified class, with violation on the selected subsequence.

For bounded \(D_2\), the sum of input second moments per color in normalized units is \(O(n)\).
Discarding entries larger than \(n^{3/2}\) costs \(O(n^{-2})\) in probability.
The small squared terms and retained large half-power terms after normalization have total variance \(O(1/n)\) and individual bounds \(2/n\) and \(2n^{-1/4}\), respectively.
In particular the exponential estimate for deviation by one is summable in both cases.
Indeed for independent centered summands bounded in modulus by \(M\), Taylor expansion bounds the log moment generating function of their sum by twice the total variance times \(v^2\) for \(0\le v\le1/M\).
Taking a sufficiently small fixed multiple of \(1/M\) gives the claimed bounds.
Concavity on the diagonal of \(HH^*\) for the large part and singular value addition then give the pathwise half-power bound without (L-off).
The rank comparison groups at most a fixed number of output singular values per input index, and the exterior-power bound passes their power sums to eigenvalues.
With \(k=\max(1,\deg P)\) this gives bounded \(1/(2k)\)-moments on paths and bounded expected \(2/k\)-moments.
The former controls positive log tails on paths and the latter bounds arbitrarily high moments of the positive log integral by Jensen.
Uniform integrability together with the bounded centered kernel yields every claimed finite positive moment of the local norm errors.

### Universal assertions

The simultaneous tolerance \(\delta/(2(d+1))\) raises \(\Gamma\le\delta/2\) to at most \(\delta\) outside a summable exceptional probability.
Applying (7) to the threshold indicator proves (8), hence the implication from (3) for every coupling.
If (3) fails, the same rational error threshold works on every block at tolerances \(1/l\).
Sign inputs have \(\Gamma=d/n\), so late blocks are nonempty and gaps can be filled.
Choosing experiments with failure probabilities at least half the respective suprema gives a divergent sum with \(\Gamma\to0\), and independent sizes give infinitely many failures almost surely.

For (4), a positive limiting obstruction would select a subsequence of finite experiments with vanishing \(\Gamma\) and bad probabilities bounded away from zero.
After sign filling this contradicts the array probability theorem on exact events or its Taylor version on the sphere.
The Taylor form equals the original form whenever the latter is nonzero.
For the universal almost-sure comparison, every deterministic positive noise sequence preserves the input assumptions and gives eventual exactness.
In the reverse direction one deterministic sequence per family of size laws suffices because the comparison failures have summable probabilities.
Projection to the original data on the nonzero and invertible events preserves the conclusion under each original coupling.
No estimate on the probabilities of those events, common event over all noise sequences, or inference of (3) from (4) is needed.

### Source scope

I checked the cited editions and statements of Coste, Haagerup–Schultz and Bayer–Teichmann against the local pages below.
The first two apply to the real formulas and to the bounded operator with normalized tracial state, respectively.
The third identifies the finite integration fact also justified locally by relative supporting hyperplanes and simplex approximation.
I found no missing substantive source for these uses.
I accepted the cited project results at the indicated interfaces without re-auditing their full chains or the external proofs.
This finding concerns the candidate alone and supplies no completion review of F0012.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0543_v1.md#statement) | All polynomial converses, diagonal alternatives, modes and witness quantifiers. |
| [Finding](#finding) | [Summability](../../claims/Yin_C_F0543_v1.md#summability) | Both universal criteria, rational events, noise, Taylor conclusions and (4). |
| [Finding](#finding) | [Errors](../../claims/Yin_C_F0543_v1.md#errors) | Bumps, coefficient expansion, root cases and real formulas. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0543_v1.md#argument) | Whole proof with the sections below, including normalization, atoms and both potential modes. |
| [Finding](#finding) | [Mixtures](../../claims/Yin_C_F0543_v1.md#mixture) | Sequential replacement, four-point components and concentration. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0543_v1.md#necessity) | Both directions, sign filling and all stated moment conclusions. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0543_v1.md#uniform) | Estimate (8), block construction, probability limit and noisy comparison. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Fixed operators, normalized measures and scope of convergence. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity per color, qualitative sufficiency and coupling quantifiers. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and the two tail conditions. |
| [Finding](#finding) | [Tree comparison](../../claims/Yin_C_F0538_v1.md#statement) | Prescribed size of the selfadjoint tests only. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#ordered-real-field) | October 2002 text, Theorem 2.6 and applicability to quantified formulas. |
| [Finding](#finding) | [Coste text](../../literature/pdf/Cos00--october-2002.pdf#page=29) | Printed p. 28, real parameters and projection. |
| [Finding](#finding) | [Brown formula](../literature/HS07/Yin_U002.md#hs07-u002) | Logarithmic moment, potential and distributional normalization. |
| [Finding](#finding) | [HS07 author text](../../literature/pdf/HS07--author.pdf#page=8) | Pages 7–8, (2.15) and Theorem 2.7. |
| [Finding](#finding) | [Free Schur identity](../../claims/Yin_C_F0418_v6.md#generic) | Equation (2) and finiteness of the denominator constant. |
| [Finding](#finding) | [Finite integration](../../claims/Yin_C_A0835_v1.md#exact-integrals-and-a-missing-kernel) | Finite convex representation for integrable observations only. |
| [Finding](#finding) | [BT06 author text](../../literature/pdf/BT06--author.pdf#page=3) | Corollary 2 and Remark 2, constant coordinate and finite first moments. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuity into disk norms, scalar correction and moment transfer. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Sign and zero diagonal laws in the fixed-law theorem. |
| [Finding](#finding) | [Matrix theorem](../../claims/Yin_C_F0394_v3.md#statement) | Almost-sure weak and ordinary convergence under each coupling. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0394_v1.md#planar) | Matrix word chains with unit triangular denominator. |
| [Finding](#finding) | [Path estimate](../../claims/Yin_C_F0393_v1.md#paths) | Adaptation to bounded half-power with no vanishing large-entry mean. |
| [Finding](#finding) | [Power comparison](../../claims/Yin_C_F0393_v1.md#proof) | Rank grouping and eigenvalue powers via exterior products. |
| [Finding](#finding) | [Array theorem](../../claims/Yin_C_F0418_v6.md#statement) | Weak convergence in probability on exact events and for Taylor roots. |
| [Finding](#finding) | [Noise and limits](../../claims/Yin_C_F0418_v6.md#limits) | Normalized perturbation and fixed-size projective limit. |
| [Finding](#finding) | [Projective setting](../../claims/Yin_C_F0510_v1.md#statement) | Degree, event conventions and weak Taylor scope only. |
| [Finding](#finding) | [Noise comparison](../../claims/Yin_C_F0510_v1.md#noise) | Deterministic summable approximation, eventual exactness and event transfer. |
