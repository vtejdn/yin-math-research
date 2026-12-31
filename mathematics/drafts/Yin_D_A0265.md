---
author: Yin
---

# Local sums of squares and the accumulation of short correlations

For A0006 v2 on S49, D264 used a different Gram trial at each power.
Here we seek a two-sided test on arbitrary groups without a coset hypothesis.
C1757 uses the same Fejér polynomials but a prescribed list of squares.
C1322 uses successive corrections to a single column.
C1201 supplies the comparison with costs of extending a state by sums of squares.
The new object is the least norm remaining after adding arbitrary sums of squares of bounded radius to \(I-m^2 X\), where \(X=A^*A/K^2\).
Use \(A\) integral of total coefficient sum at most \(K\), \(K\ge1\) integral, with input size \(k\).
The trace sums regular traces on the \(k\) coordinates.

## A local maximization

Let \(S\) consist of all labels of \(A\), their inverses and the identity.
Take the Hilbert space of selfadjoint matrices supported in \(S^{2m}\) with trace Hilbert norm.
Use the cone of sums of \(B^*B\) for rows supported in \(S^m\).
Its Gram parametrization by positive semidefinite matrices on the \(k|S^m|\) positions is closed since the coefficient trace recovers the trace of the parameter.
The minimum squared norm \(\gamma_m\) after adding this cone to \(I-m^2 X\) is the maximum of
\[
               \frac{L(I-m^2 X)_+^2}{\|L\|_2^2}
\]
over nonzero real linear forms on the selfadjoint space nonnegative on that cone.
Use the positive part after scalar evaluation.
This follows from the projection inequalities and the identity of the primal minimizer with a feasible vector for the dual.
The maxima decrease with \(m\), since a form may be restricted and is nonnegative on \(X\).
The positive spectral part of \(I-m^2 X\) supplies a lower bound \(\mathrm t(I-m^2 X)_+^2\) by restriction of its trace functional.

## A polynomial of the right degree

Use \(K_m(\sin^2 u)=\sin^2(mu)/(m^2\sin^2 u)\) as in C1757 and
\[
  1-K_m(x)=4m^{-2}\sum_{d=1}^{m-1}(m-d)\sin^2(du),\qquad x=\sin^2 u.
\]
To implement the majorant by sums of squares, expand
\[
        d^2 x-\sin^2(du)=4x\sum_{l=1}^{d-1}(d-l)\sin^2(lu).
\]
Here \(x\sin^2(lu)=x^2 U_{l-1}(\cos u)^2\), with the second kind Chebyshev polynomial of parity \(l-1\).
Thus the summands are ordinary squares or \(1-x\) times squares.
The latter factor admits a short sum of squares since \(A\) is a sum of at most \(K\) signed matrix units times group elements.
For \(A=\sum A_i\) padded by zero matrices to \(K\) terms, use
\[
    K^2 I-A^* A=
       K\sum_i(I-A_i^*A_i)+\sum_{i<j}(A_i-A_j)^*(A_i-A_j).
\]
The remaining linear term in \(K_m-(1-m^2 x)\) has nonnegative coefficient.
This puts the majorant in the admissible class with no more than linear radius.

Consequently
\[
          \mathrm t(I-m^2 X)_+^2\le\gamma_m\le\mathrm t K_m(X)^2 .
\]
The bounds agree exactly on the kernel.
On dyadic \(m\) their differences from \(\mathbf 1_{m^2 x\le1}\) are absolutely summable with an absolute constant for every \(0<x\le1\).
Thus the weighted successive decreases \(j(\gamma_{2^j}-\gamma_{2^{j+1}})\) recover the omitted negative logarithm up to a bounded cost per input, without any rank data.
The test uses only an ordinary finite positive semidefinite constraint on overlapping rows of the local translation graph.

## Single integer vectors

One can also take all finite integral columns \(v\) and use only the Fourier coefficients of \(v v^*\) in \(S^{2m}\) in the denominator of the dual quotient.
Using several columns gives the same supremum for infinite groups by sending them to sufficiently separated right translates.
The unrestricted column supremum is squeezed between the same two traces by approximating the positive square root of the lower spectral function with group polynomials.
The local optimization therefore has a finite presentation and a comparison with actual trial vectors, without requiring that every truncated positive kernel extend.
