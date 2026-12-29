---
author: Yin
---

# A local logarithmic bound for a free sum on every moving interval

I obtained this estimate for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The interval estimate of [C2327 (3)](Yin_C_A2327_v1.md#integration-on-any-interval) has a bounded difference of errors, which suffices for intervals starting along a suitable sequence.
Here the error is bounded by the total mass below the starting cutoff in the individual laws.
Thus every late interval works if the inputs are injective, even for arbitrarily short intervals or intervals with no fixed upper endpoint.

## Statement

Let \(\mathrm t\) be a faithful normal finite trace of mass \(n>0\) on a von Neumann algebra, with trace preserving expectation \(E\) onto a unital von Neumann subalgebra.
Take bounded positive elements \(D_1,\ldots,D_m\) free over this subalgebra, \(m\ge2\).
Use \(T=\sum_i D_i,\ c=m-1\) and for \(v\in\mathbb R\) put
\[
  p_i(v)=\mathbf1_{[0,e^{-v})}(D_i),\quad
  \eta(v)=\sum_i\mathrm t(p_i(v)),\quad
  f(v)=\mathrm t(\mathbf1_{[0,e^{-v})}(T)),\quad
  b(v)=\mathrm t\left(\left(\sum_i E(p_i(v))-cI\right)_+\right).
\]
The three functions decrease in the weak sense.
For every \(a<z\),
\[
 \boxed{\quad
      \int_a^z (f-b)(v)\,dv\le C_m\eta(a),\qquad
      C_m=\log\frac m{m-1}+\frac{\log m}{m-1}
                           +\frac1m\log\frac{m+1}{m} .\quad}        \tag{1}
\]
The order in \(\eta(a)\) is optimal even for injective inputs and fixed positive interval length.
No optimal constant is asserted.

In particular
\[
                  f(z)\le b(a)+\frac{C_m\eta(a)}{z-a}.              \tag{2}
\]
If \(\eta(a)=O(f(a))\), \(f(a)>0\) and \(f(a+\sqrt a)/f(a)\to1\) as \(a\to\infty\), then \(\liminf b(a)/f(a)\ge1\).
In the other direction, if eventually \(\eta\le M f\) for some \(M>0\) and \(b\le(1-\delta)f\) for some \(\delta>0\), then \(f(v)=O(e^{-\kappa v})\) for some \(\kappa>0\).
Thus the latter hypotheses give a power bound at zero.

## Argument

### Comparing with identity inputs

First use \(0<D_i\le I\) boundedly invertible.
Use \(\ell=\mathrm t\log\) and the function \(V\) of [C2327 (1) and (2)](Yin_C_A2327_v1.md#a-single-trial-operator), the infimum of
\[
              \sum_i\ell(D_i+K)-c\ell(K)
\]
over \(K\ge sI\) in the base for \(V(s)\).
At \(K\ge cI\) the loss in replacing \(I\) by \(D_i\) is at most \(\mathrm t(p_i(0))\log(m/c)\).
Indeed after factoring out \((I+K)^{1/2}\), the subtracted positive operator \((I+K)^{-1/2}(I-D_i)(I+K)^{-1/2}\) has norm at most \(1/m\) and support trace at most \(\mathrm t(p_i(0))\).
Use [logarithmic multiplicativity for bounded invertibles](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The scalar minimum for identity inputs is at \(c\), by differentiation, so
\[
         V(c)\ge n(\log m+c\log(m/c))-\eta(0)\log(m/c).             \tag{3}
\]

For \(0<u\le c\) write
\[
  R_u=\sum_i E\left(\frac{u(I-D_i)}{uI+D_i}\right),\qquad
  \sum_i E\left(\frac{uI}{uI+D_i}\right)-cI
                    =\frac{R_u-(c-u)I}{1+u}.
\]
Here the quotients inside \(E\) use the functional calculus.
We have \(\mathrm t(R_u)\le\eta(0)\).
For \(\xi\ge0\), by convexity in the threshold,
\[
      (\xi-c+u)_+\le(1-u/c)(\xi-c)_++(u/c)\xi.
\]
Also
\[
        R_u=\int_0^1\frac{u(1+u)}{(u+x)^2}
                         \sum_i E(p_i(-\log x))\,dx .
\]
This follows by integrating the scalar kernel from a spectral value to one.
The kernel has integral one on \((0,1)\).
Testing against arbitrary base projections, or taking the supremum of the traces against them, gives
\[
 \mathrm t((R_u-cI)_+)
       \le\int_0^1\frac{u(1+u)}{(u+x)^2} b(-\log x)\,dx .
\]
Hence the integral in C2327 (2) from zero to \(c\) is bounded by
\[
 \begin{split}
 \int_0^c\frac{\mathrm t((R_u-(c-u)I)_+)}{1+u}\,\frac{du}{u}
 &\le \frac{\eta(0)}{c}\log m+
                 \int_0^1 b(-\log x)\int_0^c\frac{du}{(u+x)^2}\,dx\\
 &\le \frac{\eta(0)}{c}\log m+\int_0^\infty b(v)\,dv .
 \end{split}
\]
In C2327 use the bound for \(V(c)-V(s)\) and \(\ell(T+sI)\ge V(s)-nc\log(m/c)\).
Sending \(s\) to zero and using (3) cancels the term with factor \(nc\), yielding
\[
 n\log m-\ell(T)
        \le \big(\log(m/c)+c^{-1}\log m\big)\eta(0)
                                      +\int_0^\infty b(v)\,dv .     \tag{4}
\]

### Truncating both ends

For the given inputs put \(l=z-a,\ s=e^{-l}\) and use (4) on
\[
         D_i'=\max\{sI,\min\{I,e^a D_i\}\},\qquad T'=\sum_i D_i'.
\]
These are scalar functions in the respective free algebras.
Their starting mass is \(\eta(a)\) and their excess function on \(v\ge0\) is \(b(a+v)\) for \(v<l\) and zero thereafter.
In particular kernels of the original summands are allowed.
The order bound \(T'\le e^a T+msI\) gives
\[
  n\log m-\ell(T')\ge
          \int\left(\log\frac{m}{e^a x+ms}\right)_+\,d\mu_T(x) .
\]
Indeed \(T'\le mI\) and the spectral counts below each threshold are ordered by comparing spectral subspaces as in [C1327](Yin_C_A1327_v1.md#splitting-a-cutoff).
Here \(\mu_T\) is the spectral measure for \(\mathrm t\).
For \(e^a x<1\) use \(e^a x+ms\le(m+1)\max(e^a x,s)\), including at zero.
It follows that
\[
    n\log m-\ell(T')\ge\int_a^z f(v)\,dv
                               -f(a)\log((m+1)/m).
\]
Since \(T\ge D_i\) for each \(i\), \(f(a)\le\eta(a)/m\), proving (1).
Monotonicity gives (2) and the first consequence by setting \(z=a+\sqrt a\).
Under the last hypotheses of the statement take \(z=a+2C_m M/\delta\) in (1).
Then \(\delta(z-a) f(z)\le C_m M f(a)\), giving decay by a factor at least two on each such step.

### Size of the error

Use the [free projections from C2327](Yin_C_A2327_v1.md#varying-the-trial-operator) of trace \(1/m\) in a tracial state with scalar base.
Their sum has logarithmic integral \(-c\log(m/c)<0\), hence has positive mass strictly below one.
Raise the zero values of each projection to the same sufficiently small \(\epsilon>0\).
The new sum is \(m\epsilon I\) plus \(1-\epsilon\) times the old one.
Choose a fixed \(l>0\) small enough and then \(\epsilon<e^{-l}\) small enough that the new sum has positive mass below \(e^{-l}\).
For \(0\le v\le l\) the excess is zero because the total trace of the individual small projections is \(c\).
Give this construction weight \(\alpha\in(0,1)\) in a direct sum with weight \(1-\alpha\) on identity summands, using the direct sum of the two scalar bases.
Freeness holds coordinatewise.
The left side of (1) on \([0,l]\) is a fixed positive number times \(\alpha\), and \(\eta(0)=c\alpha\).
Scaling all inputs by \(e^{-a}\) translates this example to any starting point \(a\).

## Current assessment

[Selected decision](#decision-reviewed-local-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:26 |
| status | open |
| reason | Independent verification is pending for the local error estimate and its consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moving interval comparison, size of the error, pointwise and power bounds. |
| argument | [Argument](#argument) | Identity comparison, integrated resolvent, two cutoffs, iteration and example. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Sharp constant and trial difference in (1) and (2), and free projection example. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded logarithmic products. |
| support | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Spectral subspace comparison. |

### Decision reviewed-local-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:29 |
| status | proved |
| reason | I accept (1) through (4) and the optimal error order after R2303. The starting spectral mass now controls the cost on every interval, allowing both endpoints to move independently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moving interval comparison, size of the error, pointwise and power bounds. |
| argument | [Argument](#argument) | Identity comparison, integrated resolvent, two cutoffs, iteration and example. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Sharp constant and trial difference in (1) and (2), and free projection example. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded logarithmic products. |
| support | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Spectral subspace comparison. |
| review | [R2303](../audits/reviews/Yin_R_A2303_v1.md#finding) | Independent check of the trial function, integrated kernel, both cutoffs, asymptotic implications and direct sum example. |
