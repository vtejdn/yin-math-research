---
author: Yin
---
# Invariant Bernoulli lower bounds for two free factors

## Finding

At 2026-12-24T12:33 UTC I found the full statement and proof of [C1653 v1 at its initial decision](../../claims/Yin_C_A1653_v1.md#decision-initial) correct.
I reviewed the proposal as an isolated agent outside proof development, with no proposer discussion, defense or earlier verdict on this submission.
I read the fixed proposal first and checked its prerequisites at the invoked interfaces, including the scope of their adopted findings.
This review covers the claim alone.

Right translation invariance on each factor makes the transported operator independent of the coset representative.
Adding a fresh root bit gives a stationary mask on that factor and can only increase the loss.
In the finite trace algebra the enlarged loss has expectation \(\mathrm t_i(QP_iQ)\le\mathrm t_i(Q)\), and the initial projection in the polar decomposition is bounded by \(J\).
This proves (4) even for a singular contraction and an infinite coset.

The reduced word argument excludes cycles, including parallel edges.
For distinct \(h\in H_i g\setminus\{g\}\), the indicators \(B^n_{h,3-i}\) depend on disjoint sets of bits, each excluding \(g\).
The corresponding coordinate \(\sigma\)-algebras are independent even at infinite degree.
Translation invariance gives the common parameter needed in (4).
Monotonicity bounds the survival indicator at \(g\) by either \(B^n_{g,i}\), so contraction every two steps suffices for both parities.
Countability then excludes any surviving edge almost surely.

At removal, all predecessors in the reversed order still belong to the current set, including earlier ties.
Projection onto the chosen coset in one component annihilates columns from all other cosets of that factor and gives the stated squared distance bound on every submask.
Independent tie labels can be added to the joint law of \(Y,D\).
The positive interpolation in C1630 allows this dependent order, and the Gram operator lies between \(sI\) and \((1+s)I\) for each fixed \(s>0\).
The complementary block contributes exactly \((1-\mathrm t(D))\log(1+s)\).
The remaining logarithms are bounded above by \(\log 2\) for \(0<s\le1\), justifying the decreasing limit, including the empty corner.
At equality in (1), increasing smaller constants to \(c\) with \(q,D\) fixed proves the same trace bound.
Faithfulness gives the asserted injectivity.

For C1651 a test of zero expected mass off \(Y\) is supported on \(Y\) almost surely by stationarity and countability.
All other tests have left side \(-\infty\), which that comparison permits.
The smaller process has conditionally independent sites whose probabilities depend on separate independent bits of \(Y\), giving the product marginal of parameter \(qc\).
The displayed choice gives \(\epsilon_i\ge p_i/2\), verifying (1), (3) and \(p^2/8\) in the symmetric case.
Reverse leaf removal gives the finite determinant bound \((\min_i\alpha_i p_i)^{|F|}\), sufficient for the ordinary countable comparison.
Trivial factors pose no exception, and ambient right translations permute the tree components while preserving the elimination rule.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1653_v1.md#statement) | All hypotheses, (1)–(3), injectivity, the symmetric example, both comparisons and ambient groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1653_v1.md#argument) | Full proof from (4) through the branch recursion, distance bound, limiting arguments and couplings. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Faithful expected root trace and range projections of stationary fields. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Positive interpolation and regularized quadratic minima for a jointly stationary order. |
| [Finding](#finding) | [C1651](../../claims/Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Conditional comparison with zero probabilities and the ordinary countable determinant criterion. |
