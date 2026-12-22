---
author: Yin
---
# Independent review of regularly varying spectral tails from two periods

## Finding

At 2026-12-22T05:18 UTC I found that the [argument of C1236 v1](../../claims/Yin_C_A1236_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1236_v1.md#statement) at Git blob `aa56ad68662ad6d34a130000bdef217a93866578`.
The necessity of (1) holds within the specified two-period construction.
The sufficiency proof realizes all admissible targets using finite periods, and (3) applies even when the assignment includes infinite periods.
I make no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context with no role in its development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my initial findings from the statement, argument, input locators and necessary mathematics before reading assessment decisions and earlier review findings.

### Spectral comparison and conditioning

In C1235 the two starts, \(n\) nonstarts and \(n\) fair bits give weight \((1-q)^2r^n\) for each possible position of the observing site.
Summing those diagonals gives the full interval trace, including the registers.
The [matrix units of C1228](../../claims/Yin_C_A1228_v1.md#one-integral-group-ring-element) give the factor \(2^{-l}\), and the singular threshold before scaling is \(e^{-t/2}/b_{\rm int}\).
The scalar complement contributes nothing for \(t>0\).
For \(n\le t\) elimination shifts the argument \(t/2\) by \(O(\log(t+2))\), absorbed by the shifts in C1234 (2).
The errors for finite pairs and the exponential bounds for infinite coordinates sum against weights of total mass \(1-q\).
For \(n>t\) the discarded dimension is bounded by a constant times \(\sum_{n>t}(n+1)q^n\).
Each bound survives restriction to arbitrary sets of strings, including sets varying with \(t\).

The rate gives \(e^{-ta_\omega}=(1-\delta_\omega)^{t/(2\mu_\omega)}\), so (4) has precisely the normalization of C1235 (2).
For positive rates the ratio \(\delta_\omega/a_\omega\) lies between \(2\mu_\omega(1-\delta_\omega)\) and \(2\mu_\omega\).
This proves (5) with the stated limit when both periods grow.
Monotonicity on a finite mesh gives local uniformity of the ratios of \(f\), and telescoping gives \(f(t)=t^{-p+o(1)}\).
The additive errors are therefore negligible.
At \(t\pm C't^{2/3}\) with \(C'>C\), the inner endpoints in (6) bracket \(t\) for large \(t\).
This gives the reverse comparison by monotonicity of \(L\).
Once either asymptotic holds, the variation of each restricted sum across the two endpoints is bounded by the full variation, which is \(o(f(t))\).

The ratios at all integer multiples \(1+k\) give the moments of \(e^{-Y}\) by the gamma integral.
Each polynomial requires only finitely many ratios, while identification of the law uses all orders.
Uniform polynomial approximation applies on \([0,1]\), and the limiting law has no endpoint atoms.
For each fixed \(u\ge1\) the restricted error at \(ut\) divided by \(F_B(t)\) vanishes since \(f(ut)/f(t)\to u^{-p}\).
The remaining multiplier \(e^{-(u-1)Y}\) is the conditional survival probability of \(1+E/Y\) given \(Y\).
The interval boundaries have zero limiting probability, and taking the full rate range gives \(u^{-p}\).
Together with the rate marginal at \(u=1\) this gives tightness and identifies the joint limit, including negligible mass at zero rate.

### Necessity of the counting condition

Under \(y=-\log Y\) the density becomes \(e^{-py-e^{-y}}/\Gamma(p)\).
The tilted weights in this variable are \(K(-y)\nu(s+dy)/(e^sL(e^s))\), so division on compact sets gives exactly (7).
Finite partitions of the unit interval with arbitrarily small limiting mass per cell control even coincident atoms in (8).
Finiteness of \(\nu\) follows from \(\sum_n q^n<\infty\), hence \(\sum_j b_j<\infty\).

Since \(r^\theta=1/2\), the summed mass at lengths with \(cr^n\le d\) costs \(O(d^{1-\theta})\).
For \(u\le b_j<2u\), all the corresponding indices tend beyond any fixed cutoff.
Each needs at least \(Au/2\) of mass from terms of size at most \(\epsilon u\) for sufficiently small \(u\).
The intervals are disjoint, giving the scaled band bound \(O(\epsilon^{1-\theta})\).
After \(\epsilon\downarrow0\) the scaled band counts tend to zero.
Summing below a fixed small cutoff costs at most their supremum there times \(\sum_{k\ge0}2^{-k\theta}\), and only finitely many indices remain above the cutoff.
Letting the cutoff decrease to zero proves (1).

### Sufficiency and the borderline

At \(u=r^{m+1}\), (1) gives \(J_m=o(2^m)\).
The staged choice of \(k_m\) sends \(J_m2^{-m}q^{-k_m}\) to zero and makes \(m+k_m\) strictly increasing.
The number requested per index grows at least as a positive constant times \(r^{-k_m}\) for large \(m\).
The total requested fraction of the available strings in that class is \(O(J_m2^{-m}q^{-k_m})\).
Thus the floor costs a vanishing relative error, and the omission of finitely many classes affects only finitely many indices.

C1234 permits both periods to grow because the two logarithmic steps have irrational ratio and the finite nets can be translated beyond each lower bound.
The list of quantile targets tends to zero since each index contributes finitely many entries.
Consequently their relative errors vanish uniformly within each index, and the convergence of \(\mu_\omega\) gives the claimed locations and weights.
The shifted measures for each index converge by midpoint sums, with bounded mass and common compact support after normalization.
Uniform continuity controls the translates of each compact test.
Multiplication by \(e^{-(p-1)(j-s)}\) changes \(h(y-j+s)\) to \(h(y)\), so adjacent pieces yield (7) for arbitrary real shifts.

Telescoping the adjacent ratios gives the stated bound for \(b_j/b(s)\), absorbing the finitely many initial ratios into its constant.
For large positive \(j-s\) the normalized contribution is \(O(e^{-(p-\epsilon)(j-s)})\).
In the other direction the double exponential in \(K\) dominates every exponential, including the contribution at the one fixed unused rate.
Thus the cutoff can be removed uniformly, and \(u=e^{-y}\) gives \(\int K(-y)h(y)\,dy=1\).
C1235 (3) leaves only \(2\log b_{\rm int}\) for finite pairs.
Its distinct string and list indices allow a common group with varying markings, retaining the original generators, the derived length bound and the normal elementary abelian subgroup containing all finite subgroups.

Exponential decay of \(b_j\) for \(p>1\) gives at most logarithmic growth of the count, whereas for \(p<1\) it is infinite.
For \(p=1\) the dyadic band sum for \(\sum_j b_j^\gamma\) converges when \(\gamma>\theta\) under (1).
Conversely a finite sum bounds the count by \(O(u^{-\gamma})\), and dyadic \(q\) approaching one permits \(\theta>\gamma\).
The logarithmic example requires \(b\theta>1\), excluding equality, which yields both stated thresholds.

### Evidence and source scope

I compared the invoked arguments with [R1186](Yin_R_A1186_v1.md#finding) and [R1184](Yin_R_A1184_v1.md#finding).
I checked [R1185](Yin_R_A1185_v1.md#finding) and C1232 (4)–(6) solely for the comparison with recovery by Gaussian convolution.
Restoring the initial selectors and excluding appended decisions reproduced all three reviewed blobs.
The [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) source units support the bounded interval factors and summed trace conversion in C1235.
I used those inspections without re-auditing the papers.
For the polynomial approximation step I directly checked and accept [VV16, arXiv:1507.05235v1, Theorem 1, p. 1](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) for continuous real test functions on \([0,1]\).
I checked its statement and applicability without auditing the original proof.
I found no unresolved mathematical or source input at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1236_v1.md#statement) | All hypotheses and conclusions, the three equivalent conditions, common realizations, determinant, borderline examples and joint law (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1236_v1.md#argument) | Whole argument including (4)–(9), arbitrary restrictions, moment and measure limits, counting, placement and uniform cutoff estimates. |
| [Finding](#finding) | [C1235](../../claims/Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Two-period groups, simultaneous markings, interval traces, (2)–(4) and the separate error bounds by string. |
| [Finding](#finding) | [C1234](../../claims/Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) | Probabilities, bounded positive means and their limit, finite and infinite estimates, and simultaneous growth of both periods in tuning. |
| [Finding](#finding) | [C1232](../../claims/Yin_C_A1232_v1.md#decision-reviewed-depth-recovery) | Comparison only with the Gaussian kernel in the recovery of wreath depths. |
| [Finding](#finding) | [VV16](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) | Theorem 1 on uniform polynomial approximation of continuous functions on the unit interval for moment identification. |
