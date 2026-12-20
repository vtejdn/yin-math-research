---
author: Yin
---

# Detecting simultaneous unitarization by one random walk

It suffices to sample the spectral tails of long random words.
For a symmetric walk one can take a lower limit separately at each threshold.
The argument also gives a two-sided criterion for walks that need not be symmetric.

## Statement

### A single walk

Let \(\Gamma\subset L^0(\mathcal M)^\times\) be a countable group in a von Neumann algebra with a faithful normal tracial state \(\tau\).
Let \(p\) be any probability on \(\Gamma\) whose support generates it as a group.
Write \(w_0=I\) and \(w_n=h_n\cdots h_1\) for independent letters of law \(p\), and set
\[
           N_x(s)=\tau(1_{(s,\infty)}(|x|)),\qquad
           q_m=\frac1m\sum_{n=0}^{m-1}p^{*n}.
\]
The following conditions are equivalent.

1. Some affiliated unit conjugates \(\Gamma\) into the unitary group.
2. There are integers \(m_j\to\infty\) such that
   \[
        \lim_{s\to\infty}\sup_j
          \sum_{g\in\Gamma} q_{m_j}(g)
                       \big(N_g(s)+N_{g^{-1}}(s)\big)=0 .           \tag{1}
   \]

If \(p(g)=p(g^{-1})\) for every \(g\), these conditions are also equivalent to
\[
               \lim_{s\to\infty}\liminf_{n\to\infty}
                              \mathbb E N_{w_n}(s)=0.              \tag{2}
\]
In particular, if simultaneous unitarization is impossible, for **every** symmetric generating law there is a constant \(c>0\) such that at every threshold \(s>0\) all sufficiently long words have expected upper tail at least \(c\), where the expectation uses that law.

### Centers for tight averages

In [C872](Yin_C_A0872_v1.md#statement) for a given mean \(m\) on the index set of positive affiliated units \(A_i\), one may replace boundedness in measure of all inputs and inverses by
\[
                 \lim_{s\to\infty}m_i N_{A_i^{\pm1}}(s)=0.           \tag{3}
\]
This gives a unique positive affiliated unit \(H\) with \(m_i R_H(A_i)=I/2\), where \(R_Z(A)=(I+Z^{-1/2}A Z^{-1/2})^{-1}\).
It gives
\[
                   N_{H^{\pm1}}(4s)\le4m_i N_{A_i^{\pm1}}(s),      \tag{4}
\]
covariance under fixed congruences, and convergence in measure to \(H\) for approximate centers tight in both directions with residual tending to zero in trace norm.

## Argument

### Estimates with the mean kept inside

We first verify the extension.
The [rank cuts](Yin_C_A0766_v1.md#families-of-affiliated-matrices) give
\[
         N_{xy}(s t)\le N_x(s)+N_y(t),\qquad
         N_{x+y}(s+t)\le N_x(s)+N_y(t).
\]
Thus products and sums with a common index preserve the upper tail bound in (3) after taking the mean.
These implications hold uniformly over families of means if the hypotheses do.
For convergence to zero in the averaged tails at each fixed threshold, a factor tending to zero may be multiplied on either side by one with uniformly vanishing averaged upper tails at infinity.
First fix a large cutoff on the latter, then use convergence on the former.
For positive contractions \(C_i,D_i\) and \(a>0\) we have
\[
         \|m_i(C_i-D_i)\|_2^2
             \le m_i\|C_i-D_i\|_2^2
             \le a^2+m_i N_{C_i-D_i}(a).
\]
For the first inequality expand the mean of the squared distance to the mean and pair by the trace.
The second follows by splitting the absolute value at \(a\).
It follows by the resolvent identity and continuity of inverse square roots in measure that the maps \(Z\mapsto m_i R_Z(A_i)\) are equicontinuous at each positive unit for the topology of convergence in measure into \(L^2\), whenever the averaged upper tails vanish uniformly over the means at infinity.

The [bounded interval construction](Yin_C_A0872_v1.md#bounded-intervals) applies unchanged to the inputs clipped to \([1/k,k]\).
In the [compression estimate](Yin_C_A0872_v1.md#tail-control-and-covariance) the trace error against the large spectral projection of the center is bounded by the individual input tail.
Taking its mean gives (4) for any solution, with the same bound at \(s>1\) for the clipped centers.
The rank errors for clipping the original inputs at both ends have mean at most
\(m_i(N_{A_i}(k)+N_{A_i^{-1}}(k))\).
The resolvent identity bounds each difference of positive contractions by this clipping error in rank and hence bounds the mean in trace norm by the displayed mean of ranks.
Thus the clipped centers and their inverses are bounded in measure, and their residuals for the original equation tend to zero in trace norm.

For clarity, the following verifies the only change needed in [separation of approximate solutions](Yin_C_A0872_v1.md#separation-of-approximate-solutions).
Clip the two approximate centers as there.
The trace norm error from clipping the centers tends to zero uniformly in the input.
After congruence by the inverse square root of the first clipped center \(B\), the two candidates are \(I,e^D\).
For \(0\le t\le1\) put
\[
             T_i=e^{-tD/2}B^{-1/2} A_i B^{-1/2}e^{-tD/2},\qquad
             Z_i=(I+T_i)^{-1}.
\]
The two-sided tails of the outside factors are uniformly small at infinity since this holds for the two candidates and the original centers.
By the product bounds, (3) holds for the \(T_i\) uniformly over all comparison steps and \(t\).
If \(E=1_{(\alpha,\infty)}(|D|)\) has trace at least \(\beta>0\) along a subsequence for some fixed \(\alpha>0\), choose \(M>1\) so that \(f_i=1_{[1/M,M]}(T_i)\) has \(m_i\tau(I-f_i)<\beta/2\) uniformly.
Inequality (3) of C872 gives for each \(i,t\)
\[
      \tau(\operatorname{sgn}(D) Z_i'(t))
        \ge \tau(|D| Z_i(I-Z_i))
        \ge \frac{\alpha M}{(1+M)^2}(\beta-\tau(I-f_i)).
\]
To avoid exchanging integration with a general mean, choose instead a single upper bound for the last trace error for each \(i\), valid for all \(t\).
Indeed the factors \(e^{\pm tD/2}\) have both tails at \(L>1\) bounded by \(N_{e^D}(L)+N_{e^{-D}}(L)\).
Use the product bounds on the five factors of \(T_i\) and its inverse with cutoff \(L\) on each, then set \(M=L^5\).
The sum of these bounds for both signs is independent of \(t\) and has mean below \(\beta/2\) for large \(L\).
Integrate the inequality with this bound in \(t\) and then take its mean.
The positive lower bound contradicts vanishing residuals by covariance at the endpoints, exactly as in C872.
The rest of the comparison yields convergence of the two sequences to each other in measure, and likewise for the inverses.

Apply this to pairs of subsequences of the clipped centers to obtain Cauchy sequences in measure.
The limits are mutual positive inverses and the equicontinuity just proved yields the desired equation.
The comparison proves uniqueness and stability.
Congruence covariance follows from the same unitary identity as in C872, since fixed congruences preserve (3).
As in C872 the construction stays in the affiliated algebra generated by the spectral projections of the inputs.

### Visits to a set bounded in measure

Condition 1 implies (1) for the full sequence and gives (2) by boundedness in measure of the group.
Now assume (1) and choose a weak-star cluster mean \(m\) of the \(q_{m_j}\).
It is right stationary, since the total variation error under one right convolution is at most \(2/m_j\).
This also holds for infinite support, as sums against \(p\) on bounded functions converge uniformly in the starting point.
For \(A_g=g^*g\) both averaged tails in (3) vanish by (1), since \(N_{A_g^{-1}}(s^2)=N_{g^{-1}}(s)\).
Let \(H\) be the center for \(m\).

Choose \(s_l\uparrow\infty\) such that the sum in (1) is at most \(2^{-2l-3}\) at \(s_l\) for every \(j\), \(l\ge1\).
Then
\[
        B=\{g:N_g(s_l)+N_{g^{-1}}(s_l)\le2^{-l}
                                     \text{ for every } l\ge1\}
\]
has \(q_{m_j}(B)\ge 7/8\) by Markov's inequality and summation.
The elements of \(B\) and their inverses are bounded in measure.
There are arbitrarily large \(n\) with \(\mathbb P(w_n\in B)\ge 3/4\), by the definition of the Cesàro averages.

### From visits to invariance

Use the [stationary walk construction](Yin_C_A0894_v1.md#testing-the-translates-of-a-stationary-mean) in the countably generated algebra, with \(F_w(Z)=m_g R_Z(A_{gw})\).
The Hilbert martingale and its second-moment identities hold also for countable support, since the \(V_w\) there have norm at most one.
Choose the [subsequence of times](Yin_C_A0894_v1.md#a-walk-with-simultaneous-convergence) with summable errors among the times of probability at least \(3/4\) just found.
Almost surely all the stated convergences hold simultaneously, by countability.
The probability of infinitely many visits along this subsequence is at least \(3/4\), by taking the decreasing intersection of the unions of the tail events.
Fix one such path with all convergences and retain just its visiting words \(v_k\in B\).

For each fixed letter \(h\) in the support, the \(u_k=v_k\) and \(u_k=h v_k\) are bounded in measure together with their inverses.
The translated means \(m_{u_k}f=m_g f(g u_k)\) satisfy (3) uniformly in \(k\) for the inputs \(A_g\), by \(A_{g u_k}=u_k^* A_g u_k\) and the product estimates.
Any weak-star cluster mean of \(m_{v_k}\) satisfies (3) by testing the individual scalar tails.
Its center \(K\) thus exists.
By equicontinuity for these translated means and the Hilbert convergence on the dense tests, \(F_{u_k}(K)\to I/2\) in \(L^2\) for either choice, using [the same pairing argument](Yin_C_A0894_v1.md#a-single-equation-at-the-starting-point).
The two sequences \((u_k^{-1})^*K u_k^{-1}\) and their inverses are bounded in measure.
Their residuals for the single mean \(m\) tend to zero by covariance.
Stability from (3) gives \(H\) as both limits.
They differ by the fixed congruence by \(h^{-1}\), proving \(h^*H h=H\) for every letter.
This proves condition 1 by the similarity \(H^{1/2}\).

### The symmetric test

Finally suppose \(p\) is symmetric and (2) holds.
Fix \(k\ge1\), and for any \(n\ge k\) choose independent products \(X,X',Y\) with respective laws \(p^{*k},p^{*k},p^{*(n-k)}\).
The two words \(XY,X'Y\) have law \(p^{*n}\), while
\[
                    (XY)(X'Y)^{-1}=X(X')^{-1}
\]
has law \(p^{*2k}\) by symmetry.
The product bound therefore gives
\[
            \mathbb E N_{w_{2k}}(s^2)
                         \le 2\liminf_{n\to\infty}\mathbb E N_{w_n}(s).
\]
This yields vanishing averaged tails uniformly in all even lengths, including zero.
For an odd length use one more independent letter and the same product bound, since the averaged tail of a single letter vanishes by countable additivity.
Symmetry gives the identical estimates for inverses.
This proves (1) for the full sequence.
If (2) fails, monotonicity in \(s\) gives the final lower bound in the statement by taking any positive constant smaller than the positive limiting lower tail.

## Current assessment

[Selected decision](#decision-reviewed-walk-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:34 |
| status | open |
| reason | Check whether averaging over the walk can replace an a priori bound on the entire group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Criterion on a Cesàro subsequence, single upper tail lower limits for symmetric laws, and resolvent centers under averaged tightness. |
| argument | [Argument](#argument) | Rank truncations with the mean kept inside, separation uniform in the path parameter, visits at selected times, one return equation and cancellation of a shared suffix. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Bounded iteration, covariance, derivative of the relative resolvent and approximate comparison. |
| dependency | [C894](Yin_C_A0894_v1.md#argument) | Hilbert tests, stationarity and convergence at the limiting center. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and multiplication in measure. |

### Decision reviewed-walk-test

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:39 |
| status | proved |
| reason | A mean bound on spectral tails suffices for the center equation. Frequent visits to a set bounded in measure supply the fixed comparison. For a symmetric walk, cancelling a shared suffix controls all even lengths from the separate lower limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Criterion on a Cesàro subsequence, single upper tail lower limits for symmetric laws, and resolvent centers under averaged tightness. |
| argument | [Argument](#argument) | Rank truncations with the mean kept inside, separation uniform in the path parameter, visits at selected times, one return equation and cancellation of a shared suffix. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Bounded iteration, covariance, derivative of the relative resolvent and approximate comparison. |
| dependency | [C894](Yin_C_A0894_v1.md#argument) | Hilbert tests, stationarity and convergence at the limiting center. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and multiplication in measure. |
| review | [R852](../audits/reviews/Yin_R_A0852_v1.md#finding) | Independent verification of both criteria, the estimate before averaging, comparison uniform along the path of metrics, visits, countable supports and the eventual lower bound in expectation. |
