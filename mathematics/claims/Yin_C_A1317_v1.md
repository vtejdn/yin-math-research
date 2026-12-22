---
author: Yin
---

# Small singular values of a free sum from dimension estimates on both sides

Let projections be free over a tracial von Neumann algebra, with their traces adding up to one.
We give a power bound at zero from two inequalities tested on subspaces over the base.
One uses the projections and the other their complements.
We also allow errors depending on the singular threshold in the tests.
A bound on the integral of the errors along the logarithmic axis then gives a logarithmic determinant bound, with analogues for every positive logarithmic moment.

I developed this comparison on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C1274](Yin_C_A1274_v1.md#two-estimates-for-sums-of-projections), compactness controls the condition number of a positive element of the finite-dimensional base.
Here the base can be infinite-dimensional.
We estimate the traces above and below moving thresholds of that element separately.
The power estimate uses the integral of its inverse **outside** a small spectral subspace.

## Statement

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(\mathcal B\subseteq\mathcal M\) a unital von Neumann subalgebra and \(E\) the trace-preserving conditional expectation onto \(\mathcal B\).
Let \(P_1,\ldots,P_q\) be projections free over \(\mathcal B\) for \(E\), \(q\ge2\), with
\[
                  \sum_i\tau P_i=1,\qquad K_i=1-P_i,\qquad
                  T=\sum_i P_i .
\]
Write \(r_\epsilon(A)=\tau\mathbf1_{(\epsilon,\infty)}(|A|)\) for \(\epsilon>0\).
For a projection \(p\in\mathcal B\) put \(a=\tau p\).
Fix \(0<\delta<1\).

* Suppose for a fixed \(0<\epsilon<1\) and every \(p\) with \(a\le1/2\),
  \[
                 \sum_i r_\epsilon(P_i p)\ge(1+\delta)a,\qquad
                 \sum_i r_\epsilon(K_i p)\ge(q-1+\delta)a .          \tag{1}
  \]
  Then
  \[
            \tau\mathbf1_{[0,s]}(T)\le C_0 s^\gamma\qquad (0<s\le1)   \tag{2}
  \]
  with \(C_0<\infty,\ \gamma>0\) depending only on \(q,\delta,\epsilon\).

* More generally assume (1) at \(\epsilon=e^{-v}\) for all \(v>0\), subtracting \(\psi(v)\) on each right side, with \(\psi\) bounded nonnegative and nonincreasing.
  There are \(0<\theta<1,\ c>0,\ C_0<\infty\) depending only on \(q,\delta\) such that, for \(u>0\),
  \[
      \tau\mathbf1_{[0,e^{-u}]}(T)
       \le C_0 e^{-u/4}
        +C_0\sum_{j=0}^\infty\theta^j
          \left(e^{-c u/(j+1)^2}+\psi\left(\frac{c u}{(j+1)^2}\right)\right).
                                                                        \tag{3}
  \]
  In particular if \(\psi(v)\to0\) then \(T\) is injective.
  For every \(b>0\),
  \[
         \tau\big((\log^- T)^b\big)
              \le C_b\left(1+\int_0^\infty v^{b-1}\psi(v)\,dv\right), \tag{4}
  \]
  where \(\log^-0=+\infty\) and the constant depends only on \(q,\delta,b\).
  Uniform smallness at infinity of the tails of the integrals on the right, with a common bound on \(\psi\), gives uniform integrability on the left.

## Argument

### Subordination and a restricted inverse

For \(0<s\le1\) set \(R=(T+s)^{-1}\), \(C=E(R)^{-1}\).
We use the positive regularization of [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), from [Belinschi, Bercovici and Liu (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis).
Group all summands other than the \(i\)-th together, as in [C1282](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity).
For \(E_i\) the trace-preserving expectation onto \(W^*(\mathcal B,P_i)\) we have
\[
  H_i=E_i(R)^{-1}-P_i\in\mathcal B,\qquad
  s\le H_i\le C\le q+1,\qquad
  E((P_i+H_i)^{-1})=C^{-1},\qquad \sum_i H_i=(q-1)C+s.             \tag{5}
\]
Indeed the limit from the upper half-plane at \(-s\) uses only norm continuity and the lower bound \(1/(q+1)\) on the positive resolvent.
The order bounds follow from \(R\le(P_i+s)^{-1}\) and \(H_i\in\mathcal B\).
Finally \(E(P_i R)=1-H_i C^{-1}\), giving the sum by the resolvent equation.
We use [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) and [trace-preserving expectations](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) throughout.

Put \(\lambda=s\tau(C^{-1})\).
Then
\[
     \tfrac12\tau\mathbf1_{[0,s]}(T)\le\lambda
         =1-\sum_i\tau(P_i(P_i+H_i)^{-1})
         \le(q-1)\tau C+s .                                        \tag{6}
\]
The lower bound uses \(\lambda=s\tau R\).
For the upper bound compress the inverse to the \(P_i\) corner.
The result dominates the inverse of \(P_i+P_i H_i P_i\) there by the Schur complement, hence dominates \(P_i-P_i H_i P_i\).
Now use the sum of the projection traces and (5).

Define
\[
  D_i=C^{-1/2} H_i C^{-1/2},\qquad
  R_i=(C^{-1/2}P_i C^{-1/2}+D_i)^{-1}.
\]
Thus \(D_i\in\mathcal B\) are invertible positive contractions, \(\sum_i D_i=q-1+s C^{-1}\), and \(E(R_i)=1\).
Take any projection \(v_i\le K_i\) and let \(V_i\) be the projection onto \(C^{1/2}v_i\mathcal H\) in the representing Hilbert space \(\mathcal H\).
The inverse \(W_i=(V_i D_i V_i)^{-1}\) in that corner, extended by zero, satisfies
\[
       W_i\le R_i,\qquad 0\le E W_i\le1,\qquad
              \tau(D_i W_i)=\tau V_i=\tau v_i.                     \tag{7}
\]
Indeed \(P_i C^{-1/2}V_i=0\), so the compression of \(R_i^{-1}\) is \(V_i D_i V_i\).
For a positive invertible \(A\) and a projection \(V\), the extended inverse on the corner is at most \(A^{-1}\), since
\[
     A^{1/2} V (V A V)^{-1}_{V} V A^{1/2}
\]
is the projection onto \(A^{1/2} V\mathcal H\).
This gives (7), with the trace equality using the cyclic property and equality of support traces.

For any projection \(F\in\mathcal B\) we will use
\[
       \tau v_i\le \tau((1-F)D_i)
                        +2\sqrt{\tau(F)\,\tau(F W_i)} .             \tag{8}
\]
To see this replace \(W_i\) by \(E W_i\) in the last trace formula of (7).
Expand at \(1-F\) using \(D_i=(1-F)D_i(1-F)+F D_i+D_i F-F D_i F\).
The first term costs at most \(\tau((1-F)D_i)\) and the last subtracted term is nonnegative in the trace pairing.
Apply trace Cauchy–Schwarz to \(F D_i,F E W_i\), using both contractions, for the other two traces.
One can also replace \(\tau(F)\) in the square root by \(\tau W_i\), applying Cauchy–Schwarz to \(F W_i^{1/2}, D_i W_i^{1/2}\).

### Two neighboring thresholds for \(C\)

Write
\[
        h(t)=\tau\mathbf1_{(t,\infty)}(C),\qquad
        f(t)=\tau\mathbf1_{[0,t)}(C).
\]
Fix \(0<t<T_0\), \(0<\epsilon<1\).
Let \(\eta\) be the permitted subtraction on both right sides of (1), zero in the fixed-threshold assertion.
Put
\[
                         \alpha=t/(T_0\epsilon^2).
\]
For \(v_i\) as in (7), write \(Z_i=C^{-1/2}W_i C^{-1/2}\), supported in \(v_i\).
This follows from the range of \(V_i\) and invertibility of \(C\).

First suppose \(h(t)\le1/2\) and \(\alpha\le1/2\).
Use \(p=\mathbf1_{(T_0,\infty)}(C)\) and take \(v_i\) to be the right cut of \(p K_i\) above \(\epsilon\).
Then \(v_i p v_i\ge\epsilon^2 v_i\), and \(\sum_i\tau v_i\ge(q-1+\delta)h(T_0)-\eta\) by (1) and adjunction.
For \(F=\mathbf1_{[0,t]}(C)\) we have
\[
         \tau(F W_i)\le t\tau Z_i
             \le t\epsilon^{-2}\tau(p Z_i)
             \le \alpha\tau W_i .
\]
Thus \((1-\alpha)\tau W_i\le\tau((1-F) W_i)\le h(t)\) by (7).
Use the alternative square root bound of (8) and sum over \(i\) to obtain
\[
   (q-1+\delta) h(T_0)
        \le (q-1+s/t+4q\sqrt\alpha) h(t)+\eta .                     \tag{9}
\]

Now suppose \(f(T_0)\le1/2\).
Use \(p=\mathbf1_{[0,T_0)}(C)\) and take \(v_i\) to be the right cut of \((1-p)K_i\) above \(\epsilon\).
This time
\[
           \tau v_i=\tau K_i-\tau p+r_\epsilon(P_i p).
\]
Indeed the part discarded inside \(K_i\) is the spectral projection of \(K_i p K_i\) at or above \(1-\epsilon^2>0\).
It has the same trace as the corresponding cut of \(p K_i p\), which is the part inside \(p\) at or below \(\epsilon^2\) for \(p P_i p\).
Thus
\[
          \sum_i\tau v_i\ge q-1-(q-1-\delta)f(T_0)-\eta.              \tag{10}
\]
Put \(F=\mathbf1_{[0,t)}(C)\) and use the good projection \(1-p\) to obtain the more precise estimate
\[
 \begin{split}
   \tau(F W_i)&\le t\epsilon^{-2}\tau((1-p)Z_i)\\
       &\le t\epsilon^{-2}\tau\big(\mathbf1_{[T_0,\infty)}(C) C^{-1}\big)
                                =:D(t,T_0)\le\alpha.                \tag{11}
 \end{split}
\]
For the second inequality \(E Z_i\le C^{-1}\) by (7).
Combining (8) with (10) and the sum of the \(D_i\) gives
\[
      (q-1) f(t)
          \le(q-1-\delta)f(T_0)+\eta+s/t+
                                      2q\sqrt{f(t) D(t,T_0)}.
\]
Use \(2q\sqrt{ab}\le(\delta/2)a+(2q^2/\delta)b\).
In particular with constants \(A<\infty\) and \(0<\theta<1\) depending only on \(q,\delta\),
\[
            f(t)\le\theta f(T_0)+A\big(\eta+s/t+D(t,T_0)\big).       \tag{12}
\]
By increasing \(\theta<1\) and \(A\), (9) gives
\[
            h(T_0)\le\theta h(t)+A\big(\eta+s/t+\sqrt\alpha\big)      \tag{13}
\]
when \(h(t)\le1/2\).
The latter also holds for \(\alpha>1/2\) by the bound one.

### Variable thresholds

Set \(s=e^{-u}\).
At least one of \(h(\sqrt s), f(\sqrt s)\) is at most \(1/2\), using strict spectral tails.
In the first case move upwards from \(\sqrt s\) in the interval \([\sqrt s,s^{1/4}]\), using (13).
In the second move downwards in \([s^{3/4},\sqrt s]\), using (12).
For any log gap \(w=\log(T_0/t)>0\) in the indicated interval take \(\epsilon=e^{-w/4}\), so \(\alpha=e^{-w/2}\).
Then either comparison bounds the farther tail by \(\theta\) times the nearer one plus
\[
                       A\left(\psi(w/4)+e^{-u/4}+e^{-w/4}\right).
\]
Here \(s/t\le e^{-u/4}\).
Starting at the **far** endpoint, step back toward \(\sqrt s\) with successive log gaps \(w_j=u/(8(j+1)^2)\), \(j\ge0\).
Their sum is at most \(u/4\).
The relevant half-trace condition holds at every step.
Iterate the inequality and let the number of steps tend to infinity, using that the remaining tail is bounded by one and multiplied by a power of \(\theta\).
This gives the bound on the right of (3) for the far endpoint in either case.

In the first case \(\tau C\le s^{1/4}+(q+1)h(s^{1/4})\), so use (6).
In the second use \(\lambda=s\tau(C^{-1})\le f(s^{3/4})+s^{1/4}\) since \(C\ge s\).
This proves (3).
The limit for injectivity follows by dominated convergence in the series.
For (4) integrate against \(b u^{b-1}\).
Substituting \(v=c u/(j+1)^2\) costs a constant times \((j+1)^{2b}\), summable after multiplication by \(\theta^j\).
The same substitution proves uniform smallness of the integrals on rays by first discarding a uniformly small tail of the series and then treating the remaining finite terms.
The uniform bound on \(\psi\) handles bounded intervals.
These ray integrals of the distribution functions give the integral of the excess of the power above a threshold, which controls the tail integral beyond twice that threshold.

### Fixed threshold and a power estimate

Take (1) with fixed \(\epsilon\), hence \(\eta=0\).
Choose a number \(L>1\) sufficiently large in terms of \(q,\delta,\epsilon\), and use
\(m=\lfloor u/(4\log L)\rfloor\) steps of ratio \(L\) from \(\sqrt s\).
It suffices to treat large \(u\).

If \(h(\sqrt s)\le1/2\), (9) gives
\[
            h(\sqrt s L^j)\le\theta_1 h(\sqrt s L^{j-1})
                          \qquad(1\le j\le m)
\]
for some \(0<\theta_1<1\), since \(4q/(\sqrt L\epsilon)\) and \(s/t\) can be made less than \(\delta/4\) each.
Thus (6) gives \(\lambda\le C(s^{1/4}+\theta_1^m)\) by cutting \(C\) at \(\sqrt s L^m\).

If \(f(\sqrt s)\le1/2\), write \(f_j=f(\sqrt s L^{-j})\) for all integers \(j\), using just \(f_j\le1\) when \(j\le0\).
For \(1\le j\le m\) put \(t=\sqrt s L^{-j}\), \(T_0=Lt\).
In (11) integrate over the half-open intervals \([T_0 L^l,T_0 L^{l+1})\), \(l\ge0\), to see
\[
              D(t,T_0)\le\frac{1}{L\epsilon^2}
                               \sum_{l\ge0} L^{-l} f_{j-2-l}.
\]
Thus (12) gives
\[
          f_j\le\theta f_{j-1}+A e^{-u/4}
                       +\frac A{L\epsilon^2}\sum_{l\ge0}L^{-l} f_{j-2-l}.
\]

Fix \(\theta<\rho<1\) and enlarge \(L\) until \(L\rho>1\) and
\[
        b_0=\theta/\rho+
           \frac{A}{L\epsilon^2\rho^2(1-1/(L\rho))}<1 .
\]
Then \(e^{-u/4}\le\rho^j\) for \(j\le m\).
Induction gives \(f_j\le B\rho^j\) up to \(m\), taking \(B\ge\max\{1,A/(1-b_0)\}\).
As \(C\ge s\), the cut at \(\sqrt s L^{-m}\) now gives \(\lambda\le f_m+\sqrt s L^m\le B\rho^m+s^{1/4}\).
Together the two cases prove (2) by (6).

A bounded search on regularity for free additive convolution over an operator algebra and on singular estimates from dimension inequalities supplied no additional input for the comparison.
The strict excess at a fixed threshold in (1) is stronger than positivity of an exact rank gap separately at each projection.
The proof gives no uniform power estimate from the latter condition alone.

## Current assessment

[Selected decision](#decision-reviewed-two-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:54 |
| status | open |
| reason | The two recurrences and their power and logarithmic consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) with arbitrary base, uniform constants, injectivity and uniform integrability. |
| argument | [Argument](#argument) | Resolvent identities, restricted inverse, both threshold estimates and both iterations. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Equation (3) for general base at positive regularization. |
| dependency | [C1282](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) | Grouping other free summands to derive their sum identity, using the general base here. |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Equation (3.7) for bounded selfadjoints over a general base. |
| dependency | [AP18 spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) | §§2.2 and 7.2, projections, supports and functional calculus. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation. |

### Decision reviewed-two-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:00 |
| status | proved |
| reason | R1270 verifies both recursions at the strict endpoints, their iterations, the uniform tails and the use of subordination over the stated base. I accept these sufficient tests with the stipulated thresholds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) with arbitrary base, uniform constants, injectivity and uniform integrability. |
| argument | [Argument](#argument) | Resolvent identities, restricted inverse, both threshold estimates and both iterations. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Equation (3) for general base at positive regularization. |
| dependency | [C1282](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) | Grouping other free summands to derive their sum identity, using the general base here. |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Equation (3.7) for bounded selfadjoints over a general base. |
| dependency | [AP18 spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) | §§2.2 and 7.2, projections, supports and functional calculus. |
| dependency | [AP18 expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation. |
| review | [R1270](../audits/reviews/Yin_R_A1270_v1.md#finding) | Complete independent review of (1)–(4) including the general-base inputs and uniform assertions. |
