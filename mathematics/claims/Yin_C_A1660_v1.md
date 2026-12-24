---
author: Yin
---
# A sharp retention threshold from the two support traces on a free product

For the sum of two positive operators from the free factors, there is a range of Bernoulli retention probabilities on which the compression has zero kernel, regardless of the spectra above zero.
The bound uses the product of the odds of the two support traces.
For averages on two finite factors the bound gives the exact threshold.

I obtained the comparison for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The vanishing of the branch probabilities is a separate conclusion used to study inverse moments.

## Statement

Use the positive sum \(K\), factor supports \(R_i\) of traces \(p_i>0\), independent mask of probability \(q\), and branch zero probabilities \(u_i\) of [C1658](Yin_C_A1658_v1.md#statement).
Let \(f_i,f\) be the factor and total sampled nullities of [C1659](Yin_C_A1659_v1.md#statement).
Define
\[
  q_*=\max\{q\in[0,1]: f(q)=0\},\qquad
  q_0=\begin{cases}
       \sqrt{p_1p_2/((1-p_1)(1-p_2))},& p_1+p_2<1,\\
       1,&p_1+p_2\ge1 .
       \end{cases}
\]
Then
\[
                q_0\le q_*\le\min(1,p_1+p_2).                       \tag{1}
\]
At every \(q\le q_*\) the compression is almost surely injective on the retained space.
At every \(0<q<q_*\), and also at \(q=q_0<1\), one has \(u_1=u_2=0\).

If \(R_i\) are the averaging projections on finite factors of orders \(m_i\ge2\), then \(p_i=1/m_i\) and
\[
                      q_*=q_0=\frac1{\sqrt{(m_1-1)(m_2-1)}} .        \tag{2}
\]
In fact for each such pair of traces and every \(q\), the largest possible nullity over all pairs of factors and supports is attained by these averages.

## Argument

### Zero probability below the first positive nullity

The function \(f\) is nonnegative, nondecreasing and continuous with \(f(0)=0\) by [C1657](Yin_C_A1657_v1.md#statement).
Faithfulness gives the asserted injectivity, and the rank of the full sum is at most \(p_1+p_2\), giving the upper bound in (1).

For \(0<q<q_*\), choose \(q'>q\) with \(f(q')=0\).
If \(u_2>0\), [C1658 (2)](Yin_C_A1658_v1.md#statement) and [C1657 (3)](Yin_C_A1657_v1.md#statement) give
\[
                    f_1(q u_2)=f_2^*(u_2)>0 .
\]
Indeed \(f_2^*(u_2)\ge\Phi_{1-p_2}(u_2)>0\) if \(p_2<1\), and \(f_2^*(u_2)=u_2\) otherwise.
By convexity and \(f_1(0)=0\), the value at \(q'u_2\) is strictly larger.
This contradicts [C1659 (2)](Yin_C_A1659_v1.md#statement) at \(q'\).
The argument applies with indices interchanged.

### Comparing the extremal functions

For \(p_1+p_2\ge1\) full rank follows from [C1659 at one](Yin_C_A1659_v1.md#statement).
Now assume \(p_1+p_2<1\).
Write
\[
           a=(1-p_1)/p_1,\qquad b=p_2/(1-p_2).
\]
Thus \(a>b\) and \(q_0=\sqrt{b/a}<1\).
Interchange factors if necessary so \(p_1\le p_2\), giving \(a>1\).
For \(q\le q_0\) the function inside the first maximum of C1659 (2) is bounded above by
\[
                    D(v)=\Phi_{p_1}(q_0 v)-\Phi_{1-p_2}(v)
\]
by monotonicity and C1657.
We prove \(D(v)<0\) for \(0<v\le1\).
As \(D(0)=0\), this proves (1).
The strict inequality excludes \(u_2>0\) at \(q_0\) by [C1658 (3)](Yin_C_A1658_v1.md#statement).
Then \(u_1=h_1(0)=0\) as well.

We have
\[
              D'(v)=q_0[1-(1-q_0v)^a]-[1-(1-v)^b].
\]
If \(b\le1\), the first term for \(v>0\) is strictly below \(a q_0^2v=bv\) and the subtracted quantity is at least \(bv\), by the tangent bounds.
If \(b>1\), the sign of \(D''(v)\) in the interior is the sign of
\[
           \frac{(1-q_0 v)^{a-1}}{(1-v)^{b-1}}-1 .
\]
The ratio starts at one, decreases and then increases to infinity.
Indeed the sign of its logarithmic derivative is the sign of
\[
                  b-1-q_0(a-1)+q_0(a-b)v,
\]
which is negative at zero since \(q_0>b/a>(b-1)/(a-1)\) and positive at one.
Thus \(D'\) first decreases and then increases.
Since \(D'(0)=0\) and \(D'(1)<0\), this proves strict negativity of \(D\) in the remaining case.

### Sharpness

The [equality case of C1657](Yin_C_A1657_v1.md#statement) gives \(f_i=\Phi_{p_i}\) for the averages and \(f_2^*=\Phi_{1-p_2}\).
Thus for these operators
\[
                        f(q)=\max_{0\le v\le1}
                                    (\Phi_{p_1}(qv)-\Phi_{1-p_2}(v)).
\]
For any other pair with these traces the same right side is an upper bound by C1657 and C1659.
When \(m_1=m_2=2\), (1) gives (2) directly.
Otherwise \(p_1+p_2<1\).
For \(q>q_0\) the function inside the maximum vanishes at zero with zero first derivative and has second derivative \(a q^2-b>0\) there.
It is positive at all sufficiently small \(v>0\), proving (2).

## Current assessment

[Selected decision](#decision-reviewed-retention-threshold)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:51 |
| status | open |
| reason | Branch vanishing at the critical value, the scalar inequality for unequal ranks and sharpness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal interval of injectivity for two free factors, vanishing of the branch probabilities and exact thresholds and maximal nullity for averages on finite factors. |
| argument | [Argument](#argument) | Use the variational equality, control its maximizer by a comparison of the two extremal functions and test their second derivatives on subgroup averages. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Extremal functions, conjugates and the subgroup equality case. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Identity at the actual zero energy probabilities. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-initial) | Variational formula on the closed interval. |

### Decision reviewed-retention-threshold

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:54 |
| status | proved |
| reason | I accept the proof after independent inspection of the critical scalar inequality, the vanishing branch probabilities and the maximal nullity of the averaging examples at the specified traces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal interval of injectivity for two free factors, vanishing of the branch probabilities and exact thresholds and maximal nullity for averages on finite factors. |
| argument | [Argument](#argument) | Use the variational equality, control its maximizer by a comparison of the two extremal functions and test their second derivatives on subgroup averages. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Extremal functions, conjugates and the subgroup equality case. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Identity at the actual zero energy probabilities. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Variational formula on the closed interval. |
| review | [R1620](../audits/reviews/Yin_R_A1620_v1.md#finding) | Full independent check including unequal traces, both endpoints and the variational formula at the invoked scope. |
