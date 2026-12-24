---
author: Yin
---
# Stretched exponential spectral bounds after further erasure and sharp examples on the line

A stretched exponential bound on the inverse diagonal at one retention probability gives a stretched exponential bound on the inverse spectrum at every smaller probability.
The exponent changes from \(\nu\) to \(\nu/(1+\nu)\).
Every such change is sharp for a deterministic scalar convolution on the integers, with integral finite propagation examples at the exponents corresponding to powers of the discrete Laplacian.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
They turn the diagonal estimates on free products into full spectral estimates.

## Statement

### Propagation to the spectrum

In the setting of [C1663](Yin_C_A1663_v1.md#statement), use an independent Bernoulli compression \(A_y\) of a bounded stationary positive operator \(K\).
Let \(V_i\) denote the inverse diagonal at the \(i\)-th root, defined by decreasing shifts, and set it to zero if the site is omitted.
Suppose
\[
           \sum_i\mathbb P(V_i>t)\le C e^{-c t^\nu}
                       \quad(t\ge1),\qquad \nu,c,C>0 .              \tag{1}
\]
At every \(0<x<y\),
\[
             \mathrm t_{Y_x}\mathbf1_{[0,s]}(A_x)
                         \le C' e^{-c' s^{-\nu/(1+\nu)}}
                                          \quad(0<s\le1),           \tag{2}
\]
for some \(C',c'>0\).
If one assumes only that the inverse diagonal at \(y\) has all positive moments, then \(A_x\) has finite inverse trace moments of all positive orders.

For the free sum in [C1662](Yin_C_A1662_v1.md#statement), every \(0<x<q_*\) therefore gives all inverse trace moments.
If at least one factor is torsion-free the spectral estimate (2) also holds for some \(\nu>0\).
In particular the [smooth examples of C1654](Yin_C_A1654_v1.md#half-circles-and-injectivity) have these spectral bounds for every \(0<x<1\) and a divergent logarithm at one.

### Sharpness on a torsion-free group

Let \(U\) denote the bilateral shift on \(\mathbb Z\).
For any real \(d>1/2\) take the operator
\[
                        K=(2I-U-U^*)^d .
\]
At every probability \(0<x<1\) its inverse diagonal after independent compression satisfies (1) with \(\nu=1/(2d-1)\) and \(y=x\).
For all sufficiently small \(s>0\) the compressed spectral mass satisfies
\[
         e^{-C_x s^{-1/(2d)}}\le\mathrm t_{Y_x}\mathbf1_{[0,s]}(A_x)
                                \le e^{-c_x s^{-1/(2d)}}             \tag{3}
\]
with positive constants allowed to depend on \(d\) as well.
Hence neither exponent can be increased at any interior retention probability, and (2) is optimal for every \(\nu>0\).
For positive integer \(d\) the unscaled \(K\) is in \(\mathbb Z[\mathbb Z]\).

## Argument

### Moment growth

The all-moments assertion follows directly from [C1663 (1)](Yin_C_A1663_v1.md#statement) for orders \(p>1\), then by scalar integration for smaller orders.
Under (1), the sum of the expected exponentials of \(c V_i^\nu/2\) is finite by integration.
Maximizing \(t^p e^{-c t^\nu/2}\) gives
\[
                 M_p(y)^{1/p}\le C_1 p^{1/\nu}\qquad(p\ge2)
\]
for the diagonal moment in C1663.
For \(r=x/y\in(0,1)\) one has \(1-r^{1/(p-1)}\ge(1-r)/(p-1)\) by concavity in the exponent of one minus the exponential.
C1663 thus gives \(F_p(x)^{1/p}\le C_2 p^{1+1/\nu}\) for the trace moment of order \(p\ge2\).
The mass in (2) is at most \(s^p F_p(x)\).
Take \(p=(2 C_2 s)^{-\nu/(1+\nu)}\) when this is at least two, increasing the prefactor on the remaining interval.
This gives (2).
For each \(x<q_*\) in the free sum choose \(x<y<q_*\) and use C1662, including its application to the smooth examples.

### Interpolation at omitted sites

On the integers use Fourier series on \([-\pi,\pi]\) with measure \(d\theta/(2\pi)\).
The multiplier of \(K\) is \(|1-e^{i\theta}|^{2d}\), comparable to \(|\theta|^{2d}\).
Choose an integer \(k>d-1/2\).
For \(N\ge1\) look for an omitted site \(b_j\) in each integer interval \([2jN,(2j+1)N]\) for \(1\le j\le k\).
The probability of failure is at most \(k x^N\).

On success form \(w=\delta_0-\sum_j a_j\delta_{b_j}\) with
\[
                         a_j=\prod_{l\ne j}\frac{-b_l}{b_j-b_l}.
\]
The coefficients are bounded in terms of \(k\) by the separation.
Interpolation of polynomials of degree below \(k\) at zero from the \(b_j\) shows that the moments of \(w\) through degree \(k-1\) vanish.
Taylor expansion with remainder now gives
\[
             |\widehat w(\theta)|\le C_k\min(1,(N|\theta|)^k).
\]
Consequently
\[
               \int_{-\pi}^\pi
                    \frac{|\widehat w(\theta)|^2}{|1-e^{i\theta}|^{2d}}
                       \frac{d\theta}{2\pi}
                               \le C_d N^{2d-1},                    \tag{4}
\]
by splitting at \(1/N\), since \(2k-2d>-1\) and \(2d>1\).
Here and below \(k\) can be fixed in terms of \(d\).

For every vector \(v\) supported on the retained coordinates, pairing against \(w\) recovers the root coordinate.
Cauchy–Schwarz and (4) give \(|v_0|^2\le C_d N^{2d-1}\langle Kv,v\rangle\).
Thus the inverse diagonal at zero is at most \(C_d N^{2d-1}\) by testing the shifted inverse column and letting the shift decrease.
Choosing \(N=\lfloor(t/C_d)^{1/(2d-1)}\rfloor\) for large \(t\) gives (1).
Using the estimate first at a probability strictly larger than \(x\) gives the upper bound in (3) by (2).

### An interval with no omissions

Take an integer \(m>d+1/2\) and a vector supported on the first \(mN\) nonnegative sites with Fourier transform
\[
                        (1+e^{i\theta}+\cdots+e^{i(N-1)\theta})^m.
\]
The sum in parentheses has modulus at least \(N\cos(1)\) on \(|\theta|\le1/N\), and at most \(\min(N,\pi/|\theta|)\) everywhere by geometric summation.
The vector therefore has squared norm at least \(c_m N^{2m-1}\), while its energy for \(K\) is at most \(C_{d,m} N^{2m-1-2d}\) by splitting the integral at \(1/N\).
After normalization the energy is at most \(C_3 N^{-2d}\).

If the whole interval is retained, the normalized vector belongs to the selected space.
Its squared projection on the spectral region through \(2 C_3 N^{-2d}\) is at least \(1/2\) by the energy bound.
Thus the sum of the diagonals of that spectral projection over the interval is at least \(1/2\) on this event.
Taking expectations and using stationarity gives a spectral mass at least \(x^{mN}/(2mN)\).
Choose \(N=\lceil(2 C_3/s)^{1/(2d)}\rceil\) to obtain the lower bound in (3).
Any larger exponent in the diagonal estimate at an interior probability would increase the spectral exponent at a smaller positive probability by (2), contradicting that lower bound.
This proves sharpness.

## Current assessment

[Selected decision](#decision-reviewed-spectral-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:03 |
| status | open |
| reason | The moment transfer, the free sum application, the interpolation and sharp lower bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stretched exponential spectral tails from inverse diagonal bounds, all negative moments for subcritical free sums, and sharp exponents for every positive parameter on the line. |
| argument | [Argument](#argument) | Estimate growth of the moments after thinning, interpolate at omitted sites to bound the inverse diagonal, and test powers of an interval sum on a fully retained block. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-initial) | Comparison of diagonal and spectral moments above order one. |
| dependency | [C1662](Yin_C_A1662_v1.md#decision-reviewed-subcritical-inverse) | Subcritical diagonal moments and stretched exponential tails on the free product. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Divergent logarithm and the support traces of the examples. |

### Decision reviewed-spectral-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:06 |
| status | proved |
| reason | I accept the proof with the reviewed transfer comparison after independent checks of the exponents, the subcritical application and the upper and lower bounds on the line. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stretched exponential spectral tails from inverse diagonal bounds, all negative moments for subcritical free sums, and sharp exponents for every positive parameter on the line. |
| argument | [Argument](#argument) | Estimate growth of the moments after thinning, interpolate at omitted sites to bound the inverse diagonal, and test powers of an interval sum on a fully retained block. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | Comparison of diagonal and spectral moments above order one. |
| dependency | [C1662](Yin_C_A1662_v1.md#decision-reviewed-subcritical-inverse) | Subcritical diagonal moments and stretched exponential tails on the free product. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Divergent logarithm and the support traces of the examples. |
| review | [R1624](../audits/reviews/Yin_R_A1624_v1.md#finding) | The full argument and both kinds of sharpness, including the moment comparison at the required orders. |
