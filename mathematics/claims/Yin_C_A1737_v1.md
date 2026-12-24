---
author: Yin
---

# Finding the least subspace of maximum deficiency by linear matrix inequalities

In the scalar path bound each color has a weight for testing an equation and another weight for a variable reached through that color.
For matrices the same condition on the weights becomes a system of linear matrix inequalities.
One need not assume a solution is positive definite.
Taking a common kernel and repeating recovers the least subspace of maximum deficiency.
It is independent of every choice of nonzero solution.

I derived this test on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), starting with [C1735 (4)](Yin_C_A1735_v1.md#weights-for-one-step).
Both implications below are finite-dimensional.

## Statement

Take linear maps \(A_1,\ldots,A_d:E\to F\) of finite-dimensional complex Hilbert spaces, \(d\ge1\).
Write
\[
           R(W)=\sum_i A_i W,\qquad
           \Delta(W)=\dim W-\dim R(W) \qquad(W\subseteq E)
\]
for subspaces.
Use positive semidefinite matrices \(Q_i\) on \(F\) and set
\[
           D_i=A_i^*Q_i A_i,\qquad S=\sum_i D_i,\qquad H_b=S-D_b.
\]
Use the following linear matrix inequalities, one for each \(i\), written as quadratic form tests for arbitrary \(x_b\in E\).
\[
      \left\|Q_i^{1/2}\sum_{b\ne i}A_bx_b\right\|^2
                         \le\sum_{b\ne i}\langle H_bx_b,x_b\rangle .            \tag{1}
\]
Call a solution effective if \(S\ne0\).
Equivalently one can impose \(\operatorname{Tr} S=1\) for feasibility.

1. For any solution, putting \(K=\ker S\) gives
   \[
                         \Delta(W)\le\Delta(W\cap K)
                                        \qquad(W\subseteq E).                  \tag{2}
   \]
   In particular the quotient tuple \(E/K\to F/R(K)\) does not shrink any subspace, meaning its joint image has dimension at least that of the subspace.
   It has a solution of (1) with positive definite sum when its input is nonzero.
2. Whenever \(\dim R(E)\ge\dim E>0\), there is an effective solution.
   For a square tuple for which \(\Delta(E)=0\) and \(\Delta(W)<0\) on every nonzero proper \(W\), every effective solution has \(S>0\).
3. Start with the given tuple and take any effective solution whenever possible.
   Replace the input by \(K\), the output by \(R(K)\), and the maps by their restrictions.
   Stop when there is no effective solution.
   In at most \(\dim E\) steps this gives the **least** subspace attaining \(\max_W\Delta(W)\), under inclusion.
   In particular, if no subspace is shrunk, it terminates at zero.
   In that case the input and the joint output admit orthogonal decompositions giving a block triangular tuple.
   On each diagonal block there is a solution with positive definite \(S\).

These are exact feasibility statements.
We do not require positive definite \(Q_i\), strict inequalities in (1), or any bounds on the numerical precision for a feasibility algorithm.

## Argument

### What one solution forces

If \(x\in K\), then \(Q_i^{1/2} A_i x=0\) for every \(i\).
Taking a single \(x_b=x\) in (1) shows also that \(Q_i^{1/2} A_b x=0\) for \(b\ne i\).
Thus all \(Q_i\) kill \(R(K)\).
Identify both quotients with the orthogonal complements.
Compress the \(Q_i\) to \(R(K)^\perp\) and project the maps there on input \(K^\perp\).
This gives a solution, with sum positive definite on \(K^\perp\).

Here is the dimension bound for any tuple with \(S>0\).
It suffices to prove \(\dim E\le\dim F\), since we can restrict to an arbitrary input subspace \(W\) and compress the weights to its joint image \(R(W)\).
All terms of (1) on this restriction are unchanged, and the sum stays positive definite.
Change coordinates in the input by \(S^{-1/2}\), so now \(S=I\).
For \(t>0\) put \(B_b=H_b+tI\) and
\[
             M_i=\sum_{b\ne i} A_b B_b^{-1} A_b^*,\qquad
             T=u I+\sum_b A_b B_b^{-1}A_b^*,\qquad u>0 .
\]
Inequality (1) gives \(Q_i^{1/2}M_iQ_i^{1/2}\le I\), by applying the row operator to the variables \(B_b^{1/2}x_b\).
Consequently for \(C=\max_i\|Q_i\|\),
\[
                (uI+M_i)^{-1}\ge (1+uC)^{-1}Q_i .
\]
Indeed \(Q_i^{1/2}(uI+M_i)Q_i^{1/2}\le(1+uC)I\) implies the same bound after exchanging the two square roots in the norm.

Put \(Z_i=A_i^*(uI+M_i)^{-1}A_i\).
The inverse identity for a sum gives
\[
 \begin{split}
 \dim F&\ge\sum_i\operatorname{Tr}(T^{-1} A_i B_i^{-1} A_i^*)\\
       &=\sum_i\operatorname{Tr}\big(I-B_i^{1/2}(B_i+Z_i)^{-1}B_i^{1/2}\big).
 \end{split}                                                                   \tag{3}
\]
For the identity conjugate \(T\) by \((uI+M_i)^{-1/2}\) and use
\(V^*(I+VV^*)^{-1}V=I-(I+V^*V)^{-1}\) with \(V=(uI+M_i)^{-1/2}A_i B_i^{-1/2}\).
Decrease \(Z_i\) on the last line to \(D_i/(1+uC)\), decreasing the lower bound.
Let \(u\downarrow0\).
As \(B_i=(1+t)I-D_i\), we obtain
\[
                \dim F\ge(1+t)^{-1}\sum_i\operatorname{Tr}D_i
                          =(1+t)^{-1}\dim E.
\]
Let \(t\downarrow0\).

Thus no subspace of the quotient input is shrunk.
Apply this conclusion to the image of \(W\) in \(E/K\).
Its joint image has dimension \(\dim R(W)-\dim(R(W)\cap R(K))\), at most \(\dim R(W)-\dim R(W\cap K)\).
This proves (2).

### Producing a nonzero solution

Assume \(m=\dim R(E)\ge n=\dim E>0\) and first take \(F=R(E)\).
Extend the resulting \(Q_i\) by zero if necessary.
For \(t>0\) retain the definitions of \(D_i,S,H_i,B_i,M_i,T\) above, now without imposing \(S=I\) and with \(u=1\).
Solve
\[
                            Q_i=(I+M_i)^{-1}.                                 \tag{4}
\]
Indeed the map on tuples \(0\le Q_i\le I\) given by the right side is continuous and order preserving.
An increase of the tuple increases each \(B_b\), decreases \(M_i\), and increases the new tuple.
Iteration from zero therefore converges in finite dimensions to a fixed point.
Use this fixed point at \(t\), with all quantities depending on \(t\).

The trace identity in (3) now has \(Z_i=D_i\) and \(B_i+Z_i=tI+S\).
It gives
\[
                   m-\operatorname{Tr}T^{-1}
                    = n-t\operatorname{Tr}(tI+S)^{-1}.                       \tag{5}
\]
We have \(\|S\|/t\longrightarrow\infty\) as \(t\downarrow0\).
Otherwise along a sequence all \(B_b\le C' t I\) for a fixed \(C'\).
Then \(T\ge (C't)^{-1}\sum A_b A_b^*\), with the sum positive definite on \(F\) since the images span it.
The left side of (5) tends to \(m\), while the right side is at most \(n-n/C'\), impossible.

Equation (4) gives the inequality (1) with \(H_b\) on the right replaced by \(B_b\), since \(Q_i^{1/2}M_iQ_i^{1/2}\le I\).
Take \(x_b\) alone for \(b\ne i\).
This gives \(A_b^*Q_i A_b\le B_b\), and \(A_i^*Q_i A_i\le S\) by definition.
Thus
\[
          \operatorname{Tr}\left(Q_i\sum_b A_b A_b^*\right)
                          \le dn(t+\|S\|).
\]
Divide all weights by \(\|S\|\), positive for sufficiently small \(t\).
They stay bounded by the positive definiteness of the sum in the trace and the limit just proved.
Pass to a convergent subsequence.
The extra terms \(tI/\|S\|\) vanish, giving (1) and a sum of norm one.
This proves existence.
In the stated strict square case (2) with \(W=E\) gives \(\Delta(K)\ge0\), forcing \(K=0\) at any effective solution.

### Iteration

The input dimension decreases at every effective step.
The function \(\Delta\) on the new subspaces agrees with the original function, and intersecting any original subspace with the successive kernels never decreases its value by (2).
Thus at termination the maximum is still attained inside the final input \(E_0\).
Suppose it were attained there by \(U\subsetneq E_0\).
The tuple
\[
                      E_0/U\ \longrightarrow\ R(E_0)/R(U)
\]
has joint output dimension at least its input dimension since \(\Delta(U)\ge\Delta(E_0)\).
The preceding argument gives an effective solution on this quotient.
Pull it back by extending each output weight by zero on \(R(U)\).
The tests (1) depend only on the projected variables and still hold with nonzero sum.
This contradicts termination.
Therefore \(E_0\) is the unique maximizer inside itself.
Intersecting any original maximizer with \(E_0\) gives such a maximizer, proving leastness.

When no subspace is shrunk the least maximizer is zero.
Order the successive kernels from zero to \(E\) and their joint images from zero to \(R(E)\).
Use the orthogonal increments of these two flags.
They give upper triangular blocks since each input subspace maps into the corresponding output.
The diagonal maps are exactly the successive quotient maps of part 1, with the output restricted to the joint image.
Compressing the weights there preserves the positive definite sum.

## Current assessment

[Selected decision](#decision-reviewed-deficiency-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:30 |
| status | open |
| reason | The finite-dimensional equivalence and construction of weights await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear matrix inequalities detecting the least maximizer of the dimension deficiency, the strict square criterion and triangular form. |
| argument | [Argument](#argument) | Trace identity for a regularized sum, existence by monotone iteration, quotient weights and termination independent of choices. |
| support | [C1735 (4)](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar antecedent of the matrix condition, used for motivation only. |

### Decision reviewed-deficiency-test

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:33 |
| status | proved |
| reason | I accept the proof. The two regularizations give the correct opposite trace comparisons. The quotient argument preserves all maximizing subspaces after intersection, and the last input is necessarily their least member. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear matrix inequalities detecting the least maximizer of the dimension deficiency, the strict square criterion and triangular form. |
| argument | [Argument](#argument) | Trace identity for a regularized sum, existence by monotone iteration, quotient weights and termination independent of choices. |
| support | [C1735 (4)](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar antecedent of the matrix condition, used for motivation only. |
| review | [R1697](../audits/reviews/Yin_R_A1697_v1.md#finding) | Independent inspection of both directions of the weight test, the arbitrary choices in the iteration and the triangular decomposition. |
