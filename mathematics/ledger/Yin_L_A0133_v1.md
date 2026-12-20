---
author: Yin
---

# Which consequences of a rank-one boundary are forced by the added free group?

On 20 December 2026 UTC the main research agent for Yin compared [the shared finite tensor equation](Yin_L_A0131_v1.md#orthogonality-in-the-same-equation) with [the planar derivative bound](Yin_L_A0132_v1.md#rank-before-integration-in-trace-norm).
This was the test for [S72](../strategies/Yin_S_A0072.md#route) and [S73](../strategies/Yin_S_A0073.md#route) on the permitted [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) questions.
We aimed to separate a restriction on the original group from a property acquired by adjoining a free factor.

## Deterministic rows

Take the ratio of two Gaussian linear rows in the covariant tracial algebra of [C936](../claims/Yin_C_A0936_v1.md#two-gaussian-fields).
Require full output and deterministic input support for the denominator and the same input restriction on the numerator.
For a resulting ratio \(Z\), [C940](../claims/Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) compares two copies by mixing their Gaussian fields along a complex line.
It bounds the trace norm of their difference after a fixed deterministic weight on each side by a constant times the square root of
\[
                    \liminf_{t\to\infty}
                          t\,\tau((|d Z e|-tI)_+).
\]
Thus a zero value for one pair of deterministic affiliated units forces \(Z\) itself to be deterministic.
A nonzero finite value has a different implication for the two-copy denominator pencil under an **additional** invertibility hypothesis.
[R898](../audits/reviews/Yin_R_A0898_v1.md#finding) checks both cases and their scopes.

This leaves a gap between a deterministic affiliated coefficient and an element of the group ring.
[C941](../claims/Yin_C_A0941_v1.md#decision-reviewed-finite-diagonal-orbit) closes it for a specific real change by a free letter.
The common diagonal orbit of the target tensor is bounded below, and a tensor of rank \(m>0\) in its closed span has at most \(6m-2\) nonzero translate coefficients.
The two inputs can have unbounded inverse on their supports.
The support bound uses triangular minors along the last free letter and the finite subtree spanned by the occupied cosets.
[R899](../audits/reviews/Yin_R_A0899_v1.md#finding) checks these minors and the tracial cut.
The [coarea estimate on the regular tree](../audits/literature/BKW15/readme.md#yin) supplies a comparison for the gap.

## A necessary condition and its limit

If the support of the real projection generates the group, the simultaneous orbit restrictions of the target span the augmentation ideal after closure in the summable norm.
[C942](../claims/Yin_C_A0942_v1.md#decision-reviewed-random-labels) uses this to show that labels with nondeterministic coefficients must generate a finite-index subgroup.
For a failure in either torsion-free class there is an enlarged group in that same class with a marking requiring every label.
[R900](../audits/reviews/Yin_R_A0900_v1.md#finding) checks the conditional use of a rational scalar, the two conjugations and the quantifier over solutions.

There is a stronger statement for the new free labels.
Summing at the sites whose word ends in a fixed inverse free letter determines the corresponding tensor before solving the original equation.
With the projection and weights of [C943](../claims/Yin_C_A0943_v1.md#decision-reviewed-free-cuts), these prescribed coefficients are independent modulo deterministic fields even over the full left deterministic affiliated algebra.
The last prescribed tensor has rank one.
[R901](../audits/reviews/Yin_R_A0901_v1.md#finding) checks the passage from polynomial to square summable edge differences and then to affiliated coefficients.
The two commutator blocks used to add ranks are negative transposes.

For weights transported from the original group, undoing the two conjugations in the ordinary boundary quotient and summing on the same cuts leaves exactly the original equation.
The involution in \(C_2*\mathbb Z\) gives a genuine solution.
The semicircle projection for \(\mathbb Z\) gives none.
Both comparisons acquire the same independence and tail requirements on the free labels.
Consequently these strong necessary conditions on those labels cannot exclude rank one.
An exclusion must constrain the original part of the tuple, possibly through the relation equations on that part, while keeping the tensor length finite on all orbits simultaneously.
