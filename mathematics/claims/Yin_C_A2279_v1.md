---
author: Yin
---

# Uniform spectral cuts and logarithmic means after trimming under short free moment tests

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route), for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The estimates allow the complex coefficients, the labels and the spectral cut to depend on the comparison.
The cut estimate uses the scaled resolvent in [C2275](Yin_C_A2275_v1.md#statement).
For logarithms a separate argument compares the integral on each unit of positive mass with a loss of only \(O(1/L)\) mass at its ends.

## Statement

Take \(m\ge2\) groups \(G_i\) constructed as in [C2276](Yin_C_A2276_v1.md#statement), each by a fixed tree of free products and direct products by torsion-free abelian groups with arbitrary markings of prescribed sizes.
Compare two joint evaluations of their canonical tuples.

* The reference evaluation is in the free product of the \(G_i\), denoted by hats.
* In the other evaluation use trace-preserving copies of their group von Neumann algebras in a finite tracial von Neumann algebra with a faithful normal tracial state.
  Take the positive integer \(L\) of C2275.
  Assume all alternating products of at most \(2L\) individually centered elements have trace zero.

Use summed traces on matrices.
Fix the form of a rectangular expression \(X\) using complex scalars, marks, arithmetic, adjoints, blocks and affiliated Moore–Penrose inverses.
Ordinary inverses can be used where defined on both sides.
Constants below depend only on the construction and expression, including their sizes.
Set \(N=L+1\).

### All spectral cuts

For self-adjoint evaluations the following holds for both strict and weak cuts, uniformly in \(c\in\mathbb R\),
\[
 \left|\mathrm t\mathbf1_{(-\infty,c]}(X)
      -\mathrm t\mathbf1_{(-\infty,c]}(\widehat X)\right|
                           \le C\frac{\log N}{N}.                        \tag{1}
\]
The same estimate holds for every singular value cut of an arbitrary rectangular expression, including its zero atom.

### Logarithmic means

Put \(r=\operatorname{rk}(\widehat X)\), an integer.
Use decreasing positive singular values \(\sigma_X,\sigma_{\widehat X}\), counted with their trace masses as in C2276.
There is a constant \(D>0\) such that, with \(\delta=D/N\), for all sufficiently large \(N\) one has \(\delta<1/2,\ \operatorname{rk}(X)\ge r-\delta\) and
\[
 \boxed{
 \left|\frac{1}{1-2\delta}
          \int_{j-1+\delta}^{j-\delta}\log\sigma_X(u)\,du
       -\int_{j-1}^{j}\log\sigma_{\widehat X}(u)\,du\right|
                       \le C\frac{\log N}{N}\qquad(1\le j\le r).
 }                                                                       \tag{2}
\]
The same error bound holds for every initial portion when the trimmed intervals are stretched back to unit length and concatenated.
If \(r=0\) there is no integral to compare.
No determinant-class assumption on \(X\) is needed.

In particular, for a pair of infinite order group elements with no freely nontrivial relation on at most \(2L\) powers, (1) and (2) apply to expressions of fixed form in **arbitrary powers** of the two, compared with two free generators.
For the markings of [C2261](Yin_C_A2261_v1.md#a-sequence-of-generating-pairs) take \(L=\lfloor m_j/8\rfloor\) once positive.
For the pairs of [C2266](Yin_C_A2266_v1.md#statement) take their parameter \(L\).
The estimates alone leave open the contribution of the deleted mass to the logarithm.

## Argument

### Counts and location on the logarithmic axis

We may use [C2275 (3) and (4)](Yin_C_A2275_v1.md#elimination-and-resolvents) with the scalar base.
For each fixed expression the free rank of a graph system is at most its number of variables, bounded independently of all evaluations.
Use relative inverses in place of allowed ordinary inverses.
This also gives bounds of fixed size for any fixed further operations, such as a shift by a scalar.
The kernel comparison gives
\[
                 |\operatorname{rk}(X)-r|\le K/N                         \tag{3}
\]
for a constant \(K\).

Write \(\mu,\hat\mu\) for the laws of \(\log\sigma_X,\log\sigma_{\widehat X}\) on their positive mass intervals.
For a finite positive measure \(\rho\) on the real line set
\[
     G_\rho(y)=\int w(u-y)\,d\rho(u),\qquad
                      w(v)=\frac{e^{2v}}{1+e^{2v}} .
\]
By taking the complement of the test with \(s=e^{2y}\) in C2275 (3), which removes the kernel exactly, we have
\[
                      \sup_y|G_\mu(y)-G_{\hat\mu}(y)|\le K/N .           \tag{4}
\]
For \(1\le j\le r\) put \(m_j=\int_{j-1}^j\log\sigma_{\widehat X}(v)\,dv\), using local indices independent of the marking notation.
By [C2276 (1)](Yin_C_A2276_v1.md#statement) the \(j\)-th unit of \(\hat\mu\) has mass at distance at least \(b>0\) from \(m_j\) bounded by \(C e^{-\alpha b}\).
Choose \(H=C_1\log N\) large enough that this bound at \(H\), and \(e^{-H}\), are at most \(1/N\).
We take \(N\) sufficiently large throughout, as (1) at bounded \(N\) follows by increasing its constant.

At every \(y\) outside the closed intervals of radius \(2H\) about the \(m_j\), \(G_{\hat\mu}(y)\) differs from \(\#\{j:m_j>y\}\) by \(O(1/N)\).
This follows by discarding the indicated tails and using
\(\left|w(v)-\mathbf1_{v>0}\right|\le e^{-2|v|}\).
If \(y\) is outside the intervals of radius \(3H\), bound \(\mu((y,\infty))\) above by \(G_\mu(y-H)+O(e^{-2H})\) and below by \(G_\mu(y+H)-O(e^{-2H})\).
The constants use the bounded total mass.
By (4) this gives
\[
  \left|\mu((y,\infty))-\#\{j:m_j>y\}\right|\le K'/N ,
                                                                    \tag{5}
\]
and the same proof allows equality at the cut.
In particular the mass outside the union of the intervals of radius \(4H\) is \(O(1/N)\), by subtracting counts across each gap and using (3) at the lower end.
There are at most \(r+1\) gaps.

We will also use a bound for the \(j\)-th unit without assuming a gap between centers.
At \(y=m_j+4H\), \(G_{\hat\mu}(y-H)\le j-1+O(1/N)\) by the tail estimate for units \(j,\ldots,r\).
At \(y=m_j-4H\), \(G_{\hat\mu}(y+H)\ge j-O(1/N)\) by that estimate for units \(1,\ldots,j\).
The same sandwich and (4) therefore give, with one sufficiently large \(D>K\),
\[
       |\log\sigma_X(v)-m_j|\le4H
        \quad\text{for almost every }j-1+\delta<v<j-\delta ,
                   \qquad \delta=D/N.                                  \tag{6}
\]

### Recovering the sign

For the self-adjoint case apply the preceding facts with \(T=X-cI\) in place of \(X\).
The constants are independent of \(c\), which is just another scalar slot.
By the spectral theorem
\[
       \mathrm t(\operatorname{sign} T)=
       \frac{2}{\pi}\int_{\mathbb R}
             e^y \operatorname{Re}\mathrm t((T-i e^y I)^{-1})\,dy .
\]
Use sign zero at zero.
For an eigenvalue parameter \(v\ne0\) the integrand before \(2/\pi\) is
\(\operatorname{sign}(v)/(2\cosh(y-\log|v|))\), of absolute integral \(\pi/2\), justifying the formula also for affiliated operators.

Integrate the difference on the union of intervals of radius \(5H\) about the centers for \(T\).
The integrand difference is \(O(1/N)\) by C2275 (4), so this costs \(O(H/N)\).
Outside, the two laws of \(\log|v|\) each have only \(O(1/N)\) mass beyond the intervals of radius \(4H\), by (5) and the free tails.
For the remaining mass the omitted integral is \(O(e^{-H})\) per unit by the kernel just displayed.
This proves the sign comparison, including the case of no centers.
Use (3) for the kernel at the cut to recover both spectral counts from the total dimension and the sign.
For rectangular \(X\) apply this to \(X^*X\) with the squared singular threshold, using spectral calculus.
This proves (1).

### Recovering each logarithmic mean

Form \(\rho\) by pushing forward Lebesgue measure under \(\log\sigma_X\) on the \(r\) trimmed intervals in (6) and multiplying by \(1/(1-2\delta)\).
It has mass \(r\).
The total variation distance to \(\mu\) is \(O(1/N)\), since the removed mass is at most \(K/N+2r\delta\) and renormalization adds \(2r\delta\).
By (4) this gives \(\sup_y|G_\rho(y)-G_{\hat\mu}(y)|\le C/N\).
In fact
\[
             \int_{\mathbb R}|G_\rho(y)-G_{\hat\mu}(y)|\,dy
                                    \le C H/N .                          \tag{7}
\]
Inside the intervals of radius \(5H\) use the supremum bound.
Outside, compare each unit to \(\mathbf1_{m_j>y}\) separately.
For the trimmed unit (6) bounds the difference by \(e^{-2(|y-m_j|-4H)}\).
For the free unit, putting \(b=|y-m_j|\), the difference is at most \(Ce^{-\alpha b/2}+e^{-b}\) by cutting at distance \(b/2\).
Integration outside gives \(O(1/N)\) in total.

By (1) on singular values and the removed mass bound,
\[
   \sup_y|\rho((y,\infty))-\hat\mu((y,\infty))|
                              \le C(\log N)/N .                          \tag{8}
\]
For \(b\in\mathbb R\) compare the integrals of the two functions in (7) from \(b\) to \(+\infty\).
By Tonelli this compares the integrals against the two laws of
\[
           \tfrac12\log(1+e^{2(u-b)})
                =(u-b)_++\tfrac12\log(1+e^{-2|u-b|}).
\]
They are finite by (6) and the free tails.
The second term has total variation \(\log 2\) as a function of \(u\), so its two integrals differ by at most \(C(\log N)/N\) by (8), integrating its derivative against the tail counts.
Thus the integrals of \((u-b)_+\) differ by at most \(C(\log N)/N\), uniformly in \(b\).

For a law \(\eta\) of mass \(r\) with finite first absolute moment, the integral of the largest \(l\) units, \(0\le l\le r\), is
\[
              \inf_{b\in\mathbb R}
                    \left(l b+\int (u-b)_+\,d\eta(u)\right).
\]
Each trial bounds the integral from above, and equality follows at a quantile cutting off \(l\) units, splitting any atom as needed and taking limits at the endpoints.
Apply this to \(\rho\) and \(\hat\mu\) to obtain the initial portion assertion, since stretching the trimmed intervals preserves decreasing order.
Subtract two consecutive integer cases for (2).

For the group application take the cyclic subgroups with the requested powers as marks and include a generator in each tuple.
The hypotheses follow from [the cyclic power test in C2263](Yin_C_A2263_v1.md#removing-auxiliary-variables), which also verifies the choice for C2261.
[C2266](Yin_C_A2266_v1.md#statement) gives the other test directly.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-means)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:00 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform cut estimates, logarithmic means after trimming and arbitrary powers. |
| argument | [Argument](#argument) | Location on the logarithmic axis, sign integral, comparison of primitives and quantile formula. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Uniform kernel, slope and scaled resolvent comparisons (3) and (4). |
| dependency | [C2276](Yin_C_A2276_v1.md#decision-reviewed-unit-powers) | Integer rank and both tails on each unit of positive mass for the reference model. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Cyclic algebra test under the short power hypothesis. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Markings with no short relations among powers. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Virtually nilpotent pairs passing the stated power test. |

### Decision reviewed-logarithmic-means

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:06 |
| status | proved |
| reason | I accept (1) and (2) after R2246. I made the inherited positive integer convention on \(L\) explicit in the statement as noted there. The common step functions cancel even across long gaps, and only the stated mass is excluded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform cut estimates, logarithmic means after trimming and arbitrary powers. |
| argument | [Argument](#argument) | Location on the logarithmic axis, sign integral, comparison of primitives and quantile formula. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Uniform kernel, slope and scaled resolvent comparisons (3) and (4). |
| dependency | [C2276](Yin_C_A2276_v1.md#decision-reviewed-unit-powers) | Integer rank and both tails on each unit of positive mass for the reference model. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Cyclic algebra test under the short power hypothesis. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Markings with no short relations among powers. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Virtually nilpotent pairs passing the stated power test. |
| review | [R2246](../audits/reviews/Yin_R_A2246_v1.md#finding) | Independent inspection of both comparisons, quantile endpoints, the positive moment parameter and all inputs. |
