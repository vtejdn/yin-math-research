---
author: Yin
---
# The four by four test for three cosets

## Finding

At 2026-12-23T23:02 UTC I found the full statement and argument of [C1500 v1 through its initial decision](../../claims/Yin_C_A1500_v1.md#decision-initial) correct.
I reviewed the proposal for Yin in a separate agent context, with no role in its development.
I received the fixed proposal and checked its mathematical prerequisites at the invoked interfaces without proposer discussion, defenses or prior findings on this proposal.

Right multiplication by a lift of an inverse label is unitary and preserves the coefficient sum.
For \(S=\{1,x,y\}\) and \(t\in S\), the normalization \(St^{-1}\) in C1498 still generates \(Q\), since it contains \(t^{-1}\) and hence generates every element of \(S\).
On the preimage of \(Q\) and again on \(K\), restriction of the singular law for entries over the subgroup follows from the copies on right cosets with the regular trace at the identity.
The three disjoint supports stay nonempty.
Padding each translated coefficient \(D\) with three identities gives rank \(3+\operatorname{rk}D\), with \(0<\operatorname{rk}D\le1\) by faithfulness.
Integrality forces full rank, and finiteness of the trace gives dense range and an affiliated inverse.
Thus C1499 applies with block size one, including its first alternative and its logarithmic conclusions when the three logarithms are finite.

In the second alternative, choose first column multiplier \(1\) in \(Q\).
Following the edges of (2) from the first row gives row multipliers \((1,yxy^{-2},yxy^{-1},y)\) and column multipliers \((1,yx^{-1}y^{-1},x^{-1}y^{-1},y^{-1})\) in index order.
The entry in position \((2,1)\) has residual degree \(yxy^{-2}x=1\) by \(xyx=y^2\), and all other degrees cancel directly.
Any lifts therefore give a matrix over \(K\) of the same singular law, with three copies each of the coefficient sums of \(A,C\) and two of \(B\).

After factoring \(\operatorname{diag}(A,C,C,A)\) out of \(F_0\) on the left, the last three rows successively give \(v_2=-Y^{-1}Xv_1\), \(v_3=Y^{-2}Xv_1\) and \(v_4=-XY^{-2}Xv_1\).
These substitutions are identity pivot eliminations over the affiliated ring and leave \(1-YXY^{-2}X\) in the first row.
The shears preserve rank and have logarithm zero under the logarithmic hypotheses.
The diagonal contributes \(2\ell(A)+2\ell(C)\) with the summed trace, so (5) holds even for a pivot of logarithm \(-\infty\).
Substituting in C1499 (2) gives \(6\nu(T)\le\nu_K(F)\le1\) and \(6\ell(T)\ge2\ell(B)+\ell_K(F)\), cancelling only finite terms.
Nullity zero forces injectivity of \(T\).
Nullity one forces the scalar pivot to vanish by faithfulness, precisely the hypothesis of C1499 (3), which gives injectivity and the maximum bound.
Consequently only strictly intermediate nullity can obstruct injectivity, and integral rank excludes it since \(\nu_K(F)=4-\operatorname{rk}_K(F)\).

For integral inputs \(L\ge3\), so both the upper bound \(L+3\) for the padded tests and the exact sum \(3L-\|B\|_1\) for the cycle test fit the budget.
The identity padding has zero logarithm.
The injective cycle case gives \(-3M/6\ge-M\), and the other cases give at least \(-M\) directly.
Taking the largest necessary nonnegative loss among the finitely many injective tests also proves the finiteness assertion.
Injectivity ensures agreement with the integral omitting zero.

I found no missing source input at this scope.
I used the proved [C1499 decision](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) for the same statement and argument cited at its initially open decision.
I checked the logarithmic hypotheses against [the HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the summed trace and multiplicativity at zero determinant.
This review uses the established prerequisite results at their indicated scope and does not re-audit the original source proofs or assess completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1500_v1.md#statement) | Both coefficient domains, the individual tests, (1)–(4), the fractional obstruction and the finiteness consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1500_v1.md#argument) | Full proof including translations, padding, the cycle, noncommutative elimination, (5), both extreme nullities and the coefficient budget. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Normalization, both selections and the relation in the second selection. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Scalar homogeneous units in (1)–(3), the order and degree of the return, and the rank and logarithm hypotheses. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion, subgroup restriction, multiplicativity, shears and the convention for an injective square. |
