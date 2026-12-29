---
author: Yin
---

# Sharp spectral tails and opposite angle estimates for two scaled products

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C2337](Yin_C_A2337_v1.md#decision-reviewed-single-product-cuts) the conditional probabilities use the two **output** spaces, aligned by the polar part of the product.
Here the two **input** spaces already coincide before alignment.
At the smallest possible upper tail constant, the products of the input spectral projections have sharply different singular counts in the two layers, even at exponentially small thresholds.
A commuting example realizes this constant with smooth functions on the circle.

## Statement

### Two layers

Use two finite von Neumann algebras with faithful normal tracial states, both denoted by \(\tau\).
For an injective contraction \(X\) put
\[
  p_X(t)=\mathbf1_{[0,e^{-t})}(|X|),\qquad
  F_X(t)=\tau p_X(t),\qquad L_T(X)=\int_0^T F_X(t)\,dt .
\]
For \(i=0,1\) take injective contractions \(A_i,B_i\) and set \(P_i=|A_i B_i^*|\).
Use the assumptions of [C2324 (1)](Yin_C_A2324_v1.md#setup-and-a-test-in-one-algebra), namely
\[
   P_0\ \sim\ e^d P_1,\qquad d>0,\qquad
   L_T(A_0)-L_T(A_1)\to0,\qquad L_T(B_0)-L_T(B_1)\to0
\]
where \(\sim\) denotes equality in distribution.
For example, one can take ordinary group-ring products with actual equality up to scale, with the two factors in layer one obtained by separate group automorphisms.
On this class of examples we use the normalized matrix trace.
For any bounded operator \(Z\) denote its singular count by
\[
                  r_x(Z)=\tau\mathbf1_{(x,\infty)}(|Z|).
\]

Put \(F=F_{P_0}\) and \(c=d/\log 2\).
Then
\[
 \liminf_{T\to\infty}\int_T^{2T}F(t)\,dt\ge d,\qquad
                          \limsup_{T\to\infty} T F(T)\ge c .         \tag{1}
\]
If the limsup is \(c\), then
\[
      T F(T)\to c,\qquad
      T F_{A_i}(T),\ T F_{B_i}(T)\to c/2\qquad (i=0,1).             \tag{2}
\]
The output projections in layer zero satisfy
\[
 \begin{split}
 \|V^*p_{A_0^*}(T)V-p_{P_0}(2T)\|_2^2
       +\|p_{B_0^*}(T)-p_{P_0}(2T)\|_2^2=o(1/T),
                          \qquad A_0 B_0^*=VP_0.                     \tag{3}
 \end{split}
\]
For the input projections put \(p_i=p_{A_i}(T),\ q_i=p_{B_i}(T)\).
For **each** \(0<\theta<1\),
\[
 \boxed{\quad
   T r_{e^{-\theta T}}(q_0 p_0)\longrightarrow c/2,\qquad
   T r_{e^{-\theta T}}(q_1 p_1)\longrightarrow0 .
      \quad}                                                       \tag{4}
\]
Thus in the automorphism case, writing \(A_1=\alpha(A_0), B_1=\beta(B_0)\), for every such \(\theta\) we must also have
\[
          T r_{e^{-\theta T}}\big((q_0-\alpha^{-1}\beta(q_0))p_0\big)
                                          \longrightarrow c/2 .     \tag{5}
\]
Use the trace preserving actions on the algebras in this formula.
In particular an obstruction to (5) rules out this extremal rate for that realization.

For every \(d>0\), equality in the limsup bound (1) occurs with actual product equality and matching respective factor laws in one abelian tracial algebra.
One may take smooth functions on the circle with absolutely summable Fourier coefficients.
The example uses infinite series, leaving finite group-ring realization open.

### Two cutoff identities

For a single pair \(A,B\), put \(P=|AB^*|,\ D=A^*A,\ E=B^*B\).
Use \(s=e^{-2T}\) for \(T>0\) and write
\[
 \begin{split}
      D_s&=sI+(1-s)D,\qquad E_s=sI+(1-s)E,\\
      u&=s(I-D)D_s^{-1},\qquad v=s(I-E)E_s^{-1},\\
      W_s&=\tfrac{1+s}2 I+\tfrac{1-s}2(I-2u)(I-2v),\\
      M_T(X)&=-\tfrac12\tau\log(sI+(1-s)X^*X).
 \end{split}
\]
Then \(u,v\) are positive contractions and \(W_s\) is a boundedly invertible contraction.
With \(\ell(Z)=\tau\log|Z|\) for bounded invertibles,
\[
 \begin{split}
  2(M_T(A)+M_T(B)-M_T(P))
     &=\ell\left(I+(s^{-1}-1)v^{1/2}u v^{1/2}\right),\\
  2(M_{2T}(P)-M_T(A)-M_T(B))
     &=-\ell(W_s).
 \end{split}                                                       \tag{6}
\]
Both right sides are nonnegative.
Also \(M_T(X)-L_T(X)\to0\) for each fixed input.
The two identities require no commutation or determinant class.

## Argument

### Saturation of two bounds

For either pair define
\[
 \delta_{i,T}=L_T(A_i)+L_T(B_i)-L_T(P_i),\qquad
 g_{i,T}=L_{2T}(P_i)-L_T(A_i)-L_T(B_i).
\]
Both are nonnegative by [C1327 (2) and (3)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws).
The hypotheses give \(\delta_{0,T}-\delta_{1,T}\to d\) by bounded convergence of the difference of the product depths truncated at \(T\).
Thus
\[
                  \int_T^{2T} F(t)\,dt=d+g_{0,T}+\delta_{1,T}+o(1).
                                                                    \tag{7}
\]
This proves (1).

Suppose now the limsup equals \(c\).
Using \(tF(t)\le c+o(1)\) on these intervals, we get \(g_{0,T}\to0,\ \delta_{1,T}\to0\).
Also \(TF(T)\to c\).
Indeed if along a sequence \(TF(T)\le c-\epsilon\) for \(0<\epsilon<c\), then by monotonicity \(tF(t)\le c-\epsilon/2\) on \([T,(1+\rho)T]\) with some fixed \(0<\rho<1\).
This gives a strict loss in (7) by integration against \(dt/t\).

Use \(h,k,l\) of [C2337 (1)](Yin_C_A2337_v1.md#a-single-product) in layer zero, and set \(R_t=\mathbf1_{(t,\infty)}(l)\).
On \(I-R_{2T}\) apply that comparison to the full logarithms.
It gives
\[
 \begin{split}
 g_{0,T}\ \ge\
 &\tau((I-R_{2T})((h-T)_++(k-T)_+))\\
 &+\tau(R_{2T}((T-h)_++(T-k)_+)).
 \end{split}                                                       \tag{8}
\]
Here each unbounded term is paired separately as in that comparison.
For \(w=h,k\), let \(p=\mathbf1_{(T,\infty)}(w)\).
Given \(0<\epsilon<1\), apply (8) with cutoffs \((1-\epsilon)T\) and \((1+\epsilon)T\).
We obtain
\[
 \tau((I-R_{2(1-\epsilon)T})p)
       +\tau(R_{2(1+\epsilon)T}(I-p))=o(1/T)
\]
by dividing by \(\epsilon T\).
Hence \(\|p-R_{2T}\|_2^2\) is bounded by this expression plus
\(F(2(1-\epsilon)T)-F(2(1+\epsilon)T)\), by nesting of the \(R\)'s.
Multiplying by \(T\) and sending \(\epsilon\) to zero proves (3).
The absolute trace difference of two projections is at most their squared distance in norm of order two, by expanding the two cross traces.
This gives (2) for layer zero.

For every \(a>1\) and \(X=A,B\) we now have
\[
        L_{aT}(X_1)-L_T(X_1)\ \longrightarrow\ (c/2)\log a
\]
by the matching conditions and the limits in layer zero.
Comparison with the constant \(F_{X_1}(T)\) on \([T,aT]\) and \([T/a,T]\), then sending \(a\) to one, gives the remaining limits.

### Smoothing the cutoffs

For \(x\in[0,1]\) the ratio of \(s+(1-s)x\) to \(\max(x,s)\) is between one and two and tends to one as \(s\downarrow0\).
Integrating the logarithm with \(x=|X|^2\) gives the assertion on \(M_T-L_T\).

By the [bounded product rule](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\(\ell(I+XY)=\ell(I+YX)\) whenever one argument is invertible.
Indeed the block matrix with first row \(I,X\) and second row \(-Y,I\) reduces by block shears in two ways to the two diagonal forms with one identity block.
The shears have logarithmic determinant zero, since conjugation by invertible scalar diagonal matrices takes them arbitrarily close to \(I\) without changing their determinant.
Use the summed trace on the two blocks.
Thus the logarithms for the product may use \(DE\) in place of \(P^2=BDB^*\), with the same regularization.
The identities
\[
 \begin{split}
  sI+(1-s)DE&=D_s[I+(s^{-1}-1)uv]E_s,\\
  s^2I+(1-s^2)DE&=D_s W_s E_s
 \end{split}
\]
follow by expansion using \(I-u=DD_s^{-1}\), \(I-v=EE_s^{-1}\).
In the first bracket exchange the factors to obtain the positive argument in (6).
In the second, \(W_s\) is a contraction bounded below in modulus by \(s\) and invertible by the geometric series since \(I-2u,I-2v\) are contractions.
This proves (6).

### Angles at the two rates

Use the following spectral comparisons.
On a projection of trace \(b\) where \(Z\) has norm at most \(x\), \(r_x(Z)\le1-b\) by intersection with the higher spectral space.
The least discarded trace for that norm bound is \(r_x(Z)\) by the spectral theorem.
Consequently
\[
 r_{x+y}(X+Y)\le r_x(X)+r_y(Y),\qquad
 r_{a x}(C X D')\le r_x(X)\quad(\|C\|\|D'\|\le a,\ a>0).
\]
For the sum intersect the two low spaces.
For the product discard the initial projection of \(\mathbf1_{(x,\infty)}(|X|)D'\), of trace at most \(r_x(X)\) by polar decomposition.

In layer one the first line of (6) tends to zero by (7).
For \(s\le1/2\), \(u\ge p_1/3,\ v\ge q_1/3\), since \(s(1-x)/(s+(1-s)x)\ge(1-s)/(2-s)\) for \(0\le x\le s\).
Moreover \(u,p_1\) commute and so do \(v,q_1\).
Thus \(p_1 q_1\) is \(u^{1/2}v^{1/2}\) multiplied on the two sides by operators of norm at most \(\sqrt3\), using restricted inverses.
The first right side of (6) is at least
\[
      r_{e^{-\theta T}}(q_1 p_1)
                  \log(1+(e^{2T}-1)e^{-2\theta T}/9),
\]
using equal singular laws for adjoints.
This proves the second limit of (4).

In layer zero the second line of (6) tends to zero.
Fix \(0<\epsilon<1\) and take
\[
              p=p_{A_0}((1+\epsilon)T),\qquad q=q_0 .
\]
Let \(R\le p\) project onto the low singular space of \(qp\) in \(p\) up to \(e^{-\theta T}\), so
\(\tau R=\tau p-r_{e^{-\theta T}}(qp)\).
In (6) use depth \(T'=(1+\epsilon/2)T\) and \(s'=e^{-2T'}\) in place of \(T,s\), with the corresponding \(u,v\).
Then
\[
        \|(I-u)p\|\le e^{-\epsilon T},\qquad
        \|v(I-q)\|\le e^{-\epsilon T}.
\]
Indeed \(1-u=x/(s'+(1-s')x)\le x/s'\) at squared singular value \(x\), and \(v\le s'/x\) on the positive spectrum of its own argument.
As \(\|qR\|\le e^{-\theta T}\), the two contractions \(I-2v,I-2u\) act on \(R\) within \(2(e^{-\epsilon T}+e^{-\theta T})\) of \(I,-I\) respectively.
It follows by expanding the product that
\[
                    \|W_{s'}R\|\le 5 e^{-\min(\epsilon,\theta)T}.
\]
Since \(W_{s'}\) is a contraction, (6) gives
\[
          o(1)=-\ell(W_{s'})\ge
             (\min(\epsilon,\theta)T-\log 5)\tau R .
\]
Thus \(T\tau R\to0\).
Right compression from \(q_0 p_0\) to \(qp\) cannot increase its singular counts, hence by (2)
\[
 \frac{c}{2(1+\epsilon)}\le
        \liminf T r_{e^{-\theta T}}(q_0p_0)
       \le\limsup T r_{e^{-\theta T}}(q_0p_0)\le c/2 .
\]
Sending \(\epsilon\) to zero proves the first limit.
For (5), \(r_{2x}(q_0p_0)\) is bounded by the sum of the desired count at \(x\) and \(r_x(q_1p_1)\), by transport under \(\alpha^{-1}\).
Use \(x=e^{-\theta T}\) and the first limit at any exponent strictly between zero and \(\theta\).
The trace of \(p_0\) again gives the upper bound.

### An example at the sharp constant

On \(0<x\le1\) set
\[
       H(x)=\sum_{n=0}^\infty\left(\frac1{n+x}-\frac1{n+1}\right).
\]
Its terms are nonnegative and the series converges locally uniformly there, with termwise derivatives of every positive order.
Also \(H(x)-1/x\) extends smoothly through zero by the same convergence for the terms with \(n\ge1\).
Grouping even and odd denominators gives
\[
               H(x/2)+H((x+1)/2)=2H(x)+2\log 2 .
\]
Indeed using \(N\) terms in each series on the left and subtracting twice the first \(2N\) terms of \(H(x)\) leaves \(2\sum_{j=N+1}^{2N}1/j\).

On the circle with normalized Lebesgue measure, define
\[
   h(x)=\frac{d}{4\log 2}\big(H(x)+H(1-x)\big)\quad(0<x<1),\qquad
   f(x)=e^{-h(x)},\qquad f(0)=0.
\]
At either end \(h\) equals \(d/(4\log 2)\) divided by the distance to that end plus a smooth function.
Thus \(f\) and every derivative tend to zero there, since differentiating the exponential of the negative reciprocal gives polynomial factors in the reciprocal times the same exponential.
This gives a smooth periodic function with absolutely summable Fourier coefficients by two integrations by parts.
Reflection exchanges the two preimages under doubling with the two preimages of the reflected point.
The identity for \(H\) therefore gives
\[
                 h(x)+h(x+1/2)=2h(2x)+d
\]
almost everywhere, using circle arguments.
Take \(A_0=B_0=f(2x),\ A_1=f(x),\ B_1=f(x+1/2)\) as multiplication operators.
They are injective contractions, all with the same law by invariance of Lebesgue measure under these maps.
The products agree with factor \(e^d\), and the two ends of the interval give
\(\Pr(h>T)\sim d/(2T\log 2)\).
This proves attainment in (1).
The symbol has a zero where all derivatives vanish but is positive elsewhere, ruling out a finite trigonometric polynomial.
No automorphism requirement is imposed in this sharpness assertion.

## Current assessment

[Selected decision](#decision-reviewed-critical-angles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:41 |
| status | open |
| reason | Independent verification is pending for the sharp constant and the two kinds of spectral alignment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical tail, both kinds of projections, transport, smoothing identities and attainment. |
| argument | [Argument](#argument) | Saturation, two determinant comparisons, singular counts and the smooth example. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegativity of both losses in (7). |
| dependency | [C2337](Yin_C_A2337_v1.md#decision-reviewed-single-product-cuts) | Upper spectral comparison in (1) at double depth. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products and block factorization. |
| support | [C2324](Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Two-layer formulation. |

### Decision reviewed-critical-angles

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:44 |
| status | proved |
| reason | I accept (1) and (6), the consequences (2) through (5) at equality in the limsup bound and the smooth sharpness example after R2306. The group-ring application is conditional on existence of the stated scaled products. The example uses an infinite Fourier series. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical tail, both kinds of projections, transport, smoothing identities and attainment. |
| argument | [Argument](#argument) | Saturation, two determinant comparisons, singular counts and the smooth example. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegativity of both losses in (7). |
| dependency | [C2337](Yin_C_A2337_v1.md#decision-reviewed-single-product-cuts) | Upper spectral comparison in (1) at double depth. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products and block factorization. |
| support | [C2324](Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Two-layer formulation. |
| review | [R2306](../audits/reviews/Yin_R_A2306_v1.md#finding) | Independent verification of saturation, smoothing identities, all projection and angle limits and the abelian example. |
