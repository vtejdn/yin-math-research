---
author: Yin
---
# Fixed-list comparisons of singular laws with a free circular sum

## Finding

At 2026-12-20T06:20 UTC an isolated agent for Yin independently checked the full statement and argument of [C878 v1 as registered at 2026-12-20T06:17 UTC](../../claims/Yin_C_A0878_v1.md#decision-initial).
The reviewer took no part in proof development and received the fixed claim, the applicable rules, the task scope and access to the necessary dependencies for this initial review.
No proposer discussion, defense or earlier review of this claim was supplied or consulted.
The proof supports all three assertions and the failure of a uniform positive lower constant for arbitrary orthonormal systems.

### Normalization and upper estimate

For a list of length \(n>0\), [C874 v2](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) at scale one with entries \(\sqrt{nt}\,a_i\) and weights \(1/n\) gives the required free sum with scale absorbed.
The alternating words pair opposite parities, so the two scalar pairing formulas give the same conditional moments and resolvents.
In the claim's scaled notation \(X^{-1}-I=\sum_i a_i Y a_i^*\) and \(Y^{-1}-I=\sum_i a_i^* X a_i\).
The trace of each resolvent defect is \(d\) by polar decomposition.
The two Gram matrices \((\sigma(\xi_i^*\xi_j))\) and \((\sigma(\xi_i\xi_j^*))\) are identities by orthonormality and traciality.
Consequently \(W^*W\) averages to \(R=I-Y\) and \(WW^*\) to \(L=I-X\), also as pairings for square integrable systems by [C876](../../claims/Yin_C_A0876_v1.md#bounded-tests-and-arbitrary-orthonormal-systems).
The empty sum has zero defect.

For bounded \(T\), write \(A=S^*S\le B=T^*T\).
The difference \((I+A)^{-1}-(I+B)^{-1}\) is positive, so its trace pairing with \(A\) is nonnegative without any commutation hypothesis.
The loss in pairing the positive contraction \(T(I+B)^{-1}T^*\) with \(X\) instead of \(I\) is at most \(d\).
In (3) the excess over \(\delta(S)\) equals
\[
  \big\|(I+A)^{1/2}\big(V-(I+A)^{-1}\big)\big\|_2^2 .
\]
Testing at \(Y\) gives \(\tau((I-Y)^2)+\tau(Y-Y^2)=d\), hence \(\delta(T)\le2d\).
Truncating \(T\) in \(L^2\) preserves the limit of the test cost since \(X,Y\) stay fixed.
The conditional identities are needed only for the limiting \(T\).

### Lower estimates

In (4) cyclicity cancels the opposite half powers of \(I+A\) in the inner product, giving \(\phi(AY)=d\).
The squared norms are \(\delta(S)\) and \(\phi(YAY)+\phi(YAYA)\), the latter equal to \(\tau(Y-Y^2)+\phi((W^*W)^2)\).
In the classical case the calculation on bounded scalar cuts passes to the limit by the integrable majorant \(C(1+(\sum_i|\xi_i|)^4)\) for these fiber traces.

Put \(Q=\sum_i\tau((b_i^*b_i)^2)\).
In the product \(b_i^* b_j b_k^* b_l\), matching \(i=j,k=l\) gives \(\tau(R^2)\) after summation and matching \(i=l,j=k\) gives \(\tau(L^2)\) by cyclicity.
The all-equal coefficient needs correction by \(m_i-2\).
The remaining distinct pair match \(i=k,j=l\) carries \(\overline{\rho_i}\rho_j\), and every singleton gives zero.
For \(z=b_i^*b_j\) one has \(|\tau(z^2)|\le\tau(zz^*)\), and the sum of these bounds for \(i\ne j\) is \(\tau(L^2)-Q\).
Thus the fourth moment minus \(\tau(R^2)\) is at most
\[
  2\tau(L^2)+(m-3)Q
  \quad\text{or, when all }\rho_i=0,\quad
  \tau(L^2)+(m-2)Q .
\]
Since \(0\le Q\le\tau(L^2)\), this gives exactly the two stated choices of \(k\).
For free Haar unitaries only the two cancelling matches survive, with their intersection subtracted once, so \(k=1\) suffices.
Using \(\tau(Y-Y^2)+\tau(R^2)=d\), \(\tau(L^2)\le d\) and [contraction of singular tails](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) gives \(d^2\le(1+k)d\,\delta(T)\).
For \(d>0\) the denominators are \(\max(3,m)\), \(\max(2,m)\) and \(2\), respectively.
The zero case requires no division.
Signs and phases both have fourth moment one, while the real and variance-one complex Gaussians have fourth moments three and two.
The phases and complex Gaussians have vanishing second powers in expectation.

### Limits and source scope

Coefficient truncation converges in measure also after tensor inclusion, since each removed spectral tail has unchanged trace.
Continuity of products and sums and sequential spectral convergence apply separately in each product algebra at every fixed \(t>0\).
The increasing limit as \(t\to\infty\) gives the support trace.
For a singular value \(s>0\), integration with \(dt/t\) up to \(u\) gives \(\log(1+us^2)\).
On the whole ray the substitution \(v=ts^2\) with the additional weight \(t^{-p/2}\) gives the factor \(s^p\) times the integral in the claim.
Its exponents at zero and infinity are \(-p/2\) and \(-1-p/2\), so the constant is finite and positive throughout \(0<p<2\).
Zero singular values contribute zero and Tonelli's theorem allows infinite moments.
The normalized indicator example has second moment one and defect at most its support probability, whereas the fixed nonzero scalar times a circular element has positive defect.

The inspected source records support the uses of [circular cumulants](../literature/NS06/Yin_U003.md#inspected-passages), [semicircular pairings with scalar insertions](../literature/NS06/Yin_U004.md#inspected-mathematical-input), [finite-trace measure operations](../literature/FK86/Yin_U001.md#measure-topology-interface) and [BHL21, Proposition 5.7](../literature/BHL21/Yin_U001.md#separability-in-the-applications).
For the last input, the countable truncation sequence and its limit fit in a single countably generated tracial subalgebra, which meets the separability convention.
These established inputs were accepted at their recorded scopes without a new audit of the original source proofs.
No unresolved source use or mathematical gap was found.
This finding covers the fixed-list claim only and makes no completion assessment of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C878 v1 statement](../../claims/Yin_C_A0878_v1.md#statement) | All positive scales, finite affiliated lists, both free references, all comparison classes and constants, integral consequences and the lower-bound counterexample. |
| [Finding](#finding) | [C878 v1 argument](../../claims/Yin_C_A0878_v1.md#argument) | Whole proof including the orientations of the conditional moments, least squares, fourth moments, limits and infinite values. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Bounded circular and semicircular resolvents and their two conditional equations for the given list. |
| [Finding](#finding) | [C876 v1](../../claims/Yin_C_A0876_v1.md#bounded-tests-and-arbitrary-orthonormal-systems) | Tensor Hilbert pairings and integration on classical fibers. |
| [Finding](#finding) | [C875 v1](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) | Singular tails under left multiplication by a contraction and the increasing defect test. |
| [Finding](#finding) | [BHL21 U001](../literature/BHL21/Yin_U001.md#separability-in-the-applications) | Sequential use of Proposition 5.7 for bounded continuous tests in arbitrary finite tracial algebras. |
