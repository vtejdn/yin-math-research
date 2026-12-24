---
author: Yin
---
# A divergent logarithm at the injective critical compression of a Fourier interval

Retain sites independently on the integer line with probability equal to the length of a frequency interval.
The compression of the interval projection is injective almost surely and its logarithm has integral minus infinity.
A lower tail estimate for the cost of interpolating one coefficient gives at least logarithmic growth of the deficit on approaching the critical probability.

I developed this example for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The example lies in the stationary algebra of a random restriction of a projection.
It leaves the condition on fixed integral group-ring matrices open.

## Statement

Let \(S_p=[-p/2,p/2]\) on the circle with Lebesgue measure of total mass one, \(0<p<1\).
Let \(P_p\) be the projection on \(\ell^2(\mathbb Z)\) corresponding to multiplication by \(\mathbf1_{S_p}\) under \(\delta_n\mapsto e_n(u)=e^{2\pi i n u}\).
Translating the interval just conjugates the projection by a diagonal unitary.
Let \(Y_x\) retain the sites independently with probability \(x\), and set \(A_{p,x}=Y_x P_p Y_x|_{Y_x}\).
Use the expected trace per site \(\mathrm t_{Y_x}\), of mass \(x\).

On \(D_x=\{0\}\cup (Y_x\setminus\{0\})\), identifying a site projection with its set, let \(V_{p,x}(s)\) be the root diagonal of the inverse of the compression of \(P_p+sI\), for \(s>0\).
Use \(V_{p,x}(0)\) for its increasing limit as \(s\downarrow0\).
Put
\[
 Z_{p,x}(s)=\tfrac12\log((1+s)V_{p,x}(s)),\qquad Z_{p,x}=Z_{p,x}(0).
\]
These variables are nonnegative.
Write
\[
 L_{p,x}(s)=\tfrac12\mathrm t_{Y_x}\log\big((1+s)(A_{p,x}+sI)^{-1}\big),
 \qquad L_{p,x}(0)=\lim_{s\downarrow0}L_{p,x}(s).
\]
Then for \(s\ge0\)
\[
                     L_{p,x}(s)=\int_0^x\mathbb E Z_{p,r}(s)\,dr .   \tag{1}
\]
Uniformly for \(a\le p\le1-a\) with fixed \(0<a<1/2\), there are \(c,C,\delta_0>0\) such that for \(0<\delta=p-x\le\delta_0\),
\[
 \mathbb P(Z_{p,x}>t)\ge c e^{-C\delta t}\quad(t\ge0),\qquad
 L_{p,x}(0)\ge c\log(\delta_0/\delta).                              \tag{2}
\]
At \(x=p\) the compression is almost surely injective and
\[
       \int_{(0,1]}\log u\,d\mu_{A_{p,p}}(u)=-\infty                 \tag{3}
\]
for the spectral measure with the expected trace.

## Argument

### Interpolation and the trace

For a fixed configuration, \(V_{p,x}(s)^{-1}\) is the infimum of
\[
       \left\|\sum_n w_n e_n\right\|_{L^2(S_p)}^2+s\|w\|_2^2
\]
over finite vectors on \(D_x\) with \(w_0=1\).
For \(s>0\) this follows by Cauchy-Schwarz, with finite approximations to the inverse column divided by its root entry.
For \(s=0\) it follows by taking the joint infimum over vectors and positive shifts.
The latter infimum is the squared distance of \(e_0\) to the closed span of the other indicated exponentials.
Writing \(\widehat f(n)=\int_{S_p} f(u)e^{-2\pi i n u}\,du\), this gives
\[
             \exp Z_{p,x}=\inf\{\|f\|_{L^2(S_p)}:
                     \widehat f(n)=\mathbf1_{\{0\}}(n)
                                      \text{ for all }n\in D_x\}.   \tag{4}
\]
Indeed normalize the orthogonal residual to have mean one, or use infinity if the distance is zero.

Take independent uniform labels on the sites, retain labels below \(x\) and order by increasing labels.
Use the [positive interpolation formula of C1630](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) with final matrix \((A_{p,x}+sI)/(1+s)\) on selected sites and identity elsewhere.
For \(s>0\) this is uniformly positive.
The minimum there is one for omitted sites and, conditional on root label \(r<x\), has law \(((1+s)V_{p,r}(s))^{-1}\).
This proves (1) at positive shifts.
The scalar function \((1+s)/(u+s)\) increases as \(s\downarrow0\) for \(0\le u\le1\), so monotone convergence gives (1) at zero.

### Counting excess zeros

Let \(B_n\) denote the independent bits away from zero.
For an admissible \(f\) in (4), its Fourier integral at complex \(z\) is entire by bounded support, equals one at zero and is bounded by
\(\sqrt p\,\|f\|_2 e^{\pi p|\operatorname{Im} z|}\).
Applying the [disk calculation in C1665](Yin_C_A1665_v1.md#counting-the-zeros) at zero, with limiting radii if a boundary zero occurs, yields
\[
 Z_{p,x}\ \ge\
 S_R-2pR-\tfrac12\log p,\qquad
 S_R=\sum_{0<|n|<R} B_n\log(R/|n|).                                  \tag{5}
\]
Indeed each indicated zero contributes its weight and the mean of the exponential bound in logarithmic form contributes \(2pR\) plus the constant term.
The inequality persists for the infimum and is automatic if (4) has no competitor.

For integer \(R\ge2\) the sum of the weights is \(2R+O(\log R)\), and the sum of their squares is at most \(4R\).
Compare the decreasing functions \(\log(R/u)\) and its square with their integrals on \((0,R)\), losing at most the integral over \((0,1)\) for the lower bound on each side.

For \(t\ge1/\delta\) take \(R=\lceil A t/\delta\rceil\) with a large fixed \(A\).
Under the law \(Q\) with probability \(p+\delta\) on the indicated bits, the mean of \(S_R-2pR\) is at least \(2\delta R-C\log R\) and its variance at most \(4R\).
For \(A\) large and then \(\delta_0\) small this mean is at least \(A t\), uniformly since \(R\le 2A t^2\).
By Chebyshev the event \(E=\{S_R-2pR>t\}\) has \(Q\)-probability at least \(1/2\), using \(R/t^2\le2A\).
Under the actual law \(P\) the density of \(Q\) on those bits satisfies
\[
       \mathbb E_P (dQ/dP)^2
          =\left(1+\frac{4\delta^2}{x(1-x)}\right)^{2(R-1)}
          \le e^{C\delta^2 R}.
\]
Cauchy-Schwarz gives \(P(E)\ge \tfrac14 e^{-C\delta^2R}\), proving the first bound of (2) by (5).
For \(0\le t<1/\delta\) use the bound at \(1/\delta\) and decrease \(c\).

Consequently \(\mathbb E Z_{p,x}\ge c/\delta\), with a possibly smaller \(c\).
Integrating in (1) gives the second bound of (2) and \(L_{p,p}(0)=\infty\).
By [C1665](Yin_C_A1665_v1.md#statement) there is no kernel at equality.
This proves (3) with the zero point omitted.

## Current assessment

[Selected decision](#decision-reviewed-critical-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:32 |
| status | open |
| reason | The regularized identity, the uniform lower bound and the critical assertion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expected trace logarithm as an integral of interpolation costs, a uniform lower bound for their tails and a divergent omitted-zero logarithm at the critical probability. |
| argument | [Argument](#argument) | Condition the distance formula on the root label, count weighted zeros of Fourier integrals, raise the finite-window density and bound the cost of the change of law. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Trace of the logarithm by minima along a jointly invariant order. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Disk zero count and injectivity at the critical density. |

### Decision reviewed-critical-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:35 |
| status | proved |
| reason | I accept the proof after independent inspection of the interpolation identity, the finite change of probability, the uniform constants and the omitted-zero conclusion at equality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expected trace logarithm as an integral of interpolation costs, a uniform lower bound for their tails and a divergent omitted-zero logarithm at the critical probability. |
| argument | [Argument](#argument) | Condition the distance formula on the root label, count weighted zeros of Fourier integrals, raise the finite-window density and bound the cost of the change of law. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Trace of the logarithm by minima along a jointly invariant order. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Disk zero count and injectivity at the critical density. |
| review | [R1630](../audits/reviews/Yin_R_A1630_v1.md#finding) | All statements and proofs, including the distance formula, the disk calculation, the critical kernel and the scope of the example. |
