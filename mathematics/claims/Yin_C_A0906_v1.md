---
author: Yin
---

# Singular values at all orders of a perturbation

The initial vectors of truncated solutions define the spaces on which singular values first appear at each scale.
The operator on the corresponding graph gives their limiting distribution.
The logarithms converge in integral at all these scales exactly under a finite list of determinant conditions, once the terminal residual is known.
This gives a single formula for the regularized logarithm, uniform even across the transitions between scales.

## Statement

### Distributions by order

Let \(L(z)\) be a norm holomorphic \(m\)-by-\(n\) operator matrix near zero in a von Neumann algebra with a faithful normal tracial state.
Write \(\mathrm t\) for the trace summed on matrix diagonals, \(F_\epsilon\) for the regularized logarithm and \(P\) for the omitted-zero logarithm as in [C886](Yin_C_A0886_v1.md#a-finite-construction).
Use \(h>0\) tending to zero.
Write \(v_h(u)\), \(0<u<n\), for the increasing singular quantile of \(L(h)\), including zeros.

Use the Taylor nullities \(b_j\), \(b_0=0\), and input spaces \(E_j(L)\) of [C832](Yin_C_A0832_v1.md#all-finite-orders).
Set \(d_0=n\) and \(d_j=b_j-b_{j-1}=\dim E_j(L)\) for \(j\ge1\).
Thus \(d_1=\nu(L(0))\).
For \(j\ge1\) take the self-adjoint operator \(S_j\) on
\(E_j(L)\oplus E_j(L^*)\) of C832, formed from the coefficients through order \(j\) in the self-adjoint dilation on the real axis.
The adjoint here is taken on that axis.
Define a measure \(\eta_j\) on \((0,\infty)\) by the trace of the **input corner** of the spectral measure of \(|S_j|\), extended by zero off this space and restricted to strictly positive values.
For \(j=0\) take the positive singular measure of \(L(0)\).

The measure \(\eta_j\) has mass \(d_j-d_{j+1}\).
On \(I_j=(d_{j+1},d_j)\) write \(q_j(u)\) for its increasing quantile with argument \(u-d_{j+1}\).
Then
\[
                        h^{-j}v_h(u)\longrightarrow q_j(u)
                    \quad\text{for almost every }u\in I_j.         \tag{1}
\]
Empty intervals cost zero throughout.
In particular \(\eta_1\) is the positive singular measure of the first derivative from kernel to cokernel.

### A finite list of logarithms

Suppose there is a nonnegative integer \(M\) with
\[
 \begin{split}
      &\nu(L(h))=\beta=d_{M+1}\quad\text{for all sufficiently small }h>0,\\
      &\lim_{h\downarrow0}\big(P(L(h))-J\log h\big)=c_M,
             \qquad J=b_M-M\beta,\qquad
             c_j=P(C_{j+1/2,1})\quad(0\le j\le M),                 \tag{2}
 \end{split}
\]
using the divided columns of C886 and allowing \(-\infty\) in the limit.
For the free paths of [C888](Yin_C_A0888_v1.md#statement) these assumptions hold with the order bound there, and for an affine pencil one can take the free rank as \(M\), by [C890](Yin_C_A0890_v1.md#the-free-perturbations).

The following are equivalent.

1. All \(c_0,\ldots,c_M\) are finite.
2. On each \(I_j\), \(0\le j\le M\), the logarithms in (1) converge in \(L^1(du)\) to the integrable function \(\log q_j\).

In this case \(c_0=P(L(0))\) and
\[
           c_j-c_{j-1}=\int\log s\,d\eta_j(s)\qquad(1\le j\le M).
\]
The following approximation is uniform in **all** \(\epsilon>0\):
\[
 F_\epsilon(L(h))-F_\epsilon(L(0))
   =\frac12\sum_{j=1}^M\int
             \log\!\left(1+\frac{h^{2j}s^2}{\epsilon^2}\right)
                        d\eta_j(s)+o(1).                           \tag{3}
\]
Without any finiteness of the \(c_j\), the corresponding derivative approximation under (2) still holds:
\[
 \sup_{\epsilon>0}
 \left|\frac{d}{d\log\epsilon}F_\epsilon(L(h))
          -\beta-\sum_{j=0}^M\int
                     \frac{\epsilon^2}{h^{2j}s^2+\epsilon^2}\,
                                      d\eta_j(s)\right|
                       \longrightarrow0 .                          \tag{4}
\]
For the Brownian path these are statements about singular distributions at each time \(h^2\), with no choice of process coupling required.

## Argument

### Recovering the measures from the graphs

For \(j\ge1\) the closed dilation relation in [C832, (4)](Yin_C_A0832_v1.md#all-finite-orders) is the graph of \(S_j\) plus the vertical space on the complementary summand.
The closed span of all its outputs is the orthogonal complement of
\(E_{j+1}(L)\oplus E_{j+1}(L^*)\), by the [output dimension calculation of C832](Yin_C_A0832_v1.md#resolvents-and-slopes).
Adding the vertical space and using self-adjointness, the orthogonal complement of the outputs is exactly the kernel of \(S_j\) within its own space.
This proves the mass assertion after taking the input trace.
For \(j=1\) the projected output is the compression of the first derivative of the dilation, since the free last coefficient contributes only to the closure of the initial range.
Its input modulus gives the stated compressed derivative.
The mass formula for \(j=0\) follows directly from the definition.

For \(\lambda>0\) use the integer scale in C832 on \(L/\lambda\).
Its graph operator is \(S_j/\lambda\) on the same spaces, since all chain outputs scale by that factor.
The negative imaginary part of the scaled resolvent in the input corner thus gives
\[
 \lim_{h\downarrow0}\int_0^n
       \frac{\lambda^2}{(h^{-j}v_h(u))^2+\lambda^2}\,du
       = d_{j+1}+\int\frac{\lambda^2}{s^2+\lambda^2}\,d\eta_j(s).    \tag{5}
\]
The norm Taylor remainder meets the hypotheses of C832.
For \(j=0\) use norm convergence at zero.

On the compact interval \([0,\infty]\), these tests together with total mass determine weak convergence.
Indeed distinct factors \((s^2+a)^{-1}\), \(a>0\), have products expressible by partial fractions, and repeated factors follow by uniform limits.
Polynomials in \((1+s^2)^{-1}\) and constants uniformly approximate every continuous function there by ordinary interval approximation.
Thus the weak limit in (5) has mass \(d_{j+1}\) at zero, \(\eta_j\) on the open interval and mass \(n-d_j\) at infinity.
This implies (1).
At every continuity point of the limiting quantile inside \(I_j\), bound it on either side by positive finite thresholds of zero boundary mass whose distribution values strictly straddle \(u\).
The inequalities persist for small \(h\) by weak convergence, and the thresholds can be chosen arbitrarily close.
Only a null set of quantile indices needs to be excluded.

Under (2) the intervals \(I_j\), \(0\le j\le M\), cover the positive quantiles up to a finite set and
\(\sum_{j=0}^M j\,|I_j|=b_M-M\beta=J\).
For each \(u\in I_j\) at which (1) holds the logarithmic difference
\(\log(v_h(u)/h^j)-\log q_j(u)\) tends to zero.
The functions \(x\mapsto \epsilon^2/(h^{2j}e^{2x}+\epsilon^2)\) are bounded by one and have a common Lipschitz bound in \(x\) independent of \(h,\epsilon\).
Thus the absolute difference of their two evaluations is bounded by the minimum of one and the absolute logarithmic difference.
The zero quantiles contribute exactly \(\beta\).
Integrating by dominated convergence proves (4), with differentiation of the regularized logarithm justified by its bounded scalar derivative.

### Limits from consecutive orders

Assume now all \(c_j\) finite.
For \(1\le j\le M\) let \(g_j(u)=P(C_{j,e^u})\).
The [adjacent limits in C890](Yin_C_A0890_v1.md#adjacent-orders) imply finiteness for large \(u\), hence everywhere since changing \(u\) by \(v\) changes the length of every column output by factors between \(e^{-|v|}\) and \(e^{|v|}\).
By [C886, (2)](Yin_C_A0886_v1.md#a-finite-construction), the difference \(g_j(u)-g_j(0)\) is the limit of the differences of \(F_\epsilon\) at \(\epsilon=h^j e^u,h^j\).
Integrate (5) in the logarithmic scale on the finite interval between zero and \(u\), using the bound \(n\), to get
\[
         g_j(u)-g_j(0)=d_{j+1}u+
          \frac12\int \log\frac{s^2+e^{2u}}{s^2+1}\,d\eta_j(s).
\]
Subtract \(d_j u\) at \(+\infty\) and \(d_{j+1}u\) at \(-\infty\).
By monotone convergence of the negated integral differences and the two limits of C890,
\[
 \begin{split}
         c_{j-1}&=g_j(0)-\tfrac12\int\log(1+s^2)\,d\eta_j(s),\\
         c_j&=g_j(0)-\tfrac12\int\log(1+s^{-2})\,d\eta_j(s).
 \end{split}
\]
Both integrals are finite.
Subtracting the formulas proves the asserted logarithmic differences.
At \(j=0\) the integral is \(P(L(0))=c_0\) by definition.

### Uniform integrability of the positive logarithms

Put \(v_{j,h}=h^{-j}v_h\) on \(I_j\).
For \(j=0\) the positive part of \(\log v_{j,h}\) is uniformly bounded.
For \(j\ge1\) use the projections and the ordered product \(G_j\) in [C886, (1)](Yin_C_A0886_v1.md#a-finite-construction).
There is a bounded matrix
\[
       W_j(h)=\prod_{i=0}^{j-1}\big(h(I-p_i)+p_i\big),
       \qquad L(h)W_j(h)=h^j B_j(h),\qquad
                       \|W_j(h)-G_j\|=O(h),                         \tag{6}
\]
where the factors are written in increasing order and \(B_j(h)\) is bounded uniformly near zero.
The support rank of \(G_j=G_{j-1}p_{j-1}\) is \(d_j\) by [successive injectivity](Yin_C_A0890_v1.md#projecting-to-two-orthogonal-output-summands).
Also \(P(G_j)>-\infty\), since it is a summand of \(c_{j-1}\) and both summands are bounded above.

Let \(w(u)\), \(0<u<d_j\), be the **decreasing** positive singular quantile of \(G_j\).
It takes values at most one with \(\int_0^{d_j}|\log w(u)|\,du<\infty\).
Take \(C\ge1\) bounding the norms of \(L(h), B_j(h)\) and the quotient of the error norm in (6) by \(h\).
If \(w(u)>4 C h\), the subspace where \(|G_j|\ge w(u)/2\) has dimension at least \(u\).
On it \(W_j(h)\) is bounded below by \(w(u)/4\).
Its image therefore has at least that dimension, and on this image \(L(h)\) has norm at most \(4 C h^j/w(u)\) by (6).
The dimension comparison for singular quantiles gives \(v_{j,h}(u)\le4 C/w(u)\) for almost every such \(u\).
If \(w(u)\le4 C h\), simply use \(v_{j,h}(u)\le C h^{-j}\le C(4 C/w(u))^j\).
Thus a constant plus \(j|\log w(u)|\) dominates the positive logarithms on \(I_j\).
This bound controls even singular angles in the products of the projections.

### Completing the integral comparison

By (1) and the last bound, the positive parts converge in \(L^1\) on all intervals.
The total signed integral of the logarithms on these intervals equals \(P(L(h))-J\log h\), converging to \(c_M\) by (2).
It is finite for small \(h\).
The sum of the signed limit integrals also equals \(c_M\), by telescoping the adjacent orders.
Thus the nonnegative negative parts have converging total integrals as well as almost everywhere convergence.
They converge in \(L^1\) on the union of the intervals, by integrating the minimum with their integrable limit and using dominated convergence.
This proves condition 2.

Conversely, assuming condition 2, replace each positive quantile \(v_h(u)\) on \(I_j\) by \(h^j q_j(u)\) in \(F_\epsilon(L(h))\).
The integrated error tends to zero uniformly in \(\epsilon>0\), since \(x\mapsto\tfrac12\log(e^{2x}+\epsilon^2)\) is one-Lipschitz.
At \(\epsilon=h^{l+1/2}\), \(0\le l\le M\), subtract \(b(l+1/2)\log h\) in the notation of C886.
This subtracts \(\min(j,l+1/2)\log h\) per unit of mass on \(I_j\) and \((l+1/2)\log h\) per unit of kernel mass, by telescoping the \(d_j\).
The remaining integrands tend to \(\log q_j(u)\) for \(j\le l\) and zero for \(j>l\).
They are dominated in absolute value by \(|\log q_j(u)|+\log 2\).
Consequently the finite limit is \(\sum_{j\le l}\int\log s\,d\eta_j(s)\), which equals \(c_l\) by C886.
This proves the equivalence.
Finally, after the same uniform replacement, the \(I_0\) contribution cancels with the positive singular values in \(F_\epsilon(L(0))\).
The other intervals have zero quantiles at \(h=0\), and subtracting \(\log\epsilon\) there gives (3).

## Current assessment

[Selected decision](#decision-reviewed-quantile-profiles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:25 |
| status | open |
| reason | Check the quantile decomposition and whether finitely many column determinants really control both logarithmic tails on every interval. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph laws of all orders, convergence of quantiles, uniform logarithmic derivative, a finite criterion for log convergence and a uniform formula for the logarithm under the stated terminal assumption. |
| argument | [Argument](#argument) | Scaled graph resolvents, weak convergence including both endpoints, adjacent constants, ordered multipliers, log integrable envelopes and the total signed integral. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Initial spaces and integer graph resolvent limits in the input corner. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered right divisions, column logarithms and singular quantile comparison. |
| dependency | [C890](Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | Adjacent constants, injectivity on the last projection and terminal residual. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Terminal hypothesis and Brownian marginal interpretation for the two free models. |

### Decision reviewed-quantile-profiles

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:28 |
| status | proved |
| reason | The input trace of the graph resolvent separates the scales. Ordered right divisions bound the positive logarithms, and convergence of the terminal residual then gives convergence in integral of the negative parts as well. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph laws of all orders, convergence of quantiles, uniform logarithmic derivative, a finite criterion for log convergence and a uniform formula for the logarithm under the stated terminal assumption. |
| argument | [Argument](#argument) | Scaled graph resolvents, weak convergence including both endpoints, adjacent constants, ordered multipliers, log integrable envelopes and the total signed integral. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Initial spaces and integer graph resolvent limits in the input corner. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered right divisions, column logarithms and singular quantile comparison. |
| dependency | [C890](Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | Adjacent constants, injectivity on the last projection and terminal residual. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Terminal hypothesis and Brownian marginal interpretation for the two free models. |
| review | [R863](../audits/reviews/Yin_R_A0863_v1.md#finding) | Independent verification of the graph interpretation, the sign of the imaginary part now made explicit, both endpoint masses, quantiles, the integrable upper bound, converse and uniformity for every regularization. |
