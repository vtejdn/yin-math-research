---
author: Yin
---

# Exact nullities and truncated logarithms for a stack of free measurements

Suppose positive matrices are free over a common algebra.
Each gives one measurement of the same inputs.
We give finite tests for the dimension of their common kernel and for the entire logarithmic integral near zero.
The tests involve the individual measurements and additions of subspaces constructed from their kernels.
All the estimates work simultaneously at every truncation depth, without bounds on the measurement norms.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the finite lattice inequality](Yin_C_A1575_v1.md#finite-inequality) with [the regularization in C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
The key estimate below for addition uses a strictly positive floor even on the complement of the kernel.

## Statement

Use a finite von Neumann algebra with a faithful normal trace \(\mathrm t\) of total mass a positive integer \(n\), summing traces on matrix diagonals.
For a bounded matrix \(Y\) and a real \(u\ge0\), put
\[
        J_u(Y)=\int_{(0,\infty)}\min\{u,\log^- x\}\,d\mu_{|Y|}(x)
\]
with trace spectral measure, \(\log^-x=\max\{0,-\log x\}\).
Use \(J_\infty=L_-\) for the limit.
The kernel never contributes.

Let \(\mathcal A_i\), \(1\le i\le m\), be unital von Neumann subalgebras free over a common von Neumann subalgebra \(\mathcal B\) for the trace preserving expectation \(E\).
Take bounded measurements \(Y_i\) with Grams \(Y_i^*Y_i\in\mathcal A_i\), and stack them vertically to give \(Z\).
Only the Grams matter, so one may take their positive square roots as the measurements.
Write \(K_i=\pi_{\ker Y_i}\), \(\nu=\mathrm t\pi_{\ker Z}\).
Assume the following.

* Use sublattices \(L_i\) of projections in \(\mathcal A_i\) containing \(0,I,K_i\), with the actual meets and joins.
* For each \(i\) a finite group \(H_i\) acts by trace preserving automorphisms of \(\mathcal A_i\) fixing \(\mathcal B\) pointwise and preserving \(L_i\).
  The fixed elements of each \(L_i\) form the same lattice \(L_0\) of projections in \(\mathcal B\).

Apply the algorithm of [C1575](Yin_C_A1575_v1.md#finite-inequality) with these sizes, groups and any positive rational \(\delta\).
Use \(d_i(P)=\mathrm t P\).
Require **only the first list** of tests there, the gaps on the designated inclusions.
For each occurrence of a pair on the second list put its row of projections \([P,Q]\) in a list \(\mathcal D\).
Then
\[
 \boxed{\quad
       \nu=\max_{W\in\mathcal W}
             \left(\sum_i\mathrm t(K_i\wedge W)-(m-1)\mathrm t W\right).
       \quad}                                                     \tag{1}
\]
The same maximum holds even if one allows all projections in \(\mathcal B\).
There is a computable positive integer \(C\), depending only on the indicated algorithm inputs, such that for every \(0\le u\le\infty\),
\[
 \boxed{\quad
     J_u(Z)\le C\left(1+\sum_i J_u(Y_i)+\sum_{A\in\mathcal D}J_u(A)\right).
     \quad}                                                       \tag{2}
\]
For \(u=\infty\) use extended nonnegative values.
The rank statement needs no integrability.

## Argument

### Subordination with several measurements

We may replace each Gram by its spectral truncation \(A_i=\min(Y_i^*Y_i,I)\).
This preserves the kernels and the individual \(J_u\)'s.
It can only increase the left side in (2), since the sum decreases with the same kernel.
Indeed on a fixed support, order of positive operators gives the reverse order of the traces of their lower spectral intervals.
Otherwise the larger operator's lower subspace would meet the smaller one's strictly upper subspace by the projection dimension formula, contradicting the quadratic forms.
Integrate with the thresholds \(e^{-2t}\), \(0<t<u\).

Set \(T=\sum A_i\) and \(\ell=\mathrm t\log\) on bounded positive invertibles.
For \(s>0\) put \(C_s=E((T+sI)^{-1})^{-1}\).
We use
\[
 \begin{split}
    sI\le H'_i\le C_s,\qquad
    &\sum_i H'_i=(m-1)C_s+sI,\qquad
         E((A_i+H'_i)^{-1})=C_s^{-1},\\
    \ell(T+sI)&=\sum_i\ell(A_i+H'_i)-(m-1)\ell(C_s)                \tag{3}
 \end{split}
\]
with \(H'_i\in\mathcal B\).
For a pair this is [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), using [Belinschi, Bercovici and Liu (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) over arbitrary von Neumann bases.
The pair identity applies to any bounded free positive pair, with the finite trace normalized and then scaled back.
The same formulas hold with a bounded positive invertible \(D\in\mathcal B\) replacing \(sI\), by applying them at \(I\) to \(D^{-1/2}A_iD^{-1/2}\).
Transform the shifts and the inverse expectation back by congruence with \(D^{1/2}\).
The \(\ell(D)\) corrections balance by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).

For a longer list group the last \(m-1\) terms as one summand free from the first over the base, by the alternating centered product rule.
In the pair formula replace that summand with its list, using its assigned shift as \(D\).
Its inverse expectation is again \(C_s\), yielding (3) by induction, including the stated bounds on each shift.
For a singleton take \(H'_1=sI\).

Increase the shifts to \(C_s\).
The cost in the sum of logarithms is at most
\(\sum_i\mathrm t(C_s^{-1}(C_s-H'_i))\le n\)
by the trace derivative, inverse order and (3), as in [C1345 v2 (2)](Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs).
Thus
\[
              \ell(T+sI)\ge
              \sum_i\ell(A_i+C_s)-(m-1)\ell(C_s)-n.                \tag{4}
\]

### The loss from one addition

Take \(0\le u<\infty\), \(a=2u\), \(s=e^{-a}\), \(M=m+1\), \(D=C_s/M\), \(s'=s/M\).
Then \(s'I\le D\le I\) since \(0\le T\le mI\).
Let \(\ell_P(D)\) denote the trace logarithm of the compression to \(P\) in its own corner, zero on the zero space.
Use \(v_i(P)=-\ell_P(D)\).
This is invariant and agrees on the common lattice since \(D\in\mathcal B\).
For \(P\le Q\), pivoting the compression on \(P\) gives a Schur complement between \(s'I\) and \(I\) on \(Q-P\).
Its inverse is the corresponding compression of the inverse on \(Q\).
Thus (1) of C1575 holds with parameter \(a'=a+\log M\), by the [triangular logarithm formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

For a second-list pair let \(A:P\oplus Q\to U=P\vee Q\) be addition, with kernel the signed diagonal copy of \(V=P\wedge Q\).
Use the isometric identification \(\xi\mapsto(\xi,-\xi)/\sqrt2\).
Write \(D_P,D_Q,D_U\) for the corresponding compressions of \(D\).
Pivot \(D_P\oplus D_Q\) on the kernel of addition.
The first pivot is \(D_V\), and the Schur complement \(S\) on its orthogonal complement satisfies
\[
           \ell(S)=\ell_P(D)+\ell_Q(D)-\ell_V(D),\qquad S\ge s'I .
\]
Write \(A_0\) for addition on this complement.
Then \(A_0^*D_U A_0\le2S\).
Indeed the \(D\)-norm squared of a sum is at most twice the sum of the two squared \(D\)-norms.
Minimize the latter over kernel translates of the source vector, which by completing the square gives the Schur complement.
Consequently \(3S\ge A_0^*D_U A_0+s'I\).
By monotonicity and polar decomposition, with \(r=\mathrm t U\),
\[
 \begin{split}
 \ell(S)+r\log 3
 &\ge\ell(D_U^{1/2}A_0 A_0^*D_U^{1/2}+s'I_U)\\
 &\ge\ell_U(D)+\ell(A_0 A_0^*+s'I_U)\\
 &\ge\ell_U(D)-2J_{u+(\log M)/2}([P,Q]).
 \end{split}                                                       \tag{5}
\]
The two supports of \(A_0\) are full in their spaces, so the first change of side preserves the whole trace with the floor.
In the next line use \(D_U\le I_U\) and multiplicativity.
The positive singular values in trace for the last line are precisely those of the row of projections, by extending by zero.
There is no closed range assumption.
Since increasing the depth by \(h\) increases \(J\) by at most \(rh\), (5) gives the second test of C1575 with the common error
\[
                 e=n\log(3M)+2\sum_{A\in\mathcal D}J_u(A).
\]

### Recovering the kernel and the positive spectrum

Write \(\beta\) for the maximum in (1).
For every projection \(W\) in the ambient algebra, the meet of the \(K_i\wedge W\) inside \(W\) has trace at least \(\sum_i\mathrm t(K_i\wedge W)-(m-1)\mathrm t W\), by iterating the dimension formula.
This meet lies in the kernel of the stack.
Hence \(0\le\beta\le\nu\le n\), using the zero term.

Pivot \(A_i+C_s\) on \(K_i\).
There the compressed logarithm is at least \(\ell_{K_i}(D)\).
On the complement the Schur complement dominates \(A_i|_{I-K_i}+sI\), since the Schur complement of \(C_s\) alone is at least \(sI\).
Spectral integration gives
\[
                      \ell(A_i+C_s)\ge -v_i(K_i)-2J_u(Y_i).
\]
Using \(\ell(C_s)=-v(I)+n\log M\), (4) and C1575 (3) yield
\[
     \ell(T+sI)\ge
        -a'\beta-ce-2\sum_i J_u(Y_i)-(m-1)n\log M-n.
\]
On the other hand, on the positive spectrum \(x\) of \(T\),
\(x+s\le M\max\{s,\min(1,x)\}\).
The kernel contributes \(-a\nu\), so
\[
             \ell(T+sI)\le-a\nu-2J_u(Z)+n\log M,
\]
where the original stack is allowed by the monotonicity at the start.
Combining gives
\[
       a(\nu-\beta)+2J_u(Z)\le
            ce+2\sum_i J_u(Y_i)+n(M\log M+1).                      \tag{6}
\]
Rounding the right side up with \(\log x\le x\) for \(x\ge1\) gives a computable constant in (2).
For every fixed matrix here \(J_u/u\to0\) as \(u\to\infty\) by dominated convergence off zero.
Thus (6) also gives \(\nu=\beta\), with the preceding meet bound proving the assertion for all base projections.
Monotone convergence gives the estimate at infinite depth.

## Current assessment

[Selected decision](#decision-reviewed-stack-depths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:39 |
| status | open |
| reason | The finite lattice application and the logarithmic comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, exact nullity (1) and uniform estimates (2) at every depth. |
| argument | [Argument](#argument) | Several measurements, the positive floor for addition and the joint bound (6). |
| dependency | [C1575](Yin_C_A1575_v1.md#decision-initial) | Finite lattice tests and inequality (3) with the dimensions of projections. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Positive pair identity over an arbitrary tracial von Neumann base. |
| dependency | [BBL21 U1](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior conditional expectation formula as used in C1287. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Congruence of positive invertibles including (5). |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the pivots in compressed metrics. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) | Shift cost by the trace derivative adapted to a finite stack. |

### Decision reviewed-stack-depths

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:43 |
| status | proved |
| reason | I accept the joint estimate (6). The strictly positive floor permits recovery of the exact nullity even if a test has divergent negative logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, exact nullity (1) and uniform estimates (2) at every depth. |
| argument | [Argument](#argument) | Several measurements, the positive floor for addition and the joint bound (6). |
| dependency | [C1575](Yin_C_A1575_v1.md#decision-reviewed-finite-filtrations) | Finite lattice tests and inequality (3) with the dimensions of projections. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Positive pair identity over an arbitrary tracial von Neumann base. |
| dependency | [BBL21 U1](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior conditional expectation formula as used in C1287. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Congruence of positive invertibles including (5). |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the pivots in compressed metrics. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) | Shift cost by the trace derivative adapted to a finite stack. |
| review | [R1536](../audits/reviews/Yin_R_A1536_v1.md#finding) | Independent inspection of the full statement, proof, finite tests and invoked analytic interfaces. |
