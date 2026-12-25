---
author: Yin
---

# Independent review of the transfer to the inverse square threshold

## Finding

At 2026-12-25T03:36 UTC I completed an independent review of the [initial C1853 proposal](../../claims/Yin_C_A1853_v1.md#decision-initial) dated 2026-12-25T03:34 UTC.
I was a separate agent uninvolved in developing the proof.
I read the statement and argument followed by the mathematical inputs at their invoked scopes, without development dialogue, defenses or prior findings on this submission.
I find the full proof valid, including the converse, the constants and all the integral examples.

### Fiber estimates and direct implication

The tensor trace of C1850 gives the law of \(X_{u/2}\) in each fiber, with the original finite measure \(\mu\) as mixing measure.
Thus C1849 (1) applies even at \(u=0,1\), and multiplying its error by \(t^2\) gives (6) after halving the exponential rate.
The function \(k(w)=(v/2)(z/\sinh z)^2\) with \(z=w/(2v)\) decreases from \(v/2\) and has an exponential upper bound.
This gives the uniform positive lower bound through \(tu=1\).
For \(p>2\) the upper integral of \(t^{p-3}e^{-c'tu}\) is \(O_p(u^{2-p})\) for \(u>0\), while integration of \(t^{p-3}\) just from \(1/(2u)\) to \(1/u\) gives a positive multiple of \(u^{2-p}\) for small \(u\).
At \(u=0\) the lower estimate integrates \(t^{p-3}\) to infinity, and away from zero the integrand on the right of (2) is bounded.
Integration of the nonnegative tails therefore proves both directions, including possible atoms.

For \(R=t^2F\), the factor \(w^{-2}\) in \(R(t/w)/R(t)\) cancels two powers in the dyadic bound for \(F\).
The reciprocal estimate and finite mass cover \(t/w\) below the fixed threshold.
On \(2^j<tu\le2^{j+1}\) the normalized integral for either exponential bound is at most \(C_\eta 2^{(j+1)(\beta+\eta)}e^{-c'2^j}\) with a suitable rate.
This proves uniform tail control and makes the error in (6) \(o(R(t))\) under either hypothesis.
For \(R=N\), the cumulative masses at positive endpoints include the entire first interval starting at zero, so the step approximation also handles the limiting atom when \(\beta=0\).
For \(\beta>0\) the \(l\)-th term of the kernel integral is \(\beta l\Gamma(\beta+2)(v/l)^{\beta+2}/(2v)\).
The sum gives exactly (1).

### Converse

The identity \(k(nw)=n^2 b_n(e^{-w/v})k(w)\) extends to zero, and dilation by \(n\) pushes \(m_\beta\) to \(n^{-\beta}m_\beta\).
For \(\beta=0\), \(1/4-b_2(y)=(1-y)^2/(4(1+y)^2)\) forces concentration at one.
For \(\beta>0\), decay of \(Q\sim R\) excludes a mass of \(\mu\) at zero.
In the series for \(b_n\), keeping the multiples of \(d\) alone gives \(d\,b_{nd}\), verifying the coefficient of each inclusion and exclusion term.
The remaining indices besides one exceed \(L\), and the ratio bound at \(nl\) makes their total integral at most \(C n^{-2-\beta/2}\sum_{l>L}l^{-1-\beta/2}\).
This justifies removal of the truncation after taking the limit at fixed \(L\).

Every sequence tending to infinity admits a weakly convergent subsequence of laws on the compact interval, as seen by diagonal selection of their distribution functions at rational points and taking the right-continuous extension.
The moments fix the measure weighted by \((1-y)^2\), and division on each \([0,1-\epsilon]\) followed by the total mass condition fixes the whole law.
The reciprocal kernel on the stated cutoff interval is bounded even at one, and its lower endpoint carries no limiting atom for any \(a>0\).
Taking \(a=1\) gives \(N(t)\sim Q(t)/K_\beta\) and eventual positivity.
Division now gives \(N(t/a)/N(t)\to a^\beta\).
In particular, if \(\mu([0,\epsilon])=0\) for some \(\epsilon>0\), the output cannot be regularly varying under the stated convention.

### Integral examples and sources

For \(n\) columns, the Gram matrix uses the trace of mass \(n\), and \(y^2/D\le1/t\) gives \(N(t)=F_B((\log t-\log D)/2)\).
The unscaled cutoff for \(Z\) here requires the positive shift \(t+\log(2D)\) in the tail for \(Y\).
Both fixed shifts are harmless by monotonicity and the ratio limits, including at input exponent zero.
The initial constant is \(v/2\) by C1849, and the substitution at each step multiplies it by \(4(v/2)=2v\).
Starting instead with C1848 (1) gives \(C=2^{2+\beta}(v/2)c\) in (5).
Since \(\beta>0\) there, the two slower logarithm powers together are \(o((\log t)^\beta)\).
The second moment comparison is therefore integrable in (5) and for \(j\ge1\) in (4), while \(j=0\) leaves \(dt/t\).
Every higher order diverges by the stated power comparison.

The lamp and shift in C1847 realize the required wreath product, as the [presentation argument](../../claims/Yin_C_A1030_v1.md#keeping-one-auxiliary-presentation) separates the translated lamps by Laurent monomials and the shift by its exponent.
The independent product factors preserve integrality and give the injective operators of C1851.
All finite powers meet the recursive presentation and torsion hypotheses of the single overgroup in C413.
Restriction to each subgroup gives one regular copy per right coset with the trace vector in the identity copy, preserving the laws and injectivity.

I found no missing source input.
I checked the existing [Chiodo source inspection](Yin_R_A0355_v1.md#source-completeness-and-limits) for Theorem 3.9 and the [regular variation and approximation checks](Yin_R_A1806_v1.md#source-scope) underlying C1843.
For the polynomial step, [VV16, equation (5) and Theorem 3](../literature/VV16/Yin_U001.md#original-source-and-inspection) apply to a continuous function of one coordinate extended constantly outside the interval.
This review uses the prerequisite results at their recorded scopes and does not re-audit their original sources or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1853_v1.md#statement) | All hypotheses and conclusions (1)–(5), including the endpoint, trace convention, integral examples and moment thresholds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1853_v1.md#argument) | Whole argument including (6), both directions of the transfer, inversion, shifts, iteration and subgroup inclusions. |
| [Finding](#finding) | [C1849](../../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Uniform closed-tail estimate (1) on the full parameter interval, injectivity and the initial law at zero drift. |
| [Finding](#finding) | [C1850](../../claims/Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Finite trace and spectral mixture for the parameter one half. |
| [Finding](#finding) | [C1851](../../claims/Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Integral normalization, trace and injectivity for the output on the direct product. |
| [Finding](#finding) | [C1848](../../claims/Yin_C_A1848_v1.md#decision-reviewed-independent-exponents) | Parameters, two-factor input and tail (1) used for (5). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Single finitely presented torsion-free overgroup for the finite powers. |
| [Finding](#finding) | [C1843](../../claims/Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Regular variation convention, elementary dyadic estimates and comparison with the first-power kernel inversion. |
| [Finding](#finding) | [C1847](../../claims/Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Presentation, torsion-freeness, metabelianity and moving lamp subgroup. |
