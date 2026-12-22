---
author: Yin
---

# Quantitative cancellation over a common tracial subalgebra

When several subgroup algebras are orthogonal off a common part, a zero sum of affiliated operators forces each summand into the common algebra by [C1302](Yin_C_A1302_v1.md#statement).
What if the sum has a finite logarithmic moment, with no moment hypothesis on the summands?
There is still a decomposition by elements in the common algebra.
We give uniform estimates even for truncated logarithms.
The correcting elements sum to zero and one choice works at every height of truncation.

I developed this variational argument for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
The two variables are a common right multiplier and translations by elements of the common algebra.
They respectively control the conditional overlap of large projections and the part of a bounded truncation explained by its conditional mean.
The hypotheses require only pairwise orthogonality of the indicated complements.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Let \(\mathcal N\subseteq\mathcal M_i\subseteq\mathcal M\) be unital von Neumann subalgebras, \(1\le i\le r\), with \(E\) the trace-preserving expectation onto \(\mathcal N\).
Assume
\[
           \tau(v^*w)=\tau(E(v)^*E(w))\quad
      (v\in\mathcal M_i,\ w\in\mathcal M_j,\ i\ne j).                \tag{1}
\]
For \(x_i\in L^0(\mathcal M_i)\) arbitrary put \(Y=\sum_i x_i\).
Take \(f(s)=s/(1+s)\) on \([0,\infty)\) and write
\[
          d_t(x)=\tau f(|x|^2/t^2),\qquad
          F_x(t)=\tau\mathbf1_{(t,\infty)}(|x|).
\]
Constants \(C_r\ge1\) may increase in the proof.

For every \(u>0\) there exist \(c_i\in L^0(\mathcal N)\) with \(\sum_i c_i=0\) such that, for \(z_i=x_i-c_i\),
\[
         \sum_i d_u(z_i)\le C_r d_u(Y),\qquad
         \sum_i F_{z_i}(C_r t)\le C_r d_t(Y)\quad (t\ge u).          \tag{2}
\]
For \(u=1\) the same choices give for every \(R\ge1\)
\[
      \sum_i \tau\min\{\log(1+|z_i|^2),R\}
             \le C_r\,\tau\min\{\log(1+|Y|^2),R\}.                   \tag{3}
\]
Thus if \(Y\) has finite positive logarithmic moment, each \(x_i\) differs from an element of \(L^0(\mathcal N)\) by one with finite positive logarithmic moment.
For every \(a>0\), uniform bounds on or uniform integrability of \((\log^+|Y|)^a\) also pass to \((\log^+|z_i|)^a\) over arbitrary families with fixed \(r\).
Here the positive part of the logarithm vanishes at zero.
Equations (2)–(3) hold with the same constants for finite traces and for finite matrices with the sum trace.
For the family implications about positive logarithmic powers with varying finite traces it suffices to assume in addition that \(\sup d_1(Y)<\infty\), automatic for bounded total traces.
The uniform bound implication can fail even in dimension sixteen under arbitrary rescaling of the traces without the extra control.
The estimates apply in particular to group von Neumann algebras of subgroups with the same pairwise intersection, over the algebra of that intersection.

## Argument

### A single scale and the two variables

We first prove the first inequality in (2) alone, allowing a new choice at each scale.
Scale to \(u=1\), write \(d=d_1\) and first take bounded \(x_i\).
Use the spectral calculus and the trace-preserving conditional expectation as in [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) and [§9.1](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).

For \(a_i\in\mathcal N\) with \(\sum_i a_i=0\) and \(b\in\mathcal N\) boundedly invertible put
\[
  Z_i=(x_i-a_i)b,\quad A=\sum_i Z_i^* Z_i,\qquad
  \Phi(a,b)=\tau\log(1+A)+
                  \epsilon\tau\big(b^*b-1-\log(b^*b)\big).           \tag{4}
\]
Choose \(0<\epsilon<1\) later depending only on \(r\).
Both terms are nonnegative.

We recall the trace tangent bound on bounded positive invertibles
\[
           \tau\log L-\tau\log K\le\tau(K^{-1}(L-K)).               \tag{5}
\]
Indeed along a norm differentiable positive invertible path the derivative of the trace logarithm is \(\tau(K^{-1}K')\), by the resolvent integral as in [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The integral follows from the scalar formula for \(\log\), and its derivative under the trace has integrand \(\tau((K+s)^{-2}K')\), locally dominated by a constant times \((c+s)^{-2}\) with \(c>0\).
On a segment the second derivative is minus the trace of the square of \(K^{-1/2}K'K^{-1/2}\).
This also gives monotonicity on increasing segments.

For \(0<\delta<1\) take \((a,b)\) within \(\delta\) of the infimum.
We can take \(0<b\le1\) with bounded inverse.
Removing a right unitary from \(b\) preserves the functional by unitary conjugacy.
For positive \(b\), replacing it by \(\min\{b,1\}\) decreases the penalty weakly and has the same effect on the first term.
Indeed for \(T=\sum_i |x_i-a_i|^2\) use \(\tau\log(1+b T b)=\tau\log(1+T^{1/2} b^2 T^{1/2})\) by polar decomposition.

Write \(D=\tau f(A)\).
Then
\[
              \|E f(A)-\epsilon(1-b^2)\|_1\le C\sqrt\delta          \tag{6}
\]
for a numerical constant.
To see this vary \(b\) to \(b e^{sH}\) with \(H=H^*\in\mathcal N,\ \|H\|\le1,\ 0<s\le1\).
In the first term use \(A^{1/2}e^{2sH}A^{1/2}\) inside the regularized logarithm, by polar decomposition.
Its change is at most \(\tau(f(A)(e^{2sH}-1))\) by (5).
The trace of \(\log(e^{sH}b^2 e^{sH})\) changes by exactly \(2s\tau H\), by the derivative formula.
Consequently
\[
    -\delta\le\Phi(a,b e^{sH})-\Phi(a,b)
      \le 2s\tau\big(H(E f(A)-\epsilon(1-b^2))\big)+C s^2 .
\]
The remainder bound is uniform by the norm expansion of \(e^{2sH}\) and \(b^2,f(A)\le1\).
Taking \(H\) the negative sign of the difference and \(s=\sqrt\delta\) yields (6).

### Large projections

Write \(P_i=\mathbf1_{(1,\infty)}(|Z_i|)\).
Then \(P_i\le2 f(Z_i^*Z_i)\le2 f(A)\) by inverse order, so \(\tau(P_i)\le2D\).
For \(i\ne j\), (1) and (6) imply
\[
           \tau(P_iP_j)=\tau(E(P_i)E(P_j))
                    \le 4\epsilon D+C\sqrt\delta .                   \tag{7}
\]
Indeed \(E(P_i)\le2 E f(A)\), and \(E(P_j)\) is a positive contraction.

Use the large projection estimate of [C1302](Yin_C_A1302_v1.md#making-all-summands-square-integrable) with (7).
For fixed \(i\) let \(S=\sum_{j\ne i}P_j\), \(J=s(S)\),
\[
         K=J\vee\mathbf1_{(1,\infty)}(|Y b|),\qquad
         R_i=\mathbf1_{(2r,\infty)}(|Z_i|).
\]
Since \(\tau(J)\le\tau(S)\),
\[
             \tau((S-J)^2)\le\tau(S^2-S)
                        \le C_r(\epsilon D+\sqrt\delta).
\]
Also \(J\le 2S+(S-J)^2\) by positivity of \(S^2\).
Thus \(\tau(P_i K)\le C_r(\epsilon D+\sqrt\delta)+2d(Y)\) by (7) and the projection dimension bound for the join.
Here \(F_{Y b}(1)\le F_Y(1)\le2d(Y)\), since right multiplication by a contraction cannot increase singular tails, by taking the adjoint and using the order on squares.

The equation \(\sum_i Z_i=Y b\) gives \(\|Z_i(1-K)\|\le r\).
Multiplying on the left by the partial inverse on the cut \(R_i\) gives \(\|R_i(1-K)\|\le1/2\).
Since \(R_i\le P_i\), this gives \(3\tau(R_i)/4\le\tau(P_i K)\).
In particular
\[
                  \sum_i\tau(R_i)
                         \le C_r(\epsilon D+d(Y)+\sqrt\delta).      \tag{8}
\]

### Removing the conditional means

Cut \(Z_i\) to \(U_i=Z_i(1-R_i)\) and put \(U=\sum_i U_i\).
Then
\[
             \|U\|_2^2\le C_r\left(d(Y)+\sum_i\tau(R_i)\right).
\]
Indeed on the complement of \(\bigvee_i R_i\vee\mathbf1_{(1,\infty)}(|Y b|)\) the sum agrees with \(Y b\), whose squared trace norm there is at most \(2d(Y b)\le 2d(Y)\) by the tail comparison.
On the rest use \(\|U\|\le 2r^2\).
Set \(C_i=E(U_i)-E(U)/r\), so \(\sum_i C_i=0\).
The \(U_i-E(U_i)\) are pairwise orthogonal in trace square norm by (1), and orthogonal to \(\mathcal N\).
Hence
\[
             \sum_i\|U_i-C_i\|_2^2
                 =\|U-E(U)\|_2^2+\|E(U)\|_2^2/r\le\|U\|_2^2.         \tag{9}
\]

Now change \(a_i\) to \(a_i+C_i b^{-1}\), which replaces \(Z_i\) by \(Z_i-C_i\) and leaves the penalty unchanged.
By near minimality and the tangent bound (5) with \(K=1+A\),
\[
 \begin{split}
         D&\le\delta+\sum_i\|(Z_i-C_i)(1+A)^{-1/2}\|_2^2\\
           &\le\delta+2\sum_i\|U_i-C_i\|_2^2+2\sum_i\tau(R_i).        \tag{10}
 \end{split}
\]
For the last inequality \(Z_i R_i(1+A)^{-1/2}\) has support trace at most \(\tau(R_i)\), and is a contraction since \(R_i Z_i^*Z_i R_i\le A\).
Equations (8)–(10) give \(D\le C_r(\epsilon D+d(Y)+\sqrt\delta)\) with the constant independent of \(\epsilon\).
Choosing \(\epsilon\) sufficiently small gives
\[
                  D+\tau(1-b^2)\le C_r(d(Y)+\sqrt\delta)
\]
by absorption and (6).

### Removing the multiplier

Recall \(T=\sum_i |x_i-a_i|^2\).
For any bounded \(H\) one has
\[
           \tau f(T)\le\tau(H^* T H)+\|1-H\|_2^2
\]
by completing the square with minimum at \(H=(1+T)^{-1}\).
Choose \(H=b(1+A)^{-1}\).
The first term is at most \(D\) since \(b T b=A\).
The second is at most \(2\tau(1-b^2)+2D\), by \(1-H=(1-b)+b f(A)\).
Using inverse order once again gives
\[
          \sum_i d(x_i-a_i)\le r\tau f(T)\le C_r(d(Y)+\sqrt\delta).
                                                                        \tag{11}
\]

This proves the single-scale infimum bound for bounded inputs.
For arbitrary inputs, truncate each \(x_i\) on the right at large absolute value.
These cuts change the sum and the individual differences with *any* chosen \(a_i\) by terms of support trace tending to zero.
A perturbation of support trace \(\rho\) changes each singular tail by at most \(\rho\) by intersecting with its kernel, hence changes \(d\) by at most \(\rho\) by integration.
This proves the same infimum bound for all inputs.
If \(Y\ne0\), take a choice within \(d(Y)\) of the infimum.
If \(Y=0\), [C1302 (4)](Yin_C_A1302_v1.md#statement) gives \(x_i\in L^0(\mathcal N)\) so we can take \(c_i=x_i\) simultaneously at all scales.
Scaling back gives the first assertion in (2) at every single prescribed threshold.

### One choice for all large thresholds

Assume \(Y\ne0\) and set \(u_0=u\).
Choose \(u_k\) so that \(d_{u_k}(Y)=2^{-k} d_u(Y)=d_k\), \(k\ge0\).
The function of the threshold is continuous, strictly decreasing to zero by the spectral integral, and \(u_{k+1}\ge\sqrt2\,u_k\) by the scalar formula for \(f\).
Take the preceding choices \(a_i^k\) at \(u_k\) with sum zero and put \(b_i^k=a_i^{k+1}-a_i^k\).
Let \(q_k\in\mathcal N\) be the join over \(i\) of the right cuts of \(b_i^k\) above \(2u_{k+1}\).
By writing this difference through \(x_i\) and intersecting the two low projections,
\[
                 \tau(q_k)\le C_r d_k,\qquad
                   \|b_i^k(1-q_k)\|\le 2u_{k+1}.
\]
Indeed \(F_{x_i-a_i^k}(u_k)\le2d_{u_k}(x_i-a_i^k)\), and likewise at \(k+1\).

Define
\[
                       c_i=a_i^0+\sum_{k\ge0} b_i^k q_k .
\]
This series converges [in measure in the common algebra](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), since the right supports of all terms from \(k\) onward have join \(Q_k=\bigvee_{j\ge k}q_j\) or smaller, of trace at most \(C_r d_k\).
The use of the same \(q_k\) at all \(i\) preserves the zero sum.
In particular \(c_i-a_i^0\) has support trace at most \(C_r d_0\), giving the first estimate in (2) also for these \(c_i\).
On \(1-Q_k\),
\[
       (c_i-a_i^k)(1-Q_k)
                    =-\sum_{j<k}b_i^j(1-q_j)(1-Q_k),
\]
of norm at most a numerical constant times \(u_k\) by geometric growth.
Intersecting with the good right cut for \(x_i-a_i^k\) gives \(\sum_i F_{z_i}(C_r u_k)\le C_r d_k\).
For \(u_k\le t<u_{k+1}\) use \(d_t(Y)\ge d_k/2\) to obtain (2).

### Logarithmic integrals

For \(R\ge1\) and fixed \(C\ge1\), splitting at \(C\) gives
\[
  \tau\min\{\log(1+|z|^2),R\}
           \le C' d_1(z)+2\int_1^{e^{R/2}} F_z(C t)\,\frac{dt}{t}.
\]
Indeed below \(C\) use the bounded ratio of \(\log(1+s^2)\) to \(f(s^2)\).
Above \(C\) use the constant \(\log(1+C^2)\) plus twice the positive logarithm of \(s/C\), truncating that extra term at \(R\).
Also \(f(s^2)\le\min\{\log(1+s^2),R\}\) and
\[
      2\int_1^{e^{R/2}} f(s^2/t^2)\,\frac{dt}{t}
             =\log(1+s^2)-\log(1+e^{-R}s^2)
             \le\min\{\log(1+s^2),R\}.
\]
Apply (2) with \(u=1\) to prove (3).
Equations (2) and (3) pass to finite matrices with the sum trace and to arbitrary finite traces by normalization.
Indeed (1) passes to matrices by summing over entries, and all terms in (2) and (3) scale by the same factor.
For subgroups, the Fourier supports outside their intersection are disjoint, giving (1).

### Families with varying trace

For logarithmic powers and \(t\ge1\) use
\[
                d_t(Y)\le F_Y(\sqrt t)+(2/t)d_1(Y).
\]
Indeed on \(s^2\le t\), \(f(s^2/t^2)/f(s^2)\le(1+t)/t^2\) for \(s>0\), and on the rest use the bound one.
By (2), for all sufficiently large \(w\) the trace above \(w\) of \(\log^+|z_i|\) is at most
\[
                 C_r\big(F_Y(e^{w/4})+C_r e^{-w}d_1(Y)\big).
\]
For \(w\ge0\) it is also at most \(2d_1(z_i)\le C_r d_1(Y)\).
Integration against \(a w^{a-1}\) gives the moment bound and uniform integrability when \(d_1(Y)\) is uniformly bounded.
Indeed the integral on a ray is the integral of the excess of the \(a\)-th power above the starting level in power units.
It controls the integral beyond twice that level up to a factor of two.

The following example was supplied by the independent reader of the [initial version](Yin_C_A1310_v1.md#statement).
On \(M_{16}(\mathbb C)\) take rank-one projections \(P,Q\) whose spanning unit vectors have inner product \(1/4\).
Take the common algebra of scalars and the two unital algebras generated respectively by \(P,Q\).
For normalized trace \(\tau(PQ)=1/256=\tau(P)\tau(Q)\), giving (1) on the two spans and hence also after rescaling the trace.
Put
\[
                  x_1=I/2-(8/5)P,\qquad x_2=I/2-(8/5)Q .
\]
On the span of the two vectors their sum and difference diagonalize \(P+Q\) with eigenvalues \(5/4,3/4\), and on its orthogonal complement \(P+Q\) vanishes.
Thus \(Y=x_1+x_2\) is a contraction.
For corrections \(c,-c\) the respective remainders on the two lines are \(-11/10-c,-11/10+c\), at least one of modulus at least \(11/10\).
As the trace is multiplied by factors tending to infinity, the sum of the two positive logarithmic power integrals becomes unbounded for every choice, while the input integral vanishes.
This excludes the unqualified uniform bound over varying finite traces.

A search on conditional independence, noncommutative moment inequalities and tracial measure convergence supplied no other premise.
In (2) one fixes \(u\) before choosing the corrections.
The proof gives no common correction at every arbitrarily small scale and no bound on the ranks of the remainders in terms of the rank of the sum.

## Current assessment

[Selected decision](#decision-reviewed-conditional-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:46 |
| status | open |
| reason | The full argument, separated trace hypotheses and failure of the unrestricted extension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), moment, matrix, finite trace and subgroup conclusions, and the counterexample for unbounded rescalings. |
| argument | [Argument](#argument) | Near minimizers, overlap estimate, conditional means, recovery, simultaneous choice, integration and the two projections. |
| dependency | [C1302](Yin_C_A1302_v1.md#statement) | Equation (4) for a zero sum of arbitrary affiliated operators. |
| dependency | [C1302 projection estimate](Yin_C_A1302_v1.md#making-all-summands-square-integrable) | Method of estimating a join from pairwise overlaps, proved here with a trace norm error. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Trace logarithm differentiation, included here for bounded positive invertibles. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of operations in measure on a finite tracial algebra. |

### Decision reviewed-conditional-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:49 |
| status | proved |
| reason | The near-minimum argument and simultaneous corrections give homogeneous estimates for all finite traces. The separate family hypothesis suffices for positive logarithmic powers, and the example from R1262 shows why the old unrestricted extension cannot be used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), moment, matrix, finite trace and subgroup conclusions, and the counterexample for unbounded rescalings. |
| argument | [Argument](#argument) | Near minimizers, overlap estimate, conditional means, recovery, simultaneous choice, integration and the two projections. |
| dependency | [C1302](Yin_C_A1302_v1.md#statement) | Equation (4) for a zero sum of arbitrary affiliated operators. |
| dependency | [C1302 projection estimate](Yin_C_A1302_v1.md#making-all-summands-square-integrable) | Method of estimating a join from pairwise overlaps, proved here with a trace norm error. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Trace logarithm differentiation, included here for bounded positive invertibles. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of operations in measure on a finite tracial algebra. |
| review | [R1263](../audits/reviews/Yin_R_A1263_v1.md#finding) | Independent verification of the full revised argument, including the additional trace hypothesis and the counterexample. |
