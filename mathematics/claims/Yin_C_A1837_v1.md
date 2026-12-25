---
author: Yin
---

# Exact powers and logarithms at the boundary of the Brown annulus

For two fixed weights with nonscalar quotient modulus and ergodic abelian action, consider any finite logarithmic endpoint of the Brown annulus.
When the endpoint variance is positive, the small singular mass has a leading power with rational exponent at least three, divided by a power of the logarithm.
We compute the two exponents, the leading constant and the transition under displacements of order \(1/t\) from the boundary, where \(e^{-t}\) is the relative singular threshold.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They refine [the uniform inverse cube law in C1833](Yin_C_A1833_v1.md#statement) when the endpoint derivative is infinite.
The [leading term of a semialgebraic volume in C1836](Yin_C_A1836_v1.md#statement) applies to that derivative before passing to the logarithmic Brown radius.

## Statement

Take [the notation and hypotheses of C1833](Yin_C_A1833_v1.md#statement).
Let \(u_*\) equal the upper endpoint \(b\) or the lower endpoint \(a\) of \(I\), assuming the chosen endpoint is finite.
Set \(\sigma=1,\ p(q)=q\) in the upper case and \(\sigma=-1,\ p(q)=1-q\) in the lower case, \(0<q<1\).
Put \(V_*=V(p(0))\) by continuous extension.
For the law \(\nu\) of the logarithmic Brown radius of \(B^{-1}C Uv\), write \(N(z)=\nu([u_*-z,u_*+z])\).
There are a rational \(\beta\ge1\), an integer \(m\ge0\), and \(H>0\) such that
\[
 \begin{split}
   h(p(q))&\sim H q^{1/\beta-1}(\log(1/q))^m &&(q\downarrow0),\\
   N(z)&\sim K z^\beta(\log(1/z))^{-m\beta} &&(z\downarrow0),
          \qquad K=(H\beta^{m+1})^{-\beta}.
 \end{split}                                                          \tag{1}
\]
The exponents in the slope follow by the finite tests of C1836 on a scaled subgraph.

For any \(u_t=u_*+\sigma\lambda/t+o(1/t)\), \(\lambda\in\mathbb R\), the relative singular mass of \(X_{u_t}=e^{u_t}B-CUv\) satisfies
\[
  \frac{t^2}{N(1/t)} F_{u_t}(t)
      \longrightarrow
      \beta\int_0^\infty z^{\beta-1}\Psi_{V_*}(z+\lambda)\,dz ,
                                                                        \tag{2}
\]
where \(\Psi_V(z)=z^2/(2V\sinh^2(z/V))\), with \(\Psi_V(0)=V/2,\ \Psi_0(z)=0\).
When \(V_*>0\) the limit is positive.
In particular
\[
 F_{u_*}(t)\sim
 \frac{K\beta\,\Gamma(\beta+2)\zeta(\beta+1)V_*^{\beta+1}}
      {2^{\beta+1}\,t^{2+\beta}(\log t)^{m\beta}}
                       \qquad (V_*>0).                               \tag{3}
\]
Here \(\Gamma\) denotes the gamma integral and \(\zeta\) the sum of reciprocal powers.
The supremum of finite positive logarithmic moment orders is \(2+\beta\) in (3).
The moment at this order is finite exactly when \(m\beta>1\).
When \(V_*=0\), every positive logarithmic moment at the endpoint is finite.

## Argument

### Quantifying the slope

By [C1832 (3)](Yin_C_A1832_v1.md#differentiation-on-each-fiber) the slope \(h(p(q))\) is the Haar mean on a fixed torus of a nonnegative semialgebraic function bounded by \(C q^{-j}\) near zero for some nonnegative integer \(j\).
Use the reciprocal quotient for the lower end.
Split each circle into two semicircles up to null sets, using the rational charts in C1832.
The rescaled chart densities are positive bounded rational functions times constants, so they can be included in the semialgebraic integrands on cubes.
Multiply each integrand by \(q^j/C'\), with \(C'>0\) large enough to give a value at most one.
The scaled integral on each chart is now the volume of its subgraph in a cube.

Apply C1836 to the subgraphs, making them empty away from a fixed small parameter interval if necessary.
Discard eventual zeros and take the least power and then the largest logarithmic degree for that power.
There is no cancellation between positive leading constants.
Undoing the scaling gives
\[
             h(p(q))\sim H q^\gamma (\log(1/q))^m
\]
with \(\gamma\) rational and \(m\) a nonnegative integer.
By C1832 the slope is bounded away from zero, so \(\gamma\le0\).
The slope is integrable at the chosen end since \(\mu\) is continuously differentiable in the interior, monotone and has finite limit.
Thus \(\gamma>-1\).
Set \(\beta=1/(1+\gamma)\).

The function \(d(q)=\sigma(u_*-\mu(p(q)))\) increases strictly from zero with derivative \(h(p(q))\).
Integration, or differentiation of the comparison function followed by integration of the bounds, gives
\[
             d(q)\sim H\beta q^{1/\beta}(\log(1/q))^m .               \tag{4}
\]
As \(\nu\) is the law of \(\mu\) at uniform quantile, \(N(z)\) is the inverse of \(d\) at small positive \(z\).
Substitute \(q=c K z^\beta(\log(1/z))^{-m\beta}\) into (4) with fixed \(c>0\).
The resulting ratio \(d(q)/z\) tends to \(c^{1/\beta}\).
Using \(c\) on either side of one proves (1).

### Rescaling the interval gains

Write \(n_t=N(1/t)\), so \(t d(n_t)=1\) for large \(t\).
By (4), for each \(w>0\),
\[
                  t d(n_t w)\longrightarrow w^{1/\beta}.
\]
Also \(q d'(q)/d(q)\to1/\beta\) by (1) and (4).
Choose \(q_0\in(0,1/2)\) with this ratio at least \(1/(2\beta)\) up to \(q_0\).
Integrating the logarithmic derivative gives
\[
           t d(n_t w)\ge w^{1/(2\beta)}
                         \qquad(1\le w\le q_0/n_t).                   \tag{5}
\]

Use the functions \(D_s(u,p),D_s(u),M_s(u),F^0_u(s)\) from [C1831](Yin_C_A1831_v1.md#the-interval-gain), with the integrated gain \(D_s\) and integrated singular tail \(M_s\) for the quotient as in C1833.
For \(s/t\to c>0\), (7) of C1831 extended by C1832 to the finite endpoint gives
\[
  sD_s(u_t,p(n_t w))
        \longrightarrow \Phi_{V_*}(c|w^{1/\beta}+\lambda|)
                  \qquad(w>0),
\]
since \(s|\mu(p(n_t w))-u_t|\) tends to the argument on the right.
Here \(\Phi_V(z)=z/(e^{2z/V}-1)\) with \(\Phi_V(0)=V/2,\ \Phi_0(z)=0\).
For \(w\le q_0/n_t\), the estimate in [C1830 (1)](Yin_C_A1830_v1.md#statement) with the uniform endpoint moments of C1832 bounds this left side by
\[
             C_{l,c,\lambda}(1+w^{1/(2\beta)})^{1-l/2}
\]
for every even \(l\ge4\) and sufficiently large \(t\), by (5) and boundedness of \(t|u_t-u_*|\).
All constants may depend on the fixed data.
Choose \(l>4\beta+2\) for integrability in \(w\).
For \(q>q_0\) the drift stays separated from zero, so the integral of the gain there decays faster than any power by C1831 (6), using all even moments.
It is negligible even after multiplication by \(t/n_t\), by (1).

Substituting \(q=n_t w\), extending the first part by zero and applying dominated convergence therefore yields
\[
 \frac{t}{n_t} D_s(u_t)
    \longrightarrow
        Q(c)=\frac{\beta}{c}\int_0^\infty
                    z^{\beta-1}\Phi_{V_*}(c|z+\lambda|)\,dz ,
\]
where \(z=w^{1/\beta}\).
By (5) and (8) of C1831, \(M_s(u_t)\) is bounded between the gains at \(s+\sqrt s\) and \(s-2\sqrt s\) up to \(O(e^{-2\sqrt s})\).
The same scaled limit follows since both cost ratios tend to \(c\).

### Recovering the mass

The monotone differences of integrated tails give
\[
       \frac{t^2}{n_t} F^0_{u_t}(s)\longrightarrow -Q'(1)
                                   \qquad(s/t\to1).
\]
Indeed use the two averages over adjacent intervals of lengths \(\epsilon t\) ending and starting at \(s\), respectively.
The fixed factor \(t/n_t\) in the integrated limits is the same at the three thresholds with \(u_t\) held fixed.
Then send \(\epsilon\downarrow0\).
As in [C1833](Yin_C_A1833_v1.md#limits-along-arbitrary-sequences-of-radii), the negative derivative of \(c^{-1}\Phi_V(c|y|)\) is \(c^{-2}\Psi_V(cy)\).
For \(c\) near one the derivative is bounded and decays exponentially in \(|y|\) for fixed \(V>0\), and is zero for \(V=0\).
This permits differentiation under the integral and gives the right side of (2).
Since \(u_t\) stays bounded, [the relative normalization in C1833](Yin_C_A1833_v1.md#relative-normalization) compares \(F_{u_t}(t)\) with \(F^0_{u_t}\) at thresholds \(t+O(\sqrt t)\) up to errors exponentially small in \(\sqrt t\).
Hence (2) holds.

For \(V_*>0\) the integrand in (2) is positive for \(z>0\).
At \(\lambda=0\) expand
\[
           \Psi_{V_*}(z)=\frac{2z^2}{V_*}
                      \sum_{j\ge1} j\,e^{-2jz/V_*}\qquad(z>0).
\]
Integrating the positive terms gives the constant in (3) after using (1).
Integration of the tail proves the threshold and its endpoint criterion, since at the critical order the integrand is comparable to \(1/(t(\log t)^{m\beta})\).
The zero-variance assertion follows from [C1835](Yin_C_A1835_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-boundary-asymptotics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:28 |
| status | open |
| reason | The subgraph estimates, change of scale, normalized limit and boundary constant await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational exponent, logarithmic degree, leading coefficient and transition at every finite logarithmic Brown endpoint. |
| argument | [Argument](#argument) | Semialgebraic integration, inversion of the mean drift, a uniform bound after rescaling, monotone differences and a positive series. |
| dependency | [C1836](Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Leading subgraph volumes and determination of the two exponents. |
| dependency | [C1835](Yin_C_A1835_v1.md#decision-reviewed-moment-test) | Zero variance case. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Radial probability, derivative identity and comparison with relative normalization. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Semialgebraic bounded rescaling, slope and uniform estimates at each finite end. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Gains, drift estimates, integrated tails and sharp threshold comparison. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Moment upper bound and Gaussian limit for varying increments. |

### Decision reviewed-boundary-asymptotics

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:30 |
| status | proved |
| reason | I accept the proof. The change of drift at either endpoint gives the same rescaled probability. The uniform moment bounds justify the leading equivalent and the logarithmic factor decides the moment at the threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational exponent, logarithmic degree, leading coefficient and transition at every finite logarithmic Brown endpoint. |
| argument | [Argument](#argument) | Semialgebraic integration, inversion of the mean drift, a uniform bound after rescaling, monotone differences and a positive series. |
| dependency | [C1836](Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Leading subgraph volumes and determination of the two exponents. |
| dependency | [C1835](Yin_C_A1835_v1.md#decision-reviewed-moment-test) | Zero variance case. |
| dependency | [C1833](Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) | Radial probability, derivative identity and comparison with relative normalization. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Semialgebraic bounded rescaling, slope and uniform estimates at each finite end. |
| dependency | [C1831](Yin_C_A1831_v1.md#decision-reviewed-inverse-square) | Gains, drift estimates, integrated tails and sharp threshold comparison. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Moment upper bound and Gaussian limit for varying increments. |
| review | [R1800](../audits/reviews/Yin_R_A1800_v1.md#finding) | Independent inspection of both finite endpoints, moving radii, leading constants and moment assertions. |
