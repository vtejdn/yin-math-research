---
author: Yin
---

# A criterion for every logarithmic moment on two ergodic levels

For a fixed pair of nonzero free polynomial weights over an ergodic abelian action there are two tests.
First look at the asymptotic variance at the drift of interest, including one-sided values at a finite endpoint.
If it vanishes then all positive logarithmic moments are finite.
Otherwise finiteness at each order is decided by a one-dimensional integral of the distribution of logarithmic Brown radii.

I obtained the criterion on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [bounded moments of sums at variance zero in C1834](Yin_C_A1834_v1.md#statement) and [the quantile gain estimates of C1831](Yin_C_A1831_v1.md#the-interval-gain).
The pointwise order of the quantiles makes one zero-variance observable suffice for all the other increments.

## Statement

Take [the setting of C1831](Yin_C_A1831_v1.md#statement) with both weights nonzero and the transformation \(T\) ergodic.
Fix \(u\in\mathbb R\) and put
\[
 X_u=e^u B-CUv,\qquad
 A=B^{-1}C,\qquad D=A Uv,\qquad
 W_u=(-\log(|X_u|/b_u))_+ ,
\]
where \(b_u\) is the largest coefficient modulus of \(X_u\).
For \(p\in(0,1)\) let \(f_p(x)=\log q_{A(x)}(p)\), \(\mu(p)=\mathbb E_x f_p\) and \(V(p)\) the asymptotic variance of this observable.
Let \(\nu\) be the distribution of logarithmic radius in the Brown probability of \(D\), equivalently the law of \(\mu(p)\) for uniform \(p\).

If \(u\) is outside the support of \(\nu\), then \(\tau W_u^k<\infty\) for every \(k>0\).
On its support choose \(p_0\) with \(\mu(p_0)=u\), using one-sided limits at finite endpoints.
When \(\mu\) is constant take any interior \(p_0\).
The following alternatives are exhaustive.

* If \(V(p_0)=0\), then \(\tau W_u^k<\infty\) for every \(k>0\).
* If \(V(p_0)>0\), then
  \[
               \tau W_u^k<\infty
     \quad\Longleftrightarrow\quad
               \int_{\mathbb R} H_k(|y-u|)\,d\nu(y)<\infty,             \tag{1}
  \]
  where
  \[
    H_k(d)=
    \begin{cases}
       1 & 0<k<2,\\
       \log^+(1/d)& k=2,\\
       d^{2-k}& k>2 .
    \end{cases}
  \]
  Use the right limits at zero.

In the nonconstant case the integral criterion gives the exact threshold three in the interior when \(V(p_0)>0\), with divergence at three.
At a finite end it allows a different threshold or different behavior at the threshold.
In the constant case with \(V(p_0)>0\) the threshold is exactly two, with divergence at two.

## Argument

### Passing to the gain

Whenever the quotient modulus is nonscalar with positive probability, [C1832](Yin_C_A1832_v1.md#statement) gives strict decrease of \(\mu\), and [C1833](Yin_C_A1833_v1.md#the-radial-parameter) gives the Brown law.
If the modulus is scalar almost everywhere, the equation defining \(f_p\) gives the same function for all \(p\).
The potential computation in C1833 through the circular mean still applies, since it uses only the integrable quotient, the determinant formula and ergodicity.
Thus \(\nu\) is a point mass in that case, and the choice of \(p_0\) is immaterial.

Use \(Y_u=I-e^{-u}D,\ W^0_u=(-\log|Y_u|)_+\), \(M_s(u)=\tau(W^0_u-s)_+\), and write \(D_s(u)=\int_0^1 D_s(u,p)\,dp\) for the gain of C1831.
The product comparison in [C1831](Yin_C_A1831_v1.md#transfer-to-singular-values) gives equality of the sets of finite positive moment orders of \(W^0_u\) and \(W_u\).
Indeed the tail for \(W_u\) at \(t\) is bounded below by the tail for \(W^0_u\) at \(2t\) and above by its tail at \(t/2\) plus \(O(e^{-c\sqrt t})\) for large \(t\), with the fixed \(u\) absorbed into the threshold shifts.
A change between strict and closed thresholds does not affect a tail integral.

All orders below two are finite by C1831.
For \(k\ge2\), Tonelli gives
\[
           \tau (W^0_u)^k=k(k-1)\int_0^\infty s^{k-2} M_s(u)\,ds .
\]
The bounded initial range is finite by logarithmic integrability.
The comparisons (5) and (8) of C1831 with displacement \(s/4\) give
\[
           D_{2s}(u)-e^{-s/2}\le M_s(u)
                                \le D_{s/2}(u)+e^{-s/2}
\]
by monotonicity of the gain, applying (8) at \(5s/4\) for the lower bound.
Thus finiteness is equivalent to
\[
                   \int_1^\infty s^{k-2}D_s(u)\,ds<\infty .           \tag{2}
\]
For \(d(p)=|\mu(p)-u|\ge\epsilon>0\), [C1831 (6)](Yin_C_A1831_v1.md#the-interval-gain) gives
\[
      D_s(u,p)\le C_{q,\epsilon}s^{-q/2}
                        (1+|\log(p(1-p))|)^q
\]
for any even \(q\ge4\).
This part costs a finite integral in (2) by choosing \(q\) large, proving the assertion off the support.

### Zero variance

Suppose \(u=\mu(p_0)\), and let \(g=f_{p_0}-u\).
At a finite endpoint take the limiting observable of C1832.
The approximation hypothesis for [C1834](Yin_C_A1834_v1.md#statement) holds by C1831 or C1832.
If \(V(p_0)=0\), then \(g=b-b\circ T\) with \(b\in L^q\) for every finite \(q\ge1\).

The increments for \(D_s(u,p)\) are \(f_p-u\) when \(\mu(p)\le u\) and \(u-f_p\) otherwise.
By (3) of C1832 the functions \(f_p(x)\) are pointwise nonincreasing off a common null set.
Thus in the first case the increment is at most \(g\) and in the second it is at most \(-g\).
This also holds for a constant mean since the functions are then identical.
Consequently
\[
           D_s(u,p)\le\max\{k_s(g),k_s(-g)\}
                           \le 2\mathbb E_x(|b|-s/2)_+ ,
\]
where \(k_s\) is the interval gain per site of [C1830](Yin_C_A1830_v1.md#statement).
Indeed for a selected interval of integer sites \([i,j)\), the sum telescopes to a signed difference of the two endpoint values of \(b\).
After paying \(s/2\) at each end the positive gains are bounded by the two corresponding excesses of \(|b|\).
Left endpoints are distinct and right endpoints are distinct, so expectation, division by length and passage to the limit give the bound.
It decays faster than any inverse power, proving (2) for every \(k\ge2\).

### Positive variance

For sufficiently small \(d(p)\), (6) of C1831 gives
\[
           sD_s(u,p)\le C_q (1+s d(p))^{1-q/2}.                        \tag{3}
\]
Indeed near an interior \(p_0\) the logarithmic factor is bounded, and near a finite endpoint one uses the uniform moment estimates of C1832 in C1830.
For constant mean and identical observables use \(p_0=1/2\) everywhere.
Likewise if \(V(p_0)>0\) there are \(s_0,c>0\) such that
\[
            sD_s(u,p)\ge c\quad(s\ge s_0,\ s d(p)\le1).               \tag{4}
\]
Otherwise take a sequence \(s\to\infty\) violating positivity in the limit, passing to \(s d(p)\to z\in[0,1]\).
The quantiles converge to \(p_0\) in the nonconstant case.
By C1831 (7) and the finite endpoint limit in C1832 the limit is \(\Phi_{V(p_0)}(z)>0\), a contradiction.

For \(k>2\), (3) bounds the integral in \(s\) at each such \(p\) by \(C_k d(p)^{2-k}\), by substituting \(v=s d(p)\) and taking \(q>2k\) even.
The lower bound (4) integrated for \(s_0\le s\le1/d(p)\) gives a positive constant times \(d(p)^{2-k}\) for small enough \(d(p)\).
For \(k=2\) integration on the same interval gives logarithmic growth in \(1/d(p)\), and the rest of the upper bound above \(1/d(p)\) is bounded by (3).
At \(d(p)=0\), (4) gives an infinite integral in all these cases.
Now integrate in \(p\) to prove (1).
The threshold claims follow from the positive continuous density \(1/h(P(y))\) in the interior in C1833 and the point mass in the constant case.

## Current assessment

[Selected decision](#decision-reviewed-moment-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:22 |
| status | open |
| reason | The zero variance alternative, comparison of the moments and the endpoint integral criterion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete moment test in terms of variance and logarithmic Brown radii, also at endpoints and for scalar quotient modulus. |
| argument | [Argument](#argument) | Integrated gains, pointwise order against a single coboundary and upper and lower bounds on the critical quantiles. |
| dependency | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Transfer function in all finite moments at variance zero. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Brown law and continuous positive interior density. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Pointwise monotonicity and estimates up to a finite endpoint. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Gain functions, drift estimates, integrated tail and normalization comparisons. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Interval gain, moment bounds and the limit for small drift. |

### Decision reviewed-moment-test

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:25 |
| status | proved |
| reason | I accept the proof. Pointwise order bounds both signs by the critical coboundary when the variance vanishes. At positive variance, integrating the gain over the small drift region gives both directions of the Brown radius criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete moment test in terms of variance and logarithmic Brown radii, also at endpoints and for scalar quotient modulus. |
| argument | [Argument](#argument) | Integrated gains, pointwise order against a single coboundary and upper and lower bounds on the critical quantiles. |
| dependency | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Transfer function in all finite moments at variance zero. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Brown law and continuous positive interior density. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Pointwise monotonicity and estimates up to a finite endpoint. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Gain functions, drift estimates, integrated tail and normalization comparisons. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Interval gain, moment bounds and the limit for small drift. |
| review | [R1798](../audits/reviews/Yin_R_A1798_v1.md#finding) | Full independent inspection of all orders, support and variance alternatives, including the scalar law. |
