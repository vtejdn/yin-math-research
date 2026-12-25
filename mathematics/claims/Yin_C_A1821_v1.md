---
author: Yin
---

# Sharp logarithmic errors for finite products of free variables

The singular logarithms of a product of freely independent operators follow a sum of decreasing functions, one from each marginal.
The mean absolute error in decreasing order is at most one for a product of any length.
A binary entropy controls the error integrated over an initial interval, with a sign.
Both estimates are sharp and require no integrability assumption at zero.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) to handle products along an orbit with varying coefficients.
For identical input laws compare [Haagerup and Möller, Theorem 2, Lemma 5 and Remark 2](../audits/literature/HM13b/readme.md).
Their resolvent identity for convolution powers suggests the logistic smoothing below.
I give the multiplication and quantitative arguments directly for bounded operators.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
For \(X\in M\) let \(h_X(p)\) be the decreasing quantile of \(\log|X|\), with \(\log 0=-\infty\), on \(0<p<1\) with Lebesgue measure.
Use \(r_X=\tau(\operatorname{supp}|X|)\).
For \(A=|X|^2\) take the [real transform convention of C1694](Yin_C_A1694_v1.md#statement).
For \(0<p<r_X\) define
\[
  \tau\big(A(A+x_X(p)I)^{-1}\big)=p,\qquad
  q_X(p)=\sqrt{\frac{p x_X(p)}{1-p}}=\frac1{\sqrt{S_A(-p)}}.
\]
Set \(q_X=0\) on the rest of the interval.
This is decreasing in the weak sense with upper endpoint value \(q_X(0+)=\|X\|_2\).

For freely independent \(X_1,\ldots,X_n\in M\) let \(Z=X_1\cdots X_n\).
Then \(r_Z=r=\min_j r_{X_j}\) and
\[
  q_Z=\prod_j q_{X_j},\qquad f=\log q_Z=\sum_j\log q_{X_j}.
\]
Define \(E=h_Z-f\) on \((0,r)\), extended by zero on the common zero part of the singular and model laws.
For all \(0\le a\le r\),
\[
  0\le\int_0^a E(p)\,dp\le B(a)=
             \tfrac12\big[-a\log a-(1-a)\log(1-a)\big],             \tag{1}
\]
with \(0\log0=0\).
For \(c\in\mathbb R\),
\[
  0\le\tau(\log|Z|-c)_+ -\int_0^1(f(p)-c)_+\,dp\le\tfrac12\log 2. \tag{2}
\]
For every increasing convex \(\phi:[0,\infty)\to[0,\infty)\) with \(\phi(0)=0\),
\[
 \int_0^1\phi(|E|)\le\mathbb E\phi(|L-L'|),\qquad
 \int_0^1|E|\le 1,                                                  \tag{3}
\]
where \(L,L'\) are independent with decreasing quantile
\(\lambda(p)=\tfrac12\log((1-p)/p)\).
All upper bounds are sharp uniformly over the inputs for each length \(n\).
In particular, after division by \(n\) the mean absolute error is at most \(1/n\), with the same convention at a common kernel.
This compares the logarithms even when neither has a finite mean.

## Argument

### Multiplication

If \(X\ne0\), the left side defining \(x=x_X(p)\) decreases from \(r_X\) to zero with strictly negative derivative.
Its negative derivative times \(x\) equals \(\tau(Y(I-Y))\le p(1-p)\) for \(Y=A(A+xI)^{-1}\).
This gives \((\log q_X)'(p)\le0\), and \(px\to\tau(A)\) as \(p\downarrow0\).
The zero operator has the stated properties directly.

Take two nonzero free factors \(X,W\), put \(P=X^*X,\ Q=WW^*\), and fix \(0<p<\min(r_X,r_W)\).
Write
\[
  a=1/x_X(p),\quad b=1/x_W(p),\quad t=ab(1-p)/p,\qquad
  B=aP(I+aP)^{-1},\quad D=bQ(I+bQ)^{-1}.
\]
The two contractions have trace \(p\) and
\[
 (I-B)(I+tPQ)(I-D)
     =(1-p)I+(B-pI)(D-pI)/p.
\]
At small \(p\) both contractions are \(O(p)\) in norm, so invert the right side by a convergent geometric series.
Multiplying this inverse on the left by \(I-D\) and on the right by \(I-B\) gives \((I+tPQ)^{-1}\).
Every positive series degree has trace zero after this multiplication since expanding the end factors into scalar and centered parts leaves alternating centered products from the two free algebras.
The constant degree contributes \((1-p)^2/(1-p)=1-p\).
By cyclicity, for small \(t\) the trace of \((I+tPQ)^{-1}\) agrees with \(\tau((I+tW^*PW)^{-1})\), as seen by expanding in \(t\).
Real analyticity of the inverse functions and of this positive resolvent trace therefore gives
\(\tau((I+tW^*PW)^{-1})=1-p\) on the whole indicated \(p\)-interval.
It follows that \(r_{XW}\ge\min(r_X,r_W)\).
The opposite bound follows from the range and kernel inclusions and equality of the two support traces by polar decomposition.
Thus \(x_{XW}=1/t\) there, giving the product formula.
Induction applies since the first factors together generate an algebra free from the next, and a zero factor is immediate.

### Smoothing and upper integrals

Let \(Y\) have law \(\log|Z|\), independent of \(L\).
Since \(\mathbb P(L>u)=1/(1+e^{2u})\),
\[
 \mathbb P(Y+L>u)=\tau\big(|Z|^2(|Z|^2+e^{2u}I)^{-1}\big).
\]
Thus the decreasing quantile of \(Y+L\) is \(m=f+\lambda\), including the possible mass at \(-\infty\).

The integral of a decreasing quantile on \((0,a)\) is the largest integral over an event of mass \(a\), allowing independent randomization at ties.
Indeed selecting the largest values maximizes the integral by subtraction of the threshold.
For \(a<r\) select the top part of \(Y\) independently of \(L\) for the first inequality below, and optimize the two summands separately for the second.
Then
\[
  \int_0^a h_Z\le\int_0^a m\le \int_0^a h_Z+\int_0^a\lambda .
\]
Here \(L\) is integrable with mean zero.
Subtracting the integral of \(f\) and using \(\int_0^a\lambda=B(a)\) gives (1) below \(r\).
The endpoint follows by (3) and dominated convergence.
Taking suprema of the upper integrals after subtracting \(ca\), allowing the empty interval and approximating \(r\) from below, gives (2) since \(B\le(\log2)/2\).
A zero product satisfies the estimates directly.

### A coupling on the logarithmic scale

For real laws the coupling using the same quantile parameter minimizes every cost \(\phi(|u-v|)\) in (3).
Indeed for \(c\ge0\),
\[
   \mathbb E(U-V-c)_+
        =\int_{\mathbb R}\mathbb P(U>t+c,\ V<t)\,dt .
\]
Each intersection has mass at least the positive part of the sum of the marginal masses minus one, attained simultaneously by common quantiles.
Exchange the two variables and add.
This proves the assertion for \((|u-v|-c)_+\), hence for \(\phi\) by integrating against the positive increments of its right derivative and including its initial slope.
No marginal moments are required.

Write \(F(u)=\mathbb P(Y+L>u)\) for real \(u\).
On \(Y>-\infty\) set \(P=F(Y+L)\).
On \(Y=-\infty\) take \(P\) uniform on \((r,1)\) independently of \(L\), omitting a null case.
The finite part of the sum has a continuous strictly decreasing tail when \(r>0\), so \(P\) is uniform on \((0,1)\).
On that finite part,
\[
                     Y-f(P)=\lambda(P)-L.
\]
Common quantiles minimize the cost on this part, conditionally on being finite.
In the coupling just constructed, for a given finite \(Y=y\) the variable \(\lambda(F(y+L))\) is increasing in \(L\).
The conditional coupling with \(L\) therefore also minimizes the cost between these last two real marginals.
Replacing \(L\) in the difference by an extra independent \(L'\) can only increase the conditional cost.
Averaging and adding the nonnegative comparison cost on the kernel gives
\[
  \int_0^1\phi(|E|)\le
  \mathbb E[\mathbf1_{\{Y>-\infty\}}\phi(|\lambda(P)-L|)]
       \le\mathbb E\phi(|\lambda(P)-L'|)=\mathbb E\phi(|L-L'|).
\]
For the linear cost the last expectation is \(2\int_{\mathbb R}G(t)(1-G(t))\,dt=1\) by the same intersection formula, since the logistic distribution function \(G\) has derivative \(2G(1-G)\).

### Sharpness

Scalar identity factors extend every example to any length.
A projection of trace \(a\in(0,1)\) has \(q_Z(p)^2=(a-p)/(1-p)\) below \(a\).
Integration gives equality at the upper end of (1) for that \(a\).
At \(a=1/2\), letting \(c\to-\infty\) in (2) gives the upper bound in the limit by monotone convergence of the nonnegative difference on this example.
Scalar positive constants give zero error.

For (3) take \(Y\) uniform on the \(k\) distinct levels \(-jN,\ 1\le j\le k\), realized by a positive diagonal matrix.
For fixed \(k\) and \(0<v<1\), put \(p=(j-1+v)/k\).
As \(N\to\infty\), the quantile of \(Y+L\) at \(p\) equals \(-jN+\lambda(v)+o(1)\).
Indeed the tail at \(-jN+t\) tends to \((j-1+\mathbb P(L>t))/k\), strictly decreasing in \(t\).
Thus \(E(p)\to\lambda(p)-\lambda(v)\).
Take independent uniforms \(U,V\) and realize \(j=1+\lfloor kU\rfloor,\ v=V\), so \(p\) is uniform and tends to \(U\) as \(k\to\infty\).
Fatou's lemma first for \(N\to\infty\) and then for \(k\to\infty\) bounds the supremum of the costs from below by \(\mathbb E\phi(|\lambda(U)-\lambda(V)|)\), also for infinite right side.

## Current assessment

[Selected decision](#decision-reviewed-log-quantiles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:19 |
| status | open |
| reason | The kernel convention, estimates and sharp constants await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite free products, integrated quantile inequalities, convex costs and sharpness. |
| argument | [Argument](#argument) | Centered resolvent expansion, logistic smoothing, two uses of monotone coupling and separated spectra. |
| support | [C1694](Yin_C_A1694_v1.md#statement) | Convention for the negative real S-transform. |
| support | [HM13b](../audits/literature/HM13b/readme.md#yin) | Comparison with the resolvent identity for convolution powers and identical-law weak limit. |

### Decision reviewed-log-quantiles

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:23 |
| status | proved |
| reason | I accept the proof. The logistic identity and two optimal couplings give the sharp costs, including infinite marginal logarithmic moments. In (2) the trace acts on the positive part, written \(\tau\big((\log\lvert Z\rvert-c)_+\big)\). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite free products, integrated quantile inequalities, convex costs and sharpness. |
| argument | [Argument](#argument) | Centered resolvent expansion, logistic smoothing, two uses of monotone coupling and separated spectra. |
| support | [C1694](Yin_C_A1694_v1.md#statement) | Convention for the negative real S-transform. |
| support | [HM13b](../audits/literature/HM13b/readme.md#yin) | Comparison with the resolvent identity for convolution powers and identical-law weak limit. |
| support | [PZ20, Panaretos and Zemel, Theorem 1.5.1](../literature/references.bib) | Standard optimal coupling on the line for convex costs of differences, proved directly in the argument. |
| review | [R1784](../audits/reviews/Yin_R_A1784_v1.md#finding) | Full inspection including sharp constants, zeros, nonintegrable marginals and the comparison with convolution powers. |
