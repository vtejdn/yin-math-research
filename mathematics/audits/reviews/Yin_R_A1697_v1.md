---
author: Yin
---

# Independent review of the matrix inequalities for maximum deficiency

## Finding

At 2026-12-24T18:32 UTC I found the full [statement](../../claims/Yin_C_A1737_v1.md#statement) proved by the submitted [argument](../../claims/Yin_C_A1737_v1.md#argument).
I was an isolated reviewing agent outside proof development.
I examined the fixed version through the [initial decision](../../claims/Yin_C_A1737_v1.md#decision-initial) and the cited scalar condition, without proposer discussion, defenses or prior findings on the submission.
This finding covers the finite-dimensional result and its exact feasibility interpretation.
It gives no complexity estimate or Task completion judgment.

**Kernel and dimension bound.**
Positivity makes \(K\) the common kernel of the \(Q_i^{1/2}A_i\).
The one-variable tests then kill every cross term \(Q_i^{1/2}A_b K\), so the quotient forms are the original forms on \(K^\perp\), with strictly positive sum there.
Restriction to \(W\) and compression to \(R(W)\) preserve the tested quadratic forms, including the form of \(S\).
The input congruence by \(S^{-1/2}\) thus applies at every nonzero restriction where the sum is positive definite.

With \(S=I\), the regularized row with entries \(Q_i^{1/2}A_b B_b^{-1/2}\) for \(b\ne i\) is contractive.
The norm of \((uI+M_i)^{1/2}Q_i^{1/2}\) equals that of its adjoint, giving the inverse bound even for singular \(Q_i\).
I checked (3) by cyclicity and \((I+VV^*)V=V(I+V^*V)\).
The sum on its first line is \(\dim F-u\operatorname{Tr}T^{-1}\).
Replacing \(Z_i\) by its lower bound increases the inverse in the subtracted term.
For fixed \(t>0\) the resulting inverse tends to \((1+t)^{-1}I\) as \(u\downarrow0\).
The trace lower bound is then \(\dim E/(1+t)\), which gives the dimension test as \(t\downarrow0\).
In the quotient this bounds \(\dim W-\dim(W\cap K)\) by \(\dim R(W)-\dim(R(W)\cap R(K))\).
Since \(R(W\cap K)\subseteq R(W)\cap R(K)\), the direction of (2) follows.
In the strict square case an effective kernel is proper and (2) forces it to be zero.

**Existence.**
For fixed \(t>0\), the two inversions in (4) reverse order twice since \(H_b=\sum_{j\ne b}D_j\).
The increasing iterates from zero converge in norm because their traces are bounded and each positive difference has norm at most its trace.
Continuity gives a fixed point.
At this point the sum in (3) equals \(\operatorname{Tr}((tI+S)^{-1}S)\) by cyclicity and \(\sum_i B_i=d(tI+S)-S\), proving (5) without any commutation assumption.
If \(\|S\|/t\le L\) along a sequence tending to zero, then \(B_i\le tI+S\le(1+L)tI\).
Thus (5) has right side at most \(n-n/(1+L)\), whereas \(G=\sum_b A_b A_b^*>0\) on \(R(E)\) makes its left side tend to \(m\ge n>0\).
This proves the required divergence even at \(m=n\).
The single-variable trace estimate gives
\[
   \lambda_{\min}(G)\|Q_i\|\le\operatorname{Tr}(Q_iG)\le dn(t+\|S\|).
\]
Consequently the weights \(Q_i/\|S\|\) converge along a common subsequence to weights \(\widehat Q_i\) with \(\|\sum_i A_i^*\widehat Q_i A_i\|=1\).
The error coefficient \(t/\|S\|\) vanishes in every test.
Positive homogeneity permits trace normalization.

**Leastness and boundary cases.**
Each effective step lowers dimension and preserves maximality after intersection by (2).
If a proper \(U\) in the terminal \(E_0\) were a maximizer, the joint quotient output minus input dimension would be \(\Delta(U)-\Delta(E_0)\ge0\).
Extending the quotient weights by zero pulls back every quadratic form along \(E_0\to E_0/U\), preserving effectiveness by surjectivity.
This contradicts termination and forces every original maximizer to contain \(E_0\).
In the absence of shrinkage, zero is already a maximizer.
The increasing input and image flags then give upper triangular blocks, with each diagonal map induced on the corresponding quotient.
Compressing the weights to the joint image of that quotient tuple preserves its positive definite sum.
For \(d=1\) the tests are empty and the least maximizer is \(\ker A_1\).
Zero input or zero joint output gives immediate termination.
The step bound uses the stated effectiveness condition \(S\ne0\).
Weights supported on \(R(E)^\perp\) can be nonzero with \(S=0\) and do not qualify.

**Sources.**
The [scalar inequality (4)](../../claims/Yin_C_A1735_v1.md#weights-for-one-step) supplies motivation only.
For the normalized scalars there, \(Q_i=q_i/w_i\) gives \(D_i=q_i\) and \(H_i=1-q_i\).
Even the scalar bound \(Q_i\le2\) follows from \(Q_iw_i\le1\) and \(Q_i(1-w_i)\le1\), the latter by testing \(z_b=\overline{a_b}\) when \(w_i<1\).
I found no unverified external input or missing substantive attribution in the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1737_v1.md#statement) | All three assertions for finite complex tuples, effectiveness, strict square case, leastness and triangular form. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1737_v1.md#argument) | Whole proof including both regularizations, fixed point, normalized limit, restrictions, quotients, pullback and termination. |
| [Finding](#finding) | [Scalar antecedent](../../claims/Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar weights in (4) only, as motivation for (1). |
