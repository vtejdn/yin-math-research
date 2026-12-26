---
author: Yin
---
# Logarithmic test exponents for matrix polynomials

## Finding

At 2026-12-26T08:59 UTC an isolated agent for Yin independently checked the entire statement and argument of [Yin_C_F0575_v1](../../claims/Yin_C_F0575_v1.md#decision-logs-candidate), fixed at 2026-12-26T08:52.
The reviewer had no part in proof development and received the candidate, its specified mathematical inputs and the review instructions.
No development discussion, author defense or prior review finding entered the inspection.

**Verdict.** The proof establishes the stated guarantees, sharp failures and necessary conditions.
I found no mathematical gap requiring repair.
The general positive almost-sure results assume weak convergence almost surely in the chosen coupling.
The proof supplies that premise for the normal representatives and the examples.
For \(p=2\) and \(0<\alpha<1/2\) the necessary conditions leave the general almost-sure question open.
This finding covers the fixed Claim within Axes A and C of F0012 and leaves Task completion open.

### Weak limits and exceptional diagonals

The word chains have a unit triangular denominator and their determinant identity holds at every tuple and level.
Each site change in \(\ker\pi\) therefore preserves the full characteristic polynomial.
Projection suffices for deterministic estimates and preserves independence across sites.
For the weak laws, put \(r(v)=\min(1,\|v\|^2)\).
For every retained coordinate the independent-copy argument gives a deterministic \(c_{ij}\) with \(\mathbb E r(y_{ij}-c_{ij})\le C\mathbb E r(\pi y_i)\).
After zeroing the invisible coordinates to form \(y_i^0\), one has \(r(\pi c_i)\le 2\mathbb E r(\pi y_i)+2\mathbb E r(y_i^0-c_i)\).
Thus subtracting only \((I-\pi)c_i\) costs the same order.
This yields (D-trunc) without mixing colors, so the exact evaluation in the weak probability theorem applies.
A circular Gaussian corner of order \(n-o(n)\) contributes \(1-o(1)\) per active color to the normalized separation sum uniformly in all signs and phases.
All other terms are nonnegative by the variance bound.
This verifies the almost-sure assembly for both constructions through all sizes.

When \(\pi=0\) the determinant is unchanged on setting every input to zero, and the weak probability theorem identifies this constant law.
Equality with the finite probabilities of a normal polynomial preserves the invariant directions even if the two channel orders differ.
On the translated inputs, normality makes the real projections spectral laws of selfadjoint polynomials.
Their deterministic almost-sure limits equal the projections of \(\mu\) by uniqueness in probability.
The two coordinates give tightness and rational pairs determine the characteristic function by continuity.
Cyclic interchange of two square factors verifies the given example.
The comparison with \(\log^p(1+t)\) follows by splitting at a small fixed \(t>0\), and the shifts by \(1/2\) and \(2c\) respectively translate the semicircle and replace \((s-c)^2\) by the equally distributed \((s+c)^2\).

### Tails and potential norms

For zero diagonals the expected normalized squared singular sum is \((n-1)/n\), and the path estimate applies at power \(1/2\).
Both powers dominate every fixed power of the logarithm at infinity.
In integrating the singular count inequality the jump contributes \(K^b\) times the fraction above \(e^K\).
Halving the threshold replaces \(K\) by \(K-\log 2\) in the input tails, with bounded power loss.
Rank truncation groups at most a fixed number of outputs per input index, so the normalization by \(mn\) changes the bounds by only a fixed factor.
In the exterior estimate one can restrict each partial product to eigenvalue moduli above one and then bound the logarithm by the corresponding sum of positive singular logarithms.
Maximization includes the empty sum, and for \(b>1\) the integral of \(b(b-1)t^{b-2}(u-t)_+\) is \(u_+^b\).
This gives exactly the claimed transfer at and above one.
For a normal representative the singular and absolute eigenvalue probabilities coincide at every size, including for the projected tuple, so every \(b>0\) works.

With \(b=p\) the cutoff errors vanish in absolute mean for \(\alpha\le p\).
For \(r>1\) Jensen on the whole probability with the tail indicator inside requires \(r\alpha\le p\).
For \(r\le1\) concavity suffices, and bounded cutoff errors vanish in every positive moment.
For paths the site truncation estimate with exponent \(p/b>2\) gives summable exceptional probabilities.
A countable sequence of admissible \(b\) increasing to \(p/2\) dominates all smaller test exponents on one weak convergence event.
One can take \(b\ge1\) for \(p>2\), and the normal case permits \(b>0\) for every \(p>0\).
No independence of sizes is used for these implications.
On a disk \(D\) the ordinary and centered potential errors differ by a constant of norm \(|D|^{1/q}|I_n(g_1)|\).
The centered error converges with weak convergence and is uniformly bounded in norm, so the triangle inequality in both directions proves the asserted equivalences, including moments below one by subadditivity.

### A single large eigenvalue

A coordinate with \(\pi e_j\ne0\) gives positive degree in the one-site determinant formula.
The formal trace expansion detects this dependence at a finite power \(h\), since the size is fixed.
Padding by zeros adds a trace independent of \(t\), and the bound \(h\deg P\) on total degree makes the successive maxima \(d,a\) attainable together.
The top homogeneous part remains nonzero on the old real coordinate space, even with complex coefficients.
After conditioning on the orthogonal complement of the chosen unit vector, its value on that vector gives the deterministic leading coefficient times \((2n)^{-a/2}\).
For \(a>0\) the real Gaussian must enter one of at most \(a\) intervals of length at most \(2n^{-2}\) in the small-value event.
For \(a=0\) padding preserves the nonzero constant.
Summability and the polynomial bound on all lower coefficients justify domination for both signs.
Even for defective matrices the trace is bounded by \(mn\rho^h\) in modulus, giving \(\log\rho\ge dT_n/(4h)\) eventually.

The centered replacements have total failure probability \(O(n^{-3})\) and their diagonal log cost before adding the spike is \(O((1+\log^p n)/n)\).
The event of prescribed values and good Gaussian coefficients is independent of the spike.
At \(2\alpha=p\) the cost from the spike is at most a constant times \((\log n)^{-1/2}\), whereas \(T_n^\alpha/n=(\log n)^{1/4}\).
The divergent sum of occurrence probabilities and independence of sizes give infinitely many spikes almost surely.
For \(\alpha>p\) the certain spike has vanishing cost and divergent lower bound, forcing failure also for the means and every error moment.
For \(r\alpha>p\), the chosen \(\theta\) exceeds \(1/\alpha\), and the lower bound on the moment grows as \(n^{\theta(r\alpha-p)-r}\) with positive exponent.
The choice \(T_n=e^n\) retains projected truncation alone and defeats all positive exponents.

### Two reflections

For \(x_1x_2\) even scalar inputs detect both directions.
Odd \(k\) gives distinct fixed points \(0\) and \(2^{-1}\) modulo \(k\), so the second fixed sign adds zero positive logarithm.
The rare strict upper entries have variance \(n^5n^{-6}=1/n\).
At most \(O(nk)\) pairs contribute exceptional raw second moments of at most one to (L-off), and the probability of any unintended nonzero link is \(O(n^{-4})\).
On eventual isolation and occurrence of the spike the product sends site \(i\) to \(i-1\).
Over one circuit each reflection contributes \(k-1\) factors of modulus \(n^{-1/2}\), giving the scalar modulus \(e^{T_n}n^{-(k-1)}\) and the exact block contribution in (3).

For \(k\sim n/\log n\) and \(T_n=n^{1+\delta}\) this contribution is asymptotic to \(n^{\delta\alpha}(\log n)^{\alpha-1}\).
The diagonal costs for \(q_n=1\) and \(q_n=1/(n\log n)\) are \(n^{(1+\delta)p-1}\) and \(n^{(1+\delta)p-2}/\log n\) respectively, both vanishing in their stated regimes.
At \(p=2\) the cost is \(100/\log\log n\), the occurrence probabilities still have divergent sum, and the block contributes asymptotically \(9^\alpha(\log n)^{\alpha-1/2}\).
The Brown support lies in the norm disk and \(\|s_1s_2\|\le4\), so the free integral at the endpoint is at most \(\sqrt{\log 4}<3\).
For a positive bracket one has \(k-1<T_n/\log n\).
Below one half this forces the occurrence probabilities on sizes with a fixed positive block contribution to be summable, since \(2-2\alpha>1\).
This last exclusion is specific to the displayed construction.

### The second log moment

The full first-log estimate follows from the same singular count bound with \(\log^+(2t)\le\log 2+\log^+t\), followed by rank grouping and the exterior bound at threshold zero.
The pathwise half-power estimate absorbs the zero-diagonal part.
The mean of \(D_n\) vanishes by Cauchy–Schwarz and independence gives \(\operatorname{Var}D_n\le n^{-2}\sum_i\mathbb E Y_i^2=o(n^{-1})\).
Chebyshev at each positive rational multiple of \((\log n)^\gamma\) gives \(D_n=o((\log n)^\gamma)\) because \(2\gamma>1\).
The strict inequality \(\gamma<\beta(1-\alpha)\) then proves (4).

The pair bound is summable because \(2-4\theta<-1\).
For the clipped variables the exponential chord bound at scale \(n^{-\theta}\) gives a probability at most \(\exp(-c_\varepsilon n^{1-\theta})\) for any fixed positive average tolerance, eventually.
On this full event a subsequence with \(|I_n(f)|>\varepsilon>0\) for a fixed test must have \(D_n\to\infty\), since a bounded further subsequence would have uniformly vanishing \(\alpha\)-tails by the first-log estimate.
The sole exceptional site therefore contributes \(D_n+o(1)\) after normalization by \(n\), yielding all three site limits.
For each fixed allowed \(R\), weak convergence handles the closed disk and (4) handles the exterior of the growing disk.
The intervening annulus must carry absolute test integral at least \(\varepsilon/2\) eventually on the same subsequence.
Dividing by \(2C_f(\log n)^{\alpha\beta}\) and multiplying by \(mn\) verifies the count, with only the starting index needing to depend on \(R\).

**Source scope.** I found no missing substantive source for these deductions.
I checked the cited project results at the interfaces below, including their hypotheses and the arguments used for translation, singular tails and truncation.
The Brown potential and Laplacian convention is the one recorded for Haagerup and Schultz, Theorem 2.7, in the [Schur identity](../../claims/Yin_C_F0394_v1.md#proof).
For a bounded \(B\) the support bound follows because outside the norm disk the potential has differential \(\operatorname{Re}\tau((z-B)^{-1}\,dz)\), hence is harmonic.
Indeed one can differentiate the trace of the logarithm of \((z-B)^*(z-B)\) by a locally norm-convergent series about a positive scalar, using cyclicity and the factor \(1/2\).
I used the established weak convergence theorems and determinant degree formula as fixed inputs and did not re-audit their full proofs or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Test exponents](../../claims/Yin_C_F0575_v1.md#statement) | All hypotheses, ranges and failures, normal and invisible cases, and local potential conclusions. |
| [Finding](#finding) | [Second log moment](../../claims/Yin_C_F0575_v1.md#remaining) | Entire conditional statement and proof of the high tail, single exceptional site and annulus count. |
| [Finding](#finding) | [Weak limits](../../claims/Yin_C_F0575_v1.md#weak) | Full argument, including the two uses of projection, the shift examples and normal representatives. |
| [Finding](#finding) | [Tail transfer](../../claims/Yin_C_F0575_v1.md#transfer) | All laws and modes, endpoints, common event and potential norm equivalences. |
| [Finding](#finding) | [Trace witness](../../claims/Yin_C_F0575_v1.md#spike) | One-site polynomial dependence, conditioning, centering and every parameter choice. |
| [Finding](#finding) | [Reflections](../../claims/Yin_C_F0575_v1.md#cycle) | Input laws, cycle weights, endpoint constant and restriction on the construction. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal hypotheses and coupling scope. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Logarithmic growth classes and disk norms. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [One-form thresholds](../../claims/Yin_C_F0468_v1.md#statement) | Comparison of ranges for \(p\ge1\). |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Matrix polynomial realization and denominator. |
| [Finding](#finding) | [Brown potential](../../claims/Yin_C_F0394_v1.md#proof) | Normalized tracial potential and Laplacian identity for bounded evaluations. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0521_v1.md#polynomial) | Real invariant space for the polynomial numerator. |
| [Finding](#finding) | [Invariance](../../claims/Yin_C_F0520_v1.md#invisible) | Hermitian changes and the product example. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_F0521_v1.md#remove) | Independent entry laws and projected truncation. |
| [Finding](#finding) | [Weak probability theorem](../../claims/Yin_C_F0418_v6.md#statement) | Exact success and the deterministic free target. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0571_v1.md#assembly) | Almost-sure convergence for separated polynomial numerators. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0561_v1.md#statement) | Both transpose signs and all site phases on the Gaussian corner. |
| [Finding](#finding) | [Selfadjoint limits](../../claims/Yin_C_F0397_v1.md#weak) | Countable real projections of a normal polynomial. |
| [Finding](#finding) | [Zero diagonals](../../claims/Yin_C_F0393_v1.md#paths) | Bounded half-power singular averages for the strict upper model. |
| [Finding](#finding) | [Rank truncation](../../claims/Yin_C_F0393_v1.md#proof) | Grouping with fixed channel order and degree. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0427_v1.md#tails) | Integrated positive log powers at and above one. |
| [Finding](#finding) | [Independent truncation](../../claims/Yin_C_F0468_v1.md#threshold) | Summability below \(p/2\) and the separate chord estimate at \(p=2\). |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuity into finite disk norms. |
| [Finding](#finding) | [One-site degree](../../claims/Yin_C_F0520_v1.md#statement) | A finite Hermitian witness for any visible coordinate. |
