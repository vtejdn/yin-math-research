---
author: Yin
---
# Right division and logarithmic bounds over an ordered quotient

## Finding

At 2026-12-23T15:06 UTC a separate agent for Yin independently checked the full statement and argument of [C1426 v1 at its initial decision](../../claims/Yin_C_A1426_v1.md#decision-initial) dated 2026-12-23T15:04 UTC.
The reviewer had no part in developing the proof and received the proposal and its mathematical prerequisites without development discussion, defenses or prior findings on the proposal.

**Mathematical verdict.** The proof passes for the stated crossed products and the affiliated specialization.
Here (1) is a finite sum of operators, as in C1423, and the multiplication in the affiliated specialization is the one induced by the chosen lifts.
The argument requires neither a coefficient involution in the algebraic part nor a splitting of the extension.

### Series and right fractions

For each fixed polynomial label, right translation strictly preserves inequalities.
Thus no term from a smaller input can reach the maximum at the largest input, and only one polynomial label reaches it there.
The product at that label is nonzero and the target coefficient can be prescribed by scaling on the left over \(B\).
The formula for \(F_p^{-1}\) follows since at the minimum of the \(y s^{-1}\) all outputs are at most \(y\) and one equals \(y\).
The transfinite cancellation in C1421 applies also to the final leading map of \(S\).
At a limit the added tail after any earlier step is a series with strictly smaller largest label, so ordinary additivity and the leading rule suffice.

The Følner dimension test uses right coefficients because the two fixed multipliers act on the left.
A nonzero component of a common right multiple on \(Lt\) survives division on the right by \(u_t\) and gives the required common multiple over \(R_L\).
Conjugation preserves this property, so the polynomial specialization works since \(y(H_i\cap H_j)\) is a right coset of the conjugate subgroup.

On a piece through \(w\) the change from \(u_t\) to \(u_w\) uses \(u_wu_t^{-1}\in R_L\) on the right of the pulled-back series.
Compatibility on the intersection and right linearity therefore give the same projection on each piece.
Likewise \(u_t d u_s u_{ts}^{-1}\in B\) for \(d\in B\), so twisting respects right linearity when translating representatives.
Common right denominators reduce relations in the extended span to relations on the prescribed submodule.
The resulting finite relations use only fraction arithmetic within the intersection and containing subgroups, even though choosing the retractions involves vector space complements.

### Cuts and surjectivity

The moves in C1423 are increasing and weakly lower their inputs.
Its [finite alphabet argument](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) applies to nonincreasing subsequences of starting labels and to new words in successive strict enlargements of the languages.
It gives reverse well ordering and finitely many classes even for a series right hand side.
The maximizing letter at a point of each class stays in that class, giving a nonzero diagonal polynomial.
For subgroup fractions the triangular solutions remain fractions after interval restriction.
Above the cut every surviving label of a summand lies in a covered intersection, so the projection applies separately to every required restriction.
The right sides are interval restrictions relative to a set containing the full support.
They survive projection and evaluation, and uniqueness in the triangular system gives \(1P(Y_i)=Y_i\).
This justifies the subtraction in (4), including the empty cut and the case of no classes above the cut.

The support condition in (4) transfers by the set formula for \(D p\), and the strict inequalities in (2) persist under finitely many order comparisons.
Left multiplication by \(u_x\) identifies the pulled-back series additively and intertwines the right actions and hence their inverses.
In the countable reduction the Ore groups can be intersected with the generated subgroup and the coefficient ring is unchanged.
For a missed label \(y\), the two limit orders in C1423 refine strict inclusion of translates of the lower segment \(I=\{x:m(x)<y\}\).
Applying (4) in both directions gives \(I w_-=I w_+\).
Local constancy along the two sequences places this set below \(y\) and its complement above \(y\), which is impossible.
The trivial subgroup case has just one label.

### Affiliated evaluation

The site comparisons factor through \(Q\), so all displacements in each coefficient coset satisfy the same test in C1425 (5).
For a scalar the retained coefficient times its lift is a unit, giving full rank and hence the embedding before any inverses are evaluated.
In the block matrix the off-diagonal entry of the inverse of each two-by-two block is \(b_j^{-1}c_j^{-1}\).
The last column sign therefore gives exactly the plus sign and factor order in (2).
The two entries \(-1\) for each block have equal levels at their ends, and each \(q_j\) lies strictly below the first column level \(z s_j t_j\).
The retained triangular matrix has invertible diagonal, giving full rank of the original matrix and invertibility of its Schur complement.
This includes an empty block list.

Under logarithmic membership the coefficient inverses belong to the same ring.
For each full-rank square matrix \(X\) of size \(r\), decreasing convergence on the positive spectrum gives \(\Phi_X(t)-r\log t\to 2\ell_G(X)\).
The common rank therefore allows comparison of the ordinary logarithms.
With the summed trace the retained diagonal contributes the three kinds of coefficient terms in (3), since lifts cost zero.
Eliminating the original blocks by shears subtracts exactly \(\sum_j(\ell_G(b_j)+\ell_G(c_j))\).
The resulting finite lower bound gives logarithmic membership of the inverse.

**Source assessment.** The cited inputs suffice at the inspected scopes.
The review checked the scalar and cut arguments in C1421 and C1423, the [equal-level comparison](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) and its [distance formula](../../claims/Yin_C_A1414_v1.md#distances) underlying C1425, and the extension there by square-norm approximation and row normalization.
It used the recorded source inspections of Linnell and Haagerup–Schultz at the locators below without a fresh audit of the originals.
This finding concerns C1426 alone and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1426_v1.md#statement) | All algebraic alternatives, polynomial specialization, cut transfer, affiliated evaluation and logarithmic bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1426_v1.md#argument) | Complete proof including twisted actions, projections, cut equations, order transport, rank comparison and elimination. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Leading cancellation, Ore descent, truncation and compatible retractions. |
| [Finding](#finding) | [C1423](../../claims/Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Finite equations with series input, cut transfer, leading bijection and block construction. |
| [Finding](#finding) | [Lin06, U001](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Crossed product conventions and the right Ore dimension test under the verified domain hypothesis. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Affiliated equal-level comparison (5), scalar case and full-rank logarithmic limit. |
| [Finding](#finding) | [HS07, U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix logarithmic ring, inversion and ordinary determinant multiplicativity. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and zero logarithm of elementary shears. |
