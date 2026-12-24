---
author: Yin
---
# Squared excess of an affiliated difference and the random diagonal logarithm

## Finding

At 2026-12-24T12:12 UTC I independently checked the full statement and argument of [C1650 through its initial decision](../../claims/Yin_C_A1650_v1.md#decision-initial), including the identity example and the change of scale.
I worked in an isolated agent context, outside proof development, with the fixed proposal, its required mathematical inputs and the applicable rules.
I saw no development discussion, defense or earlier review of this proposal.
The proof passes at the stated scope.

The finite partition construction of C1476 applies directly to the two compactified lines since \(\tau(PQ)=\tau(PQP)\ge0\) for projections, and the marginal limits are the original spectral measures.
Only this construction is used, with no conditional mean hypothesis on the two spectra.
Cyclicity identifies the inner product of two elementary images with the integral of \(\overline{f_1}f_2\,\overline{g_1}g_2\) in the two coordinates.
This proves well-definedness and isometry even for sums representing zero almost everywhere.
Clipping contracts the scalar distance, while the rank of the discarded difference is at most the sum of the two discarded spectral masses.
This sum tends to zero by finiteness of the trace, so convergence in measure as in C1504 identifies the trace square limit without separate moment assumptions.

For frequency \(n\pi/(2R)\) the sine coefficient is \(8R\sin(n\pi/2)/(\pi^2n^2)\).
Evaluation at \(R\) sums the absolute coefficients to \(R\), and each sine image is a difference of two unitary products divided by \(2i\).
Thus the norm bound survives noncommutation.
The comparison allows a nonselfadjoint approximant \(B\) since \(\left|\tau(HU^*B)\right|\le R\tau(H)\) for \(H=(|D|-R)_+\), which is integrable by the second moment.
Pairing with \(UH\) gives the claimed lower bound, trivially also when \(H=0\).
Squaring the scalar excess estimate gives the factor four.
The second moment covers \(R=0\), and the positive integration factor \(2/[p(p-1)(p-2)]\) is finite for \(p>2\), allowing infinite higher moments by Tonelli.

The stationary hypotheses match C1649 for both operators used as inputs.
Its normalized residuals span \(Q\), and at a positive spectral value \(a\) of \(TT^*\) the expected cut is \(e^xa/(1+e^xa)=\lambda((-\infty,x+\log a])\).
Testing the resulting bounded functional calculus against background functions of \(S\) gives the claimed coupling of mass \(r\).
The logistic second moment is \(4\sum_{j\ge1}(-1)^{j-1}/j^2=\pi^2/3\) by the odd coefficient sum above.
In the clipped square both mixed terms reduce separately by the bimodule property.
The bound \(\|D_l^2-D^2\|_1\le(\|D_l\|_2+\|D\|_2)\|D_l-D\|_2\) justifies conditioning the limit, and the scalar majorants \(|y|\) and \(y^2\) are integrable against the product measure.
This yields the two operator moments on \(Q\).

For the original pair and its image under any real \(1\)-Lipschitz function, the squared excess is at most \(16r e^{-R}\) in trace.
Taking \(R=t-2\) divides this bound by four for the tail when \(t\ge2\), and the mass bound suffices below two.
The resulting normalized exponential moments are finite for every exponent below one.
For the identity the exact tail \(2/(1+e^t)\) rules out any larger exponential rate.
The powered input has output Gram operator \((TT^*)^b\) on the same support, so division by \(b>0\) gives the claimed noise, variance and rate.
The rescaled Lipschitz test still has constant at most one, and integrating the tail gives \(O(b^{-1})\) in every fixed finite \(L^p\) norm.

I checked the cited local arguments at the interfaces below, including the increasing selections and conditional range projection used for the time cuts.
I found no missing substantive source input.
This review covers neither the other conclusions of those prerequisites nor completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1650_v1.md#statement) | All hypotheses and conclusions, including Lipschitz tests, sharpness and scaling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1650_v1.md#argument) | Full proof of the comparison, conditional law, moments, tail and rescaled estimates. |
| [Finding](#finding) | [C1476](../../claims/Yin_C_A1476_v1.md#decision-reviewed-positive-mass) | Partition construction and bounded Borel extension of the spectral coupling. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Small rank errors and convergence of affiliated differences in measure. |
| [Finding](#finding) | [C1649](../../claims/Yin_C_A1649_v1.md#decision-reviewed-entry-times) | Stationary entry times, completeness of the normalized residuals and conditional projection formula (1). |
