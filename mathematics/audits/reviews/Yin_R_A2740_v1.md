---
author: Yin
---

# Independent review of splitting the kernel overlap in C2755 v1

## Finding

At 2026-12-31T14:29 UTC an isolated agent who had no part in developing the proof reviewed the entire statement and argument of C2755 v1.
The reviewer received the fixed mathematics, the relevant portions of the inputs identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules.
No prior assessments, reviews, development discussion or author defenses were consulted.
I find the rank estimate, example, exclusion and conditional logarithm bound valid at the stated scope.

### Order and admissible coefficients

The [old lists](../../claims/Yin_C_A2751_v1.md#subgroup-lists) are covered directly by C2751.
On the new lists each earlier step tests its intersections against the whole suffix, including the split group and both destinations.
The [two earlier reductions](../../claims/Yin_C_A2751_v1.md#two-ways-to-remove-a-group) introduce only polynomial equations during the amenable segment.
After that segment a designated subgroup can contribute a bounded support projection, with no later demand for polynomial coefficients on that block.
Thus all terms at the split still belong to trace \(L^2\).
In the example take the two actual intersections as \(H,K\), each giving index one for its own later group.
There is only one direction to test at the second locally indicable group.
The [rank and expectation inputs of C2751](../../claims/Yin_C_A2751_v1.md#products-of-coefficients-from-different-groups) apply there and give rank convergence also for the first locally indicable group and the amenable prefix.

### Affiliated rows in the suffix

For a finite row \(a\) over \(U_L\), left multiplication by \((I+aa^*)^{-1/2}\) gives a bounded row since its product with its adjoint is at most \(I\).
The multiplier has an affiliated inverse, so disjointness of the right cosets proves uniqueness even before multiplication.
This proves the last step and permits regrouping the common element separately on each \(Lg\) at earlier suffix steps.
Taking adjoints gives the left cosets \(g^{-1}L,f^{-1}L_h\) with the same directions \(L\cap L_h\).
Their finite family of nonempty intersections meets [C1931 (2)](../../claims/Yin_C_A1931_v1.md#commensurate-directions) by pairwise commensurability.
[C1928 (2)](../../claims/Yin_C_A1928_v1.md#statement) gives zero when both lists are nonempty but disjoint, and an empty list already gives zero.
Removing \(g\) on the right leaves translations in \(L\).
The [first-column expansion in C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index), applied to adjoints with subgroup \(L\cap L_h\cap J_i\) of finite index in \(L\cap L_h\), supplies the required right translates over \(U_{J_i}\).
No normality or boundedness is required.

The range projection \(q\) of \(CP\) belongs to the matrix regular closure over \(L\).
Since \(yCP=0\), the subgroup kernel projection of \(y\) dominates \(q\) and thus the support \(\pi\) of its expectation.
Conversely \((I-\pi)q(I-\pi)\) has zero expectation, hence vanishes by faithfulness, giving \(\pi CP=CP\).
Condition (1) makes \(\pi\) available with the same lift at both groups.
An empty row of new variables can be omitted.

### The split and the error estimate

At the split disjointness within the current block forces each occupied position to meet some later coset.
The one-sided finite index condition covers that intersection by finitely many right translates of the chosen subgroup.
Assigning each position once prevents double counting even if \(H=K\).
Both matrices \(C_H P,C_K P\) lie over \(D_L=R_L\), so [C2754 (3)](../../claims/Yin_C_A2754_v1.md#statement) applies with right multipliers and gives the same row \(w\) for the two remainders.
Its two copies belong to their respective destinations, and all coefficients there have local regular factors followed by group labels.
Only the given solution needs equality of the copies.
For the lifted stack the three identities in (7) hold inside the local map on \(L\), which agrees on \(H,K\) with the two destination maps.
Consequently \(YP=(W_1-W_2)F_H C_H P\) in the indicated lifted presentation.
The two residual blocks of (8) each have upper rank below \(\epsilon/4\) by column restriction, including the difference of the copies.
Multiplication by the remaining factors cannot increase rank.

The same estimate applies to the suffix with \(Y\pi\) in place of the difference.
In both cases the lower rows annihilate \(B\) exactly in the quotient and recover the missing summand \(x(I-BB^\dagger)\) at the limit.
In the [amenable step](../../claims/Yin_C_A2751_v1.md#lifting-the-stack) the extra error factors through the single projection \(P-WW^\dagger\) of rank below \(\epsilon/2\) for the entire stack.
These bounds close the induction without a dependence on the number of rows.

### Dimension and logarithms

For each finite family let \(X\) consist of its adjoint rows and \(Z\) be the stack after restoring the representatives.
Row recovery gives \(\operatorname{rk}X\le\operatorname{rk}Z\), and [C2750](../../claims/Yin_C_A2750_v1.md#keeping-the-dimension-of-the-chosen-solutions) identifies the first rank with the closed right invariant dimension.
[C2751 (3)](../../claims/Yin_C_A2751_v1.md#products-of-coefficients-from-different-groups) applies to the combined presentation even for different lists.
Applying [C2750 (4)](../../claims/Yin_C_A2750_v1.md#carrying-the-subgroup-rings-to-the-sequence) to \(A(u_l)Z_l^*\) gives \(\liminf_l\nu(A(u_l))\ge\operatorname{rk}Z-\epsilon\).
Arbitrary tolerance and normality of the sum trace give the bound by \(n-h_A\).
Gram moments give the opposite semicontinuity bound, and an injective subsequence forces \(h_A=0\), excluding nonzero vectors by faithfulness.
When \(h_A\) is the nullity, ranks converge.
Under [C2733 assertion 1](../../claims/Yin_C_A2733_v1.md#marked-groups-and-low-mass) on torsion-free markings, integer ranks then stabilize and the constant-rank bound controls the negative part of the omitted-zero logarithm.
Individual finiteness covers the finite prefix.

### Source scope

The cited fixed results supply the interfaces used in C2755, and I found no missing direct source for its additional steps.
This review uses those results at the indicated scopes without independently reauditing their upstream proofs or literature.
It does not establish the premise of C2733 assertion 1.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2755 v1 statement](../../claims/Yin_C_A2755_v1.md#statement) | All list and tracial hypotheses, example, rank bounds, exclusion and conditional logarithm conclusion. |
| [Finding](#finding) | [C2755 v1 argument](../../claims/Yin_C_A2755_v1.md#argument) | Whole row induction, affiliated intersections and subdivision, two assignments, compatible lifts, rank errors, dimension and logarithm implication. |
