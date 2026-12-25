---
author: Yin
---

# Small singular values from averaged powers and the trace of the powers

A nonnormal operator can have large powers on a small subspace.
For a spectral bound at one scale, it suffices to control how often the sum of their squared norms is large.
After a change of metric the powers give an approximate contraction.
The trace of a positive resolvent then counts approximate fixed vectors in the new metric.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They treat dependent powers using a positive resolvent comparison motivated by [C1818](Yin_C_A1818_v1.md#statement).
The logarithmic calculation uses the [trace differentiation argument of C468](Yin_C_A0468_v1.md#resampling).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(X\in M\), and \(\|W\|_p=\tau(|W|^p)^{1/p}\) for \(2\le p<\infty\), with the operator norm for \(p=\infty\).
Use \(1/\infty=0\) in exponents.
Assume
\[
                        \limsup_{k\to\infty}\|X^k\|_2^{1/k}\le1.
\]
Write
\[
 F_X(h)=\tau 1_{[0,h]}(|I-X|),\qquad
 J_X(t)=1+2\operatorname{Re}\sum_{k\ge1}t^k\tau(X^k)
                        \quad(0\le t<1).
\]

**One scale.**
For \(N\ge2\) integral, \(r=1-1/N\), let
\[
   D_L^2=\sum_{j=0}^{L-1}r^{2j}X^{*j}X^j,\qquad D_L\ge I,\qquad
   A_N^2=\frac1N\sum_{j\ge0} r^{2j}\|X^j\|_p^2 .
\]
Then \(J_X(r^2)\ge0\), and for all \(d>0,\ h\ge0\),
\[
 hd\le\frac{1}{12\sqrt N}
 \quad\Longrightarrow\quad
 F_X(h)\le\liminf_{L\to\infty}\tau 1_{(d,\infty)}(D_L)
                 +\frac{16}{N}J_X(r^2).                             \tag{1}
\]
If \(A_N<\infty\), then for \(0<\epsilon\le1\),
\[
     F_X\left(\frac{\epsilon^{1/p}}{12N A_N}\right)
              \le \epsilon+\frac{16}{N}J_X(r^2).                     \tag{2}
\]

**Polynomial bounds.**
Suppose for some \(\alpha\ge0,\ 0<\delta\le1,\ A,B\ge1\) that
\[
       \|X^k\|_p\le A(k+1)^\alpha,\qquad
       J_X(t)\le B(1-t)^{\delta-1}\quad(0\le t<1).                    \tag{3}
\]
Then for \(0\le h\) and a constant depending only on \(\alpha,p,\delta\),
\[
    F_X(h)\le C_{\alpha,p,\delta}
            \left(B^{1+\alpha}(Ah)^\delta\right)^{1/(1+\alpha+\delta/p)} .
                                                                    \tag{4}
\]
In particular \(I-X\) is injective and
\[
           \tau\log|I-X|=
             -\lim_{u\uparrow1}\operatorname{Re}
                         \sum_{k\ge1}\frac{u^k}{k}\tau(X^k)>-\infty . \tag{5}
\]
When all positive powers have zero trace we can use \(B=\delta=1\) and the logarithm is zero.
In particular uniformly bounded \(L^2\) norms of the powers then give exponent \(2/3\).
For a matrix algebra use the normalized matrix trace here and multiply (5) by the matrix size for the summed logarithm.

## Argument

### A contraction with limiting power traces

Put \(Y_L=rD_L X D_L^{-1}\).
We have
\[
     D_L^2-r^2X^*D_L^2 X=I-r^{2L}X^{*L}X^L .
\]
Thus \(Y_L^*Y_L\le I+E_L\) with \(E_L=r^{2L}D_L^{-1}X^{*L}X^L D_L^{-1}\ge0\), \(\tau(E_L)\to0\) by the growth hypothesis and \(D_L^{-1}\le I\).
Replace \(|Y_L|\) by \(\min(|Y_L|,I)\) in polar decomposition to get a contraction \(Z_L\).
Then
\[
        \|Y_L-Z_L\|_2^2\le\tau((Y_L^*Y_L-I)_+)\le\tau(E_L).
\]
The last bound follows by tracing on the positive spectral subspace of the difference from \(I\).

For every fixed \(j\ge0\), \(\|Y_L^j\|_2^2\le\tau(D_L^2)\|r^j X^j\|^2\) by the similarity and \(D_L^{-1}\le I\).
The right side is bounded in \(L\) since \(\sum_k r^{2k}\|X^k\|_2^2<\infty\).
Expand the difference of the \(j\)-th powers using \(Y_L-Z_L\) once in each summand.
By trace Cauchy-Schwarz, with all powers of \(Z_L\) contractions, we get
\[
           \lim_L\tau(Z_L^j)=\lim_L\tau(Y_L^j)=r^j\tau(X^j).
\]

For \(Z=Z_L\), \(W=I-rZ\), form the positive operator
\[
       P_L=\operatorname{Re}\big((I+rZ)W^{-1}\big)
         =(W^{-1})^*(I-r^2 Z^*Z) W^{-1}
         \ge(1-r^2)(W^{-1})^* W^{-1}.
\]
The norm convergent geometric series and the preceding trace limits give
\(\tau(P_L)\to J_X(r^2)\), since the series tails are bounded by geometric tails independently of \(L\).
This also proves the claimed nonnegativity.

### Approximate fixed vectors in the new metric

In the small singular subspace of \(I-X\) through \(h\), impose
\[
                1_{(d,\infty)}(D_L)(I-X)\xi=0.
\]
The dimension lost in the tracial sense is at most \(\tau 1_{(d,\infty)}(D_L)\) by polar decomposition of the restricted map.
On the remaining subspace \(V_L\),
\[
             \|D_L(I-X)\xi\|\le dh\|\xi\|.
\]
Take \(L\ge N\).
For \(0\le j<N\), telescoping and Cauchy-Schwarz give
\[
  \|r^j X^j \xi-r^j\xi\|
   \le \sum_{i<j}r^i\|X^i(I-X)\xi\|
   \le \sqrt N\, dh\|\xi\|\le\|\xi\|/12 .
\]
Since \(r^{N-1}\ge e^{-1}>1/3\), summing squares gives
\[
                             \|D_L\xi\|\ge\sqrt N\,\|\xi\|/4 .
\]
Consequently on \(D_L V_L\) we have
\[
     \|(I-Y_L)D_L\xi\|
        \le (1-r)\|D_L\xi\|+r dh\|\xi\|
        \le\frac4{3N}\|D_L\xi\|.
\]
All these subspaces have projections in \(M\), and an invertible map in \(M\) preserves the trace of the subspace projection by polar decomposition.

Intersect \(D_L V_L\) with the spectral subspace of \(|Z_L-Y_L|\) up to \(1/N\).
The trace lost is at most \(N^2\|Z_L-Y_L\|_2^2=o_L(1)\), by projecting onto the spectral complement.
On the intersection \(\|W\eta\|\le4\|\eta\|/N\) by the triangle inequality.
Hence on its image by the invertible \(W\), the quadratic form of \(P_L\) is at least \((1-r^2)N^2/16\ge N/16\) times the squared norm.
Positivity on the whole space bounds the trace of the intersection projection by \(16\tau(P_L)/N\).
Take the lower limit in \(L\) to prove (1).

Take \(d=\epsilon^{-1/p}\sqrt N A_N\).
For \(p=\infty\), \(D_L\le d I\).
Otherwise, for \(e=1_{(d,\infty)}(D_L)\) of positive trace,
\[
   d^2\tau(e)
      \le \tau(eD_L^2)
      \le \tau(e)^{1-2/p}\sum_{j\ge0} r^{2j}\|X^j\|_p^2 .
\]
Indeed on the spectral measure of \(|X^j|\) use scalar Hölder for the measure weighted by the projection \(e\), of mass \(\tau(e)\) and dominated by the full trace measure.
Thus \(\tau(e)\le\epsilon\), giving (2).

### Polynomial growth

Under (3), \(A_N\le C_\alpha A N^\alpha\) by summing in blocks of \(N\) and using \(r^N\le e^{-1}\).
Also \(J_X(r^2)\le B N^{1-\delta}\).
Write \(b=1+\alpha+\delta/p\).
With \(\epsilon=BN^{-\delta}\), we have
\[
  F_X\left(c_\alpha B^{1/p} A^{-1}N^{-b}\right)\le17 B N^{-\delta}
\]
by (2), and trivially if \(\epsilon>1\).
For \(h>0\) take the largest \(N\ge2\) with the displayed argument at least \(h\).
It is at least half of \((c_\alpha B^{1/p}/(Ah))^{1/b}\) whenever that expression is at least two.
Otherwise the total mass bound suffices.
This proves (4), also at zero by normality.
The same bound holds uniformly on replacing \(X\) by \(uX\), \(0\le u\le1\), since \(J_{uX}(t)=J_X(ut)\).

### The logarithm

For \(0\le u<1\), \(S_u=\sum_{k\ge0} u^k X^k\) converges in \(L^2\) by hypothesis, uniformly on compact subintervals.
It satisfies \((I-uX)S_u=I\) in \(L^2\).
Set \(T_u=I-uX\).
For \(\lambda>0\), differentiation under the trace gives
\[
  \frac{d}{du}\,\frac12\tau\log(T_u^*T_u+\lambda I)
      =-\operatorname{Re}\tau\big((T_u^*T_u+\lambda I)^{-1}T_u^*X\big).
\]
As in [C468](Yin_C_A0468_v1.md#resampling), this follows for polynomials by cyclicity and then by uniform polynomial approximation to the derivative and integration on a compact spectral interval.
The factor before \(X\) on the right equals
\((T_u^*T_u+\lambda I)^{-1}T_u^*T_u S_u\).
It has \(L^2\) norm at most \(\|S_u\|_2\) and converges to \(S_u\) in \(L^2\) by spectral calculus and injectivity from (4).
For this last convergence one may first approximate \(S_u\) by bounded partial sums and use normality on each.

Integrating from zero to any \(u<1\) and then taking \(\lambda\downarrow0\) gives the series in (5) at \(u\) by dominated convergence on the derivative and monotone convergence on the logarithm.
Finally (4) makes the negative logarithmic tails uniformly integrable for \(T_u\) up to and including \(u=1\).
The integral of \(F_{uX}(h)/h\) up to a cutoff tends uniformly to zero with the cutoff.
For logarithms clipped at that cutoff, continuity follows by norm convergence of the operators.
This proves (5).

## Current assessment

[Selected decision](#decision-reviewed-averaged-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:48 |
| status | open |
| reason | The metric estimate, the limit of the power traces and the boundary argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An estimate at one scale, polynomial consequences, the boundary logarithm and zero power traces. |
| argument | [Argument](#argument) | Finite weighted metrics, a contraction by polar decomposition, survival of approximate fixed vectors and trace integration. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Trace differentiation by uniform approximation of the derivative only. |
| support | [C1818](Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Earlier positive resolvent bound for free pencils as motivation. |

### Decision reviewed-averaged-powers

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:51 |
| status | proved |
| reason | I accept the bounds and the Abel formula after checking the contraction limit, the two dimension losses and uniformity in the radial parameter against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An estimate at one scale, polynomial consequences, the boundary logarithm and zero power traces. |
| argument | [Argument](#argument) | Finite weighted metrics, a contraction by polar decomposition, survival of approximate fixed vectors and trace integration. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Trace differentiation by uniform approximation of the derivative only. |
| support | [C1818](Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Earlier positive resolvent bound for free pencils as motivation. |
| review | [R1826](../audits/reviews/Yin_R_A1826_v1.md#finding) | Independent inspection of both scales, the logarithm and the normalized matrix convention. |
