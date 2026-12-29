---
author: Yin
---

# Independent review of the weighted determinant inequality and the three-operator bound

## Finding

At 2026-12-29T18:47 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2414 v1](../../claims/Yin_C_A2414_v1.md#statement) through its initial decision, Git blob `3c179c6b6016accb95d93981c8503ac8b8728353`.
The reviewer took no part in development and examined the proposal, its named inputs at the scopes below and the A0006 v2 contract for context, without proposer dialogue or prior review conclusions on the proposal.
Both inequalities and the claimed sharpness follow under the stated assumptions.

### Variation and comparison

The edge weights sum to one, so congruence cancels exactly in (3).
The normalized bound \(A_i\le r_i^{-1}I\) gives a common spectral interval and a finite upper bound, while distinct positive scalars give a finite lower bound.
The two-sided fractional variation has uniformly bounded resolvents near zero.
Factoring each difference puts the logarithmic variation entirely on the resolvents, so no bound on inverses of differences enters the quadratic error.
The weighted degrees supply the coefficient \(k+2\).
Taking the sequence limit at fixed \(t\) before using both signs forces the second moment in (4).

The common shift gives a lower semicontinuous integrand with value \(+\infty\) at zero.
Dividing by \(t\) and decreasing \(t\) to zero gives the inverse moment by monotone convergence.
For fixed \(t>0\), the difference between the integrals of \(\log(x+t)\) and \(\log x\) against the maximizing laws has upper limit at most \((k+1)\log(1+t)/k\).
This controls the loss at zero because the shifted logarithm is continuous on the common interval and the limiting law has finite inverse moment.
The limiting logarithmic integral lies between the left and right slopes of \(F\) by the two secant inequalities.

The Hermite remainder has positive sign away from the nodes by the fourth derivative \(2/x^3\).
Thus \(p(0)\le0\), so the upper bound on the inverse moment gives a lower bound for the integral of \(p(x)/x\).
The equal two-point law saturates all three moments and gives \(\tfrac12\log(k/(k+1))\).
Local absolute continuity therefore gives the stated monotonicity of (5).

### Large exponents and singular inputs

Subadditivity of the trace on joins of projections bounds \(1-s\) by \(O(u/\epsilon^2)\) for fixed weights.
The variance identity follows by expanding both orders of each mixed product.
Since \(P\) lies under each spectral projection for \(|A_i-I|\le\epsilon\), the local quadratic estimate survives compression even without commutation.
For any spectral projection \(E\) of \(T^2\), \(0\le\tau(PE)\le\tau(E)\).
Thus the two pieces of the spectral measure inherit logarithmic integrability on every used edge, and the complementary contribution is bounded above by a constant times \(1-s\).
Jensen's inequality for the normalized measure on \(P\) and then for the positive edge weights gives the factor \(C\).
Adding the unused pairs can only increase the sum of second moments weighted by \(r_i r_j\).
The loss \((1-s)|\log u|\) vanishes.

The scalar trials give \(ku=O(\log k)\) for the selected near maximizers because \(V\) is bounded above.
The function \(-ku+\tfrac12\log(2Cu)\) attains its maximum \(\tfrac12(\log(C/k)-1)\) at \(u=1/(2k)\).
By (6) the upper limit in (5) is therefore nonpositive, proving (1) by monotonicity.
As a common positive shift decreases to zero, the differences stay fixed and the vertex and mean determinants decrease to their full values by spectral integration.
Any vanishing factor of positive weight already makes (1) immediate.

### Three vertices and sharpness

In the balanced positive case, \(\sum r_i^2<1/2\) gives \(z>0\).
The substitution \(k=C\) and the weighted arithmetic mean give the stated square root and \(C\le12-z/p\).
For \(12z>1\), maximizing \(p\) on the larger simplex section at fixed \(q\) is sufficient.
The positive maximum occurs in the interior, where the independent constraint gradients away from the equal triple force all three coordinates to solve \(\beta x^2+\alpha x-1=0\).
Expansion at \(x,x,1-2x\) gives exactly \((1-2x)(3x-1)^2(4x-1)^2\) for the residual.
The case \(12z\le1\) is immediate.
Regularizing first preserves the lower bound \(d\) and gives continuity in the weights at the balanced boundary.

For invertible \(X,Y\), the relative operator has logarithmic determinant \(L(Y)-L(X)\).
Scalar Jensen for \(\log(1+e^u)\) then proves superadditivity, which persists under regularization.
For \(b_1\ge s_0=b_2+b_3>0\), the derivative of the right side with respect to \(b_1\) is \(d s_0/\sqrt{b_1s_0+b_2b_3}\le d\).
A zero minimum or at most one positive coefficient makes (2) immediate.
The tensor involutions anticommute at the earlier flip coordinate.
Each unit combination has equal multiplicities at \(1,-1\) by its square and trace.
The squared simplex distance \(2N/(N-1)\) gives equality in (1) for every stated uniform case, including \(N=2\).
For \(N=k=3\) the six determinants equal \(\sqrt3/2\), and both sides of (2) equal \(3\) at unit coefficients.

### Sources and limits

The HS07 source unit records Propositions 2.5–2.6 on page 7 of the author edition with the full determinant and a faithful normal tracial state.
Bounded factors have finite positive logarithmic part, so the recorded multiplicativity applies even to differences without bounded inverse.
The review accepts that inspected input without reauditing the source proof.
The superadditivity step is the Minkowski determinant inequality and has a complete local proof here.
Separate bibliographic attribution for this step remains unverified within the assigned inputs.

The integer tests in C692 motivate the application since compressing three positive integral forms preserves their differences by linearity.
C692 uses an omitted-zero logarithm and a summed trace.
This review makes no transfer of the full determinant bound to that convention and covers neither an entropy deduction nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2414_v1.md#statement) | Both determinant bounds, zero weights and singular cases, uniform sharpness and three-vertex equality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2414_v1.md#argument) | Whole proof from the normalized variational problem through the limit estimates, weight comparison, extension and equality constructions. |
| [Finding](#finding) | [Haagerup and Schultz](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Applicability of full determinant multiplicativity to all bounded factors in the proof. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#statement) | Integer tests on two coordinates as motivation only, including the distinction between determinant conventions. |
