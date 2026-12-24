---
author: Yin
---
# The logarithm of a Bernoulli compression of a Fourier interval

## Finding

At 2026-12-24T13:34 UTC I independently checked the full [C1670 proposal](../../claims/Yin_C_A1670_v1.md#decision-initial) dated 2026-12-24T13:32 UTC for Yin.
I had no part in developing the argument.
In an isolated context I read the fixed statement and proof, then the mathematical inputs at their invoked scope, without development discussions, defenses or prior findings on the proposal.
I find (1)–(3) proved, including the uniformity in (2).

**Minima and trace.**
The inverse column normalized at zero minimizes the shifted quadratic form under the root constraint, with value \(1/V_{p,x}(s)\).
Truncations preserving that coordinate suffice by boundedness.
Taking the infimum jointly over shifts and finite competitors gives the unshifted squared distance \(d^2\).
Every interpolant pairs to one with the residual of \(e_0\), so its norm is at least \(1/d\).
The residual divided by \(d^2\) attains this if \(d>0\), and \(d=0\) excludes an interpolant.
This verifies (4) also for infinite cost.
Diagonal modulation for an interval translate commutes with the site masks and preserves the inverse diagonal.

The path from the identity to the proposed block operator has lower bound \(s/(1+s)\) at positive shift.
The order and operator are jointly stationary, as required by the positive path argument of C1630.
Its normalized minimizing columns after applying the square root are orthonormal by the past orthogonality equations and complete by finiteness of the stationary trace.
Thus the trace derivative there applies even though the same labels determine the order and the masks.
Given root label \(r<x\), the predecessors are independent bits of probability \(r\) on the other sites.
The minimum is \(1/((1+s)V_{p,r}(s))\), while omitted roots give one.
The identity block adds zero to the trace logarithm, so integrating against \(dr\) gives the mass-\(x\) normalization in (1), including \(x=0,1\).
Measurability also follows from finite truncations with rational complex coefficients.
The scalar multiplier \((1+s)/(u+s)\) increases to its extended limit for \(0\le u\le1\) as \(s\) decreases.
This yields monotone convergence both for the trace logarithm and for the logarithm of the forced-root diagonal.

**Weighted zeros and change of law.**
The Fourier integral has value one at zero, and the mean of \(\pi pR|\sin\theta|\) is \(2pR\).
The disk calculation of C1665 therefore gives (5) with the stated \(-\tfrac12\log p\), including boundary zeros by passage from smaller radii.
On each side of zero the first weight sum lies between \(R-1-\log R\) and \(R\), and the square sum is at most \(2R\), by integration.
For \(\delta_0<a/2\) both bit probabilities stay in \([a/2,1-a/2]\).
When \(t\ge1/\delta\), the rounding gives \(R\le2At^2\), so the logarithmic error in the tilted mean is at most \(At\) for sufficiently small \(\delta_0\) after fixing large \(A\).
The probability of missing the strict threshold under the tilted law is at most \(8A/(A-1)^2<1/2\) for such \(A\).
The probability increment is \(2\delta\), giving the displayed second moment over exactly \(2(R-1)\) independent bits.
Since \(\delta^2 R\le(A+1)\delta t\), Cauchy–Schwarz gives the claimed exponential lower bound.
Monotonicity at \(t=1/\delta\) supplies a uniform positive lower bound over the shorter range.

Integrating first over \(t\) and then over \(p-\delta_0\le r\le x\) gives (2) and divergence at \(x=p\).
On the retained domain the compression is the Gram operator of \(P_p\) restricted to that domain.
Its kernel consists precisely of the square summable relations excluded at equality by C1665 for this fixed interval.
The expected spectral measure therefore has zero mass at zero, and the divergent cost gives (3) on \((0,1]\).
This example concerns a stationary random compression and gives no conclusion about fixed integral group-ring matrices or finiteness below criticality.

**Sources and scope.**
I checked the two selected interfaces and found no unresolved source dependency.
The [recorded attribution to Dodson, §17, (17.11)](../literature/DodND/readme.md#unaudited-discovery-overview) matches the disk identity with nonvanishing center and boundary.
I checked its local derivation in C1665 and relied on the recorded source identification without a fresh inspection of the original notes.
This review covers the proposal and its uses of the prerequisites, without reassessing their other conclusions or any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1670_v1.md#statement) | All parameters, regularization and trace conventions, uniform tail and deficit bounds, and the critical example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1670_v1.md#argument) | Whole proof including dual interpolation, conditioning, both monotone limits, weighted zeros, change of law and omission of zero. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Uniformly positive interpolation under a jointly invariant order without finite propagation. |
| [Finding](#finding) | [C1665](../../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Integrated disk count and absence of square summable relations for a fixed interval at equality. |
