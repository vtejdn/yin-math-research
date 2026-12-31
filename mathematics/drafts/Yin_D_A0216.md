---
author: Yin
---

# An integer at the exact real endpoint without any determinant loss

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the simultaneous last denominators of [C2567 (6)](../claims/Yin_C_A2567_v1.md#moving-to-the-last-admissible-integers).
The aim is to separate even exact endpoint contact from the needed growth of the logarithmic integral.
The first probe in [D214](Yin_D_A0214.md) has only inverse polynomial accuracy.
This one attempts equality on a single group at fixed coefficient and dimension cost.
A lower bound on spacing of the endpoints from integers would then fail, and the next test would have to involve mass.

## A free product with a tunable variance

Use \(G=F(a,b)\times\langle z\rangle\).
Fix a circle value of \(z\).
For \(a\) and for \(b\) take the same positive invertible cyclic function, giving operators \(A,B\) of common trace \(c\).
Then
\[
                        H=A^{-1}+B^{-1}-1/c\ge P_e/c,
\]
where \(P_e\) is the identity word projection.
Indeed \(A^{-1}\) dominates \(1/c\) times the projection selecting the single word not starting on the \(a\)-axis in each right coset of that axis, by Cauchy–Schwarz.
Similarly for \(B^{-1}\), and the selectors add to \(I+P_e\).
This gives injectivity and \(\tau(H^{-1})\le c\) by testing the regularized inverse on the identity.
If \(\tau((A/c-1)^2)=1\), repeated centered factors \(A/c-1,B/c-1\) on alternating axes give approximate null vectors.
Use the sum of all these products through length \(N\) applied to the identity.
The norm squared is \(1+2N\) and each selector inequality is an equality away from the last generation, with bounded total error there.
Thus the bottom is zero.
It suffices to attain the variance at one value of \(z\), by continuity of the operator field.

## A moving trace and fixed integral data

Take \(l\) large,
\[
  D=|1-a/2|^2,\quad
  P=|1+a+\cdots+a^{15}|^2/16,\quad
  \rho=|1+z|^2/8,\quad
  A=1+\tfrac18\operatorname{Re}\big(a^l/(1-a^{-1}/2)\big)+\rho(P-1).
\]
Its constant coefficient in \(a\) is \(c=1+2^{-l-3}\).
It is bounded below by \(1/4\).
The perturbation of norm at most \(1/4\) has too small a variance at \(\rho=0\), while at \(\rho=1/2\) the variance should exceed \(c^2\) by the explicit norm of \(P-1\).
Thus the critical value occurs.
The matrix \(A^{-1}+B^{-1}-1\) has bottom \(-1/(2^{l+3}+1)\).

Realize \(A^{-1}=D/Q\) with \(Q=DA\) a positive Laurent polynomial.
Choose \(M\) so \(MQ-D\) is a sum of squares of rational Laurent polynomials of bounded cost.
The coefficients can be expanded from \(1-\rho=1/2+|1-z|^2/8\) and completed squares in the term \(\operatorname{Re}(a^l(1-a/2))\).
Then \(M-A^{-1}\) is the Schur term on copies of \(Q\).
Do this also for \(B\).
Use \(2M-1\) on the first coordinate, clearing rational coefficients by an integral scaling of auxiliary coordinates only.
This gives a bounded order integral \(Y\) with the desired negative threshold, and the positive correction is on its first position.
At \(n=2^{l+3}+1\) obtain exact contact with the real endpoint, positivity and injectivity, and a uniform bound on the trace of the inverse.
Use several equal first-coordinate rows by splitting \(1/n\) into any fixed number of positive integral reciprocals.
The simultaneous endpoint distances are all zero.
This tests (6) exactly without giving (4) or a torsion-free violation.
