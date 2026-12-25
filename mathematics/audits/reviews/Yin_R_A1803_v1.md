---
author: Yin
---

# Review of the polynomial factor and the zero drift limit in C1840

## Finding

At 2026-12-25T02:51 UTC I independently checked the full statement and argument of [C1840 v1 through its initial decision](../../claims/Yin_C_A1840_v1.md#decision-initial) for Yin.
I worked as a separate agent outside proof development, with the fixed proposal, its mathematical inputs and the applicable rules.
I saw no development dialogue, author defense or earlier review of this proposal.
The proof passes at the stated scope, including the distinction between uniform estimates and the limit for each fixed operator.

### The factor and the two estimates

The approximation in C1831 before centering applies to \(f-a\) with \(a=\log(b_C/b_B)\) for the two individual coefficient maxima.
The phase factors disappear in the resolvent and \(L_p\) has every finite moment.
Projection onto \(P\) therefore retains only frequencies in \(\Lambda\cap P\).
Taking a common multiple of the periods in the annihilators of a finite generating set and the maximum exponent gives the stated recurrence.
Its leading and constant coefficients are units, so finitely many consecutive translates generate the entire invariant subgroup in both time directions.
Evaluation on a basis has Haar law by orthogonality, also allowing the trivial subgroup.

I checked summability on the product space using the [common time patterns in C1839](../../claims/Yin_C_A1839_v1.md#conditional-cumulants).
At dyadic difference indices \(u,w\), the possible covariance lags belong to a set independent of \(p\) of size polynomial in \(1+\max(u,w)\).
For integer \(s\ge1\) each such term after invariant projection has \(L^s(x,p)\) norm bounded by a constant times \(\|L_p^2\|_{L^s(p)}2^{-c_{2s}(u+w)}\) by Hölder and contraction.
This yields summability of the norms even after integration in \(p\).

The finite optimum is a maximum of affine functions, and projection commutes with the shift.
The empty and full choices give the lower bound after dividing by length and taking the limit.
Splitting the cost leaves the centered remainder with the fourth moment bound of C1839, giving (1).
After the unitary interchange if needed and common normalization, \(1\le\|B\|\le C_{r,l,d}\) by the coefficient and support bounds.
C1824 gives \(\ell(Y)=\mathbb E(\mu)_+\), so both comparisons in (4) have the same subtraction.
The lower product bound controls \(M(t/2)\) by the integrated tail starting at \(t/2-\log\|B\|\ge t/4\) for large \(t\).
For the reverse bound the successive scales \(t/2,t/4,t/8,t/16\) leave a cost error of order \(t^{-2}\) in the tail.
Integration requires \(\rho>1\) and this error permits \(\rho\le2\).

### Periods and the limiting coefficient

A nonzero periodic frequency has square-free minimal polynomial dividing \(x^m-1\) for some \(m\).
Thus the orbit count in C1826 is uniform in \(m\), and the zero frequency vanishes on centering.
C1790 then gives a squared norm of order at most \(n\), sufficient for C1824 (4) with the squared logarithm.
For periodic \(h\) the centered complete cycles vanish, leaving at most \(2m\|h-a\|_q\) in norm.
Complementing runs on positive drift costs at most \(t\) per finite sample in the comparison and removes the positive mean after normalization.
This gives the stronger bound with period dependence.

Multiplication by an invariant indicator preserves centering of \(G\).
On drift bounded away from zero C1830 gives a vanishing scaled gain, while on small nonzero drift the eighth moment gives the stated probability factor of power \(1/4\) after squaring.
On zero drift the indicator is measurable on the conditioning factor, so C1839 applies to the restricted block laws with the complementary mass placed at zero.
The periodic remainder divided by \(t\) tends to zero and the block length divided by \(t^2\) tends to \(\delta\).
The common random scale in the comparison sequence preserves these joint limits.
Conditionally its gain is dominated after scaling by \(C V_0/c\), including zero variance, and its unconditional fourth moment estimate uses only \(\mathbb E V_0^2<\infty\).
For fixed block parameters the optimum has at most linear growth in the normalized sums, giving uniform integrability.
C1830 (6) then gives the two stated errors, which vanish in the indicated order of limits.

Writing \(A=\mathbb E V_0/2\), the sublinear shifts in (4) preserve \(tM(t)\to A\).
The forward and backward averages bound the lower and upper limits of \(t^2 F_Y^0(t)\) by \(A/(1+\epsilon)\) and \(A/(1-\epsilon)\), respectively.
The product shifts preserve the result, also for \(A=0\).
For scalar weights the zero total exponent of \(U\) in each surviving moment cancels the extra letter.

### Sources and limits

The cited project results supply the required interfaces at the scopes below.
I found no missing source for a substantive step.
I used those proved inputs without reauditing their full proof chains or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1840_v1.md#statement) | All hypotheses, (1)–(3), torus reduction, periodic variants and scalar case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1840_v1.md#argument) | Entire proof including uniformity, zero drift mixture and recovery of the singular tail. |
| [Finding](#finding) | [C1839](../../claims/Yin_C_A1839_v1.md#decision-reviewed-conditional-blocks) | Projection, common covariance patterns, moments and conditional Gaussian blocks. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Approximation before ergodicity, cutoff and product comparisons, scalar cancellation. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Group model, normalization, individual power tails and translation bound. |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Quotient, logarithmic subtraction, interval comparison and variance bound. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Drift, finite length error, conditional comparison law and block inequalities. |
| [Finding](#finding) | [C1826](../../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Uniform count in the periodic case. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Centered estimate (7) with incomplete cycles. |
