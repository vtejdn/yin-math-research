---
author: Yin
---

# Logarithmic losses of positive maps and their dominated forms

## Finding

At 2026-12-23T00:10 UTC an independent Codex agent for Yin reviewed the complete statement and argument of [C1332 v1 as registered at 2026-12-23T00:08 UTC](../../claims/Yin_C_A1332_v1.md#decision-initial).
The reviewer took no part in proof development and received the claim, its necessary inputs, the applicable rules and the assignment in isolation, without proposer discussion, defenses or prior findings on this claim.
The mathematical conclusion is affirmative for (1)–(6), including the use of (7) for possibly unbounded coefficients.

**Costs and rectangles.**
The trace differentiation in [C1192 before (4)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) uses common upper and strictly positive lower bounds on each path.
These hold on each segment here and on the congruence path even when the congruence factor has spectrum below one.
Cyclicity gives the stated derivative and nonpositive second derivative.
Trace normalization leaves the identities unchanged.
Subunitality keeps each intermediate input in the positive unit interval, where the endpoint values of \(h_R\) are \(-R\) and \(\tfrac12\log(1+z)\) for \(z=e^{-2R}\).
The zero test, monotonicity and insertion of the intermediate value give the bounds, order comparison and subadditivity.

For the upper bound in (2), \(P+zI\) is admissible even when \(S(P+zI)\) has logarithmic trace \(-\infty\).
For the reverse bound the common scalar cancels since both traces are states.
The lower limit dominates each fixed invertible input's difference by spectral integration, including divergence without a kernel.
Taking the supremum afterwards avoids an interchange of limits.
The determinant ratio is the exponential of minus twice this half-difference, counting a kernel as zero determinant.

The \(nm\) commutations give output at most \(zI\), hence loss at least \(R+\tfrac12\log((1+z)/2)\).
The ceiling choices preserve \(dnm\ge R\) and contribute at most \(a+b\) beyond \(2\sqrt{Rab/d}\).
Both this error and \(ab-c_R(S)c_R(T)=a+b-1\) are \(o(R)\).
Thus (3) has constant \(d/4\), and a bounded subsequence of either cost would contradict it.

**Dominated forms.**
For fixed \(R,P\), the choice \(b=(S(P)+zI)^{-1/2}\) is bounded.
The linear term in the tangent bound equals
\[
  \|Q^{1/2}A_nV^{-1/2}\|_2^2-\tau(V^{-1}D).
\]
Its limit is nonpositive by \(L^2\) convergence and (4).
This requires no domination assumption on the truncations.
The left Gram operators of \(Q^{1/2}A_n\) and \(Q^{1/2}C\) are ordered because \(A_nA_n^*\ge CC^*\) by polar truncation.
For each of these two operators \(X\), the laws of \(X^*X\) and \(XX^*\) agree by polar decomposition, including at zero since the support projections have equal trace.
Consequently a fixed lower bound using \(C\) survives without taking logarithms of an unbounded limit.

In [C1058 (3)](../../claims/Yin_C_A1058_v1.md#argument) the pointwise substitutions are \(A=C^*, B=Q^{1/2}, \epsilon^2=z\).
The difference in (7) reverses the order of subtraction in C1058, and the trace derivative just checked suffices for the congruence.
No full rank or polynomial hypothesis enters this identity.
The subtracted Gram operator in (7) lies between zero and \(I/(1+z)\) and increases with \(Q\) by inverse order.
The minus sign therefore makes the loss greatest at \(I\).
For every \(s\ge0\), \(\min(s,1)^2+z\ge\max(\min(s,1)^2,z)\), giving (5) with kernel cost \(R\).
Scaling the form by \(\lambda>0\) replaces \(A\) by \(\sqrt\lambda A\) and changes the clipped logarithm by at most \(\tfrac12|\log\lambda|\).

Injectivity gives \(L_R/R\to0\) separately for each chosen coefficient by bounded convergence.
Writing \(\delta=\tfrac12\log(1+z)\), the excess of \((L_R(A)+\delta)(L_R(B)+\delta)\) over the product in (6) is at most \(2R\delta+\delta^2=o(R)\).
This verifies the quantifier over every pair, with no common ambient realization required.

**Sources and scope.**
The recorded [AP18 inspection of Theorem 9.1.2 and Remark 9.1.3, pp. 139–140](../literature/AP18/readme.md#expectation-as-orthogonal-projection) suffices for the bounded case.
The image of \(j\) is a unital von Neumann subalgebra, so projection preserves pairing with \(j(bb^*)\).
Testing the negative spectral projection detects any failure of the asserted order by faithfulness.
I accepted that source within its recorded limits without reauditing the original proof and found no outstanding source issue for these uses.
The [C1328 rectangle bound](../../claims/Yin_C_A1328_v1.md#statement) is a comparison under its stated unit and scalar hypotheses.
This review makes no conclusion about completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), which uses summed traces and omits zeros.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1332_v1.md#statement) | All of (1)–(6), trace and determinant conventions, scaling and every pair of injective choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1332_v1.md#argument) | Whole proof including (7), ceilings, limiting steps, unbounded truncation and the bounded expectation interpretation. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Trace differentiation and congruence before (4). |
| [Finding](#finding) | [C1058](../../claims/Yin_C_A1058_v1.md#argument) | Pointwise regularized Gram identity (3). |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Applicability of the recorded projection and trace pairing for bounded inputs. |
