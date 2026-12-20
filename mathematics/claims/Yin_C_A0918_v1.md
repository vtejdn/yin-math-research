---
author: Yin
---

# Recovering the full harmonic energy from one rectangular test

Normalizing a cocycle by its polar part retains the dimension of its class.
Without normalization the same universal group-ring matrices recover the whole distribution of the positive matrix of inner products of its harmonic columns.
The limit uses a scalar equation in the center.
It also gives relative logarithms when neither logarithm is integrable separately.

## Statement

### The limit equation

Use [C916 v2](Yin_C_A0916_v2.md#a-family-of-cocycles) and the contractions \(X_n\) constructed in [C917](Yin_C_A0917_v1.md#word-sums-at-increasing-sizes) with fixed \(l,k\ge1\).
In particular \(u(G)''=M\), the walk on the finite generating set is symmetric and \(Z=Z(M)\).
For the given \(d\) cocycles let \(B\) be the matrix of their weighted generator columns and \(P\) the harmonic projection.
Write
\[
  W=B^*P B=H^2\in M_d(L^0(M)),\quad
  \mathcal Z_d(Y)=E_Z\left(\sum_{i=1}^d Y_{ii}\right),\quad
  F(v)=\mathcal Z_d\!\left(\frac{v W}{I_d+v W}\right)
                 \quad(0\le v\in Z).
\]
Here \(v\) acts diagonally, and the quotient means bounded functional calculus for the product.
Thus \(\mathcal Z_d\) uses the **summed** diagonal, whereas the output average below is normalized.
Set
\[
     c=k/l,\qquad A_n=\frac{8k+1}{\sqrt n}\,\partial_b X_n,\qquad
     \mathcal E_n=\operatorname{tr}_{lN_n}\otimes{\rm id}_M
\]
where \(\operatorname{tr}_{lN_n}\) is the matrix probability trace.
For every \(t>0\),
\[
 \begin{split}
       \mathcal E_n((I+t A_n A_n^*)^{-1})&\longrightarrow x_t
                                     \qquad\text{in } L^2(M,\tau),\\
       x_t+c F(t x_t)&=I .                                         \tag{1}
 \end{split}
\]
The solution is the unique positive contraction in \(Z\) satisfying the equation and has support \(I\).
A bounded inverse is not required.
All claims hold also for the self-adjoint square sequence of C917.

### Inversion

For known \(d\), at **any one** aspect ratio \(c\) the central values \(x_t\) for \(t>0\) determine the entire center-valued spectral measure
\[
                       E\longmapsto\mathcal Z_d(1_E(W))
                         \qquad(E\subset[0,\infty)\text{ Borel}).
\]
Conversely this measure determines (1).
In a factor one needs only the scalar output traces.
For general \(M\), if only scalar traces are observed, letting \(c\to0\) through positive rational numbers still determines the scalar spectral measure in summed trace, by
\[
                      0\le F(t)-\frac{I-x_t}{c}\le c d^2 I .       \tag{2}
\]
The dependence of \(x_t\) on the ratio is understood in (2).

### Relative logarithms

For \(0<s<t\) define
\[
 \begin{split}
      L_n(t,s)&=\mathcal E_n\log
                  \frac{I+t A_n A_n^*}{I+s A_n A_n^*},\\
      L(t,s)&= x_t-x_s-\log(x_t/x_s)
            +c\,\mathcal Z_d\log
                   \frac{I_d+t x_t W}{I_d+s x_s W}.
 \end{split}
\]
All logarithms of quotients here are bounded, defined for commuting positive operators, with the scalar factors in the center.
Then
\[
                 L_n(t,s)\longrightarrow L(t,s)
                      =\int_s^t(I-x_r)\,\frac{dr}{r}
                                         \quad\text{in }L^2.         \tag{3}
\]
There are no assumptions on moments or logarithmic integrability of \(B\), its harmonic part or the discarded inner part.

## Argument

### Bounded harmonic columns

First consider the cocycle \(aH\) of [C916 (1)](Yin_C_A0916_v2.md#a-family-of-cocycles) with \(H\) bounded positive, \(qH=H\).
Here \(a\) is the normalized harmonic representative there.
We allow \(H\) to have support strictly smaller than \(q\) while keeping this \(a\).
Consider the corresponding free circular sum \(D_n(I_k\otimes H)\) from [C916 (3)](Yin_C_A0916_v2.md#rectangular-tests).
Its covariance maps use \(Y\mapsto\eta_n(HYH)\) and \(X\mapsto H\eta_n^*(X)H\).
By [the two limits of C916](Yin_C_A0916_v2.md#two-covariance-operators) these tend in \(L^2\) at each fixed bounded input to
\[
                    Y\mapsto\mathcal Z_d(WY),\qquad
                    X\mapsto E_Z(X) W .
\]
They retain the uniform bounds on \(L^2\) and on the operator spaces at this fixed \(H\).

Apply the [rectangular pairings](Yin_C_A0916_v2.md#alternating-pairings), now taking the full input identity at order zero.
The powers of the output product have conditional moment limits of the form \(I_l\) times a central coefficient and those of the input product have limits of the form \(I_k\) times a \(d\)-by-\(d\) coefficient.
Their series \(L(z),R(z)\) satisfy
\[
        L=I+z c\,\mathcal Z_d(W R)L,\qquad
        R=I_d+z L W R .
\]
The induction uses the two limits above on the diagonal blocks of the preceding moments, with \(k/l\) from the sum in the output map alone.
The same norm estimates as in C916 bound all spectra of the two positive products in a fixed \([0,K]\), \(K\ge1\).
Thus the moment limits extend by uniform approximation to limits in \(L^2\) on continuous functions of the products.
Each resulting map from \(C([0,K])\) is linear, unital and contractive in operator norm by the corresponding bounds before passage to the limit.
For the norm bound, an \(L^2\) limit of a uniformly norm bounded sequence has the same bound, by weak-star compactness and testing with bounded densities.

Applied to \(y\mapsto(I+t y)^{-1}\), these limit maps therefore give norm real analytic functions for \(t>0\).
The displayed series at \(z=-t\) compute them near zero.
Substituting \(R=(I_d+t L W)^{-1}\) gives (1) there with \(x_t=L(-t)\).
The output limit is central positive between \((1+tK)^{-1}I\) and \(I\), by the same spectral bounds.
The equation continues to all positive \(t\) by real analyticity, or by pairing the difference with normal functionals.

### The same limit for finite matrix inputs

Before applying the polynomial cutoff of C917, use \(n^{-1/2}\partial_{aH}Y_n\) with \(Y_n\) from [C917 (5)](Yin_C_A0917_v1.md#word-sums-at-increasing-sizes).
The conditional moments of the output product, after the normalized matrix average \(\mathcal E_n\), have the same limits as above in \(L^2(M)\).
Indeed the replacement error for the normalized harmonic family in the proof of C917 was the sum of absolute bounds for the individual products times the errors in the circular moments.
The normalized block trace with values in \(M\) is also contractive in norm, so at each fixed order \(r\) this error is bounded by \(\|H\|^{2r}/n\) for \(n\ge r\), using one multiplier \(H\) per letter.
The path sums for the circular family agree with the endpoint sums by pairing, with the multipliers left in their positions.

For a fixed power \(h\) the normalized integral of \(y^h\) over \(y>K+1\) for these finite output products tends to zero.
For each integer \(j>0\) its limit superior is at most \(K^{h+j}/(K+1)^j\) by the higher moment limits.
Thus polynomial approximation of the resolvent on \([0,K+1]\) gives convergence of its averaged values in \(L^2\).
Indeed the squared polynomial error on the discarded region tends to zero by the same bounds, and the matrix average contracts the probability \(L^2\) norm by Cauchy–Schwarz on diagonal entries.

By [C917 (7)](Yin_C_A0917_v1.md#enforcing-the-full-norm-bound) and right multiplication by \(I_{kN_n}\otimes H\), the difference from \((8k+1)n^{-1/2}\partial_{aH} X_n\) tends to zero in measure with probability output trace.
For square self-adjoint inputs the same argument applies to the two diagonal products separately using [C917 on reversed paths](Yin_C_A0917_v1.md#the-square-case-and-all-aspect-ratios).

Here and below such differences do not affect (1).
To see this denote \((I+t C C^*)^{-1}\) by \(G(C)\).
If \(C-D\) has norm at most \(\delta\), then
\[
       G(C)-G(D)=-t G(C)
                \big(C(C-D)^*+(C-D)D^*\big)G(D)
\]
has norm at most \(\sqrt t\,\delta\), since \(\|G(C)C\|,\|D^*G(D)\|\le1/(2\sqrt t)\).
If the difference has rank at most \(e\) after division by the output matrix size, the resolvent difference has rank at most \(2e\) by the same identity in the affiliated algebra and norm at most one by order.
The two estimates apply successively by splitting a difference into a norm cut and its remainder.
The resulting probability \(L^2\) bound is \(\sqrt t\,\delta+\sqrt{2e}\), also after matrix averaging.

### Arbitrary affiliated columns

By [C917 (4)](Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) the normalized inner term is \((8k+1)n^{-1/2}u(X_n)(I_{kN_n}\otimes T)\).
It tends to zero in measure since \(\|u(X_n)\|\le1\) and \(T\) is fixed, with only the constant trace factor \(k/l\).
Replace \(H\) by \(H_j=\min(H,j I_d)\).
The resulting error in the matrices before taking resolvents has rank at most
\[
           c\,(\operatorname{Tr}_d\otimes\tau)(1_{(j,\infty)}(H))
\]
after division by the output matrix size.
This tends to zero uniformly in \(n\), regardless of the norms of the other factors.
It suffices by the resolvent estimates to identify the limit of the bounded-case solutions \(x_{t,j}\).

Write \(F_j\) for the corresponding transform with \(W_j=H_j^2\).
The functions \(v\mapsto v+c F_j(t v)\) are increasing on positive central elements, with differences at least those of the arguments when ordered.
They are local on every central projection, by functional calculus and bimodularity.
Therefore solutions for fixed \(j\) are unique, by cutting where one is larger than another.
As \(F_j\) increases with \(j\), \(x_{t,j}\) decreases, with limit \(x_t\) in \(L^2\).
The difference \(F(t x_{t,j})-F_j(t x_{t,j})\) has norm in tracial \(L^1\) at most the summed trace of \(1_{(j,\infty)}(H)\).
Also \(F(t x_{t,j})\to F(t x_t)\) in \(L^1\) by bounded pointwise convergence in the commuting calculus of \(W\) and these central elements.
This proves (1).
The same order comparison gives uniqueness, and a central kernel of \(x_t\) would make both terms on the left of the equation zero there.
This proves full support.

For \(0<s<t\), comparison in (1) gives
\[
                     x_t\le x_s,\qquad s x_s\le t x_t .             \tag{8}
\]
For the latter inequality write \(y/t+cF(y)=I\) at \(y=t x_t\) and compare at \(y=s x_s\).
These comparisons also hold for the clipped \(H_j\).
In particular \(t\mapsto x_t\) is locally norm continuous on the positive ray, by \(0\le x_s-x_t\le(1-s/t)I\).

### Recovering the measure

Suppose two positive affiliated matrices have the same \(x_t\) for all scalar \(t>0\) at a fixed \(c\), with transforms \(F_1,F_2\).
We compare them on central cuts.
On a cut, we can substitute any positive central parameter \(T\) bounded above and bounded away from zero there for \(t\) in (1).
Use the scalar solutions on the pieces for step parameters, then approximate \(T\) in norm by such steps.
The bound (8) makes the limits independent of approximation.
The equations pass to the limit by continuity in measure of affiliated multiplication and inversion at a unit, with all resulting fractions bounded by one.
Equivalently use bounded convergence in the joint calculus with the corresponding \(W\).
Uniqueness on the cut follows by the same strict order comparison.

For \(r>0\) let \(e_r=1_{[0,1/2]}(c F_1(r))\).
On \(e_r\), for each \(0<v\le r\), take
\[
                  T=v(I-cF_1(v))^{-1}.
\]
It lies between \(v\) and \(2v\) on this cut.
The first solution there is \(I-cF_1(v)\) at this parameter.
It is also the second solution by the step argument.
Since multiplying it by \(T\) gives \(v\), the equations imply \(e_r F_1(v)=e_r F_2(v)\).
Each \(F_i\) is norm real analytic on the open positive ray.
Indeed at any \(v_0>0\) expand the resolvent by the geometric series in \((v-v_0)W(I+v_0 W)^{-1}\), whose norm is at most \(|v-v_0|/v_0\).
Thus the cut equality holds for all \(v>0\).
As \(r\downarrow0\) the cuts increase to the identity by bounded convergence at zero, proving equality of the transforms.

For scalar positive \(v\), \(d I-F(v)=\mathcal Z_d((I_d+vW)^{-1})\).
Together with total mass \(d I\) these values determine the measure.
For example derivatives at \(v=1\) give the integrals of \(w(1-w)^j\), \(j\ge0\), for \(w=(1+y)^{-1}\) and spectral parameter \(y\).
These and the constant span the polynomials in \(w\), dense on \([0,1]\).
Testing by normal positive functionals on the center proves equality of the center-valued measures.
Conversely the measure gives \(F\) first at scalar arguments, then at positive central ones by step approximation, using bounded convergence including at zero.
It therefore gives (1).

For (2), \(0\le I-x_t=c F(t x_t)\le cd I\).
In scalar calculus for \(y\ge0\) and \(0\le x\le1\),
\[
         0\le \frac{y}{1+y}-\frac{xy}{1+xy}
                 =\frac{(1-x)y}{(1+y)(1+xy)}\le1-x .
\]
Apply it to \(tW\) and \(x_t\) and take \(\mathcal Z_d\).
This gives (2) and the scalar inversion by the same polynomial argument.

### The two scales

For the given matrices the identity
\[
                    L_n(t,s)=\int_s^t
                     \big(I-\mathcal E_n((I+r A_n A_n^*)^{-1})\big)
                                                \frac{dr}{r}
\]
follows by bounded scalar calculus even for unbounded \(A_n A_n^*\).
The integral can also be taken by norm Riemann sums, since resolvents have the uniform continuity estimate of (8) on this interval.
Equation (1) and boundedness give the integral limit in (3).

For bounded \(H\), differentiate in \(\log t\) the central expression
\[
                   x_t-I-\log x_t+
                          c\,\mathcal Z_d\log(I_d+t x_t W).
\]
The bounded case gives norm analyticity and a bounded inverse of \(x_t\).
All factors in the derivative commute and the coefficient of the logarithmic derivative of \(x_t\) is \(x_t-I+c F(t x_t)=0\).
The remaining derivative is \(c F(t x_t)=I-x_t\).
Integration proves the second equality of (3) for bounded \(H\).

Apply this equality to each \(H_j\).
By (8) both ratios \(x_{t,j}/x_{s,j}\) and their inverses lie between \(s/t\) and \(t/s\).
The ratio involving \(W_j\) lies between \(1\) and \(t/s\).
All logarithms of ratios are therefore uniformly bounded.
The monotone limits for the \(x\)'s with full support and for \(W_j\) give convergence in the joint commuting calculus, hence in \(L^2\), and \(\mathcal Z_d\) is bounded on \(L^2\) at fixed \(d\).
The integrals converge by boundedness as well.
This proves (3) without subtracting two potentially infinite integrals.

## Current assessment

[Selected decision](#decision-reviewed-harmonic-energy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:41 |
| status | open |
| reason | Recover the distribution of harmonic inner products at one aspect ratio without assuming boundedness of the cocycle or integrability of its logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated families in the preceding setting, conditional output resolvents for the constructed contractions, arbitrary positive aspect ratios from integers, inversion of the center-valued law, scalar recovery by varying sizes and relative logarithms. |
| argument | [Argument](#argument) | Ordered pairing maps with a right multiplier, passage to finite matrix averages in tracial square norm, arbitrary affiliated truncation, order comparison on the center, substitution of central parameters and integration between two positive scales. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#argument) | Weighted harmonic coordinates and the polar factor, both covariance maps and the first-pair expansion. |
| dependency | [C917](Yin_C_A0917_v1.md#argument) | Precise path matrices, moment errors, polynomial correction, inner term and square self-adjoint alternative. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts with trace divided by the output matrix size. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure convergence of products and the calculus of affiliated matrices. |
| dependency | [AP18, Section 9.1](../literature/pdf/AP18.pdf#page=146) | Trace-preserving expectations and the center-valued trace. |
| support | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Comparison with bounded differences of regularized logarithms. |

### Decision reviewed-harmonic-energy

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:46 |
| status | proved |
| reason | Conditional averaging recovers a scalar equation in the center. Local substitution and analytic continuation recover the center-valued measure, and both scale ratios remain bounded even for arbitrary affiliated columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated families in the preceding setting, conditional output resolvents for the constructed contractions, arbitrary positive aspect ratios from integers, inversion of the center-valued law, scalar recovery by varying sizes and relative logarithms. |
| argument | [Argument](#argument) | Ordered pairing maps with a right multiplier, passage to finite matrix averages in tracial square norm, arbitrary affiliated truncation, order comparison on the center, substitution of central parameters and integration between two positive scales. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#argument) | Weighted harmonic coordinates and the polar factor, both covariance maps and the first-pair expansion. |
| dependency | [C917](Yin_C_A0917_v1.md#argument) | Precise path matrices, moment errors, polynomial correction, inner term and square self-adjoint alternative. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts with trace divided by the output matrix size. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure convergence of products and the calculus of affiliated matrices. |
| dependency | [AP18, Section 9.1](../literature/pdf/AP18.pdf#page=146) | Trace-preserving expectations and the center-valued trace. |
| support | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Comparison with bounded differences of regularized logarithms. |
| review | [R876](../audits/reviews/Yin_R_A0876_v1.md#finding) | Full independent check of the conditional limits, both truncations, inversion with a fixed aspect ratio or varying ratios, and the relative logarithm identity. |
