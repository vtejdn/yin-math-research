---
author: Yin
---

# Uniform logarithmic moments and agreement of short relations

## Finding

At 2026-12-24T23:41 UTC I checked the full [initial proposal](../../claims/Yin_C_A1801_v1.md#decision-initial) of C1801 as an isolated agent independent of proof development.
I read the fixed statement and argument, then the mathematical inputs at their cited scope, without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(4), including the uniformity and the failure at moment two for \(s=3\).
No mathematical correction is required.

### Approximation and orbit counts

Pullback from the image torus subgroup embeds its character group in \(H\), even for repeated or zero difference labels.
The covering estimate compares each annulus to the ball of radius \(1/(10m)\) on which the kernel has a fixed positive lower bound.
After normalization the annulus of inner radius \(2^j/m\) thus contributes at most \(C_r 2^{j(r+1-2q)}/m\) to the mean distance.
Since \(q=r+2\), the sum and the inner ball contribute \(O_r(1/m)\).
The sublevel bound gives a tail \(C_s e^{-t/r}\) for the normalized negative logarithm, so the squared excess beyond \(4rL(M)\) has expectation \(O_s(M^{-4})\).
The translation bound, truncation and concavity give a mean squared convolution error \(O_s(L(M)^2/M)\).
The kernel has degree \(q(m-1)\le M\) per coordinate, which puts the pullback in the claimed box.
The same tail bound handles bounded \(M\), including constant weights.

I checked the count in C1800 (1) directly in its initial argument.
For a nonzero orbit the functional takes nonzero values on every iterate, so a hit supplies a nonzero projected step.
For a fixed choice of the other coordinates, the circle case allows at most two values of that coordinate.
Off the circle, if there are at least four hits, the shortest triple of span \(\Delta\) bounds the minimal polynomial degree.
In the nonunit case the largest index maximizing the weighted \(l\)-adic coefficient modulus adds under multiplication.
It is strictly below the degree for the oriented minimal polynomial, hence also for the relation on \(t_1,t_2,t_q\).
In the unit case, if all conjugate logarithmic moduli had absolute value below \(1/(10\Delta)\), then \(|\mu^k-1|^2\le 2(e^{1/5}-1)<1\) for every conjugate \(\mu\) with the same nonzero \(k\).
The product of these differences would be a nonzero integer of modulus below one.
Either argument gives \(t_q-t_2=O(\Delta\log(2M))\) in the chosen orientation, which bounds the number of hits by summing consecutive triple spans.
This proves the needed bound on distinct frequencies, allowing arbitrary relations and the singleton zero orbit.

With \(r=s-1\), C1790 (7) therefore bounds each low shell by \(C_s n^{-1/2}M^{(s-3)/2}L(M)^{3/2}\), including finite orbits after full cycles cancel.
Up to \(M=n^{1/(s-2)}\) the sum costs an extra \(L(n)\) only at \(s=3\).
The tail of the dyadic series is \(O_s(n^{-\beta}L(n))\).
The centered average is a contraction, so the \(L^2\) limit gives (2) also at \(n=1\).

### Singular values and determinants

For two nonzero weights let \(w\) be the one attaining \(b\).
By C1790 (4), \(\Pr(-\log|w/(sb)|>t)\le C_s e^{-t/r}\), which gives the required exponential bound on the mean excess by integration.
Both logarithms are square integrable and the smaller weight's possibly large additive constant disappears on invariant centering.
Reversing the shift preserves the centered variance by stationarity.
C1789 (3) applies with \(a=2h\), giving logarithmic power seven at \(s=3\) and three otherwise.
After restoring the scale the estimate holds up to \(sb e^{-t}\), which covers \(b e^{-t}\).
The one-weight case follows from the sublevel estimate.
The tail excludes a kernel and bounds a higher moment for every \(0<p<p_s\), giving uniform integrability.
For the Heisenberg example \(1-a+b=1-a(1-a^{-1}b)\), the two levels have one and two terms, and the largest coefficient modulus is one.
At \(M=1\) the \(d=1\) term of C1206 (3) is positive, so its tail in (2) makes the second moment integral diverge.

Conditioning each logarithmic block average on the invariant sets gives \(\bar F\) or \(\bar G\).
Conditional Jensen gives the sign in (3), and the sum of the two \(L^2\) errors bounds the error of the maximum in expectation.

### Short relations

Words of length two identify all cancellations and scales, and tests of length \(M\) for the difference labels use at most \(2M\) letters.
C1798 (2) therefore supplies common real approximants with the stated bounds on both groups.
Stationarity keeps their mean error independent of \(n\).
Keeping \(e^{ivc}\) exact makes the Taylor remainder uniform in the relative scale, since this factor has modulus one.
The real numerator has no constant or linear term in \(v\), and the remainder divided by \(v^2\) integrates to at most \(2^{-K}/M\) up to \(M\).
Each monomial uses at most \(MK\) differences, with at most \(2n\) shift letters after ordering by site.
For \(M\) a sufficiently small fixed multiple of \(\sqrt{R/L(R)}\) rounded down, \(2MK+2n\le R\) for large \(R\).
Equality of expectations follows by Haar integration.
The logarithm error \(O_s(R^{-1/2}L(R)^{5/2})\) fits (4) because \(R^{\beta-1/2}L(R)\) is bounded for \(s>3\).
A sole weight needs only its mean, and for bounded \(R\) the normalized larger weight's mean and the norm bound control both determinants relative to the common \(\log b\).

### Sources and limits

The cited project results cover the substantive inputs used here.
I found no missing source for this proof.
I checked the application of the established Heisenberg asymptotic without reauditing its derivation.
This finding covers C1800 only for the count used in C1801 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1801_v1.md#statement) | All four estimates, uniformity, injectivity, moments and the sharp example for three terms per level. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1801_v1.md#argument) | Whole proof from the subgroup kernel to ordered transport, including the single-weight case. |
| [Finding](#finding) | [C1800](../../claims/Yin_C_A1800_v1.md#decision-initial) | Proof of (1) for the orbit intersection with the box on the difference labels. |
| [Finding](#finding) | [C1798](../../claims/Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Translation bound (4) and common polynomial (2) at \(p=1\). |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel bound (4), orbit bound (7) and the stationary trace model. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Invariant determinant formula, reversal and variance implication (3). |
| [Finding](#finding) | [C1791](../../claims/Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Integral example and failure of the endpoint moment. |
| [Finding](#finding) | [C1206](../../claims/Yin_C_A1206_v1.md#three-asymptotics) | Specialization of (2)–(3) to the example in C1791 at \(M=1\). |
| [Finding](#finding) | [C1792](../../claims/Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Absolute value integral, ordered words and bounded lengths. |
