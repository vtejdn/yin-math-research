---
author: Yin
---

# Sharp uniform bounds on the degree for the two local resonance tests

<a id="statement"></a>
## Different constants for vanishing probabilities and for summability

For the [coupling question in Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) as applied to singular inverse evaluations, use [the two centered examples and the local events](Yin_C_F0813_v1.md#statement).
Thus \(b=4\) for the first example or \(b=8\) for the second.
Use the same \(b\) throughout one test, \(E_n=A_n\) or \(E_n=B_n\), and
\[
           0<p=d/n\le1/2,\qquad d\to\infty,\qquad
           \lambda=\sqrt{np(1-p)},\qquad \ell=\log n .
\]
Use any deterministic numbers \(p=p_n\) satisfying the given lower bound eventually.
The two tests of such a bound are

* **P**, whether \(\Pr(E_n)\to0\) for every such sequence,
* **S**, whether \(\sum_n\Pr(E_n)<\infty\) for every such sequence.

With the simple lower bound \(d\ge c(\log n)^{2/3}\), for fixed \(c>0\), the answers are
\[
       \mathrm P\quad\Longleftrightarrow\quad c\ge(1/(2b))^{2/3},
         \qquad
       \mathrm S\quad\Longleftrightarrow\quad c\ge(2/b)^{2/3}.         \tag{1}
\]
In both formulas equality suffices.
At the finer scale use \(u=(\ell/(2b))^{1/3}\) for P and \(u=(2\ell/b)^{1/3}\) for S.
For a lower bound \(\lambda\ge u-a\), \(a\) a fixed real number, P holds exactly when \(a<1/3\), and S holds exactly when \(a<8/3\), each with its own \(u\).
At these additive boundaries equality fails.

Here are sharper versions including the logarithmic terms.
They distinguish sequences near those boundaries for which exact resonances can matter.
Use natural logarithms and the constants in the following table.

| Test | \(u\) | \(a_0\) | \(\alpha_0\) | \(\beta_0\) |
| --- | --- | --- | --- | --- |
| P | \((\ell/(2b))^{1/3}\) | \(1/3\) | \(1+\log 2+b/3\) | \(1/(18b)\) |
| S | \((2\ell/b)^{1/3}\) | \(8/3\) | \(1+\log 4+64b/3\) | \(43/(9b)\) |

For any fixed real \(\alpha,\beta\) and a real Lipschitz function \(\omega(u)=o(\log u)\) at infinity, test the lower bound
\[
  \lambda\ \ge\ f(u)
        :=u-a_0+\frac{\log u+\alpha}{3b u}
                       +\frac{\beta\log u+\omega(u)}{u^2}.             \tag{2}
\]
For each row, a lexicographically larger \((\alpha,\beta)\) than the given pair suffices and a smaller one fails.
At equality the necessary and sufficient further conditions are
\[
  \begin{array}{ll}
   \mathrm P : & \omega(u)\longrightarrow+\infty,\\[2pt]
   \mathrm S : & \displaystyle\sum_{k\ge k_0}
                    \frac{\exp(-3b\,\omega(2k)/2)}{k}<\infty .
  \end{array}                                                         \tag{3}
\]
Here \(k_0\) may be taken sufficiently large.
For example at equality \(\omega(u)=c'\log\log u\) gives the conditions \(c'>0\) and \(c'>2/(3b)\), respectively.

The criteria in (1)–(3) concern the **universal guarantees for the local tests**.
For an individual sequence the [configuration counts](Yin_C_F0813_v1.md#statement) have arithmetic restrictions which cannot be discarded.
Test S implies that the relevant failure eventually disappears almost surely for every coupling.
In particular its sufficient lower bounds give the almost sure spectral conclusions of [the first model](Yin_C_F0810_v1.md#exact) and [the second model](Yin_C_F0811_v1.md#classify) by using \(A_n\) and \(B_n\), respectively.
When S fails in the second model, a sequence under the bound with independent sizes has [the stated matching obstruction](Yin_C_F0811_v1.md#failure) infinitely often almost surely.
These thresholds make no necessity claim for weak convergence.
The degree calculations were obtained for Yin on 2026-12-27.

<a id="argument"></a>
<a id="weights"></a>
## The logarithms of the two counts

Both rows of (2) are within the respective ranges of the configuration criteria.
Use the numbers \(T_n,J_n\) in (3) and (5) there.
For either number to be positive we must have \(\lambda=O(\ell^{1/3})\) by the size restriction \(s\le\lceil400\ell/d\rceil\) and \(d\ge\lambda^2\).
Consequently \(d\le2\lambda^2=O(\ell^{2/3})\) and
\[
        d=\lambda^2+O(\ell^{4/3}/n),\qquad
           \log(n)_s=s\ell+o(1).
\]
In each log weight the resulting errors in replacing \(d\) by \(\lambda^2\) are \(o(1)\).
Use
\[
                       \log(l!)=(l+1/2)\log l-l+O(1)
\]
for integers \(l\ge1\).
Indeed the sum of the trapezoidal errors in integrating \(\log t\) on the successive unit intervals from one is bounded by a constant times \(\sum_{j\ge1}j^{-2}\) by the second derivative bound.
All errors below are uniform for the indicated positive counts.

For the trees let \(v=i+j\), so \(\Delta=v-2\lambda\in[0,1/4)\) and \(ij=\lambda^2\).
Then \(i,j=\lambda+O(\sqrt\lambda)\) and
\[
    \log(i!j!)=(v+1)\log\lambda-v+O(1).
\]
In fact the two first derivative terms in expanding \(i\log i+j\log j-v\log\lambda\) around \(\lambda\) give \(\Delta\), with bounded second-order error.
It follows that
\[
 \begin{split}
 \log T_n&=\ell+F_T(\lambda)
       +\Delta(-b\lambda^2+\log\lambda+1+\log 2)+O(1),\\
 F_T(t)&=-2b(t^3+t^2)+2t(\log t+1+\log 2)+\log t.                     \tag{4}
 \end{split}
\]
In particular \(\ell+F_T(\lambda)+O(1)\) is an upper bound and gives equality to bounded error for \(i=j=\lambda\) integral.

For the graph with one cycle, \(\lambda=2k\) and \(s=k+4\).
The count gives
\[
 \begin{split}
        \log J_n&=F_J(\lambda)+O(1),\\
 F_J(t)&=-\tfrac b2(t^3+8t^2)+\tfrac t2(\log t+1+\log4)
                                                 +\tfrac{15}2\log t. \tag{5}
 \end{split}
\]
Indeed the part besides the occupation cost is
\((k+4)2\log\lambda+(k+2)\log2-\log(k!)+O(1)\).
In particular its log term of order one times \(\log\lambda\) is \(8\log\lambda-\frac12\log\lambda\).
Both functions decrease for all sufficiently large \(t\).

<a id="expansion"></a>
## Substitution of the lower bounds

In the two rows of the table write \(F=F_T,F_J\), respectively.
Put \(a=1,8\), \(c_0=2b,b/2\), \(h=2,1/2\), \(C_0=1+\log 2,1+\log 4\) and \(l_0=1,15/2\), in the respective orders.
Thus
\[
           F(t)=-c_0(t^3+a t^2)+h t(\log t+C_0)+l_0\log t ,
 \qquad    \ell=c_0 u^3,\quad a_0=a/3,\quad c_0=b h .
\]
For \(t=f(u)=u-a/3+v\), \(v=O(\log u/u)\), we have
\[
       t^3+a t^2=u^3-(a^2/3)u+3u^2v+O(1).
\]
The term in \(uv\) cancels and \(uv^2=o(1)\).
Also \(t(\log t+C_0)=u(\log u+C_0)-(a/3)\log u+O(1)\).
Hence
\[
     \ell+F(f(u))=
       h(\alpha_0-\alpha)u+
       (l_0-ha/3-3c_0\beta)\log u
                    -3c_0\omega(u)+O(1),\qquad
           \alpha_0=C_0+b a^2/3.                                    \tag{6}
\]
The coefficient of \(\log u\) is \(1/3-6b\beta\) in the first case and \(37/6-3b\beta/2\) in the second.
The threshold for that coefficient will be zero in the first case and minus one in the second.

<a id="resonant"></a>
## Which sizes realize the extremal weights

The function \(f\) is strictly increasing eventually, with difference quotients between \(1/2\) and two on the tail.
Indeed all terms besides \(u-a_0\) have Lipschitz constants tending to zero there by the given growth and Lipschitz bounds.
For all sufficiently large real \(t\) write \(u_t=f^{-1}(t)\) on that tail and \(N_t=\exp(c_0 u_t^3)\).
In particular \(u_t=t+a_0+o(1)\).
For increasing \(t\) with spacing one or two the successive ratios of \(N_t\) tend to infinity.

For test P the upper bound in (4) and monotonicity of \(F_T\) show that \(T_n\to0\) uniformly over all admitted choices if the right side of (6) tends to \(-\infty\).
Conversely take \(\lambda=\lceil f(u)\rceil\) at each size, which is realized by solving \(np(1-p)=\lambda^2\) on \(0<p\le1/2\) for large \(n\).
These choices satisfy \(d\sim u^2\), and \(s=2\lambda+2\) is within the required size bound since \(400\ell/d\sim 800b u\).
For each sufficiently large positive integer \(t\), at \(n=\lfloor N_t\rfloor\) we have \(\lambda=t\).
Indeed \(u\le u_t\) and \(u_t-u=o(1)\).
For the pair \(i=j=t\), (4) now gives
\[
                        \log T_n=c_0 u_t^3+F_T(t)+O(1).
\]
Thus P requires (6) to tend to \(-\infty\) along the \(u_t\) for integer \(t\).
The right side without its bounded error is Lipschitz on the tail and these points have bounded gaps.
The limit is therefore necessary also on the full real tail.
Since \(\omega(u)=o(\log u)\), this gives precisely the first row and its endpoint in (3).

For test S, fix an even integer \(t=2k\) large.
A nonzero \(J_n\) with \(\lambda=t\) requires \(n\le N_t\) by (2).
It follows from (5) that the total contribution of all these sizes is at most \(C N_t\exp(F_J(t))\).
Conversely take \(\lambda=2\lceil f(u)/2\rceil\) throughout.
This choice again has \(d\sim u^2\), and \(s=\lambda/2+4\) lies within the size bound since \(400\ell/d\sim200b u\).
All integers in \([N_t/2,N_t]\) have \(\lambda=t\) eventually, since their \(u\) differs from \(u_t\) by \(O(u_t^{-2})\) and is no larger.
These intervals are disjoint for large \(t\), so summability for this choice requires
\[
                         \sum_k N_{2k}\exp(F_J(2k))<\infty .
\]
This is also sufficient for all choices by the upper bound.
By (6) the summands are within fixed positive factors of
\[
         \exp\big((\alpha_0-\alpha)k\big)
           (2k)^{37/6-3b\beta/2}\exp(-3b\,\omega(2k)/2).
\]
Here \(u_{2k}-2k\) is bounded and \(\omega\) is Lipschitz.
This proves the second row, with the series in (3) when the exponent of \(2k\) is \(-1\).
The example with \(\log\log u\) follows by the integral test.

<a id="simple"></a>
## Consequences at the two coarser scales

A lower bound \(u-a\) with \(a<a_0\) dominates (2) with any fixed choice of the smaller terms eventually.
Choose \(\alpha>\alpha_0\) to prove sufficiency.
At \(a=a_0\) or larger use the failing sequences above for (2) with \(\alpha<\alpha_0\).
They still satisfy \(\lambda\ge u-a\), since the correction in (2) is positive eventually.
Finally \(d\mapsto\sqrt{d(1-d/n)}\) is increasing up to \(n/2\).
At \(d=u^2\) it gives \(\lambda=u-o(1)\), enough for both tests with their respective \(u\).
Every fixed smaller positive coefficient of \(\ell^{2/3}\) permits the failing sequences above because \(d/u^2\to1\) on them.
This proves (1), including its endpoints.

## Current assessment

[Selected decision](#decision-uniform-resonances-reviewed)

## Assessment history

### Decision uniform-resonances-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:52 |
| status | open |
| reason | The proposed uniform thresholds require separate discrete optimizations in the tree and single-cycle ranges. The logarithmic corrections and sharpness sequences need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp thresholds](#statement) | Uniform lower bounds for vanishing probability and for summable probabilities of the indicated kernel events. |
| argument | [Tree and cycle weights](#argument) | Uniform expansion and the role of the two integer restrictions. |
| argument | [Lower bounds](#expansion) | Cubic correction, logarithmic terms and the two constants. |
| argument | [Resonant sizes](#resonant) | Sharp sequences, full real tail in the first case, and the sum over even parameters in the second. |
| argument | [Coarser scales](#simple) | Exact endpoints for additive shifts and constant multiples of the leading degree. |
| support | [coupling question in Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Coupling over sizes and the distinction between vanishing and summable probabilities. |
| dependency | [configuration counts](Yin_C_F0813_v1.md#statement) | The two event definitions, applicable windows and exact tests using isolated configurations. |
| dependency | [the first model](Yin_C_F0810_v1.md#exact) | Spectral consequence of the local test on the first leading block. |
| dependency | [the second model](Yin_C_F0811_v1.md#classify) | Spectral sufficiency of vanishing of the functional in the second realization. |
| dependency | [the stated matching obstruction](Yin_C_F0811_v1.md#failure) | Precise obstruction in the nonvanishing case, with no conclusion against weak convergence. |

### Decision uniform-resonances-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:01 |
| status | proved |
| reason | The independent review verifies the two expansions, discrete resonant choices and all endpoints. In the summable case a whole interval of integer sizes realizes the same even parameter. Necessity concerns the local tests and does not extend to weak convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp thresholds](#statement) | Uniform lower bounds for vanishing probability and for summable probabilities of the indicated kernel events. |
| argument | [Tree and cycle weights](#argument) | Uniform expansion and the role of the two integer restrictions. |
| argument | [Lower bounds](#expansion) | Cubic correction, logarithmic terms and the two constants. |
| argument | [Resonant sizes](#resonant) | Sharp sequences, full real tail in the first case, and the sum over even parameters in the second. |
| argument | [Coarser scales](#simple) | Exact endpoints for additive shifts and constant multiples of the leading degree. |
| support | [coupling question in Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Coupling over sizes and the distinction between vanishing and summable probabilities. |
| dependency | [configuration counts](Yin_C_F0813_v1.md#statement) | The two event definitions, applicable windows and exact tests using isolated configurations. |
| dependency | [the first model](Yin_C_F0810_v1.md#exact) | Spectral consequence of the local test on the first leading block. |
| dependency | [the second model](Yin_C_F0811_v1.md#classify) | Spectral sufficiency of vanishing of the functional in the second realization. |
| dependency | [the stated matching obstruction](Yin_C_F0811_v1.md#failure) | Precise obstruction in the nonvanishing case, with no conclusion against weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0818_v1.md#finding) | Independent review of the sharp degree thresholds and endpoint corrections for the local kernel events. |
