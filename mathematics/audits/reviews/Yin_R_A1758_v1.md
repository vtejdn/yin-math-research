---
author: Yin
---

# Review of cancellation over a periodic orbit

## Finding

At 2026-12-24T23:15 UTC I found the full proof of (2) and (3) in [C1796 v1](../../claims/Yin_C_A1796_v1.md#decision-initial) valid under (1).
I reviewed the proposal dated 2026-12-24T23:13 in a separate agent context with no role in its development.
I read the statement and argument through the initial decision, then checked the cited mathematical interfaces and a standard source for the root count.
I received no development discussion, defense or earlier review of this proposal.
This finding concerns the stated estimates alone.

### Separation and differentiation

The order of the rational action equals the period \(n\), since the orbit generates \(H\) and torsion-freeness preserves \(x\) in the rational span.
In C1795 the rationality argument uses [cyclotomic conjugacy](../../claims/Yin_C_A1492_v1.md#passing-to-a-cyclic-character), whose proof works for even orders too.
Each repeated coefficient vector has Fourier support on primitive roots of the selected order, a set closed under inversion.
Thus pairing it with any integral relation gives zero.
Reducing a subset sum of fractions after multiplication by the product of the distinct primes recovers each numerator modulo its prime.
In the common support only the choice at 2 can survive, and there \(h+A\) kills the extra position \(m/2\), including for \(m=2\).
Every strict increase of the least common multiple at least doubles it.
This gives the claimed length, and repetition contributes exactly \(d/n\) in (6), also when \(n=1\).

Translation along \(h\) makes each coordinate uniform, with no need for joint independence.
The finitely many singular sets are null, including after averaging over each new direction.
The real and imaginary derivative numerators in (5) have trigonometric degree at most \(2D\), so the integral on monotone pieces gives the stated bound, with constant parts contributing zero.
Along \(h\) clearing a negative exponent costs at most \(K\) degrees.
Each summand in \(W_j\) along the next direction has degree at most \(4s(j+1)\) after clearing powers, so a common denominator costs at most \(4sd(j+1)\).
The threshold for \(W_j\) is \(4(K+d)e^{-t+(j+1)\eta}\).
The first exceptional probability loses its factor \(K+d\) by division by the first threshold, and the next \(r\) probabilities sum to \(O_s(d(r+1)^2e^{-\eta})\).
At \(j=r\) the exponent is \(-t/2\), and (6) only improves the bound.

### Uniformity and the integer obstruction

Separate coefficient normalization leaves every logarithmic derivative unchanged.
The forbidden radii have total length at most \(4s/(8s+4)<1\).
On any circle at an allowed radius the normalized root distances are bounded below uniformly, using \(\rho\le2\) for roots of modulus above four.
Expanding each linear factor's logarithmic derivative gives mean one for an interior root and zero for an exterior root.
The nonzero Fourier modes gain factors of modulus at least one under \(D_0^r\).
The loss from evaluating \(N_r\) at \(\rho\le2\) is at most \((2s(r+1)+1)2^{2s(r+1)}\), absorbed in \(C_s^{r+1}\) together with the denominator estimate.
Coefficient recovery at \(\rho\ge1\) therefore gives (8).

Apply C1790 (4) with at most \(\lfloor s\rfloor+1\) terms and threshold \(e^{-t/32}\) per polynomial.
Outside the stated exceptions, (7) bounds \(K\) by \(4(K+d)e^{-t/2}+C_s d e^{t/16}\).
For \(t\ge C_s'L\) this gives the claimed absorption and \(|W_0|<1/2\).
When \(N_r\) is small, including when it vanishes identically, (8) places \(W_0\) within \(1/2\) of the nonzero integer \(k+dj_*\), an impossibility.
Otherwise the bound on \(K+d\) and the upper bound on \(|P|\) give the normalized numerator estimate with exponent \(-3t/16\) before absorbing \(C_s^{r+1}d\).
For a root of modulus above one, division by its modulus converts the distance on the unit circle to distance from its reciprocal conjugate.
Thus each resulting disk cuts out an arc of probability at most a constant times its normalized radius.
The union costs \(O(l e^{-t/(8l)})\) for \(l>0\), and a normalized constant cannot be small.
Since \(l=O_s(L)\), all exceptions fit (2).
Above a sufficiently large multiple of \(L^2\) the prefactor is absorbed by half the exponential decay, giving the asserted finite moments together with \(B\ge-\log 2\).

### Signed mean and sources

Writing an interior factor as \(z(1-a/z)\) adds one unit of phase derivative to a reflected C1793 factor.
Zeros, poles and constant modulus are allowed by the variation argument there.
On \(E^c\) the absolute angular derivative of \(Y\) is at least \(K/4\) when \(B>t\ge2\), so (5) with \(w=K/8\) costs \(O_s(e^{-t})\) for either sign of \(k\).
The variation of the \(j\)-th power of the damped series amplitude \(W/\max(1,|W|^2)\) is \(O_s(jd)\), yielding \(O_s(d/K)\) per oscillatory integral before the series weights.
The excess beyond \(\tfrac12\log(1/\epsilon)\) costs \(O_s(\sqrt\epsilon)\) on the good set by integration and \(O_s(L^2\sqrt{d/K})\) on its complement by (2).
The proposed \(\epsilon\) puts the threshold at least at two and gives (3).

The three project citations supply the indicated steps at their invoked scopes.
One attribution should be added beside (8).
The integer mean calculation is the rational case of the [argument principle, NIST DLMF (1.10.9)](https://dlmf.nist.gov/1.10.E9).
Indeed \(g/f\) is meromorphic inside and regular and nonzero on the positively oriented chosen circle, and \(dz=iz\,d\theta\) converts the contour integral to the mean of \(R\).
Common roots cancel with multiplicity.
I checked that statement and its hypotheses for attribution only.
The geometric series in the proposal already proves the needed case.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1796_v1.md#statement) | All hypotheses, uniform tail, finite moments and signed decay under the additional winding bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1796_v1.md#argument) | Whole proof from the integer directions through damping, including repeated periods, constant functions and singular factors. |
| [Finding](#finding) | [C1795](../../claims/Yin_C_A1795_v1.md#decision-reviewed-cyclic-locality) | Cyclic module, conjugacy of primitive roots and order test (3) only. |
| [Finding](#finding) | [C1793](../../claims/Yin_C_A1793_v1.md#decision-reviewed-winding) | Rational monotonicity in (6), individual phase bounds, variation and pointwise damping comparison. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) on the circle with a fixed bound on the term count. |
