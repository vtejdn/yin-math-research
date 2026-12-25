---
author: Yin
---

# Inverse square singular tails and the limit under a small change of scale

## Finding

At 2026-12-25T02:08 UTC I independently checked the full [C1831 v1 proposal through its initial decision](../../claims/Yin_C_A1831_v1.md#decision-initial) for Yin.
I find the statement, proof and sharpness example valid.
I worked in isolation as an agent outside proof development.
I read the fixed proposal, then the mathematical inputs and their applicable review coverage at the uses below.
I received no proposer discussion, defense or earlier review of this submission.

### Uniformity at each quantile

Haar invariance and the Fourier orbit criterion give exactly the ergodicity required for the conditional mean.
The finite word spans give norm measurable bounded fields, and the separate free letter and trace have the [crossed product conventions](../../claims/Yin_C_A1822_v1.md#statement) required by C1824.
C1825 (3) supplies integrable logarithms for the nonzero weights.
Its proof controls the coefficient maxima after separate normalization.
On each fiber where both maxima are positive, dividing each weight by its maximum gives the uniform inverse tail bounds used here.
The exceptional null set does not depend on \(p\).
Truncating the unbounded factor of either quotient at height \(R\) leaves norm \(O(R)\) and loses at most the discarded singular mass.
Thus both tails of the singular logarithm decay exponentially on the normalized fibers.
The logistic sum has the same type of bound, so its decreasing quantile lies between \(-K(1+|\log(1-p)|)\) and \(K(1+|\log p|)\).
Subtracting \(\lambda(p)\) and undoing the fiber scaling gives (3).
Global coefficient scales add only constants and translating characters give phases, so centering removes their effects.

At fixed \(p\) the scaled thresholds in C1825 (5) remain arbitrary real thresholds.
Integrating over \([-D,D]\) and using the bound \(2D\) on differences gives the asserted \(q\)-th power estimate.
The kernel of C1801 has mean displacement \(O_r(M^{-1})\) and its pullback uses only the common box, even for dependent or zero labels.
The total error before centering is \(O_q(M^{-1}+D M^{-1/q})=O_q(M^{-1/(2q)})\).
This verifies the uniform hypotheses of C1829 for \(g_p/L_p\) at every required order.
The covariance sum gains exactly \(L_p^2\) on rescaling, and the block norm gains \(L_p\).
On compact interior \(p\)-intervals (3) provides a common square integrable majorant for the separately normalized functions.
Strict resolvent monotonicity therefore gives the \(L^2\) continuity needed for C1829 with fixed labels.
Taking \(n=\lfloor\delta t^2\rfloor\) in its disjoint unit intervals gives the factor \(\sqrt n/t\to\sqrt\delta\).
The joint Gaussian law is unchanged by a common sign, including at zero variance.

### Drift and recovery of the mass

At fixed \(p\) the increment \(f_p-u\) has mean \(\mu(p)-u\).
The [run optimum](../../claims/Yin_C_A1823_v1.md#statement) agrees with the disjoint interval optimum because adjacent intervals can be merged.
For positive mean, complementation subtracts the full sum and changes the penalty by at most \(s\) at length \(N\).
After division by \(N\) and expectation the discrepancy vanishes, leaving drift \(-|\mu(p)-u|\) for the signed centered process.
The finite optima per site are dominated in expectation by \(\mathbb E_x|f_p-u|\), integrable in \(p\).
This verifies (5) with precisely the logarithm subtracted there.
C1830 applies with moment constant \(C_q L_p\), yielding (6) after absorption of fixed factors in the drift bound.
Near any interior \(p_0\) the moment constant stays bounded, giving (7) for the varying laws.

For (8) the excess of \(\frac12\log(1+e^{2w})\) over \((w+h)_+\) is maximal at \(w=-h\).
Its value is at most \(\frac12 e^{-2h}\).
The integrated tail equals the mean of \(w_+\), including with the closed threshold convention.
Since \(L_p^2\) is integrable, (5) and (6) give \(J_s(u)=O(s^{-1})\) uniformly in \(u\).
Monotonicity then gives the claimed order for the quotient.
Reversal puts a weight attaining \(b\) first without changing the box or periodicity hypothesis.
The inverse product comparison of C1824 permits distinct thresholds by truncating each factor strictly below its own threshold and taking limits.
This proves (1), with C1825 (3) alone sufficient for one weight.
The positive logarithm is bounded by the fixed support bound after division by \(b\), and the negative logarithm has uniformly bounded moments of every order below two, giving uniform integrability at each smaller order.

For \(s/t\to c>0\), (6) bounds \(tD_s(u_t,p)\) by a constant times \(L_p^2\) and forces pointwise decay where \(\mu(p)\ne0\).
On the zero set the scaled drift tends to \(c|a|\).
With \(h=\sqrt s\), the lower and upper bounds on \(M_s(u_t)\) use \(D_{s+h}(u_t)\) and \(D_{s-2h}(u_t)\), respectively, up to exponentially small errors.
Both costs have the same limiting ratio to \(t\).
For \(V>0\) and \(a\ne0\) differentiation of \(|a|/(e^{2c|a|/V}-1)\) gives \(-a^2/(2V\sinh^2(c|a|/V))\).
At \(a=0\) the derivative is \(-V/(2c^2)\), and for \(V=0\) it vanishes.
On compact positive \(c\)-intervals the absolute derivative is bounded by \(V(p)/(2c^2)\), hence by an integrable multiple of \(L_p^2\).
The two difference quotients keep \(u_t\) fixed across each averaging interval, so monotonicity recovers \(-Q'(c)\) even at atoms.
The two cyclic levels are distinct, hence \(b_t\) stays bounded above and away from zero.
Both shifted arguments for the quotient have ratio one to \(t\), and C1825 (3) makes the loss from the left factor \(o(t^{-2})\).

### Scalar case and limits of the review

For scalar weights the exponent of \(v\) follows the cyclic exponent term by term in every moment of the square.
Only exponent zero contributes, proving the equality of the bounded singular laws.
The scalar resolvent gives the stated \(p\)-independent logarithm.
For moving lamps the covariance sum reduces to the finite sum of C1216, where the fixed threshold rescaling does not alter the leading constant.
In the example one label and zero padding suffice, the shifted Haar coordinates are independent, and the sign change from the logarithm in C1216 preserves its mean zero and variance \(\pi^2/12\).
The limit \(\pi^2/24\) forces divergence of the second moment by tail integration.

I found no unresolved dependency at the invoked interfaces.
I did not reaudit the entire predecessor chain or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1831_v1.md#statement) | All hypotheses, uniform bound, moment threshold, continuity, covariance sum, fixed and varying scale limits and degeneracies. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1831_v1.md#argument) | Whole proof, including (3)–(8), the two spectral comparisons, scalar reduction and sharpness example. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Group setting, coefficient maxima, uniform fiber and integrated bounds in the proof of (3), and single-level translation test (5). |
| [Finding](#finding) | [C1801](../../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Image subgroup kernel, Fourier support and mean displacement. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Approximation hypothesis, absolute covariance sums, moment bounds, variance continuity and joint block limits for varying observables. |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Field hypotheses, logistic quantile, integrability, logarithm and interval comparison (2), reversal and inverse products. |
| [Finding](#finding) | [C1830](../../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Cost and drift conventions, bound (1) and varying-law limit (2) including both zero cases. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Moving lamp comparison and the independent Haar logarithm used to test sharpness. |
