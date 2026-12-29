---
author: Yin
---

# A sharp logarithmic estimate for free sums and the strict conditional threshold for products

I obtained this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
For positive operators free over a common algebra, one trial operator in that algebra suffices to compute the logarithmic integral up to an optimal additive constant.
Varying the trial operator on its low spectral space gives a bound in terms of conditional probabilities, even over a diffuse noncommutative algebra.
For the two products of [C2324](Yin_C_A2324_v1.md#statement) this proves the strict test at \(1/2\) with the full logarithmic discrepancy.

## Statement

### A single trial operator

Let the von Neumann algebra \(\mathcal M\) have a faithful normal finite trace \(\mathrm t\) of mass \(n>0\), with trace preserving expectation \(E\) onto a unital von Neumann subalgebra \(\mathcal B\).
Let \(D_1,\ldots,D_m\) be bounded positive elements free over \(\mathcal B\) in \(\mathcal M\), \(m\ge2\).
Use \(T=\sum_i D_i,\ \ell(X)=\mathrm t(\log X)\) for positive invertible elements, and
\[
 \begin{split}
   c_m&=(m-1)\log\frac m{m-1},\\
   \Phi(K)&=\sum_i\ell(D_i+K)-(m-1)\ell(K),\qquad
   V(s)=\inf_{K\in\mathcal B,\ K\ge s I}\Phi(K).
 \end{split}
\]
For \(s>0\),
\[
                0\le V(s)-\ell(T+s I)\le n c_m .                    \tag{1}
\]
The lower inequality needs no freeness.
Thus with \(\nu_0=\mathrm t(\mathbf1_{\{0\}}(T))\), finiteness of the integral of the logarithm off zero is equivalent to
\[
                   \inf_{0<s\le1}\{V(s)-\nu_0\log s\}>-\infty.
\]
The comparison also works for uniform lower bounds with \(n\) bounded.

### Integration on any interval

For \(v\in\mathbb R\) use the strict cuts
\[
  f(v)=\mathrm t(\mathbf1_{[0,e^{-v})}(T)),\qquad
  b(v)=\mathrm t\left(\left(\sum_i E(\mathbf1_{[0,e^{-v})}(D_i))-(m-1)I\right)_+\right).
\]
Here the positive part is taken before the trace.
For \(s<t\) positive,
\[
  \ell(T+tI)-\ell(T+sI)\le n c_m+V(t)-V(s)
       \le n c_m+
       \int_s^t \mathrm t\left(\left(\sum_i E(u(D_i+u I)^{-1})-(m-1)I\right)_+\right)\frac{du}{u}.
                                                                         \tag{2}
\]
The constant \(c_m\) for unit trace in both (1) and the outer comparison of (2) is optimal for every \(m\).

In particular, for \(a<z\),
\[
 \int_a^z(f-b)(v)\,dv
    \le d(z)-d(a)+\epsilon(a),\qquad
 d(v)=V(e^{-v})-\ell(T+e^{-v}I)\in[0,n c_m],                         \tag{3}
\]
where \(0\le\epsilon(a)\le4n\log2\) tends to zero as \(a\to+\infty\), uniformly in \(z\) for fixed data.
If \(0\le D_i\le I\) and \(b(+\infty)=\nu_0\), the logarithmic integral with zero omitted satisfies
\[
   \int_{(0,\infty)}\log x\,d\mu_T(x)
         \ \ge\ -n c_m-\int_0^\infty(b(v)-\nu_0)\,dv,              \tag{4}
\]
where \(\mu_T\) is the spectral measure for \(\mathrm t\).
For injective \(T\), an integrable \(b\) therefore suffices.

### Two scaled products

Use (1) and (3) of [C2324](Yin_C_A2324_v1.md#statement), including the polar alignment for conditional probabilities, with normalized traces.
Thus \(A_i,B_i\) for \(i=0,1\) are injective contractions, \(r^i |A_i B_i^*|\) have common law \(\nu\) for \(r>1\), and the differences between the two truncated negative logarithms for the respective factors tend to zero.
Write \(F_Y(s)=\tau(\mathbf1_{[0,e^{-s})}(|Y|))\),
\[
 \begin{split}
 h_A&=\min(F_{A_1},F_{B_0}),\qquad h_B=\min(F_{A_0},F_{B_1}),\\
 j_Z(s)&=\int \big(a_{Z0}(x,s)+a_{Z1}(x,s)-1\big)_+\,d\nu(x)
                   \qquad(Z=A,B),\\
 H_l(g,h)&=\int_0^l\min\{g(s),h(l-s)\}\,ds .
 \end{split}
\]
Then
\[
 \boxed{\qquad
      \liminf_{l\to\infty}
      [H_l(j_A,h_A)+H_l(j_B,h_B)]\ \ge\ \log r .
       \qquad}                                                       \tag{5}
\]
Consequently \(j_A+j_B\) is not integrable.
This uses only points where the sum of the two conditional probabilities strictly exceeds one.
In particular the test (4) of C2324 holds with \(m_Z/b_Z\) there replaced by \(m_Z\) even when the thresholds sum to one.
The symmetric strict threshold \(1/2\) is optimal by the commuting example of C2324.

If all four individual \(F\)'s are \(O(1/s)\), then \(j_A(s)+j_B(s)\ge c/s\) for some \(c>0\) at all large \(s\).
For some \(C>1,\eta>0\) and each sufficiently large \(s\), on a set of \(\nu\)-measure at least \(\eta/s\) inside \(e^{-Cs}\le x\le e^{-s/2}\), one choice of \(Z\) satisfies
\[
                      a_{Z0}(x,s)+a_{Z1}(x,s)\ge 1+\eta .
\]
In particular both terms are at least \(\eta\) and one is at least \((1+\eta)/2\).
These are necessary tests and do not supply a group-ring example.

## Argument

### Common perturbations and the optimal constant

For any \(K\ge sI\), \(\ell(T+sI)\le\ell(T+K)\).
Factor out \(K^{1/2}\) on both sides and use \(Y_i=K^{-1/2}D_i K^{-1/2}\).
By [the bounded product and derivative rules](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) it suffices to check
\[
             \ell(I+\textstyle\sum_i Y_i)\le\sum_i\ell(I+Y_i).
\]
Adding \(Y_i\) to \(W=I+\sum_{j<i}Y_j\) costs
\(\ell(I+W^{-1/2}Y_i W^{-1/2})=\ell(I+Y_i^{1/2} W^{-1}Y_i^{1/2})\le\ell(I+Y_i)\).
The equality follows by polar decomposition and the trace.
This proves the first inequality in (1).

Put \(R=(T+sI)^{-1},\ C=E(R)^{-1}\).
By [C1613 (4)](Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric), grouping each summand against the rest over this base gives \(sI\le H_i\le C\) in \(\mathcal B\) with
\[
  E((D_i+H_i)^{-1})=C^{-1},\qquad \sum_i H_i=(m-1)C+sI .
\]
As in [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), \(H_i=C-E(D_i R)C\), so all these functions are norm differentiable for \(s>0\).
The trace calculation of [C1282 (4)](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) now gives
\[
              \ell(T+sI)=\sum_i\ell(D_i+H_i)-(m-1)\ell(C).          \tag{6}
\]
Indeed the derivative on the right is \(\mathrm t(C^{-1}(\sum_i H_i'-(m-1)C'))=\mathrm t(R)\).
The difference tends to zero at infinity by dividing all arguments by \(s\) and using \(sI\le C\le(s+\|T\|)I\).

Use \(L=m^{-1}\sum_i H_i\).
Concavity bounds \(\ell(D_i+L)-\ell(D_i+H_i)\) above by \(\mathrm t(C^{-1}(L-H_i))\), since the perturbation lies in the base.
This also follows by integrating the trace derivative, whose derivative in the same selfadjoint direction is minus a trace of a square.
The bounds sum to zero.
As \(L\ge (m-1)C/m\), (6) gives \(\ell(T+sI)\ge\Phi(L)-n c_m\).
This proves (1), and the omitted-zero criterion follows by decreasing \(s\) to zero in \(\ell(T+sI)-\nu_0\log s\).

### Varying the trial operator

For \(K\ge sI\) put \(K_u=\max(K,uI)\) by functional calculus and \(W_u=\mathbf1_{[0,u)}(K)\).
First let \(K\) have finite spectrum.
Off these spectral points,
\[
 \begin{split}
 u\,\frac{d}{du}\Phi(K_u)
  &=\mathrm t\left(W_u\left[\sum_i u (D_i+K_u)^{-1}-(m-1)I\right]\right)\\
  &\le\mathrm t\left(W_u\left[\sum_i E(u(D_i+u I)^{-1})-(m-1)I\right]\right).
 \end{split}
\]
We used \(W_u K_u^{-1}=W_u/u\), inverse order and \(W_u\in\mathcal B\).
The trace on the right is at most the positive-part trace in (2), by testing against a projection.
Integrate piecewise and approximate arbitrary \(K\) in norm by finite spectral functions of \(K\) above \(sI\).
All log arguments stay bounded below by \(sI\).
Taking the infimum and using \(V(t)\le\Phi(K_t)\) gives the bound on \(V(t)-V(s)\).
The other comparison follows from (1), with the exact difference of errors given by \(d(-\log s)-d(-\log t)\).

For sharpness take scalar base and free projections \(D_i\) of trace \(1/m\) in a tracial state.
One realization uses averages over the factors in the free product of \(m\) cyclic groups of order \(m\).
Alternating centered products have no identity coefficient by the reduced words.
Here \(H_i=L\) are identical scalars by strict decrease of their common scalar resolvent function.
Thus
\[
 C=\frac{mL(1+L)}{m-1+mL},\qquad
 s=mL-(m-1)C=\frac{CL}{1+L}.
\]
As \(s\downarrow0\), \(L\to0\) and \(L/C\to(m-1)/m\).
Then (6) gives \(\ell(T+sI)=\log(1+L)+(m-1)\log(L/C)\to-c_m\).
For scalar \(K\), \(\Phi(K)=\log(1+K)\) so \(V(s)=\log(1+s)\).
The integrand against \(du/u\) in (2) is \(u/(1+u)\).
Letting also \(t\to\infty\) proves sharpness in both assertions.

### Removing the resolvents

For \(u=e^{-v}\) and \(y\ge0\),
\[
 \frac{u}{u+y}=\int_{\mathbb R}
       \mathbf1_{\{y<e^{-(v+x)}\}}\omega(x)\,dx,\qquad
                  \omega(x)=\frac{e^x}{(1+e^x)^2}.
\]
This is an even probability density with first absolute moment \(2\log 2\), by integration of its tails.
Use \(\bar g(v)=\int g(v+x)\omega(x)\,dx\).
By the trace derivative the left side in (2) is \(\int_a^z\bar f\) for \(s=e^{-z},t=e^{-a}\).
The last integral there is at most \(\int_a^z\bar b\).
Indeed test the expected resolvents against any fixed projection in the base, integrate the scalar spectral identity, then take the supremum over those projections.
For selfadjoint elements this supremum is the positive-part trace, attained by the positive spectral projection.
Both \(f,b\) decrease and take values in \([0,n]\).

For either such \(g=f,b\) the difference between \(\int_a^z g(v+x)\,dv\) and \(\int_a^z g(v)\,dv\) equals
\[
                \int_z^{z+x}g-\int_a^{a+x}g .
\]
This is at most \(n|x|\) in absolute value and tends uniformly in \(z\ge a\) to zero for fixed \(x\) as \(a\to\infty\), by the common limiting value at the two ends.
Integration against \(\omega\) proves (3) using the exact error difference above.
If \(a\to-\infty,\ z\to+\infty\), the same expression tends to \(x(g(+\infty)-g(-\infty))\), of integral zero by symmetry.
For (4), keep the logarithms on the left of (2) and use only this last correction for \(b\).
For \(v<0\), \(b(v)=n\) since all \(D_i\le I\).
Thus the integral bound is
\[
           n c_m-na+\nu_0 z+\int_0^z(b(v)-\nu_0)\,dv+o(1).
\]
Since \(\ell(T+e^{-a}I)+na\to0\), rearrangement and the omitted-zero limit give (4).

### The full discrepancy at the strict threshold

Use [the coupling of C2324](Yin_C_A2324_v1.md#putting-both-layers-over-the-same-spectral-variable) over \(\mathcal D=L^\infty(\nu)\).
There is actual product equality in this coupling.
On each side \(Z=A,B\) take as the two \(D_i\) the elements \(Z_0 Z_0^*, Z_1 Z_1^*\), free over \(\mathcal D\).
Then \(T=K_Z^2\) in the notation of C2324, \(f(2s)=F_{K_Z}(s)\) and \(b(2s)=j_Z(s)\).
For each side separately and every \(\delta>0\), there is a fixed \(a>0\) such that
\[
       \int_a^w (F_{K_Z}(s)-j_Z(s))\,ds\le\delta
                                 \qquad(w\ge a).                    \tag{7}
\]
Indeed choose \(2a\) arbitrarily late where \(d(2a)\) is within \(\delta/2\) of its upper limit at infinity, with every later value at most that limit plus \(\delta/2\) and \(\epsilon(2a)\le\delta\).
Apply (3) and divide by two.
This uses a bounded error at both ends without requiring its convergence.

On \(0\le s\le a\) the contribution to \(H_l(F_{K_Z},h_Z)\) is at most \(a h_Z(l-a)\to0\).
On \([a,l]\) the minimum for \(H_l(j_Z,h_Z)\) uses \(j_Z\) on an initial segment and \(h_Z(l-s)\) on the rest by monotonicity.
Use the same split to bound \(H_l(F_{K_Z},h_Z)\) above, allowing empty segments.
By (7) the increase is at most \(\delta\) there.
Now apply (2) of C2324 and send \(\delta\) to zero to obtain (5).
If both \(j_Z\)'s were integrable the left side would vanish by dominated convergence.
For thresholds summing to one the excess vanishes when neither threshold is strictly exceeded and is always at most the smaller probability, giving the assertion for \(m_Z\).

Finally if the four tails are bounded by \(M/s\), the part of (5) with \(s\le\gamma l\) is at most \(2M\gamma/(1-\gamma)\).
Take \(0<\gamma<1\) small and bound the rest above by \(l\sum_Z j_Z(\gamma l)\).
This gives the claimed lower bound at every large \(s\).
As in [C2324](Yin_C_A2324_v1.md#argument), \(\nu\{x<e^{-Cs}\}\le4M/(Cs)\), and on \(x>e^{-s/2}\) the integral of each \(a_{Zi}\) is at most \(r^2e^{-s}\).
The first estimate uses the two high singular spaces in layer zero, and the second uses \(\|P_i p_{Zi}(s)\|\le r e^{-s}\) in that notation.
In the larger \(j_Z(s)\), for fixed large \(C\) the remaining interval retains at least \(c/(4s)\) of the integral.
Its measure is \(O(1/s)\) by the first estimate with exponent arbitrarily close to \(1/2\) from below.
Discarding excess below a sufficiently small fixed \(\eta\) thus retains at least \(c/(8s)\).
As the excess is at most one, decreasing \(\eta\) also to at most \(c/8\) proves the measure claim.

## Current assessment

[Selected decision](#decision-reviewed-sharp-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:29 |
| status | open |
| reason | Independent verification is pending for the comparison, its sharpness and the strict test with full discrepancy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trial operator, interval and omitted-zero bounds, sharpness and the strict conditional threshold. |
| argument | [Argument](#argument) | Common perturbations, clipping, projections, logistic averaging and choice of starting cuts. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Common resolvent perturbations in (4) over an arbitrary base. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Conditional resolvent expression in (3) for the perturbations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and products for bounded invertibles. |
| dependency | [C2324](Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Coupling, joint estimate (2), spectral discards and example above the endpoint. |
| support | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Earlier multi-summand trace calculation in (4). |

### Decision reviewed-sharp-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:33 |
| status | proved |
| reason | I accept (1) through (5) after independent review. The common positive form already gives a determinant-class test in [C1616](Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals), and [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) optimizes exactly in a different setting. Here the clipped trial gives the sharp constant and a difference of bounded errors on intervals. Choosing an initial cut separately on each side retains the full discrepancy in the strict conditional test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trial operator, interval and omitted-zero bounds, sharpness and the strict conditional threshold. |
| argument | [Argument](#argument) | Common perturbations, clipping, projections, logistic averaging and choice of starting cuts. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Common resolvent perturbations in (4) over an arbitrary base. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Conditional resolvent expression in (3) for the perturbations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and products for bounded invertibles. |
| dependency | [C2324](Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Coupling, joint estimate (2), spectral discards and example above the endpoint. |
| support | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Earlier multi-summand trace calculation in (4). |
| review | [R2295](../audits/reviews/Yin_R_A2295_v1.md#finding) | Independent check of general subordination, comparison and sharpness, the two cutoff limits and the transfer at the strict endpoint. |
