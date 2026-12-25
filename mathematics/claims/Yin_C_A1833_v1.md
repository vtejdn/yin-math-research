---
author: Yin
---

# An inverse cube law for small singular values across the Brown annulus

For two nonzero free polynomial weights with ergodic abelian action suppose the modulus of their quotient is nonscalar on a set of positive measure.
Then the singular mass below \(e^{-t}\) after coefficient normalization is \(O(t^{-3})\) uniformly over all relative scalings of the two weights.
In the interior the leading coefficient is a product of the Brown density of the translating operator and the squared asymptotic variance of a scalar observable, with an explicit radial factor.
There is a transition on a logarithmic radius scale of \(1/t\) at each finite logarithmic endpoint.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the interval gains at individual quantiles in C1831](Yin_C_A1831_v1.md#the-interval-gain) and [the endpoint slopes of C1832](Yin_C_A1832_v1.md#statement).
For the Brown formula in the bounded case compare [C1822](Yin_C_A1822_v1.md#statement).

## Statement

Take [the fixed weights and hypotheses of C1832](Yin_C_A1832_v1.md#statement), including ergodicity and nonscalar modulus on a set of positive measure.
Write
\[
  X_u=e^u B-CUv,\quad D=B^{-1}C Uv,\quad
  F_u(t)=\tau\mathbf1_{[0,b_u e^{-t}]}(|X_u|),
\]
where \(u\in\mathbb R\) and \(b_u\) is the largest coefficient modulus of \(X_u\).
For \(0<p<1\) let \(\mu(p)\) be the mean logarithmic quantile of \(B^{-1}C\), \(V(p)\) its asymptotic variance along the action and \(h(p)=-\mu'(p)>0\).
Let \(I=(a,b)=(\mu(1-),\mu(0+))\), with possibly infinite endpoints, and let \(P:I\to(0,1)\) be the inverse of \(\mu\).
Put
\[
  \Psi_V(z)=\frac{z^2}{2V\sinh^2(z/V)},\qquad
  \Psi_V(0)=V/2,\qquad \Psi_0(z)=0 .
\]
Then, with an error tending to zero uniformly in \(u\),
\[
 t^3 F_u(t)=
       \int_{\{z:\ u+z/t\in I\}}
       \frac{\Psi_{V(P(u+z/t))}(z)}{h(P(u+z/t))}\,dz + o(1).          \tag{1}
\]
In particular \(\sup_{u\in\mathbb R,\,t\ge1}t^3 F_u(t)<\infty\), with a bound allowed to depend on the weights and action.
The consequences for fixed \(u\) are as follows.

* The Brown probability of \(D\) is rotation invariant and gives full mass to the annulus \(\log r\in I\).
  Denote its density relative to plane area there by \(\rho\).
  For \(u=\log r\in I,\ p=P(u)\),
  \[
       \rho(r)=\frac1{2\pi r^2 h(p)},\qquad
       \lim_{t\to\infty} t^3 F_u(t)
         =\frac{\pi^2 V(p)^2}{6h(p)}
         =\frac{\pi^3}3 r^2\rho(r)V(p)^2 .                            \tag{2}
  \]
* At \(u=b<\infty\) use half the first limiting expression in (2) with \(p=0\) and its one-sided values.
  More generally for \(u_t=b+\lambda/t+o(1/t)\), \(\lambda\in\mathbb R\),
  \[
        t^3 F_{u_t}(t)\longrightarrow
              \frac1{h(0+)}\int_{-\infty}^{-\lambda}\Psi_{V(0)}(z)\,dz .
  \]
  At \(a>-\infty\) and \(u_t=a+\lambda/t+o(1/t)\) use \(p=1\) and integrate from \(-\lambda\) to \(+\infty\).
  At either endpoint take the reciprocal of an infinite slope to be zero.
* If \({\rm dist}(u,I)\ge\epsilon>0\), then \(F_u(t)=O_{\epsilon,k}(t^{-k})\) for every \(k>0\), uniformly over those \(u\) for fixed weights and action.

For an integral example take \(H=\mathbb Z^{(\mathbb Z)}\) with the bilateral shift, \(x\) its lamp at the origin and \(v_1,v_2\) independent free generators in the direct factor.
For
\[
            X=1-(1-x)U(v_1+v_2)
\]
we have \(\lim_{t\to\infty}t^3\tau\mathbf1_{[0,e^{-t}]}(|X|)=\pi^6/972\).
Its negative logarithmic moments of positive order are finite exactly below order three.

## Argument

### The radial parameter

By [C1824](Yin_C_A1824_v1.md#statement), \(D\) and its inverse have integrable positive logarithm in singular distribution.
The trace is invariant under a phase change on \(U\), by the cyclic quotient.
For \(\log|z|=u\), apply C1824 to \(I-e^{-u}D\), factoring out the scalar, to get
\[
             \tau\log|zI-D|=\int_0^1\max(u,\mu(p))\,dp .
\]
This uses ergodicity for the invariant conditional means.
At zero the formula with \(u=-\infty\) follows from the mean identity there and multiplication by a unitary.
Thus the Brown probability has the law of \(\exp\mu(p)\) times an independent uniform phase, with \(p\) uniform on \((0,1)\).
Indeed this probability has integrable absolute logarithm of the radius and the stated potential by the circular mean of the logarithm.
Use [Haagerup and Schultz, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#hs07-u002) for uniqueness.
The change of variables \(y=\mu(p)\) has density \(1/h(P(y))\) for \(y\in I\) by C1832, proving the density in (2).

### An integrable bound in logarithmic radius

Use \(D_s(u,p),D_s(u),J_s(u),M_s(u),Y_u=I-e^{-u}D\) and \(F^0_u(s)\) from [C1831 (5)–(8)](Yin_C_A1831_v1.md#the-interval-gain).
Thus \(D_s(u,p)\) denotes the gain per site at cost \(s\) with mean increment \(-|\mu(p)-u|\), \(D_s(u)\) is its integral in \(p\) and \(M_s(u)\) is the integrated singular tail of \(Y_u\) above logarithmic threshold \(s\).
Write
\[
  L(p)=1+\mathbf1_{\{b=+\infty\}}|\log p|
        +\mathbf1_{\{a=-\infty\}}|\log(1-p)|.
\]
For every finite \(m\ge0\),
\[
         \sup_{0<p<1}\frac{L(p)^m}{h(p)}<\infty,\qquad
                   V(p)\le C L(p)^2 .                                \tag{3}
\]
The ratio tends to zero at an end corresponding to infinite logarithmic radius in absolute value.
These assertions follow from the positive slope, the lower bounds near infinite ends in C1832, and the moment and covariance estimates of C1831, using C1832 for uniformity at finite ends.

For each even \(q\ge4\), (6) of C1831 holds with this \(L(p)\) in place of its original logarithmic factor and constants depending on the fixed data.
Indeed at any end with finite mean use the uniform moment hypothesis proved in C1832 and apply [C1830 (1)](Yin_C_A1830_v1.md#statement).
In the same way (7) of C1831 holds up to each such end.
Thus for \(s/t\) in a compact subinterval of \((0,\infty)\), putting \(z=t(\mu(p)-u)\), we have
\[
  0\le \frac{sD_s(u,p)}{h(p)}
      \le C_q\frac{L(p)^q}{h(p)}(1+|z|)^{1-q/2}.                    \tag{4}
\]
The right side is bounded by an integrable function of \(z\) for \(q>4\).
The same bound with an adjusted constant holds for
\(\Psi_{V(p)}(z)/h(p)\) and \(\Phi_{V(p)}(|z|)/h(p)\), where \(\Phi\) is the limiting gain of C1830.
Indeed both functions at \(V>0\) are \(V\) times a function of \(z/V\) bounded by every inverse polynomial at infinity and bounded near zero.
Use \(V\le C L(p)^2,\ L(p)\ge1\).
This domination also holds at arguments \(c z\) for \(c\) in any compact interval of positive numbers.

### Limits along arbitrary sequences of radii

Take any sequence \(t\to\infty\), \(u=u_t\) arbitrary.
Pass to a subsequence so that \(u\) and both endpoints of the intervals \(E_t=t(I-u)\) have extended limits.
Their indicators tend almost everywhere to that of an interval \(E\), allowing the empty set and the whole line.
If \(u\to u_*\in\mathbb R\) and \(E\) has positive length, then \(u_*\in\overline I\) and for each fixed interior point \(z\) of \(E\),
\[
         p_t=P(u+z/t)\longrightarrow p_*=P(u_*),
\]
using one-sided values at finite ends.
Write \(V_*=V(p_*)\) and \(h_*=h(p_*)\), also with one-sided values.

For \(s/t\to c>0\), changing variables gives
\[
 t^2D_s(u)=\frac{t}{s}\int_{E_t}\frac{sD_s(u,p_t)}{h(p_t)}\,dz
  \longrightarrow Q(c)=\frac1{c h_*}\int_E\Phi_{V_*}(c|z|)\,dz .       \tag{5}
\]
Here \(p_t\) in the integral is evaluated at \(z\).
The limit follows from (4), the varying-parameter limit in C1831 (7) with \(s|\mu(p_t)-u|\to c|z|\), and dominated convergence.
Use \(Q(c)=0\) when \(E\) is null or \(u\) tends to either infinity.
In the latter case each fixed \(z\) eventually inside \(E_t\) has \(p_t\) tending to an end with infinite absolute logarithmic radius, so (3) and (4) give vanishing.
By the same domination the integral on the right of (1) tends to
\[
           H_*=\frac1{h_*}\int_E\Psi_{V_*}(z)\,dz ,
\]
using zero in the same exceptional cases.

Take a displacement \(\sqrt{s}\) in C1831 (5) and (8).
Then \(M_s(u)\) is between \(D_{s+\sqrt s}(u)\) and \(D_{s-2\sqrt s}(u)\) up to exponentially small errors in \(\sqrt s\).
Thus \(t^2M_s(u)\to Q(c)\).
The derivative of \(c^{-1}\Phi_V(c|z|)\) in \(c\) is \(-c^{-2}\Psi_V(cz)\), also for zero arguments and variance zero.
The integral can be differentiated on compact positive \(c\)-intervals by the bounds after (4).
Since \(F^0_u\) is decreasing, comparison with the averages over \([s-\epsilon t,s]\) and \([s,s+\epsilon t]\), keeping \(u=u_t\) fixed, gives
\[
       \lim_{s/t\to1}t^3 F^0_u(s)=-Q'(1)=H_*                         \tag{6}
\]
along this subsequence by sending \(\epsilon\downarrow0\) after taking the two bounds in the limit.

### Relative normalization

If \(u\) stays bounded below, \(X_u=e^u B Y_u\) and \(e^{-u}b_u\) stays bounded above and away from zero.
With \(s=t-\log(e^{-u}b_u)\), the comparison in [C1831](Yin_C_A1831_v1.md#transfer-to-singular-values) gives
\[
 F^0_u(s+\log\|B\|)\le F_u(t)\le
              F^0_u(s-\sqrt t)+O(e^{-c_0\sqrt t})
\]
with \(c_0>0\) by [C1825 (3)](Yin_C_A1825_v1.md#each-weight-separately) for fixed \(B\).
Thus the limit in (6) also holds for \(t^3 F_u(t)\).
If \(u\to-\infty\), multiply \(X_u\) on the right by \(-(Uv)^{-1}\) and scale by \(e^{-u}\).
This preserves relative singular thresholds and interchanges the weights with parameter \(-u\to+\infty\), reversed action and free letter \(v^*\).
The reversed automorphism has the same periodic elements, and the new quotient is the inverse with nonscalar modulus in distribution on the same positive measure set.
Consequently (6) and the bounded-below comparison just proved for this pair give zero, as required.
This establishes (1), since failure of uniform convergence would persist on some sequence and contradict the proved subsequence limits.
The integrable bound after (4) gives the uniform bound on the leading integral.

If \({\rm dist}(u,I)\ge\epsilon\), the estimate in C1831 (6) with its original logarithmic factor gives \(D_s(u)\le C_{q,\epsilon}s^{-q/2}\) for arbitrarily large even \(q\) after integrating that factor to its \(q\)-th power.
The comparisons for \(M_s(u)\) and monotonicity then give any power for \(F^0_u(s)\).
For \(u\ge0\) use the preceding relative comparison, and for \(u<0\) reverse the pair.
Its interval is \(-I\) by C1832, so the distance is unchanged.

### Constants and example

For a fixed \(u\in I\) the limiting interval is the whole line.
At the indicated moving endpoints it is exactly the half-line in the statement.
For \(V>0\),
\[
      \int_{\mathbb R}\Psi_V(z)\,dz
         = V^2\int_0^\infty \frac{x^2}{\sinh^2 x}\,dx
         = V^2\sum_{n\ge1}\frac1{n^2}
         =\frac{\pi^2 V^2}{6}.
\]
Expand \(1/\sinh^2 x=4\sum_{n\ge1}n e^{-2nx}\) and use the Parseval evaluation recalled in [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
The zero-variance case is immediate.
This proves the limiting statements.

In the example use the free basis \(w=v_2v_1^{-1},\ v=v_1\) with inverse substitution \(v_1=v,\ v_2=wv\).
Thus \(B=1,\ C=(1-x)(1+w)\).
The shift has no periodic nonzero element and the free modulus is nonscalar almost everywhere.
For \(1+w\) alone the squared singular law is that of \(2+2\cos\theta\) with uniform angle.
The defining scale for the quantile satisfies
\[
             1-p=\int_{-\pi}^{\pi}
             \frac{s}{s+2+2\cos\theta}\frac{d\theta}{2\pi}
               =\sqrt{\frac{s}{s+4}},\qquad
             \frac{ps}{1-p}=\frac{4(1-p)}{2-p}.
\]
The integral follows by \(y=\tan(\theta/2)\).
The independent moving logarithms \(\log|1-x|\) have mean zero and variance \(\pi^2/12\) by C1216.
Thus \(\mu(p)=\tfrac12\log(4(1-p)/(2-p))\), \(P(0)=2/3,\ h(2/3)=9/8\), and \(V(p)=\pi^2/12\).
Formula (2) gives \(\pi^6/972\).
Integration of the tail proves the threshold for moments.

## Current assessment

[Selected decision](#decision-reviewed-inverse-cube)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:14 |
| status | open |
| reason | The sequential uniformity, endpoint and interior constants and the example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform inverse cube law over all relative scales, Brown density, boundary transition and an integral example. |
| argument | [Argument](#argument) | Changing variables to the logarithmic Brown radius, integrated tail limits on moving intervals, monotonicity and the two-generator calculation. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Slopes, finite-end block limits and derivative bounds at infinity. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Quantile gain limits, uniform bounds, normalization and spectral comparison. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Moment estimate for the gain and its Gaussian limit at a varying drift. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Single weight singular tail. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Logarithmic ring and potential formula for the quotient. |
| dependency | [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by logarithmic potential in Theorem 2.7. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Parseval constants and lamp variance. |
| support | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Bounded Brown formula for comparison. |

### Decision reviewed-inverse-cube

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:17 |
| status | proved |
| reason | I accept the proof. The reciprocal slope controls the quantile tails in logarithmic radius. The varying laws then give the uniform limit, with the two half-lines fixing the boundary constants and the integral example giving a positive coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform inverse cube law over all relative scales, Brown density, boundary transition and an integral example. |
| argument | [Argument](#argument) | Changing variables to the logarithmic Brown radius, integrated tail limits on moving intervals, monotonicity and the two-generator calculation. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Slopes, finite-end block limits and derivative bounds at infinity. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Quantile gain limits, uniform bounds, normalization and spectral comparison. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Moment estimate for the gain and its Gaussian limit at a varying drift. |
| dependency | [C1825](Yin_C_A1825_v1.md#decision-reviewed-free-weights) | Single weight singular tail. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Logarithmic ring and potential formula for the quotient. |
| dependency | [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by logarithmic potential in Theorem 2.7. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Parseval constants and lamp variance. |
| support | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Bounded Brown formula for comparison. |
| review | [R1796](../audits/reviews/Yin_R_A1796_v1.md#finding) | Independent inspection of the full statement, moving endpoints, comparison constants, Brown probability and integral example. |
