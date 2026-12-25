---
author: Yin
---

# An exact drift and variance criterion with invariant parameters

For two group ring weights over a fixed abelian action, allow a periodic part together with an ergodic quotient on the character group.
At each invariant parameter and quantile we measure the variance rate \(V\) of the centered sums and the absolute drift \(d\).
The distribution of \(d/V\) weighted by \(V\) decides all positive logarithmic moments.
Both quantities can vanish on the same set, even when the ratio is unbounded nearby.

I obtained the criterion on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the conditional calculation in C1839](Yin_C_A1839_v1.md#statement) with [the small variance estimates of C1841](Yin_C_A1841_v1.md#statement).
For an ergodic action compare [the single drift test in C1835](Yin_C_A1835_v1.md#statement).

## Statement

Take \(X=B-CUv,\ b,\alpha,T,\Lambda,f,h,\mu,g,E_P,E_I\) as in [C1840](Yin_C_A1840_v1.md#statement), including the independent uniform quantile \(p\).
Restrict the abelian character group to
\[
              H_0=\sum_{j\in\mathbb Z}\alpha^j\Lambda
\]
for the analysis of \(f\).
Here \(P\) denotes the subgroup of \(H_0\) killed elementwise by some \((\alpha^a-I)^l\) with positive integers \(a,l\) which may vary.
Assume that \(\alpha^m\) fixes \(P\) pointwise for some positive integer \(m\).
In particular one may take any direct sum of an action with no nonzero periodic character and one of finite order.
The restriction to \(H_0\) affects only evaluation of the observables, since the translating characters of the two weights do not enter \(f\).

Set
\[
  V=\sum_{j\in\mathbb Z}E_I(g\cdot g\circ T^j),\quad d=|\mu|,\qquad
  \nu(A)=\mathbb E\big[V\mathbf1_{\{V>0,\ d/V\in A\}}\big]
                        \qquad(A\subset[0,\infty)\text{ Borel}).
\]
Use the ratio only on \(V>0\).
For \(W_X=(-\log(|X|/b))_+\) and each \(k>0\),
\[
 \boxed{\quad \tau W_X^k<\infty\quad\Longleftrightarrow\quad
                      \int H_k(z)\,d\nu(z)<\infty,\qquad
 H_k(z)=
   \begin{cases}
     1 & k<2,\\
     \log^+(1/z) & k=2,\\
     z^{2-k} & k>2 .
   \end{cases} \quad}                                               \tag{1}
\]
Use right limits at zero.
Thus, for instance, the test at order three integrates \(V^2/d\) on \(V>0\), counting zero drift there with the infinite value.
For scalar weights the free letter may be omitted.

More precisely let \(D_t(f)\) be the excess mean interval gain in C1840, and put
\[
 \Phi(w)=w/(e^{2w}-1),\quad \Phi(0)=1/2,\qquad
 Q(t)=\int\Phi(tz)\,d\nu(z),\quad
 U_j(t)=\int(1+tz)^{-j}d\nu(z).
\]
For every \(\epsilon>0\) and positive integers \(j,N\) there is a constant \(C\) depending on the data, \(\epsilon,j,N\), such that
\[
                |tD_t(f)-Q(t)|\le \epsilon U_j(t)+C t^{-N}
                                      \qquad(t\ge1).                 \tag{2}
\]
For an absolute \(c>0\) one also has
\[
               tD_t(f)\ge c\,\nu([0,1/t])-C_N t^{-N}.                \tag{3}
\]

## Argument

### Conditional laws and summable diameters

All finite dimensional laws of \(f\) along the action use only the indicated labels, by the Fourier approximation in C1840.
Thus we may work on the Haar dual of \(H_0\) by restriction, with \(p\) unchanged.
The invariant conditional means of functions of these coordinates also agree, by taking limits of averages as in [C1839](Yin_C_A1839_v1.md#random-variance).
For \(E_P\) use Fourier restriction to \(P\).
The conditional law at \(x,p\) for \(E_P\) keeps \(p\) and multiplies \(x\) by a Haar element of the closed subgroup annihilating \(P\).
Indeed on characters this keeps exactly the frequencies in \(P\), since characters of \(H_0/P\) separate points.
For the latter fact, a homomorphism to the circle on a cyclic subgroup can be extended one generator at a time by taking roots to meet the least positive relation, or choosing the new value freely if there is none.
Here \(H_0\) is countable.
This identifies the conditional expectation by density and contraction, with the formula valid for integrable functions by truncation.
Since invariant functions are in the factor by C1839 and its action has period dividing \(m\), the conditional law for \(E_I\) averages those for \(E_P\) at \(T^i x,p\), \(0\le i<m\).
It is stationary under \(T\), which transports each component law to the next by Haar invariance.
All moment and cumulant statements for these laws may be taken off a common null set, using countably many integer times and orders.

For each \(k\ge2\) and tuple \(u=(0,u_2,\ldots,u_k)\) of integers, write \(A_u\) for the conditional cumulant given \(P\) of the \(g\) at these times.
With \(\Delta(u)=\max_i u_i-\min_i u_i\),
\[
                \sum_u (1+\Delta(u))\|A_u\|_s<\infty
                               \qquad(1\le s<\infty).                \tag{4}
\]
To see this, \(H_0/P\) is torsion-free since \(H_0\) is and \(P\) is a union of kernels.
It has no nonzero periodic element, since \((\alpha^a-I)x\in P\) implies \(x\in P\) by using a common multiple and one more power.
Apply [the fixed time span bound of C1834 (1)](Yin_C_A1834_v1.md#statement) on the quotient to the images of the fixed labels.
In [the connected graph argument of C1839](Yin_C_A1839_v1.md#conditional-cumulants), for a nonzero contribution from a box of radius \(M\), every edge is thus of length at most \(C_k(1+\log M)\).
The diameter has the same bound up to the factor \(k-1\).
The extra factor in (4) is therefore summable in the dyadic proof there.
For integer \(s\) the resulting bound at fixed \(p\) is at most \(C_{k,s}(1+|\log(p(1-p))|)^k\) by the approximation data in C1840.
Integration gives (4), also for intermediate \(s\).

### Linear cumulants on the stationary components

For each \(k\) define the invariant majorant and coefficient
\[
  R_k=\sum_u (1+\Delta(u))\max_{0\le i<m}|A_u\circ T^i|,\qquad
  a_k=\frac1m\sum_{i=0}^{m-1}\sum_u A_u\circ T^i.
\]
Then \(R_k\) has all finite moments by (4), \(|a_k|\le R_k\), and \(a_2=V\).
Use the centered observable \(f-\mu\) under the stationary component law.
Under each of the \(m\) phase laws in its mixture, the mean of a sum over an interval is bounded in modulus by \(m\max_{0\le i<m}|(h-\mu)\circ T^i|\), since the cycle mean is zero.
Joint cumulants of orders \(k\ge2\) are unchanged on replacing \(f-\mu\) by \(g\) at every time, as their difference is deterministic at each phase.
For the sum over one interval of length \(n\), each phase gives cumulant
\[
                       n a_k+O_m(R_k).
\]
Indeed, for each tuple \(u\) sum its translated cumulant over positions of the first time in the interval.
The translates cycle through the \(m\) phases, so averaging over complete cycles gives the displayed main term after summing over \(u\).
At most \(\Delta(u)\) positions are lost at the ends to fit the other times and fewer than \(m\) terms remain outside complete cycles before those losses.
For joint cumulants of sums using two or more disjoint intervals with repeats allowed, the bound is \(R_k\) alone.
For fixed \(u\) the first time must be within \(\Delta(u)\) sites of the end facing a second specified interval.

These bounds give the same leading terms under \(E_I\) with remainders bounded by invariant random variables \(B_k\) having all finite moments.
To verify this, use the formal variables with squares zero of [C1829](Yin_C_A1829_v1.md#connected-sets-of-indices), one per slot for the interval sums.
In each phase the logarithm of the moment polynomial has a common part whose coefficient on each subset of at least two slots using just one interval is its length times \(a_j\) for the subset size \(j\), zero elsewhere.
The remaining coefficients are bounded as above.
Factor the exponential of the common part out of the average of the moment polynomials.
Taking the logarithm leaves the common part plus the logarithm of an average of exponentials of remainders.
Each of the latter coefficients is a polynomial in boundedly many remainder coefficients, with no dependence on the interval lengths in the polynomial.
This proves the assertion and gives \(B_k\) uniform over all such choices at order \(k\).
The stationary means vanish.

Choose a common invariant scale \(R\ge1\) having all finite moments with \(R_k+B_k\le C_k R\) for each \(k\).
For instance take one plus the sum of \(2^{-k}(R_k+B_k)/(1+\|R_k+B_k\|_k)\) over \(k\ge2\).
For each finite norm the tail converges in that norm.
Write \(\sigma=1\) for \(\mu\le0\), \(-1\) otherwise.
Then
\[
             G=\sigma(f-\mu)/R
\]
on the stationary component laws satisfies all hypotheses of C1841 with uniform constants, including the mixed cumulant bounds, and \(v=V/R^2\).
In particular \(V\ge0\), and \(\nu\) is finite.

### The scaled drift

Let \(K(t)\) be the component gain at cost \(t\) for \(\sigma(f-\mu)-d\).
Then \(D_t(f)=\mathbb E K(t)\) by the complement argument in [C1824](Yin_C_A1824_v1.md#fluctuations-and-the-left-factor).
The limit defining the gain can be integrated by [C1830 (3)](Yin_C_A1830_v1.md#distributing-the-cost), whose error \(t/n\) is independent of the component.
For \(s=t/R,\ v>0\), put \(w=td/V\).
By scaling and C1841 (3),
\[
  tK(t)=R^2 s k_s(G-d/R)
      \le C_q\big(V(1+w)^{1-q/2}+R^2 s^{2-q}\big)                    \tag{5}
\]
for each even \(q\ge4\), dropping the first term when \(v=0\).
Here \(s(d/R)/v=w\).
In the rest of the proof omit contributions involving \(w\) where \(v=0\).

Take \(q>N+2\) and \(q/2-1>j\).
The second term in (5) has integral \(O(t^{-N})\).
For \(w\) above a sufficiently large constant, the first term plus \(V\Phi(w)\) is at most \(\epsilon V(1+w)^{-j}\) by exponential decay of \(\Phi\).
For bounded \(w\) discard the region
\[
                        R>\sqrt t\quad\text{or}\quad v<s^{-2N-2}.
\]
The integral of \(V\) there is \(O(t^{-N})\), since \(v\) is bounded, \(R\) has all finite moments and \(s\ge\sqrt t\) on the second part outside the first.
Everywhere else on bounded \(w\),
\[
                     tK(t)/V-\Phi(w)\longrightarrow0
\]
uniformly by C1841 (4).
Indeed any violating sequence has a subsequence with convergent \(w\), and \(s\to\infty\).
Thus the absolute error is at most \(\epsilon V(1+w)^{-j}\) there for large \(t\), proving (2).
For \(w\le1\) on the retained region this also gives \(tK(t)\ge V\Phi(1)/2\) since \(\Phi\) is decreasing.
Nonnegativity outside gives (3).
All estimates extend to bounded \(t\ge1\) with enlarged constants by (5).

### The moment test

For \(k<2\) use the inverse square bound of C1840 with period \(m\).
For \(k\ge2\) use the quotient \(Y\) and functions \(M(t),J(t)\) in [C1840 (4)](Yin_C_A1840_v1.md#two-scales-of-interval-gain).
The product comparisons there, with an exponential error and at most a constant dilation for large \(t\), give finiteness of \(\tau W_X^k\) exactly when the corresponding moment of \((-\log |Y|)_+\) is finite.
By integration of the tail this means \(\int_1^\infty t^{k-2} M(t)\,dt<\infty\), since for \(w\ge0\) the integral of \(t^{k-2}(w-t)_+\) from zero to infinity is \(w^k/(k(k-1))\), and the first moment is finite.
In C1840 (4) take the shift \(t/4\).
This permits replacement of \(M(t)\) by \(D_t(f)\) in the finiteness test in both directions.

Now integrate (3) and the upper bound (5) with \(t^{k-3}\) on \(1\le t<\infty\), choosing \(N>k,\ q>2k+4\).
The lower test integrates \(\int_1^{1/z}t^{k-3}\,dt\) on \(0\le z\le1\), infinite at zero.
It gives necessity in (1) since \(\nu\) is finite.
For the upper test
\[
           \int_1^\infty t^{k-3}(1+tz)^{1-q/2}\,dt
                       \le C_{k,q}(1+H_k(z))
\]
by splitting at \(1/z\) when \(0<z<1\) and using decay directly for \(z\ge1\).
Thus the same test suffices.
The scalar convention follows from C1840.

## Current assessment

[Selected decision](#decision-reviewed-weighted-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:56 |
| status | open |
| reason | The component bounds, scaling and necessity at the critical order await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted ratio criterion for all logarithmic moments with periodic and ergodic components. |
| argument | [Argument](#argument) | Conditional cumulant remainders, scaling on the stationary laws, uniform interval approximation and integration. |
| dependency | [C1840](Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Operators, approximation data, period bound, quotient comparisons and the scalar case. |
| dependency | [C1839](Yin_C_A1839_v1.md#decision-reviewed-conditional-blocks) | Conditional cumulant estimates and invariant averaging. |
| dependency | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Fixed label span estimate on the quotient. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Formal moment and cumulant identities. |
| dependency | [C1841](Yin_C_A1841_v1.md#decision-reviewed-small-variance) | Uniform small variance gain estimate and limiting kernel. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Complement argument on positive drift. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Finite length error for the conditional gain. |
| support | [C1835](Yin_C_A1835_v1.md#decision-reviewed-moment-test) | Comparison with the ergodic criterion. |

### Decision reviewed-weighted-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:00 |
| status | proved |
| reason | I accept the proof. Removing the common leading cumulants before averaging over the periodic phases gives uniform remainders after scaling. This justifies the weighted drift criterion even at simultaneous zeros. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted ratio criterion for all logarithmic moments with periodic and ergodic components. |
| argument | [Argument](#argument) | Conditional cumulant remainders, scaling on the stationary laws, uniform interval approximation and integration. |
| dependency | [C1840](Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Operators, approximation data, period bound, quotient comparisons and the scalar case. |
| dependency | [C1839](Yin_C_A1839_v1.md#decision-reviewed-conditional-blocks) | Conditional cumulant estimates and invariant averaging. |
| dependency | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Fixed label span estimate on the quotient. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Formal moment and cumulant identities. |
| dependency | [C1841](Yin_C_A1841_v1.md#decision-reviewed-small-variance) | Uniform small variance gain estimate and limiting kernel. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Complement argument on positive drift. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Finite length error for the conditional gain. |
| support | [C1835](Yin_C_A1835_v1.md#decision-reviewed-moment-test) | Comparison with the ergodic criterion. |
| review | [R1805](../audits/reviews/Yin_R_A1805_v1.md#finding) | Independent inspection of the three conclusions, the conditional laws and all input interfaces. |
