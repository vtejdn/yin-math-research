---
author: Yin
---
# Logarithmic spectral tails under a wreath product with the integers

Suppose an injective operator \(Y\) has integrable logarithm of its modulus and this logarithm has mean zero.
Putting \(Y\) at one lamp and multiplying by the shift \(v\) gives a new operator \(1-Yv\) with the same two properties.
If the negative logarithm has tail \(c/t^2\), the new tail is asymptotic to \(c\log(t)/t^2\).
A second application gives \(c(\log t)^2/(2t^2)\).
More generally, for tails of exponent between one and two the exponent stays the same and there is an explicit multiplier.

This is a project deduction for Yin in [A0006](../tasks/Yin_T_A0006_v2.md#contract), developed by a delegated researcher on 22 December 2026 UTC.
The proof uses the [triangular minors of C1206](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse) and the [clipped recursion of C1216](Yin_C_A1216_v1.md#reflection-at-the-two-endpoints).
A diagonal unitary change permits nonnormal \(Y\).
This matters for iteration, since taking the Gram operator at each step costs an extra square in the coefficient norm.

## Statement

### A single lamp

For an injective bounded operator \(T\) in a group von Neumann algebra let \(Z_T\) have the spectral law of \(\log|T|\) under the canonical group trace \(\tau\).
Use \(z_+:=\max(z,0)\), \(W_T:=(-Z_T)_+\) and
\[
  F_T(t):=\Pr(W_T>t),\qquad R_T(t):=\mathbb E(W_T-t)_+,\qquad
  D_p(T):=\mathbb E W_T^p .
\]
Here \(t\ge0\), \(p>0\), and for \(t>0\) the function \(F_T(t)\) counts singular values in \((0,e^{-t})\).
The tail asymptotics below are unchanged with the right endpoint included.

Let \(H\) be a discrete group.
Take an injective \(Y\in\mathcal N(H)\) such that \(Z:=Z_Y\) is integrable, \(\mathbb E Z=0\) and \(\Pr(Z\ne0)>0\).
Put \(Y\) at site zero in the restricted wreath product
\[
             H\wr\mathbb Z:=\left(\bigoplus_{\mathbb Z} H\right)
                                    \rtimes\langle v\rangle
\]
where \(v\) translates the sites by one.
Then \(X:=1-Yv\) is injective, \(Z_X\) is integrable and \(\mathbb E Z_X=0\).

Write \(W:=W_Y\), \(P:=F_Y\), \(R:=R_Y\), and set
\[
     M(t):=\mathbb E Z_+^2+\mathbb E(W\wedge t)^2,\qquad
     G_a:=a\int_0^1(1-z)^{a-1}z^{-a}\,dz\quad(0<a<1).
\]
Say \(P\) has exponent \(\alpha\) if it is eventually positive and \(P(ct)/P(t)\rightarrow c^{-\alpha}\) for each \(c>0\).
The following limits hold as \(t\rightarrow\infty\).

1. If \(\mathbb E Z^2<\infty\) or \(P\) has exponent two, then
   \[
        R_X(t)\sim\frac{M(t)}{2t},\qquad F_X(t)\sim\frac{M(t)}{2t^2}.   \tag{1}
   \]
2. If \(P\) has exponent \(1+a\), \(0<a<1\), then
   \[
               R_X(t)\sim G_a R(t),\qquad F_X(t)\sim G_a P(t).         \tag{2}
   \]
3. If \(P\) has exponent one, still with \(\mathbb E W<\infty\), then
   \[
           R_X(t)=R(t)+o(tP(t)),\qquad F_X(t)\sim P(t).                \tag{3}
   \]

The second and third conclusions require the stated tail assumptions on the lamp.
For example one can realize any such centered law bounded above by taking a measurable function of a Haar unitary in \(\mathcal N(\mathbb Z)\) and exponentiating it.
This observation does not supply an integral group-ring lamp with those tails.

### Estimates without a tail assumption

Put \(B:=\log^+\|Y\|\), \(h(t):=tP(t)\), \(m:=\mathbb E Z_+=\mathbb E W\).
For \(t>0\) take a stationary step of the following walk on \([0,t]\), with the position \(q\) independent of the next increment \(Z\).
Define
\[
      U:=(q+Z-t)_+,\qquad q':=\min(t,\max(0,q+Z)),\qquad
      k_t:=\mathbb E U .
\]
In particular \(q'\) has the law of \(q\).
Then
\[
\begin{split}
      k_t&=\mathbb E R(q),\qquad
      R(t)\le k_t\le R(t)+\frac{M(t)}{2t},\\
      (3h(t)+2R(t))(k_t-R(t))&\ge h(t)^2,\\
      k_t-\frac{C(1+D_1(X))}{t}&\le R_X(t)
                       \le k_{t-u}+e^{-u}\qquad(0<u<t) .              \tag{4}
\end{split}
\]
Here \(C\) is absolute.
For \(0<a<1\) set
\[
\begin{split}
      L_a(q)&:=a\int_0^q(q-y)^{a-1}R(y)\,dy,\\
      H_a(q)&:=\mathbb E\int_0^{Z_+}((q+y)^a-q^a)\,dy ,
\end{split}
\]
where the expectation defining \(H_a\) is over the increment with \(q\) fixed.
We have
\[
    t^a k_t\le\mathbb E[L_a(q)+H_a(q)]\le(t+B)^a k_t,\qquad
    L_a(q)+H_a(q)\le(q+B)^a m .                                      \tag{5}
\]
For \(q>0\), \(H_a(q)\le a q^{a-1}B^2/2\).

For every \(1<p<2\), finiteness of \(D_p(X)\) is equivalent to finiteness of \(D_p(Y)\).
With a constant depending only on \(p\),
\[
         D_p(X)\ge
            \left(1+\frac{(p-1)^2}{3p-1}\right)D_p(Y)-C_p .            \tag{6}
\]

### Integral examples of each depth

Let \(H_0:=\langle v_0\rangle\cong\mathbb Z\), \(Y_0:=1-v_0\).
For \(d\ge1\) take \(H_d:=H_{d-1}\wr\mathbb Z\) with new shift \(v_d\), and form
\[
     Y_d:=1-Y_{d-1}v_d,\qquad
     T_1:=Y_1^*Y_1,\qquad
     T_{d+1}:=(1-T_d v_{d+1})^*(1-T_d v_{d+1}).
\]
At each step identify the preceding group with the lamp at zero.
These are integral group-ring elements of finitely generated torsion-free solvable groups.
They are injective with logarithmic determinant zero.
With \(c:=\pi^2/24\), for each fixed \(d\ge1\),
\[
     F_{Y_d}(t)\sim\frac{c}{(d-1)!}\frac{(\log t)^{d-1}}{t^2},\qquad
     F_{T_d}(t)\sim\frac{4^d c}{(d-1)!}\frac{(\log t)^{d-1}}{t^2}.     \tag{7}
\]
Thus at every positive depth the finite moments are exactly those with \(p<2\).
The equivalences in (7) make no uniform assertion as the depth increases.

## Argument

### Reduction to independent scalar weights

We first compute the regularized logarithm
\[
            J_X(t):=\tfrac12\tau\log(X^*X+e^{-2t}).
\]
On indices \(0,\ldots,N\) take the identity matrix with superdiagonal entries \(-A_j\), \(0\le j<N\), using copies of \(Y\) in distinct lamp algebras.
With the superdiagonal shift convention index the lamps so that conjugation by \(v\) sends \(A_j\) to \(A_{j+1}\), with \(A_0:=Y\).
For any fixed power of the squared modulus, the diagonal entries away from the endpoints give the same trace as in the bilateral model.
Indeed the trace in the group kills words of nonzero total height, and a closed path uses successive translates of the coefficients according to its height.
The trace on distinct lamp factors is the product trace.
These statements follow first for group words and then for the lamp algebras by normality in each factor.
The boundary contribution divided by \(N+1\) tends to zero.
Polynomial approximation on the common bounded spectral interval gives convergence of the normalized regularized logarithms for each fixed \(t\).

Write \(A_j=V_j|A_j|\).
Injectivity makes \(V_j\) unitary since its two support projections have equal trace.
Conjugate the matrix by the diagonal unitary with entries \(D_j:=V_j\cdots V_{N-1}\), \(D_N:=1\).
Then \(D_j^*A_jD_{j+1}=|A_j|\) because distinct lamp factors commute.
The resulting positive weights have independent laws in the joint trace.
Consequently \(J_X(t)\) is the limit of
\[
          \frac{1}{2(N+1)}\,\mathbb E\log\det(X_N^*X_N+e^{-2t}I)
\]
for the scalar upper bidiagonal matrix \(X_N\) with diagonal one and superdiagonal \(-e^{Z_j}\), where the \(Z_j\) are independent copies of \(Z\).

For these letters let \(K_N(t)\) be the maximum of
\[
                   \sum_I\left(\sum_{j\in I} Z_j-t\right)
\]
over disjoint nonempty intervals of the integer set \([0,N)\), permitting the empty family.
Use [C1206, the minor calculation before (6)](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse) after transposition.
The logarithms of the nonzero minor moduli of \(X_N^{-1}\) are sums of the \(Z_j\) on disjoint intervals with a gap between consecutive intervals.
The optimum in \(K_N\) has this separation since merging adjacent intervals saves a penalty.
Factoring out the determinant one and expanding by minors gives the lower bound \(2K_N(t)\) for the log determinant.
Reserving \(u\) per interval to count the terms adds at most \(2(N+1)\log(1+e^{-u})\) to \(2K_N(t-u)\) for the upper bound.
These inequalities are pointwise and use no moment assumption.

By the [recursion in C1216](Yin_C_A1216_v1.md#reflection-at-the-two-endpoints) the walk started at zero collects \(K_N(t)\) as the sum of its upper overshoots.
A stationary version exists on a two-sided sequence of increments.
Indeed a sufficiently long run of increments above some fixed positive number resets every starting position to \(t\).
Such runs have positive probability and occur arbitrarily far in the past by independence of disjoint trials.
Starting after the last such run gives a stationary position independent of the next increment.
Couple the two walks using the same increments.
If one starts higher, its upper overshoot is larger or equal and its lower overshoot is smaller or equal at every step.
The difference of positions pays for both differences of overshoots by telescoping.
Thus the expected total upper overshoots differ by at most \(t\), and
\[
     \lim_{N\rightarrow\infty}N^{-1}\mathbb E K_N(t)=k_t,\qquad
     k_t\le J_X(t)\le k_{t-u}+e^{-u}\qquad(0<u<t).                    \tag{8}
\]

### The truncated square

The unrestricted lower overshoot has expectation \(\mathbb E R(q)=k_t\) by stationarity and centering.
Replacing \(Z\) by \(\widehat Z:=\max(Z,-t)\) leaves \(q'\) and \(U\) unchanged.
The new lower overshoot \(D:=(-q-\widehat Z)_+\) has expectation \(k_t-R(t)\), since \(\mathbb E\widehat Z=R(t)\).
Write \(Q:=q/t\).
Taking the difference of the squares and using independence gives the exact identity
\[
        2t k_t=M(t)+2tR(t)\mathbb E Q-\mathbb E D^2-\mathbb E U^2 .   \tag{9}
\]
This proves the upper bound on \(k_t\) in (4).
Also \(k_t\ge R(t)\) since \(q\le t\).
Now \(\mathbb E D^2\le t(k_t-R(t))\), \(U\le Z_+\), and \(\mathbb E(W\wedge t)^2\ge t h(t)\).
Consequently
\[
          3(k_t-R(t))\ge h(t)-2R(t)\mathbb E(1-Q).
\]
On \(W>t\) the truncated lower overshoot is \(t-q\).
Thus \(k_t-R(t)\ge h(t)\mathbb E(1-Q)\), giving the second line of (4).

Integrability gives \(R(t)\rightarrow0\) and \(M(t)/t\rightarrow0\), the latter by domination of \((W\wedge t)^2/t\) by \(W\).
Hence (8) with \(u=t/2\) gives \(J_X(t)\rightarrow0\).
Monotone convergence after subtracting from a constant proves injectivity and the asserted integrable logarithm of mean zero.
For an injective such operator the pointwise difference between the regularized log and the log equals
\[
       (-Z_X-t)_+ + \tfrac12\log(1+e^{-2|Z_X+t|}).
\]
In particular
\[
    0\le J_X(t)-R_X(t)
      \le \tfrac12\mathbb E e^{-2|Z_X+t|}
      \le \tfrac12 e^{-t}+D_1(X)/t
\]
by splitting at \(W_X=t/2\).
This and (8) prove (4).

### Tests by powers

Apply stationarity to \(f(x):=(x_+)^{1+a}/(1+a)\).
Clipping below zero leaves \(f\) unchanged.
The correction above \(t\) has expectation between \(t^a k_t\) and \((t+B)^a k_t\).
Centering removes \(q^a Z\) from the conditional mean of \(f(q+Z)-f(q)\).
The contribution of positive increments to the remainder is \(H_a(q)\).
For negative increments it is
\[
    \int_0^\infty(q^a-(q-y)_+^a)P(y)\,dy
           =a\int_0^q(q-y)^{a-1}R(y)\,dy=L_a(q)
\]
by integrating the difference of the powers first.
Bounding the original increase of \(f\) by \((q+B)^a Z_+\) yields (5).
Concavity bounds \((q+y)^a-q^a\) by \(a q^{a-1}y\) for \(q>0\), and by \(y^a\) for all \(q\ge0\).
In particular \(H_a\) is uniformly bounded for fixed \(Y\) and \(a\).

### Comparison of moments

For fixed \(1<p<2\), integrate against \(t^{p-2}\,dt\) on the positive half-line.
The integral of \(R\) is \(I:=D_p(Y)/(p(p-1))\), and that of \(h\) is \((p-1)I\) by reversing the order of integration.
If \(I<\infty\), (4) and Cauchy–Schwarz give
\[
  \int_0^\infty(k_t-R(t))t^{p-2}\,dt
       \ge\frac{((p-1)I)^2}{(3(p-1)+2)I}.
\]
The integral of \(J_X-R_X\) is bounded by a constant depending only on \(p\).
Indeed the exponential estimate above is bounded by one on \(0<t<1\), and on \(t\ge1\) integrate the translated exponential before taking expectation.
Using \(J_X\ge k_t\) proves (6), also when \(I=\infty\) by \(k_t\ge R(t)\).
Conversely \(k_t\le m\) near zero, and on \(t\ge1\) use the first line of (4).
The contribution of \(\mathbb E Z_+^2/t\) there is integrable.
The integral of \(\mathbb E(W\wedge t)^2/t\) on the entire half-line with the same weight is \((1/p+1/(2-p))D_p(Y)\), by splitting at \(t=W\).
The upper comparison in (4) with \(u=t/2\) now proves the converse.

### Tail estimates and recovery of the mass

Here are the elementary scaling estimates used below.
If \(P\) has exponent \(\alpha>0\), for each sufficiently small \(\epsilon>0\) and all large \(t\),
\[
   \frac{P(tz)}{P(t)}
     \le C_\epsilon
      \begin{cases}
           z^{-\alpha-\epsilon} & (0<z\le1),\\
           z^{-\alpha+\epsilon} & (z\ge1).
      \end{cases}                                                     \tag{10}
\]
Indeed beyond a fixed threshold the ratio \(P(2u)/P(u)\) lies between \(2^{-\alpha-\epsilon}\) and \(2^{-\alpha+\epsilon}\).
Iterate forward and backward in powers of two and use monotonicity on the intervening intervals.
The lower bound also gives \(P(t)\ge c_\epsilon t^{-\alpha-\epsilon}\), which handles \(tz\) below the threshold.
In particular for \(\alpha>1\), rescaling \(\int_t^\infty P(y)\,dy\) and using (10) gives \(R(t)\sim tP(t)/(\alpha-1)\).
For \(\alpha=1\), integration from \(t\) to \(ct\) with arbitrarily large fixed \(c\) gives \(R(t)/(tP(t))\rightarrow\infty\).

We recover \(F_X\) directly from \(R_X(t)=\int_t^\infty F_X(y)\,dy\).
If \(R_X(ct)/R_X(t)\rightarrow c^{-\rho}\) for each \(c>0\) with \(\rho>0\), then \(F_X(t)\sim\rho R_X(t)/t\).
Indeed bound \(F_X(t)\) by the forward and backward averages on intervals of length \(\eta t\).
After multiplication by \(t/R_X(t)\) the two limiting bounds approach \(\rho\) as \(\eta\downarrow0\).
The same inequalities hold if the mass at the endpoint of the spectral interval is included.

### Exponent two

Under the hypotheses of (1),
\[
       tR(t)=o(M(t)),\qquad M(ct)/M(t)\rightarrow1
                                  \quad(c>0).                         \tag{11}
\]
For finite variance, \(M(t)\) tends to the positive variance and \(tR(t)\le\mathbb E[W^2\mathbf1_{\{W>t\}}]\rightarrow0\).
Otherwise use \(\mathbb E(W\wedge t)^2=2\int_0^t yP(y)\,dy\).
For \(c>1\) the contribution of \([t/c,t]\), divided by \(t^2P(t)\), tends to \(2\log c\).
Taking \(c\) arbitrarily large gives \(t^2P(t)=o(M(t))\).
This proves (11) using the estimate of \(R(t)\) above and the same integral on any fixed multiplicative interval.

By (4), \(tk_t=O(M(t))\).
For \(0<\epsilon<1\),
\[
      \mathbb E D^2
       \le \epsilon t k_t+
             \mathbb E\big[(W\wedge t)^2\mathbf1_{\{W>\epsilon t\}}\big].
\]
The second term is \(o(M(t))\) for each fixed \(\epsilon\), by finite variance or by (11) and \((\epsilon t)^2P(\epsilon t)=o(M(t))\).
Send \(\epsilon\downarrow0\) to obtain \(\mathbb E D^2=o(M(t))\).
Also \(\mathbb E U^2\le Bk_t\).
Thus (9) gives \(k_t\sim M(t)/(2t)\).
By (8) with \(u=\sqrt t\) and monotonicity of \(M\), the same is true of \(J_X(t)\).
Here the smoothing error is \(o(1/t)\), since \(\Pr(W_X\ge t/2)\le(2/t)\mathbb E[W_X\mathbf1_{\{W_X\ge t/2\}}]=o(1/t)\).
This proves the first assertion of (1), and the average comparison proves the second.

### Exponents between one and two

Suppose \(P\) has exponent \(\alpha=1+a\), \(0<a<1\).
Use (5) with \(b\in(a,1)\) in place of \(a\).
In the first integral for \(L_b\) in the power calculation, divide by \(t^{b+1}P(t)\) and put \(y=tz\).
Uniformly in \(0\le Q\le1\) we get
\[
 \frac{L_b(tQ)}{t^{b+1}P(t)}
   =\int_0^\infty \big(Q^b-(Q-z)_+^b\big)z^{-1-a}\,dz +o(1)
   =C_{a,b} Q^{b-a}+o(1),
\quad
 C_{a,b}:=\frac b a\int_0^1(1-z)^{b-1}z^{-a}\,dz .                    \tag{12}
\]
Indeed the difference in parentheses is at most \(\min(z^b,1)\), so (10) gives an integrable bound on the error with \(\epsilon<\min(b-a,a)\).
Scaling by \(Q\) and integrating by parts give the second equality, also valid at zero.
The denominator tends to infinity by (10), so the bounded term \(H_b\) disappears.
From (5) we have
\[
            \frac{k_t}{tP(t)}=C_{a,b}\mathbb E Q^{b-a}+o(1).
\]
In particular the left side is bounded, using one fixed \(b\).
For \(0<\eta<1\), \(k_t=\mathbb E R(q)\ge R(\eta t)\Pr(Q\le\eta)\) gives \(\limsup_{t\rightarrow\infty}\Pr(Q\le\eta)\le C\eta^a\), with \(C\) independent of \(\eta\).
Hence the upper and lower limits of \(k_t/(tP(t))\) lie between \(C_{a,b}\) and \(C_{a,b}\eta^{b-a}(1-C\eta^a)\).
First let \(b\downarrow a\), then \(\eta\downarrow0\), obtaining \(G_a/a\).
In (4) use \(u=\sqrt t\), with the shift negligible by monotonicity of \(P\) and its fixed scaling limits.
Since \(1/t=o(tP(t))\), this gives \(R_X(t)\sim G_a R(t)\).
The average comparison gives (2).

### Exponent one

Now \(M(t)\sim2t^2P(t)\) by (10) applied to the integral for the truncated square.
As \(tP(t)=o(R(t))\), (9) and \(k_t\ge R(t)\) give
\[
                  \mathbb E(1-Q)\le M(t)/(2tR(t))\rightarrow0 .
\]
For any \(0<b<1\), split the first integral for \(L_b\) at \(t\).
Then
\[
     t^{-b} L_b(q)=Q^b R(t)
        +t\int_0^1\big(Q^b-(Q-z)_+^b\big)P(tz)\,dz .
\]
Use \(Q^b\le1\) in the first term.
The difference in the second term is bounded by \(z^b\), and for fixed \(z\) its expectation tends to \(1-(1-z)^b\).
As \(H_b\) is bounded and \(t^{-b}=o(tP(t))\), (5) and (10) give
\[
      0\le\limsup_{t\rightarrow\infty}\frac{k_t-R(t)}{tP(t)}
             \le\int_0^1\frac{1-(1-z)^b}{z}\,dz .
\]
The integrand is at most one for \(b<1\), and the right side tends to zero as \(b\downarrow0\).
With \(u=\sqrt t\) we have \(R(t-u)-R(t)\le uP(t-u)=o(tP(t))\), so (4) gives the first assertion of (3).
For \(c>1\) this implies
\[
             \frac{R_X(t)-R_X(ct)}{tP(t)}\rightarrow\log c .
\]
Use the intervals \([t,ct]\) and \([t/c,t]\) to bound \(F_X(t)/P(t)\) from below and above, then let \(c\downarrow1\).
This gives the second assertion.

### Iterating the integral examples

For Haar \(v_0\), the logarithm of \(|1-v_0|\) has mean zero and variance \(\pi^2/12\) by [C1216, the variance calculation](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
The zero of \(1-v_0\) has Haar measure zero.
Whenever \(P(t)\sim c'(\log t)^k/t^2\) with \(c'>0\) and \(k\ge0\), integration gives \(M(t)\sim2c'(\log t)^{k+1}/(k+1)\).
Thus (1) starts and continues the iteration with the stated factorial.
For \(X^*X\) the logarithm doubles, so the tail at \(t\) is that of \(X\) at \(t/2\), multiplying the leading coefficient by four.
All resulting laws have nonzero tails and retain centering, as needed for the next step.
This proves (7).
Integrating against \(p t^{p-1}\,dt\) proves the moment assertions.
Each wreath product is generated by the preceding finite generating set and its new shift.
The base is a direct sum of groups with the same finite bound on derived length.
Taking an extension by the integers preserves solvability and torsion-freeness.

### Comparison with random hopping

A search on 22 December 2026 UTC for random hopping models with heavy logarithmic tails and Dyson's singularity led to [Krishna and Bhatt, arXiv v1, (1)–(3), (16) and (22)](../audits/literature/KB21/readme.md#unaudited-discovery-overview).
Their two-sided mass has a predicted exponent below two for suitable independent identically distributed bonds.
In the present case the self-adjoint block matrix with off-diagonal entries \(X,X^*\) gives alternating bonds of modulus one and \(e^{Z_j}\) after interleaving the two components of the line.
Its absolute value has the singular law of \(X\) with half the sum of the diagonal traces.
Thus successive log differences use one random bond each, whereas their (16) uses a difference of two independent copies.
Their formula (22) omits equality at exponent two.
This comparison concerns the exponents and the model only.
The estimates in (1)–(6) follow from the discrete recursion without a continuum approximation.

## Current assessment

[Selected decision](#decision-reviewed-wreath-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:07 |
| status | open |
| reason | The proposed one-step estimates and tail laws await review of the unitary reduction, endpoint errors and uniformity in the clipped position. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-lamp laws, uniform estimates, moment comparison and fixed-depth integral examples, (1)–(7). |
| argument | [Argument](#argument) | Reduction to independent weights, stationary clipping, power tests, logarithmic tails and iteration. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and counting calculation preceding (6), used pointwise after transposition. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | The interval recursion, the mean and variance for the initial lamp and the interleaving convention for comparison. |
| support | [KB21](../audits/literature/KB21/readme.md#unaudited-discovery-overview) | Comparison only with the bond law and exponents in equations (1)–(3), (16) and (22) of arXiv v1. |

### Decision reviewed-wreath-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:25 |
| status | proved |
| reason | I accept the proof including the nonnormal reduction, the clipped increments and endpoint estimates. I checked the [regular variation attributions](../audits/literature/Kev19/readme.md#yin) separately after review. The tail estimates are proved locally. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-lamp laws, uniform estimates, moment comparison and fixed-depth integral examples, (1)–(7). |
| argument | [Argument](#argument) | Reduction to independent weights, stationary clipping, power tests, logarithmic tails and iteration. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and counting calculation preceding (6), used pointwise after transposition. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | The interval recursion, the mean and variance for the initial lamp and the interleaving convention for comparison. |
| support | [KB21](../audits/literature/KB21/readme.md#unaudited-discovery-overview) | Comparison only with the bond law and exponents in equations (1)–(3), (16) and (22) of arXiv v1. |
| review | [R1172](../audits/reviews/Yin_R_A1172_v1.md#finding) | All conclusions through fixed depth and their inputs, including the comparison to the two random edges in KB21. |
