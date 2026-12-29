---
author: Yin
---

# A logarithmic loss at most half the residual rank for any number of free factors

I obtained this bound on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and the [scalar metric problem of S42](../strategies/Yin_S_A0042.md#route).
In [C2427](Yin_C_A2427_v1.md#statement) arbitrary heights gave a bound in terms of the number of input coordinates.
Choosing the heights of [C731](Yin_C_A0731_v1.md#statement) removes the cost of the lattice reduction.
With the linear penalty of [C2430](Yin_C_A2430_v1.md#statement), the remaining cost depends only on the ranks and the scalar supports.
In particular arbitrary numbers of private variables, redundant equations and unused common coordinates need not increase it.

## Statement

Let \(J_i\), \(1\le i\le m\), be discrete groups with nonnegative omitted-zero logarithmic determinant \(\mathcal P\) for integral square matrices over each group.
Use left convolution, regular traces summed on matrix diagonals, and \(G=*_{i=1}^m J_i\).
Take any heights \(h_i\) on their actual star-regular closures of \(\mathbb QJ_i\) satisfying [C731 (1)](Yin_C_A0731_v1.md#statement), which exist under the stated sign hypothesis.
Images and sums are closed.
Take a projection \(R_i\) over that closure and an integral matrix \(Y_i\) over \(J_i\) with target the ambient space of \(R_i\) and with \(n\ge1\) common inputs.
Define
\[
  Z_i=(I-R_i)Y_i,\qquad Zx=(Z_i x)_i,\qquad c_i=h_i(R_i),
  \qquad r=\operatorname{rk} Z .
\]
For \(I_0\subseteq\{1,\ldots,m\}\) let \(r(I_0)\) be the rank of the stack on just those factors.
Allow any real numbers \(\alpha_i\ge0\) with
\[
             \sum_i\alpha_i=r,\qquad
             \sum_{i\in I_0}\alpha_i\le r(I_0)\quad\text{for all }I_0.     \tag{1}
\]
In particular one can take the increments of the ranks of the successive stacks in any ordering.

For each \(i\) let \(k_i\) be the dimension of any real scalar subspace whose amplification contains \(\operatorname{im}Z_i^*\).
One can always take \(k_i=n\).
Put \(K=\sum_i k_i\) and
\[
      L(k,x)=-(k-x)\log(1-x/k)\quad(0\le x<k),\qquad L(k,k)=0 .
\]
Then
\[
      \boxed{\quad \mathcal P_G(Z)+\sum_i c_i
         \ \ge\ -\tfrac12\sum_i L(k_i,\alpha_i)
         \ \ge\ -\tfrac12 L(K,r)\ \ge\ -\tfrac r2 .\quad}              \tag{2}
\]
If \(R_i=\operatorname{im}X_i\) for integral matrices over their respective factors and
\(T(z_1,\ldots,z_m,x)=(X_i z_i+Y_i x)_i\), then
\[
              \mathcal P_G(T)\ge \sum_i(\mathcal P_{J_i}(X_i)-c_i)
                         -\tfrac12\sum_i L(k_i,\alpha_i).             \tag{3}
\]
All private differences are nonnegative.
There is no assumption on denominators of ranks, or on the number, sizes or coefficients of the private matrices.
These estimates permit noninteger ranks and arbitrary kernel dimensions.

## Argument

The ranks \(r(I_0)\) are dimensions of sums of the corresponding \(\operatorname{im} Z_i^*\).
Thus adding a fixed image gives a smaller or equal dimension increment when starting from a larger sum, by the dimension formula.
This proves (1) for the asserted increments by comparing each addition with the additions on just the selected set.
One always has \(\alpha_i\le\operatorname{rk} Z_i\le k_i\).

### The metric of the regularized sum

Write \(A_i=Z_i^* Z_i,\ A=\sum_i A_i,\ \nu=n-r\).
Use \(E\) for the entrywise group trace onto the matrix base, \(\ell=\mathrm t\log\) with the summed trace on positive invertibles and \(\operatorname{Tr}\) for the scalar matrix trace.
The \(A_i\) are free over the matrix base by the reduced word rule.
One may include \(s I\) in this family, \(0<s\le1\), since a centered element of the base is zero.
Put
\[
             D=E((A+sI)^{-1}),\qquad C=D^{-1}.
\]
These are real by coefficient conjugation and \(C\ge sI\).
For arbitrary real scalar trials \(H_i>0\), [C2430 (1)](Yin_C_A2430_v1.md#statement) gives
\[
 \ell(A+sI)\ge (m-1)(n-\log\det C)+s\operatorname{Tr}D
                   +\sum_i \big(\ell(A_i+H_i)-\operatorname{Tr}(D H_i)\big).
                                                                         \tag{4}
\]
In fact first replace all \(A_i\) by \(A_i+\epsilon I\).
Evaluate the formula for \(m+1\) summands at its minimizer \(D_\epsilon=E((A+(s+m\epsilon)I)^{-1})\).
Use \(D_\epsilon^{-1}-sI>0\) in the extra inner term and the fixed trials in the others, then let \(\epsilon\downarrow0\).
The extra term tends to \(\log\det C-n+s\operatorname{Tr}D\), proving (4).
Also \(s\operatorname{Tr}D\ge\nu\).

Take the [rational flag of \(C\) in C692](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) with spaces \(V_j\) starting at zero, block sizes \(l_j\) and increasing slopes \(\lambda_j\), so
\(\sum_j l_j\lambda_j=\log\det C\).
The first slope is at least \(\log s\) since any integral basis of a rank \(l\) sublattice has Euclidean Gram determinant at least one.
Define \(a_{ij}\) by increments of \(a_i(V_j)=d(Z_i V_j)\), the dimension on the amplified scalar subspace.

### Scaling only the scalar support

For \(q>0\) we claim
\[
        \ell(A_i+qC)-\log\det(qC)+2c_i
                   \ \ge\ \sum_j a_{ij}(-\lambda_j-\log q)_+ .          \tag{5}
\]
Compress the difference to the prefix with \(\lambda_j+\log q<0\), using a column basis \(B\) of its full integer lattice.
As in [C2427 (6), (9)](Yin_C_A2427_v1.md#the-cost-at-each-factor), with \(Q=\ker(Z_i B)\) and \(C_0=B^*qC B\), the left side dominates
\[
                2h_i(Q)+\ell_Q(C_0)-\log\det C_0 .
\]
Here \(\ell_Q\) traces the compressed logarithm in the sense of taking the logarithm after compression.
For the empty prefix use nonnegativity of the difference by itself.

Split the weighted height successively along these blocks as in [C2421 (5)](Yin_C_A2421_v1.md#subspaces-quotients-and-complements).
This step has no size or rank restriction.
The successive images of the intersections of \(Q\) have dimensions \(l_j-a_{ij}\), by subtracting the kernel dimensions at consecutive prefixes.
The metric on each quotient is \(e^{\lambda_j+\log q}\) times a stable determinant-one lattice metric.
For the rescaled stable metric the weighted height is at least zero by [C731 (1)](Yin_C_A0731_v1.md#statement) at parameter zero, since every scalar sublattice has log Gram determinant at least zero.
Thus the contribution to the weighted height before rescaling is at least \((l_j-a_{ij})(\lambda_j+\log q)\).
Subtracting \(\log\det C_0\) proves (5).

Let \(U_i\) be the chosen scalar space of dimension \(k_i\), and \(\Pi_i\) the orthogonal projection onto \(C^{-1/2} U_i\).
Take
\[
          H_i=C^{1/2}(I-\Pi_i+q_i\Pi_i)C^{1/2},\qquad q_i>0 .
\]
Then \(\operatorname{Tr}(D H_i)=n+k_i(q_i-1)\) and \(\log\det H_i=\log\det C+k_i\log q_i\).
Moreover
\[
             Z_i H_i^{-1}Z_i^*=q_i^{-1}Z_i C^{-1}Z_i^* .
\]
Thus \(\ell(A_i+H_i)-\log\det H_i=\ell(A_i+q_i C)-\log\det(q_i C)\), by factoring out the metric and using polar decomposition as in C2427.
Equation (4) gives
\[
 \ell(A+sI)+2\sum_i c_i
    \ge \log\det C-r+\sum_i k_i(\log q_i+1-q_i)
                       +\sum_{ij}a_{ij}(-\lambda_j-\log q_i)_+.       \tag{6}
\]

### Allocating the ranks along the flag

Define \(u_{ij}\) by increments of \(\min\{\alpha_i,a_i(V_j)\}\).
Thus \(0\le u_{ij}\le a_{ij}\) with row sums \(\alpha_i\).
For any prefix \(V\),
\[
                       \sum_i\min\{\alpha_i,a_i(V)\}\ge \dim V-\nu .   \tag{7}
\]
Indeed let \(I_0\) be the set with \(a_i(V)<\alpha_i\).
The sum of these \(a_i(V)\) is at least the rank of the restriction of the corresponding stack to \(V\), which is at least \(r(I_0)-(n-\dim V)\).
Now use (1) on \(I_0\) and add the other \(\alpha_i\).

In (6) use \(u_{ij}(-\lambda_j-\log q_i)\) as lower bounds for the last summands.
The coefficient of \(\lambda_j\) is now \(l_j-\sum_i u_{ij}\).
The cumulative sums of these coefficients are at most \(\nu\) by (7), with final sum exactly \(\nu\).
Summation by parts therefore gives a contribution at least \(\nu\lambda_1\ge\nu\log s\).
It follows that
\[
      \ell(A+sI)-\nu\log s+2\sum_i c_i
       \ge -r+\sum_i\big((k_i-\alpha_i)\log q_i+k_i(1-q_i)\big).
\]
Choose \(q_i=1-\alpha_i/k_i\) for \(\alpha_i<k_i\), and take the limit at zero for equality, omitting a zero scalar support entirely.
The linear terms cancel \(-r\).
Let \(s\) decrease to zero and use spectral integration off the kernel to obtain the first bound of (2).
For the rest apply concavity of \(-(1-x)\log(1-x)\) on \([0,1]\) with weights \(k_i/K\), then use the tangent at zero.
If \(K=0\) all terms vanish.
Finally [C2427 (2)](Yin_C_A2427_v1.md#statement) gives (3).

## Current assessment

[Selected decision](#decision-reviewed-half-residual-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:02 |
| status | open |
| reason | Independent verification is pending for the scale choice on each support, rank allocation and the full singular bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for all feasible rank allocations, real scalar supports and the private matrix estimate. |
| argument | [Argument](#argument) | Linear penalty, stable quotients, selective scaling, prefix comparisons and limit. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Rational flag and stable quotient metrics. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Heights with nonnegative weighted height on stable metrics, without rank restrictions. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Weighted splitting (5) prior to any size restriction. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Private comparison, residual estimate (6), prefix compression and Schur complements. |
| dependency | [C2430](Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Exact formula and the minimizer at strictly positive data. |

### Decision reviewed-half-residual-rank

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:06 |
| status | proved |
| reason | I accept (2) and (3) for all the allocations and scalar supports in the statement. In the zero support case the three loss terms vanish, and the private heights can still be positive. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for all feasible rank allocations, real scalar supports and the private matrix estimate. |
| argument | [Argument](#argument) | Linear penalty, stable quotients, selective scaling, prefix comparisons and limit. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Rational flag and stable quotient metrics. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Heights with nonnegative weighted height on stable metrics, without rank restrictions. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Weighted splitting (5) prior to any size restriction. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Private comparison, residual estimate (6), prefix compression and Schur complements. |
| dependency | [C2430](Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Exact formula and the minimizer at strictly positive data. |
| review | [R2407](../audits/reviews/Yin_R_A2407_v1.md#finding) | Independent verification of the full bound, regularization, allocation and the five input scopes. |
