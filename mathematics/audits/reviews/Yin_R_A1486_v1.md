---
author: Yin
---
# Polynomial tests with more roots in a fiber than the degree of the test

## Finding

On 2026-12-24T01:02 UTC an isolated agent for Yin independently checked [C1527 v1 through its initial decision](../../claims/Yin_C_A1527_v1.md#decision-initial).
The agent had no role in developing the proof and received only the fixed proposal, its mathematical prerequisites and applicable review instructions, without development dialogue, defenses or prior findings on the proposal.
Both assertions and the linear example pass at the stated scope.

The monic fiber polynomial has exactly \(m\) roots with multiplicity, uniformly bounded at each fixed time as the phase varies.
Continuity of the multiset gives a Borel probability even at collisions.
The [circle calculation](../../claims/Yin_C_A1519_v1.md#circular-means) applied to the product over the roots gives (2), including equality of the two moduli.
They cannot both vanish, and the normalized time-zero kernel is zero for all sufficiently large \(|w|\).
The slopes are bounded by \(1/m\).
Off the zeros of \(p\), subtracting \(t/m\) leaves
\[
        \max\{\log|w|-t/m,\ m^{-1}\log|p(w)|\}.
\]
At a zero the slope vanishes and the kernel stays at \(\log|w|\), finite even at a multiple zero.
This gives \(\log|b/a|\) at \(-b/a\) in the example and also covers nonzero constant polynomials.
The time-zero upper bound after normalization permits decreasing convergence even when the reduced integral is minus infinite.

In [C1524](../../claims/Yin_C_A1524_v1.md#successive-limits) the bounded comparisons at zero make the axial \(q\) independent of the remaining tests.
Dividing the slice upper bound by time gives \(-q_{p,m}(u)\le -q\), the sign needed for (9).
The Lipschitz bound extends the scaled directional inequalities to real directions and bounds \(a_{\mathbf p}(t,s')-qt\) by \(\sum_{i>1}D_i s_i\).
Testing \(Rt\) at \(Rs'\) in the infimum gives the reverse limiting inequality in (10).
The [closure properties](../../claims/Yin_C_A1519_v1.md#statement) apply to the compact averages and decreasing integer-time sequence, including identically minus infinite slices.
The finite integral after induction forces the averaged slice to have the same axial slope.
The weights, including any residual weight at infinity, thus give the stated total cost.

For [C1525](../../claims/Yin_C_A1525_v1.md#realizing-one-integral-direction) a power of order \(r\le d_i\) introduces no exponent below \(-rv_i\), also when \(v_i=0\).
The cleared rectangular sections have Gaussian integer coefficients.
The corner sections inherit their positive singular laws through the fixed partial isometry.
Every possible root determines the Haar phase since zero is impossible, and \(xp'-mp\) has only finitely many zeros.
Thus the laws are atomless and the evaluation similarities exist almost everywhere for each fixed nonzero section parameter.
The phase in \(p(x)=u_i\xi^{v_i}x^m\) gives time \(tv_i\) for \(|\xi|=e^{-t}\).
With total matrix size \(M\), the trace on the corner is \(Mh\), so the logarithm is \(M f_{\mathbf p}(tv)-Mh\,a t\).
Fiberwise multiplicativity and clipping on the original bounded matrices require no uniform inverse estimate.
Full rank at one and nonnegative section logarithms therefore give the corrected slope parameter \(\alpha/M-ha\) by [C1514 (1)](../../claims/Yin_C_A1514_v1.md#statement).

Every test value is finite, so the marginal lower bounds exclude atoms.
Reflection preserves the root value, the weights and the costs.
In the [alternating product](../../claims/Yin_C_A1525_v1.md#removing-the-corner) the two degrees sum to at most \((2j+1)d_i\).
The equal-rank product bound and division by \(2j+1\) remove the fixed outside factors, leaving the claimed bound at equal ranks, including the arbitrarily small cost conclusion.
Rank zero is immediate.

I found no missing source input in the extension.
I used the established prerequisites of C1524 and C1525 at their invoked interfaces, including [logarithmic multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms), without a fresh audit of the original source proofs or a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1527_v1.md#statement) | Both extensions, the weight constraint, values at roots and the linear example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1527_v1.md#argument) | Entire proof from the fiber kernel through the directional sections and rectangular transfer. |
| [Finding](#finding) | [C1524](../../claims/Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Hypotheses, signed slopes, successive limits and final integration for mixed lists. |
| [Finding](#finding) | [C1525](../../claims/Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Arithmetic and rank hypotheses, projection to the corner, trace and slope normalizations, reflection and equal-rank transfer. |
