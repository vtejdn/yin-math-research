---
author: Yin
---

# Sharp exponents for small singular values under two power bounds

The exponent from [C1863](Yin_C_A1863_v1.md#statement) is optimal for every choice of the growth and trace parameters.
At the critical exponent even one bounded operator can have an infinite inverse moment.
For certain parameters the examples are integral matrices on an infinite cyclic group.

I obtained the examples on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They distinguish losses forced by the power assumptions themselves from possible further gains using special group relations.

## Statement

Fix \(2\le p\le\infty\), \(\alpha\ge0\), \(0<\delta\le1\), and put
\[
             s=\alpha+\delta/p,\qquad q=\frac{\delta}{1+s}.
\]
Among the operators satisfying [C1863 (3)](Yin_C_A1863_v1.md#statement), use normalized trace and \(F_X(h)=\tau 1_{[0,h]}(|I-X|)\).
Then the following hold.

1. For a single bounded \(X\) satisfying the assumptions one can have
   \[
                        \tau(|I-X|^{-q})=\infty .
   \]
   In particular no larger exponent in the small singular mass bound is possible even with constants depending on the operator.
2. With constants \(A,B\) in the assumptions fixed depending only on \(p,\alpha,\delta\), one can attain \(F_X(h)\ge c h^q\) at each sufficiently small \(h\) by choosing \(X\) at that scale.
   One operator works at every sufficiently small scale if \(\alpha>0\) or \(p=\infty\).

At \(\delta=1\) the examples have \(\tau(X^k)=0\) for every \(k\ge1\).
If also \(s\) is a positive integer, a single example for both conclusions is an integral matrix of size \(s+1\) over the infinite cyclic group.
No claim of such an integral realization is made for all parameters.

## Argument

### Diagonal phases

Take \(-\pi\le\theta\le\pi\) with probability density
\[
                        \frac{\delta|\theta|^{\delta-1}}{2\pi^\delta}
\]
and normalized matrix trace of size \(m+1\), where \(m=\max(1,\lceil s\rceil)\).
Use the bounded upper bidiagonal matrix \(X\) with phases
\[
               \lambda_j=e^{ij\theta}\quad (1\le j\le m+1)
\]
on the diagonal and a common nonnegative weight \(w(\theta)\) immediately above it.
The trace is integration of the normalized matrix trace.
The eigenvalues give the power traces regardless of \(w\).
At \(\delta=1\) all positive powers have zero trace.
In general \(J_X(t)\) is the average, over \(j\) and \(\theta\), of
\[
                          \frac{1-t^2}{|1-t\lambda_j|^2}.
\]
It is bounded for \(t\le1/2\).
For \(t>1/2\) it is bounded pointwise before averaging by a constant depending on \(m\) times
\[
                     \frac{1-t}{(1-t)^2+\operatorname{dist}(\theta,Z)^2},
\]
where \(Z\) consists of all angles on the circle where some \(\lambda_j=1\).
Any arc of length \(u\) has mass \(O_\delta(u^\delta)\) by integration of the density.
Starting at distance \(1-t\) and doubling each time, the upper bounds for the integrals over successive shells decrease geometrically with ratio \(2^{\delta-2}\).
The innermost region has bound \(O((1-t)^{\delta-1})\) as well.
This proves the second bound of C1863 (3).

### Off-diagonal powers

Put \(d=\min(1,\min_{i<j}|\lambda_i-\lambda_j|)\).
The zeros of \(d\) are a finite set and its size is comparable to distance to this set, by the chord bounds.
Thus \(\Pr(d\le u)\le C u^\delta\).
In particular \(d\) is comparable to \(|\theta|\) near zero.
Ignore the null set of collisions.

For \(k\ge1\) and \(1\le l\le m\),
\[
             |(X^k)_{j,j+l}|\le C_m w^l \min(k,1/d)^l .             \tag{1}
\]
The bound with \(k\) counts the choices of the \(l\) upward steps.
For the other bound, the generating function of these entries in variable \(z\) is
\[
                    \frac{w^l z^l}
                         {\prod_{i=j}^{j+l}(1-\lambda_i z)}.
\]
At each simple denominator factor the coefficient in the partial fraction expansion has modulus at most \(w^l d^{-l}\), by substituting the reciprocal phase after removing that factor.
This proves (1).

In the other direction the final entry of the first row of the inverse of \(I-X\) has modulus
\[
                   \frac{w^m}{\prod_{i=1}^{m+1}|1-\lambda_i|}.
\]
It gives a lower bound for the inverse operator norm at that angle.

### Single examples

Take \(w=d^{1-s/m}\) first.
By (1) the matrix norm of \(X^k\) is at most \(C_m\min(k,1/d)^s\), since \(d\min(k,1/d)\le1\) and \(ls/m\le s\).
For \(p=\infty\) this gives the desired bound.
For \(p<\infty\) and \(\alpha>0\), \(ps>\delta\), and integration gives
\[
             \mathbb E\min(k,1/d)^{ps}
                \le1+C ps\int_1^k u^{ps-1-\delta}\,du
                =O(k^{p\alpha}).
\]
The normalized trace of the \(p\)-th power of the matrix modulus is bounded by the \(p\)-th power of the pointwise operator norm.
These estimates give C1863 (3) and imply its initial subexponential growth condition.

Near zero the inverse entry is at least \(c|\theta|^{-1-s}\).
One singular value is therefore at most \(C|\theta|^{1+s}\).
It contributes at least \(c' h^q\) to \(F_X(h)\) for small \(h\) by integrating on \(|\theta|\le (h/C)^{1/(1+s)}\).
Its inverse moment at \(q\) diverges by the integral of \(1/|\theta|\).
When \(\delta=1\) and \(s\) is a positive integer the weight is identically one, so Fourier transformation identifies this matrix with the claimed integral example, with diagonal entries the successive positive powers of the cyclic generator.

### The endpoint of bounded finite moments

It remains to consider \(\alpha=0,\ p<\infty\), so \(m=1\), \(s=\delta/p\).
For a single example take
\[
                        w=d^{1-s}(1+\log(1/d))^{-2/p}.
\]
The \(p\)-th power of the off-diagonal entry bound in (1) is at most \(C d^{-\delta}(1+\log(1/d))^{-2}\), integrable by summing on \(2^{-j-1}<d\le2^{-j}\).
The \(p\)-th moments of the powers are therefore bounded uniformly.
The inverse entry near zero still gives a divergent inverse moment at \(q\), since a constant times
\[
                   \int_0^{1/2}
                      \frac{du}{u(1+\log(1/u))^{2q/p}}
\]
diverges by \(2q/p<1\).
Here and above a lower bound from an inverse entry contributes to the normalized trace moment with at least the factor \(1/(m+1)\).
Any mass bound with larger exponent than \(q\) would make this moment finite by integration.

For uniform sharpness at a chosen scale take \(w=d^{1-s}\) on \(a\le|\theta|\le2a\) and zero elsewhere, with \(a>0\) small.
The off-diagonal entries of the powers have modulus at most \(C a^{-s}\) on a set of mass \(O(a^\delta)\), so their \(p\)-th moments are bounded independently of \(a\).
On that set the smallest singular value of \(I-X\) is at most \(C' a^{1+s}\).
Take \(a=(h/C')^{1/(1+s)}\).
The mass of this set is a fixed positive multiple of \(a^\delta\), proving the claim.

## Current assessment

[Selected decision](#decision-reviewed-critical-power-exponents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:49 |
| status | open |
| reason | The exponents in the power estimates and the singular examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimality of the singular exponent and failure of the critical inverse moment for all parameters, with cyclic integral examples in the indicated cases. |
| argument | [Argument](#argument) | Triangular matrices on the circle, separated phases, sublevel bounds and a separate endpoint weight. |
| support | [C1863](Yin_C_A1863_v1.md#decision-initial) | Definitions of the moment and trace bounds and the upper estimate being tested. |

### Decision reviewed-critical-power-exponents

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:51 |
| status | proved |
| reason | I accept the sharpness statements after checking the inverse entry, the collision estimates and the distinction between the single-operator and uniform endpoint examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimality of the singular exponent and failure of the critical inverse moment for all parameters, with cyclic integral examples in the indicated cases. |
| argument | [Argument](#argument) | Triangular matrices on the circle, separated phases, sublevel bounds and a separate endpoint weight. |
| support | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Definitions of the moment and trace bounds and the upper estimate being tested. |
| review | [R1827](../audits/reviews/Yin_R_A1827_v1.md#finding) | Independent inspection of all exponents, the critical moments and the cyclic integral realizations. |
