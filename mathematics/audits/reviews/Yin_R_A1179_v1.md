---
author: Yin
---
# Independent review of the limiting amplitude and conditional wreath depth

## Finding

At 2026-12-22T04:48 UTC I found that the [argument of C1229 v1](../../claims/Yin_C_A1229_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1229_v1.md#statement) through (4) at Git blob `ffa934df0ca7386bcdf4b3e7284c707315efe717`.
The conclusions concern the iterated lamps and the specified mixture of their laws.
I make no Task completion assessment.

I reviewed the proof for Yin in a separate Codex context with no role in its development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my findings from the statement, argument and mathematical inputs before reading the assessment decisions and earlier reviews.

### Input estimates and the transition

The lamps, trace and strict tails agree with [C1226](../../claims/Yin_C_A1226_v1.md#statement).
I checked its compact slope bounds, walk estimates, truncation, expansions and exterior estimates, including the use of [C1223](../../claims/Yin_C_A1223_v1.md#upper-estimates-by-powers).
I checked the [stationary construction](../../claims/Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) and the [power tests](../../claims/Yin_C_A1220_v1.md#tests-by-powers) underlying those estimates.
The unchanged inputs have the coverage recorded in [R1176](Yin_R_A1176_v1.md#finding), [R1175](Yin_R_A1175_v1.md#finding) and [R1172](Yin_R_A1172_v1.md#finding).
Restoring each initial selector and omitting the appended decision reproduced the corresponding reviewed blob.
The beta and gamma identities apply at positive arguments within the [source scope of R1176](Yin_R_A1176_v1.md#input-and-source-scope).

For \(s/(n+1)\in V\), the ratios at depth \(n\) after shifts up to \(2L\) stay inside \(V'\) for large \(n\).
In (5) the slope correction contributes \(v\gamma'(v)\log n/n\) to \(\Lambda(a)\), canceling the derivative of the moving exponent in the depth difference.
The change from \(t\) to \(t+3\log t\) costs at most \(3(\log t)F_{n+1}(t)\).
Since \(t F_{n+1}(t)\asymp\rho_n(s)\) and \(v-I(v)\) has positive minimum, both smoothing errors in (6) are exponentially small relative to \(\rho_n(s)\).

In the positive-part test, integrating the contribution from \(q<ty\) costs at most \(\mathbb E (Z_n)_+^2/(2t)\).
The other contribution requires \(q/t\ge e^{-\delta}\).
The portion of the integral over \(z<e^{-L}\) divided by \(\rho_n(s)\) is \(O(n^{\gamma(v)}e^{-(1-u)L})\), uniformly negligible for large \(K_0\).
Thus (6) forces a positive lower bound on the probability of \(X\le\delta\), which survives conditioning.
The beta density then gives the required interval of uniformly positive density for \(T\).

### Moment tests and change of law

At \(b=a+h\) the additional factors in the integral are \(1+h/a\) and \(Q^h(1-z)^h=e^{-hH}\), where \(Q=q/t\).
All three powers satisfy the truncation condition of C1226 (9), which also handles \(q=0\).
The relative truncation error is \(O(n^{-12+\gamma(v)})\).
Even the weaker error in (8) costs only \(O(n^{-6})\) in the second difference.
The exponential moment of \(H\) and boundedness of \(A\) control the fourth derivative uniformly, giving the stated \(O(n^{-4})\) Taylor error.

By (7), \(\|A-U\|_2=O(1/n)\) under the conditioned law.
The covariances of \(A\) with \(H,H^2\) therefore cost \(O(\Delta+1/n)\).
Independence of \(X\) from the conditioned beta variable permits subtraction of the variances.
The leading variance of \(T\) is
\[
 a^{-2}+g''(1-a)-g''(a)=\Lambda''(a)-2g''(1+a).
\]
Together with the mean \(\Lambda'(a)\) this gives exactly the second moment in (9) after replacing \(a\) by \(u\) at cost \(O(\log n/n)\).
The remaining covariance with \(T^2\) costs \(O(\Delta)\), verifying the cancellation in (10).

The selected interval has uniformly positive mass and its mean differs from \(x\) by at least \(r\).
The mixing probability is \(O(|\mu-x|)\) and its complement is uniformly positive.
Hence \(J\) stays in a fixed compact positive interval with \(|J-1|=O(|\mu-x|)\).
Both powers \(2,-2\) gain a fixed multiple of \(\Delta^2\) by strict curvature on \([c_0,C_0]\).
Since \(b-1=2/(p-2)\) in the Hölder estimate and \(\mathbb E_1 J=1\), the loss in that estimate has coefficient \(O(1/p)\) on \(\Delta^2\).
One fixed \(p\) suffices for both signs under the same centered transition.

### Coupling and convergence

Centering and nondegeneracy at each depth give positive probability to a strictly positive increment bounded away from zero.
Past runs of every finite length occur almost surely, so the measurable finite iterations stabilize for every finite threshold.
The prescribed extension of the transition preserves centering, exponential tails and the uniform component.

Until the first visit to distance at most \(K\), independent noises give a uniformly positive conditional variance of their difference.
In the square-root expansion the negative term of relative order \(d^{-2}\) dominates the uniform remainder, including the exponentially small tail.
Division by \(\sqrt{j-1}\) cancels the contraction exactly, yielding (12) by bounded stopping.
The inward moves reduce the distance by at least \(r/2\) or bring it within \(r\), where the common mass is at least \(\epsilon_0/2\).
After a trial the square-root moment is uniformly bounded given the states at the visit.
Applying (12) with the failure indicator therefore controls the joint event of failure and late return without dividing by the failure probability.
For each fixed number of trials the probability of insufficient steps on surviving paths tends to zero.
The geometric bound then gives coupling by any fixed depth with probability tending to one.
For unequal starts the additional mean square change of ratio is bounded by \(C\sum_{j>n}(j-1)^{-2}=O(1/n)\), giving the same total variation limit and consistent laws.

The second moment about the starting ratio at depth \(j\) is \(O(1/j)\).
Thus the fourth moment increments sum to \(O(m^{-2})\) in (13), including the term with the conditional third moment of the noise.
For interior \(v\) this makes errors outside \(V\) summable under both the limiting laws and the indicated deterministic starts.
Consistency and the identity \(|z|=2z_+-z\) give (14).
The complement of the \(n^{-1/4}\) ratio window has probability \(O(1/n)\), and on the window convergence of the fixed-depth averages is uniform by the sequential coupling result.
Taking \(n\) and then \(m\) to infinity gives concentration in mean for both powers.
Their boundedness and pointwise product one force reciprocal limits.
Consequently their two deterministic upper bounds squeeze \(U_n(s_n)\) to a positive limit whenever \(s_n/n\) tends to a point in the interior of \(V\).
The diagonal and compactness arguments give continuity and local uniformity independently of the extension.

### Tail and depth constants

For fixed \(b>1\) the two monotone averages bound \(tF_n(t)/R_n(t)\) in the limit by \((1-b^{-a})/(b-1)\) from below and \((b^a-1)/(1-1/b)\) from above.
Both approach \(a\) uniformly on compact slope intervals, including for laws with atoms.
The Gaussian integral in (15) contributes \(\sqrt{2\pi D_a n}\) before the factor \(n^{-\beta(a)}\).
Integration at fixed \(W_n\) gives the prefactor \(a(1+a)\) in (2).

For the mixed law the depth mesh contributes \(\sqrt s\) and the Gaussian integral contributes \(\sqrt{2\pi D_a/v^3}\).
Thus the power of \(v\) is \(\beta(a)-\theta-3/2=-1-\theta-\kappa(a)\).
The bounds at C1226 (17) dominate both central sums, and the exterior separation by a multiple of \(s+n\) survives the shift by \(-\log 2\) in the bound for \(t F_n(t)\).
This covers depth zero, finite changes in the probabilities and every fixed real \(\theta\).
Replacing \(t\) by \(bt\) changes the normalized depth on bounded intervals by \(o(1)\).
The tail ratio tends to \(b^{-1-a}\), so the joint probabilities on depth intervals and upper rays factor as claimed in (4).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1229_v1.md#statement) | All hypotheses and (1)–(4), including local uniformity, the positive continuous amplitude, moment and mixture constants and the independent conditional limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1229_v1.md#argument) | Whole argument from normalization through the three tests, change of law, coupling, concentration, integration and depth summation. |
| [Finding](#finding) | [C1226](../../claims/Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | Uniform bounds (1), power estimates, stationary tests, truncation and local expansions (4)–(12), beta and gamma identities, Gaussian and exterior bounds at (17). |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Construction of the stationary position from past increments and applicability to measurable kernels for the iterated lamps. |
