---
author: Yin
---
# Deterministic closures of analytic images of Bernoulli intersections

## Finding

At 2026-12-24T13:19 UTC I found no mathematical gap in the full [C1667 proposal](../../claims/Yin_C_A1667_v1.md#decision-initial).
I was an isolated reviewing agent for Yin with no role in developing the proof.
I read the fixed proposal through its initial decision and then the prerequisites at their invoked scopes, without proposer discussions, defenses or prior findings on the submission.
The conclusion holds for almost every \(x\), then outside a countable set of \(z\) depending on \(x\), with a probability-one event for each such pair.

### Transverse dimension and deletion

The root row and column exchange of [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) applies to nonnegative squared entries summed over all layer and output types.
The sum of normal diagonal functionals is normal and faithfulness follows by translating to every site.
For increasing finite type projections \(F_j\uparrow I\), the approximants \(B^{1/2}F_jB^{1/2}\uparrow B\) have trace at most \(\|B\|\mathrm t_H(F_j)\), giving semifiniteness also on the enlarged probability spaces.

For (3) the projection \(B\) onto selected sites with \(A_{ii}\ge c\) has trace \(\theta\sum_{n\in J}\mathbb P(A_{o_n o_n}\ge c)\).
The off-diagonal squared sum costs at most \(\theta^2\) per root by conditional independence at distinct sites and \(\sum_j|A_{ji}|^2=A_{ii}\le1\).
On the kernel in \(B\) the off-diagonal part acts as minus the diagonal, so compressing its square to that kernel bounds the lost trace by \(|J|\theta^2/c^2\).
Since \((BA)(BA)^*=BAB\) and \(B\le E_\theta\), this gives the lower bound after taking \(\theta\downarrow0\) before \(c\downarrow0\).
Zero diagonal forces a zero row, giving the matching upper bound.

Set \(K=N\cap W'\) in (4).
The stacked map has initial projection \(W-K\) of trace at most \(m+|J|\).
Both rank differences equal
\[
 \mathrm t_H(W-K)-\mathrm t_H(N-K)-\mathrm t_H(W'-K),
\]
since each restricted map on the other kernel becomes injective after removing \(K\).
This avoids subtraction of infinite traces, and \(N\le W\) turns the difference of the two limits in (3) into (5).

### Generic ranks and finite changes

I checked the countability argument in [C1666](../../claims/Yin_C_A1666_v1.md#argument) directly, including its finite corner estimate.
The regularized trace logarithm as in [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) has nonnegative mixed derivative by contractivity of \(A^{-1/2}F\).
The upper bound on the disk justifies passage to the decreasing limit.
The identity \(EF(a)=0\) cancels the pole of the inverse disk factor, and earlier factors are invertible at the next point.
At the center the positive product stays invertible, so [FK52 U1](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) with normalized corner trace gives exactly the stated gain after rescaling.
Each deficit of at least \(\eta\) below the cut trace costs at least \(\eta\log 2\) in the half disk.
Countably many cuts approaching the supremum, radii and margins suffice, with zero supremum immediate.
For every sampled projection here multiplication by that fixed field preserves norm analyticity and the output has trace \(m\).

The integral of \(g(x)-g((1-\theta)x)\) is at most \(\int_{1-\theta}^1g(x)\,dx\le m\theta\), so Fatou gives a finite lower limit in (6) almost everywhere.
Fixing such an \(x\) leaves countably many laws to consider.
Translating the layer subject to deletion shifts the argument by (1) and preserves the supremum by unitary invariance.
Thus all singleton limits coincide off the common exceptional set.
Extending the same deletion to all layers bounds every finite sum in (5) by that one lower limit, forcing every term to vanish.

Transverse stationarity and countability give the correction property at every coordinate almost surely.
The vector \(N\delta_i\) supplies a nonzero coordinate whenever needed.
Because \(0<x<1\), imposing any finite pattern preserves null sets under preimage, so deletion also works starting from enlarged samples.
The measurable image projection consequently has entries independent of every finite cylinder and hence constant almost surely by cylinder approximation.
This uses no closed-range assumption.
Separability gives \(W\subseteq Q_x\) almost surely, while \(WT(z)^*L^\perp=0\) passes to expectation and then its support, giving both inclusions in (2).

### Sources and limits

The cited interfaces suffice.
I used the retained FK52 source inspection for bounded invertible factors without reopening the primary article.
The [initial C1666 decision](../../claims/Yin_C_A1666_v1.md#decision-initial) was open at inspection.
This finding covers its countability input only and makes no assessment of its integer growth bound or of either broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1667_v1.md#statement) | All hypotheses, the order of exceptional sets and the deterministic closure in (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1667_v1.md#argument) | Full proof from transverse dimension and (3)–(6) through finite changes and identification by weak expectation. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Root trace calculation for covariant fields and its countable sum extension here. |
| [Finding](#finding) | [C1666](../../claims/Yin_C_A1666_v1.md#decision-initial) | Countable exceptional set for norm entire families with finite output trace, including its disk estimate and use for the sampled fields. |
