---
author: Yin
---
# Sparse Bernoulli thresholds and the minimum violation of inclusion

## Finding

At 2026-12-24T12:24 UTC I independently checked for Yin the full [C1652 proposal](../../claims/Yin_C_A1652_v1.md#decision-initial) of 12:22 UTC, including the equivalence and the free group example.
I worked in a separate context, took no part in development and received no proposer discussion, defenses or prior findings on the submission.
The argument passes with the ordinary countable criterion in [C1651](../../claims/Yin_C_A1651_v1.md#couplings) as a premise under separate inspection.
That premise is needed for the ordinary threshold and the examples of ordinary inclusion.
I found no gap in the deductions from the two stated inputs.

The compact space of pairs of configurations gives compactness of the joint laws, also when the parameter ranges over the closed unit interval, since each Bernoulli cylinder probability varies continuously.
The feasible sets are nonempty by taking the upper parameter one for inclusion and the independent joining for a prescribed parameter.
Inclusion is the intersection of the coordinate conditions, so zero violation at the identity suffices under invariance and countability.

For each nonempty finite \(F\), complementation gives the test \((1-q)^{|F|}\le \det(I_F-tK[F,F])\).
The matrix inside the determinant is bounded below by \((1-t)I_F\), and solving all the tests gives exactly the infimum in (3).
The one-type deterministic case of [C1640](../../claims/Yin_C_A1640_v1.md#statement) with unit weights applies to \(tK\) and gives the stated invariant upper parameter.
For \(q<q_0\), independent thinning removes a root bit with probability \(q_0-q\).
For \(q>q_0\), filling vacancies independently with probability \((q-q_0)/(1-q_0)\) preserves inclusion.
Both operations retain the product law at the desired density.

For the full and compressed traces the logarithm tail is at most \(t^3/(3(1-t))\).
For \(t\le1/2\), using \(a-pt\le t^2\) and \(a+pt\le3t\) bounds the error coefficient in (4) by \(2/3+3/2+8/6<4\).
Summing the squared column norms loses exactly the outgoing boundary on compression.
The error bound survives the supremum even if the boundary infimum is unattained.

The pair probability at \(o,s\) for the lower process is \(t^2(p^2-|K_{so}|^2)\).
The excess of occupied edges is at most the count of upper edges with a new endpoint.
Right translation by \(s^{-1}\) interchanges the endpoint contributions after summation over \(S=S^{-1}\), including involutions.
Counting each new root once leaves an excess bounded by the pairs of its occupied neighbors when the root is occupied, of expectation \(\binom d2 q^3\).
This verifies (6) without any independence between the processes.
For \(|\alpha|\le M\), (6) and nonnegativity give
\[
   v/t^2\ge(w/2-\alpha)_+-(w-w_S)/2-C_{S,M}t
\]
by the Lipschitz bound for the positive part.
Taking \(S\) fixed before sending \(t\) to zero proves uniformity, since \(w\le p-p^2\) and symmetric finite sets exhaust the support.
The upper estimate follows from (4) and (5).
The bounds \(pt\le q_{\rm inv}\le q_0\) allow the same argument at zero violation, and substitution of the ordinary threshold gives the coefficient \(\beta/2\).
For finite support one fixed \(S\) removes the tail in both estimates.

Averaging right images over \(F\) changes the average under right translation by \(h\) by at most \(|Fh\mathbin{\triangle}F|/|F|\) on events.
Inversion converts failure of these tests to the required left boundary, with symmetrization preserving a positive lower bound.
The adjacency construction gives spectrum in \([t/4,3t/4]\) for \(tK\), and each outgoing edge contributes \(1/(16d^2)\) to the boundary weight for \(K\).
Complementation reverses both comparisons and preserves the violation event.
For the four-regular tree the outgoing count is \(4|F|-2|E(F)|\), giving infimum two per vertex by growing finite connected trees.
Thus \(w=4/256\) and \(\beta=2/256\).
At \(t=10^{-5}\), \(4t<1/512\) and \(1/512-6t>1/600\), verifying both strict separation and (2).
The cyclic reduction argument rules out torsion.

Both logical inputs are identified at their invoked scope.
I checked their interfaces only.
The Mester and Chen references supply comparisons and no premise of this proof.
This finding does not assess priority, the source papers or completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1652 statement](../../claims/Yin_C_A1652_v1.md#statement) | All three expansions, uniformity, finite propagation, complementation, amenability and the torsion-free example. |
| [Finding](#finding) | [C1652 argument](../../claims/Yin_C_A1652_v1.md#argument) | Entire proof through (6), the threshold and violation limits, both group cases and the numerical bounds, conditional on the ordinary criterion. |
| [Finding](#finding) | [C1651 initial decision](../../claims/Yin_C_A1651_v1.md#decision-initial) | Statement only, at the countable complementary determinant test for ordinary inclusion. |
| [Finding](#finding) | [C1640 comparison](../../claims/Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Application of the homogeneous invariant upper bound with one site type and unit weights. |
