---
author: Yin
---

# Independent review of logarithmic comparison under vertex removal

## Finding

At 2026-12-31T23:34 UTC I found the full statement and argument of [C2846 v1](../../claims/Yin_C_A2846_v1.md#statement) valid on the inputs below.
I reviewed the fixed mathematics as an isolated agent with no role in developing the proof.
I received the claim, the specified mathematical inputs and the Task contract without development discussions, defenses or prior findings.
I took bounded determinant multiplicativity for invertibles in a finite tracial von Neumann algebra as given.
I checked the cited local interfaces, including the transfer argument in C1905, without auditing external sources or the full proofs of C1808 and C2845.

### Regularization and the loss

For one orbit with \(N>0\) occurrences write \(\delta\) for its allotted accuracy.
Eliminating \(I\) in \(M_0\) leaves \(sI+P^*P\), so the inverse costs at most \(1/s\) times the norm bounds for the two shears.
All chain pivots form a unit triangular block whose strictly triangular part has a fixed nilpotence order and bounded norm.
The same bounds work at both evaluations, even if terms cancel after removal.
Each shear has zero full logarithm by conjugacy to its inverse.
Thus elimination gives \(2J_s\) for \(M\), and polar decomposition gives \(4J_s\) for \(T\) with the summed trace.
The chains separate the letters from shifts, and the two adjunctions give \(4N\) occurrences.

At either endpoint the error for \(\epsilon=s\) is
\[
 e=\tfrac12\mathrm t\log(I+s^2|T|^{-2})
 \in[0,\tfrac12\mathrm t(I)\log(1+B_0^2)].
\]
In recovering \(4(J_s(P)-J_s(P_0))\) from the regularized difference one subtracts \(e_1\) and adds \(e_0\).
Only one upper error bound is needed, and no inverse estimate for an intermediate compression is required.

### Transfer through the link

In the stabilizer representation of C1905 each occurrence can change only at the coset taking the distinguished vertex to its site.
The paired entries therefore use at most \(4N\) scalar indices altogether.
The graph presentation gives the amalgamation of the off-site group and the product of the link with the distinguished group over the link.
Moving the stabilizer shifts to the right preserves centered graph terms on each side, so reduced alternating products have zero link expectation.
This proves the required freeness also with the other coefficient factors and with matrix amplification.
The distinguished group commutes with the link and is fixed pointwise by the stabilizer, giving the independent tensor coordinate.

In C1808 (1) the common summand has the same base-valued law on both sides.
The compressed resolvent identity gives \(\operatorname{Im}h_Y\ge0\), hence \(\operatorname{Im}Z\ge sI\) throughout the average.
Taking real parts gives full logarithms by the positive congruence in C1808 and multiplicativity.
The common complementary pivot cancels, and the Schur test vector has norm at least that of its first component, preserving the bound \(sI\).
For a corner of size \(m>0\), the label sublist is one of finitely many and the coefficient norm sum is at most \(4N\).
C2845 (4) with \(h=s\) and accuracy \(\delta/N\) costs at most
\[
 m(C_1+(\delta/N)\log(1/s))\le 4NC_1+4\delta\log(1/s)
\]
without any bound on the Schur argument.
An empty corner costs zero.

For a polynomial the paths contributing to the derivative visit the changed corner and lie in a finite neighborhood determined by the degree.
This justifies C1905 (5) with no boundary error.
At fixed \(s\) the trace norm of the change is at most \(8NB\) for a common compression norm bound \(B\).
Integration along the segment gives the same factor times the uniform derivative approximation error, independently of the neighborhood size.
Integration in the Bernoulli parameter and endpoint approximation therefore preserve the lower bound.
Dividing by four and summing the allotted accuracies proves (1), with unused orbits contributing nothing.

### Ranks, iteration and images

Division by \(\tfrac12\log s<0\) gives the nullity inequality with excess \(2\eta\) by dominated convergence on bounded spectra.
Letting \(\eta\) decrease to zero gives the stated direction for ranks.
Truncation tails have the same vanishing ranks in both copies of the coefficient algebra, and telescoping bounds each product error by their sum.

For iteration, removing all vertices with trivial action on the coefficients leaves the original list projected to \(K\), still satisfying the norm-sum condition with repetitions.
The two half-accuracies add, and the remaining closure assertions match C2845.
The complete graph on the regular permutation set gives the restricted wreath product.
For the subgroup assertion the original pair of group coordinates is faithful on \(B\), while after removal its kernel is \(\ker p\cap\ker\pi=\ker p\).
These trace identities persist with independent coefficients and determine both bounded singular laws.
The extra unitaries have norm one, so the constants are independent of \(p,H\).
Restricting to the generated acting subgroup and its orbits of the written vertices preserves the traces by the induced-subgraph retraction and requires no countability of the vertex groups.

The loss in (1) may grow as \(s\) decreases.
This review establishes no omitted-zero determinant lower bound or completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2846 statement](../../claims/Yin_C_A2846_v1.md#statement) | All hypotheses, uniformities, ranks, closure and image assertions. |
| [Finding](#finding) | [C2846 argument](../../claims/Yin_C_A2846_v1.md#argument) | Whole proof, including both endpoint errors, transfer constants and countability reduction. |
| [Finding](#finding) | [C1905 statement](../../claims/Yin_C_A1905_v1.md#statement) | Graph action, trace and word conventions. |
| [Finding](#finding) | [C1905 argument](../../claims/Yin_C_A1905_v1.md#argument) | Chains, occurrence count, resampling, link freeness and polynomial passage used in C2846. |
| [Finding](#finding) | [C1808 statement](../../claims/Yin_C_A1808_v1.md#statement) | Free addition identity (1) and subordination equations. |
| [Finding](#finding) | [C1808 resolvent](../../claims/Yin_C_A1808_v1.md#dependence-on-the-mixing-weight) | Positivity of the imaginary increment. |
| [Finding](#finding) | [C1808 real parts](../../claims/Yin_C_A1808_v1.md#the-same-real-shifts-for-the-two-components) | Traced analytic logarithm at strictly positive imaginary part. |
| [Finding](#finding) | [C2845 statement](../../claims/Yin_C_A2845_v1.md#statement) | Comparisons (1) and (4), trace scaling and closure assertions. |
| [Finding](#finding) | [C2845 ranks](../../claims/Yin_C_A2845_v1.md#passing-to-ranks) | Nullity limit and accuracy. |
| [Finding](#finding) | [C2845 upper half-plane estimate](../../claims/Yin_C_A2845_v1.md#removing-the-norm-of-the-constant-term) | Uniformity in the argument and dependence on the height. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
