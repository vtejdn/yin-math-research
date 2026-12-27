---
author: Yin
---

# Independent review of low rank after a scalar shift

## Finding

At 2026-12-27T05:59 UTC an isolated Codex reviewer for Yin checked the complete statement and argument of [Yin_C_F0697_v1](../../claims/Yin_C_F0697_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0697_v1.md#decision-shifted-rank-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions without prior findings or proposer discussion.
I accept the equivalence, the exceptional range conclusions, the two products of changes and the compression identity at the stated scope.
No proof gap remains for this Claim.
The assertions apply separately to each deterministic sequence of gauges and each deterministic subsequence.
They give no invariance of the minimum rank under a change of gauge and no convergence theorem for general singular evaluations.

### The deterministic scalar

On the good event, distinct median eigenvalues force the difference of the two matrices to have rank at least \(3n/4\), since the difference of their scalar parts has full rank.
The induced separation of at least \(3n/8\) independent upper rows includes diagonal changes and is unaffected by deterministic phases.
One can measure distance to \(G\cap\{u(W)\le a\}\) and \(G\cap\{u(W)\ge a\}\) in the full input space even for arbitrary entry laws.
A test of distance at most \(k\) quantifies an auxiliary Hermitian input agreeing off one of finitely many sets of at most \(k\) groups.
Ordered unitary diagonalization and vanishing minors express the remaining tests by real polynomial conditions.

The conditional variance bound under tilt gives a log moment bound \(\lambda^2/8\) per row for the centered distance.
Since each event has probability at least \(1/3\), the lower tail gives \(\mathbb E D\le\sqrt{n\log(3)/2}\).
The upper tail therefore rules out either strict disagreement with the deterministic median on the good event except with exponentially small probability.
Only convergence in probability is needed for the complement of the good event.
For positive sign, spectral pairing forces the eigenvalue of multiplicity at least \(7n/8\) to be zero.

For the truncated matrix \(X'\), put \(k=\operatorname{rank}(X'-aI_n)\).
The diagonal assumption bounds the expected fraction removed and the expected normalized squared norm of the retained diagonal by quantities tending to zero.
Thus \(k/n\to0\) in probability, the normalized trace tends to zero, and the off-diagonal second moments give tightness of \(\|X'\|_{\rm HS}/\sqrt n\).
In particular
\[
 \left|n^{-1}\operatorname{Tr}X'-(1-k/n)a\right|
 \le \sqrt{k/n}\,\|X'\|_{\rm HS}/\sqrt n .
\]
This forces \(a\to0\) without any initial bound on \(a\).
For negative sign \(t=-a/2\) gives the required subtraction.
The normalized rank at this fixed scalar is bounded by one and tends to zero in probability, hence also in mean.
Changing an upper row changes the rank by at most two, giving a tail of at most \(\exp(-u^2/(2n))\) above the mean at deviation \(u\).
Summability at fixed positive fractions and the finite number of letters give the asserted almost sure conclusion in every coupling.

### Exact equality of entries

The scalar tuple with drift zero and noise coefficient one is a noisy constant type allowed by the finite estimate.
In the [channel definition](../../claims/Yin_C_F0674_v1.md#statement) one has \(G=S\) and zero drift comparison for either signing.
Shifting only the real diagonal preserves the independence used in that estimate.
I checked the second implication of (5) in this specialization.
The matching test uses two independent copies including loops and leaves fair bits on disjoint positions of a square.
With the scalar coefficient fixed, the maximizing minor of order \(k\) and at most \(2k\) pivot bits determine the remaining matching bits, since the residual bound is a tenth of the separation threshold.
Thus the count for \(k\le\beta n\) is exponentially smaller than the number of assignments for sufficiently small \(\beta\).
The alternative with small deletion cost at \(s/(2K_0n)\) uses the reverse inequality of (6) with norm allowance \(s/2\).
Neither argument has a lower restriction on the positive threshold \(s\).

At each fixed size both the minimum over finitely many site sets and the deterministic singular count tend to the claimed zero-threshold quantities.
The thresholds can therefore be chosen before sampling, however small, and a positive lower bound on their sum along a subsequence contradicts the rank conclusion.
The opposite closed half-line has probability at least one half for every choice of median.
This gives the factor two even with atoms or nonunique medians.
Taking the union of minimizing sets only decreases the remaining failure sums.
Conversely, an exponential moment bounds the probability of at least \(\delta n\) failures by \(\exp(-\delta n+o(n))\).
Deleting \(T_*\) costs at most \(2|T_*|\) in rank and the remaining difference has range on the exceptional endpoints, including diagonal failures.
The same reasoning allows arbitrary changes of laws incident to a deterministic sublinear set under the input assumptions.

Large norms are consistent even with the off-diagonal assumptions.
For example, on off-diagonal edges meeting \(\lceil n^{3/4}\rceil\) prescribed sites one can take a symmetric sign times \(n^{1/4}\) with probability \(n^{-3/2}\) and zero otherwise, in the imaginary direction for positive sign and the real direction for negative sign.
Each such entry has second absolute moment \(1/n\), the affected fraction of pairs vanishes and the expected number of spikes grows at order \(n^{1/4}\).
Independence gives summably small probability of no spike.
Elsewhere one can use the exact signed laws.
In the cited Jordan example the two negative signs give zero shifted defects for shifts \(e^{-\kappa n}\) and zero respectively, while the alternating denominator is singular at odd orders.

### What can be fixed before the marks

The deterministic median ranges and their conjugates have total dimension \(o(n)\).
The endpoint count admits a deterministic sublinear bound with summable exceptions by taking fixed tolerances successively.
For the first ordinary test only endpoints in the reserved interval are needed, all detectable on the incident edges and diagonals.
This meets the enlarged output and summable preparation hypotheses.
Both orientations of the omitted columns are known after exposing edges meeting the chosen omission.
For the prescribed independent lists of sublinear total width the translation space still has dimension \(o(n)\).
At a fixed support bound \(h\ge1\) a fixed threshold \(0<\gamma\le 1/(2\sqrt h)\) removes only \(o(n)\) sites by trace and bounds the projection on any remaining support by \(\sqrt h\gamma\).

The pair construction is used for one color with coefficient one.
Its independent records can be recovered over the original entries by conditioning the finite-dimensional record law on each entry, preserving the within-size joint law.
Count all eligible failures of either candidate off the deterministic \(T_*\) before any adaptive restriction.
For each such pair the conditional chance of actual failure is at least \(\min(p_n,1-p_n)\).
This gives the claimed \(o(n^2/b_n)\) mean, and independence of these global tests gives summable tails for any fixed positive fraction of \(n^2\).
No independence assertion about a count restricted by the random omission is needed.
On retained pairs equality of the two transformed defects implies \(\sigma_j\bar d_{il}=d_{il}\) in the chosen coordinates, preserving both modulus bounds.

Given the initial records the omission is fixed.
After revealing its incident records, the remaining candidates determine all deletions without reading the retained marks.
Resolving the deleted marks fixes the full endpoint set because both states pass at every retained position.
Thus the available sites and both cuts are determined before their marks.
Fixing the other marks leaves the two disjoint products with their original probability \(b_n/n\) at this size.
This uses no conditioning on inverse values, realized degree tests or data at other sizes.

Each leaf interval retains \(n/4-o(n)\) sites.
On a set of at least \(n/100\) bad centers the uniform original lower bound would give at least \((1/10-o(1))n\) eligible edges per center on average, contradicting a drop below \(n/20\) after only \(o(n^2)\) deletions.
For the remaining centers the conditional binomial means are in \([b_n/20,b_n]\), so the probability of a degree outside the prescribed interval is \(O(1/b_n)\) per center.
The lost fraction tends to zero in probability, leaving at least \(n/5\) centers on each cut with probability tending to one.
The upper incidence test passes by deletion on the full sample.
Finally a real orthonormal basis of the conjugation-invariant complement annihilates the exceptional axes and median ranges on compression, giving \(B^*F_jB=0\) and the displayed transpose identity.

### Sources and limits

The [recorded Coste theorem](../literature/Cos00/readme.md#ordered-real-field), Theorem 2.6 on printed page 28 of the October 2002 text, allows the real parameters in the distance tests and yields Borel sets.
I accept that stated theorem via the existing source check without re-auditing its proof.
I found no missing substantive source for the reviewed argument.
The review checks the fixed inputs in their uses below, including the finite bound and the exposure construction.
It does not re-audit the full underlying ordinary estimates or the later inverse comparisons in the cited works.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0697_v1.md#statement) | All three conditions, examples, range and marked changes for each fixed choice of signs and gauges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0697_v1.md#argument) | Whole proof through the common real compression. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_F0697_v1.md#shift) | Deterministic choice, vanishing scalar and rank in every coupling. |
| [Finding](#finding) | [Entry tests](../../claims/Yin_C_F0697_v1.md#median) | Both implications for equality, endpoint bounds and ranges. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0697_v1.md#cuts) | Adaptive exposure, two independent products, counts, signs and compression. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and both truncation conditions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Jordan example](../../claims/Yin_C_F0689_v1.md#realization) | Shifted alternating letter and singularity at odd sizes. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Quantifier elimination with numerical parameters. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_F0676_v1.md#finite) | Second implication of (5) for a single noisy scalar with arbitrary positive deterministic thresholds. |
| [Finding](#finding) | [Output spaces](../../claims/Yin_C_F0419_v1.md#statement) | Allowed independent subspaces and incident endpoint information. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0545_v1.md#sites) | Summable schedules and selection using the initial interval. |
| [Finding](#finding) | [Candidate representation](../../claims/Yin_C_F0441_v1.md#statement) | One color, candidate sizes, common mark law, lower cuts and upper incidence. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0633_v1.md#primary) | Disjoint quarter intervals, exposure and retained degree counts only. |
