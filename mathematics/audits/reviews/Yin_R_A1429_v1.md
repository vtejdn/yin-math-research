---
author: Yin
---
# Labeled matrices and the universal localization of an ordered crossed product

## Finding

At 2026-12-23T20:17 UTC I independently checked all three parts of [C1472 v1 through its initial decision](../../claims/Yin_C_A1472_v1.md#decision-initial) for Yin.
I had no role in developing the argument.
For the isolated review I received the fixed proposal and consulted its prerequisites at their invoked scope and the review rules, without development discussions, defenses or prior findings on this proposal.
After forming my mathematical conclusions I checked the standard localization result cited below for attribution.
The proof establishes the full statement.
There is one source attribution to add.

The diagonal factors normalize every entry of \(W_0\) into \(B\), where a singular matrix has a nonzero kernel vector that remains nonzero over \(R\).
In a putative left dependence over \(D\), the minimum of the inverse images of the row labels exists over the finite nonempty set of nonzero components.
The increasing bijections put every input at or below its row label and give equality somewhere.
Right invariance keeps every strict inequality strict under each homogeneous multiplier, so the terms at the column labels give exactly the nonzero row of boundary terms times \(W_0\).
This rules out a dependence and gives the map to \(D\) before any use of inverses in \(S\).

Every nonzero polynomial passes the scalar test, since its largest output at a fixed input comes from a unique homogeneous unit.
Consequently the finite systems in C1469 have their simultaneous replacements also in \(S\).
I checked the [upper part argument](../../claims/Yin_C_A1464_v1.md#passing-an-upper-part-through-an-expression) used there.
At an inverse node the reverse error is multiplied on the right by the negative of the inverse, whose existence follows from the induction on the operand.
At a sum the equation on the upper output parts is one of the polynomial linear constraints.
Thus cancellation on series never imposes an unproved zero identity in \(S\).
The opposite action uses \(S^{\mathrm{op}}\) in the reversed calculation.

In the [triangular product formula](../../claims/Yin_C_A1452_v1.md#turning-the-arithmetic-rules-into-group-matrices) equality requires equality at both factors, and the adjacent units \(u_h^{-1}u_h\) cancel in that order.
The auxiliary matrix at equality stays invertible under sums and products.
An inversion uses the old whole matrix as auxiliary block only at a nonzero coefficient, when the normalized Schur complement \(u_x c u_y^{-1}\) is a unit.
This proves membership in \(\Sigma\) before using the block inverse in \(S\), including the start with no auxiliary rows.
Schur elimination now proves invertibility of each expression nonzero in \(D\).

Elimination needs only the chosen nonzero pivots, with the successive Schur complements carried as written expressions.
It computes all inverse generators in \(S\), so covers matrices over \(S\) as well as over \(R\).
The two universal maps are inverse by uniqueness, and each relation in the presentation ideal involves finitely many generator relations.
This is an existence assertion about finite proofs.
Division generation gives surjectivity, and the nonunits form precisely \(I\), giving the asserted radical.
Since the expressions represent every element of \(S\), preservation of all their equalities in an evaluation is equivalent to killing \(I\).

In \(D\otimes_R S\), balancing the matrix inverse equation and multiplying on the left over \(D\) gives \(1\otimes z=\bar z\otimes 1\) on inverse entries.
The outer module actions extend this to products, and surjectivity gives the same identification for \(D\otimes_R D\).
The tensor map between them is therefore an isomorphism.
Vanishing of the first self-Tor makes \(D\otimes_R I\) inject into its zero kernel.
Multiplication after lifting the first factor is balanced modulo \(I^2\), independent of the lift and onto \(I/I^2\).
This proves idempotence without inferring vanishing of \(I\).

The realization in C814 preserves the original normalized rank and inverts every full square matrix.
When \(s\) is full on \(\Sigma\), the realization extends to \(S\) and thus inverts a submatrix of size \(\operatorname{rk}_D X\) nonsingular over \(D\) whenever this rank is positive.
That submatrix has full \(s\)-rank, so coordinate projections give the desired inequality for rectangular matrices, with rank zero immediate.
The reverse implication follows from nonsingularity of every test matrix over \(D\).
On the specified class, C1469 gives independence for every subgroup, including each normal subgroup inside another subgroup required by C1467.
This supplies both the self-Tor vanishing of C1467 and the maximality hypothesis of C1466.

### Source scope

The proposal should credit [P. M. Cohn, *Free Ideal Rings and Localization in General Rings* (2006), Theorem 7.2.5(ii), pp. 423–424](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf#page=447) for the local ring and residue division ring assertion after part 1.
I checked the statement and its applicability.
Division generation makes \(D\) an epic \(R\)-field, and part 1 identifies \(S\) with the localization at all matrices inverted by \(D\).
Cohn's result supplies attribution for this consequence only.
The proposal proves it directly and separately establishes the reduction to labeled matrices.
I used the cited project results at the indicated interfaces without reauditing their external proofs or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1472_v1.md#statement) | All order and coefficient assumptions, both localizations, finiteness, radical, rank and factorization assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1472_v1.md#argument) | Whole proof including the scalar test, simultaneous evaluation, Schur realization, elimination, tensor calculation and group class applications. |
| [Finding](#finding) | [C1469](../../claims/Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Leading actions, bounded replacements, formulas (4)–(6) and subgroup independence. |
| [Finding](#finding) | [C1453](../../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Balancing inverse entries and the quotient by the square of the kernel. |
| [Finding](#finding) | [C1467](../../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Normal coset hypothesis and degree one self-Tor. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization of any normalized rank with inverses for full square matrices. |
| [Finding](#finding) | [C1466](../../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Group class and maximality under coset independence. |
