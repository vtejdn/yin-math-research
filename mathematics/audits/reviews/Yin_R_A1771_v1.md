---
author: Yin
---

# Averaging logarithms and positive spectral masses under free addition

## Finding

At 2026-12-25T00:14 UTC I independently checked the full [proposal through its initial decision](../../claims/Yin_C_A1808_v1.md#decision-initial), including the examples and cited interfaces.
I worked in a separate agent context with no role in developing the proof.
I received the fixed proposal, access to the stated mathematical inputs and comparisons, and the applicable rules.
I saw no development dialogue, defense or earlier review of this proposal.
The argument establishes (1) and (2) and both interval conclusions, including (3), for the stated arbitrary finite tracial base.

### Interpolation

The convex combination of expectations onto the diagonal copy of \(B\) preserves the mixture trace, which is faithful after omitting any zero-weight component.
The compression on \(L^2(B)\) represents the expectation by the trace pairing.
Both \(W_\perp-X_\perp\) and its adjoint are bounded below by \(d\), so the Schur inverse gives the stated \(h_X\) and the positive sign in its derivative.
In particular \(\|h_X\|\le K+K^2/d\).
Every solution has imaginary parts at least \(\operatorname{Im}Z\) and thus belongs to the closed convex region in the proof.

Write \(Q'=\operatorname{Im}W'\).
The outer factors in the scaled derivative are \(U_1=Q'^{-1/2}D_X^*R Q_\perp^{1/2}\) and \(U_2=Q_\perp^{1/2}R D_XQ'^{-1/2}\).
The two formulas for the imaginary part give
\[
 U_1U_1^*=U_2^*U_2=Q'^{-1/2}(\operatorname{Im}h_X)Q'^{-1/2}
 =I-Q'^{-1/2}(\operatorname{Im}Z)Q'^{-1/2}\le (1-d/M)I.
\]
The middle factor is the restriction of the scaled tangent vector.
Integrating along paths gives a strict contraction also for the simultaneous update in the maximum distance.
The two norm comparisons give completeness without compactness, and at the solution the same derivative estimate permits geometric inversion.
Local inversion of the affine transform is smooth even across an endpoint of the weight interval, so restriction of the implicit solution gives the claimed one-sided derivatives.

The common law determines the resolvent and traced logarithm by norm expansions near a large imaginary scalar and continuation.
The endpoint subordination maps satisfy precisely the two fixed point equations.
In the differential of (4), cyclicity in the contour formula and the expectation property give the common coefficient \(F_j^{-1}\) against \(dW_j+dV_j-dF_j=dZ\).
Along \(Z=imI\) the bound on \(h\) with \(d=m/2\) makes the corrections to all logarithm arguments uniformly bounded.
The principal branches therefore have the same leading term and no additive ambiguity survives in (4).
For interior weights the same coefficient multiplies zero at fixed \(Z\), leaving only the derivative of the weights in (1).

### Real shifts and boundary values

The congruence path has imaginary part \(Q^v\), and its two differentiated outside factors each contribute \(\tfrac12\tau\log Q\).
For \(x=\tan a\) the scalar argument is \(\pi/2+a\), giving the strict positive tail with the sign in (2).
The absolute logarithm after \(u=\tan b\) is bounded by the sum of \(-\log|\sin(a-b)|\), \(-\log\cos b\) and \(-\log\cos a\).
The first two have finite integrals independent of \(a\), and the last is uniformly bounded on the spectral range since \(\|S\|\le(\|X\|+M)/d\).
Also \(dI\le Q_t\le MI\).
Continuous truncations give measurability, so integration against the spectral measures and then the mixing weight gives absolute integrability for each variable separately.
In particular the real differences are taken at finite values almost everywhere, even when some real shifts have zero determinant.

At the displaced boundary point the scalar argument at an atom of \(X-D\) at zero is \(\arctan\epsilon\), which yields the strict tail.
For the vertical approach the scalar real part divided by \(\log\epsilon\) tends to the zero indicator and is bounded on the fixed compact spectrum for \(0<\epsilon<1/2\).
The bounded difference forces equal kernel traces.
Before and after removing the common kernel term the two integrals decrease from finite upper bounds, so divergence of either forces divergence of both and each finite difference stays in the closed interval.

### Amplification and examples

Scaling the two off-diagonal blocks preserves strict positivity of the imaginary part by convexity.
Testing on the graph that annihilates the pivot row gives the same lower bound for the Schur complement.
The two unit triangular factors have strictly triangular logarithmic derivatives of trace zero, so integration from the block diagonal proves exact equality in (5) for the principal branches.
Centering is entrywise for the amplified expectation, which proves freeness and transfers the common joint law.
The first pivot cancels in the input difference and the remaining single coordinate carries the original trace.
The inverse of the limiting output pivot has upper left entry \(A_j\), yielding exactly the subtraction of \(C_j A_j C_j^*\).
The two scalar eigenvalues have product \(-1\) and bounded magnitudes, so their logarithms from above sum uniformly to \(i\pi\).
This cancels the pivot contribution without any inverse of \(C_j\).
Thus averaging and the closed interval limits apply also to singular multipliers.
Uniform polynomial approximation on a common compact spectrum gives the required law and freeness for the square roots.

The identity example preserves a finite, nonzero optimal bound for each comparison for suitable inputs.
For scalar base take \(A_0\) uniform on \([0,1]\) and \(A_1=2A_0\).
The positive tails differ at \(D=1\), and the logarithmic difference is \(\log 2\) at \(D=0\).
The latter difference is bounded since both potentials are continuous by integration of \(\log|x|\) and differ by \(o(1)\) at infinity.

### Source scope

The recorded BMS17 Theorem 2.2 applies to the unital completely positive expectations, including the matrix amplification, without finite dimensionality.
The FK52 finite-tracial adaptation allows the bounded congruence after trace normalization, including determinant zero.
I checked the argument for C1805 (3) at the bounded invertible congruence used here.
Polar decomposition bounds the trace of the positive spectral subspace by that of its target, since a kernel in a positive spectral band would contradict positivity there.
Applying the inverse gives equality, and this reasoning uses only the finite trace.

The C691 comparison follows because taking the indicated supremum and then infimum preserves the uniform inequalities, with a positive base shift absorbed into the common positive summand.
The BV93 reading supports the scalar uniform distance comparisons with one common input.
Neither comparison is a premise of the averaging formula.
I found no missing source at the invoked scope.
I used the recorded source inspections and did not re-audit the external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1808_v1.md#statement) | All hypotheses, fixed points, both averages, interval and kernel assertions, free change of variables, multiplicative example and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1808_v1.md#argument) | Whole proof from the contraction through endpoint cancellation, real shifts, both block eliminations and boundary limits. |
| [Finding](#finding) | [BMS17](../literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) | Theorem 2.2 for endpoint transforms and analytic maps, including the amplification. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite-tracial bounded determinant product with zero allowed. |
| [Finding](#finding) | [C1805](../../claims/Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | The proof of (3) for bounded invertible congruence in a finite tracial algebra. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Comparison using (4) and (5) for positive inputs and finite-dimensional base. |
| [Finding](#finding) | [BV93](../literature/BV93/readme.md#yin) | Scalar uniform distance comparisons in Propositions 4.13 and 4.14. |
