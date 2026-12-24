---
author: Yin
---
# Powers and the logarithm on the stabilized image of an ordered matrix

## Finding

At 2026-12-24T03:22 UTC I independently checked the full [C1562 proposal](../../claims/Yin_C_A1562_v1.md#decision-initial) dated 2026-12-24T03:20 UTC.
I was an isolated agent outside proof development and received the proposal, its mathematical prerequisites and the applicable rules without proposer discussion, defenses or prior findings on the submission.
Both conclusions and the two invertibility assertions follow on the stated inputs.
I took [C1561 v2](../../claims/Yin_C_A1561_v2.md#decision-initial) at 2026-12-24T03:19 UTC as a hypothesis, including its choices over the coefficient field.
Acceptance of C1562 requires resolution of that input.
This finding checks its use here and makes no decision on C1561 or on Task completion.

The common rank in C1561 fixes each deficiency \(a\).
In C1557 the separate coefficient arrays give the required changes over \(K(u)\) or \(K(v)\) by elimination unless both ranks are three in size three.
In that case the constant line, ratio identities and specialization of C1561 give the two by two rectangle over the same fields.
For the cleared array of \(q\) columns, successive polynomial row operations on the remaining rows preserve earlier zeros and leave \(q\) nonzero pivots by independence over \(K(v)\).
The inverse transformation therefore carries the first \(q\) coordinate vectors to a basis of the desired rational column space.
Right linear combinations in this space preserve the zero entries even for the noncommuting evaluation.
The new change has constant nonzero determinant and preserves Laurent dependence on \(v\) at every degree.

The change in commuting determinant order is \(n-q-p=-a\), so the total \(e\) of the positive deficiencies is at most \(n\).
In both evaluations equality of the starting block rank with \((n-q)+(n-p)\) forces the two full ranks in C1558.
The pivots on the first output and last input remove \(n-a\) identity entries and leave \(a\) free variables beside the shortened system, including for truncation length one or an empty pivot block.
The negative identity pivots for the original pencil leave exactly the \(m\)-th power in either evaluation.
Thus every kernel dimension is the same partial sum, ending at \(e\) by \(m=n\).

Centrality of \(t\) makes the first coefficient multiplicative in the given order.
The resulting scalar weight kills commutators and signs, so the determinant argument works over \(D_K((t))\).
Reduction at zero commutes with the successive Schur complements at pivots with nonzero constant coefficient.
On the stabilized direct sum, similarity costs zero, the nilpotent flag contributes only \(-t\) pivots and the other block reduces to the invertible restriction.
The row and column powers of \(t\) cost zero as well, giving (3) with the costs of both changes added.

For the analytic image projection \(p\), polar decomposition identifies its affiliated module with the image of the power.
The Drazin inverse preserves this module and inverts the restriction there, so compression gives both inverse identities in the logarithmic corner.
The orthogonal complementary block has vanishing \(n\)-th power and trace of its identity equal to \(e\).
At \(t\ne0\) its shifted inverse clears the off-diagonal by a shear even if the image block is singular.
The kernel flag gives \(e\log|t|\), exactly canceling the row and column contribution \(-e\log|t|\) in (4).

The common left factor \(C\) has finite logarithm by functional calculus and bounds every coefficient after multiplication.
On a fixed disk the regularized half trace logarithms for the bounded polynomial have a common upper bound for \(0<\epsilon\le1\).
Subtracting them from that bound justifies monotone convergence in the circle inequality, including possible pointwise values \(-\infty\).
The terminal center is finite by C1557.
Upper semicontinuity at zero bounds the limsup of the image circle means by the value at zero, with the inherited trace.
At the terminal matrix C1561 permits \(H=I\).
The averaged costs agree with the formal ones by the one-coordinate formula for \(L\) and the constant determinant of \(R\), so subtraction leaves (2).
The empty sequence of changes gives the full-rank case, and \(e=n\) gives two zero image costs.

The source references suffice at the invoked scope.
I checked the division-ring determinant statement recorded in [C517](../../claims/Yin_C_A0517_v1.md#constant-matrices-and-row-operations), the [affiliated logarithm input](../literature/HS07/Yin_U001.md#affiliated-logarithms) of C513 and the [bounded trace calculation](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) used by C509.
The scaling attribution in C1558 concerns the positions of the powers, with the truncation identity proved there directly.
I relied on the recorded source inspections without a new audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1562_v1.md#statement) | All embeddings and powers through matrix size three, stabilization, invertible restrictions and averaged inequality with the summed trace. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1562_v1.md#argument) | Whole argument from common changes through (3), (4), the circle limit and cancellation, conditional on C1561 v2. |
| [Finding](#finding) | [C1561 v2](../../claims/Yin_C_A1561_v2.md#decision-initial) | Assumed rank comparison, field choices, weight formulas and full logarithm bound with identity clearing. |
| [Finding](#finding) | [C1557](../../claims/Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Exact rectangle alternatives and finiteness at a full terminal constant. |
| [Finding](#finding) | [C1558](../../claims/Yin_C_A1558_v1.md#decision-reviewed-truncated-equations) | Scaling order and both end pivots of the truncation in (2) and (3). |
| [Finding](#finding) | [C1559](../../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Shift zero, reduction to powers and restriction of the logarithmic Drazin inverse. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Determinant extension of the scalar weight and reduction at an invertible constant term. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, units, shears, multiplicativity and simultaneous coefficient clearing. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for the regularized logarithm of a bounded analytic polynomial. |
