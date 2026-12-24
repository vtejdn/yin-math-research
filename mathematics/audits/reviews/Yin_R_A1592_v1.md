---
author: Yin
---
# Exact-rank sampling and the integrated singular count in C1632

## Finding

At 2026-12-24T10:32 UTC I independently reviewed the full [C1632 v1 proposal](../../claims/Yin_C_A1632_v1.md#decision-initial) for Yin.
I had no part in developing the argument.
I received the fixed proposal through its initial decision and checked its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(4), including the divergent case in (3), the one-sided assertions and the family consequences.
This finding concerns the sampling theorem alone.

### Projection and trace

The independent order preserves each conditional determinantal law in C1631.
The entropy uses that marginal sample's past, so a joint coupling introduces no conditioning on the opposite selection.
The one-site probabilities give the trace equality.
Jensen's inequality over the probability space and the uniform choice of type gives the stated binary entropy bound.
The operators \(EPE\) on \(E\) and \(PEP\) on \(P\) have equal positive laws by polar decomposition and equal zero masses by equality of the total traces.
Subtracting from the respective identities and applying polar decomposition to \(P(I-E)\) matches the two blocks of \(Z^*Z\) off one, including at zero.
Thus each block accounts for half the full logarithm of \(|Z|\), with the same conclusion for an infinite negative logarithm.
For determinantal sampling finiteness forces injectivity, and the range projection then exhausts \(P\) by faithfulness.
Both nonnegative spectral tests in C1631 (2) restrict to the first block with the claimed bounds.
For other stationary selections of equal trace the same logarithm comparison gives the inequality with the full kernel cost.

### Relative logarithmic cost

The polar maps of the injective factors with dense range identify their support spaces with one finite corner.
Normalizing the restricted trace for HS07 and scaling back preserves additivity, including a zero determinant since the factors are bounded.
The zero corner contributes zero.
On the original supports \(T\) is injective with dense range, so composing with \(PE\) and \((QF)^*\) preserves these properties and gives the rank and logarithm in (2).
Intersecting the high spectral space for \(AXX^*A^*\) with the low space for \(AA^*\) at the squared threshold gives the count direction in (5) by equality of the total ranks.
For finite logarithms, integration to a common upper bound \(M\) sums \(\log(M/t)\) against each positive law, so the common rank term cancels.

For \(aI\le X\le I\), the lower comparison confines the integral of the approximating count difference through \(s\) to at most
\[
  \int_s^{s/a} b_{A_\eta}(t)\,\frac{dt}{t}
  \le b_A(s/a)\log(1/a).
\]
This tends to zero uniformly in \(\eta\) for each fixed \(a\).
Norm convergence gives convergence off countably many thresholds on compact intervals away from zero, and a common norm bound controls the upper endpoint.
Next \(X_a^2\) decreases to \(X^2\) by functional calculus, so sandwiching by \(A,A^*\) gives increasing count differences with the asserted limit almost everywhere.
The costs \(\mathrm t(-\log X_a)\) increase to \(-\mathcal P(X)\) by monotone convergence.
This proves (5) without subtracting divergent integrals.
Adjoints preserve the positive laws, so adding the two successive costs yields (3) for every allowed coupling.

### Thresholds and consequences

The two lower bounds for the clipped factors rescale the threshold by \(a^{-2}\).
Expanding the product difference gives one term for each changed factor, with rank bounded by its spectral mass below \(a\).
Intersecting a low spectral space with the kernel of that difference loses at most the sum of those ranks.
The restoring contractions cost \(\mathrm t\log^+(aX^{-1})\) and its \(Y\) counterpart, each controlled by half the corresponding logarithmic test in (1).
Integrating the rescaling difference from \(\epsilon>0\) leaves the upper interval in (4) minus the nonnegative integral over \([\epsilon,\epsilon/a^2]\).
These estimates also hold at \(a=1\), and omitting one factor leaves one rescaling and one cost.

For \(a=s^{1/4}\) both rescaled thresholds are at most \(\sqrt s\) when \(0<s<1\).
The endpoint mass times \(\log(1/s)\) and the integrated count therefore vanish uniformly under the original hypothesis, with the reverse implication by count domination.
The fixed-size logarithmic lower bound can decrease by at most \((n+m)\log(2)/2\).
Diagonal cuts retain the selected coefficients but can break translation invariance.
For example, on a group of order two with nonidentity element \(g\), both supports of \(1+g\) project onto the constants.
Coupling the two uniform singleton samples identically leaves a single diagonal entry in the ambient matrix.

### Source scope

I checked C1631's conditional law, entropy and singular tests and C1311's spectral intersection argument at their uses here.
The [HS07 source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms) agrees with Definition 2.1 and Proposition 2.5 in the author edition, pp. 3 and 7.
I accept bounded multiplicativity in the normalized corner at that scope.
In the fourth preprint of [Lyons](../literature/Lyo03/readme.md#unaudited-discovery-overview), Theorem 7.2 on p. 25 gives density of the restriction of the original subspace to the sampled coordinates, equivalently injectivity of \(PE\) here.
The proposal proves this locally and uses Lyons for comparison only.
I checked the cited statements and their applicability without re-auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1632_v1.md#statement) | Both projection laws, arbitrary stationary couplings, one or two sampled sides, (1)–(4), family consequences and retained entries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1632_v1.md#argument) | All three sections, including (5) at divergent logarithms, the two truncations and the uniform limit. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Root trace, conditional sampling and order, entropy comparison and the two spectral tests. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for bounded factors in the common finite corner, allowing zero determinant. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral intersection and trace loss under a perturbation of bounded rank. |
| [Finding](#finding) | [Lyons](../literature/Lyo03/readme.md#unaudited-discovery-overview) | Theorem 7.2 on density of the sampled restriction for comparison. |
