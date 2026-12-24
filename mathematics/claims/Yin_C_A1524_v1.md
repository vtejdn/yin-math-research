---
author: Yin
---
# Integrating against polynomial tests and the point at infinity

A single logarithmic test on a monic polynomial treats all its roots together.
At a root it omits the whole vanishing factor.
For example, at \(w=1\) the test on \(w^2-1\) omits both factors, whereas separate tests on \(w-1,w+1\) retain \(\log 2\).
A test at infinity permits a total weight less than one on the polynomial tests.

I obtained the comparison on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It extends the directional argument of [C1520](Yin_C_A1520_v1.md#statement) to fiber averages and expanding circles.

## Statement

A test \(p\) is a monic complex polynomial of positive degree \(m_p\) or the symbol \(\infty\).
For a polynomial test set
\[
  k_p(w)=\frac{\log^\#|p(w)|}{m_p},\qquad
  \int u\,d\lambda_{p,t}
     =\int_{\mathbb T}\frac1{m_p}
             \sum_{p(z)=e^{-t}\xi}u(z)\,d\xi \qquad(t\ge0),           \tag{1}
\]
counting roots with multiplicity and using Haar probability.
Here \(\log^\#0=0\) and \(\log^\#\) agrees with \(\log\) elsewhere.
Set \(k_\infty=0\) and take \(\lambda_{\infty,t}\) to be the uniform probability on the circle about zero of radius \(e^t\).

Let \(b\ge1\) and \(F:\mathbb C^b\to[-\infty,\infty)\) be Borel, bounded above on compact sets, with all coordinate slices in the class of [C1519 (1)](Yin_C_A1519_v1.md#statement), including identically minus infinite slices.
Use mass bounds \(D_i\ge0\) in coordinate \(i\).
For each \(i\) take a compactly supported planar probability \(\mu_i\), a nonempty finite set \(S_i\) of tests with positive weights \(\theta_{i,p}\) of sum one, and \(c_i\ge0\).
Suppose
\[
              \int\log|z-w|\,d\mu_i(z)
                \ge \sum_{p\in S_i}\theta_{i,p} k_p(w)-c_i
                                \qquad(w\in\mathbb C).               \tag{2}
\]
For \(\mathbf p\in\prod_i S_i\) and \(s\in[0,\infty)^b\), put
\[
               f_{\mathbf p}(s)=
                       \int F\,d\bigotimes_i\lambda_{p_i,s_i}.
\]
Suppose \(f_{\mathbf p}(0)\) is finite and nonnegative for every choice and that for every nonzero \(v\in\mathbb Z_{\ge0}^b\)
\[
 \begin{split}
   a_{\mathbf p}(v)&=-\lim_{t\to\infty} f_{\mathbf p}(tv)/t
                         \quad\text{exists and is finite},\\
   f_{\mathbf p}(tv)&\ge-t a_{\mathbf p}(v)\qquad(t\ge0).             \tag{3}
 \end{split}
\]
Then
\[
                     \int F\,d\bigotimes_i\mu_i\ge-\sum_i D_i c_i .  \tag{4}
\]
The numbers \(a_{\mathbf p}(v)\) may be negative.

## Argument

### Means of one potential

For fixed \(t\), (1) gives a compactly supported probability.
Indeed all roots lie in a bounded disk and the multiset depends continuously on the right side.
For the latter assertion take a converging sequence of right sides and arbitrary enumerations of the roots.
Every subsequence has a further subsequence on which the enumerations converge, and taking limits of the monic factorizations identifies the limiting multiset.
This gives continuity of the averages for continuous functions and measurability for Borel functions by monotone classes.

Take \(u=C+\int(\log|z-w|-\log^+|w|)\,d\gamma(w)\) with finite \(C\) and \(\gamma(\mathbb C)\le D\).
Write \(M_p(t;u)=\int u\,d\lambda_{p,t}\).
Then
\[
 \begin{split}
 M_p(t;u)&=C+\int\big(K_p(t,w)-\log^+|w|\big)\,d\gamma(w),\\
 K_p(t,w)&=\frac{\max(-t,\log|p(w)|)}{m_p}
                                       \quad(p\ne\infty),\\
 K_\infty(t,w)&=\max(t,\log|w|).
 \end{split}                                                         \tag{5}
\]
Here \(\log0=-\infty\).
Multiply the factors \(w-z\) in (1) to obtain \(p(w)-e^{-t}\xi\), then use the [circle formula](Yin_C_A1519_v1.md#circular-means).
Interchange of integrals uses an upper bound on the normalized kernel on the bounded support of the averaging law.
The difference \(K_p(0,w)-\log^+|w|\) is bounded by a constant depending only on \(p\), by monicity at infinity and continuity elsewhere.

The means in (5) are finite, convex and \(D\)-Lipschitz in \(t\), and their slopes at infinity are \(-q_p(u)\), where
\[
 q_p(u)=\gamma\{w:p(w)=0\}/m_p\quad(p\ne\infty),\qquad
 q_\infty(u)=-\gamma(\mathbb C).
\]
This follows by dividing the change in (5) by \(t\) and applying bounded convergence.
Moreover
\[
     L_p(u)=\lim_{t\to\infty}\big(M_p(t;u)+tq_p(u)\big)
          =C+\int\big(k_p(w)-\log^+|w|\big)\,d\gamma(w) .              \tag{6}
\]
Indeed the adjusted kernels decrease pointwise to the indicated values, including at the roots and in the expanding-circle case.
The limit may be minus infinity.
By (2), integration of the representation of \(u\) gives
\[
           \int u\,d\mu_i\ge
             \sum_{p\in S_i}\theta_{i,p} L_p(u)-D c_i .               \tag{7}
\]
All integrands after normalization have upper bounds on the required sets, and the weights sum to one.

### Successive limits

Here are the details of the induction to account for the different tests and the signs of the slopes.
For any two tests the means of a finite-constant potential at time zero differ by at most a constant times \(D\), by (5).
Also for a constant \(C_p\) depending only on the test,
\[
               u(y)\le M_p(0;u)+D\big(C_p+\log(1+|y|)\big)            \tag{8}
\]
by \(|y-w|\le(1+|y|)\max(1,|w|)\).
These comparisons and the Lipschitz bounds, written as one-sided inequalities, include identically minus infinite slices.

Consequently \(f_{\mathbf p}\) is finite everywhere and Lipschitz with difference bound \(\sum_i D_i|s_i-s_i'|\), by successive integration.
All interchanges use compact upper bounds.
The common Lipschitz bound of \(-f_{\mathbf p}(tv)/t\) as functions of \(v\) extends (3) from integer directions first to rational directions by scaling and then to all real nonnegative directions by approximation.
Thus \(a_{\mathbf p}\) is positively homogeneous, vanishes at zero and satisfies the same Lipschitz bound.

Fix \(p_1\) and write \(\mathbf p'\) for the other tests.
The number \(q=a_{\mathbf p}(1,0,\ldots,0)\) is independent of \(\mathbf p'\), by the bounded comparisons at time zero in those coordinates.
For \(y\in\mathbb C^{b-1}\), form
\[
       G(y)=\lim_{t\to\infty}
          \left[\int F(z,y)\,d\lambda_{p_1,t}(z)+tq\right].           \tag{9}
\]
The limit is decreasing.
In fact the integral before adding \(tq\) is at most \(f_{\mathbf p}(t,0)\) plus a constant depending on \(y,\mathbf p'\), by (8).
For any first-coordinate slice \(u\) with finite constant this implies \(q_{p_1}(u)\ge q\).
Now use monotonicity in (6), with the identically minus infinite case immediate.
The function \(G\) is Borel by using integer times and is bounded above on compacts by the value at zero time.
Its remaining coordinate slices belong to the same classes by the two closure assertions of [C1519](Yin_C_A1519_v1.md#statement).

Let \(g_{\mathbf p'}\) be the remaining product means of \(G\).
By monotone convergence with a common upper bound and (3),
\[
 \begin{split}
   g_{\mathbf p'}(s')&=\inf_{t\ge0}\big(f_{\mathbf p}(t,s')+qt\big)
                                          \ge-a'_{\mathbf p'}(s'),\\
   a'_{\mathbf p'}(s')&=\sup_{t\ge0}\big(a_{\mathbf p}(t,s')-qt\big).
 \end{split}                                                         \tag{10}
\]
The supremum is finite by the Lipschitz bound from \((t,0)\), and is positively homogeneous with value zero at zero.
Thus \(g_{\mathbf p'}\) is finite and \(g_{\mathbf p'}(0)\ge0\).
Testing \(Rt\) in the infimum for \(g_{\mathbf p'}(Rv')\), dividing by \(R\) and sending \(R\) to infinity gives an upper limit at most \(-a_{\mathbf p}(t,v')+qt\).
Take the infimum over \(t\) to see that (10) gives the actual slopes as well.
Hence (3) holds for \(G\).

### Integrating

Induct on \(b\), taking the empty tuple case to be a nonnegative constant by the hypothesis at zero.
For each choice of \(p_1\) induction gives
\[
          \int G\,d\mu'\ge-\sum_{i>1}D_i c_i,\qquad
                   \mu'=\bigotimes_{i>1}\mu_i .
\]
This integral is finite by compact support.
Set \(u(z)=\int F(z,y)\,d\mu'(y)\), a first-coordinate potential by C1519.
By monotone convergence in (9) with an upper bound on the compact support of \(\mu'\),
\[
                \lim_{t\to\infty}\big(M_{p_1}(t;u)+tq\big)
                                       =\int G\,d\mu'.
\]
Finiteness excludes an identically minus infinite \(u\) and forces \(q=q_{p_1}(u)\), including when \(p_1=\infty\).
Thus the integral equals \(L_{p_1}(u)\) for each choice of test.
Apply (7) to \(u,\mu_1\) to obtain (4).

## Current assessment

[Selected decision](#decision-reviewed-polynomial-means)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:55 |
| status | open |
| reason | The fiber means, conventions at roots and induction with signed slopes await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integration of separately logarithmic potentials by monic polynomial tests and the point at infinity. |
| argument | [Argument](#argument) | Use the circular mean on the fibers of each polynomial or expanding circles at infinity and identify the directional slopes after removing one coordinate at a time. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circular means, normalization and closure of slice classes. |
| support | [C1520](Yin_C_A1520_v1.md#decision-reviewed-successive-tests) | Directional induction for finite scalar centers. |

### Decision reviewed-polynomial-means

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:57 |
| status | proved |
| reason | I accept the fiber means and the induction after checking the normalization at roots, both signs of the slopes and the limiting integrals against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integration of separately logarithmic potentials by monic polynomial tests and the point at infinity. |
| argument | [Argument](#argument) | Use the circular mean on the fibers of each polynomial or expanding circles at infinity and identify the directional slopes after removing one coordinate at a time. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circular means, normalization and closure of slice classes. |
| support | [C1520](Yin_C_A1520_v1.md#decision-reviewed-successive-tests) | Directional induction for finite scalar centers. |
| review | [R1483](../audits/reviews/Yin_R_A1483_v1.md#finding) | Independent inspection of the full statement and proof, including repeated roots, the expanding circles and the example at one. |
