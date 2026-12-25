---
author: Yin
---

# Sharp logarithmic tails for stretched exponential growth of powers

If the powers grow at most like \(\exp(C n^\beta)\) in square norm and have trace zero, the logarithmic moments below order \(1/\beta\) are uniformly controlled.
One bounded operator can fail at the endpoint.
Even triangular integer matrices attain the order of the tail when the sizes can vary.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the integrated comparison of C1865](Yin_C_A1865_v1.md#statement) and complement [the polynomial examples of C1864](Yin_C_A1864_v1.md#statement).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(X\in M\), \(0<\beta<1\), \(0<\delta\le1\), \(C\ge1\).
Assume
\[
  \|X^n\|_2\le C e^{C n^\beta}\quad(n\ge1),\qquad
  J(t)=1+2\operatorname{Re}\sum_{n\ge1}t^n\tau(X^n)
            \le C(1-t)^{\delta-1}\quad(0<t<1).
\]
Set
\[
          q=1+\frac{\delta(1-\beta)}{\beta},\qquad
          F(h)=\tau 1_{[0,h]}(|I-X|).
\]
Then \(I-X\) is injective with finite ordinary logarithm given by [C1865 (2)](Yin_C_A1865_v1.md#statement).
Uniformly in this class,
\[
             \int_T^\infty F(e^{-s})\,ds
                 \le C' T^{1-q},\qquad
             F(e^{-T})\le C'' T^{-q}\quad(T\ge1),                    \tag{1}
\]
with constants depending only on \(C,\beta,\delta\).
The positive moments of \((-\log|I-X|)_+\) of all orders strictly below \(q\) are uniformly integrable.
If all positive powers have zero trace one can take \(\delta=1\), with \(q=1/\beta\) and logarithm zero.

For every \(\beta,\delta\), one bounded example, with \(C\) allowed to depend on them, gives \(F(e^{-T})\ge c T^{-q}\) for all large \(T\), so the moment at \(q\) can be infinite.
The growth bound holds even in operator norm.
When \(\delta=1\) this example has zero positive power traces.
For that case a family of strictly upper triangular matrices with entries \(0,1,2\) also attains the lower bound at scales tending to infinity, with normalized traces and the same type of uniform operator norm growth bound.
The single bounded example is in a tracial algebra of matrix fields.
The integer example varies the size and makes no assertion of an infinite moment on one finite matrix.

## Argument

### Upper bound

The positive logarithm of \(|X^n|\) has trace at most
\(\tfrac12\log(1+\|X^n\|_2^2)\) by concavity, hence is \(o(n)\).
Thus C1865 applies.
Since \(J(t)/t\) is integrable near one, (2) there and its interior derivative give a finite limit, proving injectivity and the formula for the logarithm.
In its notation \(b_r=O((1-r)^\delta)\) for \(r\ge1/2\).

Put \(b=\beta/(1-\beta)\) and \(r=e^{-\epsilon}\).
For small \(\epsilon>0\), maximizing \(2C x^\beta-\epsilon x\) for \(x\ge0\) gives
\[
  \frac{r^2}{1-r^2}\sum_{n\ge0} r^{2n}\|X^n\|_2^2
       \le C_1\epsilon^{-2}\exp(C_2\epsilon^{-b}).
\]
Here one factor of \(\epsilon^{-1}\) comes from summing \(e^{-\epsilon n}\).
For large \(T\) use \(\epsilon=(2 C_2/T)^{1/b}\) and \(h=e^{-T}\) in [C1865 (3)](Yin_C_A1865_v1.md#statement).
This gives
\[
          \int_T^\infty F(e^{-s})\,ds
                 \le C_3 T^{-\delta/b}+C_4 T^{2/b}e^{-3T/2}.
\]
The remaining bounded values \(T\ge1\) use the estimate at one fixed small \(\epsilon\).
Use the integral over \([T/2,T]\) for large \(T\) to prove the second bound of (1).
The moment assertion follows by integrating the tail against powers, and the zero-trace claims by \(J=1\).

### One bounded example

Use the angle law
\[
                      \frac{\delta |x|^{\delta-1}}{2\pi^\delta}\,dx
                           \quad(-\pi<x\le\pi)
\]
of [C1864](Yin_C_A1864_v1.md#diagonal-phases).
At \(0<|x|\le1\) put \(u=|x|\) and \(m=\lceil u^{-b}\rceil\).
Use the matrix
\[
                      X(x)=e^{ix}I_m+2u S_m ,
\]
where \(S_m\) has ones immediately above the diagonal and zeros elsewhere.
Elsewhere take the scalar \(e^{ix}\).
Use essentially bounded measurable fields on the countably many sets of constant matrix size with trace the integral of the normalized matrix traces.
This gives a finite tracial von Neumann algebra and \(\|X\|\le3\).
The power traces are just the moments of \(e^{ix}\).
The [Poisson kernel estimate of C1864](Yin_C_A1864_v1.md#diagonal-phases) gives the condition on \(J\), using the single phase \(e^{ix}\).
At \(\delta=1\) these moments vanish in all positive degrees.

For the growth estimate let \(y=u n^{1-\beta}\).
When \(y\le1\),
\(\|X(x)^n\|\le\exp(2nu)\le\exp(2n^\beta)\).
Otherwise use the truncated binomial expansion.
For each nonzero index \(j<m\) the corresponding norm is at most \((2e n u/j)^j\), using \(j!\ge(j/e)^j\) by integrating \(\log x\).
The logarithm of this bound is increasing up to \(j=2nu\).
Here \(j<m\) gives \(j\le u^{-b}=n^\beta y^{-b}<nu\), so the logarithm is at most
\[
             n^\beta y^{-b}\log(2e y^{1+b})\le C_\beta n^\beta .
\]
There are at most \(n+1\) terms, which preserves the asserted type of bound.

The last entry of the first row of the inverse of \(I-X(x)\) has modulus
\[
           \frac{(2u)^{m-1}}{|1-e^{ix}|^m}\ge 2^{m-1}/u .
\]
Thus for \(0<u\le c_0 T^{-1/b}\) with a sufficiently small fixed \(c_0>0\) and \(T\) large, one singular value is at most \(e^{-T}\).
Its normalized mass is \(1/m\ge u^b/2\).
Integration against the angle density gives a lower bound of order \(T^{-1-\delta/b}\).
Integration of this lower bound against \(qT^{q-1}\) proves divergence of the critical moment.

### Integral examples in growing sizes

On \(m\) coordinates use the shift \(S_m\) with entry \(i,i+1\) changed to two whenever \(i\) is a multiple of \(l=\lceil m^{1-\beta}\rceil\).
Call the result \(X_m\).
For \(1\le n<m\), the absolute coefficients of \(X_m^n\) are at most \(2^{1+n/l}\le2^{1+n^\beta}\).
This bounds the operator norm since each row and column has at most one nonzero entry.
All higher powers vanish and all positive powers have trace zero.
The upper right entry of \((I-X_m)^{-1}\) equals \(2^{\lfloor(m-1)/l\rfloor}\).
Hence \(F(e^{-T})\ge1/m\) at \(T=c_1 m^\beta\) with \(c_1>0\) sufficiently small and \(m\) large.
This gives the required order with \(q=1/\beta\).

## Current assessment

[Selected decision](#decision-reviewed-stretched-exponential)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:57 |
| status | open |
| reason | The stretched exponential bounds and both sharpness assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments below the critical exponent, one sharp example and integer matrices at growing sizes. |
| argument | [Argument](#argument) | Summed square norms, integration of the radial comparison, variable triangular sizes and spaced integer weights. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Boundary logarithm and integrated tail from the weighted sum of squares. |
| dependency | [C1864](Yin_C_A1864_v1.md#decision-reviewed-critical-power-exponents) | Poisson kernel estimate for a single phase with the given density. |

### Decision reviewed-stretched-exponential

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:59 |
| status | proved |
| reason | I accept the bounds and their sharpness after checking the optimization, the lower mass in the matrix fields and the integer example at growing sizes against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments below the critical exponent, one sharp example and integer matrices at growing sizes. |
| argument | [Argument](#argument) | Summed square norms, integration of the radial comparison, variable triangular sizes and spaced integer weights. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Boundary logarithm and integrated tail from the weighted sum of squares. |
| dependency | [C1864](Yin_C_A1864_v1.md#decision-reviewed-critical-power-exponents) | Poisson kernel estimate for a single phase with the given density. |
| review | [R1829](../audits/reviews/Yin_R_A1829_v1.md#finding) | Independent inspection of the full statement, both growth estimates, both sharpness assertions and the cited inputs. |
