---
author: Yin
---

# Independent review of logarithmic moment thresholds on a fixed metabelian group

## Finding

I find the full [initial proposal of C1847](../../claims/Yin_C_A1847_v1.md#decision-initial) correct, including the transfer at index zero and both examples at \(2+\pi\).
I performed this review for Yin at 2026-12-25T03:17 UTC as a separate agent with no role in developing the proof.
I received the fixed proposal, mathematical inputs and comparisons, source locations and applicable rules without proposer discussion, defenses or prior findings on C1847.
The [initial decision of C1846](../../claims/Yin_C_A1846_v1.md#decision-initial) fixes the input here.
A later assessment was visible in that prerequisite file, but I checked the initial mathematics directly and used no review of it.
This finding covers C1847 and the interfaces below, without a new audit of all antecedent proofs or a Task completion decision.

### Group and quotient

In C1030 the monomials \(x^i\) separate the commuting lamps and the exponent of \(U\) separates their subgroup from the shift.
The increasing union of conjugate lamp groups is abelian and the quotient is free abelian of rank two.
Taking two factors preserves torsion-freeness and metabelianity, with only finitely many cross commutators needed in the presentation.
The first shift and the two sets of lamps thus realize a bilateral shift and a fixed summand with independent Haar coordinates.
Restriction of the left regular representation to this subgroup gives one regular copy per right coset, with the identity vector in the identity copy.

For rational functions over \(\mathbb Q\) in the circle variables, clearing coefficients in a common numerator and denominator gives (3).
Almost surely \(Q\ne0\), \(1-F\ge3/4\) and \(1-x_0\ne0\), so both weights survive at distinct levels.
The finite Laurent supports fit a common label box in C1825, with padding if needed and free rank zero.
Deleting the extra letter preserves all trace moments of the squared modulus since surviving terms have total shift exponent zero.
This gives the same bounded singular law and hence injectivity.
The scalar transform is \(\log|C/B|\), since the defining equation gives \(s=|C/B|^2(1-p)/p\).
Only this ratio cancels \(Q\).
The estimates of C1843 apply to the integral weights themselves, and interchanging them reverses time and negates the observable, preserving absolute drift and the covariance sum.

### Conditional estimates and transfer

A last nonzero iterate under \(\alpha^n-I\) would give a periodic moving label, impossible for a nonzero finitely supported sequence.
Thus even on the generated module the polynomial factor has period one.
The invariant projection on the full product keeps precisely the fixed frequencies, since square summability forces invariant Fourier coefficients to vanish on every infinite orbit.
Restriction as in C1842 preserves these projections for the observables and their translated products.

Write \(a(u)=\|F(u,\cdot)\|_\infty\) and take the original ordering.
The logarithmic remainder is nonnegative and at most \(F^2\), giving \(m\le\mu\le m+a^2\).
The independent lamp logarithm has mean zero and variance \(v_0=\tfrac12\sum_{n\ge1}n^{-2}=\pi^2/12\) by the cosine expansion in C1216.
Only differences of the finitely many moving positions can contribute to the covariance sum.
At each such lag, replacing the centered observable by the lamp logarithm costs at most \(4\sqrt{v_0}a+4a^2\) by conditional Cauchy–Schwarz, including lags where a lamp overlaps a translated input of \(F\).
The lamp alone contributes only at zero lag.
Hence \(V\) is bounded and \(V/v_0,\mu/m\to1\) uniformly on shrinking sublevels of \(m\).

On \(V>0,\ \mu/V\le1/t\) one has \(m\le\|V\|_\infty/t\).
For fixed \(0<\epsilon<1\) and large \(t\), that event contains \(m\le(1-\epsilon)v_0/t\) and is contained in \(m\le(1+\epsilon)v_0/t\), up to null sets.
On the larger sublevel \(V=v_0+o(1)>0\) uniformly.
Regular variation and then \(\epsilon\downarrow0\) give the weighted mass \(N(t)\sim v_0^{1+\beta}D(t)\), including \(\beta=0\).
The forward implication of C1843 allows the closed endpoint with multiplier one and gives precisely (2), with \(A_0=1/2\).

### Exponents and sources

In C1846 the inequalities \(0<r-a\beta\le1\) and \(s(\beta-1/k)>2\) put the selected simple root in the slope interval and yield \(\lambda>1\).
The damping exponent can be chosen after the size bounds since their powers are independent of \(a\).
The resulting ratio bound \(O((xy)^{a-2M-s})\) tends uniformly to zero on small mean sublevels by \(m\ge(xy)^{a+s}\).
The independent products give the required rational function, and \(q-D=j\) in the simple ray asymptotic gives exactly the logarithmic power in (1).
For rational \(\beta\) and fractional part \(w\) of a desired rational power, choose a sufficiently large even \(k\) divisible by the product of the denominators of \(w\) and \(\beta\).
Then \(l=kw\) and \(l\beta\) are integers.
The free integer \(j\) then gives the desired power.
Integration at \(p=2+\beta\) reduces to \(\int^\infty t^{-1}(\log t)^\gamma\,dt\), finite exactly for \(\gamma<-1\), with convergence below this order and divergence above it.

I checked the cited definition and unit disk integral in the IHES preprint of KZ01, Section 1.1, pp. 3–4, equation (1), and the opening paragraph in the facsimile of Lindemann's 1882 article, p. 213.
The disk gives \(\pi\in K\).
I accept Lindemann's statement that no nonzero polynomial over \(\mathbb Q\) vanishes at \(\pi\), without auditing his proof.
A nonzero rational polynomial vanishing at \(2+\pi\) would give one of the same degree vanishing at \(\pi\) by translation.
With \(l=0\), \(j=0\) gives divergence and \(j=-2\) gives convergence.
I found no missing source input at this scope.
The comparisons are accurate for C1216 with fixed lamps and for C1838 with free coefficients, whose stated range is rational \(\beta\ge1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1847_v1.md#statement) | All quantifiers, (1) and (2), the fixed group, injectivity, exponents and endpoint moments. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1847_v1.md#argument) | Entire construction, conditional calculations, tail transfer, moment test and transcendental examples. |
| [Finding](#finding) | [C1846](../../claims/Yin_C_A1846_v1.md#decision-initial) | Rational functions, uniform bounds, prescribed sublevels and choice of powers. |
| [Finding](#finding) | [C1030](../../claims/Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | Presentation, independent lamps and shift. |
| [Finding](#finding) | [C1825](../../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Two nonzero weights with finite labels and injectivity. |
| [Finding](#finding) | [C1840](../../claims/Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Scalar convention, ordering and reversal. |
| [Finding](#finding) | [C1842](../../claims/Yin_C_A1842_v1.md#decision-reviewed-weighted-criterion) | Period one, restriction, invariant means and conditional covariance sum. |
| [Finding](#finding) | [C1843](../../claims/Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Forward implication, constants and endpoint conventions for every nonnegative index parameter. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Independent lamp mean and variance and comparison with fixed coordinates. |
| [Finding](#finding) | [Lin82](../literature/Lin82/readme.md#yin) | Original transcendence statement in the facsimile on PDF page 5. |
| [Finding](#finding) | [C1844](../../claims/Yin_C_A1844_v1.md#definition-of-periods-and-the-fields-used-here) | Real periods and field convention. |
| [Finding](#finding) | [KZ01](../literature/KZ01/readme.md#yin) | Definition and disk example in Section 1.1. |
| [Finding](#finding) | [C1838](../../claims/Yin_C_A1838_v1.md#decision-reviewed-realized-boundaries) | Comparison with free coefficients. |
