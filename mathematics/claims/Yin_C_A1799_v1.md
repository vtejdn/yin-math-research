---
author: Yin
---

# A term-independent power for Mahler measure under monomial substitution

A monomial substitution with no short new relation changes logarithmic Mahler measure by at most a constant times the reciprocal of the relation length, up to two logarithms, after scaling by the support diameter.
The constant depends only on the number of terms.
Three terms with varying integral coefficients force at least this much power loss.
Even for fixed integral polynomials, no single higher power can hold across all term counts.

I obtained the estimates and examples on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For comparison, [Brunault, Guilloux, Mehrabdollahei and Pengo, Theorem 4.1 on p. 1420](../literature/pdf/BGMP24.pdf#page=15) give the explicit bound
\(8(36ek)^{n-1}\log^n(\rho)(D/\rho)^{1/(k-1)}\)
for \(k,n\ge2\) above their threshold (2.2).
Their section 4.1 also discusses exponential convergence when there is no torus zero.
Here the power is independent of \(k\) even in the presence of zeros.
The proof uses [C1798](Yin_C_A1798_v1.md#statement) and does not use either literature estimate.

## Statement

Let \(P\) be a Laurent polynomial in \(n\) variables with \(k\ge2\) nonzero terms and complex coefficients.
Let \(D\) be the diameter of its support in the maximum norm.
For an integral \(m\times n\) matrix \(A\), let \(P_A\) replace each exponent vector \(a\) by \(Aa\), and set
\[
  \rho=\min\{\|v\|_\infty:0\ne v\in\mathbb Z^n,\ Av=0\},
\]
with minimum \(+\infty\) for the empty set.
Let \(m(P)\) denote the Haar mean of \(\log|P|\) on the unit torus.
For \(D<\rho<\infty\) one has
\[
                  |m(P_A)-m(P)|\le C_k\frac D\rho
                                     \log^2(2\rho/D).                 \tag{1}
\]
The same bound holds for the mean absolute difference of the two logarithms in a coupling of their laws.
For \(\rho=\infty\) the laws coincide.

For each fixed positive integer \(h\) there is a fixed integral Laurent polynomial \(P\) in two variables for which \(A_N=(1,N)\), \(N\to\infty\) through positive integers, gives
\[
           m(P_{A_N})-m(P)\sim -c_h N^{-1-1/(2h)},\qquad c_h>0.       \tag{2}
\]
In particular a uniform improvement of the power one by any fixed positive amount fails even with constants depending on the polynomial.
For three fixed exponents and variable integral coefficients there are \(P_N\) for which
\[
           m((P_N)_{A_N})-m(P_N)\sim -c N^{-1},\qquad c>0.           \tag{3}
\]

## Argument

### Passing to the torus of the terms

Multiply by the inverse of the first monomial, leaving exponents \(0,b_1,\ldots,b_{k-1}\), each of norm at most \(D\).
This operation also preserves the modulus after substitution.
Divide by the maximum coefficient modulus, shifting both logarithms by the same constant.
All exponents remain distinct because \(\rho>D\).
Use the images of the original and substituted tori under the respective lists of characters with exponents \(b_i\) and \(Ab_i\).
These images are compact connected subgroups of the \((k-1)\)-torus, with Haar pushforwards, and have torsion-free character groups since a continuous map from a connected group into a finite subgroup is constant.
A character with label \(u\) is trivial on the second image when \(A\sum_i u_i b_i=0\).
If \(D\|u\|_1<\rho\) this is equivalent to triviality on the first image.
For \(\rho=\infty\) all character integrals agree, proving equality in law.

For finite \(\rho\ge 3D\) apply [C1798 (1)](Yin_C_A1798_v1.md#statement) with \(N'=\lceil\rho/D\rceil-1\).
This gives the coupling and (1).
For \(1<\rho/D<3\) independent sampling suffices by the common coefficient normalization, the upper bound \(\log k\) and [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).

### An exact formula for the examples

Both examples, after dividing out a common scalar if necessary, are \(a(w)-z\).
We write \(a(t)\) for \(a(e^{it})\) and \(d\nu(t)=dt/(2\pi)\) on \([-\pi,\pi]\).
In both cases \(|a(t)|>1\) except at \(0\) and
\(\int |a(t)|^{-j}d\nu(t)=O(j^{-\eta})\) for some \(\eta>0\), with a constant allowed to depend on the polynomial.
Thus the series for \(\log|1-z/a(w)|\) may be integrated termwise before and after the substitution, since the sum of the integrals of the absolute values is finite.
The two-variable mean kills every summand, and the term \(\log|a|\) has unchanged mean.
After substitution the summand with \(z^j\) integrates to zero unless \(N\mid j\), by rotation by \(2\pi/N\).
Using \(t\) for the angle of \(z^N\) gives the difference
\[
           -\sum_{\ell=1}^{\infty}\frac{1}{N\ell}
               \operatorname{Re}\int e^{i\ell t}a(t)^{-N\ell}d\nu(t).
                                                                        \tag{4}
\]
The shortest kernel length is \(\rho(A_N)=N\).

### Fixed polynomials

Take \(a(w)=1+(2-w-w^{-1})^h\).
Then \(\log a(t)\sim t^{2h}\) near zero and \(\log a(t)\ge c'_h t^{2h}\) on the full integration interval for some \(c'_h>0\).
This gives the required integral estimate with \(\eta=1/(2h)\).
For each fixed \(\ell\), put \(x=(N\ell)^\eta t\).
The integrand after rescaling, extended by zero off the new interval, is bounded in modulus by \(e^{-c'_h x^{2h}}\) and tends pointwise to \(e^{-x^{2h}}\).
The rescaled integrals are uniformly bounded in \(N,\ell\), so dominated convergence in (4) gives (2) with
\[
               c_h=\frac1{2\pi}\int_{\mathbb R}e^{-x^{2h}}\,dx
                                  \sum_{\ell=1}^\infty \ell^{-1-\eta}.
\]
Given any proposed larger power, take \(h\) so large that \(1+\eta\) is strictly smaller than that power.

### Three fixed exponents

Take \(P_N=N+1-w^{-1}-Nz\), so after division by \(N\) we use
\(a_N(w)=1+(1-w^{-1})/N\).
Since
\[
        |a_N(t)|^2=1+2(N^{-1}+N^{-2})(1-\cos t),
\]
we have \(N\log |a_N(t)|\ge c' t^2\) for an absolute \(c'>0\).
This gives the required integral estimate for each \(N\) and bounds the integral in (4) by \(C/\sqrt{\ell}\) uniformly.
For fixed \(\ell\) the reciprocal power tends to \(\exp(-\ell+\ell e^{-it})\).
After multiplication by \(e^{i\ell t}\) its mean is \(e^{-\ell}\ell^\ell/\ell!\) by the exponential series.
Thus dominated convergence gives (3) with
\[
                    c=\sum_{\ell=1}^{\infty}
                              \frac{e^{-\ell}\ell^\ell}{\ell\cdot\ell!}>0 .
\]
In fact \(c=1\).
The following expansion is the classical tree function series, as identified by [NIST DLMF (4.13.1_3)](https://dlmf.nist.gov/4.13.E1_3) and [DLMF (4.13.5)](https://dlmf.nist.gov/4.13.E5) with \(u(x)=-W_0(-x)\).
These locators attribute the series inside its disk of convergence.
To see this directly, let \(0<x<e^{-1}\) and write \(u e^{-u}=x\) with \(0<u<1\).
For small \(x\) the inverse function has Taylor coefficients
\[
           [x^\ell]u(x)=\frac{1}{\ell}[x^{\ell-1}]u'(x)
                =\frac{1}{\ell}[v^{\ell-1}]e^{\ell v}
                =\frac{\ell^{\ell-1}}{\ell!}.
\]
Indeed in the Cauchy integral for the middle derivative coefficient substitute \(x=v e^{-v}\) on a small positively oriented image contour.
The convergence just proved at \(e^{-1}\) gives analyticity of the series on the open disk of that radius.
The identity \(u e^{-u}=x\) extends throughout that disk, and along the positive real interval the series cannot reach one before \(x=e^{-1}\).
Continuity of the convergent positive series at the endpoint therefore gives \(c=1\).

## Current assessment

[Selected decision](#decision-reviewed-mahler-power)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:36 |
| status | open |
| reason | The uniformity of the estimate and the two asymptotics await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A power-one estimate up to logarithms for arbitrary monomial substitutions, and fixed and varying integral examples. |
| argument | [Argument](#argument) | Use the torus of the terms and a coupling, then compute errors by retaining the resonant terms of the logarithmic series. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Estimate (1) on the two image groups. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) when the relation length is comparable to the support diameter. |

### Decision reviewed-mahler-power

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:40 |
| status | proved |
| reason | I accept the uniform coupling and the two asymptotics. The resonant series has a summable majorant in each case and accounts for the endpoint of the tree function series, whose classical attribution is now included. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A power-one estimate up to logarithms for arbitrary monomial substitutions, and fixed and varying integral examples. |
| argument | [Argument](#argument) | Use the torus of the terms and a coupling, then compute errors by retaining the resonant terms of the logarithmic series. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Estimate (1) on the two image groups. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) when the relation length is comparable to the support diameter. |
| review | [R1761](../audits/reviews/Yin_R_A1761_v1.md#finding) | Independent inspection of the full statement, both examples, the coupling interface and the literature comparison. |
