---
author: Yin
---

# An exact variational formula with a linear trace penalty for any finite free sum

I obtained this formula on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C2425](Yin_C_A2425_v1.md#statement) measures the error made by using the two-summand formula unchanged.
For the sign test with several groups we can instead put a linear trace penalty in each inner problem.
Its maximizer may be singular, even for invertible data.
The crucial point is that near the outer infimum the trace of each such kernel goes to zero.
For an addition map between subspaces of matching total dimension, only compressed logarithms remain in the formula.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful finite normal trace \(\tau\) of mass \(n>0\), and \(E\) the trace preserving expectation onto a unital von Neumann subalgebra \(\mathcal B\).
Use \(>0\) for positive boundedly invertible elements, and \(\ell=\tau\log\) for bounded positive elements, with zero counted at \(-\infty\).
Let \(A_1,\ldots,A_m\) be bounded positive elements free over \(\mathcal B\), \(m\ge2\).
Use \(D,H>0\) in the base and put
\[
  U_D(A)=\sup_H\{\ell(A+H)-\tau(DH)\}.
\]
This is finite.
For \(T=\sum_i A_i\) one has
\[
    \boxed{\quad \ell(T)=\inf_D\left\{(m-1)(n+\ell(D))+\sum_i U_D(A_i)\right\}.\quad}  \tag{1}
\]
If all \(A_i>0\), the unique minimizer is \(D=E(T^{-1})\).
At that point all the inner suprema are attained at strictly positive elements.
For \(aI\le A_i\le bI,\ 0<a\le b\), the infimum can be taken over
\((2mb)^{-1}I\le D\le 2I/a\), where all minimizing sequences converge to the minimizer in \(\|X\|_2=\tau(X^*X)^{1/2}\).

For a projection \(N\) write \(\ell_N(H)\) for the trace of the logarithm of \(NHN\) on \(N\), using the restricted trace, and set
\[
       W_N(C)=\tau(N)+\sup_{H>0,\ H\in\mathcal B}
                   \{\ell_N(H)-\tau(C^{-1}H)\},\qquad C>0\text{ in }\mathcal B.
\]
Let \(P_i\) be projections free over the base with \(\sum_i\tau(P_i)=n\), and put \(N_i=I-P_i\).
Then
\[
  \boxed{\quad \ell\left(\sum_i P_i\right)
     =\inf_C\left\{\sum_i W_{N_i}(C)-(m-1)\ell(C)\right\}.\quad}          \tag{2}
\]
The left side is twice the singular logarithm of the addition map from the direct sum of the \(P_i\) to the ambient space, now counting zero on its domain.
The identity includes the value \(-\infty\).

If an involutive conjugate-linear star automorphism preserves the base, commutes with the expectation, conjugates the trace and fixes the summands, one may restrict both the outer and inner variables in these formulas to invariant elements.

## Argument

We use [bounded multiplicativity and the trace derivative](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
At fixed \(D>0\), \(U_D(A)\) is bounded below using \(H=I\) and above by replacing \(A\) by \(\|A\|I\) and \(D\) by a positive lower bound times \(I\) in the objective.
For any \(\delta>0\),
\[
          0\le U_D(A+\delta I)-U_D(A)\le\delta\tau(D),
\]
by using \(H+\delta I\) in the unshifted problem.
Thus (1) for strictly positive data suffices, since the infimum as \(\delta\downarrow0\) commutes with the infimum over \(D\), and \(\ell(T+m\delta I)\) decreases to \(\ell(T)\).

### The maximizer with a possible kernel

Assume \(aI\le A\le bI\).
Allow \(H\ge0\), without changing the supremum by continuity.
There is a unique maximum \(H=H_A(D)\).
In fact one can clip \(H\) from above at \(\|D^{-1}\|I\).
Along the segment from \(H\) to its clipping, on the varying spectral part the compression of \(E((A+H)^{-1})\), evaluated at the current \(H\), is at most that of \((aI+H)^{-1}\) and therefore at most that of \(D\).
The trace derivative gives the claim.
The clipped interval is weak star compact and the objective is upper semicontinuous as the infimum of its continuous affine tangents.
It is strictly concave.
For directions \(K=K^*\), the second derivative of the logarithmic term is
\[
       -\|(A+H)^{-1/2}K(A+H)^{-1/2}\|_2^2
               \le -(b+\|H\|)^{-2}\|K\|_2^2 .
\]
This also shows that \(H_A(D)\) is Lipschitz in the trace norm of order two on each fixed positive order interval for \(D\).
Indeed test the gradient at each maximizer toward the other one.
Adding the resulting inequalities and integrating the second derivative bound on the segment bounds a fixed positive multiple of the squared distance between maximizers by
\(\|D-D'\|_2\|H_A(D)-H_A(D')\|_2\).
Consequently the trace gradient of \(U_D(A)\) in \(D\) is \(-H_A(D)\), by using each optimizer in the other problem.

Write
\[
   Q_A(H)=E((A+H)^{-1})^{-1}-H,\qquad
   B=D^{1/2} H D^{1/2},\qquad J=D^{1/2} Q_A(H)D^{1/2}.
\]
Here \(aI\le Q_A(H)\le bI\) by comparison.
The maximizing condition is
\[
      E((A+H)^{-1})\le D,\qquad
      (D-E((A+H)^{-1}))H=0.
\]
For the first inequality vary in positive directions.
Varying toward zero then gives trace zero for the product of the positive slack with \(H\), hence the product vanishes.
Conversely concavity suffices.
After congruence, \(B+J\ge I\) and \((I-(B+J)^{-1})B=0\).
Thus \(J\) and \(B\) commute, with \(J=I-B\) on the support of \(B\).
It follows that
\[
      B=(I-J)_+,\qquad I-bD\le B\le (I+aD)^{-1}.                     \tag{3}
\]
For the upper bound use \((1-x)_+\le(1+x)^{-1}\) and inverse order.

### The outer infimum

Let \(\Phi(D)\) denote the expression in braces in (1).
Write \(H_i=H_{A_i}(D)\) and use subscripts on \(B,J\) as in (3).
The gradient satisfies
\[
             D^{1/2}\nabla\Phi(D)D^{1/2}
                        =(m-1)I-\sum_i B_i .                          \tag{4}
\]
By (3) the compression of the right side is strictly negative on the spectral part of \(D\) at most \(1/(2mb)\) and strictly positive on the part at least \(2/a\).
For the latter use \(m-1-m/3>0\).
Integrating along the segment to the spectral clipping of \(D\) shows that the clipping does not increase \(\Phi\), with strict improvement whenever there is a change.
In particular the infimum is finite by boundedness on this interval.

Take any minimizing sequence in the interval.
Its gradients tend to zero in \(\|\cdot\|_2\).
Indeed the gradients are uniformly bounded in operator norm there and Lipschitz in \(\|\cdot\|_2\) on a slightly larger fixed positive interval, by the inner estimate and the inverse difference formula.
A short step in the negative gradient direction stays in that larger interval and decreases \(\Phi\) by at least a fixed positive multiple of the squared gradient norm, by integration.
The step is allowed since the infimum on the larger interval is the same.

By (3), \(I-B_i\ge\eta I\) for some fixed \(\eta>0\) throughout the clipped interval.
By (4),
\[
               B_i=\sum_{j\ne i}(I-B_j)+o_2(1)
\]
where the error tends to zero in \(\|\cdot\|_2\).
Compressing to \(\ker B_i\) shows its trace tends to zero.
Now \(B_i+J_i-I\) is uniformly bounded and supported on this kernel.
Consequently
\[
         H_i+Q_{A_i}(H_i)=D^{-1}+o_2(1),\qquad
         H_i=\sum_{j\ne i}Q_{A_j}(H_j)+o_2(1).                         \tag{5}
\]
The second equality also uses \(\sum_i H_i=(m-1)D^{-1}+o_2(1)\).

### Identification by the fixed point

The map with \(i\)-th component \(\sum_{j\ne i}Q_{A_j}(H_j)\) takes positive semidefinite inputs into the product of \([(m-1)a I,(m-1)b I]\).
On this product it is a strict contraction in the maximum of the order distances of [C1816](Yin_C_A1816_v1.md#fixed-points-on-order-intervals).
Indeed comparison in both directions up to a factor \(\lambda\ge1\) on the inputs gives the factor \(1+(1-a/b)(\lambda-1)\) on each output there, since this works for each \(Q_{A_j}\) and is preserved by adding.
The logarithmic ratio is bounded strictly below one on the bounded range of factors, using its limit at one.
For a singleton interval convergence is immediate.
The iterations thus converge uniformly in norm to the unique fixed point.

The map is Lipschitz in the maximum of the trace norms of order two on any bounded positive semidefinite input interval by inverse differences and contractivity of \(E\).
Thus the second residual in (5) gives convergence to the fixed point in that norm.
For every fixed number of steps the iterates differ from the starting sequence by \(o_2(1)\), and the convergence to the fixed point after the first step is uniform in the starting values.

By [C2425 (2), (3)](Yin_C_A2425_v1.md#argument) this fixed point is the tuple of subordination operators, with
\[
           \widehat H_i+Q_{A_i}(\widehat H_i)=E(T^{-1})^{-1}=:C_0,\qquad
           \ell(T)=\sum_i\ell(A_i+\widehat H_i)-(m-1)\ell(C_0),
\]
where \(\widehat H_i\) denotes its \(i\)-th component.
The first equality in (5) gives convergence of \(D\) to \(C_0^{-1}\) in \(\|\cdot\|_2\).
All terms of \(\Phi\) are continuous in that norm on the interval by the gradient bounds.
At \(C_0^{-1}\) the \(\widehat H_i\) are strictly positive maximizers by the stationary equation, and \(\sum_i\widehat H_i=(m-1)C_0\).
The value is therefore \(\ell(T)\).
This proves (1), including uniqueness by strict clipping and convergence of every minimizing sequence in the interval.
For invariant data the minimizing point and the inner maximizers for invariant \(D\) are invariant by uniqueness.
Approximating a singular maximizer by adding a scalar, and then taking decreasing shifts in the data, gives the indicated restrictions in (1).

### Complementary compressions

For \(N=I-P\), \(W_N(C)\) is finite by the identity trial and the scalar bound \(\log x\le u x-1-\log u\), with \(0<uI\le C^{-1}\).
Pivoting on \(N\) gives for \(t>0\)
\[
 \tau(N)\log t+\ell_N(H)
       \le \ell(P+tH)
       \le \tau(N)\log t+\ell_N(H)+t\tau(H).                           \tag{6}
\]
Indeed the other block after elimination is the identity on \(P\) plus \(t\) times the Schur complement of \(H\), between zero and \(PHP\) for the latter complement.
Block logarithms add by bounded multiplicativity, since the elementary triangular operations have zero logarithm by the trace derivative from the identity.

In (1) at \(D=C^{-1}\), using the lower bound in (6) at \(t=1\) proves that the left side in (2) dominates the right side, since \(\sum_i\tau(N_i)=(m-1)n\).
For the reverse, fix \(C\), use \(D=t^{-1} C^{-1}\) in (1) and write each inner trial as \(tH\).
Apply the upper bound in (6).
The logarithms of \(t\) cancel, and the penalty on \(H\) is at least \((1-t\|C\|)\tau(C^{-1}H)\) after the error.
For \(t\|C\|<1\), absorbing this factor into the variable \(H\) costs just \(-\tau(N_i)\log(1-t\|C\|)\) in the \(i\)-th supremum.
Letting \(t\downarrow0\) gives the upper estimate at each \(C\), hence (2).
The argument also works with invariant trials throughout.
Finally the output Gram of the addition map is \(\sum_i P_i\).
The two Gram operators have identical nonzero laws by polar decomposition and equal zero masses by dimension balance.

## Current assessment

[Selected decision](#decision-reviewed-linear-penalty)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:46 |
| status | open |
| reason | Independent verification is pending for the singular optimizers, the outer infimum and the compressed formula. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formulas for the sum and complementary compressions with invariant variants and the minimizer claims. |
| argument | [Argument](#argument) | Inner problem, clipping, convergence, subordination and the balanced limit. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Contraction estimate for each base transform and iteration on order intervals. |
| dependency | [C2425](Yin_C_A2425_v1.md#decision-reviewed-many-summands) | The subordination tuple and trace identity (2), (3) for strictly positive data. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace derivatives and bounded multiplicativity in finite tracial algebras and corners. |

### Decision reviewed-linear-penalty

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:50 |
| status | proved |
| reason | I accept the exact variational identity and the complementary compression formula with the stated invariant variants. Strict positivity of all summands is used for the minimizer and convergence assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formulas for the sum and complementary compressions with invariant variants and the minimizer claims. |
| argument | [Argument](#argument) | Inner problem, clipping, convergence, subordination and the balanced limit. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Contraction estimate for each base transform and iteration on order intervals. |
| dependency | [C2425](Yin_C_A2425_v1.md#decision-reviewed-many-summands) | The subordination tuple and trace identity (2), (3) for strictly positive data. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace derivatives and bounded multiplicativity in finite tracial algebras and corners. |
| review | [R2399](../audits/reviews/Yin_R_A2399_v1.md#finding) | Independent verification of both identities, the singular maximizers and the outer convergence argument at all five declared targets. |
