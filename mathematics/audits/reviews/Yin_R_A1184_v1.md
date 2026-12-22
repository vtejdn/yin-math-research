---
author: Yin
---
# Independent review of the exponential law for the logarithm lost in a marked limit

## Finding

At 2026-12-22T05:06 UTC I found that the [argument of C1234 v1](../../claims/Yin_C_A1234_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1234_v1.md#statement) at Git blob `0bc818022587ac7694f52eb4ff5f66de3cd8758e`.
This includes the cases of just one infinite period, the uniform estimates, the tuning and the summed trace normalization.
The construction concerns convergence of markings and makes no nested quotient assertion.
I make no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context with no role in development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my initial findings from the statement, argument, declared input locators and necessary mathematics before reading assessment decisions and earlier project reviews.

### The marking and the return law

The shifts and the lamps at zero generate all sites, with the independent central generator included in each limiting marking.
The inner lamps at all outer sites form a normal elementary abelian group.
The quotient is an extension of a direct sum of free abelian groups by the integers, giving the torsion and derived length assertions.
In a fixed inner word the only potentially unbounded displacement comes from the label \(C_i\), which acts trivially on lamp positions.
The remaining positions have the same coincidences modulo large \(m_i\) as on the line, and the final height \(a+b m_i\) vanishes eventually exactly for \(a=b=0\).
Applying this test at the finitely many outer sites proves the required convergence, also with one coordinate fixed.

On the blank sector each nonzero height still has zero trace after compression since the sector projection belongs to the lamp algebra.
The conditional law of \(V\) is therefore Haar.
The radial logarithms in C1216 have zero integral and converge in \(L^2\) by the displayed domination there, giving logarithmic integral zero on this sector.
On the other sectors the most recent mark and next gap are unique.
The translates of each start projection give the diagonal units of C1231 with trace equal to that of the start, and the last edge is killed.
The unit triangular inverse has norm at most the length, so a count below \(e^{-t}\) requires length greater than \(e^t\).
The one-sided runs used in (5) involve distinct sites when \(n<m\), and no such long interval exists for \(n\ge m\).
Together with the circle arc bound this proves (5) uniformly.

The first return permutes the marked positions by partial shifts with disjoint initial and final projections.
Its \(k\)-th power on a pattern with \(k\) marks is translation by \(m\), including patterns with a shorter repeating period.
For \(k=1\) the compensated return is the identity on the marked site, of trace \(d_i\), also when \(m_i=1\).
For \(k>1\) every compensated step has strictly negative height.
Products of these steps retain negative height because their coefficients stay in the lamp algebra.
Thus all nonconstant Fourier moments vanish on this part of the corner.
Each entry of \(W\) is the identity off its mark and the compensated return minus the identity on its mark.
This gives precisely the three components of \(H_i\), and the direct product gives independence and the zero mass \(\delta\) of \(Q\).

### Elimination and spectral counts

The first two pivots \(D,D^*\) give the terms \(-BD^{-1}Ew\) and \(-ME^*(D^*)^{-1}B^*\) in the two off-diagonal blocks of (7).
The order of factors then gives \(1-MW^*Ww\).
Each occurrence of a pivot inverse in the shears is next to a factor killing the corresponding blank sector, so the shears and their inverses are bounded at each finite pair.
Bounded multiplicativity and the unit triangular formula apply in the finite matrix algebra.
Multiplying the normalized logarithm by seven gives the summed diagonal formula, so the two pivots contribute zero and the remaining logarithm is that of \(Y\).
The shear equivalence also preserves injectivity.

The part of each inverse beyond \(e^h\) has support trace controlled by (5), using polar decomposition for the adjoint.
Multiplying on either side cannot increase this rank, and telescoping costs a fixed number of such terms.
Intersecting with the kernel of the difference loses at most its rank.
On the intersection the strict norm inequality ensures injective projection to the other small spectral subspace even at a threshold atom.
The same comparison applies above a strict upper threshold.
The truncated factors and their inverses cost \(O(h)\) in logarithmic depth by C1228.
For \(t\ge2C_1h\) the discarded pivot counts are bounded at depth at least \(t/2\), as needed in (8).

### The geometric sum

The closed paths in C1220 test only bounded translates of \(MQ\) and have product trace across distinct sites.
Here positivity gives the scalar reduction directly, so the possible kernel of \(Q\) causes no problem.
An observing site in each specified position of a block with \(n\) active edges requires two zero edges and \(n\) nonzero ones.
Summing its diagonal over positions gives weight \(\delta^2(1-\delta)^n\) on the full block trace.
The weighted dimensions sum to one.
Each block has determinant one and norm at most \(1+8M\), so its two logarithmic parts are integrable after summation and cancel.
Every block is injective.

The circle bound gives an integral at most \(1+\int_1^\infty u^{-2}/2\,du\) for \(|1-z|^{-1/2}\).
The bound in (9) is thus valid even with the cruder constant \(4/(32(1-\delta))\le1/7\) for the conditional moment.
Together with the upper bound on \(Z\) this gives a uniform exponential moment and \(\mu_{\mathbf m}\ge4\log 2\).
Continuity follows from the finite mixture with positive conditioning probability.

Subtracting the full outer product from \(T_n\) leaves only strictly upper entries.
The concave power \(1/8\) applied to their Gram matrix bounds the trace by the sum of the diagonal powers.
Independence gives at most \(2^{-(j-i)}\) for the expected term with \(i<j\).
The resulting \(O((n+1)e^{-t/4})\) bounds all counts after the largest, including zero excess when the largest misses the threshold.
The maximum entry of \(T_n\) and its dimension bound its log norm between \(D_n\) and \(D_n+\log(n+1)\).

The uniform moment gives the quadratic bound for the centered exponential moment near zero and yields (10) with common constants.
Above the transition the whole sum suffices, with exponential error in \(n\) once \(n\mu_{\mathbf m}>2t\).
Below it every subinterval has mean at most \(n\mu_{\mathbf m}\), and \(n=O(t)\).
The logarithmic norm correction and the quadratic number of subintervals leave an error \(O(e^{-ct^{1/3}})\).
The block with no active edge gives no large-depth count.
The single leading count thus sums to the two geometric bounds in (2), with rounding costing at most one bounded mean in depth.
Taking \(h=t^{1/3}\) in (8) preserves those bounds after enlarging the constants.

### Passage to the limit

On compact positive \(s\)-intervals, \(\delta(s/\delta)^{2/3}\) tends uniformly to zero and the error in (2) divided by \(\delta\) vanishes.
This gives the first limit in (4).
For (11), the sum of the weights without the dimension factor is exactly \(\delta\).
The remaining counts and (8) with \(h=t/(2C_1)\) give exponential error.
Bounded matrix norms and stabilization of each group word give weak convergence on a common compact spectral interval.
The relatively open count in (11) then bounds the limiting count from above by \(Ce^{-ct}\), ruling out kernel mass.

For each fixed large \(T\) the truncated log is continuous at zero with value \(-T\).
Its integral at finite periods equals the tail integral beyond \(T\) because the total logarithm vanishes there.
After \(s=\delta t\) the factor \(\delta\) cancels, the lower endpoint tends to zero and both shifted geometric integrands are bounded by \(e^{-s/(2\sup\mu_{\mathbf m})}\).
Each tends pointwise for \(s>0\) to the exponential with the limiting mean.
The integrated error tends to zero as \(T\) grows, and the limiting count has an integrable tail by (11).
This proves (3) and the determinant gap in (4) without interchanging an unbounded logarithm with weak convergence.

The two positive step sizes in \(-\log\delta\) have irrational ratio by the prime factor \(3\).
The small nonzero residue obtained by subdivision gives a finite net by successive multiples in either orientation.
Translating the net accommodates any lower bound on the second index, and a sufficiently large target then accommodates the same bound on the first.
The stated successive choices therefore give relative error tending to zero.
All coefficients in (1) have denominators dividing four.
Scaling adds \(\log4\) to the argument of the count and \(7\log4\) to the summed logarithm.

### Evidence and source scope

I compared the five input calculations with [R686](Yin_R_A0686_v1.md#finding), [R1182](Yin_R_A1182_v1.md#finding), [R1167](Yin_R_A1167_v1.md#finding), [R1172](Yin_R_A1172_v1.md#finding) and [R1178](Yin_R_A1178_v1.md#finding).
Removing appended decisions and restoring the initial selectors reproduced all five reviewed blobs.
I checked the uses here directly, including the extension of the bounded polynomial test to a lamp with a kernel.
I accept the recorded FK52 finite-tracial adaptation and HS07 Proposition 2.24, equation (2.60), at their bounded scopes with the [ordinary determinant convention](../literature/MS24/Yin_U001.md#determinant-convention).
I checked the source units and the trace conversion without re-auditing the original papers.
I found no missing substantive proof input.
I checked the elementary irrational rotation calculation directly without a separate bibliographic check for its attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1234_v1.md#statement) | All group and marking assertions, (1)–(4), uniformity, tuning and scaling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1234_v1.md#argument) | Whole proof including (5)–(11), the geometric sum, both kinds of limiting markings and the logarithmic integral. |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | Periodic commuting marks and first return in (4)–(5) independently of the conditional group construction. |
| [Finding](#finding) | [C1231](../../claims/Yin_C_A1231_v1.md#trace-on-an-interval) | Matrix units, trace and killed shift on marked intervals. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) | Integrable circle logarithm of mean zero on the blank sector. |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) | Bounded polynomial tests and the independent scalar law before the injectivity and logarithm steps. |
| [Finding](#finding) | [C1228](../../claims/Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) | Two-sided spectral comparison for bounded invertible factors with strict thresholds. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for the bounded factors in the finite matrix algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Bounded unit shears and conversion of block weights to summed logarithms. |
