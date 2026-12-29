---
author: Yin
---

# Residue tests for the symmetric quadratic law

I am testing the endpoint mechanism of [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on 29 December 2026 UTC for Yin.
A rational group matrix with the law in [C2218](../claims/Yin_C_A2218_v1.md#a-single-law) would give a single divergent logarithm.
At the target \(c=1/8\), take \(q=-8\) in (4) there.
For arbitrary complex coefficients a realization still requires that only finitely many primes divide any of the rational moment denominators.
Under the respective hypotheses on reduction, both the [operator](../claims/Yin_C_A2235_v1.md#statement) and the [formal determinant](../claims/Yin_C_A2244_v1.md#statement) must be transcendental in finite characteristic.
I am looking for an obstruction using the equations before any algebraicity restriction.

Use \(y=x^2\) and \(A,B,L,\Delta\) of [C2218 (5)](../claims/Yin_C_A2218_v1.md#a-test-at-good-primes).
For odd \(p\nmid q\), a reduction integral at \(p\) would give a functional \(\Lambda\) over \(\mathbb F_p\) with \(\Lambda L=0\) and \(\Lambda(1)=1\).
The diagonal of \(L\) in monomials is \(1-q^n\).
Writing \(r\) for the order of the residue of \(q\), first test for a constant in the image at degree \(r\).
If this fails, inspect the resonant degrees beyond it, keeping the term \(\Delta f\Delta g\) in
\[
           A(fg)=(Af)(Ag)+(\Delta f)(\Delta g).
\]
In particular \(\Lambda(\Delta f\Delta g)=0\) whenever \(Af=aBf\), \(Ag=a^{-1}Bg\).
Either member may be replaced by its \(p\)-th power for \(a\in\mathbb F_p^\times\).

## Precision at the first two resonances

A check at \(p=353\), \(q=-8\) separates the exact denominator question from the finite-field test through a given degree.
The order is \(r=88\).
For \(L(V_N)\) the first occurrence of \(1\) in the image is at \(N=440=p+r-1\).
The actual rational moments have their first denominator divisible by \(353\) at \(n=176\).
Thus treating a free coordinate at the first singular row as arbitrary in the next singular row can lose information.

Here is my reproducible check for this preliminary observation.
For \(1\le n\le440\) eliminate the polynomials \(L(y^n)\) in increasing input order.
The coefficient of \(y^j\) in row \(n\) is
\(\binom{2n}{2j}-(-1)^{n-j}\binom nj q^n\).
Reduce the row by previously retained rows in decreasing pivot degree and normalize leading coefficients to one.
The first row reducing to a nonzero constant gives the finite-field cutoff.
For the rational check start \(M_0=1\) modulo \(353^3\).
For \(1\le n\le176\), negate the sum of the coefficients below the diagonal times the previous moments and divide by \(1-q^n\).
At multiples of \(88\) the divisor has valuation one in this range.
A numerator zero modulo \(353\) allows division at a loss of one digit.
A nonzero numerator modulo \(353\) at the second multiple detects the denominator.
The cutoff alone does not give infinitely many primes.
The next issue is whether the congruence at the second multiple can be made uniform in the order, possibly using the higher precision forced by the later multiples.
