---
author: Yin
---
# Independent review of integration under different product laws

## Finding

At 2026-12-24T01:16 UTC I found the full statement and argument of [C1529 v1](../../claims/Yin_C_A1529_v1.md#decision-initial) correct.
I reviewed the proposal through its initial decision as an isolated agent with no role in its development.
I read the statement and proof, then the three cited mathematical inputs at their uses, without proposer discussion, defenses or prior findings on the proposal.

**Separate axial limits.**
All product laws used at fixed times have compact support, so each integral has an upper bound and the finite sum admits no cancellation of infinite values.
Finiteness at zero therefore holds for each summand.
The one-coordinate inequalities in both directions extend to slices identically \(-\infty\) and yield the bound \(\sum_i D_{ji}|s_i-s_i'|\) on changes of each product mean.
Averaging over the remaining tests at zero produces a first-coordinate potential with finite constant since its first test mean is finite.
Its signed parameter is \(q_j\), and replacing the remaining tests changes \(f_j(t,0)\) by a bounded amount independent of \(t\).
Thus \(q_j\) depends only on the first test for that summand, and the sum of the parameters is the aggregate axial parameter.

For fixed \(y\), applying C1524 (8) successively in the remaining coordinates costs at most \(\sum_{i>1}D_{ji}(C_{p_i}+\log(1+|y_i|))\), independent of the first time.
For a slice with finite constant, dividing the upper comparison by \(t\) shows that the slice parameter \(q_{\rm slice}\) satisfies \(q_{\rm slice}\ge q_j\).
The corrected mean is the decreasing mean with its exact correction plus \(t(q_j-q_{\rm slice})\), also decreasing.
This sign check covers expanding circles and the additional tests of C1527, whose kernel has limiting slope zero at a root and \(1/m\) elsewhere.
The exceptional slice stays identically \(-\infty\).
Integer times suffice for measurability and the limit.
The time-zero bound on compacts and the two closure assertions of C1519 preserve each remaining mass bound.

**Transfer and integration.**
Since the corrected means decrease from compact upper bounds, the sum of their limits is the corrected limit for the aggregate.
The latter has mass bounds \(\sum_jD_{ji}\) before reduction.
For its means the Lipschitz bound extends the integer direction hypothesis by scaling and continuity.
With \(q=\sum_jq_j\), C1524 (10) gives the finite remaining parameter \(\sup_{t\ge0}(a_{\mathbf p}(t,s')-qt)\) by comparison with \((t,0)\).
The lower bound follows by taking the infimum of corrected means, and evaluating this infimum at first time \(Rt\) for the remaining times \(Rs'\) gives the matching asymptotic upper bound after division by \(R\).
This step uses only the common tests, so the suggested choice of laws from a single summand is permissible.
In dimension one the remaining bound is simply nonnegativity of the sum of the reduced constants.
An empty family, if allowed, gives equality directly.

Induction now bounds the sum of the integrals of \(G_j\) under their respective remaining laws.
Individual compact upper bounds force each of these integrals to be finite.
At fixed time one can interchange integrals by subtracting from a compact upper bound.
For the decreasing limit one can use the single time-zero upper bound on the support of each remaining law.
The finite corrected limit excludes \(u_j\equiv-\infty\) and forces its exact signed parameter by division by \(t\).
Hence for every first test the sum of the reduced values is bounded below by \(-\sum_{j,i>1}D_{ji}c_i\).
The common weights of sum one preserve this bound in C1524 (7), with the additional cost \(c_1\sum_jD_{j1}\) as claimed.

**Sources and scope.**
The three cited arguments supply the required interfaces, including the root conventions and the extended tests.
I found no missing substantive source for this comparison.
The review covers the integral inequality and the illustrative choice of laws in the proof.
It does not assess an application to integer sections or completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1529_v1.md#statement) | All hypotheses and the bound (1) with different product laws and aggregate directional bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1529_v1.md#argument) | Full induction, separate axial limits, aggregate reduction and integration under each product law. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Normalized slice classes, averaging with common upper bounds on compacts and closure under decreasing limits. |
| [Finding](#finding) | [C1524](../../claims/Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Kernel estimates, signed parameters, reduced values and transfer in (5)–(10). |
| [Finding](#finding) | [C1527](../../claims/Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Extension of these test estimates and the induction to polynomials of degree below the fiber size. |
