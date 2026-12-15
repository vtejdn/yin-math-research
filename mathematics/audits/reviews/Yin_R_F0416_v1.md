---
author: Yin
---

# Common physical space and real shift for transpose defects

## Finding

At 2026-12-15T16:07 UTC a separate Codex agent independently checked the full argument of [the candidate dated 2026-12-15T16:06](../../claims/Yin_C_F0412_v1.md#decision-defects-candidate).
The reviewer had no role in developing the proof and received the candidate, the applicable rules and access to the Task and its necessary array model.
The review used no earlier findings, strategy notes, proposer discussion or defenses.
The argument establishes (3) and the accompanying exceptional-set assertions along the specified sizes.
This is an intermediate result for [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), with no conclusion about Task completion.

### Switching and the exceptional sites

The rank test counts singular values strictly above its threshold.
Truncating the singular value decomposition attains the stated error, while the kernel of any lower-rank approximation meets the span of the counted right singular vectors nontrivially.
For (2), existence on a fixed closed ball of shifts is a closed condition by compactness and continuity of the next singular value.
The union over integer radii is measurable and the two trials need no measurable choice of witnesses.

Deleting one vertex from the fixed-order greedy procedure leaves at most one discrepancy in the free sets throughout, since a differing acceptance moves the discrepancy to the partner.
Counting matched vertices with the initial deletion included gives a change of at most one edge.
Two versions of a group with common smaller endpoint thus differ by at most two via the deleted process.
Independence of the groups bounds each successive conditional expectation increment by two, so orthogonality gives variance at most \(4n\).

The matching depends only on the paired samples.
Given those samples, the shared outside choices, other colors, diagonals and coefficients, the two sets of matching bits are independent.
The original law of the first trial uses joint independence of the coefficients from the arrays.
If the conditional success probability is \(u\), the double success probability is \(\mathbb E u^2\ge(\mathbb E u)^2\), bounded away from zero.
When \(\mathbb E m\ge\alpha n\), concentration and the conditional binomial count give at least \(\alpha n/8\) differing edges except with vanishing probability.
Hence some double successes have this many differences, without conditioning the binomial estimate on success.
The disjoint row and column cut removes both shifts and keeps one orientation of each difference in a separate block.
Each contributes a singular value greater than \(c e^{-bn/2}>2e^{-bn}\) eventually, even for singular \(K_j\).
This contradicts rank at most \(2r_n=o(n)\) at the latter error.

The sum of vertex matching probabilities is \(2\mathbb E m\).
After the stated discard, each remaining edge has both endpoints free before its test with probability at least \(1/2\), independently of its own mark.
Summing acceptance probabilities therefore bounds the residual mark sum by \(2\mathbb E m\).
The real and purely imaginary defect coordinates give the required transpose signs by reflection.
Pairing each median tail with the opposite closed half-line works also at atoms, and at least half the mass has modulus at least the median's modulus.
Consequently (1) controls the squared Hilbert–Schmidt norms and the expected endpoint count is at most four times the summed residual mark probabilities over all colors.
Deleting sites disjoint from \(P\) removes no failing edge under the same test.

### Uniformity in the coefficients and shifts

One can take \(m_n=\lceil\sqrt{n(1+\mathbb E|P|)}\rceil\).
On \(|P|\le m_n\) all exceptional blocks together have range in \(\mathbb C^q\otimes\mathbb C^P\).
The remaining error, including the original approximation, is at most \(e^{-bn}+Cgn e^{-bn/2}<e^{-2bn/5}\) eventually.
Channel compression preserves that error and the enlarged rank bound \(r'_n\).

Since \(r'_n<|O|\), one small singular value suffices to bound \(|h|\) by \(1+(C+1)\sum_j\|F_j\|\) for the relaxed test.
No uniform bound on diagonal magnitudes is needed.
Both relaxed inequalities have strict slack at every actual channel tuple, giving rational approximation for each fixed realization.
In orthonormal coordinates on the parameter span, the volume of the selected tuple is the absolute determinant of its column matrix.
Replacing one column by a vector in the closure multiplies this volume by the modulus of the corresponding coefficient in the expansion in the original columns.
Continuity bounds the new volume by the same supremum, giving the factor two.
Countable tests for independence and volume and coordinate projections within tied eigenspaces give measurable choices.
The common span and its conjugates cost at most \(2(g+1)r'_n\) dimensions, including when \(r'_n=0\).
The projected tails of the chosen matrices thus give (4) simultaneously.

For fixed \(0<t\le1\), rank approximation at \(t/2\) for each summand gives
\[
 \mathbb E\nu_t(F_j)
 \le 4t^{-2}\|A_j\|_{\rm HS}^2
     +16t^{-2}\sum_i\mathbb E\min\{|W_{j,ii}|^2,1\}
 =o(n).
\]
Here \(W_{j,ii}=\zeta_{j,ii}^{(n)}/\sqrt n\), so (D-trunc) gives exactly the required control.
Taking successive cutoffs \(1/k\) once the normalized sum of expected counts stays below \(1/k\) justifies the deterministic shrinking cutoff.
Adding the right singular spaces and their conjugates leaves a nonzero conjugation-invariant complement with probability tending to one.
A normalized nonzero projection of a coordinate vector gives a real unit vector there, with \(\|F_jv\|\le\lambda_n\).
Skew symmetry gives zero quadratic form for the positive sign and the negative sign gives the real form \(2d_j\).
Thus \(|d_j|\le\lambda_n/2\to0\), including the zero choice on failure.
Testing (4) on \(v\) and then subtracting the scalar contribution costs at most \(2p e^{-bn/3}\) and \(4p e^{-bn/3}\) per channel, respectively.
Passing to the full operator costs a factor \(q\), absorbed by the exponent in (3).
The successful vector selection and the endpoint bound form one event depending only on the arrays and deterministic specifications.
The implication there covers every allowed coefficient tuple and every qualifying \(H\), even though (2) itself need only have probability bounded away from zero for the original law.

### Source scope

The declared array model supplies the independence, normalization, reflection and truncated diagonal condition used above.
The remaining steps use elementary probability and finite-dimensional linear algebra.
I found no missing substantive source dependency or attribution and made no novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0412_v1.md#statement) | Hypotheses (1) and (2), exceptional sets and deletion, diagonal measurability and simultaneous estimates (3). |
| [Finding](#finding) | [Switching](../../claims/Yin_C_F0412_v1.md#matching) | Greedy concentration, conditional double success, disjoint cut, discarded sites and median bounds. |
| [Finding](#finding) | [Common range](../../claims/Yin_C_F0412_v1.md#space) | Rank and error transfer, measurable basis and common projected estimate (4). |
| [Finding](#finding) | [Real shift](../../claims/Yin_C_F0412_v1.md#shift) | Truncation, shrinking threshold, conjugation, real vector, both operator estimates and event quantifiers. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, Hermitian reflection, diagonal scaling and (D-trunc). |
