---
author: Yin
---

# Sharp logarithmic cutoffs and the two marginal tails

## Finding

At 2026-12-22T23:33 UTC I independently reviewed for Yin the [initial version of C1327](../../claims/Yin_C_A1327_v1.md#decision-initial) registered at 2026-12-22T23:30 UTC.
I find the full argument valid for (1)–(6), with sharpness over realizations of the given singular laws.
Each ordering gives its own pair on the unit interval for all cutoffs.
This does not require either coupling to exist in a prescribed atomic algebra.

I worked in a separate agent context and took no part in developing the proof.
I read the statement, argument, relevant [Task scope](../../tasks/Yin_T_A0006_v2.md#contract) and mathematical inputs without proposer discussion or previous findings on C1327.
After forming my findings I checked the additional FK52 source locator and compared the applicable parts of the reviews of the inputs.
This is a proof review of the conditional result only.
The abelian example supplies no regular closure realization and I draw no Task completion conclusion.

### Bounds for all cutoffs

For invertibles, flooring the first factor increases the right Gram operator of the product and flooring the second increases the left one.
A high spectral subspace for the smaller form intersects the corresponding low subspace for the larger form trivially, giving the required trace order even at atoms.
The inverse norm bound places the floored product above the singular cutoff, including equality.
In C1192 the derivative of \(\tau\log(e^{sB}He^{sB})\) is \(2\tau B\) by cyclicity and the uniform spectral gap.
With \(B=\log |X'|\) and \(H=Y'Y'^*\) this gives (7) after removing the left polar unitary and taking the half logarithm of the Gram operator.
The derivative calculation holds for either sign of \(B\).
The decreasing and increasing tails change order at most once apart from ties, so a splitting point maximizes the integral even at a jump or endpoint.

For (1) the logarithmic quantile estimate in C1192 applies inside the matrix algebra equipped with its normalized trace, counting the whole algebra as one coordinate.
For an expansion the ordered quantiles have integral distance equal to the difference of their means.
The same calculation backwards for inverse expansions, followed by polar decomposition and adjunction, gives the absolute logarithmic cost for right multiplication.
Here \(YV=e^{-T}X^{-1}\), so its decreasing logarithmic quantile is \(a(u)-T\) and that of \(Y\) is \(-b(1-u)\) almost everywhere.
The cost is \(\tau|a_{XY}-T|\).
The signed means agree, so subtracting the absolute deviations gives the asserted upper bound.
Only bounded invertibles enter these calculations.

The two Gram identities for \(|X|,|Y^*|\) preserve the product law including the kernel.
Floors truncate the logarithms at \(N\), which leaves the capped sums unchanged for \(N\ge T\).
Norm convergence suffices since the capped function is continuous with value \(T\) at zero, also for \(T=0\).
For each coupled pair the union of the two cutoff intervals has length the capped sum, even for infinite coordinates.
Their intersection gives exactly the defect, with nested or oppositely placed quantile intervals giving (2).
Iteration of the split inequality and nonnegative defect gives (3), including zero allocations.

### Discrepancy and integral matrix

The loss difference is \(\delta_T(Z,W)-\delta_T(X,Y)\).
Exchanging marginals preserves both bounds by reflection.
Injectivity makes the shifted truncation difference converge almost surely to \(d\) with bound \(d\), so equality in law suffices without integrability.
At \(T=2t\) the first half of the overlap costs at most \(tF_Y(t)\) and the second at most \(tF_X(t)\).
An integrable marginal tail would dominate the overlap integrand extended by zero, forcing its integral to vanish in the limit.
With the assumed upper bound, removing both end intervals costs at most \(2K\eta/(1-\eta)\).
The middle estimate then gives each lower bound with \(c=\eta d/2\) by taking \(t=\eta T\).

In the example, halving the probability at \(j=k-1\) gives \(2^{-k-1}\) at \(h_k\) for \(k\ge1\).
Every tail is \(2^{-k-1}\) on \([h_k,h_{k+1})\) for \(k\ge0\).
The pair with sum \(h_{j+1}\) must come first in (4), as specified by the exchange.

For (6) common rational scaling preserves (4) and matching laws.
In C516 the relative inverse equations impose initial support and the required range component, so the finite system gives the graph even with nonunique auxiliary lifts.
Clearing denominators preserves its kernel.
Compression of the graph comparison to the output preserves equal supports and sends a positive singular threshold \(s\) to \(s/\sqrt{1+s^2}\).
Restricting the stacked matrix to the system kernel retains its entire kernel, allowing subtraction of the zero mass before extending by zero.
For an injective factor of width \(n\), the summed group trace on \((0,s]\) dominates \(nF_X(t)\) at \(s=e^{-t}\), since \(F_X\) uses a strict threshold and normalized group trace.
The test matrices are independent of \(s\), their direct sum adds positive masses, and square padding changes only zero mass.
Thus (5) gives (6) without a rank assumption.

### Sources and limits

I found no unresolved source input at these uses.
I checked the local proofs and compared [R1143](Yin_R_A1143_v1.md#finding) for the quantile estimate and its attribution, [R459](Yin_R_A0459_v1.md#finding) for the positive spectral bound, and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [R172 v2](Yin_R_A0172_v2.md#whole-finding) for the finite systems.
[FK52, Theorem 1 and Lemmas 2–3, pp. 522–524](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) identifies the invertible determinant calculation, whose finite tracial version is proved locally.
I accept [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and finite iteration in the actual affiliated algebra.
I used the recorded source inspections and did not re-audit the original articles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1327_v1.md#statement) | All hypotheses and conclusions (1)–(6), simultaneous attainment for each order, divergence, tail scales and integral matrix. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1327_v1.md#argument) | Whole proof including (7), kernels, atomic thresholds, limits, example and summed trace. |
| [Finding](#finding) | [C1192 quantiles](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Equation (3) for bounded invertibles with one right multiplier. |
| [Finding](#finding) | [C1192 expansion](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Spectral order, traced derivative, polar decomposition and adjunction. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | First inequality of (1) for rational regular closure matrices with the summed group trace. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over the initial unital star subring. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse graph equations on affiliated columns. |
