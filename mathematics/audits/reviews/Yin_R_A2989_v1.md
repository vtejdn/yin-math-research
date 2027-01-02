---
author: Yin
---

# Independent review of the partition estimate for cross terms

## Finding

At 2027-01-02T01:27 UTC an isolated agent for Yin independently checked the full statement and argument of [C2996 v1](../../claims/Yin_C_A2996_v1.md#statement), including both tail implications.
The reviewer had no role in proof development and received the fixed mathematics, the Task contract and the specified upstream inputs without prior findings, assessments or development discussion.
The proof establishes (1), (2) and the stated uniform consequences under their respective hypotheses.
I found no mathematical gap.

### The two compressions

For a prefix \(u\) and a letter \(x=a,b\), translating the form inequality by \(ux^{-1}\) places \(uP\) in one factor and a contraction in the other.
On the same unit vector in the initial cut, a word of length \(\ell\le n\) therefore gives the bound \(\exp(2d(1-2^{-\ell})-2^{-\ell}t)\), including the empty word.
This proves (3) without using the subgroup hypotheses or removing the kernel as in the final comparison of C2983.

Within a piece, \(gB_C=D_C\,g(g_{i_C})\), so the right unitary cancels in each diagonal product and the fixed internal images make \(Y\) constant.
For each part of \(\Pi\), the squared norm of the sum of the adjoint block operators applied to a vector is bounded by the number of blocks in that part times the sum of their squared norms on the vector.
Summing gives (4) for any refinement.
The discarded range \(Q-Q'\) has strictly smaller quadratic form than \(e^{-s}/m\) against \(Y\) on each unit vector, even if its spectral values approach the endpoint.
Consequently \(E=\mathbf1_{[0,e^{-s}]}(gP_\Pi)\) is injective there.
The initial support of \(E(Q-Q')\) is \(Q-Q'\) and its final support is at most \(E\), giving \(p'>p/2\) by trace preservation.
This uses no upper spectral cutoff for \(Y\) or \(P_\Pi\).

On \(Q'\), \(R(QYQ)R=Q'\) and \(R^2\le me^s Q'\).
Thus (3) bounds the normalized trace of \(R(gP)R\) by \(p'/4\).
Subtracting the diagonal trace \(p'\) forces (5) among at most \(m(m-1)\) ordered terms.

### Images and probabilities

For one fixed pair, aligning phases gives \(\lvert\tau(V_C^* ZV_{C'})\rvert\ge p'/(2m^2)\).
Trace Cauchy–Schwarz and \(\|V_C\|_2^2\le p'\) give the asserted lower bound on \(\|ZV_{C'}\|_2\).
Writing \(F=\mathbf1_{(\delta,\infty)}(|Z|)\) on the scalar space, the high part has squared norm at most
\[
   \|(I_w\otimes F)V_{C'}\|_2^2 \le (w/k)\tau_G(F),
\]
since \(V_{C'}V_{C'}^*\le I_w\) and the trace divisor remains \(k\).
The low part costs at most \(\delta\sqrt{p'}\), so the high part forces \(\tau_G(F)\ge kp'/(16m^4w)>\kappa p\).
Distinct group elements are orthonormal for the group trace, giving the second moment \(1/v\) and hence finiteness of \(N\).
These steps work for repeated labels and finite orbits as well.

After an internal merge each new ratio factors through the two representatives, so its image is fixed on the child piece.
Each merge decreases the block count by one while leaving at least \(r\) blocks.
At \(r\) blocks every choice is terminal, including at the outset if \(r=m\).
With at most \(m^2N(\kappa p)\) children per node and depth at most \(m-r+1\), earlier terminations respect the same leaf bound.
The \(b_0\) initial choices concern the tuple alone.
Every leaf lies in a single event for a cross-part ratio under the original law, so a union bound gives (1) even for overlapping pieces and arbitrarily dependent choices.

### Tails and scope

For every qualifying \(v\), \(cv^\epsilon\le\log(C/\kappa)+\log(1/p)\).
Including the fallback value 1 in \(N\) yields the stated \(A_1\) bound.
In the strict case of (1) one can take \(A=e\) and \(\alpha=(b_0^{-1/h}/(m^2A_1))^\epsilon\) in (2).
The complementary case includes \(p=0\).
For the exponential rate the choice \(\rho=1/2\) allows the exponent \(\min\{\gamma/2,c_0\epsilon/(2h\log 2)\}\).
The floor in \(n\) only changes constants, and the threshold for (3) holds once \(t^{1-\rho}/2\ge 2d+\log(4m)\).
For the power rate, \(\lambda\epsilon/h>1\) makes the second summand integrable against every positive moment weight near infinity.
The first is bounded by the given \(q\)-moment times \(2^{q+1}t^{-(1-\rho)q}\), which suffices for \(q'<(1-\rho)q\).
The cuts decrease to the kernel trace, hence the limit zero gives injectivity by faithfulness.
Integrating the inclusive cuts at positive levels gives the negative logarithmic moment, with bounded initial contribution since \(p\le1\).
This proves the stated uniform transfer for each \(q'<q\).

The cited local passages supply precisely the inverse step, orbit definition, normalization and singular cut calculation used here.
I checked those interfaces directly and found no missing substantive source input.
The stronger subgroup, stabilizer and averaging hypotheses of the upstream theorems play no role in these calculations.
This review covers neither the other conclusions of those theorems nor completion of A0006 v2, whose unnormalized determinant omits zero and whose general integral matrices need not satisfy the present hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2996 v1 statement](../../claims/Yin_C_A2996_v1.md#statement) | All hypotheses, both inequalities, uniformity and both rates. |
| [Finding](#finding) | [C2996 v1 argument](../../claims/Yin_C_A2996_v1.md#argument) | Whole proof, including arbitrary partitions, counting, constants, injectivity and moment orders. |
| [Finding](#finding) | [C2980 v2 conventions](../../claims/Yin_C_A2980_v2.md#two-tests-on-the-ratios) | Trace divisor, action, ratios and threshold inherited by the orbit definition. |
| [Finding](#finding) | [C2981 v2 orbit definition](../../claims/Yin_C_A2981_v2.md#bound-in-terms-of-the-size-of-a-set-of-images) | Distinct images of one ratio, phases and second moment. |
| [Finding](#finding) | [C2981 v2 normalization](../../claims/Yin_C_A2981_v2.md#normalizing-the-retained-sum-on-a-large-projection) | Inverse square root on the retained projection and diagonal trace. |
| [Finding](#finding) | [C2983 v1 inverse step](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) | Iteration on a fixed unit vector before subgroup restriction. |
| [Finding](#finding) | [C2984 v1 image count](../../claims/Yin_C_A2984_v1.md#counting-without-splitting-finite-orbits) | Correlations, rectangular trace and singular mass for one pair. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
