---
author: Yin
---

# Removing the variation of the binomial weights in the direct construction

For A0006 v2 on S49, C2798 and C2799 obstruct using the actual first \(s\) binomial weights in C1108.
Can the effective construction keep its saving with all those weights equal to one?
Keep \(P,d,s,r_0,R,S\), the digit split and all primes.
Put \(M=2r_0-1\), change the line length to \(N=M+s\) and use as \(c_t\) the coefficients of
\[
             (1-X)^M \sum_{j=0}^{s-1}\binom{M+j}{j} X^j .
\]
They equal one up through \(s-1\) by the negative binomial expansion.
The polynomial has degree at most \(N-1\) and a zero of order \(M\) at one.
Thus the moments vanish through \(2r_0-2\), both in the interpolation step and in the pairing with columns of the inverse Toeplitz matrix at (20).
In particular the inverse interpolation in the first \(r_0\) columns still works although \(N\ne 2r_0\).
The remaining coefficients have \(O(N)\) bits.
The row weights cost no new multiplications of unstructured columns since they are inserted in the variable \(t\)-kernels after reduction modulo each table modulus.
All point and line estimates use \(N=O(P^{1-\delta})<P\), each row number occurs once on a line, and the original bounds appear unchanged.
The Schur complement would now be \(-(\zeta-1)\) times a diagonal of group labels divided by \(Q\), with no scalar depending on the original input position.

More generally if prescribed integers \(a_0,\ldots,a_{s-1}\) have \(O(P^{1-\delta})\) bits, multiply \(\sum a_jX^j\) by \((1-X)^{-M}\) modulo \(X^s\) and then by \((1-X)^M\) without truncation.
This controls the exact residuals at no asymptotic cost.
For \(a_j=1\) the obstruction by different weights disappears.
Test whether the remaining constraints on the same inverse column still prevent using these rows, or permit an actual common realization.
