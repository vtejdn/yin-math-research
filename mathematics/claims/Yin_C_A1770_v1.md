---
author: Yin
---

# Discrete exponents for the first norm at which a positive test can fail

Fix a class of torsion-free groups and a question about logarithmic determinants or ranks.
Among matrices with nonnegative integral coefficients the fastest possible exponential approach to the critical norm is determined by the least number of branch vertices needed in a signed test.
The possible finite positive exponents in base two are \(1/3,1/6,1/9,\ldots\).
For a negative logarithm with a kernel, the relevant signed test must survive an arbitrarily large cost per unit of nullity.

I obtained the characterization on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1769](Yin_C_A1769_v1.md#statement) for both directions.

## Statement

Let \(\mathcal G\) be any nonempty class of torsion-free groups.
Use \(\lambda=3/\sqrt2\) and either the regular or the full group \(C^*\)-norm throughout.
For fixed \(N\ge1\) and \(u\ge0\), test all \(N\)-square matrices \(B\) with nonnegative integral coefficients on members of \(\mathcal G\) and norm at most \(\lambda+u\).
Use the regular rank \(\rho\), nullity \(\nu\) and omitted-zero logarithm \(\mathcal P\) with summed traces.
For each row of the table let \(e_N\) be the infimum of those \(u\) for which the middle condition occurs.
The infimum of an empty set is \(+\infty\).

In the right column use any nonempty signed occurrence matrix \(C\) over the same class, allowing repetitions and cancellations, whose graph has degrees two and three with a branch in each component and every chain of length one or two.
Count \(b\) degree-three vertices and write \(w(C)=(\nu(C)+\nu(C^*))/2\).
Use rectangular \(C\) unless otherwise specified.
Let \(b_0\) be the smallest \(b\) satisfying the right column, or \(+\infty\) if none does.
The quantifiers in that column are at **fixed** \(b\).

| Question | On the \(N\)-square tests | On the signed matrices with \(b\) branches |
| --- | --- | --- |
| Negative value | Some \(\mathcal P(B)<0\) | For every \(K>0\) some \(\mathcal P(C)+K w(C)<0\) |
| Negative value at injectivity | Some injective \(B\) with \(\mathcal P(B)<0\) | Some square injective \(C\) with \(\mathcal P(C)<0\) |
| Negative value at bounded invertibility | Some boundedly invertible \(B\) with \(\mathcal P(B)<0\) | Some square boundedly invertible \(C\) with \(\mathcal P(C)<0\) |
| Individual divergence | Some \(\mathcal P(B)=-\infty\) | Some \(\mathcal P(C)=-\infty\) |
| No uniform lower bound | The infimum of \(\mathcal P(B)\) is \(-\infty\) | The infimum of \(\mathcal P(C)\) is \(-\infty\) |
| Rank | Some \(\rho(B)\notin\mathbb Z\) | Some \(\rho(C)\notin\mathbb Z\) |

If \(b_0<\infty\) then \(b_0\) is even and for all sufficiently large \(N\),
\[
             \frac1{24}\,2^{-2N/(3b_0)}
                  \le e_N\le C_{b_0}\,2^{-2N/(3b_0)} .              \tag{1}
\]
If \(b_0=\infty\), for each \(\alpha>0\) eventually there is no failure at \(u=2^{-\alpha N}\).
In this case in every row except possibly the first, the corresponding failure is impossible even without the sign and norm restrictions on \(B\), using bounded size and coefficient sum in the uniform row.
For each of those five rows, therefore, the unrestricted failure is equivalent to \(b_0<\infty\).

For all torsion-free groups and also for just the finitely presented torsion-free groups, the first three rows have finite \(b_0\).
For those classes the rank row tests integer rank with **complex coefficients** as well.
None of the minimum branch counts in this assertion is assigned a numerical value.

### A consequence for uniform bounds

For any given \(\mathcal G\), a uniform finite lower bound in terms of size and coefficient sum for arbitrary integral matrices is equivalent to each of the following conditions on nonnegative integral \(N\)-square matrices.

1. For each fixed \(\alpha>0\), there is a constant lower bound independent of \(N\) when the norm is at most \(\lambda+2^{-\alpha N}\) and \(N\) is sufficiently large depending on \(\alpha\).
2. In that same range there is a finite lower bound at each sufficiently large \(N\), with arbitrary dependence on \(\alpha,N\).

If the unrestricted uniform bound fails, there is some \(\alpha>0\) giving infimum \(-\infty\) at **every** sufficiently large \(N\) in this range, even in the full norm.
These assertions concern existence of bounds, without an effectiveness requirement.

## Argument

### Necessity of a branch count

The number of odd-degree vertices is even, so every possible \(b\) is even and positive.
At any bounded \(b\) only finitely many signed shapes are involved by [C1769 (1)](Yin_C_A1769_v1.md#statement), before specifying group elements.

For the lower bound in (1), fix finite \(b_0\) and suppose
\[
                        u<2^{-2N/(3b_0)}/24 .
\]
For large \(N\) every test has regular norm below \(4/\sqrt3\), regardless of the choice of norm in the question.
If its reduction in C1769 has positive branch count \(b\), then [C1768 (4)](Yin_C_A1768_v1.md#statement) forces
\[
                       u\ge 2^{-2N/(3b)}/24,
\]
hence \(b<b_0\).
At branch count zero all the failures are excluded by C1769, with lower bound zero for the logarithm.

At \(0<b<b_0\) the rank and divergence conclusions pass to the signed matrices by the same reduction.
An injective square matrix reduces to a square injective one with no larger logarithm.
Bounded invertibility is also inherited.
Indeed the leaf operations and chain eliminations use bounded invertibles, and a direct summand of a block diagonal boundedly invertible matrix between the corresponding domain and codomain summands is boundedly invertible there.
Conversely the expansion of a square boundedly invertible matrix in C1769 preserves bounded invertibility.
For the uniform row each smaller branch count has a common lower bound for \(\mathcal P(C)\), hence for \(\mathcal P(B)\).
Taking a minimum over these finitely many bounds and zero excludes failure.

For the first row and each positive \(b<b_0\), there is a \(K_b>0\) giving \(\mathcal P(C)+K_b w(C)\ge0\) for every signed matrix of that count.
Under the supposed norm bound the shortest chain length tends uniformly to infinity by [C1768 (1)](Yin_C_A1768_v1.md#statement).
Thus \(\log(1+2a)\) in C1769 (1) eventually exceeds every one of these finitely many \(K_b\).
This excludes a negative logarithm also in the first row.

If \(b_0=\infty\) use the same argument with the finite bound on \(b\) from [C1769 (3)](Yin_C_A1769_v1.md#statement) for each fixed \(\alpha>0\).
This proves the assertion at the prescribed exponential cap.

### Sufficiency and unrestricted failures

For a finite \(b_0\) apply [C1769 (4)](Yin_C_A1769_v1.md#restoring-chains-at-a-prescribed-square-size) at that branch count.
The construction is valid at every sufficiently large \(N\) uniformly in all labels and coefficients presented by the signed occurrences.
For the first row choose the signed matrix using \(K=\log(1+3N)\).
For the two other negative rows the cost vanishes.
The rank changes by an integer, and the logarithmic correction is bounded uniformly at fixed \(N,b_0\), since the size of \(C\) is bounded.
This gives the upper bound for every row, with the full norm estimate.

Conversely, an unrestricted failure in any of the last five rows can first be sent to a nonnegative test with regular norm strictly below \(4/\sqrt3\) by [C1764](Yin_C_A1764_v1.md#statement).
For rank, pad to square if needed.
In the uniform row the resulting sizes and the correction costs are bounded uniformly by the initial complexity.
Apply C1769.
Branch count zero cannot account for such a failure, and at least one of the finitely many possible positive branch counts must witness it.
This proves the unrestricted equivalences.
For the rank assertion across the two torsion-free classes apply [the finite direct power argument in C1764](Yin_C_A1764_v1.md#passing-to-the-restricted-tests).
The first three rows have finite \(b_0\) for those classes since [C1765 (2)](Yin_C_A1765_v1.md#the-critical-value) gives boundedly invertible negative examples, and a square injective signed witness has \(w(C)=0\).

Finally a uniform lower bound at bounded complexity gives condition 1 by the finite size and occurrence bounds at fixed \(\alpha\) in C1769.
Condition 1 implies condition 2.
If uniformity fails use (1) for the uniform row and any \(0<\alpha<2/(3b_0)\).
The upper construction fits the new cap for every sufficiently large \(N\) and has infimum \(-\infty\) there, contradicting condition 2.

## Current assessment

[Selected decision](#decision-reviewed-discrete-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:37 |
| status | open |
| reason | The quantifiers at varying size and the six threshold statements await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Six rates for negative values, divergence, uniformity and rank at the positive norm threshold, and the equivalence of lower bounds. |
| argument | [Argument](#argument) | Branch cost with surviving nullities, inverse operations, prescribed sizes and both implications from unrestricted failures. |
| dependency | [C1769](Yin_C_A1769_v1.md#decision-initial) | Bounded signed shapes, logarithmic costs, preservation of kernels through the invertible operations and expansion at every large size. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Regular norm lower bounds (1) and (4). |
| dependency | [C1764](Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests) | Uniform reduction to positive labels and integral tests for complex ranks on both classes. |
| dependency | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | Existence of boundedly invertible negative examples on a finitely presented torsion-free group. |

### Decision reviewed-discrete-rates

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:40 |
| status | proved |
| reason | I accept the proof. R1730 checks the six thresholds and all transfers. R1729 verifies the reduction and expansion used in both directions. The list restricts possible exponents without asserting attainment of every entry. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Six rates for negative values, divergence, uniformity and rank at the positive norm threshold, and the equivalence of lower bounds. |
| argument | [Argument](#argument) | Branch cost with surviving nullities, inverse operations, prescribed sizes and both implications from unrestricted failures. |
| dependency | [C1769](Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Bounded signed shapes, logarithmic costs, preservation of kernels through the invertible operations and expansion at every large size. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Regular norm lower bounds (1) and (4). |
| dependency | [C1764](Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests) | Uniform reduction to positive labels and integral tests for complex ranks on both classes. |
| dependency | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | Existence of boundedly invertible negative examples on a finitely presented torsion-free group. |
| review | [R1730](../audits/reviews/Yin_R_A1730_v1.md#finding) | Independent inspection of both directions and the uniform lower bound criterion. |
