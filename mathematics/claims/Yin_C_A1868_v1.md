---
author: Yin
---

# Passing from the circle mean of a logarithmic tail to a prescribed angle

Two kinds of convergence govern small singular values of \(I-\zeta X\) uniformly on the circle.
One concerns the excess growth of powers over their limiting rate.
The other concerns only the Brown probability near the point \(\bar\zeta\).
A factorization of the regularized square gives a quantitative passage from the mean to one angle.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the circle comparison in C1867](Yin_C_A1867_v1.md#statement).
Unlike [the one-radius comparison in C1865](Yin_C_A1865_v1.md#statement), the general estimate permits positive limiting growth and affiliated operators.

## Statement

Use the finite tracial probability setting of [C1867](Yin_C_A1867_v1.md#statement), with \(X\) affiliated, \(H(X)=\tau\log^+|X|<\infty\), Brown probability \(\mu_X\), and
\[
 L=\int\log^+|z|\,d\mu_X(z),\qquad D_n=H(X^n)/n-L.
\]
Write \(m\) for normalized Haar measure on the circle, and \(P_r\) for convolution against \((1-r^2)/|1-r\zeta|^2\) there.
For \(|\zeta|=1\), \(h>0\), set
\[
 \begin{split}
 B_\zeta&=I-\zeta X,\qquad
 F_h(\zeta)=\tfrac12\tau\log(|B_\zeta|^2+h^2 I),\qquad
 F_0(\zeta)=\tau\log|B_\zeta|,\\
 g_h&=F_h-F_0,\qquad \bar g_h=\int g_h\,dm .
 \end{split}
\]
Here \(F_0\) counts every kernel as \(-\infty\), is integrable in the angle and has mean \(L\).
Use \(g_h=+\infty\) where \(F_0=-\infty\).
Put \(\alpha(z)=z\) for \(|z|\le1\) and \(\alpha(z)=1/\bar z\) otherwise.
For \(0<r<1\) let
\[
 \begin{split}
 d_r(\zeta)
   &=P_r F_0(\zeta)-F_0(\zeta)-\tfrac12\log r\\
   &=\tfrac12\int \log\left(1+
             \frac{(1-r)(1-r|\alpha(z)|^2)}
                  {r |1-\zeta\alpha(z)|^2}\right)d\mu_X(z).
 \end{split}                                                       \tag{1}
\]
Then
\[
        0\le g_h(\zeta)
          \le d_r(\zeta)+P_r g_h(\zeta)
          \le d_r(\zeta)+\frac{1+r}{1-r}\bar g_h.                  \tag{2}
\]
For \(t\ge0\), \(b_t\) of C1867 satisfies
\[
                  b_t(X)\le \bar g_{e^{-t}}
                         \le b_{t/2}(X)+\tfrac12 e^{-t}.           \tag{3}
\]

Suppose \(H_t(X)=\tau\log^+(e^{-t}|X|)\to0\) uniformly over a family.
Then uniform integrability of \((-\log|B_\zeta|)_+\) over all members and all unit \(\zeta\) is equivalent to the following two conditions together.

1. \(D_n\to0\) uniformly over the family.
2. The functions \(\log^+(1/|1-\zeta z|)\) under \(\mu_X\) are uniformly integrable over all members and all unit \(\zeta\), counting a zero of the denominator as \(+\infty\).

One can use uniform convergence of \(d_r(\zeta)\) to zero as \(r\uparrow1\) in place of condition 2.
For sufficiency alone all angular uniformities, including the conclusion, may be restricted to any prescribed pairs \((X,\zeta)\), retaining condition 1 for the operators involved.

For a quantitative version at a single angle put
\[
  J_\zeta(u)=\int\frac{1-u^2|\alpha(z)|^2}{|1-u\zeta\alpha(z)|^2}
                   \,d\mu_X(z),\qquad 0<u<1 .
\]
If \(J_\zeta(u)\le C(1-u)^{\delta-1}\) for \(1/2\le u<1\), where \(0<\delta\le2\), then \(F_0(\zeta)\) is finite and
\[
   g_h(\zeta)\le C'(\bar g_h)^{\delta/(1+\delta)}
                           \qquad(\bar g_h\le1),                  \tag{4}
\]
where \(C'\) depends only on \(C,\delta\).
For bounded \(X\) with \(L=0\) the function \(J_\zeta\) is the trace series
\(1+2\operatorname{Re}\sum_{n\ge1} u^n\zeta^n\tau(X^n)\).
In particular \(\delta=C=1\) works if all positive power traces vanish in that case.

## Argument

### Poisson averages of the limiting logarithm

By the [affiliated Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002),
\[
                F_0(\zeta)=L+\int\log|1-\zeta\alpha(z)|\,d\mu_X(z).
\]
For \(|a|\le1\) the function \(\log|1-\zeta a|\) has mean zero and Poisson extension \(\log|1-r\zeta a|\).
For \(|a|<1\) this follows by the logarithmic series and the geometric series of the Poisson kernel.
At \(|a|=1\) use \(|1-u\zeta a|^2\ge u |1-\zeta a|^2\) for \(1/2\le u<1\) and the integrable logarithm of angular distance at zero.
These functions have positive parts bounded by \(\log2\), hence uniformly bounded absolute integrals.
This justifies integration in either order, and (1) follows by subtracting the logarithms.
Differentiating the scalar expression for \(r<1\) and integrating the nonnegative derivative in the direction of decreasing \(r\) gives
\[
                        d_r(\zeta)=\tfrac12\int_r^1
                                      J_\zeta(u)\frac{du}{u} .     \tag{5}
\]
Indeed for \(a=\zeta\alpha(z)\) the derivative of
\(\log|1-r a|-\tfrac12\log r\) is \(-(1-r^2|a|^2)/(2r|1-ra|^2)\).
The identity holds also at an infinite value by nonnegative integration, interpreting the integrand in (1) at \(a=1\) as infinite.
For bounded \(X\) with \(L=0\), one has \(|z|\le1\) almost surely for \(\mu_X\).
The Brown moments then equal the power traces by the logarithmic series at sufficiently small radii, comparing Fourier coefficients in the Brown formula there.
For the trace series expansion of the logarithm at such radii use [C1863](Yin_C_A1863_v1.md#the-logarithm) on a strict scalar contraction of \(X\), or the derivative calculation below.
This proves the asserted formula for \(J_\zeta\).

### An inequality at positive regularization

We show
\[
           F_h(\zeta)\le P_r F_h(\zeta)-\tfrac12\log r .             \tag{6}
\]
First take \(X\) bounded.
Starting with \(I\) iterate the increasing map
\[
             Q\longmapsto (1+h^2)I+X^*(I-Q^{-1})X .
\]
On \(Q\ge I\) the iterates increase and are bounded by \((1+h^2)I+X^*X\).
Their strong limit \(Q\) solves the fixed point equation since the difference of two inverses factors through the difference of the arguments with uniformly bounded factors.
Write \(W=Q^{-1}X\), \(D=(Q-I)^{1/2}\).
Then \(D\ge hI\),
\[
 \begin{split}
   |B_\zeta|^2+h^2I&=(I-\zeta W)^* Q(I-\zeta W),\\
    W^*D^2W&=X^*(Q^{-1}-Q^{-2})X
                    \le X^*(I-Q^{-1})X=D^2-h^2 I .
 \end{split}
\]
Consequently \(Y=D W D^{-1}\) has norm strictly below one, since \(Y^*Y\le I-h^2 D^{-2}\).
By [determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms),
\[
         F_h(\zeta)=\tfrac12\tau\log Q+\tau\log|I-\zeta Y| .
\]
The Poisson mean replaces \(\zeta Y\) by \(r\zeta Y\) in the last logarithm.
Indeed differentiating the trace logarithm of \(|I-s\zeta Y|^2\) divided by two gives
\(-\operatorname{Re}\tau((I-s\zeta Y)^{-1}\zeta Y)\), by [trace differentiation in C1863](Yin_C_A1863_v1.md#the-logarithm).
Integrate the uniformly convergent geometric series from \(s=0\) to \(1\) and apply \(P_r\) term by term.
Now
\[
 |I-r\zeta Y|^2-r|I-\zeta Y|^2=(1-r)(I-rY^*Y)\ge0,
\]
giving (6) by monotonicity of the trace logarithm.

For affiliated \(X\) replace it by \(X1_{[0,K]}(|X|)\).
The change in the trace above any singular threshold of \(B_\zeta\) is at most \(\tau1_{(K,\infty)}(|X|)\), by the [rank comparison in C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).
The regularized logarithm is bounded below for fixed \(h>0\), and the upper tails are uniformly integrable for this truncation by comparison with the singular values of \(X\) plus one.
Clipping first from above thus gives convergence of \(F_h\) uniformly in \(\zeta\), proving (6) in full generality.
Subtract \(F_0(\zeta)\) at finite points to get (2), and use the extended inequality elsewhere.
By (5) the assumed bound on \(J_\zeta\) forces \(d_r(\zeta)\le (C/\delta)(1-r)^\delta\) for \(r\ge1/2\), hence finiteness of \(F_0(\zeta)\).
Taking \(1-r=(\bar g_h)^{1/(1+\delta)}/2\) in (2) gives (4), with a limit if the mean vanishes.

### Uniformity

For \(x\ge0\), \(h=e^{-t}\le1\),
\[
           \max(x,h)\le \sqrt{x^2+h^2}
                   \le\sqrt{1+h}\max(x,\sqrt h).
\]
Subtracting \(\log x\) from the logarithms gives (3) after integration in singular value and angle.
At a prescribed pair the same comparison identifies uniform decay of \(g_h\) with uniform integrability of the negative logarithms there.
Averaging and using [C1867 (2)–(3)](Yin_C_A1867_v1.md#statement) gives the equivalence between uniform decay of \(\bar g_h\) and condition 1 under the hypothesis on \(H_t\).

For condition 2 let \(w=|1-\zeta\alpha(z)|\), \(\epsilon=1-r\), \(r\ge1/2\).
The integrand of (1), including its one-half factor, lies between
\[
           \log^+(\epsilon/w)
                \quad\text{and}\quad
           \log(1+2\epsilon/w).
\]
Indeed \(1-r|\alpha|^2\) is at least \(\epsilon\) and at most \(\epsilon+2w\).
The upper bound is at most \(\log(1+2\sqrt\epsilon)+\log^+(\sqrt\epsilon/w)\).
Hence uniform decay of \(d_r\) is equivalent to uniform integrability of \(\log^+(1/w)\).
On \(w<1/2\) we have \(|\alpha(z)|>1/2\), so
\(w\le |1-\zeta z|=\max(1,|z|)w\le2w\).
On \(w\ge1/2\) both logarithmic depths are bounded.
This proves the equivalence with condition 2, also over restricted pairs.

Given the two conditions, take \(r\) close to one and then \(h\) small in (2).
Conversely, uniform decay of \(g_h\) at all angles implies uniform decay of \(\bar g_h\), giving condition 1.
For fixed \(h>0\), \(F_h\) is Lipschitz with constant \(1/(2h)\) in chordal distance independently of \(X\).
Indeed the singular values of \(B_\zeta\) are those of \(\bar\zeta I-X\) and thus change by at most the chordal distance, and the scalar regularized logarithm has derivative bounded by \(1/(2h)\).
It follows that \(P_r F_h-F_h\) converges uniformly to zero as \(r\uparrow1\), by integration of the chordal distance against the Poisson kernel, whose mass outside each neighborhood of one tends to zero.
Now
\[
  0\le d_r(\zeta)\le P_r F_h(\zeta)-F_h(\zeta)
                           +g_h(\zeta)-\tfrac12\log r .
\]
First fix small \(h\), then take \(r\uparrow1\), obtaining condition 2.

## Current assessment

[Selected decision](#decision-reviewed-angular-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:07 |
| status | open |
| reason | The positive regularization inequality and the necessity of the two uniform tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sources of nonuniformity on the circle and a quantitative comparison at one angle. |
| argument | [Argument](#argument) | Brown potential, positive spectral factor, Poisson averaging and two uniform truncation tests. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-initial) | Circle criterion and singular value comparisons. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Affiliated logarithmic potential. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation for a bounded invertible path. |

### Decision reviewed-angular-tails

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:10 |
| status | proved |
| reason | I accept the angular comparison and equivalence after checking the factorization, the Poisson estimate, and the two uses of uniform integrability with the independent inspection and the separately accepted circle criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sources of nonuniformity on the circle and a quantitative comparison at one angle. |
| argument | [Argument](#argument) | Brown potential, positive spectral factor, Poisson averaging and two uniform truncation tests. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Circle criterion and singular value comparisons. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Affiliated logarithmic potential. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation for a bounded invertible path. |
| review | [R1831](../audits/reviews/Yin_R_A1831_v1.md#finding) | Independent inspection of the full statement and proof, using the circle comparison at its stated scope. |
