---
author: Yin
---

# Interval gains when the asymptotic variance can vanish

Consider stationary increments for which each cumulant of a partial sum is linear in its length up to a bounded error.
If the variance rate \(v\) is small, every higher cumulant rate is \(O_\epsilon(v^{1-\epsilon})\).
The resulting gain estimate for disjoint intervals charges the actual variance and a rapidly decaying error separately.
Under a bounded mixed cumulant assumption this gives the exact gain at the drift scale \(v/t\) for variance as small as any fixed inverse power of the cost \(t\).

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They strengthen [the zero variance argument of C1834](Yin_C_A1834_v1.md#a-moment-induction) using log convexity at intermediate moment orders.
For the interval estimates I use [C1830](Yin_C_A1830_v1.md#statement).

## Statement

Let \(G\) range over a family of centered stationary real sequences with all finite moments.
For \(S_n=\sum_{j=0}^{n-1}G_j\) assume at each integer \(k\ge2\) that
\[
           |\kappa_k(S_n)-n a_k|\le C_k,\qquad
           |a_k|\le C_k\qquad (n\ge1),                               \tag{1}
\]
where \(\kappa_k\) is the cumulant of order \(k\).
The coefficients \(a_k\) may vary, and the constants \(C_k\) are common.
Write \(v=a_2\ge0\), by the variance limit.
Then for \(0<\epsilon<1\), uniformly with constants depending on the indicated orders, \(\epsilon\) and the data of (1),
\[
       |a_k|\le C_{k,\epsilon}' v^{1-\epsilon},\qquad
       \|S_n\|_q\le C_{q,\epsilon}'(\sqrt{nv}+n^\epsilon)
                           \qquad(1\le q<\infty).                     \tag{2}
\]
For \(t>0,\ d\ge0\), use the mean interval gain \(k_t(G-d)\) of C1830 at cost \(t\) and drift \(-d\).
For each even \(q\ge4\), uniformly with constants depending on \(q\) and the data of (1),
\[
      0\le k_t(G-d)\le C_q'
           \left(\frac{v}{t}(1+td/v)^{1-q/2}+t^{1-q}\right),         \tag{3}
\]
where the term involving \(v\) is zero at \(v=0\).

For the limit assume in addition that for each \(k\ge2\) a joint cumulant of order \(k\) of sums over disjoint finite intervals, allowing repeats of the same interval but using at least two distinct intervals, is bounded by a common constant \(D_k\).
For any fixed finite \(M>0\), if \(t\to\infty,\ v\ge t^{-M}\) and \(td/v\to a\in[0,\infty)\), then
\[
           \frac{t}{v}\, k_t(G-d)\longrightarrow
           \Phi(a)=\frac{a}{e^{2a}-1},\qquad \Phi(0)=1/2 .            \tag{4}
\]
The sequences and drifts may vary with \(t\).

## Argument

### Interpolating a high moment

Suppose \(nv\le1\), so the second moment is uniformly bounded.
For an integer \(L\ge2\), put \(X=1+\mathbb E S_n^{2L}\).
By Hölder for \(2\le j\le 2L\),
\[
                    \mathbb E|S_n|^j\le C_L X^{(j-2)/(2L-2)} .
\]
In the expansion of \(\kappa_{2L}(S_n)\) into products of moments, the leading term is \(X-1\).
See [the formal logarithm in C1829](Yin_C_A1829_v1.md#connected-sets-of-indices).
There are no nonzero terms with singletons, so each product with at least two parts has modulus at most \(C_L'X^{(2L-4)/(2L-2)}\).
By (1),
\[
                  X\le C_L''(1+n+X^{1-1/(L-1)}) .
\]
Absorbing the sublinear term for large \(X\) gives \(X\le C_L''' n\).
The same interpolation in the cumulant of order \(k\le2L\) gives
\[
             |\kappa_k(S_n)|\le C_L^{(4)} n^{(k-2)/(2L-2)}
                        \quad(nv\le1).
\]
Choose \(L\) large enough for the exponent to be below \(\epsilon\).
When \(v=0\) let \(n\to\infty\), and for \(0<v\le1\) take \(n=\lfloor 1/v\rfloor\).
Together with (1) this proves the rate bound in (2), immediate for \(v>1\).

For general \(n\), the variance is bounded by \(C(1+nv)\).
For \(j\ge3\), (1) and the rate estimate give
\[
      |\kappa_j(S_n)|\le C_{j,\eta}\big(1+(nv)^{1-\eta} n^\eta\big)
           \le C_{j,\epsilon}'\big((nv)^{j/2}+n^{j\epsilon}\big)
\]
for sufficiently small \(\eta>0\), by Young's inequality with exponents \(j/(2-2\eta)\) and \(j/(j-2+2\eta)\).
Expand an even moment of order at least \(q\) into cumulants to get the second assertion of (2).

### Two cost allocations

Use the maximal aligned dyadic pieces of each selected interval as in [C1830](Yin_C_A1830_v1.md#distributing-the-cost).
For dyadic lengths \(l\ge1\) use the weights \(w_l\) there with \(4\sum_l w_l\le1\), and also \(w'_l=c l^{-\eta'}\), with \(4\sum_l w'_l\le1\).
Here choose \(\epsilon,\eta'>0\) small enough that \(q\epsilon+(q-1)\eta'<1\).
Allocate \(t(w_l+w'_l)/2\) per piece.
This works for up to four pieces per length per selected interval.
Bound the gain from all pieces per site by the sum over lengths of
\[
           l^{-1}\mathbb E(S_l-dl-t(w_l+w'_l)/2)_+ .
\]
Indeed the disjoint pieces at that scale come from at most the total length divided by \(l\) aligned candidates.

At lengths with \(l^\epsilon>\sqrt{lv}\), (2) bounds the summand by
\[
                 C_q' t^{1-q} l^{q\epsilon-1+(q-1)\eta'}
\]
using \((u-b)_+\le |u|^q/b^{q-1}\) for \(b>0\).
The sum is at most \(C_q''t^{1-q}\).
At every remaining length the summand is bounded by
\[
        C_q''\min\left(\sqrt{v/l},
                  \frac{v^{q/2} l^{q/2-1}}{(dl+t w_l)^{q-1}}\right).
\]
Here \(v>0\).
With the first weights centered at \(m_*=t^2/v\) for \(td\le v\), \(m_*=t/d\) otherwise, sum the latter bound over all lengths by [C1830 (4)–(5)](Yin_C_A1830_v1.md#distributing-the-cost) with \(B=\sqrt v\).
This gives the first term in (3).

We will also use this argument on disjoint fragments of lengths at most \(m\), up to two fragments per original interval, with cost \(t'\) per original interval.
Centering the first weights at \(m_*=m\), and summing only up to \(m\) by C1830 (5), bounds their expected positive contribution per site by
\[
           C_q (t')^{1-q}(1+v^{q/2}m^{q/2-1}).                       \tag{5}
\]
No restriction on how the fragments were chosen is needed, since the argument takes positive parts over all aligned candidates.

### Blocks at small variance

Fix \(\delta>0\) and a positive integer \(L\), set \(m=\lfloor\delta t^2/v\rfloor\), and consider \(L\) successive sums over blocks of length \(m\), divided by \(t\).
Their centered variances tend to \(\delta\) by (1).
At every \(j\ge3\), the absolute cumulant of order \(j\) in one centered block is at most
\[
          C_{j,\eta} (1+m v^{1-\eta})/t^j
                       =O(t^{-j}+t^{2+M\eta-j})
\]
by (2), tending to zero for \(M\eta<1\).
Every mixed cumulant tends to zero by the additional assumption.
Thus the block sums for \(G-d\) have a joint limit of independent normals with means \(-\delta a\) and variances \(\delta\).
Indeed the partition expansion gives the Gaussian moments and the [characteristic function argument in C1829](Yin_C_A1829_v1.md#passage-to-the-limit) gives weak convergence.

For \(N=Lm\), write \(D(c)\) for \(t/(vN)\) times the expected optimum of \(G-d\) on the first \(N\) sites using only complete blocks, charging \(ct\) per run.
Take an even integer \(q>M+2\) with \(q\ge4\).
For \(c>0,\ 0<\theta<1\),
\[
 \begin{split}
       D(c)&\le (t/v) k_{ct}(G-d),\\
       (t/v) k_{(c+\theta)t}(G-d)&\le D(c)
         +\frac{(c+\theta)t^2}{v N}
         +C_q\theta^{1-q}(t^{2-q}/v+\delta^{q/2-1}).
 \end{split}                                                         \tag{6}
\]
Indeed use C1830 (3) and keep all complete blocks in each selected interval as in [C1830 (6)](Yin_C_A1830_v1.md#comparing-block-optima).
Estimate the fragments by (5) at \(t'=\theta t\).
Here \(t^{2-q}/v\to0\).

Compare with \(G_*=\sqrt v\,W\), where \(W\) is a sequence of independent standard normals.
It satisfies both cumulant hypotheses with the same variance rate and bounded data since \(v\) is bounded.
It therefore has the same block limits after subtracting \(d\).
Moreover by C1830 (2) for \(W\) at cost \(ct/\sqrt v\) and drift \(-d/\sqrt v\),
\[
         (t/v) k_{ct}(G_*-d)\longrightarrow c^{-1}\Phi(ca).
\]
For each fixed \(\delta,L,c\), the two values of \(D(c)\) differ by \(o(1)\), since \(t^2/(vN)\to1/(L\delta)\) and the optimum in block sums divided by \(t\) is a continuous piecewise affine function with uniformly integrable values by the second moment bound.
Apply (6) at \(c=1-\theta\) for the upper limit in (4) and at \(c=1\) for the lower limit, interchanging the sequences in the second comparison.
Let \(L\) increase without bound, then \(\delta\) decrease to zero.
This bounds the upper limit by \(\Phi((1-\theta)a)/(1-\theta)\) and the lower limit by \(\Phi((1+\theta)a)/(1+\theta)\).
Letting \(\theta\downarrow0\) proves (4).

## Current assessment

[Selected decision](#decision-reviewed-small-variance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:53 |
| status | open |
| reason | The uniform variance estimates and the singular drift scaling await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cumulant rates, interval bounds and a Gaussian limit with polynomially small variance. |
| argument | [Argument](#argument) | High even moments at bounded total variance, two cost allocations and a block comparison at length proportional to the reciprocal variance. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Cumulant identities and Gaussian limit from moment convergence. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Cost comparison, dyadic summation and gain limit for the independent sequence. |
| support | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Comparison with the bounded moment argument for zero variance. |

### Decision reviewed-small-variance

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:56 |
| status | proved |
| reason | I accept the proof. Interpolation through high even moments controls the higher rates, and the second cost allocation isolates the small block errors at arbitrary variance. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cumulant rates, interval bounds and a Gaussian limit with polynomially small variance. |
| argument | [Argument](#argument) | High even moments at bounded total variance, two cost allocations and a block comparison at length proportional to the reciprocal variance. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Cumulant identities and Gaussian limit from moment convergence. |
| dependency | [C1830](Yin_C_A1830_v1.md#decision-reviewed-interval-gain) | Cost comparison, dyadic summation and gain limit for the independent sequence. |
| support | [C1834](Yin_C_A1834_v1.md#decision-reviewed-zero-variance) | Comparison with the bounded moment argument for zero variance. |
| review | [R1804](../audits/reviews/Yin_R_A1804_v1.md#finding) | Independent inspection of the full estimates and the varying-variance Gaussian comparison. |
