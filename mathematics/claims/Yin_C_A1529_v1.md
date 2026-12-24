---
author: Yin
---
# Integrating different product laws with a single set of directional bounds

When a coefficient trace splits into a finite sum, its parts may have different laws for the substituted variables.
The integral lower bound still follows from directional estimates on the sum alone if the laws satisfy common scalar tests.
This allows the integer sections to be tested before splitting the trace.

I obtained the comparison on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is a finite sum version of [C1524](Yin_C_A1524_v1.md#statement), including [C1527](Yin_C_A1527_v1.md#statement).

## Statement

Use \(b\ge1\) coordinates.
Take finitely many Borel functions \(F_j:\mathbb C^b\to[-\infty,\infty)\), bounded above on compacts and with all coordinate slices in the classes of [C1519](Yin_C_A1519_v1.md#statement), with mass bounds \(D_{ji}\ge0\) in coordinate \(i\).
For each \(j\) use a product of compactly supported planar probabilities \(\bigotimes_i\mu_{ji}\).
In coordinate \(i\) suppose all \(\mu_{ji}\) satisfy the same tests
\[
      \int\log|z-w|\,d\mu_{ji}(z)
           \ \ge\ \sum_{p\in S_i}\theta_{i,p} k_p(w)-c_i
                                     \qquad(w\in\mathbb C)
\]
with \(c_i\ge0\), finite nonempty \(S_i\) and positive weights summing to one.
The tests and their averaging laws \(\lambda_{p,t}\) are those of C1524 and C1527, allowing monic polynomials, infinity and the additional tests with degree below the fiber size.

For \(F=\sum_j F_j\) use
\[
         f_{\mathbf p}(s)=\int F\,d\bigotimes_i\lambda_{p_i,s_i},
              \qquad \mathbf p\in\prod_i S_i,\qquad s\in[0,\infty)^b .
\]
Assume the time-zero and directional bounds of [C1524 (3)](Yin_C_A1524_v1.md#statement) on these sums.
Thus each \(f_{\mathbf p}(0)\) is finite and nonnegative, and for each nonzero \(v\in\mathbb Z_{\ge0}^b\)
\[
       a_{\mathbf p}(v)=-\lim_{t\to\infty}f_{\mathbf p}(tv)/t
                \text{ exists and is finite},\qquad
       f_{\mathbf p}(tv)\ge-t a_{\mathbf p}(v)\qquad(t\ge0).
\]
Then
\[
                 \sum_j\int F_j\,d\bigotimes_i\mu_{ji}
                      \ \ge\ -\sum_{j,i}D_{ji}c_i .                   \tag{1}
\]
The individual functions need no separate directional lower bounds.

## Argument

The sum \(F\) has the same slice property with mass bounds \(\sum_j D_{ji}\), by addition of the measures and constants on each slice where no summand is identically minus infinite.
Use induction on \(b\), taking the empty tuple case to be the assumed nonnegative sum of constants.

### Splitting the first limit

Fix a first test \(p_1\) and remaining tests \(\mathbf p'\).
Denote the corresponding product means of \(F_j\) by \(f_j\), suppressing the tests.
Since the sum is finite at zero and the summands are bounded above on compact sets, each \(f_j(0)\) is finite.
For each \(j\) the means are finite everywhere by the one-coordinate Lipschitz bounds of C1524 and C1527.
Define
\[
                 q_j=-\lim_{t\to\infty}f_j(t,0)/t .
\]
This particular limit exists for each summand.
Indeed the mean over the other coordinates at time zero is a first-coordinate potential by averaging in C1519, with finite test mean at zero.
Apply the one-variable slope formula of [C1524](Yin_C_A1524_v1.md#means-of-one-potential) or [C1527](Yin_C_A1527_v1.md#new-means).
The comparisons at zero time in the remaining coordinates give independence of \(\mathbf p'\) since their total change costs only a bounded amount as \(t\) varies.
We have \(\sum_j q_j=a_{\mathbf p}(1,0,\ldots,0)\).

Put
\[
       G_j(y)=\lim_{t\to\infty}
            \left[\int F_j(z,y)\,d\lambda_{p_1,t}(z)+tq_j\right].
\]
This is a decreasing limit for every \(y\).
Indeed the integral before correction is at most \(f_j(t,0)\) plus a constant depending on \(j,y,\mathbf p'\), by C1524 (8).
Thus each finite-constant slice has signed slope parameter at least \(q_j\).
This gives the decrease by C1524 (6) and its extension in C1527.
Identically minus infinite slices are immediate.
The \(G_j\) are Borel with compact upper bounds from time zero and have the required remaining slice classes by averaging and decreasing limits.

Since the sum is finite in number, \(\sum_j G_j\) is precisely the first corrected limit of \(F\) with the summed slope parameter.
Apply [C1524 (9) and (10)](Yin_C_A1524_v1.md#successive-limits) with C1527 to \(F\).
This part of the proof concerns only the test means.
It gives the required time-zero and directional bounds on \(\sum_j G_j\) in the remaining coordinates, including when there are no remaining coordinates.
For instance one could use the laws with any one fixed \(j\) in that argument.

### Integrating separately

With \(\mu'_j=\bigotimes_{i>1}\mu_{ji}\), induction gives
\[
                \sum_j\int G_j\,d\mu'_j\ge-\sum_{j,i>1}D_{ji}c_i .
\]
Each integral is finite by this lower bound on the sum and the individual compact upper bounds.
The averaged potentials \(u_j(z)=\int F_j(z,y)\,d\mu'_j(y)\) are in the first-coordinate classes.
For each \(j\), monotone convergence with the compact upper bound at time zero gives
\[
     \lim_{t\to\infty}\left[\int u_j\,d\lambda_{p_1,t}+tq_j\right]
                                 =\int G_j\,d\mu'_j .
\]
Thus \(u_j\) has finite constant, \(q_j\) is its exact signed parameter for this test and the limit equals its reduced value \(L_{p_1}(u_j)\).
For every choice of \(p_1\) the sum of these reduced values has the same inductive lower bound.
Use the one-variable inequality [C1524 (7)](Yin_C_A1524_v1.md#means-of-one-potential) with C1527 for each \(u_j,\mu_{j1}\).
The common first-coordinate weights let us sum over \(j\) before averaging the reduced values over \(p_1\).
This gives (1).

## Current assessment

[Selected decision](#decision-reviewed-summed-means)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:14 |
| status | open |
| reason | The separate axial limits and use of the aggregate hypothesis await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite sum integration for different product laws satisfying common scalar tests with only aggregate directional lower bounds. |
| argument | [Argument](#argument) | Split the axial slopes and decreasing limits among the summands, use directional bounds on their sum and integrate the limits against separate measures. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Classes and closure under averaging and monotone limits. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | One-variable estimates and transfer of the directional hypotheses to the first reduced limit. |
| dependency | [C1527](Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Corresponding assertions for tests with degree below the fiber size. |

### Decision reviewed-summed-means

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:17 |
| status | proved |
| reason | I accept the joint estimate after checking existence of the individual axial slopes and additivity of the corrected limits, with the independent inspection of the full induction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite sum integration for different product laws satisfying common scalar tests with only aggregate directional lower bounds. |
| argument | [Argument](#argument) | Split the axial slopes and decreasing limits among the summands, use directional bounds on their sum and integrate the limits against separate measures. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Classes and closure under averaging and monotone limits. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | One-variable estimates and transfer of the directional hypotheses to the first reduced limit. |
| dependency | [C1527](Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Corresponding assertions for tests with degree below the fiber size. |
| review | [R1488](../audits/reviews/Yin_R_A1488_v1.md#finding) | Independent inspection of the aggregate directional comparison, first-coordinate limits and integration against separate laws. |
