---
author: Yin
---

# Accuracy of logarithmic determinants from short relations

## Finding

At 2026-12-24T22:53 UTC I found that the full argument of [C1792 v1 through its initial decision](../../claims/Yin_C_A1792_v1.md#decision-initial) of 2026-12-24T22:51 UTC proves both estimates and the claimed sharpness for two terms per level.
I performed this initial independent inspection for Yin in an isolated agent context, with no role in proof development.
I received the fixed proposal, its invoked inputs and the governing rules without proposer discussions, defenses or prior findings on this submission.
I checked the mathematics before consulting the reviews of the prerequisites.
This finding concerns the Claim alone.

### Binomials and the stationary comparison

After combining equal labels, a two-term weight gives a nonzero frequency \(a\) of infinite order.
Its character has uniform circle law since every nonzero power has zero integral.
Factoring out the larger coefficient gives Fourier coefficients of moduli \(r^{|j|}/(2|j|)\) at \(ja\), with \(0<r\le1\).
Square summability gives the radial limit in \(L^2\), identified by pointwise convergence off the single exceptional phase.

On an orbit of length \(q\) the centered sum of one character has squared norm \(h-h^2/q\) for \(h=n\bmod q\), and on an infinite orbit it has squared norm \(n\).
Taking the triangle inequality within each orbit before squaring gives (4).
Torsion freeness embeds the frequencies in the rational vector space, where the times preserving the line form a subgroup since the action is invertible.
For a trivial stabilizer or a return multiplier of modulus one, at most two indices occur in each orbit, so square summability suffices.
Otherwise the weight of all pairs at positive return distance \(l\) is at most \(\sum_{m\ne0}(4|p|^l q^l m^2)^{-1}\) by coprimality.
Even including reversed pairs this sums uniformly since \(|p|q\ge2\).
Truncation and continuity of the centered averages give (3), with monomials contributing zero.

For two nonzero weights (3) gives \(V_n\le Cn\) for the log difference, irrespective of the coefficient scales.
After division by \(2b\), the larger weight has an exponentially decaying negative log tail by C1790 (4), and the other log is individually square integrable.
Reversal if needed preserves the variance.
Thus C1789 (3) applies at \(\beta=1/2\) with zero logarithmic exponent in the variance, leaving exactly two logarithmic powers in the upper bound at threshold \(2b e^{-t}\), which covers (2).
The one-weight case follows directly from the sublevel bound.
By the determinant formula the error in (5) is bounded by the sum of the two centered average norms, using (3) here and C1790 (2) for \(s>2\).

### Polynomial degree and error

In the average of truncations, exactly \(\min(m,(j-m)_+)\) truncations omit frequency \(j\).
Away from the two joins the absolute second differences of the resulting error coefficients are \(O(j^{-3})\) for \(j>m\) and zero below the support.
The joins cost \(O(m^{-2})\) in total.
For positive modulus the complex series converges, so taking the second difference and using \(|1-e^{i\theta}|=2|f|/s\) gives the asserted quadratic decay.
With \(z=m|f|\), the ranges \(2^k\le z<2^{k+1}\) and \(2^{-k-1}\le z<2^{-k}\) for \(k\ge0\) contribute at most \(C_s m^{-a}2^{(a-2)k}\) and \(C_s m^{-a}(1+k)2^{-ak}\), respectively.
Both sums converge also at \(a=1\).
The harmonic sum between \(m\) and \(4m\) bounds every dyadic increment, and \(L_1\) is bounded directly.
Stationarity and the Lipschitz bound for the maximum preserve the \(L^1\) error without any factor of \(n\).

If \(|D_j|\le B_s\), choosing \(K=\lceil(1+2eB_s)M\rceil\) bounds each Taylor error by \((v/(2M))^{K+1}\) on the integration interval.
The partial products have modulus at most \((1+2^{-K})^{1+\log_2 M}\), uniformly bounded.
Consequently the integrated product error is \(O((1+\log M)2^{-K}/M)\), and the discarded tail costs at most \(2c_0/M\).
Keeping the phase of \(c\) exact makes both estimates uniform in the scale ratio.
For each fixed \(c\) the real numerator vanishes to second order at zero coefficient by coefficient, so integration gives a polynomial of degree at most \(2K(2M-1)\).
The extra \(M^{-1}\) error is absorbed by \(M^{-a}\).

### Relation length and sharpness

Relations of length at most two determine the partition of labels including the identity.
The two cyclic degrees are distinct, so the zero cases, combined coefficients and all recorded scales agree.
In a degree \(j\) monomial the \(j\) differences commute after transport.
Ordering their sites in \([0,n-1]\) costs at most \(2(n-1)\) shift letters including the return, regardless of the orientation of the action.
Thus the Haar expectations of the common polynomial agree under the proposed length bound.
One can take \(n=\lfloor R/4\rfloor\) and the largest dyadic \(M\) with \(C_s''M^2\le R/2\) for large \(R\).
Then \(a/2\ge\beta_s\) gives (1), including the one-weight case by direct integration of (6).
For bounded \(R\), integration of C1790 (4) bounds the normalized mean log of the larger weight below uniformly, and the norm gives the stated upper bound.

Translating the lamp marking by one conjugates the marking in both groups and gives \(1-u(1-u^{-1}xu)\).
The shift coordinate remains infinite, and reduction modulo \(2R+1\) is injective on the whole interval of possible lamp positions before translation.
The circle and line therefore agree on all required tests.
The Fourier expansion of \(\log|1-x|\) at \(r=1\) gives mean zero and variance \(\frac12\sum_{j\ge1}j^{-2}>0\).
The lamp variables are independent on the line, so C1216 (1) applies with window range zero.
Its injectivity identifies the logarithms including the zero convention, and the absolute difference times \(\sqrt R\) tends to \(\sqrt{v/(4\pi)}>0\).

### Source scope

I checked the invoked arguments and their hypotheses against the selected versions below.
The existing findings [R1751](Yin_R_A1751_v1.md#finding), [R1752](Yin_R_A1752_v1.md#finding) and [R1167](Yin_R_A1167_v1.md#finding) cover the corresponding stationary, Fourier and period-sum inputs.
I found no missing source for the deductions in C1792.
This inspection does not repeat the underlying literature audits or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1792_v1.md#statement) | Simultaneous vanishing, the uniform estimate (1), integral examples for every sufficiently large integer radius and the single-operator bound (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1792_v1.md#argument) | Whole proof including (3)–(6), the maximum, polynomial degree, transport length, degenerate cases and the lamp example. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary determinant formula, reversal and (3) for positive exponential decay and linear centered variance. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Equations (2)–(7) at the invoked scopes, the character estimate before Cauchy–Schwarz, trace convention and normalization. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Moving lamps, injectivity and the logarithmic determinant asymptotic in (1) for the independent single-lamp example. |
