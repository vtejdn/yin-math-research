---
author: Yin
---

# Independent review of the law criterion for a signed pair defect

<a id="finding"></a>
## Finding on the complete criterion

Reviewed on 2026-12-26T22:15 UTC for Yin by an isolated agent who took no part in developing the argument.
I received [the candidate](../../claims/Yin_C_F0676_v1.md#decision-laws-candidate) of 2026-12-26T22:00, its stated inputs and the scope of the review.
I examined the whole statement and proof, including both estimates in (5), the quantifiers over couplings and levels, the sufficient conditions and the example.
I used the linked definitions and source facts at the scopes below, without proposer discussion or prior review findings.

**Verdict.** The argument establishes the criterion and its stated consequences.
I found no unresolved mathematical dependency or required repair.
The gauges, signs and entry laws are fixed for the pair on a chart.
The estimates are simultaneous over levels for each deterministic scale, which may depend on size.
This review makes no claim of Brown measure convergence for the remaining singular evaluations in Axis B.

### Median approximation and the deletion cost

Count unordered positions once per color.
For either open tail beyond distance \(t\) from a median, the opposite closed half-line has probability at least \(1/2\) under the independent copy.
This proves the claimed comparison even with atoms or a nonunique median.
For a minimizing deletion \(E\), the exponential Markov inequality bounds the probability of more than \(4nm_n(t)+rn\) remaining exceptions by
\[
  \exp\big((2-4\log 2)nm_n(t)-rn\log 2\big).
\]
The deleted block rows and columns cost at most \(2p|E|\) in rank and each additional position with its reflection costs at most \(2p\).
Each remaining scalar error matrix has Hilbert–Schmidt norm at most \(nt\).
The rank and norm inequalities hold in both directions for every common choice of \(G,S\), so the two minima in (6) may use different optimizers.
Taking \(s=t\) and \(K\ge 1+K_0\) gives the upper estimate with \(2pr\le\epsilon\).

### The matching and the unrestricted coefficients

Write \(H\) for binary entropy with natural logarithms.
When \(m_n(t)\ge\eta\), choose small \(\gamma>0\) with \(H(2\gamma)<\eta-2\gamma\).
For each deletion of at most \(2\gamma n\) vertices, independence bounds the probability of no surviving success by \(e^{-(\eta-2\gamma)n}\).
The union bound excludes all such covers with exponentially high probability.
The endpoints of a maximal matching cover every success, also for loops and multiple colors.
Passing to one color and one kind keeps at least \(\gamma'n\) edges for a fixed \(\gamma'>0\).

Selection from the copies alone leaves independent fair bits on this matching.
Before conditioning, selecting each position from its two copies by its own bit recovers the original joint law.
On the chosen square each hidden bit occurs in just one diagonal position, since ordinary edges have disjoint row and column lists and loops are single positions.
Normalizing \(x_{j_*}=1\) preserves the separation \(>t\) between its two values for every choice of the other coefficients.

Put \(u=(n+1)s=t/10\).
Maximality of the weighted minor \(P\) of order \(k>0\) gives \(\|P^{-1}\|\le k/u\) by the cofactor formula.
Thus \(s_k(P)\ge u/k>s\), and compression gives the asserted bound on \(k\) under failure.
Outside the pivot rows and columns, adjoining the matched row and column bounds the absolute Schur residual by \(u\).
Since the alternatives differ by more than \(10u\), the actual value is uniquely nearer the prediction.
The empty minor gives prediction zero.
Once the at most \(2k\) incident bits are fixed, comparing the squared moduli of two bordered determinants uses a real polynomial of degree at most \(2(k+1)\).
An identically zero comparison allows no such strict assignment.
For the remaining comparisons the direct sign estimate gives a polynomial factor in \(n\), since the coefficient dimension is fixed.
Indeed its perturbed product has a distinct interior critical point per strict pattern and its gradient reduces all monomials to the bounded exponents in the cited proof.
The counting exponent \(2H(\beta)+2\beta\log 2\) can be made smaller than \(\gamma'\log 2\).

If the marked channel entry has modulus at least \(\delta>0\), compression and rescaling give (7) with \(K_1\ge 20/\delta\).
The count allowed all complex coefficients, including the scalar drift, so choosing the entry at the tested level is harmless.
At \(t'=t/(2K_0n)\) the matching case gives the lower threshold in (5) for \(K\ge2K_0K_1\).
Otherwise \(m_n(t)\le m_n(t')<\eta\), and (6) gives \(J_n^F(t/2,z)>\epsilon-(1+K_0)\eta-2pr\) under the premise of (5).
This exceeds \(\epsilon/2\) with the stated choices.
A common \(K\) works independently of \(t\) and \(\epsilon\).

### Rank, probability and area

The exact noise equations give \(GT_jS^{-1}=T_j\) on every active letter.
Right multiplication of the defect by \(S^{-1}\) therefore leaves the single repeated drift \(B\) and the displayed noise differences.
Both relevant multiplier norms are at most two.
Counts strictly above or below \(\alpha n\) place the singular value of index \(\lfloor\alpha n\rfloor+1\) on the required side for all admissible pairs or for a minimizing pair, respectively.
The normalization is by \(n\) even when \(p>1\).

Under (2), a fixed small tolerance at exponent \(a/2\) gives (4) because \(e^{-an/2}/(2Kn^2)>e^{-an}\) eventually.
Monotonicity then gives (3), and summability gives item 4 under every coupling.
Failure of (2) fixes a deterministic subsequence at some exponent \(a\).
Intersecting the summable upper estimates for tolerances decreasing to zero gives \(J_n^F(Kne^{-an},z)\to0\) there.
For every fixed positive rank fraction below one, the upper bound \(d_{n,\alpha}(T,\sigma)\le2Kne^{-an}<e^{-an/2}\) eventually follows on this same event.
Thus the failure probabilities for exponent \(a/2\) tend to one on the subsequence for every such fraction, excluding (3) and item 4 even if the coupling is chosen for that exponent.
Finite minima use the smallest working fraction and a finite union bound, while one failed pair suffices for failure.

For the area statement the last Tonelli indicator records existence of a rational fraction on each successful sample.
To retain the deterministic choice in item 4, use the simultaneous estimates in (5).
Intersect their eventual events over a countable compact exhaustion, positive rational exponents \(b\) for \(t=e^{-bn}\), and rational tolerances in \((0,1)\).
At a level satisfying (2) choose \(0<b<a\), a tolerance below the deterministic lower limit at \(b\), and a rational fraction below \(c_\epsilon\) and one.
These choices can be made before sampling and work on that event, with no common positive lower limit over a disk.
The [ordered real field result](../literature/Cos00/readme.md#ordered-real-field) used in the cited convention applies to the norm, noise and singular count comparisons by treating entries as real parameters and expressing singular values through a unitary decomposition.
Composition with the regular coefficient charts gives the joint measurability for Tonelli.

### Automatic cases and deterministic drift

The two marked-letter conditions use thresholds strictly above \(e^{-an}\) eventually for each \(a>0\).
Passing to unordered positions loses at most a factor of two.
Deleting \(h\) vertices destroys at most \(hn\) ordinary positions and at most \(h\) loops or edges of a matching.
Thus in all three cases either the deletion itself or the remaining probability sum costs a positive multiple of \(n\).

For phase separation I used the [centered, variance-normalized strict uppers](../../claims/Yin_C_F0592_v1.md#statement) with (L-off) and (D-trunc).
Under failure, the minimizing drifts have norm at most \(4\|T_0\|\) even when chosen from the sample.
The [slow cutoff](../../claims/Yin_C_F0561_v1.md#old) discards expected squared mass \(o(nu_n^2)\) at modulus \(u_n\downarrow0\), hence only \(o(n)\) positions almost surely by independent concentration.
The diagonal cut at one has the same rank property and leaves squared mass \(o(n)\) by bounded concentration.
The truncated off-diagonal inputs have normalized squared Hilbert–Schmidt norm tending to one by the same concentration estimate as below.
Sublinear rank changes preserve the [weak singular limit](../../claims/Yin_C_F0397_v1.md#weak) of the zero-diagonal inputs, the absolute semicircle law with second moment one.
Consequently any \(o(n)\) largest singular values carry squared mass \(o(n)\).
This persists for the conjugates, bounded fixed-order tensor factors, bounded repeated drifts and finite sums by the variational characterization of the sum of the largest squared singular values.
Vanishing in singular measure now implies squared Hilbert–Schmidt norm \(o(n)\) after truncation, including on the off-diagonal blocks alone.

For these blocks the truncated squared contributions grouped by unordered pair are independent, bounded by \(O(u_n^2)\) with total variance \(O(nu_n^2)\).
Their sum differs from its expectation by \(o(n)\) almost surely.
Cauchy–Schwarz bounds the change of expectation from truncation by \(o(n)\), so centering is needed only for the original entries in the cross-color calculation.
Each original scalar difference contributes \(2/n-2\operatorname{Re}(\sigma_j\mathbb E[(\widehat W_j)_{il}^2])\).
If the common gauge is \(\widehat W_j=U W_j U^*\), the phase list \(\lambda_i=\overline{U_{ii}^2}\) is admissible.
Each phase summand is nonnegative by the variance normalization.
The normalized expectation is therefore at least \(2\min_j\|T_j\|_{\rm HS}^2\) times the minimum distance for the given signing, contradicting its positive lower limit.

In the example, after the fixed left change the first three noises span the alternating matrices, whose images of a nonzero vector span its transpose annihilator.
The images of a plane span the whole output, and the drift is \(-z\) times the first noise.
The first three noises and drift are alternating in these coordinates and the fourth noise is symmetric, giving the signs \(+,+,+,-\) with common sign \(-1\).
The real Gaussian and imaginary sparse uppers have variance \(1/n\) and satisfy (L-off) by Gaussian integrability and the sparse magnitude bound \(\sqrt{2/\log n}\).
The modified diagonal satisfies (D-trunc).
The first minimizing phases are constant.
For the real first letter the [weighted phases](../../claims/Yin_C_F0584_v1.md#switch) are one.
At zero quantile at least \(0.99n^2\) ordered pairs agree, forcing a majority at one value and hence identical [coordinate medians](../../claims/Yin_C_F0584_v1.md#phase) in every row.
Both gauges preserve the entry lines.
All differences from copies vanish, but one of the two drift blocks must have norm at least \(e^{-\sqrt n}\|T_4\|\) and occurs at least \(\lfloor n/2\rfloor\) times.
A mismatched letter alone contributes \(1-2/n+|n^{-1}\sum_i\lambda_i|^2\) to the phase objective before minimization.
With \(p_n=(\log n)/(2n)\), the zero-column count on the remaining \(\lceil n/2\rceil\) sites has mean \(\lceil n/2\rceil(1-p_n)^{n-1}\sim\sqrt n/2\).
The two-site probability \((1-p_n)^{2n-3}\) gives the stated relative variance bound and singularity with probability tending to one.

The linked source identifications suffice for these uses.
I checked the local sign proof and the statement and applicability of the recorded real quantifier elimination theorem, without auditing its original proof or relying on the separate cohomological attribution.
The dependency checks concern the indicated interfaces only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0676_v1.md#statement) | All four conditions, arbitrary deterministic subsequences, coupling alternatives, finite minima and the almost-everywhere conclusion. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0676_v1.md#argument) | Whole argument including the sufficient cases and the example for fixed deterministic gauges. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_F0676_v1.md#finite) | Both bounds in (5), median tails, reflected rank costs and uniform constants. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0676_v1.md#matching) | Deletion covers, conditional bits, pivot count, scalar compression and the two cases at the smaller scale. |
| [Finding](#finding) | [Equivalences](../../claims/Yin_C_F0676_v1.md#equivalence) | Strict counts, rounded rank, probability limits, summability and deterministic fractions over levels. |
| [Finding](#finding) | [Automatic cases](../../claims/Yin_C_F0676_v1.md#phase) | Marked entry laws and phase separation with the normalized triangular-array assumptions. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0676_v1.md#example) | Deterministic gauges, the two diagonal values, other signings and zero-column concentration. |
| [Finding](#finding) | [Signed pair](../../claims/Yin_C_F0674_v1.md#statement) | The two gauges, admissible channel changes and drift identity (1)–(2). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular finite evaluation question only. |
| [Finding](#finding) | [Law tests](../../claims/Yin_C_F0671_v1.md#laws) | Normalized entry thresholds and the diagonal bit argument with unrestricted coefficients. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Direct strict sign bound with fixed variable dimension. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Quantifier elimination for finite numerical tests. |
| [Finding](#finding) | [Phase distance](../../claims/Yin_C_F0647_v1.md#statement) | Active letters, common phase list and ordered-pair normalization for the given signing. |
| [Finding](#finding) | [Squared errors](../../claims/Yin_C_F0631_v1.md#graph) | Rank truncation, uniform integrability and concentration for both orientations of each pair. |
| [Finding](#finding) | [Alternating pencil](../../claims/Yin_C_F0642_v1.md#example) | Strict tuple, signs, denominator, strict upper laws and isolation calculation with the changed diagonal. |
