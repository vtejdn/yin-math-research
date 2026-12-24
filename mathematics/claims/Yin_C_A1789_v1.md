---
author: Yin
---

# Uniform logarithmic tails from fluctuations of stationary weights

For a scalar difference operator with two stationary weights, the loss from small singular values is bounded by the cost of excursions against the conditional mean.
Uniform integrability amounts to uniform convergence of an elementary comparison of two block averages.
A quantitative estimate uses the variances at dyadic lengths, with no mixing hypothesis and no restriction on the size of the drift.

I derived these estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the triangular minors in C1206](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse).
For the determinant formula compare [Deninger, Proposition 5 (27)](../literature/pdf/Den11--arxiv-v2.pdf#page=8) for nonvanishing continuous weights on a uniquely ergodic compact system.
We give the argument in the measurable setting to retain the finite-scale estimates.

## Statement

Let \(\sigma\) be an invertible measure-preserving transformation on a probability space and let \(f,g\) be bounded complex functions of modulus at most one with
\[
                        F=\log|f|,\quad G=\log|g|\quad\text{in }L^1.
\]
Use the operator \(X=f-Ug\) in the crossed product by the integers with its canonical probability trace \(\tau\).
Our convention is that the forward shift carries site \(j\) to \(j+1\), with the functions at site \(j\) evaluated after \(\sigma^j\).
The trace integrates the diagonal at zero.
It counts shift degree zero even for periodic actions.
Write \(\bar F,\bar G\) for conditional expectations on the invariant sets, \(H=G-F\), \(\mu=\bar G-\bar F\), and \(S_n H=\sum_{i=0}^{n-1}H\circ\sigma^i\).

The operator is injective and
\[
               L:=\tau\log|X|=\mathbb E\max(\bar F,\bar G).
\]
Put
\[
   J(t)=\tfrac12\tau\log(X^*X+e^{-2t}),\qquad
   D_n=\frac1n\mathbb E (S_n H)_+-\mathbb E\mu_+\ge0 .
\]
For \(t>0\) and every \(n\ge1\),
\[
 \begin{split}
      D_n-t/n&\le J(t)-L\\
             &\le D_n+\mathbb E(|H|-t/(4n))_+
                       +\mathbb E(-F-t/4)_+ + e^{-t/4}.             \tag{1}
 \end{split}
\]
Consequently in any family with \(F,G\) uniformly integrable the negative logarithms of the singular values are uniformly integrable **if and only if** \(D_n\to0\) uniformly.
In particular when \(\mu=0\) the block test is uniform \(L^1\) convergence of \(S_n H/n\) to zero.

For \(H\in L^2\) set \(V_m=\mathbb E|S_m(H-\mu)|^2\).
Then for every \(N=2^j\), \(j\ge0\),
\[
 \begin{split}
     J(t)-L\ \le\
         \frac{t}{2N}+
         \frac{4}{t}\left(\sum_{i=0}^j
                       \sqrt{V_{2^i}/2^i}\right)^2
                  +\mathbb E(-F-t/4)_+ + e^{-t/4}.                 \tag{2}
 \end{split}
\]
Either weight may serve as \(f\) for the error term, by reversing the shift, with the corresponding convention for the base action.

In particular suppose \(\mathbb E(-F-t)_+\le C e^{-ct}\) for \(C,c>0\) and
\[
                 V_n\le C n^{2-2\beta}(1+\log n)^a
                    \quad (0<\beta\le1/2,\ a\ge0).
\]
Then with a constant depending only on \(C,c,\beta,a\), for \(t\ge2\),
\[
 \tau\mathbf1_{[0,e^{-t}]}(|X|)
       \le C' t^{-1/(1-\beta)}(1+\log t)^{a+2\mathbf1_{\{\beta=1/2\}}}. \tag{3}
\]

## Argument

### Inverse minors with a free endpoint

Take lower bidiagonal matrices \(X_N\) on sites \(0,\ldots,N-1\) with diagonal \(f_i=f\circ\sigma^i\) and subdiagonal \(-g_i=-g\circ\sigma^i\) at column \(i\).
The expected normalized trace of any continuous function of \(X_N^*X_N\) converges to the corresponding trace for \(X\).
Indeed each fixed power has the correct expected diagonal except at a bounded number of boundary sites, by stationarity and the zero shift degree trace.
Polynomial approximation on \([0,4]\) gives the assertion.

For an integrable real function \(Y\) let \(K_n(Y,t)\) maximize
\[
                   \sum_{I}\left(\sum_{i\in I}Y\circ\sigma^i-t\right)
\]
over disjoint nonempty intervals of sites in \([0,n)\), allowing the empty family.
Put \(k_t(Y)=\lim_{n\to\infty}\mathbb E K_n(Y,t)/n\).
The limit exists and
\[
                0\le k_t(Y)-\mathbb E K_n(Y,t)/n\le t/n              \tag{4}
\]
by concatenation and cutting at block boundaries, which costs at most one extra penalty per cut.
Indeed blocks of length \(n\) and a final remainder bound the lower and upper limits between the displayed endpoints for every \(n\).

The inverse at row \(i\ge j\) and column \(j\) is
\[
                  f_i^{-1}\prod_{p=j}^{i-1}(g_p/f_p).
\]
As in [C1206](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse), removing the row and column factors gives the lower triangular matrix of ones.
The nonzero minors have ordered columns and rows satisfying
\(j_1\le i_1<j_2\le i_2<\cdots<j_b\le i_b\), by successive row differences.
Their log moduli minus \(bt\) equal
\[
             \sum_{\ell=1}^b
             \left(\sum_{p=j_\ell}^{i_\ell-1} H\circ\sigma^p-F\circ\sigma^{i_\ell}-t\right).
\]
The regularized determinant after dividing by \(|\det X_N|^2\) sums the exponentials of twice these expressions by Cauchy–Binet.
The largest expression is at least \(K_{N-1}(H,t)\) since \(-F\ge0\) and touching intervals can be merged to save a penalty.
For an upper bound each expression is at most
\[
             K_N(H,t/2)+\sum_{i=0}^{N-1}(-F\circ\sigma^i-t/4)_+-bt/4,
\]
also for zero length intervals.
The remaining sum of weights is bounded by
\(\sum_b\binom Nb^2 e^{-bt/2}\le(1+e^{-t/4})^{2N}\).
Taking half the expected logarithm per site and passing to the limit gives
\[
        k_t(H)\le J(t)-\mathbb E F
              \le k_{t/2}(H)+\mathbb E(-F-t/4)_+ + e^{-t/4}.         \tag{5}
\]

### The comparison of block averages

Set \(Z=H\) on \(\{\mu\le0\}\) and \(Z=-H\) elsewhere.
Complementing an interval family changes its number of components by at most one.
On the invariant set \(\{\mu>0\}\) this gives
\[
          |K_n(H,t)-S_n H-K_n(-H,t)|\le t .
\]
Thus \(k_t(H)=\mathbb E\mu_++k_t(Z)\).
Moreover \(D_n=n^{-1}\mathbb E(S_n Z)_+\), since \(x_+-(-x)_+=x\) and integration over the invariant set replaces \(S_n H\) by \(n\mu\).

Using the whole block or the empty family gives \(k_t(Z)\ge D_n-t/n\).
For an upper bound partition a long segment into blocks of length \(n\).
In an optimizing family, the whole blocks inside an interval contribute at most the positive parts of their sums.
The two partial blocks per interval contain at most \(2n\) other sites.
The penalty \(t/2\) per interval covers their contributions up to \(t/(4n)\) per site.
The remaining excess is bounded by the sum of \((|H|-t/(4n))_+\) over all sites.
This proves
\[
                       k_{t/2}(Z)\le D_n+\mathbb E(|H|-t/(4n))_+ .
\]
The block averages of \(H\) converge in \(L^1\) to \(\mu\).
Indeed on \(L^2\) the orthogonal complement of invariant functions is the closure of the differences \(h-h\circ\sigma\), and their averages vanish in the limit by telescoping.
Truncation gives the \(L^1\) assertion by contractivity of averages and conditional expectations.
Thus \(D_n\to0\).
First letting \(t\to\infty\) in (5) with these bounds and then taking \(n\to\infty\) proves the formula for \(L\) by decreasing convergence.
In particular \(L>-\infty\), which implies injectivity.
The same estimates give (1).

Write \(W=(-\log|X|)_+\).
Spectral calculus gives
\[
       \tau(W-t)_+\le J(t)-L
             \le \tau(W-t)_++(\log2)\,\tau\mathbf1_{\{W\ge t/2\}}+
                        e^{-t}.
\]
Indeed the difference at a singular value \(s>0\) is
\(\tfrac12\log(1+\exp(-2|\log s+t|))\).
This identifies uniform convergence \(J(t)-L\to0\) with uniform integrability of \(W\), since \(W\mathbf1_{\{W>2t\}}\le2(W-t)_+\).
For the upper bound in (1) choose \(n\) large and then let \(t\to\infty\) using uniform integrability of \(F,G\).
For the lower bound choose \(t\) large and then let \(n\to\infty\).
This proves the equivalence.

### The dyadic bound

On a block of length \(N=2^j\), decompose each interval of an optimizing family for \(K_N(Z,t/2)\) into maximal dyadic subintervals aligned with the block.
At most two occur at each length since otherwise two consecutive siblings could be merged, or equivalently only the two boundary parents can fail to be contained.
Their sums of \(Z\) are bounded above in total by the sum of the absolute block sums of \(H-\mu\), since the drift of \(Z\) is nonpositive.

Write \(b_i=\sqrt{V_{2^i}/2^i}\).
For one interval the gain with penalty \(t/2\) is at most \(2/t\) times the square of that sum of absolute values.
By weighted Cauchy–Schwarz this square is at most
\[
   2\left(\sum_{i=0}^j b_i\right)
      \sum_{I}\frac{\left|\sum_{p\in I}(H-\mu)\circ\sigma^p\right|^2}
                      {b_{\log_2 |I|}},
\]
where \(I\) runs through its dyadic subintervals and zero weights can be omitted almost surely.
After summing over the disjoint family, replace those subintervals by all aligned blocks.
By stationarity the expectation of the second sum after replacement is \(N\sum_i b_i\).
This proves (2) from (4) and (5).
Left multiplication by \(-U^{-1}\) interchanges the weights with the inverse transformation, preserving the variances by stationarity.

Take \(N\) dyadic within a factor two of \(t^{1/(1-\beta)}\).
For \(\beta<1/2\) the sum of \(b_i\) is bounded by a constant times \(N^{1/2-\beta}(1+\log N)^{a/2}\) by geometric summation.
For \(\beta=1/2\) it is bounded by a constant times \((1+\log N)^{1+a/2}\).
Finally \((t/2)\tau\mathbf1_{[0,e^{-t}]}(|X|)\le J(t/2)-L\).
Using (2) at \(t/2\) proves (3).

## Current assessment

[Selected decision](#decision-reviewed-stationary-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:40 |
| status | open |
| reason | The block equivalence, quantitative estimates and two-weight endpoints await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform integrability criterion and a quantitative logarithmic tail bound for a pair of stationary weights. |
| argument | [Argument](#argument) | Triangular inverse minors, complementing intervals on the positive drift set and dyadic control of disjoint gains. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and penalty argument, given here with both weights and invariant drift. |

### Decision reviewed-stationary-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:44 |
| status | proved |
| reason | I accept the proof with the positive exponential rate \(c>0\) used in (3) and verified in R1751. This convention is now explicit in the statement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform integrability criterion and a quantitative logarithmic tail bound for a pair of stationary weights. |
| argument | [Argument](#argument) | Triangular inverse minors, complementing intervals on the positive drift set and dyadic control of disjoint gains. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and penalty argument, given here with both weights and invariant drift. |
| review | [R1751](../audits/reviews/Yin_R_A1751_v1.md#finding) | Independent inspection of the full statement and argument including the positive rate convention, both endpoints and the source comparison. |
