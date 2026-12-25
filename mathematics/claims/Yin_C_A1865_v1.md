---
author: Yin
---

# An integrated logarithmic tail from powers at one radius

For a bounded operator with sublinear positive logarithms of its powers, the ordinary logarithm at the unit circle is determined by the power traces.
To control the loss below a cutoff one can separate the radial change of this logarithm from the upper tail of a single sum of squares.
The sum of squares may be unbounded.
A change of metric and a linear fractional transformation put the entire radial cost into the logarithm of one contraction.

I obtained the comparison on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [inverse Gram limit of C1505](Yin_C_A1505_v1.md#statement) and [affiliated similarity of C1504](Yin_C_A1504_v1.md#statement) with the weighted metrics of [C1863](Yin_C_A1863_v1.md#statement).
It does not require the \(L^2\) growth condition of that estimate.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(X\in M\), and assume
\[
                        \lim_n\frac{\tau\log^+|X^n|}{n}=0 .           \tag{1}
\]
Use \(\log^+0=0\) and \(\ell(A)=\tau\log|A|\) with a kernel counted as \(-\infty\).
Put \(B=I-X\), \(f(t)=\ell(I-tX)\), and let
\[
               J(t)=1+2\operatorname{Re}\sum_{k\ge1}t^k\tau(X^k),
                            \qquad 0<t<1.
\]
Then \(|\tau(X^k)|\le1\) for \(k\ge1\), \(J(t)\ge0\), and
\[
  f(t)=-\operatorname{Re}\sum_{k\ge1}\frac{t^k}{k}\tau(X^k),
  \qquad
  \ell(B)=\lim_{t\uparrow1} f(t),                                   \tag{2}
\]
including \(-\infty\).

Suppose now \(\ell(B)>-\infty\).
For \(0<r<1\) set
\[
  D_r^2=\sum_{k\ge0} r^{2k}X^{*k}X^k,\qquad
  a_r=\frac{r}{\sqrt{1-r^2}},\qquad
  b_r=-\log r+f(r^2)-\ell(B)=\frac12\int_{r^2}^1 J(t)\frac{dt}{t}.
\]
The positive square root \(D_r\) exists in the affiliated algebra, with the sum converging in measure.
For \(h>0\) write \(F(h)=\tau 1_{[0,h]}(|B|)\).
For every \(v>0\),
\[
 \begin{split}
           F(h)&\le b_r/v+\tau 1_{[e^{-v}/(a_r h),\infty)}(D_r),\\
           \int_0^h F(u)\,\frac{du}{u}
                  &\le b_r+\tau\log^+(a_r h D_r).                    \tag{3}
 \end{split}
\]
The first bound can be used without any log integrability of \(D_r\).
When \(\sum_k r^{2k}\|X^k\|_2^2<\infty\), the last term of (3) is at most
\[
                     \tfrac12(a_r h)^2
                              \sum_{k\ge0} r^{2k}\|X^k\|_2^2 .
\]
In particular when all positive powers have zero trace the ordinary logarithm is zero and \(b_r=-\log r\).

## Argument

### Recovering the metric

Use products in the affiliated algebra, with [the logarithmic ring conventions of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
By [C1505 (4)–(5)](Yin_C_A1505_v1.md#statement), (1) puts the Brown measure on the closed unit disk, so for \(rX\) it is on the open unit disk by scaling.
Thus \(G_n=\sum_{k=0}^n r^{2k}X^{*k}X^k\) has inverses decreasing strongly to a positive contraction \(R\) of full support.
Consequently \(G_n\to R^{-1}\) in measure.
Indeed \(G_n\le R^{-1}\) by inverse order, so the upper singular tails are uniformly small at large thresholds.
The identity \(G_n-R^{-1}=G_n(R-G_n^{-1})R^{-1}\) now gives the convergence by the [truncation argument of C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
This uses bounded strong convergence of the inverses and multiplication in measure.
Taking \(D=R^{-1/2}\ge I\) and passing to the limit in the recursion gives
\[
                        D^2-r^2 X^*D^2X=I.                           \tag{4}
\]

### The radial logarithm

Put \(Y=r D X D^{-1}\).
Equation (4) gives \(I-Y^*Y=D^{-2}\), so \(Y\in M\) is a contraction.
For \(e_n=1_{[1,n]}(D)\), cyclicity on bounded factors gives
\[
             \tau(e_n Y^k e_n)=r^k\tau(e_n X^k e_n).
\]
Passing to the limit gives \(\tau(Y^k)=r^k\tau(X^k)\).
Taking \(r\uparrow1\) proves the bound on the traces.
Also \(J(r^2)=\tau\operatorname{Re}((I+rY)(I-rY)^{-1})\ge0\), since the real part is the congruence of \(I-r^2Y^*Y\) by \((I-rY)^{-1}\).

By [C1504 (1)](Yin_C_A1504_v1.md#statement), \(f(r^2)=\ell(I-rY)\), since \(I-rY=D(I-r^2 X)D^{-1}\).
For this contraction the logarithm is given by the power trace series in (2), using \(\tau(Y^k)=r^k\tau(X^k)\).
Indeed differentiation of \(\ell(I-uY)\) for \(0\le u\le r\) gives \(-\operatorname{Re}\tau((I-uY)^{-1}Y)\) by the [trace calculation of C1863](Yin_C_A1863_v1.md#the-logarithm), with inverses uniformly bounded here.
Integrate its geometric series.
This proves the interior formula for all \(t\), and
\[
                  \frac{d}{dt}\big(f(t)-\tfrac12\log t\big)
                                    =-J(t)/(2t)\le0 .
\]
Therefore the radial limit exists, and it is at most \(\ell(B)\) by upper semicontinuity, since the logarithm is the decreasing limit of norm continuous traces after clipping below positive thresholds.

For the other inequality put
\[
             Z=(rI-Y)(I-rY)^{-1},\qquad C=r D^{-1}(I-rY)^{-1}.
\]
The two identities
\[
                Z^*Z+a_r^{-2} C^*C=I,\qquad
                B C=D^{-1} Z                                        \tag{5}
\]
follow by substituting \(I-Y^*Y=D^{-2}\) in the difference of the two squared moduli and by \(rXD^{-1}=D^{-1}Y\).
In particular \(\|Z\|\le1\) and \(\|C\|\le a_r\).
Since \(rI-Y=D(rB)D^{-1}\), affiliated similarity followed by logarithmic multiplicativity gives
\[
                  0\ge\ell(Z)=\log r+\ell(B)-f(r^2).
\]
This holds even with \(\ell(B)=-\infty\), since \(I-rY\) is invertible in \(M\).
It gives the reverse inequality at the boundary, and in the finite case \(b_r=-\ell(Z)\) with the stated integral by the derivative formula.

### Counting and integrating on the original space

Assume \(\ell(B)>-\infty\), and set \(Q=BC=D^{-1}Z\).
Write \(F_V(u)=\tau 1_{[0,u]}(|V|)\) for any bounded \(V\).
From \(Q Q^*\le a_r^2 BB^*\) we have
\(F(h)\le F_Q(a_r h)\), by positive spectral comparison and equality of the singular laws of an operator and its adjoint in a finite algebra.
For the comparison one intersects the lower spectral space of the larger operator with the strict upper space of the smaller, which must give zero.

For \(s>0\), on the spectral subspace of \(|Z|\) strictly above \(e^{-v}\) impose the further requirement that \(Z\xi\) belongs to the spectral subspace of \(D\) strictly below \(e^{-v}/s\).
By polar decomposition the trace lost in the additional restriction is at most \(\tau 1_{[e^{-v}/s,\infty)}(D)\).
On the retained subspace \(\|D^{-1}Z\xi\|>s\|\xi\|\) for nonzero \(\xi\).
The first loss is bounded by \(b_r/v\) since \(Z\) is a contraction with logarithm \(-b_r\).
This gives the first line of (3) at \(s=a_r h\).

For the second line suppose \(\tau\log^+(sD)<\infty\), since otherwise it is automatic.
Then \(D\) belongs to the logarithmic ring with bounded inverse, and \(\ell(Q)=\ell(D^{-1})-b_r\).
Now \(QQ^*\le D^{-2}\) in (5), so
\[
   \int_0^s F_Q(u)\frac{du}{u}
      =\tau\log\max(sI,|Q^*|)-\ell(Q)
      \le \tau\log\max(sI,D^{-1})-\ell(D^{-1})+b_r
      =\tau\log^+(sD)+b_r .
\]
Integrate \(F(h)\le F_Q(a_r h)\) to obtain the desired inequality.
If the sum of squared \(L^2\) norms with the given weights is finite, then the series for \(D^2\) converges in trace norm and its trace equals that sum by positivity.
Use \(\log^+ x\le x^2/2\) to conclude.

## Current assessment

[Selected decision](#decision-reviewed-integrated-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:53 |
| status | open |
| reason | The changes of metric with unbounded inverses and the integrated tail comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Radial trace formula and two tail bounds from positive logarithms of powers growing sublinearly. |
| argument | [Argument](#argument) | Inverse Gram metric, affiliated similarity, a linear fractional contraction and spectral comparisons. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Growth identity and the support of the decreasing inverse Gram limit. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Trace logarithm under affiliated similarity, multiplication and truncation in measure. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity only. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an interior interval of invertibility. |

### Decision reviewed-integrated-tail

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:56 |
| status | proved |
| reason | I accept the radial and integrated comparisons after checking the affiliated metric limit, the two bounded contractions and the cancellation of logarithms against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Radial trace formula and two tail bounds from positive logarithms of powers growing sublinearly. |
| argument | [Argument](#argument) | Inverse Gram metric, affiliated similarity, a linear fractional contraction and spectral comparisons. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Growth identity and the support of the decreasing inverse Gram limit. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Trace logarithm under affiliated similarity, multiplication and truncation in measure. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity only. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an interior interval of invertibility. |
| review | [R1828](../audits/reviews/Yin_R_A1828_v1.md#finding) | Independent inspection of the full statement and proof, including both integrability regimes for the weighted metric. |
