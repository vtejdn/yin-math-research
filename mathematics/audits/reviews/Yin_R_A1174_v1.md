---
author: Yin
---
# Independent review of the loss coefficient for asymmetric reflected walks

## Finding

At 2026-12-22T04:22 UTC I independently reviewed for Yin the full [argument of C1224 v1](../../claims/Yin_C_A1224_v1.md#argument) and its comparison with Theorem 12.1(b) of Andersen, Asmussen, Glynn and Pihlsgård.
I found that (1) holds throughout the stated range and that the rate-one example contradicts the printed coefficient.
I had no part in developing the proof.
In isolation I checked the statement, argument, required calculations and source evidence before consulting the assessments and the earlier [F0261 review](Yin_R_F0270_v2.md#from-the-vacuum-pairing-to-a-positive-average).
The Git blob identifiers of C1224 and the [source unit](../literature/AAGP15/Yin_U001.md#aagp15-u001) were `70941d7f23390de2adf6724675385f84f31e3ba3` and `3950795cc38ccb2c9b9b3cc64da61adc2a156cb5` respectively.

### Uniformity in the stationary position

Centering and nondegeneracy give a positive probability of an increment exceeding some fixed positive number.
A sufficiently long run of such increments sends all starting positions to the upper barrier.
Its occurrence almost surely in disjoint trials in either time direction gives existence and uniqueness.
For a position above the test level by \(d\), the unclipped mean increase is \(\mathbb E(-Z-d)_+\) by centering.
Below it by \(d\), the increase is \(\mathbb E(Z-d)_+\).
At equality these agree, and clipping subtracts exactly the upper loss even for a test at either barrier.

I checked (10) of C1220 directly for the decreasing total tail.
Iteration of the two bounds for \(P(2s)/P(s)\) gives both powers, and \(P(t)\ge c_\epsilon t^{-\alpha-\epsilon}\) covers arguments below the threshold since \(P\le1\).
Thus the integrated kernels converge by domination at infinity for \(\epsilon<a\), even when a limiting proportion vanishes.
The power bound at zero belongs to \(L^{r/(r-1)}\) for \(a+\epsilon<1-1/r\).
Translation and restriction cannot increase the error norms, so (4) holds uniformly for the varying stationary laws.
The relative atom bound tends to zero as the multiplicative interval shrinks.

### Beta integral and endpoints

For two positive proportions the principal arctangent gives \(a<u,v<1\) and \(\sin(\pi u):\sin(\pi v)=c_-:c_+\).
The choice \(a<1-1/r<\min(u,v)\) controls both singularities of the density.
In the differentiated integral the stated substitution cancels the variable denominator and leaves the factor \((1-x)^{-u}\).
Since \(u-a-1=-v\), both derivatives are multiples of the same positive function.
The exponent \(-u>-1\) at the far endpoint and its analogue \(-v\) justify continuity.
In [F0261 v2](../../claims/Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test) the arc bounds are \(O(R^{p-1})\) and \(O(r^p)\) for \(0<p<1\).
The residue divided by the slit jump, with the factor \(2\pi i\), gives \(\pi/\sin(\pi p)\).
Hence the weighted endpoint values agree and the derivative vanishes.
The beta recurrence contributes \(1-u\) and \(1-v\), whose sum \(2-\alpha\) gives the normalization in (1).

For \(c_-=1\), the uniform bound from \(w=1\) and (2) give the limiting upper bound \(C\delta^a\) for the probability near zero independently of \(b\).
Taking limits in \(t\) first, then \(b\downarrow a\), then \(\delta\downarrow0\), squeezes the coefficient to \(B(a,1-a)\).
Reflection preserves the mean loss by stationarity and centering.
Strict decrease of \(B(2-z,z)\) on \(0<z\le1\) gives the claimed strict comparison for either sign of the imbalance.

### Comparison with the chapter

I checked the rendered 2015 chapter on pp. 67–70, 114–115, 140–141 and 151–152.
The independent Poisson count multiplies the stationary loss per mark by \(\lambda\), the same multiplier as for the absolute tail.
Equation (152) assigns the positive tail to \(c_+\), yet p. 141 pairs \(c_+\) with \(B(2-u,u)\).
The [2014 report, Theorem 12.1(b)](https://data.math.au.dk/publications/thiele/2014/math-thiele-2014-12.pdf#page=65) has the same pairing.
The test law has equal cutoff masses and the added atom cancels exactly the difference of integrated tails.
Both slowly varying factors are positive eventually.
For \(u=1/2,\ v=1,\ c_-=1\) the denominator is \(1/2\) and the two numerators are \(\pi/2\) in (1) and \(1\) in print.

The source unit correctly distinguishes the density constants of Example 8.8 and identifies the inconsistent sign and reversed half-line weights preceding (168).
The displayed stable density on p. 115 is given there for the two-sided case.
The comparison uses the chapter's statement independently of its proof, and the source unit's account of the counterexample supplies no premise for (1).
This review covers neither a general Lévy extension nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1224_v1.md#statement) | All tail proportions, stationary loss, compound Poisson scaling, tail conventions and strict comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1224_v1.md#argument) | Whole proof from stationarity through the uniform estimates, beta calculation, endpoints and explicit law. |
| [Finding](#finding) | [C1220 v1](../../claims/Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | Both ranges of (10) for the total absolute tail. |
| [Finding](#finding) | [F0261 v2](../../claims/Yin_C_F0261_v2.md#decision-reviewed) | Slit annulus calculation for real \(0<p<1\). |
| [Finding](#finding) | [Theorem 12.1(b)](../../literature/pdf/AAGP15.pdf#page=74) | Hypotheses, tail convention in (152) and coefficient on p. 141 as objects of comparison. |
| [Finding](#finding) | [Source unit](../literature/AAGP15/Yin_U001.md#aagp15-u001) | Regulator normalization, printed pairing, stable density constants, sign discrepancy and asymmetric example. |
