---
author: Yin
---

# Disjoint observations and drive sites at two scales

## Finding

At 2026-12-27T12:32 UTC an independent agent for Yin checked the complete [selection claim](../../claims/Yin_C_F0749_v1.md#statement) in the version submitted at 12:30 UTC.
The reviewer had no part in development and received the fixed candidate, the specified inputs and the review instructions in isolation, without prior findings or development discussion.

**Verdict.** The proof establishes all four preliminary properties and the stated second preparation for arbitrary arrangements of the conditional diagonal data.
The lower fractions of the drive pools can be fixed before the second allowance.
The actual positions and common reference can be chosen after both normalizations.
The proof gives no uniform lower bound for the second Gram matrices as that allowance tends to zero.
There is no outstanding mathematical gap at the stated scope.

### Local estimates and readings in a gap

The conditional reduction supplies a uniformly small real list after reassignment for the estimates, with the original physical data still in the inverse.
The additional initial omissions can exclude sites from use while keeping this list for the global masks.
For a local list the hyperplanes used in the dimension reduction are linear hyperplanes in its span.
A vanishing missed fraction therefore permits a strict dimension drop, and the finitely many reductions at a fixed stage cost \(o(n)\) rows in all.

In dimension \(s>0\) let \(\delta\) be a slightly reduced lower fraction missed by any such hyperplane.
At each size compactness gives a threshold \(b>0\) exceeded by the absolute projections of at least this fraction in every unit direction.
The objective is bounded below by
\[
  \delta\log(1+b^2\|M\|^2)-2s\epsilon\log\|M\|.
\]
This handles escape to infinity for \(s\epsilon<\delta\), and the determinant term handles a bounded singular limit.
Left variations of \(M\) give the asserted moment for \(z_i=\lambda_i Mv_i\).
For complex coefficients on the span, write \(\lambda_i p_i=a^*z_i\).
The mean square is \(\epsilon\|a\|^2\) and the supremum is at most \(\|a\|\), regardless of the conditioning of \(M\).
The trace bounds the fraction with \(\lambda_i<1/\sqrt2\) by \(2s\epsilon\).
These estimates also apply to a previously weighted list.
On each positive strip the change to normalization by \(n\) costs a fixed factor, and a unit supremum forces a positive fraction above a fixed threshold by splitting the mean square there.
A zero span is trivial.

On a whole primary block first keep a positive eligible count with \(\lambda_i\ge1/\sqrt2\).
Short end pieces remove fewer than half this count, so subdivision supplies an interior gap of arbitrarily small fixed width with a positive eligible count.
Measured against the retained block size, the gap, subsequent omissions and rows with second weight below \(1/\sqrt2\) can together cost less than \(\epsilon/2\) in the average of \(z_i z_i^*\) since \(\|z_i\|\le1\).
Thus the second weights on the two strips leave a joint moment at least \(\epsilon I/4\) for the weighted \(z_i\).
Their maximum weighted reading is at least \(\sqrt\epsilon\|a\|/2\), whereas each eligible gap reading satisfies \(|p_i|\le\sqrt2\|a\|\).
This proves (2) even for an arbitrarily narrowed pool, without requiring global regularity there.

### Order and simultaneous choices

The global centered moment and the change to a regular reference give the bounded masks and positive second moment used in the proof.
For \(q=r+2\) cuts, split the available regular sites in order into \(q\) gaps and \(q+1\) intervening or boundary groups, all with positive fractions.
After factoring out \(\alpha_i\), consecutive group values of a linear combination of step columns differ by twice the corresponding coefficient up to sign.
Since \(\alpha_i\ge1/\sqrt2\) there, the step matrix has least singular value at least a fixed multiple of \(\sqrt n\).
Projection off \(r+1\) mask columns leaves at least that much norm on some unit combination, hence a positive normalized residual for one column throughout its gap.
The full mask moment controls the other coefficients once the last coefficient is controlled by this residual.
This includes \(r=0\).

Shortening the central interval preserves a positive regular count by subdivision.
The boundary groups leave space for the initial segment and an ordered pair of secondary intervals with regular centers.
The loss in any unweighted Gram matrix is bounded by the deleted fraction times the squared row bound.
Consequently the intervals can be short enough to allow successive exclusion of previously used blocks during the perpendicular projection test for mask tuples.
A sufficiently fine finite cover preserves the resulting determinant margin for every choice in the pools.
The later small gaps and local exceptional fractions preserve the Gram bounds, including after excluding any one block, since the remaining products of weights are bounded below.

Let \(a n\) be a preliminary lower count in each of \(h\) disjoint candidate intervals.
After requiring later regularity where needed, keep at least \(a n/2\) in each.
In the central reserve a separate positive count remains eligible for both references, so the same group argument gives \(G'\) and full column rank of \(V\) outside it.
Each candidate interval split into \(K\) parts has at least \(aK/8\) parts with at least \(a n/(4K)\) eligible sites, since a part has size at most \(2n/K\) for large \(n\).
For \(U=V(V^*V)^{-1/2}\) the total squared row norm is \(q\).
Choosing \(K>16hq/a\) gives a qualifying part of mass below \(1/(2h)\) in every interval.
The deleted Gram matrix of \(U\) has norm at most its trace, below \(1/2\).
Conjugating back retains at least half the Gram matrix of \(V\).
Thus even \(a/(8K)\) is available as a lower fraction after further negligible losses, independently of the second moment threshold.

The remaining strip widths and exceptional fractions can now depend on that threshold.
The last central weight can preserve a positive count of common reference candidates.
Rebasing at one of them changes each mask by a uniformly invertible triangular map and preserves the scalar function spaces.
On earlier strips the sup bound makes any further \(o(n)\) deletions cost \(o(1)\) of the squared norm uniformly in the function, and the omitted holes create no new exterior columns.
All selections use only the conditional diagonal data and the original order.

### Source scope

The linked inputs supply the conditional conventions, the mask normalization and the separated step estimate at the scopes used.
I found no missing source for these steps.
This review covers the deterministic selection and its interfaces only.
It does not assess the probabilistic transfer results or settle the Axis B convergence question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0749_v1.md#statement) | Both scales, all pool roles, omissions and order of choices. |
| [Finding](#finding) | [Geometry](../../claims/Yin_C_F0749_v1.md#geometry) | All four properties and the required second preparation. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0749_v1.md#argument) | Whole argument through the common reference and final restrictions. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0749_v1.md#weights) | Local dimensions, weighted profiles and unweighted gap readings. |
| [Finding](#finding) | [First scale](../../claims/Yin_C_F0749_v1.md#one) | Ordered intervals, step residual, mask tuples and Gram losses. |
| [Finding](#finding) | [Second scale](../../claims/Yin_C_F0749_v1.md#compatibility) | Small projection trace, common reference and uniform pool fractions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation problem only. |
| [Finding](#finding) | [Conditional data](../../claims/Yin_C_F0744_v1.md#statement) | Real shifts, sign convention and reassigned test data. |
| [Finding](#finding) | [Initial omissions](../../claims/Yin_C_F0722_v1.md#diagonal) | Conditional subsequence and original data in the inverse. |
| [Finding](#finding) | [Global masks](../../claims/Yin_C_F0723_v1.md#normalization) | Moments (1)–(2), regular reference changes and pool selection before any permutation. |
| [Finding](#finding) | [Sign column](../../claims/Yin_C_F0745_v1.md#three-scales) | Separated step argument for (9). |
