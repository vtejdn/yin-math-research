---
author: Yin
---
# Correcting a regularized interpolant by enlarging the Fourier interval

Allow a small error at the retained integers and penalize its squared norm by \(e^T\).
Enlarging the frequency interval by as little as \(T^{-1}e^{-\epsilon(p-r)T}\) then permits exact interpolation with very little increase in the norm, except on a set with controlled probability.
The estimate compares two ways of cutting off the logarithmic divergence at critical sampling.

I obtained the comparison for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use the forced root costs \(Z_{p,r}(s)\) and \(Z_{p,r}=Z_{p,r}(0)\) from [C1670](Yin_C_A1670_v1.md#statement), always using the same sites for both costs.
Fix \(0<a<1/2\).
There are \(c,C,\epsilon>0\) and \(T_0\) depending only on \(a\) such that, if
\[
  a\le p\le1-a,\quad 0\le r\le p,\quad T\ge T_0,\qquad
  T^{-1}e^{-\epsilon(p-r)T}\le\eta<1-p,\qquad d=p+\eta-r ,
\]
then
\[
 \begin{split}
 \mathbb P\big(Z_{p+\eta,r}> Z_{p,r}(e^{-T})+e^{-T/4}\big)
                                &\le C e^{-c d T},\\
 \mathbb E\big[(Z_{p+\eta,r}- Z_{p,r}(e^{-T}))_+\big]
                                &\le C T e^{-c d T}.                 \tag{1}
 \end{split}
\]

## Argument

### Controlling the costs at all selected sites

Let \(D=\{0\}\cup Y_r\).
For \(n\in D\) write \(Z'_n\) for the logarithm of the least \(L^2(S_{p+\eta})\) norm of a function whose Fourier coefficients on \(D\) equal the unit vector at \(n\).
The infimum is attained when finite by projection onto a closed affine space.
We use [C1671](Yin_C_A1671_v1.md#statement) for simultaneous upper bounds.
To include the forced point at no large probability cost, couple with independent sites of probability \(y=\max(r,a/2)\) conditioned to contain the root.
They contain \(D\) by using the same uniform labels away from zero.
More constraints only increase the cost at a given site.
Probabilities of failure for this larger set are bounded by \(2/a\) times the unconditioned bounds, and \(d'=p+\eta-y\) lies between \(d/2\) and \(d\).

Put \(R=4T/\eta\) and \(b=1/16\).
We claim that with probability at least \(1-C e^{-c d T}\),
\[
             Z'_n\le b(j+1)T
             \quad(n\in D,\ |n|\le2^j R,\ j\ge0).                  \tag{2}
\]
It suffices first to take \(dT\) larger than a fixed constant.
At level \(j\) use the window estimate in C1671 with \(t=b(j+1)T/C_1\) for its upper bound constant \(C_1\ge1\).
Then \(t\ge1/d'\) and at most \(C(1+2^j d/\eta)\) windows of radius \(t/d'\) with integer centers cover the required interval.
The bound for failure summed over levels is at most
\[
       C\sum_{j\ge0}(1+2^j d/\eta)e^{-c_1 (j+1)d T}.
\]
Since \(d/\eta\le dT e^{\epsilon d T}\), taking \(\epsilon<\min(c_1/4,1/16)\) bounds this by \(C e^{-c d T}\) for some \(c>0\).
For bounded \(dT\) increase the prefactor in the probability estimate.

### Smoothing and removing the errors

Put \(s=e^{-T}\), let \(A\) be the compression of \(P_p\) to \(D\) and take \(w=(A+sI)^{-1}\delta_0\).
For \(f=\mathbf1_{S_p}\sum_{n\in D}w_n e^{2\pi i n u}\), in the \(L^2\) sense on the circle, we have
\[
  \widehat f|_D=\delta_0-sw,\qquad
  \|f\|_2^2+s\|w\|_2^2=V_{p,r}(s)=:V .
\]
In fact \(f\) minimizes \(\|f\|_2^2+s^{-1}\|\widehat f|_D-\delta_0\|_2^2\) over functions supported in the interval.
The two cross terms for any perturbation there cancel by the first identity.

Let \(\varphi\) be the convolution of \(k=\lceil T\rceil\) copies of the uniform probability density on \([-\eta/(2k),\eta/(2k)]\).
Then \(f*\varphi\) is supported on \(S_{p+\eta}\), has norm at most \(\sqrt V\) by averaging translates and has error \(-s w_n\widehat\varphi(n)\) at each \(n\in D\).
For \(n\ne0\),
\[
         |\widehat\varphi(n)|\le \min(1,k/(\pi\eta |n|))^k .
\]
In particular on \(2^{j-1}R<|n|\le2^j R\) for \(j\ge1\) this is at most \(2^{-jT}\), since \(k\le2T\).
Thus on (2)
\[
 \sum_{n\in D}|\widehat\varphi(n)|^2 e^{2Z'_n}
   \le C R e^{2bT}\left(1+\sum_{j\ge1}2^j 2^{-2jT}e^{2b jT}\right)
   \le e^{T/2}
\]
for all sufficiently large \(T\), using \(R\le4T^2 e^{\epsilon T}\).

For each \(n\in D\) take a least norm interpolant \(f_n\) defining \(Z'_n\).
Add \(\sum_{n\in D}s w_n\widehat\varphi(n)f_n\) to \(f*\varphi\).
By Cauchy-Schwarz the series converges absolutely in \(L^2\), with sum of norms at most
\[
                      s\|w\|_2 e^{T/4}\le \sqrt V e^{-T/4}.
\]
It removes every error on \(D\).
Taking the logarithm of the resulting norm bound and using \(\frac12\log V\le Z_{p,r}(s)\) proves the probability estimate of (1).

The [single site bound in C1671](Yin_C_A1671_v1.md#statement) gives \(\mathbb E Z_{p+\eta,r}^2\le C/d^2\).
On failure of (2) use this and Cauchy-Schwarz since \(Z_{p,r}(s)\ge0\).
The resulting expectation bound \(e^{-T/4}+C d^{-1}e^{-c d T}\) implies (1) after adjusting constants, since \(d\le1\) and \(d T\ge(p-r)T+e^{-\epsilon(p-r)T}\ge1\).

## Current assessment

[Selected decision](#decision-reviewed-interpolation-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:38 |
| status | open |
| reason | The enlargement scale, the uniform estimate over all sites and the correction step await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison in probability and in expectation between the enlarged interval cost and the original regularized cost, uniform up to the critical density. |
| argument | [Argument](#argument) | Control all individual interpolants by a simultaneous bound on growing windows, smooth the regularized solution by convolution, and correct the residual by an absolutely convergent series. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Forced root costs, resolvent convention and interpolation identity. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Uniform bound on growing windows and single site tail. |

### Decision reviewed-interpolation-correction

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:41 |
| status | proved |
| reason | I accept the proof after independent inspection of the simultaneous bounds with a forced root, the norm of the correction series and the uniform constants at both endpoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison in probability and in expectation between the enlarged interval cost and the original regularized cost, uniform up to the critical density. |
| argument | [Argument](#argument) | Control all individual interpolants by a simultaneous bound on growing windows, smooth the regularized solution by convolution, and correct the residual by an absolutely convergent series. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Forced root costs, resolvent convention and interpolation identity. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Uniform bound on growing windows and single site tail. |
| review | [R1633](../audits/reviews/Yin_R_A1633_v1.md#finding) | Both estimates including the endpoint with a bounded product of the interval increment and regularization scale. |
