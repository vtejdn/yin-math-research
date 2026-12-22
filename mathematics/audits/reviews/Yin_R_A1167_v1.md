---
author: Yin
---
# Logarithmic moment thresholds for two-term lamp operators

## Finding

At 2026-12-22T03:45 UTC I found that the [argument of C1216 v1](../../claims/Yin_C_A1216_v1.md#argument) establishes its [full statement](../../claims/Yin_C_A1216_v1.md#statement) at Git blob `cf3ad95acb7ac183ec527155d012af199d7d88e7`.
I reviewed the claim for Yin in an isolated Codex context with no role in its development or repair.
I received the fixed input and scope without development discussion or author defenses.
I formed initial findings from the mathematics and the relevant inputs before reading assessment outcomes or prior project reviews.
This finding concerns the claim alone.

### The period sum and the determinant

In the representation of C1208 the wrap phase is independent of every lamp, even for period one.
For \(n>r\) a single window has the line law, so C1207 (3) gives exponential moments of both absolute logarithms and excludes vanishing coefficients almost surely.
The determinant factors as in (5), and averaging the logarithm in \(z\) retains the positive part of the sum.
For \(n>2r\) the two sets of \(r\) neighboring covariances around the circle give precisely \(nv\) for the variance.
The Lipschitz bound for the positive part now gives convergence in (5) to \(\alpha+\mu_+\), which equals the line determinant by C1208.
Eventual equality of ranks gives line injectivity.

The letters used by \(B_j W_j\) are disjoint from the letters in all windows outside distance \(2r\) from \(j\).
Removing and restoring \(V_j\) in the characteristic function therefore costs \(O(s^2/\sqrt n)\) in the derivative equation, including the factor \(s\) from the first expansion.
The fixed range and third moments control both remainders.
For (6) the bounded second moments of \(T_n-a_n\) give domination near zero in the cosine integral, and \(2/s^2\) suffices at infinity.
The centered Gaussian positive part has mean \(\sqrt{v/(2\pi)}\).

### The critical tail

The finite propagation calculation at fixed regularization preserves the group trace in the interior, and the normalization \((N+1)/N\) tends to one.
The triangular inverse in C1216 has the terminal column multiplier \(1/f_j\).
Successive column differences in the triangular matrix of ones give the separated endpoints of the nonzero minors.
Adjacent intervals merge profitably, so an optimal family realizes a minor for the lower bound in (8).
For the upper bound each terminal column is used at most once, which controls the total excess beyond \(u\) by the sum of the individual excesses.
The remaining counting cost per site is bounded in the limit by \(\log(1+e^{-u})\).
Cutting costs at most one penalty per boundary, and complementing changes the number of components by at most one.
Thus (7) and the subtraction of \(\mu_+\) need only stationarity here.

The difference of the open and closed optima updates by clipping \(q_j+Z_j\) to \([0,t]\), and the closed optimum increases by \(U_j\).
For centered increments the mean lower and upper gains agree in the time limit.
The last \(r\) changes separate \(q_j\) from \(q_{j-r}\), which is independent of \(Z_j\).
In (9) their unclipped parts supply exactly the covariance correction to the variance.
The first bound \(k_t=O(1/t)\) follows by bounding those changes by the absolute increments.
Truncation at \(R\) then costs \(O(Rk_t+e^{-cR})\) in the time average, also for the squared overshoots.
Logarithmic choices of \(R,u\) give (10).

The negative derivative \(-J'(t)\) is the decreasing regularized count in (11), and injectivity allows the kernel to be omitted.
The two errors in the adjacent averages balance at \(h=\sqrt{t\log t}\).
The shifts in (11) have the same order of error, including any atom at the threshold.
The resulting relative error is integrable against \(dt/t\) at infinity.
In (12) the \(C/n\) error of C1215 through \(\sqrt n\) costs \(O(1)\) for \(p=2\), as does the tail above that point.
This gives the coefficient \(v/2\) of \(\log n\).
Below a sufficiently small multiple of \(\sqrt n\) the same comparison preserves a positive multiple of \(t^{-2}\) for large \(t\), giving the matching lower powers for \(p>2\).

### The exponential cases

For positive drift, dividing the numerator and denominator of (13) by the product modulus switches to the complementary arc, including the full circle on the diagonal.
For either sign the chosen increments have negative mean.
Within each color class the windows use disjoint letters, so the small positive exponential moment after Hölder gives decay in the arc length.
The phase bound is conditional on the letters and uniform in the product.
The negative moment of \(f_j\) is handled by Cauchy–Schwarz without assuming independence from the arc.
Concavity bounds the sum of the small powers of inverse singular values by the sum for entries, which is \(O(n)\) in expectation.
The full arc gives the exponential determinant estimate.

When \(\mu=v=0\), the martingale differences have variance \(v\) since the two partial sums differ by a bounded \(L^2\) boundary term.
Their vanishing gives a finite-window identity, hence telescoping on large circles, also for \(r=0\).
The sign in the diagonal similarity gives \(e^{B'_{j-1}-B'_j}=|a_j|\).
Phase averaging makes the normalized root law Haar.
The codimension argument for the product needs no independence of the diagonal factors.
C1215 passes the resulting bound to the line, and its maximal minor argument controls all exceptional short periods, including rank zero with the prescribed omission.

### Small drift and averaging

The radial logarithm is dominated in \(L^2\) by a constant plus the absolute boundary logarithm.
Orthogonality and the sine coefficients of the angle give \(v_0=\pi^2/12\).
At fixed \(t,\delta\), independence from the past allows the exponential test (16), and the two mean gains differ by \(\delta\).
The choice \(s=c_0\delta\) in (17) gives the uniform bound in (15) since \(x/(e^x-1)\) decays exponentially for large \(x\).
At the positive root, \(s/\delta\to2/v_0\).
For bounded \(t\delta\), truncating the overshoots first at fixed \(R\) leaves an \(O(R e^{sR}/t)\) contribution and a uniformly exponentially small tail in \(R\).
Hence the averaged remainder after division by \(s\) is \(o(s)\).
Even when \(t\delta\to0\), multiplication by \(t/(e^{st}-1)\le1/s\) makes that error \(o(1)\).
This verifies the limit at zero along positive drifts as well as the separate centered case.

The sharper comparison in (8) transfers the limit and the exponential bound to \(tJ_\delta(t)\).
The changes of angular scale contribute \(t^{-\beta}\) and \(n^{-\beta/2}\), respectively.
For the second limit the normalized sum of the \(W_j\) has bounded exponential moment at parameter one for large \(n\), by the centered expansion.
Both scaled integrands are thus dominated by \(C e^{-cA(\xi)}\).
The mass calculation uses the derivative of the averaged regularized logarithm through monotone difference quotients, yielding the factor \(1+\beta\).
Both constants are positive, with the point evaluations at \(b=0\) recovering (1).

An arc above \(w\) forces an ordinary interval above \(w/2\), sufficient for (20).
The centered partial sums give the second bound by the first visit estimate for either sign.
When \(t\le4\log n\), the factor \(n/t^2\) absorbs \(e^{c\delta t}\) uniformly for \(cD<1/4\).
This justifies (21) throughout its range.
The number of changed rows bounds the discrepancy at each cut up to a constant.
A nonzero discrepancy requires a positive count at the node or a child, with only the node itself to check at a leaf.
The two powers of the nominal length in C1215 (16) thus contribute \(O(t^{-2})\) and \(t^{-1}O(t^{-1})\) with both exponentials retained in (18).
Only the rank comparison needs to pass uniformly to the conditional limit.

In (22) the relative error for large \(t\) is \(O(t/\sqrt n)\).
Its contribution at \(p_*=2+\beta\) through \(\sqrt n\) is bounded, and the cutoff bounds the remaining tail.
Integrating below a small multiple of \(\sqrt n\) gives the lower power for \(p>p_*\), while scaling at \(\sqrt n\) gives the upper power.
Dominated convergence applies below \(p_*\).
The drift is positive almost everywhere for \(b>0\), and \(b=2k,\ m=l\) realizes every increment \(k/l\ge0\) with integers \(k\ge0,\ l\ge1\).

### Input evidence and source scope

I checked the invoked arguments and their scope against [R1157](Yin_R_A1157_v1.md#finding), [R1158](Yin_R_A1158_v1.md#finding), [R1159](Yin_R_A1159_v1.md#finding) and [R1166](Yin_R_A1166_v1.md#finding).
Restoring the initial selectors and omitting the appended decisions reproduced the reviewed blobs for C1206, C1207, C1208 and C1215.
I used the recorded source evidence for the one-variable estimate underlying [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant), the circle logarithm and the rank and determinant results in these inputs.

I checked [Kotowski and Virág, arXiv v1, Theorem 1.1](../../literature/pdf/KV17--arxiv.pdf#page=2), the [spectral convention](../../literature/pdf/KV17--arxiv.pdf#page=6) and [Section 4.3](../../literature/pdf/KV17--arxiv.pdf#page=29) on pp. 29–30.
The interleaved positive independent edge example has log variance \(v/2\) per edge.
The normalized block trace counts both signs, and comparison at \(t,t+1\) handles open endpoints.
The alternating example in (3) does not have identical edge laws.
Separately, in the [proof of Proposition 2.1, p. 5](../../literature/pdf/KV17--arxiv.pdf#page=5), removing a nonzero edge changes the matrix on its two endpoints by a block with determinant \(-a^2\), of rank two.
This contradicts the rank bound immediately before (2) there.
It does not refute the counting estimate or affect the coefficient comparison, which uses only the stated asymptotic and the bounded operator convention.

I checked [De Moor, Sadel and Schulz-Baldes, arXiv v2, (1)](../../literature/pdf/DSS23--arxiv-v2.pdf#page=2) and [Theorem 1 (3)](../../literature/pdf/DSS23--arxiv-v2.pdf#page=3).
With one orbital per component and constant on-site entry one, the independent couplings have moduli in \([1-\rho,1+\rho]\), and \(\log\kappa\) is centered with variance \(v\).
Their normalization gives \(v/4\) on the positive side and the stated sharper remainder.
I found the comparison attributions adequate.
Neither comparison supplies a proof input and I did not audit the external proofs in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1216_v1.md#statement) | All of (1)–(4), including the alternatives in drift and variance, kernel conventions, determinant errors, rational thresholds and moments. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1216_v1.md#argument) | Whole proof, including the Gaussian calculation, interval optimum, reflection, both exponential cases, uniform drift and period estimates, angular limits and source comparisons. |
| [Finding](#finding) | [C1206](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Triangular minors, complementation and monotone spectral comparison as adapted to two coefficients and stationary windows. |
| [Finding](#finding) | [C1207](../../claims/Yin_C_A1207_v1.md#decision-reviewed-cyclic-products) | Estimate (3) for nonzero Laurent coefficients, reciprocal moments of small order and exceptional short-period minors. |
| [Finding](#finding) | [C1208](../../claims/Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) | Line and periodic traces, independent wrap phase, scalar specialization of (4), rank stabilization and determinant convergence. |
| [Finding](#finding) | [C1215](../../claims/Yin_C_A1215_v1.md#statement) | Conditional measures, (1)–(2) for the mass comparison, finite cutoff and upper moment bounds. |
| [Finding](#finding) | [C1215 cuts](../../claims/Yin_C_A1215_v1.md#cutting-a-period) | Uniform rank cost and (15)–(16) with the two powers from (21) at fixed drift. |
| [Finding](#finding) | [KV17](../../literature/pdf/KV17--arxiv.pdf#page=2) | Theorem 1.1 and Section 4.3 for comparison of the two-sided coefficient only, with the p. 5 limitation above. |
| [Finding](#finding) | [DSS23](../literature/DSS23/readme.md#unaudited-discovery-overview) | Model (1), normalization and Theorem 1 (3) in arXiv v2 for the one-sided coefficient at unit on-site entry. |
