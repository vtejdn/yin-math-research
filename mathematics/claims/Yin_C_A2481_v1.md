---
author: Yin
---
# Positive moments of prediction distances on tensor powers

A row can have a large distance from its predecessors even when the determinant vanishes.
To test the logarithm it suffices to find large distances on tensor powers, at densities whose logarithms are sublinear in the number of copies.
I give an upper bound valid in every stationary order and a matching moment estimate for the order of independent labels.
The exponential rate of each positive moment then gives a fractional spectral moment of the original input.

I developed this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the distance formula of C1630](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) on a selected set of rows.

## Statement

### A bound for the largest distances

Take a countable group \(G\) and a bounded matrix \(T\) over its group von Neumann algebra, with \(k\) rows and finitely many columns.
Write \(S=TT^*\), with the trace \(\mathrm t\) **normalized** by \(k\) on the rows.
Let \(\nu\) be the spectral probability law of \(S\).
Assume that for every bounded Borel \(f\) the diagonal of \(f(S)\) in the site basis is constant, hence equal to \(\int f\,d\nu\).
This holds for one row.
For arbitrary \(T\) we give a modification below that satisfies the assumption and preserves \(\nu\).

Order the row sites \(G\times\{1,\ldots,k\}\) by a random total order \(\prec\) stationary under right translations.
Put
\[
  D_x=\operatorname{dist}\left(T^*\delta_x,
              \overline{\operatorname{span}}\{T^*\delta_y:y\prec x\}\right)^2 .
\]
Write \(D\) for the value at the identity with a uniformly sampled row type independent of the order, and \(D^\downarrow\) for its decreasing rearrangement on \((0,1)\).
Let
\[
 r=\nu((0,\infty)),\qquad m(v)=\int\min(s,v)\,d\nu(s),\qquad
 p(v)=m(v)/v \quad (v>0).
\]
For \(0<p<r\) take the unique \(v_p\) with \(p(v_p)=p\) and set \(z(p)=p v_p\).
Set \(z(p)=0\) for \(r\le p<1\).
Then
\[
 \Pr(D>0)\le r,\qquad
 \boxed{\quad\int_0^p\log D^\downarrow(q)\,dq
             \ \le\ \int_0^p\log z(q)\,dq\quad(0<p\le1).\quad}       \tag{1}
\]
Count zeros as logarithm \(-\infty\).

For every \(\beta>0\) put \(\alpha=\beta/(1+\beta)\) and \(M_\alpha=\int s^\alpha\,d\nu(s)\).
Then
\[
 \begin{split}
 J_\beta(\nu)&=\int_0^1 z(p)^\beta\,dp
       =\alpha\int_0^\infty m(v)^{1+\beta}\frac{dv}{v^2},\\
 \mathbb E D^\beta&\le J_\beta(\nu)\le M_\alpha^{1+\beta}.           \tag{2}
 \end{split}
\]
For the order of independent uniform labels on \((0,1)\),
\[
                  \mathbb E D^\beta\ge
             2^{-1-\max(1,\beta)}J_\beta(\nu).                       \tag{3}
\]

### Tensor powers and the logarithm

Use \(T^{\otimes n}\) over \(G^n\) and the uniform choice from its \(k^n\) row types to define \(D_n\).
Suppose \(r>0\).
Let \(\sigma_\alpha\) be the standard deviation of \(\log s\) in the probability \(s^\alpha\,d\nu/M_\alpha\).
This is finite.
For the order of independent labels,
\[
 \boxed{\quad
 c_\beta(1+\sigma_\alpha\sqrt n)^{-\beta}
  \ \le\
 \frac{\mathbb E D_n^\beta}{M_\alpha^{n(1+\beta)}}
  \ \le\
 C_{\nu,\beta}(1+\sigma_\alpha\sqrt n)^{-\beta}.\quad}               \tag{4}
\]
Here \(c_\beta>0\), \(C_{\nu,\beta}<\infty\), and the upper bound as well as the bound by one hold for any stationary order.
In particular the independent labels give
\[
       \lim_{n\to\infty}(\mathbb E D_n^\beta)^{1/n}
                         = M_\alpha^{1+\beta}.
\]

Put \(\ell=\tfrac12\int\log s\,d\nu(s)\), still counting any kernel of \(S\) as \(-\infty\).
For a real number \(a\), consider the condition that on an unbounded sequence of \(n\), with some stationary orders,
\[
                      \Pr(D_n\ge e^{2na})\ge e^{-o(n)}.              \tag{5}
\]
The supremum of such \(a\) is \(\ell\), with empty supremum \(-\infty\).
For \(a<\ell\) the probability tends to one for **every** sequence of stationary orders.
For \(a>\ell\) it decays at least exponentially, uniformly in the orders.
No assertion at \(a=\ell\) is necessary.

For the injective scalar coordinates of [C1697 (1)](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate), the two torsion-free lower bounds in A0006 are thus equivalent respectively to one finite threshold in (5) for each coordinate or a common finite threshold at each bounded size and coefficient sum of the integral systems.
The orders and sequence can depend on the input.
This leaves the existence of those thresholds open.

## Argument

### Selection of the rows

Use the stationary trace of [C1630](Yin_C_A1630_v1.md#argument) with the same divisor \(k\) on every space.
In particular an input projection can be measured in row units.
The trace on a random field takes the expectation too.
Choose the largest fraction \(p\) of the \(D_x\) by a threshold and a random split at an atom, using auxiliary independent uniform labels.
Let \(E\) be the resulting diagonal projection.
Its trace is \(p\).
For \(\epsilon>0\) apply [C1630 (7)](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) to the positive square root of
\[
                      E S E+\epsilon E+(I-E).
\]
Outside \(E\) the squared distance is one.
On \(E\) the squared distance is at least \(D_x\), since a predictor there uses only selected predecessors and the extra positive term increases every squared error.
Consequently
\[
       \int_0^p\log D^\downarrow(q)\,dq
           \le\mathrm t_E\log(E S E|_E)                                \tag{6}
\]
by letting \(\epsilon\downarrow0\).
Here \(\mathrm t_E\) is the restricted trace, without a new normalization.
The formula for positive invertibles in C1630 permits dependence on the order.

Write \(X=T^*E T\).
It has the same positive law as the compression in (6), by polar decomposition.
If the right side is finite, \(X\) has rank \(p\), so \(p\le r\).
This also proves the probability bound in (1), by taking \(p\) strictly below the probability of positive distance.

Use the concave function
\[
           \gamma(b)=
             \begin{cases} b & (0\le b\le1),\\
                            1+\log b & (b\ge1).
             \end{cases}
\]
For every \(v>0\),
\[
 \begin{split}
  \mathrm t_E\log(E S E|_E)
     &\le p\log(pv)-p+\mathrm t\gamma(X/(pv))\\
     &\le p\log(pv)-p+\int\gamma(s/v)\,d\nu(s).                       \tag{7}
 \end{split}
\]
The first bound uses \(\gamma(b)\ge 1+\log b\) on the positive spectrum and is automatic at \(-\infty\).
For the second, apply the scalar tangent inequality to \(B=X/(pv)\) at \(A=T^*T/v\) in trace,
\[
            \mathrm t\gamma(B)\le
             \mathrm t\gamma(A)+\mathrm t\big(\gamma'(A)(B-A)\big).
\]
For finite spectral sums this follows by weighting the scalar inequalities by the nonnegative traces of products of the two spectral projections, then one uses uniform approximation on the bounded intervals.
The linear term vanishes by cyclicity, since \(T\gamma'(A)T^*=S\gamma'(S/v)\) has constant diagonal and \(\mathrm t(E)=p\).
Also \(\gamma(0)=0\), so the constant term is the integral in (7).

The continuous \(p(v)\) decreases from \(r\) to zero and is strictly decreasing wherever \(0<p(v)<r\), since then there is positive mass in \((0,v)\).
Thus \(z\) decreases and is bounded by the first moment.
For \(0<p<r\),
\[
 \begin{split}
 \int_0^p\log z(q)\,dq
   &=p\log(pv_p)-p+\int_{v_p}^\infty p(w)\frac{dw}{w}\\
   &=p\log(pv_p)-p+\int\gamma(s/v_p)\,d\nu(s).
 \end{split}
\]
Indeed integrate \(\log q+\log v_p+\int_{v_p}^{v_q}dw/w\), interchange the nonnegative integrals and then integrate \(\min(1,s/w)/w\).
This gives (1) by (6)–(7), taking the limit from below at \(p=r>0\).
For \(p>r\) both sides are \(-\infty\).

### Comparison in both directions

Subtract a constant \(b\) from both integrands of (1) and maximize the integral in \(p\), allowing zero.
This compares the integrals of the positive parts.
Integration against \(\beta^2 e^{\beta b}\,db\) gives the first inequality of (2) since
\(\int_{-\infty}^x(x-b)\beta^2 e^{\beta b}\,db=e^{\beta x}\).
To compute \(J_\beta\), integrate \(m(v)^\beta\) against \(-dp(v)\) and use
\[
 -m(v)^\beta p'(v)
    = m(v)^{1+\beta}/v^2
       -\frac{(m(v)^{1+\beta})'}{(1+\beta)v}.
\]
Both functions are locally absolutely continuous on \(v>0\) and \(m(v)^{1+\beta}/v\) tends to zero at both ends.
Integration by parts gives (2)'s identity.

For the converse estimate take independent uniform labels.
Fix a root \(x\) of label \(y\in(0,r/2)\) and set \(v=v_{2y}\).
Replace \(S\) by \(S_v=\min(S,vI)\) in spectral calculus.
The squared distance computed using \(S_v^{1/2}\delta_x\) can only decrease by comparison of the quadratic forms.
It is at most \(m(v)\) and equals \(m(v)\) less the squared length of projection onto the span, with closure, of \(S_v^{1/2}\delta_j\) for the other sites with label below \(y\).

To bound the expected loss, independently resample the root label too and include the root itself in that span if the new label is below \(y\).
The resulting projection \(P\) has trace at most \(y\) by the dimension of the selected coordinate domain.
At each fixed \(y\) this enlarged construction has the same stationary law whichever root was resampled.
Averaging over the type, the conditional expected loss is therefore at most
\(\mathrm t(S_v^{1/2}P S_v^{1/2})\le vy=m(v)/2\).
A variable in \([0,m]\) with mean at least \(m/2\) has \(\beta\)-moment at least \(2^{-\max(1,\beta)}m^\beta\), by convexity for \(\beta\ge1\) and the chord otherwise.
Integration over \(y\) gives (3).

### The polynomial factor on tensor powers

The case \(r=0\) in (2) is immediate.
Otherwise let \(L\) have the law of \(\log s\) under \(s^\alpha\,d\nu/M_\alpha\).
Finite second moment follows by boundedness of \(s\) and the factor \(s^\alpha\) near zero.
For the product law \(\nu_n\) of \(n\) independent copies of \(s\), use \(L_n\) for a sum of \(n\) independent copies of \(L\).
The tensor matrix has this product spectral law and the same constant diagonal property, first for powers and hence for spectral projections by uniqueness of measures on a compact interval.
Put
\[
          f(b)=e^{-\alpha b}\min(1,e^b),\qquad h_n(u)=\mathbb E f(L_n-u).
\]
The truncated first moment for \(\nu_n\) at \(e^u\) is
\(M_\alpha^n e^{(1-\alpha)u}h_n(u)\).
The formula for \(J_\beta\) becomes
\[
 \frac{J_\beta(\nu_n)}{M_\alpha^{n(1+\beta)}}=
                    \alpha\int_{\mathbb R} h_n(u)^{1+\beta}\,du.      \tag{8}
\]
This is at most one by Jensen's inequality and \(\int f^{1+\beta}=1/\alpha\).
In particular this proves the remaining bound of (2).

The interval about \(\mathbb E L_n\) of radius \(2\sigma_\alpha\sqrt n+1\) carries an integral of \(h_n\) at least \(3/(2e)\).
Indeed with probability at least \(3/4\) the interval contains the unit neighborhood of \(L_n\), where \(f(L_n-u)\ge e^{-1}\).
Hölder's inequality on this interval gives the lower bound in (4) by (3) and (8).

For the upper bound assume \(\sigma_\alpha>0\).
Split the law of \(L\) into two submeasures of equal positive mass \(b\), separated in increasing order by some \(\delta>0\), and a remainder.
For each summand choose the two parts together with probability \(2b\), independently.
On a success draw one point from each normalized part and use a fair coin to pick between them.
Otherwise use the normalized remainder when present.
Conditional on all choices except the coins, the sums in an interval of length \(\delta/2\) correspond to an antichain of subsets of the \(j\) successful trials.
Indeed each change from a lower to an upper point adds at least \(\delta\).
A uniform random maximal chain meets the antichain at most once and contains any fixed subset of size \(l\) with probability \(1/\binom jl\).
Thus the conditional probability of the interval is at most
\(2^{-j}\binom{j}{\lfloor j/2\rfloor}\le C/\sqrt{1+j}\).
For even \(j=2l\) use the product \(\prod_{i=1}^l(1-1/(2i))\le(1+l)^{-1/2}\), and the odd case is bounded by the preceding even case.
The probability that \(j<bn\) is \(O_b(1/n)\) by the variance bound.
Consequently every interval of this length has mass \(O_b(n^{-1/2})\).
Sum the exponentially decaying bounds for \(f\) along intervals of that length translated from \(u\) to obtain \(\sup h_n=O_{\nu,\beta}(n^{-1/2})\).
Since \(\int h_n=\int f<\infty\), (8) gives the asserted upper estimate.
If \(\sigma_\alpha=0\), (8) is exactly one.

### The threshold and the row types

For \(r>0\), (2) and Markov's inequality give
\[
         \Pr(D_n\ge e^{2na})
           \le\exp\{n\beta(\alpha^{-1}\log M_\alpha-2a)\}.
\]
As \(\alpha\downarrow0\), \(\alpha^{-1}\log M_\alpha\to2\ell\).
This follows from \(M_\alpha\to r\) when \(r<1\), and otherwise by monotone convergence of the difference quotients at zero after bounding \(s\) by one through rescaling.
The upper tail claim follows, including \(r=0\) directly.
When \(\ell\) is finite, \(T^*\) and its tensor powers are injective.
By [C1630 (7)](Yin_C_A1630_v1.md#distances-without-a-propagation-bound), \((2n)^{-1}\log D_n\) has mean \(\ell\) for every order.
It is bounded above by \(\log\|T\|\).
The upper tail result at every \(a>\ell\) gives convergence of its positive excess over \(\ell\) to zero in mean.
The mean deficit is the same, proving the claim below \(\ell\).
The application uses exactly the individual and uniform equivalences of C1697.

Finally to arrange constant diagonals, take \(T\otimes I_k\) and change its row basis at every group site to the \(k^2\) vectors
\[
         k^{-1/2}\sum_{j=0}^{k-1} e^{2\pi i b j/k}
                         e_j\otimes e_{j+c},\qquad 0\le b,c<k ,
\]
where types are numbered modulo \(k\).
They form an orthonormal basis by the shifts and the finite geometric sums.
For \(f(S)\otimes I_k\) the second factor eliminates all cross terms at each such vector, so its diagonal equals the normalized trace at every site and type.
The normalized law stays the same.
This is an auxiliary analytic modification and is not required to preserve integral entries.

### Sources for the two local estimates

After [R2452](../audits/reviews/Yin_R_A2452_v1.md#scope-and-attribution) I checked the following attributions.
Both estimates are proved above.

* The tangent inequality in (7) is the concave version of Klein's inequality.
  In [Wirth, Lemma 5.9, p. 35](../literature/pdf/Wir18--arxiv-v2.pdf#page=35), use the convex function \(-\gamma\) extended by its tangent below zero, with \(\rho_1=A,\rho_0=B\).
  The extension is continuously differentiable and Lipschitz, and the inputs are bounded in a finite trace.
* The interval estimate uses Sperner's bound in the argument of [Erdős, Theorem 1, p. 898](../literature/pdf/Erd45--journal.pdf#page=1).
  Changing the two choices at each trial to signs makes the coefficients at least \(\delta/2\), so after scaling by \(2/\delta\) the interval fits inside an open interval of length two.
  For Lubell's count of maximal chains and its normalization see [Stanley, PDF p. 21](../literature/pdf/Sta19--garsiafest.pdf#page=21) and [p. 23](../literature/pdf/Sta19--garsiafest.pdf#page=23).

## Current assessment

[Selected decision](#decision-reviewed-prediction-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:24 |
| status | open |
| reason | Independent verification is pending for the selected compression, the independent order estimate and the tensor rates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison, moment bounds and tensor exponents, the density test and its range for A0006. |
| argument | [Argument](#argument) | Selection by distance, tangent inequality, clipping, change of probability, interval estimates and row basis change. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary trace and formula (7) for injective operators under arbitrary jointly stationary orders. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Torsion-free individual and uniform reduction to injective scalar coordinates. |

### Decision reviewed-prediction-powers

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:31 |
| status | proved |
| reason | The upper comparison and the independent order estimate give the asserted tensor rates. I checked the two source attributions separately after the review. The torsion-free thresholds remain to be established. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison, moment bounds and tensor exponents, the density test and its range for A0006. |
| argument | [Argument](#argument) | Selection by distance, tangent inequality, clipping, change of probability, interval estimates and row basis change. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary trace and formula (7) for injective operators under arbitrary jointly stationary orders. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Torsion-free individual and uniform reduction to injective scalar coordinates. |
| review | [R2452](../audits/reviews/Yin_R_A2452_v1.md#finding) | Entire argument and scope of the threshold reduction, including all endpoint cases and both rates. The cited attributions added after review are outside this finding. |
