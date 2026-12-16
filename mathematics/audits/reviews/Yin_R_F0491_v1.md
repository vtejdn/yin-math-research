---
author: Yin
---

# Diagonal second moments and sharp determinant thresholds for stacked equations

## Finding

At 2026-12-16T00:12 UTC an isolated Codex reviewer for Yin checked the entire argument of [C0487 v1](../../claims/Yin_C_F0487_v1.md#statement) in the 2026-12-16T00:10 candidate.
The reviewer had no role in developing the proof and formed the findings from the candidate, the indicated Task questions and necessary mathematical inputs without earlier review findings, development discussions or author defenses.
All three classifications and their stated variants follow with [C0486 v1](../../claims/Yin_C_F0486_v1.md#statement) as input.
Its proof has a separate review scope.
The conclusions concern guarantees over the full class for each fixed family member and infinite set of sizes.
They do not identify invertibility with log convergence for an individual array or complete either exploratory Task.

### Positive implications

Each free block of \(D\) expands by at least \(R-2\), and \(H^*H\ge I\).
The identity corner of \(L\) leaves Schur complement \(-D^*D\), while \(F=Q^*Q\).
Thus both free matrices are invertible and the log formula uses twice the domain singular log sum divided by \(an\), retaining respectively two and one domain channels before division by \(a\).
The free version follows by the [Schur factorization](../../claims/Yin_C_F0394_v1.md#proof) with bounded factors and the [finite tracial determinant product](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).

For two distinct colors put \(r^2=x^2+(x')^2\) and \(c=\cos(\pi/d)\).
The least eigenvalue of the stacked Gram matrix is at least \(r^2+2R^2-2R\sqrt{1+c}\,r\ge R^2(1-c)\).
The Gram inverse times the adjoint is measurable and its squared Hilbert–Schmidt norm is at most \(2/[R^2(1-c)]<1\), controlling the sum of squared block norms.
The exceptional count has mean \(\Lambda_n\le 4b_n/R^2\) and separately \(\Lambda_n=o(n)\) by diagonal truncation.
The latter gives vanishing failure even at \(d=3\) with linear budget, where the budget bound alone could remain of order one.
For \(d=2\) the chosen subsequence gives \(\Lambda_n=o(\sqrt n)\) and retains (L-off).
If \(KD=I\), then \(KQ=H\), so the first \(n\) rows of \(K\) give a left inverse of \(Q\) without increasing the Hilbert–Schmidt norm.

The weak comparison applies to the square selfadjoint polynomials \(Y^*Y\) for \(Y=D,Q\).
The half-power bound applies to the off-diagonal inputs with diagonals set to zero.
For the diagonal positive logs, truncation controls any bounded range above one and \(\log^+u=o(u^2)\) controls the remaining normalized expectation by (1).
The probability of any diagonal modulus exceeding \(n^3\) is \(O(n^{-5})\).
Clipping and independent bounded differences give summable deviations, so the positive log sums converge almost surely by the rectangular top-sum inequalities.
This yields the full upper bound independently of inverse success.

On success the inverse sends orthonormal left singular vectors to vectors of lengths \(1/s_i\), yielding the stated negative excess bound.
Tightness and weak convergence with free lower edge above one now give vanishing negative sums in probability.
The total expected squared entry sum divided by \(n\) is at most \(d+C\), sufficient for the [root moment transfer](../../claims/Yin_C_F0385_v16.md#array) at each fixed positive exponent on a sufficiently late tail.
Under the second criterion a common deterministic subsequence with summable deviations for both evaluations gives the asserted upper limits in every coupling.

Series convergence requires \(d\ge3\).
Failures are then summable and the probability of success with \(s_{\min}<n^{-2}\) is \(O(n^{-3})\) by the inverse second moment.
The clipped sums concentrate under the original law, without conditioning on success.
A row block has bounded rank effect on each fixed Gram polynomial, so the normalized bounded difference is \(O(\log n/n)\) for each of \(dn\) blocks.
The [row estimate](../../claims/Yin_C_F0186_v4.md#row-concentration) gives summable fixed deviations, and convergence in probability forces the deterministic centers to tend to zero.
The clipping eventually disappears, proving the ordinary limits in every coupling.

### Necessity and conditioning

At \(X_j=A_j^{\mathsf T}\), \(H e_1=\sum_{h=1}^2 e_h\otimes e_h\) is in the kernel of \(D\).
Physical unitary conjugation and restriction to an isolated pair preserve both singularities.
For \(d=1\) this is a single real edge, so the zero-diagonal tree construction applies even at zero budget.
For \(d\ge2\) diagonalizing the first color leaves nonzero upper magnitudes \(R|\sin\theta_j|\) for every \(j>1\), with opposite diagonal entries in each color.
The prescribed diagonal signs cost a fixed positive probability and the budget cost is at most \(dR^2 k\).
Both exceptional upper laws have second moment \(1/n\), including \(n^4 n^{-5}\) across the cut.
Only \(O(kn)\) pairs can contribute to the Lindeberg tail at large sizes and only \(k=o(n)\) sites to diagonal truncation.

For each pair the remaining incident entries cost at most \(O(k/n+n^{-4})\) in probability of unwanted presence.
The count has mean comparable to \(h=k^2 n^{-q}\) and second moment \(O(h+h^2)\) since overlaps are impossible and disjoint pairs require \(2q\) independent prescribed nonzero edges.
This gives (3) without assuming independence of isolation events.
For \(d=2\) the square-root choice of \(k\) keeps the obstruction probability uniformly positive on the selected subsequence.
For a positive lower limit of the budget ratio, mixing each size's two conditional laws with its own probability using the common uniform preserves the complete product marginal and forces an eventual obstruction on a common event of positive probability.

For the two divergent series the successive blocks retain at least the harmonic sum after weighting.
With \(q=d\) and \(d\ge2\), \(k^2 n^{-q}\) is comparable to \(\delta_n^2 n^{2-d}\) and tends to zero.
In the other case \(d\ge3\) and the discarded weighted terms are bounded by \(4d^2R^4 n^{1-d}\).
On retained sizes rounding loses at most a factor four in the square, and \(k=o(n)\) keeps (3) in its linear range.
Independence across sizes gives infinitely many joint failures.
The thresholds on either parity and on powers of two follow by summing the two powers with the respective budgets.

The disk perturbations preserve centering and strict upper variance after rescaling, with uniformly vanishing added magnitudes and unchanged diagonals.
Conditional on each discrete input, the strict uppers have a joint density.
At zero strict uppers the site Gram bound gives full column rank for every diagonal pattern when \(d\ge2\), and the one-color construction has zero diagonals.
Thus both determinant polynomials are nontrivial for each such conditioning and vanish only on null sets.
Finiteness of the discrete support and compactness of the noise support permit one positive multiplier per size for both root bounds on all designated bad inputs.
The same events retain their probabilities and coupling properties, contradicting the specified convergence guarantees since the target roots are positive.

The cited project inputs cover the non-elementary steps used here, including the [source scope for bounded differences](../../claims/Yin_C_F0186_v4.md#source-scope).
I found no additional source gap in the new deductions and did not re-audit original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0487_v1.md#statement) | Family, budget, all three universal criteria, specializations and alternatives. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0487_v1.md#proof) | Complete positive proof, including trace factors, estimates, limits, moments and invertibility. |
| [Finding](#finding) | [Constructions](../../claims/Yin_C_F0487_v1.md#construction) | Both pair costs, entry laws, simultaneous obstruction and second moment. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0487_v1.md#lower) | All failed regimes, subsequences, coupling, divergent series and smoothing. |
| [Finding](#finding) | [Stacked family](../../claims/Yin_C_F0484_v1.md#statement) | Earlier range and five-color question. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, units, Lindeberg and diagonal conditions. |
| [Finding](#finding) | [Affine question](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Modes and couplings for the stated pencil. |
| [Finding](#finding) | [Scalar question](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed shift zero for the stated polynomial. |
| [Finding](#finding) | [Site calculation](../../claims/Yin_C_F0484_v1.md#proof) | Extension to the stated scales and dimensions, Schur identity and witness. |
| [Finding](#finding) | [Left inverse estimate](../../claims/Yin_C_F0486_v1.md#statement) | Hypotheses and both output regimes as input only. |
| [Finding](#finding) | [Negative logs](../../claims/Yin_C_F0484_v1.md#loss) | Inverse tail and unconditional concentration. |
| [Finding](#finding) | [Positive logs](../../claims/Yin_C_F0484_v1.md#positive) | Diagonal clipping, top sums and weak limits. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Both Gram laws under the triangular hypotheses. |
| [Finding](#finding) | [Pathwise power](../../claims/Yin_C_F0393_v1.md#paths) | Half power with zero diagonals. |
| [Finding](#finding) | [Root moments](../../claims/Yin_C_F0385_v19.md#modes) | Normalized second moment and transfer for both evaluations. |
| [Finding](#finding) | [Tree construction](../../claims/Yin_C_F0464_v1.md#statement) | Discrete one-edge obstruction with zero diagonals. |
| [Finding](#finding) | [Earlier pairs](../../claims/Yin_C_F0484_v1.md#pairs) | Pair types and isolation conditions. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0464_v1.md#smoothing) | Adaptation to strict uppers only and uniform root bounds at each size. |
