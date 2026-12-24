---
author: Yin
---
# Generic rank at nonnormal tensor variables

## Finding

At 2026-12-24T00:23 UTC an isolated agent for Yin independently checked the full statement and argument of [C1512 v1 through its initial decision](../../claims/Yin_C_A1512_v1.md#decision-initial), dated 2026-12-24T00:21 UTC.
The reviewer had no part in proof development and received the fixed proposal, its mathematical prerequisites and the applicable rules without proposer discussion, defenses or prior findings on the proposal.
The proof establishes (2), (3), the universal upper bound and the conditional rational extension under the stated hypotheses.

Write \(A_j(W)\) for translation on the coefficient list of degree less than \(j\), with the appropriate number of components.
Acting on the left gives
\[
 A_{n+d}(W)F_n(P)=F_n(P(\,\cdot+W))A_n(W).
\]
The entries of \(W\) commute with each other and the coefficients of \(P\), and each input column coefficient remains on the far right.
The translations are invertible, and projection to the first block row of the triangular part gives image of dimension \(\operatorname{rk}P(W)\) and kernel containing the image of the remaining columns.
Iteration proves the lower bound even for rectangular blocks.
These dimensions add because an affiliated matrix identifies its initial and final support modules and the support traces agree.

An invertible \(V_n\) makes input evaluation bijective and output evaluation onto, with excess dimension exactly \(m(D_{n+d}-D_n)\).
Restricting the output evaluation to the image of \(F_n(P)\) thus gives both inequalities in (4).
Scalar evaluations separate polynomials, so some \(D_n\) rows form a basis.
Taking the supremum in the translation bound and using (4) proves (3), including \(d=0\).
The excess divided by \(D_n\) tends to zero, proving the upper bound for every allowed \(W\).

For independent samples from any law satisfying (1), a nonzero polynomial in the samples is nonzero almost surely.
Induction on the sample count keeps one coefficient in the last tuple nonzero almost surely, and conditioning on the earlier tuples then permits (1) on the last.
This applies to \(\det V_n\) by the basis argument.
In one variable the zero sets are finite and include all singletons as possible tests.
The measure convergence estimate in C1504 gives \(\liminf_j\operatorname{rk}P(w_j)\ge F_{P(w)}(t)\) for \(w_j\to w\) and every \(t>0\), using the summed input trace for the singular tail.
Letting \(t\downarrow0\) gives lower semicontinuity.
The bounded measurable scalar rank therefore has mean \(\rho\) by (3) and (4), proving almost sure attainment without a moment assumption.

Trace-preserving tensor inclusions preserve the singular laws of all shifts, including in the invariant corners.
Thus the coordinate splittings persist by uniqueness in C1505.
In C1510 (1) one can first take meets within each copy and then multiply the resulting projections across copies.
The traces on rectangles give exactly \(\nu^{\otimes D_n}\).
C1511 (3) applies to the single scalar polynomial \(\det V_n\) in the copies, so its Brown law gives zero mass to zero.
An invariant kernel of trace \(a\) would contribute \(a\delta_0\) by the invariant-corner formula.
Finiteness now gives full final support as well, hence an affiliated inverse, which commutes with the entries and makes the adjugate formula valid.
The evaluation matrices act on the left and their entries commute with the polynomial coefficients in the separate tensor position.
Consequently (4) holds with every summand equal to \(\operatorname{rk}P(T)\), and comparison with (3) gives (2).
The logarithmic ring is needed here only for the copies and the scalar polynomial calculation.

For products the upper right inverse block is \(L_1^{-1}v_1u_2L_2^{-1}\), in that order.
The initial triangular realization and direct sums also give the stated values.
Eliminating \(L\) in the last block matrix leaves \(uL^{-1}v\) with positive sign, so ranks differ by the size of \(L\) even for a rectangular output.
For a square inverse the same elimination tests invertibility once the earlier gates succeed.
A single defined substitution forces the maximum rank of each polynomial matrix testing an inverse to be its full size.
At \(T\) and on the common conull scalar set full square rank gives an affiliated unit, so induction verifies every gate of the specified expression.
Subtracting the fixed pivot size gives the bound at every defined substitution and equality at \(T\) and almost everywhere.

The cited interfaces suffice.
The two earlier rank results serve as comparisons only.
I checked the stated uses against the fixed project arguments and the recorded HS07 inputs, without reauditing the original source proofs or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1512_v1.md#statement) | All hypotheses, one-variable criterion, polynomial bounds, scalar laws, commuting substitutions and rational domains. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1512_v1.md#argument) | Entire translation, scalar and operator interpolation, and polynomial realization proof. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products in measure, singular tails and invariant kernel mass. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Coordinate projections, rectangle meets and product law for independent tensor copies. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Uniqueness of the coordinate splittings used in C1510. |
| [Finding](#finding) | [C1511](../../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Scalar polynomial pushforward in (3) without any inverse. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring closure for the determinant polynomial. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and invariant-corner formula with inherited trace. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Torus rank and rational elimination comparison only. |
| [Finding](#finding) | [C1015](../../claims/Yin_C_A1015_v1.md#statement) | Central rank extension comparison only. |
