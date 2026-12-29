---
author: Yin
---

# Linear trace penalties for finite free sums and balanced families of projections

## Finding

At 2026-12-29T19:48 UTC I found the full [statement](../../claims/Yin_C_A2430_v1.md#statement) proved by the [argument](../../claims/Yin_C_A2430_v1.md#argument) through the initial decision, Git blob `6aa75042f5c70ceb1938972429c032420401f122`.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed proposal, the cited mathematical inputs at their stated scopes and the A0006 v2 contract, without proposer discussion, defenses or prior reviews of this proposal.

For \(A\ge aI>0\), the clipping direction is supported where the current trial is at least \(\|D^{-1}\|I\), so the compression of the logarithmic gradient there is at most that of \(D\).
Normality of the affine tangents gives upper semicontinuity on the weak star compact interval.
The second derivative gives uniform strict concavity there in the trace norm of order two.
Testing the two optimality inequalities against each other therefore gives the stated Lipschitz bound, and the two trial comparisons give the gradient even when the maximizer has a kernel.
The positive slack annihilates the maximizer by faithfulness.
Consequently \((B+J)B=B=B(B+J)\), with \(J\ge I\) on the kernel of \(B\).
This proves the positive part formula in (3), whose upper estimate uses scalar functional calculus for \(J\) followed by inverse order.

The right side of (4) compresses to at most \(-I/2\) below the lower cutoff and at least \((m-1-m/3)I\) above the upper cutoff.
The clipping direction commutes with \(D\), so the strict improvements survive conjugation in the trace pairing.
On the clipped interval the operator norm bound on the gradient permits a common descent step in the larger interval, where the Lipschitz estimate controls the quadratic error.
Hence \(R=(m-1)I-\sum_i B_i\) tends to zero in \(\|\cdot\|_2\) along every clipped minimizing sequence.
With \(p_i\) the kernel projection of \(B_i\), one has
\[
 (m-1)\eta\sqrt{\tau(p_i)}\le \|p_i R p_i\|_2\le\|R\|_2 .
\]
The uniformly bounded defect \(B_i+J_i-I\) is supported on \(p_i\), so undoing the bounded congruence gives the first residual in (5).
Summing the first residual over \(j\ne i\) and using \(\sum_j H_j=(m-1)D^{-1}+o_2(1)\) from (4) gives the second.

The comparison factor from C1816 survives summing the \(m-1\) outputs.
After one iteration the order interval has finite diameter and the contraction is uniform, with immediate convergence for \(a=b\).
For each fixed iterate, inverse differences control the accumulated residual in \(\|\cdot\|_2\) even from singular starting trials.
Uniform norm convergence of the iterates implies uniform convergence in \(\|\cdot\|_2\) since the trace is finite.
For every fixed iteration count, the upper limit of the original trials' distances to the fixed point is thus bounded by the uniform error at that count.
Letting the count increase proves convergence without compactness in that norm.
C2425 (2)–(3) identify the fixed point, so (5) and continuity of inversion on the interval give \(D\to E(T^{-1})\) in \(\|\cdot\|_2\).
At this point the stationary equations give strictly positive maximizing trials whose total penalty \((m-1)n\) cancels the outer constant, leaving precisely the traced logarithm in C2425 (3).
Strict clipping excludes further minimizers.

For general data the scalar upper bound makes each inner value finite, and the shift error \(\delta\tau(D)\) vanishes for each fixed \(D\).
Commuting two infima suffices even when the limiting logarithm is \(-\infty\).
For projections the Schur complement lies between zero and \(PHP\), including the trivial corner cases by direct restriction.
At \(D=C^{-1}\) the lower bound in (6) gives \(\Phi(D)\ge\sum_i W_{N_i}(C)-(m-1)\ell(C)\) before taking infima.
At fixed \(C\) the reverse comparison costs at most \(-(m-1)n\log(1-t\|C\|)\) after scaling, since balance cancels all \(\log t\) terms.
This tends to zero before taking the infimum in \(C\).
Polar decomposition and equal total trace give equality of the two Gram laws including the atom at zero.
Uniqueness for the strictly positive data, scalar approximation and the same scaling justify the simultaneous invariant restrictions.

I found no missing source input at this scope.
The recorded FK52 derivative and multiplicativity apply by rescaling the trace on each nonzero corner.
I used the cited fixed results at the indicated interfaces without reauditing the original article or the full dependency chains.
This finding concerns logarithms counting zero and gives no completion verdict for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2430_v1.md#statement) | Both identities, finiteness of the inner values, attainment and uniqueness for strictly positive data, clipped convergence, the addition map and invariant restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2430_v1.md#argument) | Whole proof including singular maximizers, gradient descent, kernel traces, fixed point convergence and the extended balanced limit. |
| [Finding](#finding) | [C1816](../../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) | Order comparison for the base transforms, uniform contraction and convergence from residuals. |
| [Finding](#finding) | [C2425](../../claims/Yin_C_A2425_v1.md#decision-reviewed-many-summands) | Equations (2) and (3) for the positive subordination tuple and the traced logarithm of the free sum. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and bounded multiplicativity with finite trace and corner normalizations. |
