---
author: Yin
---
# Logarithmic deficits and stationary product comparisons

## Finding

At 2026-12-24T12:22 UTC I independently checked the full statement and argument of [C1651 v1 through its initial decision](../../claims/Yin_C_A1651_v1.md#decision-initial).
I was a separate agent outside proof development and received the fixed proposal, its required mathematical inputs and the applicable rules.
I had no proposer discussion, defense or earlier assessment of this proof.
The proof passes, including the quantitative bound and the finite and countable specializations.
The equality in (1) optimizes the weighted logarithmic comparison, with no assertion of optimality among stationary couplings.

### The two bounds

Restricting the competitors in the variational formula for a shifted inverse to the corner can only decrease the supremum.
The inverse occurs with a minus sign in the logarithm integral, giving the direction in (3).
In a nonzero corner apply bounded multiplicativity with trace \(\mathrm t_E/\mathrm t(E)\) and scale back.
The two weight factors contribute exactly \(\mathrm t(E\log W)\), which is finite even when the kernel logarithm diverges.
Thus each test deficit is bounded by the positive shortfall, and \(E=I\) settles the case \(\ell(K)=-\infty\).

For \(K\ge\eta I\), the zero test and the lower spectral bound give \(0\le d\le-n\log\eta\).
At threshold \(e^u\) let \(P\) and \(Q\) be the strict upper spectral projections of the compression to \(E_s\) and of \(B\), respectively.
A nonzero vector in the range of \(P\) has Rayleigh quotient above \(e^u\) for \(B\), so \(QP\) has initial support \(P\) and final support at most \(Q\).
Their trace comparison integrates over \(u\ge s\) to the required inequality, since discarding the negative part of the compressed logarithm minus \(s\) only raises its trace.
Integrating next in \(s\) gives the terms \(y^2/2\) and \(yz\) on the diagonal and costs at most \(d\|y\|\).

Uniform approximation of the scalar derivative on each compact positive spectral interval justifies cyclic differentiation along the curve.
Both terms of \(B'\) give the same trace pairing with \(\log B\) after cancellation of \(B^{-1}\).
The diagonal vector field is locally Lipschitz with uniform constants on bounded balls and speed at most one, so each finite time gives an admissible \(W\ge I\).
The scalar truncation loses at most \(n\delta\) in the summed trace.
The infimum is bounded by the time average, hence by \(d+n\delta+F(0)/l\), which suffices without an attaining weight.
When \(\ell(K)\) is finite, monotonicity and multiplicativity give an integrable nonnegative diagonal difference of trace \(\ell(K_\eta)-\ell(K)\).
The positive part is scalar Lipschitz with constant one, so this same error controls the shortfall uniformly in \(W\).

### Couplings and limits

The terminal probabilities of C1640 are exactly \(q=\exp b_K(W)\).
After joining over that sample, a violation requires the desired bit to be one and the intermediate bit zero.
Common uniforms give conditional probability \((p-q)_+\) for this latter event.
The exponential contracts distances on the nonpositive half-line.
The countably many conditional cylinder functions have a separable closed span in \(L^2\), so the common weak subsequence requires no separability of the background.
Testing preserves the finite consistency and marginal identities, covariance and the expected root bound.
Zero expected loss at the roots excludes all violations by countable translation.

On \(E_1\) the logarithm of \(p\) is bounded, so (2) forces a finite corner logarithm there.
On \(E_2\) minimizing the regularized quadratic form with second component \(v\) fixed leaves at least \(\eta\|v\|^2\).
Both triangular factors have determinant one, so the second corner contributes at least \(\mathrm t(E_2)\log\eta\), precisely the required lower bound for the floored probabilities.
Omitting empty corners and taking the limit in the finite pattern formulas covers zeros, ones and singular kernels.

For a trivial background each diagonal test is constant on each orbit.
With a trivial group the unnormalized corner trace gives the logarithm of the principal determinant.
The inclusion events give necessity, and every forbidden one-site cylinder has zero probability eventually along a finite exhaustion.
Complementing replaces the kernel by \(I-K\) and the product probabilities by their complements.

### Source scope

I checked the cited determinant units and the invoked C1640 and C1631 arguments, using the existing reviews of [stationary joinings](Yin_R_A1600_v1.md#stationary-law-and-comparison-scope) and [finite patterns](Yin_R_A1591_v1.md#patterns-and-the-past) at those interfaces.
I found no missing source input.
I checked the attribution against [Chen, version 1, Theorem 1.1, p. 2](../../literature/pdf/Che26b--hexagon-v1.pdf#page=2).
Both directions of comparison match (1.2) and (1.3) there, and the proof here uses neither as a premise.
This review covers C1651 and its uses of these inputs, without a new audit of the underlying papers or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1651 statement](../../claims/Yin_C_A1651_v1.md#statement) | Full deficit identity, stationary comparison and expected loss, type tests, ordinary countable criterion and complement. |
| [Finding](#finding) | [C1651 argument](../../claims/Yin_C_A1651_v1.md#argument) | Both bounds, trace differentiation, diagonal evolution, uniform estimate, stationary joinings, regularization and exhaustion. |
| [Finding](#finding) | [C1640](../../claims/Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Terminal conditional product probabilities, successive joining and conditional cylinder limits. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite patterns, inclusion probabilities and complementary kernel. |
| [Finding](#finding) | [FK52 U1](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with the full logarithm in finite tracial corners. |
| [Finding](#finding) | [HS07 U1](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinants of the triangular factors and scaling of corner traces. |
