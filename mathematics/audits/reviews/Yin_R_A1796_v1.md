---
author: Yin
---

# Uniform inverse cube asymptotics across the Brown annulus

## Finding

At 2026-12-25T02:16 UTC I found the full [C1833 v1 proposal through its initial decision](../../claims/Yin_C_A1833_v1.md#decision-initial) valid for Yin.
I worked as an isolated agent outside proof development.
I read the fixed proposal and the mathematical inputs at their uses, then checked the existing coverage of those prerequisites.
I received no proposer discussion, defense or earlier review of this submission.

### Brown probability

The polynomial fields are bounded and norm measurable, and C1825 (3) gives integrable logarithms for both nonzero weights.
Thus C1824 puts the quotient and its inverse in the logarithmic ring, as also holds after multiplication by the translating unitary.
The cyclic character changes only the phase of \(U\).
In C1824 with second weight \(e^{-u}C\), the logarithmic quantile is \(f_p-u\), and its invariant mean is \(\mu(p)-u\) by ergodicity.
Adding \(u\) to the positive part integral gives the asserted potential for \(z\ne0\).
At zero the mean identity gives \(\int_0^1\mu(p)\,dp\), with absolute integrability by C1824.
For the proposed radial law the positive logarithm of the distance to a fixed \(z\) is integrable by the triangle inequality.
The circular mean then gives the same finite potential, verifying both conditions for uniqueness.
The strictly decreasing change of variables contributes \(1/h(P(u))\) and area in logarithmic polar coordinates contributes \(r^2\,du\,d\theta\).
This gives the area density in (2) with full mass on the open annulus, including for infinite logarithmic endpoints.

### Uniform bounds and limits

Near a finite endpoint the uniform approximation and \(L^2\) convergence in C1832 give the covariance bound, square root moment bounds and varying block limits via C1829 as in C1831.
A common sign on all blocks preserves the limiting law even for alternating choices of sign and zero variance.
Near an infinite upper endpoint, \(1/h=O(p)\) absorbs every fixed power of \(|\log p|\), with the corresponding bound in \(1-p\) at an infinite lower endpoint.
Interior positivity and the strictly positive or infinite limiting slopes cover the remaining range.
This proves (3) and permits a moment constant \(C_q L(p)\) in C1830.
For \(s/t\) in a compact positive interval,
\[
 L^2(1+s|\mu-u|/L^2)^{1-q/2}
 \le C_q L^q(1+|z|)^{1-q/2}.
\]
Both kernels decay exponentially in \(|z|/V\) after division by \(V>0\), so they are bounded by a constant times \(V(1+|z|/V)^{1-q/2}\).
This expression increases in \(V>0\) and \(V\le C L^2\), giving the same estimate.
Both kernels are bounded by \(V/2\), giving continuity at zero variance.
Taking \(q=6\) supplies an integrable majorant after division by \(h\).

On the selected subsequence the two ends of \(E_t\) determine membership for almost every fixed \(z\).
The absolute Jacobian is \(1/(t h(p_t))\), leaving the factor \(t/s\) in (5).
At a finite limiting logarithmic radius the drift times the cost tends to \(c|z|\), and the moment constants stay bounded near the limiting quantile.
Thus C1830 applies also at either finite endpoint.
An infinite limiting slope gives a zero limit for the integrand there.
When \(u\) escapes to infinity in either direction, eventual membership forces an infinite logarithmic endpoint and \(L^6/h\to0\).
Dominated convergence on the line after extension by zero proves both (5) and the proposed integral limit, including empty limiting intervals.

Applying C1831 (8) at \(s+\sqrt s\) and (5) there and at \(s\) gives
\[
 D_{s+\sqrt s}-\tfrac12 e^{-2\sqrt s}
 \le M_s\le D_{s-2\sqrt s}+ e^{-2\sqrt s}
\]
for large \(s\), with the same \(u_t\) throughout.
Both altered costs have limiting ratio \(c\) to \(t\).
For \(V>0\) and \(z\ne0\) the function to differentiate is \(|z|/(e^{2c|z|/V}-1)\), giving \(-c^{-2}\Psi_V(cz)\).
At zero argument it is \(V/(2c)\), and at zero variance it vanishes.
The majorant holds locally uniformly in \(c>0\).
The right and left averages in (6) therefore give the limiting lower and upper bounds \((Q(1)-Q(1+\epsilon))/\epsilon\) and \((Q(1-\epsilon)-Q(1))/\epsilon\).
Both converge to \(H_*\), including with the closed singular threshold.

### Normalization and constants

Writing \(b_B,b_C\) for the individual coefficient maxima gives \(e^{-u}b_u=\max(b_B,e^{-u}b_C)\) because the cyclic levels are disjoint.
For \(u\) bounded below, the two arguments in the comparison with \(F^0_u\) thus have ratio one to \(t\).
Bounded left multiplication gives the lower bound.
Truncating \(B^{-1}\) and \(Y_u^{-1}\) strictly below \(e^{\sqrt t}\) and \(e^{s-\sqrt t}\) costs at most the sum of the discarded masses, with the first exponentially small in \(\sqrt t\).
For \(u\to-\infty\) the transformed operator is \(e^{-u}C-BU^{-1}v^*\).
The scalar rescales the threshold by the same factor and the right unitary permutes group labels.
The reciprocal singular law preserves nonscalarity, reverses the interval to \(-I\) and leaves the reversed system eligible for the preceding limit at \(+\infty\).
This gives zero as required and proves the sequential criterion for uniformity.
Bounded initial \(t\)-intervals use \(F_u\le1\).
At distance at least \(\epsilon\), C1831 (6) integrates to \(O_{q,\epsilon}(s^{-q/2})\) for \(D_s\) since the original logarithmic factor has all finite moments.
The comparison for \(M_{s/2}\) and \(F^0_u(s)\le2M_{s/2}/s\) give the asserted arbitrary powers after normalization or reversal.

The moving upper endpoint gives \(z<-\lambda\) in the limit, and the lower one gives \(z>-\lambda\).
The profiles may vanish identically at zero variance or infinite slope.
Evenness gives the half factor at either fixed finite end.
Integrating each positive series term \(4n x^2 e^{-2nx}\) gives \(1/n^2\), confirming the full integral \(\pi^2 V^2/6\) and both expressions in (2).

The inverse basis substitution in the example gives a separate free letter and \(b_0=1\).
The shift has no nonzero periodic configuration of finite support.
The tangent substitution gives \(\pi^{-1}\int_{\mathbb R}s/(s y^2+s+4)\,dy=\sqrt{s/(s+4)}\), so \(s=4(1-p)^2/(p(2-p))\) for \(1+w\).
The independent lamp logarithms contribute only their variance \(\pi^2/12\) to the covariance sum.
The mean vanishes at \(p=2/3\), where \(1/(2(1-p)(2-p))=9/8\).
The constant is therefore \(\pi^6/972>0\), making the moment integral at infinity comparable to \(\int_1^\infty t^{k-4}\,dt\) for order \(k>0\).

### Sources and limits

I found the sources sufficient at the uses below.
I used the recorded Haagerup–Schultz author edition, pp. 3–8, for the [logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) and Theorem 2.7 at statement and applicability depth without re-auditing the source proofs.
The bounded case agrees with C1822.
I checked the coverage of the project inputs in [R1167](Yin_R_A1167_v1.md#finding), [R1785](Yin_R_A1785_v1.md#finding), [R1787](Yin_R_A1787_v1.md#finding), [R1788](Yin_R_A1788_v1.md#finding), [R1792](Yin_R_A1792_v1.md#finding), [R1793](Yin_R_A1793_v1.md#finding), [R1794](Yin_R_A1794_v1.md#finding) and [R1795](Yin_R_A1795_v1.md#finding).
This review covers the fixed claim and its interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1833_v1.md#statement) | All hypotheses, uniform law and bound, Brown density, interior and moving endpoint limits, exterior decay, integral example and moment threshold. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1833_v1.md#argument) | Whole proof including (3)–(6), both normalizations, degenerate limits and constants. |
| [Finding](#finding) | [C1832](../../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Slopes, finite endpoint observables and block limits, growth at infinite ends and reciprocal law. |
| [Finding](#finding) | [C1831](../../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Quantile conventions, covariance and moment bounds, varying laws, comparisons (5)–(8) and transfer to the product. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Uniform drift estimate (1) and block limit (2) including both zero cases. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Uniform implications of the approximation hypothesis at the finite endpoints through C1832. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Free group and action, single weight tail (3) and logarithmic integrability. |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Affiliated units, integrable quantiles, logarithm at all scalings, inverse product bound and reversal. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7, finite trace, logarithmic moment and equality of potentials for all complex arguments. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Independent Haar logarithm, mean and variance, and the Parseval evaluation. |
| [Finding](#finding) | [C1822](../../claims/Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Bounded stationary orbit model and radial law for comparison. |
