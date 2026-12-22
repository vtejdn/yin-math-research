---
author: Yin
---
# The loss rate of a centered reflected walk with asymmetric tails

For a centered walk confined to \([0,t]\), the upper loss in one step is the excess removed at \(t\).
Its stationary mean determines the leading correction to the logarithmic determinant in [C1220](Yin_C_A1220_v1.md#estimates-without-a-tail-assumption).
When both tails contribute, the coefficient can be computed without finding the stationary law.
Apply stationarity to the functions \(x\mapsto(x-y)_+\) and average the resulting equations against a beta density chosen to cancel the dependence on the position.

This is a project deduction for Yin in [A0006](../tasks/Yin_T_A0006_v2.md#contract), developed by a delegated researcher on 22 December 2026 UTC.
The compound Poisson case tests the coefficient printed in [Andersen, Asmussen, Glynn and Pihlsgård, Theorem 12.1(b), pp. 140–141](../literature/pdf/AAGP15.pdf#page=74).
The two beta factors in its numerator must exchange places in this case.
The [source inspection](../audits/literature/AAGP15/Yin_U001.md#aagp15-u001) gives the edition, normalization and scope of this comparison.

## Statement

Let \(Z\) be a real integrable random variable with mean zero.
Write
\[
   P_\pm(x):=\Pr(\pm Z>x),\qquad P(x):=P_+(x)+P_-(x),\qquad
   R_\pm(x):=\int_x^\infty P_\pm(y)\,dy\qquad (x\ge0).
\]
Assume that \(P\) is eventually positive and for some \(1<\alpha<2\) one has
\[
   \frac{P(tx)}{P(t)}\longrightarrow x^{-\alpha}\quad(x>0),\qquad
   \frac{P_\pm(t)}{P(t)}\longrightarrow c_\pm
                          \quad(t\rightarrow\infty).
\]
Take independent increments with this law.
For \(t>0\) each step replaces the position \(q\) by \(\min(t,\max(0,q+Z))\), with fresh increment \(Z\).
Let \(k_t:=\mathbb E(q+Z-t)_+\) under the stationary law.

Put \(a:=\alpha-1\), \(\beta:=c_+-c_-\) and
\[
 \rho:=\frac12+\frac{1}{\pi\alpha}
                 \arctan\big(\beta\tan(\pi\alpha/2)\big),\qquad
 u:=\alpha(1-\rho),\qquad v:=\alpha\rho .
\]
Use the principal arctangent and \(B(r,s):=\int_0^1 y^{r-1}(1-y)^{s-1}dy\).
Then
\[
 \lim_{t\rightarrow\infty}\frac{k_t}{tP(t)}
     =\gamma:=
        \frac{c_- B(2-u,u)+c_+ B(2-v,v)}
             {B(u,v)(\alpha-1)(2-\alpha)} .                             \tag{1}
\]
If one proportion is zero, \(\gamma=B(a,1-a)=\pi/\sin(\pi a)\).
Both endpoints are allowed regardless of whether the smaller tail eventually vanishes.

For a compound Poisson process with jump rate \(\lambda>0\), jump distribution as above and no motion between jumps, the stationary expected upper regulator per unit time is \(\lambda k_t\).
The Lévy measure tail \(\nu(\{z:|z|>t\})\) equals \(\lambda P(t)\).
Thus (1) is also the limit of the rate divided by \(t\nu(\{z:|z|>t\})\).
The same limits and proportions hold with non-strict tails.
For every asymmetric choice \(c_+\ne c_-\), the coefficient in (1) is strictly greater than the value obtained by interchanging \(u\) and \(v\) in its numerator.

## Argument

### Testing the position by positive parts

Independence gives arbitrarily long runs of increments above a fixed positive number with probability one in the two-sided past.
A long enough run sends every starting position to \(t\).
Starting there at the end of the last such run gives a stationary position independent of the next increment, and coupling by a common run gives uniqueness.
For a compound Poisson clock independent of the increments, the same law is stationary between jumps and at jump epochs.
Conditioning on the number of jumps in a unit interval gives the stated factor \(\lambda\).
The count of zero marks, if allowed, contributes no regulator and can be dropped.

Write \(Q:=q/t\).
For \(0\le y\le1\) test the walk by the function \(x\mapsto(x-ty)_+\).
Clipping below zero has no effect, and clipping above \(t\) removes exactly the upper overshoot.
If \(Q\ge y\), centering shows that the conditional mean change before clipping is \(R_-(t(Q-y))\).
If \(Q<y\), this change has mean \(R_+(t(y-Q))\).
Thus
\[
 k_t=\mathbb E\big[
   \mathbf1_{\{Q\ge y\}} R_-(t(Q-y))
     +\mathbf1_{\{Q<y\}} R_+(t(y-Q))\big].                            \tag{2}
\]
Here and below use each term only on its indicated domain.
The two expressions agree at equality.
In particular \(k_t=\mathbb E R_-(q)=\mathbb E R_+(t-q)\).

### Uniform averaging

For \(0<z\le1\) let \(K_{\pm,t}(z):=R_\pm(tz)/(tP(t))\).
For any sufficiently small \(\epsilon>0\),
\[
       K_{\pm,t}(z)\longrightarrow(c_\pm/a)z^{-a},\qquad
       0\le K_{\pm,t}(z)\le C_\epsilon z^{-a-\epsilon}                \tag{3}
\]
for fixed \(z\) in the limit and uniformly in \(z\) for the bound at large \(t\).
Indeed integrate \(P_\pm(tw)/P(t)\) from \(z\) to infinity.
The [dyadic bound of C1220 (10)](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) for \(P\) dominates the integrand by a constant times \(w^{-\alpha-\epsilon}\) below one and \(w^{-\alpha+\epsilon}\) above one.
Take \(\epsilon<a\).
Also for fixed \(0<\delta<1\) any possible atom at either endpoint \(\pm t\) is bounded by \(P((1-\delta)t)-P(t)\), which after division by \(P(t)\) has limit \((1-\delta)^{-\alpha}-1\).
Let \(\delta\downarrow0\) to see that tail conventions do not affect the limits.

Take any probability density \(w\) on \([0,1]\) belonging to \(L^r\) for some \(r>1\) with \(1-1/r>a\).
Integrate (2) against \(w(y)\,dy\).
With
\[
 J_w(x):=
       c_-\int_0^x(x-y)^{-a}w(y)\,dy
           +c_+\int_x^1(y-x)^{-a}w(y)\,dy ,
\]
we get
\[
               \frac{a k_t}{tP(t)}=\mathbb E J_w(Q)+o(1).             \tag{4}
\]
In fact choose \(a+\epsilon<1-1/r\).
By (3) the kernels converge in \(L^{r/(r-1)}(0,1)\).
Hölder's inequality bounds the error after averaging by the sum of the two error norms times \(a\|w\|_r\), uniformly in \(x=Q\).
In particular \(k_t=O(tP(t))\), already by taking \(w=1\).

### The two beta factors

First let \(0<c_+<1\).
Then \(u+v=1+a\), \(a<u,v<1\), and
\[
              \frac{c_-}{\sin(\pi u)}=\frac{c_+}{\sin(\pi v)} .
\]
Indeed put \(\theta:=\pi\alpha/2\), \(\phi:=\arctan(\beta\tan\theta)\).
Then \(\pi u=\theta-\phi\), \(\pi v=\theta+\phi\), with \(|\phi|<\pi-\theta\).
Their sines are respectively \(2c_-\sin\theta\cos\phi\) and \(2c_+\sin\theta\cos\phi\).
For \(0<z<1\) we use
\[
      B(z,1-z)=\int_0^\infty\frac{x^{z-1}}{1+x}\,dx
               =\frac{\pi}{\sin(\pi z)},
\]
by substitution and the [slit annulus calculation in F0261 v2](Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test).

Choose \(w(y):=y^{u-1}(1-y)^{v-1}/B(u,v)\) in (4), taking \(a<1-1/r<\min(u,v)\).
Before normalization denote the first integral without its coefficient by
\[
    A_{u,v}(x):=\int_0^x (x-y)^{-a}y^{u-1}(1-y)^{v-1}\,dy .
\]
Changing variables \(y=xz\) gives
\[
  A_{u,v}(x)=x^{u-a}\int_0^1
             (1-z)^{-a} z^{u-1}(1-xz)^{-(u-a)}\,dz .
\]
This is continuous through both endpoints by domination at \(x=1\), where the total exponent of \(1-z\) is \(-u>-1\).
It goes from zero to \(B(u,1-u)\).
Differentiating on compact subintervals of \((0,1)\) gives
\[
 \begin{split}
   A_{u,v}'(x)
      &=(u-a)x^{u-a-1}\int_0^1
           (1-z)^{-a}z^{u-1}(1-xz)^{-(u+1-a)}\,dz\\
      &=(u-a)B(u,1-a)\,x^{-v}(1-x)^{-u},
 \end{split}
\]
where the second line uses \(z\mapsto z(1-x)/(1-xz)\).
The other integral \(A_{v,u}(1-x)\) has derivative a negative constant times exactly the same function.
Thus the derivative of \(J_w\) is a constant multiple of \(x^{-v}(1-x)^{-u}\).
But its endpoint values agree, since
\[
       c_- B(u,1-u)=c_+ B(v,1-v).
\]
It follows that \(J_w\) is constant with this common numerator divided by \(B(u,v)\).
The elementary identity \(B(2-z,z)=(1-z)B(1-z,z)\) follows by integration by parts.
Using \((1-u)+(1-v)=1-a\) gives exactly (1) from (4).

### A vanishing tail proportion

If \(c_-=1\), then \(u=a,\ v=1\).
Use \(w(y):=b y^{b-1}\) for a fixed \(a<b<1\), so the integrability hypothesis of (4) holds.
We find
\[
          \frac{a k_t}{tP(t)}=b B(b,1-a)\mathbb E Q^{b-a}+o(1).
\]
For \(0<\delta<1\),
\[
            \Pr(Q\le\delta)\le\frac{k_t}{R_-(t\delta)}
\]
for all sufficiently large \(t\) by (2).
Thus \(\limsup_{t\rightarrow\infty}\Pr(Q\le\delta)\le C\delta^a\) by (3) and the upper bound after (4).
The expectation of \(Q^{b-a}\) is at most one, with lower limit at least \(\delta^{b-a}(1-C\delta^a)\).
Letting \(b\downarrow a\), then \(\delta\downarrow0\), gives the limit \(B(a,1-a)\) for \(k_t/(tP(t))\).
This is (1) at \(u=a,\ v=1\).
Replacing \(q\) by \(t-q\) and \(Z\) by \(-Z\) exchanges the two losses, which have equal expectations by stationarity and centering.
This handles \(c_+=1\).

### The printed coefficient and a compound Poisson example

The function \(B(2-z,z)=(1-z)\pi/\sin(\pi(1-z))\) is strictly decreasing on \(0<z\le1\), with value one at the right endpoint.
Indeed \(\sin w-w\cos w>0\) for \(0<w<\pi\) by differentiation.
When \(c_->c_+\) one has \(u<v\), and when \(c_-<c_+\) one has \(u>v\).
Consequently
\[
     (c_--c_+)\big[B(2-u,u)-B(2-v,v)\big]>0
\]
whenever the proportions differ.
This is the difference of the numerators in (1) and the [printed expression on p. 141](../literature/pdf/AAGP15.pdf#page=75).

For a rate-one example, assign masses on \((-\infty,-e)\) and \((e,\infty)\) by the respective absolute tails
\[
            x^{-3/2},\qquad x^{-3/2}/\log x\qquad(x\ge e).
\]
These two measures each have mass \(e^{-3/2}\).
Place the remaining mass \(1-2e^{-3/2}\) at
\[
     \frac{\displaystyle\int_e^\infty x^{-3/2}(1-1/\log x)\,dx}
          {1-2e^{-3/2}} .
\]
This centers the integrable jump by the tail integral formula, since the two contributions at the lower cutoff agree.
Both prescribed tails hold for the full law at sufficiently large \(x\).
Thus the two slowly varying functions in the source are eventually \(1/\log x\) and \(1\), in positive and negative order.
Here \(\alpha=3/2,\ \beta=-1,\ \rho=2/3,\ u=1/2,\ v=1\).
The printed coefficient is \(2\) and (1) gives \(\pi\).
This counterexample needs no convention allowing an eventually zero slowly varying function.

## Current assessment

[Selected decision](#decision-reviewed-asymmetric-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:15 |
| status | open |
| reason | The proposed correction requires review of the orientation of the two tails, the beta potential and the endpoint argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary discrete loss, compound Poisson normalization, endpoints and comparison of the two coefficients. |
| argument | [Argument](#argument) | Positive part identity, uniform kernel estimates, beta integral, one-sided limits and explicit test law. |
| dependency | [C1220](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | The dyadic bound (10) for a positive decreasing tail with a scaling exponent, applied to the total absolute tail. |
| dependency | [F0261 v2](Yin_C_F0261_v2.md#decision-reviewed) | The slit annulus integral for \(0<z<1\), used to evaluate \(B(z,1-z)\). |
| support | [AAGP15](../literature/pdf/AAGP15.pdf#page=74) | Theorem 12.1(b), (152) and the displayed coefficient on p. 141 as the object of comparison. |

### Decision reviewed-asymmetric-loss

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:25 |
| status | proved |
| reason | I accept the discrete limit, the rate conversion and the correction in the compound Poisson case. I checked the two orientations and the printed coefficient against the primary source and the [inspection of the chapter](../audits/literature/AAGP15/Yin_U001.md#aagp15-u001). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary discrete loss, compound Poisson normalization, endpoints and comparison of the two coefficients. |
| argument | [Argument](#argument) | Positive part identity, uniform kernel estimates, beta integral, one-sided limits and explicit test law. |
| dependency | [C1220](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | The dyadic bound (10) for a positive decreasing tail with a scaling exponent, applied to the total absolute tail. |
| dependency | [F0261 v2](Yin_C_F0261_v2.md#decision-reviewed) | The slit annulus integral for \(0<z<1\), used to evaluate \(B(z,1-z)\). |
| support | [AAGP15](../literature/pdf/AAGP15.pdf#page=74) | Theorem 12.1(b), (152) and the displayed coefficient on p. 141 as the object of comparison. |
| review | [R1174](../audits/reviews/Yin_R_A1174_v1.md#finding) | Upper and lower tails, endpoint constants, exact rate and comparison, including the related source finding. |
