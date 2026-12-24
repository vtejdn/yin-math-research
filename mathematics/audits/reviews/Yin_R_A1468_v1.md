---
author: Yin
---
# Translation of the joint Brown measure along a triangular flag

## Finding

At 2026-12-24T00:09 UTC an independent agent for Yin reviewed [C1509 v1 through its initial decision](../../claims/Yin_C_A1509_v1.md#decision-initial) in an isolated context.
The reviewer had no part in developing the proof and read the proposal and its cited mathematical inputs without proposer discussions, defenses or previous findings on this submission.
The full statement and argument pass, including the cylinder case, zero corners, unbounded shifts and values of the full logarithm equal to \(-\infty\).

### Construction and approximation

The commuting bit projections define the ternary variable by a series converging in norm, and disjoint Cantor cylinders recover each \(q_v\) even at endpoints.
If \(p\) is the initial sum ending with \(q_{v0}\), then \(q_{v1}Xq_{v0}=q_{v1}pXp q_{v0}=0\).
In the parent corner, multiplying the normalized Brown decomposition by \(\tau(q_v)\) therefore gives exactly the two child measures with their own masses.
When a child vanishes the other equals the parent.
Countably many derivative identities hold off a single null set, so the successive interval endpoints are measurable and the interval construction gives all the prescribed rectangle masses.
These rectangles determine the probability and yield both marginals.

Every diagonal shift commutes with the initial sums and preserves triangularity.
For a shift constant on cylinders of a fixed depth, the restriction to any descendant is scalar, and summing the translated measures handles the ancestors.
For general \(g\), discarding its tail costs a vanishing integral of \(\log(1+|g|)\), and the remaining logarithmic error is bounded by the \(L^1\) approximation error.
The logarithmic error bound gives convergence in measure and hence almost everywhere along a subsequence, with \(\log(1+|g_j|)\to\log(1+|g|)\) in \(L^1(\rho)\).

### Passage to signed potentials

Write \(A=q_v Xq_v\), \(B_j=q_v((g_j)_D-zI)q_v\) and \(F_T(t)=\tau 1_{(t,\infty)}(|T|)\) in this corner.
The common low subspace gives \(F_{A+B_j}(2t)\le F_A(t)+F_{B_j}(t)\).
Integration with \(dt/t\) from \(e^a\) to infinity bounds the integral of the excess of \(\log^+|A+B_j|\) over \(a+\log 2\) by the two excess integrals at \(a>0\).
They vanish uniformly as \(a\to\infty\), since \(A\) is fixed and for \(|z|\le R\) the diagonal logarithm is bounded by \(\log(1+R)+\log(1+|g_j|)\).
Together with convergence in measure this justifies (5) by C1504 (2), whose clipping argument also works after rescaling a nonzero corner trace.
The uniform upper bound permits reverse Fatou even at singular parameters.

The planar integral of the negative part on any disk is at most \(\pi/2\), uniformly in the center of the logarithm.
Local integrability gives continuity of \(F_\psi\) by translating the test, and the positive part estimate bounds the absolute values of the translated tests by a constant times \(1+\log(1+|w|)+\log(1+|g_j(s)|)\).
The two marginals give uniform integrability on the joint law.
The limiting inequality for nonnegative continuous tests gives positivity of the difference on cylinder rectangles by regularity in the scalar coordinate.
On each disk these are finite signed measures, so positivity passes from the finite union algebra to its generated sigma algebra by monotone limits.

For either sign of the shift, the variation on the preimage of \(|z|\le R\) is bounded by
\[
 \frac{\pi}{2}+\pi R^2\int\bigl(\log(1+R)+\log(1+|w|)+\log(1+|g(s)|)\bigr)\,d\nu(s,w).
\]
This follows by changing the planar variable inside the absolute integral.
Both laws in the reverse application have marginal \(\rho\) and finite positive logarithmic moment, so exhaustion of these possibly unbounded preimages preserves the inequality.
Applying (4) to \(X+g_D,-g\) and translating by \(g\) gives the opposite inequality on every disk.
The distributional identity \(\Delta_z\log|w-z|=2\pi\delta_w\) now recovers equality on every cylinder.
The Brown potential formula applied to the equal second marginals supplies (3) at every \(z\), including points where the integral diverges to \(-\infty\).

### Sources and limits

The cited source units cover the substantive external inputs.
I checked the hypotheses and normalizations against their recorded primary statements, accepting HS07 at that scope without reauditing the source proofs.
DSZ17 Theorem 1.2 concerns an enlargement under a separable predual hypothesis and serves only as a comparison.
I found no missing source for the claimed inference.
This finding concerns C1509 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1509_v1.md#statement) | All hypotheses, joint law, marginals, arbitrary logarithmically integrable diagonal translation and pointwise full logarithm. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1509_v1.md#argument) | Entire construction, approximation, two potential inequalities, unbounded changes of variables and recovery of both identities. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Clipping proof of (2) for convergence in measure and uniformly integrable positive logarithms, rescaled to corners. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, sums and compressions under the inherited trace. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7, scalar translation and Proposition 2.24 with trace weights and zero corners. |
| [Finding](#finding) | [DSZ17 U001](../literature/DSZ17/Yin_U001.md#dsz17-u001) | Scope of Theorem 1.2 as comparison only. |
