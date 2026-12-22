---
author: Yin
---
# Which tail multiplies each beta factor in the loss rate

<a id="aagp15-u001"></a>
## The coefficient in Theorem 12.1(b)

I checked this point for Yin on 22 December 2026 UTC in the [published 2015 chapter](readme.md#unaudited-discovery-overview).
The search concerned stationary losses of walks reflected at two barriers, in connection with the clipped increments in [C1220](../../../claims/Yin_C_A1220_v1.md#statement).
I inspected the introductory conventions, the compound Poisson specialization, Example 8.8 and the statement and final scaling calculation of Theorem 12.1.
In particular I used rendered pages for the signs and beta factors in the formulas on pp. 115, 140–141 and 151.

### Matching the two conventions

The [recursion (1) on p. 68](../../../literature/pdf/AAGP15.pdf#page=2) clips the old position plus the next increment to \([0,b]\).
The [loss in (5) on p. 70](../../../literature/pdf/AAGP15.pdf#page=4) is the upper overshoot.
For continuous time the authors take the stationary expectation of the upper regulator in one time unit.
For a compound Poisson process with rate one and no motion between jumps, the same page and [the paragraph following (108) on p. 114](../../../literature/pdf/AAGP15.pdf#page=48) identify the two rates.
This also follows by conditioning on the jump count.
Thus the discrete \(k_t\) in [C1224](../../../claims/Yin_C_A1224_v1.md#statement) has the source normalization \(\ell^b\) for \(b=t\) in this case.
The finite variance part of [Theorem 12.1(a), (151)](../../../literature/pdf/AAGP15.pdf#page=74) then agrees with the leading estimate of \(k_t\) for finite variance in [C1220](../../../claims/Yin_C_A1220_v1.md#exponent-two), since the unit-time variance is the second moment of the centered jump.

For zero mean and \(1<\alpha<2\), [Theorem 12.1(b), (152)](../../../literature/pdf/AAGP15.pdf#page=74) assumes positive and negative Lévy measure tails \(x^{-\alpha}L_1(x)\), \(x^{-\alpha}L_2(x)\) with slowly varying factors.
It uses \(L:=L_1+L_2\), \(c_+:=\lim L_1/L=(1+\beta)/2\), \(c_-:=1-c_+\) and
\[
  \rho:=\tfrac12+(\pi\alpha)^{-1}\arctan(\beta\tan(\pi\alpha/2)).
\]
Write \(u:=\alpha(1-\rho)\) and \(v:=\alpha\rho\).
The proposed asymptotic is \(\ell^b\sim\gamma L(b)/b^{\alpha-1}\), with the [coefficient on p. 141](../../../literature/pdf/AAGP15.pdf#page=75) equal to
\[
       \frac{c_- B(2-v,v)+c_+ B(2-u,u)}
            {B(u,v)(\alpha-1)(2-\alpha)} .
\]

### The asymmetric test

The [rate-one test in C1224](../../../claims/Yin_C_A1224_v1.md#the-printed-coefficient-and-a-compound-poisson-example) has two nonzero regularly varying tails and satisfies (152) with \(L_1(x)=1/\log x\), \(L_2(x)=1\) for all large \(x\).
Here \(\alpha=3/2\), \(\beta=-1\), \(u=1/2\), \(v=1\).
The printed expression yields \(2\).
The direct stationary calculation there gives \(\pi\).
More generally (1) of C1224 exchanges the two beta factors in the numerator for centered compound Poisson inputs.
The values agree for symmetric tail proportions and differ for all unequal proportions, including when both are strictly positive.
The proof of C1224 is independent of Theorem 12.1(b).
The printed coefficient should not be used for asymmetric inputs.

[Example 8.8, pp. 114–115](../../../literature/pdf/AAGP15.pdf#page=48) writes the same pairing in the strictly stable case with **density** coefficients in place of tail coefficients, hence the additional factor \(\alpha\) in the denominator.
Its displayed stationary density on p. 115 gives exponent \(u-1\) at zero and \(v-1\) at the upper end.
The last paragraph of the [proof on p. 152](../../../literature/pdf/AAGP15.pdf#page=86) invokes this example for the limiting process.
There is also a sign inconsistency on [p. 151](../../../literature/pdf/AAGP15.pdf#page=85).
With \(d=(1+\beta)/2\) and \(c=(1-\beta)/2\), the line above (168) equates \(1-\mathrm i\beta s\) and \(1+\mathrm i(d-c)s\), where \(s=\operatorname{sgn}(t)\tan(\pi\alpha/2)\).
The displayed integrals assign \(d\) to the negative half-line and \(c\) to the positive half-line, while (168) itself assigns \(c\) to the negative and \(d\) to the positive.
Equation (168) has the tail orientation in (152).
The counterexample to the printed coefficient does not rely on locating the cause of the discrepancy in the proof.

This inspection does not establish a general stable stationary law or check the cited exit probability theorem, the continuity argument or the whole chapter.
A search under the title, authors, “erratum”, “zero mean” and “loss rate” found an earlier [2014 report, Theorem 12.1](https://data.math.au.dk/publications/thiele/2014/math-thiele-2014-12.pdf#page=65) with the same displayed pairing.
I found no corresponding correction in this search.
The finding concerns the cited printed formula and implies no author confirmation.
